---
doc_id: foundation-proton-funnel-001
version: 1.0.0
last_updated: 2026-12-16
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-proton-funnel-protocol-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, geometry, side-chains, sterics, hydrogen-bonds]
last_sync: 2026-12-16
sync_notes: Local fixed-archive comparison. No registry changes.
---

# Does a better contact score pull a shape back?

The hope was that letting a proton turn toward a neighbor, and giving partial credit
to an imperfect angle, would help the model find its way back to the measured shape.
**The result was mixed.** The softer rule recovered many plausible partners that the
old cutoff discarded. It also admitted extra partners missing from the reference.
Most of the extra matches appeared even when we held the turning angle fixed.

Nearby, the score usually preferred the less distorted shape. The backbone itself
barely moved toward the reference. Much of the information was already in the part
of the score computed before movement. Farther out, a badly distorted shape could
still win by avoiding collisions. The old blind choices stayed the same.

The next test should compare shapes with similar local strain and crowding but
different overall shapes. That would make the score earn its advantage by recognizing
the arrangement of the chain. We should keep measuring actual return separately.

## Technical Details & Receipts

### What was blinded

[Protocol](protocol.md) and source lock `e933980999e33496ce216a5b2daeaea216be275c`
follow parent `26f5c9d71`. All three archived blind panels were scored and their
choices hashed before the ladder builder read a reference backbone. The ladder
is a **reference-derived local diagnostic**. Only the builder used measured backbone
positions to create the prescribed distortions. The worker saw shuffled coordinates,
sequence and springs. It had no path or distance labels. Side chains were built
blindly on each input. Measured side atoms entered only the later contact audit.

The eight joint variants compare wide, binary cone, smooth pinned and smooth
flexible rules, each under living CliffordCLR and a frozen high-K control.
All shared the same three starts, 32 sweeps and four joint backbone opportunities.
A trial descended its score including transient field lag. Start and candidate
selection used minimum equilibrium energy without lag. No disulfide pairing was
supplied. These are effective score units. The measured references are from
existing small-protein panels. The study supplies no evidence of sequence-only
folding or a universal radius.

### Ordering is local and incomplete

There were 8 paths per target, requiring 21, 8 and 8 attempts for 1VII, 1CRN and
1PGB respectively. Paths had to reach 9 Å. The 1° search grid can miss brief crossings.
Near contains 1, 2, 3 Å and far contains 6.5, 9 Å. The 4.5 Å level is separate.
Each near band has 24 inputs and 192 distinct-level pairs, 24 on the same path.
Far has 16 inputs, 64 pairs and 8 on the same path. All ranks below favor lower
energy at lower proper-fit Cα RMSD. Pairs share observations and paths and are
descriptive. Extra decimal places distinguish numerical differences.

| Flexible living | Band | Spearman | Pearson | All pairs | Same path | Final Spearman |
|---|---:|---:|---:|---:|---:|---:|
| 1VII | near | 0.811 | 0.718 | 90.6% | 100.0% | 0.811 |
| 1VII | far | 0.488 | 0.497 | 78.1% | 100.0% | 0.529 |
| 1CRN | near | 0.464 | 0.516 | 71.9% | 75.0% | 0.352 |
| 1CRN | far | 0.108 | 0.086 | 56.3% | 75.0% | 0.182 |
| 1PGB | near | 0.767 | 0.723 | 88.0% | 95.8% | 0.754 |
| 1PGB | far | −0.054 | −0.007 | 46.9% | 50.0% | −0.024 |

The near ordering criterion passed on every target. The far criterion passed
on 1VII, narrowly passed on 1CRN, and failed on 1PGB. Pair accuracies above are
unchanged if we order the same pairs by final distance. Within-level variation
explains the differences in final Spearman correlation. Comparing near against far
directly gives 94.3%, 87.8%, 91.7% in target order. That easier comparison
hides substantial overlap within each band.

