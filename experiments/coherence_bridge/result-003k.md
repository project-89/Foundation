---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003k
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
  - doc_id: coherence-bridge-result-003j
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [CliffordCLR, drift, repeated releases, sustained recovery]

# SYNCHRONIZATION
last_sync: 2026-12-16
sync_notes: Report the locked release tests, independent checks and retrospective limits.
---

# Can the starting state tell us which way the walls will drift?

We made exact copies of the same starting lattice, pushed them in opposite
directions and let them move. Then we did it again, changing only the random
draws after release. We wanted to know whether a tendency to slide to one
side was already present before the push.

**We found no reliable warning at launch.** The direction changed as often
as it repeated. The initial alignment also failed to tell us which way the
copies would drift. We left the proposed selection experiment unopened.

The slower schedule still helped the copies come back. But a start that
worked on one release could miss on the next. Fresh fluctuations sometimes
moved the pair off center. Other times the copies ended up so far apart
that sliding them together in either direction could never fit them both
back into the target range.

That changes the next experiment. We should vary how much of the fluctuating
motion the walls respond to while keeping the time available to settle the
same. We need to see the copies stay close to each other **and** close to
home across repeated releases.

## Technical Details & Receipts

### Locked tests

The [protocol](cb-003k.md) fixed the two tests at update 32. We regenerated all
32 distinct microscopic CB-003J starts, including their full link digests,
launch loops, warmup alignment and 4 previously checked external supports.
Each start supplied two independent long triplets A and B and a separate short
triplet. Every triplet has a downward push, an untouched control and an upward
push. All 288 post-launch random streams are distinct. The archived outcomes
motivated the study and never enter the new test statistics.

Let y be the signed error of the midpoint of the two pushed wall strengths
relative to x = 0.9575. Each copy's strength averages the two outer horizontal
couplings. The launch predictor z is the instantaneous midpoint rate evaluated
on the last warmed links, before the first new sweep. Each of 16 pairs matches
support, initial order and warmup duration. Δ means first start minus its match.
Using the raw signs and the matched contrasts answers different questions.

| Test | Absolute sign agreement | Matched order agreement | Raw p | Holm p |
| --- | ---: | ---: | ---: | ---: |
| A predicts B | 16/32 | 9/16 | 0.674515 | 1.000000 |
| Launch rate predicts mean of A and B | 12/32 | 6/16 | 0.934906 | 1.000000 |

The [exact enumeration](repeat_verdict.py) uses the magnitudes as well as
signs. For T₁ = Σ Δy_A Δy_B = −0.000319959, 44,205 of 65,536 within-pair
relabelings reached or exceeded the observed value. For T₂ = Σ Δz Δ((y_A+y_B)/2)
= −0.000020913, 61,270 reached or exceeded its absolute value. The latter
test admits either slope. The normalized repeat agreement was −0.13594.
Ties enter both tails. The descriptive sign counts receive no separate tests.
The [interactive view](repeat-003k.html) includes the earlier checkpoints.

Both tests assume the relevant release labels are exchangeable within
matched pairs under their nulls, independently across pairs. At familywise
0.05 neither passed. **No C streams were opened.** No state was removed,
symmetrized or chosen on an outcome. The proposed lower-|z| rule remains
untested. A failure to detect association among 16 contrasts with 2 releases
per state cannot exclude other predictors, weak effects or dependence in
the magnitude of drift.

### What repeated successfully?

Joint return requires both pushed copies inside the open tolerance
h−10⁻¹², h = 0.02. Sustained return requires this at every update 24–32.
Every column below uses the same 32 starts. These are descriptive comparisons.

| Measure | A, 16 sweeps | B, 16 sweeps | Short, 4 sweeps |
| --- | ---: | ---: | ---: |
| Downward / upward inside at 32 | 25 / 30 | 26 / 30 | 21 / 24 |
| Untouched inside at 32 | 31 | 28 | 17 |
| Both pushed copies inside at 32 | 25 | 24 | 14 |
| Joint counts by support, out of 8 | 8, 6, 5, 6 | 3, 8, 6, 7 | 3, 6, 2, 3 |
| All three copies inside at 32 | 24 | 21 | 7 |
| All four pushed outer walls inside individually at 32 | 20 | 21 | 6 |
| Joint at 128 post-launch sweeps per copy | 19 | 24 | 14 |
| Sustained joint return | 21 | 19 | 9 |

At equal work, the long runs had 8 updates and the short run had 32.
At equal update count the long runs had 4 times the gauge work. The former
comparison changes integration time, and the latter changes gauge work.
Neither isolates the effect of averaging. Against the earlier J thresholds,
A had 25 downward hits against a minimum of 26. B reached only 3 joint
returns in its first batch against a minimum of 4. K did not designate a
new reliability test.

Joint return at 32 succeeded in both long releases on 18 starts, changed
on 13 and failed twice on 1. Sustained return succeeded twice on 13,
changed on 14 and failed twice on 5. Treating the releases as 64 distinct
starting geometries would misrepresent this overlap.

### A limit on shifting the midpoint

The [earlier run](result-003j.md) saw contraction in every long trial.
This time 28 of 32 gaps shrank in A and 30 in B. At update 32, of the
15 missed long triplets, the half-gap alone reached tolerance in 5, the
absolute midpoint alone in 2, both in 1 and their sum alone in 7. The
[return identity](MatchedKick.lean) equates the larger absolute error to
that sum. These counts cover release events on repeated starts.

