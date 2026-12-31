---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003h
version: 1.0.0
last_updated: 2026-12-15
status: complete
author: Codex
contributors: []

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-program-001
    relationship: extends
child_docs: []
related_docs:
  - doc_id: coherence-bridge-result-003g
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [CliffordCLR, wall motion, perturbation]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Report CB-003H balance and release tests, follow-up checks and replay.
---

# Did the wall come back after a push?

We asked whether the same external support could hold the edge of our simulated
lattice at different strengths. A small push might grow at the weaker setting
and fade at the stronger one.

**The result was mixed.** Independent samples agreed that as we strengthen the
edge, the support it needs first falls and then rises. That bend makes the
proposed behavior plausible. The samples disagreed on exactly how much support
was needed, especially relative to the tiny changes close to the bend.

When we let everything move, the groups pushed apart at the weaker setting
spread out on average. At the stronger setting they ended up almost together.
But they met below where even the downward push started. And in each test the
untouched group drifted farther than the push itself. We could see the groups
converge without being able to say the wall came back.

Next, calibrate the support on fresh samples. Then match each pushed trial
with an untouched copy of the same starting state. That would let us measure
how much motion the push adds to the natural drift.

## Technical Details & Receipts

### Decision against the [locked protocol](cb-003h.md)

| Question | Result |
| --- | --- |
| Do independent fits bracket a change in sign? | Yes, from x = 0.8975 to 0.9100, inside the [earlier](result-003g.md) 0.88–0.97 bracket. |
| Is there a robust, positive-stiffness point with 99% to <100% cancellation? | No grid point passed. |
| Are both proposed balances independently supported at the chosen load? | No. The upper launch missed the load range and lacked a clear restoring sign. |
| Do free releases show divergence below and recovery above? | Neither met the predeclared rule. The releases are descriptive. |

Here x is the common outer coupling at launch. During free evolution the
observable is the mean of the two outer couplings. It measures dimensionless
coupling strength. The simulation used the matched SU(5)
CliffordCLR model on one finite box with N = 11, L = 2, T = 8.
An imposed alignment load contributes −10j(K_L + K_R) per cell to the energy.
Fixed couplings served only as baseline controls. All couplings could change
in every free trial. No physical time conversion, propagating mode, new field
or gravitational effect follows from these tests.

### What reproduced across independent samples

Banks A and B each used 16 new chains at the [same anchor](inputs/anchor-003h.json).
A selected the entire release plan before B ran. Each bank supplies a single
correlated curve over 41 grid points. We solved for the 19 interior couplings
at every point. The lowest relative weight coverage on the two main grids
was 0.737 and the largest interior residual was 5.94×10⁻¹³. The maximum error in
predicting a B load increment from the A slope was 4.81×10⁻⁶ against a limit
of 4×10⁻⁵. Interior **steps** differed by at most 3.48% against a 30% limit.
The absolute offsets in the interiors had norms from 0.00198 to 0.00442.

| Fit | x at fitted minimum | Required j there | Lower x at chosen J | Higher x at chosen J |
| --- | ---: | ---: | ---: | ---: |
| A, used for launch | 0.901310 | 0.01337440 | 0.876341 | 0.926620 |
| B, roots calculated after the run | 0.903554 | 0.01310905 | 0.866933 | 0.941163 |

The load curves turn at similar x but their minima differ in height by
0.00026535. Under the common J = 0.0136038668 the higher root moves by
0.01454 between fits, more than a perturbation of 0.0125. We retained the
original A launches throughout. See the [balance curves and trajectories](release-003h.html).

At x = 0.9025, A gave b = 0.994441, while B gave 1.004774 with sensitivity
range [0.984778, 1.024769]. At x = 0.9050, B gave 0.993586 but A gave
0.983118. B's range there was [0.974345, 1.012826]. At a fitted turn the
vanishing even stiffness itself implies a zero direction of D when the
interior is positive. With positive odd stiffness and H, b = 1 there by
construction. Fitting that zero cannot independently validate a stable
near-mode.

### The higher balance failed independent checks