| Adjacent accuracy | 1 → 2 | 2 → 3 | 3 → 4.5 | 4.5 → 6.5 | 6.5 → 9 |
|---|---:|---:|---:|---:|---:|
| 1VII | 93.8% | 78.1% | 64.1% | 67.2% | 78.1% |
| 1CRN | 81.3% | 51.6% | 64.1% | 62.5% | 56.3% |
| 1PGB | 93.8% | 71.9% | 73.4% | 64.1% | 46.9% |

The [independent check](verification.json) found inversions between paths in
every adjacent comparison. Even 1VII, perfect on matched near comparisons, has
overlapping bands across paths. These observations give no sharp boundary at 4 Å.

### Did a lower energy lead to a closer shape?

| Near, living | Improved | Mean ΔÅ | Median ΔÅ | Paths with mean Δ < 0 | Far mean ΔÅ |
|---|---:|---:|---:|---:|---:|
| 1VII | 11/24 | −0.00053 | 0.00097 | 3/8 | 0.00695 |
| 1CRN | 13/24 | −0.00141 | −0.00257 | 5/8 | 0.00613 |
| 1PGB | 20/24 | −0.00683 | −0.00717 | 8/8 | −0.00125 |

Δ is final minus input Cα RMSD. The directional refinement gate passed on
1CRN and 1PGB and failed on 1VII. The largest mean near gain was below 0.007 Å.
The movement was small even before considering direction.

In a post-grade check, the mean proper-fit distance from each start to
its own relaxed endpoint was 0.0529, 0.0579, 0.0634 Å in target order.
Dividing mean inward change by that mean displacement gives
1.0%, 2.4%, 10.8%. This ratio measures net progress per unit of
endpoint displacement. It is neither path length nor a force measurement.

| Near comparison | Living pairs | Frozen pairs | Living closer | Mean L−F Å | Median L−F Å | Frozen ΔÅ |
|---|---:|---:|---:|---:|---:|---:|
| 1VII | 90.6% | 87.0% | 13/24 | 0.000087 | −0.000118 | −0.00062 |
| 1CRN | 71.9% | 74.0% | 14/24 | −0.000642 | −0.000318 | −0.00077 |
| 1PGB | 88.0% | 87.5% | 16/24 | −0.001306 | −0.000761 | −0.00553 |

Living separation required better paired distances and higher ranking accuracy.
Only 1PGB passed both parts. The 1VII mean difference goes the other way. On
1CRN living dynamics lost ranking accuracy. All matched pairs changed K as
intended. These small differences do not establish a general gain.

### Where the ordering comes from

The equilibrium score adds a fixed input background, internal energy change,
final heavy clash and final polar deficit. The background includes input
covalent and torsional energy as well as input environmental and contact
terms. It differs across ladder items, although it stays constant during
each item's relaxation. The estimates below use the same selected starts.
Removing a term here tests its effect on ordering only.

| Accuracy near / far | 1VII | 1CRN | 1PGB |
|---|---:|---:|---:|
| Full | 90.6% / 78.1% | 71.9% / 56.3% | 88.0% / 46.9% |
| Input background alone | 92.7% / 89.1% | 90.6% / 90.6% | 92.2% / 87.5% |
| Polar deficit alone | 72.4% / 60.9% | 61.5% / 60.9% | 88.5% / 50.0% |
| Heavy clashes alone | 76.0% / 73.4% | 65.1% / 50.0% | 78.1% / 43.8% |
| Omit background | 75.5% / 71.9% | 63.5% / 43.8% | 84.4% / 40.6% |
| Omit internal change | 90.1% / 79.7% | 74.0% / 64.1% | 89.6% / 46.9% |
| Omit clashes | 90.1% / 76.6% | 82.3% / 68.8% | 92.2% / 78.1% |
| Omit polar deficit | 91.7% / 81.3% | 78.1% / 51.6% | 85.4% / 48.4% |

The fixed part ranks better than the complete score on every target in both
bands. This does not compare a full unrelaxed score to a full relaxed one.
The polar term helps near 1PGB and hurts near 1CRN. On far 1PGB, dropping
clashes lifts accuracy from 46.9% to 78.1%, while dropping the polar term
alone gives 48.4%. Average clash cost actually falls from 68.39 at 6.5 Å
to 53.88 at 9 Å. A sufficiently distorted conformation can lose collisions.

