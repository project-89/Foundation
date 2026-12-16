---
doc_id: foundation-heavy-tips-001
version: 1.0.0
last_updated: 2026-12-16
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-heavy-tips-protocol-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, geometry, side-chains, sterics, hydrogen-bonds]
last_sync: 2026-12-16
sync_notes: Local fixed-archive comparison. No registry changes.
---


# What happens when we give side chains their shape back?

We asked whether a simple round shape hides useful contacts and invents
collisions, and whether restoring the shape helps us pick the right fold.
The first idea held up. The second came back mixed.

On measured backbones, the detailed model found more of the partners that
the experiment suggests. It also found plenty of plausible partners in the
wrong places. It cleared many spurious collisions, yet the new collisions
it introduced were sometimes more severe.

When choosing among imperfect candidates, the extra detail never beat the
simpler model given the same opportunity to rearrange. The correct shape
was easy to recognize when supplied. Finding the best available substitute
was much harder. Some candidates were close overall but still had tight
local pockets that the side chains could not fit into.

Next, test whether the side chains can fit those pockets at all. Start
with the worst local collisions, compare more freedom in the side chains
with a small amount of backbone movement, and keep checking the identity
of recovered partners. Counting satisfied groups alone can reward the
wrong arrangement.

## Technical Details & Receipts

### Scope and formal result

This is a fixed-backbone repacking and selection experiment on the existing
archive, with paired diagnostic and blind phases. No new fold was generated.
No neural model, sequence alignment or measured side-chain geometry entered
the blind worker. It used archived candidates, sequences and fixed old terms.
Reference probes and kink reconstructions remain separate from blind evidence.

The [Lean proof](../../../Tools/HeavyTipDistortion.lean) bounds the signed
gap error and gives exact directional criteria. Its planar example has equal
unit-radius sites at (4,0), (−2,2), (−2,−2) and a centered radius-3 proxy.
The side probe at (0,3) is falsely blocked. The front probe at (7,0) is in the
donor's open surface-gap window (0,2), beyond proxy reach. A quarter turn
changes the true judgments with the centroid fixed. No single proxy radius
at this center fixes both for the same window. A fully enclosing ball cannot
miss by insufficient reach. This is a hard-distance result, with no claim
about smooth energy, learned rates or uniqueness of a physical fold.

### What the measured structures establish

Use the initial living source, first-model chain A, six entries in this
archive, with OXT excluded for common coverage. Each of the 490 groups kept one
budget. Of 290 deficits (B>I), 60 had a possible internal partner (20.7%), 44
covered the entire modeled deficit, and 31 gained a partner absent from the same
screen on the proxy. Of 217 with no earlier credit, 31 had a geometric partner
(14.3%), including 28 possible hydrogen bonds, 5 ionic contacts and 13 mixed
side/backbone cases. Categories overlap. Only 22 of the 31 were exclusive to
resolved geometry. The remainder were also visible to the changed proxy screen.
Among the 24 with B≥0.5 and no credit, 8 had a partner, 5 unique to resolved
geometry, and 6 had full coverage. Including OXT leaves the main counts unchanged.
The frozen-source sensitivity found 31 of 214 previously empty, with 22 misses.

| Entry | Zero credit | Possible partner | Heavy only | All deficits | Partner | Fully covered |
|---|---:|---:|---:|---:|---:|---:|
| 1VII | 43 | 4 | 0 | 55 | 9 | 7 |
| 1CRN | 44 | 8 | 6 | 58 | 18 | 11 |
| 1PGB | 56 | 15 | 15 | 74 | 22 | 17 |
| 1LE1 | 20 | 0 | 0 | 24 | 0 | 0 |
| 1L2Y | 15 | 0 | 0 | 22 | 5 | 3 |
| 1FSD | 39 | 4 | 1 | 57 | 6 | 6 |

These are geometry-screen positives, with inferred amide H, approximate side rays
and sequence separation ≥3. Protonation, water bridges and occupancy are unresolved.
On the measured common backbones, 101 of 121 mixed and 51 of 59 side-only positive
terms cleared completely. That removes 6.8115 of 6.9801 cost (97.6%). All 36
backbone terms remained. The measured heavy score still includes unlinked cystine costs.

