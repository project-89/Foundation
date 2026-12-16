---
doc_id: foundation-hydration-exchange-001
version: 1.0.0
last_updated: 2026-12-16
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-hydration-exchange-protocol-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, geometry, LP100, selection, water]
last_sync: 2026-12-16
sync_notes: Local fixed-archive comparison and mechanical proof. No registry changes.
---

# What changed when internal bonds could replace water?

We asked whether giving each group credit for the water partners it replaces
would help the model choose a more accurate shape. The accounting passed.
The selection test failed. The new model lost the closest shape it had
previously found, and none of the other pools yielded a closer pick.
When we put a rebuilt reference into a separate recognition test, the
model could still find it.

The closer shapes in the longer chains did make more useful internal
contacts. They also hid much more of the chain from water. Most of that
extra burial was still uncovered in this model, and many groups had no
partner the model could see. Even removing the entire water penalty from
those final scores would leave substantial differences in strain and
crowding.

The changing bonds did move the chain. They did not improve the winning
choices over simply holding the new strengths fixed. An especially useful
clue is that the winners within each source of candidates stayed the same
as before. The mistakes appeared when comparing those winners with each other.

I would keep the earlier model as the reference. Next, compare groups
at similar levels of burial and check whether missing contacts are truly
out of reach or are lost when a side chain is reduced to a single direction.
Keep the test of crowding and backbone strain separate.

## Technical Details & Receipts

### Exact statement and limits

The [Lean proof](../../../Tools/HydrationExchange.lean) assigns each polar site a
burial fraction B and internal satisfaction I in [0,1]. Define the useful
replacement e = min(B,I), and the deficit d = max(0,B−I). Then

```text
(1−B) + e + d = 1
0 ≤ d ≤ B(1−I)
d(B₁,I₁) ≤ d(B₀,I₀)  ↔  B₁ ≤ I₁ or I₁−I₀ ≥ B₁−B₀
```

At B=I=0.5 the old charge was 0.40 in model units. The new charge is zero.
Both laws give zero at perfect satisfaction and both charge 1.60 B with
no internal partner. A site gains when partial internal satisfaction replaces part or all of its burial. A more buried
structure pays no more in total if every increase is covered and no other
site's deficit worsens. An uncovered loss at another site can defeat that
guarantee. The condition is sufficient for the sum and exact per site.

The [geometry](../../../Tools/exchange_geometry.hpp) assigns one budget per
eligible backbone NH and carbonyl O and one per eligible side group, with
W/Y distal tips. Sites can interact with compatible partners on either
backbone or side chain. Exposure uses a smooth local Cα shell. Internal
satisfaction uses one minus the product of the unpaired fractions of
directionally eligible contacts. These are proxies. Per-site conservation
does not enforce exclusive partner matching, individual water positions,
or atomistic protonation. The previous bounded hydrophobic reward is unchanged.

The [solver](../../../Tools/exchange_relax.cpp) charges 1.60 d. In the coupled
arms one additional CliffordCLR strength per site responds to e. Its energy
is 1.60 times V(e,K)−minₖ V(e,k), with V(e,K)=K²/6−e log I₀(K). The subtracted
minimum removes duplicate equilibrium reward. Only the transient affects
motion, so changing the exchange schedule can change the final geometry
without changing the primary scoring law. The proof establishes existence
of the minimizing reference, nonnegative lag and fixed-geometry descent.
It makes no convergence or fold-recovery claim.

### Locked controls and information boundary

The [protocol](protocol.md) follows the earlier [peptide-water](../peptide-water/README.md)
comparison on known pools. This is a prospective rerun of motion and selection,
with a hypothesis informed by the same archive. No independent generalization
or sequence-to-fold conclusion follows.

* 72 blind candidates (24 per target, 8 per generator), 144 separate
  reference-derived kink perturbations, 6 rebuilt probes. No native inputs
  in the blind selection pool. The [driver](../../../Tools/exchange_study.py)
  seals structures, scores, chosen starts, full orders and per-generator
  picks before opening probe inputs. The [worker](../../../Tools/exchange_model.py)
  receives sequences, torsions and shared stiffnesses. Grading follows probe sealing.
* 8 relaxation arms × 222 cases × 3 starts = 5,328 trials per complete run.
  Each uses 32 sweeps and the same proposal limits. Equal budgets count
  attempted sweeps. The shadow row only rescores the archived control's
  freshly reproduced endpoints, selecting among all starts without new motion.
