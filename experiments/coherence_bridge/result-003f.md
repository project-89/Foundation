---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003f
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
  - doc_id: coherence-bridge-result-003e
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [CliffordCLR, thickness, matched action, wall loss]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Report CB-003F thickness scan, control estimates and clean replay.
---

# CB-003F · Where does the wall give way?

## Story Emerging from the Data

**The surviving slabs softened as we removed layers. Then the walls
failed.** In the main scan the strongest feedback cancelled 37.0% of
the restoring stiffness at 14 layers, 42.4% at 13 and 52.2% at 12.
At 11 layers every trial lost an outer wall. None of the surviving
slabs approached the proposed 99% threshold.

The most revealing observation came from the decline. At a mean wall
coupling of 0.85 each wall considered alone still had positive
curvature. A change involving the walls and the
interior already had **negative** curvature. The slab had lost collective
stiffness well before the numerical deletion threshold of 0.08.
All four measured profiles had a downward wall drift.

The [derivation](analysis-003f.md) explains how even 99% cancellation
can occur with a continuing downhill drift. That distinction matters for
the bridge hypothesis. A stationary soft state must satisfy force balance
at the same profile where the restoring force becomes weak. We found
no such state in this scan, and no evidence here for a propagating field
or a gravitational effect.

[Inspect individual wall paths and compare curvatures](thickness-003f.html).

## What changed when we removed layers

The [locked design](cb-003f.md) kept the matched SU(5) action, anisotropy
ξ = 10 and living coupling law of [CB-003E](result-003e.md). N is the
number of layers across the open direction. Each of ten geometries had
eight independent trials, crossing two coupling starts with ordered and
disordered gauge links. The couplings evolved freely, including both
walls. The first disconnection ended a trial. A trial still intact at
160 updates was censored there. Updates have no laboratory time units.

| Layers N | First loss from lower start | First loss from higher start | Survived to 160 |
|---:|---:|---:|---:|
| 8 | 9–10 | 14 | 0/8 |
| 9 | 13 | 20–21 | 0/8 |
| 10 | 20–22 | 34–36 | 0/8 |
| 11 | 53–59 | 78–88 | 0/8 |
| 12 | — | — | 8/8 |
| 13 | — | — | 8/8 |
| 14 | — | — | 8/8 |

These are updates on the primary box with spatial width L = 2 and
Euclidean time period T = 8. At T = 16 all eight 11-layer trials lost
a wall at updates 52–88 and all eight 12-layer trials survived. At
L = 4, T = 8 all eight 11-layer trials lost a wall at updates 41–66.
The earlier 12-layer result at that width ran for 96 updates with a
different lower start. It is outside this scan.

Of the 48 disconnections across all geometries, 40 began with both
outer horizontal layers crossing the cutoff in the same block and eight
with one. No interior coordinate crossed first. Replaying the finite
Euler proposals before removal of adjacent vertical edges made that
distinction possible. The other 32 trials reached the horizon and all
four candidate geometries passed the living and independent control checks.

The locked rule therefore gives **[11, 12]** as the observed boundary.
Integer thickness, two starting profiles, eight trials per box and a finite
horizon leave both alternate basins and late loss open. We have no basis
for declaring a thermodynamic phase transition or placing a critical
point between integers.

## How much stiffness survived?

For each passing geometry, the last 32 living states of each replica
defined a common reflected candidate. Eight fresh chains sampled the
gauge response with K held fixed solely for this control. Each supplied
256 measured sweeps after 128 warmup sweeps. The gauge response S is the
volume times the covariance of the matched alignment sources. The
bare stiffness H comes from the local CLR law. D = H−S measures the net
curvature. For positive H, b is the largest ratio of feedback to bare
stiffness over all directions, including the interior.

| N | L | T | Outer K | Min eigenvalue of D | b | Upper sensitivity check |
|---:|---:|---:|---:|---:|---:|---:|
| 12 | 2 | 8 | 1.06533 | 0.98583 | 52.16% | 60.76% |
| 13 | 2 | 8 | 1.15198 | 1.32716 | 42.36% | 48.39% |
| 14 | 2 | 8 | 1.19819 | 1.52072 | 37.00% | 43.17% |
| 12 | 2 | 16 | 1.06465 | 0.98867 | 51.94% | 60.49% |

All four strongest directions were even under reflection. The largest
absolute horizontal alignment residual was 0.0008811 or less and the largest
estimated horizontal correction was below 0.00478. The sensitivity check
includes start and time splits, omissions, alternative pooling and a
matrix variation allowance. It has no assigned confidence level.

Under the [reciprocal oscillator assumptions](cb-003e.md) a regular
oscillatory pole of magnitude at most one tenth of the bath gap needs
b ≥ 0.99 at a stable equilibrium. The estimates miss this condition by
a wide margin. The bath gap and real-time dynamics remain undetermined.

## What the falling slab revealed

The thickest primary case with complete wall loss was N = 11. At each
of four predeclared levels we interpolated the first downward passage
of the **average** of the two outer couplings in each trial. Eight fresh
control chains measured each reflected mean profile. The remaining
coordinates vary across these profiles. These measurements describe
snapshots selected during a decline. None passed the stationarity tests.

