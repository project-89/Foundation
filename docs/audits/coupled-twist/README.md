---
doc_id: foundation-coupled-twist-001
version: 1.0.0
last_updated: 2026-12-16
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-coupled-twist-protocol-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, geometry, LP100, selection]
last_sync: 2026-12-16
sync_notes: Local fixed-archive comparison and mechanical proof. No registry changes.
---

# What happens when the backbone can turn?

We asked whether a crowded but promising structure could release strain without
losing its overall shape, and whether that would help the model choose the
closest structure without seeing the answer.

**The movement helped. The selection test failed.** The strained examples we
flagged earlier could untwist and make room without much movement of the whole
chain. Some nearby groups still moved appreciably. The closest starting shape
in one case was already comfortable, and letting it turn made its local costs
slightly worse.

The score recognized every reference when we supplied its twists. Left to choose
among the blind candidates, it kept favoring shapes from the same source. In the
one case where it changed its choice relative to the earlier bend model, it chose
a worse shape. Letting attractions adjust as the chain moved gave no consistent
advantage over holding them fixed.

Part of the strain came from a different twist that stayed locked. Even taking
its penalty out of the final arithmetic left every winner unchanged. The next
test should let that twist relax physically under the same movement limits and
check whether a longer settling period helps. Keep a separate test for
already comfortable candidates. Their ranking can go wrong even when the strain
penalty is small.

## Technical Details & Receipts

### What was blind

The [preregistration](protocol.md) fixes 72 blind candidates across three
targets and 144 reference-started kink candidates across four. These are
the same historical endpoints as the [bend study](../elastic-backbone/README.md).
This is a paired relaxation and scoring experiment on a known archive.
It does not generate new folds or test unseen proteins.

The clean [runner](../../../Tools/twist_study.py) loaded a [candidate-only
packet](input.json.gz) with sequence, torsions and shared stiffnesses. It
hashed [all candidate trials](candidates.json.gz), then sealed [the choices](selections.json)
of starts, complete ranks and per-generator winners. Only then did it open
the old torsion archive and run [the rebuilt probes](probes.json.gz) using
the same algorithm in a separate process. Measured coordinates entered at
grading after both hashes. A probe was never a possible selection. Each
probe starts with measured backbone twists and ideal lengths and openings.

Six arms × 222 structures × 3 starts gave 3,996 trials of 32 sweeps each.
The chemistry throughout was the earlier mismatch-free model. Rigid and
Bend reproduce its old free_rigid and free_elastic arms. Damped bend uses
the new penalty on spatial movement in the step calculation while locking
φ and ψ. It isolates that change from actual twist freedom. Frozen high
and Frozen local use the same coupled step as Living with all strengths
fixed at a shared high value or at their per-edge initial optima. Living
updates the strengths at every sweep. The shared budget is in sweeps
and starting states. Computation time per sweep can differ.

### Strain release on fixed candidate identities

**The prior-nearest test passed on all targets. The initial-nearest test
failed on 1VII.** Geometric grading after the prior matched bend run identified IDs
19, 20, 20 as closest, independent of which candidates won by energy. Before any motion the nearest IDs are 15, 20, 20. The small difference
on 1VII (6.43163 versus 6.43549 Å) changes which example is being tested.
Both sets were specified before grading. Neither enters selection.

The table includes both 1VII cases and the shared cases on the other targets.
Indices start at zero in each bank. The input row uses the starting side-chain
phase selected by Living. Each other row uses its own lowest-energy start.
φψ is the LP099 Ramachandran cost. ω is the amide cost, constant for a given
candidate. Clash is the weighted soft overlap cost. Cα error and distant O
error are measured against the experimental structure, while motion is
relative to the candidate's own initial geometry. Distances are in Å.
Cα uses a proper rigid fit. O uses the central residue frame and fixed distant
pair support from the measured structure, only after selection.

