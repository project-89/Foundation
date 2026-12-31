---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003d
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
  - doc_id: coherence-bridge-result-003c
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [CliffordCLR, temporal response, energy balance, stiffness margin]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Report locked runs and separate the post-run reciprocal stability theorem.
---

# CB-003D · What can store energy in the living slab?

## Story Emerging from the Data

**The slab remembers a disturbance. Its existing living couplings return
a small, delayed signal that decays.** We also found a way to account for
energy carried by pairs of gauge waves in a simplified control. The derivation
chain gives these mechanisms different clocks. It does not tell us how many
gauge time steps pass during one relaxation time.

The most useful discovery came from trying to put them together. A wall
coupling responds to a mixture of two loop measurements. The original gauge
weight pays back only one of them through that coupling. With the proposed
energy interpretation, going around a small closed path exposes this
mismatch. We constructed actual SU(5) link configurations for the path.
Its direction changes the sign of the work at slow drive.

We derived a specific alternative that balances the work by changing the gauge
weights while retaining the living update. For this **modified, reciprocal**
model, a follow-up theorem gives a test that needs no clock conversion.
A coupled oscillatory pole within one tenth of the first bath frequency
requires feedback to cancel at least **99% of the restoring stiffness**
along its mode. This is a necessary condition. We have yet to measure that
margin in the modified model.

These results supply no independent ultralight scalar, universal metric
response or gravitational effect. No autonomous SU(5) real-time equation was
inferred. All work values are in model units on prescribed histories.

## Where the derivation stops

The [source audit and locked equations](cb-003d.md) trace the Clifford
mother primitive, alignment drift, Coherence Capital and inertial branches
in the pinned Foundation revision. The alignment law gives a first-order
response. The wave and dynamical gauge theorems inspected take inertial
coefficients and derivative laws as hypotheses.

Three related engines in Foundation's `experiments/lattice_physics` help
explain why the energy question matters. These are analytical comparisons
of their equations, separate from the locked run.

* `inertial_clr_engine.py` lines 89–127 uses −K cos Δ and the same cosine
  in the living update. Adding a cost with slope d=2K/(rR) gives coupling
  power −(dK/dt)²/(ηR) for positive η and R. The code supplies I₀.
* `su2_gauge_engine.py` lines 7–23 and 150–184 uses −4K g with g the scalar
  quaternion component, but drives K by 2g²−1. For 0<d<1 set
  a=√((1+d)/2). A cost slope 4a gives power −8ηR(g−a)²(g+a), which changes
  sign for g<−a. Testing both sides of both roots would demand incompatible
  slopes 4a and −4a. The fixed-K balance omits this living term.
* The adjoint option of `su2_adjoint_skyrme_engine.py` lines 8–10 instead
  uses −2K g²=−K[(2g²−1)+1]. For the same alignment law a slope d+1
  restores the reciprocal square. The additional constant shifts the cost.

The repeated question is whether the same quantity drives adaptation and
appears in the work law. This is independent of which time unit is chosen.

## 1. Memory carried by the living interior

We used the three archived CB-003C derivative matrices, with all 23 coupling
perturbations evolving. The gauge distribution is still assumed to adjust
instantaneously in this arm. The returning contribution is computed exactly
by solving the interior equations and feeding their solution back to the
two wall coordinates. No fitted delay or extra state appears.

| L | T | Wall channel | Peak return time | Peak change time | Integrated change | Largest rate |
|---:|---:|:---|---:|---:|---:|---:|
| 2 | 8 | Sum | 7.0 | 14.0 | 1.729% | −0.12308 |
| 2 | 8 | Difference | 6.5 | 13.5 | 0.728% | −0.13469 |
| 2 | 16 | Sum | 7.0 | 14.5 | 2.894% | −0.11478 |
| 2 | 16 | Difference | 6.5 | 13.5 | 0.698% | −0.13429 |
| 4 | 8 | Sum | 7.0 | 14.0 | 2.346% | −0.11966 |
| 4 | 8 | Difference | 6.5 | 13.0 | 0.699% | −0.13590 |

Times are sampled in dimensionless CLR units. The kernel itself peaks at
zero. The **driven return** is the resulting contribution to the wall rate
after the interior responds to an impulse. The change in the wall trajectory
relative to clamping the interior peaks later. The integrated change is the
norm of the signed integral difference on [0,60] divided by the norm of
the clamped integral. Opposite signs can cancel.

The previous roughly 20% amplification involved a source applied to the
Wilson weights and a different baseline. Here a unit impulse enters the
coupling rates and we isolate the additional contribution from the interior.
These percentages answer different questions.

