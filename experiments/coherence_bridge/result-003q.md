---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003q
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
  - doc_id: coherence-bridge-study-003q
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [moving equilibrium, wall memory, paired recovery]

# SYNCHRONIZATION
last_sync: 2026-12-16
sync_notes: Report the fresh recovery replication and separate the locked forecast from the exploratory history check.
---

# The interior predicted motion, but it also remembered the walls

We asked whether the surroundings can tell us where the walls will go after
a disturbance. **The answer was mixed.** With an elastic partner, the walls
were easier to predict when we used readings from their own surroundings.
Readings from a different release of the same starting material were less useful.

The strongest clue came from checking what the surroundings remembered. Much
of their signal matched the movement the walls had already made together.
Once we gave a separate prediction the recent history of the walls, adding
the interior reading made very little difference.

The original recovery test also gave us useful news. Elastic exchange helped
more starts stay near the fixed mark, although the average still hid individual
escapes. Measuring the very same paths against a moving mark made almost
every wall look successful. The mark itself never steered the walls.

Next we should start with identical walls and disturb only the surrounding
material. If the walls respond in the predicted direction, we can then test
whether their return actually depends on feedback from that material.

## Technical Details & Receipts

### Verdict

The [registered moving-equilibrium rule](cb-003q.md) **failed overall**.
The elastic forecast passed every comparison. The plain forecast did not
resolve an advantage over persistence. Neither motion law cleared all three
unpushed target comparisons. Nine of twelve contrasts favored the interior
after adjustment. The prespecified rule requires all twelve.

The **separate fixed-target replication passed**. With the original external
support, elastic met every engineering gate and improved the paired stay
count in its registered family. This applies to a fixed mean across walls,
two independent repeats and a finite window. See the [interactive comparison
and individual releases](moving-003q.html).

### What we could predict

Forecast from each of updates 16–24 to the corresponding update 8 steps
later. The two outer wall K values and the elastic partner's state initialize
motion only. The target uses the 19 other K values at the origin and the
load. These include the adjacent links, so the interior can carry a record of
past wall motion. Calibration used only the earlier P preparation chains.
We substituted the other repeat's interior at the same start, sign, time and
mode for the swap. No swap changed the dynamics.

Root mean squared errors are in coupling units, lower is better. The
forecast scores all signs and the unpushed controls. The second task
compares the estimated resting position itself to the later unpushed walls.

| Task and motion | Own interior | Other repeat | Load-specific constant | Last position | Fixed mark |
|---|---:|---:|---:|---:|---:|
| Forecast, full | .004869 | .005908 | .005607 | .005052 | — |
| Forecast, elastic | .002556 | .002841 | .002891 | .002857 | — |
| Unpushed target, full | .005216 | .011627 | .008242 | — | .008870 |
| Unpushed target, elastic | .003349 | .006483 | .004985 | — | .004847 |

Paired wins and losses count preparations with lower and higher own-interior
mean squared error. The two-sided sign tests assume independent preparations
and equiprobable signs under the null, conditional on a non-tie and the
fixed calibration. All repeats, checks and walls stay inside each preparation.
The [scoring code](moving_score.py) applies Holm across all 12 tests at .05.
There were no ties. Each contrast also required lower average loss.

| Motion | Task | Control | Wins / losses | Raw p | Holm p |
|---|---|---|---:|---:|---:|
| Full | Forecast | Constant | 27 / 5 | .000113 | .001018 |
| Full | Forecast | Swap | 27 / 5 | .000113 | .001018 |
| Full | Forecast | Last position | 21 / 11 | .110184 | .110184 |
| Elastic | Forecast | Constant | 28 / 4 | .0000193 | .000212 |
| Elastic | Forecast | Swap | 26 / 6 | .000535 | .003210 |
| Elastic | Forecast | Last position | 27 / 5 | .000113 | .001018 |
| Full | Unpushed target | Constant | 23 / 9 | .020062 | .060185 |
| Full | Unpushed target | Swap | 28 / 4 | .0000193 | .000212 |
| Full | Unpushed target | Fixed mark | 24 / 8 | .007000 | .035002 |
| Elastic | Unpushed target | Constant | 24 / 8 | .007000 | .035002 |
| Elastic | Unpushed target | Swap | 29 / 3 | .00000256 | .0000307 |
| Elastic | Unpushed target | Fixed mark | 23 / 9 | .020062 | .060185 |

