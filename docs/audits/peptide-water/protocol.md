---
doc_id: foundation-peptide-water-protocol-001
version: 1.0.0
last_updated: 2026-12-16
status: locked
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-coupled-twist-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, geometry, LP100, selection, water]
last_sync: 2026-12-16
sync_notes: Local fixed-archive comparison and mechanical proof. No registry changes.
---

# Do softer peptide joints and limited burial credit help us choose the closer shape?

We will test whether some near misses are scored poorly because a joint was stuck
out of plane. A separate concern is that the same patch can earn credit for
hiding from water many times over. A shape might also hide a group that needs
a partner and leave it unsatisfied. Those effects can push in opposite directions.

The look back at the earlier runs was mixed. The corrections together favored
the closer of a comfortable pair. On other chains they punished the closer
shape even more. We will let the structures respond to the changed forces,
keep the old comparisons intact and check whether better local geometry
actually helps choose a better shape.

## Technical Details & Receipts

### Scope and order

This is a prospective **rerun on known pools**. The historical diagnosis
[uses only saved endpoints](../../../Tools/water_diagnosis.py) and was committed
at fc6e40843 before this lock. In [diagnosis.json](diagnosis.json) it decomposes
credit lost on independently capped partners and the additional loss from sharing
one budget. It also separates unpaired donor and acceptor burden. No inference
of quadratic scaling in those geometries follows from a graph-counting example.
The 1VII ID 15 vs 13 comparison was already known. No held-out proteins, trained
potential, native contacts, alignments or parameter search. No claim of folding
from sequence or of measuring explicit water.

Use the [unchanged input](../coupled-twist/input.json.gz) and deterministic
order from the [previous protocol](../coupled-twist/protocol.md). The 72 blind
entries are 24 per target (1VII, 1CRN, 1PGB), 8 per generator (multi, base,
frozen_hi). The 144 reference-derived kink entries are 36 each for 1LE1, 1L2Y,
1FSD, 1VII and are always separate stress tests. No cross-candidate statistics
enter relaxation. Six independent rebuilt reference-torsion probes test recognition.
The current worker sees only the candidate packet of sequences, torsions and
the common bend stiffness vector. At clean Git entry pin the manifest and
candidate hash. Hash all trajectories' final structures, terms and traces, then
seal every score, start, within-generator pick and panel order. Only then open
the separate archive for probe torsions. Hash those predictions before measured
coordinates, prior outcomes or the diagnostic receipt are used for grading.
Ties choose first start and first archive entry. A tied probe counts behind the tie.
Replay twice from the same clean commit and compare every output byte. Recompute
choices and grades directly from raw rows. Independently check the two legacy
readouts with a quaternion fit. Require A0 parity with the previous 1,998 trials
for phases, coordinates, turns, bends and traces, scores within 1e−7, and check
both prospective charges against the earlier independent calculation at the
72 old living winners of the start search to 1e−7.

### Matched interventions

Take the Cartesian product of A (additive), B (saturating), P (additive plus
polar balance, an extra control) and C (saturating plus polar balance), fixed
(0) or mobile (1) peptide ω, and these three schedules.

* Living starts at the LP100 high root for c = 0.88, then advances every
  strength by the existing CliffordCLR step K′ = K + c I₁(K)/I₀(K) − K/3.
* Frozen holds this same initial strength throughout.
* Local holds each initial optimum, including zeros, throughout. The shared
  geometry correction still acts even on contacts whose strength is fixed at zero.

All 24 arms have 3 shared starts (60°, 180°, 300°) with the same 12 side states,
32 alternating sweeps, one joint proposal per sweep, at most 10 line-search
evaluations and no early stopping. The same attempted sweeps can have different
evaluation counts and runtime. Keep the previous mismatch-free
mechanical energy, lengths, LP096 bend stiffness, exclusions, charge and
directional contacts. Keep the existing separate density burial term in all arms.