* **Prior (A)** uses the previous backbone product rule. **Backbone** changes
  only the deficit law. **Product** extends the old law to all polar groups.
  **Exact** uses full exchange without the extra strength. Those four keep
  existing contacts living. **Held** keeps them living but fixes the new
  strengths high. **Frozen (B)** fixes both families high. **Local** fixes both
  at their individual initial optima. **Living (C)** advances both families.
* All arms include ω relaxation. Primary eq ranks equilibrium contacts with
  the old cosine ω cost. Harmonic repeats the selection with the moving
  spring cost. Matched uses the prior finite side-contact readout. No secondary
  readout can replace eq. IDs start at 0. Ranks start at 1. Distances are Å.

### Selection failed even though recognition survived

Each cell gives **candidate ID · closeness rank out of 24 · Cα RMSD in Å**
for the minimum-energy choice. Lower is better.

| Arm | 1VII | 1CRN | 1PGB |
| --- | --- | --- | --- |
| prior | 15 · 1 · 6.435 | 13 · 22 · 11.137 | 3 · 14 · 11.957 |
| shadow | 3 · 7 · 7.797 | 11 · 20 · 11.078 | 3 · 14 · 11.957 |
| backbone | 15 · 1 · 6.465 | 13 · 21 · 11.139 | 3 · 14 · 11.959 |
| product | 3 · 7 · 7.802 | 2 · 24 · 11.707 | 3 · 14 · 11.963 |
| exact | 3 · 7 · 7.804 | 13 · 21 · 11.114 | 15 · 19 · 12.611 |
| held | 3 · 7 · 7.799 | 13 · 21 · 11.097 | 15 · 19 · 12.576 |
| frozen | 15 · 1 · 6.446 | 13 · 21 · 11.088 | 15 · 18 · 12.390 |
| local | 15 · 1 · 6.450 | 13 · 21 · 11.127 | 3 · 14 · 11.941 |
| living | 3 · 7 · 7.804 | 13 · 21 · 11.118 | 15 · 19 · 12.608 |

C picked the 7th, 21st and 19th closest shapes. The nearest available IDs
were 15, 20, 20 with RMSD 6.447, 8.113, 8.993 Å. They ranked 2nd, 17th
and 21st by score. C failed the registered joint gate and the contrasts
against both fully fixed schedules and against held. Harmonic scoring
preserved every primary blind winner. Under the secondary matched readout
only frozen-high changed its winners, with probe ranks of 22, 14 and 6.

Under eq, **all 24 arm–target combinations** put the rebuilt reference
first out of 25, including both frozen controls. C's rebuilt probes were
0.716, 1.319 and 2.036 Å from the measured backbones. They were well
separated from the blind candidates in structural accuracy. Recognition
here is a much easier test than choosing among the available alternatives.

| A → C | Change in final RMSD | From choice alone on C geometries | From motion of A pick |
| --- | ---: | ---: | ---: |
| 1VII | +1.369 | +1.357 | +0.012 |
| 1CRN | −0.020 | 0.000 | −0.020 |
| 1PGB | +0.652 | +0.651 | +0.001 |

Positive here means worse. The one-rank improvement on 1CRN kept ID 13.
Its small error reduction came entirely from motion of that same candidate.

### Where the comparison breaks

Within-generator and across-generator agreement in percent, respectively,
out of 84 and 192 pairs per target. Tied scores receive half credit.
The pairs share candidates. No independent-sample significance claim.

| Arm | 1VII | 1CRN | 1PGB |
| --- | ---: | ---: | ---: |
| prior | 48.8 / 30.7 | 51.2 / 17.2 | 38.1 / 27.1 |
| shadow | 45.2 / 29.2 | 50.0 / 18.2 | 36.9 / 28.6 |
| backbone | 52.4 / 30.7 | 53.6 / 18.8 | 38.1 / 27.1 |
| product | 50.0 / 30.7 | 48.8 / 17.2 | 40.5 / 29.2 |
| exact | 52.4 / 28.6 | 50.0 / 15.6 | 38.1 / 27.1 |
| held | 51.2 / 29.2 | 54.8 / 16.7 | 32.1 / 28.6 |
| frozen | 47.6 / 30.2 | 32.1 / 15.1 | 39.3 / 30.2 |
| local | 47.6 / 29.2 | 50.0 / 16.7 | 38.1 / 27.6 |
| living | 52.4 / 28.1 | 48.8 / 15.6 | 35.7 / 28.6 |

