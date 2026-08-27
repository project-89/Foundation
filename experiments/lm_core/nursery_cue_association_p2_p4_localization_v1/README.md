# Nursery Cue Association P2/P4 Localization V1

This credit-false, seedless diagnostic asks why the activated completion-gated
running-mean cue writer failed causally at P2-P5. It uses P2 as the easy anchor
and P4 as the first prefix with a wrong-cue specificity failure.

Five shared association fields are crossed with correct, mismatched, and
neutral cue conditions over all fourteen ordered P2/P4 target-distractor
starts: zero association `A0`, activated completion-gated running mean `CRM`,
the literal prefix-scaled field `P*CRM`, completion-gated normalized residual
learning `CNLMS`, and the bounded commanded-harmonic least-squares field
`BLS`. Every perturbation is exactly zero. All three conditions use the same
initial state: seven zero source phases and output at the distractor. Only the
cue differs. The assay therefore contains 210 cells and 420 pulse/release
endpoint receipts without leaking the requested target through the start.

Generate the single compact read-only result:

```sh
experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_association_p2_p4_localization_v1/runner.py \
  --out experiments/lm_core/nursery_cue_association_p2_p4_localization_v1/diagnostic_summary.json \
  --timeout-seconds 120
```

Then run the focused tests and exact result contract:

```sh
experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/tests/test_cue_association_p2_p4_localization.py

experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_association_p2_p4_localization_v1/source_contract_check.py \
  --result experiments/lm_core/nursery_cue_association_p2_p4_localization_v1/diagnostic_summary.json
```

The result may localize a deterministic mechanism and nominate a source-local
repair. It grants no scientific, learned-recall, frontier, generalization,
capacity, biological-memory, Nursery, Living Mind, architecture, safety, or
capability credit.
