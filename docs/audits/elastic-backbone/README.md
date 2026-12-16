---
doc_id: foundation-elastic-backbone-001
version: 1.0.0
last_updated: 2026-12-16
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-elastic-backbone-protocol-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, geometry, contact-relaxation, LP100]
last_sync: 2026-12-16
sync_notes: Local mathematical and fixed-panel diagnostic. No registry or search changes.
---

# What the backbone recovered

We asked whether a rebuilt protein could find the small bends that put its neighbors
back in place. We also tested whether it helped to stop penalizing every meeting of
a water-seeking group and a water-avoiding one.

**The result was mixed.** Allowing the chain to bend moved many distant neighbors
closer to the right places. It barely improved the individual bends. Small turns
can add up along a chain, so several combinations can move the same distant group
in a useful direction. Our changes lined up much better with the missing motion
of those groups than with the missing bends themselves. The side chains lost more
of their previously stable choices than they regained. Letting the attractions change
as the chain moved gave no consistent advantage over keeping them fixed.

Removing the penalty helped the flexible model recognize each reference structure
when we supplied its backbone twists. The harder test was choosing among structures
generated without those answers. The closest examples had strained twists and
crowded atoms. Bending could move groups around, but the twists were locked, and
the score favored other shapes. Even the closest available candidates were far
from the measured structures.

Next, let the twists relax locally as well. Test whether that can release strain
while keeping a promising overall shape. The key check is whether the model
chooses a closer structure when the reference is absent. Keep the ability to
recognize a supplied reference as a separate check.

## Technical Details & Receipts

### Scope

The [locked protocol](protocol.md) and [driver](../../../Tools/bend_study.py) use
the known [fixed archive](../centered-contact/README.md). This was a prospective
change to relaxation on the same panel. There is no new sequence-to-structure search
or held-out cohort. The six rebuilt probes received measured φ, ψ and ω. The 72
blind endpoints received their archived twists. The other 144 endpoints were
generated from reference-started kinks and stay separate. Each input record in
[torsions.json.gz](torsions.json.gz) contains only sequence and torsions. The worker
starts with ideal lengths and angles. The full prediction hash precedes grading
against measured angles, pocket coordinates and experimental side-chain tensors.
No measured side-chain coordinates, measured openings or target scores were used
in relaxation. Reference probes were excluded from candidate selection.

There were 222 inputs × 11 arms × 3 starts = 7,326 saved trials. Each had 32
sweeps on a 12-angle grid. Matched budgets count sweeps. Flexible arms also pay
for their line searches. The [grader](../../../Tools/bend_grade.py) uses a common
equilibrium readout for the bend comparison and the original finite side-contact
readout for the mismatch test. Both scores and both selections are retained.
All 1,998 old rigid starts reproduced their earlier phase vectors exactly, with
maximum absolute score difference 3.58 × 10⁻¹².

### Recovering bond angles and pocket geometry

**Bend and distant-pocket gates passed. Net restoration and both frozen comparisons
failed.** The primary comparison keeps the original hydrophobic rotor chemistry.
A fixes the openings. B holds all strengths high. The local control fixes each
strength at its optimum for the initial geometry. C updates strengths after each
geometry step. All four are scored at contact equilibrium on their final geometries.

| Schedule | RMSE ° | MAE ° | r | Within r | Bend RMS ° | Near O Å | Far O Å | Back | Lost | Net | Gain |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Rigid | 2.244 | 1.803 | — | — | 0.000 | 0.361 | 2.464 | 2 | 1 | 1 | −1.77% |
| Frozen high | 2.328 | 1.818 | 0.184 | 0.143 | 1.171 | 0.387 | 1.461 | 8 | 11 | -3 | 0.85% |
| Frozen local | 2.203 | 1.741 | 0.194 | 0.190 | 0.549 | 0.365 | 1.743 | 3 | 14 | -11 | −2.78% |
| Living | 2.230 | 1.745 | 0.196 | 0.142 | 0.813 | 0.377 | 1.590 | 7 | 9 | -2 | 1.61% |

Across 582 openings, C reduced RMSE by **0.66%**. Pooled Pearson r was 0.196,
falling to 0.142 after subtracting each protein-by-family mean. The rigid predictor
is constant. Its correlation is undefined. RMS amplitude of the predicted deviations
was 0.813° versus 2.244° observed. Recovery varied by opening.

| Opening | n | Rigid RMSE ° | Living RMSE ° | Living RMS ° | Living r | At cap |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Cα–C–N | 192 | 1.666 | 1.623 | 0.518 | 0.170 | 0 |
| C–N–Cα | 192 | 2.201 | 2.246 | 0.932 | 0.119 | 0 |
| N–Cα–C | 198 | 2.723 | 2.677 | 0.916 | 0.207 | 0 |