### What stayed inside

Use the open radius .02−10⁻¹² at every update 24–32 in both repeats and
both push directions. The fixed mark is .9575. Each cell gives a count out
of 32. Only the first row earns the original engineering pass.

| Reference | Full mean | Elastic mean | Full each wall | Elastic each wall |
|---|---:|---:|---:|---:|
| Original fixed mark | 15 | 24 | 8 | 14 |
| Load-specific constant | 16 | 24 | 6 | 18 |
| Moving, own interior | 32 | 32 | 29 | 31 |
| Moving, swapped interior | 14 | 25 | 7 | 19 |

The fixed mark found 7 full and 10 elastic starts with an escape hidden by
the average. For example, on start 2, elastic A, down, at update 30, the
mean .941785 was inside while the left wall .936606 was outside. On start
17 the reverse scoring change is instructive. Both walls met the original
rule, yet at update 28 the elastic B upward left wall .975100 missed the
moving mark .954500. In total 18 elastic starts gained an individual-wall
pass under the moving score and one lost it. These are reclassifications.

The interior moved the calibrated target by .009275 RMS for full and
.006686 for elastic, with peak shifts .027012 and .020139. Both peaks exceed
the entire tolerance radius. The moving score alone cannot establish
stabilization. The [raw arrays](receipts/cb-003q/SHA256SUMS) contain exactly
the same releases for every scoring reference.

### Fixed replication

The elastic endpoint gates also passed. For A and B respectively, minus
counts were 28 and 31, plus counts 31 and 32, joint counts 27 and 31,
and minimum joint counts by load 6 and 7 out of 8. The 24 sustained starts
meet the threshold exactly. Seven elastic mean failures were downward only
and one upward only. The previous all-downward pattern did not repeat
exactly. Unpushed mean stays throughout updates 1–32 were 62/64 for full
and 64/64 for elastic.

| P replication endpoint | Full | Elastic | Favorable / adverse / tied | Raw p | Holm p |
|---|---:|---:|---:|---:|---:|
| Fixed mean stays | 15 | 24 | 11 / 2 / 19 | .022461 | .044922 |
| Midpoint scatter | .087523 | .018657 | 27 / 5 / 0 | .000113 | .000339 |
| Peak half-gap | .545895 | .654288 | 10 / 22 / 0 | .050102 | .050102 |

The [unchanged P family](exchange_verdict.py) is separate from the forecast
tests. The fixed improvement clears its cutoff narrowly. The average peak
half-gap grew, with the two-sided adjusted result just above .05. The
midpoint and half-gap here refer to opposite releases. The two physical
walls in each release constitute a separate pair.

### Why the interior reading can help without proving feedback

These are descriptive follow-ups after the lock. For a baseline forecast
error e (observation minus forecast) and a forecast correction c, the fall
in squared error is 2 e c − c². Splitting this identity into wall average
and half-difference shows that the average accounted for 99.48% of the full
gain and 99.53% of the elastic gain over the load-specific constant forecast.
For the unpushed elastic target, the overlap of the interior shift with the
later wall offset from the constant was 1.7601×10⁻⁵. The offset **already
present** contributed 1.7210×10⁻⁵ and subsequent motion only 3.9085×10⁻⁷.
The corresponding later-motion term for full was −2.1613×10⁻⁶.
These are signed products, not percentages of explained variance.
See the [decomposition](receipts/followup-003q.json).

A [further check](moving_history.py) chosen after seeing Q tests how much
an interior reading adds beyond recent wall history. It predicts the A−B
difference in **subsequent displacement**, cancelling the common push and
load. Separate linear projections of average and half-difference use A−B
wall positions at the origin and 8 updates earlier, plus current partner
lag where applicable. The extended projection adds the A−B interior
target shift. We fit all coefficients by least squares on P only. Q was
used solely for evaluation, but the question was chosen after inspecting Q.
This changes the prediction task and supplies no additional significance test.