| Target | ID | Rule | φψ | ω | Clash | Cα error | Far O error | Cα motion | Far O motion |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | 19 | Input | 44.977 | 71.803 | 55.064 | 6.435 | 8.518 | 0 | 0 |
|  |  | Rigid | 44.977 | 71.803 | 43.460 | 6.435 | 8.518 | 0.000 | 0.000 |
|  |  | Bend | 44.977 | 71.803 | 31.657 | 6.383 | 8.489 | 0.267 | 0.282 |
|  |  | Damped bend | 44.977 | 71.803 | 29.149 | 6.399 | 8.536 | 0.228 | 0.347 |
|  |  | Frozen high | 44.198 | 71.803 | 39.207 | 6.457 | 8.463 | 0.160 | 0.848 |
|  |  | Frozen local | 39.309 | 71.803 | 17.367 | 6.465 | 8.644 | 0.320 | 1.303 |
|  |  | Living | 41.713 | 71.803 | 20.036 | 6.458 | 8.499 | 0.276 | 1.001 |
| 1VII | 15 | Input | −6.703 | 0.115 | 0.216 | 6.432 | 11.152 | 0 | 0 |
|  |  | Rigid | −6.703 | 0.115 | 0.986 | 6.432 | 11.152 | 0.000 | 0.000 |
|  |  | Bend | −6.703 | 0.115 | 1.246 | 6.499 | 11.451 | 0.886 | 1.276 |
|  |  | Damped bend | −6.703 | 0.115 | 0.658 | 6.450 | 11.170 | 0.165 | 0.176 |
|  |  | Frozen high | −4.383 | 0.115 | 2.267 | 6.418 | 11.149 | 0.569 | 1.574 |
|  |  | Frozen local | −7.179 | 0.115 | 0.298 | 6.421 | 11.190 | 0.114 | 0.622 |
|  |  | Living | −6.650 | 0.115 | 0.520 | 6.418 | 11.090 | 0.183 | 0.786 |
| 1CRN | 20 | Input | 76.025 | 118.832 | 79.378 | 8.093 | 10.054 | 0 | 0 |
|  |  | Rigid | 76.025 | 118.832 | 60.287 | 8.093 | 10.054 | 0.000 | 0.000 |
|  |  | Bend | 76.025 | 118.832 | 29.862 | 7.969 | 10.449 | 0.599 | 0.943 |
|  |  | Damped bend | 76.025 | 118.832 | 27.247 | 7.983 | 10.339 | 0.467 | 0.826 |
|  |  | Frozen high | 53.000 | 118.832 | 71.522 | 8.048 | 10.079 | 0.367 | 1.787 |
|  |  | Frozen local | 40.624 | 118.832 | 24.338 | 8.030 | 10.368 | 0.461 | 1.322 |
|  |  | Living | 41.064 | 118.832 | 26.835 | 8.031 | 10.346 | 0.423 | 1.219 |
| 1PGB | 20 | Input | 51.598 | 60.540 | 83.785 | 8.963 | 10.155 | 0 | 0 |
|  |  | Rigid | 51.598 | 60.540 | 47.099 | 8.963 | 10.155 | 0.000 | 0.000 |
|  |  | Bend | 51.598 | 60.540 | 22.067 | 9.081 | 10.408 | 0.694 | 0.894 |
|  |  | Damped bend | 51.598 | 60.540 | 22.558 | 9.039 | 10.388 | 0.504 | 0.698 |
|  |  | Frozen high | 46.309 | 60.540 | 51.145 | 8.974 | 10.104 | 0.267 | 1.458 |
|  |  | Frozen local | 41.412 | 60.540 | 15.612 | 8.998 | 10.303 | 0.364 | 1.443 |
|  |  | Living | 41.634 | 60.540 | 18.308 | 8.979 | 10.218 | 0.347 | 1.233 |

For the three previously strained examples, Living reduced the movable
torsion cost and overlap from their own starts. The changes in Cα error
were +0.022, −0.062 and +0.016 Å. Distant O error changed by −0.019,
+0.292 and +0.063 Å. These satisfy the preset tolerances (+0.5 and +1 Å).
Distant O **motion** was 1.001–1.233 Å, so preserving a global fit did
not freeze the local environment. The Frozen local control achieved lower
clash than Living in all three examples. At the other 1VII starting point,
ID 15, the φψ cost rose by 0.053 and overlap rose by 0.304. Its geometric
errors decreased slightly. The conjunction still fails.

### Blind choices and reference recognition

Use the same terminal equilibrium contact readout **eq** for all arms.
It evaluates each relaxed geometry at the optimum contact strengths, including
the frozen controls, without changing trajectories. Each arm selects its own
start first. Lower scores win. “Best” is the smallest final Cα RMSD among the
24 candidates. Regret is selected minus best. Within and Across measure the
fraction of candidate pairs ordered correctly by final RMSD within one original
generator and across generators respectively (84 and 192 comparisons).
“All” includes both. “Nearest picks” counts the generators where that
generator's own winner was its closest candidate. Probe rank is out of 25.
Lower Z means a larger separation in the favorable direction relative to
the candidate mean, scaled by the population standard deviation.

