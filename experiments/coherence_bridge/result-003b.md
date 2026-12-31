---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003b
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
  - doc_id: coherence-bridge-result-003
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [living lattice, collective modes, wall response, gauge theory]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Record the locked slab run, replay and separate analytical follow-up.
---

# CB-003B · What reaches the wall of a living slab?

## Story Emerging from the Data

The extra dimension supplies standing waves. Every one of the 148 layer profiles
in the connected cases reaches the wall. The gauge-invariant loop that helps
set the living coupling first sees these waves in pairs. At this order we can
explain the entire calculated scalar spectrum that way.

**The most useful new measurement is the difference between the two walls.**
Averaging retains two waves of the same reflection parity. Subtracting retains
one even and one odd wave. That removes the ordinary pair of uniform modes
and exposes the first excitation across the slab. The existing algorithm
explicitly averages the walls, so it discards this channel before updating K.

The lowest line grew much weaker on larger transverse grids while the total
signal stayed almost unchanged. That distinction matters. A visible threshold
can move with momentum even when there is no independent particle at that
energy. The calculation gives a background prediction for an interacting test.
It establishes neither an ultralight scalar nor a gravitational effect.

## What was calculated

The [locked protocol and derivation](cb-003b.md) use the LP090 quadratic gauge
matrix, the LP042 reflection direction and 16 actual LP073b two-channel living
SU(5) profiles. The hot eight-layer ξ=15 run had six live layers and zero
outer couplings. We kept its [input and history](inputs/slab-003b.json) and
excluded its singular path. The 15 connected snapshots have 8–12 layers.

The original profiles come from L=2. We reconstructed the spectrum on four
transverse grids for each same profile, with infinite Euclidean time. These
are 120 combinations of profile, grid and total momentum, each measured in
two reflection channels. We did not generate larger interacting ensembles.
The Gaussian expansion about flat links may be inaccurate for the actual
fluctuating gauge fields. A single spatial hexagon orientation contributes
one term of the full alignment. It does not resolve every scalar operator.

### What the two walls see

[Explore the spectra](spectra-003b.html) for both momenta and all 15 profiles.
The default example uses nine layers, ξ=10 and a cold start. E is a decay
energy in inverse time planes. Weights are the connected loop weights with
the common SU(5) factor 12 divided out. All entries below use zero total
transverse momentum.

| Grid L | Mean E | Difference E | Mean lowest weight | Difference lowest weight |
|---:|---:|---:|---:|---:|
| 4 | 1.83161 | 2.99401 | 3.1653 × 10⁻⁵ | 1.6849 × 10⁻⁵ |
| 8 | 0.97547 | 2.47503 | 1.4225 × 10⁻⁶ | 4.0537 × 10⁻⁷ |
| 16 | 0.49454 | 2.20631 | 4.8829 × 10⁻⁸ | 7.0947 × 10⁻⁹ |
| 32 | 0.24809 | 2.07564 | 1.5622 × 10⁻⁹ | 1.1408 × 10⁻¹⁰ |

In this example the lowest odd one-field energy at rest is 1.94907. In
the difference channel the two-wave threshold approaches that value from
above. The uniform partner costs less energy as its allowed momentum falls.
At exactly zero constituent momentum the spatial curl vanishes. The threshold
therefore carries no isolated zero-momentum line at its limiting energy.
At p=(π/2,−π/2,0) the L=32 edges move to 1.38275 and 2.30521.

Across all 15 profiles the mean retained 3.199% of its lowest weight when L
doubled from 16 to 32. The difference retained 1.602–1.615%. These agree
with the strong suppression expected from the volume and spatial derivatives.
The [post-run readout](receipts/readout-003b.json) also compares the total
equal-time spectral weight of each channel on those two grids. Its largest
relative change was 8.05 × 10⁻⁷ for the mean and 1.36 × 10⁻⁹ for the difference,
rounded up. The lowest level accounts for a decreasing share of the signal.
The pair interpretation follows directly from the free contraction. A volume
comparison alone would be insufficient to rule out an interacting pole.

### A limit on the thickness route

[Slab.lean](Slab.lean) proves conditional results for the open weighted path,
including a unique uniform zero profile up to scale, positivity of all
nonuniform eigenvalues and strictly positive wall residue for each nonzero
mode profile. [WallBound.lean](WallBound.lean) sharpens the last statement.
For N layers with inertia at least b, stiffness at least d, and a mode of
generalized eigenvalue λ, its squared wall amplitude per unit weighted norm
satisfies, for every a>0,

    residue ≤ 1/(Nb) + a/b + λ/(ad).

Optimizing by hand gives 1/(Nb) + 2√(λ/(bd)) for λ>0. For λ=0 the exact
residue is 1/Σh. Thickening a uniformly connected slab to make a mode
arbitrarily light thus weakens its coupling to a fixed local layer source.
The statement concerns a normalized layer profile. Time and curl factors
enter the measured weight separately.

The [prefix argument](cb-003b.md) gives a stronger diagnostic. Even if the
links become arbitrarily weak deep in a warped slab, the near wall still loses
the light mode when each fixed stretch out from that wall retains bounded
total inverse stiffness and its accumulated inertia grows without bound as
the stretch is extended. A weak junction a fixed distance from the wall
would change this test. The unwarped living algorithm drops subthreshold
links. Changing that rule or adding an endpoint field would require a
separate physical derivation.

### Where the coupling actually moves