Distant O RMS decreased **35.47%**. The comparator here is the entire ideal
reconstruction (2.464 Å). The [previous](../pocket-geometry/README.md) 2.449 Å
was for changing angles alone. Near O RMS actually increased. The O errors are
in the central residue's frame with membership fixed before displacement. Cα RMS
uses a proper rigid fit. The average masks reversals on 1L2Y and 1VII.

| Probe | n | RMSE ° A → C | Living r | Far O Å A → C | Cα RMS Å A → C | Back | Lost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1LE1 | 34 | 2.523 → 2.151 | 0.586 | 2.963 → 1.588 | 1.089 → 0.580 | 0 | 0 |
| 1L2Y | 58 | 2.335 → 2.498 | 0.201 | 0.623 → 1.632 | 0.403 → 0.715 | 0 | 4 |
| 1FSD | 82 | 1.498 → 1.648 | 0.292 | 1.360 → 1.213 | 0.652 → 0.580 | 0 | 3 |
| 1VII | 106 | 1.876 → 1.923 | 0.153 | 1.200 → 1.581 | 0.681 → 1.005 | 3 | 0 |
| 1CRN | 136 | 2.397 → 2.354 | 0.204 | 2.229 → 1.201 | 1.329 → 0.813 | 3 | 1 |
| 1PGB | 166 | 2.528 → 2.461 | 0.246 | 3.692 → 2.160 | 2.139 → 1.642 | 1 | 1 |

“Back” counts exact returns among the original 50 changed grid choices. “Lost”
counts disruptions among the other 21. These are the settled prior model's choices
on measured backbones, distinct from experimental labels. At the current finite
budget even A differs from the old settled reconstruction. C regained 7 and lost
9, leaving a net of −2 versus +1 for A. Experimental gain measures reduction in
local quadratic tensor loss against a sphere at 0.3 Å⁻¹. It improved from −1.77%
to +1.61%. The high frozen arm achieved the smallest distant O error. The local
frozen arm achieved the smallest opening error among these four. C failed to
dominate either on the four required measures.

A [descriptive check](descriptive.json) compares the vector of predicted changes
from A with the vector actually required to reach the measured geometry. For
openings the uncentered cosine was 0.199 and 314/582 absolute errors decreased.
For the 96 concatenated local O displacement vectors the cosine was 0.765 and
63/96 distances decreased. This supports correction of accumulated motion even
when individual angles remain weakly predicted. It does not identify a unique set
of physical bends.

### Removing the mismatch term before relaxation

“Omit” drops only the polar–nonpolar mismatch edges from the signed model before
the first move. Both keep exclusion, burial, directional contacts, like-charge
repulsion and opposite-charge attraction. “Steric” means exclusion alone guides
the rotating tips. The common legacy environment still acts on the backbone.
These tables use the preregistered matched readout. Gains are relative to a
sphere and weighted by experimental tensor power. Ranks compare the probe to
24 blind candidates per target.

| Rule | Rebuilt | Blind | Kink | 1VII | 1CRN | 1PGB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Rigid | −1.77% | −0.17% | −0.17% | 2 | 1 | 9 |
| Living | 1.61% | −0.07% | −0.20% | 1 | 1 | 1 |
| Steric rigid | 4.90% | −2.53% | 1.92% | 1 | 1 | 10 |
| Steric elastic | 5.28% | −1.52% | 2.32% | 1 | 1 | 1 |
| Signed rigid | 0.95% | −0.78% | 3.17% | 7 | 12 | 17 |
| Omit rigid | 2.99% | −0.47% | 2.82% | 1 | 1 | 11 |
| Signed elastic | 0.26% | −0.28% | 2.63% | 4 | 3 | 1 |
| Omit elastic | 4.07% | 0.58% | 2.81% | 1 | 1 | 1 |
| Omit frozen high | 2.82% | 0.14% | 2.84% | 21 | 17 | 1 |

Omission improved experimental gain on all three elastic pools. On the rigid
backbone it improved the rebuilt and blind pools but decreased kink gain. The
steric elastic model still had higher gain on rebuilt probes. No result here
identifies the best model on unseen structures.