| Target | Rule | Pick | RMSD | Best | Regret | Within | Across | All | Nearest picks | Probe | Z |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | Rigid | 13 base | 10.128 | 6.432 | 3.697 | 38.1% | 21.9% | 26.8% | 0/3 | 1 | −1.039 |
| 1VII | Bend | 13 base | 10.205 | 6.383 | 3.823 | 33.3% | 21.9% | 25.4% | 0/3 | 1 | −1.262 |
| 1VII | Damped bend | 13 base | 10.085 | 6.399 | 3.686 | 40.5% | 22.4% | 27.9% | 0/3 | 1 | −1.249 |
| 1VII | Frozen high | 10 base | 8.356 | 6.418 | 1.937 | 40.5% | 26.0% | 30.4% | 0/3 | 1 | −1.556 |
| 1VII | Frozen local | 10 base | 8.438 | 6.421 | 2.018 | 40.5% | 23.4% | 28.6% | 0/3 | 1 | −1.773 |
| 1VII | Living | 13 base | 10.109 | 6.418 | 3.691 | 35.7% | 24.5% | 27.9% | 0/3 | 1 | −1.577 |
| 1CRN | Rigid | 11 base | 11.033 | 8.093 | 2.940 | 48.8% | 17.2% | 26.8% | 0/3 | 1 | −1.033 |
| 1CRN | Bend | 9 base | 9.138 | 7.969 | 1.169 | 59.5% | 19.3% | 31.5% | 1/3 | 1 | −1.499 |
| 1CRN | Damped bend | 10 base | 10.346 | 7.983 | 2.363 | 57.1% | 19.3% | 30.8% | 0/3 | 1 | −1.437 |
| 1CRN | Frozen high | 9 base | 9.174 | 8.048 | 1.126 | 56.0% | 18.2% | 29.7% | 1/3 | 1 | −1.309 |
| 1CRN | Frozen local | 11 base | 11.042 | 8.030 | 3.012 | 56.0% | 19.8% | 30.8% | 0/3 | 1 | −1.564 |
| 1CRN | Living | 11 base | 11.023 | 8.031 | 2.992 | 58.3% | 19.3% | 31.2% | 0/3 | 1 | −1.627 |
| 1PGB | Rigid | 15 base | 12.601 | 8.963 | 3.638 | 45.2% | 32.8% | 36.6% | 0/3 | 11 | −0.643 |
| 1PGB | Bend | 15 base | 12.573 | 9.081 | 3.492 | 46.4% | 34.4% | 38.0% | 0/3 | 1 | −2.416 |
| 1PGB | Damped bend | 15 base | 12.627 | 9.039 | 3.588 | 45.2% | 32.8% | 36.6% | 0/3 | 1 | −2.074 |
| 1PGB | Frozen high | 15 base | 12.581 | 8.974 | 3.607 | 45.2% | 33.3% | 37.0% | 0/3 | 1 | −1.986 |
| 1PGB | Frozen local | 15 base | 12.611 | 8.998 | 3.614 | 38.1% | 31.8% | 33.7% | 0/3 | 1 | −2.070 |
| 1PGB | Living | 15 base | 12.592 | 8.979 | 3.613 | 44.0% | 31.8% | 35.5% | 0/3 | 1 | −1.875 |

**First-place recognition survived on every blind target.** The original
bend, damped bend and both frozen coupled controls also achieved this result.
The Living selection was the 24th, 20th and 19th closest structure out of 24.
Its final nearest candidates were ranked 6th, 23rd and 20th by energy.
Same-generator ordering was 30/84, 49/84 and 37/84. Cross-generator ordering
was 47/192, 37/192 and 61/192. Living missed the nearest member in all nine
within-generator picks. These nested comparisons are descriptive.

**No clean advantage over the frozen schedules.** Living beat rigid on the
selected RMSD and the relative Z test across all targets. The rigid and
Living winners were identical in every panel. The difference reflects
relaxation. Against each of the other controls the strict across-target
tests of selected RMSD, choice, same-generator ordering, cross-generator
ordering and relative Z all failed. The composite living-separation gate
therefore failed.

#### Did the winner change, or just its geometry?

Positive numbers favor Living. Choice evaluates both winner identities after
the Living relaxation. Motion evaluates the control winner under the control
and under Living, including any change in selected side-chain start.
Choice plus motion gives the total gain in selected RMSD. Input gain uses
the two winner identities at their unrelaxed backbone coordinates. Group
wins and losses compare the unrelaxed RMSD of each generator-specific pick.

