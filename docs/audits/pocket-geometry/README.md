---
doc_id: foundation-pocket-geometry-001
version: 1.0.0
last_updated: 2026-12-16
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-pocket-geometry-protocol-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, geometry, contact-relaxation, LP100]
last_sync: 2026-12-16
sync_notes: Local mathematical and fixed-panel diagnostic. No registry or search changes.
---

# What moved the side chains?

## Story Emerging from the Data

We asked why the side chains chose different directions when we rebuilt the
same backbone from its twists. We also tested whether distinguishing favorable
and unfavorable contacts could guide them better than avoiding overlaps.

**The geometry test gave a clear answer. The signed contact model failed its
preset tests.** Replacing the small bends along the backbone with standard
angles changed where much of the chain ended up. Groups far apart along the
chain can be neighbors in a folded structure. Those neighbors moved enough
to change the space available to a side chain. Changing only the shape of the
small fragment around each residue had a much smaller effect.

Avoiding overlaps still gave the best predictions on the measured backbones.
The new rule changed many choices, yet the score often rewarded the wrong
backbone. Its penalty for mixing water-seeking and water-avoiding groups had
a large effect on the ranking. The new directional attractions seldom
distinguished the arrangements we reached.

The next test should isolate the different backbone bends while leaving the
twists and contact rules unchanged. We should first find out which bends
need room to adjust. A separate comparison should test the cost of an
unfavorable contact in buried and exposed positions. The present rule can
penalize both alike.

## Technical Details & Receipts

### What the comparison can identify

The [locked protocol](protocol.md) specified two separate primary measurements.
Geometry attribution uses the settled orientations to explain the earlier
[50 changes](../living-side-rotor/README.md). Chemistry uses the matched
32-sweep budget. Each rotating rule receives the same 3 starts, 12 angles
and selection rule with no parameter tuning. Results at both stages are
retained in [scores.json](scores.json).

The six real backbones support the full factorial. Only residue identities
and N, Cα, C, O coordinates enter prediction. The 216 historical endpoints
store torsions and already use ideal lengths, angles and oxygen placement.
Reapplying those conventions reproduced their coordinates to 1e−8 Å. There
is no independent experimental pre-idealization counterpart for a decoy.
We never copied reference bond measurements into a candidate. Instead we
tested the two additional changes that are defined on every endpoint.
No native Cβ coordinates entered any test. The Cβ comparison is between
two virtual constructions. These distinctions are essential to blinding.

### Geometry result

The pose hypothesis passed under both rules. Moving the residue origins and
frames while keeping their measured internal shapes changed 51 living and 36
steric predictions. Replacing just the internal fragments in their original
frames changed 15 and 19. The hybrids isolate contact geometry and can break
inter-residue covalent connections. They are never recognition candidates.

The table uses settled measurements. M is the measured backbone, L replaces
lengths, A replaces bond angles, O idealizes oxygen, T sets ω to π and B
changes the virtual Cβ ray. LAO is the previous reconstruction. All
32 combinations, the two hybrids and the fixed-budget versions are in
the scores. A flip is a change of local grid index out of 71. Gain is
reduction in quadratic side-chain tensor error relative to a sphere at
0.3 Å⁻¹, pooled by target power. A changed index need not be an error.

