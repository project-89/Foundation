# N2 learned-sequence noise lane

This is a small, Foundation-owned rung-0 toy experiment. It asks whether the
two-slot symmetric memory suggested by the Fable pilot preserves learned
successor associations as cue and relaxation noise rise. It is deliberately a
dish, not the full lattice runtime.

The configuration freezes disjoint training and holdout seeds before the
cohort runs. The grid crosses cue-phase perturbation with per-step dynamics
noise. Forward and reverse teaching are positive mechanism arms. Scrambled
non-self teaching is the negative control and is scored against the frozen
forward map; its targets are never relabelled after results are seen.

The runner reports successor fidelity, readout overlap, the raw grid, and a
descriptive graceful-degradation summary. The `conservative_worst_so_far`
surface is only a readable envelope over the raw cells, not a fitted law.

Run the registered cohort once, from the repository root, with the pinned
runtime wrapper:

```sh
bash experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/sandboxes/fable_n2_noise/run.py \
  --config experiments/lm_core/sandboxes/fable_n2_noise/config_v1.json \
  --out-dir experiments/lm_core/sandboxes/fable_n2_noise/artifacts/cohort_v1
```

The output directory must not already exist. Qualification tests use smaller
temporary configurations and do not spend the frozen cohort.

Claim ceiling: **rung 0 / toy**. No full-system, scaling, causal, or formal
verification claim is licensed by this lane.
