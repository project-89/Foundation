# FORMAL RELEASE DURABLE AUTHORITY REPLAY — FRESH SOFTWARE REVIEW (2026-08-13)

**Verdict: FATAL**

Reviewed work: `LMWORK-0048`  
Exact candidate: `a09199162bb985b33dcb451395445b725356625a`  
Source-and-test commit: `6aa55254e6bea63c85ebd80e54a697e4d4edd8c2`  
Submission event: `20260813T110247Z-LM-CORE-RIG-decision-b11b4edcacbf`  
Reviewer: `fresh-lm-core-software-referee`  
Session: `20260813T110532Z-fresh-lm-core-software-referee-138fd2d5`

This review grants no theorem, experiment, evidence, integration, capability,
promotion, or Living Mind rung credit.

## Decisive defect: the immutable cutover no longer replays

The new durable-authority validator closes the exact cross-work transplant
that killed `LMWORK-0047`, but the candidate regresses the explicitly protected
nine-row immutable cutover. Replaying the unchanged real coordination bus with
the reviewed candidate stops at the frozen `LMFORMAL-0002` release operation

`07ee1bf4e94fcbbdcce0316df919ce238f10ab6f42dbc621e105ff7383d5452d`

with:

`coordination bus corruption: release journal bindings disagree`

The unchanged parent implementations at the `LMWORK-0047` referee candidate,
the `LMWORK-0047` builder candidate, and the overnight convergence branch each
replay the same live bus successfully and return 42 submitted reservations.
The regression is therefore introduced by this candidate, not inherited bus
damage or stale generated views.

The cause is exact. `6aa5525` adds a provider/model equality check inside the
large cross-object binding conditional in
`_validated_release_work_reservations`. That check runs before
`legacy_bindingless_submission` is computed. The total release policy correctly
classifies every old `(formalization, complete, submitted)` row as
binding-required, while all nine lawfully frozen pre-cutover event payloads
contain neither `provider` nor `model`. The new comparison therefore rejects
the first such operation before the existing cutover exception can apply.

This directly violates `LMWORK-0048`'s hard stop requiring every exact
immutable-cutover row to survive. The failure is load-bearing: reservation
replay cannot traverse the actual bus, so scheduler and claim surfaces that
consume it fail closed before reaching current work.

## What survived attack

- The prior fully resealed `LMFORMAL-0012` binding transplant into a synthetic
  `LMFORMAL-0011` complete release is now rejected by
  `_validated_release_work_reservations`.
- The implementation factors one
  `complete_formal_submission_authority_errors` helper across repository and
  journal replay. It includes binding shape, event causality, copied-request
  identity and digest, reconstructed authority/context/profile, candidate
  projection/source identity, historical work scope, and Git ancestry.
- Focused synthetic mutations of request actor, provider, model, session, work,
  claim, execution, packet, authority commit, context, and missing exact event
  introduction reject. Fully resealed forbidden bindings and invalid status /
  queue tuples reject. Synthetic complete, paused, blocked, and failed controls
  pass.
- Fifteen focused journal tests passed. Seven repository/cutover authority tests
  also passed after invoking their correct test class. The earlier seven
  unittest errors were reviewer command-selection errors (the methods were
  addressed through `ProgramValidationTests` instead of
  `FormalFrontierStatusV2Tests`), not product failures; the corrected run passed
  all seven.
- The candidate changes only `foundationctl` and
  `tests/test_foundationctl.py`; it adds no work/event/source special case and
  changes no cutover file, formal science, Lean source, evidence, claim,
  architecture, adapter, rung, or generated view.

These surviving properties are not enough to pass a controller that rejects
its own protected historical authority.

## Required repair

Preserve the new shared complete-authority validator, but make every cross-field
check that depends on post-cutover binding fields occur only after the exact
immutable-cutover classification, or otherwise explicitly derive its
applicability from that classification. Do not add a work-id, operation-id, or
status-shaped exception outside the existing sealed cutover manifest.

Add a focused test that calls `_validated_release_work_reservations` on an
unchanged copy of the real coordination bus (or a byte-faithful nine-operation
cutover fixture) and requires all nine manifest rows to replay. The test must
fail under `6aa5525`, pass after the repair, and remain paired with the closed
fully resealed `LMFORMAL-0012` to `LMFORMAL-0011` transplant adversary. Also
retain the ordinary negative-release, post-cutover sealed-complete, exact event
introduction, and cutover immutability controls.

No adjudication, retry, generated-view mutation, formal work, science, credit,
or main-branch action was performed by this reviewer.
