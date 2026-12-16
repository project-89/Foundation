---
doc_id: foundation-water-response-001
version: 1.0.0
last_updated: 2026-12-16
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-collective-return-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, solvent, recognition, refinement, gradients]
last_sync: 2026-12-16
sync_notes: Local fixed-archive study. No registry changes.
---

# Does a moving water shell help a chain find its way back?

We thought that updating how much of the chain touches water might steer it
toward its measured shape. The main test failed. Most moves that took a
chain the wrong way still looked favorable when we updated the water around
them. Moving a stretch of the chain together barely changed that outcome.

The clearest effect appeared when we let a turn around a single bond move
the whole tail. With the full score, the chain tended to open up. This let
it expose buried groups to water and reduced the penalty for leaving them
without partners. In a separate test we took that penalty away. The same
kind of turn then brought most chains closer to the measured shape.

There is a catch. Nearly every starting chain was too spread out. Some
improvement remained after we accounted for size, especially on one
protein. A stronger test would start with a balance of shapes that are
too compact and too open, then ask whether the model can correct both.

## Technical Details & Receipts

**Decision.** No shared full-exchange gate passed. The single-angle
diagnostic reduced wrong-way moves across all three targets with either
coupling law. Only 1CRN with living couplings met the −0.10 Å mean
restoration threshold and the associated directional criteria. No arm
showed a joint living advantage in refinement and recognition across
targets.

| Living search | Wrong-way steps, held → fresh | Near cases improved with fresh water | Fresh recognition |
| --- | ---: | ---: | ---: |
| Block, full | 144/288 → 139/288 | 37/72 | 45/72 |
| Single, full | 144/288 → 170/288 | 23/72 | 45/72 |
| Block, omit | 148/287 → 144/287 | 34/72 | 51/72 |
| Single, omit | 137/288 → 80/288 | 58/72 | 49/72 |

### Scope and intervention

[Protocol](protocol.md) and solver were locked at `03bf93ea79b68439a78b50d3d106316a2925e458`.
This reuses [the balanced pairs](../collective-return/README.md) from
`166b7dbdd`. Each target contributes 24 near and 24 far cases, respectively
1.5–3.5 Å and 4.5–8.0 Å in proper-fit Cα RMSD. The original 1VII and
supplemental 1CRN and 1PGB panels met the previous crowding and strain
checks. Nothing was rematched. The two supplemental panels remain
exploratory. The parent generator used measured backbones to make
perturbations. These were previously studied targets, so this is a
matched test of refinement and recognition on known examples.

The [worker](../../../Tools/response_worker.py) received only shuffled
perturbed backbones, sequences, anonymous pair indices and common spring
constants. It had no reference structure or native contact input. The
[driver](../../../Tools/response_study.py) hashed the predictions, endpoint
structures, intermediate backbones, all restarts and choices before
unblinding. No neural network or evolutionary information was used.

Every candidate ran 2 motion rules × 2 solvent rules × 2 coupling rules ×
2 objectives × 3 deterministic starts. Each start used 32 rotamer sweeps
and 4 backbone opportunities with the same angular limits, 0.4 Å raw
step limit and at most 10 backtracking attempts. Block uses anchor
separations 4, 8 or 12. Single changes one open-chain φ or ψ, which can
move an entire tail. The number of directional probes per opportunity is
matched. Wall time and fitted travel can differ. Each arm independently
chooses its lowest equilibrium score, excluding transient coupling lag.
Every comparison uses the same budget.

The [solvent calculation](../../../Tools/response_shell.hpp) reuses
the inherited estimate of water exposure averaged over coarse phases
2, 6 and 10. It gives per-site burial B, the hydrophobic density reward
and saturating shielding. This is an implicit water model. It sees
backbone motion. At fixed backbone the independent coarse phases stay
the same while actual heavy side-chain rotamers change partner
satisfaction I and steric cost. The remaining input offsets, including
the coarse H-bond, electrostatic and size terms, stay fixed in both
arms. The flexible heavy-atom H-bond and clash calculations remain active.

For each move the energy change includes heavy clashes, internal strain,
the change in hydrophobic density and shielding, and a sum over sites
with credit c = min(B,I). Each site's contribution is

