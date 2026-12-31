---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-001
version: 1.0.0
last_updated: 2026-12-15
status: completed
author: Codex
contributors: []

# DOCUMENT RELATIONSHIPS
parent_docs: []
child_docs: []
related_docs:
  - doc_id: coherence-bridge-lean-audit-001
    relationship: extends
  - doc_id: coherence-bridge-study-001
    relationship: reports
  - doc_id: coherence-bridge-review-001
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [CliffordCLR, induced gravity, lattice, calibration, response]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Locked CB-001 run with deterministic replay and a separately marked follow-up proof.
---

# CB-001 · Does a spatial disturbance agree with a uniform one?

## Story Emerging from the Data

The living coupling moved as predicted. What an observer infers from that motion
depends strongly on which clock sets the scale of the auxiliary masses used in the
calculation. With the same fixed inertia, making those masses follow the wave speed
gave a response near zero. Holding the masses fixed instead gave a response near −1.
Both choices describe the same unperturbed operator.

The interesting result came from comparing two measurements *within* each choice.
In the fixed-mass, fixed-inertia model the spatial and uniform measurements passed
the agreement margin at the smaller regulator scale and missed it at the larger one.
This happened with both ways of assigning the local coupling to bonds. The two
clock choices with an exact uniform null passed throughout. The precision is too
coarse to distinguish a small coupling from zero.

**Decision.** All six checks passed. The [registered rule](cb-001.md) returns
`NO_COMMON_SLOPE_AT_TESTED_SETTINGS`. A large negative number from the fixed-mass
calculation cannot by itself select a physical coupling. Determining which clock
is physical requires an independent matter observable. Neither repulsion nor a new
propagating mode has been demonstrated.

## What was measured

Two independent operations on the same trial determinant gave the response per
unit change of log K. One probes a spatial alignment modulation through two scalar
metric components. The other changes the uniform coupling and measures two shear
polarizations at each of two amplitudes. We removed the change in clock speed as
specified in the protocol. The living source was integrated separately. This is a
static, one-way calculation with an imposed alignment profile and no feedback.

Each entry below is the largest **matched range** of those six slopes at that
regulator mass over both mesh resolutions and both wave numbers. The decision
uses the worse mass for each interpolation. The margin was 0.10. The per-mass
breakdown is descriptive. These dimensionless values are differences, not forces.

| Inertia | Regulator frequency | Bond rule | M = 0.08 | M = 0.16 | Within margin at both |
|---|---|---|---:|---:|---|
| Follows K | Fixed | Midpoint | 0.00656 | 0.02874 | Yes |
| Follows K | Fixed | Endpoints | 0.01632 | 0.05222 | Yes |
| Fixed | Follows wave speed | Midpoint | 0.00328 | 0.01437 | Yes |
| Fixed | Follows wave speed | Endpoints | 0.01311 | 0.04880 | Yes |
| Fixed | Fixed | Midpoint | 0.03429 | 0.15669 | No |
| Fixed | Fixed | Endpoints | 0.02788 | 0.12789 | No |

For example, at n = 40, q/M = 0.02 and M = 0.16 with the midpoint rule and both
scales fixed, the spatial slopes were −1.09663 and −1.06382. Uniform shear gave
−0.96690 to −0.94272. The sign agrees while the magnitude fails the registered
tolerance. We did not drop this mass or pool it with the other one.

### How much of this outcome was known in advance?

For a homogeneous snapshot set s = exp(a u), a = (1−p)/2. Factoring s² out of
the normalized spectral operator is exact. If C is the shear coefficient evaluated
at fixed coordinate q in the background, the intrinsic **differential** slope is

    D_TT = (β/2 − a) ∂ ln C / ∂ ln M .

The study used finite secants. Both β = 2a arms must vanish even for the secants.
For the other arm the reference scaling C proportional to M² would give −1 in
the derivative limit. A large cross-prescription spread was therefore expected.
The agreement of the mixed responses with those predictions was open. The two
choices of β at fixed p = 0 isolate the dependence on the auxiliary mass term.
Nothing in this test selects how a material clock scales. Two M values are
insufficient for a continuum extrapolation.

### Checks and resolution

* The real-space matrix and the Bloch implementation were compared on 17 entries.
  Maximum error including the Richardson step check was 3.09 × 10⁻¹¹ (limit 10⁻⁸).
