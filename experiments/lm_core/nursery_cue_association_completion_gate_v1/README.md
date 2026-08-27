# Nursery Cue Association Completion Gate V1

This seedless deterministic diagnostic asks one narrow question: does keeping
the commanded source cue active during the 20-second completion interval repair
the P4 plasticity label that autonomous completion loses?

Every one of the 24 exact P2/P4 teacher endpoints branches into autonomous and
source-held completion.  Both branches feed the same literal completion-gated
CNLMS update.  Transport is evaluated with `A0`, bounded least squares `BLS`,
autonomous-label `ACNLMS`, and held-label `HCNLMS`.

All dynamic comparators start at a complete stored address `h_d`.  The all-ones
source phasor `s0` is used only for static map leakage; it is never embedded in
or evolved as a 14-phase carrier state.

Run the source-only contract once, generate the canonical result once, then run
one exact validation and the focused tests:

```sh
experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_association_completion_gate_v1/source_contract_check.py \
  --source-only

experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_association_completion_gate_v1/runner.py \
  --out experiments/lm_core/nursery_cue_association_completion_gate_v1/diagnostic_summary.json \
  --timeout-seconds 90

experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_association_completion_gate_v1/source_contract_check.py \
  --result experiments/lm_core/nursery_cue_association_completion_gate_v1/diagnostic_summary.json

experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/tests/test_cue_association_completion_gate.py
```

The result can localize a deterministic P2/P4 completion-gate mechanism and
nominate one candidate repair.  It grants no scientific, learned-recall,
frontier, generalized-learning, capacity, Nursery, Living Mind, biological,
architecture, safety, or capability credit.
