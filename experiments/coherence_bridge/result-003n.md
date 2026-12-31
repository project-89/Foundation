---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003n
version: 1.0.0
last_updated: 2026-12-16
status: complete
author: Codex
contributors: []

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-program-001
    relationship: extends
child_docs: []
related_docs:
  - doc_id: coherence-bridge-study-003n
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [restoring response, support ablation, finite volume]

# SYNCHRONIZATION
last_sync: 2026-12-16
sync_notes: Report the locked comparisons and separate descriptive accounts of the observed motion.
---

# The walls drew closer while drifting away from home

We wanted to know whether the lattice could undo a push on its own, and whether
giving it more material to move together would make its return more dependable.

**The answer was mixed.** When we switched off outside support, the gap between
opposite releases shrank. But even the releases we never pushed slid out of range.
The lattice could forget part of a disturbance while losing its place.

The outside pull helped mostly by keeping the walls near the target. There was
a surprise here. The pull acted a little more strongly on the release that started higher,
which worked against closing the gap. Yet it also kept the walls where the lattice
itself closed the gap more effectively. In the larger lattice, the net gain in
closing speed narrowly cleared our test.

With support, the larger lattice wandered less in these runs and more pairs
stayed in range. The evidence is still too uncertain to conclude that size
solves the problem. Next we should repeat the longer reliability test at both
sizes with fresh releases and unchanged support. We should keep watching the
unpushed walls so we can tell a quieter return from a quieter miss.

## Technical Details & Receipts

### What was measured

The [locked protocol](cb-003n.md) used the [same 32 preparations](inputs/starts-003k.json)
as the earlier reliability work at T=8. Doubling the periodic Euclidean extent to
T=16 changes 32 cells per layer to 64. Each layer still has one shared horizontal
coupling. Local rules, N=11, L=2, warmup strata, per-site sampling and support
values were unchanged. New full-size warmups were independent, with no tiling or
retuning. The larger box costs twice the cell updates and changes periodic
geometry. This is a two-size comparison, with no inferred scaling law.

The [living paths](corridor_paths.py) measured y, the mean outer wall coupling minus
0.9575. A pair means **two separate releases**, shifted in opposite directions.
From each start and size, four releases per shift used independent noise across
repeats and shifts. Each release was copied with support on and off. All 1,280
support pairs saw identical initial gauge measurements. The sampler could diverge
after feedback. Only the warmup used fixed couplings.

At each time the [analysis](corridor_metrics.py) first averaged within each start.
The unpushed mean is b. Q averages the unbiased variance across the four releases
within each start. Thus different starting geometries cannot inflate Q through
different mean destinations. For displacement h, let \(a_h=(\bar y_+-\bar y_-)/(2h)\).
Use \(k=(1-a)/\tau\) and \(D=Q/(2\tau)\). These are effective finite-interval
responses. Neither is an infinitesimal material constant or an energy curvature.

### Main observation at update 8

The small push is h=.02, the wider probe .06, radius R=.02 and elapsed time
\(\tau=12\). In the following tables T labels the Euclidean period.

| T | Support | Unpushed b | Gap left a | k | Wide k | Q × 10⁶ | D × 10⁶ | kR²/D | P |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | On | +.001201 | .7213 | .02322 | .02368 | 35.56 | 1.482 | 6.27 | 5.39 |
| 16 | On | −.000585 | .7023 | .02481 | .02417 | 18.81 | .784 | 12.66 | 10.78 |
| 8 | Off | −.073889 | .7618 | .01985 | .01921 | 47.51 | 1.979 | 4.01 | 3.53 |
| 16 | Off | −.073803 | .7584 | .02013 | .01918 | 21.07 | .878 | 9.17 | 8.06 |

The unsupported means at T=16 were −.08927 and −.05893 for the opposite small pushes.
Both missed on the **same** side. The unpushed mean was almost four radii below
target. Its squared offset accounted for 99.19% and 99.60% of unpushed endpoint
mean squared error at T=8 and 16. That loss is overwhelmingly a shift, even though
the cloud of endpoints narrows at larger size.

[Explore the observations](corridor-003n.html) with the push and measurement
selectors. The shaded spread uses the square root of within-start variance.
It is a measure of release fluctuations, separate from uncertainty in the mean.

| T | Support | Unpushed stayed 1–8 /128 | Small pair inside at 8 /128 | Pair held 5–8 /128 | All repeats held /32 |
|---|---|---:|---:|---:|---:|
| 8 | On | 128 | 82 | 58 | 1 |
| 16 | On | 128 | 94 | 82 | 5 |
| 8 | Off | 0 | 0 | 0 | 0 |
| 16 | Off | 0 | 0 | 0 | 0 |

