# Nursery Cue-Association Frontier V1.2 design

## Question

Does the activated source-held decaying output-teacher trace followed by literal
complex NLMS create learned cue entry and autonomous retention across P2-P5
under the unchanged V1.1 arms, gates, aggregation, and terminal order?

## Why this is a new identity

V1.1 preregistered autonomous completion and a running-mean local-correlation
update. Its governed four-seed result was negative. Replacing that mechanism is
not a source repair inside the V1.1 identity. V1.2 therefore owns a new package,
design, preregistration, textual seed cohort, result schemas, output directory,
lease, registration entry, and direct publisher adapter. V1.1 remains immutable.

The seedless E20 diagnostic nominated the bounded mechanism below on exact P2/P4
fixtures. That open-loop diagnostic did not establish self-fed production, P3 or
P5 behavior, or fresh-seed learning. V1.2 source qualification adds only one
seedless closed-loop P2/P4 wiring check. A future governed V1.2 execution remains
a separate scientific Work with independent result Review and Decision.

## Frozen trainer

For every prefix, association `A` starts as the all-zero `7 x 7` complex matrix.
Presentations remain clamp-major with clamp strengths `(8,4,2,1)` and ascending
targets. Each presentation starts from the exact V1.1 zero-perturbation cyclic
successor state and runs the existing 0.25-second cue/teacher transient under the
current `A`, association-drive strength 8, and the immutable shared carrier.

At clamp-off, seven local output teacher states are written as
`e_j = exp(i teacher_output_phase_j)`. The following completion is exactly 20
seconds:

- the source cue is held at strength 8;
- the association drive is zero;
- the carrier is unchanged;
- output cell `j` receives `8 Im(e_j exp(-i theta_j))`;
- `de/dt = -e/tau`, with `tau = 20/log(2)` seconds;
- `rho = 2^(-DT/20)` for `DT=0.005`;
- RK4 substages use `e`, `sqrt(rho)e`, `sqrt(rho)e`, and `rho e`;
- no modulus normalization, phase recovery, target bank, or target identifier is
  available to the trace helpers.

Thus the trace amplitude is exactly `1`, `2^(-1/4)`, `2^(-1/2)`, and `1/2` at
completion times 0, 5, 10, and 20 seconds. The trace is discarded before the
association update and is never available to inference or recall.

From the completed state only,

```text
x = exp(i completed[:7])
y = exp(i completed[7:])
q = A x / 7
A <- A + 7 outer(y-q, conj(x)) / real(vdot(x,x))
```

This is literal complex NLMS with `mu=1`. The source norm must equal 7 within
`1e-12`, and the updated matrix must interpolate that completed example within
RMS residual `1e-12`. The updated `A` drives the next transient. No pseudoinverse,
least-squares solve, batch fit, retry, early stop, parameter search, or adaptive
dose is permitted.

## Preserved scientific surface

V1.2 uses the V1.1 P1 checksum and P2-P5 frontier, direct controls, target oracle,
learned correct cue, untrained correct cue, learned wrong cue, learned no-cue,
half-strength, and dropout arms. Perturbation construction, pulse and release
durations, carrier, phase ruler, per-target and per-prefix aggregation, gates,
thresholds, invalid-assay boundary, and first-true terminal order are unchanged.
The training receipt retains the same keys and keeps `endpoint_sha256` bound to
the 0.25-second transient endpoint. Inference delegates to the immutable V1.1/V1
mechanics and has no teacher or trace input.

## Custody and envelopes

- Experiment: `NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2`
- Protocol: `NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2_GOVERNED`
- Command: `RUN_NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2_SCIENTIFIC`
- Question key: `SCIENTIFIC:NURSERY:CUE_ASSOCIATION_FRONTIER:FINITE_FOUR_SEED:V1_2`
- Output: `experiments/lm_core/results/nursery_cue_association_frontier_v1_2/governed-v1-2`
- Lease: `experiments/lm_core/execution_leases/nursery_cue_association_frontier_v1_2/governed-v1-2.json`
- Textual seeds: `2026083101`, `2026083102`, `2026083103`, `2026083104`

Seed conversion is forbidden until a later packet-assigned executor holds a
scientific Work whose dependencies include the exact COMPLETE E20 activation
Decision and every inherited V1.1 authority. This source donor executes no
scientific RNG and creates no lease or result corpus.

## Source qualification and claim ceiling

Source qualification checks the trace write/decay law, analytic RK4 substages,
drive sign, source-held/association-off completion, complex nonsymmetric CNLMS,
event order, current-`A` feedback, receipt/API preservation, identity isolation,
direct registration/publisher routes, authenticated predecessor loading, and one
seedless 20-cell closed-loop P2/P4 check (14 correct cue, 6 no cue). It claims
only exact source qualification.

A future governed assay can produce only finite simulated Rung-0 evidence for
this exact four-seed P2-P5 cohort. Neither source qualification nor execution
alone grants learned-memory-write, arbitrary-cue generalization, capacity,
biology, biological memory, Nursery, Living Mind, architecture, safety,
promotion, or capability credit.
