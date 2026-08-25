# Nursery PLM Write–Readout Bridge V1 — frozen design

Status: frozen, credit-false engineering mechanism diagnostic. No frozen diagnostic seed may be
opened before a Foundation WorkSpec registers the exact command. This bridge localizes the first
failure in one-write phase-locked-mode acquisition; it is not a capacity or growth experiment.

## Why this bridge comes first

The preceding matched NPD capacity calibration stopped at an acquisition floor. Phase locking passed
all 320 stage checks, while pooled target recall passed only 3/320. A read-only audit of those already
consumed calibration records found a sharper upstream defect: the implementation forms the cosine
contrast `C(+target nudge) - C(-target nudge)` but applies `-eta * contrast`. The established Kuramoto
EP derivation in this repository uses `dH/dW = -cos` and gradient descent, which gives the opposite
coupling step, `+eta * contrast`, in this convention. On the consumed records the legacy first write
raised intended-state energy in 32/32 cells and increased intended-state drift in 26/32.

This design treats that audit as motivation only. It freezes a fresh paired experiment that must
decide whether the sign is causal and then localize any remaining failure without blaming a terminal
decoder for an upstream anti-write.

## Question and claim ceiling

Does the EP-derived positive cosine-contrast update, compared with the legacy negative update under
identical dynamics and noise, lower intended-state energy and make one supplied source cue select a
robust intended output pattern? If acquisition still fails, is the first failure missing basin
installation, source-to-state binding, autonomous release, output-boundary observability, or target
template decoding?

The maximum result is one finite Rung-0 mechanism localization on simulated 32-oscillator carriers.
It grants no generic NPD, storage-capacity, topology-invariance, growth, Nursery, Living Mind,
biological-memory, or capability credit.

## Frozen factors

- Seeds: `2026082521`, `2026082522`.
- Associations: the first four source/target pairs; every association is written into a fresh carrier,
  so sequential interference cannot hide first-write acquisition.
- Supports:
  - `deep_sparse`: the exact V1 depth-3, degree-8, 128-edge scaffold at gain `0.01`;
  - `dense_zero`: zero initial coupling with all 496 undirected edges plastic, matching the inherited
    dense shared-carrier vehicle as a support control.
- Code geometries:
  - `legacy_random`: the exact V1 rejection-sampled phase codes;
  - `balanced_harmonic`: four distinct 16-site winding codes on each boundary, each with zero intrinsic
    first-harmonic concentration and exact pairwise phase coherence zero.
- Write directions:
  - `legacy_negative`: `delta_J = -0.05 * contrast - 0.0005 * residual`;
  - `ep_descent_positive`: `delta_J = +0.05 * contrast - 0.0005 * residual`.
- All other write parameters remain exact: eight passes, 856 steps per free/signed phase, 64 terminal
  observable samples at stride four, target nudge `0.1`, source clamp `6`, `dt=0.01`, `beta=20`,
  reciprocal clipping `[-6,6]`, and the same conflict-protection transform.

The two write directions share initial states and free/signed noise byte-for-byte. The two supports
and code geometries use purpose-derived streams that never include the write-direction label.

The **primary routing population** is exactly `deep_sparse × balanced_harmonic`, pooled across both
seeds and all four independently written associations. `dense_zero` and `legacy_random` are declared
mechanism controls and remain fully emitted, but they do not vote in the terminal token.

## Frozen localization ladder

### G0 — arithmetic decoder sentinel

Decode every exact target under sixteen global rotations and `sigma=0.10 rad` paired noise. The
existing lawful readout is not a learned matrix: it is global-phase-invariant target-template
coherence on the 16 output oscillators. G0 requires 128/128 correct per code geometry and minimum
winning margin `>=0.20`. Failure is `INVALID_DECODER_ASSAY`.

### G1 — write-direction and estimator gate

For every seed/support/code/association, record intended joint-state Kuramoto energy and drift RMS
before and after each sign-matched write. Record residual norm and exact reciprocal/support custody.
On the deep balanced association zero cell, recompute the contrast with 856 and 1712 steps; record
cosine agreement. This distinguishes a stable sign error from an unsettled contrast estimator.

