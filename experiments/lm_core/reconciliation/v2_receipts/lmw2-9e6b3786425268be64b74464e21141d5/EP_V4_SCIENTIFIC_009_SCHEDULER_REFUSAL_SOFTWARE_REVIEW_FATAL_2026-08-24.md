# EP V4 scientific 009 scheduler-refusal software Review — FATAL

Date: 2026-08-24 UTC  
Review kind: `software`  
Verdict: `FATAL`  
Target type: `candidate`  
Target SHA-256: `56e766e7a88c34adec374d5cf0a6c205d89377b03527e370fc79b68770ca39e6`  
WorkSpec SHA-256: `171d647ebfa3f249cb19e22147ec6073dad472de0a61bdae3ff1d1488d575f1b`

## Review boundary

This is a fresh, independent, static, P0-only software Review of the terminal
scientific 009 scheduler-refusal scar. The exact authority is commit
`c6ea0b35f7fdef407b35d2c6119234f65e1fa2c0`, tree
`1c533fd5829f32cb485757791a09b77392bed877`. The sole evidence artifact has
SHA-256 `89635b292d8a41f01c959270160f26416cd2c54ca0d6ed396d84896af10fcf27`
and 2,485 bytes.

The review opened only that hard-redacted scar and safe Review
schema/template material. It did not open or print private launch material,
unredacted path scope, command arguments, environment, receipt bytes, process
output, or any protected basename. It ran no test, validator, strict checker,
renderer, scheduler, preflight, producer, publisher, recovery, or scientific
command. It performed no retry and mutated no canonical authority.

## P0 finding

`P0-DETERMINISTIC-PREDISPATCH-REFUSAL`: the exact scar proves that the sole
governed invocation was consumed by a deterministic scheduler refusal before
executor dispatch. The scheduler admitted dormant-grandfather candidates and
applied finite capacity before explicit selection. The selected work therefore
received `capacity_saturated_before_explicit_selection`, while the mandatory
explicit-single-work acknowledgement for `intersects_frozen_grandfather` was
absent.

This is terminal for this scientific Work. The scar expressly denies retry
authority. Retrying would silently turn a one-invocation preregistered protocol
into an adaptive second attempt and would launder an operator-acknowledgement
failure into scientific execution.

## Static attacks

1. **Dispatch laundering — exploited.** The invocation exit is 2, stdout is
   empty, and the scar classifies the event as a governed pre-dispatch refusal.
   Scientific execution did not begin.
2. **Acknowledgement erasure — exploited.** The refusal binds the missing
   acknowledgement to `intersects_frozen_grandfather` and limits the required
   override to this single Work. No acknowledgement was supplied to the spent
   invocation.
3. **Capacity ambiguity — resisted.** Active, active-conflict, dependency-
   conflict, and globally planned counts are all zero, while grandfather
   conflict count is twenty and the recorded refusal category is capacity
   saturation before explicit selection. The causal classification is not an
   inference from generic resource pressure.
4. **Hidden execution state — resisted.** Lease creation, output creation, RNG
   consumption, RunReceipt publication, scientific execution start, and
   execution-status materialization are all explicitly false or empty.
5. **Secret disclosure — resisted.** The scar records every protected raw
   surface as absent and records no protected value emission.
6. **Retry laundering — resisted.** Invocation count is exactly one and retry
   authority is false.

## Effect census

- Official preflight passed before the invocation.
- Governed run invocation count: exactly one.
- Executor dispatch: false.
- Scientific execution start: false.
- Lease created: false.
- Output created: false.
- RNG consumed: false.
- RunReceipt published: false.
- Execution status: empty.
- Retry authority: false.

## Verdict

`FATAL` for Candidate execution authority, retry, RunReceipt, result Review,
scientific evidence, EP finding, completion, or credit. This verdict does not
invalidate the earlier static qualification Reviews; it records that their
execution-ready authority was consumed without dispatch because the exact
scheduler acknowledgement required at invocation time was absent. The Work
must close blocked, preserving the scar and all false-effect predicates.