* The r = 5 equilibrium was 1.4742699695 with relaxation rate 0.14775551 in the
  chosen time units. The largest relative source error was 0.00877 (limit 0.03).
  The largest null projection was 1.45 × 10⁻¹⁹ or less (limit 10⁻¹¹).
* The worst background metric discrepancy was 0.08558 (limit 0.15). The largest
  refinement range was 0.00511 (limit 0.05). The largest absolute homogeneous
  null error was 4.31 × 10⁻⁶ or less (limit 0.05). These are convergence checks,
  not bounds on all systematic errors. No statistical significance is implied.
* The midpoint half-scaling identity and the equality of the endpoint shifts across
  prescriptions held to 2.48 × 10⁻⁸ and 2.34 × 10⁻⁸ respectively. These checks follow
  from vertex linearity. The arms share numerical inputs and are not replicates.

## Formal results and a new probe

The [first seven Lean proofs](Response.lean) were part of the locked bundle.
Positive extensions through the same background can realize arbitrary slopes
if the coefficient may vary. The same living step can therefore produce opposite
initial readouts. The local first-order linear response has strictly decreasing
gain with increasing nonnegative frequency. A resonance would need dynamics beyond
this isolated channel. The proofs do not choose a coefficient or establish a
coupled trajectory.

**Exploratory derivation outside the registered decision.** The [five additional
Lean proofs](Endpoint.lean) identify an observable that the uniform measurement
misses. Take the common-inertia endpoint prescription on a symmetric finite graph,
with u the log-coupling disturbance and t its amplitude at one instant. Let b be
the unperturbed normalization, w the bond weights and L their graph Laplacian.
Kinetic normalization cancels the change of every off-diagonal matrix element,
at any amplitude. The remaining diagonal change is bᵢ² times

    Vᵢ(t) = Σⱼ wᵢⱼ [exp(t (uⱼ − uᵢ)/2) − 1].
    Vᵢ′(0) = −(L u)ᵢ / 2.

With uniform effective weight, the linear term sums to zero. At finite amplitude
twice the sum of V equals a sum over ordered bonds of wᵢⱼ times
[exp(t (uⱼ−uᵢ)/4) − exp(−t (uⱼ−uᵢ)/4)]². For nonnegative bonds this sum is
nonnegative and even in t. With a spatial weight v the linear signal instead is

    Σᵢ vᵢ Vᵢ′(0) = −¼ Σᵢⱼ wᵢⱼ (vᵢ − vⱼ)(uᵢ − uⱼ).

This predicts a useful contrast. A readout weighted by the driven spatial pattern
can see a linear signal even when its uniform average vanishes. Shifting the weight
by half a period flips the sign for a single harmonic. A constant offset in u
drops out, so this test respects the alignment bound at full lock. The effective
weight must include b² and whatever probe actually samples the diagonal operator.
The identity concerns a normalized spatial operator. It does not establish the
response of a determinant, a physical detector, or a force. It need not hold for
midpoint weights or time-dependent kinetic terms.

## Next decision

For CB-002, fix the clock by deriving an independent material excitation and its
response to the same living K. Carry the cutoff, measure and matter terms through
the local change of units together. Compare a matched spatial probe to uniform,
half-period and quadrature controls. Require the regulator dependence to disappear
or be absorbed into parameters fixed by independent observables. If a free local
curvature coupling remains, classify the sign as undetermined and prioritize the
collective-mode calculation instead of extrapolating a cavity force.

## Reproduction record

The study lock is `c7d015f0b11bcbd6baafb2171e8b54e335f8e609`. The two runs used
a clean sparse checkout, macOS 15.6.1 arm64 and the versions in the [lock file](receipts/cb-001/lock.json).
The [raw data](receipts/cb-001/raw.json) contain 144 spectral rows plus calibration
and source samples. The [summary](receipts/cb-001/summary.json) contains 48 matched
comparisons. Recomputing from raw data and replaying the entire study yielded
identical bytes for all four files, recorded in the [replay log](receipts/replay.log).
The summary is locked. [Descriptive diagnostics](diagnostics.py) read that summary
separately and reproduce the mass breakdown in [diagnostics.json](receipts/diagnostics.json).

The [locked](receipts/lean.log) and [exploratory](receipts/endpoint.log) Lean
checks report only propext, Classical.choice and Quot.sound. See the [program](README.md)
for reproduction commands and the [internal review](review-001.md) for scope.