| Change | CA RMS (Å) | Near O | Near Cβ | Far O | Far Cβ | Steric changes | Living changes | Living gain |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0 | 0 | +4.23% |
| L | 0.098 | 0.044 | 0.045 | 0.123 | 0.123 | 7 | 16 | +5.73% |
| A | 1.381 | 0.222 | 0.278 | 2.449 | 2.373 | 37 | 49 | -1.50% |
| O | 0.000 | 0.301 | 0.000 | 0.478 | 0.000 | 0 | 1 | +4.22% |
| T | 0.969 | 0.152 | 0.188 | 1.485 | 1.583 | 41 | 48 | +2.79% |
| B | 0.000 | 0.000 | 0.070 | 0.000 | 0.077 | 28 | 20 | +3.27% |
| LA | 1.392 | 0.214 | 0.278 | 2.448 | 2.379 | 37 | 50 | -1.87% |
| LO | 0.098 | 0.301 | 0.045 | 0.487 | 0.123 | 7 | 17 | +5.72% |
| AO | 1.381 | 0.369 | 0.278 | 2.465 | 2.373 | 37 | 49 | -1.50% |
| LAO | 1.392 | 0.361 | 0.278 | 2.464 | 2.379 | 37 | 50 | -1.87% |
| local | 0.000 | 0.301 | 0.041 | 0.477 | 0.044 | 19 | 15 | +4.60% |
| pose | 1.392 | 0.214 | 0.282 | 2.448 | 2.379 | 36 | 51 | -0.49% |
| LAOTB | 1.693 | 0.416 | 0.360 | 2.718 | 2.627 | 42 | 57 | -0.82% |

All displacement columns are RMS in Å. Cα uses a single proper rigid fit.
The other columns compare neighbors in each central residue's frame. They
use the same neighbors within 6 Å of the original virtual Cβ even when
those neighbors move away. Near means sequence gaps 1–3 with 183 O and
173 Cβ observations. Far means gaps ≥4 with 96 O and 115 Cβ observations.
The angle-only intervention displaced far oxygens by 2.449 Å versus 0.222 Å
for nearby oxygens. Local oxygen replacement alone shifted the nearby
oxygens by more than the angle edit yet changed only one living choice.
What moved relative to the whole pocket mattered.

### Accounting for the original changes

Shapley allocation over all six orders of L, A, O, including reversals.
Values are net marginal contributions. Counts can be fractional. Gain
is in percentage points (pp). Sums use unrounded values.

| Rule and measure | Lengths | Angles | Oxygen | Sum |
| --- | ---: | ---: | ---: | ---: |
| Steric only changes | 3.50 | 33.50 | 0.00 | 37.00 |
| Steric only gain (pp) | 0.56 | -6.22 | -0.02 | -5.69 |
| Earlier living changes | 8.50 | 41.00 | 0.50 | 50.00 |
| Earlier living gain (pp) | 0.57 | -6.66 | -0.01 | -6.10 |

Replacing bond angles received 82% of the living change count and accounted
for a loss of 6.66 percentage points. Length replacement partly offset that
loss. Flattening peptides changed many directions too, but the earlier
reconstruction kept measured ω. It cannot explain the earlier difference.
The earlier Cβ rule was also held fixed. An alternative ray alone moved
20 living grid choices and reduced their pooled recovery.

**Additional site check.** The [paired diagnostic](../../../Tools/pocket_diagnostics.py)
compares the actual changed sites and the selected new angle at each site.

| Edit | Also changed in LAO | Exact new LAO angle at a changed site | Changes outside the 50 |
| --- | ---: | ---: | ---: |
| Lengths | 14 | 7 | 2 |
| Angles | 48 | 45 | 1 |
| Oxygen | 1 | 0 | 0 |
| Lengths and angles | 50 | 50 | 0 |
| Local fragment | 13 | 5 | 2 |
| Pose | 47 | 41 | 4 |

The energy-winning starting orientation changed on 4 of 6 backbones after
LAO. If the winning start on M is retained on LAO, 48 sites still change,
including 44 of the original 50. Reselecting a start alone cannot account
for the result. The 50 changes by target are 1CRN 18, 1FSD 2, 1L2Y 2,
1LE1 4, 1PGB 14, 1VII 10.

### Endpoint sensitivity

Each bank is compared with its own unmodified input M. T preserves the
candidate's own oxygen offsets and changes only ω. B leaves the backbone
unchanged. The local tensor comparison transports the alternate ray into
the original frame. These are repeated sites across candidates.

