---
doc_id: foundation-centered-contact-001
version: 1.0.0
last_updated: 2026-12-16
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-centered-contact-protocol-001
    relationship: follows
child_docs: []
related_docs:
  - doc_id: foundation-centered-contact-axis-001
    relationship: reports
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, contact-geometry, form-factors, LP100, rank-agreement]
last_sync: 2026-12-16
sync_notes: Standalone local diagnostic. No changes to the registry or prior experiments.
---

# Can a more detailed contact recognize a better fold?

## Story Emerging from the Data

We asked whether putting more detail into the parts that stick out from a
protein's backbone would help us choose a better fold. **This version failed.**
We gave every scoring rule exactly the same candidate shapes. The new rule
slightly worsened the ordering on every long chain. It sometimes rewarded
contacts that the previous model overlooked, but rarely changed which shapes
it preferred.

The most useful clue came from checking the geometry directly. Imagine drawing
a straight line from the backbone through the first side-chain bond. We could
locate that bond quite accurately. The rest of the side chain often spread
across that line. Stretching the model farther along it could make the picture
worse than leaving the side chain round. Even giving the model the measured
direction of the first bond did little to help.

A control with permanently strong attractions picked shapes that were closer
to the references. It also squeezed the chains too tightly and left the
backbone under much more strain. Closeness alone would have rewarded that
tradeoff. And in one recovery test every available choice was worse than the
starting shape. A better scoring rule cannot pick a candidate that is missing.

The next test should let the side chain turn beyond the first bond. We should
first check whether the backbone and its neighbors can predict that turn on
unseen structures, then test whether the resulting shapes avoid crowding and
backbone strain. These results do not yet explain the full folding failure.

## Technical Details & Receipts

### What we tested

We replayed the [three matched multiscale generators](../../../experiments/lattice_physics/exp-lp100-results.md)
with the original block sizes 2 and 4 and exact LP100 budgets. Each long-chain
panel combines eight blind endpoints from Living, eight from Base-No-CLR and
eight from Frozen-Hi. Each kink panel combines twelve from each generator.
The [locked comparison](protocol.md) gives all 11 scores the **same** choices
with no fitting. All 216 torsion hashes, reference errors, GDT values and
original living rescores matched LP100. The native coordinates are excluded
from blind search and scoring. They are used for grading and, separately,
to prepare the reference-informed kinks.

