# Historical formal-projection fixture repair — independent software PASS

Date: 2026-09-04. Packet: `OPS-DETACHED-FIXTURE-REPAIR`.
Referee: `fresh-fixture-referee`, separate context from author/builder.
Verdict: **PASS**, scoped to this fixture-source repair. This is not final
integration approval, a Foundation Decision, or scientific credit.

## Exact source and report custody

- Source candidate: `e8ae9f65f567f2e21b45a416fb51774ffe338792`.
- Source tree: `b7c7a7d78470cb44592a923248f219897cd6fd5f`.
- Reviewed base: `16c5b93a`.
- Test file: `tests/test_foundationctl.py`.
- Test blob: `a4aa35b45d89952e22b1d5ce86121f04d9a76b82`.
- Current main supplied for coordination:
  `12548631868946006267cf80f4605cb5f1dc00e8`.
- Archive branch: `codex/historical-formal-fixture-review-20260904`.

The exact candidate differs from the reviewed base only in the test file and
`docs/intake/HISTORICAL_FORMAL_FIXTURE_REPAIR_2026-09-04.md`. Production code
is unchanged by this repair. The reviewer used a separate clean worktree at
the exact candidate and a lease for this report only.

This report is introduced in a later report-only commit. The subsequent
canonical software/PASS event binds that exact committed report HEAD as
`reviewed_commit`; it does not relabel the source candidate or certify an
integration rollup. Event and non-rendering handoff commits follow it.

## Concrete attacks and findings

The helper at `tests/test_foundationctl.py:9497` reads the five historical
context groups from each exact pinned Git revision: claims, packets, events,
proof declarations, and Living Mind work registry. It uses the canonical
committed-object batch reader, rejects batch errors and missing required
bytes, checks record IDs and duplicates, and parses fresh record objects.
The direct context dependency set of `living_mind_formal_frontier` matches
those five groups exactly.

The reviewer performed a different bounded loader probe, not the owner's
four developer tests. After loading the historical parent, it changed and
removed claim/packet/event records, cleared proof declarations, and cleared
the nested work-item list. Reloading both the same parent and the other pinned
generated-only descendant exactly recovered the original full context.
Live `validate_program` and `load_records` calls were made fatal during this
probe; neither was consulted. Thus the returned mutable context did not
contaminate later loads or cross-revision data through cached objects.

Four in-memory negative controls also failed closed:

- Duplicate JSON keys were rejected with `ValueError`.
- Record ID/path mismatch was rejected with `AssertionError`.
- Missing committed work-registry bytes were rejected with `AssertionError`.
- A committed-object preload error was rejected before parsing.

The first negative-control harness stopped because it had not included
`ValueError` among expected rejections; the observed duplicate-key rejection
was correct. Correcting only that in-memory expectation allowed the four
controls to complete. No repository bytes were changed by the probes.

An AST comparison confirmed that all three original invariant assertions
remain identical: the exact six generated-only changed paths, equal source
anchors, and final byte-for-byte projection equality. Outside the reviewed
test and the two added methods, the whole module AST is unchanged. The new
contamination regression deliberately supplies the real later operations
packet and requires the production missing-authority failure; it does not
permit filtering live records or suppressing production errors.

A static scan of the test file found no second direct call mixing a patched
historical validation head with live projector context. The other wrapper
calls use current validation or mock the projector itself; the other
`validation_head` patches test history/source-object operations rather than
this projector. This is a bounded call-site inspection, not a proof about
every possible indirect call in the repository.

No blocking defect was found. The helper is a historical fixture loader, not
a full historical program validator. Production still reads and checks its
immutable cutover authorities and committed source bindings. Future projector
context dependencies would require corresponding fixture maintenance; this
review grants no claim of universal historical replay compatibility.

## Preserved attempts and verification limits

The owner reports reproducing the old targeted failure once at clean
`2f1b505b4f7154ee1074ec5ca1d40d656b374910`: 21.118 seconds, ending at
`foundationctl:8318` with
`KeyError: 'program/packets/OPS-DETACHED-FIXTURE-REPAIR.json'`.
This is owner-supplied developer evidence, not a newly observed traceback from
the earlier interrupted V2 gate and not independent referee execution.

The owner reports four focused tests passing at clean `e8ae9f65` in 2.341
seconds: the original pinned generated-only invariant, contamination
regression, source-pathspec scope, and synthetic source-anchor progression.
The reviewer did not duplicate those tests or invoke the projector/generator
during its independent loader probes.

Both prior nursery RED gates, their fuses, attestations and reports remain
immutable. The detached-branch fixture PASS remains separately scoped. This
repair neither rewrites V2's deliberate-cancellation limit nor converts any
earlier result into adoption or scientific evidence.

Only this report and its canonical referee/handoff events belong to this
archive. No production edits, existing-report changes, packet changes,
generated projections, main movement, CI, Lean, readiness, fused gate or
qualification census were performed by the reviewer. Final rollup custody,
exact green readiness, and any separately authorized integration attempt
remain distinct obligations.