### What can be said about the archived candidates

There are 72 blind candidates and 144 reference-informed kink candidates, not 216
independent measured structures. The same six experimental structures provide the
only measured side coordinates. Every archived winning start in both source arms
is audited in audit.json.gz. Transfer of measured side vectors by the local N–Cα–C
frame is a reference-informed diagnostic. It is neither a blind prediction nor
evidence that a particular experimental contact exists in a decoy.

| Closest old living candidate | Zero-credit groups with transferred partner | BB cost | Mixed cost | Side cost | Cleared side terms | Cleared share of total cost | New full cost |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1VII | 1/69 | 0.007 | 0.125 | 0.121 | 6/25 | 4.71% | 8.52 |
| 1CRN | 7/67 | 8.143 | 17.766 | 6.794 | 95/411 | 3.16% | 295.86 |
| 1PGB | 9/85 | 2.309 | 14.035 | 5.029 | 124/398 | 9.82% | 255.42 |

The backbone-only shares are 2.67%, 24.90% and 10.80%. A coarse side term clears
only if the entire corresponding group pair is clear. A surviving group can still
change in severity. Extra atoms can introduce multiple new exclusions. Across the
living panels, 216/5,668 previously empty groups have a transferred partner on blind
candidates and 239/5,949 on kink candidates. The audit tracks newly created costs
as well as disappearing terms.

### Matched side-chain recovery on measured backbones

Only after the blind ranking and reference probe predictions were sealed, the
[side-only test](../../../Tools/tip_controls.py) took measured backbone N, Cα, C,
O and the archived probe initialization. It sealed its own choices before
opening the measured side contacts. Match by partner residue and group, allowing
equivalent tips. A predicted contact absent in the deposited pose could still be
possible in a different conformation.

| On 217 originally empty groups | Proxy fixed | Proxy living | Atom fixed | Atom living |
|---|---:|---:|---:|---:|
| Groups with any predicted partner | 9 | 9 | 60 | 60 |
| Same partner as observed, out of 31 | 9 | 9 | 22 | 22 |
| Recovered heavy-only misses, out of 22 | 0 | 0 | 13 | 13 |
| Covered with a matching partner present | 6 | 6 | 18 | 18 |
| Predictions with no partner in common | 0 | 0 | 38 | 38 |
| Still empty despite observed partner | 22 | 22 | 6 | 6 |
| Old unsupported clash groups cleared, out of 123 | 49 | 49 | 113 | 113 |
| New unsupported clash groups | 23 | 21 | 69 | 65 |
| Total unsupported clash cost | 1.713 | 1.471 | 3.121 | 1.738 |

The last three rows cover all inter-residue exclusions, independent of the 217.
The atom living model leaves 10 old unsupported groups and introduces 65,
versus 74 plus 21 for proxy living. Count falls from 95 to 75, while cost
increases. Same-partner recovery rises from 29.0% to 71.0%, but only 22 of
60 atom predictions share a measured partner. Of the 31 measured positives,
6 remain empty and 3 receive only other partners. A group that has any match
can still carry other unsupported contacts.

### Blind repacking at historical closest starts

These are paired comparisons at each historical closest candidate's exact
start. The archive and the matched proxy use different contact rules. The
latter isolates geometry under a shared screen. The comparison keeps the
original burial, other scores and backbone fixed, including old hydrophobic
and directional terms. The detailed model replaces the clash and polar
readouts. Its absolute costs depend on site counts, radii and masses.

| Target | Deficits archive / proxy / atom | Empty archive / proxy / atom | Clash archive / proxy / atom | Deep contacts archive / proxy / atom | Atom group removals / additions |
|---|---:|---:|---:|---:|---:|
| 1VII | 77 / 81 / 78 | 69 / 78 / 74 | 0.253 / 0.037 / 0.058 | 13 / 5 / 3 | 15 / 6 |
| 1CRN | 75 / 86 / 85 | 67 / 69 / 68 | 32.703 / 26.623 / 83.177 | 324 / 293 / 333 | 61 / 90 |
| 1PGB | 109 / 124 / 106 | 85 / 100 / 91 | 21.374 / 18.417 / 94.064 | 280 / 254 / 317 | 110 / 60 |

