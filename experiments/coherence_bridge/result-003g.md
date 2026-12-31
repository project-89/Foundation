---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003g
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
  - doc_id: coherence-bridge-result-003f
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [CliffordCLR, folded branch, wall load, soft mode]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Record CB-003G load tests, source removal, numerical limits and replay.
---

# CB-003G · Can an external source hold a soft wall?

## Story Emerging from the Data

**The source held the eleven-layer slab together. The walls failed after
we switched it off.** All eight trials survived the full 384 updates
under varying support. All eight lost an outer wall 39–55 updates after
release. Without support from the start, the same initial couplings led
to a wall loss in 60–67 updates in every trial.

There is evidence of a turn in the relation between wall coupling and
the source needed for balance. A collective restoring stiffness changed
sign between K = 0.88 and 0.97. The sign changed for the two walls moving together.
The opposite motion retained positive stiffness across the scan.

At K = 0.92, the strongest estimated response cancelled **99.17%** of
the bare stiffness. Splitting the samples changed the sign of what was
left. The independent extra measurement at K = 0.91661 gave **97.89%**,
also with unresolved sign. **No point passed the stable near-mode test.**

The [locked rules](cb-003g.md) classify this as a turn candidate. They
do not identify a critical source, prove that the samples lie on a single
stationary branch, or establish a propagating field or a gravity effect.
The closest estimates were obtained with an external source and only in
one finite geometry. [Explore the two tests](load-003g.html).

## What the source does

We used the eleven-layer L = 2, T = 8 slab from [CB-003F](result-003f.md).
For the two outer horizontal couplings K_L and K_R the per-cell free
energy gains the term −10 j (K_L + K_R). Positive j supplies additional
alignment to each wall. The gauge sampling law at fixed K is unchanged.
The load is dimensionless and the updates have no assigned physical time.

We asked two complementary questions.

* **Can the living slab survive a source cycle?** In this test all
  21 couplings evolved under the CLR law. Nothing fixed either outer
  position. An unforced group began at identical couplings with fresh
  links. Neither group was forced to maintain reflection symmetry.
* **Where could the stationary solutions turn?** A control prescribed
  both outer couplings at the same x while the other 19 couplings
  evolved. Four replicas traced x upward and four downward. We then
  measured the source needed for balance and the curvature with eight
  fresh fixed-K gauge chains per candidate. This inverse construction
  can represent unstable states that a free trajectory would leave.

## Free motion and withdrawal

| Source j | Updates at this stage | Entered | Completed | Last 24 updates, mean wall K of completers |
|---:|---:|---:|---:|---:|
| 0.022 | 64 | 8 | 8 | 1.06774 |
| 0.017 | 64 | 8 | 8 | 1.00897 |
| 0.015 | 64 | 8 | 8 | 0.97069 |
| 0.017 | 64 | 8 | 8 | 0.99173 |
| 0.022 | 64 | 8 | 8 | 1.05871 |
| 0.011 | 64 | 8 | 8 | 0.90975 |
| 0 | up to 160 | 8 | 0 | — |

The mean wall coupling on the first visit to 0.017 was 0.01723 higher
than on the second. Six of eight differences were positive. The stages
were short, and the slab began each visit in a different state. This
cannot distinguish ordinary lag from persistent hysteresis. Survival
for 64 updates at 0.011 also cannot locate a static threshold. The
released and unforced groups started their zero-source intervals from
different states. Their lifetimes do not isolate a memory effect.

A [post-run accounting](receipts/followup-003g.json) sums the explicit
work of switching j, −10 Δj (K_L + K_R), at each switch actually made.
From the first 0.022 stage through the return to 0.022, the mean was
+0.00933 per cell. Every trial had positive work on that segment. The
source came back to its initial level. The full state need not have
returned. This calculation excludes the first application and final
withdrawal and measures neither total dissipation nor available energy.

## Stationary candidates and their stiffness