| Bank | Change | Site occurrences | Steric changes | Living changes | Living gain |
| --- | ---: | ---: | ---: | ---: | ---: |
| blind | M | 1224 | 0 | 0 | -0.45% |
| blind | T | 1224 | 752 | 922 | -1.51% |
| blind | B | 1224 | 132 | 286 | -0.39% |
| kink | M | 1224 | 0 | 0 | +0.12% |
| kink | T | 1224 | 566 | 803 | -0.12% |
| kink | B | 1224 | 151 | 308 | +0.56% |

### Signed chemistry result

**None of the eight signed gates passed** at the matched budget or after
settling. The literal steric-only control applies to turning the side chains.
For backbone recognition the original shared background still contributes.
The earlier living arm was already restricted to hydrophobic contacts.
The signed candidate uses nonpolar attraction, directional group contacts,
screened opposite-charge attraction, polar/nonpolar mismatch and like-charge
repulsion. It replaces the two earlier charge terms exactly once. The
[model](../../../Tools/pocket_contacts.py) keeps the original set of rotating
groups. Polar beads outside this set stay fixed.

| Stage | Backbone | Steric only | Earlier living | Signed living | Uniform average | Signed vs living changes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| cut | measured | +10.58% | +4.52% | +3.53% | +4.25% | 57 |
| cut | rebuilt | +4.90% | -1.77% | +0.95% | +4.25% | 58 |
| cut | blind | -2.53% | -0.17% | -0.78% | +3.79% | 905 |
| cut | kink | +1.92% | -0.17% | +3.17% | +5.09% | 972 |
| end | measured | +10.58% | +4.23% | +3.33% | +4.25% | 62 |
| end | rebuilt | +4.90% | -1.87% | +0.98% | +4.25% | 57 |
| end | blind | -2.53% | -0.45% | -0.58% | +3.79% | 893 |
| end | kink | +1.92% | +0.12% | +3.06% | +5.09% | 980 |

The cut and end rows show matched budget and settled outcomes respectively.
The final column counts changed site occurrences relative to the earlier
living arm. Measured and rebuilt each cover 71 sites. Signed improved on
earlier living for rebuilt references but trailed pure sterics there. On
the kink bank it beat both physical controls yet lost to the uniform
average. For blind endpoints even the better physical prediction remained
below the sphere. This is an angular task on a fixed bank, separate from
recognizing the correct backbone.

| Signed comparison | Matched budget | After settling |
| --- | ---: | ---: |
| Crowding | Fail | Fail |
| Kink recognition | Fail | Fail |
| Local angular recovery | Fail | Fail |
| Pair ordering | Fail | Fail |
| Blind recognition | Fail | Fail |
| Rebuilt angular recovery | Fail | Fail |
| Selection | Fail | Fail |
| Transfer | Fail | Fail |

### Blind recognition and selection

Rank is out of 25. Smaller ranks and lower Z are better. Z uses the
population standard deviation of the 24 decoy scores. Agreement counts
distinct-RMSD pairs where the lower score selects the closer candidate.
Selected Cα RMSD is in Å. Clash, strain and amide are signed model cost
components. Strain includes amide and Ramachandran terms and can be
negative. Fixed backbones differ in strain only through selection.

| Target | Rule | Rank | Z | Agreement | Median clash | RMSD (Å) | Pick clash | Strain | Amide |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII | Steric only | 1 | -1.086 | 27.54% | 0.261 | 10.13 | 0.028 | -4.94 | 0.10 |
| 1VII | Earlier living | 2 | -0.981 | 26.81% | 1.495 | 10.13 | 0.778 | -4.94 | 0.10 |
| 1VII | Signed living | 7 | -0.770 | 30.07% | 1.693 | 8.47 | 1.830 | -3.64 | 0.16 |
| 1CRN | Steric only | 1 | -1.042 | 23.91% | 0.531 | 11.03 | 0.303 | 4.15 | 0.61 |
| 1CRN | Earlier living | 1 | -1.045 | 26.45% | 1.215 | 11.03 | 0.884 | 4.15 | 0.61 |
| 1CRN | Signed living | 12 | -0.635 | 24.64% | 1.066 | 11.11 | 0.246 | 7.95 | 1.16 |
| 1PGB | Steric only | 10 | -0.643 | 34.42% | 0.430 | 12.60 | 0.121 | 4.30 | 0.98 |
| 1PGB | Earlier living | 9 | -0.662 | 34.78% | 0.964 | 12.60 | 2.172 | 4.30 | 0.98 |
| 1PGB | Signed living | 17 | -0.297 | 32.25% | 1.326 | 12.19 | 0.064 | 16.50 | 5.87 |

