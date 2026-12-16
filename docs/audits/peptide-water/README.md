---
doc_id: foundation-peptide-water-001
version: 1.0.0
last_updated: 2026-12-16
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-peptide-water-protocol-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, geometry, LP100, selection, water]
last_sync: 2026-12-16
sync_notes: Local fixed-archive comparison and mechanical proof. No registry changes.
---

# Better joints, uneven choices

We asked whether promising shapes were losing because their peptide joints
were stuck out of plane, and whether the model was paying repeatedly for
hiding the same patch from water.

The mechanical repair worked. The strained joints moved much closer to flat
while the overall shapes stayed close to where they started. That alone left
every winning shape unchanged. The scoring changes gave a mixed result.
They picked the closest available shape in one pool, improved another pick,
and made the remaining pick worse. Fixed contacts picked the same shapes
as changing contacts under the combined rule.

The clearest clue came from the water penalty. The winning shape in the
successful pool left more of its backbone exposed. It could get away with
finding partners for a smaller share of the groups it buried. In both missed
pools the closest shape actually paired a larger share. Those shapes buried
so much more that they still paid more in total. They also carried more
twist strain and crowding. A lower water bill can reward an open shape
even when its internal packing is poor.

Next, test whether the model rewards a buried group for replacing a water
partner with a well-placed internal partner. Compare shapes with similar
amounts buried, then check whether any gain transfers across different
degrees of burial. Keep the existing crowding and twist checks. The evidence
here supports a better choice among existing shapes on one target. Even
that shape was still far from the measured fold.

## Technical Details & Receipts

### What was locked

Local [protocol](protocol.md) at `15f3961e79c8dca8d42be2f0799ff54e80e9d949`,
following the [historical diagnosis](diagnosis.json) at `fc6e40843` and the
[previous study](../coupled-twist/README.md) at `c264b2567`. One independent
pre-run review found no blocking physics, formal, leakage or grading defect.
No second review was needed. The same archive informed the hypothesis.
This tests new relaxation and a blind choice procedure on familiar pools.
It does not establish out-of-sample prediction or folding from sequence.

* The 72 blind candidates comprise 24 for each of 1VII, 1CRN, 1PGB. Each pool
  contains 8 from each LP100 generator. The 144 reference-derived kink cases
  remain separate. Six rebuilt probes enter recognition only.
* A is additive, B limits nonpolar credit, P adds only the unpaired polar cost,
  C does both. The digit 0 locks ω, 1 makes it mobile. Each has living,
  high frozen and initially optimal frozen (local) strengths. Frozen schedules
  serve only as controls. The added P control isolates the source of a switch.
* 222 × 24 × 3 = 15,984 trials with 32 sweeps each, including the probes.
  The [worker](../../../Tools/water_model.py) uses sequence and input torsions,
  shared constants and a starting phase. The [driver](../../../Tools/water_study.py)
  seals candidate coordinates, phases, terms, traces and all choices before
  accessing probe torsions. Measured structures enter only after probe sealing.
* Primary scores use equilibrium contacts under the indicated law and the old
  LP099 cosine cost at final ω. The mobile optimizer uses a harmonic trans
  spring. Its stiffness matches the cosine curvature. Repeating the ranks
  with a harmonic score changed **0/72** blind winner identities. The finite
  schedule-dependent readout changed **28/72**, including all three C1
  frozen-high winners, so it is kept separate.
* IDs are zero-based within each pool. Ranks start at 1. Errors are Cα RMSD
  in Å after proper rigid alignment. Energy units are internal model units.

### Before the new relaxation

[Independent reconstruction](../../../Tools/water_diagnosis.py) evaluated
the old living endpoints. Each row is the closest ID minus the original
winner. Lower scores win. “Sharing” is the extra credit removed when partners
draw on a common residue budget, already included in the cap column.