```text
1.60 [ λ (B − c) + V(K,c) − min_q V(q,c) ]
V(K,c) = K²/6 − c log I₀(K)
```

Full exchange (λ = 1) is primary. The diagnostic (λ = 0) removes only
the explicit deficit, including during packing, proposals, acceptance and
selection. In both cases the finite-field excess remains active during
search, and living CliffordCLR updates K after each sweep at the current
credit. Fixed K is the frozen-high control.

The [live search](../../../Tools/response_model.cpp) adds the solvent
partial at fixed I and K to the inherited contact slope at fixed B.
Directional probes use ±1e−5 radians. Every feasible live trial recomputes
both paths jointly. A step needs a decrease greater than 1e−10 in the
full active search objective before the new shell is installed. This
finite evaluation also covers crossing a min(B,I) branch. Held water
uses the original input values throughout. Its fresh measurements
are available only to the audit.

### Common starting point

Closer-shape wins at identical matched prepacking. Recomputing the
same shell cannot alter this comparison. The omission column here is a
static diagnostic. Later omission rows come from separate searches.

| Target | Sample | Full / 24 | Omit / 24 |
| --- | ---: | ---: | ---: |
| 1VII | original | 12 | 13 |
| 1CRN | unused pairs | 7 | 17 |
| 1PGB | unused pairs | 19 | 21 |

### Primary results with full exchange

Δ is final minus initial Cα RMSD on the 24 near inputs. Negative means
closer. Improved counts changes below −1e−8 Å. Moved is mean fitted
start-to-final Cα distance. In / out counts accepted backbone steps
toward / away from the measured shape on the selected starts. Each row
has 96 opportunities. Wins are closer-shape choices among the 24 pairs
after both candidates relax. An exact tie gets half credit.

| Target | Motion | Water | K | Δ mean Å | Δ median Å | Improved | Moved Å | In / out | Rejected | Wins |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | block | held | fixed | −0.00097 | −0.00135 | 13 | 0.0844 | 45 / 51 | 0 | 12 |
| 1VII | block | held | live | −0.00397 | −0.00388 | 16 | 0.0808 | 45 / 51 | 0 | 12 |
| 1VII | block | fresh | fixed | −0.00152 | −0.00087 | 13 | 0.0921 | 46 / 50 | 0 | 13 |
| 1VII | block | fresh | live | −0.00605 | −0.00788 | 16 | 0.0878 | 52 / 44 | 0 | 12 |
| 1VII | single | held | fixed | +0.00204 | +0.01684 | 11 | 0.1948 | 42 / 54 | 0 | 13 |
| 1VII | single | held | live | −0.01513 | −0.00818 | 13 | 0.1787 | 46 / 50 | 0 | 13 |
| 1VII | single | fresh | fixed | +0.01963 | +0.02453 | 9 | 0.2020 | 38 / 58 | 0 | 13 |
| 1VII | single | fresh | live | +0.04105 | +0.02982 | 7 | 0.2066 | 36 / 60 | 0 | 13 |
| 1CRN | block | held | fixed | +0.00064 | +0.00177 | 11 | 0.0916 | 51 / 45 | 0 | 13 |
| 1CRN | block | held | live | +0.00327 | +0.00366 | 10 | 0.0914 | 51 / 45 | 0 | 12 |
| 1CRN | block | fresh | fixed | +0.00065 | −0.00098 | 13 | 0.1011 | 51 / 45 | 0 | 12 |
| 1CRN | block | fresh | live | +0.00451 | +0.00488 | 10 | 0.1002 | 50 / 46 | 0 | 12 |
| 1CRN | single | held | fixed | +0.00772 | +0.00283 | 11 | 0.1766 | 45 / 51 | 0 | 11 |
| 1CRN | single | held | live | +0.00674 | +0.00525 | 11 | 0.1742 | 43 / 53 | 0 | 11 |
| 1CRN | single | fresh | fixed | +0.04954 | +0.04792 | 6 | 0.2095 | 37 / 59 | 0 | 12 |
| 1CRN | single | fresh | live | +0.07536 | +0.06476 | 5 | 0.2306 | 32 / 64 | 0 | 13 |
| 1PGB | block | held | fixed | −0.00140 | +0.00036 | 12 | 0.1410 | 50 / 46 | 0 | 20 |
| 1PGB | block | held | live | +0.00379 | +0.00260 | 10 | 0.1311 | 48 / 48 | 0 | 21 |
| 1PGB | block | fresh | fixed | +0.00871 | +0.00916 | 9 | 0.1367 | 45 / 51 | 0 | 21 |
| 1PGB | block | fresh | live | +0.00446 | +0.00279 | 11 | 0.1395 | 47 / 49 | 0 | 21 |
| 1PGB | single | held | fixed | −0.01516 | −0.00112 | 12 | 0.2164 | 57 / 39 | 0 | 19 |
| 1PGB | single | held | live | −0.02440 | −0.02873 | 15 | 0.2253 | 55 / 41 | 0 | 19 |
| 1PGB | single | fresh | fixed | +0.00969 | +0.00872 | 11 | 0.2196 | 54 / 42 | 0 | 19 |
| 1PGB | single | fresh | live | +0.00281 | +0.00574 | 11 | 0.2270 | 50 / 46 | 0 | 19 |

