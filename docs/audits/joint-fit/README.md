---
doc_id: foundation-joint-fit-001
version: 1.0.0
last_updated: 2026-12-16
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-joint-fit-protocol-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, geometry, side-chains, sterics, hydrogen-bonds]
last_sync: 2026-12-16
sync_notes: Local fixed-archive comparison. No registry changes.
---

# Can a crowded pocket open enough to change the chosen fold?

We tested whether letting the backbone move with the side chains would give
them room to fit, and whether requiring a better angle would help identify
their partners. **Movement helped fit. The stricter rule hurt partner
recovery, and neither change made the model choose a better candidate.**

The more crowded shapes had room to relax. That lowered their scores,
especially where side chains pressed hard against their neighbors. They
still carried more strain or more apparently unpaired groups than the shapes
that won. The model could recognize the reference when we supplied it but
could not pick the closest available substitute when we left it out.

The tighter rule rejected many of the old contacts even on the experimental
structures. Some earlier matches may simply have been nearby atoms. Others
may have failed because we estimated where each hydrogen would sit. The
current evidence cannot distinguish those explanations.

Keep the joint movement in the next test. Give plausible orientations partial
credit and check the proposed partners against independent evidence about
hydrogen positions. Compare the score penalty for missing partners with the
remaining physical crowding before running a broader search.

## Technical Details & Receipts

### Design and scope

The [protocol](protocol.md) and code were locked at
`bdd98ead1ee679935837277fb63e75ea32831c2c` after one cold review.
The review prompted separation of the previous heavy-atom winner and the
earlier hydration-exchange start. Both comparisons are recorded. Historical
outcomes on these structures were known in advance. This is a within-archive
mechanism test. There is no independent validation set or new fold generation.

The blind worker receives the same three anonymous living-source starting
backbones per candidate for every arm. There are 72 blind candidates split
across 1VII, 1CRN and 1PGB and 144 reference-informed kink cases in a separate
bank. It writes every relaxed backbone, heavy side pose or proxy phase, group
pair, strength, score and start. The driver hashes this packet and the score-only
selections before loading the separate recognition probes. The measured-backbone
assay is also sealed before opening the deposited side-chain contact screen.
No experimental side-chain coordinates enter optimization.

The identifiers in the raw results start with L for the common source. Held
and joint refer to the backbone. Wide is the previous partner screen. Cone
also checks covalent geometry. Fixed holds the coupling high and live updates
it through CliffordCLR. The proxy is the earlier coarse model, including its
existing split tips. Sulfur pairing stays off, as in the primary predecessor.
Earlier backbone generation included a sulfur potential. The old burial and
other offset terms remain frozen, including hydrophobic and directional terms.
This limits the interpretation to the local mechanics and polar accounting.

Both backbone arms receive 32 packing sweeps with matched starts and field
updates. The joint arm additionally has 4 backbone proposals with backtracking.
The solver rotates φ, ψ, ω and three types of bend hinge together. It uses a
local derivative for the proposal, then checks the full nonlinear energy,
including contacts formed or lost. It carries the field through each accepted
move and lets the side chains repack. The common selection score omits the
nonequilibrium field cost. The [solver](../../../Tools/fit_relax.cpp) and
[hinges](../../../Tools/fit_hinges.hpp) keep the earlier backbone torsional
and elastic costs through their exact changes. No speed comparison is implied.

### Formal bounds and their limits

The [Lean proof](../../../Tools/JointAccommodation.lean) studies
E(x,y) = ax² + 2cxy + ky² − 2fx − 2gy, where x is a backbone mode and y
is a side mode. For k>0, a−c²/k>0, c≠0, f−cg/k≠0 and |x|≤R with R>0,
a joint minimizer strictly beats every held x=0 configuration. The residual
condition matters. At (a,k,c,f,g)=(2,1,1,1,1), both forces and the coupling
are nonzero, yet the held optimum is already a global optimum. This theorem
does not assert optimality of our discrete search.

A separate triangle bound gives at most 1.6 Å net movement per backbone atom
for 4 steps of at most 0.4 Å in a common Cartesian frame. The implementation
tests actual displacements of N, Cα, C and O, with the Cα centroid fixed.

The cap integral is 2π(1−cos α). For 0≤tight<loose≤π, accepted solid
angle shrinks strictly. A previous contact inside the tighter cone remains
accepted at fixed axis and unchanged other predicates. Under uniform angular
background this reduces accidental angular acceptance. It cannot establish
real partner precision or preserve a contact which changes geometry.

