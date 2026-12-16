---
doc_id: foundation-living-side-rotor-protocol-001
version: 1.0.0
last_updated: 2026-12-16
status: locked
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-centered-contact-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, geometry, contact-relaxation, LP100]
last_sync: 2026-12-16
sync_notes: Local mathematical and fixed-panel diagnostic. No registry or search changes.
---

# Does turning beyond the first bond reveal the missing shape?

The previous description extended each side chain in a straight line. We will
let its outer part turn around the first bond. We will ask whether neighboring
contacts guide it toward the observed shape and whether this helps distinguish
the experimental backbone from the alternatives. We will also check how much
can be explained by the bend alone, without any information from neighbors.

## Technical Details & Receipts

### Scope and prediction boundary

The [previous panel](../centered-contact/README.md) and its aggregate outcomes
are known. This is a new, pre-specified comparison on existing structures.
The cohort is unchanged. Lock all sources before panel evaluation.
No fitting, neural models, sequence alignments, native contact lists, measured
side-chain coordinates or oracle selection enter prediction. No candidate
generation, backbone adjustment or mutation is permitted.

Retain all 216 endpoint torsion records from the prior fixed-panel experiment,
with identical identities, order, split and weights. There are 24 blind
candidates each for 1VII, 1CRN and 1PGB, plus 36 reference-started kink
candidates each for 1LE1, 1L2Y, 1FSD and 1VII. Never pool the two kinds for
a recognition statistic. The latter panel cannot establish blind prediction.

For the archived first model of chain A, extract only residue identities and
N, Cα, C and O. The direct angular task conditions on this measured backbone.
For recognition add a separate reference probe per target. Rebuild its ideal
backbone from the extracted torsions with the same LP099 construction as the
candidates. No further relaxation of any backbone. The reference starts and
generator endpoints have different histories. Descriptive Z-scores measure
separation on this particular bank. The reference is ineligible for selection.

[Prediction](../../../Tools/rotor_panel.py) gets sequence and candidate
torsions only, or sequence and backbone for the direct angular test.
The archived panel also contains historical labels. The reader discards these
fields before prediction. Save all scores, orientations and histories to a
separate file and hash it before [grading](../../../Tools/rotor_grade.py)
opens the angular answers. A prior document and source hash are known. The
answer file is never used to set a parameter or choose a start.

### Finite model and exact controls

Keep the [prior atom weights and side-chain lengths](../centered-contact/protocol.md).
The [model](../../../Tools/side_rotor.py) covers the same hydrophobic types.
Alanine has only a proximal site. Each other represented side chain has one
coarse internal angle. This includes a simplified proline without ring closure.
Only coarse interaction sites are represented.

Let $e$ be the LP099 first-bond ray, $a$ the normalized projection of
N−Cα onto its perpendicular plane and $b=e\times a$. Reject degenerate
frames. Put the proximal site at $z=\mathrm{C}\alpha+1.53 e$. For original
bead length $L$ and LP096 proximal weight $p$, put the distal site at

$$
z+\frac{L-1.53}{1-p}
 \left[\frac e3+\frac{\sqrt8}3(a\cos\theta+b\sin\theta)\right].
$$

This supplied tetrahedral bend preserves the previous pair separation.
Turning changes the centroid. The grid has 12 equally spaced angles starting
at zero. The [geometric proof](../../../Tools/RotorCone.lean) assumes a
transported orthonormal frame. The equation is covariant under proper
rotations and translations and distinct from all collinear extensions.

Replace the original steric interactions involving at least one represented
side chain with the LP099 quartic repulsion, averaged over its site weights
or products of weights. Keep the original residue radius per site, neighboring
discount, cysteine exception and intramolecular exclusions. Count each pair
once. All other steric terms stay fixed. The collapsed sites must reproduce
the old total. The weighted clash score is a model proxy.

Keep the original hydrophobic contact graph, density from the original
centers, strength scale, switch and cooperative boost. For each site pair,
use its current distance for alignment $c$, with the existing scale times
the product of normalized form-factor weights. For positive-weight edges
the variable energy and update at fixed geometry are

$$
V(c,K)=K^2/6-c\log I_0(K),\qquad
K' = K+c I_1(K)/I_0(K)-K/3 .
$$

This is the [unit step of aligned CliffordCLR](../../../Tools/RotorBondStep.lean)
at coordination 6, using the scalar Bessel response from CliffordMotherPrimitive.
The supplied contact geometry and scale are external modeling choices. Terms
independent of these degrees of freedom use the original geometry costs and
the same LP099 equilibrium readout for all non-hydrophobic contacts. These
include the existing directional backbone H-bonds.