[LP099 already checks](../../../experiments/lattice_physics/exp_lp099_living_pdb_protein_folding.py#L466)
N–H and C–O directions. Its burial term also already depends on neighboring
side-chain density. The [new calculation](../../../Tools/centered_contact.py)
changes the hydrophobic contact alignment only. It keeps the LP099 contact
graph, density, radial rule, energy scales, steric sites and backbone. Existing
directional hydrogen bonding stays on in the primary comparison. A separate
ablation removes both explicit angular factors and recalculates cooperation.

The proximal and distal sites sit on the existing Cα-to-bead axis. LP096
neutral atomic form factors at 0.3 Å⁻¹ set their relative weights. We kept
the original centroid. The axial placement and the conversion to contact
alignment are hypotheses. The atomic calculation supplies no solvent free
energy, side-chain rotations or bonded charge density. LP096 weights are
archived outputs. The original Living generator evolves its couplings, and the
new scores use their optimal fixed-geometry values. We have not run searches
under the new energy or changed the original G08 decision.

### Blind results

Each entry counts comparisons in which the lower score chose the lower
Cα RMSD out of 276 pairs. A random ordering has expected count 138.
Pairs share structures and do not supply independent statistical trials.

| Score | 1VII | 1CRN | 1PGB |
|---|---:|---:|---:|
| Original bead | 84 | 76 | 94 |
| **Split, separate living couplings** | **81** | **73** | **93** |
| Split, shared living coupling | 80 | 72 | 93 |
| Split, equal atom weights | 81 | 72 | 94 |
| Split, LP096 frozen atom weights | 81 | 73 | 93 |
| Split, averaged directions | 80 | 75 | 93 |
| Bead, H-bond distance only | 84 | 75 | 94 |
| Split, H-bond distance only | 80 | 72 | 93 |
| Base-No-CLR | 75 | 71 | 95 |
| Frozen-Hi, bead | 166 | 219 | 169 |
| Frozen-Hi, split | 167 | 219 | 167 |

**All seven locked decisions failed.** The primary ranking fell on all three
targets. The new choice was worse on 1VII and unchanged on 1CRN and 1PGB.
The separate-relaxation and H-bond direction decisions required strict gains
on every target. Both encountered ties. Neither atomic weighting nor coupling
beat all its controls. Kink selection failed separately below.

| Target | Bead RMSD (Å) | Split RMSD (Å) | GDT bead / split | Frozen-Hi bead RMSD (Å) | Closest available (Å) |
|---|---:|---:|---:|---:|---:|
| 1VII | 7.88 | 10.13 | 0.188 / 0.076 | 7.50 | 6.43 |
| 1CRN | 11.03 | 11.03 | 0.125 / 0.125 | 9.35 | 8.09 |
| 1PGB | 12.60 | 12.60 | 0.067 / 0.067 | 8.96 | 8.96 |

The original 1VII winner was Living seed 20002. Its energy rose from −32.11
to −26.81 under the split. Base seed 20005 moved from −30.07 to −30.80
and became the winner. The split changes how each side-chain pair samples
the existing radial well. It can move an interaction away from the preferred
distance even when it creates extra active subcontacts. The next section
explains why the guaranteed gain applies only to the comparison with **shared**.

### What changed mechanically

The [geometry proof](../../../Tools/CenteredContact.lean#L42) gives an increase
$p(1-p)\|v\|^2+q(1-q)\|w\|^2$ in the average squared distance when the original
centers split along separations $v,w$ with proximal weights $p,q$. Centroids
stay unchanged. This increase does not order a nonlinear radial response.

Under the [Module 99 potential](../../../Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean#L398),
the [energy proof](../../../Tools/ContactResolution.lean#L37) shows that for
normalized nonnegative weights $w_s$, alignments $c_s\ge0$ and nonnegative
couplings satisfying the stated equilibrium conditions,

$$
\sum_s w_s\min_K V(c_s,K)\ \le\ \min_K V\left(\sum_s w_s c_s,K\right).
$$

At a common coupling the mixture identity is exact. Allowing each component
to relax separately gives a strict decrease whenever a positive-weight
component has a different optimum. This argument compares two scores at
the same geometry. It cannot certify that either score chooses a better fold.

| Target | Active component under inactive mean / edge occurrences | Mean cost decrease vs shared (model kcal/mol) | Pair order reversals vs bead |
|---|---:|---:|---:|
| 1VII | 185 / 2,760 | 3.064 | 7 |
| 1CRN | 218 / 7,368 | 1.799 | 3 |
| 1PGB | 120 / 4,560 | 1.570 | 1 |

Across the blind panel, 71 of 72 structures had at least one such masked
contact. Only 11 of 828 pair orders changed. LP096 living and frozen atom
weights gave blind scores within 3.4e−12 model kcal/mol of each other.
Averaging over independent uniform directions with 16 and 32 quadrature
points per axis changed energies by at most 1.44e−4 across both panels.
All seven direction-averaged selection and concordance results agreed at
both resolutions.

### Kink selection

| Target | Initial (Å) | Bead (Å) | Split (Å) | Closest available (Å) | Candidates better by >0.5 Å |
|---|---:|---:|---:|---:|---:|
| 1LE1 | 2.68 | 4.83 | 4.83 | 1.56 | 2/36 |
| 1L2Y | 4.62 | 4.31 | 4.31 | 3.43 | 6/36 |
| 1FSD | 6.03 | 10.21 | 7.10 | 4.65 | 1/36 |
| 1VII | 4.07 | 8.29 | 8.29 | 6.36 | 0/36 |

On 1FSD the new score picked a much better candidate than the original and
still lost ground from the starting perturbation. On 1VII even the best
available endpoint was worse than the starting kink. The first three panels
contain examples of missed recovery. The last demonstrates a limit of any
selector on this bank. These endpoint records cannot identify a relaxation
time or tell us whether a path transiently passed through a better shape.

### Why the strong frozen control deserves scrutiny

This [descriptive breakdown](../../../Tools/inspect_contact_panel.py) was
added after seeing the ranking results. It does not enter the gates.
Each target has 84 comparisons within the same generator and 192 between
different generators. The next table reports correct counts for the living
split and original Frozen-Hi score on those same pairs.

| Target | Within, split / Frozen-Hi | Between, split / Frozen-Hi |
|---|---:|---:|
| 1VII | 36 / 41 | 45 / 125 |
| 1CRN | 39 / 56 | 34 / 163 |
| 1PGB | 32 / 42 | 61 / 127 |

Pooling the within-generator comparisons still favors the frozen score on
each target, although individual generators differ. Most of its extra correct
comparisons came from separating different generators. Re-evaluating all blind
endpoints with the original scorer also shows why its smaller reference errors
do not establish chemically better structures.

| Target | Cα radius, Living / Frozen-Hi / reference (Å) | Median steric cost, Living / Frozen-Hi | Median amide cost, Living / Frozen-Hi |
|---|---|---|---|
| 1VII | 10.19 / 7.05 / 8.82 | 0.62 / 38.80 | 2.65 / 48.71 |
| 1CRN | 10.95 / 7.12 / 9.68 | 0.90 / 109.64 | 4.56 / 79.15 |
| 1PGB | 13.11 / 9.53 / 10.27 | 0.61 / 46.51 | 8.04 / 60.71 |

Here Living and Frozen-Hi refer to **generators**. The radius is the Cα
radius of gyration. We show generator medians and one reference radius. Costs are in the
original model's kcal/mol. The frozen generator tends to make smaller shapes
with much larger clash and torsion costs. These observations establish an
association. They do not prove that compaction caused the RMSD gain.

### Does the axis point the right way?

This is a [separate reference-only calculation](axis.md), designed while the
primary replay ran and locked before angular evaluation. No output from it
entered the ranking test. It uses the first observed backbone for each target,
so it gives the representation a favorable starting point. All eligible
element counts were checked against the archived side chains.

The [earlier calculation](../atomic-residue-transfer/README.md) supplied the
full observed side-chain geometry. Here the proposed description gets only
an idealized direction from the local N–Cα–C frame and an axial separation
from the bead length and LP096 weights. We compare the quadratic angular
part of the normalized intensity with the WK95 independent-atom calculation
on the observed side chains. The test uses a single broad scale of 0.3 Å⁻¹
and only the 71 eligible hydrophobic side chains with multiple heavy atoms.
The quadratic part accounts for 99.954% of the angular variation on this
restricted panel. It is a shape diagnostic. Bonded charge distributions and contact energies
remain outside its scope. It has no sensitivity to reversing the whole axis.

| Prediction or retrospective bound | Pooled quadratic power recovered |
|---|---:|
| Spherical | 0.00% |
| Proposed split along reconstructed axis | −18.79% |
| Same split given the measured Cα–Cβ axis | −19.99% |
| Best nonpositive coefficient for each reconstructed axis | 0.63% |
| Best nonpositive coefficient for each measured Cα–Cβ axis | 0.62% |
| Best coefficient of either sign for each reconstructed axis | 21.63% |
| Best coefficient of either sign for each measured Cα–Cβ axis | 24.23% |
| Best axis and coefficient of either sign given all atoms | 88.44% |

These fractions use sums of squared angular errors, with zero defined by the
spherical predictor. A negative entry means the prediction increased that
error. The fitted rows have access to each answer and are retrospective ceilings. The open question is how much of the last row can be predicted
without that information.

The median angle between the reconstructed and observed first bonds was
3.41°. For the basis $D=uu^\top-I/3$, the [projection proof](../../../Tools/ContactAxis.lean#L16)
gives the best coefficient $(3/2)\langle T,D\rangle_F$. In 59 of 71 cases
this coefficient was positive. Every proposed coefficient was negative.
At this momentum the proposed axial pair suppresses intensity along its
line, whereas many observed side chains give a stronger response along it.
Even adjusting the amount of suppression separately for every site leaves
almost all the error. This locates a representation limit at this scale.
It does not establish that this limit caused the ranking failures.

| Target | Sites | Proposed | Measured first bond | Nonpositive ceiling on reconstructed axis | Free-axis ceiling |
|---|---:|---:|---:|---:|---:|
| 1LE1 | 4 | −23.92% | −23.82% | 0.00% | 79.77% |
| 1L2Y | 9 | −17.15% | −18.11% | 0.24% | 90.20% |
| 1FSD | 7 | −18.24% | −21.08% | 0.37% | 88.41% |
| 1VII | 14 | −26.16% | −27.31% | 2.78% | 85.49% |
| 1CRN | 22 | −13.61% | −14.68% | 0.19% | 94.17% |
| 1PGB | 15 | −16.28% | −17.78% | 0.36% | 90.12% |

### What to test next

A minimal extension would keep Cβ anchored and let a distal group rotate
around the first bond at a fixed bend angle. A useful first hurdle is to
predict the angular signal on held-out backbones using only local geometry,
sequence and the surrounding candidate atoms. Compare against both the
spherical baseline and averaging the allowed rotations without any neighbors.
An oracle choosing the best rotation could bound this family before any
search. A separate score test should compare candidates at similar compactness
and report crowding, backbone strain and geometry together.

The [collective clock](../collective-clock/README.md) work predicts when
motion can reveal an unobserved rate under specified dynamics. LP100 final
torsions alone have no such time information. A future kinetic test needs
time-resolved observations and a comparison to ordinary acceptance and local
strain. Water-shell interactions and feedback into the proposal schedule
remain open. No such mechanism was added in this test.

### Verification and reproduction

Both numerical calculations ran twice from their respective clean source
commits. The paired JSON files and digest sidecars matched byte for byte.
A read-only scientific review found no blocking issues before either run.
The primary review clarified that atomic weights are normalized form factors.
The [independent recount](../../../Tools/check_contact_panel.py) matched 84
pooled rankings and choices, every within-generator count and all seven
decisions. An [independent sphere integration](../../../Tools/check_contact_axis.py)
reconstructed all 71 tensors from complex amplitudes. The largest element
difference was 1.95e−16 or less.

The six synthetic tests passed. The three standalone Lean files compiled with
warnings as errors. All ten printed theorem axiom sets contained only
`propext`, `Classical.choice` and `Quot.sound`. The strict Foundation check
passed with 3,351 registered nodes. There were no registry or benchmark edits.

| Calculation | Clean commit | Source bundle SHA-256 |
|---|---|---|
| [Primary](panel.json) · [digest](panel.json.sha256) | `32eca189f996fd82e46bd048fe70cafbfa26ccdc` | `3dea3ea656ce59cafacc2d56850226799acaeddee6e001156f0159ab70245697` |
| [Axis](axis.json) · [digest](axis.json.sha256) | `d4e6ac07644bc6573c957060265af59df55c9523` | `cffdc5ef330285985b4466951210cb064af5d7df723f82d0d61eccbbd2fe3a35` |

The [component breakdown](components.json) and [digest](components.json.sha256)
are descriptive. They can be regenerated directly from the saved primary
torsions. The [primary driver](../../../Tools/contact_panel.py) and
[axis driver](../../../Tools/contact_axis.py) each accept `--out` with a new
off-tree directory at their respective source commits. The primary driver
used `--workers 4`. Local versions were Python 3.11.2, NumPy 2.3.5 and SciPy
1.17.0. From the results commit at the repository root, verify with

```sh
set -eu
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
a=docs/audits/centered-contact
python3 Tools/test_centered_contact.py
python3 Tools/contact_panel.py --verify "$a/panel.json"
python3 Tools/check_contact_panel.py "$a/panel.json"
python3 Tools/contact_axis.py --verify "$a/axis.json"
python3 Tools/check_contact_axis.py "$a/axis.json"
python3 Tools/inspect_contact_panel.py "$a/panel.json" | cmp - "$a/components.json"
(cd "$a" && shasum -a 256 -c components.json.sha256)
for name in CenteredContact ContactResolution ContactAxis; do
  lake env lean -DwarningAsError=true "Tools/$name.lean"
done
./foundationctl check --strict
```
