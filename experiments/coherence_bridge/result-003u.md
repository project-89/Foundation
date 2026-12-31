---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003u
version: 1.0.0
last_updated: 2026-12-17
status: complete
author: Codex
contributors: []

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-program-001
    relationship: extends
child_docs: []
related_docs:
  - doc_id: coherence-bridge-study-003u
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [center prediction, repeated steering, prediction errors]

# SYNCHRONIZATION
last_sync: 2026-12-17
sync_notes: Report the stopped-copy forecasts and matched steering results.
---

# A fresh reading improved the forecast. Steering remained difficult.

We wanted to know whether the generator could get better at finding
the center as it interacted with the lattice, and use that knowledge
to keep both walls near home. **The result was mixed.** Reading the
lattice again improved the estimate of where the center was heading.
Carrying past prediction errors forward gave no reliable additional
benefit. The adaptive generator did not meet the recovery goal.

We checked each prediction on a copy that received no more corrections.
On those copies, an earlier error was often a poor guide to the next
one. Sometimes the generator adjusted in the right direction but went
too far. The fresh reading already included the current state of the
slow partners that carry a trace of the past.

The generator could change where it aimed, but it had to spend the
same amount at each opportunity. I would next test whether it helps to
spend more of the remaining allowance early when the center is heading
out of range and save more for later when the walls are already returning.

## Technical Details & Receipts

### Registered result

The [CB-003U primary rule](cb-003u.md) failed. Of nine registered tests,
only **fresh versus stale midpoint prediction** passed. The fresh estimate
cut mean squared forecast error by 43.92% with 28 wins and 4 losses
across 32 starts. Adding the running error estimate raised that loss
by 25.30% compared with fresh. This observed increase did not establish
a significant difference after adjustment. No adaptive recovery contrast
passed. [Compare prediction and recovery](observer-003u.html).

We defined center as the future midpoint of the live walls at the
first required check, conditional on stopping the interventions at a
given reading. The score for recovery always used the fixed .9575
reference. This distinction matters. We did not discover a hidden
equilibrium or allow the goal to move with the walls.

### How the generator made a prediction

Each of 32 fresh preparations had two independent releases and both
signs of a .02 wall translation after 16 settling updates. At post-shock
updates 0, 4 and 8 the repeated controllers could write to the nine
interior slow partners. The first correction opposed the observed
wall-mean error. The next two used 64 possible spatial patterns, except
for the fixed broad policy. The [response model](observer_model.py) was
calibrated from P warmup data. No outcome of the current experiment
entered that calibration.

At 4 and 8 the [adaptive generator](observer_control.py) compared
observed wall positions with its prediction from just after the
previous action. It used the average signed error so far, including
one initial zero observation, as an estimate of a persistent bias.
It projected this bias to update 12. The next direction minimized the
predicted worst absolute wall error plus mean squared individual error
divided by .02. This rule lets both common motion and separation matter.

At both readings a matching branch stopped receiving interventions
while the lattice kept evolving. These branches shared the exact
history of the adaptive path up to that reading. The update-8 copy
had already received the same update-4 action. The generator could
not see either copy's outcome when choosing an action. The earlier
forecast used the last post-write state. Fresh used the latest state.
Learned added the projected error to fresh. All three forecasts for
each decision were judged on the same stopped trajectory at update 12.

| Forecast mean square error × 10⁶ | Read at 4 | Read at 8 | Pooled |
|---|---:|---:|---:|
| Earlier forecast | 9.475 | 5.208 | 7.341 |
| Fresh reading | 4.946 | 3.288 | 4.117 |
| Fresh plus error memory | 6.097 | 4.220 | 5.158 |

The pooled unit of inference is the preparation, averaging its eight
forecast errors before comparison. The two dates have different lead
times and stopped paths. They are descriptive breakdowns.

### Why remembering the last error did not establish a gain

