# RETENTION PREREG — v1.6 BODY DIRECTION CLOSURE (2026-08-09)

This is a versioned, single-parameter amendment to v1.4 plus v1.5. It preserves
all predecessor bytes. The v1.5 repair is Foundation commit
`f5a60907714ae47df06576e2b7ddf3f2b4d6cfc3`, blob
`3cc1d4587f1ef369f85a0778f67c54030f234ba0`, SHA-256
`a4bd3b5615b4e66debed319cc0ecd6a0e43489c52ac2364c1e02c52802179275`,
9,699 bytes.

The fresh diff review passed every v1.5 causal repair and found one remaining
builder choice: v1.4 froze the BODY step size but did not freeze the Euler
direction. The exact closure is:

```text
direction = "descend"
allow_unstable_step = false
phi[t+1] = phi[t] + h * runtime_drift(phi[t], K)
h = 0.5 / gradient_lipschitz_bound(K, 24)
```

Here `runtime_drift` is the existing Foundation-bound U(1) causal-seam
function. Numeric replay must recompute this exact map. `ascend`, a negated
drift, Heun/RK, phase wrapping, an unstable-step override, or any other update
is `RUN_INVALID`.

No other clause changes. Seeds, cohort, arms, thresholds, outcomes, RNG calls,
write geometry, process boundaries, event grammar, delay length, and the
static-store-only scientific ceiling remain exactly v1.4 plus v1.5. This file
must be committed alone; no implementation, fixture, pilot, or scoring-seed
execution is created by this commit.
