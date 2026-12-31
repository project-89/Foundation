---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003e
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
  - doc_id: coherence-bridge-result-003d
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [CliffordCLR, static stiffness, reciprocal action, SU(5)]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Record CB-003E and distinguish locked measurements from analytical follow-ups.
---

# CB-003E · How much stiffness does the living slab cancel?

## Story Emerging from the Data

**The matched slab stayed connected. Feedback removed just over half the
restoring stiffness in its most responsive direction.** The highest estimate
was 58.5%. Even the largest predeclared sensitivity check reached only 64.6%.
We were looking for at least 99%.

The strongest response moved both walls together and extended through the
interior. Moving the walls oppositely produced a weaker response. We also
pushed the smallest slab directly along its strongest direction. The result
agreed with the prediction made from independent fluctuations.

This experiment tests a specific change to the gauge action derived in
[CB-003D](result-003d.md). The gauge field and the living update now use
the same alignment combinations in their work balance. The change leaves
substantial positive stiffness in the measured regime. We found no evidence
here for the very soft, long-lived mode needed by the proposed bridge.

The 99% condition concerns a regular oscillatory pole within one tenth of a
positive bath gap, including its damping rate. It applies to a reciprocal
dynamical model under [explicit assumptions](cb-003e.md). The simulated
boxes are finite. Their estimates do not prove a population bound, establish
the assumed bath spectrum or exclude other mechanisms.

## What was measured

We used the same twelve-layer SU(5) geometry, ξ=10, and archived starting
profile as the prior pilot. The new log weight per cell is Kᵀ B A P. Here
P is the vector of 23 loop means over **all** orientations, A mixes them
into the living alignment inputs, and B contains the loop counts and
vertical scale. The old weight was Kᵀ B P. This is a new equilibrium
ensemble. No earlier pilot covariance is used for the estimates.

Each box had eight living chains from lower and higher coupling profiles
and ordered and disordered gauge links. Both walls were free to evolve.
After 64 warmup sweeps each chain performed 96 living updates with four
sweeps per update. Every chain kept all 23 coordinates active. The average
of the last 32 coupling states and its mirror gave one symmetric candidate
per box. All three passed the locked stationarity checks.

[Explore the living wall paths and estimates](stiffness-003e.html).

| Spatial width L | Time period T | Outer horizontal K | Central horizontal K | Largest horizontal residual | Largest estimated horizontal correction |
|---:|---:|---:|---:|---:|---:|
| 2 | 8 | 1.06086 | 2.02198 | 0.000269 | 0.00317 |
| 2 | 16 | 1.05735 | 2.02104 | 0.000414 | 0.00322 |
| 4 | 8 | 1.00610 | 1.99301 | 0.000263 | 0.00361 |

The archived outer horizontal K was 1.32265. All three candidate profiles
moved appreciably away from it. The outer vertical K stayed close to 2.622.
The residual is the alignment error A⟨P⟩−d measured independently at the
candidate. The estimated correction solves the first-order stationarity
equation. Its largest vertical component was below 0.000050. These checks
support a local equilibrium interpretation at the declared resolution.
Longer-lived drift and other basins are possible.

### The critical-stiffness test

Eight fresh fixed-K controls per box measured how the equilibrium gauge
field responds at each candidate. They supplied 256 recorded sweeps each
after 128 warmup sweeps. Freezing K in this control isolates the derivative
from the fluctuations introduced by the living update. Each estimate
uses independent replicas within each initialization and accounts for
the volume and all loop multiplicities.

Let H be the positive diagonal curvature of the coupling cost and
S=V Cov(B A P) the feedback curvature. The largest generalized eigenvalue
of (S,H) is the greatest cancellation fraction over the 23 directions.
A value of one means that the restoring force vanishes to linear order
in at least one direction. Above one the free energy has a negative
curvature direction. All three estimates were well below that point.

| L | T | Same-sign walls | Opposite-sign walls | Held-out directions | Sensitivity maximum |
|---:|---:|---:|---:|---:|---:|
| 2 | 8 | 54.60% | 25.68% | 57.11%, 56.28% | 61.34% |
| 2 | 16 | 52.18% | 26.03% | 51.36%, 53.85% | 58.89% |
| 4 | 8 | 58.53% | 28.69% | 61.64%, 54.04% | 64.59% |

The first two percentages maximize over **all layers** in each reflection
sector. Held-out values use directions chosen on one half of the chains
and evaluated on the other half, then swap the halves. The sensitivity
maximum also checks starts, time halves, replica omissions, mirror averaging,
pooling and twice a matrix jackknife scale above the full estimate.
It has no assigned confidence level. The lag-one correlation of the leading
score was 0.20–0.25. Treating every sweep as independent would miss that
dependence.

The wider box had the largest response. There are only two spatial widths,
and the estimates vary across independent chain splits. We cannot establish
a volume scaling law from these three cases.

### An independent push on the smallest box

The direction selected on the fixed controls defined two shifted source
ensembles with eight new chains each. Their measured central slope was
**0.56025**, compared with **0.55309** predicted by reweighting the original
control sample at the same finite amplitude. The difference was 0.00716
and the new-chain error scale was 0.03972. The zero-amplitude estimate
was 0.54605. Finite amplitude and the estimator change explain why the
prediction being checked differs from the zero-amplitude statistic.