All unpushed unsupported releases were below the band by update 3 and remained
below it. A corridor miss is distinct from loss of the connected lattice. Counts
are descriptive. The late test requires both signs at each recorded update with
\(|y|<.02-10^{-12}\). This short window with four repeats differs from the
[previous 32-update, two-release test](result-003m.md). It cannot certify the
24/32 reliability target or continuous survival.

### What the comparisons resolve

Each row is a locked contrast with an approximate simultaneous 95% interval.
The stratified delete-one calculation kept every repeat, sign, support and size
in a matched cluster, with 16 within-stratum pairs, Bonferroni over 12 contrasts,
15 df and critical value 3.37493. Results are conditional on these calibrated loads.
The ratio intervals in particular are linear approximations.

| Contrast | Estimate | Lower | Upper |
|---|---:|---:|---:|
| k off, T=8 | .019849 | .013644 | .026055 |
| k off, T=16 | .020135 | .015619 | .024650 |
| k on − off, T=8 | .003373 | −.002377 | .009123 |
| k on − off, T=16 | .004675 | .000071 | .009278 |
| Wide − small k, 8 on | .000457 | −.002459 | .003373 |
| Wide − small k, 16 on | −.000642 | −.004290 | .003006 |
| Wide − small k, 8 off | −.000637 | −.006301 | .005027 |
| Wide − small k, 16 off | −.000959 | −.005653 | .003735 |
| log(Q16/Q8), on | −.6372 | −1.5161 | .2417 |
| log(Q16/Q8), off | −.8128 | −1.6022 | −.0233 |
| P16 − P8, on | 5.385 | −3.005 | 13.775 |
| P16 − P8, off | 4.530 | −1.321 | 10.381 |

* Contraction without support is resolved at both sizes. The additional closing
  rate with support just clears zero at T=16. At T=8 it remains uncertain.
  Different interval decisions do not demonstrate an interaction with size.
* The wider push does not resolve a different slope. Its midpoint lies
  .00375–.00562 below the unpushed mean across the four cells. A symmetric
  slope can hide this asymmetry. Linearity and saturation both remain open.
* The variance ratio is .529 [.220, 1.273] with support and .444 [.201, .977]
  without it. Only the latter clears the planned test. Both score estimates
  roughly doubled, but **neither precision gain met the decision rule**.

### Why precision can mislead

[CorridorBalance](CorridorBalance.lean) proves for the affine moment model
\(m'=am+b,\ V'=a^2V+Q\), with \(|a|<1\), that the mean and variance tend to
\(b/(1-a)\) and \(Q/(1-a^2)\). Thus centered precision is
\(P=(1-a^2)R^2/Q=(kR^2/D)(1-k\tau/2)\). The finite-interval correction matters.
[CorridorOccupancy](CorridorOccupancy.lean) separates a quantile threshold at one
observation from survival over a sequence, and bounds off-center misses by
the second moment divided by the remaining squared margin.

For centered stationary Gaussian marginals, 75% at one check needs P ≥ 1.3233.
A union bound makes P ≥ 7.0760 sufficient for 75% across 32 such checks, even
with dependence. The larger unsupported box clears that illustrative number
and nevertheless scores **zero** actual late stays. The distribution is moving
off target. Even the affine extrapolation centers it around −.305, far beyond
the probed region. That extrapolation has no established physical validity.

### How the support changes the motion

[SupportSecant](SupportSecant.lean) fixes the immediate extra rate as \(Jr(x)\)
for CLR response r. It raises the unpushed rate by .007406 at either size and
**reduces** the initial negative rate slope by .006433. With support the initial
small-kick slope is .03611 at T=8 and .03731 at T=16. Without it the corresponding
values are .04254 and .04375. The later support contrast has the opposite sign.

The following **post-lock accounting** explains that sign change along the
observed paths. [SlopeLedger](SlopeLedger.lean) splits the closing rate using
high-minus-low differences and pair averages. For \(f=(c+J)r-gx\), the difference
\(f_- - f_+\) is
\(g\Delta x-\bar c\Delta r-\bar r\Delta c-J\Delta r\).
Divide by the initial gap and average over all Euler substeps, both walls and
releases. The sum gives the finite-horizon k exactly for these unclipped steps.

| T | Support | Degree + response | Alignment difference | Direct J | Sum |
|---|---|---:|---:|---:|---:|
| 8 | On | .05255 | −.02392 | −.00541 | .02322 |
| 8 | Off | .04185 | −.02200 | 0 | .01985 |
| 16 | On | .05205 | −.02187 | −.00537 | .02481 |
| 16 | Off | .04157 | −.02143 | 0 | .02013 |

At T=16 the first two terms together gain .01048 with support. The alignment
difference costs .00044 more and the explicit load costs .00537, leaving +.00467.
Support changes the states at which the response is evaluated. Only the total
on/off comparison is an intervention. These terms share the resulting trajectory
and cannot be varied independently in this account.