### Partner grading

The [cone filter](../../../Tools/fit_cone.hpp) retains eligible nonionic
contacts only at D–A 2.50 to <3.50 Å, H–A 1.50 to 2.50 Å, D–H···A ≥140°
and an outward acceptor half-angle of 70° (75° hydroxyl, 40° histidine).
These are model assumptions. Hydrogen placement is inferred. Flexible hydroxyl,
ammonium and histidine choices are per partner and need not admit a single
consistent proton arrangement. The ionic channel is unchanged.

We keep the previous measured heavy-atom screen without OXT as a fixed
reference. These are possible partners in a deposited pose, not directly
measured hydrogen bonds. An unsupported call lacks a match to that screen.
A site is correct if any predicted partner group matches. A wrong-only
partner on a measured positive counts as both a miss and a false call.
The separate pair calculation counts each unordered group pair once.

#### Previously empty sites

The original 217-site subset contains 31 sites with at least one reference
partner. The gate-only diagnostic filters the original held-wide living winner
in place. All other methods reoptimize. Precision divides matches by calls.
Recall divides them by reference positives. Wrong-only means a predicted site
also has a reference partner but the partner sets are disjoint.

| Method | Matches | Unsupported | Misses | Precision | Recall | Wrong only |
|---|---:|---:|---:|---:|---:|---:|
| proxy fixed | 9 | 0 | 22 | 100.0% | 29.0% | 0 |
| proxy live | 9 | 0 | 22 | 100.0% | 29.0% | 0 |
| held wide fixed | 22 | 38 | 9 | 36.7% | 71.0% | 3 |
| held wide live | 22 | 38 | 9 | 36.7% | 71.0% | 3 |
| gate only | 11 | 21 | 20 | 34.4% | 35.5% | 1 |
| held cone fixed | 11 | 25 | 20 | 30.6% | 35.5% | 1 |
| held cone live | 11 | 25 | 20 | 30.6% | 35.5% | 1 |
| joint wide fixed | 21 | 41 | 10 | 33.9% | 67.7% | 3 |
| joint wide live | 21 | 40 | 10 | 34.4% | 67.7% | 3 |
| joint cone fixed | 10 | 27 | 21 | 27.0% | 32.3% | 2 |
| joint cone live | 10 | 27 | 21 | 27.0% | 32.3% | 2 |

At the same original pose the gate removes 17 unsupported calls and 11
matches. Repacking under the filter brings 4 unsupported calls back in net
terms without recovering any additional matching site. Joint filtered living
retains 10 of the original 22 sites with the same partner and gains none.
Fewer unsupported predictions passes. Higher precision and preserved recall
both fail. The proxy makes few calls, which explains how it achieves high
precision without covering most measured positives.

Each cell below is matches / calls / reference positives on that target.
Blank precision for no calls and blank recall for no positives are represented
by null in the JSON. Counts are pooled before computing the main rates.

| Entry | Held wide | Gate only | Held cone | Joint cone |
|---|---:|---:|---:|---:|
| 1LE1 | 0/3/0 | 0/1/0 | 0/1/0 | 0/3/0 |
| 1L2Y | 0/2/0 | 0/0/0 | 0/1/0 | 0/0/0 |
| 1FSD | 4/15/4 | 1/9/4 | 1/10/4 | 0/10/4 |
| 1VII | 4/11/4 | 0/7/4 | 0/7/4 | 0/7/4 |
| 1CRN | 6/11/8 | 4/4/8 | 4/5/8 | 4/6/8 |
| 1PGB | 8/18/15 | 6/11/15 | 6/12/15 | 6/11/15 |

#### Unique group pairs

Cells are precision / recall. The full set has 179 distinct reference pairs,
30 touching the previously empty subset. Opposite-charge side pairs are
excluded on both sides of the nonionic diagnostic, including any dual roles.

