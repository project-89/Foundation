# NURSERY_CUE_ASSOCIATION_RULE_PROBE_V1

Status: frozen deterministic engineering design; P2 and credit-false only.
Authority is activated Decision
`3992c6df7825b3c3dbec3437827f638db9bbbe51ea15eb8758a034ed4d9a926a`
and predecessor summary
`dcc07fe2df5c8f68c3490000391563d6f24a7ced0c0625538c31e18e929a8705`.

## Fixed replay

Import the activated cue model and P2 diagnostic directly. Replay eight
presentations in clamp order `(8,4,2,1)` and inner target order `(1,2)`. Every
presentation restarts at `cue_initial_state(t,3-t,zeros(14))`; only the frozen
baseline running mean feeds the next presentation. Run the exact 0.25 teacher
stage with cue gain 8, association gain 8, and current baseline association.
The eight transient endpoint digests and final baseline digest must equal the
activated fixtures. Autonomously complete each transient endpoint for 20.0 in
the shared P2 carrier to obtain the completed labels. Rules never feed back into
this dataset.

For any state `z`, define

\[
x(z)=e^{i z_{source}},\quad y(z)=e^{i z_{output}},\quad
O(z)=y(z)x(z)^*.
\]

## Four literal rules

All matrices begin at complex zero and consume the same eight samples.

- `TRM`: transient `z=e_j`, `A_j=A_{j-1}+(O(z)-A_{j-1})/j`.
- `CRM`: completed `z=c_j`, the same global running mean.
- `TNLMS`: transient `z=e_j`, `q=A_{j-1}x/7`, then
  `A_j=A_{j-1}+(y-q)x*`.
- `CNLMS`: completed `z=c_j`, the same normalized local update.

NLMS has literal denominator 7 and learning rate 1. It has no averaging,
decay, clipping, regularization, symmetrization, pinverse, target index, or
post-update rescaling. Every NLMS update must interpolate its current sample to
`1e-12`. This is source-local: each synapse receives conjugate presynaptic
phase and its output node's prediction error under one plasticity gate.

After every update emit the association digest, Frobenius norm and ideal-norm
ratio, current-sample interpolation residual, response error, target/distractor
complex coefficients, leakage, and prior-response regression for each seen
target. Emit the maximum prior-seen regression at completion.

## Six seedless fields

Let `R_t=O(h_t)` and `A_STAR=R_1+R_2`; require
`maxabs(A_STAR@s_t/7-u_t)<=1e-12`. Evaluate exactly
`A0, TRM, CRM, TNLMS, CNLMS, A_STAR` on targets 1 and 2 from
`cue_initial_state(t,3-t,zeros(14))`. Use the correct source cue at gain 8,
association gain 8, pulse 20.0, then autonomous release 20.0. Store endpoints
and compact metrics only; `R_t` is a reference, not a seventh arm.

Endpoint passage requires a unique closest requested output and requested
output error at most 0.25. Transport passes only when cue and release endpoints
pass for both targets. A nonzero map is clean only when both targets have
positive signed rank-one field gain, leakage at most 0.25, orthogonal residual
at most 0.25, and finite metrics. Rule passage is clean map plus transport.
The eight completed labels, zero field, and ideal shared field are hard
controls.

## Frozen first-true terminal order

1. `INVALID_P2_RULE_PROBE`
2. `P2_RULE_ENDPOINT_REPLAY_MISMATCH`
3. `P2_RULE_ZERO_A_CONTROL_FAILED`
4. `P2_RULE_IDEAL_SHARED_FIELD_FAILED`
5. `P2_RULE_COMPLETION_LABEL_CONTROL_FAILED`
6. `P2_RULE_BASELINE_FAILURE_NOT_REPRODUCED`
7. `P2_RULE_INTERACTION_NONMONOTONE`
8. `P2_RULE_NO_LOCAL_REPAIR`
9. `P2_RULE_TRANSIENT_LABEL_CHOICE_DOMINANT`
10. `P2_RULE_RUNNING_MEAN_INTERFERENCE_DOMINANT`
11. `P2_RULE_EITHER_SINGLE_FACTOR_REPAIR_SUFFICIENT`
12. `P2_RULE_LABEL_MEAN_INTERACTION_REQUIRES_DUAL_REPAIR`
13. `P2_RULE_MECHANISM_NOT_LOCALIZED`

## Bounds

No RNG call, scientific seed, preserved-run access, full frontier, generalized
learning, publisher, lease, or governance mutation is allowed. The hard source
wall is 30 seconds and stable JSON is smaller than 256 KiB. The result grants
only deterministic P2 zero-start localization and a candidate local update; no
learned-recall, scientific, P3-P5, generalization, capacity, biological-memory,
Nursery, Living Mind, architecture, safety, or capability credit.
