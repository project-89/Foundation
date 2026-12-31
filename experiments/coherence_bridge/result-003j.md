---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003j
version: 1.0.0
last_updated: 2026-12-15
status: complete
author: Codex
contributors: []

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-program-001
    relationship: extends
child_docs: []
related_docs:
  - doc_id: coherence-bridge-result-003i
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [individual recovery, matched schedules, fluctuation resistance]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Report CB-003J matched schedule tests, individual return and replay.
---

# Did the walls come back reliably?

We wanted to know whether an individual wall would return after a push.
In our earlier test the average came back, even though many individual
copies missed. This time we gave the links longer to settle between
changes in the strength of the wall.

**The extra time helped, but neither schedule met our reliability target.**
With the longer wait, twice as many pairs returned together. The improvement
also showed up when we compared the schedules after the same amount of work
sampling the links.

The most useful clue came from the misses. With the longer wait, every
pair ended closer together than it started. The problem was where the
copies met. Some pairs moved too far to the same side. In others a smaller
shift, combined with the remaining gap, left a copy out of range. We also
saw less wandering in the untouched walls.

Next we should start from the same warmed lattice repeatedly and change
only the random draws after release. If a particular starting state keeps
drifting in the same direction, preparation matters. If it wanders in
different directions, improving the initial calibration alone is unlikely
to solve the problem.

## Technical Details & Receipts

### Verdict against the locked criteria

All 4 independent calibration checks and all 5 numerical checks passed.
The [decision code](reliable_verdict.py) retained all 32 matched starts.
The reliability thresholds are design choices for this experiment. They
are not guaranteed population rates.

| At update 32 | Required | 4 sweeps | 16 sweeps |
| --- | ---: | ---: | ---: |
| Downward push inside | ≥26/32 | 14/32 | 26/32 |
| Upward push inside | ≥26/32 | 21/32 | 26/32 |
| Both inside on the same start | ≥24/32 | 10/32 | 20/32 |
| Worst batch, both inside | ≥4/8 | 1/8 | 2/8 |
| Disconnected paths | 0 | 0 | 0 |
| Overall | All criteria | **Failed** | **Failed** |

The longer schedule met the two separate directional thresholds exactly.
Its 6 downward and 6 upward misses occurred in disjoint trials. That left
20 joint returns, 4 below target. The original schedule had 7 trials
where both pushes missed. See the [matched records](reliable-003j.html)
for each path and the comparison over time.

### Did the longer schedule help?

Both copies returned only with the longer schedule in 14 matched trials
and only with the original schedule in 4. There were 14 ties, including
6 joint successes on both schedules. The observed improvement was 10/32,
or 31.25 percentage points. The [predeclared directional test](cb-003j.md)
gives

    P(Binomial(18, 1/2) ≥ 14) = 4048 / 262144 = 0.01544189453125.

This passed the 0.05 criterion. Given the chosen loads and warmed states,
the null says the longer schedule has no higher joint success probability
at any of those starts. Conditional on a discordance at a start, the chance
of a longer-schedule win is at most half under that null. Separate post-fork
streams across starts support the binomial upper bound. This is the sole
inferential test. It does not establish a positive effect at every start,
a population-average effect across arbitrary preparations or population
reliability above the target.

| Other observations | 4 sweeps | 16 sweeps |
| --- | ---: | ---: |
| Joint returns after 128 release sweeps per copy | 10/32 | 21/32 |
| Joint return throughout updates 24–32 | 6/32 | 15/32 |
| All 4 individual walls of the pushed copies inside at 32 | 8/32 | 17/32 |
| Untouched copy inside at 32 | 17/32 | 26/32 |
| Both pushes and untouched copy inside at 32 | 7/32 | 15/32 |

At 32 updates, the longer schedule spent 512 post-fork gauge sweeps per
copy versus 128. The equal-sweep comparison uses 8 longer updates versus
32 original ones. It matches gauge work, with different coupling integration
times and different numbers of Euler substeps. These secondary counts have
no separate significance tests.

### Replication and preparation

| Joint returns at 32 | 4 sweeps | 16 sweeps |
| --- | ---: | ---: |
| Batches 1, 2, 3, 4, each out of 8 | 3, 1, 2, 4 | 5, 6, 2, 7 |
| Ordered / disordered, each out of 16 | 3 / 7 | 9 / 11 |
| Warmup 128 / 384, each out of 16 | 4 / 6 | 10 / 10 |
| Initially shared / independent streams, each out of 16 | 5 / 5 | 11 / 9 |