| Method | Pairs on subset | All pairs | Subset without ions | All without ions |
|---|---:|---:|---:|---:|
| proxy fixed | 100.0% / 36.7% | 93.3% / 84.9% | 100.0% / 40.7% | 93.3% / 87.4% |
| proxy live | 100.0% / 36.7% | 94.4% / 84.9% | 100.0% / 40.7% | 94.4% / 87.4% |
| held wide fixed | 40.0% / 73.3% | 79.3% / 92.2% | 45.2% / 70.4% | 83.4% / 92.5% |
| held wide live | 40.0% / 73.3% | 80.1% / 92.2% | 45.2% / 70.4% | 84.3% / 92.5% |
| gate only | 36.0% / 30.0% | 79.8% / 48.6% | 50.0% / 22.2% | 88.3% / 47.7% |
| held cone fixed | 33.3% / 30.0% | 78.4% / 48.6% | 42.9% / 22.2% | 86.5% / 47.7% |
| held cone live | 33.3% / 30.0% | 78.4% / 48.6% | 42.9% / 22.2% | 86.5% / 47.7% |
| joint wide fixed | 38.9% / 70.0% | 78.4% / 91.1% | 43.9% / 66.7% | 82.3% / 90.8% |
| joint wide live | 38.9% / 70.0% | 79.5% / 91.1% | 43.9% / 66.7% | 83.6% / 90.8% |
| joint cone fixed | 28.6% / 26.7% | 77.6% / 50.3% | 33.3% / 18.5% | 85.0% / 48.9% |
| joint cone live | 28.6% / 26.7% | 77.4% / 49.7% | 33.3% / 18.5% | 84.8% / 48.3% |

For all pairs the joint cone model makes 115 calls with 89 matches versus
206 calls and 165 matches for the old held-wide model. Removing ions gives
84/99 versus 161/191 correct calls. Nonionic precision rises slightly on
that broader comparison, while recall drops from 92.5% to 48.3%.

#### Why the narrower screen misses measured contacts

A [post-grade diagnostic](../../../Tools/check_joint_screen.py) applies the
unchanged angle filter to the actual deposited heavy atoms. This does not
change the reference set or any grade. Only 98/179 broad-screen pairs meet
the stricter rule. It keeps 75/149 backbone pairs, 15/21 mixed and 8/9
side-only pairs. The 74 discarded backbone pairs include 69 failing the donor
angle, 47 failing the acceptor cone and 43 failing H–A distance. Causes
overlap. Donor angle alone rejects 17 and acceptor cone alone rejects 5.

On the original subset, 18/31 measured positives have a partner inside the
narrower screen on the deposited geometry. For every one of the 11 sites
lost in the filter-only comparison, none of its previously matching partners
passes the narrower test on the experimental geometry either. Neither screen
establishes actual hydrogen positions. This is evidence of a mismatch between
definitions. It cannot identify the physically correct screen by itself.

### Accommodation at fixed candidate and start

Freeze the candidate index and start at the prior heavy model's nearest
case, then compare all methods on that input. The primary contrast is held
cone versus joint cone. Cost is the common lag-free score. Internal Δ is the
change from the starting backbone. Final Å is distance from the reference
by Cα RMSD. Peak Δ is the largest unaligned backbone-atom displacement from
the input in the common frame. The Moves column counts accepted backbone steps.

| Target | Method | Cost | Clash | Polar | Internal Δ | Final Å | Peak Δ Å | Moves |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1VII | held wide live | 1.695 | 0.058 | 30.257 | 0.000 | 6.447 | 0.000 | 0 |
| 1VII | held cone live | 2.565 | 0.016 | 31.170 | 0.000 | 6.447 | 0.000 | 0 |
| 1VII | joint wide live | -0.733 | 0.032 | 27.937 | -0.082 | 6.445 | 0.139 | 4 |
| 1VII | joint cone live | 2.239 | 0.017 | 31.170 | -0.327 | 6.441 | 0.092 | 4 |
| 1CRN | held wide live | 173.253 | 84.581 | 68.605 | 0.000 | 8.115 | 0.000 | 0 |
| 1CRN | held cone live | 192.371 | 84.496 | 87.808 | 0.000 | 8.115 | 0.000 | 0 |
| 1CRN | joint wide live | 149.935 | 72.785 | 60.575 | -3.492 | 8.120 | 0.254 | 4 |
| 1CRN | joint cone live | 176.035 | 70.438 | 89.166 | -3.636 | 8.123 | 0.285 | 4 |
| 1PGB | held wide live | 184.151 | 91.800 | 85.041 | 0.000 | 8.994 | 0.000 | 0 |
| 1PGB | held cone live | 208.517 | 91.590 | 109.616 | 0.000 | 8.994 | 0.000 | 0 |
| 1PGB | joint wide live | 135.647 | 54.232 | 75.127 | -1.023 | 8.991 | 0.359 | 4 |
| 1PGB | joint cone live | 167.092 | 52.642 | 108.063 | -0.923 | 8.991 | 0.360 | 4 |

