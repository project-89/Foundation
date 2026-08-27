# Nursery Cue P2 Field Alignment V1 Diagnostic

This is the small mechanism probe behind the tuning-fork question: does the
activated P2 cue pathway point the right way, and if so, why did it fail to
transport the carrier during the sealed V1 assay?

The probe imports the activated cue V1 model directly. It replays its eight
frozen training presentations, withdraws every teacher endpoint into the P2
carrier, and compares four source-to-output operators on the two ordered P2
mixed starts:

- zero association `A0`;
- the frozen learned shared association `A_L`;
- the target-specific ideal rank-one correlation `R_t`;
- the gain-matched shared least-squares map `R_LS = R_1 + R_2`.

Each transport cell receives the frozen 20-second cue pulse followed by a
20-second autonomous release. Only endpoints and compact field coordinates are
retained. There are 24 long deterministic integration segments, no stored
trajectory, no parameter selection, and no scientific-seed conversion.

Generate and validate the compact result with the exact research runtime:

```sh
experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_p2_field_alignment_v1_diagnostic/run.py \
  --out experiments/lm_core/nursery_cue_p2_field_alignment_v1_diagnostic/diagnostic_summary.json \
  --timeout-seconds 30

experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_p2_field_alignment_v1_diagnostic/source_contract_check.py \
  --result experiments/lm_core/nursery_cue_p2_field_alignment_v1_diagnostic/diagnostic_summary.json
```

Focused tests:

```sh
experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_p2_field_alignment_v1_diagnostic/tests/test_p2_field_alignment.py
```

This diagnostic is credit-false and P2-only. It grants no scientific result,
learned recall, capacity, growth, Nursery, Living Mind, architecture, safety,
or capability claim.