The direction of the improvement survived independent random streams and
both warmup lengths. Batch 3 tied at 2/8 despite the smallest estimated
initial mismatch. Within these data there is no consistent rescue from
longer warmup alone. Each breakdown reuses the same 32 starts.

### How the test works

[The protocol](cb-003j.md) fixed the stronger CB-003I setting x = 0.9575,
a common wall kick h = 0.02, and the primary time at update 32. The
observable for one copy is the mean of its two outer horizontal couplings.
A hit requires absolute error strictly below h−10⁻¹². Launches on the
boundary do not count. Joint return requires both pushed copies of the
same warmed lattice inside this range. A disconnection is a miss. Return
here describes a finite-time observation. It does not establish attraction
for arbitrary times or physical stability.

In each of 4 batches we drew fresh calibration and validation controls at
the [archived profile](inputs/anchors-003i.json). We froze the loads before
any validation or release. The [driver](reliable_study.py) prepared 8 warm
states per batch, covering all combinations of ordered/disordered start,
128/384 warm sweeps and shared/independent initial random streams within
a triplet. Each of the 32 states supplied copies for both schedules, with
separate streams between schedules. The independent comparison unit is
the warmed state conditional on each batch's load. The 192 individual
trajectories do not constitute 192 independent replications.

Every live copy updated all couplings under the same externally supported
SU(5) CliffordCLR law in the finite N = 11, L = 2, T = 8 slab. Fixed K
was a baseline only. We varied the number of gauge sweeps contributing
to a coupling update from 4 to 16. The block average enters the alignment
before each Euler integration. This changes both temporal averaging and
the amount of link evolution per change in K. The experiment does not
isolate these effects, identify a physical clock or test gravity.

### Fresh calibration checks

[A chose each load](receipts/cb-003j/calibration.json) from 8 fixed-profile
chains with 128 warm and 256 measured sweeps. B used a separate 8 chains
per batch. The initial bias diagnostic is |J−j_B| R(x) × 1.5 × 32. It
estimates how far the initial raw load mismatch alone would move the wall
if that rate persisted. It is a screen for large errors at the starting
profile, not a bound on the subsequent trajectory.

| Batch | Applied J | Held-out j_B | Initial bias diagnostic | Even stiffness range |
| --- | ---: | ---: | ---: | ---: |
| 1 | 0.014177 | 0.014565 | 0.00963 | [0.2671, 0.4305] |
| 2 | 0.014619 | 0.014277 | 0.00847 | [0.3120, 0.4891] |
| 3 | 0.014332 | 0.014209 | 0.00304 | [0.2257, 0.5687] |
| 4 | 0.014317 | 0.013937 | 0.00941 | [0.3199, 0.4853] |

All 4 batches passed. Odd stiffness was positive, the direct balance
checks passed and every initial bias diagnostic was below 0.02.
These are finite-resolution sensitivity ranges. Even the smallest
mismatch does not guarantee a good recovery rate.

### What the proofs allow us to infer

[IndividualReturn.lean](IndividualReturn.lean) proves 4 finite-sample
statements. For intact signed errors eᵢ with arithmetic mean μ,

    Σ eᵢ² = n μ² + Σ (eᵢ − μ)².
    number of misses × tolerance² ≤ Σ eᵢ².

The pair bound counts a trial once if either pushed endpoint misses
and uses the sum of squares of both errors. A counterexample shows
that signed bias can vanish while every endpoint misses. The proofs
do not assume independence. They give a conservative upper bound on
observed misses, not an estimate of future failure probability. Lost
paths have no intact error and must be counted separately.

The original schedule recorded 29 individual misses and 22 pairs with
a miss. Its total squared-error bound allowed up to 124.69 misses before
applying the trivial count limits. For the longer schedule the bound
was 37.57 against 12 individual misses and 12 pairs with a miss. It
cannot certify either reliability target here. Direct counting is sharper.

### Was the improvement mostly a change in bias or spread?

| Schedule and copy | Signed bias | Spread | Root mean square error |
| --- | ---: | ---: | ---: |
| 4, down | −0.01747 | 0.02918 | 0.03401 |
| 4, untouched | −0.01187 | 0.02467 | 0.02738 |
| 4, up | +0.00153 | 0.02000 | 0.02006 |
| 16, down | −0.00875 | 0.01314 | 0.01578 |
| 16, untouched | −0.00525 | 0.01216 | 0.01324 |
| 16, up | +0.00393 | 0.01432 | 0.01485 |

