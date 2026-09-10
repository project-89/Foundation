# Evidence-directed repair: materialize current state between revision ticks

Call006 emitted 22 PASS records, the last at about 60 seconds, then remained in
the interval containing series 8 and its following field checks through the
120-second probe. Import was reported as 46.8 seconds. The 75-second host sample
shows main executing through nested interpreter calls, not elaboration. This
localizes the observed slow interval; the exact lower-level cost attribution
is still an inference, not a complete profile of every operation.

The learner represents memory as a function. Repeated updates can retain
function-valued computation chains. Test the minimal performance repair:
materialize the two CURRENT integer coordinates into a pair after each tick,
then expose that pair again as the same two-coordinate state. Mark the pair
constructor noinline to retain a concrete evaluation boundary. Prove universal
expand(materialize k) = k and use it in the unchanged series refinement theorem.
Do not change the sampler, training batch size, tick/admission behavior, tests,
expected values, initial conditions, eight-write count or existing theorem types.

This is authorized by PERFORMANCE_AUTHORIZATION.md and is not a new attempt.
The existing clock, remaining call slots, resource and per-call limits remain.
perf_check.py supports focused build/diagnostics/audit in those SAME slots,
retains all failures and requires an exact successful source/olean pair before
diagnostics or audit. It explicitly validates corrected diagnostic identity
alongside the original freeze; it does not replace or spoof begin.json.
Independent patch/runner review before these calls, exact source/result review
afterward. No source closure without full unchanged diagnostics and owned audit.