| A−B displacement, all releases | History MSE | With interior MSE | Starts improved |
|---|---:|---:|---:|
| Full | .0000437400 | .0000434556 | 18/32 |
| Elastic | .0000110418 | .0000110943 | 16/32 |

The error fell .65% for full and rose .48% for elastic. The
[unpushed subset](receipts/history-003q.json) also changed by less than 1%.
This makes shared history a live alternative explanation. It cannot rule
out causal feedback encoded in that history.

### Scope and next test

The external source stayed on. A fixed profile served only for initial
preparation and the reference calculation. All couplings evolved after
release. The slab is an open model with Euclidean sampling, with no
calibration to laboratory time or energy. No autonomous structure, field
generator, independent propagating scalar or gravitational coupling follows.

For CB-003R, make identical copies at a forecast origin, including gauge
links, walls, partners and past history. Apply opposite small perturbations
to the surrounding coordinates only. Fix their direction using the prior
response, with a zero perturbation and a matched low-response direction
as controls. Measure the signed wall response before checking sustained
recovery of each wall. Account for injected work. This tests a direct
causal influence. A second, separate intervention would need to break
the return path while preserving the wall's own response and matching the
drive to identify the contribution of reciprocal stabilization.

### Work and verification

Each arm used 192 paths. Warm starts, kicks, settling, load, sampling and
initial transfer matched between arms. Motion-dependent transfers differed.
The fixed support potential per cell was −10 J times the wall sum. Mean
amounts per trajectory come from the [ledger](filter_ledger.py). Weighted
work and unweighted rate work have distinct definitions.

| Amount | Full | Elastic |
|---|---:|---:|
| Source in | .00523248 | .00349613 |
| Source out | .00558342 | .00378691 |
| Source net | −.00035093 | −.00029078 |
| Switching work | 0 | 0 |
| Weighted work | .01250994 | .00866378 |
| Rate work | .00075274 | .00052391 |
| Live dissipation | .00075274 | .00039042 |
| Partner loss | 0 | .00013804 |
| Terminal storage | 0 | .00000158 |
| Euler correction | 0 | −.00000613 |

* [R1 review](review-003q.md) and local lock
  `6ef8e3fa31343202674c613dac51702c57b8d162`. The [environment](receipts/cb-003q/lock.json)
  pins Foundation at `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf` and bundle
  `b934f151a839eda30e384c7f51523b960e5acfab97e61bb859a314b020f07b04`.
* [MovingWall](MovingWall.lean) passed [6 axiom checks](receipts/lean-003q.log)
  with warnings fatal and only propext, Classical.choice and Quot.sound.
  The proofs concern the predictor given its premises.
* All 384 paths completed 12,288 living updates with 204,800 sweeps including
  warmups. No clipped averages or disconnections. Maximum state, source and
  ledger discrepancies below 3.56×10⁻¹⁵, 3.42×10⁻¹³ and 2.41×10⁻¹⁴ respectively.
  Every coordinate moved by more than 4.57×10⁻⁵ in at least one update per path.
* [Independent reconstruction](moving_audit.py) used direct stepping in
  place of matrix powers and closed Bonferroni for both families. The
  [checks](receipts/check-003q.log) also rebuilt the primary summary.
* [Summary](receipts/cb-003q/summary.json) SHA-256
  `86471b81482f4eba44338ac91b4fcc08760ed7a3f423f1ef166f7c3353fc3aa6`.
  Raw manifest SHA-256
  `c6697f864f7b9d8844cb2a6e142f102ab0acfb45343fd19aa7dfe2d17d65a65c`.
* The [replay](receipts/replay-003q.log) matched the [first run](receipts/run-003q.log)
  byte for byte across 36 files, including all 32 raw archives. This
  adds no independent trials. See the [reproduction steps](README.md#reproduce-cb-003q).