The B fit predicted the expected initial directions at all four displaced
A profiles. At the lower center, J fell inside B's rebalanced load range
[0.01302626, 0.01373410]. At the higher center it exceeded the upper edge
of [0.01300495, 0.01358896] by 0.00001491. Both fresh direct baseline controls
passed the raw balance tolerances, but the higher stiffness range crossed zero.

| Direct control | Required j, raw | Even stiffness E | Sensitivity range | Sign |
| --- | ---: | ---: | ---: | --- |
| Lower | 0.01376771 | −0.24476 | [−0.36474, −0.12479] | Negative |
| Higher | 0.01362007 | +0.11231 | [−0.04619, +0.27082] | Unresolved |

### Free releases at the planned comparison

All 48 supported trials were still connected at update 64. Each group had
8 independent trials. Gain is the signed difference of the upward and
downward means divided by their initial separation of 0.025. Drift is the
unpushed mean minus its launch value. The gain band uses ±2 error scales
stratified by link initialization. The bands and sensitivity ranges in this
report have no assigned confidence level. There are no p-values.

| Start | Downward | Unpushed | Upward | Gain | Gain band | Drift |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Lower | 0.726079 | 0.860724 | 0.893955 | 6.715 | [0.640, 12.790] | −0.01562 |
| Higher | 0.910704 | 0.906410 | 0.911011 | 0.012 | [−1.486, 1.510] | −0.02021 |

Both gain bands include 1. Both absolute drifts exceeded 0.0125. The
higher displaced means both ended below the downward launch of 0.914120.
Individual paths matter. At the lower downward launch, 3 of 8 trials
had fallen to 0.4565–0.5576 by the comparison. One higher unpushed trial
was already at 0.7501. All of these trials contributed to the means.

By update 112, 4 lower downward trials had lost a wall at updates 84, 86,
90 and 107. One higher unpushed trial lost a wall at 110. All 43 other
supported trials remained connected. The endpoint comparisons for both
triplets were withheld to avoid conditioning on survival. All 16 trials
without support lost a wall, at updates 46–53 below and 51–58 above.
Every first loss was at a wall.

### Why a balance point can be easier to locate than to hold

These calculations follow the lock. They leave all decision rules unchanged.

The [load window proof](LoadWindow.lean) concerns a stationary branch
with common outer coupling x, source j(x) and relaxed same-sign stiffness
E(x). Let c be a turn with E(c) = 0. On the increasing side, suppose
m(t−c) ≤ E(t) ≤ M(t−c) throughout the interval from c to x. For instance,
derivative bounds on E imply those inequalities. The source slope
[identity](WallLoad.lean) then gives

    m (x−c)² / 20 ≤ j(x)−j(c) ≤ M (x−c)² / 20.

The proof compares j with the two quadratics by the mean value theorem.
If an applied load undershoots the intended j(x) by more than the upper
bound, it is below j(c). This could remove the intended balance entirely.
A finite grid does not certify these interval hypotheses.

The [release proof](ReleaseBalance.lean) addresses a separate question.
When the interior is balanced at the displaced x and both walls share
that value, their raw mean initial rate is R(x)[J−j(x)]. Strictly rising
j gives a restoring initial sign at the right source. Strictly falling
j gives the opposite. A lower slope bound also quantifies the mismatch
that preserves the sign. At balance the drift derivative is −R E / 10.
Once released, the interior may depart from its stationary profile and
the two walls may separate. The results imply no long-time stability.

### How uncertainty in the interior reaches the walls

For each fit let u be the tangent with both wall components equal to one
and interior components −G⁻¹ D_IW (1,1)ᵀ, as in the [protocol](cb-003h.md).
For a small change δq in the empirical mean score at fixed K, rebalancing
changes the interior by G⁻¹ δq_I to first order. Substitution in the wall
balance gives δj = −uᵀ δq / 20. The factor 20 accounts for the two
horizontal walls and their common source normalization. At a differentiable
minimum, displacement of the minimizing x contributes no first-order
change in j.