| Rule | 1VII rank / Z | 1CRN rank / Z | 1PGB rank / Z |
| --- | ---: | ---: | ---: |
| Signed rigid | 7 / −0.770 | 12 / −0.635 | 17 / −0.297 |
| Omit rigid | 1 / −1.039 | 1 / −1.033 | 11 / −0.641 |
| Signed elastic | 4 / −0.929 | 3 / −0.813 | 1 / −1.422 |
| Omit elastic | 1 / −1.261 | 1 / −1.494 | 1 / −2.409 |
| Steric rigid | 1 / −1.086 | 1 / −1.042 | 10 / −0.643 |
| Steric elastic | 1 / −1.336 | 1 / −1.554 | 1 / −2.358 |
| Omit frozen high | 21 / 0.956 | 17 / 0.499 | 1 / −3.059 |

Rank 1 means no candidate tied or beat the supplied probe. Z is probe minus
candidate mean divided by population standard deviation. Lower is better for
both. The signed-to-omit comparison passed relative recognition for both
geometries. Of the two omission candidates, only elastic omission passed the absolute
first-place requirement. Original living and steric elastic also placed every
blind probe first. Even
the frozen controls do so under the common equilibrium readout. The frozen
high omission's poor matched ranks depend on carrying its high terminal
side strengths into scoring. They do not establish a dynamical advantage.

The [prior fixed-state subtraction](../pocket-geometry/README.md) predicted
rigid ranks 1, 1, 10. Fresh relaxation gave 1, 1, 11. Every blind candidate
changed at least one selected phase in each geometry. The selected start changed
in 47/72 rigid and 51/72 elastic comparisons. All comparisons start from scratch.

| Rule | 1LE1 rank / Z | 1L2Y rank / Z | 1FSD rank / Z | 1VII rank / Z |
| --- | ---: | ---: | ---: | ---: |
| Signed rigid | 35 / 2.202 | 8 / −0.697 | 21 / −0.421 | 3 / −0.833 |
| Omit rigid | 35 / 2.202 | 13 / −0.465 | 23 / −0.368 | 1 / −0.943 |
| Signed elastic | 31 / 1.043 | 9 / −0.769 | 11 / −0.718 | 3 / −0.918 |
| Omit elastic | 31 / 0.898 | 10 / −0.752 | 6 / −0.918 | 1 / −1.051 |

Kink rank is out of 37. **Neither geometry passed kink recognition.** In particular
1L2Y worsened in both. On 1LE1 the elastic probe ranked 31st with and without the
penalty. This study cannot establish kink escape under a new search.

### Selection with the reference withheld

| Blind | Rule | Index | RMSD Å | Clash | Spring | Median clash | Agreement |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | Signed rigid | 10 | 8.473 | 1.830 | 0.000 | 1.693 | 30.07% |
| 1VII | Omit rigid | 13 | 10.128 | 0.715 | 0.000 | 1.463 | 26.81% |
| 1VII | Signed elastic | 10 | 8.453 | 0.406 | 0.612 | 1.250 | 30.43% |
| 1VII | Omit elastic | 13 | 10.205 | 1.528 | 0.162 | 2.021 | 25.36% |
| 1CRN | Signed rigid | 13 | 11.109 | 0.246 | 0.000 | 1.066 | 24.64% |
| 1CRN | Omit rigid | 11 | 11.033 | 0.733 | 0.000 | 1.097 | 26.81% |
| 1CRN | Signed elastic | 9 | 9.134 | 0.919 | 1.505 | 0.992 | 28.62% |
| 1CRN | Omit elastic | 9 | 9.160 | 1.302 | 0.952 | 2.528 | 31.16% |
| 1PGB | Signed rigid | 9 | 12.190 | 0.064 | 0.000 | 1.326 | 32.25% |
| 1PGB | Omit rigid | 15 | 12.601 | 0.753 | 0.000 | 0.801 | 36.59% |
| 1PGB | Signed elastic | 15 | 13.103 | 0.199 | 1.217 | 0.692 | 34.78% |
| 1PGB | Omit elastic | 15 | 12.573 | 1.926 | 0.934 | 1.178 | 37.68% |

Index is zero-based within the original bank. Agreement is the fraction of
candidate pairs ordered consistently with final Cα RMSD. For elastic omission
the selected endpoint was worse on 1VII and 1CRN compared with the full signed
model and better on 1PGB. Its clash and the median clash increased on every
target, despite lower spring costs on the picks. Agreement remained below
half on every blind panel.

#### Post-run diagnosis

The [additional arithmetic](../../../Tools/bend_diagnostics.py) uses only sealed
trials and the existing measured targets. It has no role in selection or the
decision gates. Here the same elastic omission score is used throughout. The
distance rank is the selected candidate's position by final Cα RMSD. The score
rank is the closest candidate's position by energy. Both are out of 24.