All three signed ranks worsened against both controls. The signed rule picked
a closer candidate on 1VII and 1PGB and a slightly worse one on 1CRN.
Selected strain increased on all three. Median steric cost exceeded the
steric-only arm on all three. Settling kept all three signed ranks and picks.

### Reference-started recognition and selection

Rank is out of 37. The 36 candidates in each group were generated from a
perturbed reference. These results cannot establish blind prediction.

| Target | Rule | Rank | Z | Agreement | Median clash | RMSD (Å) | Pick clash | Strain | Amide |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1LE1 | Steric only | 35 | 2.147 | 61.90% | 0.027 | 4.83 | 0.072 | 7.43 | 2.62 |
| 1LE1 | Earlier living | 35 | 2.282 | 55.71% | 0.422 | 4.83 | 1.279 | 7.43 | 2.62 |
| 1LE1 | Signed living | 35 | 2.202 | 60.16% | 0.027 | 4.83 | 0.072 | 7.43 | 2.62 |
| 1L2Y | Steric only | 13 | -0.558 | 49.68% | 0.083 | 4.31 | 0.034 | -2.57 | 0.13 |
| 1L2Y | Earlier living | 12 | -0.526 | 50.48% | 0.619 | 4.31 | 0.180 | -2.57 | 0.13 |
| 1L2Y | Signed living | 8 | -0.697 | 48.89% | 0.376 | 4.31 | 0.274 | -2.57 | 0.13 |
| 1FSD | Steric only | 22 | -0.273 | 45.71% | 0.132 | 7.55 | 0.032 | -9.74 | 0.02 |
| 1FSD | Earlier living | 22 | -0.375 | 45.40% | 0.775 | 6.63 | 1.345 | -7.22 | 0.05 |
| 1FSD | Signed living | 21 | -0.421 | 42.38% | 0.644 | 10.21 | 0.041 | 1.78 | 0.76 |
| 1VII | Steric only | 1 | -0.961 | 50.79% | 0.379 | 8.29 | 0.417 | 8.18 | 0.58 |
| 1VII | Earlier living | 2 | -0.909 | 51.75% | 2.701 | 8.29 | 3.092 | 8.18 | 0.58 |
| 1VII | Signed living | 3 | -0.833 | 46.35% | 2.368 | 9.58 | 0.609 | -4.28 | 0.12 |

The signed reference rank improved against both controls on 1L2Y and 1FSD.
On 1FSD this was accompanied by a worse selected candidate. Settling left
all four signed picks unchanged and moved the 1VII reference from rank 3
to 4. This study does not change G08.

### What drove the signed score?

The following values are mean signed contact energy contributions after
subtracting the stage-specific isolated-pair reference. Parentheses count
selected structures with absolute contribution above 1e−8. The cutoff
values can still include transient coupling costs. A displayed 0.000 is
rounded. The directional column covers only the new side-chain term.