**Exploratory check after grading.** The [background split](background.json)
separates starting twist preference from starting environmental terms.
The spring and peptide energy sum stays constant to within 1e−7 on each target.
Perturbation scale is available only to the grader. Its own accuracy measures
a property of this test design and cannot serve as a blind predictor.

| Accuracy near / far | 1VII | 1CRN | 1PGB |
|---|---:|---:|---:|
| Applied rotation scale | 88.0% / 93.8% | 97.4% / 93.8% | 97.9% / 90.6% |
| Initial Ramachandran cost | 75.0% / 92.2% | 87.0% / 89.1% | 84.4% / 89.1% |
| Initial environmental terms | 94.3% / 75.0% | 91.1% / 85.9% | 92.2% / 84.4% |
| Full minus final internal energy | 91.7% / 75.0% | 73.4% / 57.8% | 89.6% / 46.9% |

Several starting properties track the distortion. The high accuracy of
perturbation scale is expected on nested paths. To separate recognition from
damage severity, compare different shapes matched for input torsion cost,
crowding and compaction, keep the background-only control, and require
actual motion toward the reference on independent examples.

### Contacts on measured backbones

The 179 reference group pairs come from a broad geometric screen on six
deposited structures. They include five ionic pairs. The labels describe
candidate contacts. They give no individual proton positions. On the deposited
coordinates themselves, positive support retains 98/179 for the binary rule,
167/179 when pinned and 172/179 when flexible. At ≥0.25 those counts are
93, 122 and 125. Testing subsets directly on their defining coordinates
cannot measure predictive false calls.

The table grades blind side-chain rebuilds after joint relaxation against
that same fixed reference. TP and FP count pairs. Thresholds serve reporting
only. Precision and recall use ≥0.25. The binary rule also allowed nearest
proton azimuths, so only pin versus flex isolates azimuth freedom.

| Rule | >0 TP / FP | ≥0.25 TP / FP | Precision | Recall | ≥0.50 TP / FP |
|---|---:|---:|---:|---:|---:|
| wide live | 163 / 42 | 150 / 38 | 79.8% | 83.8% | 136 / 35 |
| wide fixed | 163 / 45 | 150 / 39 | 79.4% | 83.8% | 138 / 35 |
| cone live | 89 / 26 | 89 / 24 | 78.8% | 49.7% | 87 / 23 |
| cone fixed | 90 / 26 | 90 / 24 | 78.9% | 50.3% | 89 / 24 |
| pin live | 157 / 43 | 118 / 35 | 77.1% | 65.9% | 112 / 27 |
| pin fixed | 157 / 43 | 118 / 35 | 77.1% | 65.9% | 112 / 31 |
| flex live | 159 / 43 | 120 / 34 | 77.9% | 67.0% | 113 / 28 |
| flex fixed | 159 / 42 | 119 / 32 | 78.8% | 66.5% | 113 / 28 |

At the locked ≥0.25 threshold flex living gains 31 true and 10 false calls
against cone living. It gains 2 true calls with 1 fewer false call against
pin living. The clean gain gate fails against the cone. Excluding ionic pairs,
flex living recovers 115 of 174 with 23 false calls, versus cone living's 84
with 14 false calls. Among 31 formerly empty sites with an available partner,
flex living recovers 15 and cone living 10. The wide control has the best
recall on a reference defined with the same wide rule.

### Archived selection and the cost of burial

All eight variants selected the same candidate index for each protein. The
separate native-derived probe placed first in all 24 comparisons. It was
excluded from the blind pool. Rank below is by final distance among the
24 candidates. The chosen structure can be far from the closest even with
a well-recognized probe.

| Flex living | Chosen rank | Closest Å | Chosen Å | Closest energy rank | Within generator | Across generators |
|---|---:|---:|---:|---:|---:|---:|
| 1VII | 7 | 6.452 | 7.804 | 2 | 63.1% | 30.2% |
| 1CRN | 21 | 8.127 | 11.117 | 17 | 47.6% | 17.7% |
| 1PGB | 14 | 8.990 | 11.946 | 22 | 35.7% | 29.2% |