| Target | IDs | Original gap | Cap change | Sharing | Polar change | Both, fixed geometry |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1VII | 15 − 13 | +7.20 | −4.70 | −1.83 | −7.03 | −4.53 |
| 1CRN | 20 − 11 | +157.57 | +5.66 | +4.28 | +9.13 | +172.37 |
| 1PGB | 20 − 15 | +117.84 | +2.73 | +1.97 | +28.01 | +148.58 |

On 1VII the winner had 15 residues with multiple favorable partners versus 9
in the nearest candidate. Independent partner saturation accounts for about
2.86 of the 4.70 gap change. Sharing accounts for the remaining 1.83. Neither
correction alone reversed that pair on the old fixed geometry. The other
pools already favored their nearest candidates in the nonpolar term. They
had **more** to lose under saturation. The historical reconstruction matched
the nonpolar and cooperative H-bond terms within 5e−13. These data show
repeated credit without establishing a quadratic scaling law for real folds.

### Releasing the peptide plane

Primary A0 → A1 living, keeping both candidate identities fixed in each
contrast. The old high-strain IDs were 19, 20, 20. The nearest 1VII candidate
in the previous living run was **15**, a separate low-strain case. Trans
errors below are absolute deviations in degrees. The last two columns compare
the mobile output to the input against the measured reference.

| Target and ID | RMS ω | Peak ω | Count >30° | Cα input → final | Distant O input → final |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1VII 19 | 23.98 → 9.38 | 69.45 → 24.34 | 8 → 0 | 6.435 → 6.475 | 8.518 → 8.461 |
| 1CRN 20 | 27.15 → 9.41 | 72.85 → 28.79 | 14 → 0 | 8.093 → 8.106 | 10.054 → 10.487 |
| 1PGB 20 | 17.23 → 4.46 | 43.98 → 13.42 | 6 → 0 | 8.963 → 8.988 | 10.155 → 10.117 |

| Fixed comparison | ω gap A0 → A1 | φψ gap A1 | Clash gap A0 → A1 | Bend gap A1 | Net gap A0 → A1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1VII 19 − 13 | 71.70 → 11.32 | 47.17 | 18.97 → 21.78 | 4.76 | 124.82 → 74.60 |
| 1CRN 20 − 11 | 118.22 → 14.55 | 45.61 | 25.92 → 32.28 | 3.86 | 157.57 → 63.63 |
| 1PGB 20 − 15 | 59.56 → 3.30 | 40.73 | 16.01 → 17.63 | 1.33 | 117.84 → 57.25 |

All three pass the angle, reduction, and shape criteria.
The ω penalty also lost its place as the largest positive mechanical cost.
**None eliminates the ω gap.** The largest remaining positive
mechanical gap is φψ in each case. The clash disadvantage increased on each.
With A1 the three shapes themselves moved 0.608, 0.491, 0.454 Å after fitting,
and distant oxygen vectors moved 2.341, 2.213, 2.009 Å respectively. Small
changes in error against a remote reference can coexist with local motion.

Across all 72 start-selected blind endpoints, A0 had 142 peptide deviations
above 30°, A1 and C1 had none. P1 had 2 on 1CRN. The cap allows initially
large deviations to persist. It treats the archive as trans-seeking and does
not model cis equilibria. All 72 C1 living endpoints stayed inside the
predefined error tolerances. The largest increases in reference Cα and O
error were 0.152 and 0.420 Å. The largest self-relative O change was 3.936 Å.

### Blind selection and recognition

Each cell gives **ID · rank by closeness out of 24 · RMSD in Å** of the
energy winner. All 72 primary rebuilt probe ranks were **1/25**, including
every fixed control. Recognition does not distinguish those models.
Under C1 living the rebuilt probes had RMSD 0.709, 1.294, 2.033 Å, and
the best blind shapes available had RMSD 6.435, 8.118, 8.990 Å. The latter
ranked 1st, 17th, 20th by score. This is a substantial candidate-quality gap.