| Stage | Bank | Nonpolar | Directional | Opposite | Mismatch | Like |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| cut | measured | -3.553 (6) | 0.000 (0) | -0.154 (5) | 38.731 (6) | 0.429 (3) |
| cut | rebuilt | -3.206 (6) | 0.000 (1) | -0.164 (5) | 40.248 (6) | 0.438 (2) |
| cut | blind | -9.171 (72) | -0.284 (31) | -0.685 (41) | 69.897 (72) | 0.620 (46) |
| cut | kink | -4.102 (144) | -0.066 (20) | -0.630 (61) | 24.967 (144) | 0.541 (69) |
| end | measured | -3.610 (6) | 0.000 (0) | -0.161 (2) | 38.598 (6) | 0.428 (3) |
| end | rebuilt | -3.246 (6) | 0.000 (0) | -0.171 (2) | 40.141 (6) | 0.437 (2) |
| end | blind | -9.335 (72) | -0.286 (12) | -0.691 (33) | 69.650 (72) | 0.619 (46) |
| end | kink | -4.135 (142) | -0.067 (9) | -0.634 (51) | 24.828 (144) | 0.540 (69) |

Among settled starts, the mismatch contribution varied by more than 1e−8
on 127 of 216 candidates. Nonpolar attraction varied on 128, directional
attraction on 4 and the two charge contributions on none. The selected
solutions on all six measured backbones had negligible directional energy.
One measured backbone showed a difference in directional energy between
starts. This does not establish how frequently individual contacts were
active during the earlier sweeps.

**Post-run arithmetic diagnostic.** At the selected signed configurations,
remove just the named score component while holding every angle, strength
and selected start fixed. This [post-run calculation](paired.json) subtracts terms
from the saved scores. It leaves the registered comparison unchanged.

| Target | Signed rank | Without mismatch cost | Without directional term |
| --- | ---: | ---: | ---: |
| 1VII | 7 | 1 | 7 |
| 1CRN | 12 | 1 | 12 |
| 1PGB | 17 | 10 | 17 |

The entries are identical at cutoff and after settling. The mismatch
contribution explains a large part of the rank deterioration at those
fixed states. Large average magnitude alone cannot establish a ranking
effect. For example, at cutoff the 1VII reference had a mismatch penalty
12.29 units **below** the decoy mean, but six individual decoys still
outranked it with that term included. The stored reference-minus-mean
decomposition can be regenerated with the paired diagnostic. A preregistered
rerun with a distinct treatment of exposed contacts would be needed to
claim a better predictor.

### Settling and scope

All 5,796 starts met the stopping rule, including the unselected ones.
The 2,556 steric trials were stationary by the 32-sweep cutoff. The
2,556 earlier living trials needed up to 1,916 sweeps and the 684 signed
trials up to 903. The cap was 2,048. For the living rules the inherited
[stopping test](../living-side-rotor/tail.md) bounds every possible
single-site turn over all remaining changes of the coupling strengths,
then checks a sweep at the limiting strengths. Numerical checks use floating
point without certified rounding. No global minimum or physical timescale
is claimed.

### Verification and limits

The [lever-arm proof](../../../Tools/PocketLever.lean) gives the exact squared
displacement for a change of radius and angle,

$$
  (r-s)^2 + 4rs\sin^2(\delta/2).
$$

At fixed perpendicular radius the displacement is
$2r|\sin(\delta/2)|\le r|\delta|$. The chain bound adds contributions
at the successive radii. This is an upper bound. Common rigid motion leaves
internal distances unchanged, and the displacement of two local points can
cancel. The proof does not infer which experimental change is most important.

The [sign proof](../../../Tools/PocketSign.lean) uses the existing Module 99
energy. At a fixed positive strength and weight, increasing contact strictly
lowers an attractive cost and raises its complementary repulsive cost. After
minimizing over strengths the inequalities become weak. At alignment ≤2/3
the optimizing coupling vanishes. A close mismatch can therefore have a high
but flat penalty, leaving overlap avoidance to supply a local gradient.
The order proof does not compare two different transient histories.

