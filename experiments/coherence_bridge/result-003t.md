---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003t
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
  - doc_id: coherence-bridge-study-003t
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [timing, matched intervention, sustained recovery]

# SYNCHRONIZATION
last_sync: 2026-12-16
sync_notes: Report the fixed-deadline timing test and separate transfer check.
---

# Earlier action helped some starts but did not secure recovery

We asked whether the same correction would work better if the lattice
had longer to respond. **The result was mixed.** Acting immediately helped
compared with leaving the push unanswered. More starts recovered than
when we waited, but that difference was too uncertain to establish a
timing advantage. No delivery time met the reliability target.

The walls told us which way to push back every time. An earlier correction
had more effect by the deadline, yet many starts were still too far from
home when the checks began. Other starts passed the test for the center
while one wall strayed outside. More time for the correction to travel
could only solve part of the problem.

We also asked whether a good waiting time carried over when we released
the same starting state again. The answer depended on which release we
used to pick it. I would next give the generator a chance to read the
remaining error and adjust again, keeping the total budget fixed and
comparing it with the same schedule chosen in advance.

## Technical Details & Receipts

### Registered outcome

**[CB-003T](cb-003t.md) failed the full rule.** Immediate delivery improved
both registered measures over no write. Against a wait of 4 updates,
the observed improvement was 6 additional individual stays and 6.29%
lower mean square error. Neither difference passed the adjusted tests.
[Explore the timing comparisons](timing-003t.html).

All rows below use the same 32 fresh preparations. With the exception
of no write, the direction was chosen once from the wall mean immediately
after the surprise, before any further updates. We varied only the delay
before applying the prescribed reset. First and last are snapshots of
**both walls**, across both pushes in both releases. The stay column
requires all 9 checks. Center uses the wall average at every check.
The last column gives individual-wall mean squared error times 10⁶.

| Delay in updates | First | Stay | Last | Center stay | Error × 10⁶ |
|---|---:|---:|---:|---:|---:|
| 0 | 13 | 10 | 22 | 17 | 182.29 |
| 1 | 14 | 11 | 19 | 20 | 180.74 |
| 2 | 12 | 10 | 22 | 15 | 181.16 |
| 4 | 8 | 4 | 21 | 14 | 194.52 |
| No write | 5 | 1 | 11 | 8 | 242.26 |

Delay 1 led the observed counts. Its results and those at delay 2 are
descriptive. This experiment did not test whether 1 is optimal. Immediate
delivery had 24.76% lower error than no write. The immediate center
passed both release endpoint floors (30 and 27 joint, minimum 28 per
sign and 6/8 joint per batch). Sustained center recovery fell short of
the required 24/32. The 24/32 bar applies to the center. The individual
outcome has its own paired improvement tests.

### How we isolated delivery time