The 1CRN and 1PGB clash costs fall by 16.6% and 42.5%. The 1VII clash cost
starts close to zero and increases slightly, so this gate fails there. Total
scores fall on all three. RMSD changes by under 0.01 Å on these same starts.
The older hydration-exchange starts are also retained under
`closest.blind[pid].archive`. The zero-based primary vs older start indices
are 0/0 for 1VII, 0/1 for 1CRN and 2/0 for 1PGB.

Across the full 216-case archive, all 2,592 paired joint trajectories scored
lower than their matched held trajectories. Of those, 2,271 lowered clash
cost. The solver accepted 10,243 of 10,368 proposed movement slots. The
maximum individual backbone-atom displacement was 1.358 Å. The count
includes starts, variants and kink cases, not independent proteins.

### Blind selection and recognition

Each bank has 24 candidate structures. Pick rank is accuracy rank of the
lowest score, with 1 best. Old rank scores the identity of that choice
under the old held-wide living geometry. Pick Å is its final Cα RMSD.
Nearest rank is the score rank of the best available candidate. Within and
cross give correctly ordered pairs out of 84 and 192. Generator pick ranks
are among 8 each, in multi / base / frozen_hi order. Native is rank after
adding a reference probe to the candidate pool. Z uses population spread.

#### 1VII

| Method | Pick rank | Old rank of pick | Pick Å | Nearest rank | Within | Cross | By generator | Native | Z |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| proxy fixed | 1 | 1 | 6.447 | 1 | 42 | 60 | 2/1/8 | 1 | -2.29 |
| proxy live | 1 | 1 | 6.447 | 1 | 42 | 59 | 2/1/8 | 1 | -2.30 |
| held wide fixed | 7 | 7 | 7.804 | 2 | 53 | 57 | 2/1/3 | 1 | -1.63 |
| held wide live | 7 | 7 | 7.804 | 2 | 53 | 56 | 2/1/3 | 1 | -1.63 |
| held cone fixed | 7 | 7 | 7.804 | 2 | 55 | 61 | 2/1/3 | 1 | -1.55 |
| held cone live | 7 | 7 | 7.804 | 2 | 54 | 60 | 2/1/3 | 1 | -1.55 |
| joint wide fixed | 7 | 7 | 7.801 | 2 | 53 | 56 | 2/1/3 | 1 | -1.87 |
| joint wide live | 7 | 7 | 7.800 | 2 | 51 | 58 | 2/1/3 | 1 | -1.88 |
| joint cone fixed | 7 | 7 | 7.800 | 2 | 52 | 61 | 2/1/4 | 1 | -1.71 |
| joint cone live | 7 | 7 | 7.800 | 2 | 53 | 61 | 2/1/3 | 1 | -1.71 |

#### 1CRN

| Method | Pick rank | Old rank of pick | Pick Å | Nearest rank | Within | Cross | By generator | Native | Z |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| proxy fixed | 21 | 21 | 11.117 | 17 | 49 | 36 | 8/7/1 | 1 | -1.75 |
| proxy live | 21 | 21 | 11.117 | 17 | 49 | 36 | 8/7/1 | 1 | -1.75 |
| held wide fixed | 21 | 21 | 11.117 | 17 | 40 | 35 | 8/7/1 | 1 | -1.36 |
| held wide live | 21 | 21 | 11.117 | 17 | 40 | 35 | 8/7/1 | 1 | -1.36 |
| held cone fixed | 21 | 21 | 11.118 | 17 | 43 | 36 | 8/7/1 | 1 | -1.30 |
| held cone live | 21 | 21 | 11.118 | 17 | 43 | 36 | 8/7/1 | 1 | -1.30 |
| joint wide fixed | 21 | 21 | 11.116 | 17 | 40 | 35 | 8/7/1 | 1 | -1.50 |
| joint wide live | 21 | 21 | 11.117 | 17 | 43 | 36 | 6/7/1 | 1 | -1.51 |
| joint cone fixed | 21 | 21 | 11.117 | 17 | 41 | 37 | 8/7/1 | 1 | -1.41 |
| joint cone live | 21 | 21 | 11.118 | 17 | 42 | 37 | 8/7/1 | 1 | -1.42 |

#### 1PGB