**The primary block test failed.** With living couplings, outward moves
fell from 144/288 to 139/288 (50.0% to 48.3%). Only 1VII passed the
reduction rule. Its outward count fell by 7. The other two rose by 1 each.
All 288 moves were accepted in both arms. Mean changes with fresh solvent
were −0.00605, +0.00451 and +0.00446 Å in table order. No target reached
the restoration threshold. Post-relaxation recognition stayed at 12/24,
12/24 and 21/24. No target met the combined living-edge criterion.

For living single-angle motions with full exchange, outward steps actually
increased from 144/288 to 170/288. Fresh solvent worsened mean Δ relative
to held by 0.05617, 0.06862 and 0.02720 Å. The same direction appears
when all restarts are kept. Among individual full-exchange comparisons,
only living single-angle 1CRN and frozen block 1VII and 1PGB passed the
recognition-improvement rule. No full comparison passed it across targets.

**Paired endpoint differences.** Fresh living minus the named counterpart.
Negative favors fresh living. Same restart counts identical selections.
The last column averages over all 72 matched restarts. These restarts
are dependent. The single comparison uses the same fresh living rule.

Meaningful restoration requires mean Δ ≤ −0.10 Å, negative median, and
a strict majority improving. It also needs paired directional advantage
over held water. For that advantage the mean and median difference must
be negative and a strict majority must improve. Recognition improvement
requires more wins than held water and more than half. A living edge
requires strictly more wins than fresh frozen and paired directional
advantage over it. A shared claim requires each target to pass.

| Target | Motion | Fresh live versus | Mean Å | Median Å | Closer | Same restart | Mean across starts Å |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | block | held live | −0.00208 | 0.00000 | 10 | 21 | −0.00187 |
| 1VII | block | fresh fixed | −0.00453 | −0.00039 | 13 | 18 | −0.00141 |
| 1VII | block | single | −0.04709 | −0.03882 | 17 | 17 | −0.03556 |
| 1VII | single | held live | +0.05617 | +0.03223 | 4 | 19 | +0.02508 |
| 1VII | single | fresh fixed | +0.02142 | +0.00516 | 8 | 17 | +0.02255 |
| 1CRN | block | held live | +0.00124 | 0.00000 | 5 | 22 | +0.00186 |
| 1CRN | block | fresh fixed | +0.00386 | +0.00024 | 7 | 21 | +0.00083 |
| 1CRN | block | single | −0.07085 | −0.06929 | 20 | 17 | −0.06378 |
| 1CRN | single | held live | +0.06862 | +0.04992 | 4 | 23 | +0.06467 |
| 1CRN | single | fresh fixed | +0.02582 | +0.02515 | 7 | 21 | +0.02452 |
| 1PGB | block | held live | +0.00067 | +0.00180 | 5 | 17 | +0.00431 |
| 1PGB | block | fresh fixed | −0.00426 | 0.00000 | 9 | 19 | −0.00185 |
| 1PGB | block | single | +0.00165 | −0.00203 | 12 | 15 | −0.00490 |
| 1PGB | single | held live | +0.02720 | +0.01774 | 5 | 18 | +0.01920 |
| 1PGB | single | fresh fixed | −0.00688 | −0.00243 | 14 | 18 | +0.00609 |