All 69 generator eigenvalues were real and negative within tolerance. There
can be fewer observable poles. Eliminating the interior cannot add one.
The maximum entrywise difference between the full evolution and the exact
sampled memory calculation was 9.77×10⁻¹⁵. Instantaneous elimination of
the interior gave 0.19–0.87% relative trajectory error. Adding the first
memory moment gave 0.31–1.54% error and changed the impulse jump. A better
small-frequency expansion can be worse at early times.

The pilot matrices are estimates at a drifting background. The largest
absolute drift components in the [prior pilot](receipts/cb-003c/summary.json) were about 0.00113, 0.00109
and 0.00307. These trajectories extrapolate local tangents. The new
calculation adds no independent samples or statistical significance.

## 2. What the closed cycles measure

At each point of a two-coupling rectangle we can choose link angles to
produce the required loop means while holding the other rates at zero.
The computed lower bound on the vertical target slope was 0.2921, and
the narrowest cosine inversion margin exceeded 0.0149. These checks use
floating-point bounds on the continuous spline and include independent
small variations in the two prescribed rates. Direct products over the
torus at 128 phases on each of 16 histories recovered all 23 rates to
within 4.45×10⁻¹⁶.

Under the assumed per-cell Wilson potential, any differentiable cost of K
alone passing the two-sided instantaneous power test would have to have
a gradient with nonzero circulation. [Storage.lean](Storage.lean) proves
the conditional contradiction. The rectangle argument does not need
equality of mixed second derivatives. The numerical construction tests
the reachability premise on this lattice.

[Explore the four rates and both directions](work-003d.html).
Positive work enters the controlled sector. Values below are in millionths
of one model energy unit per A cell.

| Angular rate | Counterclockwise | Clockwise | Matched weights, either way |
|---:|---:|---:|---:|
| 0.01 | 71.290 | 66.688 | 68.622 |
| 0.001 | 9.200 | 4.598 | 6.862 |
| 0.0001 | 2.991 | −1.611 | 0.686 |
| 0.00001 | 2.370 | −2.232 | 0.069 |

For this prescribed ellipse W=σ C+ω D. The direction-dependent term is
C=2.3010513×10⁻⁶ and D=0.0068988941. The formula gives clockwise reversal
at C/D≈0.00033354. The independent integral and loop sums agreed within
2.71×10⁻¹⁶. The reciprocal control without mixing gave C=0.

**The reversed paths require different imposed link histories.** Negative
work in this accounting shows an unbalanced term if the living subsystem
is assumed passive. It provides no autonomous cycle or source of free
energy. External control, other reservoirs and a different microscopic work
law remain possible.

### The specific reciprocal alternative

Let B contain the loop counts and vertical scale, A the existing alignment
mixing, and P the loop means. Keep the active graph, positive loop branch,
diagonal mobility R/B and living update. For an energy affine in P with
bilinear interaction, matching coefficients fixes

    E = Φ(K) − Kᵀ B A P,     ∇Φ = B d,
    link weights = Aᵀ B K,   coupling power = −Σᵢ Bᵢ (Kᵢ′)² / Rᵢ.

The coefficient is fixed within this class up to K-independent energy
terms. This changes the original gauge action. Evaluated on exactly the
same histories the matched cycle work was positive in both directions
and agreed with the integrated loss within 2.71×10⁻¹⁶. The trajectories
were imposed. We have not sampled the modified equilibrium distribution.

## 3. Inertia in a separate gauge control

We reconstructed both spatial wall observables for the fixed Gaussian
control, including the longitudinal contact and both signs of the one-plane
transfer. We chose a symmetric insertion at every plane and a logarithmic
generator over two planes. The resulting response can be realized by a
finite set of ordinary energy-storing oscillators. Each line is a pair
of existing gauge waves.

| L | Wall channel | First pair energy per plane | Moment times in planes | Gap × longest time |
|---:|:---|---:|:---|---:|
| 2 | Sum | 2.6339 | 0.1458, 0.2718 | 0.716 |
| 2 | Difference | 3.2133 | 0.1458, 0.2542 | 0.817 |
| 4 | Sum | 1.8316 | 0.1457, 0.2833 | 0.519 |
| 4 | Difference | 2.6328 | 0.1457, 0.2574 | 0.678 |

Moment times are root-mean-square inverse frequencies. They give no direct
measurement of flight times.
The inverse susceptibility has a positive quadratic term in all four
channels. Positivity also bounds the longest moment time by the inverse
gap. A low-frequency truncation supplies no softer mode in this control.