| Target | Control | Change | Choice | Motion | Total | Input gain | Group wins / losses |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | Rigid | No | 0.000 | 0.019 | 0.019 | 0.000 | 0 / 1 |
| 1VII | Bend | No | 0.000 | 0.096 | 0.096 | 0.000 | 0 / 1 |
| 1VII | Damped bend | No | 0.000 | −0.025 | −0.025 | 0.000 | 0 / 1 |
| 1VII | Frozen high | Yes | −1.683 | −0.071 | −1.754 | −1.655 | 0 / 3 |
| 1VII | Frozen local | Yes | −1.683 | 0.012 | −1.671 | −1.655 | 0 / 2 |
| 1CRN | Rigid | No | 0.000 | 0.010 | 0.010 | 0.000 | 0 / 0 |
| 1CRN | Bend | Yes | −1.844 | −0.041 | −1.885 | −1.815 | 0 / 1 |
| 1CRN | Damped bend | Yes | −0.659 | −0.018 | −0.677 | −0.668 | 0 / 1 |
| 1CRN | Frozen high | Yes | −1.844 | −0.005 | −1.849 | −1.815 | 1 / 1 |
| 1CRN | Frozen local | No | 0.000 | 0.019 | 0.019 | 0.000 | 0 / 0 |
| 1PGB | Rigid | No | 0.000 | 0.009 | 0.009 | 0.000 | 0 / 1 |
| 1PGB | Bend | No | 0.000 | −0.018 | −0.018 | 0.000 | 1 / 0 |
| 1PGB | Damped bend | No | 0.000 | 0.036 | 0.036 | 0.000 | 0 / 1 |
| 1PGB | Frozen high | No | 0.000 | −0.011 | −0.011 | 0.000 | 0 / 1 |
| 1PGB | Frozen local | No | 0.000 | 0.020 | 0.020 | 0.000 | 0 / 0 |

Relative to Bend, Living switched only the 1CRN winner. Choice accounted
for 1.844 Å of the 1.885 Å worsening. The other two differences came entirely
from changing the geometry or selected start. Against Damped bend, which
matches the new numerical step, the only switch was again on 1CRN and also
went in the wrong direction. Every blind winner in the primary table came
from Base, irrespective of relaxation arm.

#### Breakdown by original generator

Each group has eight endpoints. The names multi, base and frozen_hi describe
the historical generator, distinct from the current contact schedule.
“Correct” uses the 28 within-group candidate pairs. The archive also records
the initial-distance ordering under each final score.

| Target | Generator | Rule | Pick | RMSD | Closest | Correct | Median φψ | Median ω | Median clash |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | multi | Bend | 2 | 7.900 | 7.537 | 46.4% | 12.666 | 2.649 | 1.170 |
| 1VII | multi | Damped bend | 2 | 7.879 | 7.602 | 53.6% | 12.666 | 2.649 | 0.969 |
| 1VII | multi | Living | 6 | 9.418 | 7.525 | 42.9% | 3.072 | 2.649 | 0.889 |
| 1VII | base | Bend | 13 | 10.205 | 6.499 | 42.9% | −2.882 | 0.126 | 2.021 |
| 1VII | base | Damped bend | 13 | 10.085 | 6.450 | 53.6% | −2.882 | 0.126 | 1.332 |
| 1VII | base | Living | 13 | 10.109 | 6.418 | 42.9% | −3.891 | 0.126 | 1.380 |
| 1VII | frozen_hi | Bend | 16 | 8.736 | 6.383 | 10.7% | 43.155 | 48.715 | 19.372 |
| 1VII | frozen_hi | Damped bend | 16 | 8.723 | 6.399 | 14.3% | 43.155 | 48.715 | 19.274 |
| 1VII | frozen_hi | Living | 16 | 8.647 | 6.458 | 21.4% | 37.469 | 48.715 | 18.987 |
| 1CRN | multi | Bend | 0 | 10.628 | 9.354 | 39.3% | 12.700 | 4.555 | 1.401 |
| 1CRN | multi | Damped bend | 0 | 10.760 | 9.359 | 39.3% | 12.700 | 4.555 | 0.883 |
| 1CRN | multi | Living | 0 | 10.682 | 9.385 | 39.3% | 5.333 | 4.555 | 0.899 |
| 1CRN | base | Bend | 9 | 9.138 | 9.138 | 82.1% | 4.953 | 0.638 | 1.466 |
| 1CRN | base | Damped bend | 10 | 10.346 | 9.188 | 75.0% | 4.953 | 0.638 | 1.128 |
| 1CRN | base | Living | 11 | 11.023 | 9.179 | 78.6% | 1.346 | 0.638 | 0.785 |
| 1CRN | frozen_hi | Bend | 17 | 8.457 | 7.969 | 57.1% | 68.425 | 79.149 | 44.723 |
| 1CRN | frozen_hi | Damped bend | 17 | 8.536 | 7.983 | 57.1% | 68.425 | 79.149 | 46.894 |
| 1CRN | frozen_hi | Living | 17 | 8.636 | 8.031 | 57.1% | 41.117 | 79.149 | 41.567 |
| 1PGB | multi | Bend | 0 | 13.156 | 10.423 | 28.6% | 22.351 | 8.044 | 0.923 |
| 1PGB | multi | Damped bend | 7 | 11.481 | 10.195 | 35.7% | 22.351 | 8.044 | 0.665 |
| 1PGB | multi | Living | 6 | 13.117 | 10.121 | 28.6% | 0.070 | 8.044 | 0.524 |
| 1PGB | base | Bend | 15 | 12.573 | 9.791 | 46.4% | 5.720 | 1.263 | 0.960 |
| 1PGB | base | Damped bend | 15 | 12.627 | 9.829 | 39.3% | 5.720 | 1.263 | 0.448 |
| 1PGB | base | Living | 15 | 12.592 | 9.775 | 42.9% | −3.273 | 1.263 | 0.463 |
| 1PGB | frozen_hi | Bend | 22 | 11.893 | 9.081 | 64.3% | 57.690 | 60.708 | 19.554 |
| 1PGB | frozen_hi | Damped bend | 22 | 11.824 | 9.039 | 60.7% | 57.690 | 60.708 | 18.126 |
| 1PGB | frozen_hi | Living | 22 | 11.855 | 8.979 | 60.7% | 44.891 | 60.708 | 12.651 |