| Method | Pick rank | Old rank of pick | Pick Å | Nearest rank | Within | Cross | By generator | Native | Z |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| proxy fixed | 14 | 14 | 11.957 | 22 | 31 | 56 | 4/5/7 | 1 | -2.02 |
| proxy live | 14 | 14 | 11.957 | 22 | 31 | 56 | 4/5/7 | 1 | -2.02 |
| held wide fixed | 14 | 14 | 11.957 | 23 | 31 | 57 | 4/5/7 | 1 | -1.60 |
| held wide live | 14 | 14 | 11.957 | 23 | 30 | 57 | 4/5/7 | 1 | -1.61 |
| held cone fixed | 14 | 14 | 11.957 | 24 | 26 | 60 | 4/7/7 | 1 | -1.51 |
| held cone live | 14 | 14 | 11.957 | 24 | 25 | 59 | 4/7/7 | 1 | -1.52 |
| joint wide fixed | 14 | 14 | 11.958 | 20 | 30 | 55 | 4/7/7 | 1 | -1.83 |
| joint wide live | 14 | 14 | 11.955 | 20 | 32 | 55 | 4/7/7 | 1 | -1.86 |
| joint cone fixed | 14 | 14 | 11.944 | 23 | 27 | 59 | 4/7/7 | 1 | -1.73 |
| joint cone live | 14 | 14 | 11.942 | 23 | 26 | 58 | 4/7/7 | 1 | -1.74 |

Every heavy arm picks the same case indices 3, 13 and 3 for 1VII, 1CRN
and 1PGB, respectively. Joint filtered living gives a closer final RMSD
than both prior controls only on 1PGB, where a change of 0.016 Å keeps
rank 14. Its advantage over the matched fixed control there is just
0.0028 Å. Joint living and fixed pick the same candidates. There is no
consistent selection benefit from adapting the couplings here.

The cross-generator pair gate passes on all three targets. Gains over
held-wide living are 5, 2 and 1 correctly ordered pairs, respectively,
with agreement still below 32% on every bank. Within-generator accuracy
beats both controls on none of the targets. Recognition is first in all
blind pools for all methods. The closest candidate wins none under the
primary model. The coarse control selects the nearest 1VII.

### Why the closer candidate loses

A [post-grade score breakdown](../../../Tools/check_joint_ranks.py) subtracts
the chosen score from the closest candidate's score, at each method's own
winning start. Positive values penalize the closer structure. The offset
contains the inherited energy terms, excluding inter-residue clash, polar
and disulfide costs. Scores under different screens have different meanings.

| Target | Held wide gap | Joint wide gap | Joint cone gap | Cone clash | Cone polar | Cone internal Δ | Cone offset |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1VII | 0.851 | 1.084 | 1.615 | −0.140 | 1.780 | 0.946 | −0.972 |
| 1CRN | 155.432 | 137.678 | 162.220 | 69.999 | 46.487 | −2.696 | 48.430 |
| 1PGB | 168.356 | 121.747 | 150.704 | 50.674 | 78.301 | 0.196 | 21.532 |

On 1PGB joint movement relieves substantial strain. The strict polar gap
then exceeds the remaining clash gap. On 1CRN the clash term is still
largest. On 1VII removing the polar term alone would reverse the displayed
comparison, but would not establish a new winner among the other candidates.
No rankings were changed after grading.

### Reference-informed kink sensitivity

Each entry is pick rank / reference rank for a 36-member pool plus the
separate probe for recognition. These are not blind folding outcomes.

| Kink pool | Proxy live | Held wide live | Held cone live | Joint wide live | Joint cone fixed | Joint cone live |
|---|---:|---:|---:|---:|---:|---:|
| 1LE1 | 32 / 35 | 32 / 35 | 32 / 35 | 32 / 35 | 32 / 35 | 32 / 35 |
| 1L2Y | 6 / 2 | 6 / 3 | 6 / 3 | 6 / 2 | 6 / 3 | 6 / 3 |
| 1FSD | 21 / 1 | 21 / 1 | 21 / 1 | 21 / 1 | 21 / 1 | 21 / 1 |
| 1VII | 26 / 1 | 26 / 1 | 26 / 1 | 25 / 1 | 26 / 1 | 26 / 1 |

The primary arm gives unchanged pick ranks against the earlier heavy model
on all kink pools. The probe is only 35th on 1LE1 and 3rd on 1L2Y. Results
on three reused blind targets are descriptive. Shared starts, pairs, sites and
kink reconstructions cannot supply independent replication.

### Validation and reproduction