**All 9 within-generator picks were identical in A and C.** The individual
pair orderings did change. Within each generator the C results below give
ID · chosen / best available RMSD. A generator label describes how the
input was produced, independently of the new relaxation schedule.

| Target | Multi | Base | Frozen high |
| --- | --- | --- | --- |
| 1VII | 3 · 7.804 / 7.549 | 15 · 6.447 / 6.447 | 20 · 7.438 / 6.471 |
| 1CRN | 2 · 11.713 / 9.462 | 13 · 11.118 / 9.217 | 20 · 8.113 / 8.113 |
| 1PGB | 3 · 11.957 / 10.193 | 15 · 12.608 / 9.892 | 22 · 11.896 / 8.993 |

1VII and 1CRN both had the overall nearest candidate selected inside its
own generator. On 1PGB even that local choice missed ID 20. Cross-generator
agreement was below 31% on all three C pools. These observations locate
a ranking failure. They do not by themselves identify a generator bias
or license a generator-specific scoring offset.

### Which change flipped each decision?

The [post-grade calculation](../../../Tools/exchange_premises.py) keeps A's
start and geometry fixed for the first four columns. Report A pick minus C
pick, so a negative gap favors A's pick. First replace the product by a
backbone deficit, then allow side partners to cover backbone groups without
charging the side groups themselves, then charge all groups. The last column
uses the actual C endpoints after full relaxation and start selection.
This is a decomposition of the archived comparison, with no new winner rule.

| Pair | Old score | Backbone deficit | Mixed partners | Full fixed | C relaxed |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1VII 15 − 3 | −0.169 | −0.202 | +1.464 | +3.084 | +1.310 |
| 1PGB 3 − 15 | −2.914 | −2.859 | −2.398 | −5.217 | +1.771 |

On 1VII the first reversal came from admitting mixed partners, before
charging the side groups. On 1PGB the fixed rescore actually strengthened
the old preference. Only after relaxation did it reverse. Reselecting
starts at the unchanged A geometries did not alter either full fixed
gap to the shown precision. On 1CRN there was no change of winner.

### Did the actual structures satisfy the proof's condition?

The [site audit](coverage.json) compares each C nearest shape to C's winner.
Differences are nearest minus winner. Counts use tolerance 1e−10. The
increase in total burial minus the increase in useful credit, multiplied
by 1.60, gives the polar score gap. A positive gap disfavors the nearer shape.

| IDs | Sites more buried | Of those, worse deficit | Other sites worse | Δ burial | Δ credit | Δ polar | Δ other energy | Δ total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1VII 15 − 3 | 46 | 44 | 5 | −0.54 | −1.99 | +2.31 | −1.00 | +1.31 |
| 1CRN 20 − 13 | 100 | 71 | 3 | +27.86 | +10.06 | +28.48 | +64.98 | +93.47 |
| 1PGB 20 − 15 | 133 | 91 | 4 | +36.91 | +13.93 | +36.76 | +61.08 | +97.84 |

None of these pairs satisfied the sitewise sufficient condition. On 1VII
aggregate burial was slightly lower but useful pairing fell further. On
the other two targets the gap contributed by sites with I exactly zero
was +27.17 and +29.09. The side-group shares of the full polar gaps were
+6.14 and +11.08. The remaining +22.35 and +25.68 were from backbone groups.
Zero alignment means no compatible partner passed the proxy's distance and
angle gates. It does not prove the absence of a chemical partner.

At fixed C geometry, exact exchange reduced every individual charge or
left it alone. Relative to the all-group product, mean savings across the
24 candidates were 2.46, 4.18 and 5.77 model units. The nearest-minus-winner
polar gaps changed from 3.44, 28.17, 36.08 to 2.31, 28.48, 36.76. A lower
absolute penalty does not ensure a smaller relative disadvantage.

### Was direct exchange feedback active?

Yes. The extra channel was mostly releasing its high initialization. Across
666 living trials there were 2,747 increases and 1,653,637 decreases above
1e−10. Only 89 trials had any strengthening. The largest e was 0.8153.
The potential has its minimum at zero for e ≤ 2/3. Even a well-aligned
partner can give little e when the site is mostly exposed. Total exchange
lag fell by 34,210.35 during the strength updates summed over trials and
sweeps. This optimizer diagnostic gives no calibrated biological rate.

