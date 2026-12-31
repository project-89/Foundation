---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003s
version: 1.0.0
last_updated: 2026-12-16
status: complete
author: Codex
contributors: []

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-program-001
    relationship: extends
child_docs: []
related_docs:
  - doc_id: coherence-bridge-study-003s
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [paired disturbances, adaptive response, timing]

# SYNCHRONIZATION
last_sync: 2026-12-16
sync_notes: Report fresh sensing, the sustained recovery miss and fixed-time bounds.
---

# A fresh reading helped the walls return, but often too late

Could the lattice recover better if we waited to see which way it moved
before choosing a correction? **The result was mixed.** Reading the walls
after an unexpected push brought them closer to home. Too many still
missed the point when they had to be back and stay there.

The same plan had to handle opposite pushes from the same starting point.
A fresh wall reading could tell them apart every time. Changes inside
the lattice gave a less reliable clue. At the much smaller scale of the
traces the lattice forms naturally, we could not establish a benefit.

Most failures were already visible at the first required check. Even
if we could look ahead and pick whichever of the available corrections
worked best for each disturbance, too many starts would still miss the
deadline. I would next move the same correction earlier and keep the
deadline fixed. That would test whether the walls need more time to
respond or a different kind of help.

## Technical Details & Receipts

### What passed

The [registered primary outcome](cb-003s.md) failed. The large wall-guided
write reduced mean square error by **23.43% relative to the advance plan**
and **27.45% relative to no write**. Both gains passed the adjusted tests.
Neither comparison of sustained individual recovery passed. The original
mean-wall reliability bar also failed. [Compare the policies and sizes](surprise-003s.html).

We used the same external loads as [R](result-003r.md). In S we allowed
16 unpushed settling updates before imposing both signs of the disturbance
on copies of a single state. At all 64 pre-shock readings both walls
were within tolerance. The push translated the wall variables and their
slow partners together. We allowed 4 more living updates before the write.
There was no filtering for successful starts. Timing and size were known.
Only the direction was hidden at commitment. The different launch histories
and timing prevent a direct comparison of success rates with R.

At the intervention each policy could select among actual continuations
with common input state and initial random seed. The plan chose direction
using the wall mean just before the disturbance. The fresh wall rule
read it just before the write. The interior rule read only changes in the
19 non-wall live coordinates, using the earlier Q response matrix. All
active assignments used current interior K to set a prescribed lag. This
compares when the **direction** is chosen. It does not compare fully blind
hardware with an autonomous instrument. Rejection sampling can separate
the random streams after the common first block.

### Recovery, with the target kept fixed

Use all 32 preparations. Each individual pass requires both walls within
.02−10⁻¹² of .9575 at every update 28–36, for both signs in both repeats.
Mean passes use the wall average at each of the same checks. The error
column gives individual-wall mean square error multiplied by 10⁶.

| Final lag norm | Direction selection | Individual passes | Mean passes | Error × 10⁶ |
|---|---|---:|---:|---:|
| Unchanged | No write | 5 | 9 | 231.72 |
| .04 | Plan ahead | 6 | 13 | 219.55 |
| .04 | Read interior | 11 | 17 | 197.86 |
| .04 | Read walls | 13 | 20 | 168.11 |
| .008 | Plan ahead | 4 | 12 | 232.68 |
| .008 | Read interior | 3 | 13 | 237.11 |
| .008 | Read walls | 3 | 12 | 226.48 |
| .0014 | Plan ahead | 5 | 13 | 234.76 |
| .0014 | Read interior | 3 | 13 | 234.15 |
| .0014 | Read walls | 4 | 13 | 231.53 |

For the large wall rule, all mean endpoint floors passed in both repeats
(30 negative, 32 positive, 30 joint, minimum 6/8 joint per batch).
Staying throughout required 24/32 mean passes. Of 19 individual failures,
12 also failed the mean test and 7 had an individual escape while the
mean stayed inside.

### Registered comparisons

[One two-sided sign test per comparison](surprise_score.py) uses each
preparation once. Assume independent starts with equal conditional win
and loss probabilities under the null, excluding ties. The Holm family
includes all 24 tests across sizes, sensors, outcomes and controls.
The table shows the large setting. All 16 adjusted p-values at the
other sizes were 1. [All votes and tests](receipts/cb-003s/summary.json)
are preserved. No fresh sensor at any size passed the full rule.

| Fresh signal | Outcome | Against | Wins / losses / ties | Raw p | Holm p |
|---|---|---|---:|---:|---:|
| Wall | Lower error | Plan | 31 / 1 / 0 | 1.537×10⁻⁸ | 3.688×10⁻⁷ |
| Wall | Lower error | No write | 30 / 2 / 0 | 2.463×10⁻⁷ | 5.666×10⁻⁶ |
| Wall | Both stay | Plan | 7 / 0 / 25 | .01563 | .3125 |
| Wall | Both stay | No write | 9 / 1 / 22 | .02148 | .4082 |
| Interior | Lower error | Plan | 24 / 7 / 1 | .003327 | .06986 |
| Interior | Lower error | No write | 26 / 6 / 0 | .0005351 | .01177 |
| Interior | Both stay | Plan | 6 / 1 / 25 | .125 | 1 |
| Interior | Both stay | No write | 7 / 1 / 24 | .07031 | 1 |

The interior reading improved squared error against no intervention.
It did not establish an advantage over the advance plan. The many tied
pass indicators limit what we can resolve about reliability. A failed
gain test does not establish equivalence.

### Why the time of the reading mattered