| Wall K | Alignment minus target | One wall diagonal | Minimum of D | b | Largest instantaneous tangent rate |
|---:|---:|---:|---:|---:|---:|
| 0.95 | −0.01597 | +0.74159 | +0.30571 | 80.08% | −0.02276 |
| 0.85 | −0.01292 | +0.11156 | −0.28149 | 140.72% | +0.00838 |
| 0.80 | −0.01493 | −0.25611 | −0.63604 | 513.30% | +0.02282 |
| 0.75 | −0.01967 | −0.59605 | −0.92003 | undefined | +0.03004 |

The tangent includes the term from residual drift. Its rates belong to
the instantaneous mean law in CLR units. At 0.75 the bare wall curvature
is already negative, so dividing by positive bare stiffness has ceased
to make sense. Even at 0.80 the denominator is only 0.09478, down from
1.04605 at 0.95, while the wall feedback rose from 0.30446 to 0.35089.
This explains much of the apparent amplification.

### Which coordinates matter at 0.85?

This [post-lock analysis](thickness_blocks.py) partitions D into the two
outer horizontal coordinates W and all remaining coordinates G. Let C
be the cross block. G was positive definite, with smallest eigenvalue
1.05866. Minimizing just the **quadratic term** over the latter coordinates
gives W−C G⁻¹ Cᵀ. This is a local curvature diagnostic on a drifting
profile. The analysis makes no claim that the interior actually settled.

* For a unit displacement of both walls in the same direction with the
  other coordinates held still, the curvature was +0.01995. With the
  minimizing interior displacement included it fell to **−0.36146**.
  Moving the walls oppositely with the same minimization gave +0.18220.
  These numbers use unit wall norm. The full minimum in the table uses
  unit norm across all coordinates.
* Across 13 [sensitivity checks](receipts/blocks-003f.json), the smaller
  single-wall diagonal stayed between +0.099 and +0.124. The full minimum
  stayed between −0.343 and −0.222. The same-sign minimized curvature
  remained negative and the opposite-sign value remained positive.
  The checks used two link starts, two time halves, the unreflected matrix
  and eight omissions.
* The two-wall block alone was borderline. Its minimum ranged from
  −0.0030 to +0.0429 and was negative in the early time half. We cannot
  say the interior is essential for the sign change. Separately, directions
  selected to minimize D on one four-chain half gave −0.2573 and −0.3302
  when evaluated on the other half in the two directions of the split.
  All splits share the same selected profile.

### Is the cutoff driving the observation?

The local target reaches its minimum at K★ ≈ 0.78604. In all 48 failed
trials the weaker wall passed this turn and never returned above it in
the recorded blocks. No survivor reached it. At N = 11 in the primary
box the weaker wall crossed the turn at updates 14–47, **37–41 updates
before deletion** on the corresponding paths. All 16 outer walls in
that group experienced at least 42 consecutive blocks below the minimum
required alignment. Among the surviving primary N = 12 trials the
longest such interval was three blocks.

These [additional first passages](receipts/paths-003f.json) track the
minimum of the two outer values, using the final proposed value before
deletion. Measuring early crossings does not simulate an alternative
cutoff. Four fixed profiles likewise cannot locate a precise zero of
the curvature along individual noisy histories.

## Verification and provenance

Three [pre-run reviews](review-003f.md) covered the wall law, stiffness
estimator and sampling driver. The [lock](receipts/cb-003f/lock.json) pins
the study to `5433614197e9f8d7aa6656d09d8a1834b30f89e5` and Foundation
to `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf`. The
[summary](receipts/cb-003f/summary.json) covers 80 living chains, 32
candidate controls and 32 transient controls, totaling 7,115 living
updates and 58,156 gauge sweeps. All four numerical gates passed.

An independent internal recomputation from the saved arrays used pairwise
differences within each link start. It reproduced the boundary and the
loss counts. The maximum discrepancies were 8.89×10⁻¹⁶ or less for the
living K updates, 4.21×10⁻¹⁴ for the smallest eigenvalue of D and
5.34×10⁻¹⁵ for b. This checks the arithmetic on the same data. Independent
sampling uncertainty remains. A separate review checked the compact
ensemble argument and the sign of the imposed two-wall tilt.

The [wall law](WallTurn.lean) preceded the run. The
[compact exclusion and tilt](WallRatio.lean), [path checks](thickness_paths.py)
and [block decomposition](thickness_blocks.py) are post-lock additions.
The [first](receipts/lean-003f.log) and [second](receipts/ratio-003f.log)
Lean logs cover 19 theorems with only standard axioms. No theorem
asserts a measured physical coupling or a critical layer count.

The [original run](receipts/run-003f.log) and [full replay](receipts/replay-003f.log)
used clean pinned checkouts. Both summaries were rebuilt from the recorded
arrays. All 144 NPZ files, the three JSON files and the
[manifest](receipts/cb-003f/SHA256SUMS) matched byte for byte.
[Reproduction commands](README.md#reproduce-cb-003f) include the
supplementary checks.

## What to test next

Follow stationary solutions under a continuous, explicitly accounted
wall source at fixed thickness. Vary the source in both directions.
Solve the full alignment balance, including the interior, and use
independent controls to measure the curvature at the same solutions.
A fold would require a vanishing stiffness direction on the stationary
branch and a turn in the source along that branch. A failure of the
living trajectories alone could instead reflect escape from a basin.
Keep the zero-source result separate. An imposed source changes the
physical question, and even a confirmed fold would leave propagation open.
