---
doc_id: foundation-heavy-tips-protocol-001
version: 1.0.0
last_updated: 2026-12-16
status: locked
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-heavy-tips-audit-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, geometry, side-chains, sterics, hydrogen-bonds]
last_sync: 2026-12-16
sync_notes: Local fixed-archive comparison. No registry changes.
---


# Does resolving side-chain geometry improve blind selection?

The measured audit at 6ef101138 passed its existence test. Test the next implication
on the old sealed candidate archive, without using measured positions or the audit as
features. All prior outcomes on these targets are known. This is a paired mechanism
test on reused cases. No generalization claim, neural model, alignment, native restraint,
new trajectory generation or tuning against the graded output.

## Inputs and budget

* Use the pinned hydration-exchange endpoint data. Keep all three prior starts per
  candidate on both archived living (L, primary) and frozen (F, sensitivity) backbones.
  Backbone, burial B, and the other terms stay fixed within each start, including the old
  hydrophobic and directional energies. The archived endpoints already felt the prior
  sulfur potential. Removing its final score cannot reverse that motion.
* Report the historical score (archive) and that score less disulfide (strip).
  Compare the original geometry (proxy, including existing split tips) with a geometric
  heavy side model (atom) on each backbone. Replace only clash, polar and disulfide in
  the archive score. This isolates those readouts. It is not an all-atom force field.
* Proxy starts from saved phases, atom from state 4j modulo its state count for start
  index j. Use rounded ideal covalent templates in tip_builder.hpp, including staggered
  first and second torsions where available, fixed distal choices and planar rings.
  No measured side coordinates or learned frequencies. Score inter-residue clashes only.
  Keep the exclusions in tip_pair.hpp, unit mass for each resolved atom and inherited
  masses for the proxy. More atoms can increase the total cost. Report counts, costs,
  cleared groups, new costs and deep overlap (penetration ≥0.4 Å) separately.
* Use 32 alternating forward/reverse sweeps, up to 12 distinct proposals per residue
  (all available, skip duplicates and immobile sites). Also allow up to 12 joint poses
  per Cys pair with sequence separation ≥4 per sweep, advancing cyclic diagonals.
  Keep strict improvements beyond 1e-11. Match starts, sweeps and proposal caps.
  State counts, per-pose work and CPU time can differ. No timing claim.
* Both use the same group pairing screen as the measured audit. Take the best contact
  per group pair, then I = 1 − product(1 − strength). Keep old group slots and one
  budget per polar side. Credit e = min(B,I). Score 1.60 times the unmet burial B − e.
  At turns add 1.60 times V(K,e) − min over K of V, with V = K²/6 − e log I₀(K).
  Start at the optimum for 0.88. Fixed holds it, live takes the CliffordCLR step
  K ← K + e I₁(K)/I₀(K) − K/3 after each sweep. Check descent. Omit the lag from
  the common final score. The living channel here is per polar group.
* Primary pairing off. Explicit on (_ss) permits disjoint cysteine matches, without
  requiring any. Treat the coarse distal point as sulfur. Require S–S distance
  1.65–2.50 Å and both Cβ–S–S angles within 30° of 104°. Remove SG–SG and SG–CB
  exclusions only for assigned pairs. Use the negative Gaussian bonus in tip_pair.hpp
  and minimize over all eligible matchings including empty. Report actual occupancy.
  A permissive arm without bonds does not demonstrate the effect of forming them.

## Decisions

* Seal all endpoints, scores, starts and rankings before any probe or grading read.
  Use the lowest score per case, then per generator and pool, breaking ties by archive
  order. Grade against proper-rotation Cα RMSD. The blind banks contain 24 candidates
  each on 1VII, 1CRN and 1PGB. Report reference-informed kink pools separately.
  Use 1 plus number of candidates scoring at least as well for native rank, and
  population standard deviation for Z. Skip equal RMSD, award half for tied scores.
* For L_atom_live versus both L_proxy_live and L_archive on each historical closest
  candidate at the same archive start, test strict reduction of B>I counts and clash
  cost separately. On each blind bank test closest selection, first native recognition
  and strictly higher within- and cross-generator ordering accuracy against both.
  Test strictly closer selection versus L_atom_fixed. Require every target to pass a
  given test for a consistent win. Show per-target mixed and null results.
* Secondary side-only control after sealing. Use measured backbone, old living probe
  phase and burial recomputed there, three starts (proxy offsets 0,4,8). Choose by
  packing energy before consulting measured side atoms. On initially empty deficits
  count recovery of the same partner group, unsupported credits and remaining empties.
  For clashes count resolved old false groups and new unconfirmed costs using the
  measured common atoms excluding OXT. Use unlinked comparisons for primary readout.
  These geometric screens are proxies. No decoy has ground-truth side coordinates.
* Archive raw outputs and sidecars, reconstruct endpoint scores independently and
  replay byte for byte from clean source. Only three blind targets, with shared starts,
  pairs and sites. Even three wins have one-sided sign probability 1/8 under independent
  fair signs. Report descriptive counts without treating groups as independent replicates.