The following endpoints compare the closest **input** among the selected
starts with the score winner. The preceding archive's own start choices
can differ. Both conventions are retained in [the results](results.json).
Pairs are nonionic group calls ≥0.25. Area is estimated by subtracting
whole-chain exposure from summed isolated residue exposure at the endpoint,
counting adjacent residues and both interfaces. B is the separate fixed
input burial budget. Credited internal satisfaction is Σ min(Bᵢ,Iᵢ).

| Structure | Pairs | Buried Å² | B | Credit | Credit / B | Polar cost | Clash | Score |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1VII closest | 2 | 5674 | 20.60 | 2.43 | 11.8% | 29.07 | 0.05 | 0.75 |
| 1VII chosen | 6 | 5870 | 20.93 | 4.09 | 19.5% | 26.95 | 0.37 | −0.93 |
| 1CRN closest | 14 | 8763 | 59.92 | 16.94 | 28.3% | 68.77 | 70.17 | 155.86 |
| 1CRN chosen | 6 | 7342 | 31.95 | 6.35 | 19.9% | 40.97 | 0.43 | 12.21 |
| 1PGB closest | 20 | 11219 | 80.55 | 25.03 | 31.1% | 88.83 | 54.67 | 150.05 |
| 1PGB chosen | 5 | 8006 | 21.81 | 4.31 | 19.8% | 28.00 | 0.45 | 13.54 |

For 1CRN and 1PGB the closer candidates satisfy a larger **fraction** of
what they bury. Their much larger total burden still leaves a larger
absolute unmet amount. For 1VII the two burdens are similar and the closer
candidate has fewer predicted partners. The mechanism differs across proteins.

| Closest minus chosen | Polar | Clash | Initial twist | Initial peptide | Bends | Internal change | Other input | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1VII | 2.12 | −0.32 | −8.53 | −0.38 | −0.12 | 0.34 | 8.59 | 1.69 |
| 1CRN | 27.80 | 69.74 | 40.01 | 17.85 | 4.14 | −2.33 | −13.57 | 143.65 |
| 1PGB | 60.83 | 54.22 | 45.15 | 6.20 | 1.66 | −0.08 | −31.48 | 136.51 |

Only on 1VII does the polar gap alone exceed the score margin against this
particular winner. Removing it from those two endpoints would leave a
gap of −0.43. On 1CRN and 1PGB the corresponding gaps remain
115.84 and 75.68. These differences hold
the endpoints fixed. They do not predict which candidate would win a new search.

### What the proof guarantees

[ProtonFunnel.lean](../../../Tools/ProtonFunnel.lean) optimizes
`a + b cos θ + c sin θ` to `a + √(b² + c²)`. A pinned direction can tie.
Strict gated improvement requires a better projection, an optimum above
the lower threshold and a pinned value below the upper threshold. The
tetrahedral rotor's gated envelope is continuously differentiable through
axial alignment because it is locally shut off at the axis. The two
clipped cubics in [the contact code](../../../Tools/proton_profile.hpp)
avoid a binary jump. A maximum across multiple partners and a positive-part
deficit can still have corners. The best proton orientation is chosen per
partner, so incompatible simultaneous claims remain possible.

For two scores around a common increasing line with slope m, errors bounded
by ε₁ and ε₂, strict ordering follows when m times the band gap exceeds
ε₁ + ε₂. This is a sufficient condition. The overlapping empirical scores
preclude a guarantee for all pairs at neighboring levels.

### Verification and local reproduction

The read-only scientific review found no blocking issue. Before lock we
expanded the omission table to cover every additive term as specified.
The compiler accepted [all 22 declarations](axioms.txt) with warnings as errors
and only propext, Classical.choice and Quot.sound. The proof is a standalone
audit and leaves the registry unchanged. The strict Foundation check passed
on the locked source with 3,351 Lean nodes.

