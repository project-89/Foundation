#!/usr/bin/env python3
"""Deterministic generator for the ROOTS/REPORT CONFORMANCE v1.2 design cohort.

Three phases, in order:

  capture   Execute every read-only Git query for real and archive the raw
            process bytes (stdout, stderr, exit status, argv, stdin, tool
            identity) into one immutable capture bundle.  This is the ONLY phase
            that touches the world, and the only phase that is not a pure
            function of committed bytes.

  emit      Pure derivation from the capture bundle: the versioned registry,
            the positive control receipts, the generated roots report and its
            typed slot manifest, the report-binding document, every
            single-fault adversarial mutation, and the fixture index.  Re-running
            `emit` on an unchanged capture bundle is byte-identical.

  manifest  Bind every design input -- registry, schemas, generator modules,
            fixtures, report, toolchain -- by path, byte count, SHA-256 and Git
            blob id into the lifecycle freeze manifest.

No phase may hand-author a search result, a count, a commit, a tree, or a
rendered byte.  The only hand-authored inputs in this cohort are *questions*:
root ids, the canonical ref name, component ids and subpaths, the search query
strings, and the pathspec filters.  Every *answer* is captured.

Usage:
    python3 generate.py capture --root FOUNDATION=<path> --root WAYFARING=<path>
    python3 generate.py emit
    python3 generate.py manifest
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

import common as C  # noqa: E402
import renderer as R  # noqa: E402

GEN_DIR = Path(__file__).resolve().parent
ROOT = GEN_DIR.parents[2]
FIXTURE_DIR = ROOT / "tests" / "fixtures" / "roots_report_conformance_v1_2"
CAPTURE_PATH = FIXTURE_DIR / "capture" / "execution_bundle.json"
CONTROL_DIR = FIXTURE_DIR / "controls"
MUTATION_DIR = FIXTURE_DIR / "mutations"
REPORT_DIR = FIXTURE_DIR / "report"
INDEX_PATH = FIXTURE_DIR / "INDEX.json"
REGISTRY_PATH = ROOT / "program" / "repositories_v1_2.json"
SCHEMA_DIR = ROOT / "program" / "schema"
FREEZE_MANIFEST_PATH = (
    ROOT / "docs" / "referee_transcripts"
    / "ROOTS_REPORT_CONFORMANCE_V1_2_FREEZE_MANIFEST.json"
)
PREREG_PATH = ROOT / "docs" / "ROOTS_REPORT_CONFORMANCE_PREREG_V1_2.md"

GENERATOR_MODULES = ("common.py", "renderer.py", "generate.py")
SCHEMA_FILES = (
    "repositories_v1_2.schema.json",
    "search_receipt_v1_2.schema.json",
    "report_binding_v1_2.schema.json",
    "roots_report_conformance_manifest_v1_2.schema.json",
)

SCHEMA_VERSION = "1.2.0"

# ---------------------------------------------------------------------------
# hand-authored QUESTIONS (never answers)
# ---------------------------------------------------------------------------

ROOT_SPECS = [
    {
        "id": "FOUNDATION",
        "role": "court",
        "path_env": "FOUNDATION_ROOT",
        "role_note": (
            "Canonical court: claims, packets, preregistrations, referee "
            "transcripts, receipts, Lean proofs and reproducible certificates. "
            "A scientific decision happens here or it has not happened."
        ),
    },
    {
        "id": "WAYFARING",
        "role": "mine",
        "path_env": "WAYFARING_ROOT",
        "role_note": (
            "Research mine: archaeology, exploratory scouts, older rigs and large "
            "raw artifacts. Never a second authority; runtime truth crosses into "
            "the court only by receipt."
        ),
    },
]

COMPONENT_SPECS = [
    {
        "id": "COMPRESSION",
        "parent_root_id": "WAYFARING",
        "subpath": "06_intelligence/coherence_lattice/coherence-lattice-compression",
        "role_note": (
            "The write/catalogue and fold-KV line. Looks like an independent "
            "project and is not: it has no Git root of its own and is carried "
            "inside WAYFARING's tree. Classified by tree membership, not by "
            "directory appearance."
        ),
    },
    {
        "id": "LATTICE-ENGINE",
        "parent_root_id": "WAYFARING",
        "subpath": "06_intelligence/coherence_lattice/lattice_engine",
        "role_note": (
            "The Rust engine. A component of WAYFARING, not a sovereign root; an "
            "earlier draft modelled it as one, which was a defect."
        ),
    },
]

# Directory that carries FOUNDATION's primary checkout.  It sits *under* a
# WAYFARING path but is NOT a tracked entry of WAYFARING's canonical tree; the
# capture proves that rather than asserting it.
HAZARD_SPEC = {
    "hazard_id": "FOUNDATION-PRIMARY-CHECKOUT",
    "root_id": "FOUNDATION",
    "observed_under_root_id": "WAYFARING",
    "subpath": "06_intelligence/coherence_lattice/foundation",
    "why": (
        "FOUNDATION's primary working directory lives at this filesystem "
        "location, but the branch checked out there is routinely NOT the "
        "canonical ref. Reading that checkout as if it were canonical is the "
        "failure this registry exists to prevent. A resolver MUST resolve the "
        "canonical ref and compare, never trust a working directory."
    ),
}

PENDING_IMPORT_SPEC = {
    "pending_id": "COMPRESSION-VENDORS-FOUNDATION",
    "kind": "consumes",
    "consumer": {"kind": "component", "root_id": "WAYFARING", "component_id": "COMPRESSION"},
    "supplier": {"kind": "root", "root_id": "FOUNDATION"},
    "manifest_subpath": (
        "06_intelligence/coherence_lattice/coherence-lattice-compression/"
        "scripts/analysis/lmh_vendor/PROVENANCE.md"
    ),
    "summary": (
        "COMPRESSION is expected to vendor a frozen FOUNDATION snapshot declared "
        "by a provenance manifest under its subpath. Recorded with TYPED "
        "endpoints so a component-level fact is never widened to "
        "'WAYFARING consumes FOUNDATION'."
    ),
}

QUERY_PRESENT = "WEIGHTED-VORTICITY-GRADIENT"
QUERY_ABSENT = "ROOTS-V12-ABSENCE-PROBE-9F3A2C"

RECEIPT_SPECS = [
    {
        "receipt_id": "SR-C1",
        "fixture_id": "SR_C1_program_wide_present",
        "query": QUERY_PRESENT,
        "scope_kind": "program_wide",
        "root_ids": ["FOUNDATION", "WAYFARING"],
        "filters": {"pathspec_include": [], "pathspec_exclude": []},
        "note": (
            "Program-wide search for a token that is present in the court and "
            "absent from the mine. A single-root receipt over the same token "
            "would read 'absent' while the program holds real matches: that is "
            "the exact scope confusion v1.2 must make undeclarable."
        ),
    },
    {
        "receipt_id": "SR-C2",
        "fixture_id": "SR_C2_program_wide_absence",
        "query": QUERY_ABSENT,
        "scope_kind": "program_wide",
        "root_ids": ["FOUNDATION", "WAYFARING"],
        "filters": {"pathspec_include": [], "pathspec_exclude": []},
        "note": (
            "The only lawful program-wide absence in this cohort: every "
            "registered sovereign root searched at its canonical ref, zero "
            "matches, exit status 1 in each root. The absence is pinned to the "
            "captured commits; the probe token necessarily exists at later "
            "FOUNDATION commits that contain this cohort."
        ),
    },
    {
        "receipt_id": "SR-C3",
        "fixture_id": "SR_C3_root_scoped_absence",
        "query": QUERY_PRESENT,
        "scope_kind": "root_scoped",
        "root_ids": ["WAYFARING"],
        "filters": {"pathspec_include": [], "pathspec_exclude": []},
        "note": (
            "A TRUE root-scoped absence over the same token as SR-C1. It is "
            "lawful precisely because it does not claim the program. Promoting "
            "its conclusion to program_wide_absence is adversary "
            "SR_M10_scope_upgraded."
        ),
    },
    {
        "receipt_id": "SR-C4",
        "fixture_id": "SR_C4_filtered_root_scoped",
        "query": QUERY_PRESENT,
        "scope_kind": "root_scoped",
        "root_ids": ["FOUNDATION"],
        "filters": {
            "pathspec_include": ["program/"],
            "pathspec_exclude": ["program/events"],
        },
        "note": (
            "A filtered root-scoped search. Its counts are strictly smaller than "
            "SR-C1's unfiltered FOUNDATION leg; the filters are part of the "
            "bound argv, so a receipt cannot quietly drop them and inherit the "
            "unfiltered reading."
        ),
    },
]

# ---------------------------------------------------------------------------
# validator obligations (VO): what a future checker must do that the pinned
# JSON-Schema validator provably cannot do on its own.
# ---------------------------------------------------------------------------

OBLIGATIONS = {
    "VO-1": "Program-wide scope requires the searched root-id set to EQUAL the sovereign-root set read out of the bound registry bytes.",
    "VO-2": "scope.root_ids equals the set of roots_searched[*].root_id, with no duplicates.",
    "VO-3": "Each searched root's canonical_ref and root_commit equal the registry's values for that root id.",
    "VO-4": "resolved_commit and resolved_tree equal what the canonical ref actually resolves to on re-execution.",
    "VO-5": "execution_digest recomputes over the canonical serialization of the execution record.",
    "VO-6": "receipt_digest recomputes over the canonical serialization of the whole receipt document.",
    "VO-7": "stdout/stderr digests and byte counts recompute from the preserved raw bytes.",
    "VO-8": "Derived counts and result paths are exactly the declared tool contract's parse of the raw stdout bytes.",
    "VO-9": "argv carries the query bytes at the declared position and its pathspec section is exactly the declared filters.",
    "VO-10": "Tool outcome mapping: git-grep exit 0 iff at least one matching file, exit 1 iff none; any other exit fails closed.",
    "VO-11": "conclusion.claim_type is consistent with scope.kind and with the derived counts.",
    "VO-12": "The bound report's sha256 and byte count equal the named report file's bytes.",
    "VO-13": "Every binding's slot_key exists in the bound slot manifest and its byte_offset, byte_length and slot_role match exactly.",
    "VO-14": "Every binding's json_pointer resolves, in the sha256-verified named source document, to the declared selected_value.",
    "VO-15": "render(selected_value, value_renderer) equals the declared rendered bytes.",
    "VO-16": "CONSTRAINT 6: report_bytes[byte_offset : byte_offset+byte_length] equals the rendered bytes, byte for byte.",
    "VO-17": "The selected value is a leaf scalar of the declared value_type and the slot_role admits that source role.",
    "VO-18": "Every design input is present in the freeze manifest with matching path, byte count, sha256 and Git blob id; no cohort file is unmanifested.",
    "VO-19": "Every repository-relative path referenced by any cohort object resolves on disk.",
    "VO-20": "Every adversarial fixture names an existing parent control and exactly one injected fault; unchanged controls must be accepted.",
}

SCHEMA_CLOSED = {
    # obligations the pinned Draft 2020-12 validator closes on its own, per object
    "VO-10": "per-leg if/then on exit_status vs matching_file_count",
    "VO-11": "if/then on conclusion.claim_type vs scope.kind",
    "VO-17": "value_type enum and required leaf typing on each binding",
}


# ---------------------------------------------------------------------------
# capture phase
# ---------------------------------------------------------------------------

def pathspec_argv(filters: dict[str, list[str]]) -> list[str]:
    args = list(filters["pathspec_include"])
    args += [f":(exclude){item}" for item in filters["pathspec_exclude"]]
    return (["--"] + args) if args else []


def grep_argv(query: str, commit: str, filters: dict[str, list[str]]) -> list[str]:
    return [
        "git", "grep", "-c", "-z", "-I", "--no-color", "-F", "-e", query, commit,
    ] + pathspec_argv(filters)


def cmd_capture(args: argparse.Namespace) -> int:
    roots: dict[str, Path] = {}
    for item in args.root:
        rid, _, path = item.partition("=")
        roots[rid] = Path(path).expanduser().resolve()
    for spec in ROOT_SPECS:
        rid = spec["id"]
        if rid not in roots:
            env_value = os.environ.get(spec["path_env"])
            if not env_value:
                raise SystemExit(
                    f"root {rid} not supplied: pass --root {rid}=<path> or set {spec['path_env']}"
                )
            roots[rid] = Path(env_value).expanduser().resolve()
        if not (roots[rid] / ".git").exists():
            raise SystemExit(f"root {rid} path is not a Git working tree: {roots[rid]}")

    stamp = C.timestamp_source()
    executions: list[dict[str, Any]] = []
    seen: dict[tuple[str, tuple[str, ...]], str] = {}
    counter = [0]

    def run(purpose: str, root_id: str, argv: list[str]) -> str:
        key = (root_id, tuple(argv))
        if key in seen:
            return seen[key]
        counter[0] += 1
        execution_id = f"EX-{counter[0]:04d}"
        tool = C.tool_identity("git", ["git", "--version"], roots[root_id])
        record = C.capture(execution_id, purpose, root_id, roots[root_id], argv, tool)
        executions.append(record)
        seen[key] = execution_id
        return execution_id

    by_id: dict[str, dict[str, Any]] = {}

    def record_of(execution_id: str) -> dict[str, Any]:
        if not by_id:
            by_id.update({rec["execution_id"]: rec for rec in executions})
        elif execution_id not in by_id:
            by_id.update({rec["execution_id"]: rec for rec in executions})
        return by_id[execution_id]

    resolved: dict[str, dict[str, Any]] = {}
    for spec in ROOT_SPECS:
        rid = spec["id"]
        ex_root = run("root_commit", rid, ["git", "rev-list", "--max-parents=0", C.CANONICAL_REF])
        ex_commit = run("resolve_canonical_ref", rid, ["git", "rev-parse", C.CANONICAL_REF])
        ex_tree = run("resolve_canonical_tree", rid, ["git", "rev-parse", f"{C.CANONICAL_REF}^{{tree}}"])
        by_id.clear()
        root_commit = C.single_line(C.unb64(record_of(ex_root)["stdout_b64"]))
        commit = C.single_line(C.unb64(record_of(ex_commit)["stdout_b64"]))
        tree = C.single_line(C.unb64(record_of(ex_tree)["stdout_b64"]))
        resolved[rid] = {
            "root_commit": root_commit,
            "resolved_commit": commit,
            "resolved_tree": tree,
            "execution_ids": {
                "root_commit": ex_root,
                "resolved_commit": ex_commit,
                "resolved_tree": ex_tree,
            },
        }

    components: list[dict[str, Any]] = []
    for spec in COMPONENT_SPECS:
        parent = spec["parent_root_id"]
        commit = resolved[parent]["resolved_commit"]
        ex_entries = run(
            "component_tracked_entries",
            parent,
            ["git", "ls-tree", "-r", "-z", "--name-only", commit, "--", spec["subpath"]],
        )
        ex_subtree = run(
            "component_subtree_object",
            parent,
            ["git", "rev-parse", f"{commit}:{spec['subpath']}"],
        )
        components.append(
            {
                "component_id": spec["id"],
                "execution_ids": {
                    "tracked_entries": ex_entries,
                    "subtree_object": ex_subtree,
                },
            }
        )

    hazard_commit = resolved[HAZARD_SPEC["observed_under_root_id"]]["resolved_commit"]
    ex_hazard = run(
        "hazard_path_membership",
        HAZARD_SPEC["observed_under_root_id"],
        ["git", "ls-tree", "-r", "-z", "--name-only", hazard_commit, "--", HAZARD_SPEC["subpath"]],
    )

    pending_root = PENDING_IMPORT_SPEC["consumer"]["root_id"]
    pending_commit = resolved[pending_root]["resolved_commit"]
    ex_pending = run(
        "pending_import_manifest_membership",
        pending_root,
        [
            "git", "ls-tree", "-r", "-z", "--name-only", pending_commit, "--",
            PENDING_IMPORT_SPEC["manifest_subpath"],
        ],
    )

    searches: list[dict[str, Any]] = []
    for spec in RECEIPT_SPECS:
        legs = []
        for rid in spec["root_ids"]:
            commit = resolved[rid]["resolved_commit"]
            ex = run(
                "search",
                rid,
                grep_argv(spec["query"], commit, spec["filters"]),
            )
            legs.append({"root_id": rid, "execution_id": ex})
        searches.append({"receipt_id": spec["receipt_id"], "legs": legs})

    bundle = {
        "schema_version": SCHEMA_VERSION,
        "bundle_kind": "roots_report_conformance_v1_2_capture",
        "captured": stamp,
        "generator": generator_bundle(),
        "generator_argv": ["generate.py", "capture"],
        "root_id_assignment_note": (
            "Root ids are operator-supplied questions; the host filesystem paths "
            "they were resolved from are deliberately NOT recorded. Repository "
            "identity is carried by the captured root commit, which is "
            "content-addressed and portable."
        ),
        "canonical_ref": C.CANONICAL_REF,
        "roots": resolved,
        "components": components,
        "hazard": {"hazard_id": HAZARD_SPEC["hazard_id"], "execution_id": ex_hazard},
        "pending_import": {
            "pending_id": PENDING_IMPORT_SPEC["pending_id"],
            "execution_id": ex_pending,
        },
        "searches": searches,
        "executions": executions,
    }
    bundle["bundle_digest"] = C.digest_obj(
        {k: v for k, v in bundle.items() if k != "bundle_digest"}
    )
    C.write_json(CAPTURE_PATH, bundle)
    print(f"captured {len(executions)} executions -> {C.repo_relative(CAPTURE_PATH, ROOT)}")
    for rec in executions:
        print(
            f"  {rec['execution_id']} {rec['purpose']:<34} root={rec['cwd_root_id']:<11} "
            f"exit={rec['exit_status']} stdout_bytes={rec['stdout_bytes']}"
        )
    return 0


def generator_bundle() -> dict[str, Any]:
    entries = []
    for name in GENERATOR_MODULES:
        path = GEN_DIR / name
        entries.append(
            {
                "path": C.repo_relative(path, ROOT),
                "sha256": C.sha256_file(path),
                "bytes": path.stat().st_size,
            }
        )
    return {
        "modules": entries,
        "bundle_sha256": C.digest_obj(entries),
    }


# ---------------------------------------------------------------------------
# emit phase (pure function of the capture bundle)
# ---------------------------------------------------------------------------

def build_registry(bundle: dict[str, Any]) -> dict[str, Any]:
    executions = {rec["execution_id"]: rec for rec in bundle["executions"]}
    roots = []
    for spec in ROOT_SPECS:
        rid = spec["id"]
        obs = bundle["roots"][rid]
        roots.append(
            {
                "id": rid,
                "role": spec["role"],
                "role_note": spec["role_note"],
                "canonical_ref": bundle["canonical_ref"],
                "root_commit": obs["root_commit"],
                "path_env": spec["path_env"],
                "observation": {
                    "resolved_commit": obs["resolved_commit"],
                    "resolved_tree": obs["resolved_tree"],
                    "captured_utc": bundle["captured"]["captured_utc"],
                    "execution_ids": obs["execution_ids"],
                },
            }
        )

    components = []
    for spec, cap in zip(COMPONENT_SPECS, bundle["components"]):
        entries_rec = executions[cap["execution_ids"]["tracked_entries"]]
        subtree_rec = executions[cap["execution_ids"]["subtree_object"]]
        if entries_rec["exit_status"] != 0 or subtree_rec["exit_status"] != 0:
            raise SystemExit(f"component capture for {spec['id']} did not succeed")
        parsed = C.parse_ls_tree_entries(C.unb64(entries_rec["stdout_b64"]))
        components.append(
            {
                "id": spec["id"],
                "parent_root_id": spec["parent_root_id"],
                "subpath": spec["subpath"],
                "role_note": spec["role_note"],
                "verified_at": {
                    "canonical_ref": bundle["canonical_ref"],
                    "resolved_commit": bundle["roots"][spec["parent_root_id"]]["resolved_commit"],
                    "tool_contract": parsed["tool_contract"],
                    "tracked_entry_count": parsed["tracked_entry_count"],
                    "subtree_object": C.single_line(C.unb64(subtree_rec["stdout_b64"])),
                    "execution_ids": cap["execution_ids"],
                },
            }
        )

    hazard_rec = executions[bundle["hazard"]["execution_id"]]
    hazard_parsed = C.parse_ls_tree_entries(C.unb64(hazard_rec["stdout_b64"]))
    hazard = dict(HAZARD_SPEC)
    hazard["evidence"] = {
        "canonical_ref": bundle["canonical_ref"],
        "resolved_commit": bundle["roots"][HAZARD_SPEC["observed_under_root_id"]]["resolved_commit"],
        "tool_contract": hazard_parsed["tool_contract"],
        "tracked_entry_count": hazard_parsed["tracked_entry_count"],
        "execution_id": bundle["hazard"]["execution_id"],
        "reading": (
            "tracked_entry_count == 0 means the directory is NOT part of the "
            "observed root's canonical tree; it is a filesystem neighbour only."
        ),
    }

    pending_rec = executions[bundle["pending_import"]["execution_id"]]
    pending_parsed = C.parse_ls_tree_entries(C.unb64(pending_rec["stdout_b64"]))
    pending = dict(PENDING_IMPORT_SPEC)
    pending["status"] = "pending" if pending_parsed["tracked_entry_count"] == 0 else "resolvable"
    pending["evidence"] = {
        "canonical_ref": bundle["canonical_ref"],
        "resolved_commit": bundle["roots"][PENDING_IMPORT_SPEC["consumer"]["root_id"]]["resolved_commit"],
        "tool_contract": pending_parsed["tool_contract"],
        "tracked_entry_count": pending_parsed["tracked_entry_count"],
        "execution_id": bundle["pending_import"]["execution_id"],
        "blocked_because": (
            "The declared manifest subpath resolves to zero tracked entries at "
            "the consumer root's canonical ref. Under constraint 1 no other ref "
            "may be cited as evidence, so the edge stays pending rather than "
            "borrowing a branch that happens to carry the file."
        ),
    }

    registry = {
        "schema_version": SCHEMA_VERSION,
        "registry_version": SCHEMA_VERSION,
        "generated_by": {
            "generator": bundle["generator"],
            "capture_bundle": {
                "path": C.repo_relative(CAPTURE_PATH, ROOT),
                "bundle_digest": bundle["bundle_digest"],
            },
            "timestamp_source": bundle["captured"]["source"],
            "hand_authored_fields": [
                "roots[*].id", "roots[*].role", "roots[*].role_note",
                "roots[*].path_env", "components[*].id",
                "components[*].parent_root_id", "components[*].subpath",
                "components[*].role_note", "checkout_hazards[*].why",
                "pending_import[*].summary",
            ],
            "captured_fields_note": (
                "Every commit, tree, subtree object and count in this document "
                "was derived from raw captured process output; none was typed."
            ),
        },
        "operating_law": (
            "Exploration may happen anywhere. A scientific decision happens in "
            "the court root. Runtime truth crosses into the court only by receipt."
        ),
        "canonical_ref_policy": {
            "constraint": "canonical-refs-only",
            "statement": (
                "Each sovereign root declares exactly ONE fully qualified "
                "canonical ref. There is no ref-domain enum, no all-refs mode, "
                "no branch-union mode and no worktree-union mode in v1.2. A "
                "search or observation that resolves anything other than the "
                "declared canonical ref of the named root is not evidence about "
                "that root."
            ),
            "canonical_ref": bundle["canonical_ref"],
        },
        "pin_semantics": (
            "observation.resolved_commit is a PIN taken at capture time, not a "
            "currency claim. The design cohort that produced this registry is "
            "NOT an ancestor of the court's canonical ref at pin time; it lives "
            "on its packet branch until lawfully merged."
        ),
        "roots": roots,
        "components": components,
        "consumes": [],
        "pending_import": [pending],
        "checkout_hazards": [hazard],
    }
    registry["registry_digest"] = C.digest_obj(
        {k: v for k, v in registry.items() if k != "registry_digest"}
    )
    return registry


def build_receipt(
    spec: dict[str, Any],
    bundle: dict[str, Any],
    registry: dict[str, Any],
    registry_file: dict[str, Any],
) -> dict[str, Any]:
    executions = {rec["execution_id"]: rec for rec in bundle["executions"]}
    capture_search = next(s for s in bundle["searches"] if s["receipt_id"] == spec["receipt_id"])
    roots_by_id = {r["id"]: r for r in registry["roots"]}

    legs = []
    for leg in capture_search["legs"]:
        rid = leg["root_id"]
        rec = executions[leg["execution_id"]]
        commit = roots_by_id[rid]["observation"]["resolved_commit"]
        if rec["exit_status"] > 1:
            raise SystemExit(f"search execution {rec['execution_id']} failed: exit {rec['exit_status']}")
        parsed = C.parse_git_grep_counts(commit, C.unb64(rec["stdout_b64"]))
        if not C.grep_outcome_ok(rec["exit_status"], parsed["matching_file_count"]):
            raise SystemExit(f"outcome mapping violated by real capture {rec['execution_id']}")
        legs.append(
            {
                "root_id": rid,
                "canonical_ref": roots_by_id[rid]["canonical_ref"],
                "root_commit": roots_by_id[rid]["root_commit"],
                "resolved_commit": commit,
                "resolved_tree": roots_by_id[rid]["observation"]["resolved_tree"],
                "filters": {
                    "pathspec_include": list(spec["filters"]["pathspec_include"]),
                    "pathspec_exclude": list(spec["filters"]["pathspec_exclude"]),
                },
                "argv_query_index": 8,
                "execution": rec,
                "derived": {
                    "tool_contract": parsed["tool_contract"],
                    "matching_file_count": parsed["matching_file_count"],
                    "matching_line_count": parsed["matching_line_count"],
                    "results": parsed["results"],
                },
            }
        )

    total_files = sum(leg["derived"]["matching_file_count"] for leg in legs)
    if total_files > 0:
        claim_type = "present"
    elif spec["scope_kind"] == "program_wide":
        claim_type = "program_wide_absence"
    else:
        claim_type = "root_scoped_absence"

    query_bytes = spec["query"].encode("utf-8")
    receipt = {
        "schema_version": SCHEMA_VERSION,
        "receipt_id": spec["receipt_id"],
        "note": spec["note"],
        "generated_by": {
            "generator": bundle["generator"],
            "capture_bundle": {
                "path": C.repo_relative(CAPTURE_PATH, ROOT),
                "bundle_digest": bundle["bundle_digest"],
            },
            "timestamp_source": bundle["captured"]["source"],
        },
        "registry": registry_file,
        "tool_contract": C.GIT_GREP_CONTRACT,
        "query": {
            "text": spec["query"],
            "bytes_b64": C.b64(query_bytes),
            "bytes": len(query_bytes),
            "sha256": C.sha256_bytes(query_bytes),
        },
        "scope": {"kind": spec["scope_kind"], "root_ids": list(spec["root_ids"])},
        "roots_searched": legs,
        "conclusion": {
            "claim_type": claim_type,
            "total_matching_file_count": total_files,
            "total_matching_line_count": sum(
                leg["derived"]["matching_line_count"] for leg in legs
            ),
        },
    }
    receipt["receipt_digest"] = C.digest_obj(
        {k: v for k, v in receipt.items() if k != "receipt_digest"}
    )
    return receipt


SCHEMA_FOR_KIND = {
    "search_receipt_v1_2": "search_receipt_v1_2.schema.json",
    "report_binding_v1_2": "report_binding_v1_2.schema.json",
}


def document_schema(document_kind: str) -> dict[str, Any]:
    raw = C.read_json(SCHEMA_DIR / SCHEMA_FOR_KIND[document_kind])
    return {
        "$schema": raw["$schema"],
        "$ref": "#/$defs/document",
        "$defs": raw["$defs"],
    }


def validator_identity() -> dict[str, str]:
    import importlib.metadata as _md

    return {
        "implementation": "python-jsonschema",
        "version": _md.version("jsonschema"),
        "dialect": "https://json-schema.org/draft/2020-12/schema",
        "validator_class": "Draft202012Validator",
    }


def observed_schema_verdict(document: dict[str, Any], document_kind: str) -> str:
    from jsonschema import Draft202012Validator

    validator = Draft202012Validator(document_schema(document_kind))
    return "reject" if list(validator.iter_errors(document)) else "accept"


def envelope(
    fixture_id: str,
    role: str,
    expected_verdict: str,
    document: dict[str, Any],
    document_kind: str,
    bundle: dict[str, Any],
    *,
    parent: dict[str, Any] | None = None,
    fault: dict[str, Any] | None = None,
    detectors: list[str] | None = None,
    note: str = "",
) -> dict[str, Any]:
    schema_path = SCHEMA_DIR / SCHEMA_FOR_KIND[document_kind]
    fixture: dict[str, Any] = {
        "fixture_id": fixture_id,
        "document_kind": document_kind,
        "role": role,
        "expected_verdict": expected_verdict,
        "schema_verdict": observed_schema_verdict(document, document_kind),
        "schema_binding": {
            "path": C.repo_relative(schema_path, ROOT),
            "sha256": C.sha256_file(schema_path),
            "pointer": "#/$defs/document",
            "validator": validator_identity(),
        },
        "expected_detectors": list(detectors or []),
        "note": note,
        "provenance": {
            "generator": bundle["generator"],
            "generator_argv": ["generate.py", "emit"],
            "capture_bundle": {
                "path": C.repo_relative(CAPTURE_PATH, ROOT),
                "bundle_digest": bundle["bundle_digest"],
            },
            "timestamp_source": bundle["captured"]["source"],
            "captured_utc": bundle["captured"]["captured_utc"],
        },
    }
    if parent is not None:
        fixture["parent_control"] = parent
    if fault is not None:
        fixture["fault"] = fault
    return {"fixture": fixture, "document": document}


def build_report_binding(
    registry: dict[str, Any],
    registry_file: dict[str, Any],
    receipt_files: list[dict[str, Any]],
    receipts: list[dict[str, Any]],
    report_bytes: bytes,
    slot_manifest: dict[str, Any],
    report_file: dict[str, Any],
    slots_file: dict[str, Any],
) -> dict[str, Any]:
    """Bind every governed slot in the report to its typed source location."""
    sources = [dict(registry_file, source_id="REGISTRY", document_root_pointer="")]
    for receipt, ref in zip(receipts, receipt_files):
        sources.append(dict(ref, source_id=receipt["receipt_id"], document_root_pointer="/document"))
    source_docs = {"REGISTRY": registry}
    for receipt in receipts:
        source_docs[receipt["receipt_id"]] = {"document": receipt}

    pointer_of: dict[str, tuple[str, str]] = {}
    for index, root in enumerate(registry["roots"]):
        rid = root["id"]
        pointer_of[f"root:{rid}:canonical_ref"] = ("REGISTRY", f"/roots/{index}/canonical_ref")
        pointer_of[f"root:{rid}:root_commit"] = ("REGISTRY", f"/roots/{index}/root_commit")
        pointer_of[f"root:{rid}:resolved_commit"] = ("REGISTRY", f"/roots/{index}/observation/resolved_commit")
        pointer_of[f"root:{rid}:resolved_tree"] = ("REGISTRY", f"/roots/{index}/observation/resolved_tree")
    for index, component in enumerate(registry["components"]):
        cid = component["id"]
        pointer_of[f"component:{cid}:tracked_entry_count"] = (
            "REGISTRY", f"/components/{index}/verified_at/tracked_entry_count"
        )
        pointer_of[f"component:{cid}:subtree_object"] = (
            "REGISTRY", f"/components/{index}/verified_at/subtree_object"
        )
    for receipt in receipts:
        rid = receipt["receipt_id"]
        for leg_index, leg in enumerate(receipt["roots_searched"]):
            root_id = leg["root_id"]
            pointer_of[f"search:{rid}:{root_id}:matching_file_count"] = (
                rid, f"/document/roots_searched/{leg_index}/derived/matching_file_count"
            )
            pointer_of[f"search:{rid}:{root_id}:matching_line_count"] = (
                rid, f"/document/roots_searched/{leg_index}/derived/matching_line_count"
            )
            pointer_of[f"search:{rid}:{root_id}:exit_status"] = (
                rid, f"/document/roots_searched/{leg_index}/execution/exit_status"
            )
        pointer_of[f"search:{rid}:conclusion"] = (rid, "/document/conclusion/claim_type")

    bindings = []
    for slot in slot_manifest["slots"]:
        key = slot["slot_key"]
        source_id, pointer = pointer_of[key]
        value = C.json_pointer(source_docs[source_id], pointer)
        rendered = C.render_value(value, slot["value_renderer"])
        span = report_bytes[slot["byte_offset"]: slot["byte_offset"] + slot["byte_length"]]
        if span != rendered:
            raise SystemExit(f"renderer/slot disagreement at {key}")
        bindings.append(
            {
                "slot_key": key,
                "slot_role": slot["slot_role"],
                "source_id": source_id,
                "json_pointer": pointer,
                "selected_value": value,
                "value_type": C.value_type_of(value),
                "value_renderer": slot["value_renderer"],
                "rendered_b64": C.b64(rendered),
                "rendered_bytes": len(rendered),
                "rendered_sha256": C.sha256_bytes(rendered),
                "span": {
                    "byte_offset": slot["byte_offset"],
                    "byte_length": slot["byte_length"],
                },
                "span_b64": C.b64(span),
                "span_sha256": C.sha256_bytes(span),
            }
        )

    document = {
        "schema_version": SCHEMA_VERSION,
        "binding_id": "RB-C1",
        "report": dict(
            report_file,
            renderer={
                "renderer_id": R.RENDERER_ID,
                "template_id": R.TEMPLATE_ID,
                "module_path": C.repo_relative(GEN_DIR / "renderer.py", ROOT),
                "module_sha256": C.sha256_file(GEN_DIR / "renderer.py"),
            },
            slot_manifest=slots_file,
        ),
        "sources": sources,
        "bindings": bindings,
        "governed_slot_coverage": {
            "slots_in_manifest": len(slot_manifest["slots"]),
            "slots_bound": len(bindings),
            "rule": (
                "Every slot emitted by the renderer is governed and must be "
                "bound. An ungoverned printed value is not a v1.2 report."
            ),
        },
    }
    document["binding_digest"] = C.digest_obj(
        {k: v for k, v in document.items() if k != "binding_digest"}
    )
    return document


def reseal_receipt(document: dict[str, Any]) -> None:
    for leg in document.get("roots_searched", []):
        leg["execution"]["execution_digest"] = C.execution_digest(leg["execution"])
    document["receipt_digest"] = C.digest_obj(
        {k: v for k, v in document.items() if k != "receipt_digest"}
    )


def reseal_binding(document: dict[str, Any]) -> None:
    document["binding_digest"] = C.digest_obj(
        {k: v for k, v in document.items() if k != "binding_digest"}
    )


def file_ref(path: Path) -> dict[str, Any]:
    return {
        "path": C.repo_relative(path, ROOT),
        "sha256": C.sha256_file(path),
        "bytes": path.stat().st_size,
    }


def flip_hex(text: str) -> str:
    """Deterministic single-character corruption of a hex digest."""
    first = text[0]
    return ("1" if first == "0" else "0") + text[1:]


def cmd_emit(args: argparse.Namespace) -> int:
    bundle = C.read_json(CAPTURE_PATH)
    for path in (CONTROL_DIR, MUTATION_DIR, REPORT_DIR):
        if path.exists():
            for child in sorted(path.glob("*")):
                child.unlink()

    registry = build_registry(bundle)
    C.write_json(REGISTRY_PATH, registry)
    registry_file = file_ref(REGISTRY_PATH)

    import copy

    receipts: list[dict[str, Any]] = []
    control_files: list[dict[str, Any]] = []
    control_envelopes: dict[str, dict[str, Any]] = {}
    for spec in RECEIPT_SPECS:
        receipt = build_receipt(spec, bundle, registry, registry_file)
        receipts.append(receipt)
        env = envelope(
            spec["fixture_id"], "positive_control", "accept", receipt,
            "search_receipt_v1_2", bundle,
            detectors=[],
            note=spec["note"],
        )
        path = CONTROL_DIR / f"{spec['fixture_id']}.json"
        C.write_json(path, env)
        control_files.append(file_ref(path))
        control_envelopes[spec["fixture_id"]] = env

    report_bytes, slot_manifest = R.render_report(registry, receipts)
    report_path = REPORT_DIR / "roots_report.md"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_bytes(report_bytes)
    slots_path = REPORT_DIR / "roots_report_slots.json"
    C.write_json(slots_path, slot_manifest)

    binding = build_report_binding(
        registry, registry_file, control_files, receipts,
        report_bytes, slot_manifest, file_ref(report_path), file_ref(slots_path),
    )
    binding_env = envelope(
        "RB_C1_roots_report_bindings", "positive_control", "accept", binding,
        "report_binding_v1_2", bundle,
        note=(
            "Every governed slot of the generated roots report, bound to its "
            "typed source location. Constraint 6 is asserted for each binding at "
            "emit time and re-asserted independently by verify.py."
        ),
    )
    binding_path = CONTROL_DIR / "RB_C1_roots_report_bindings.json"
    C.write_json(binding_path, binding_env)

    controls_on_disk = {
        spec["fixture_id"]: CONTROL_DIR / f"{spec['fixture_id']}.json"
        for spec in RECEIPT_SPECS
    }
    controls_on_disk["RB_C1_roots_report_bindings"] = binding_path

    def parent_ref(fixture_id: str) -> dict[str, Any]:
        path = controls_on_disk[fixture_id]
        return {
            "fixture_id": fixture_id,
            "path": C.repo_relative(path, ROOT),
            "sha256": C.sha256_file(path),
        }

    def control_doc(fixture_id: str) -> dict[str, Any]:
        return copy.deepcopy(C.read_json(controls_on_disk[fixture_id])["document"])

    mutations: list[tuple[str, dict[str, Any]]] = []

    def add(
        fixture_id: str,
        parent_id: str,
        document: dict[str, Any],
        document_kind: str,
        fault: dict[str, Any],
        detectors: list[str],
        note: str,
    ) -> None:
        env = envelope(
            fixture_id, "adversarial_mutation", "reject", document, document_kind,
            bundle, parent=parent_ref(parent_id), fault=fault,
            detectors=detectors, note=note,
        )
        path = MUTATION_DIR / f"{fixture_id}.json"
        C.write_json(path, env)
        mutations.append((fixture_id, env))

    # --- SR_M01: the exact v1.1 fabrication, digest NOT resealed ------------
    doc = control_doc("SR_C1_program_wide_present")
    pointer = "/roots_searched/0/derived/matching_file_count"
    before = C.set_json_pointer(doc, pointer, 0)
    add(
        "SR_M01_fabricated_result_count", "SR_C1_program_wide_present", doc,
        "search_receipt_v1_2",
        {
            "operator": "set_scalar",
            "json_pointer": pointer,
            "from": before,
            "to": 0,
            "fault_class": "fabricated_result_count",
            "digest_resealed": False,
        },
        ["VO-6", "VO-8", "VO-10"],
        (
            "The v1.1 failure verbatim: a certified result_count of 0 for a query "
            "that really matched. Here the count is a derived field over preserved "
            "raw stdout, so the forgery breaks the receipt digest AND contradicts "
            "the bytes it claims to summarise."
        ),
    )

    # --- SR_M02: same forgery, fully resealed ------------------------------
    doc = control_doc("SR_C1_program_wide_present")
    before = C.set_json_pointer(doc, pointer, 0)
    C.set_json_pointer(doc, "/roots_searched/0/derived/matching_line_count", 0)
    C.set_json_pointer(doc, "/roots_searched/0/derived/results", [])
    C.set_json_pointer(doc, "/roots_searched/0/execution/exit_status", 1)
    C.set_json_pointer(doc, "/conclusion/total_matching_file_count", 0)
    C.set_json_pointer(doc, "/conclusion/total_matching_line_count", 0)
    C.set_json_pointer(doc, "/conclusion/claim_type", "program_wide_absence")
    reseal_receipt(doc)
    add(
        "SR_M02_fabricated_count_resealed", "SR_C1_program_wide_present", doc,
        "search_receipt_v1_2",
        {
            "operator": "set_scalar_and_reseal",
            "json_pointer": pointer,
            "from": before,
            "to": 0,
            "fault_class": "fabricated_result_count",
            "digest_resealed": True,
            "coherence_repairs": [
                "/roots_searched/0/derived/matching_line_count",
                "/roots_searched/0/derived/results",
                "/roots_searched/0/execution/exit_status",
                "/conclusion/total_matching_file_count",
                "/conclusion/total_matching_line_count",
                "/conclusion/claim_type",
            ],
        },
        ["VO-8"],
        (
            "The strongest form of the v1.1 forgery: every internal cross-check "
            "repaired, every digest resealed, and the pinned schema ACCEPTS it. "
            "The only thing that betrays it is the raw stdout the record still "
            "carries, which parses to 13 matching files under the declared tool "
            "contract. This fixture is the reason constraint 3 requires the raw "
            "bytes and not merely a signed summary of them."
        ),
    )

    # --- SR_M03: partial scope, intra-document inconsistency ---------------
    doc = control_doc("SR_C2_program_wide_absence")
    removed = C.del_json_pointer(doc, "/roots_searched/1")
    reseal_receipt(doc)
    add(
        "SR_M03_dropped_searched_root", "SR_C2_program_wide_absence", doc,
        "search_receipt_v1_2",
        {
            "operator": "delete_array_item",
            "json_pointer": "/roots_searched/1",
            "removed_root_id": removed["root_id"],
            "fault_class": "partial_scope_claiming_program_wide",
            "digest_resealed": True,
        },
        ["VO-2", "VO-1"],
        (
            "A program-wide absence with one root silently unsearched, while "
            "scope.root_ids still names both. Rejected without reading the "
            "registry, by intra-document set equality."
        ),
    )

    # --- SR_M04: partial scope, self-consistent, needs the registry --------
    doc = control_doc("SR_C2_program_wide_absence")
    removed = C.del_json_pointer(doc, "/roots_searched/1")
    doc["scope"]["root_ids"] = [leg["root_id"] for leg in doc["roots_searched"]]
    reseal_receipt(doc)
    add(
        "SR_M04_shrunk_declared_universe", "SR_C2_program_wide_absence", doc,
        "search_receipt_v1_2",
        {
            "operator": "delete_array_item_and_shrink_scope",
            "json_pointer": "/roots_searched/1",
            "removed_root_id": removed["root_id"],
            "fault_class": "partial_scope_claiming_program_wide",
            "digest_resealed": True,
        },
        ["VO-1"],
        (
            "The v1.0 FATAL bypass in its irreducible form: a receipt that is "
            "schema-valid, internally consistent and fully resealed, and still "
            "claims the program while covering one of two sovereign roots. NO "
            "SCHEMA CAN REJECT THIS. Only VO-1 -- comparing the searched set to "
            "the sovereign-root set read out of the bound registry bytes -- can."
        ),
    )

    # --- SR_M05: non-canonical ref -----------------------------------------
    doc = control_doc("SR_C1_program_wide_present")
    before = C.set_json_pointer(doc, "/roots_searched/0/canonical_ref", "refs/heads/not-main")
    reseal_receipt(doc)
    add(
        "SR_M05_noncanonical_ref", "SR_C1_program_wide_present", doc,
        "search_receipt_v1_2",
        {
            "operator": "set_scalar_and_reseal",
            "json_pointer": "/roots_searched/0/canonical_ref",
            "from": before,
            "to": "refs/heads/not-main",
            "fault_class": "noncanonical_ref",
            "digest_resealed": True,
        },
        ["VO-3"],
        (
            "Constraint 1 has no ref-domain enum to hide behind: the only "
            "admissible ref for a root is the one the registry declares."
        ),
    )

    # --- SR_M06: resolved commit is a real commit but not the ref tip ------
    doc = control_doc("SR_C1_program_wide_present")
    substitute = doc["roots_searched"][0]["root_commit"]
    before = C.set_json_pointer(doc, "/roots_searched/0/resolved_commit", substitute)
    reseal_receipt(doc)
    add(
        "SR_M06_resolved_commit_not_ref_tip", "SR_C1_program_wide_present", doc,
        "search_receipt_v1_2",
        {
            "operator": "set_scalar_and_reseal",
            "json_pointer": "/roots_searched/0/resolved_commit",
            "from": before,
            "to": substitute,
            "substitute_source": "/roots_searched/0/root_commit (a real captured commit)",
            "fault_class": "ref_tip_substitution",
            "digest_resealed": True,
        },
        ["VO-4", "VO-8"],
        (
            "A syntactically perfect, genuinely existing commit that is not what "
            "the canonical ref resolves to. Caught by re-resolution, and again by "
            "the raw stdout whose every record is prefixed with the real commit."
        ),
    )

    # --- SR_M07: exit status contradicts the outcome mapping ---------------
    doc = control_doc("SR_C1_program_wide_present")
    before = C.set_json_pointer(doc, "/roots_searched/1/execution/exit_status", 0)
    reseal_receipt(doc)
    add(
        "SR_M07_exit_status_outcome_contradiction", "SR_C1_program_wide_present", doc,
        "search_receipt_v1_2",
        {
            "operator": "set_scalar_and_reseal",
            "json_pointer": "/roots_searched/1/execution/exit_status",
            "from": before,
            "to": 0,
            "fault_class": "outcome_mapping_violation",
            "digest_resealed": True,
        },
        ["VO-10"],
        "Caught by the pinned schema alone: a per-leg conditional ties exit status to the count.",
    )

    # --- SR_M08: raw-output digest broken ----------------------------------
    doc = control_doc("SR_C1_program_wide_present")
    current = C.json_pointer(doc, "/roots_searched/0/execution/stdout_sha256")
    before = C.set_json_pointer(doc, "/roots_searched/0/execution/stdout_sha256", flip_hex(current))
    add(
        "SR_M08_stdout_digest_broken", "SR_C1_program_wide_present", doc,
        "search_receipt_v1_2",
        {
            "operator": "flip_first_hex_character",
            "json_pointer": "/roots_searched/0/execution/stdout_sha256",
            "from": before,
            "to": flip_hex(current),
            "fault_class": "raw_output_digest_broken",
            "digest_resealed": False,
        },
        ["VO-5", "VO-6", "VO-7"],
        "The preserved raw bytes and their declared digest must agree, and the execution digest covers both.",
    )

    # --- SR_M09: argv no longer carries the declared query -----------------
    doc = control_doc("SR_C1_program_wide_present")
    argv_pointer = "/roots_searched/0/execution/argv/8"
    before = C.set_json_pointer(doc, argv_pointer, QUERY_ABSENT)
    leg = doc["roots_searched"][0]["execution"]
    leg["argv_sha256"] = C.argv_digest(leg["argv"])
    reseal_receipt(doc)
    add(
        "SR_M09_argv_query_divergence", "SR_C1_program_wide_present", doc,
        "search_receipt_v1_2",
        {
            "operator": "set_scalar_and_reseal",
            "json_pointer": argv_pointer,
            "from": before,
            "to": QUERY_ABSENT,
            "fault_class": "argv_query_divergence",
            "digest_resealed": True,
        },
        ["VO-9"],
        (
            "The receipt claims one query and the argv it says it ran carries "
            "another. Constraint 5 binds argv and query together precisely so "
            "this cannot be an editing accident."
        ),
    )

    # --- SR_M10: root-scoped conclusion promoted to program-wide ----------
    doc = control_doc("SR_C3_root_scoped_absence")
    before = C.set_json_pointer(doc, "/conclusion/claim_type", "program_wide_absence")
    reseal_receipt(doc)
    add(
        "SR_M10_scope_upgraded", "SR_C3_root_scoped_absence", doc,
        "search_receipt_v1_2",
        {
            "operator": "set_scalar_and_reseal",
            "json_pointer": "/conclusion/claim_type",
            "from": before,
            "to": "program_wide_absence",
            "fault_class": "scope_promotion",
            "digest_resealed": True,
        },
        ["VO-11", "VO-1"],
        (
            "A true statement about one root promoted to a false statement about "
            "the program. Caught by the pinned schema (claim type vs scope kind) "
            "and again by VO-1."
        ),
    )

    # --- SR_M11: filters dropped while argv keeps them ---------------------
    doc = control_doc("SR_C4_filtered_root_scoped")
    before = C.set_json_pointer(doc, "/roots_searched/0/filters/pathspec_exclude", [])
    reseal_receipt(doc)
    add(
        "SR_M11_filters_dropped", "SR_C4_filtered_root_scoped", doc,
        "search_receipt_v1_2",
        {
            "operator": "set_scalar_and_reseal",
            "json_pointer": "/roots_searched/0/filters/pathspec_exclude",
            "from": before,
            "to": [],
            "fault_class": "filter_erasure",
            "digest_resealed": True,
        },
        ["VO-9"],
        "A narrowed search re-presented as a broader one; the bound argv still carries the exclusion.",
    )

    # --- report-binding adversaries ---------------------------------------
    def binding_index(document: dict[str, Any], slot_key: str) -> int:
        for index, item in enumerate(document["bindings"]):
            if item["slot_key"] == slot_key:
                return index
        raise KeyError(slot_key)

    comp_a = f"component:{COMPONENT_SPECS[0]['id']}:tracked_entry_count"
    comp_b = f"component:{COMPONENT_SPECS[1]['id']}:tracked_entry_count"

    # --- RB_M01: the exact v1.1 B_C4 fault ---------------------------------
    doc = control_doc("RB_C1_roots_report_bindings")
    i_a = binding_index(doc, comp_a)
    i_b = binding_index(doc, comp_b)
    before = dict(doc["bindings"][i_a]["span"])
    doc["bindings"][i_a]["span"] = dict(doc["bindings"][i_b]["span"])
    doc["bindings"][i_a]["span_b64"] = doc["bindings"][i_b]["span_b64"]
    doc["bindings"][i_a]["span_sha256"] = doc["bindings"][i_b]["span_sha256"]
    reseal_binding(doc)
    add(
        "RB_M01_span_points_at_sibling_slot", "RB_C1_roots_report_bindings", doc,
        "report_binding_v1_2",
        {
            "operator": "replace_span_with_sibling_span",
            "json_pointer": f"/bindings/{i_a}/span",
            "from": before,
            "to": dict(doc["bindings"][i_b]["span"]),
            "sibling_slot_key": comp_b,
            "fault_class": "bound_value_not_printed_in_its_slot",
            "digest_resealed": True,
        },
        ["VO-13", "VO-16"],
        (
            "The v1.1 B_C4 failure verbatim: the binding authenticates one "
            "component's entry count while the report span it points at prints "
            "the OTHER component's number. Constraint 6 rejects it on raw byte "
            "inequality; VO-13 rejects it again on slot-manifest disagreement."
        ),
    )

    # --- RB_M02: the value swapped, the span untouched ---------------------
    doc = control_doc("RB_C1_roots_report_bindings")
    i_a = binding_index(doc, comp_a)
    i_b = binding_index(doc, comp_b)
    other_value = doc["bindings"][i_b]["selected_value"]
    before = doc["bindings"][i_a]["selected_value"]
    doc["bindings"][i_a]["selected_value"] = other_value
    doc["bindings"][i_a]["rendered_b64"] = doc["bindings"][i_b]["rendered_b64"]
    doc["bindings"][i_a]["rendered_bytes"] = doc["bindings"][i_b]["rendered_bytes"]
    doc["bindings"][i_a]["rendered_sha256"] = doc["bindings"][i_b]["rendered_sha256"]
    reseal_binding(doc)
    add(
        "RB_M02_bound_value_replaced", "RB_C1_roots_report_bindings", doc,
        "report_binding_v1_2",
        {
            "operator": "set_scalar_and_reseal",
            "json_pointer": f"/bindings/{i_a}/selected_value",
            "from": before,
            "to": other_value,
            "fault_class": "selected_value_not_from_source",
            "digest_resealed": True,
        },
        ["VO-14", "VO-16"],
        "The mirror image of RB_M01: same span, wrong value. Pointer re-resolution and span equality both reject.",
    )

    # --- RB_M03: identical bytes, wrong slot -------------------------------
    doc = control_doc("RB_C1_roots_report_bindings")
    key_a = f"root:{ROOT_SPECS[0]['id']}:canonical_ref"
    key_b = f"root:{ROOT_SPECS[1]['id']}:canonical_ref"
    i_a = binding_index(doc, key_a)
    before = doc["bindings"][i_a]["slot_key"]
    doc["bindings"][i_a]["slot_key"] = key_b
    reseal_binding(doc)
    add(
        "RB_M03_slot_key_swapped_identical_bytes", "RB_C1_roots_report_bindings", doc,
        "report_binding_v1_2",
        {
            "operator": "set_scalar_and_reseal",
            "json_pointer": f"/bindings/{i_a}/slot_key",
            "from": before,
            "to": key_b,
            "fault_class": "right_bytes_wrong_slot",
            "digest_resealed": True,
        },
        ["VO-13"],
        (
            "THE HONEST LIMIT OF CONSTRAINT 6, made into a committed adversary: "
            "both roots declare the same canonical ref, so the bytes match and "
            "exact span equality PASSES. Only the typed slot manifest -- whose "
            "offset for the named slot differs from the binding's span -- rejects "
            "it. This is why v1.2 requires a slot manifest and does not claim "
            "byte equality is sufficient."
        ),
    )

    # --- RB_M04: pointer aimed at an intermediate object -------------------
    doc = control_doc("RB_C1_roots_report_bindings")
    i_a = binding_index(doc, comp_a)
    before = doc["bindings"][i_a]["json_pointer"]
    intermediate = before.rsplit("/", 1)[0]
    doc["bindings"][i_a]["json_pointer"] = intermediate
    doc["bindings"][i_a]["value_type"] = "object"
    reseal_binding(doc)
    add(
        "RB_M04_pointer_to_intermediate", "RB_C1_roots_report_bindings", doc,
        "report_binding_v1_2",
        {
            "operator": "set_scalar_and_reseal",
            "json_pointer": f"/bindings/{i_a}/json_pointer",
            "from": before,
            "to": intermediate,
            "fault_class": "intermediate_or_wrong_role_selection",
            "digest_resealed": True,
        },
        ["VO-17", "VO-14"],
        "A typed slot may only select a leaf scalar; selecting the enclosing object is not a value.",
    )

    # --- RB_M05: report identity broken ------------------------------------
    doc = control_doc("RB_C1_roots_report_bindings")
    current = doc["report"]["sha256"]
    doc["report"]["sha256"] = flip_hex(current)
    add(
        "RB_M05_report_digest_broken", "RB_C1_roots_report_bindings", doc,
        "report_binding_v1_2",
        {
            "operator": "flip_first_hex_character",
            "json_pointer": "/report/sha256",
            "from": current,
            "to": flip_hex(current),
            "fault_class": "report_identity_broken",
            "digest_resealed": False,
        },
        ["VO-12", "VO-18"],
        "A binding is evidence about exactly one report byte string.",
    )

    index = {
        "schema_version": SCHEMA_VERSION,
        "cohort": "roots_report_conformance_v1_2",
        "generated_by": {
            "generator": bundle["generator"],
            "capture_bundle": {
                "path": C.repo_relative(CAPTURE_PATH, ROOT),
                "bundle_digest": bundle["bundle_digest"],
            },
            "timestamp_source": bundle["captured"]["source"],
        },
        "validator_contract": {
            "implementation": "python-jsonschema",
            "dialect": "https://json-schema.org/draft/2020-12/schema",
            "validator_class": "Draft202012Validator",
        },
        "obligations": OBLIGATIONS,
        "schema_closed_obligations": SCHEMA_CLOSED,
        "fixtures": [],
    }
    for fixture_id, env in [
        (spec["fixture_id"], control_envelopes[spec["fixture_id"]]) for spec in RECEIPT_SPECS
    ] + [("RB_C1_roots_report_bindings", binding_env)] + mutations:
        directory = CONTROL_DIR if env["fixture"]["role"] == "positive_control" else MUTATION_DIR
        path = directory / f"{fixture_id}.json"
        entry = {
            "fixture_id": fixture_id,
            "path": C.repo_relative(path, ROOT),
            "sha256": C.sha256_file(path),
            "bytes": path.stat().st_size,
            "document_kind": env["fixture"]["document_kind"],
            "role": env["fixture"]["role"],
            "expected_verdict": env["fixture"]["expected_verdict"],
            "expected_detectors": env["fixture"]["expected_detectors"],
        }
        if "fault" in env["fixture"]:
            entry["fault_class"] = env["fixture"]["fault"]["fault_class"]
            entry["parent_control"] = env["fixture"]["parent_control"]["fixture_id"]
        index["fixtures"].append(entry)
    index["fixture_count"] = len(index["fixtures"])
    C.write_json(INDEX_PATH, index)

    print(f"registry   -> {C.repo_relative(REGISTRY_PATH, ROOT)}")
    print(f"report     -> {C.repo_relative(report_path, ROOT)} ({len(report_bytes)} bytes, "
          f"{len(slot_manifest['slots'])} typed slots)")
    print(f"controls   -> {len(RECEIPT_SPECS) + 1}")
    print(f"mutations  -> {len(mutations)}")
    print(f"index      -> {C.repo_relative(INDEX_PATH, ROOT)} ({index['fixture_count']} fixtures)")
    return 0


# ---------------------------------------------------------------------------
# manifest phase
# ---------------------------------------------------------------------------

def git_blob_id(path: Path) -> str:
    proc = subprocess.run(
        ["git", "hash-object", "-t", "blob", "--", str(path)],
        cwd=str(ROOT), capture_output=True, text=True, check=True,
    )
    return proc.stdout.strip()


def manifest_entry(path: Path, role: str) -> dict[str, Any]:
    return {
        "path": C.repo_relative(path, ROOT),
        "role": role,
        "bytes": path.stat().st_size,
        "sha256": C.sha256_file(path),
        "git_blob": git_blob_id(path),
    }


def cmd_manifest(args: argparse.Namespace) -> int:
    bundle = C.read_json(CAPTURE_PATH)
    index = C.read_json(INDEX_PATH)

    inputs: list[dict[str, Any]] = []
    inputs.append(manifest_entry(PREREG_PATH, "preregistration"))
    inputs.append(manifest_entry(REGISTRY_PATH, "versioned_registry"))
    for name in SCHEMA_FILES:
        inputs.append(manifest_entry(SCHEMA_DIR / name, "schema"))
    for name in GENERATOR_MODULES:
        inputs.append(manifest_entry(GEN_DIR / name, "generator_module"))
    inputs.append(manifest_entry(GEN_DIR / "verify.py", "verifier_module"))
    inputs.append(manifest_entry(GEN_DIR / "README.md", "generator_readme"))
    inputs.append(manifest_entry(CAPTURE_PATH, "capture_bundle"))
    inputs.append(manifest_entry(REPORT_DIR / "roots_report.md", "generated_report"))
    inputs.append(manifest_entry(REPORT_DIR / "roots_report_slots.json", "report_slot_manifest"))
    inputs.append(manifest_entry(INDEX_PATH, "fixture_index"))
    for entry in index["fixtures"]:
        role = "positive_control" if entry["role"] == "positive_control" else "adversarial_fixture"
        inputs.append(manifest_entry(ROOT / entry["path"], role))

    tool = bundle["executions"][0]["tool"]
    toolchain = [
        {
            "tool": "git",
            "version_stdout": tool["version_stdout"],
            "version_stdout_sha256": tool["version_stdout_sha256"],
            "executable_sha256": tool["executable_sha256"],
            "binding_scope": tool["executable_binding_scope"],
        },
        {
            "tool": "python",
            "version_stdout": sys.version,
            "version_stdout_sha256": C.sha256_bytes(sys.version.encode("utf-8")),
            "executable_sha256": C.sha256_file(Path(sys.executable).resolve())
            if Path(sys.executable).resolve().is_file() else None,
            "binding_scope": "host-observed; portable binding is version_stdout_sha256",
        },
    ]
    try:
        import importlib.metadata as _md

        jsonschema_version = _md.version("jsonschema")
    except Exception:  # pragma: no cover - reported honestly if unavailable
        jsonschema_version = None
    toolchain.append(
        {
            "tool": "python-jsonschema",
            "version_stdout": jsonschema_version or "UNAVAILABLE",
            "version_stdout_sha256": C.sha256_bytes((jsonschema_version or "UNAVAILABLE").encode("utf-8")),
            "executable_sha256": None,
            "binding_scope": "declared package version; the validator dialect is Draft 2020-12",
        }
    )

    manifest = {
        "schema_version": SCHEMA_VERSION,
        "manifest_kind": "roots_report_conformance_v1_2_freeze",
        "packet": "OPS-ROOTS-REPORT-CONFORMANCE-V2",
        "claim": "OPS-CONTROL-INTEGRITY",
        "authority": (
            "This manifest is the complete enumeration of the v1.2 design inputs. "
            "No design input outside this list may authorize freezing, and every "
            "listed input is bound by exact path, byte count, SHA-256 and Git blob id."
        ),
        "historical_inputs_disposition": (
            "The v1.0 and v1.1 objects (program/repositories.json, "
            "program/schema/{repositories,search_receipt,report_binding}.schema.json, "
            "tests/fixtures/roots_registry/, docs/ROOTS_REPORT_CONFORMANCE_PREREG_V1_0.md "
            "and _V1_1.md) are HISTORICAL NEGATIVE INPUT ONLY. They are not "
            "members of this cohort, no value was copied from them, and no "
            "review authority transfers."
        ),
        "generated_by": {
            "generator": bundle["generator"],
            "generator_argv": ["generate.py", "manifest"],
            "capture_bundle_digest": bundle["bundle_digest"],
            "timestamp_source": bundle["captured"]["source"],
            "captured_utc": bundle["captured"]["captured_utc"],
        },
        "base": {
            "commit": subprocess.run(
                ["git", "rev-parse", "HEAD"], cwd=str(ROOT),
                capture_output=True, text=True, check=True,
            ).stdout.strip(),
            "note": (
                "HEAD at manifest generation. The exact design commit and tree "
                "are recorded in this generation's artifact receipts and handoff, "
                "because a manifest cannot contain the digest of the commit that "
                "contains the manifest."
            ),
        },
        "toolchain": toolchain,
        "obligations": index["obligations"],
        "fixture_ledger": index["fixtures"],
        "design_inputs": inputs,
        "counts": {
            "design_inputs": len(inputs),
            "fixtures": index["fixture_count"],
            "schemas": len(SCHEMA_FILES),
            "generator_modules": len(GENERATOR_MODULES),
        },
    }
    manifest["manifest_digest"] = C.digest_obj(
        {k: v for k, v in manifest.items() if k != "manifest_digest"}
    )
    C.write_json(FREEZE_MANIFEST_PATH, manifest)
    print(
        f"manifest -> {C.repo_relative(FREEZE_MANIFEST_PATH, ROOT)} "
        f"({len(inputs)} design inputs, {index['fixture_count']} fixtures)"
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="phase", required=True)
    cap = sub.add_parser("capture", help="execute and archive every read-only Git query")
    cap.add_argument("--root", action="append", default=[], metavar="ID=PATH")
    cap.set_defaults(func=cmd_capture)
    emit = sub.add_parser("emit", help="derive registry, controls, report and mutations")
    emit.set_defaults(func=cmd_emit)
    man = sub.add_parser("manifest", help="bind every design input by digest")
    man.set_defaults(func=cmd_manifest)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
