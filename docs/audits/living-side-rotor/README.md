---
doc_id: foundation-living-side-rotor-001
version: 1.0.0
last_updated: 2026-12-16
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-living-side-rotor-protocol-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, geometry, contact-relaxation, LP100]
last_sync: 2026-12-16
sync_notes: Local mathematical and fixed-panel diagnostic. No registry or search changes.
---

# Can neighboring contacts guide a side chain into place?

## Story Emerging from the Data

We asked whether letting the outer part of a side chain turn would help it find
its observed shape and help us recognize the right fold. The result was mixed.
The bend helped when we supplied the measured backbone. The benefit vanished
when we rebuilt that backbone from its recorded twists. The scoring rule still
couldn't reliably pick the closest fold.

The most useful clue came from letting side chains avoid overlaps with no
added attraction between them. On the measured backbones this gave the best
predictions. Letting attractions adjust relieved some of the crowding caused
by keeping them strong, but even a simple average over possible bends captured
almost as much shape as the adjusting contacts. The energy can fall while the
predicted shape gets worse.

Waiting for the remaining contacts to settle changed many individual
orientations without changing which backbones we picked. The next
test should hold the twists and scoring rule fixed and
restore measured bond lengths, bond angles and oxygen positions separately.
That would help locate which changes in the surrounding space disturb the
prediction.

## Technical Details & Receipts

### What was fixed before prediction

The [primary protocol](protocol.md) uses the exact earlier
[216 endpoint records](../centered-contact/panel.json) in their original order.
This is a fixed-panel diagnostic on a known cohort. No new fold search was performed.
The 72 blind endpoints and 144 reference-started kink endpoints are separate.
For each target an additional reference built from measured backbone torsions
uses the same LP099 reconstruction as the candidates. It can be ranked, never
selected. The direct side-chain test uses measured backbones separately.

The [input path](../../../Tools/rotor_panel.py) discards side-chain atoms
before parsing coordinates and strips scores, generator labels and reference
errors from predictor inputs. It accepts backbone atoms N, Cα, C and O or
sequence and torsions. The [driver](../../../Tools/living_side_rotor.py)
writes and hashes predictions before [grading](../../../Tools/rotor_grade.py)
reads the measured side-chain tensors. Archived targets and earlier aggregate
results were known. No fitted parameters, network, alignment search or native
contact rewards enter the comparison.

The [model](../../../Tools/side_rotor.py) has a single coarse χ₁-like angle on
a tetrahedral cone for each eligible hydrophobic side chain. It uses LP096
form-factor fractions and LP099 lengths. The model supplies the bend, site
radii, distance response and cooperative boost. It does not derive these from
electron dynamics. Alanine has no distal rotor. Proline ring closure and further
internal angles are absent. The original non-hydrophobic terms are shared.

Each rotating arm has 3 starts, 12 angles and 32 alternating sweeps per start.
Among these arms, only the living one updates the hydrophobic strengths after each sweep.
The high frozen and zero-attraction arms keep the same angular and steric rules.
The straight living control updates its couplings with the same site sterics
and no rotation. The earlier straight and spherical controls retain their
original steric scores. Both historical energy scores agree to 1e−8.

### Primary angular recovery

Reduction in squared error relative to the spherical prediction, pooled by
target tensor power at 0.3 Å⁻¹. A negative result is worse than the sphere.
These percentages are not fractions of correctly assigned torsions. Grading
uses the same 71 local sites in six measured structures and their rebuilt
versions. Endpoint columns count each occurrence of a site on each candidate.
Straight living has the same angular prediction as straight.

| Prediction | Measured | Rebuilt | Blind | Kink |
| --- | ---: | ---: | ---: | ---: |
| Sphere | 0.00% | 0.00% | 0.00% | 0.00% |
| Straight | -18.79% | -18.79% | -17.90% | -21.88% |
| Angle average | +4.25% | +4.25% | +3.79% | +5.09% |
| Repulsion only | +10.58% | +4.90% | -2.53% | +1.92% |
| Frozen high | +1.44% | -2.07% | -1.31% | -1.30% |
| Living | +4.52% | -1.77% | -0.17% | -0.17% |
| Best grid angle (answer used) | +27.70% | +27.70% | +28.15% | +27.45% |

