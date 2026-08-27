# Nursery Cue Association Rule Probe V1

This seedless engineering probe asks which small learning-rule repair removes
the P2 association failure localized by the activated field-alignment result.
It keeps the carrier, presentation order, cue, clamp schedule, and dynamics
fixed while crossing two binary choices:

- transient endpoint labels versus autonomously completed endpoint labels;
- global running-mean storage versus a source-local normalized prediction-error
  update.

The four rules are `TRM`, `CRM`, `TNLMS`, and `CNLMS`. Controls are zero
association `A0` and the exact shared field `A_STAR = R1 + R2`. All rules learn
from the same eight fixed presentations and are evaluated on only two
zero-perturbation P2 starts. Each evaluation uses one 20-second cue pulse and
one 20-second autonomous release. No RNG, scientific seed, trajectory corpus,
parameter selection, retry, or frontier evaluation is present.

Generate and validate the canonical compact summary:

```sh
experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_association_rule_probe_v1/runner.py \
  --out experiments/lm_core/nursery_cue_association_rule_probe_v1/diagnostic_summary.json \
  --timeout-seconds 30

experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_association_rule_probe_v1/source_contract_check.py \
  --result experiments/lm_core/nursery_cue_association_rule_probe_v1/diagnostic_summary.json
```

Focused hostile tests:

```sh
experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/tests/test_cue_association_rule_probe.py
```

The claim ceiling is deterministic P2 mechanism localization and a candidate
source-local update only. Nothing here grants learned-recall, scientific,
frontier, generalization, capacity, biological-memory, Nursery, Living Mind,
architecture, safety, or capability credit.
