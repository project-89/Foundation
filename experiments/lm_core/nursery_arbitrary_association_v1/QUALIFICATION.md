# Focused source qualification

Protocol freeze: `7a0e73cd` precedes implementation. The first and only source
qualification command was:

`experiments/lm_core/run_exact_python.sh experiments/lm_core/nursery_arbitrary_association_v1/test_contract.py`

PASS: 7 tests, 0.196 seconds. Pure planted fixtures and mocked evolution only;
no training, experimental RNG, evaluation, or scientific outcome was run.
The tests cover terminal priority, all four comparator margins at each endpoint
and history, exact decimal margin, distinct bijections, byte-paired starts,
norm-matched null construction, no-cue erasure, source-only inference inputs,
literal teacher-free release, planted endpoint scoring and trial census,
same-trial turnover, and the target-independent generator signature.

These checks certify software contracts, not success of the experiment.
Independent source/results review remains required. Source-folder custody is
narrow; the control plane permits its own session-bound closing event without
claiming the unrelated integrator's broad event-log lease.
