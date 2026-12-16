---
doc_id: foundation-joint-fit-protocol-001
version: 1.0.0
last_updated: 2026-12-16
status: locked
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-heavy-tips-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, geometry, side-chains, sterics, hydrogen-bonds]
last_sync: 2026-12-16
sync_notes: Local fixed-archive comparison. No registry changes.
---

# Can small backbone adjustments and stricter contacts improve selection?

## Population and isolation

Use the pinned, previously studied archive at f6d4125b8. No independent target set
is claimed. This is local repacking, with no sequence alignment, neural potential,
native restraint or measured side-chain input. All arms start from the same three
previous living-source backbones per case. Frozen designates fixed high K during
this intervention. Ignore the optional sulfur matches in every arm as in the earlier
primary comparison. Upstream backbone history still includes earlier chemistry.

Run only the anonymous 216-case archive in the first worker. Retain every pose,
angle, score, partner list and start. Fix per-start, per-generator and whole-pool
decisions by score, hash packets and choices, then run the six recognition probes.
Separately reuse the six old measured-backbone inputs under the original side-only
test. Ignore their old choices and projected atoms. Seal the new predictions before
opening the measured side-chain screen. Prior aggregate outcomes motivated this study.

## Interventions

* Repeat the prior repacked proxy arms. Cross held or joint backbones, wide or
  cone-filtered heavy contacts and fixed or living CliffordCLR. Require exact old
  proxy and held-wide parity on state, clash, polar, I, K and score.
* Keep 32 alternating side-chain sweeps, paired Cys proposals, original discrete
  geometries and initial states. At identical four slots after turns on sweeps
  4, 12, 20 and 28, only joint arms may move the backbone. Each slot allows one
  accepted collective proposal and up to ten dyadic backtracking trials. Held
  arms have zero motion. Equal side and field budgets, additional backbone work
  for joint arms. No wall-clock speed comparison.
* Use local finite differences at current interacting pairs with the analytic
  derivative of the unsaturated exchange cost. Map Cartesian forces to twist and
  bend torques, add internal gradients and use the prior damped motion metric.
  The exact trial score rechecks the entire conformation, including new partners.
  Accept only downward changes in the mechanical plus lag energy at current K.
  Rebuild all pair tables at fixed rotamer labels and carry K forward. The next
  sweep can repack the new pocket. No guarantee of global optimality.
* Preserve input bond lengths and Cα centroid, and cap each actual N, Cα, C, O
  displacement at 0.4 Å per slot in a common frame. The bound is 1.6 Å net.
  Limit per-slot bends, φ/ψ and ω to 1°, 3° and 2°, respectively. Cap bends
  at ±8° and ω deviations from trans at ±15°, widened to admit the initial
  value per hinge. Retain the same terminal gauge. Score the exact change in
  harmonic bend, prior Ramachandran and periodic ω costs. Keep all other old
  offsets and burial B fixed. Thus this isolates local accommodation under
  the previous scoring model, with no solvent or long-range re-equilibration.
* In both modes use the prior pairwise maximum by group, I = 1 − product(1 − h),
  e = min(B,I), deficit 1.6(B−e), and lag 1.6[V(K,e) − min V] for turns and
  proposals only. V = K²/6 − e log I₀(K). Initialize K at the optimum for
  credit 0.88. Fixed holds K, living adds e I₁(K)/I₀(K) − K/3 each sweep.
  Rank on the common lag-free score. No sulfur links.
* Cone filtering keeps an old nonionic atom-pair strength only for D–A in
  [2.50,3.50) Å, H–A in [1.50,2.50] Å, D–H···A ≥140° and A→H within 70°
  of the acceptor outward direction (75° hydroxyl, 40° histidine).
  Infer backbone H from the peptide plane. Use covalent bisectors, planar NH₂
  positions or the nearest tetrahedral hydroxyl or ammonium orientation.
  Use 1.01 Å N–H and 0.96 Å O–H. This is local feasibility per partner.
  Histidine tautomer and mobile H assignments need not be globally consistent.
  Retain the salt channel unchanged. Filter before pooling, with separation ≥3.
  Also apply the gate to the old measured-backbone winner without reoptimization.

## Decisions and checks

Primary is L_joint_cone_live. Compare to L_held_wide_live, L_proxy_live and the
matched fixed arm. Report every factorial cell. Score each of the three blind
pools of 24 by the lowest start, then lowest candidate, ties by archive order.
Report selected final Cα RMSD and accuracy rank, the same candidate's old rank,
nearest score rank, per-generator picks and pair accuracy within and across
generators (skip equal errors, half-credit ties). Add reference only for recognition,
rank 1 plus count of candidate scores ≤ probe score. Kinks are reference-informed
and separate. Test strictly closer RMSD, rank, and within/cross accuracy against
both controls, closest pick and first recognition. Compare RMSD with matched
fixed. For accommodation, take the nearest case and score-selected start from
the previously reported held wide living heavy model (L_atom_live at f6d4125b8).
At that same start compare joint versus held under the cone for lower common
score and clash. Separately report the older hydration-exchange convention,
choosing each case's minimum archived eq start before finding the nearest. For each criterion
require all targets for a consistent win. Numerical score and RMSD tolerance 1e−9.

Keep the earlier common heavy-atom screen as reference, including its imperfections.
For the same 217 empty deficits, count a site as recovered with any measured partner
match. Wrong partners alone count as both a miss and unsupported prediction at a
positive site. Test fewer than 38 unsupported calls, precision above 22/60 and
recall at least 22/31. Report exactly retained identities. Separately score every
unique group pair, the subset touching the empty sites and both sets excluding
opposite-charge side pairs. Pool raw counts, no site-independence assumption.
Evaluate the gate alone, filtered repacking and joint filtered relaxation separately.
These are structural proxies for partners, not directly observed hydrogen bonds.

Use an independent geometry and energy check of endpoints and historical parity,
byte-identical replay from clean source, standalone Lean with the standard three
axioms only, and a strict Foundation check. No new model selection from graded data.