Let e be the realized midpoint minus the fresh forecast and d the
additional shift from the running error average. The [Lean identity](ObserverPulse.lean)
gives the reduction in squared error as 2ed − d². Across 256 linked
decisions the mean alignment term was +.723×10⁻⁶, smaller than the
1.764×10⁻⁶ squared size of the adjustment. The shift pointed toward
the realized midpoint in 129 decisions. In 18 of those it overshot
enough to lose the benefit. It improved squared error in 111 decisions.

At the early reading the alignment term was positive but too small.
At the late reading it was negative. These observations concern the
specific persistence assumption. They do not refute memory in the
lattice. Even the fresh model observes both K and S, so it already has
access to recent history. [Bias and policy diagnostics](receipts/followup-003u.json).

A [post hoc check](observer_sources.py) separated the value of a new
wall reading from the value of the remaining lattice. We propagated
the previous state to the reading and replaced either the live and
slow wall coordinates, or their non-wall counterparts, with observed
values. We forecast on the same stopped copies, with no refitting.

| Information used at the reading | Pooled mean squared midpoint error × 10⁶ |
|---|---:|
| Hold the current wall mean unchanged to the deadline | 13.467 |
| Propagate previous model state only | 7.341 |
| Update non-wall coordinates only | 6.228 |
| Update wall coordinates only | 4.414 |
| Update both | 4.117 |

The complete fresh estimate had 69.43% less squared error than simply
holding the current wall position. Updating the interior as well as the
walls reduced error by 10.61% at update 4 and .19% at update 8 relative
to the wall update alone. These are descriptive comparisons on the
observed paths, with no further tests. [Input breakdown](receipts/sources-003u.json).

### Did the generator actually change its steering?

Yes. At the same measured states, removing the error average changed
the selected direction for 46/128 histories at update 4 and 24/128
at update 8. Removing only the common midpoint component of that
average changed 10 and 5 choices respectively. Removing only the
left-right difference changed 42 and 18. These counts can overlap and
give no outcomes for untried actions. The memory influenced the balance
between the walls more often than the shared direction.

On the same inputs, the fresh model predicted that changing just the
next direction, with no subsequent write, could put the center on
either side of the exact mark in only 2/256 decisions. It predicted
that all directions would already put both walls inside tolerance
at the deadline in 215/256 decisions. These are **model projections**.
They omit future fluctuations, are about one check and establish no
physical limit. A tolerance pass is easier than centering exactly.

### Sustained recovery

Each stay requires every check at post-shock updates 12…20, both signs
and both releases. The fixed tolerance is .02−10⁻¹², with a strict
inequality. The center is the average of the two walls. First and last
are individual-wall snapshots. Error uses all 72 individual observations
per preparation. Stopped copies are forecast controls and are omitted
from the full-budget comparisons.

| Intervention | Both at first | Both throughout | Both at last | Center throughout | Wall MSE × 10⁶ |
|---|---:|---:|---:|---:|---:|
| None | 4 | 3 | 13 | 8 | 235.86 |
| Single broad write | 19 | 15 | 25 | 23 | 160.41 |
| Repeated broad direction | 16 | 14 | 26 | 21 | 145.92 |
| Directions planned at launch | 14 | 10 | 26 | 20 | 150.43 |
| Repeated fresh readings | 15 | 12 | 26 | 18 | 144.42 |
| Fresh plus error memory | 16 | 14 | 24 | 20 | 145.62 |

The adaptive policy passed the legacy center endpoint floors, with
30 and 32 joint successes by release, minimum 30 per sign and 7/8 joint
per batch. It missed the sustained center requirement of 24/32. Of its
18 individual failures, 16 were already outside at the first required
check. Twelve failed the center rule and another six had an individual
escape hidden by the mean. No strategy met the full center bar.

### Paired decisions

One two-sided sign test per [registered comparison](observer_score.py).
Each preparation gets one vote. Under each null assume independent
preparations and equiprobable conditional non-tie signs. Exclude ties.
One Holm family covers all nine tests at .05. A gain also requires
more wins than losses and favorable average change. Lower error and
more stays are favorable. Full success required both learned forecast
gains, all four adaptive recovery gains and the adaptive legacy bar.