#### Historical readout check

The separate **matched** readout uses the prior terminal side-contact
schedule. First-place recognition persisted on all three targets with
coupled motion. All 1,332 starts of the original rigid and bend arms
reproduced the previous choices of phase, coordinates and both costs
exactly. Results for every control are in [scores.json](scores.json).

| Target | Rule | Pick | RMSD | Best | Regret | Within | Across | All | Nearest picks | Probe | Z |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | Rigid | 13 base | 10.128 | 6.432 | 3.697 | 38.1% | 21.9% | 26.8% | 0/3 | 1 | −1.039 |
| 1VII | Bend | 13 base | 10.205 | 6.383 | 3.823 | 33.3% | 21.9% | 25.4% | 0/3 | 1 | −1.261 |
| 1VII | Living | 13 base | 10.109 | 6.418 | 3.691 | 35.7% | 24.5% | 27.9% | 0/3 | 1 | −1.574 |
| 1CRN | Rigid | 11 base | 11.033 | 8.093 | 2.940 | 48.8% | 17.2% | 26.8% | 0/3 | 1 | −1.033 |
| 1CRN | Bend | 9 base | 9.160 | 7.971 | 1.189 | 58.3% | 19.3% | 31.2% | 1/3 | 1 | −1.494 |
| 1CRN | Living | 11 base | 11.023 | 8.031 | 2.992 | 58.3% | 19.8% | 31.5% | 0/3 | 1 | −1.619 |
| 1PGB | Rigid | 15 base | 12.601 | 8.963 | 3.638 | 45.2% | 32.8% | 36.6% | 0/3 | 11 | −0.641 |
| 1PGB | Bend | 15 base | 12.573 | 9.081 | 3.492 | 46.4% | 33.9% | 37.7% | 0/3 | 1 | −2.409 |
| 1PGB | Living | 15 base | 12.592 | 8.979 | 3.613 | 42.9% | 31.8% | 35.1% | 0/3 | 1 | −1.874 |

### Why strain relief did not reverse selection

This [post-run diagnostic](../../../Tools/twist_gaps.py) subtracts the Living
winner's final component costs from those of each previously nearest candidate
at their sealed starts. Positive differences penalize the nearer candidate.
All components and ranks are stored in [gaps.json](gaps.json). The diagnostic
does not alter the predefined tests or rerun relaxation.

| Target | ID | Net gap | φψ | Fixed ω | Clash | Residual gap without ω | Rank with → without ω |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | 19 | 124.82 | 47.03 | 71.70 | 18.97 | 53.12 | 24 → 23 |
| 1CRN | 20 | 157.57 | 44.14 | 118.22 | 25.92 | 39.35 | 23 → 17 |
| 1PGB | 20 | 117.84 | 45.57 | 59.56 | 16.01 | 58.27 | 20 → 21 |

The net gap also includes changes in spring, hydrogen bonds, burial and other
contacts. These can offset some strain. The fixed ω term supplied the largest
positive component in each case. Reordering the whole bank with that term
subtracted still picked IDs 13, 11 and 15. Changing the geometry by allowing
ω motion could have different effects. Simple score subtraction cannot test it.