### Why the direction changed

First moves compare **identical starting states** before any trajectory
divergence. Each row covers all 72 near restarts under full exchange and
living couplings. Switched and reversed are disjoint subsets of moves
accepted by both methods. A sign change is defined only for the same axis.

| Target | Motion | First moves accepted by both | Hinge switched | Same axis reversed | Held only | Fresh only |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | block | 72 | 7 | 0 | 0 | 0 |
| 1VII | single | 72 | 14 | 0 | 0 | 0 |
| 1CRN | block | 72 | 8 | 0 | 0 | 0 |
| 1CRN | single | 72 | 13 | 0 | 0 | 0 |
| 1PGB | block | 72 | 8 | 0 | 0 | 0 |
| 1PGB | single | 72 | 17 | 0 | 0 | 0 |

For every selected move we recalculated the cost drop on the saved
geometries with the same rotamer choices and K. Both searches in each row
share the same inputs but can follow different paths.

- Lose descent counts held steps whose two endpoints, both rescored
  with fresh solvent, would fail the strict descent threshold.
- Need refresh counts fresh steps that would fail with the pre-step
  solvent held constant for just that displacement.

These tests change only the solvent on recorded endpoints. They cannot
tell us which alternative step a new search would select. A change of
energy sign and a change of direction relative to the reference are
separate events.

| Target | Motion | Held in / out | Lose descent if refreshed, in / out | Fresh in / out | Need refresh, in / out |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1VII | block | 45 / 51 | 0 / 0 | 52 / 44 | 1 / 0 |
| 1VII | single | 46 / 50 | 5 / 1 | 36 / 60 | 0 / 4 |
| 1CRN | block | 51 / 45 | 0 / 0 | 50 / 46 | 0 / 1 |
| 1CRN | single | 43 / 53 | 4 / 4 | 32 / 64 | 2 / 5 |
| 1PGB | block | 48 / 48 | 1 / 2 | 47 / 49 | 1 / 5 |
| 1PGB | single | 55 / 41 | 5 / 5 | 50 / 46 | 3 / 4 |

The refreshed energy would reject only 2 of the original 144 outward
living block steps and 1 of the 144 inward ones. Thus **142 of 144 wrong-way
steps still lowered the refreshed cost**. In the other direction, 6 of
139 outward and 2 of 149 inward fresh block steps needed feedback across
that particular step to pass. These observations weigh against the
explanation that most wrong-way moves came from neglecting the missing
derivative. Refreshed solvent can change which direction wins among
several that all lower energy.

Across 216 first-step comparisons per motion rule, fresh water changed
23 block axes and 44 single hinges. Neither motion had a same-axis sign
reversal among these paired first choices. This tests selected directions
only. It does not rule out a reversal on unchosen probes.

**Summed energy changes on outward fresh living moves only.** Each
measurement brackets the backbone change, after packing and before the
next coupling update. Negative terms favor the step. Lag is finite-field
excess. Polar measures the unsatisfied deficit. Burial and shielding
are distinct hydrophobic offsets. Several terms can decrease together.

| Target | Motion | Out | Clash | Internal | Polar | Lag | Burial | Shielding |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | block | 44 | −0.810 | −6.856 | −11.955 | −0.522 | 0.055 | −0.053 |
| 1VII | single | 60 | −2.206 | −0.293 | −23.749 | −0.347 | 2.224 | 0.915 |
| 1CRN | block | 46 | −3.249 | −9.943 | −13.631 | −0.135 | 0.935 | −0.156 |
| 1CRN | single | 64 | −5.728 | −0.317 | −36.724 | −0.323 | 4.425 | 0.885 |
| 1PGB | block | 49 | −9.979 | −6.492 | −26.404 | 0.229 | 0.393 | 0.062 |
| 1PGB | single | 46 | −17.247 | 0.208 | −34.247 | 0.349 | 2.785 | 0.570 |

### Diagnostic searches without the polar deficit

The table uses the same columns and matched inputs as the primary
comparison. Every arm below ran from the beginning with λ = 0. These
outcomes cannot rescue a failed primary decision.

