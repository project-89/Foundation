# Fable Lane A — successor-current calibration

This directory is the Foundation-owned implementation of the frozen Lane A V4
toy. It deterministically checks the Python half-edge convention, the complete
four-row fold truth table, six literal Rust-semantic fixtures, path-current
controls, and the sixteen replay arms. Its ceiling is development evidence:
it does not establish runtime efficacy, Rust/Python equivalence, N2 capability,
theorem certification, integration readiness, or Foundation rung credit.

The authoritative config is `lane_a_config_v4.json`, exactly 18,253 bytes with
SHA-256 `6506209ae551332439c65b4e50f4e506807a8ffb3762e27088b999fd7eb43b8b`.
Any changed config byte is a successor protocol, never an in-place repair.

## Safe qualification

Qualification contains no cohort seeds, path generation, replay, or result
output. It can be repeated during software review:

```bash
bash experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/sandboxes/fable_k_succ/tests/test_runner.py
bash experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/sandboxes/fable_k_succ/run.py \
  --config experiments/lm_core/sandboxes/fable_k_succ/lane_a_config_v4.json \
  --qualify-only
```

## One-shot execution

Do not invoke this until the exact config is registered, the Candidate is
clean, the atomic research activity claim is held, and the environment is
CPython 3.12.11, NumPy 2.2.6, rustc 1.90.0, and cargo 1.90.0. The output path
must be new, repository-relative, and inside the registered write scope.

```bash
bash experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/sandboxes/fable_k_succ/run.py \
  --config experiments/lm_core/sandboxes/fable_k_succ/lane_a_config_v4.json \
  --out-dir experiments/lm_core/sandboxes/fable_k_succ/artifacts/lane_a_v4 \
  --execute
```

`--execute` creates the output and writes `execution_started` before the first
cohort RNG is constructed. A crash, environment failure after start, or
negative result is terminal; there is no automatic retry or tuning pass.

Direction is frozen from the source probe: `FWD` is plus-to-minus and `REV` is
an independently integrated minus-to-plus path using the same paired random
arrays. Historical Wayfaring scripts and results are provenance only and are
never imported or executed here.