The earlier [free-axis ceiling](../centered-contact/README.md) of 88.44% fitted
both direction and signed amplitude to each answer. The restricted grid gets
27.70% with the best angle chosen from the answer. Living recovers 5.11% of
the former ceiling and 16.32% of the latter on the measured backbones.
The uniform tensor average is just 0.27 percentage points behind living.
Neither ceiling is a predictor.

| Target | Living | Repulsion only | Living after rebuild |
| --- | ---: | ---: | ---: |
| 1CRN | -6.31% | +4.28% | -5.07% |
| 1FSD | -8.38% | +19.55% | +5.16% |
| 1L2Y | +5.78% | -2.23% | +4.19% |
| 1LE1 | +16.87% | +15.97% | -4.63% |
| 1PGB | +9.41% | +12.92% | -5.51% |
| 1VII | +7.62% | +13.06% | +1.66% |

### Recognition, ranking and strain

The table reports ranks out of 25, reference-minus-mean Z using population
standard deviation, and the percentage of candidate pairs where lower energy
agrees with lower Cα RMSD. Lower rank and Z are better. Selection minimizes
energy over the 24 candidates only. Clash, amide and strain are model costs.
Strain is the signed sum of the amide and torsion terms. Rotating a side chain
cannot change backbone strain on a fixed endpoint. Differences below arise
through the choice of endpoint.

| Target | Scoring rule | Rank | Z | Agreement | Median clash | Pick RMSD (Å) | Pick clash | Strain | Amide |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | Sphere | 1 | -0.99 | 30.4% | 0.62 | 7.88 | 0.60 | 5.74 | 2.22 |
| 1VII | Straight | 1 | -1.01 | 29.3% | 0.62 | 10.13 | 0.17 | -4.94 | 0.10 |
| 1VII | Straight living | 1 | -1.01 | 29.7% | 0.79 | 10.13 | 0.36 | -4.94 | 0.10 |
| 1VII | Frozen high | 25 | 1.71 | 54.3% | 2.54 | 8.43 | 55.04 | 84.47 | 38.14 |
| 1VII | Repulsion only | 1 | -1.09 | 27.5% | 0.26 | 10.13 | 0.03 | -4.94 | 0.10 |
| 1VII | Living | 2 | -0.98 | 26.8% | 1.50 | 10.13 | 0.78 | -4.94 | 0.10 |
| 1CRN | Sphere | 1 | -0.96 | 27.5% | 0.90 | 11.03 | 0.44 | 4.15 | 0.61 |
| 1CRN | Straight | 1 | -0.97 | 26.4% | 0.90 | 11.03 | 0.44 | 4.15 | 0.61 |
| 1CRN | Straight living | 1 | -0.96 | 26.1% | 1.05 | 11.03 | 0.66 | 4.15 | 0.61 |
| 1CRN | Frozen high | 14 | 0.54 | 76.1% | 2.13 | 9.35 | 117.39 | 148.84 | 98.04 |
| 1CRN | Repulsion only | 1 | -1.04 | 23.9% | 0.53 | 11.03 | 0.30 | 4.15 | 0.61 |
| 1CRN | Living | 1 | -1.05 | 26.4% | 1.22 | 11.03 | 0.88 | 4.15 | 0.61 |
| 1PGB | Sphere | 12 | -0.57 | 34.1% | 0.66 | 12.60 | 0.27 | 4.30 | 0.98 |
| 1PGB | Straight | 12 | -0.57 | 33.7% | 0.66 | 12.60 | 0.27 | 4.30 | 0.98 |
| 1PGB | Straight living | 12 | -0.56 | 34.4% | 0.69 | 12.60 | 0.40 | 4.30 | 0.98 |
| 1PGB | Frozen high | 8 | -0.56 | 57.2% | 1.62 | 8.96 | 67.30 | 112.14 | 60.54 |
| 1PGB | Repulsion only | 10 | -0.64 | 34.4% | 0.43 | 12.60 | 0.12 | 4.30 | 0.98 |
| 1PGB | Living | 9 | -0.66 | 34.8% | 0.96 | 12.60 | 2.17 | 4.30 | 0.98 |

Living picked the same three backbones as the earlier straight axis. Against
the sphere, one pick worsened and two tied. The frozen-high arm selected lower
RMSD than living on all three, but incurred much larger clash and amide costs.
Living reduced median crowding compared with frozen high and exceeded the
sphere on all three. Its selected backbone strain tied or improved over the
sphere. Neither crowding nor recognition met the joint requirements.