All 5,472 endpoints were independently checked, including the 1,008 prior joint
control endpoints that reproduced all stored fields exactly. All 2,736 matched
living/frozen pairs agreed before the first update and diverged in field values.
Maximum backbone drift was 1.223 Å rounded up, under the 1.6 Å cap.
Largest absolute discrepancies were below 2e−11 in internal energy change,
6e−13 Å in covalent lengths and 4e−15 in pair strength. The local gradient
check on synthetic poses agreed with direct directional differences to 3.2e−7.
Synthetic tests also verified the fixed-geometry alignment inequality.

[Independent verification](../../../Tools/check_proton_funnel.py) used an
SVD alignment, separate tied ranks and vectorized pair comparisons on 1,152
selected ladder endpoints. Pair counts, improvement counts and accuracies agreed
exactly, with goal distance error below 4.4e−11 Å and correlation errors below
1e−15. The newly exposed background evaluator recovered all 216 inherited
blind start offsets on their original phases to 8.6e−14. The [extra diagnostic](../../../Tools/diagnose_proton_background.py)
and [secondary checks](verification.json) were run after grading and did not
change selections. Full predictions, decisions, results and their sidecars
matched byte for byte on a separate clean replay. Both supplemental JSON
files also matched.

| Record | SHA-256 |
|---|---|
| [Pre-run bundle](source.json) | `247263cc00badab000c01d14ccd333af38ec640a93d16aa904abb23ac5093113` |
| [Blind predictions and selected starts](blind.json.gz) | `16364a22ab6f229dfa7368da708652e1c2cbd9488aad67052626846ce7e991a0` |
| [Choices](choices.json) | `b33513cfbc493953827d26c6ff7578e9036d810c7c8a3e51d957c500f41eec98` |
| [Ladder predictions](ladder.json.gz) | `19fde28d0e989733c5fc3953e50dbe41a19caed8bb0dfca6bfc13ba84eb7e802` |
| [Selected endpoints](endpoints.json) | `ba04869736388915371f3296a746369ccead44036f9c20893046c73aca85a1d7` |
| [All summaries](results.json) | `2d53589d15a61f7702660079ca4d6d2a94b8983a803248bcbd690e7d0dce881c` |

The [shuffled inputs](inputs.json.gz), [path labels and attempt ledger](labels.json),
[probes](probe.json.gz) and [predictions on measured backbones](side-only.json.gz)
each have a companion digest. The [driver](../../../Tools/funnel_study.py)
uses strict clean entry and exit. Reproduce the primary packets at the lock
above in a clean checkout using the versions in the manifest. The source
manifest includes HEAD, so a later report commit changes its bytes. On the
report revision the optional checks below can run on either packet directory.

```sh
set -eu
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
mkdir -p .lake/verification
d=$(mktemp -d "$PWD/.lake/verification/proton-replay.XXXXXX")
export TMPDIR="$d"
export LEAN_PATH="$(printf '%s:' .lake/packages/*/.lake/build/lib/lean).lake/build/lib/lean"
lean -DwarningAsError=true Tools/ProtonFunnel.lean > "$d/axioms.txt"
clang++ -std=c++17 -O3 -ffp-contract=off -Wall -Wextra -Werror Tools/test_fit_gradient.cpp -o "$d/gradient"
"$d/gradient"
python3 Tools/test_fit.py "$d"
python3 Tools/test_funnel.py "$d"
python3 Tools/funnel_study.py "$d/first"
python3 Tools/funnel_study.py "$d/second"
diff -qr "$d/first" "$d/second"
./foundationctl check --strict
```

From the report revision, with d still referring to those outputs, run the optional checks.

```sh
python3 Tools/check_proton_funnel.py "$d/first" "$d/verification.json"
python3 Tools/diagnose_proton_background.py "$d/first" "$d/background.json"
a=docs/audits/proton-funnel
cmp "$d/verification.json" "$a/verification.json"
cmp "$d/background.json" "$a/background.json"
(cd "$a" && shasum -a 256 -c ./*.sha256)
```
