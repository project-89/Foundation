# Nursery Cue Association Output-Latch Factorial V1

This credit-false deterministic diagnostic asks what the P4 completion label is
missing after holding the source cue proved insufficient.  It keeps the exact
24 P2/P4 teacher transients and branches them into one literal two-by-two:
existing source-to-output coupling off/on by a seven-cell local output-teacher
trace off/on.  A single doubled-duration source-only arm excludes a slow
completion explanation.

The engineered ideal latch stores only the seven output phases already present on the local
teacher channel.  The coupling arm only keeps the pre-presentation baseline
association active.  Neither mechanism changes the teacher stream or the
post-completion CNLMS rule.  All fresh recall cells start at full carrier mode
`h_d`; no latch or teacher survives into recall.

The allowed execution sequence is exactly one source-only contract, one
canonical generation, one exact validation, and one focused test module:

```sh
experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_association_output_latch_factorial_v1/source_contract_check.py \
  --source-only

experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_association_output_latch_factorial_v1/runner.py \
  --out experiments/lm_core/nursery_cue_association_output_latch_factorial_v1/diagnostic_summary.json \
  --timeout-seconds 120

experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_association_output_latch_factorial_v1/source_contract_check.py \
  --result experiments/lm_core/nursery_cue_association_output_latch_factorial_v1/diagnostic_summary.json

experiments/lm_core/run_exact_python.sh \
  -m unittest experiments.lm_core.tests.test_cue_association_output_latch_factorial
```

The result may nominate one exact P2/P4 mechanism for a later assay.  It grants
no scientific, stochastic, learned-recall, generalized-learning, biological,
Nursery, Living Mind, architecture, safety, or capability credit.
