---
doc_id: foundation-collective-clock-protocol-001
version: 1.0.0
last_updated: 2026-12-15
status: locked
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-phase-clock-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, collective-motion, relaxation, observability]
last_sync: 2026-12-15
sync_notes: Standalone local mathematical audit. No registry or folding changes.
---

# Can the surrounding motion tell us the center's speed?

We will hide the center of a small wheel and watch the rim. At the beginning
the neighbors pull equally in opposite directions. The center can still spread
out thermally. If the rim feels that change, its motion may reveal how fast
the center responds. We will then predict what happens when the same wheel
starts in different arrangements.

## Technical Details & Receipts

### Scope

Lock the sources and this protocol before evaluating complete histories.
This is a constructed, dimensionless calculation with deterministic ensemble
masses, unwrapped exterior phases and zero intrinsic frequency. There are no
sampled single-particle paths. No molecular system or physical clock is inferred.

[The preceding study](../phase-clock/README.md) supplied a pair of internal
transition rates to set the speed. Here even those are withheld.
[WeightedDirectedQuotient](../../../Foundation/Rung0_Substrate/WeightedDirectedQuotient.lean#L1)
distinguishes a weighted phase field from a bare energy.
[NonreciprocalFlow](../../../Foundation/Rung0_Substrate/NonreciprocalFlow.lean#L33)
provides the directed sine law. We use symmetric physical link strengths
and the [diffusive jump rule](../../../Foundation/Rung0_Substrate/FinitePhaseGridGeneratorConsistency.lean#L38).
The [earlier rate-product inversion](../../../Tools/PhaseClock.lean#L67)
does not enter the new estimator.

### Living wheel

Index four exterior phases $u_j$ cyclically. Rim link $L_j$ runs from $j$ to
$j+1$. Spoke $K_j$ runs between $j$ and a hidden population with probabilities
$p_i$ at $\theta_i=2\pi i/64$. Both types of links are reciprocal and evolve.
Let $d=2\pi/64$, $e(u)=(\cos u,\sin u)$, $m=\sum_i p_i e(\theta_i)$ and
$t(u)=(-\sin u,\cos u)$. Use the same sampling interval $h$ throughout.
The products $b=h\nu=1/8$ and $a=h\eta=1/16$ describe exterior phase
mobility and coupling motion. Use hidden $c=h\mu$ at each $\mu/\nu\in\{1/4,1,4\}$.

In each of 32 synchronous updates, evaluate every right side at the old state.

1. Let $F_j=L_j\sin(u_{j+1}-u_j)-L_{j-1}\sin(u_j-u_{j-1})$. Set
   $u'_j=u_j+b[F_j+K_j\,t(u_j)\cdot m]$.
2. Each link $w$ advances by $a[\text{alignment}\ I_1(w)/I_0(w)-w/4]$.
   Use $\cos(u_{j+1}-u_j)$ for a rim and $e(u_j)\cdot m$ for a spoke.
3. Form $A_i=e(\theta_i)\cdot\sum_j K_j e(u_j)$. Apply the matrix exponential
   of a nearest-neighbor forward generator for one observation interval.
   Its off-diagonal entry for $i\to k$ is $c\exp[(A_k-A_i)/2]/d^2$.
   Diagonals conserve mass. Temperature and local attempt factors are one.

The exterior is a deterministic response to the center's population mean.
The hidden phase is the only diffusing part. The synchronous order is an
explicit change from the previous phase-clock example. For the order control,
recompute the first two transitions using the updated exterior phases and
spokes in the angular generator. Apply the same observer and preserve the bias.

### Calibration inputs and information boundary

Initialize $u=(0,\pi/2,\pi,3\pi/2)$, $L=(1.4,0.5,1.2,0.6)$, and every
$K_j=1.2$. Use both preparations

$$
64p_i=1+0.6\cos(\theta_i-0.45)
 \ \pm [0.25\cos(2\theta_i+0.3)+0.1\sin(3\theta_i)].
$$

The observer receives only the exact initial geometry and link strengths,
the next two exterior phase vectors and the next value of the first rim
strength. It receives no population, future spoke, preparation label, hidden
speed, sampling duration or internal transition rate. It knows the graph,
thermal rule, grid and update order. Use the alternating contrast of the first
motion to identify $b$, and the first rim change for $a$. Subtract the rim
torques. Use all four tangents in a least-squares inversion of the hidden
mean at frames 0 and 1, advancing all weights from the recovered first mean.
The timing formula uses only the ratio of these two mean lengths.

Repeat after rounding only the new observable values to multiples of
$10^{-6},10^{-4},10^{-3}$ in their respective units, nearest with ties to even.
Never round the known design. Report invalid nonpositive estimated rates as
failures without clipping. This is a fixed sensitivity check, with no probabilistic
noise model. Use no order change for the rounding series.

### Transfer and controls

All forecasts restart from a new, known uniform population. They receive no
future samples or corrections. Each uses the same estimated exterior and
coupling products. Compare the inferred central product to the homogeneous
assumption $c=b$. Use the following distinct, unbalanced preparations.

| Start | Initial phases | Rim | Spokes |
|---|---|---|---|
| arc | −0.8, −0.15, 0.45, 1.2 | 0.65, 0.95, 0.7, 0.55 | 0.9, 1.3, 0.8, 1.1 |
| split | 0.1, 1.2, 2.8, 4.6 | 0.9, 0.5, 1.05, 0.75 | 1.4, 0.45, 0.7, 1.2 |

All arms have zero selection budget. The timing estimate is algebraic.
The geometry-only bound even allows an oracle to choose any common trajectory
with access to all outcomes. At each coordinate and frame the midrange gives
the optimal common prediction for maximum absolute error. Half the largest
range over the three hidden speeds is the sharp error floor.

### Expected checks

- With exact observations, require errors below $10^{-8}$ for the two exterior
  products, mobility ratio and transferred phase, rim and spoke trajectories.
  Take maximum absolute error over all times and components.
- Expect the equal-speed comparator to agree within $10^{-8}$ for the matched
  case and miss exterior phases by more than $10^{-4}$ at each other speed.
  Expect a geometry-only floor above $10^{-4}$ for each target.
- Expect the two calibration shapes at equal speed to agree within $10^{-11}$
  on phase frames 0 through 2 and differ by over $10^{-7}$ on frame 3.
  This separates identification of a rate from identification of the shape.
- Report rounding and order sensitivity regardless of outcome. No thresholds
  are selected on these diagnostics. Retain nulls and failed runs.
- Recompute summaries from the raw paths. Independently reconstruct all 12
  primary histories with a nonsymmetric forward exponential and recover the
  six calibrations using two probes with tolerance $10^{-8}$. Check strict
  Lean compilation and axiom lists. Run twice at the clean lock, compare
  JSON and SHA-256 sidecars byte for byte and preserve them locally.