### Reference-started recovery

All errors are Cα RMSD in Å. The reference rank is out of 37. The best
available column uses the answer for diagnosis only.

| Target | Starting error | Best available | Sphere | Frozen high | Living | Living rank | Living Z |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1LE1 | 2.68 | 1.56 | 4.83 | 4.83 | 4.83 | 35 | 2.28 |
| 1L2Y | 4.62 | 3.43 | 4.31 | 5.42 | 4.31 | 12 | -0.53 |
| 1FSD | 6.03 | 4.65 | 10.21 | 6.94 | 6.63 | 22 | -0.37 |
| 1VII | 4.07 | 6.36 | 8.29 | 7.65 | 8.29 | 2 | -0.91 |

No living pick improved on its starting kink by more than 0.5 Å. On 1VII
even the best available endpoint was worse than the start. No rescoring
of this bank could have met the full kink gate. G08 remains open.

### Locked decisions

Only 1 of 9 primary gates passed. No significance tests were specified.
Repeated sites, endpoints and shared candidate pairs are dependent.

| Gate | Result | Deciding observation |
| --- | --- | --- |
| Angular | Pass | Living beats the sphere, straight and fixed-high arms on measured backbones. |
| Neighbors | Fail | Repulsion alone beats living. |
| Transfer | Fail | Both endpoint pools fall below the sphere. |
| Recognition | Fail | 1VII and 1PGB references miss first place. |
| Kink recognition | Fail | No living reference ranks first. |
| Ranking | Fail | Frozen high has higher pair agreement on all blind targets. |
| Crowding | Fail | All blind medians exceed the sphere. |
| Selection | Fail | No blind pick beats both controls in RMSD. |
| Kink selection | Fail | No target clears the required improvement. |

### Does full settling change this result?

The primary run still had turns on the final sweep for 9 of 216 selected
living candidates. The median maximum absolute coupling drift was 0.01287
and the largest was 0.10021. We then locked a separate
[sensitivity protocol](tail.md). Its results leave every primary decision intact.

The [continuation](../../../Tools/rotor_tail.py) reproduced the primary
prefix exactly and retained all starts. With angles fixed, each coupling
approaches a limit monotonically. For each possible single turn we give
each contact its most favorable contribution over the remaining interval.
If this still cannot justify any turn, the angles are stable under this
update rule. We also checked a sweep at the numerical limit. An earlier
turn in the last recorded sweep is compatible with passing this test at
its end. The interval argument uses exact reals. The numerical checks
use floating point with a safety margin, without certified rounding.

All 684 rotating living trials met the bound. Of those, 366 needed more
than 32 sweeps. The maximum was 1,065 against a cap of 2,048. There were
777 further accepted turns across starts. The lowest-energy start changed
in 51 of 228 groups. Selected local angle vectors changed on 107 of 216
endpoints, 3 of 6 measured backbones and 2 of 6 rebuilt references.
In total 319 out of 2,590 selected site occurrences changed grid angle.

| Living recovery | Measured | Rebuilt | Blind | Kink |
| --- | ---: | ---: | ---: | ---: |
| Primary cutoff | +4.52% | −1.77% | −0.17% | −0.17% |
| After settling | +4.23% | −1.87% | −0.45% | +0.12% |

The settled measured value falls just below the angle average of 4.25%.
On the measured backbones the settled result recovers 4.78% of the earlier
free-axis ceiling. All seven living picks and the three blind reference
ranks stayed the same. The 1L2Y kink reference slipped from rank 12 to 13.
The three blind median clash scores fell to 1.396, 1.169 and 0.946 in the
order shown above. Each still exceeds the sphere.

Rebuilding from the measured torsions changed the selected living angle
at 49 of 71 sites at the primary cutoff and 50 after settling. Repulsion
alone changed 37 and high frozen attraction changed 41. These are changes
in a discrete prediction, not counts of wrong rotamers. The comparison
changes several aspects of backbone construction together and does not
identify which one caused the loss. The [paired readout](../../../Tools/compare_rotor_settling.py)
uses only saved predictions.

### Formal scope and checks

- [RotorCone](../../../Tools/RotorCone.lean) proves the unit direction,
  separation from collinear extensions, covariance under transported
  rotations and translations, and pair-distance invariance. This assumes
  an orthonormal local triad. The code constructs it from backbone atoms.