| Target | Motion | Water | K | Δ mean Å | Δ median Å | Improved | Moved Å | In / out | Rejected | Wins |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | block | held | fixed | −0.00275 | +0.00029 | 12 | 0.0843 | 42 / 54 | 0 | 13 |
| 1VII | block | held | live | −0.00174 | +0.00294 | 10 | 0.0850 | 44 / 52 | 0 | 13 |
| 1VII | block | fresh | fixed | +0.00226 | −0.00006 | 12 | 0.0802 | 40 / 56 | 0 | 13 |
| 1VII | block | fresh | live | +0.00003 | +0.00279 | 10 | 0.0839 | 41 / 55 | 0 | 13 |
| 1VII | single | held | fixed | −0.01278 | −0.01466 | 16 | 0.1836 | 48 / 48 | 0 | 13 |
| 1VII | single | held | live | +0.00796 | +0.00135 | 12 | 0.1998 | 45 / 51 | 0 | 13 |
| 1VII | single | fresh | fixed | −0.04220 | −0.03842 | 19 | 0.2360 | 58 / 38 | 0 | 13 |
| 1VII | single | fresh | live | −0.06930 | −0.07709 | 19 | 0.3192 | 64 / 32 | 0 | 12 |
| 1CRN | block | held | fixed | +0.00332 | +0.00654 | 10 | 0.0925 | 44 / 52 | 0 | 17 |
| 1CRN | block | held | live | +0.00253 | +0.00207 | 10 | 0.0778 | 44 / 52 | 0 | 17 |
| 1CRN | block | fresh | fixed | +0.00104 | +0.00093 | 11 | 0.0962 | 50 / 46 | 0 | 17 |
| 1CRN | block | fresh | live | +0.00068 | +0.00007 | 12 | 0.0874 | 50 / 46 | 0 | 17 |
| 1CRN | single | held | fixed | −0.00523 | −0.00683 | 12 | 0.2066 | 47 / 49 | 0 | 17 |
| 1CRN | single | held | live | −0.03130 | −0.03877 | 14 | 0.2069 | 55 / 41 | 0 | 17 |
| 1CRN | single | fresh | fixed | −0.09851 | −0.09089 | 22 | 0.2480 | 70 / 26 | 0 | 17 |
| 1CRN | single | fresh | live | −0.13549 | −0.14675 | 20 | 0.3136 | 77 / 19 | 0 | 16 |
| 1PGB | block | held | fixed | +0.00115 | +0.00054 | 12 | 0.1272 | 50 / 46 | 0 | 21 |
| 1PGB | block | held | live | +0.00151 | +0.00017 | 12 | 0.1307 | 51 / 44 | 1 | 21 |
| 1PGB | block | fresh | fixed | −0.00068 | −0.00092 | 13 | 0.1369 | 51 / 45 | 0 | 21 |
| 1PGB | block | fresh | live | +0.00092 | −0.00075 | 12 | 0.1327 | 52 / 43 | 1 | 21 |
| 1PGB | single | held | fixed | −0.00807 | −0.01434 | 14 | 0.2442 | 55 / 41 | 0 | 21 |
| 1PGB | single | held | live | +0.00905 | +0.00315 | 12 | 0.3171 | 51 / 45 | 0 | 21 |
| 1PGB | single | fresh | fixed | −0.02949 | −0.03749 | 18 | 0.2879 | 60 / 35 | 1 | 21 |
| 1PGB | single | fresh | live | −0.05254 | −0.06816 | 19 | 0.3871 | 67 / 29 | 0 | 21 |

With **single-angle moves**, refreshing water without the explicit deficit
reduced outward steps from 137 to 80 of 288 under living couplings.
The corresponding frozen comparison went from 138/288 to 99/287.
Both laws passed the reduction rule separately on every target. Only
living single-angle 1CRN passed the target-level restoration rule. No
omission block passed restoration.

The living single-angle diagnostic brought 19, 20 and 19 of 24 near
cases closer. The living means beat fresh frozen by 0.02710, 0.03698 and
0.02305 Å. The medians and paired majorities also favored living and
the direction of the means persisted at common restarts. However, living
recognized 12, 16 and 21 closer shapes versus frozen's 13, 17 and 21.
Better refinement did not give better recognition. No registered joint
living edge passed, in either objective. These are descriptive results
on three proteins, with dependent restarts and steps.

**Paired endpoint differences in the diagnostic arm**

