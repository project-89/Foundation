# B16 sole prospective design clarification

Initial independent design Review HOLD at
`4b809be2b6ff939da189ab4649d4a74424405ced`, by
`fresh-lm-core-software-referee`, identified the two boundary ambiguities below.
No new implementation, proof search, fixture, cue or runtime execution occurred.

1. **Bind the actual consumed score.** R<=1/64 means the exact rational error
   of the parsed binary64 Rust-reported score that the bit converter actually
   consumes, against the exact current-bank score. Independently reconstruct
   128*tan(angle) from saved f32 phase bits and check its linkage to the reported
   score within the inherited2-ulp allowance. Also retain the reconstructed
   error ruler. Both score errors must pass<=1/64 for evolved feedback/queries;
   never substitute the reconstructed value or exact bank score into an update.
   Freeze this identity in the trace, post-hoc auditor and Lean assumptions.
   Conversion's Q bound composes with the consumed-score R, not a nearby value.

2. **Typed failures and atomicity.** Missing, malformed, nonfinite, out-of-domain
   or `execution_failed` reader responses, stream/transport/supervision failures,
   and invalid conversion certificates are fatal to the one-shot run. They
   cannot become zero, an unknown score, a bank refusal, a retry or fallback.
   Work on an observation-local copy: a fatal error discards BOTH bank changes
   and its temporary clock/expiry changes, even if the current-bank candidate
   was already complete when history failed. Preserve prior persisted checkpoint,
   attempted input/temporary state, partial current/history traces, raw bytes
   and paid/unverified/unknown costs, then abort without continuing other arms.
   No individual bit commits. Ordinary declared arithmetic/coordinate/capacity/
   codec refusals remain bank-local; independent history processing continues,
   and attempted-time expiry/clock commits with the completed observation even
   if both bank attempts refuse. Invalid public inputs leave all state unchanged.

Fixture10 additionally covers typed malformed/missing/nonfinite/failed reader
responses and failure on the history callback after a completed current-bank
candidate; verify observation-wide atomicity and retained partial trace. These
are pure injected failure cases inside the already frozen fixture identity,
not extra live requests. The26-fixture/14-live-request census is unchanged.

Preserve both B14 geometry floors (residual energy AND cue-dot-residual
normalizer >=S^2/64), and the4*S residual guard after every projection subtraction.
`q.verify` and any exact bank-score diagnostics belong only in qualification
or the post-hoc evaluator, never treatment admission or live score selection.
Normal runtime protocol/type/resource validation is not an exact-score oracle.

Frozen and severed feedback both produce zero: they are two implementations of
the same numerical feedback ablation, not independent learning mechanisms.
All counters, thresholds, dynamics, arms, full denominators, budgets and
conjunction-only qualification gates are unchanged. This remains fresh digital
protected learning with phase feedback, not native oscillator plasticity.
