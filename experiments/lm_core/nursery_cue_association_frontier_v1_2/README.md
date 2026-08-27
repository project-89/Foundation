# Nursery Cue-Association Frontier V1.2

V1.2 is the new protocol identity for the decaying-output-trace plus literal
complex-NLMS trainer. V1.1 remains immutable: its autonomous-completion,
running-mean preregistration and governed negative result are not rewritten.

Each fixed-order presentation runs the existing 0.25-second teacher-clamped
transient under the current association. At clamp-off, seven output-local
teacher phasors are written. During the next 20 seconds the source cue is held
at strength 8, the association drive is zero, and output `j` receives
`8 Im(e_j exp(-i theta_j))`. The trace has half-life 20 seconds, uses exact
analytic RK4 substage multipliers, is never renormalized, and is discarded
before the literal `mu=1` complex NLMS update and all inference.

The V1.2 package owns its model override, identities, four fresh textual seed
tokens, preregistration, result schemas, output root, lease path, validator
binding, registration entry, and direct publisher adapter. Its runner and
validator reuse the authority-exact V1.1/V1 runtime while keeping the repaired
`train_association` local. The P1 checksum, P2-P5 arms, carrier, inference,
gates, aggregation, thresholds, training-receipt surface, and terminal order
remain unchanged.

Source qualification runs deterministic helper hostiles and one seedless
closed-loop P2/P4 check over exactly 14 correct-cue plus 6 no-cue full-`h_d`
cells. It also checks the direct registration and publisher routes and must not
convert scientific seed text:

```sh
experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_association_frontier_v1_2/source_contract_check.py
```

That check qualifies source wiring only. The earlier E20 diagnostic was
open-loop evidence and does not prove this self-fed P2-P5 scientific protocol.
A future governed fresh-seed assay requires separate Work authority, execution,
result Review, and Decision. This donor creates no lease or result corpus and
grants no learned-recall, generalization, biology, Nursery, Living Mind,
architecture, safety, or capability credit.