| Target | Motion | Fresh live versus | Mean Å | Median Å | Closer | Same restart | Mean across starts Å |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | block | held live | +0.00177 | 0.00000 | 8 | 21 | −0.00001 |
| 1VII | block | fresh fixed | −0.00223 | +0.00060 | 11 | 9 | +0.00033 |
| 1VII | block | single | +0.06934 | +0.07608 | 5 | 18 | +0.05479 |
| 1VII | single | held live | −0.07726 | −0.09416 | 18 | 17 | −0.08049 |
| 1VII | single | fresh fixed | −0.02710 | −0.02116 | 13 | 10 | −0.01420 |
| 1CRN | block | held live | −0.00184 | 0.00000 | 9 | 21 | −0.00079 |
| 1CRN | block | fresh fixed | −0.00036 | 0.00000 | 10 | 15 | +0.00149 |
| 1CRN | block | single | +0.13617 | +0.13300 | 4 | 21 | +0.13492 |
| 1CRN | single | held live | −0.10419 | −0.09653 | 19 | 14 | −0.10881 |
| 1CRN | single | fresh fixed | −0.03698 | −0.02821 | 17 | 14 | −0.04739 |
| 1PGB | block | held live | −0.00059 | 0.00000 | 7 | 19 | −0.00139 |
| 1PGB | block | fresh fixed | +0.00160 | +0.00097 | 9 | 8 | +0.00009 |
| 1PGB | block | single | +0.05347 | +0.07981 | 6 | 12 | +0.05298 |
| 1PGB | single | held live | −0.06159 | −0.07469 | 19 | 14 | −0.05647 |
| 1PGB | single | fresh fixed | −0.02305 | −0.03074 | 17 | 13 | −0.02424 |

### Motion totals across targets

Counts are descriptive sums. The wrong-way criterion requires fewer
outward moves, a lower outward fraction among accepted moves and no loss
of inward moves. A smaller count alone can reflect extra rejections.

| Exchange | Motion | K | Held out / accepted | Fresh out / accepted | Inward held → fresh |
| --- | ---: | ---: | ---: | ---: | ---: |
| full | block | fixed | 142 / 288 | 146 / 288 | 146 → 142 |
| full | block | live | 144 / 288 | 139 / 288 | 144 → 149 |
| full | single | fixed | 144 / 288 | 159 / 288 | 144 → 129 |
| full | single | live | 144 / 288 | 170 / 288 | 144 → 118 |
| omit | block | fixed | 152 / 288 | 147 / 288 | 136 → 141 |
| omit | block | live | 148 / 287 | 144 / 287 | 139 → 143 |
| omit | single | fixed | 138 / 288 | 99 / 287 | 150 → 188 |
| omit | single | live | 137 / 288 | 80 / 288 | 151 → 208 |

### Additional checks outside the registered decisions

**Does changing the final score alone change rankings?**
The [fixed-endpoint calculation](../../../Tools/check_response_endpoints.py)
applies both solvent rules to each already selected living endpoint.
It holds the start, geometry, heavy state and all other terms fixed.
Each cell gives closer-shape wins out of 24 under held / fresh rescoring.
This supplementary calculation was specified after protocol lock, before
reading any new recognition or motion outcome. It is separate from all
registered gates. [Endpoint scores](cross.json) are included.

| Target | Motion | Cost | Held path, held / fresh | Fresh path, held / fresh |
| --- | ---: | ---: | ---: | ---: |
| 1VII | block | full | 12 / 11 | 13 / 12 |
| 1VII | block | omit | 13 / 13 | 13 / 13 |
| 1VII | single | full | 13 / 13 | 13 / 13 |
| 1VII | single | omit | 13 / 13 | 13 / 12 |
| 1CRN | block | full | 12 / 12 | 12 / 12 |
| 1CRN | block | omit | 17 / 17 | 17 / 17 |
| 1CRN | single | full | 11 / 10 | 11 / 13 |
| 1CRN | single | omit | 17 / 17 | 17 / 16 |
| 1PGB | block | full | 21 / 21 | 20 / 21 |
| 1PGB | block | omit | 21 / 21 | 21 / 21 |
| 1PGB | single | full | 19 / 19 | 19 / 19 |
| 1PGB | single | omit | 21 / 21 | 21 / 21 |

