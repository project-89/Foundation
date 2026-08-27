# NURSERY_CUE_ASSOCIATION_P2_P4_LOCALIZATION_V1

Status: frozen deterministic engineering design; seedless and credit-false.
Evidence input is V1.1 result SHA-256
`7b71a40e48d3cade0025823f812c36ebe9f73b20f2a8b218dd13d2bbaf53f13d`
and PASS result Review
`e19844bdf54467764607cd8095518c351a55305f1a159d20fc65900157ac52ed`.
A terminal scientific Decision is deliberately not a source dependency yet.

## Question and boundary

Distinguish carrier-only basin selection, completed-cue nonorthogonality,
insufficient discriminative completion examples, and failure of a source-local
update. Do not instantiate any scientific seed, perturb a start, rerun P3/P5,
read a preserved execution vault, register governance, or tune a parameter.

Use the exact activated carrier, graph, integration step `0.005`, association
and cue gains `8`, `0.25` teacher stage, clamp schedule `(8,4,2,1)`, `20`
autonomous completion, `20` cue pulse, and `20` release. Replay prefixes P2 and
P4 only. They contribute all `2+12=14` ordered target-distractor starts.

## Training fields

At each presentation, the transient teacher stage is driven by the current
activated CRM field. The shared carrier then completes autonomously. Both CRM
and CNLMS see that same completed endpoint; CNLMS never changes the replay
dataset.

For completed source/output phasors `x_n,y_n`:

- `A0=0`.
- `CRM`: `A_n=A_(n-1)+(y_n x_n^H-A_(n-1))/n`.
- `P*CRM`: the literal prefix integer `P` times the final CRM matrix, fixed
  before any diagnostic dynamics. It is never fitted or selected from an
  outcome.
- `CNLMS`: `q_n=A_(n-1)x_n/7`, then
  `A_n=A_(n-1)+7(y_n-q_n)x_n^H/(x_n^H x_n)`. Unit phasors make the
  denominator exactly seven and the current-sample interpolation residual at
  most `1e-12`. Learning rate is exactly one; there is no decay, clipping,
  regularization, pseudoinverse, target bank, rescaling, or sweep.
- `BLS`: for commanded orthogonal harmonic pairs `S=[s_1,...,s_P]` and
  `U=[u_1,...,u_P]`, `A*=7US^+=sum_t u_t s_t^H`. It is one shared field,
  has Frobenius norm exactly `7 sqrt(P)`, maps every commanded cue exactly,
  and annihilates the neutral all-ones source phasor.

The balanced global running mean has a frozen algebraic prediction: on ideal
orthogonal labels it produces `A_CRM=A*/P`, so its target gain dilutes as
`1/P`. CNLMS tests the smallest target-index-free residual repair.

## Exact 210 cells and 420 endpoint receipts

Cross fields `(A0,CRM,P*CRM,CNLMS,BLS)` with conditions
`(correct,mismatched,neutral)` on every ordered P2/P4 pair. Every condition
starts from the identical state `[source=seven zero phases, output=h_d]`.
Correct clamps the source to `h_t`; mismatched clamps it to `h_d`; neutral has
cue gain zero. Association remains active in every non-`A0` field. The
mismatched arm is an anti-target noninterference/distractor-retention control;
because its output already starts at `h_d`, it does not claim wrong-cue
transport. Five fields times three conditions times fourteen starts gives
exactly 210 dynamic cells; one pulse and one release receipt per cell gives
exactly 420 endpoint receipts.

`A0-correct` is only the untrained comparator and never triggers carrier bias.
Carrier failure is restricted to cue-independent or mismatched behavior:
`A0-neutral` and `A0-mismatched` must retain `d`.

## Metrics and frozen gates

Record completed source/output target fidelity and median error; target-source
Gram rank at tolerance `1e-12`; maximum off-diagonal coherence; commanded
field signed target gain, response error, cross-mode leakage, neutral response,
and Frobenius norm; every NLMS immediate and final residual; and all compact
endpoint receipts.

Reuse thresholds: fidelity at least `0.75`, output error at most `0.25`,
release fidelity drop at most `0.05`, paired advantage over both `A0-correct`
and true neutral at least `0.30`, requested-target mismatched/neutral fidelity at
most `0.25`, follow-d fidelity at least `0.75`, field gain at least `0.75`,
and crosstalk/coherence/neutral response at most `0.25`. Cue-geometry rank and
coherence use exactly one circular-mean representative source phasor per
target; the assay never uses raw rank across all `4P` repeated samples.

Token 4 owns label discriminativeness: output and source fidelity/error,
representative validity, and representative rank `P`. Token 5 is narrower and
owns only excess cross-target Gram coherence after token 4 passes.

## First-true terminal order

1. `INVALID_MECHANISM_DIAGNOSTIC`
2. `CARRIER_ONLY_BIAS_OR_TRANSPORT`
3. `BOUNDED_ORACLE_FIELD_NO_TRANSPORT`
4. `COMPLETION_LABELS_INSUFFICIENTLY_DISCRIMINATIVE`
5. `COMPLETED_CUE_NONORTHOGONAL_CROSSTALK`
6. `SOURCE_LOCAL_NLMS_UPDATE_FAILED`
7. `POSITIVE_ONLY_NLMS_NEUTRAL_LEAKAGE`
8. `CRM_RUNNING_MEAN_DILUTION_LOCALIZED`
9. `CRM_SUFFICIENT_ON_DETERMINISTIC_P2_P4`
10. `CRM_FAILURE_CNLMS_REPAIR_SUPPORTED`
11. `NLMS_REPAIR_NOT_SUFFICIENT`

The dilution token additionally requires failed CRM dynamics, low-leakage CRM
gain below `0.75`, the exact algebraic identity `P*g_CRM=g_(P*CRM)` to
`1e-12`, scaled gain at least `0.75`, and full static/dynamic passage by both
literal `P*CRM` and CNLMS. CNLMS success alone is not called dilution. The
neutral-leakage token similarly makes no claim that a missing training example
is causal because this diagnostic contains no explicit neutral-trained repair.
It requires a prefix-matched CNLMS neutral dynamic failure and measured static
neutral response above `0.25`, while the corresponding A0 and BLS neutral
controls retain the distractor.

The source wall is 120 seconds and the stable result is at most 2 MiB. The
claim ceiling is exact deterministic zero-start P2/P4 localization and at most
nomination of one local repair. It cannot establish stochastic or generalized
learning, P3/P5 or degraded-cue performance, capacity, growth, biology,
Nursery, Living Mind, architecture, safety, or capability. Any repair must
face a separately preregistered, governed, fresh disjoint scientific cohort.
