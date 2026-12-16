---
doc_id: foundation-oscillator-closure-protocol-001
version: 1.0.0
last_updated: 2026-12-15
status: locked
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-atomic-residue-transfer-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, coarse-graining, hidden-state, memory]
last_sync: 2026-12-15
sync_notes: Standalone local mathematical audit. No registry, program or folding changes.
---

# Can an averaged oscillator predict its own motion?

We want to know which parts of the living coupling law survive when an observer loses
sight of a shared internal phase. We will give a model built entirely from pairs every
possible advantage. We will also ask how much of the past an observer needs to keep
to predict the next change. This is an example we can solve by construction.

## Technical Details & Receipts

### Scope, assumptions and prior work

This is a standalone mathematical example and numerical certificate. Lock these
choices, the proof files, driver, tests and independent checker before evaluating
the complete grids and trajectories. The identities and expected directions guided
construction. All values are dimensionless. There is no fit to external observations,
no independent sample, no statistical test and no empirical or production claim.

- [Unit elimination](../../../Foundation/Rung0_Substrate/GibbsMetric.lean#L347)
  and the earlier [pair response](../../../Tools/SharedHiddenStateResponse.lean#L27)
  motivate testing whether even an arbitrary collection of pairs is sufficient.
- [The thermal phase ensemble](../../../Foundation/Rung0_Substrate/ThermalJointCoherenceAscent.lean#L83)
  and the [alignment potential](../../../Foundation/Rung2_Matter_3D/UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds.lean#L218)
  make different choices of conjugate field. Include both. The earlier continuous
  dissipation theorem does not guarantee monotonicity of the discrete example.
- [The spatial drift identity](../../../Foundation/Rung2_Matter_3D/AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff.lean#L1782)
  separates covariance, curvature and alignment errors. Holding the visible
  coupling common across the hidden ensemble isolates the last issue.
  [Locked phase reduction](../../../Foundation/Rung0_Substrate/WeightedDirectedQuotient.lean#L356)
  has different hypotheses. A supplied transition rule still needs an independent
  [physical justification](../../../program/research_backlog/RSCH-da622ed4f0e74fd717e3.json#L13).

### Common model

Take a central rotor in the two allowed orientations $i,1$ with terminal phases
$1,1,i$ fixed as boundary conditions. The bond is the Clifford scalar pairing with
identity transport. The alignment rows are $(0,0,1)$ and $(1,1,0)$. The three
couplings $K$ are positive and evolve. Let $p$ be the probability of phase $1$.
Use inverse temperature and learning rate one, and coordination parameter $r=8$.
The latter sets the drift cost and is a model choice independent of graph degree.
For $R=I_1/I_0$ and alignment $c$, each edge has energy $U(K)-cJ(K)$.

| Field | $J(K)$ | $U(K)$ | Mobility |
|---|---|---|---|
| linear | $K$ | $\int_1^K 2x/(r R(x))\,dx$ | $R(K)$ |
| bessel | $\log I_0(K)$ | $K^2/r$ | $1$ |

The shared equilibrium probability is
$Q(K)=[1+\exp\{-J(K_1)-J(K_2)+J(K_3)\}]^{-1}$ in the absence of bias.

### Energy and the strongest pairwise comparison

For each field enumerate all corners $\{0.5,2.5\}^3$ in lexicographic order.
These are energy evaluations. The dynamical test below evolves all couplings.
Sum over all allowed hidden configurations with counting measure. Keep the energy
tables, marginal free energies and best pairwise tables in every case.

- **Shared** uses one central phase and no bias. Expect a nonzero third difference.
- **Balanced** still shares the phase. Add $-[J(0.5)+J(2.5)]/2$ to the log weight
  of phase $1$. This forces reciprocal odds at complementary corners. Expect zero.
- **Independent** assigns each contact its own internal phase. Sum all eight
  configurations with no bias. Expect zero.

Allow the pairwise comparator full knowledge of all eight corners, including arbitrary
pair functions, main effects and constants. Compute its optimal maximum absolute
error using the seven lower-order orthogonal sign modes. Check against the sharp
floor $|\Delta F|/8$ from the alternating sum positive at odd high counts. A single
grid with nonzero contrast refutes pairwise representation on any domain containing
that grid. Zero on a grid is a statement about that grid only.

### Visible motion and memory

For each field start at $K=(1,1,1.25)$, with $p$ in $\{0.1,0.9,Q(K)\}$.
Contrast the two deliberately different preparations, as well as starting at
equilibrium. The initial couplings were chosen to expose possible disagreement
in equilibrium directions. Use $\rho$ in $\{0,1/4,3/4,15/16\}$ throughout each path.
Run 64 steps at $h=1/8$ with no bias and one shared phase. Define the discrete law
itself by the following order.

1. Update the entire vector from the old state. Use
   $K'_j=K_j+h[\bar c_j R(K_j)-2K_j/r]$ and $\bar c=(p,p,1-p)$.
2. Keep the old phase with probability $\rho$, else redraw at $Q(K')$.
   Use the full transition matrix acting on both masses for the reference.
   This evolves the distribution exactly. Each mass sees the same coupling vector.

Compare the autonomous instantaneous-equilibrium approximation started from the
initial frame against this reference. Separately give the delay model the first
two true visible frames. Predict the rest without resets, occupancy access or
future observations. No initial-step credit for the delay model. Recover the old
occupancy from the first edge, advance it with the prescribed refresh and update
all edges. An arbitrary predictor using only the initial frame has worst-case
maximum-coordinate error at least half the distance between the two distinct first
steps. The midpoint attains that bound. No accuracy claim for noisy observations.

Record maximum trajectory errors, occupancy lag, the exact weighted-history residual
and any violation of the geometric lag and local step bounds on the reference path.
Use the largest target change on that path in the bound. Test these implications.

- The two initial preparations move the first edge in opposite directions. Check
  whether the two fields also disagree on its direction from equilibrium.
- From equilibrium, immediate refresh gives exact motion. Test for nonzero path error
  with each positive retention. Distinguish an initial shock from subsequent lag.
- Two-frame predictions match the reference and both bounds hold at every step.

**Selection budget** is zero for every arm. All settings, including cancellations
and failures, are retained. The pairwise and first-frame lower bounds allow oracles
on the recorded points. No extrapolation credit is assigned. Use absolute tolerance
$10^{-10}$ for the numerical witnesses and $10^{-9}$ against the independent
50-digit reconstruction. These are checks on arithmetic. Formal claims are limited
to the Lean statements. Require clean Git source, SHA-256 sidecars, summary
recomputation, a byte-identical second run on the same installation and a
standalone Lean check with warnings as errors. Retain any mismatch for diagnosis.
