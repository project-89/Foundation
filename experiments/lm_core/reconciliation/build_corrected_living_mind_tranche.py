#!/usr/bin/env python3
"""Build the creditless Living Mind reconciliation candidate.

This builder deliberately produces a candidate beside, rather than over, the central
ledger. Imported sources are cited through the Foundation custody capsule and carry the
exact committed non-promoting import receipt.
"""

from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path


BUNDLE_ID = "LMHI-CARRIER-MEMORY-READOUT-ROUTING-V1"
CAPTURE_COMMIT = "1007775190abf878153fbac7ab9d4b4ef3efab26"
IMPORT_RECEIPT_EVENT_ID = "20260807T213647Z-LM-CORE-RIG-artifact-9d1384963621"


def load(path: Path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def credit() -> dict:
    return {
        "claim": False,
        "packet": False,
        "capability": False,
        "rung": False,
        "authority": "historical_reconciliation_no_credit",
    }


def states(demonstrated="source_reported", reviewed="not_reviewed") -> dict:
    return {
        "demonstrated": demonstrated,
        "reviewed": reviewed,
        "independently_validated": "not_independently_validated",
        "integrated": "not_integrated",
    }


def mapping(organs: list[str], rungs: list[str], reason: str = "") -> dict:
    return {"organ_ids": organs, "rung_ids": rungs, "unassigned_reason": reason}


def imported_source(source: dict, receipt_event_id: str) -> dict:
    return {
        "repository": "FOUNDATION",
        "commit": CAPTURE_COMMIT,
        "path": source["custody_path"],
        "git_blob_oid": source["blob_oid"],
        "sha256": source["sha256"],
        "bytes": source["bytes"],
        "role": source["intended_role"],
        "import_binding": {
            "bundle_id": BUNDLE_ID,
            "source_id": source["id"],
            "receipt_event_id": receipt_event_id,
        },
    }


def imported_record(
    *,
    record_id: str,
    title: str,
    statement: str,
    kind: str,
    disposition: str,
    chronology: str,
    source_ids: list[str],
    source_index: dict[str, dict],
    receipt_event_id: str,
    organs: list[str],
    rungs: list[str],
    claim_ids: list[str],
    limitations: list[str],
    relations: list[dict] | None = None,
    demonstrated: str = "source_reported",
    reviewed: str = "not_reviewed",
    unassigned_reason: str = "",
) -> dict:
    return {
        "id": record_id,
        "title": title,
        "statement": statement,
        "kind": kind,
        "disposition": disposition,
        "chronology": chronology,
        "states": states(demonstrated, reviewed),
        "credit": credit(),
        "mapping": mapping(organs, rungs, unassigned_reason),
        "claim_ids": claim_ids,
        "source_objects": [
            imported_source(source_index[source_id], receipt_event_id)
            for source_id in source_ids
        ],
        "relations": relations or [],
        "limitations": limitations,
    }


def correct_foundation_records(records: list[dict]) -> list[dict]:
    chronology = {
        "LMEV-0007": "absent",
        "LMEV-0008": "absent",
        "LMEV-0009": "absent",
        "LMEV-0010": "absent",
        "LMEV-0011": "absent",
        "LMEV-0012": "absent",
        "LMEV-0013": "witnessed",
        "LMEV-0014": "witnessed",
        "LMEV-0015": "absent",
        "LMEV-0016": "partially_witnessed",
        "LMEV-0017": "witnessed",
        "LMEV-0018": "witnessed",
        "LMEV-0019": "witnessed",
        "LMEV-0020": "absent",
        "LMEV-0021": "witnessed",
        "LMEV-0022": "witnessed",
        "LMEV-0023": "witnessed",
        "LMEV-0024": "witnessed",
        "LMEV-0025": "witnessed",
        "LMEV-0026": "witnessed",
        "LMEV-0027": "witnessed",
        "LMEV-0028": "witnessed",
        "LMEV-0029": "absent",
        "LMEV-0030": "witnessed",
        "LMEV-0031": "same_commit",
        "LMEV-0032": "absent",
        "LMEV-0033": "witnessed",
        "LMEV-0034": "absent",
        "LMEV-0035": "witnessed",
        "LMEV-0037": "same_commit",
        "LMEV-0038": "same_commit",
        "LMEV-0039": "same_commit",
        "LMEV-0041": "absent",
        "LMEV-0042": "witnessed",
        "LMEV-0043": "absent",
    }
    by_id = {record["id"]: copy.deepcopy(record) for record in records}
    for record in by_id.values():
        record["chronology"] = chronology.get(record["id"], "not_applicable")
        if record["chronology"] in {"same_commit", "absent", "partially_witnessed"}:
            record["states"]["demonstrated"] = "source_reported"

    winding = by_id["LMEV-0016"]
    amended = winding["source_objects"][0]
    original = {
        "repository": "FOUNDATION",
        "commit": "29c5e2bc395727d36c6980e9498650db300ae8fd",
        "path": "docs/WINDING_ADDRESS_PREREG_2026-07-07.md",
        "git_blob_oid": "4a96ee861238d88982d03b16d1e4cd3a0f0ba0d6",
        "sha256": "d174361b6d1a1f0db5973a28b07436b0c8621c58e9ac85c61014ee2f491c4ba2",
        "bytes": 21163,
        "role": "preregistration",
    }
    amended["role"] = "preregistration_amendment"
    winding["source_objects"] = [original, amended, *winding["source_objects"][1:]]
    winding["limitations"][-1] = (
        "CHRONOLOGY PARTIALLY WITNESSED: the original preregistration at 29c5e2bc is a "
        "strict ancestor of both results, while the amendment adding the carry sweep and both-way "
        "token shares commit f158b941 with the carry-sweep result. The original scope is witnessed; "
        "the amended carry-sweep framing is chronology-unwitnessed development evidence."
    )

    same_commit_text = {
        "LMEV-0031": "preregistration, runner, and result",
        "LMEV-0037": "preregistration, runner, and result",
        "LMEV-0038": "preregistration, runner, result, and readout note",
        "LMEV-0039": "preregistration, rig, result, log, and report",
    }
    for record_id, objects in same_commit_text.items():
        record = by_id[record_id]
        record["limitations"][-1] = (
            f"CHRONOLOGY UNWITNESSED: the {objects} first entered history in one commit, so Git "
            "ancestry cannot witness preregistration before result. Retained as development evidence; "
            "NOT preregistered, not discarded, and subject to the same rule whether its result is positive "
            "or negative."
        )

    by_id["LMEV-0038"]["statement"] = by_id["LMEV-0038"]["statement"].replace(
        "against a preregistered bar of at least four",
        "against a stated bar of at least four (chronology-unwitnessed)",
    )
    by_id["LMEV-0039"]["statement"] = by_id["LMEV-0039"]["statement"].replace(
        "with arrival 1.000,",
        "with arrival 1.000 while writing about 88 percent of the free degrees of freedom, on a "
        "chronology-unwitnessed development probe,",
    )

    roster = by_id["LMEV-0042"]
    roster["title"] = "The dead 'nine routing failures' aggregate is retired in favor of thirteen experiment rows"
    roster["statement"] = (
        "The rhetorical 'nine routing failures' roster is retired: its source documents disagree on "
        "membership and one file says nine above a seven-row table. The evidence is represented instead "
        "by thirteen per-experiment records LMEV-0018 through LMEV-0030, each carrying its own artifact "
        "token and scope; rows MIXED, PARTIAL, and SUBSTRATE-NOT-READOUT are not flattened into clean negatives."
    )
    roster["disposition"] = "retracted"
    roster["limitations"] = [
        "No experiment or artifact is retired; only the unstable count and its aggregate inference are retired.",
        "Future routing evidence adds another row rather than changing a supposedly canonical count.",
        "FLASH's 1.000 value is a ground-truth ceiling labelled TRIVIAL; GROWN-ENCODER is PARTIAL; the settle-timecourse row is MIXED.",
    ]
    roster["source_objects"].append({
        "repository": "FOUNDATION",
        "commit": "9c6593ad9572291f4024c9c286da8a44e7fe8e80",
        "path": "docs/ERRATA_2026-07-09.md",
        "git_blob_oid": "8f5baf643d673402736c1814dcc32e4f0be8011e",
        "sha256": "b0dfaf6735bc7d1e601b56caf986e5001fae8af1265ad42dfb741db8055ad25e",
        "bytes": 10774,
        "role": "correction",
    })

    return [by_id[key] for key in sorted(by_id)]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--current", type=Path, required=True)
    parser.add_argument("--base-proposal", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--receipt-event-id", default=IMPORT_RECEIPT_EVENT_ID)
    args = parser.parse_args()

    current = load(args.current)
    proposal = load(args.base_proposal)
    manifest = load(args.manifest)
    source_index = {source["id"]: source for source in manifest["sources"]}
    foundation_records = correct_foundation_records(proposal["proposed_records"])

    imported = [
        imported_record(
            record_id="LMEV-0044",
            title="The corrected cross-root Living Mind map is historical scope, not evidence credit",
            statement=(
                "The corrected MINE Living Mind Thread maps the carrier, memory, readout, routing, and "
                "composition evidence across roots, while the import capsule makes its cited bytes available "
                "inside Foundation. It is a map and custody surface only, never proof of any mapped claim."
            ),
            kind="reconciliation_audit", disposition="mixed", chronology="not_applicable",
            source_ids=["IMPQ-008", "IMPQ-045", "IMPQ-067"], source_index=source_index,
            receipt_event_id=args.receipt_event_id, organs=[], rungs=[], claim_ids=[],
            unassigned_reason="A cross-root program map, not evidence for one mechanism or rung.",
            limitations=[
                "The earlier Thread object is retained as historical input; IMPQ-067 carries the corrected chance-floor wording.",
                "This record adjudicates no row merely because the map names it.",
                "Imported custody is permanently non-promoting and grants no claim, packet, integration, or rung credit.",
            ], demonstrated="not_demonstrated",
        ),
        imported_record(
            record_id="LMEV-0045",
            title="Content-addressed K routes in a same-commit toy, but its two 1.000 arms are one mechanism family",
            statement=(
                "A MINE toy reports content-addressed K at 1.000 versus static-optimized 0.360 (chance 0.25) "
                "over five seeds. The preregistration and results share one commit, and both headline content "
                "arms reduce to the same normalized-exponential mechanism when sim_floor is zero; they are not "
                "independent replication."
            ),
            kind="empirical_result", disposition="mixed", chronology="partially_witnessed",
            source_ids=["IMPQ-001", "IMPQ-002", "IMPQ-003", "IMPQ-004", "IMPQ-005", "IMPQ-006", "IMPQ-007", "IMPQ-027"],
            source_index=source_index, receipt_event_id=args.receipt_event_id,
            organs=["WIRE"], rungs=["WIRE-2"], claim_ids=["LM-ROUTING-DIRECTIONAL"],
            reviewed="reviewed_with_narrowing",
            limitations=[
                "CHRONOLOGY PARTIALLY WITNESSED: the router preregistration and headline router results first entered history at 16f46958, while the later energy-legality result is a strict descendant. The original positive is chronology-unwitnessed; the later narrowing is witnessed.",
                "router_test.py normalizes K after the optional softmax branch; at sim_floor=0 max-subtraction cancels under row normalization, so clipped-exp and softmax-row are one mechanism family run twice.",
                "The scored task deviated from the preregistered task and the address/content split is wired orthogonal by construction.",
                "The EP-legal unnormalized symmetric form scores 0.285 while normalized forms score about 1.000; routing power is in the energy-illegal competitive normalization.",
                "Toy existence evidence only; not an integrated routing organ and no WIRE rung credit.",
            ],
        ),
        imported_record(
            record_id="LMEV-0046",
            title="K is a writable carrier; 0.144 is a blind arm, not chance, and radial erosion was superseded",
            statement=(
                "K_CARRIER reports functional recall 0.755 and direct structural read 0.731 against chance "
                "1/6 = 0.167 over six seeds; 0.144 is the blind theta-snapshot arm, not the chance floor. K "
                "survives theta reset. A later reimplementation shows the reported living erosion is radial: "
                "cos(K40,K0)=1 and renormalization recovers its own frozen accuracy exactly in 6/6 seeds."
            ),
            kind="empirical_result", disposition="mixed", chronology="witnessed",
            source_ids=["IMPQ-012", "IMPQ-013", "IMPQ-028"], source_index=source_index,
            receipt_event_id=args.receipt_event_id, organs=["RETENTION"], rungs=["RETENTION-1"],
            claim_ids=["LM-RETENTION-CRITICAL"],
            limitations=[
                "The erosion correction is a reimplementation: its 0.769/0.704 means do not numerically reproduce the original 0.755/0.681 means.",
                "The original rig still owes the renormalized control before erosion is corrected in-place.",
                "Development evidence only; no independent validation, integration, or retention rung credit.",
            ],
        ),
        imported_record(
            record_id="LMEV-0047",
            title="Winding is a protected register but not a processing channel",
            statement=(
                "The witnessed winding experiment reports a 1.133 J straight-path barrier and native/ridge reads "
                "of 1.000 after a disclosed sign-bug rerun. A later audit narrows it: winding is a homotopy label "
                "of theta and appears in no equation of motion; it is a register, not a processor."
            ),
            kind="empirical_result", disposition="mixed", chronology="witnessed",
            source_ids=["IMPQ-014", "IMPQ-015", "IMPQ-029"], source_index=source_index,
            receipt_event_id=args.receipt_event_id, organs=["RETENTION", "WIRE"], rungs=["RETENTION-1"],
            claim_ids=["LM-RETENTION-CRITICAL", "LM-ROUTING-DIRECTIONAL"],
            limitations=[
                "The result artifact itself does not establish the later K-immune/theta-fragile phrasing; that property belongs to a different audit and rig.",
                "A drift sign bug invalidated one full run before regeneration.",
                "The audit could not reproduce one reciprocal-control construction as reported.",
                "Protected storage is not routing or computation and grants no rung credit.",
            ],
        ),
        imported_record(
            record_id="LMEV-0048",
            title="The non-abelian sector is primitive-required and order-present but unread in this mixed cohort",
            statement=(
                "The imported cohort says phase-only Kuramoto does not generate the SU(2) primitive, reports "
                "order-sensitive SU(2) holonomy (reverse cosine 0.317 versus U(1) 1.000) without clearing the "
                "frozen order-readout bar, and closes the local BCH reader after correcting a factor bug."
            ),
            kind="empirical_result", disposition="mixed", chronology="witnessed",
            source_ids=["IMPQ-016", "IMPQ-017", "IMPQ-019", "IMPQ-030", "IMPQ-046", "IMPQ-047"],
            source_index=source_index, receipt_event_id=args.receipt_event_id,
            organs=["BODY", "RETENTION"], rungs=["BODY-1"],
            claim_ids=["LM-BODY-RECIPROCAL", "LM-RETENTION-CRITICAL"],
            limitations=[
                "The only objects carrying result roles in this record are governed by the strictly earlier full-physics preregistration; the theory-note and correction objects do not manufacture additional result chronology.",
                "S3_NO_ORDER_VEHICLE remained true at the frozen readout bar; order-sensitive encoding is not sequence recall.",
                "The BCH re-test implemented no reader and makes no complexity lower-bound claim.",
                "Formal Foundation SU(2) transport and empirical phase-only non-derivability answer different questions.",
            ],
        ),
        imported_record(
            record_id="LMEV-0049",
            title="The original phase/frame composition positive is refuted for supplied-answer leakage",
            statement=(
                "The original phase/frame composition document self-reported an empty supplied-answer column, "
                "but a later source review found the true precedence read from the manifest and handed to the "
                "reader after delay. The original rung-3 positive is FATAL and retained only as refuted history."
            ),
            kind="empirical_result", disposition="void", chronology="witnessed",
            source_ids=["IMPQ-018", "IMPQ-036", "IMPQ-037", "IMPQ-056", "IMPQ-057", "IMPQ-058"],
            source_index=source_index, receipt_event_id=args.receipt_event_id,
            organs=["WIRE", "RETENTION"], rungs=[],
            claim_ids=["LM-ROUTING-DIRECTIONAL", "LM-RETENTION-CRITICAL"],
            reviewed="reviewed_fatal",
            limitations=[
                "Do not cite the original positive as valid; its own SUPPLIED-empty assertion is directly refuted by the bound review and source line.",
                "The preregistration did strictly precede the result; clean chronology does not cure supplied-answer leakage.",
                "The repair is a separate descendant record, never an in-place rescue of this result.",
            ],
        ),
        imported_record(
            record_id="LMEV-0050",
            title="Composition repair v1 removes the supplied-answer paths and composes two carriers, narrowly",
            statement=(
                "A separately preregistered repair reports SU(2) order 1.000 and K value recall 0.859 across a "
                "400-step eroding delay, with phase-only order and frame-only content controls near chance, an "
                "in-place K revision, and no reader receiving order, value_id, or pristine answer pattern after seal."
            ),
            kind="empirical_result", disposition="positive", chronology="witnessed",
            source_ids=["IMPQ-038", "IMPQ-039", "IMPQ-040", "IMPQ-059", "IMPQ-060", "IMPQ-061"],
            source_index=source_index, receipt_event_id=args.receipt_event_id,
            organs=["WIRE", "RETENTION"], rungs=[],
            claim_ids=["LM-ROUTING-DIRECTIONAL", "LM-RETENTION-CRITICAL"],
            reviewed="reviewed_with_narrowing", relations=[{"type": "supersedes", "target": "LMEV-0049"}],
            limitations=[
                "Development-tier repair only: no canon, Living Mind rung, or integration credit.",
                "GuardedTruth was later found decorative; the load-bearing severance evidence is decoder structure plus the carrier-corruption ablation in LMEV-0051.",
                "Maintenance is load-bearing for the order channel only; value recall survives the direction-preserving erosion.",
                "Revision receives a wired supervised categorical observation stream, not autonomous inference.",
            ],
        ),
        imported_record(
            record_id="LMEV-0051",
            title="Composition repair R2.1 confirms decoder dependence by carrier corruption, with a criterion erratum",
            statement=(
                "A preregistered six-seed corruption test collapses order from 1.000 to 0.448-0.594 and content "
                "from 0.859 to 0.135-0.203 when carriers or decoder outputs are corrupted. The literal original "
                "SEVERANCE_CONFIRMED boolean was False because it also demanded exact-chance CI straddling; a "
                "committed erratum preserves that False and machine-checks the corrected collapse rule as True."
            ),
            kind="empirical_result", disposition="mixed", chronology="witnessed",
            source_ids=["IMPQ-041", "IMPQ-042", "IMPQ-043", "IMPQ-044", "IMPQ-062", "IMPQ-063", "IMPQ-064", "IMPQ-065", "IMPQ-066"],
            source_index=source_index, receipt_event_id=args.receipt_event_id,
            organs=["WIRE", "RETENTION"], rungs=[],
            claim_ids=["LM-ROUTING-DIRECTIONAL", "LM-RETENTION-CRITICAL"],
            reviewed="reviewed_with_narrowing", relations=[{"type": "supports", "target": "LMEV-0050"}],
            limitations=[
                "The preregistered boolean remains False; the later rule correction is an explicit erratum, not a rewritten result.",
                "Severance means only the carriers convey pre-delay information into the agent decoders; environment and scorer retain plain truth.",
                "World-value observations are wired supervised inputs, and value-maintenance necessity was not factorially tested.",
                "Imported evidence remains source-reported and non-integrated despite the fresh source review.",
            ],
        ),
        imported_record(
            record_id="LMEV-0052",
            title="Sequence storage is positive in places, but held-out non-enumerative reading remains open",
            statement=(
                "The splice reports retention above chance in 20/20 cells while two of its own null controls fail. "
                "A held-out reader returns False, and the capped ASCENT result reports 17 times chance at L=6 "
                "while both CONTROLS_CLEAN and SEVERANCE are False. Adjacent continual and factorized results "
                "show store capacity but do not close sequence reading."
            ),
            kind="empirical_result", disposition="mixed", chronology="partially_witnessed",
            source_ids=["IMPQ-020", "IMPQ-021", "IMPQ-022", "IMPQ-023", "IMPQ-024", "IMPQ-031", "IMPQ-032", "IMPQ-033", "IMPQ-034", "IMPQ-035"],
            source_index=source_index, receipt_event_id=args.receipt_event_id,
            organs=["ARCHIVE", "MOUTH"], rungs=["ARCHIVE-1", "MOUTH-2"],
            claim_ids=["LM-ARCHIVE-REPLAY", "LM-MOUTH-LEARNED"],
            limitations=[
                "The combined record crosses several separately preregistered families and is chronology-partial as a unit.",
                "Two splice null controls failed; this is not a clean persistent-sequence-memory positive.",
                "ASCENT's physical-model query budget was sub-enumerative, but its implementation still built factorial label and neighbor structures.",
                "No held-out, end-to-end subfactorial sequence reader is established.",
            ],
        ),
        imported_record(
            record_id="LMEV-0053",
            title="Fold content addressing is a null and belongs to a separate subsystem",
            statement=(
                "The fold head-bias result finds an unguarded attention-sink row and declares content addressing "
                "NULL; the adjacent discrimination result preserves a positional-attractor negative. These concern "
                "the fold/KV-cache subsystem, not oscillator-carrier addressing."
            ),
            kind="empirical_result", disposition="negative", chronology="absent",
            source_ids=["IMPQ-025", "IMPQ-026", "IMPQ-048"], source_index=source_index,
            receipt_event_id=args.receipt_event_id, organs=["ARCHIVE", "WIRE"], rungs=["ARCHIVE-1"],
            claim_ids=["LM-ARCHIVE-REPLAY", "LM-ROUTING-DIRECTIONAL"],
            limitations=[
                "No imported preregistration is bound for these results; retained as chronology-absent source reports.",
                "The result artifact is a null, while retraction language appears in the later Thread; the roles are kept distinct.",
                "Do not merge fold session persistence with oscillator routing or retention.",
            ],
        ),
        imported_record(
            record_id="LMEV-0054",
            title="Router synthesis fails at its same-commit bar and the in-loop router is harmful",
            statement=(
                "LOHE_DYNK reports synthesis falsified at its stated bar, with its preregistration and result "
                "entering in one commit. A later audit reports the router wired into larger rigs as 0 for 4, "
                "including S5_ROUTER_HARMFUL, and narrows the toy positive to a primitive rather than an organ."
            ),
            kind="empirical_result", disposition="negative", chronology="same_commit",
            source_ids=["IMPQ-009", "IMPQ-010", "IMPQ-027"], source_index=source_index,
            receipt_event_id=args.receipt_event_id, organs=["WIRE"], rungs=["WIRE-2", "WIRE-3"],
            claim_ids=["LM-ROUTING-DIRECTIONAL"], reviewed="reviewed_with_narrowing",
            relations=[{"type": "limits", "target": "LMEV-0045"}],
            limitations=[
                "CHRONOLOGY UNWITNESSED: LOHE preregistration and result share commit 50ddf16; the stated bar is development evidence, not preregistered evidence.",
                "The 0-for-4 phrase is itself an aggregate; cite its enumerated constituents, not the count alone.",
                "The positive toy and these failures ask different questions and must travel together.",
                "No integrated routing organ or WIRE credit is established.",
            ],
        ),
        imported_record(
            record_id="LMEV-0055",
            title="The word winding denotes distinct mechanisms and cannot serve as an evidence join key",
            statement=(
                "A MINE journal's 'Winding' is trajectory kinematics through a human-EEG coherence manifold, "
                "not the theta-homotopy winding register used by Foundation and the carrier experiments. The "
                "shared word is a vocabulary collision, not cross-validation."
            ),
            kind="defect", disposition="negative", chronology="not_applicable",
            source_ids=["IMPQ-011"], source_index=source_index, receipt_event_id=args.receipt_event_id,
            organs=[], rungs=[], claim_ids=[],
            unassigned_reason="A vocabulary collision, not evidence for an organ or rung.",
            limitations=[
                "No scientific result is retracted by recording the collision.",
                "Future indexes must bind mechanism identity, not a keyword match.",
            ], demonstrated="not_demonstrated",
        ),
        imported_record(
            record_id="LMEV-0056",
            title="The off-main content-addressed WIRE cohort is imported as custody, not authority",
            statement=(
                "The capsule preserves the off-main ContentAddressedWire theorem, preregistration, amendment, "
                "FATAL referee report, packet snapshot, state inventory, and generated status. The lifecycle "
                "remains proposed/blocked history; import does not freeze, promote, or revive it."
            ),
            kind="reconciliation_audit", disposition="mixed", chronology="not_applicable",
            source_ids=["IMPQ-049", "IMPQ-050", "IMPQ-051", "IMPQ-052", "IMPQ-054", "IMPQ-055"],
            source_index=source_index, receipt_event_id=args.receipt_event_id,
            organs=["WIRE"], rungs=[], claim_ids=["LM-ROUTING-DIRECTIONAL"],
            limitations=[
                "The referee report is FATAL and remains load-bearing; custody does not make the candidate acceptable.",
                "No packet transition, artifact rotation, claim credit, integration, or WIRE rung closure follows from import.",
                "This record exists so the formal and lifecycle objects cannot disappear from the central map again.",
            ], demonstrated="not_demonstrated", reviewed="reviewed_fatal",
        ),
        imported_record(
            record_id="LMEV-0057",
            title="The historical WIRE packet snapshot is preserved as a manifest-shaped custody object only",
            statement=(
                "The imported LM-WIRE-CONTENT-ADDRESS packet JSON is preserved under its frozen audit_manifest "
                "role. It declares no audit file inventory, is bound alone, and supplies packet-history context "
                "only; it cannot grant artifact, referee, transition, claim, integration, or rung authority."
            ),
            kind="reconciliation_audit", disposition="mixed", chronology="not_applicable",
            source_ids=["IMPQ-053"], source_index=source_index,
            receipt_event_id=args.receipt_event_id, organs=["WIRE"], rungs=[],
            claim_ids=["LM-ROUTING-DIRECTIONAL"],
            limitations=[
                "The frozen intended role is audit_manifest, but the packet is not a scientific evidence manifest and declares no files array.",
                "Keeping it in a separate record prevents its role from being misread as governing the report and inventory objects in LMEV-0056.",
                "Historical packet custody is non-promoting and makes no lifecycle change.",
            ], demonstrated="not_demonstrated",
        ),
    ]

    used_imports = {
        source["import_binding"]["source_id"]
        for record in imported
        for source in record["source_objects"]
    }
    missing = sorted(set(source_index) - used_imports)
    if missing:
        raise SystemExit(f"unbound import sources: {missing}")

    candidate = copy.deepcopy(current)
    candidate["records"] = [*current["records"], *foundation_records, *imported]
    ids = [record["id"] for record in candidate["records"]]
    if ids != sorted(ids) or len(ids) != len(set(ids)):
        raise SystemExit("candidate record ids are not sorted and unique")
    json.dump(candidate, fp=__import__("sys").stdout, indent=2, ensure_ascii=False)
    print()


if __name__ == "__main__":
    main()
