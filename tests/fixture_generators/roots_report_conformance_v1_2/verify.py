#!/usr/bin/env python3
"""Cohort self-check for the ROOTS/REPORT CONFORMANCE v1.2 design cohort.

WHAT THIS IS: design-side evidence. It re-executes the captured searches
independently, recomputes every digest, evaluates the twenty validator
obligations over every committed fixture, asserts constraint 6 byte-for-byte,
and proves that every path any cohort object references resolves on disk.

WHAT THIS IS NOT: the v1.2 conformance checker. No resolver, no CLI surface, no
`foundationctl` integration, no `ci/` wiring and no `tests/test_*` case is
authored under this packet's design lease. The production checker must be built
separately, after a genuinely fresh contract referee passes this exact cohort.
The obligation evaluation here exists so that the cohort's claims about its own
adversaries are demonstrated rather than asserted.

Usage:
    python3 verify.py --root FOUNDATION=<path> --root WAYFARING=<path>
    python3 verify.py --no-reexecute      # digests, spans and paths only
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

import common as C  # noqa: E402
import generate as G  # noqa: E402

ROOT = G.ROOT


class Report:
    def __init__(self) -> None:
        self.lines: list[str] = []
        self.failures: list[str] = []
        self.checks = 0

    def check(self, ok: bool, label: str) -> bool:
        self.checks += 1
        if not ok:
            self.failures.append(label)
        return ok

    def say(self, text: str) -> None:
        self.lines.append(text)
        print(text)


def load_roots(items: list[str]) -> dict[str, Path]:
    roots: dict[str, Path] = {}
    for item in items:
        rid, _, path = item.partition("=")
        roots[rid] = Path(path).expanduser().resolve()
    for spec in G.ROOT_SPECS:
        rid = spec["id"]
        if rid not in roots and os.environ.get(spec["path_env"]):
            roots[rid] = Path(os.environ[spec["path_env"]]).expanduser().resolve()
    return roots


# ---------------------------------------------------------------------------
# obligation evaluation
# ---------------------------------------------------------------------------

def eval_receipt(doc: dict[str, Any], roots: dict[str, Path], reexecute: bool) -> dict[str, bool]:
    """Return {obligation_id: satisfied}. Missing key means not applicable."""
    out: dict[str, bool] = {}

    registry_path = ROOT / doc["registry"]["path"]
    registry_ok = registry_path.is_file() and C.sha256_file(registry_path) == doc["registry"]["sha256"]
    registry = C.read_json(registry_path) if registry_path.is_file() else {"roots": []}
    registry_roots = {r["id"]: r for r in registry.get("roots", [])}

    searched = [leg["root_id"] for leg in doc["roots_searched"]]
    if doc["scope"]["kind"] == "program_wide":
        out["VO-1"] = registry_ok and set(searched) == set(registry_roots)
    out["VO-2"] = sorted(set(doc["scope"]["root_ids"])) == sorted(searched) and len(searched) == len(set(searched))

    vo3 = vo4 = vo5 = vo7 = vo8 = vo9 = vo10 = True
    for leg in doc["roots_searched"]:
        rid = leg["root_id"]
        registered = registry_roots.get(rid)
        vo3 = vo3 and registered is not None and (
            leg["canonical_ref"] == registered["canonical_ref"]
            and leg["root_commit"] == registered["root_commit"]
        )
        execution = leg["execution"]
        vo5 = vo5 and C.execution_digest(execution) == execution["execution_digest"]
        stdout = C.unb64(execution["stdout_b64"])
        stderr = C.unb64(execution["stderr_b64"])
        vo7 = vo7 and (
            C.sha256_bytes(stdout) == execution["stdout_sha256"]
            and len(stdout) == execution["stdout_bytes"]
            and C.sha256_bytes(stderr) == execution["stderr_sha256"]
            and len(stderr) == execution["stderr_bytes"]
        )
        try:
            parsed = C.parse_git_grep_counts(leg["resolved_commit"], stdout)
            vo8 = vo8 and (
                parsed["matching_file_count"] == leg["derived"]["matching_file_count"]
                and parsed["matching_line_count"] == leg["derived"]["matching_line_count"]
                and parsed["results"] == leg["derived"]["results"]
            )
        except Exception:
            vo8 = False
        argv = execution["argv"]
        index = leg["argv_query_index"]
        pathspec = G.pathspec_argv(leg["filters"])
        expected_argv = G.grep_argv(doc["query"]["text"], leg["resolved_commit"], leg["filters"])
        vo9 = vo9 and (
            0 <= index < len(argv)
            and argv[index] == doc["query"]["text"]
            and argv == expected_argv
            and (argv[10:] == pathspec if len(argv) > 10 else pathspec == [])
            and C.argv_digest(argv) == execution["argv_sha256"]
        )
        vo10 = vo10 and C.grep_outcome_ok(execution["exit_status"], leg["derived"]["matching_file_count"])
        if reexecute and rid in roots:
            try:
                ref_out = C.capture(
                    "EX-9999", "search", rid, roots[rid],
                    ["git", "rev-parse", leg["canonical_ref"]], execution["tool"],
                )
                tree_out = C.capture(
                    "EX-9999", "search", rid, roots[rid],
                    ["git", "rev-parse", f"{leg['canonical_ref']}^{{tree}}"], execution["tool"],
                )
                vo4 = vo4 and (
                    C.single_line(C.unb64(ref_out["stdout_b64"])) == leg["resolved_commit"]
                    and C.single_line(C.unb64(tree_out["stdout_b64"])) == leg["resolved_tree"]
                )
            except Exception:
                vo4 = False
    out["VO-3"] = vo3
    if reexecute:
        out["VO-4"] = vo4
    out["VO-5"] = vo5
    out["VO-6"] = C.digest_obj({k: v for k, v in doc.items() if k != "receipt_digest"}) == doc["receipt_digest"]
    out["VO-7"] = vo7
    out["VO-8"] = vo8
    out["VO-9"] = vo9
    out["VO-10"] = vo10

    total_files = sum(leg["derived"]["matching_file_count"] for leg in doc["roots_searched"])
    claim = doc["conclusion"]["claim_type"]
    if claim == "present":
        vo11 = total_files >= 1
    elif claim == "program_wide_absence":
        vo11 = total_files == 0 and doc["scope"]["kind"] == "program_wide"
    else:
        vo11 = total_files == 0 and doc["scope"]["kind"] == "root_scoped"
    out["VO-11"] = vo11 and total_files == doc["conclusion"]["total_matching_file_count"]
    return out


def eval_binding(doc: dict[str, Any]) -> dict[str, bool]:
    out: dict[str, bool] = {}
    report_path = ROOT / doc["report"]["path"]
    report_bytes = report_path.read_bytes() if report_path.is_file() else b""
    out["VO-12"] = (
        report_path.is_file()
        and C.sha256_bytes(report_bytes) == doc["report"]["sha256"]
        and len(report_bytes) == doc["report"]["bytes"]
    )

    slots_path = ROOT / doc["report"]["slot_manifest"]["path"]
    slots_ok = slots_path.is_file() and C.sha256_file(slots_path) == doc["report"]["slot_manifest"]["sha256"]
    slots = C.read_json(slots_path)["slots"] if slots_path.is_file() else []
    by_key = {slot["slot_key"]: slot for slot in slots}

    sources: dict[str, Any] = {}
    source_ok = True
    for source in doc["sources"]:
        path = ROOT / source["path"]
        if not path.is_file() or C.sha256_file(path) != source["sha256"]:
            source_ok = False
            continue
        sources[source["source_id"]] = C.read_json(path)

    vo13 = slots_ok
    vo14 = source_ok
    vo15 = vo16 = vo17 = True
    for binding in doc["bindings"]:
        slot = by_key.get(binding["slot_key"])
        vo13 = vo13 and slot is not None and (
            slot["byte_offset"] == binding["span"]["byte_offset"]
            and slot["byte_length"] == binding["span"]["byte_length"]
            and slot["slot_role"] == binding["slot_role"]
            and slot["value_renderer"] == binding["value_renderer"]
        )
        doc_source = sources.get(binding["source_id"])
        try:
            value = C.json_pointer(doc_source, binding["json_pointer"])
            vo14 = vo14 and value == binding["selected_value"]
        except Exception:
            vo14 = False
            value = None
        try:
            rendered = C.render_value(binding["selected_value"], binding["value_renderer"])
        except Exception:
            rendered = None
            vo15 = False
        if rendered is not None:
            vo15 = vo15 and (
                rendered == C.unb64(binding["rendered_b64"])
                and len(rendered) == binding["rendered_bytes"]
                and C.sha256_bytes(rendered) == binding["rendered_sha256"]
            )
            offset = binding["span"]["byte_offset"]
            length = binding["span"]["byte_length"]
            span = report_bytes[offset:offset + length]
            vo16 = vo16 and (
                len(span) == length
                and span == rendered
                and span == C.unb64(binding["span_b64"])
                and C.sha256_bytes(span) == binding["span_sha256"]
            )
        vo17 = vo17 and (
            C.value_type_of(binding["selected_value"]) == binding["value_type"]
            and binding["value_type"] in ("string", "integer")
        )
    out["VO-13"] = vo13
    out["VO-14"] = vo14
    out["VO-15"] = vo15
    out["VO-16"] = vo16
    out["VO-17"] = vo17
    out["binding_digest"] = (
        C.digest_obj({k: v for k, v in doc.items() if k != "binding_digest"}) == doc["binding_digest"]
    )
    out["governed_slot_coverage"] = (
        doc["governed_slot_coverage"]["slots_in_manifest"] == len(slots)
        and doc["governed_slot_coverage"]["slots_bound"] == len(doc["bindings"])
        and sorted(by_key) == sorted(b["slot_key"] for b in doc["bindings"])
    )
    return out


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", action="append", default=[], metavar="ID=PATH")
    parser.add_argument("--no-reexecute", action="store_true")
    args = parser.parse_args()
    roots = load_roots(args.root)
    reexecute = not args.no_reexecute
    rep = Report()

    from jsonschema import Draft202012Validator

    index = C.read_json(G.INDEX_PATH)
    bundle = C.read_json(G.CAPTURE_PATH)

    # -- 1. control re-execution -------------------------------------------
    rep.say("== 1. CONTROL RE-EXECUTION (independent re-run of every captured search) ==")
    if not reexecute:
        rep.say("   skipped (--no-reexecute)")
    else:
        search_execs = [e for e in bundle["executions"] if e["purpose"] == "search"]
        for execution in search_execs:
            rid = execution["cwd_root_id"]
            if rid not in roots:
                rep.check(False, f"re-execution: no path supplied for root {rid}")
                continue
            again = C.capture(
                execution["execution_id"], execution["purpose"], rid, roots[rid],
                execution["argv"], execution["tool"],
            )
            same_exit = again["exit_status"] == execution["exit_status"]
            same_out = again["stdout_sha256"] == execution["stdout_sha256"]
            commit = execution["argv"][9]
            before = C.parse_git_grep_counts(commit, C.unb64(execution["stdout_b64"]))
            now = C.parse_git_grep_counts(commit, C.unb64(again["stdout_b64"]))
            same_counts = (
                before["matching_file_count"] == now["matching_file_count"]
                and before["matching_line_count"] == now["matching_line_count"]
            )
            ok = rep.check(
                same_exit and same_out and same_counts,
                f"re-execution mismatch for {execution['execution_id']}",
            )
            rep.say(
                f"   {execution['execution_id']} root={rid:<11} exit {execution['exit_status']}->"
                f"{again['exit_status']}  files {before['matching_file_count']}->"
                f"{now['matching_file_count']}  lines {before['matching_line_count']}->"
                f"{now['matching_line_count']}  stdout_sha256 "
                f"{'IDENTICAL' if same_out else 'DIFFERENT'}  {'OK' if ok else 'FAIL'}"
            )

    # -- 2. schema validation and recorded schema verdicts ------------------
    rep.say("")
    rep.say("== 2. SCHEMA VALIDATION (pinned Draft 2020-12) ==")
    def subschema(kind: str, pointer: str) -> dict[str, Any]:
        raw = C.read_json(G.SCHEMA_DIR / G.SCHEMA_FOR_KIND[kind])
        return {"$schema": raw["$schema"], "$ref": pointer, "$defs": raw["$defs"]}

    envelope_validators = {
        kind: Draft202012Validator(C.read_json(G.SCHEMA_DIR / name))
        for kind, name in G.SCHEMA_FOR_KIND.items()
    }
    fixture_validators = {
        kind: Draft202012Validator(subschema(kind, "#/$defs/fixture"))
        for kind in G.SCHEMA_FOR_KIND
    }
    document_validators = {
        kind: Draft202012Validator(G.document_schema(kind)) for kind in G.SCHEMA_FOR_KIND
    }
    schema_accepting = 0
    for entry in index["fixtures"]:
        path = ROOT / entry["path"]
        env = C.read_json(path)
        kind = entry["document_kind"]
        # The fixture block must ALWAYS be a valid instance; only the embedded
        # document under test is allowed to be schema-invalid, and only when the
        # fixture says so.
        fixture_errors = list(fixture_validators[kind].iter_errors(env["fixture"]))
        rep.check(
            not fixture_errors,
            f"fixture block {entry['fixture_id']} fails its schema: {fixture_errors[:1]}",
        )
        observed = "reject" if list(document_validators[kind].iter_errors(env["document"])) else "accept"
        rep.check(
            observed == env["fixture"]["schema_verdict"],
            f"{entry['fixture_id']} recorded schema_verdict {env['fixture']['schema_verdict']} != observed {observed}",
        )
        envelope_ok = not list(envelope_validators[kind].iter_errors(env))
        rep.check(
            envelope_ok == (observed == "accept"),
            f"{entry['fixture_id']} envelope validity {envelope_ok} disagrees with document verdict {observed}",
        )
        if observed == "accept":
            schema_accepting += 1
    rep.say(
        f"   {len(index['fixtures'])} fixture blocks valid; {schema_accepting} documents accepted by "
        f"the pinned schema, {len(index['fixtures']) - schema_accepting} rejected"
    )
    # Generator-identity currency: a fixture that records a generator bundle
    # digest other than the generator on disk was emitted by different code.
    live_bundle = G.generator_bundle()["bundle_sha256"]
    stale = []
    for entry in index["fixtures"]:
        env = C.read_json(ROOT / entry["path"])
        if env["fixture"]["provenance"]["generator"]["bundle_sha256"] != live_bundle:
            stale.append(entry["fixture_id"])
    if C.read_json(G.REGISTRY_PATH)["generated_by"]["generator"]["bundle_sha256"] != live_bundle:
        stale.append("program/repositories_v1_2.json")
    if bundle["generator"]["bundle_sha256"] != live_bundle:
        stale.append("capture bundle")
    rep.check(not stale, f"emitted with a different generator than is on disk: {stale}")
    rep.say(f"   generator bundle {live_bundle[:16]}… current for all emitted objects: {not stale}")
    registry_validator = Draft202012Validator(
        C.read_json(G.SCHEMA_DIR / "repositories_v1_2.schema.json")
    )
    registry = C.read_json(G.REGISTRY_PATH)
    registry_errors = list(registry_validator.iter_errors(registry))
    rep.check(not registry_errors, f"registry fails its schema: {registry_errors[:1]}")
    rep.check(
        C.digest_obj({k: v for k, v in registry.items() if k != "registry_digest"})
        == registry["registry_digest"],
        "registry_digest does not recompute",
    )
    rep.say(f"   {len(index['fixtures'])} fixture envelopes + registry validated")

    # -- 3. obligation evaluation ------------------------------------------
    rep.say("")
    rep.say("== 3. OBLIGATION EVALUATION (controls must accept, mutations must reject) ==")
    rep.say(f"   {'fixture':<42} {'expect':<7} {'schema':<7} verdict  failed obligations")
    for entry in index["fixtures"]:
        env = C.read_json(ROOT / entry["path"])
        doc = env["document"]
        if entry["document_kind"] == "search_receipt_v1_2":
            results = eval_receipt(doc, roots, reexecute)
        else:
            results = eval_binding(doc)
        kind = entry["document_kind"]
        schema_ok = not list(document_validators[kind].iter_errors(doc))
        failed = sorted(k for k, ok in results.items() if not ok)
        verdict = "accept" if (schema_ok and not failed) else "reject"
        rep.check(
            verdict == entry["expected_verdict"],
            f"{entry['fixture_id']} verdict {verdict} != expected {entry['expected_verdict']}",
        )
        if entry["role"] == "adversarial_mutation":
            declared = set(entry["expected_detectors"])
            fired = set(failed) | ({"schema"} if not schema_ok else set())
            covered = declared & set(failed)
            rep.check(
                bool(covered) or (not declared and not schema_ok),
                f"{entry['fixture_id']} declared detectors {sorted(declared)} none of which fired; fired={sorted(fired)}",
            )
        rep.say(
            f"   {entry['fixture_id']:<42} {entry['expected_verdict']:<7} "
            f"{env['fixture']['schema_verdict']:<7} {verdict:<8} {','.join(failed) or '-'}"
        )

    # -- 4. constraint 6, stated separately ---------------------------------
    rep.say("")
    rep.say("== 4. CONSTRAINT 6 -- EXACT SPAN EQUALITY ==")
    control_binding = C.read_json(G.CONTROL_DIR / "RB_C1_roots_report_bindings.json")["document"]
    report_bytes = (ROOT / control_binding["report"]["path"]).read_bytes()
    equal = 0
    for binding in control_binding["bindings"]:
        offset = binding["span"]["byte_offset"]
        length = binding["span"]["byte_length"]
        rendered = C.render_value(binding["selected_value"], binding["value_renderer"])
        if report_bytes[offset:offset + length] == rendered:
            equal += 1
    rep.check(
        equal == len(control_binding["bindings"]),
        f"span equality holds for only {equal}/{len(control_binding['bindings'])} control bindings",
    )
    rep.say(
        f"   control RB-C1: {equal}/{len(control_binding['bindings'])} governed slots satisfy "
        f"report_bytes[offset:offset+len] == rendered bytes"
    )
    mutated = C.read_json(G.MUTATION_DIR / "RB_M01_span_points_at_sibling_slot.json")["document"]
    mismatches = 0
    for binding in mutated["bindings"]:
        offset = binding["span"]["byte_offset"]
        length = binding["span"]["byte_length"]
        rendered = C.render_value(binding["selected_value"], binding["value_renderer"])
        if report_bytes[offset:offset + length] != rendered:
            mismatches += 1
    rep.check(mismatches == 1, f"RB_M01 should break exactly one span, broke {mismatches}")
    rep.say(f"   adversary RB_M01: exactly {mismatches} span(s) differ -> rejected on raw byte inequality")

    # -- 5. referenced-path integrity ---------------------------------------
    rep.say("")
    rep.say("== 5. REFERENCED-PATH INTEGRITY ==")
    scanned: list[Path] = [
        G.REGISTRY_PATH, G.INDEX_PATH, G.CAPTURE_PATH,
        G.REPORT_DIR / "roots_report_slots.json",
    ]
    scanned += [G.SCHEMA_DIR / name for name in G.SCHEMA_FILES]
    scanned += [ROOT / entry["path"] for entry in index["fixtures"]]
    if G.FREEZE_MANIFEST_PATH.is_file():
        scanned.append(G.FREEZE_MANIFEST_PATH)
    prefixes = ("tests/", "program/", "docs/", "ci/", "generated/")
    referenced: dict[str, set[str]] = {}
    for source in scanned:
        for text in C.iter_strings(C.read_json(source)):
            if text.startswith(prefixes) and not text.endswith("/"):
                referenced.setdefault(text, set()).add(C.repo_relative(source, ROOT))
    # Prose counts too: the v1.1 cohort died in part because 19 of 20 fixture
    # paths named by its schemas did not exist on disk.
    import re

    prose = [G.PREREG_PATH, G.GEN_DIR / "README.md"]
    for source in prose:
        if not source.is_file():
            rep.check(False, f"prose source absent: {C.repo_relative(source, ROOT)}")
            continue
        text = source.read_text(encoding="utf-8")
        for token in re.findall(r"`([A-Za-z0-9_./+-]+)`", text):
            token = token.rstrip(".,;:")
            if token.startswith(prefixes) and not token.endswith("/"):
                referenced.setdefault(token, set()).add(C.repo_relative(source, ROOT))
        scanned.append(source)
    missing = sorted(p for p in referenced if not (ROOT / p).exists())
    rep.check(not missing, f"referenced paths that do not resolve: {missing}")
    rep.say(
        f"   {len(scanned)} cohort objects scanned; {len(referenced)} distinct repository-relative "
        f"paths referenced; {len(referenced) - len(missing)} resolve; {len(missing)} missing"
    )
    if missing:
        for item in missing:
            rep.say(f"     MISSING {item}  (referenced by {sorted(referenced[item])})")

    # -- 6. freeze manifest --------------------------------------------------
    rep.say("")
    rep.say("== 6. FREEZE MANIFEST ==")
    if not G.FREEZE_MANIFEST_PATH.is_file():
        rep.check(False, "freeze manifest is absent")
    else:
        manifest = C.read_json(G.FREEZE_MANIFEST_PATH)
        manifest_validator = Draft202012Validator(
            C.read_json(G.SCHEMA_DIR / "roots_report_conformance_manifest_v1_2.schema.json")
        )
        errors = list(manifest_validator.iter_errors(manifest))
        rep.check(not errors, f"freeze manifest fails its schema: {errors[:1]}")
        rep.check(
            C.digest_obj({k: v for k, v in manifest.items() if k != "manifest_digest"})
            == manifest["manifest_digest"],
            "manifest_digest does not recompute",
        )
        bad = []
        for item in manifest["design_inputs"]:
            path = ROOT / item["path"]
            if not path.is_file():
                bad.append((item["path"], "absent"))
                continue
            if C.sha256_file(path) != item["sha256"] or path.stat().st_size != item["bytes"]:
                bad.append((item["path"], "digest/bytes mismatch"))
            elif G.git_blob_id(path) != item["git_blob"]:
                bad.append((item["path"], "git blob mismatch"))
        rep.check(not bad, f"manifest design inputs failing verification: {bad}")
        manifested = {item["path"] for item in manifest["design_inputs"]}
        cohort_files = set()
        for directory in (
            ROOT / "tests" / "fixtures" / "roots_report_conformance_v1_2",
            ROOT / "tests" / "fixture_generators" / "roots_report_conformance_v1_2",
        ):
            for path in directory.rglob("*"):
                if path.is_file() and "__pycache__" not in path.parts:
                    cohort_files.add(C.repo_relative(path, ROOT))
        for name in G.SCHEMA_FILES:
            cohort_files.add(f"program/schema/{name}")
        cohort_files.add(C.repo_relative(G.REGISTRY_PATH, ROOT))
        cohort_files.add(C.repo_relative(G.PREREG_PATH, ROOT))
        unmanifested = sorted(cohort_files - manifested)
        rep.check(not unmanifested, f"cohort files absent from the freeze manifest: {unmanifested}")
        ledger_ids = {item["fixture_id"] for item in manifest["fixture_ledger"]}
        orphans = sorted(
            item["parent_control"]
            for item in manifest["fixture_ledger"]
            if item.get("parent_control") and item["parent_control"] not in ledger_ids
        )
        rep.check(not orphans, f"mutations naming a parent control absent from the ledger: {orphans}")
        rep.say(
            f"   {len(manifest['design_inputs'])} design inputs bound; "
            f"{len(bad)} failed digest/blob verification; "
            f"{len(unmanifested)} cohort files unmanifested; {len(orphans)} orphan parents"
        )

    # -- summary -------------------------------------------------------------
    rep.say("")
    rep.say("== SUMMARY ==")
    rep.say(f"   checks run: {rep.checks}")
    rep.say(f"   failures  : {len(rep.failures)}")
    for failure in rep.failures:
        rep.say(f"     FAIL {failure}")
    return 1 if rep.failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
