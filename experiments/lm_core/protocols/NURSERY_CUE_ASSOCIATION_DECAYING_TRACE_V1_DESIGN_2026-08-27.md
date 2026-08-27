# NURSERY_CUE_ASSOCIATION_DECAYING_TRACE_V1

Status: frozen seedless deterministic engineering diagnostic; credit-false.
Direct evidence is output-latch result SHA-256
`48e237351c69d9f7f90ceae73169d2a9c0d36edf40a2cf17749735a2c6174f73`,
whose first-true terminal is `OUTPUT_TEACHER_LATCH_REPAIR_SUPPORTED`.

## Frozen question and replay

Can the ideal 20-second seven-cell local teacher sample-and-hold be replaced by
one bounded, event-written exponential trace without losing its
passage-to-CNLMS-map-to-transport chain?

Replay exactly P2 and P4, zero perturbation, clamp order `(8,4,2,1)`, target
order `1..P`, distractor `d=t mod P+1`, `dt=0.005`, and the predecessor's
baseline teacher stream.  All 24 transient digests, all source-held `S20`
completion digests, and all ideal-latch `L20` digests and final associations
must match the immutable predecessor.  The internal autonomous observation
needed to advance that frozen teacher stream is not a diagnostic branch and
emits no endpoint receipt.

## One local trace, no sweep

At the falling edge of the already-local output-teacher channel, capture only
its seven unit phasors:

`z_j=exp(i*phi_teacher,j); e_j(0+)=z_j`.

During source-held completion,

`de_j/dt=-e_j/tau`, with `tau=20/ln(2)` seconds.

The exact integration-step update is

`e_j[k+1]=rho*e_j[k]`, `rho=2^(-0.005/20)`.

The output contribution is

`8*Im(e_j*exp(-i*theta_output,j))`.

The trace therefore falls from unit amplitude to exactly one half across the
20-second completion, with normalized integrated exposure
`10/ln(2)=14.426950408889635` seconds.  It is never divided by its evolving
modulus.  The completion API accepts a seven-cell source cue and a seven-cell
teacher trace, never a target id or bank.  The trace is discarded before CNLMS
and recall.

Branch each transient into `(S20,E20,L20)`: source held without a trace, source
held with this exponential trace, and source held with the exact ideal latch.
Each branch starts its own association at zero and uses only literal CNLMS:

`q=A*x/7; A <- A + 7*outer(y-q,conj(x))/(x^H*x)`.

Current-sample interpolation residual is at most `1e-12`.

## Fields and exact census

Dynamic fields are `(S20,E20,L20,BLS)`.  `BLS=7*U*pinv(S)` remains only a
bounded commanded-map/transport ceiling.  It is not the candidate mechanism.

For each field run all fourteen ordered P2/P4 correct-cue `(t,d)` starts and
six deduplicated no-cue starts.  Every initial state is exactly full `h_d`.
Pulse applies source cue strength 8 and association strength 8 for 20 seconds;
release is carrier-only for 20 seconds.  No teacher or trace exists at recall.

The frozen census is 24 teacher receipts, 72 diagnostic completion receipts,
80 dynamic cells, 160 pulse/release receipts, and 256 compact endpoint
receipts total.

## Metrics and gates

Audit capture modulus/phase, exact exponential samples at `(0,5,10,20)`,
monotonic amplitude, terminal amplitude `0.5`, integrated exposure, and maximum
drive.  Record completion source/output fidelity and median error; source
representative validity, Gram rank/coherence/singular values; final CNLMS fit;
static commanded gain, response error, crosstalk, neutral response and norm;
and correct/no-cue pulse and release metrics.

Thresholds remain: fidelity `>=0.75`, error `<=0.25`, release drop `<=0.05`,
paired relative-error advantage and fidelity lift `>=0.30`, false-target
fidelity `<=0.25`, signed gain `>=0.75`, crosstalk/coherence/static-neutral
response `<=0.25`, and algebraic tolerance `1e-12`.  Association norm is at
most `2*7*sqrt(P)`.  P2 candidate fidelity may drop at most `0.05` from S20.
Support requires the candidate's complete P2 non-regression and P4
passage-to-map-to-transport chain.

## Frozen first-true terminal order

1. `INVALID_DECAYING_OUTPUT_TRACE_DIAGNOSTIC`
2. `FROZEN_TEACHER_ENDPOINT_REPLAY_MISMATCH`
3. `SOURCE_HELD_NO_LATCH_CONTROL_MISMATCH`
4. `IDEAL_LATCH_CEILING_REPLAY_MISMATCH`
5. `CARRIER_COMPATIBLE_HD_RETENTION_FAILED`
6. `BOUNDED_BLS_CEILING_FAILED`
7. `LOCAL_TRACE_WRITE_CONTRACT_FAILED`
8. `LOCAL_TRACE_DECAY_CONTRACT_FAILED`
9. `COMPLETION_CNLMS_UPDATE_FAILED`
10. `P2_DECAYING_TRACE_NONREGRESSION_FAILED`
11. `DECAYING_TRACE_COMPLETION_SOURCE_CONTROL_FAILED`
12. `DECAYING_TRACE_COMPLETION_PASSAGE_FAILED`
13. `DECAYING_TRACE_PASSAGE_NO_COMMAND_MAP`
14. `DECAYING_TRACE_MAP_NO_DYNAMIC_TRANSPORT`
15. `DECAYING_OUTPUT_ELIGIBILITY_TRACE_REPAIR_SUPPORTED`
16. `MECHANISM_NOT_LOCALIZED`

Contract and replay failures repair instrumentation only.  P2 failure rejects
this exact trace.  P4 source failure owns unwanted back-coupling; passage
failure says this exact half-life/dose is insufficient despite the ideal
ceiling; passage without a map owns label geometry/CNLMS; and a map without
transport owns the field-to-dynamics interface.  Only token 15 nominates the
exact seven-state trace for later production integration.

## Hard wall and claim ceiling

Exactly one half-life and no decay comparator, sweep, retry, adaptation, RNG
call, scientific seed, P3/P5, frontier, preserved-run access, publisher,
governance mutation, or trace at recall is allowed.  Internal wall is 120
seconds and stable JSON at most 512 KiB.

The result can localize only exact zero-perturbation P2/P4 mechanics.  It grants
no scientific result, learned recall, generalized learning, capacity, growth,
Nursery, Living Mind, architecture, safety, capability, biology, biological
memory, or biological plausibility claim.  A nominated implementation must
face a separately frozen fresh disjoint scientific cohort.