The [supplementary calculation](release_followup.py) uses the normalized
weights at the fitted minimum. For chain i take its contribution to
−uᵀ(Q−⟨Q⟩)/20, summed with the weights and multiplied by the chain
count. Estimate the error scale of the mean as the square root of the sum
of the two within-start sample variances divided by 32. This keeps each
correlated chain intact as a sampling unit. Perturbing the relative weight
of chains 0 and 5 by ±0.0005 in each bank and resolving the interior
checked the corresponding derivatives to within 2×10⁻¹³. This is a
first-order sampling diagnostic conditional on the model, with no assigned
confidence level. It does not estimate thermal, material or laboratory
uncertainty.

### Size of the fitted load window

For each fit we solved for b = 0.99 on the increasing side after the run.
The first-order scales below measure the sampling variation of the absolute
load at the fitted minimum. The ratios compare that variation with a fitted
load increment. They are descriptive and do not measure uncertainty in the
increment itself.

| Fit | x at b = 0.99 | Δx from minimum | Δj from minimum | Load scale | Scale / Δj |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 0.903468 | 0.002158 | 1.693×10⁻⁶ | 1.547×10⁻⁴ | 91.4 |
| B | 0.905824 | 0.002271 | 1.846×10⁻⁶ | 1.531×10⁻⁴ | 82.9 |

This distinction matters. Reusing a sample can make local differences
precise while leaving the absolute level uncertain. Resolving the shape
on a finer grid alone would leave this source of error in place. The
release centers were chosen farther from the minima. The tiny increments
in the table apply only to the near-mode search.

### What would distinguish drift from recovery?

First estimate absolute balance and the restoring sign at the proposed
centers on fresh baseline controls. Freeze the single common load before
opening a separate validation sample. If the pair passes, use matched
triplets for the releases. Copy a common equilibrated microscopic start
within each triplet, apply the prescribed displacements and let every
coupling evolve. This estimates response to a sudden perturbation.
If equilibrium at each displaced profile is required instead, include
a separate equilibration step and verify its marginal distribution.

Share random draws within a triplet only after checking that this
preserves each arm's sampling law. Replicate independent triplets and
analyze their within-triplet differences. Keep absolute center drift
and first losses as separate outcomes. A shrinking relative gap while
the center moves cannot establish return to the original balance.

### Review, verification and provenance

* The [pre-run review](review-003h.md) covered the physics, statistics,
  simulation driver and a corrected neutral-start check. A separate
  internal post-run reviewer reconstructed reflected moments from raw
  chains, solved the 10 symmetry-reduced interior equations independently
  from the anchor and reproduced both grids and all 20 B sensitivity splits.
  The largest envelope difference reported was 5.24×10⁻¹¹. Separate direct
  controls, checkpoint gains, losses and load scales agreed.
* Lean checked the 5 [release statements](receipts/lean-003h.log) and 3
  [window statements](receipts/window-003h.log) with only the standard
  axioms shown in the logs. The first set was locked before simulation.
  The second set and [supplementary estimates](receipts/followup-003h.json)
  were developed after the run. None changed the verdict.
* The [lock](receipts/cb-003h/lock.json) records the environment and
  source bundle. The clean study commit was
  `b75f8e360a6231cdcbe52a7854ec7dc904cd6ed5` with Foundation at
  `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf`. The pre-run bundle SHA-256
  was `f7ca95eb59998279945e83bf0cf47eb104b82dcdc331ecd69d5cfaf9f6ac2da6`.
* The [run](receipts/run-003h.log) recorded 48 baseline and 64 living
  chains, 90,036 gauge sweeps and 6,125 living updates with no clipped
  blocks. All 5 numerical checks passed. The [summary](receipts/cb-003h/summary.json)
  and decisions were recomputed from the raw chains. The [manifest](receipts/cb-003h/SHA256SUMS)
  covers the 112 raw archives, lock, engine checks and summary.
* The [clean replay](receipts/replay-003h.log) matched all 116 files
  byte for byte, including the manifest. This verifies reproducibility
  for the same seeds. Only the independent chains add sampling evidence.
  See the [reproduction instructions](README.md#reproduce-cb-003h)
  and [program checksums](SHA256SUMS).
