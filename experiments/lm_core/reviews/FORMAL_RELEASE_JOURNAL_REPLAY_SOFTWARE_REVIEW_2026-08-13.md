# FORMAL RELEASE JOURNAL REPLAY — FRESH SOFTWARE REVIEW (2026-08-13)

**Verdict: FATAL**

Reviewed work: `LMWORK-0047`  
Exact candidate: `88d66d2dafae283e6cb65f7a557c3a27e0b19d04`  
Source commits: `89c5eac40262dd51fc73dd5fdd72070ee9539053`,
`2d52306b24d20d543af58c7b3f2cdd9e244c6174`  
Submission event: `20260813T102138Z-LM-CORE-RIG-decision-b2586d89eeae`  
Reviewer: `fresh-lm-core-software-referee`  
Session: `20260813T102859Z-fresh-lm-core-software-referee-9444a5d3`

This review grants no theorem, experiment, evidence, integration, capability,
promotion, or Living Mind rung credit.

## Decisive defect

The candidate closes the exact forbidden-binding hole that killed
`LMWORK-0046`, but the journal replay still validates only a formal binding's
shape, not its causal identity. A valid sealed request can be transplanted
between formal work items and survive a fully resealed coordination journal.
This directly violates `LMWORK-0047`'s cross-work stop condition.

I copied the real 301-operation coordination bus. The unchanged copy replayed
to 41 submitted reservations, with the blocked `LMFORMAL-0013` release absent.
I then changed only the copied complete release operation
`6e1e98d2da317a5d0e60100fbd0563adfcb87369699802ebb8d5f0babf17aea0`
for `LMFORMAL-0011`:

1. replaced its `formal_submission` with the complete valid binding from
   `LMFORMAL-0012` operation
   `b2fe31e958994f138fd3a1fa1ef6d30af5ac80e580fa1ce03acdce294efc2c32`;
2. carried the donor provider/model fields;
3. recomputed the event `content_sha256`, canonical event postimage and its
   recovery digest; and
4. recomputed the release `request_sha256` with the donor formal request id.

The resealed mutant operation has SHA-256
`401e9ba9a45b01c50e9cb2170e23936dc91047bcb2bd2978327a059d23ac3448`,
event content SHA-256
`3bfc7d68619b40fbed6d1a5942830e6429c18fc6bbe360d0eddc57d54668d96e`,
event-postimage SHA-256
`d47159d45f6818d6ee2ceb123343873a5b72abcf0b9250835e1b255229ea4d56`,
and release-request SHA-256
`3c8d6f33185daaff3f0de9ecafbb6bae31fd0040dc04bd1c5c5ea4fe4aa262c4`.

`_validated_release_work_reservations` accepted it and returned 41
reservations including `LMFORMAL-0011`. Yet the accepted event names
`LMFORMAL-0011` while the copied request identity names `LMFORMAL-0012`; the
event commit is `34fb7ad9c981591c91b03b0586b02c9188ad21d6`, while the request authority is
`0da942d2787bfae6fe43391e3b47480c0355ca8b`. The existing causal validator
independently reports all three expected faults: payload authority mismatch,
event-commit authority mismatch, and absent sealed-authority ancestry.

The cause is exact: `_validated_release_work_reservations` calls
`formal_release_event_binding_errors`, which classifies status/queue and checks
only `formal_submission_binding_shape_errors`. It does not run the durable
request identity, candidate projection/source, authority, or causal checks
that repository replay applies. Thus repository replay and journal replay
still disagree after full resealing.

## What survived attack

- Replaying the prior `LMFORMAL-0013` blocked-operation adversary with a valid
  attached binding now fails with `formal_submission is forbidden`; the
  decisive `LMWORK-0046` incident is closed at its exact shape.
- Ordinary complete, paused, blocked, and failed synthetic journal cases pass;
  fully resealed forbidden bindings and the tested invalid tuples fail.
- The real copied bus replays unchanged, existing submitted reservations remain
  available, and `LMFORMAL-0013` remains outside the reservation set.
- The nine immutable pre-cutover binding-less positive events remain frozen;
  the candidate changes neither cutover file nor any formal science or Lean
  source.
- The source commits change only `foundationctl` and
  `tests/test_foundationctl.py`; the submission and handoff commits add only
  their lifecycle events. No work-id or `LMFORMAL-0013` special case was added.
- Focused policy/journal/cutover tests and `foundationctl check --strict` pass.
  Generated program views are inherited-stale; that is not this verdict's
  cause.

## Required repair

Journal replay must validate a required formal binding's exact durable request,
identity, authority, candidate projection/source, and event causality—not only
its shape—against the decoded event and its exact historical work/claim
authority. Factor or invoke the same fail-closed binding authority check used by
repository replay without weakening the nine frozen cutover exceptions.

Add fully resealed cross-work and cross-authority substitutions to the journal
tests. At minimum, transplant a valid binding between two real complete formal
releases, update every dependent digest/request field, and require
`_validated_release_work_reservations` to raise corruption rather than return
the target reservation. Preserve the now-working forbidden-binding rejection,
ordinary negative round trips, complete sealed control, immutable cutover, and
all existing source/request identity checks.

No adjudication, retry, generated-view mutation, formal work, or main-branch
action was performed by this reviewer.
