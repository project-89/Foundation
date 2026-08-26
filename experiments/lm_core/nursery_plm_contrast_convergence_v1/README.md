# Nursery PLM Contrast Convergence V1

This registered, credit-false mechanism diagnostic asks why the predecessor's
one-chain EP contrast changed with trajectory length.  It uses two frozen seeds,
four balanced-harmonic associations, and 32 independent chains per cell.  The
free and signed horizons are varied separately, and every contrast is reported
on unique reciprocal edges by `SS`, `SO`, `OO`, `NONSS`, and `ALL` roles.

If the estimator gates pass, the assay compares one exact-norm positive and
negative EP update with target-knowing sparse and fully relaxed stationarity
oracles.  Eight paired deterministic perturbations then test local contraction.
The all-pair oracle is instrumentation, not a learning rule.

The governed producer writes one create-exclusive, read-only JSON file no larger
than 512 KiB.  It writes no states, trajectories, matrices, contrast vectors,
checkpoints, or per-trial artifacts.  The internal wall is 180 seconds.

Focused synthetic checks use only seed `990002`:

```sh
python -m unittest \
  experiments.lm_core.nursery_plm_contrast_convergence_v1.tests.test_contrast_convergence
```

The governed producer and result contract are:

```sh
python experiments/lm_core/nursery_plm_contrast_convergence_v1/run.py \
  --out /path/to/diagnostic_summary.json --timeout-seconds 180
python experiments/lm_core/nursery_plm_contrast_convergence_v1/source_contract_check.py \
  --result /path/to/diagnostic_summary.json
```

No result from this package grants storage-capacity, NPD, topology-invariance,
growth, Nursery, Living Mind, biological-memory, scientific, architectural, or
capability credit.