- [RotorBondStep](../../../Tools/RotorBondStep.lean) uses
  `CliffordMotherPrimitive` and the aligned `CliffordCLR` U(1) law.
  For alignments in [0,1] a strength in (0,3] stays there. At fixed
  geometry the unit step reduces the edge potential by at least
  $5(\Delta K)^2/6$ before weighting.
- [RotorSweep](../../../Tools/RotorSweep.lean) proves deterministic finite
  evolution and nonincrease of total energy including the supplied steric
  term. The same scalar tables give the same history. The finite model
  concerns positive-weight edges. Unused array slots are inert.
- [RotorLimit](../../../Tools/RotorLimit.lean) proves monotone convergence
  from a positive start at fixed alignment, including the threshold.
  [RotorMargin](../../../Tools/RotorMargin.lean) bounds the improvement
  of a turn over all bracketed future log coefficients. These results
  do not prove global optimality, convergence for continuously changing
  geometry, or correctness of the chemistry.

All 27 printed axiom checks across the five files passed with warnings
treated as errors. Only `propext`, `Classical.choice` and `Quot.sound`
occurred. These files are standalone checks under `Tools`. The registered
program remains unchanged. The strict project check passed with 3,351
registered nodes. All five [synthetic tests](../../../Tools/test_side_rotor.py)
passed. Cold review found no scientific blocker in the primary design or
the subsequent stopping check. The latter review covered the interval
rule and implementation. The scalar convergence proof was checked by Lean.

### Reproduction and receipts

Both stages were run twice at their respective clean commits. Predictions,
scores and SHA-256 sidecars matched byte for byte. The
[independent readout](../../../Tools/check_rotor_readout.py) recomputed
angular scores in global coordinates, ranks, pair agreements, selections,
crowding and all decisions without importing the rotor code. All four
angular summaries, seven panels and nine gates agreed for both stages.

| Item | Commit or SHA-256 |
| --- | --- |
| Primary source | `7fd1d498a4e841f381e66dd0de28d2b280b402ee` |
| Primary input bundle | `6b33f3d23b8f8b1053c8d9349b3dc4de2db7a5926a3a43d4073eef1ca805e846` |
| [Primary predictions](predictions.json) | `081f96e5d607a9e766bdc04a4bbcfe566427076757d66e9528866a98049dce27` |
| [Primary scores](scores.json) | `10dcd26d8cee7c31e041b8030bd33d42ccef7188a67aa69904303fdc43b801db` |
| Continuation source | `4490758535ed81bea7aaf3ef6125dfa624af2f32` |
| Continuation input bundle | `a81173bada41923598f1a0ec49d04b0e78bb5cf7d19882e9b37e374d3d26c633` |
| [Continuation predictions](continuation/predictions.json) | `f7c8de236bcfd33398cb0a51c3abe67d95776725261f1077777702bba9bdd23f` |
| [Continuation scores](continuation/scores.json) | `f4da59a154a0b0fb1d77af7810432baf5655525c80726049442602ef8d0a9e3f` |

Use Python 3.11.2 with NumPy 2.3.5 and SciPy 1.17.0. Run from the worktree root.

```sh
set -e
a=docs/audits/living-side-rotor
d=$(mktemp -d)
mkdir -p "$d/Tools"
lake env lean -DwarningAsError=true -o "$d/Tools/RotorBondStep.olean" Tools/RotorBondStep.lean
for f in RotorSweep RotorLimit RotorMargin RotorCone
do
  lake env sh -c 'LEAN_PATH="$1:$LEAN_PATH" lean -DwarningAsError=true "Tools/$2.lean"' sh "$d" "$f"
done
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 Tools/test_side_rotor.py
python3 Tools/living_side_rotor.py --verify "$a"
python3 Tools/check_rotor_readout.py "$a"
python3 Tools/rotor_tail.py --verify "$a/continuation"
python3 Tools/check_rotor_readout.py "$a/continuation"
python3 Tools/compare_rotor_settling.py
./foundationctl check --strict
```

For a fresh numerical replay, use the corresponding clean source commit
and pass `--out` with a new output directory outside the checkout to
`Tools/living_side_rotor.py` or `Tools/rotor_tail.py`. The recorded commit
is part of each prediction file, so byte comparison requires the matching
source commit. The continuation reads the committed primary predictions.