| Arm | 1VII | 1CRN | 1PGB |
| --- | --- | --- | --- |
| A0 living | 13 · 24 · 10.109 | 11 · 20 · 11.023 | 15 · 19 · 12.592 |
| A1 living | 13 · 24 · 10.123 | 11 · 20 · 11.023 | 15 · 19 · 12.575 |
| B0 living | 11 · 21 · 9.490 | 11 · 20 · 11.035 | 15 · 19 · 12.601 |
| B1 living | 11 · 21 · 9.477 | 11 · 20 · 11.033 | 15 · 19 · 12.573 |
| P0 living | 15 · 1 · 6.457 | 9 · 6 · 9.202 | 15 · 19 · 12.689 |
| P1 living | 15 · 1 · 6.452 | 13 · 22 · 11.133 | 3 · 14 · 11.957 |
| C0 living | 15 · 1 · 6.442 | 13 · 21 · 11.134 | 15 · 19 · 12.694 |
| C1 living | 15 · 1 · 6.435 | 13 · 22 · 11.137 | 3 · 14 · 11.957 |
| A0 frozen | 10 · 13 · 8.356 | 9 · 6 · 9.174 | 15 · 19 · 12.581 |
| A1 frozen | 13 · 24 · 10.109 | 11 · 20 · 10.980 | 15 · 18 · 12.355 |
| B0 frozen | 13 · 24 · 10.109 | 9 · 6 · 9.164 | 15 · 19 · 12.582 |
| B1 frozen | 13 · 24 · 10.108 | 2 · 24 · 11.504 | 15 · 19 · 12.425 |
| P0 frozen | 15 · 1 · 6.420 | 13 · 21 · 11.105 | 15 · 19 · 12.599 |
| P1 frozen | 15 · 1 · 6.435 | 13 · 21 · 11.110 | 3 · 14 · 11.959 |
| C0 frozen | 15 · 1 · 6.429 | 13 · 21 · 11.109 | 3 · 14 · 11.980 |
| C1 frozen | 15 · 1 · 6.432 | 13 · 21 · 11.115 | 3 · 14 · 11.959 |
| A0 local | 10 · 13 · 8.438 | 11 · 20 · 11.042 | 15 · 19 · 12.611 |
| A1 local | 10 · 13 · 8.441 | 11 · 20 · 11.040 | 15 · 19 · 12.599 |
| B0 local | 13 · 24 · 10.148 | 11 · 20 · 11.039 | 15 · 19 · 12.594 |
| B1 local | 13 · 24 · 10.145 | 11 · 20 · 11.038 | 15 · 19 · 12.574 |
| P0 local | 15 · 1 · 6.444 | 13 · 22 · 11.175 | 15 · 19 · 12.704 |
| P1 local | 10 · 15 · 8.508 | 13 · 22 · 11.161 | 3 · 14 · 11.936 |
| C0 local | 15 · 1 · 6.446 | 13 · 22 · 11.183 | 15 · 19 · 12.690 |
| C1 local | 15 · 1 · 6.450 | 13 · 22 · 11.170 | 3 · 14 · 11.936 |

A1 living vs A0 living changed no winners. P1 living and C1 living chose
the same IDs. C1 living, frozen and local also chose the same IDs. The
single P0 living improvement to 6th on 1CRN disappeared on mobilizing ω
or adding the cap. The P1 local control missed ID 15 on 1VII. Combined
performance and living separation **both fail** the preregistered tests.

To separate motion from choice, evaluate the A1 pick on the C1 endpoint
for that same ID. Positive means an improvement in Å, living for both.

| Target | Different choice | Motion of old pick | Total RMSD gain |
| --- | ---: | ---: | ---: |
| 1VII | +3.728 | −0.039 | +3.688 |
| 1CRN | −0.058 | −0.056 | −0.114 |
| 1PGB | +0.687 | −0.069 | +0.618 |