This comparison tests the sign and scale of a response measured with
new gauge configurations. It covers one direction and one box. It omits
uncertainty in the reweighted prediction. No physical force was applied.

## What the mathematics tells us

[Stiffness.lean](Stiffness.lean) connects the matched source to Foundation's
finite Gibbs derivative and obtains directional curvature as the bare cost
curvature minus the volume times a variance. The [protocol](cb-003e.md)
gives the separate compact-integral argument for SU(5). The Lean proof also
transfers a uniform bound on real directions to complex mode vectors.

For the assumed reciprocal oscillator model, if the true cancellation is
bounded above by b<1 and g is a positive lower bound on the bath frequencies,
a regular nonreal coupled pole obeys

    |s| / g ≥ √(1−b).

For example, putting the largest sample estimate into the right side gives
0.644, and putting in the largest sensitivity value gives 0.595. Both are
far above the proposed 0.1. These are illustrations of the scale of the
shortfall. Sampling uncertainty prevents using these values as certified upper bounds. Neither g
nor a laboratory time unit was measured.

[ReciprocalTangent.lean](ReciprocalTangent.lean) adds a separate result
after the lock. With the matched work law, a fixed active graph and
instantaneous gauge adjustment, every eigenvalue of the local mean
coupling tangent is real, even at a point with residual drift. At equilibrium
positive stiffness gives strict decay. The coupling rates can change sign,
but this local mechanism cannot split into an oscillatory pair. A delayed
gauge response remains a distinct question. See the
[derivation and its limitations](analysis-003e.md).

## Exploratory checks outside the lock

**Where the response lives.** In stiffness-normalized coordinates over
99.95% of the leading direction's squared norm is horizontal. The four
wall coordinates carry 29–33% of it. The most responsive direction is a
collective, reflection-even change, with the largest horizontal components
at the two outer surfaces. This is a static direction. Its spatial pattern
does not establish a traveling excitation.

In the widest box, holding the interior still leaves 24.0% maximum
cancellation at the even wall. Allowing the interior to relax raises it
to 34.1%, corresponding to 1.52 times the bare static compliance in that
normalized channel. The odd wall reaches 19.6% after interior relaxation.
The [wall calculation](stiffness_wall.py) checks the reduction against
the full inverse. [All three decompositions](receipts/wall-003e.json)
are retained.

**How much the profile matters.** We used [local reweighting](stiffness_profile.py)
to move the common K by the estimated stationarity correction, and separately
recomputed the candidate after omitting each living chain. This calculation
uses a pooled empirical covariance and its own zero-shift baseline. It
compares 55.48%, 54.06% and 58.49% before the correction with 55.05%,
53.82% and 59.09% afterward. No single living-chain omission moved the
corresponding baseline by 0.4 percentage points. The smallest weight
fraction 1/(n Σw²) was 0.989 for normalized weights w. This checks
concentration of the reweighting factors only. The sweeps remain correlated. The [profile diagnostics](receipts/profile-003e.json)
cover small displacements around the measured state.

## What would change the conclusion?

The current reciprocal, twelve-layer regime misses the soft-mode screen.
The most discriminating continuation would vary slab thickness at fixed
local rules and anisotropy. Track the smallest restoring curvature and the
survival of both outer layers from both sides. A reproducible approach to
zero curvature on a connected branch would justify a dynamical spectrum
study. Loss of the wall or a jump between different states would give a
different explanation for an apparent large response. These data cannot
choose among those possibilities at other thicknesses.

## Verification

The [pre-run review](review-003e.md) and protocol preceded the clean lock
`cbc463adbf628a85e24f1213d07dfa79e0fed424`. The [lock record](receipts/cb-003e/lock.json)
contains the Foundation revision, kernel and pre-run bundle digests, compiler
and library versions.

The primary run comprised **64 chains, 23,552 sweeps and 2,304 living
updates**. The 24 fixed controls supplied 6,144 recorded vectors and the
16 shifted-source chains supplied 2,048 more. No chains were discarded.
The [summary](receipts/cb-003e/summary.json) is recomputed from the
[raw manifest](receipts/cb-003e/SHA256SUMS) by the [driver](stiffness_study.py).
The largest scaled discrepancy in the all-coordinate finite-difference
test was below 9.30×10⁻¹¹. Generalized eigenvalues and parity reconstruction
agreed within 10⁻¹⁵. All four numerical gates passed. The [initial run](receipts/run-003e.log)
and [clean replay](receipts/replay-003e.log) produced 68 identical files,
including all 64 raw chain archives.

An independent numerical review reconstructed all three matrices using
pairwise differences between replicas at each sweep. It read all 64 raw
archives without importing the study estimators. Full spectra and the
two sensitivity endpoints agreed within 1.12×10⁻¹⁵. The independent
source calculations agreed within 1.43×10⁻¹⁴.

The [locked proof log](receipts/lean-003e.log) and
[follow-up proof log](receipts/tangent-003e.log) record seven theorems
each using only standard axioms. [Reproduction instructions](README.md#reproduce-cb-003e)
separate the primary experiment from the analytical follow-ups.