The EP direction gate passes when its mean intended-energy change is negative, the legacy mean is
positive, and the EP mean is lower by at least `0.25`. If either seed's contrast-depth cosine is below
`0.80`, the earliest classification is `WRITE_ESTIMATOR_SETTLING_BOTTLENECK`; otherwise opposite
energy motion is `WRITE_DIRECTION_BOTTLENECK`. Both seed-level cosines must be emitted.

### G2 — autonomous planted return versus unwritten persistence

Initialize at each exact joint source/target state plus a paired `sigma=0.35 rad` gauge-centered
perturbation, remove every drive, and evolve deterministically for 800 steps. Compare the written and
unwritten carrier under identical perturbations. Record initial/final relational error, intended
template score, winner, margin, force norm, and phase lock over the final 64 samples.

A learned basin requires more than short-horizon persistence: EP-written mean final relational error
must be at least `10%` lower than unwritten, pooled intended decode must be `>=0.75`, and mean phase
lock must be `>=0.90`. Failure after G1 is `BASIN_INSTALLATION_BOTTLENECK`.

### G3 — paired cue, washout, and release

From one shared random initial state, apply only the source clamp for 800 steps with paired thermal
noise. Score the output at cue end, after a 64-step cue-free washout, and after 400 total cue-free
steps. Run twelve ordinary and twelve perturbed replicas per cell; the perturbed member reuses the
ordinary initial/cue/release streams and adds only a `sigma=0.35 rad` displacement at cue removal.

Pooled intended **output-centroid basin assignment** thresholds are `0.75` at cue end, `0.70` after
washout, `0.70` at terminal release, and `0.60` for perturbed terminal release. The target-template
decoder is scored at the same checkpoints but does not route G3, because doing so would hide the G4
decoder-geometry comparison. Cue-end or washout failure after a learned basin is
`SOURCE_TO_STATE_BINDING_BOTTLENECK`; washout success followed by terminal failure is
`AUTONOMOUS_RELEASE_ESCAPE_BOTTLENECK`.

### G4 — readout localization

For each written cell, form gauge-invariant full-carrier and output-only circular centroids from the
first six planted-return replicas and score only the other six. Centroids are diagnostic and never
enter the carrier or lawful decoder. Apply all three scorers—full centroid, output centroid, and frozen
target-template—to the source-cued terminal states. Independently cyclically relabel outcomes as a null.

- On source-cued terminal states, full-centroid accuracy `>=0.70` with output-centroid accuracy
  `<0.50` is
  `OUTPUT_BOUNDARY_OBSERVABILITY_BOTTLENECK`.
- Output-centroid accuracy `>=0.70` with template accuracy `<0.50` is
  `DECODER_GEOMETRY_BOTTLENECK`.
- Both output scorers failing after G2 is a binding/release failure, not a decoder failure.

## Terminal classifier

The result chooses exactly the earliest supported token:

1. `INVALID_ASSAY`
2. `WRITE_ESTIMATOR_SETTLING_BOTTLENECK`
3. `WRITE_DIRECTION_BOTTLENECK`
4. `BASIN_INSTALLATION_BOTTLENECK`
5. `OUTPUT_BOUNDARY_OBSERVABILITY_BOTTLENECK`
6. `SOURCE_TO_STATE_BINDING_BOTTLENECK`
7. `AUTONOMOUS_RELEASE_ESCAPE_BOTTLENECK`
8. `DECODER_GEOMETRY_BOTTLENECK`
9. `ONE_WRITE_ADDRESSABILITY_PASS`

Every metric is emitted even when an earlier token fires. No sequential second write is licensed by a
failed first-write gate.

## Runtime, storage, and custody

The runner has an internal 540-second alarm and must be launched with an external 600-second ceiling.
It writes exactly one stable compact JSON result with create-exclusive mode, expected below 2 MiB.
No trajectories, states, matrices, checkpoints, or per-trial files are retained. Frozen seeds are
consumed only inside the registered Foundation producer. The Work remains credit-false and requires an
independent software Review and distinct Decision before canonical settlement.