The [source manifest](source.json) records the exact inputs and code. Its
pre-run source digest is
`04d0bcf4f40cbda8836091b8270181af0aa450cb0d0306eca0a5206da91139f1`.
The clean run used Python 3.11.2, NumPy 2.3.5, SciPy 1.17.0 and Apple clang 17
with contraction disabled. The synthetic checks include angular rejection,
unaltered ions, retention of a weaker valid atom, and the local gradient
against full finite differences. Directional derivative errors were 1.36e−7
and 2.22e−7. All 72 synthetic endpoints passed, including exactly matched
prior held-wide scores and positions.

The [Lean output](axioms.txt) covers ten declarations with warnings treated as
errors. Only propext, Classical.choice and Quot.sound appear. This geometry
audit is standalone and leaves the Foundation registry unchanged.

The independent geometry and scoring code recovered every fitted heavy endpoint
from its Cartesian coordinates. This covered 5,184 archive endpoints and another
288 probe and measured endpoints. The maximum internal energy error was
6.80e−12, bond-length error 4.29e−13 Å and pair-strength error 3.78e−15.
All 2,736 earlier proxy and held-wide starts reproduced their state,
score, clash, polar, I and K exactly. The independent proper-rotation SVD
check agreed with all 2,160 selected-start Cα distances to 1.60e−14 Å and
reproduced decisions, reference ranks and both pair rates.

The full source-locked replay matched all outputs and sidecars byte for
byte. The two descriptive post-grade checks also matched on replay.
The ranking check uses separate linear algebra. The measured-coordinate
diagnostic reuses the independent Python contact implementation.
These diagnostics do not enter optimization, model choice or the preregistered
decision rules.

Use fresh ignored output directories on the source lock. The post-run ranking
cross-check and comparison to tracked files use the results revision. The source
manifest includes the Git revision.

```sh
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
a=docs/audits/joint-fit
d=.lake/verification/joint-fit-reproduction
mkdir -p "$d"
export TMPDIR="$PWD/$d"
export LEAN_PATH="$(printf '%s:' .lake/packages/*/.lake/build/lib/lean).lake/build/lib/lean"
lean -DwarningAsError=true Tools/JointAccommodation.lean > "$d/axioms.txt"
for kind in gradient cone
do
  clang++ -std=c++17 -Wall -Wextra -Werror -O3 -ffp-contract=off \
    "Tools/test_fit_$kind.cpp" -o "$d/test-$kind"
  "$d/test-$kind"
done
python3 Tools/test_fit.py "$d"
python3 Tools/fit_study.py "$d/primary"
python3 Tools/fit_study.py "$d/replay"
diff -qr "$d/primary" "$d/replay"
# At the results revision
python3 Tools/check_joint_ranks.py "$d/primary" "$d/ranks.json"
python3 Tools/check_joint_screen.py "$d/primary" "$d/screen.json"
for f in "$d/primary/"* "$d/axioms.txt" "$d/ranks.json" "$d/screen.json"
do
  cmp "$f" "$a/$(basename "$f")"
done
(cd "$a" && shasum -a 256 -c *.sha256)
./foundationctl check --strict
```

| Artifact | SHA-256 |
|---|---|
| [axioms.txt](axioms.txt) | `63b06ea5eab2fd96877116df0c46c5e5e501c476f7601faff6701e8408efdab6` |
| [blind.json.gz](blind.json.gz) | `49c3459edf12215af9f1b7c76e8d77a5da5e193c131d2aa1fb37cd263b427298` |
| [choices.json](choices.json) | `89c867d1a528c4486deef1e94cb44468c47ffb4c58d2e624117decbcecd079cb` |
| [probe.json.gz](probe.json.gz) | `f92a7487c6e4ca7d1c4e0bc7c3f1a5c5deeaec1a39b0bbc1c0d17b6998653568` |
| [ranks.json](ranks.json) | `887144009c9e0924f2b0607da4cb21419e991dba93218ff4dbb1227527f18d4e` |
| [results.json](results.json) | `6943da24ec8cb44debdb805283add7219e23f5614ec02bd9335354426864c59f` |
| [screen.json](screen.json) | `3e0a0ff07e39f2b514155915d19b2aa610678c168cea2e83751bbd598d52cf1f` |
| [side-only.json.gz](side-only.json.gz) | `05703ec6069c67a0ac1842209b5c05e71822b17583725a3e612bd0b6ccf065d5` |
| [source.json](source.json) | `12fb7fe907fed0b216003e90128465348a489323798825334b12107f0e460994` |