The [Lean comparison](SurpriseChoice.lean) shows a sign fixed in advance
opposes exactly one of the paired shocks. A sufficient condition for
sensing both is that the absolute value of the sum of settled error
and subsequent drift in each history stays below the shock magnitude.
The largest measured absolute sum was below .012282. The wall
rule opposed 128/128 pushes, the plan 64/128 and the interior rule
93/128. These are related observations from 32 starts. No extra tests
are attached. The theorem about squared loss also assumes a common
positive linear half-response. The simulator need not satisfy it.

The registered descriptive bound let each repeat choose its best single
direction with hindsight while still covering both shocks. At .04 the
best possible individual pass count was 10/32, with minimum error
200.54×10⁻⁶ when optimized separately. The wall-guided rule surpassed
both on this sample. The bound applies to the specified timing and
magnitude and two permitted signs, with no abstention.

The [post-lock decomposition](surprise_followup.py) allows unequal
responses. For each wall and observation let c be the center of the
two signed-write errors and h half their difference. The average of
their squared errors equals c²+h². Choosing polarity s gives a reduction
of −2sch relative to that average. At .04 the equal-polarity error was
230.12×10⁻⁶. Wall selection reduced it by 62.01×10⁻⁶, accounting for
about 97.5% of the total reduction against no write. This is an algebraic
split on the recorded outcomes. It compares only the recorded choices.

### A limit on what a better selector could rescue

A [separate exploratory check](surprise_limits.py) gave a chooser the
complete future of each individual history, including the sign of the
push. It had to choose one saved continuation and keep it throughout
the scoring window. The [bounds](receipts/limits-003s.json) apply only
to these archived paths at this intervention time.

| Permitted choices with hindsight | Both walls throughout | Mean throughout |
|---|---:|---:|
| Either large direction | 13 | 20 |
| Either large direction or no write | 15 | 21 |
| Any tested size and direction or no write | 16 | 22 |

The wall-guided large intervention already attained the first row.
Of its 19 individual failures, 18 were out of range at the first required
check. At the final check alone 24/32 were inside individually, compared
with 14/32 at the first. Only 13 stayed throughout. Even the full menu
could put at most 16/32 inside individually at the first check. The
held-mean ceiling of 22/32 falls below the original 24/32 requirement.

This finding identifies a limit on choosing among these options. It
cannot establish that an earlier write would work. The next comparison
should hold the surprise, size, total evolution time and scoring window
fixed, and change only the delay before intervention. Measure the cost
of reading too early for an interior signal to form. A continuous
controller would be a separate experiment.

### Accounting and reproducibility

The [ledger](surprise_ledger.py) includes settling, gap, intervention
and continuation. Across 128 histories the median natural interior lag
norm was .001239, maximum .004709. The small write matched the earlier
study's approximate median. It replaced a vector and could remove storage,
which happened on 56/128 histories. It did not test an unaltered natural
memory. The large norm was about 32 times this study's median.

| Policy | Mean storage jump | Rate work | Weighted work | Smooth source net |
|---|---:|---:|---:|---:|
| No write | 0 | .00058463 | .00968703 | −.00068006 |
| Large plan | .00079854 | .00058557 | .00972016 | −.00044575 |
| Large interior | .00079854 | .00057281 | .00955066 | −.00039446 |
| Large wall | .00079854 | .00056625 | .00947572 | −.00042449 |
| Medium wall | .00003054 | .00057660 | .00956763 | −.00058328 |
| Small wall | −.00000048 | .00058665 | .00971173 | −.00054702 |

At the shock, the fixed-source transfer 10 J ΔΣK_wall averaged zero by
pairing, with mean absolute size .00574445. Both polarities have equal
storage input at fixed size on a given history. Actual reset distances
and later work can differ. [Detailed accounts](receipts/followup-003s.json)
use model units. Sensing and intervention have no calibrated laboratory
cost. The external source remained active. This is evidence about one
timed intervention in an augmented simulation. It leaves autonomous
stability, a new physical field and gravitational coupling open.

* [Pre-run review](review-003s.md) and [lock](receipts/cb-003s/lock.json)
  at `4c7bd9411d9fb2789d4aadd69b9584845e600e6d` with Foundation
  `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf`. Pre-run bundle SHA-256
  `b8ffc1b0fa29001ca7fbb9a4caed1c23394781b909acd08b2a661ee72b57e8f6`.
* [Six local proofs](receipts/lean-003s.log) passed with warnings fatal
  and only standard axioms. The [clean run](receipts/run-003s.log) recorded
  64 settling paths, 128 disturbed histories and 896 continuations, with
  15,872 living updates and 262,144 total sweeps including warmups. Every
  gate passed. The largest work residual was 4.95×10⁻¹⁵ or less.
* [Independent reconstruction](surprise_audit.py) verified choices,
  bounds, scores and all adjusted tests. [Check log](receipts/check-003s.log).
  An archived single-start rehearsal exposed a hardcoded ensemble count
  in the post-lock diagnostic. Using the supplied sample count fixed it.
  The locked code, observations and decisions were unchanged.
* [Summary](receipts/cb-003s/summary.json) SHA-256
  `02e97cf9c9daa7ebafbfb8e60525566fad27a2a3a730ec2eadcbd5ab202f6916`.
  [Raw manifest](receipts/cb-003s/SHA256SUMS) SHA-256
  `a2bb1b601e917eabd0c3ede0bb1dceecf9e9ae7a10ef5d9f3fab71ad6e5372de`.
* The [clean replay](receipts/replay-003s.log) matched all 36 files byte
  for byte. It provides no new independent samples. All original archives
  are preserved in local commit `5eb12c96c`. The duplicate replay and
  temporary checkout were removed after verification.
  [Reproduction instructions](README.md#reproduce-cb-003s).