The actual closest Living candidate on 1VII was ID 15 from Base. Its ω
difference from the winner was just 0.016 units. Its φψ and clash costs
were lower than the winner's. The net gap was 7.195 units, with 6.761 units
of disadvantage from the nonpolar contact term. Thus a strain-only explanation
does not cover the observed failures. This comparison motivates a separate
test of how the model values nonpolar contacts among already low-strain shapes.

### Motion over the blind banks

The first five distance columns below are averages of per-candidate RMS
measurements, each in Å. The last two give the worst final centered RMS
and worst individual centered site displacement from input across the
24 selected-start Living trials for each target. These bounds use no rotation.
The original distant O pairs for the three targets number 14, 35 and 24.

| Target | Cα closer | Input Cα error | Final Cα error | Input O error | Final O error | O motion | Max RMS | Max site |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | 16/24 | 8.337 | 8.310 | 9.942 | 9.859 | 1.101 | 0.400 | 0.930 |
| 1CRN | 18/24 | 10.006 | 9.978 | 13.370 | 13.366 | 1.698 | 0.516 | 1.154 |
| 1PGB | 14/24 | 11.598 | 11.566 | 15.691 | 15.609 | 1.997 | 0.513 | 1.124 |

Movement of distant O neighbors in a local frame can exceed the backbone
movement because the local frame also turns. The centered Cα guard imposes
no bound on these local O errors. There was little net change in mean
candidate RMSD. Even the best available blind candidates were distant from
their measured structures.

### Reference-started kink panels

| Target | Rule | Pick | RMSD | Best | Regret | Within | Across | All | Nearest picks | Probe | Z |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1LE1 | Rigid | 30 frozen_hi | 4.825 | 1.556 | 3.269 | 49.5% | 66.7% | 61.3% | 1/3 | 35 | 2.202 |
| 1LE1 | Bend | 30 frozen_hi | 4.879 | 1.600 | 3.279 | 54.5% | 66.4% | 62.7% | 2/3 | 31 | 0.899 |
| 1LE1 | Damped bend | 30 frozen_hi | 4.840 | 1.572 | 3.268 | 55.6% | 66.0% | 62.7% | 2/3 | 35 | 1.559 |
| 1LE1 | Frozen high | 30 frozen_hi | 4.838 | 1.522 | 3.316 | 57.1% | 69.2% | 65.4% | 2/3 | 36 | 1.947 |
| 1LE1 | Frozen local | 30 frozen_hi | 4.831 | 1.539 | 3.292 | 50.5% | 62.0% | 58.4% | 1/3 | 32 | 0.887 |
| 1LE1 | Living | 30 frozen_hi | 4.833 | 1.527 | 3.306 | 56.1% | 66.2% | 63.0% | 2/3 | 33 | 1.423 |
| 1L2Y | Rigid | 1 multi | 4.308 | 3.432 | 0.877 | 55.1% | 47.0% | 49.5% | 1/3 | 13 | −0.463 |
| 1L2Y | Bend | 1 multi | 4.366 | 3.425 | 0.941 | 56.1% | 43.8% | 47.6% | 2/3 | 10 | −0.751 |
| 1L2Y | Damped bend | 1 multi | 4.361 | 3.432 | 0.929 | 56.1% | 46.3% | 49.4% | 1/3 | 10 | −0.683 |
| 1L2Y | Frozen high | 7 multi | 4.520 | 3.433 | 1.087 | 54.5% | 49.3% | 51.0% | 2/3 | 3 | −1.598 |
| 1L2Y | Frozen local | 1 multi | 4.312 | 3.423 | 0.890 | 54.5% | 46.5% | 49.0% | 1/3 | 3 | −1.560 |
| 1L2Y | Living | 1 multi | 4.312 | 3.434 | 0.878 | 58.6% | 46.1% | 50.0% | 2/3 | 3 | −1.372 |
| 1FSD | Rigid | 21 base | 6.633 | 4.648 | 1.985 | 45.5% | 45.6% | 45.6% | 0/3 | 23 | −0.370 |
| 1FSD | Bend | 9 multi | 10.137 | 4.644 | 5.493 | 42.4% | 42.6% | 42.5% | 0/3 | 6 | −0.917 |
| 1FSD | Damped bend | 21 base | 6.646 | 4.646 | 2.000 | 46.0% | 44.0% | 44.6% | 0/3 | 6 | −0.871 |
| 1FSD | Frozen high | 17 base | 7.456 | 4.619 | 2.837 | 39.4% | 45.8% | 43.8% | 0/3 | 1 | −1.375 |
| 1FSD | Frozen local | 9 multi | 10.170 | 4.628 | 5.542 | 40.9% | 44.0% | 43.0% | 0/3 | 1 | −1.705 |
| 1FSD | Living | 9 multi | 10.186 | 4.612 | 5.574 | 45.5% | 46.3% | 46.0% | 0/3 | 1 | −1.595 |
| 1VII | Rigid | 8 multi | 8.293 | 6.360 | 1.932 | 59.1% | 48.4% | 51.7% | 0/3 | 1 | −0.942 |
| 1VII | Bend | 8 multi | 8.058 | 6.123 | 1.935 | 59.6% | 47.5% | 51.3% | 0/3 | 1 | −1.050 |
| 1VII | Damped bend | 8 multi | 8.195 | 6.226 | 1.969 | 59.6% | 47.5% | 51.3% | 0/3 | 1 | −1.046 |
| 1VII | Frozen high | 8 multi | 8.269 | 6.359 | 1.911 | 51.5% | 47.2% | 48.6% | 0/3 | 1 | −1.216 |
| 1VII | Frozen local | 8 multi | 8.286 | 6.314 | 1.972 | 57.6% | 47.9% | 51.0% | 0/3 | 1 | −1.250 |
| 1VII | Living | 8 multi | 8.236 | 6.334 | 1.902 | 59.1% | 48.6% | 51.9% | 0/3 | 1 | −1.186 |

