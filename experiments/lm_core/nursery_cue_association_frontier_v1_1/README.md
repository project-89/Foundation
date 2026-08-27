# Nursery Cue-Association Frontier V1.1

V1.1 now owns the smallest production repair supported by the seedless E20
mechanism diagnostic. Each fixed-order presentation still begins with the exact
0.25-second teacher-clamped transient under the current association. At clamp-off,
seven output-local teacher phasors are written. For the next 20 seconds the source
cue is held at strength 8, the association drive is zero, and each output receives

`8 Im(e_j exp(-i theta_j))`.

The local complex trace decays without renormalization with a 20-second half-life:
`tau = 20/log(2)` and `rho = 2^(-DT/20)`. RK4 sees the analytic trace at
`e`, `sqrt(rho)e`, `sqrt(rho)e`, and `rho e`. The trace is then discarded. The
completed source/output phasors receive the literal complex NLMS update

`q = A x / 7; A <- A + 7 outer(y-q, conj(x)) / real(vdot(x,x))`,

with the source norm and post-update interpolation residual enforced to `1e-12`.
The updated matrix naturally drives the next transient. There is no target bank,
global solve, RNG, adaptive dose, or trace available to inference.

The V1 runner already binds its model slot to this module, so the local
`train_association` override is sufficient. Inference, carrier mechanics, pulse
and release arms, gates, thresholds, terminal order, and the training receipt
surface remain delegated to V1. `endpoint_sha256` continues to digest the
teacher-clamped transient endpoint; only the learning-rule value and learned
association semantics change.

V1.1 has its own experiment/protocol/command identities, four fresh textual seed
tokens, output root, execution lease, preregistration, result envelope schemas,
validator binding, and direct publisher adapter. Source qualification must not
convert the seed text or execute scientific dynamics:

```sh
experiments/lm_core/run_exact_python.sh \
  experiments/lm_core/nursery_cue_association_frontier_v1_1/source_contract_check.py
```

Source qualification includes deterministic helper hostiles and one seedless,
closed-loop P2/P4 check over exactly 14 correct-cue plus 6 no-cue full-`h_d`
cells. Passing that bounded check establishes that this production wiring
reproduces the E20 mechanism gates. It does not turn the earlier open-loop E20
diagnostic into evidence for fresh-seed, self-fed scientific generalization.

The governed scientific command remains packet-executor-only. Source repair and
qualification perform no seed conversion, registration, publication, Review, or
Decision and grant no biology, memory-capacity, or generalized-learning credit.