Spread uses the population denominator on the observed sample. It fell
for every arm. The magnitude of the upward bias rose slightly. Across the
two pushes the root mean square error fell from 0.02792 to 0.01532.
Subtracting the untouched mean square error from the pushed one gives
0.074 and 0.149 in units of h², respectively. The longer schedule reduced
absolute error for both pushed and untouched paths. These data do not
show a reduction in the excess squared error attributable to a push.

### Why the remaining pairs missed

This analysis follows the lock. Apply the previous
[return identity](MatchedKick.lean) separately to each intact pair. For
pushed endpoint errors p and m, the farther error has magnitude

    max(|p|, |m|) = |(p+m)/2| + |(p−m)/2|.

The terms are the absolute displacement of the pair's midpoint from x and
half the remaining gap. Both must fit together inside the push radius.
The midpoint is computed from the two pushed copies. It need not track
the independent motion of the untouched copy.

| Supplementary observation | 4 sweeps | 16 sweeps |
| --- | ---: | ---: |
| Absolute gap shrank from launch | 24/32 | 32/32 |
| Mean absolute gap / starting gap | 0.760 | 0.394 |
| Mean absolute midpoint displacement / h | 0.779 | 0.476 |
| Miss from half-gap alone exceeding tolerance, midpoint inside | 4 | 0 |
| Miss from midpoint alone exceeding tolerance, half-gap inside | 5 | 6 |
| Both terms independently outside | 4 | 0 |
| Each term inside but sum outside | 9 | 6 |

At 16 sweeps, even the largest final absolute gap was 0.8723 times
the launch gap. In 11 of the 12 missed pairs, the untouched copy was
inside the range. The remaining errors cannot be identified reliably by
watching the untouched copy. The shares of signed midpoint variance within
calibration batches were 83% and 73% for the original and longer schedules.
These are finite-sample partitions. Warm states and release randomness
both vary within a batch, so their contributions remain unresolved.

### A clue from the first update

A second [supplementary check](reliable_followup.py) uses the recorded
first block. Before any change to K, the raw mean rate is linear in the
unclipped alignment at fixed K and J. We divided each 16-sweep block into
4 consecutive quarters. The rate at the full-block average agrees with the
average of the quarter rates. Across the 32 untouched copies the full-block
initial rate had standard deviation 0.00125 versus 0.00210 for the first
quarter of the same blocks and 0.00278 in the separate short schedule.

For the untouched 16-sweep copies, pooled quarter-rate variance 5.078×10⁻⁶
equals mean within-block variance 3.524×10⁻⁶ plus between-block variance
1.554×10⁻⁶. Correlated quarters are not extra trials. This shows a
possible contribution from averaging to the reduced spread at launch.
It cannot separate that effect from additional link evolution over the
whole run. See the [supplementary receipt](receipts/followup-003j.json).

### Next test

Repeat each exact prepared state with multiple independent streams after
release. Estimate signed midpoint bias for each state on one set of
streams, then test the prediction on held-out streams from that state.
Compare within-state scatter with between-state variation, keeping
calibration batches separate. Retain the untouched controls, equal-work
comparison and sustained return criterion. Do not retune the load using
a held-out path.

### Technical verification

* [Pre-run review](review-003j.md) and lock commit
  `329529b274d1befdc97f7ddea84f3bc7e777855e`. Foundation was pinned at
  `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf`. The [environment record](receipts/cb-003j/lock.json)
  gives pre-run bundle SHA-256
  `aceb0d8ad3a43cfe17d6ecc89e427f6808d13ef67863a1c149f28428b206b3ff`.
* Lean compiled all 4 statements with warnings fatal and only standard
  axioms in the [proof log](receipts/lean-003j.log).
* The [run](receipts/run-003j.log) recorded 64 baseline chains, 32 live
  worlds, 224 distinct seed values, 94,208 gauge sweeps and 6,144 living
  updates. All 192 paths remained intact through the planned horizon.
  The [summary](receipts/cb-003j/summary.json) and paired tail were
  recomputed from the [raw archives](receipts/cb-003j/SHA256SUMS).
* An independent post-run reviewer reproduced the held-out loads,
  direct stiffness checks, joint and sustained outcomes, equal-work
  counts and conditional tail. Independent path reconstruction agreed
  across all 192 trajectories to within 1.91×10⁻¹⁴. No scientific
  discrepancy was found.
* The [clean replay](receipts/replay-003j.log) matched all 101 files
  byte for byte. It used the original seeds and adds no independent trials.
  See [reproduction instructions](README.md#reproduce-cb-003j) and
  [program checksums](SHA256SUMS).