Use three synchronized starts at 60°, 180° and 300° on every rotating arm.
Each receives 32 sweeps. Visit residues in increasing order on even sweeps
starting at zero, decreasing on odd sweeps. At each visit minimize the current
energy over all 12 angles at fixed couplings. Choose the first grid minimum
and move only for improvement greater than 1e−12. After each sweep update all
living edge strengths simultaneously, without clipping. Select the start with
lowest final total energy, then first start in listed order. Record all trials.
The [finite relaxation proof](../../../Tools/RotorSweep.lean) treats finite
schedules. This tests a bounded relaxation, with no assumption of convergence
or physical timing. Report final movement and the maximum absolute living
coupling drift over positive-weight edges.

| Arm | Geometry | Hydrophobic coupling |
|---|---|---|
| `living` | Turning cone with sterics | Start at LP100 Frozen-Hi, then evolve |
| `permanent` | Same turning cone and sterics | Frozen at the same high value, positive root at alignment 0.88 |
| `repulsion` | Same turning cone and sterics | Zero throughout |
| `straight_live` | Straight split, same updated steric treatment | Same 32 living updates with no angular choices |
| `fixed` | Previous straight split, original bead sterics | Previous equilibrated split score |
| `sphere` | Original bead | Original equilibrated bead score |

All hyperparameter selection budgets are zero. All treatments get the same
candidate bank. The nonrotating controls have no distinct angular starts.
Check both previous scores against the archive to 1e−8. The previous permanent
control fixed every contact. The present permanent control isolates the
hydrophobic contacts, with the other terms matched to the living arm.

### Readouts and decisions

Reproduce the [prior angular metric](../centered-contact/axis.md) at
0.3 Å⁻¹ on the same 71 sites across six observed backbones. Use each predicted
local angle and the original two-site coefficient to predict the trace-free
quadratic tensor. Compare it to the measured-geometry independent-atom tensor
expressed in the same local frame. For candidate backbones compare the
corresponding **local** orientation, without using global superposition to
score side-chain angles. Sum squared tensor losses, divide by the summed
target power and subtract from 1. Score each repeated candidate-site
occurrence once, separately for blind and kink banks. Record projected
reference results too. The straight-live and fixed axes predict identical
tensors.

Include the uniform average of the 12 predicted tensors without neighbors.
Separately evaluate the best allowed angle for each site using the answer
only during grading. This is a ceiling for the grid and fixed coefficient.
The earlier 88.44% ceiling allowed both free direction and fitted coefficient.
Neither oracle can guide any prediction.

For each panel and arm report 1 plus the count of candidates with score at
or below the projected reference, and reference-minus-mean divided by the
population standard deviation of candidate scores. Rank comparisons and
selection exclude the reference. Count concordance of lower score and lower
RMSD on distinct-RMSD pairs with ½ credit for score ties. Select minimum
score with original generator and seed order breaking ties. Save Cα RMSD,
GDT, radius, full steric cost, amide cost and strain (amide plus Ramachandran
terms). The last two are invariant within an endpoint. A scoring rule may
select a different backbone. Check that effect separately. Use 1e−9 tolerance
only for nonincrease of costs. Report every gate, including failures.

1. **Angular.** Pooled direct living recovery strictly beats sphere, fixed
   and permanent.
2. **Neighbors.** Direct living recovery also strictly beats uniform averaging
   and repulsion alone.
3. **Transfer.** Living beats all five angular controls on both endpoint banks.
4. **Recognition.** The projected reference ranks first and living Z is lower
   than sphere and permanent for each blind long target.
5. **Kink recognition.** Same condition on every reference-started panel.
6. **Ranking.** Living agreement strictly beats sphere and permanent for every
   blind target.
7. **Crowding.** On each blind target median full steric cost under living
   does not exceed either sphere or permanent.
8. **Selection.** For every blind target the living pick has lower RMSD than
   both controls with no increase in selected steric, strain or amide cost.
9. **Kink selection.** For every kink target the living pick beats both
   controls in RMSD and improves on the starting kink by more than 0.5 Å.

No p-values or independent-trial assumptions. Pair comparisons overlap.
Require clean source commits, source and data digests, exact recomputation,
byte-identical replay of predictions and scores, synthetic checks and a bounded
cold review. None of these outcomes changes LP100 or G08.