| Target | Selected RMSD Å | Distance rank | Closest RMSD Å | Score rank | Same generator correct | Different generator correct |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | 10.205 | 24 | 6.383 | 24 | 28/84 | 42/192 |
| 1CRN | 9.160 | 6 | 7.971 | 23 | 49/84 | 37/192 |
| 1PGB | 12.573 | 19 | 9.081 | 20 | 39/84 | 65/192 |

Every selected endpoint came from the archived Base generator. Every closest
endpoint came from Frozen-Hi. These are historical **generators**, distinct
from the present frozen relaxation controls. Angular and geometric errors
remain substantial even for the closest available candidate. Treating the
72 endpoints as independent protein examples would be misleading.

The following differences explain where the score preferred a farther shape.
For every pair within a target, subtract the nearer endpoint's term from the
farther endpoint's term and average over all 276 pairs. Negative terms favor
the farther candidate. “Rest” groups spring, extension, burial, disulfide and
all side-contact costs. All values use model energy units.

| Target | Twist cost | Clash | Backbone H-bond | Rest | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1VII | −29.22 | −6.18 | 2.00 | 1.18 | −32.21 |
| 1CRN | −57.27 | −17.07 | 0.52 | 12.51 | −61.30 |
| 1PGB | −23.58 | −4.98 | 0.84 | 4.00 | −23.72 |

The twist term was constant **within** a relaxation but varied across candidates.
It and the overlap cost favored the farther endpoint on average for every target.
In contrast, the rebuilt probes gained 38.40, 46.15 and 61.66 energy units from
backbone hydrogen bonding relative to the selected endpoints. That term alone
exceeds the winning margins for 1VII and 1CRN (10.06 and 44.50). This helps
explain how the reference can stand out even when candidate ordering is poor.
The decomposition is descriptive. It does not show that the strain penalties
are wrong or that changing their weights would rescue the search.

The next comparison should hold candidate identity, contact rule, starts and
sweep budget fixed, allow a local twist adjustment in one arm and test whether
the high-strain candidates can recover without losing their global geometry.
Track RMSD, torsion and clash together. Report ordering within and across
generators separately, with all decisions made before opening the labels.

### Mechanical guarantees and numerical checks

The [spring calculation](springs.json) optimized a neutral 14-atom fragment in 36
iterations. The LP096 RHF/STO-3G curvatures in N–Cα–C, Cα–C–N, C–N–Cα order
were 248.934, 347.759 and 230.167 kcal/mol/rad². Halving the displacement changed
each estimate by less than 0.009%. They are isolated-fragment estimates
transferred to the existing score. They leave LP099 centers unchanged. All
bond lengths and backbone twists were held fixed. The ±8° numerical box is
separate from the following analytical bound.

[ElasticBend.lean](../../../Tools/ElasticBend.lean) uses
[RotorBondStep](../../../Tools/RotorBondStep.lean), whose scalar step connects
the CliffordMotherPrimitive Bessel response to the aligned CliffordCLR drift.
With c in [0,1], nonnegative fixed weights w and active K in (0,3], each
living step decreases the raw potential by at least 5/6 Σw(ΔK)². Each edge
cost before weighting is at least −3/4. For positive stiffness floor κ and
lower bound L on other geometry cost, every finite prefix satisfies

```text
Σ δ² ≤ 2 (E_initial − L + 3/4 Σ w) / κ .
```

Here burial is bounded below by −1.60 times the sum of participating
hydrophobicities. The remaining raw mechanical costs are nonnegative.
Zero-strength frozen edges can be dropped. The Lean result gives deterministic
finite output, energy descent and bounded bend norm under the stated hypotheses.
It does not certify the C++ gradient, convergence, an optimal fold or the
physical calibration of the springs. The standalone proof and its dependency
compiled with warnings as errors. All 9 new and 5 dependency axiom checks used
only `propext`, `Classical.choice` and `Quot.sound`. The proof adds no gaps and leaves the registry and prior experiment archive
unchanged.

[Five synthetic tests](../../../Tools/test_elastic_relax.py) passed, including
560 angle derivatives, lengths and torsions, descent, frozen schedules, active
omission, legacy rigid parity and transient environment parity. Pre-run review
caught a disulfide taper ending at d₀+4.0 instead of LP099's d₀+4.2 Å. The
new synthetic check failed by 0.045799 before correction and passed afterward.
The second review closed that issue. The change preceded the source lock.

Each line below covers 666 trials with 21,312 sweeps. “Moving” counts a phase
change or accepted bend in the last sweep, excluding strength-only changes.
Largest Δ is the maximum observed raw energy increment over all substeps.