A supplementary [Lean proof](DriftPartition.lean) gives a stricter check
over the full late window. For an observed set of errors, a single shift
can bring every error strictly inside ±t exactly when max(error)−min(error)
is less than 2t. The optimal subtraction is halfway between the extremes.
We evaluated this condition on the recorded paths, requiring success in
**both** A and B throughout updates 24–32.

| Shifts allowed per starting state | Starts fitting the range, out of 32 |
| --- | ---: |
| None, observed | 13 |
| A single constant shared across releases and updates | 18 |
| A different shift per update, shared across releases | 19 |
| A separate shift for each release at every update | 24 |

The last row still requires both copies of a pushed pair to receive the
same shift. Even that freedom fails on 8 starts because a gap became too
wide. On A and B separately the corresponding limits were 26 and 29.
The last 3 rows use future observations. They are upper bounds for
translations of these fixed paths. They give no demonstrated gain, and
they do not bound a physical change that alters the subsequent dynamics.

### How much variation followed the release?

For one matched pair write a,b for the first start's A,B outcomes and
c,d for its match's A,B outcomes. The [signed partition](DriftPartition.lean)
is exact for the data, in squared coupling units.

    (a²+b²+c²+d²)/4 = ((a−b)²+(c−d)²)/4 + (a−c)(b−d)/2 + (ad+cb)/2

| Term averaged over matched pairs at update 32 | Value × 10⁶ |
| --- | ---: |
| Observed mean squared midpoint error | 81.6353 |
| Within-start release term | 78.4070 |
| Matched difference term | −9.9987 |
| Cross-start term | 13.2270 |

Conditional on fixed starts and independent, identically distributed
repeat draws, the first term on the right estimates mean within-start
variance. Its scale is close to the whole observed mean square. The
matched and cross-start terms have expectations (μ₁−μ₂)²/2 and μ₁μ₂ for
conditional means μ₁ and μ₂. If the starts themselves are independent
draws from the same distribution within a preparation group, the latter
two expectations average to the variance of state means within that
group and its squared group mean. The group mean can include common bias.
The signed estimates can be negative. They are not shares of a variance
budget or measurements of physical energy.

Predicting B directly from A gave a root mean square error of 0.01252.
Swapping the start labels within pairs gave 0.01170. The difference
between swapped and direct **squared** errors is exactly twice the
matched term. These are descriptive restatements of the repeat contrast.
See the [accounting code](repeat_followup.py) and [receipt](receipts/followup-003k.json).

### Scope and next experiment

The SU(5) CliffordCLR box uses N = 11, L = 2 and T = 8. Fixed couplings
are preparation controls only. During each release the couplings evolve
with the unchanged update, including 32 Euler substeps over 1.5 per block.
The external source −10J(K_L+K_R) per cell remains on throughout. These
finite-time simulations establish neither autonomous stability nor a
new propagating field, coupling to gravity or repulsive force.

A useful next control would advance the same number of gauge sweeps per
update in both conditions. Compare the mean of all 16 samples to a
randomly chosen balanced subset of 4 from that same length of history.
For example, divide the positions into the sets {i, 9−i, 8+i, 17−i}
for i = 1,…,4. Each set spans all quarters and has mean position 8.5.
Every position belongs to one set. Choosing a set uniformly preserves the
expected block mean conditional on that block. The nonlinear response
and subsequent paths may still change. Predeclare fresh streams, the
untouched controls and sustained recovery across repeats. Track both
midpoint and gap. This design suggestion supplied no data to K.

### Verification

* The [pre-run review](review-003k.md) preceded local lock
  `ba77ad32ede074387c70498f36ed905f92b1a0b9`. The [environment record](receipts/cb-003k/lock.json)
  pins Foundation at `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf` and the
  pre-run bundle at `ce1665aa461fb3bf73e09afe1e0ff83d1f536cbc3384b1c5b6863c80ee9416d9`.
* The [run](receipts/run-003k.log) covered 118,784 gauge sweeps and 9,216
  live updates. All 288 paths stayed intact. All numerical gates passed.
  Maximum source and step errors were 3.42×10⁻¹³ and 8.89×10⁻¹⁶ or smaller.
  Minimum recorded motion exceeded 10⁻⁴. No alignment blocks were clipped.
* All 5 [locked identities](RepeatDrift.lean) and 4 supplementary identities
  compiled with warnings fatal and only standard axioms. See the [first log](receipts/lean-003k.log)
  and [supplementary log](receipts/partition-003k.log). No proof assumes
  the observed outcomes or proves the randomness assumptions.
* The driver reconstructed the [screen](receipts/cb-003k/screen.json) and
  [summary](receipts/cb-003k/summary.json) from the [archives](receipts/cb-003k/SHA256SUMS).
  Independent post-run review recovered all endpoint paths, signs, return
  counts, tails and the closed selection gate. A separate interval-intersection
  calculation from raw wall values reproduced all retrospective limits.
* The [clean replay](receipts/replay-003k.log) matched all 37 files byte
  for byte. Replay uses the original seeds and adds no independent evidence.
  See the [reproduction steps](README.md#reproduce-cb-003k) and [program hashes](SHA256SUMS).