Use the previous centered displacement metric (weight 18, damping 10 on φ, ψ
and the original stiffnesses on bends). Extend it with C–N hinges, including
every downstream moment, using κ = 49.768291/2 on ω. The harmonic restoring
energy κδ²/2 matches the LP099 curvature at trans. Fix the nearest trans branch
at input and clamp |δ| to max(15°, |δ input|) per joint. This choice allows
existing outliers to return but cannot guarantee return. It treats even the kink
stress cases as trans-seeking. No claim about cis chemistry. No motion of the
first ω or φ or terminal ψ. Cap each step at 2.5° on torsions and 0.5° on bends,
with total bend offsets within 8°. Test actual descent after projection and
rebuilding. Require centered Cα movement at most 0.125 Å per site and 0.0625 Å
RMS per step. The [guarded proof](../../../Tools/PeptideWater.lean) gives
4 Å per site, 2 Å RMS and 8 Å pair-distance bounds over this budget relative
to input. No such O bound is assumed. Check each exported ω dihedral
against Cartesian coordinates and assess live versus fixed energy changes.

### Limited burial and polar accounting

For the additional nonpolar links, V(c,K) = K²/6 − c log I₀(K). Each residue
receives half of every incident equilibrium reward −w min_K V, summed to x.
B and C replace x by Hx/(H+x) with H = 1.60 times that residue's hydrophobicity.
Only eligible sites carry load. Add x²/(H+x) per loaded site to the raw energy
at **every** geometry. This retains the nonnegative excess of transient over
optimal link cost and leaves the fixed-geometry strength step unchanged.
Use the envelope derivative including density feedback. Combine link changes
for all affected neighbors before computing the nonlinear cost of a side turn.
The ceiling applies to this equilibrium reward only.

For P and C use each nonproline NH after the first residue (at H) and every
carbonyl (at O). Sum the inherited smooth falling shell from 5.5 to 10.5 Å
to Cα sites at least 3 positions away to obtain s. Set B = s/(6+s).
Set u = ∏(1−h) over opposite groups at least 3 positions away using the bare
LP099 directional H-bond gate before cooperativity. Exposed, shielded-paired
and shielded-unpaired fractions sum to one, (1−B) + B(1−u) + Bu = 1.
Charge 1.60 Bu per group. The coefficients and half-saturation are modeling
choices. This is a smooth proxy without explicit solvent or exclusive occupancy.
Record both corrections on every endpoint and include only the enabled ones.

### Decisions fixed before running

Primary eq ranks by the common equilibrium contact readout for each law and the
original LP099 cosine peptide score at final geometry for all arms, preserving
baseline comparability. Harmonic repeats the entire selection with κδ²/2.
Matched retains the previous schedule-dependent readout as a diagnostic only.
A constant ω cost may be omitted during locked motion. Raw descent concerns
the optimized energy, which differs from the ranking function.

* Mechanical test A1 living vs A0 living. Use the fixed strained IDs 19,20,20
  versus prior choices 13,11,15 in target order above (zero-based). Require
  lower RMS and maximum trans deviations, no increase in count above 30°,
  smaller ω disadvantage, and ω no longer the largest positive cost gap among
  ω, φψ, clash and bend spring. Separately report literal elimination (gap ≤ 0).
  Require final Cα RMSD and distant O error no worse than input by more than
  0.5 Å and 1 Å respectively. Report actual nearest and chosen IDs separately.
* Blind selection. For C1 living vs A1 living require strictly lower selected
  Cα RMSD, better selected distance rank, and a better pick when both identities
  are evaluated under C1 living, plus strictly higher within- and across-generator
  pair agreement on **each** blind target. Require first probe rank on each.
  Pair agreement credits score ties by half and skips distance ties. Test
  living separation by the same criteria against both C1 fixed schedules.
  Record individual contrasts including B vs A, P vs A, C vs B, C vs P and
  C vs A within each schedule and mobility. Track 1VII ID 15 minus 13 (negative
  favors 15) separately from choosing 15 over the entire bank.
* Report within-generator winners, proximity ranks, paired ordering, gaps,
  actual geometry and probe rank for all arms. Pair counts are dependent
  descriptions. No significance testing or tuning. Preserve failed gates.
