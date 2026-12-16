---
doc_id: foundation-oscillator-closure-prior-art-001
version: 1.0.0
last_updated: 2026-12-15
status: recorded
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

# What earlier work already established about hidden oscillators

## Verdict first

The project already lets internal preferences and connection strengths change
together. It also contains examples where removing the inside of a system leaves
a delayed effect. The missing piece for this example was how much information an
observer actually has to keep. The most consequential finding in the search was
that the existing equations allow different choices of internal preferences.
That is why the comparison includes both choices.

## Technical Details & Receipts

### Scope searched

The focused search preceded the source lock. This note records it afterward.
It covered the checked-out Foundation Lean sources, documents, program records,
experiments, the parent research tree, topic searches of both histories using
`git log --all`, and the [historical census](../../../experiments/lm_core/audit/FOUNDATION_LIVING_MIND_ALL_REF_AUDIT_2026-08-06.md#L23).
The census is a dated index. No exhaustive claim about the entire archive follows.

### Results that clarify or limit the question

- **Supports.** [GibbsMetric](../../../Foundation/Rung0_Substrate/GibbsMetric.lean#L347)
  gives the exact finite unit sum. [SharedHiddenStateResponse](../../../Tools/SharedHiddenStateResponse.lean#L27)
  gives the two-edge derivative. Neither derivative alone rules out arbitrary
  pairwise energies on the visible coordinates.
- **Clarifies.** [ThermalJointCoherenceAscent](../../../Foundation/Rung0_Substrate/ThermalJointCoherenceAscent.lean#L130)
  supplies conditional continuous-time dissipation. Its
  [numerical companion](../../../experiments/lm_core/theory/joint_ascent/check_thermal_joint.py#L2)
  uses the field explicitly linear in the coupling. See `5bd5d4db0`.
- **Limits.** [Module 92](../../../Foundation/Rung2_Matter_3D/AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff.lean#L1782)
  identifies three terms in spatial averaging error. See `1275b3032`.
  [WeightedDirectedQuotient](../../../Foundation/Rung0_Substrate/WeightedDirectedQuotient.lean#L356)
  establishes exact locked phase dynamics under row lumpability.

### Mechanisms available

Use the Clifford bond, the existing aligned living drift and both compatible
energies. [MemoryKernel](../../../Foundation/Rung0_Substrate/MemoryKernel.lean#L50)
already bounds sums of decaying modes. The present calculation needs the actual
moving target and the observable step error, so it derives the finite sum directly.

### Duplicates and near-duplicates

Parent commit `a40b19d46` in `wayfaring`, under
`06_intelligence/coherence_lattice/experiments/physics/coherence_bridge/`,
eliminates the interior of a linearized system by matrix powers
(`temporal_memory.py` lines 30–50 and `result-003d.md` line 85).
Here the population target changes nonlinearly with the evolving couplings.
The search found no exact duplicate combining the sharp pairwise energy error,
a hidden binary population and recovery from consecutive visible frames.

### Do-not-do constraints

[An unadjudicated intake warning](../../../program/research_backlog/RSCH-da622ed4f0e74fd717e3.json#L13)
distinguishes an assumed jump rule from a derivation from continuous motion.
The [adiabatic note](../../../docs/ADIABATIC_SPEEDLIMIT_2026-07-04.md#L27)
labels its full tracking result a proof sketch. Neither supplies a physical
transition rate here.

### Consequences for the design

The [protocol](protocol.md) tests both fields and retains a symmetry cancellation
control. Exactness refers to the chosen finite, discrete system. Only the
conditional mean is reduced. There is no spatial averaging of different
coupling strengths.

### Completeness critique

The search covered relevant current files and historical pointers, with no
per-blob review of every Git reference or external literature survey. Any
claim of general novelty, physical calibration or transfer to a continuous
system would need independent evidence.