The negative **transfer ratios** carry positive weight. They supply
45.6–46.9% of the horizontal and about 49.5% of the vertical diagonal
static response under the chosen source. Squaring the transfer before
specifying the source loses that distinction. In the L=4 difference
channel the horizontal static response is 0.01169. Directly coupling
the bare observable in the continuum generator would give 0.00584.
The signed reconstruction agreed with the independent Euclidean inversion
to less than 10⁻¹⁴ scaled error. The generator finite differences agreed
within 2.04×10⁻¹¹ relative error.

[TransferClock.lean](TransferClock.lean) checks the conditional insertion
algebra, mode energy balance, gap inequality and the remaining time-scale
freedom. A realization of the input-output response does not identify the
microscopic quantum energy. The readout is the original observable while
the source couples through the generator derivative. Neither this choice
nor the restriction to spatial wall loops establishes the interacting
all-orientation gauge response required by the living law.

## 4. An analytical follow-up that avoids fitting the clock

This result follows the locked run. It is a separate conditional derivation
with an independent mathematical review. No target data were fitted to it.

Suppose the modified reciprocal system is at equilibrium on one smooth
branch. Write k for a nonzero coupling perturbation, M=diag(R*/B)>0
and H=diag(B d′*). Assume the **full** conjugate gauge response to its
link source is a finite positive oscillator spectrum with weights
Lᵢ Lᵢᵀ and frequencies ωᵢ≥g>0. Split higher-rank weights into columns.
Write ℓᵢ=B A Lᵢ. The source perturbation is Aᵀ B k. Eliminating the
oscillators gives the following regular mode equation.

    [s M⁻¹ + H − Σᵢ ℓᵢ ℓᵢᵀ ωᵢ²/(s²+ωᵢ²)] k = 0.

Project onto k using the Hermitian inner product. Put μ=k†M⁻¹k,
κ=k†Hk, wᵢ=|ℓᵢᵀk|² and W=Σwᵢ. Take κ>W, a positive static margin in
this direction. A nonnegative real s is excluded since the response is
bounded above by W on that axis. For s=x+iy with y≠0, let q=|s|²,
aᵢ=ωᵢ² and Dᵢ=(aᵢ−q)²+4aᵢx². The two projected equations imply

    μ + 2x Σᵢ wᵢ aᵢ/Dᵢ = 0,
    κ − W = q Σᵢ wᵢ (aᵢ−q)/Dᵢ.

Thus x<0. For q<g² subtract the second expression times g² from qκ.

    qκ − g²(κ−W) = q Σᵢ wᵢ [(aᵢ−g²)(aᵢ−q)+4aᵢx²]/Dᵢ ≥ 0.

For q≥g² the bound is immediate. [ReciprocalGap.lean](ReciprocalGap.lean)
checks the real exclusion, elimination and inequality from the projected
equations, including the numerical implication

    |s|² ≥ g²(1−W/κ),       |s| ≤ g/10  ⇒  W/κ ≥ 0.99.

This result holds for every positive μ. An independent reviewer obtained
the same identity and noted that the bound can be approached with one
oscillator as μ tends to zero. The bound uses the distance to the origin,
combining damping and frequency. A rapidly dying oscillation may have
arbitrarily small imaginary part. Pure bath modes with k=0 and singular
denominators are outside the Lean theorem. A finite-volume gap may close
as the volume grows.

### The next discriminating calculation

For the **matched** equilibrium and the complete loop basis, compute
the static source derivative χ(0). Form S=B A χ(0) Aᵀ B. If H is positive,
the largest generalized eigenvalue of (S,H) bounds W/κ for every direction.
A reliable upper bound below 0.99 would exclude a regular coupled
oscillatory pole within one tenth of the assumed bath gap in this class.
Reaching 0.99 would warrant a dynamical study. A value above one would
instead indicate a negative static stiffness direction. Neither the old
Wilson-weight pilot nor the spatial Gaussian control supplies this matrix.

## Evidence and reproducibility

The [protocol](cb-003d.md) and [pre-run reviews](review-003d.md) preceded
the clean lock `07e91eea27b5b44ca23a628ee67e3e6e6520a2f5`. The
[lock record](receipts/cb-003d/lock.json) pins Foundation, package versions
and the pre-run bundle digest. The [summary](receipts/cb-003d/summary.json)
was recomputed exactly from [memory](receipts/cb-003d/memory.json),
[cycles](receipts/cb-003d/work.json) and [gauge lines](receipts/cb-003d/gauge.json).
All three numerical checks passed. The [replay](receipts/replay-003d.log)
matched all six files byte for byte. The [locked Lean log](receipts/lean-003d.log)
and [follow-up log](receipts/gap-003d.log) cover 17 and five theorems respectively,
with only standard axioms. [Reproduction instructions](README.md#reproduce-cb-003d)
distinguish the original lock from the analytical follow-up.