Only 1PGB has fewer deficits versus both controls. No target lowers clash
cost versus both. Atom living finds at least some credit for 1, 10 and 20
previously empty groups, respectively, yet also loses old partners. No such
decoy group has a measured true label.

### Choosing among candidates

Each blind pool has 24 candidates. Lower pick rank and Cα RMSD in Å are
better. Nearest rank is the score rank of the most accurate candidate.
Within and cross count correctly ordered pairs out of 84 and 192. Generator
ranks show the accuracy ranks of separate picks among 8 each in multi,
base, frozen_hi order. Native rank includes the reference, making 25.
The Z-score uses the population standard deviation of the 24 candidates.
L and F identify source backbones. Fixed and live identify the new coupling.

| Target | Arm | Pick rank | Pick Å | Nearest rank | Best Å | Within | Cross | Generator ranks | Native rank | Z |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---:|
| 1VII | L_archive | 7 | 7.804 | 2 | 6.447 | 44 | 54 | 2/1/4 | 1 | -2.28 |
| 1VII | L_proxy_fixed | 1 | 6.447 | 1 | 6.447 | 42 | 60 | 2/1/8 | 1 | -2.29 |
| 1VII | L_proxy_live | 1 | 6.447 | 1 | 6.447 | 42 | 59 | 2/1/8 | 1 | -2.30 |
| 1VII | L_atom_fixed | 7 | 7.804 | 2 | 6.447 | 53 | 57 | 2/1/3 | 1 | -1.63 |
| 1VII | L_atom_live | 7 | 7.804 | 2 | 6.447 | 53 | 56 | 2/1/3 | 1 | -1.63 |
| 1VII | F_atom_live | 1 | 6.446 | 1 | 6.446 | 44 | 60 | 3/1/5 | 1 | -1.54 |
| 1CRN | L_archive | 21 | 11.118 | 17 | 8.113 | 41 | 30 | 8/7/1 | 1 | -1.95 |
| 1CRN | L_proxy_fixed | 21 | 11.117 | 17 | 8.115 | 49 | 36 | 8/7/1 | 1 | -1.75 |
| 1CRN | L_proxy_live | 21 | 11.117 | 17 | 8.115 | 49 | 36 | 8/7/1 | 1 | -1.75 |
| 1CRN | L_atom_fixed | 21 | 11.117 | 17 | 8.115 | 40 | 35 | 8/7/1 | 1 | -1.36 |
| 1CRN | L_atom_live | 21 | 11.117 | 17 | 8.115 | 40 | 35 | 8/7/1 | 1 | -1.36 |
| 1CRN | F_atom_live | 21 | 11.088 | 20 | 8.084 | 32 | 34 | 8/7/4 | 1 | -1.26 |
| 1PGB | L_archive | 19 | 12.608 | 21 | 8.993 | 30 | 55 | 4/6/7 | 1 | -2.07 |
| 1PGB | L_proxy_fixed | 14 | 11.957 | 22 | 8.994 | 31 | 56 | 4/5/7 | 1 | -2.02 |
| 1PGB | L_proxy_live | 14 | 11.957 | 22 | 8.994 | 31 | 56 | 4/5/7 | 1 | -2.02 |
| 1PGB | L_atom_fixed | 14 | 11.957 | 23 | 8.994 | 31 | 57 | 4/5/7 | 1 | -1.60 |
| 1PGB | L_atom_live | 14 | 11.957 | 23 | 8.994 | 30 | 57 | 4/5/7 | 1 | -1.61 |
| 1PGB | F_atom_live | 18 | 12.390 | 24 | 8.998 | 33 | 57 | 4/5/7 | 1 | -1.29 |

Atom living selects a closer 1PGB than the historical run, exactly matching
the repacked proxy. It loses the proxy's closest 1VII selection. Native
recognition holds across all 3 primary targets. Within-generator ordering
beats both controls only on 1VII, cross-generator only on 1PGB. The latter
is just one pair ahead of the repacked proxy. No target improves both.
Changing the source backbone can reverse the 1VII outcome.

