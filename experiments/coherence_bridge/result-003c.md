---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003c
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
  - doc_id: coherence-bridge-result-003b
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [collective modes, two-channel susceptibility, living wall, gauge theory]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Report the locked interacting pilot and distinguish its analytical follow-ups.
---

# CB-003C · Does living feedback sustain a new oscillation?

## Story Emerging from the Data

**We found amplification in the response calculation. We found no independent
propagating scalar in this pilot.** The two channels can oscillate in principle.
In the simulated regime the horizontal and vertical loops varied together.
The wall mechanism we derived would require a small negative correlation.
Their measured relaxation rates were also too different. Even allowing the
correlation to take any value could not rescue that particular mechanism.

The new simulations kept the two walls separate. The slow-signal test fell
below its threshold in every box, with both living and fixed couplings. A
separate calculation allowed the whole interior to respond. It predicted
about 20% more static response in the wall difference, with purely decaying
rates. A stronger response can therefore arise without a new oscillator.

This is evidence about a specific twelve-layer SU(5) slab, a small operator
basis and a chosen feedback schedule. The calculations do not establish
a physical real-time response, a bound particle, a metric coupling or a force.

## What changed

**Archive correction.** The earlier CB-003B description misread the L2
alignment label as the lattice size. Foundation LP073b used a 4⁴ primitive
grid. We verified the source and re-extracted the arrays byte for byte.
The earlier profile-based computation and numerical results are unchanged.
The archive did not retain the separate plane measurements needed here.

We ran new nonlinear SU(5) simulations with the archived N=12, ξ=10 cold
coupling profile. This was the thickest connected archived slab at the
lower of the two archived anisotropies studied in CB-003B. We chose it
before the interacting runs. Starting link configurations were independently
ordered or disordered. The new boxes have a reflection time direction
and transverse periods specified independently.

* 48 independent chains comprised 24 living runs and 24 fixed-K controls.
  Each performed 256 sweeps. The last 128 supplied 6,144 configurations,
  with serial dependence within each chain. A sweep is a sampling operation.
* The 24 living runs updated all 12 horizontal and 11 vertical couplings
  every eight sweeps after warmup. We removed the mirror projection and
  chose a step of 0.5 in CLR units. These are explicit experimental changes.
  Both sets of couplings changed in every geometry. All paths stayed live.
* The [measurements](receipts/cb-003c/summary.json) include the connected
  four-by-four loop matrices for the two walls at every time separation.
  They also include their Fourier transforms and the full static susceptibility
  of the 23 layer and edge means from the controls. The living Fourier
  matrices measure fluctuations under adaptation. Treating those as
  equilibrium response derivatives would require additional evidence.

## What the wall difference retained

The [protocol](cb-003c.md) asks how strongly a signal remains correlated
two Euclidean planes later. For the spatial wall difference at zero momentum,
we maximize the lag-two covariance divided by the equal-time covariance over
all real linear combinations of the horizontal and vertical loop operators.
The table lists that ratio. The two size parameters are transverse grid L and
period T in time planes.

| L | T | Living | Fixed control | Free Gaussian | Screen threshold |
|---:|---:|---:|---:|---:|---:|
| 2 | 8  | 0.00256 | 0.00256 | 0.00059 | 0.07308 |
| 2 | 16 | 0.01462 | −0.00166 | 0.00059 | 0.06253 |
| 4 | 8  | 0.01380 | 0.01656 | 0.00068 | 0.07308 |

The thresholds ask whether an excitation at energy at most 0.25 per plane
could carry at least 10% of the equal-time weight in some combination of
these two observables. Under a stationary positive periodic spectrum,
that much slow weight would imply at least the stated correlation.
The converse fails. Ordinary faster processes can also exceed the threshold.

The largest ratio in the separate-start and leave-one-chain-out checks was
0.03749 rounded up. The [individual ranges](walls-003c.html) measure
sensitivity to the sample. They have no assigned confidence level. Several
lag estimates were negative, a sign that small correlations are poorly
resolved or the spectral assumptions may fail. This is a screen for a strong
effect. It gives no rigorous exclusion of small or weakly coupled signals.

The measured ratios differ from the free calculation by amounts that vary
with the sample and geometry. The comparison does not isolate a binding energy.
The other momentum and the wall mean are descriptive controls.

## What the feedback calculation adds

### The projected wall

[TwoChannel.lean](TwoChannel.lean) proves that the projected instantaneous
two-channel wall model can have damped complex roots. It supplies an explicit
positive-definite covariance witness. With the interior held fixed, a
necessary condition is −1/12 < z/v < 0, where z is the covariance between
horizontal and vertical loop means and v is the variance of the vertical
mean in the corresponding parity channel.

The observed ratios and the follow-up minima below use the frozen-control
covariances. We condition on the estimated diagonal variances and restoring
rates. A negative discriminant Δ is required for oscillation.