Compare C with held at the same phase starts (72 trials per target). The
first geometry proposal and its energies matched in every pair. Movement
here is between final geometries after removing translation, before any
start selection. The last column compares selected phase starts out of 24.

| Target | Strength rises / falls | Mean centered Cα difference | Different final phase vectors | Start choice changed |
| --- | ---: | ---: | ---: | ---: |
| 1VII | 259 / 202,493 | 0.058 | 22 / 72 | 9 |
| 1CRN | 1,145 / 236,167 | 0.100 | 60 / 72 | 13 |
| 1PGB | 718 / 335,666 | 0.080 | 58 / 72 | 12 |

The living, held and exact arms chose the same three overall IDs. Comparing
C with exact, which omits the new channel, gave mean same-start differences
of 0.020, 0.035 and 0.041 Å respectively.
Against fully frozen-high controls C lost the closest 1VII pick. Against
the local optimum control it also chose a farther 1PGB candidate. Motion
was measurable. The registered feedback and separation tests both failed.

### Geometry and residual strain

The trans angle test uses fixed strained IDs, including 1VII ID 19 even
though 15 was closest. All three peak tests passed. The score columns
compare the same IDs in A and C.

| Target and ID | ω RMS C | Peak ω A → C | ω cost A → C | Clash A → C | φψ A → C |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1VII 19 | 9.61° | 25.33° → 25.53° | 13.96 → 12.13 | 20.74 → 21.69 | 41.91 → 42.09 |
| 1CRN 20 | 10.42° | 29.57° → 29.90° | 17.65 → 18.35 | 32.68 → 32.70 | 43.53 → 43.61 |
| 1PGB 20 | 5.59° | 15.50° → 15.98° | 4.35 → 6.50 | 19.30 → 21.37 | 39.52 → 39.67 |

All 72 blind C endpoints after start selection met the Cα and distant O
error margins. The largest increases against reference were 0.153 and
0.479 Å. The largest local O movement relative to input was 4.019 Å.
One other 1CRN endpoint reached 31.32° from trans. The system assumes
trans-seeking springs and does not model cis chemistry.

The full eight-arm maximum centered displacement from input was 1.426 Å RMS
and 3.017 Å at a single site, inside the inherited 2 Å and 4 Å guards.
No positive optimized-energy step was recorded. In C, 655/666 trials still
moved geometry or phases in the last sweep. This is finite-budget behavior.
The C nearest-minus-winner φψ and clash disadvantages on 1CRN were 40.26
and 32.31. On 1PGB they were 42.71 and 20.23. An exchange-only change leaves
these large contributors to the scores unresolved.

### Separate reference-derived perturbations

Here the choices rank among 36, and rebuilt probes among 37. C improved the
1FSD pick and recovered first-place recognition on 1L2Y. It selected no
closest perturbed structure. No result here enters the blind verdict.

| Target | Closeness A → C | C selected / closest Å | C within / across % | Probe A → C |
| --- | ---: | ---: | ---: | ---: |
| 1LE1 | 32 → 32 | 5.010 / 1.638 | 45.5 / 62.3 | 36 → 34 |
| 1L2Y | 6 → 6 | 4.097 / 3.447 | 61.6 / 51.6 | 3 → 1 |
| 1FSD | 36 → 21 | 7.510 / 4.642 | 43.9 / 44.9 | 1 → 1 |
| 1VII | 26 → 26 | 8.283 / 6.398 | 56.6 / 46.8 | 1 → 1 |

### Verification and preserved attempts

The first source review identified no blocking scientific issues. The
[original attempt](attempt-2adbf0232/failure.txt) at `2adbf0232` stopped
before it wrote any candidate file or opened any probe. The inherited
quintic rounded a nearly perfect contact to 1.0000000000000002. A bounded
second review verified the correction and unchanged decisions. In the new
exchange switches only, roundoff excursions up to 1e−12 return to the unit
interval's flat endpoint. Larger excursions fail. The strict range check and
previous control code remain intact. The specific anonymous record then passed.