For 1CRN with full exchange and living single-angle motion, the fresh
endpoints win 11/24 under held scoring and 13/24 under fresh scoring.
Applying the same score change to held endpoints lowers their count from
11 to 10. The change in trajectory matters for which comparisons benefit
from changing the final score.

**Does contraction account for the apparent return?** This
[post-grade diagnostic](../../../Tools/check_response_shape.py)
compares only the selected fresh living single-angle poses. We measured
the Cα radius of gyration R with equal weights and also recomputed the
aligned shape distance after scaling each pose to the measured radius R₀.
This scaling is for analysis only. If D is ordinary RMSD and Dₛ is the
size-normalized distance, then D² = (R−R₀)² + (R/R₀) Dₛ². The checker
verifies the identity. Deltas are final minus initial. Shape improved
counts decreases in Dₛ. Initially larger counts near starts with R > R₀.

Δ gross and Δ credit are changes in 1.6 ΣB and 1.6 Σmin(B,I),
summed over backbone steps and averaged over cases. The full penalty
changes by gross minus credit. Those components are still measured in
the omitted arm, where their difference has zero explicit weight.
[Raw shape diagnostic](shape.json) includes the other arms.

| Target | Cost | Initially larger | Mean ΔR Å | Mean ΔRMSD Å | Δ size-normalized Å | Shape improved | Δ gross | Δ credit |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | full | 23 | +0.0538 | +0.0410 | +0.0138 | 11 | −0.328 | +1.086 |
| 1VII | omit | 23 | −0.1429 | −0.0693 | −0.0090 | 14 | +0.982 | +0.107 |
| 1CRN | full | 24 | +0.0622 | +0.0754 | +0.0525 | 5 | −0.965 | +0.989 |
| 1CRN | omit | 24 | −0.0922 | −0.1355 | −0.0988 | 19 | +1.123 | +0.241 |
| 1PGB | full | 23 | +0.0306 | +0.0028 | −0.0063 | 15 | −1.202 | +1.665 |
| 1PGB | omit | 23 | −0.0431 | −0.0525 | −0.0358 | 19 | +1.140 | +0.318 |

In the full model the mean radius grew, gross burial decreased and
internal credit rose on every target. The water penalty can fall both
through exposing groups and through better internal pairing. In the
omitted arm the mean radius shrank and the forgone cost rose.
The starting sample had 70/72 near shapes more extended than their
references. Mean improvement on 1VII attenuated from 0.0693 Å to
0.0090 Å after normalizing size. The corresponding improvements on 1CRN
and 1PGB remained 0.0988 and 0.0358 Å. Rescaling removes uniform size
differences, but a generic compacting movement can also change shape.
The data cannot establish a restoring force for initially overcompact
chains or justify dropping polar chemistry in general.

A useful next comparison would balance both signs of the initial radius
error within distance and strain bands, keep reference information out of
selection and include a simple compaction control. Require improvements
in both directions of size error and in size-normalized shape. The present
study does not establish sequence-only folding.

### What the formal result guarantees

The [standalone Lean proof](../../../Tools/WaterResponse.lean)
decomposes the differential of F(x) = E(x,S(x)) into the derivative at
fixed S plus D₂E ∘ DS. For a curved move, the missing term evaluated
on its tangent can outweigh an apparently downhill slope. The proof
includes a smooth nonnegative example with opposite derivatives and
a finite overshoot.

At a differentiable point with nonzero total gradient, the derivative
along the negative total gradient is −‖∇F‖². Sufficiently small positive
steps along that line decrease F. The exact finite-step criterion also
works at switches. The cost of updating the shell at the trial point
must be smaller than the drop at fixed shell. Recalculation alone gives
no descent guarantee. Discrete direction choices, finite step size and
the relationship of energy to reference distance still matter.

### Verification and provenance

One pre-run scientific review found no blocking issue. All 12
[Lean declarations](axioms.txt) passed with warnings as errors and only
`propext`, `Classical.choice` and `Quot.sound`. No placeholders or
Foundation registry changes were introduced.

- [Synthetic shell test](../../../Tools/test_response_shell.py) ran 30
  geometry checks, including rigid motions and repeated shapes. Largest
  discrepancy against the prior initializer was below 4e−15.
