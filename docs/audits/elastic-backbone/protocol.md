---
doc_id: foundation-elastic-backbone-protocol-001
version: 1.0.0
last_updated: 2026-12-16
status: locked
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-pocket-geometry-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, geometry, contact-relaxation, LP100]
last_sync: 2026-12-16
sync_notes: Local mathematical and fixed-panel diagnostic. No registry or search changes.
---

# Can the chain find its own bends?

We will test whether pressure from surrounding atoms and attraction between neighbors can
recover the small bends lost when a chain is rebuilt. A separate test removes a penalty that
discouraged unlike neighbors from touching. We will let everything move again from the start
and ask whether this improves both the local packing and the choice of a whole structure.

## Technical Details & Receipts

### Fixed inputs and prediction boundary

This is a prospective change to the rules on a familiar archive. The [prior
diagnosis](../pocket-geometry/README.md) is known. No new fold search, training,
neural network, alignment database, template, native contact list or parameter fitting.
Keep the LP100 endpoint order and all starts. Score the 72 blind endpoints
(24 each for 1VII, 1CRN, 1PGB) separately from the 144 reference-started kink
endpoints (36 each for four targets). Never pool their recognition statistics.

For each of the six targets prepare a reference probe with only sequence and φ, ψ, ω
from the first chain A model (terminal ψ set to zero). Endpoints use their own saved
torsions, including terminal ψ. The [extractor](../../../Tools/bend_study.py) strips
all Cartesian coordinates, bond angles, quality labels and generator information from
each record. The [worker](../../../Tools/bend_model.py) runs separately. Reference IDs
label the output after relaxation. Every structure is processed independently.
Write and hash the entire prediction archive before reading the grading tensors or
comparing against measured angles. Reference probes are never selectable candidates.
These tests condition on torsions and sequence. They cannot establish prediction of
torsions from sequence or performance on unseen proteins.

### Mechanics

Use the LP099 reconstruction, including its H, O and virtual Cβ rules. Fix all lengths
(N–Cα, Cα–C, C–N at 1.458, 1.525, 1.329 Å) and torsions. Start each of the
3N−2 successive openings at the repeated standards 111.2°, 116.2°, 121.7°
(N–Cα–C, Cα–C–N, C–N–Cα). Flexible runs add half the sum of stiffness times
squared radian deviation.

Obtain three stiffnesses with [LP096 fragment curvature](../../../Tools/bend_springs.py)
before processing the panel. Optimize neutral H₂N–CH₂–C(=O)–NH–CH₃ with restricted
Hartree–Fock in STO-3G using the local electronic kernel. Perturb each opening by rigid
downstream rotation including attached atoms on that branch. Hold the other atoms fixed.
For the three bends the moving groups start at the carbonyl C, amide N and methyl C
respectively. Use centered second differences at 0.005 rad in kcal/mol/rad² and require
positive curvature and agreement within 1% with 0.01 rad. The fragment supplies only
the stiffness. The centers come from LP099. This transfers an isolated fragment scale
to the existing energy units, with no per-residue fitting, cross terms, explicit solvent
or certification of a full positive Hessian. The fragment and synthetic checks may be
run before locking. Withhold the real panel until after locking.

Keep the [prior chemistry](../pocket-geometry/protocol.md), LP096 split fractions,
soft quartic exclusion, Flory cost, burial, cooperative directional backbone N–H···O=C
and disulfide terms. Recompute the environment and its gradient as the chain moves.
Retain these arms, all at identical starts and sweep counts.

| Arm | Geometry and contacts |
| --- | --- |
| rigid (A) | Rigid, original living hydrophobic rotor and legacy charge terms |
| frozen (B) | Elastic, same interactions with all strengths fixed at the common high start |
| living (C) | Elastic, same interactions with living strengths |
| local_frozen | Elastic, same interactions frozen at individual initial-geometry minima, zero edges absent |
| signed_rigid, signed_elastic | Living signed contacts with the mismatch term |
| free_rigid, free_elastic | Living signed contacts with mismatch edges absent from the outset |
| free_frozen | Elastic, omission with high fixed strengths |
| steric, steric_elastic | Exclusion alone for choosing tips, common legacy background with living edges |

The signed models replace legacy salt and screened charge terms. Both retain nonpolar
attraction, facing donor–acceptor contacts, opposite-charge attraction and like-charge
repulsion. The single change in the omission is removal of the polar–nonpolar penalty
before any turn, bend or contact update. No reuse of the old trajectory.

### Coupled descent and readout

