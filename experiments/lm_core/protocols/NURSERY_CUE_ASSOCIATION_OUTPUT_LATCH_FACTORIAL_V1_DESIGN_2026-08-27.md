# NURSERY_CUE_ASSOCIATION_OUTPUT_LATCH_FACTORIAL_V1

Status: frozen deterministic engineering diagnostic; seedless and credit-false.
Direct evidence input is completion-gate result SHA-256
`f45bf5e635af82e495575a3cc6392a6ee1a4fb02ab331781c2826c061fbb767c`,
whose first-true terminal is `SOURCE_HELD_COMPLETION_OUTPUT_LATCH_FAILED`.

## Question and exact replay

The predecessor fixed P4 source completion (fidelity 1.0, median error
0.012072465057996893) while output completion remained failed (fidelity 0.0,
median error 1.5822741016715947).  P2 remained perfect, and the bounded command
field transported both P2 and P4.  This assay separates three remaining local
explanations: completion was merely too short; the already-present
source-to-output field was removed too early; or the output needs a short-lived
teacher trace.

Replay exactly P2 and P4, zero perturbation, clamp order `(8,4,2,1)`, target
order `1..P`, distractor `d=t mod P+1`, `dt=0.005`, and the exact baseline CRM
teacher stream.  Its 24 transient endpoint digests and baseline association
digests must match the predecessor.  Diagnostic branches never feed into that
stream.

## Six completion branches

For exact transient `e_n`, carrier vector field `C_P`, held source cue `S_t`,
and frozen pre-presentation baseline association `A_base[n-1]`, form:

- `A20 = Phi^20(C_P)(e_n)`;
- `S20 = Phi^20(C_P + S_t)(e_n)`;
- `D40 = Phi^20(C_P + S_t)(S20)`;
- `C20 = Phi^20(C_P + S_t + G(A_base[n-1]))(e_n)`;
- `L20 = Phi^20(C_P + S_t + L(z_n))(e_n)`;
- `CL20 = Phi^20(C_P + S_t + G(A_base[n-1]) + L(z_n))(e_n)`.

Thus `(S20,C20,L20,CL20)` is exactly coupling off/on by latch off/on,
with source held in every factorial cell.  `D40` is the sole duration contrast;
its 20-second midpoint is exactly `S20`.  `A20` and `S20` must reproduce all
predecessor state and CNLMS fixtures.

`G` is the activated source-to-output association drift at strength 8, with the
all-seven source mask and immutable pre-presentation `A_base[n-1]`.  It is neither updated nor
replaced by the diagnostic CNLMS matrix.

The latch is seven local unit phasors copied from the output teacher channel at
teacher offset: `z_n,j=exp(i*h_t,7+j)`.  For exactly 20 seconds output cell `j`
receives `8*Im(z_n,j*exp(-i*theta_7+j))`.  The completion operator receives the
seven phasors, never a target integer or target bank.  The trace expires before
recall.  This perfect finite sample-and-hold is an engineered ideal local
eligibility-latch ceiling.  It is not evidence of biological plausibility and
grants no biological claim.

After completion, every branch starts its own association at zero and uses only
the literal CNLMS update

`q=A*x/7; A <- A + 7*outer(y-q,conj(x))/(x^H*x)`.

No algebraic simplification of the literal expression is allowed.  Current
sample interpolation residual is at most `1e-12`.

## Fresh transport and exact census

Only novel fields `(D40,C20,L20,CL20)` receive fresh transport cells.  For each
field, run all fourteen ordered P2/P4 `(t,d)` correct-cue starts and six
deduplicated no-cue starts.  Every initial state is exactly full `h_d`.  Pulse
uses source cue strength 8 and learned association strength 8 for 20 seconds;
release is carrier-only for 20 seconds.  No output latch, teacher, completion
coupling, dynamic `s0`, mismatched arm, or perturbation exists at recall.

