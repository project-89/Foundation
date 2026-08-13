# Release-expiry authority replay software review — 2026-08-13

## Verdict

**PASS**, creditless, for the exact source commit
`35c714fcebf7b7a2bb479f736179045f2f188131` (tree
`4335ceb0a57a1d9d70a5aaa717f46a1fc4109540`). The repair preserves release and
reservation-disposition authority that completed before a lease boundary when
automatic expiry is observed later. It does not extend authority beyond that
boundary, rewrite a coordination-journal byte, or grant scientific, formal,
experimental, integration, capability, packet, or rung credit.

This review covers the exact delta from parent
`1e83c704e80734731b36430c1eb4c0d3e3b4115e` to the reviewed commit: only
`foundationctl` and `tests/test_foundationctl.py`. The later handoff at
`9028e1a12d43e35bb2b9b6afe82c0aa2e4b54597` is custody context, not part of the
reviewed source object. No verdict is made here about unrelated Lean, science,
generated, registry, or evidence content already present in the reviewed tree.

## Defect reproduced

`active_sessions()` records an expired session's `ended_at` as the time expiry
was *observed*. That timestamp may be arbitrarily later than `expires_at`.
Before this repair, release and disposition replay treated that observation
timestamp as the authority upper bound and then rejected it for exceeding the
lease. A lawful operation completed before expiry could therefore be
retroactively poisoned merely because the next observer arrived late.

The committed shared release reservation for LMFORMAL-0012 exhibits exactly
this shape: its release completed before the session's expiry, while lazy
expiry was recorded later. On the repaired bytes, the immutable operation
replays and `lm-schedule --json` succeeds without editing the journal or session
record.

## Source audit

The new `session_authority_upper` function has a total case split over every
status admitted by `validate_session_record`:

- `expired`: requires a terminal observation at or after `expires_at`, then
  returns `expires_at` as the authority ceiling;
- `active`: rejects a terminal timestamp and returns `expires_at`;
- ordinary terminal states (`complete`, `paused`, `blocked`, `failed`): require
  `ended_at` and reject it if it exceeds `expires_at`, then return `ended_at`.

Missing, malformed, or impossible timestamps fail closed as coordination-bus
corruption. The helper is applied symmetrically to release replay and
reservation-disposition replay. The old redundant condition
`session_upper > expires_at` is removed only after the helper makes that state
unrepresentable: the returned ceiling is never later than expiry.

The downstream ordering remains strict and load-bearing. Release replay still
requires

`session_started <= claim_started <= event_at <= claim_ended <= authority_upper`,

and disposition replay still requires

`session_started <= disposed_at <= authority_upper`.

All actor, role, packet, branch, base-ancestor, context, claim, registry,
preimage/postimage, event, and digest bindings remain unchanged.

## Adversarial checks

I independently reviewed and executed the focused regression family against
the candidate lineage:

1. lawful release plus late expiry observation remains replayable;
2. `expired` with `ended_at < expires_at` is rejected;
3. ordinary terminal authority after `expires_at` is rejected;
4. lawful reservation disposition plus late expiry observation remains
   replayable;
5. the disposition-side mirrors of the two impossible terminal-time cases are
   rejected;
6. the historical formal-submission fixture remains isolated from later real
   submissions.

All six focused checks passed in an independent run (28.907 seconds). The two
disposition-side impossible-time cases are encoded on the descendant test-only
commit `981d0d871c2fe9cd814d5516c7db572e8933b8bb`; they exercise unchanged source
bytes from this candidate and are evidence for this review, not part of the
reviewed source commit.

The submitted handoff separately records three original focused regressions,
strict validation at 30 claims / 19 packets / 840 events / 18 organs / 292 Lean
nodes, current program views, and successful replay of the previously poisoned
reservation. I also confirmed `git diff --check` on the exact source delta.

## Scope and residual

The repair proves only the control-plane invariant that expiry *observation*
time is not authority time. It cannot establish that a mutation happened online
rather than being faithfully reenacted, nor does it authenticate the host
clock beyond the existing coordination contract. Those are unchanged custody
boundaries.

An actor able to fabricate coordination files could still fabricate status and
timestamps; this patch does not pretend otherwise. Crucially, even a fabricated
late `expired` observation cannot extend accepted authority past `expires_at`.
The repair therefore removes the false retroactive invalidation without
opening a late-write path.

## Decision

**PASS.** The exact source commit is fit for convergence and later trusted,
creditless integration. Generated views may be settled separately after all
concurrent reviewed descendants converge. No claim or research credit follows
from this review.