| Arm | Accepted bends | Trials moving at end | Mean proposals / sweep | Largest Δ |
| --- | ---: | ---: | ---: | ---: |
| Rigid | 0 | 24 | 0.00 | 0.00e+0 |
| Frozen high | 21312 | 666 | 1.85 | 0.00e+0 |
| Frozen local | 20611 | 595 | 2.22 | 0.00e+0 |
| Living | 21312 | 666 | 1.91 | 0.00e+0 |
| Steric rigid | 0 | 0 | 0.00 | 0.00e+0 |
| Steric elastic | 19686 | 572 | 2.46 | 0.00e+0 |
| Signed rigid | 0 | 38 | 0.00 | 0.00e+0 |
| Omit rigid | 0 | 29 | 0.00 | 0.00e+0 |
| Signed elastic | 21312 | 666 | 1.82 | 0.00e+0 |
| Omit elastic | 21267 | 654 | 1.84 | 0.00e+0 |
| Omit frozen high | 20631 | 627 | 2.08 | 0.00e+0 |

The elastic living runs were still moving at the budget limit. These results
describe finite relaxation. The equilibrium readout only minimizes contact
strengths conditional on a final geometry.

### Archive

[Source protocol](protocol.md) and machinery locked locally at
`41bc048c186f3d3769f9b0aaad375ad704fc28b3`. Both clean runs used Python 3.11.2,
NumPy 2.3.5, SciPy 1.17.0 and Apple clang 17.0.0. All four primary artifacts
and their sidecars replayed byte for byte. [Scores](scores.json) recomputed
exactly. The [independent checker](../../../Tools/check_elastic_results.py)
agreed on the main geometry, angular, rank, Z and selection readouts within
1e−8. The separate descriptive analysis also reproduced byte for byte.

The [prediction archive](predictions.json.gz) preserves starting phase, endpoint
coordinates, opening deviations, final orientations, costs and traces for every
trial. Trace begins at initial energy and repeats the three post-substep energies,
number of turns and number of bend proposals. SHA-256 values follow.

| Artifact | Digest |
| --- | --- |
| Pre-run bundle, 65 inputs | `d47009db3bd081769a369c572938f38f8b7c96ea67df55d12bbb372c0dafe1b0` |
| ElasticBend.lean | `03dba51b3d568bba5b3e555900b7daf4307dbcde9d5c289d457ac8e2c111735b` |
| springs.json | `90a0a208a84b81ce4c890bd916b4ab092cf6914c78cf0f834f8b61c6e3f5df8e` |
| torsions.json.gz | `2d33e40aa8a7273c1647c594a3abbe88827e6e0b86df8581e90ce36791329e44` |
| predictions.json.gz | `e17b5ce786a1523825f5dd2bf69d074b83084fed03473cd9eb2cfd4d1bb26c19` |
| scores.json | `4c45c0a615a212c60d5f0cc98b5fd06173872de2bc8c07869e5efe7dee11b903` |
| descriptive.json, post-run | `b42298a74c5ea00ccb7bc6796c15cf561f77c972f2621f1bdea2f27613002515` |

### Reproduction

Use the recorded environment and an empty ignored output directory. The default
verification regrades the checked-in trials. A byte replay also needs the exact
source commit in the prediction header. Running at a later HEAD changes the header.

```sh
set -e
a=docs/audits/elastic-backbone
d="$PWD/.lake/verification/elastic-reproduction"
mkdir -p "$d/Tools"
export TMPDIR="$d" PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
lake env lean -DwarningAsError=true -o "$d/Tools/RotorBondStep.olean" Tools/RotorBondStep.lean
lake env sh -c 'LEAN_PATH="$1:$LEAN_PATH" lean -DwarningAsError=true Tools/ElasticBend.lean' sh "$d"
python3 Tools/test_elastic_relax.py -v
python3 Tools/bend_study.py --verify "$a"
python3 Tools/bend_diagnostics.py "$a" > "$d/descriptive.json"
cmp "$a/descriptive.json" "$d/descriptive.json"
(cd "$a" && shasum -a 256 -c *.sha256)
./foundationctl check --strict
```

For fresh runs from a clean checkout of the source lock, keep the same environment.
Here `d` is the ignored directory above. Both output subdirectories must be new.

```sh
python3 -u Tools/bend_study.py --out "$d/first" --workers 3
python3 -u Tools/bend_study.py --out "$d/replay" --workers 3
for f in springs.json torsions.json.gz predictions.json.gz scores.json
do
  cmp "$d/first/$f" "$d/replay/$f"
  cmp "$d/first/$f.sha256" "$d/replay/$f.sha256"
done
```
