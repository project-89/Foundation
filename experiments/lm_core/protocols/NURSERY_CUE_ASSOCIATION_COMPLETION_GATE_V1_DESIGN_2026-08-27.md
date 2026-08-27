# NURSERY_CUE_ASSOCIATION_COMPLETION_GATE_V1

Status: frozen seedless deterministic engineering design; credit-false.
Evidence input is immutable P2/P4 localization result SHA-256
`83695d5190e0f4dc26cea7ea638dafb9f8ea6d604b79b2694e01abd981080c4a`.

## Question and scar boundary

Ask whether keeping the commanded source cue active while the carrier completes
turns the failed P4 autonomous plasticity endpoints into discriminative local
labels.  Hold the learning rule fixed across completion gates.

The predecessor's dynamic `neutral` state spliced source phasor `s0` into an
output already at `h_d`; that state is not one carrier mode and invalidated the
carrier control.  This assay repairs the measurement interface by starting
every dynamic cell at the complete stored state `h_d`.  It does not invent or
validate a carrier null.  `s0=(1,...,1)` appears only in the static scalar
`||A s0/7||/sqrt(7)` and is never evolved.

## Exact teacher replay and completion fork

Use only P2 and P4, zero perturbation, clamp order `(8,4,2,1)`, and target order
`1..P`.  At presentation `n`, replay the exact activated teacher endpoint

`e_n = Phi^0.25(C_P + source-cue(h_t,8) + output-teacher(h_t,k_n)
                 + association(A_base[n-1],8))(cue_initial(t,d,0))`,

where `d=t mod P+1`.  Only the baseline autonomous CRM updates `A_base`, so
neither diagnostic arm can change a later teacher endpoint.  All 24 transient
digests and baseline CRM digests must match result `83695...`.

Branch each identical `e_n`:

- `c_A = Phi^20(C_P)(e_n)`, the activated carrier-only completion;
- `c_H = Phi^20(C_P + source-cue(h_t,8))(e_n)`.

The held branch uses the all-seven source mask, zero association gain, zero
output-teacher gain, no output clamp, exact `dt=0.005`, and the shared product
carrier.  Its cue affects the output only through the carrier.

For either branch let `x=exp(i source)`, `y=exp(i output)`.  Starting at zero,
the literal CNLMS update is

`q=A x/7; A <- A + (y-q) x^H`.

Current-sample interpolation residual must be at most `1e-12`.  There is no
averaging, decay, clipping, regularization, pseudoinverse, target bank, scaling,
sweep, or branch feedback into the frozen teacher stream.  Autonomous and held
CRM running means are recorded as static audits only and receive no dynamic
cells.

## Four dynamic fields and exact census

Fields are `(A0,BLS,ACNLMS,HCNLMS)`, with

`BLS = sum_t u_t s_t^H`, `BLS s_t/7=u_t`, and
`||BLS||_F=7 sqrt(P)`.

For all fourteen ordered `(P,t,d)`, each field gets one correct-cue cell from
the identical full state `h_d`: 56 cells.  For each of the six unique `(P,d)`
starts, each field gets one deduplicated no-cue retention cell: 24 cells.  A
correct pulse applies source cue `h_t` at strength 8; a no-cue pulse has cue
strength zero.  Association strength is 8 for 20 seconds, followed by 20
seconds of carrier-only release.  There are exactly 80 dynamic cells, 160
pulse/release receipts, 48 completion receipts, and 208 compact endpoint
receipts total.  There is no mismatched arm and no dynamic `s0` arm.

## Metrics and gates

Record source/output completion fidelity and median target error; one
circular-mean source representative per target; representative validity, Gram
rank at `1e-12`, coherence, and singular values; final label-fit fidelity and
median residual; CNLMS interpolation residuals; commanded-map signed gain,
response error and cross-mode leakage; static `s0` response; pulse/release
target fidelity and error; release drop; paired advantage over `A0-correct` and
same-field no-cue; and no-cue distractor retention/false-target fidelity.

Frozen thresholds are fidelity `>=0.75`, error `<=0.25`, release drop `<=0.05`,
paired advantage `>=0.30`, false-target fidelity `<=0.25`, signed map gain
`>=0.75`, crosstalk/coherence/static-`s0` response `<=0.25`, and algebraic
tolerance `1e-12`.  Completion-gate effect additionally requires P2 held
non-regression, reproduced autonomous P4 output-label failure, held P4 source
and output passage, held-versus-autonomous P4 output advantage `>=0.30`, and P4
output-fidelity lift `>=0.30`.

## Frozen first-true terminal order

1. `INVALID_COMPLETION_GATE_DIAGNOSTIC`
2. `FROZEN_TEACHER_ENDPOINT_REPLAY_MISMATCH`
3. `AUTONOMOUS_COMPLETION_REPLAY_MISMATCH`
4. `CARRIER_COMPATIBLE_HD_RETENTION_FAILED`
5. `BOUNDED_COMMAND_ADDRESS_TRANSPORT_FAILED`
6. `SOURCE_HELD_COMPLETION_SOURCE_CONTROL_FAILED`
7. `SOURCE_HELD_COMPLETION_OUTPUT_LATCH_FAILED`
8. `SOURCE_HELD_COMPLETION_GEOMETRY_FAILED`
9. `COMPLETION_GATED_CNLMS_UPDATE_FAILED`
10. `SOURCE_HELD_CNLMS_STATIC_S0_LEAKAGE`
11. `SOURCE_HELD_CNLMS_COMMAND_MAP_FAILED`
12. `SOURCE_HELD_LABELS_NO_DYNAMIC_TRANSPORT`
13. `AUTONOMOUS_COMPLETION_SUFFICIENT_ON_VALID_HD_STARTS`
14. `SOURCE_HELD_COMPLETION_REPAIR_SUPPORTED`
15. `COMPLETION_GATE_EFFECT_NOT_LOCALIZED`

Tokens 4 and 5 own carrier-compatible address/transport controls and cannot be
reinterpreted as label-latch failures.  Token 7 owns the completion-label
latch.  Token 10 is only static map leakage and does not establish a dynamical
null defect.

## Bounds and claim ceiling

No RNG call, scientific seed, P3/P5 evaluation, preserved-run read, parameter
selection, retry, publisher, lease, or governance mutation is allowed.  The
hard internal wall is 90 seconds and stable JSON is at most 512 KiB.  The result
can localize exact zero-start P2/P4 mechanics and nominate one candidate repair.
It grants no scientific or learned-recall credit, stochastic robustness,
frontier, generalized learning, capacity, growth, biological-memory, Nursery,
Living Mind, architecture, safety, or capability claim.  Any nomination must
face a separately preregistered fresh disjoint scientific cohort.