| L | T | z/v mean | z/v difference | Minimum Δ mean | Minimum Δ difference |
|---:|---:|---:|---:|---:|---:|
| 2 | 8  | 3.083 | 3.239 | 0.009395 | 0.009024 |
| 2 | 16 | 6.295 | 4.421 | 0.010056 | 0.009348 |
| 4 | 8  | 4.159 | 3.112 | 0.009657 | 0.008858 |

The [post-lock inequality](CrossMargin.lean) minimizes Δ over every real
z. This is a deliberately generous test, including values incompatible with
the variances. The minimum remained positive for both parities, even in
each leave-one-out calculation. The smallest minimum was 0.00875. This
closes the route of changing only the cross covariance at these coefficients.
Changing the relaxation law, background or dynamic susceptibility could
change the conclusion.

### The responding interior

Restoring all 23 variables removes the clamped-interior assumption. We used
the static control susceptibility in the linearized living law. Under this
adiabatic approximation all 69 eigenvalues across the three matrices are
real and negative to numerical precision. No complex pair with imaginary
part above 10⁻¹⁰ appeared in the leave-one-out matrices either. The weakest
decay rate in the three central estimates is 0.11478 per unit of CLR time.
There is no conversion to physical frequency.

The following [post-lock calculation](analysis-003c.md) applies a horizontal
source in K units and reads the same parity of the horizontal loop mean.
It divides the feedback response by the bare response at zero frequency.

| L | T | Wall mean gain | Wall difference gain |
|---:|---:|---:|---:|
| 2 | 8 | 1.332 | 1.202 |
| 2 | 16 | 1.436 | 1.200 |
| 4 | 8 | 1.396 | 1.199 |

For example, at L=4, T=8 the wall difference responds by 0.022645 per unit
source before feedback and 0.027147 after feedback. The ratio is 1.199.
This is a conditional derivative, distinct from a directly measured gain in
a driven real-time simulation. The [reconstruction](receipts/feedback-003c.json)
retains the full two-by-two source and readout matrices including cross terms.

### Why we are stopping short of a particle claim

The ordered and disordered groups passed the preregistered wall drift checks.
They did not land at an exact fixed point. The largest first-half to second-half
wall K shift was 0.00594. At L=4, T=8 the living horizontal wall average moved
from 1.32265 to 1.30137 over the 24 updates. The maximum residual drift at
the archived K across the three fixed controls was 0.00307 per CLR time unit.
The inferred modes describe local relaxation coefficients at that background.

The calculation assumes the gauge field follows the changing couplings
instantaneously. The actual retarded kernel is unidentified. The
[exact ambiguity examples](analysis-003c.md) construct distinct positive
spectra giving identical even-plane data at a given period. One spectrum
has a slow line and the other lacks it. Even perfect data of this finite
form would therefore leave multiple possible continuations.

## Research decision

Deprioritize tuning the cross covariance of these two wall observables.
Keep the metric probe program conditional. A stronger test would first
derive a time-dependent gauge and CLR law with an independent clock and
a consistent energy budget. Measure the response to separate horizontal
and vertical source pulses with that law. Compare the measured impulse
response with the instantaneous prediction here. Preserve the unsymmetrized
wall difference and retain the mean as a control.

A separate route to testing a bound state requires longer time periods,
more transverse volumes and a basis including explicit two-wave operators.
The physics question is whether an isolated state survives the interacting
scattering analysis. See the [review of finite-volume scattering methods](https://arxiv.org/abs/1706.06223)
for the distinction between a discrete box level and a bound-state claim.
No new gravity experiment is warranted by this pilot.

## Verification and receipts

The locked verdict was `BELOW_SLOW_WEIGHT_SCREEN`. All six numerical checks
and the wall drift and support criteria passed. The [three internal reviews](review-003c.md)
preceded local study lock `06a7b28efb0674eba1b004529222d52cf05330cb`.
The [lock file](receipts/cb-003c/lock.json) records the source and bundle
digests and runtime versions. The [synthetic checks](receipts/cb-003c/checks.json)
cover gauge invariance, action changes, the vertical-loop control, and
accuracy of the alignment spline.

The [first run](receipts/run-003c.log) and [second run](receipts/replay-003c.log)
produced identical bytes for all 52 files, including the 48 compressed
raw chains listed in the [manifest](receipts/cb-003c/SHA256SUMS). The
[driver](interacting_study.py) replays K and rebuilds the primary statistics
and verdict directly from those arrays. The static derivative also agreed
with the independent plane sum within 7.29 × 10⁻¹⁷.

The [first Lean log](receipts/lean-003c.log) covers eleven theorems. The
[additional log](receipts/margin-003c.log) covers eight more. Both list
only propext, Classical.choice and Quot.sound. The proofs establish
conditional algebra. The sampling, numerical response, and physical
interpretation are separate. The [additional calculations](analysis-003c.md)
include the discriminant minimum, closed response, reweighting check and
spectral counterexamples. They were added after the lock and left the
original decision rules unchanged. See [reproduction commands](README.md).