| Comparison | Wins / losses / ties | Raw p | Holm p |
|---|---:|---:|---:|
| Fresh forecast vs earlier | 28 / 4 / 0 | .00001930 | .00017371 |
| Learned forecast vs earlier | 22 / 10 / 0 | .05010 | .40082 |
| Learned forecast vs fresh | 10 / 22 / 0 | .05010 | .40082 |
| Adaptive error vs plan | 19 / 13 / 0 | .37709 | 1 |
| Adaptive stays vs plan | 4 / 0 / 28 | .125 | .75 |
| Adaptive error vs fresh | 15 / 15 / 2 | 1 | 1 |
| Adaptive stays vs fresh | 2 / 0 / 30 | .5 | 1 |
| Repeated broad error vs single | 20 / 12 / 0 | .21533 | 1 |
| Repeated broad stays vs single | 5 / 6 / 21 | 1 | 1 |

The apparent extra adaptive stays over a plan came from four changed
preparations. Sparse differences limit precision. A missed test does
not establish equivalence. No comparison here isolates every possible
form of online learning.

### Budget and reproducibility

A single full write and three installments each add .0008 in total
to lag storage. The effective radius accounts for the old lag at
each intervention. The [ledger](observer_ledger.py) also measures total
distance moved across writes, ordinary rate work, weighted work and the
fixed support separately. Mean path costs are in model units.

| Intervention | Storage added | Total partner distance | Rate work | Weighted work |
|---|---:|---:|---:|---:|
| None | 0 | 0 | .00057764 | .00957857 |
| Single | .0008 | .04005 | .00055954 | .00936572 |
| Repeated broad | .0008 | .06776 | .00055168 | .00928817 |
| Planned | .0008 | .06780 | .00055831 | .00937951 |
| Fresh | .0008 | .06781 | .00056009 | .00940607 |
| Adaptive | .0008 | .06778 | .00056387 | .00945395 |

The [sampler](observer_paths.py) used common seeds by release and
clock, including a restart at 4 with each path's own links. Rejection
can separate later draws. The fixed-source transfer at the shock
averaged zero by pairing, with mean absolute size .00574445. External
support stayed on. Equal storage additions do not guarantee equal
mechanical work, and sensing costs have no laboratory calibration.
This test concerns finite feedback in an augmented simulation. It
cannot show autonomous stability or gravitational coupling.

* [Pre-run review](review-003u.md) and [lock](receipts/cb-003u/lock.json)
  at `0c855229db1926f56aff7161bd76211910950da3`, Foundation
  `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf`. Pre-run bundle SHA-256
  `349c6c567af7f1af8792f289d9a7875105322aefa8a97e41fe07bdfa5577106f`.
* [Six Lean exports](receipts/lean-003u.log) passed with warnings fatal
  and standard axioms only. All 21,504 living updates and 352,256 gauge
  sweeps including warmups completed. Maximum jump and work discrepancies
  were below 1.14×10⁻¹⁷ and 4.76×10⁻¹⁵ respectively.
* [Independent reconstruction](observer_audit.py) checked all 1,024
  trajectories, forecast scores and adjusted tests. [Check log](receipts/check-003u.log).
  [Summary](receipts/cb-003u/summary.json) SHA-256
  `8ac372ee0f41cd2ca06c57244abfca2a3f4088d1f14ea391f7f6f7ba95f4c2c5`.
  [Raw manifest](receipts/cb-003u/SHA256SUMS) SHA-256
  `fd88685fce2d148de2514884134dcd9c59dba47b6498581eaa5c0ac464e5a356`.
* The [clean replay](receipts/replay-003u.log) matched the
  [original run](receipts/run-003u.log) byte for byte in all 36 files.
  All 32 raw archives are preserved in local commit `347861f14`. The
  verified duplicate replay and temporary checkout were removed.
  [Reproduction instructions](README.md#reproduce-cb-003u).
