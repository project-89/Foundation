# NURSERY_CUE_P2_FIELD_ALIGNMENT_V1_DIAGNOSTIC

Status: deterministic engineering diagnostic; credit false.  This protocol
does not reopen the sealed failed V1 corpus and does not instantiate any
scientific seed.

## Question

The activated carrier has P2 target basins, while its learned cue association
failed the V1 entry comparator. This probe distinguishes five local causes:
an inert actuator, wrong sign, shared-field crosstalk/cancellation, contaminated
training labels, and a nonlinear pulse failure despite a sound instantaneous
field.

## Frozen objects

Import `experiments.lm_core.nursery_cue_association_frontier_v1.model`
directly. Use prefix 2, ordered target/distractor pairs `(1,2)` and `(2,1)`,
synthetic fixture `990307`, the activated strength constants, a 20.0 pulse,
and a 20.0 autonomous release. No sweep, adaptation, selection, retry, full
frontier, or trajectory retention is allowed.

Replay the exact eight online running-mean training presentations in their
frozen clamp/target order. For every endpoint emit output and relational error,
the response error below, the diagnostic full-matrix RMS error between the
observed and ideal correlations, and a 20-second association-free autonomous
release receipt. For observation matrix `O`, the commanded-source response and
label error are exactly

\[
r=Os_t/7,\qquad
\epsilon_{label}=\lVert r-u_t\rVert/\lVert u_t\rVert.
\]

A label is clean exactly when `epsilon_label <= 0.25`; the full-matrix error is
diagnostic only and never gates classification.

For target `t`, let source and output phasors be `s_t` and `u_t`. The exact
target operator is

\[
R_t = u_t s_t^*,
\]

which is the activated model's `local_correlation(h_t)`. With
`S=[s_1,s_2]` and `U=[u_1,u_2]`, the gain-matched shared map is

\[
R_{LS}=7U\operatorname{pinv}(S)=R_1+R_2,
\qquad R_{LS}s_t/7=u_t.
\]

The field-algebra tolerance is `1e-12`. For the learned map emit, per target,
the real signed target gain, normalized residual, and distractor leakage of
`A_L s_t/7`. Residual or leakage greater than `0.25` is material crosstalk.

## Transport cells and gates

Compare exactly `A0`, `A_L`, `R_t`, and `R_LS` on both ordered mixed starts.
Emit the instantaneous association-field cosine/projection against
`sin(h_t,out - theta_out)`, then pulse and release endpoints. Entry or retention
passes exactly when the activated endpoint classifier finds a unique requested
target and its existing output error is at most `0.25`.

The compact result contains 24 long integration segments: eight autonomous
teacher releases, eight transport pulses, and eight transport releases. The
eight 0.25 training replays are counted separately. No state array, matrix,
trajectory, checkpoint, or preserved-run artifact may be written.

## Frozen first-true terminal order

1. `INVALID_PROBE`
2. `P2_ZERO_A_BASELINE_FAILED`
3. `P2_TARGET_RANK_ONE_PATH_FAILED`
4. `P2_SHARED_LS_FIELD_SPAN_FAILED`
5. `P2_TEACHER_ENDPOINT_OUTSIDE_TARGET_BASIN`
6. `P2_LEARNED_FIELD_WRONG_SIGN` when both learned gains are negative
7. `P2_LEARNED_FIELD_MIXED_SIGN` when exactly one learned gain is negative
8. `P2_CLAMP_CONTAMINATED_LABELS` when teacher releases pass, any label is
   dirty, and the learned path fails or hurts the zero baseline
9. `P2_LEARNED_FIELD_CROSSTALK_CANCELLATION` when labels are clean, gains are
   positive, ideal paths pass, the learned path fails, and residual or leakage
   exceeds `0.25`
10. `P2_LEARNED_FIELD_TOO_WEAK`
11. `P2_LEARNED_TRANSPORT_PRESENT`

## Bounds and claim ceiling

The internal wall is 30 seconds and the sole stable JSON result is at most
256 KiB. This is deterministic P2 mechanism localization only. It grants no
scientific result, seed reuse, learned-recall credit, capacity, growth, Nursery,
Living Mind, biological-memory, architecture-rung, safety, or capability claim.