Each trial starts all eligible tips at 60°, 180° or 300°. Run 32 alternating forward
and reverse sweeps. At fixed strengths choose the minimum of 12 phases per site,
requiring improvement above 1e−12. Then allow one simultaneous bend step in flexible
arms. Divide the negative analytic gradient by stiffness, project onto ±8° and start
at the smallest of 1, twice the last step (initially 1) and the scale limiting the
largest increment to 0.5°. Try at most 10 successive halvings including the initial
proposal. Accept a raw decrease above 1e−11. On failure restore the chain and reset
the step to 1. Rigid arms skip that move. This matches sweeps, not processor time.

Use fixed nonnegative weights w, alignment c in [0,1], edge potential
V = K²/6 − c log I₀(K) and the CliffordCLR update K′ = K + c I₁(K)/I₀(K) − K/3
at accepted geometry. Initialize at the LP100 high root for c = 0.88 except
local_frozen. Frozen controls skip the update. Trace raw energy without the constant
torsion costs or far offsets. Check each substep for nonincrease within 1e−7 including
the living decrement of at least 5/6 Σw(ΔK)². [Lean](../../../Tools/ElasticBend.lean)
bounds each finite prefix assuming valid strengths and a lower bound on remaining
geometry cost. Burial is bounded below by −1.60 times the sum of the contributing
hydrophobicities. Other raw mechanical costs are nonnegative. This proof covers
real arithmetic and accepted proposals. Numerical tests check implementation.
Report trials with a turn or accepted bend in the last sweep. No convergence claim.

Add invariant Ramachandran and ω costs for comparisons. For each readout independently
select the lowest total and then the earliest start. Keep all starts and both readouts.

- **eq** is primary for mechanics. Minimize each edge over K at the final geometry,
  using the same rule across all schedules within a chemistry. Subtract isolated-pair
  minima for signed side contacts. This evaluation never feeds back into frozen runs.
- **matched** is primary for mismatch. Reproduce the prior 32-sweep side-contact score
  with terminal strengths and corresponding isolated-pair offsets for signed arms.
  Minimize backbone, disulfide and legacy salt terms at the final geometry. Compare
  rigid, steric and signed_rigid to all 1,998 corresponding archived trials, including
  rebuilt probes. Require exact phases and maximum cost difference below 1e−7.
  Investigate and disclose any disagreement before interpreting a comparison.

### Decisions fixed before evaluation

Use the [grader](../../../Tools/bend_grade.py) on all 7,326 trials. Keep the following
decisions separate and show failed gates. Report paired descriptive results without
significance or independent-sample claims.

- Bend recovery requires C to lower pooled opening RMSE versus A and yield positive
  Pearson correlation both pooled and after demeaning within protein and angle family.
  Also report family errors, cap hits and individual targets. Constant predictions have
  undefined correlation.
- Pocket recovery requires lower C versus A RMS displacement of O in the local backbone
  frame on the previous 96 fixed directed pairs with sequence gap ≥4 and measured O
  within 6 Å of the original virtual Cβ. Compare against full idealization here.
  The historical angle-only intervention had different lengths and oxygen placement.
- Count exact returns to the previous settled measured-backbone model choice on the
  50 sites changed by full reconstruction. Subtract losses among the 21 stable sites.
  C must beat both zero and A on this net count. These are previous model choices.
  Separately measure experimental angular gain as one minus summed quadratic tensor
  loss divided by summed spherical loss at 0.3 Å⁻¹, using the prior local frames.
- For each frozen control separately require C to improve all four of opening RMSE,
  distant O RMS, net returns and experimental tensor gain on rebuilt probes.
- Test free versus signed separately for rigid and elastic. Shape must strictly improve
  on all three pools (rebuilt probes, blind endpoints, kink endpoints). Recognition
  requires no worse rank and strictly lower Z on every target in the bank. Score blind
  and kink recognition separately. Also test absolute rank one on all blind targets.
- Rank equals one plus the count of candidate scores ≤ probe score. Z is probe minus
  candidate mean divided by population standard deviation. Select the first minimum
  candidate in archive order. Compare against measured Cα after proper rigid alignment
  of the final coordinates. Record RMSD, clash, spring cost and concordance between
  candidate score and RMSD (omit equal RMSD, half credit for tied scores).

Require clean committed sources, a hashed input manifest, SHA-256 sidecars, exact score
recomputation, [independent arithmetic](../../../Tools/check_elastic_results.py) within
1e−8 for recovered primary measurements and byte-identical full replay. Limit cold review
to one scientific pass and one verification of necessary fixes. Remain local.