- [Integrated test](../../../Tools/test_response.py) ran 96 synthetic
  searches. Maximum discrepancy was below 5.5e−12. A separate comparison
  used a binary built directly from the parent source.
- The supplemental [directional check](../../../Tools/test_shell_derivative.py)
  was added after source lock. Across 248 synthetic probes the difference
  between fresh and held finite differences agreed with the implemented
  water partial within 1.7e−7 in absolute slope. It used no panel data.
- The [grader](../../../Tools/response_grade.py) compared all 1,728 held
  full trajectories with their archived counterparts, including unselected
  starts. The [energy verifier](../../../Tools/response_verify.py) used
  independent Bessel evaluations for all steps. The prior initializer
  reconstructed the shell on every endpoint and on all intermediate
  backbones at selected starts. The [independent checker](../../../Tools/check_response.py)
  used SVD alignment, raw selections and the previous fixture mapping.

The 6,912 searches yielded 27,648 backbone opportunities. The largest
recorded reconstruction error was below 1e−12. The independent checker
reproduced all ranking and movement counts exactly, with maximum
difference below 4e−15 Å on the distance summaries. Full output
directories agreed byte for byte on clean replay. The supplementary
endpoint and size checks also matched when run on the replay.
The strict Foundation check passed at source lock.

| Receipt | SHA-256 |
|---|---|
| [Source bundle](source.json) (pre-run digest) | `b7e7e48ef0f1a5e4428c7b64543fc707f3a08f911bea3edf15f8ba80f74dfae9` |
| [Anonymous inputs](inputs.json.gz) | `ccb754e53eca4e8ef5701d1ea871c54b945309172d9ef9a04909dfa2fef283cf` |
| [Selections and trajectory hashes](choices.json.gz) | `1744fd53f9b8d00750b1fc7e0f3a72bc88a6060ee155bc6bccc12ced82669d19` |
| [Graded cases](graded.json.gz) | `52c89b7aea042adf9759e665a2b67bc72165d70d693e8fd54053b68db3cc54a7` |
| [Summary and gates](results.json) | `ae64c84785670efcab2eca3b5d01ce5391794c76b50170df088c294bc7a9cbab` |
| [Independent reconstruction](verification.json) | `43b478415a588b40436d59fd20232eeb27d69be92fc2a9bd08e23e9d30d0cdc9` |

The four trajectory shards sit next to the choices file. Its ordered
shard hashes cover the full payloads. All data files have SHA-256
sidecars. The trajectory ledger retains the parent layout. Its polar
column includes the cumulative additive solvent change to preserve the
energy identity. The shell history records both offsets separately,
fresh exposure even on held paths, pre/post satisfaction and the K
values held across each step. Endpoint and graded records split the
polar and hydrophobic terms.

### Local reproduction

Run at the exact clean source commit `03bf93ea7` for byte comparison.
The manifest includes the commit. The recorded environment was Python
3.11.2, NumPy 2.3.5, SciPy 1.17.0 and Apple Clang 17. The additional
diagnostic scripts are in the later results commit. Run those against
the same ignored output directories.

```sh
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1
mkdir -p .lake/verification
d=$(mktemp -d "$PWD/.lake/verification/water-replay.XXXXXX")
export TMPDIR="$d"
export LEAN_PATH="$(printf '%s:' .lake/packages/*/.lake/build/lib/lean).lake/build/lib/lean"
lean -DwarningAsError=true Tools/WaterResponse.lean
mkdir "$d/integration" "$d/shell"
python3 Tools/test_response.py "$d/integration"
python3 Tools/test_response_shell.py "$d/shell"
python3 Tools/response_study.py "$d/primary"
python3 Tools/response_study.py "$d/replay"
diff -qr "$d/primary" "$d/replay"
./foundationctl check --strict

# At the results commit
mkdir "$d/partial"
python3 Tools/test_shell_derivative.py "$d/partial"
for name in primary replay
do
    python3 Tools/check_response_endpoints.py "$d/$name" "$d/$name-cross.json"
    python3 Tools/check_response_shape.py "$d/$name" "$d/$name-shape.json"
done
cmp "$d/primary-cross.json" "$d/replay-cross.json"
cmp "$d/primary-shape.json" "$d/replay-shape.json"
```