The successful 1VII pick was already closest at input (6.432 Å). Changing
which structure was chosen accounts for the gain. The C1 improvement on 1PGB is
partial, with a remaining 2.967 Å gap to the best available candidate.

### Same-generator and cross-generator tests

Each cell gives **within / across** pair agreement in percent (84 / 192
pairs per target). Tied scores receive half credit. These are dependent pairs.
No inference treats them as independent replications.

| Arm | 1VII | 1CRN | 1PGB |
| --- | ---: | ---: | ---: |
| A1 living | 35.7 / 24.0 | 57.1 / 18.8 | 45.2 / 32.3 |
| B1 living | 46.4 / 26.0 | 58.3 / 20.3 | 47.6 / 32.8 |
| P1 living | 47.6 / 27.6 | 56.0 / 18.2 | 35.7 / 26.6 |
| C1 living | 48.8 / 30.7 | 51.2 / 17.2 | 38.1 / 27.1 |
| C1 frozen | 48.8 / 31.3 | 42.9 / 16.7 | 33.3 / 29.2 |
| C1 local | 50.0 / 30.2 | 54.8 / 17.7 | 31.0 / 26.0 |

The cap alone with mobile joints improved both ordering measures on all
three targets over A1 living. That did not get the best shape to the top
on any target. Adding polar cost improved both measures over A1 on 1VII
but reduced them on both other targets. On 1PGB a better single winner
coexisted with worse pair ordering.

For each original generator separately, **ID · winner / best available
RMSD in Å**. The generator called frozen_hi identifies how a candidate
was made. All these rows use living strengths during the new relaxation.

| Arm | Target | Multi | Base | Frozen high |
| --- | --- | --- | --- | --- |
| A1 | 1VII | 6 · 9.410 / 7.523 | 13 · 10.123 / 6.419 | 20 · 7.450 / 6.475 |
| A1 | 1CRN | 5 · 9.713 / 9.377 | 11 · 11.023 / 9.185 | 20 · 8.106 / 8.106 |
| A1 | 1PGB | 6 · 13.119 / 10.128 | 15 · 12.575 / 9.787 | 22 · 11.876 / 8.988 |
| C1 | 1VII | 3 · 7.797 / 7.568 | 15 · 6.435 / 6.435 | 20 · 7.427 / 6.475 |
| C1 | 1CRN | 2 · 11.708 / 9.427 | 13 · 11.137 / 9.226 | 20 · 8.118 / 8.118 |
| C1 | 1PGB | 3 · 11.957 / 10.186 | 15 · 12.643 / 9.866 | 22 · 11.895 / 8.990 |

On 1CRN C1 actually chose the closest ID in its own frozen-high generator.
It lost when merged with the other generators. On 1PGB even the local
comparison inside that generator missed the closest structure.

### Why the polar cost changes the winner

The [post-run decomposition](effects.json) uses saved starts and does not
change any decision. On 1VII at A1 living geometries, ID 15 minus 13 was
+7.580. Adding only the polar cost gave +0.426. Letting P1 relax from the
same starts gave −1.003, with ID 11 still winning the pool. Repeating the
sealed start choice under P1 gave −1.662 and ID 15 won. B1 alone left
+2.626. C1 gave −6.325. This separates a change in score on a fixed
structure from the way the structure responds.

For C1 living, compare the nearest shape to the **actual winner** on each
missed pool. For 1VII compare the new winner to the displaced A1 winner.
Let S = Σ B be total fractional burial and U = Σ(Bu)/S the unmet share.
The score difference decomposes exactly as
Δ(1.60 SU) = 1.60 mean(U) ΔS + 1.60 mean(S) ΔU. Means are over the two
candidates. This is an accounting identity. It cannot establish causation.