Write D = H − S for the net curvature, H for the diagonal bare cost and
S for gauge feedback from equilibrium fluctuations. Let G be the block
on the 19 remaining coordinates. For a unit displacement of both walls
in the same direction, E is the minimum of the quadratic form after
allowing those coordinates to adjust. O is the corresponding opposite
motion. The [derivation](cb-003g.md) gives **10 dj/dx = E** along a
differentiable symmetric stationary branch.

All eight grid points passed the declared balance and direction checks.
The extra probe passed its independent balance checks. The probe was
interpolated from the central stiffness values at 0.90 and 0.92. It had
no new position trace and could not alter the original bracket.

| Wall x | Trace or predicted j | Independent j | E | E sensitivity range | O | Peak cancellation |
|---:|---:|---:|---:|---:|---:|---:|
| 0.84 | 0.01403 | 0.01419 | −0.3748 | −0.545 to −0.205 | 0.0830 | 152.21% |
| 0.86 | 0.01394 | 0.01426 | −0.1996 | −0.303 to −0.096 | 0.2226 | 121.22% |
| 0.88 | 0.01280 | 0.01282 | −0.1397 | −0.246 to −0.033 | 0.3397 | 111.22% |
| 0.90 | 0.01351 | 0.01372 | −0.0763 | −0.349 to +0.108 | 0.4900 | 104.70% |
| 0.92 | 0.01352 | 0.01334 | +0.0156 | −0.209 to +0.240 | 0.6302 | 99.17% |
| 0.94 | 0.01365 | 0.01356 | +0.1982 | −0.017 to +0.413 | 0.7392 | 90.71% |
| 0.97 | 0.01411 | 0.01447 | +0.4295 | +0.312 to +0.547 | 0.8981 | 81.79% |
| 1.02 | 0.01762 | 0.01774 | +0.7073 | +0.616 to +0.798 | 1.1706 | 74.61% |
| 0.91661 probe | 0.01341 | 0.01352 | +0.0388 | −0.109 to +0.187 | 0.5702 | 97.89% |

The loaded wall residuals and the interior correction stayed within
the predeclared tolerances. G stayed positive and every lower O check
was positive. At x = 0.92, preventing interior movement gives +0.43414
for the same-sign wall curvature. Allowing movement lowers the estimate
to +0.01558. The bare wall curvature was still 0.87188, well above the
zero that amplified ratios in the earlier [falling wall](analysis-003f.md).
Here the interior response matters.

The full cancellation ratio b maximizes feedback divided by bare cost
over every direction. Values above 100% mean a negative curvature
direction. At x = 0.92 the sensitivity range for b was 85.20–113.15%.
The early and late halves gave E = +0.09853 and −0.08125. The probe
range for b was 87.03–108.74%. No point had a positive E envelope and
a b envelope inside [99%, 100%). The sensitivity checks have no
assigned confidence level. The proposed reciprocal pole would still
require independent assumptions about dynamics and a bath gap.

## How well can we locate the turn?

The measured j at 0.90 was below those at both 0.84 and 1.02, as
specified. Integrating E/10 from 0.84 gave a maximum absolute discrepancy
of 0.000747 against the changes in independent j, inside the locked
0.003 tolerance. Together with the sign bracket this passes the coarse
turn test. The minimum sampled j occurred at 0.88. The central E zero
interpolated to 0.91661. Neither value locates a verified minimum.

### A local discrepancy

We examined **every adjacent pair** after the run. From x = 0.88 to
0.90 the independently estimated load **rose** by 0.000899. Integrating
the two relaxed slopes over this segment predicted a **fall** of 0.000216.
The interior displacement between the two actual candidates had norm
0.00308. Averaging the two predicted interior tangents and multiplying
by the step in x gives 0.01674. The two sampled profiles do not track
the implied movement closely enough for a precise slope measurement.

