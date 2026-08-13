# FORMAL NEGATIVE RELEASE BINDING — FRESH SOFTWARE REVIEW (2026-08-13)

**Verdict: FATAL**

Reviewed work: `LMWORK-0046`  
Exact candidate: `cb10d6bb862199bf1d307953c4ae593a4bddd8c6`  
Source and tests: `e4809a196274fc238f6a534d8caee7a32fa5dfe8`  
Submission event: `20260813T092741Z-LM-CORE-RIG-decision-49e33f0deaf4`  
Reviewer: `fresh-lm-core-software-referee`  
Session: `20260813T093407Z-fresh-lm-core-software-referee-163722fb`

This review grants no theorem, experiment, evidence, integration, capability,
promotion, or Living Mind rung credit.

## Decisive defect

The repository event replay and release producer share
`formal_release_binding_policy`, but the independent coordination-journal replay
in `_validated_release_work_reservations` does not call either that classifier or
`formal_release_event_binding_errors`.

I copied the real coordination bus, first replayed it unchanged, and obtained 40
valid submitted reservations with the blocked `LMFORMAL-0013` release correctly
absent. I then modified only the copied real operation
`429aecf4c90a24855d2a3e17d4cac769b73515414e40c4a3f73b87c45a8da871`:

1. attached a schema-valid, existing `formal_submission` object to its blocked
   release event;
2. added the matching provider/model fields;
3. recomputed the event content digest, recovery postimage digest, and release
   request digest including the formal request id; and
4. replayed the complete copied coordination bus with
   `_validated_release_work_reservations`.

The mutation was accepted: `MUTATION_ACCEPTED 40 False`. The final `False` only
means the blocked item did not become a submitted reservation. The replay raised
no corruption error even though `(blocked, blocked)` is binding-forbidden. Thus a
forbidden binding can survive the durable release journal while repository replay
would reject the corresponding event. This violates the work item's shared-policy
requirement and its explicit stop conditions that a negative formal release cannot
carry a request or binding and that producer/replay conditionals may not drift.

## What survived attack

- The classifier is total over the intended formal status/queue product.
- Producer preflight and repository-event replay use the same classifier.
- Candidate census isolation is correct: paused, blocked, and failed releases do
  not enter the formal candidate census.
- The immutable cutover remains unchanged and its nine binding-less positive
  submissions remain the exact exception.
- No `LMFORMAL-0013`, source-path, or incident-specific special case exists.
- The normal sealed complete-formal control still passes.
- Focused tests for the classifier, binding matrix, negative event replay,
  forbidden request arguments, blocked journal construction, positive sealed
  release, and legacy cutover passed. `check --strict` passed. Generated-view
  staleness is inherited and is not this verdict's cause.

## Required repair

The journal/reservation validator must apply the same shared classifier to the
decoded exact release event and committed work record before accepting the
journal, and it must reject required/forbidden binding mismatches and invalid
tuples after full resealing. Add ordinary journaled paused, blocked, and failed
round trips plus fully resealed forbidden-binding and invalid-tuple mutations.
The complete sealed submission path and immutable cutover must remain unchanged.

No adjudication or retry was performed by this reviewer.