| IDs, nearer first | S near / other | Unmet share near / other | Burial contribution | Share contribution | Polar gap | Full gap |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII 15 − 13 | 18.01 / 26.62 | 95.3% / 86.5% | −12.54 | +3.14 | −9.40 | −6.33 |
| 1CRN 20 − 13 | 52.99 / 28.21 | 70.1% / 83.5% | +30.44 | −8.71 | +21.73 | +86.61 |
| 1PGB 20 − 3 | 63.08 / 17.37 | 76.3% / 95.4% | +62.76 | −12.27 | +50.50 | +92.14 |

In all three pairs **total burial sets the sign** of the penalty difference,
and the unmet fraction pushes the other way. Removing the polar charge at the
same final geometry still leaves gaps of +64.88 and +41.65 on the two misses.
Their φψ and clash gaps are +39.93 and +32.23 on 1CRN, +46.11 and +18.99 on
1PGB. Exposed groups in this proxy have no unmet cost. This suggests comparing
exchange of water and internal bonds at matched burial before changing any
coefficient. These pairwise observations cannot establish that every open
candidate is favored, nor that burial normalization alone would fix selection.

### Separate kink stress tests

These cases originate from reference perturbations. Keep them separate from
blind selection. The choices are out of 36 and rebuilt probe ranks out of 37.
The two arms below use living strengths.

| Target | Choice rank A0 → C1 | C1 chosen / closest Å | C1 within / across % | Probe A0 → C1 |
| --- | ---: | ---: | ---: | ---: |
| 1LE1 | 32 → 32 | 5.013 / 1.579 | 53.5 / 59.7 | 33 → 36 |
| 1L2Y | 9 → 6 | 4.097 / 3.447 | 60.6 / 52.8 | 3 → 3 |
| 1FSD | 36 → 36 | 10.243 / 4.633 | 47.0 / 44.4 | 1 → 1 |
| 1VII | 24 → 26 | 8.295 / 6.401 | 56.1 / 47.0 | 1 → 1 |

None of those C1 winners was closest. The trans-only assumption matters
here. The 1VII kink endpoint set had 8 deviations above 90° in A0 and none
in C1. Even returning a joint to the trans basin need not restore a fold.

### Mechanical and numerical checks

[PeptideWater.lean](../../../Tools/PeptideWater.lean) counts a complete
uniform contact graph of size n and per-pair reward a as a n(n−1)/2.
The additional equilibrium reward in the saturated model is strictly
below Σ Hᵢ for a nonempty set of eligible sites with positive capacities.
For uniform H it is below nH. The proof gives diminishing increments,
subadditivity, symmetric edge accounting, normalized polar fractions and
an unchanged fixed-geometry CliffordCLR energy drop. This is an exact-real
conditional result. The example does not assume any spatial embedding.

The geometric guard includes any simultaneous change to ω. It bounds
centered motion over 32 sweeps by 2 Å RMS, 4 Å per site, and 8 Å change
in any Cα pair distance. The largest observed cumulative centered RMS and
single-site shifts across all trials were 1.483 and 2.910 Å. The largest
unit-circle error reconstructing peptide angles from output coordinates
was 4.89e−15. No positive energy step was recorded. Every living strength
step decreased its energy by more than 1e−9. Fixed controls showed no such
update. The number of trials per arm with geometry or phases still moving
on the last sweep ranged from 643 to 666 out of 666. These are budgeted
endpoints. Convergence and chemical fidelity remain open.

[Conformance tests](../../../Tools/test_water_relax.py) check angular
derivatives on synthetic chains, the displacement solve against a dense
system, nonlinear side turns against full enumeration and legacy parity.
The first synthetic fixture had too little nonpolar load to exercise the
coverage threshold. An extra synthetic case exercised both terms without
lowering that threshold. The completed suite tested 1,704 angular derivatives
across 3 configurations and 4 laws. The [kernel](../../../Tools/water_relax.cpp)
and [polar gradient](../../../Tools/water_polar.hpp) use the same terms
for geometry acceptance and final charge accounting. The model's shell
width, scale, half-saturation and trans clamp are choices specified before
this rerun. A normalized partition in this proxy does not demonstrate a
physical conservation law for explicit water.

