# Shared SH-01 / SH-02 review boundary

The user requested one combined review and merge instead of a merge for
each Lean stage. This branch therefore retains both author candidates
without an intervening integration. This file is a handoff index, not a
referee verdict, native scientific Decision or permission to reset a run.

## Contents and order

1. SH-01: `Foundation/Rung0_Substrate/BoundedLocalAssociationLearning.lean`
   at proof commit `8da5f41359a673999a00252b98f1f6b7465f363b`, handoff
   `c83f700a93a89be8c054117f7e5b0739b3de08e0`.
   Full target/coverage and immutable evidence are in
   `docs/EP_RUNTIME_BRIDGE_SH01_2026-09-08/RESULT.md` and
   `AUTHORING_CLOSEOUT.json`. Source hash:
   `a5b4a758e8dad4f36dea338ed910249a9f7e679693784ac87a0f3ee897c4ead1`.
2. SH-02: `Foundation/Rung0_Substrate/ObservedSuccessorAssociationLearning.lean`.
   Frozen authoring scope commit `45a38877cf2c945dd58a8a42c8347d0168c222e0`;
   full target/coverage and new immutable evidence are in this directory.
   Source hash:
   `0a2c048c3efac75dc5f796314f8d5fa5c32448afec40b0e4d2b315f36f9ae90b`.

Both are on `codex/sh01-preparation-20260907` in
`/Users/parzival/workspace/foundation-substrate-hybrid-roadmap`.
Expected main at authoring is
`547c46d8e7777822f5dff88f9a932fda40ac6f16`; verify current refs again before
integration. The two closed authoring attempts have separate immutable
budgets; neither is a scientific execution and neither may be reset as a
convenient validation command.

## One review, ordered decisions, one integration gate

An independent reviewer should assess the SH-01 statement and all nine
SH-01 obligation groups first, then the seven SH-02 groups and dependency
identity. One combined report can contain both findings. Acceptance of
SH-02 cannot borrow an unaccepted or materially changed SH-01 result.
Any required native acceptance/registration remains separately explicit;
bundling changes the review/integration cadence, not scientific status.

Keep per-module compiler evidence and the final joint owned-axiom audit.
Include `AUDIT_REPAIR.md` and both audit implementations in that review:
the original audit call 004 timed out, and the one additive single-pass
correction was charged to the same immutable authoring budget. The failed
receipt remains evidence; no proof statement or audit acceptance predicate
was relaxed to obtain a result.
Before requesting independent review, prepare the exact owner-scoped
integration candidate and run `foundationctl review-readiness` as prescribed
by `docs/REVIEW_GATE_PROTOCOL.md`. The final reviewed candidate then gets
one fused `review-run` and, only on its exact green attestation, guarded
`review-cutover`. Do not manually loop the full CI, self-author an
independent referee report, merge an unreviewed intermediate or silently
promote scratch modules into capability evidence.

Neither the readiness gate, independent review, fused certification nor
cutover has been performed by this authoring handoff. Main is unchanged.
SH-03 physical actuation is the next separate proof boundary after this
bundle; SH-04/05/06 and a runtime/hybrid run are not included.