### What is left of the wandering

A second **post-lock diagnostic** uses [CorridorResidual](CorridorResidual.lean).
Demean the unpushed coordinates within each start across repeats. Call the
results at updates 4 and 8 X and Y. With \(U=Y-a_4 X\), write \(W=\langle U^2\rangle\)
and \(C=\langle XU\rangle\), retaining the sample-variance denominator. Then
\(Q_8-(1+a_4^2)Q_4=(W-Q_4)+2a_4 C\).

| T | Support | a₈ − a₄² | b₈ − (1+a₄)b₄ | (W−Q₄) × 10⁶ | 2a₄C × 10⁶ | Excess Q × 10⁶ |
|---|---|---:|---:|---:|---:|---:|
| 8 | On | .0389 | .000150 | −7.292 | 7.034 | −.259 |
| 16 | On | .0232 | −.000372 | 2.807 | 3.782 | 6.589 |
| 8 | Off | .0777 | −.001844 | −4.368 | 13.153 | 8.785 |
| 16 | Off | .0812 | −.002015 | 2.004 | 5.207 | 7.211 |

In the smaller supported box the two terms nearly cancel. A close variance
prediction can hide residuals that move with the earlier displacement.
The residual includes feedback and possible model error. No inference of
independent innovations, a universal diffusion floor or a stationary law follows.

For supported late pair failures, the half-gap alone reached the radius in
23 of 70 misses at T=8 and 10 of 46 at T=16. In the remaining 47 and 36 misses,
the absolute midpoint error and half-gap exceeded the budget only in combination.
The midpoint alone never reached the radius in these supported pairs.
A longer supported test should record both quantities throughout the late window.

### Work and scope

Per cell, the external potential is −10 J times the sum of outer couplings.
After the common kick, removing support costs +.275016 on average at each size.
Retaining constant support incurs no switching work. Its mean signed transfer
during motion is −.000492 and −.000638 at the two sizes, pooled over all pushes.
The ablation intentionally changes external work. Preparation, kicks and gauge
sampling remain external. No conversion into laboratory energy is available.

These data support a local contracting response after the external load is removed.
They do not establish self-centering, autonomous stability, a new scalar mode,
universal gravitational coupling or a way around the earlier no-go results.

### Verification

* Local [pre-run review](review-003n.md) and lock
  `44b9b9662e43f3f66d562ce47172c0e88c3ea112`. The [environment](receipts/cb-003n/lock.json)
  pins Foundation at `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf` and source bundle
  `7ac93a2d1a5d157d19b7c06040365b6342ddc3b694a049d846527a2573eec0b3`.
* The 16 [pre-run Lean statements](receipts/lean-003n.log), 3 [residual statements](receipts/residual-003n.log)
  and 2 [closing rate statements](receipts/slope-003n.log) passed with warnings fatal.
  No placeholders. Only propext, Classical.choice and Quot.sound.
* All 2,560 paths finished. There were 20,480 living updates and 344,064 gauge sweeps,
  including 16,384 preparation sweeps. No disconnections or clipped alignments.
  All coordinates moved by more than 2.21×10⁻⁵ in at least one update per path.
  Maximum errors were below 3.42×10⁻¹³ in the source, 8.89×10⁻¹⁶ in the path and
  7.81×10⁻¹⁷ in the first-rate support identity. [Both box checks](receipts/cb-003n/checks.json)
  and the response calibration passed.
* The [driver](corridor_study.py) reproduced the [locked summary](receipts/cb-003n/summary.json)
  from [raw records](receipts/cb-003n/SHA256SUMS). The final independent check
  reconstructed every path and all 12 contrasts including interval endpoints.
  Largest state error below 1.12×10⁻¹⁵, largest interval or estimate discrepancy
  below 9.11×10⁻¹⁵. Pairwise differencing across repeats also reproduced the
  residual partition. The [post-lock calculations](corridor_followup.py)
  recover both secants at every update within 1.37×10⁻¹⁵ in the [supplement](receipts/followup-003n.json).
* Summary SHA-256 `e0eb5d4c9eb8cfb183bb95698331696513b9422ea45f0ea8702cd0dd7ab11c1a`.
  Raw manifest SHA-256 `328d79bb7dd866bf2ddc7811728f6e68babacc7c8a89f763057d3d4f974db154`.
* The [full replay](receipts/replay-003n.log) matched all 68 [original files](receipts/run-003n.log)
  byte for byte, including all 64 raw archives. Replay reused the original seeds
  and added no statistical observations. See the [reproduction steps](README.md#reproduce-cb-003n)
  and [program checksums](SHA256SUMS).
