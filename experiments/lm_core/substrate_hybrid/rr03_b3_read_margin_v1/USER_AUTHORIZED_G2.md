# RR03-B3: user-authorized additional bounded proof repair

This note precedes any generation-2 proof edit or execution. Architecture is
unassigned; LMHYP-0043 remains at its existing tier, with no new credit.

## Explicit exception and preserved history

After the coordinator asked, “Do you authorize one additional bounded repair,
formal verification, and independent review, keeping the theorem statements
and checker unchanged?”, the user replied on 2026-09-15:

> Yes. I authorizing most things you need to do short of major deletions.

Interpret this as permission for that additional bounded pass and ordinary
implementation toward the existing transformer experiment, not a waiver of
verification, a successful result, unlimited retries, or major deletion.
The prior blocked Decision remains true of generation 1 and is never edited:
`ae21fe75154bff1685a99f5f7d461af4f867d037ea3e748fb8f6f35013a65640`.
Retain both failed Candidates, both FATAL reports, raw receipts and streams,
and the original correction Decision in their immutable ancestry.

Work stays `lmw2-f23ff5e694c6c2b613702af2fe65d3a6`; no new Work identity may reset
its history or review count. The independent adjudicator must publish a
prospective correcting Decision using the explicit user exception before a
generation-2 WorkSpec is published or the new formal command executes.

## Exact proposed repair

Generation-1 source SHA256 is
`1c859c2e748febeb30d10fda43bcefbcbaeb80e155b7a484bb321f312c6862d1`.
Its saved Lean transcript leaves two goals in `same_tape_cutoff_identity`:
the pointwise lazyStep equality after cutoff rewriting, and the outer
foldl/count equality after step-function rewriting. Both displayed goals have
identical sides. The proposal is to insert `exact Eq.refl _` after each of
the two existing `simp only` steps in that proof body. This is an untested
proof-closure proposal, not a claim that the compiler accepts it.

No other proof body, statement, definition, premise, theorem inventory, import,
option, axiom allowlist, checker, test, inherited B1 source or helper changes.
Freeze the exact source and assembled-input byte counts and SHA256 before
execution; preserve all 64 declaration markers and 37 axiom commands. Add this
note's pin and actual author/Decision custody to the same-Work successor.

## Bounded execution and acceptance

One generation-2 formal invocation with outer timeout at most 650 seconds,
within the original 900-second aggregate allowance after approximately
241.943 seconds used by the two failed invocations. Preserve 16,384 MiB Lean,
one thread, serial elaboration, 24 GiB cooperative sampled RSS, 20 GiB free
disk floor and 16 MiB streams. The unchanged 870-second internal literal is
subordinate to the tighter outer limit. Use the existing verified COW cache,
authenticated supplement, no-build dependency preflight and owned Lean audit.
No pre-run compiler probes, extra test run, cache rebuild or alternate attempt.

The user's exception supplies one additional independent SOFTWARE/formal
review and distinct Decision, explicitly beyond the two consumed reviews;
it does not pretend the native default counter has reset. Acceptance still
requires exit 0 and all 37 unique actual reports within the original axiom
allowlist, exact source/input identity, complete accounting and clean closure.
Failure remains failure and cannot be relabeled as partial acceptance.

Only after that acceptance and required placement may the separately frozen
B4 implementation/qualification and bounded transformer pilot proceed under
their own gates. No inference, pilot result, registry promotion, oscillator
advantage, general capacity or infinite-learning claim is created by this note.