The [supplementary calculation](load_followup.py) uses the actual
displacement ΔK of the entire profile. Along the straight segment the
derivative of j with respect to the segment parameter is the mean of
the two wall rows of D ΔK divided by 10. Endpoint averaging gives
+0.000419. Independently of that linearization, reweighting the left
endpoint by exp(V ΔKᵀQ) predicts +0.000408. Reversing the tilt on the
right predicts +0.000403 for the same left-to-right change. This checks
the sign on the sampled segment. A difference of about 0.00049 from
the direct measurement remains. The reweighting uses the same ensembles,
so these estimates share sampling errors.

### The resolution needed

For scale only, if the central E were linear between 0.90 and 0.92, the
load change between its interpolated zero and 0.92 would be only
0.5 × (0.92 − 0.9166084) × 0.0155837 / 10 ≈ **0.00000264**.
At 0.92 the trace and fresh estimate of j differed by 0.000182.
The fixed-profile chain-mean error scale was 0.000197, using the square
root of the sum of the two within-start sample variances divided by 16.
That scale excludes uncertainty in the profile and model. The calculation
illustrates the precision problem. The width of a stable interval remains
unknown.

## What Lean establishes

[WallLoad.lean](WallLoad.lean) proves the relaxed quadratic form, null
direction, even kernel and positivity results, derivative law and
conditional source turn. With a continuous branch and the stipulated
slope signs throughout the adjacent intervals, the load has a strict
minimum and each nearby higher load has a solution on either side.
These are hypotheses about a continuous branch.

The post-lock [SoftSide.lean](SoftSide.lean) gives a further test.
Let A be the bare cost on the relaxed unit-wall direction and h its
wall contribution. Then A ≥ h. At a strictly stable point the maximum
feedback ratio b is less than one. Evaluating it on that direction gives

    (1 − b) h ≤ (1 − b) A ≤ E.

If E tends continuously to zero on the stable side while h stays positive
at the turn, b must approach one from below. The statement supplies
neither a width for the interval nor evidence that an actual stationary
branch reaches it.

## Verification

The [pre-run reviews](review-003g.md) and
[lock](receipts/cb-003g/lock.json) precede the target samples. The study
was pinned to `8075ea6188c6fb0053ec7cac9d188bb1c3a9e504` and Foundation
to `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf`. There were 96 chains,
57,344 gauge sweeps and 7,040 coupling updates across the constrained
and free runs. No block needed input clipping. The [summary](receipts/cb-003g/summary.json)
includes every sign decision, held control and stopped path.

A separate internal analysis recomputed all 7,040 updates from loop blocks.
It used pairwise replica differences, bordered linear solves and generalized
eigenvalues to check the load, curvature and cancellation estimates.
All 117 complementary matrices tested across the nine profiles were
positive. Maximum discrepancies were below 9×10⁻¹⁶ in the updates and
3.5×10⁻¹⁴ in the main control estimates. These computations verify
the same data and add no independent samples.

The [locked Lean log](receipts/lean-003g.log) and [follow-up log](receipts/soft-003g.log)
cover nine theorems using only standard axioms. The post-lock source work,
chain variation, relaxed direction and adjacent-profile calculations
are in the [supplementary script](load_followup.py). They change no
locked decision.

The [first run](receipts/run-003g.log) and [replay](receipts/replay-003g.log)
used clean pinned checkouts. The [manifest](receipts/cb-003g/SHA256SUMS)
and both recomputed summaries matched. All 100 files in the study output
were identical byte for byte, including 96 raw trial files.
[Reproduction commands](README.md#reproduce-cb-003g) cover both analyses.

## Next discriminating test

At a fixed eleven layers, follow smaller changes in x using the predicted
interior response as a starting point. Rebalance the other 19 coordinates
before measuring the load. Require the residual corrections to be small
compared with the displacement between neighboring profiles. Use independent
chains to compare the resulting local load differences with the integrated
slope on those same intervals. If that consistency check passes, release
the position constraints at one fixed nonzero load on both sides of the
candidate turn. Test whether small displacements return on one side and
grow on the other. The zero-source comparison remains essential.