The same columns apply with 36 candidates and one separate probe. All four
Living picks used the same candidate identities as Bend. Two selected
RMSDs decreased and two increased. Probe recognition improved on 1L2Y and
1FSD, worsened on 1LE1 and remained first on 1VII. These archived endpoints
cannot establish an improvement in escaping newly introduced kinks.

### Formal and numerical checks

[CoupledTwist.lean](../../../Tools/CoupledTwist.lean) uses the prior
[elastic energy theorem](../../../Tools/ElasticBend.lean) and the
[CliffordCLR step](../../../Tools/RotorBondStep.lean) derived from the
CliffordMotherPrimitive scalar response. Each energy-filtered sweep can
include side-chain phases and a simultaneous twist and bend proposal.
The guard acts on the net centered Cα displacement of the sweep. A failed
backbone search returns the pre-search backbone with the phase changes
already made. The active interval is 0 < K ≤ 3 with nonnegative weights
and alignments in [0,1]. Permanent zero-strength edges in Frozen local are
omitted. The rest of the mechanical energy must have a lower bound. The
new φψ terms satisfy this hypothesis because their log arguments are
bounded sums of positive, bounded terms with constant floors.

The real-arithmetic theorem establishes energy nonincrease, preservation
of valid strengths and the inherited bend bound for every finite schedule.
For n sweeps the centered peak displacement is bounded by n/8 Å, RMS by
n/16 Å and each separation change by n/4 Å. At 32 sweeps these are 4, 2
and 8 Å respectively. The squared guard in the [numerical step](../../../Tools/twist_relax.cpp)
is equivalent in exact arithmetic for a nonempty chain. The proof does
not certify floating-point code, the fitted RMSD to a native structure
or convergence. The standalone file passed warnings-as-errors. All 12 axiom
reports contain exactly propext, Classical.choice and Quot.sound.

The proposal uses diagonal twist damping 10 and positional weight 18,
fixed numerical choices independent of the archive scores. These settings
influence the step, never the reported energy. On two synthetic conformations,
[tests](../../../Tools/test_twist_relax.py) checked all 236 partial derivatives,
including boundary cases, and compared the linear-time coupled direction
to a dense solve using independently differenced coordinate Jacobians.
The finite path test checked the old torsional energy, recovered angles,
actual motion, strength updates and descent. One cold pre-run scientific
review found no blocker. Its caution about start reselection is reflected
in the choice decomposition.

| Rule | Accepted | Moving at end | Tries / sweep | Bond energy drops | Largest Δ | Peak | RMS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Rigid | 0 | 29 | 0.00 | 21312 | 0.00e+0 | — | — |
| Bend | 21267 | 654 | 1.84 | 21312 | 0.00e+0 | — | — |
| Damped bend | 21312 | 666 | 1.12 | 21312 | 0.00e+0 | 0.12499 | 0.05584 |
| Frozen high | 21312 | 666 | 1.22 | 0 | 0.00e+0 | 0.12485 | 0.06015 |
| Frozen local | 21312 | 666 | 1.19 | 0 | 0.00e+0 | 0.12253 | 0.05240 |
| Living | 21312 | 666 | 1.26 | 21312 | 0.00e+0 | 0.12402 | 0.04673 |

