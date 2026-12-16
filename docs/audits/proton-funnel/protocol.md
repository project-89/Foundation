---
doc_id: foundation-proton-funnel-protocol-001
version: 1.0.0
last_updated: 2026-12-16
status: locked
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-joint-fit-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, geometry, side-chains, sterics, hydrogen-bonds]
last_sync: 2026-12-16
sync_notes: Local fixed-archive comparison. No registry changes.
---

# Do better contact angles help proteins return toward their measured shape?

A sharp cutoff can throw out a plausible partner after a tiny shift. We will soften that
decision and allow local turning. The test asks whether this helps us identify partners,
whether energy ranks nearby shapes correctly, and whether movement takes them closer.
These are separate questions. We will also examine why the earlier blind choices went wrong.

## Technical Details & Receipts

### Isolation and sample

- Parent `26f5c9d71`. Require clean sources before and after. Save source and input
  hashes, predictions with every start, choices, and SHA-256 sidecars. No neural models,
  native contacts, side-chain templates taken from a target, or evolutionary alignments.
- First replay exactly the 72 archived blind cases (24 each for 1VII, 1CRN and 1PGB,
  3 generators × 8 seeds) on their earlier living-source starts. No kink cases.
  Select the least equilibrium score among each candidate's 3 starts, then across
  candidates and within each generator, breaking ties by input order. Seal these
  choices before even reading a measured backbone. Native is absent from selection.
- Separately create a **reference-derived** torsion ladder using only chain A model 1
  N, CA, C, O and sequence. This tests local ordering and motion given a perturbed
  backbone. It cannot establish sequence-only folding. Each protein has 8 eligible paths
  × 6 goals at 1, 2, 3, 4.5, 6.5 and 9 Å proper fitted CA RMSD. A PCG64 draw with seed
  89000000 + 1000 N + attempt (zero-based) gives independent uniform signed multipliers
  in [−1,1] per φ,ψ, zeroing φ-first, ψ-last and Pro φ. Rotate distal atoms together,
  keeping carbonyl geometry. Scan scale from 0 to 90° by 1°, retain the first 8 of
  at most 128 paths reaching 9 Å on that grid. Bisect the first sampled upcrossing 32
  times per goal. Log all attempts. Require agreement within 1e-6 Å under Kabsch
  and a separate quaternion fit. No filtering by clashes, contact counts or energies.
  Eligibility conditions the sample on large reach. It may favor fast distortion.
- Shuffle all ladder items using PCG64 seed 890041. Pass only sequence and backbone
  coordinates plus common spring constants to the scoring process. Keep labels in a
  separate file. No RMSDs, reference, path or level enter optimization or choice.
  Freeze the lowest-score start per item before grading. After the ladder seal, run
  the six prior reference probes and six measured-backbone-only cases separately.
  Open deposited side-chain data and contact labels only after those seals.

### Fixed contact and motion rules

- Eight joint arms, all with the parent's blind heavy-atom builder, initial states,
  32 sweeps per start, four joint twist, peptide and bend opportunities capped at
  0.4 Å peak backbone motion each. Same search schedule and descent checks. No
  disulfide assignment. The living model updates each polar site's CliffordCLR field
  by `K ← K + min(B,I) I₁(K)/I₀(K) − K/3` using the site credit in
  tip_packing.cpp. The matched frozen-high K control disables these updates only.
  Report the common equilibrium readout without transient lag. Reproduce the complete
  wide and hard joint rows of the parent on every non-ladder split.
- Rules are wide (legacy smooth heavy screen), cone (legacy binary geometry, already
  chooses a local rotor azimuth), pin and flex. Both new rules multiply the wide
  nonionic value by a donor gate on D→H dot D→A between .35 and .95 and an acceptor
  gate on the outward ray dot A→D between 0 and .65, all directions normalized.
  Each gate uses clipped cubic 3u² − 2u³ in its unit interval. Maximize over valid
  orientations and group atom pairs. Salt channels are unchanged. These choices
  define dimensionless hypotheses, without fitting an angular scale to the references.
- Pin uses projected CA−CB for Ser/Thr, CE1−CZ for Tyr, CD−CE for Lys with all
  three NH₃ azimuths. Flex analytically maximizes the tetrahedral-cone projection
  for each proposed partner. Other donors retain their covalent directions. This
  local upper envelope permits conflicting partner assignments. It does not solve a
  shared proton network. Individual new gates are C¹. Active maxima, deficits and
  discrete rearrangements need not be differentiable. Lean checks the continuous
  rotor gate, conditions for strict gain, and a conditional separation bound.
- Archive inputs retain the parent's fixed environment, input burial B and background.
  For each ladder item compute those quantities without side-chain observations,
  averaging coarse grid phases 2, 6 and 10 for each site's B and equilibrium
  environment (burial, Flory, Debye, backbone, salt and signed contacts with
  saturating hydrophobic correction). Add initial bend, Ramachandran and peptide
  energy. The three heavy starts share this background. Final scores add change in
  internal energy, heavy clashes and 1.6 sum max(B−I,0) where I is one minus the
  product of the remaining free fractions. Background terms stay fixed within a
  trajectory. This is a local surrogate and includes inherited backbone contacts.

### Decisions fixed before grading

1. Primary model is flexible living. Against the 179 common-atom reference pairs
   from the previous broad screen, tally TP, FP, precision and recall on the blind
   side rebuilds. These are geometric proxy labels, not observed protons. Primary
   reporting cutoff is ≥0.25, sensitivities >0 and ≥0.50, identical for all arms.
   No threshold enters the potential. Also report the nonionic subset, formerly
   empty sites and retention when screening deposited atoms directly. Claim a clean
   contact gain only if recall rises without extra false calls vs both cone and pin
   living at the primary threshold. Show wide as the reference-support control.
2. Within each protein separately, near is assigned ≤4 Å, far >5 Å, middle 4.5 Å.
   Report initial-level Spearman and Pearson, all distinct-level ordering accuracy
   and same-path accuracy. Count energy ties half, exclude equal distances. Also
   compare final RMSDs on the same groups and report adjacent and between-band
   comparisons. Call ordering positive within a band only for positive Spearman
   and both accuracies >.5. Require all targets for a shared conclusion. Do not
   infer a continuous radius from these levels.
3. Near refinement requires negative mean and median endpoint minus input RMSD
   and majority improving by >1e−8 Å on each target. For living superiority require
   the analogous paired distance advantage vs frozen and higher near ordering
   accuracy per target. Report raw differences and ties. No pooled rows, repeated
   paths or pair counts treated as independent significance tests.
4. Diagnose the primary scores at unchanged selected starts with polar-only,
   clash-only, each of the four additive terms omitted in turn, and initial background alone. For the
   archive report rank, same- and cross-generator accuracy, recognition when adding
   the separate probe, closest input vs chosen components, capped credit, support
   and ≥.25 nonionic/ionic counts. Estimate buried surface after motion by isolated
   residue minus whole-chain solvent-accessible area (256 Fibonacci points per
   atom, 1.4 Å probe, C/N/O/S radii 1.70/1.55/1.52/1.80 Å). No re-selection.
   This geometric area and input B have different units.
5. Recalculate endpoint angles, lengths, contacts, deficits, clashes and scores
   independently to 1e−6. Require matched traces up to first field update, actual
   field separation, exact deterministic replay and strict Foundation check.