Across both source arms and all distinct controls and probes, living updates
change 421/2,964 paired final state vectors. Primary atom living and atom fixed
choose identical candidates and starts for all 3 blind targets. Success in the
living arm cannot be attributed to adapting the couplings on this evidence.
There are too few independent targets for a significance claim. Even a 3/3
one-sided sign test with independent fair signs only reaches 0.125.

### Sulfur pairing on 1CRN

Measured SSBOND pairs are 3–40, 4–32 and 16–26, at 2.004, 2.035 and
2.051 Å. On measured atoms, masking the assigned S–S and cross S–Cβ
exclusions moves the common clash cost from 2.00844 to 0.00092. On measured
backbone alone, atom living predicts 4–32 and 16–26. Proxy living finds
3–40. These assignments were made without the deposited map.

On the blind bank, the ordinary archive and the archive with its sulfur score
removed both pick rank 21. With and without optional sulfur matching, the
matched proxy and atom models, fixed and living, also pick rank 21 and
recognize the probe first. With pairing allowed, 9 of 24 atom living candidates
at their winning starts have a link. Only 1 candidate carries a deposited pair.
The closest has 3–40, the chosen decoy has none, and the reference probe has
16–26. At the historical closest start, allowing the link moves clash cost from
83.177 to 81.386. Cross ordering goes from 35 to 33 of 192. The raw links in
results.json use zero-based positions. Optional matching is not a complete
oxidation constraint. Old archived backbone motion still reflects old chemistry.

### Secondary kink panel

The reference-informed pools have 36 members each. The living-source archive,
matched proxy living, atom fixed and atom living all pick accuracy ranks 32, 6,
21 and 26 for 1LE1, 1L2Y, 1FSD and 1VII. Reference ranks move from 34, 1, 1, 1
in the archive to 35, 3, 1, 1 in atom living. The clean blind-bank recognition
result does not extend to these near-reference perturbations.

### Post-grade explanation of the ranking losses

The [descriptive decomposition](../../../Tools/check_tip_pressure.py) compares
the best available structure to the chosen one on the primary atom-living
score, each at its own selected start. Positive entries penalize the closest.
The max column retains only the largest exclusion cost per pair of groups.
The rest of clash cost is repeated. This is an algebraic breakdown of sealed
scores, with no change to ranking or optimization.

| Target | Total difference | Clash | Max per group pair | Repeated | Polar | Other fixed terms |
|---|---:|---:|---:|---:|---:|---:|
| 1VII | 0.851 | -0.756 | -0.649 | -0.107 | 2.508 | -0.901 |
| 1CRN | 155.432 | 84.083 | 71.047 | 13.036 | 22.913 | 48.436 |
| 1PGB | 168.356 | 91.337 | 55.040 | 36.297 | 55.498 | 21.521 |

For 1VII the closest fold is better on clash and other fixed terms. Its
polar shortfall reverses the choice. On 1CRN and 1PGB all three components
disfavor the closest fold. Even setting repeat contributions to zero in
this comparison leaves large costs. At the historical closest 1PGB start,
the number of distinct groups with ≥0.4 Å penetration drops from 195 proxy
to 165 atom while the single-largest-per-pair sum rises from 17.02 to 57.01.
This shows sensitivity to severity, geometry, radii and mass conventions.
It does not establish which collisions are real. A useful next test would
compare the best attainable local clearances from a wider side-chain grid
with the effect of bounded backbone adjustment, on the same starts.

### Checks and replay

* [Audit plan](audit-protocol.md) at `53cb4f631`, measured results at
  `6ef101138`, [prediction plan](protocol.md) and code locked at
  `eef0947eed71fcd0f297d79c807bbeac43666a93`.
* The single cold review found no decision blocker. Before locking, the
  secondary audit was corrected to count distinct groups and separate
  retained and introduced clashes. There was no adjustment after ranking.
* The pre-run code bundle hash is
  `5495c0991c0b1147c7692cba949bc93059dabaab4074f7deebbefc78f1381029`.
  The [driver](../../../Tools/tip_study.py) seals all starts and choices
  before opening separate reference packets. The fixed earlier results
  were known during study design. No external validation set was added.