We used the two-plane transfer spectrum to drive a time-resolved version
of the 234 loop term in the wall law. We matched the alignment c* so the
archived wall K had zero drift before the impulse. Other loop terms and
feedback of δK on the gauge ensemble were held independent in this derivative.
The rate η is chosen in time-plane units. The Monte Carlo sweeps supply no
physical time conversion. Each response is a derivative per normalized source.

At nine layers, ξ=10 cold, the matched restoring coefficient g was 0.08523.
With η=1 the peak |δK| was 0.02733 for the mean and 0.01897 for the difference
prior to mirror averaging. The difference vanishes under the archived
projection. Changing η from 0.5 to 2 moved the peak mean response from
0.01394 to 0.05257. Absolute forces or SI frequencies cannot be inferred.

**Ten matched tangents relax and five grow.** The growing cases are both
eight-layer starts at ξ=10, both nine-layer hot starts and ten-layer hot
at ξ=15. The matched alignment shifted by as much as 0.40774. The final
recorded maximum K step ranges from 0.00268 to 0.08255. Treating all
surviving profiles as equilibria would give a misleading stability claim.

As a separate descriptive check, [slab_readout.py](slab_readout.py) replaces
c* with recorded c in g=1/3−cR′ while retaining the drift cR−K/3. Only the
ten-layer ξ=15 hot case has negative g at that instant (−0.00188), and its
drift is −0.00419 before multiplying by η. An instantaneous derivative at
a drifting state cannot establish instability of the archived trajectory.
Neither calculation gives the eigenvalues of the full feedback system.

## Follow-up · Can feeding the signal back generate a new frequency?

This analytical check followed the locked run. Suppose a single relaxing
variable couples to its own finite positive spectral measure with

    χ(s) = Σ_i c_i/(s²+Ω_i²),     D(s) = s+d−aχ(s),
    Ω_i>0, c_i≥0, a≥0.

Take a regular zero s=x+iy of D. For x≥0 the imaginary part of D is y times
a strictly positive factor, so y=0. Then χ(x)≤χ(0). The strict static
margin d>aχ(0) excludes that last possibility. [Feedback.lean](Feedback.lean)
proves these sign and exclusion statements from the component equations.

By hand, at d=aχ(0) the origin is a root. For d<aχ(0), D(x) starts
negative and increases strictly to infinity on x≥0, yielding a positive
real root. Within this model the crossing is a static instability. Damped
oscillations are allowed. Singular denominators and uncoupled modes are
outside the argument. The theorem does not bound how small a damping
rate might become or prove a particular value of the margin in Foundation.

The real living slab has horizontal and vertical couplings. Its horizontal
update reads both kinds of loops and the vertical update directly reads
only the vertical one. A positive scalar autocorrelation cannot replace the
full response matrix without a derivation.

## Research decision

Keep CB-004 conditional. The next discriminating calculation is a measurement of
the interacting loop correlations on both walls **before** mirror or spacetime
averaging. A useful first target is the reflection-odd channel because the
ordinary two-uniform-mode contribution cancels there. Retain the mean as a
control. The odd observable alone cannot test a reflection-even candidate.

1. Record spatial and mixed loop operators by time plane, layer, and momentum
   while tracking both living couplings. Require a stationary background or
   model the drift explicitly. Establish time reflection and covariance
   properties for the chosen operators. Use a frozen K ensemble only as a control.
2. Estimate the connected matrix with errors on independent runs. Separate
   the effects of finite time, volume, interaction shifts of the two-mode
   thresholds and overlap with a basis of two-mode operators. A candidate
   needs a reproducible isolated line with finite normalized weight and dispersion.
3. Couple that matrix back to the actual two-channel CLR response with a
   justified time scale and test stability. The odd signal can influence the
   archived wall update only if the mirror projection is changed or broken.
   An extra spectral line would still require independent probe and energy
   tests before it could enter a metric interpretation.

## Verification and record

All six numerical checks and the coverage check passed. The verdict
`GAUSSIAN_PAIR_THRESHOLDS` applies to the specified Gaussian sector.

| Independent calculation or residual | Largest absolute error |
|---|---:|
| Weighted path identities | 1.82 × 10⁻¹² |
| Dense gauge projection | 1.29 × 10⁻¹⁴ |
| Temporal quadrature | 2.33 × 10⁻¹⁶ |
| Wall-basis pair contraction | 1.39 × 10⁻¹⁷ |
| Compressed equal-time spectrum | 4.34 × 10⁻¹⁹ |
| Direct living convolution at time 4 | 1.07 × 10⁻¹⁰ |
| Mirror and frozen controls | 0 |

The [three internal reviews](review-003b.md) preceded local lock
`60f2035400970e6c12f012b7af30452be56846d2`. The [lock](receipts/cb-003b/lock.json)
records runtime versions and the input bundle digest. The [first run](receipts/run-003b.log)
and [replay](receipts/replay-003b.log) produced byte-identical receipts.
The [summary](receipts/cb-003b/summary.json) is recomputed from the
[raw spectra and traces](receipts/cb-003b/raw.json). The
[main Lean log](receipts/lean-003b.log) covers 16 theorems and the
[follow-up log](receipts/feedback-003b.log) covers three more. They report
only propext, Classical.choice and Quot.sound. The transfer derivation,
optimized bound and interacting interpretation are outside Lean.
[Reproduction commands](README.md) include the descriptive checks.