All 17 printed axiom checks passed with warnings treated as errors. Only
`propext`, `Classical.choice` and `Quot.sound` appeared. These are standalone
checks under `Tools`. No registry or LP100 changes. The project strict check
passed with 3,351 registered nodes. Seven synthetic geometry checks and four
contact checks passed, including older trajectory parity, new table versus
full-energy sweeps, charge accounting and rigid transformations. Cold review
reported no blocking issue in one round.

All references are fixed before any ranking. The reference probe is rebuilt
using the same ideal conventions as the endpoints, with its own measured
torsions. It cannot be selected. Static polar beads limit what this comparison
can test. Charges between such beads can change the ranking of backbones but
cannot directly move a rotor. The donor and acceptor directions are group
proxies. The overlap energy is quartic and permits finite overlap. The model
does not simulate explicit water or fully flexible side chains.

These are diagnostics on a previously used cohort. The measured backbone task
is conditional on real backbone geometry. No side-chain coordinates were
provided to the predictor. Backbone recognition uses only torsion inputs and
sequence. Reference-started endpoints and blind endpoints were evaluated
separately. No claims of independent samples or new folding success follow.

### Receipts and reproduction

The [protocol](protocol.md), code and input manifest were locked before the
run. Both runs used the same clean source commit and 3 workers, with each
numerical library limited to one thread. Both compressed prediction files matched byte for byte. The same was true
of the scores and all sidecars. The source manifest contains 50 files. The paired diagnostic was calculated
separately after the primary run. No primary result or failure was discarded.

| Item | Git commit or SHA-256 |
| --- | --- |
| Source | `2af89c361993bbc5871861d6b477f8d97067c124` |
| Input bundle | `f159376f030f9c5dd94e7f3ae266c5eec555d547ce796cb7d3a534ca8efb2551` |
| [Raw predictions](predictions.json.gz) | `ba1cb51ea9c590bec960d2b8a007633cdeeab01ca73b91139173e800cf2d38ec` |
| [Scores](scores.json) | `7b268f1edaf7cca0945a148ec377d82cf6359afd05d81f9e69279cced91768af` |
| [Post-run diagnostic](paired.json) | `f092b57f1a92a8c6d7865c5a83faee253bb7164daa649c1fa197a2a45caf71c9` |
| Lever proof | `6a6c3d3a96c136ebd9118c6e565237ba4032fcf38d94086f57237b81cbda7de7` |
| Sign proof | `a7c8d18908c670d3615c9da5c10ef92405ff6092c83e6885d163247b24f1f9e9` |

The [driver](../../../Tools/pocket_study.py) saves every start including the
energy history, accepted turn counts, selected-angle candidates, stage-specific
costs and stopping status. Traces omit constant terms. The reported signed
interaction energies subtract the stage-specific far reference. Trials
are selected separately at each stage. All measured answers are read by
the [grader](../../../Tools/pocket_grade.py) after prediction sealing.
The [independent calculation](../../../Tools/check_pocket_results.py)
uses global tensor coordinates and permutation paths to check the angular
scores, main phase counts and allocation, all ranks, Z-scores, picks,
pair concordance and median steric costs.

Run these commands at the worktree root with Python 3.11.2, NumPy 2.3.5
and SciPy 1.17.0.

```sh
set -e
a=docs/audits/pocket-geometry
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
mkdir -p .lake/verification
export TMPDIR="$PWD/.lake/verification"
lake env lean -DwarningAsError=true Tools/PocketLever.lean
lake env lean -DwarningAsError=true Tools/PocketSign.lean
python3 Tools/test_pocket_backbone.py -v
python3 Tools/test_pocket_contacts.py -v
python3 Tools/pocket_study.py --verify "$a"
python3 Tools/pocket_diagnostics.py "$a" | cmp - "$a/paired.json"
./foundationctl check --strict
```

For a fresh numerical replay, use the clean source commit above and
`python3 Tools/pocket_study.py --out .lake/verification/pocket-fresh --workers 3`
with an unused output path. The source commit is embedded in the predictions.
The test checks parity with the earlier stored controls before reporting.
