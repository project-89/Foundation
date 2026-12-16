---
doc_id: foundation-centered-contact-protocol-001
version: 1.0.0
last_updated: 2026-12-16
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
keywords: [CliffordCLR, contact-geometry, form-factors, LP100, rank-agreement]
last_sync: 2026-12-16
sync_notes: Standalone local diagnostic. No changes to the registry or prior experiments.
---

# Can a more detailed contact pick the better shape?

The earlier sampler could lower the energy and move farther from the experimental
shape. We will hold its candidate shapes fixed and let each scoring rule choose
from exactly the same set. This separates the question of recognizing a better
shape from the question of finding it. We will also check whether the information
comes from direction, from spreading the contact over space or from giving
different parts of it separate freedom to respond.

## Technical Details & Receipts

### Scope and custody

This is a retrospective experiment on the [known LP100 panel](../../../experiments/lattice_physics/exp-lp100-results.md).
Its existing outcomes informed the question. Lock the sources and this specification
before evaluating any new score on the panel. Use the exact LP100 C source and
generator parameters with block sizes 2 and 4. Reconstruct the final torsions,
which the previous record stores by hash. Require **every** SHA-256, Cα RMSD,
GDT and equilibrium rescore to match that record. Run twice from the same clean
commit with separate fresh output directories. Compare JSON and digest bytes.
Check original input hashes, recompute all summaries and retain all failures.

- For blind long chains use 1VII, 1CRN and 1PGB. Pool the 8 final candidates from
  each of multiscale Living, matched Base-No-CLR and matched Frozen-Hi, seeds
  20000–20007. There are 24 candidates per target. Only the sequence, generator
  and seed enter blind search. Candidate scoring takes only sequence and final
  torsions. Use no reference contacts, rotamers, alignments to other sequences
  or neural models. The experimental coordinates enter the blind comparison
  only for grading. Exclude 2GB1, a second reference for the 1PGB sequence.
- For the separate reference-informed kink test use 1LE1, 1L2Y, 1FSD and 1VII.
  Use the same three generators and all 12 seeds 9000–9011 for 36 candidates
  per target. The initial five-residue perturbation uses reference torsions.
  Assess whether the chosen endpoint improves on that starting error.
- Every score sees exactly the same 216 endpoints. Every arm has zero tuning
  trials, no candidate rejection, no post-selection relaxation and no fitting.
  References are not added as candidates. This cannot change exploration,
  measure kinetic bottlenecks or reopen the original G08 decision.

### Intervention

Use the original [LP099 contact list](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L375)
and [contact law](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L699).
Only hydrophobic pair alignments change in the primary comparison. Retain the
same contact budget, weights, coordination, Gaussian width, radial switches,
aromatic boost and original density including the scored partner. Hold the
steric, torsion, burial, salt, cysteine, confinement and backbone terms fixed
for a given candidate. This is an axial approximation. There is no new
rotamer, water model, polarization law or derived energy scale.

Let $x$ denote the old side-chain center and $u$ the unit vector from Cα to
$x$. Put the proximal site at $z=\mathrm{C}\alpha+1.53u$, using the existing
alanine length. Assign normalized form-factor weight $p=f_C/\sum_i f_i$ using one carbon for
Cβ and the remaining heavy atoms of the side chain. Use the first momentum
$0.3$ Å⁻¹ of the [LP096 neutral atom table](../../../experiments/lattice_physics/results/exp_lp096_r3d_10elem_form_factors.json),
chosen as the broadest available scale. Put the distal site at
$x+p(x-z)/(1-p)$ with weight $1-p$. Alanine has only one site. Preserve the
centroid and unit total weight. Use the fixed [composition table](../../../Tools/centered_contact.py)
without reading side-chain coordinates. Hydrogen atoms are excluded from
these weights. LP096 provides weights only. The projection and radial kernel
are modeling choices.

For one eligible pair, multiply the two sets of probabilities to give site
weights $w_s$. Compute $c_s$ from each site distance using the unchanged
hydrophobic radial rule times the same original cooperative factor. Let
$V(c,K)=K^2/6-c\log I_0(K)$ and $M(c)=\min_{K\ge 0}V(c,K)$.
Use the zero branch for $6c\le4$ and the positive equilibrium of the living
law otherwise. All living scores are equilibrium readouts at the supplied
geometry. The original Living generator evolves its couplings during search.
Only the controls prescribe static coupling values.

| Score | Hydrophobic edge cost before the common weight | Other changes |
|---|---|---|
| `bead` | Original $M(c)$ | Original living rescore |
| `split`, primary | $\sum_s w_s M(c_s)$ | LP096 living export, separate relaxation |
| `shared` | $M(\sum_s w_s c_s)$ | One shared coupling per residue pair |
| `unit` | As split | Equal weight per heavy atom, recompute distal positions |
| `frozen_atoms` | As split | LP096 frozen export, still living contact relaxation |
| `isotropic` | As split, averaged over independent uniform axes at fixed centroids | Retain the two radii, weights and original density |
| `bead_range`, `split_range` | As bead or split | Remove both explicit H-bond angular factors, recompute cooperative sums |
| `base` | Zero | All contacts at $K=0$ |
| `frozen_hi`, `split_hi` | Original or split at the same fixed coupling | All contacts at LP100 Frozen-Hi |

The original [backbone term](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L466)
already uses both N–H and C–O directions. Range controls retain the H and O
coordinates, sequence exclusions and distance switches. The isotropic control
integrates the minimized pair cost by two successive uniform cosines, using
32-point Gauss–Legendre quadrature on each axis. Repeat with 16 points and report
energy, ordering and selection differences. If either order changes the decision
against the isotropic control, call that comparison unresolved. Do not choose an
order by performance.

[Geometry](../../../Tools/CenteredContact.lean) predicts extra squared-distance
spread despite centroid preservation. [Contact resolution](../../../Tools/ContactResolution.lean)
predicts split energy no higher than shared, with strict inequality when a
positive-weight optimum disagrees. Check this per edge to 1e−12. Count a
masked edge when $6\sum_s w_s c_s\le4$ but a positive-weight component has
$6c_s>4$. This counts edge occurrences across candidates. No inference of
physical binding or thermodynamic superiority follows from a lower score.

### Decisions fixed before evaluation

For each target, take every candidate pair with distinct Cα RMSDs. Credit a
lower score for the lower RMSD with 1, a score tie with ½, and a reversal with
0. Divide the sum by the eligible pair count. Also report this within each
generator for bead and split. For selection take the lowest total score, then
generator order Living, Base, Frozen-Hi, then lower seed. Use the original
proper Kabsch alignment and GDT convention. All comparisons are within a
target. These pairs overlap, so treat the results as descriptive and do not
compute independent-pair significance tests.

1. **Primary ranking.** Split must strictly improve agreement over both bead
   and isotropic on every long target.
2. **Selection.** Split must select lower RMSD and higher GDT than bead on
   every long target.
3. **Separate relaxation.** Split must improve agreement over shared on every
   long target.
4. **Atomic weights.** Split must improve agreement over both unit and
   frozen-atom controls on every long target.
5. **Direction.** Both bead and split must improve agreement over their
   respective range controls on every long target.
6. **Coupling.** Split must improve agreement over base, frozen_hi and
   split_hi on every long target.
7. **Kink selection.** On every kink target split must select a lower RMSD
   than bead and improve by strictly more than 0.5 Å from the initial kink.

Report every gate separately. Record the best available RMSD as an oracle
bound on selection. No gate concerns blind folding success, physical time or
the quality of a new trajectory generator.