The amended source commit is `e1c44a6c4c61e89d77ccd3d25c004a964dfaa20e`.
Both clean executions matched byte for byte on all six artifacts and their
sidecars. The [grader](../../../Tools/exchange_grade.py) recomputed selections
and summaries. Independent quaternion fitting checked winner errors, nearest
errors, probe ranks and pair agreement for eq and matched.
[Site reconstruction](../../../Tools/check_exchange_sites.py) uses saved
backbone coordinates and rotor phases to recover both fields independently.
[Geometry tests](../../../Tools/test_exchange_geometry.cpp) passed 1,584
scalar derivative comparisons (peak absolute error 6.67e−10 or less).
[Joint tests](../../../Tools/test_exchange_relax.py) passed 1,704 angular
derivatives, local vs complete turn energies, reconstructed groups and
schedule checks on synthetic chains.

All 11 new Lean theorem reports listed only `propext`, `Classical.choice`
and `Quot.sound`. No admissions. The compiled module and report reproduced
byte for byte with warnings as errors. The exact arithmetic proof and
numerical tests have separate scopes. No registry changes.

The prior control reproduced all 666 trajectories with zero score gap.
The independent check across 1,776 selected endpoints reconstructed 134,154
group rows. Maximum absolute errors were 1.47e−14 on B and I, and 5.69e−14
on the previous backbone charge. The supplementary
[comparison of proof conditions](../../../Tools/exchange_premises.py)
is descriptive, computed after grading and repeated from both archives.
It never enters selection.

| Artifact | SHA-256 |
| --- | --- |
| [Source manifest](source.json), pre-run bundle field | `4363c1e18775ae710b0871e12b0c7c2f27e07ad524184f712aaf6c80837c5fb5` |
| [Candidate trials](candidates.json.gz) | `0848d8f069d481b42915383b9151ab450c2f20cf587439a92ec9fa4fdcf5603b` |
| [Sealed choices](selections.json) | `95d735b384b9b420342897cf4b47f833e21e724dc1b0243dbf042e285cbd31e5` |
| [Probe inputs](probe-input.json.gz) | `ea187ce66072235a993c92544684fd80b032ec5003d41e62a5e1371e97832963` |
| [Probe trials](probes.json.gz) | `815557f88ab39cb5995acf8bc89be5051db1b591626e1f73d13c9b6a329aee6d` |
| [Scores and decisions](scores.json) | `f951a7f8804b7b258315bbef1be5fe2933437aa8e4bd1d4784a9c8ade82d79d6` |
| [Post-grade accounting](coverage.json) | `e3abb091e86f97ad2c79a304de04b994176a7c1adbec7cdadadfdaf7bd45c731` |
| [Lean axiom report](axioms.txt) | `893dd420b859aa0ddbf9d0bfaf118045b29eff357f97e3b6590e108bd8366e96` |

From the results commit with built Foundation and Mathlib dependencies
and the environment recorded in the manifest, use the commands below.

```sh
set -e
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
a=docs/audits/hydration-exchange
mkdir -p .lake/verification
d=$(mktemp -d "$PWD/.lake/verification/exchange.XXXXXXXX")
export TMPDIR="$d"
mkdir -p "$d/Tools"
export LEAN_PATH="$d:$(printf '%s:' .lake/packages/*/.lake/build/lib/lean).lake/build/lib/lean"
for t in RotorBondStep ElasticBend CoupledTwist PeptideWater HydrationExchange
do
  lean -DwarningAsError=true -o "$d/Tools/$t.olean" "Tools/$t.lean" > "$d/$t.log"
done
cmp "$d/HydrationExchange.log" "$a/axioms.txt"
clang++ -std=c++17 -O3 -ffp-contract=off -Wall -Wextra -Werror \
  Tools/test_exchange_geometry.cpp -o "$d/geometry"
"$d/geometry"
python3 Tools/test_exchange_relax.py -v
(cd "$a" && shasum -a 256 -c *.sha256)
(cd "$a/attempt-2adbf0232" && shasum -a 256 -c *.sha256)
python3 Tools/exchange_study.py --verify "$a"
python3 Tools/exchange_premises.py "$a" > "$d/coverage.json"
cmp "$d/coverage.json" "$a/coverage.json"
./foundationctl check --strict
```

For generation with the identical source manifest, use the amended clean
source commit, recorded environment and a new ignored directory. Run
`python3 -u Tools/exchange_study.py --out "$d/first" --workers 4` and
repeat with `"$d/replay"`. Compare the six files and their sidecars.
