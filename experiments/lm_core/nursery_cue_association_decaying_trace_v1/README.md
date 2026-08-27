# Nursery Cue Association Decaying Trace V1

This credit-false deterministic diagnostic asks whether the ideal local output
latch isolated by the predecessor can be replaced by one bounded exponential
eligibility trace.  It replays the exact frozen P2/P4 teacher stream and keeps
the source-held no-trace branch, the ideal latch, and bounded least squares as
lower and upper controls.

The only novel mechanism is seven local complex states written from the
existing output-teacher channel.  Their half-life is exactly the 20-second
completion window.  They are never renormalized after capture, accept no
target address or target bank, and are absent from recall.  CNLMS is unchanged.

The allowed sequence is exactly one source-only check, one generation, one
result validation, and one focused test module:

```sh
experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_association_decaying_trace_v1/source_contract_check.py \
  --source-only

experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_association_decaying_trace_v1/runner.py \
  --out experiments/lm_core/nursery_cue_association_decaying_trace_v1/diagnostic_summary.json \
  --timeout-seconds 120

experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_association_decaying_trace_v1/source_contract_check.py \
  --result experiments/lm_core/nursery_cue_association_decaying_trace_v1/diagnostic_summary.json

experiments/lm_core/run_exact_python.sh -m unittest \
  experiments.lm_core.tests.test_cue_association_decaying_trace
```

No result from this package is scientific evidence.  A supported deterministic
mechanism must first be integrated as engineering source and then face fresh,
disjoint scientific seeds under a separately frozen protocol.
