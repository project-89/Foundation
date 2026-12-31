---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-002
version: 1.0.0
last_updated: 2026-12-15
status: completed
author: Codex
contributors: []

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-program-001
    relationship: extends
child_docs: []
related_docs:
  - doc_id: coherence-bridge-result-001
    relationship: follows
  - doc_id: coherence-bridge-study-002
    relationship: reports
  - doc_id: coherence-bridge-review-002
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [proper time, regulator, CliffordCLR, clocks, phase bias]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Report the locked experiment and distinguish the subsequent stability proof.
---

# CB-002 · Which clock sets the response?

## Story Emerging from the Data

Two ways of calculating the response agree at the smaller matched scale. Both
give a slope close to zero if the clock is made from the driven diamond springs.
Both give a slope close to −1 if a separate spring holds the clock fixed. We can
explain that difference from the clock choices alone. Agreement between the two
calculations cannot tell us which clock belongs in the physical theory.

There is a useful constraint on the timescale. Setting the proper-time cutoff
from one full oscillation passed our static geometry checks. Setting it from
one inverse angular frequency failed three of them. The extra factor of 2π in
time matters because the lattice has a fixed microscopic scale. No principle
in the audited equations singled out the successful convention.

**Decision.** The comparison does not identify a universal scalar response.
The large negative slope supplies no independent evidence for gravity control.
Move next to the question of how a disturbance couples into the evolving lattice.
The last section gives a new exact stability test for one simplified system.

## What the two clocks measure

The [ten clock theorems](Clock.lean) include an exact expression for the
frequency ratio. Write u = log(K/K₅) and let a be the log slope of the wave
speed and w that of the clock rate. The observed log ratio has slope w−a.
Its entire ambiguity within these exponential laws is a common shift of the
two exponents. The diamond optical eigenmode gives w=a=1/2 at fixed inertia.

We tracked seven complete oscillations during a living CLR step. Two probe
amplitudes and two drive strengths gave optical exponents from 0.500318 to
0.500346. The reference exponent stayed within 5.3 × 10⁻¹⁴ of zero. We supplied
that reference by assuming a fixed spring between corresponding sites in two
copies. The largest relative change of the final coupling due to probing was
3.27 × 10⁻⁹. This is a finite-window tracking check. No experiment here
establishes that an actual material clock has the postulated fixed spring.

## What survived the regulator change

The [registered protocol](cb-002.md) specified two direct optical ticks and
four matched clock and scale combinations. The observed ranges pool the six
proper-time slopes across both bond rules and refinements. The agreement test
instead uses the largest spread **within** matched settings. The continuum
prediction is 2(w−a). Residuals subtract that prediction with no fitted factor.

| Clock and scale | Proper-time slopes | Residuals | Worst matched gap | Decision |
|---|---:|---:|---:|---|
| Optical, M=0.08 | −0.00042 to 0.00779 | −0.00042 to 0.00779 | 0.00779 | Both methods compatible |
| Fixed, M=0.08 | −1.00942 to −0.99351 | −0.00942 to 0.00649 | 0.01591 | Both methods compatible |
| Optical, M=0.16 | −0.00491 to 0.02175 | −0.00491 to 0.02175 | 0.02175 | Both methods compatible |
| Fixed, M=0.16 | −1.04029 to −0.97279 | −0.04029 to 0.02721 | 0.06750 | Fails combined rule |
| Full optical period | −0.01353 to 0.04905 | −0.01353 to 0.04905 | 0.04905 | Proper time only, compatible |
| Inverse optical gap | −3.53911 to 3.03821 | −3.53911 to 3.03821 | 4.18962 | Geometry failed, diagnostic only |

At M=0.16 with a fixed clock, the proper-time gaps of 0.06750 and 0.05560 were
both within 0.10. The earlier Pauli–Villars calculation missed the margin at
0.15669 and 0.12789. We knew that exclusion before locking CB-002. The largest
difference between corresponding individual fine-grid estimates was 0.05676.
The failed combined verdict comes from the internal inconsistency on the earlier
side. It is not a newly observed difference above 0.10 between matched entries.

At a direct inverse-gap tick, s₀=0.5, the worst normalized volume identity error
was 0.81040, shear normalization error 0.86850, and static metric error 7.39707.
Refinement passed. At a full period, s₀=2π², those three errors were 0.07165,
0.04508 and 0.08888, each below the 0.15 margin. These checks are limited to
the static components in the study. They cannot establish relativistic dynamics.