The frozen census is 24 teacher endpoints, 144 completion endpoints, 80 fresh
dynamic cells, 160 pulse/release endpoints, and 328 compact endpoint receipts.

## Metrics and gates

Record replay digests; local-trace shape, unit modulus and digest; completion
source/output fidelity and median error; source representative validity, Gram
rank, coherence and singular values; final CNLMS label fit; interpolation
residual; association norm; canonical signed gain, response error, cross-mode
leakage and static-only `s0`; correct pulse/release fidelity and error; release
drop; paired advantage over same-field no-cue; and no-cue distractor retention
and false-target fidelity.

Thresholds remain fidelity `>=0.75`, error `<=0.25`, release drop `<=0.05`,
paired relative-error advantage and fidelity lift `>=0.30`, false-target
fidelity `<=0.25`, signed gain `>=0.75`, crosstalk/coherence/static-`s0`
`<=0.25`, algebraic tolerance `1e-12`, and norm at most `2*7*sqrt(P)`.
Duration, coupling, latch and combined effects are paired against `S20`.  A
repair requires both P4 effect gates, P2 non-regression, valid labels, bounded
canonical map, correct/no-cue pulse passage and carrier-only release.

## Frozen first-true terminal order

1. `INVALID_OUTPUT_LATCH_FACTORIAL`
2. `FROZEN_TEACHER_ENDPOINT_REPLAY_MISMATCH`
3. `AUTONOMOUS_SOURCE_HELD_REPLAY_MISMATCH`
4. `SOURCE_HELD_40S_MIDPOINT_MISMATCH`
5. `INHERITED_HD_BLS_CONTROL_BINDING_MISMATCH`
6. `LOCAL_TEACHER_LATCH_CONTRACT_FAILED`
7. `COMPLETION_CNLMS_UPDATE_FAILED`
8. `P2_MECHANISM_NONREGRESSION_FAILED`
9. `SOURCE_HELD_40S_DURATION_REPAIR_SUPPORTED`
10. `SOURCE_HELD_DURATION_EFFECT_AMBIGUOUS`
11. `COUPLING_AND_LATCH_INDEPENDENTLY_SUFFICIENT`
12. `CONTINUED_SOURCE_OUTPUT_COUPLING_REPAIR_SUPPORTED`
13. `OUTPUT_TEACHER_LATCH_REPAIR_SUPPORTED`
14. `COUPLING_LATCH_SYNERGY_REQUIRED`
15. `OUTPUT_LATCH_PASSAGE_NO_COMMAND_MAP`
16. `OUTPUT_LATCH_MAP_NO_DYNAMIC_TRANSPORT`
17. `OUTPUT_TEACHER_LATCH_FAILED`
18. `MECHANISM_NOT_LOCALIZED`

Token 9 requires `D40` full repair and no full 20-second C/L/CL repair.  Token
10 requires `D40` plus at least one full 20-second repair; a partial duration
effect cannot mask a complete C/L/CL result.  The remaining repair mapping is
literal: token 9 extends completion; token 12 keeps the
existing field active; token 13 adds only the output trace; token 14 retains
both for one coincidence window.  Tokens 15 and 16 move the scar respectively
to canonical binding or transport.  Tokens 10 and 11 nominate no unique repair.

## Hard wall and claim ceiling

Exactly one source-only contract, one canonical generation, one exact
validation, and one focused test module are allowed.  There is no retry,
adaptive selection, parameter sweep, RNG call, seed conversion, P3/P5,
frontier, preserved-run or corpus read, publisher, lease, or governance
mutation.  Internal wall is 120 seconds and stable JSON at most 512 KiB.

The result can localize only exact zero-start, zero-perturbation P2/P4
mechanics and nominate at most one deterministic repair.  It grants no
scientific result, stochastic robustness, learned recall, generalized learning,
capacity, growth, biological memory, Nursery, Living Mind, architecture,
safety, promotion, or capability claim.
