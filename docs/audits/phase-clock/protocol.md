---
doc_id: foundation-phase-clock-protocol-001
version: 1.0.0
last_updated: 2026-12-15
status: locked
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-oscillator-closure-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, phase, relaxation, observability]
last_sync: 2026-12-15
sync_notes: Standalone local mathematical audit. No registry, program or folding changes.
---

# Does the bond determine the preference and the speed?

We want to distinguish what follows from the bond itself from what we supply
about motion. The internal oscillator can now turn all the way around a circle.
Can we use the observed speed of a local move to predict how other arrangements
unfold, and does recent visible motion still reveal the hidden arrangement?

## Technical Details & Receipts

### Scope and prior work

Lock this design and both numerical implementations before evaluating the full
histories. This is a constructed mathematical certificate. All examples are
known by design. No data-driven selection, registration credit or physical
calibration is sought. Unit tests use separate settings. All units are internal.

- The [previous study](../oscillator-closure/README.md#L240) imposed a binary
  phase and a retention fraction. Replace both with angular neighbor moves.
- The [Clifford equality](../../../Foundation/Rung0_Substrate/CliffordMotherPrimitive.lean#L848)
  supplies the untwisted energy. The [thermal rules](../../../Foundation/Rung0_Substrate/SpineNoise.lean#L29)
  add temperature, reference measure and kinetics. Use the existing
  [finite grid rates](../../../Foundation/Rung0_Substrate/FinitePhaseGridGeneratorConsistency.lean#L38).
- The [Gibbs limit](../../../Foundation/Rung0_Substrate/SparseKuramotoGibbsLimitBinding.lean#L5)
  concerns equilibrium. The [periodic generator](../../../Foundation/Rung0_Substrate/FinitePeriodicGeneratorConvergence.lean#L159)
  concerns consistency on observables. Neither provides an error certificate for
  our coupled rollouts. Check refinement in angle and Fourier order separately.

### Controlled realizations

Use a central rotor $\theta$ with fixed terminal phases $0,0,\pi/2$ and three
evolving couplings $K$. Reference scores are

$$
A(\theta)= [J(K_1)+J(K_2)]\cos\theta+J(K_3)\sin\theta+B\cos(2\theta).
$$

| Reference | $J(x)$ | $B$ | Purpose |
|---|---|---:|---|
| direct | $x$ | 0 | Mother energy with the measured $K$ as bond coefficients |
| transformed | $\log I_0(x)$ | 0 | Positive control for the previous alternative |
| anisotropic | $x$ | 0.75 | Additional hidden preference omitted by both predictors |

The latter two change the angular score. They are diagnostic controls. All
references update every visible coupling with the same alignment rule. No
joint dissipation theorem or physical realization of either control is assumed.

Uniform angular grids have $N=32,64,128$ sites with spacing $d=2\pi/N$. Use
unit inverse temperature and symmetric attempts. The continuous-time rate
from $i$ to adjacent $j$ during a phase substep is
$\mu\,\exp[(A_j-A_i)/2]/d^2$. Use each $\mu\in\{1/4,1,4\}$. For each speed,
supply both predictors just the same forward and reverse rates on link
$0\leftrightarrow 1$ of a separate direct $N=128$ calibration at
$K=(0.75,1.25,1)$. Recover the mobility analytically from their product.
The synthetic packet is a rate measurement without sampling noise. No test
trajectory, field label of the reference or fitted delay enters a forecast.

Use these preparations at every speed, grid and reference. Densities in the
table multiply the uniform measure. They have unit mean over the circle.

| Preparation | Initial $K$ | Relative density |
|---|---|---|
| x | $(1,1,1.75)$ | $1+0.8\cos(2\theta)$ |
| y | $(1,1,1.75)$ | $1-0.8\cos(2\theta)$ |
| tilt | $(0.5,1.5,0.75)$ | $1+0.6\cos(\theta-3\pi/4)$ |

Run 32 steps at $h=1/8$. First update every coupling simultaneously with
$K'=K+h[\bar c R(K)-K/4]$ componentwise, $R=I_1/I_0$,
$\bar c=(\langle\cos\theta\rangle,\langle\cos\theta\rangle,\langle\sin\theta\rangle)$.
Then evolve the full probability vector for time $h$ under the generator at
$K'$. This ordering defines the discrete example. Propagate all masses by the
symmetric conjugate of the generator. Keep the initial exact zero mean of the
antipodal preparations after checking roundoff. Record all visible vectors,
first moments, actual log ratios at $0,\pi/2$, instantaneous equilibrium log
ratios from the rates, and instantaneous spectral gaps. Save all fine-grid masses.
Inverse gap measures local asymptotic relaxation at the given configuration.
A moving trajectory has no assumed global decay constant.

### Competing predictions

Both predictors know their own candidate rule, initial distribution and
couplings. Both receive the same rate calibration. Propagate the angular
moments $z_j=\langle\exp(ij\theta)\rangle$ from the continuum torque with
$z_0=1$, $C=J(K_1)+J(K_2)+iJ(K_3)$ and

$$
\dot z_j = \mu[-j^2 z_j + (j/2)(C z_{j-1}-\overline C z_{j+1})].
$$

Use the same living update and phase step order, a matrix exponential with
$z_{M+1}=0$, primary $M=12$, and refinement $M=24$. Predict once per initial
condition, speed and candidate, and compare that same output to all references.
No teacher forcing. Reconstruct endpoint densities using the Fourier series.
Estimate the local gap from the slowest nonconstant mode of the truncated
operator on each predictor's own path.

The selection budget is zero for all settings. No refits, sweeps for winners,
discarded histories or adaptive tolerances. For each candidate and reference
take maxima over all speeds, starts, times and components. Require both coupling
and first-moment absolute errors below 0.005 against the fine grid for agreement.
Expect the matched pairs to agree and both predictors to miss the anisotropic
case. Report log-ratio error and relative gap error separately, without using
them to select a rule. Check whether the worst successive grid discrepancy
drops for each metric and whether the worst order discrepancy is below
$10^{-5}$. Keep any failure separate. These are deterministic resolution checks.

### Distinct visibility test with a known generator

Compare x and y for each reference and speed. Check exactly equal first two
visible frames and a half-gap above $10^{-7}$ in the third frame under maximum
coordinate distance. This gives a floor for an arbitrary common prediction.

Give the separate inverse calculation the actual generator family, calibrated
speed and first three fine-grid coupling vectors. Supply no initial density or
preparation label. Assume only harmonics through degree two at the start.
Infer the two successive first moments from visible differences, then solve
the linear response to the two second-harmonic coefficients. Record the smallest
singular value. Test recovered coefficients and autonomous future coupling
errors below $10^{-8}$, scoring only frames after those supplied. This inverse
problem has more information than the competition and cannot win it.

### Checks and preservation

Use the separate [direct matrix exponential](../../../Tools/check_phase_clock.py)
to reconstruct all 27 fine-grid histories and their gaps. Require discrepancies
below $10^{-8}$. Check the three mobility recoveries within $10^{-12}$. Archive
SHA-256 sidecars, clean source revision and exact summary recomputation. Compare
two fresh runs byte for byte. Preserve failures. No protein data or folding code.
