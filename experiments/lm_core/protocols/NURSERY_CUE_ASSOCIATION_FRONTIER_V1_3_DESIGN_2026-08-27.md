# Nursery Cue-Association Frontier V1.3 design

## Question

Under the exact V1.2 dynamics, trainer, arms, learned gates, aggregation, and
terminal order, does a fresh disjoint four-seed cohort show learned cue entry
and autonomous retention when the target-specific oracle is adjudicated by its
own absolute physical performance rather than by its ratio to the learned
no-cue arm?

## Why this is a new identity

V1.2 produced a valid negative terminal,
`CUE_ASSOCIATION_ORACLE_NO_ENTRY`, in result SHA-256
`772bc86d63a098815a9b2a0927d59095332404e97badc8dccd3f5a116ba89241`.
That corpus simultaneously recorded the following P2-P5 physical facts across
four seeds and 56 target aggregates (160 ordered-pair trials):

- learned cue correctness: 160/160;
- learned release correctness: 160/160;
- learned absolute entry and retained-entry target passes: 56/56 and 56/56;
- target-oracle cue correctness: 160/160;
- target-oracle release correctness: 160/160;
- target-oracle absolute entry and retained-entry target passes: 56/56 and
  56/56;
- target-oracle passes under the V1.2 relative entry rule: 2/56;
- oracle-versus-learned-no-cue median advantage range: approximately
  `[-3007.5715937462032, 0.6688220904346609]`;
- worst oracle cue error median: `0.00026259745957349286`;
- worst oracle release error median: `0.000002284183746769494`;
- worst oracle fidelity drop: `0.0`.

The target oracle is a positive physical control. V1.2 nevertheless required
it to beat `learned_no_cue` by 0.30. As the learned association improved, that
treatment-derived comparator became a moving bar for an independent control.
The result therefore falsifies the comparator-coupled oracle rule as a faithful
test of oracle functionality. It does not support V1.3: the redesign follows
inspection of that cohort, so V1.3 owns a new protocol identity and fresh,
disjoint seed commitments. The V1.2 corpus is bound only as provenance and a
falsifier of the retired control rule. Its observations may never be pooled
with, substituted for, or counted toward V1.3 evidence.

## Exact preserved machine

V1.3 imports the V1.2 trainer and learned transport gate as the same Python
function objects. It binds the predecessor source bytes:

- V1.2 `model.py` SHA-256:
  `fd779322fd53fa570f9dafe61fc023c73296665f90f766cbd5236861baaa7dbe`;
- V1.2 `runner.py` SHA-256:
  `efc00211ee22a12fd2a83af8dbd43ce1c924e8b79824eb7fb92fe4a6c01f6643`;
- V1.2 `validate_results.py` SHA-256:
  `b34682cbe581d47e46fffb9b8f3c9000399b023df20a6355164228027d6316c2`.

Consequently the carrier, graph, phase ruler, RK4 integrators, initial-state
construction, perturbation RMS law, seven arms, pulse and release durations,
direct controls, source-held decaying teacher trace, literal complex NLMS,
training order, receipt surface, wrong-cue gate, learned no-cue and untrained
advantages, per-target and per-prefix aggregation, frontier monotonicity, and
claim ceiling are unchanged. New textual seeds produce new streams under the
new protocol identity; no seed values or stochastic arrays exist at source
freeze.

## Sole semantic delta: absolute oracle control

For each target aggregate, the result retains the same oracle transport-summary
keys and arithmetic payload. Only their control meaning changes:

- `entry_passed` means `cue_fidelity >= 0.75` **and**
  `cue_output_error_median <= 0.25`;
- `release_passed` means `release_fidelity >= 0.75` **and**
  `release_output_error_median <= 0.25` **and**
  `release_fidelity_drop <= 0.05`;
- `retained_entry_passed` means `entry_passed AND release_passed`;
- `paired_no_cue_relative_advantage_median` remains present as a diagnostic,
  but is forbidden from all three booleans, prefix/cohort controls, and the
  terminal token;
- `paired_untrained_relative_advantage_median` remains `null` for the oracle;
- prefix `oracle_entry_passed` and `oracle_retention_passed` are conjunctions
  over every target in that prefix;
- unit and cohort controls are conjunctions over P2-P5 and all four seeds.

The machine first executes the unchanged V1.2 runtime and then readjudicates
only oracle target summaries, the two derived oracle control keys, and the
terminal token. Hostile tests compare the pre/post closure and reject any
mutation of dynamics receipts, training, learned summaries, learned frontier
vectors, direct/wrong/degraded controls, or arm endpoints.

The executable oracle-control schema is
`experiments/lm_core/nursery_cue_association_frontier_v1_3/oracle_control.schema.json`
at SHA-256
`37d2216552b0893f1b977d9801be35cd4807f609d007af7f6bc7f5053df70f01`.

## Terminal compatibility

The old eleven-token vocabulary remains compatible and is reused in this exact
first-true order:

1. `CUE_ASSOCIATION_DIRECT_BASIN_CONTROL_FAILED`
2. `CUE_ASSOCIATION_ORACLE_NO_ENTRY`
3. `CUE_ASSOCIATION_ORACLE_NO_RELEASE_RETENTION`
4. `CUE_ASSOCIATION_WRONG_CUE_SPECIFICITY_FAILED`
5. `CUE_ASSOCIATION_FRONTIER_NONMONOTONE_PATTERN`
6. `SUPPORTED_ORACLE_ENTRY_NO_LEARNED_CUE_ENTRY`
7. `LEARNED_CUE_ENTRY_NO_AUTONOMOUS_RETENTION`
8. `SUPPORTED_LEARNED_CUE_ASSOCIATION_FRONTIER_P2`
9. `SUPPORTED_LEARNED_CUE_ASSOCIATION_FRONTIER_P3`
10. `SUPPORTED_LEARNED_CUE_ASSOCIATION_FRONTIER_P4`
11. `SUPPORTED_LEARNED_CUE_ASSOCIATION_THROUGH_P5`

No token is renamed or reinterpreted. The two oracle booleans now mean the
absolute control semantics above; learned booleans retain their V1.2 semantics.

## Fresh custody and source-only boundary

- Experiment: `NURSERY_CUE_ASSOCIATION_FRONTIER_V1_3`
- Protocol: `NURSERY_CUE_ASSOCIATION_FRONTIER_V1_3_GOVERNED`
- Command: `RUN_NURSERY_CUE_ASSOCIATION_FRONTIER_V1_3_SCIENTIFIC`
- Question key:
  `SCIENTIFIC:NURSERY:CUE_ASSOCIATION_FRONTIER:FINITE_FOUR_SEED:V1_3`
- Future output:
  `experiments/lm_core/results/nursery_cue_association_frontier_v1_3/governed-v1-3`
- Future lease:
  `experiments/lm_core/execution_leases/nursery_cue_association_frontier_v1_3/governed-v1-3.json`
- Textual seeds: `2026090101`, `2026090102`, `2026090103`, `2026090104`

This donor is source only. It creates no Work, Candidate, Review, Decision,
registration, publisher route, lease, result directory, seed conversion, RNG
call, synthetic assay, or scientific process entry. Source qualification is
limited to static bindings and pure hostile arithmetic. A later governed assay
requires fresh authority and must execute exactly once on the new cohort. Even
then, execution is finite simulated Rung-0 evidence only and grants no
learned-memory-write, arbitrary-cue generalization, capacity, generic NPD,
biology, Nursery, Living Mind, architecture, safety, promotion, or capability
credit.