Each arm has 666 trials and 21,312 sweeps. “Accepted” counts geometry
decreases above 1e−11. “Moving” counts a phase change or backbone decrease
in the final sweep. “Bond energy drops” counts strength substeps lowering
the raw energy by more than 1e−9. “Largest Δ” is the maximum observed raw
substep energy change. Peak and RMS are maxima over individual guarded
sweeps in Å. The coupled arms were still moving at the cutoff. Equilibrium
scoring minimizes contact strengths conditional on geometry only.

The raw trace stores initial energy followed by energy after turns,
after geometry and after the bond update, turn count and proposal count
per sweep. New arms also store centered peak and RMS motion. New traces
include the variable φψ cost. All traces omit constant ω, and both legacy
traces omit their fixed φψ term. Both final scores include both torsional
terms. The fixed sequence, input torsions and lengths together with
the saved twists, bend deviations, coordinates and rotor grid indices
specify each relaxed structure.

### Archive and verification

Source lock `10b84b2d202ce655a1f1fc40db971f901327522f`. Two clean runs
produced identical candidate structures, selections, probe inputs, probes,
source and score files and SHA-256 sidecars. The [grader](../../../Tools/twist_grade.py)
recomputed the full summary exactly. A [quaternion fit](../../../Tools/check_twist_results.py)
independent of the primary SVD calculation reproduced the winner indices,
distances, nearest matches, pair ordering, probe ranks and Z values for both
readouts within 1e−8. The supplementary score decomposition also replayed
byte for byte. Input and output digests are listed below.

| Artifact | SHA-256 |
| --- | --- |
| Pre-run manifest, 29 entries | `51f4bd9be12c04d148174286972a476c9fddce411ed459ff7c3931b7a528d336` |
| CoupledTwist.lean | `0c84f9cb4e3fb4e5992a57f8936fa9a987f64cf41ce68c46b4bcf098a03ee990` |
| [candidates.json.gz](candidates.json.gz) | `fe6f1b92a5f671a7a3f895a2a7eff54c884c392a741f7c6b6efb7c8829a98aae` |
| [gaps.json](gaps.json) | `c6262225e2a88ae8991358125328952fd54b7fdfb0d559159bd47ae5ee0f5b41` |
| [input.json.gz](input.json.gz) | `9415deb87967c7ccf33d22120a253c9d3a89796c6a3a905d14d47947ce75f073` |
| [probe-input.json.gz](probe-input.json.gz) | `ea187ce66072235a993c92544684fd80b032ec5003d41e62a5e1371e97832963` |
| [probes.json.gz](probes.json.gz) | `9d6bd9a31aa708a334f2081b828f5a21747dc90886aacad500614b6293ecd1ed` |
| [scores.json](scores.json) | `7d84e037d864027c14804ee96f19707d3d8e28a1871cc878e342e7951c17b214` |
| [selections.json](selections.json) | `5d1a74fb6fa1d905eceeb1003b4f964e0613b0f8edcbd88a0291a29e1afd8159` |
| [source.json](source.json) | `779cf3febd1ffe70e7ce7e5b84a606cb69b43db0b70395e82e9a9d1ae3d8d4c4` |

### Reproduction

The archive can be regraded from the report commit. Use Python 3.11.2, NumPy 2.3.5,
SciPy 1.17.0 and Apple clang 17.0.0 as recorded in [source.json](source.json).
Run from the worktree root with the Lean build dependencies available.

```sh
set -e
a=docs/audits/coupled-twist
d="$PWD/.lake/verification/reproduce-twist"
mkdir -p "$d/Tools"
export TMPDIR="$d" PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export LEAN_PATH="$d:$(lake env printenv LEAN_PATH)"
for t in RotorBondStep ElasticBend CoupledTwist
do
  lean -DwarningAsError=true -o "$d/Tools/$t.olean" "Tools/$t.lean"
done
python3 Tools/test_twist_relax.py -v
python3 Tools/twist_study.py --verify "$a"
python3 Tools/twist_gaps.py "$a" > "$d/gaps.json"
cmp "$d/gaps.json" "$a/gaps.json"
(cd "$a" && shasum -a 256 -c *.sha256)
./foundationctl check --strict
```

Use the same environment for two new output directories from the clean source lock.
A later commit will change the source receipt. The candidate-only input is already
checked in at the lock. Its extraction is verified again after selection.

```sh
python3 -u Tools/twist_study.py --out "$d/first" --workers 3
python3 -u Tools/twist_study.py --out "$d/replay" --workers 3
for f in source.json candidates.json.gz selections.json probe-input.json.gz probes.json.gz scores.json
do
  cmp "$d/first/$f" "$d/replay/$f"
  cmp "$d/first/$f.sha256" "$d/replay/$f.sha256"
done
```