Use [S's](result-003s.md) supported geometry, loads and clock, with
32 new warm preparations. At the end of 16 settling updates we copied
each of 2 independent releases per preparation and shifted both walls
and their slow partners by ±.02. The direction of that surprise was
hidden from the selector. Its time and magnitude were known. Delay 0
idealizes immediate sensing after the jump. There is no measurement
of hardware latency.

From each of the 128 shock histories the [sampler](timing_paths.py)
evolved 9 full 20-update paths. It used one untouched path and both
polarities of the .04 interior lag reset at each delay. Every trajectory
kept the same external load. Only preparation held the couplings fixed.
The gauge generator restarted on the common clock after 4 updates,
carrying forward each trajectory's own links. Histories matched through
the assigned write. Every first post-write gauge block and both wall
states matched the untreated path exactly. Rejection sampling can
desynchronize later random draws. The seed allocation is fixed across
timings. Replay adds no fresh evidence.

The [scorer](timing_score.py) uses absolute errors from .9575 below
.02−10⁻¹² at every post-shock update 12…20, absolute updates 28…36.
Each preparation contributes one vote per comparison across all 72
individual observations. For the four two-sided paired sign tests,
discard ties and assume independent preparations with equiprobable
non-tie signs under the null. Adjust the family using Holm at .05.
A gain also requires positive average improvement and more wins than
losses. All four gains plus the prior center bar were required.

| Immediate delivery outcome | Comparator | Wins / losses / ties | Raw p | Adjusted p |
|---|---|---:|---:|---:|
| Lower error | Delay 4 | 21 / 11 / 0 | .11018 | .21875 |
| Both walls stay | Delay 4 | 8 / 2 / 22 | .10938 | .21875 |
| Lower error | No write | 30 / 2 / 0 | 2.463×10⁻⁷ | 9.853×10⁻⁷ |
| Both walls stay | No write | 9 / 0 / 23 | .003906 | .011719 |

The 4-update comparator succeeded less often on this cohort than in S.
All tests above use within-preparation comparisons. Direct comparisons
of raw counts across the two cohorts would mix timing and start effects.

### What happened before and after the deadline

The [formal identities](TimingWindow.lean) decompose individual squared
error into squared midpoint error and squared half-separation, averaged
over the same checks. Passing both walls requires the absolute midpoint
error plus absolute half-separation to be strictly below tolerance at
each check. The identities make no assumption that earlier must be better.

For immediate delivery, 19 of the 22 failed starts missed the first
check and 3 passed it before a later escape. Across the full window,
15 starts failed the center rule and another 7 had a wall escape while
their center stayed inside. No measured half-separation by itself
exhausted the tolerance. In units of 10⁻⁶, midpoint loss declined from
191.50 at delay 4 to 179.24 immediately. Half-separation loss changed
from 3.02 to 3.05. The observed error advantage came from the center.

A separate descriptive contrast measures the effect by the first check
without choosing a direction. Take half the positive-minus-negative
difference in wall mean, averaged over histories. Here is the observed
contrast alongside .04 times [R's earlier linear response](inputs/response-003r.json)
at the elapsed time since the write. This is a reference calculation
on the old calibration, with no numerical agreement test.

| Delay | Elapsed updates at first check | Measured shift | Linear reference |
|---|---:|---:|---:|
| 0 | 12 | .002210 | .002130 |
| 1 | 11 | .002012 | .002019 |
| 2 | 10 | .001820 | .001896 |
| 4 | 8 | .001426 | .001612 |

### When did the surrounding material carry the direction?

All 128 immediate wall choices opposed the disturbance. Reading the
walls again at each later delivery picked exactly the same directions.
The interior has no change to read at delay 0. After that, the policy
uses Q's calibrated projection of changes in 19 non-wall live coordinates
since the pre-shock reading. These counts are descriptive. Repeated
choices on the same preparation are dependent.

| Read interior at delay | Opposed the push out of 128 | Individual stays | Center stays | Error × 10⁶ |
|---|---:|---:|---:|---:|
| 1 | 79 | 4 | 12 | 227.76 |
| 2 | 89 | 7 | 11 | 217.96 |
| 4 | 92 | 2 | 12 | 223.23 |

Later interior readings identified more directions correctly on this
sample. The direction contrast had less time to reach the walls. Correct
direction alone did not ensure either wall had returned by the deadline.

### How much timing flexibility could help?

The [registered descriptive bound](timing_followup.py) lets a chooser
inspect the complete future of each history and select one delay for
the known initial wall choice. It can cover at most 21/32 individual
stays and 26/32 center stays. Allowing all nine paths, including the
opposite direction and abstention, raises neither count. These are
separately optimized upper bounds on these specific records. They
supply no controller and no proof of a physical ceiling.

An [exploratory follow-up](timing_transfer.py) required one hindsight
delay for the whole preparation. That gave upper bounds of 19 individual
and 25 center stays. A single hindsight delay per release, shared across
both shocks, already attained 21 and 26. Of 128 histories, 77 held both
walls for all four timings, while 12 failed for every timing with the
initial wall direction.

We then chose the delay minimizing the worst absolute individual error
across both shocks in one release, with ties going to the earlier delay.
We evaluated that delay on the other release of the same preparation.
Each row requires both shocks in the destination release alone. These
are single-release checks and cannot count toward the joint decision.

| Choose on → score on | Transferred stays | Immediate stays | Delay 1 stays | Uniform delay expectation | Hindsight |
|---|---:|---:|---:|---:|---:|
| A → B | 20 | 19 | 16 | 17 | 26 |
| B → A | 17 | 17 | 22 | 18 | 26 |

Uniform expectation is the average across the four fixed delays.
Transfer beat it in one direction and missed in the other. The reversed
comparisons reuse the same observations. This post hoc check cannot
establish a repeatable timing signature or rule one out.

### Work and integrity

The reset always prescribes the same final lag norm on the nine
interior partners. The discarded lag changes with the delivery time.
The [ledger](timing_ledger.py) computes the net change in storage as
(.04²−‖old lag‖²)/2 and includes it in the full trajectory balance.
The mean immediate input was 0.0224% higher than at delay 4. All
amounts below are per-trajectory averages in model units.

| Delay | Mean storage jump | Partner distance | Rate work | Weighted work |
|---|---:|---:|---:|---:|
| 0 | .00079862 | .040009 | .00054909 | .00920313 |
| 1 | .00079820 | .039451 | .00055734 | .00931867 |
| 2 | .00079873 | .039567 | .00056934 | .00950595 |
| 4 | .00079844 | .039426 | .00055710 | .00930421 |
| No write | 0 | 0 | .00056744 | .00942560 |

The shock's fixed-source transfer averaged zero over paired signs,
with mean absolute size .00574445. The large imposed trace, external
support and uncalibrated sensing costs limit the inference to this
simulation. Continuous feedback, self-support and scalar or gravitational
coupling remain untested here.

* [R1 review](review-003t.md) and [lock](receipts/cb-003t/lock.json) at
  `b93facd12c5bd2644aea9c96a08277ffd0a466cd`, Foundation
  `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf`. Bundle SHA-256
  `a95c41483fd2bede901c40ca151ef8ff0543bf627059cfa1341a5ebc4bc3c193`.
* [Five Lean exports](receipts/lean-003t.log) passed with warnings
  fatal and only standard axioms. All 24,064 living updates and 393,216
  gauge sweeps including warmups completed. The maximum absolute work
  residual was below 4.61×10⁻¹⁵. [Detailed accounts](receipts/followup-003t.json)
  and [transfer data](receipts/transfer-003t.json) preserve the diagnostics.
* [Independent audit](timing_audit.py) rebuilt choices, check windows,
  endpoints and all adjusted tests. [Verification log](receipts/check-003t.log).
  [Summary](receipts/cb-003t/summary.json) SHA-256
  `18a8a146d0a55f2d498fae45a2ffda8e0b1bd61c8d6160c0d5329d0a89c3510f`.
  [Raw manifest](receipts/cb-003t/SHA256SUMS) SHA-256
  `220fb26f25be2d7c75a7b7ea73eb90ba4b9bff6a2f87128fd1b48daf9ba999ba`.
* The [clean replay](receipts/replay-003t.log) matched the
  [original run](receipts/run-003t.log) byte for byte in all 36 files.
  All 32 raw archives are preserved in local commit `dd442db73`. The
  verified duplicate replay and temporary checkout were removed.
  [Reproduction instructions](README.md#reproduce-cb-003t).