The calculations use different regularizations and grids, but share the
diamond stencil, source and extraction conventions. The continuum subtraction
is descriptive. The remaining differences can include finite-spacing, momentum,
regulator and numerical effects. No statistical significance or physical lower
bound on an extra coupling follows. Allowing an independent local term
−κ δ ∫√g uR shifts the normalized first curvature slope by δ while leaving
the metric-only data at u=0 and the oscillator clock comparison unchanged.
Fixing that coefficient needs a microscopic rule or another observable.

## Spatial readout

At ε=0.002 and t=32 the linear endpoint signal projected onto the applied
cosine was +2.60363 × 10⁻⁵. Its uniform average was 2.12 × 10⁻²². The matching
projection for the shuffled control was 4.07 × 10⁻²⁰. This is the graph
Laplacian response predicted by the [earlier identity](Endpoint.lean).

There is an important limitation. The **finite uniform** residual of the
shuffled pattern was 5.17 × 10⁻⁶, larger than the coherent pattern's
3.52 × 10⁻⁸. The shuffle keeps the local alignment multiset but changes the
neighbor differences. A uniform nonlinear readout is sensitive to those differences.
A future coherence comparison should match gradient energy as well as drive
amplitude. Reversing the cosine readout changes its sign by definition.
The projected spatial operator omits the temporal and determinant terms.

## Evidence and scope

All four control groups passed. Thirteen direct finite-matrix calibrations gave
a maximum discrepancy of 7.91 × 10⁻¹¹ or less. We recorded 144 spectral rows
and 48 matched comparisons. No failed setting was discarded. All results are
dimensionless simulations and proof checks. There was no apparatus or force test.

* Lock commit `23cac459ea7e80329c8a79c127d4c39151288c23` and [bundle hash](receipts/cb-002/lock.json).
* [Raw rows](receipts/cb-002/raw.json), [recomputed summary](receipts/cb-002/summary.json)
  and [byte-identical replay](receipts/replay-002.log) on macOS arm64.
* [Pre-run adversarial review](review-002.md), [Lean log](receipts/lean-002.log)
  and [reproduction instructions](README.md). The proof checks use only
  propext, Classical.choice and Quot.sound.

## Exploratory calculation after the run · phase bias

A change in imposed alignment and a change in actual phase are different inputs.
At alignment c=cos x=1, the first phase derivative vanishes. A small oscillation
x=A cos(ωt) enters c at leading order as −A²[1+cos(2ωt)]/4 relative to unity.
In a fully aligned background the scalar alignment response therefore cannot be
used as a first-order phase-to-K transfer function.

For a single relative phase take x''=T−L K sin x with L>0, and the same CLR
drift with c=cos x. A bias x₀ requires a supporting torque T=L K₀ sin x₀
and a compatible positive equilibrium K₀. At that point let g be the positive
CLR decay rate and set

    B = L K₀ cos x₀                 D = L η R₀(K₀) sin² x₀.
    (s²+B) δx + L sin x₀ δK = δT
    (s+g) δK + η R₀(K₀) sin x₀ δx = 0.

Elimination gives a denominator (s+g)(s²+B)−D and torque-to-K numerator
−η R₀(K₀) sin x₀. Bias opens the linear channel, and the product D feeds back
on stability. For g,B>0 and D>0 the exact test is

* D < gB puts every root in the open left half-plane.
* D = gB admits a zero root.
* D > gB admits a growing real root.

The [five follow-up theorems](Bias.lean) verify the cross derivatives, the
aligned selection rule and the polynomial root tests. See the [proof log](receipts/bias.log).
The reduction to this polynomial is the analytic calculation above. It assumes
no additional damping, spatial modes or time-dependent support. D=0 is outside
the strict stability theorem and leaves a decoupled undamped oscillation.

For CB-003, first construct admissible biased equilibria and measure the
torque-to-K transfer against this prediction, including an aligned control
and opposite offsets. Then check volume dependence and spatial propagation.
A soft root near the instability, an ordinary phase resonance, or a vanishing
source overlap would each fail to establish an additional propagating field.
No CB-003 numerical run has been started.