The isolated Lean chain rebuilt with warnings as errors. All 24 new theorems
and the 26 prior theorem reports in that chain listed only `propext`,
`Classical.choice`, `Quot.sound`. No admissions. The proof does not verify
the C++ implementation. The strict Foundation program check is separate
from these unregistered audit proofs.

### Reproduction and receipts

The clean executions and sidecars matched byte for byte. The
[grader](../../../Tools/water_grade.py) reproduced all 1,998 old A0 controls
without trajectory or score differences and matched the historical charges
within 2.16e−13. Recomputing the full summary and independently fitting
quaternions for both legacy readouts passed. The later [effect analysis](../../../Tools/water_effects.py)
was also reproduced from both runs. It never feeds the selection path.

| Artifact | SHA-256 |
| --- | --- |
| [Manifest](source.json), pre-run bundle field | `cad09a64be151778ea5024d4cdc68746bbfb3cc21db9d0a52dd46556c6216203` |
| [Prior diagnosis](diagnosis.json) | `4ca76f492185a5a34c1e03fdd4f9a9791fc06bcb3fffd347645af6c5342150a9` |
| [Blind and kink trajectories](candidates.json.gz) | `dd11391a88c864609b1decbd48078459e8f301353ace5fa5fb957fd7969c3042` |
| [Selections](selections.json) | `296ad5bbbce8b9c69e37e1ac1d12fcf5083737c0a321e1e084f20b7f7d4f3e94` |
| [Probe inputs](probe-input.json.gz) | `ea187ce66072235a993c92544684fd80b032ec5003d41e62a5e1371e97832963` |
| [Probe trajectories](probes.json.gz) | `5a88ce446019c0ef7a21c40d1b42a73debce79f85f25528fd4285884d52b5fcd` |
| [Scores and gates](scores.json) | `89bd2afe7b2393afe71b879320962799fdef1edcd71f1f961622d0d4ca9b4015` |
| [Post-run effects](effects.json) | `05f70a8d6b421a0a39de6787641a17afd040a7106aebf957ce7d5bb9599af6d5` |
| [Axiom reports](axioms.txt) | `1873ff6519df7ed399c7063b3acc2d9a8b1796ce9ae15ea7d624cfde2b93fe74` |

Recheck in the recorded environment with built Foundation and Mathlib
dependencies. For exact source-manifest replay use the clean lock commit,
the same toolchain and a fresh ignored directory for each execution.
The post-run scripts and committed output directory are available at the
results commit.

```sh
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
a=docs/audits/peptide-water
mkdir -p .lake/verification
d=$(mktemp -d "$PWD/.lake/verification/water-audit.XXXXXXXX")
export TMPDIR="$d"
mkdir -p "$d/Tools"
export LEAN_PATH="$d:$(printf '%s:' .lake/packages/*/.lake/build/lib/lean).lake/build/lib/lean"
for unit in RotorBondStep ElasticBend CoupledTwist PeptideWater
do
  lean -DwarningAsError=true -o "$d/Tools/$unit.olean" "Tools/$unit.lean"
done
python3 Tools/test_water_relax.py -v
(cd "$a" && shasum -a 256 -c *.sha256)
python3 Tools/water_study.py --verify "$a"
python3 Tools/water_diagnosis.py > "$d/diagnosis.json"
cmp "$d/diagnosis.json" "$a/diagnosis.json"
python3 Tools/water_effects.py "$a" > "$d/effects.json"
cmp "$d/effects.json" "$a/effects.json"
./foundationctl check --strict
```

The generation command at the clean lock was
`python3 -u Tools/water_study.py --out "$d/first" --workers 4`, repeated with
`"$d/replay"`. Each destination must be new. Compare all six artifacts
and their SHA-256 sidecars before interpreting any differences.