* Both clean audit runs and both clean prediction runs matched byte for byte,
  including the sidecars. An independent Python reconstruction agreed on
  all 5,928 distinct candidate/probe endpoint calculations to a maximum
  absolute error of 3.98e−13. The sulfur optimum gap was zero.
  The post-grade breakdown also replayed exactly. State files omit identical
  sulfur-on duplicates for sequences without eligible pairs. Backbone and
  fixed fields are indexed into the pinned archive by source, case and start.
* The builder passed 426 synthetic geometry and rigid-motion checks.
  The pair tests and 48 synthetic packing replays passed.
  All 9 Lean statements compiled with warnings as errors, with only
  `propext`, `Classical.choice` and `Quot.sound` reported. This is a
  standalone audit proof outside the Foundation registry.

Use the specified clean revisions and fresh ignored output directories.
The source manifest embeds the lock commit. Use the results revision for
the post-grade diagnostic and the receipt comparisons.

```sh
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
a=docs/audits/heavy-tips
d=.lake/verification/tip-reproduction
mkdir -p "$d"
export TMPDIR="$PWD/$d"
# At the audit lock
python3 Tools/tip_audit.py "$d/audit"
# At the prediction lock
export LEAN_PATH="$(printf '%s:' .lake/packages/*/.lake/build/lib/lean).lake/build/lib/lean"
lean -DwarningAsError=true Tools/HeavyTipDistortion.lean > "$d/axioms.txt"
for part in builder pair
do
  clang++ -std=c++17 -ffp-contract=off -O3 -Wall -Wextra -Werror \
    "Tools/test_tip_$part.cpp" -o "$d/test-$part"
  "$d/test-$part"
done
python3 Tools/test_tip_packing.py "$d"
python3 Tools/tip_study.py "$d/first"
python3 Tools/tip_study.py "$d/second"
diff -qr "$d/first" "$d/second"
# At the results revision
python3 Tools/check_tip_pressure.py "$d/first" "$d/pressure.json"
for f in "$d/audit/"* "$d/first/"* "$d/pressure.json" "$d/axioms.txt"
do
  cmp "$f" "$a/$(basename "$f")"
done
(cd "$a" && shasum -a 256 -c *.sha256)
./foundationctl check --strict
```

| File | SHA-256 |
|---|---|
| [audit-summary.json](audit-summary.json) | `e0323747b242820805524782d18a35d20dbdafbce49d48fbcdfd045faec4a215` |
| [audit.json.gz](audit.json.gz) | `954be236021af25aabfed634f78d50e1cb68e845f7fadca581bd11465278cc29` |
| [axioms.txt](axioms.txt) | `444284fb130c490af5340fa24f7c9a605eb0e891e691e3d09d145c247de90eb5` |
| [blind.json.gz](blind.json.gz) | `40d415a54cd9fc901a284915432105265b8481d00a724f60a033c789c7adea60` |
| [choices.json](choices.json) | `3f337317c6dc9236a3931ebeb15822dd00ca8d42adcdcc3cb577abcd2bb7cb0b` |
| [matched.json.gz](matched.json.gz) | `e5983747b23be18d8f9fc8fabc9770ce76cfec9bee9d293883df5577bc85cc0f` |
| [pressure.json](pressure.json) | `7ee8fdcf36f897ef2f3256e4449ce2da911d87aa1b56b4b0f8654138f360f1a1` |
| [probe.json.gz](probe.json.gz) | `263ecdb6dd239f3cee4be39621dccd2ea07c0ea25b14a1da8d772e5c58e90e54` |
| [results.json](results.json) | `07da89ed1f4e725a0685b59b7bf3b2c0ef1430ce75ab51cb1f957beb5af93f75` |
| [side-only.json.gz](side-only.json.gz) | `0e55fb734210e1c24d75bf534ad68858f32106e9fc88b8faa5730b874cc2bd04` |
| [source.json](source.json) | `85257934016648073115bf2deda47b804d9c156f35185adb0c9d51eaf523c756` |
