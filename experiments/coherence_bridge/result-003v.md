---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003v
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
  - doc_id: coherence-bridge-study-003v
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [adaptive strength, sustained recovery, forecast limitations]

# SYNCHRONIZATION
last_sync: 2026-12-17
sync_notes: Report adaptive allocation, schedule exchange and deadline diagnostics.
---

# Changing how hard the generator pushes

We asked whether the generator could hold a structure together more reliably
by pushing harder when the walls looked likely to miss their return home.
**The result was mixed.** The generator did adjust its strength, and the
center met our recovery goal. Equal installments also met that goal. Neither
approach reliably kept both walls home across the full set of disturbances.

The hard cases tended to get larger early corrections. By the last reading,
the generator could sometimes see that a wall was still headed out of range.
In those cases its forecast offered no direction that would bring both back
in time. In other cases it expected a safe return and the wall still slipped
out. Even a well-placed center could hide a wall that had strayed too far.

I would next give the last correction more time to travel through the lattice.
Keep the earlier corrections, total allowance and deadline unchanged. That
would tell us whether acting sooner is worth giving up a later reading.

## Technical Details & Receipts

### What the test settled

[CB-003V](cb-003v.md) **failed the full registered rule**. Adaptive strength
and equal shares both cleared the legacy midpoint bar exactly at 24/32,
including the additional endpoint requirements. Only one of eight
registered comparisons passed. Adaptive steering reduced mean squared wall
error by 18.70% relative to one immediate full-budget write. That comparison
changes the number of interventions and opportunities to steer. It cannot
identify a benefit from adapting strength alone.

The closest test of release-specific information exchanged amounts between
releases while preserving their full distribution. Adaptive won four stays
and lost two against exchange, with 26 ties. Its error comparison split
16–16. These data leave the advantage of personalization unresolved.
[Compare recovery and pulse shares](strength-003v.html).

### Registered recovery results

Each start combined two releases from the same prepared links and opposite
.02 translations of the two walls and their partners after settling.
A stay requires **every** check at updates 12…20 across both releases
and both signs within the strict .02−10⁻¹² tolerance about .9575.
Both-wall stays and mean squared error use 72 individual values per start.
The center criterion scores the midpoint separately. First and last are
snapshots. The untreated arm is descriptive.

| Schedule | Both at first | Both throughout | Both at last | Center throughout | Wall MSE × 10⁶ |
|---|---:|---:|---:|---:|---:|
| Adaptive strength | 19 | 17 | 25 | 24 | 147.50 |
| Exchange amounts | 18 | 15 | 25 | 20 | 148.72 |
| Fixed early | 19 | 17 | 26 | 23 | 143.67 |
| Equal installments | 20 | 18 | 26 | 24 | 147.90 |
| All at once | 12 | 10 | 22 | 18 | 181.43 |
| No correction | 7 | 3 | 13 | 10 | 244.68 |

Final midpoint checks for adaptive were 31/32 and 28/32 jointly by release,
at least 30/32 per sign in each release and 6/8 joint per batch at minimum.
Equal scored 31 and 29 jointly with minima of 30 and 6. The respective
floors are 24, 26 and 4. The 24/32 sustained center bar is an engineering
criterion on this finite sample. [U's fresh controller](result-003u.md)
used the same equal-share rule and scored 18/32 center and 12/32 individual
stays on different starts. V's higher equal-share count underscores the
need for paired controls and fresh replication.

### Statistical comparisons

[One vote per preparation](strength_score.py). Each two-sided exact sign
test assumes independent preparations and equiprobable non-tie signs
under its null. Omit ties. Holm correction covers all eight comparisons.
A gain also requires more wins than losses and a beneficial mean change.
Full success required all eight gains and the adaptive legacy bar.

| Adaptive vs control | Metric | Wins / losses / ties | Raw p | Holm p |
|---|---|---:|---:|---:|
| Equal | Error | 14 / 18 / 0 | .59661 | 1 |
| Equal | Stays | 3 / 4 / 25 | 1 | 1 |
| Fixed early | Error | 17 / 15 / 0 | .86005 | 1 |
| Fixed early | Stays | 3 / 3 / 26 | 1 | 1 |
| Exchange | Error | 16 / 16 / 0 | 1 | 1 |
| Exchange | Stays | 4 / 2 / 26 | .68750 | 1 |
| All at once | Error | 28 / 4 / 0 | .00001930 | .00015441 |
| All at once | Stays | 8 / 1 / 23 | .03906 | .27344 |

The small number of discordant pairs limits sensitivity on stays. A
missed comparison cannot establish equivalence. No registered test
contrasted the two fixed installment schedules with each other.

### What varied

At updates 0 and 4 the [generator](strength_control.py) forecast where
each wall would be at 12 without another write. It assigned the current
action weight e²+h², with e the larger absolute forecast error from home
and h=.01. Each later opportunity reserved weight 2h². The final action
at 8 consumed the remainder. All repeated arms used their own wall reading
to aim initially and the same 64-direction optimization from fresh K, S
and load at later decisions. The fixed early schedule spent 1/2, 1/3, 1/6.
The exchange schedule paired opposite releases A and B of the **same**
shock sign and start. Both adaptive amounts were set before either path
advanced. Only the current amount crossed between releases.

| Share of total storage | Mean | Minimum | 10th–90th percentile | Maximum |
|---|---:|---:|---:|---:|
| Initial | 46.92% | 26.57% | 36.52–56.97% | 62.88% |
| After 4 updates | 31.56% | 26.29% | 28.53–34.39% | 36.60% |
| After 8 updates | 21.53% | 8.15% | 12.52–32.43% | 45.23% |

Across 128 linked adaptive paths, 121 received more than a third at
launch and 46 received more than half. The schedule moved an average
14.56% of the budget relative to equal shares and 8.44% relative to
exchange, measured by half the sum of absolute share differences.
The exchange arm retained shared preparation, sign and load information.
Its own steering could change as the path diverged.
[Allocation and work data](receipts/followup-003v.json).

### Where recovery broke down

Of 15 adaptive starts that missed a both-wall stay, 13 had already
missed at the first check. Eight failed the midpoint criterion and
seven kept the center inside while an individual wall escaped.
Of 128 adaptive paths, 110 stayed throughout. The failures were spread
over many starts. Twelve starts missed on just one of their four paths,
three on two. Path counts are descriptive and do not give independent
votes. [Reconstruction](strength_followup.py).

### Exploratory checks after scoring

**Did the controller expect the misses?** We used the [actual last
action](strength_forecasts.py) in the affine model and forecast four
updates ahead to the first check. Of 16 adaptive paths that missed, nine
had a warning and seven looked safe. Only one of the other 112 paths
had a warning. For all nine warned misses, the model predicted no safe
direction at the remaining size. For six of the seven surprises it
predicted all 64 directions were safe. Only the chosen direction has
an observed outcome. This is a model diagnostic, not a physical limit.

All 16 misses had their most displaced wall still on the side of the
original push. Their mean initial share was 56.90%, versus 45.49% for
paths inside at the first check. Hard cases received larger corrections
by design. That association cannot show that spending early caused
failure. [Forecast breakdown](receipts/forecasts-003v.json).

**How much can reallocating strength change the forecast?** In the
[linear comparison](strength_response.py), a write first replaces the
nine interior S coordinates by K, then adds the chosen lag vector.
Propagating those resets forward gives midpoint sensitivities per unit
lag of .05244, .03998 and .02141 for the three times. The last vector
has less than half the modeled influence of the first.

For a scalar output let g be those three response row norms and r the
three measured vector lengths. With freely chosen directions the maximum
absolute contribution at those lengths is g·r. At fixed sum of squared
lengths the Cauchy–Schwarz ceiling is ‖g‖‖r‖. Averaging the ratio over
paths gives 94.78% for equal, 99.36% for fixed early and 98.04% for
adaptive. The best-case midpoint contributions at those lengths average
.002636, .002764 and .002727 respectively. This leaves little room in
the linear model to gain from rearranging the same lengths alone.

This calculation conditions on measured lengths. Actual length also
depends on the old lag, which changes with previous actions. The total
squared length is not the registered storage budget. The calculation
ignores stochastic feedback and does not bound attainable recovery in
the living simulation. [Response data](receipts/response-003v.json).

**Would a perfect selector suffice?** Choosing among single, equal,
fixed early and adaptive with hindsight gives at most 22/32 both-wall
stays with one schedule per preparation. Even choosing separately per
sign and release yields 23/32. The analogous midpoint counts are 27
and 27. Adding sham and exchange leaves those counts unchanged. This
[retrospective calculation](strength_limits.py) selects entire saved
paths. It gives no bound on untested schedules or new combinations of
pulses. [Hindsight counts](receipts/limits-003v.json).

### Work and scope

The [ledger](strength_ledger.py) checks each storage jump and all exchange
substeps. Every active schedule added .0008 of lag storage. Mean path
costs below include settling and evolution. Reset distance sums partner
displacements. Rate and weighted work use the simulator's two conventions.

| Arm | Reset distance | Rate work | Weighted work |
|---|---:|---:|---:|
| Adaptive | .06663 | .00058377 | .00971046 |
| Exchange | .06648 | .00057062 | .00952276 |
| Fixed early | .06623 | .00057478 | .00957776 |
| Equal | .06793 | .00056770 | .00948482 |
| Single | .04004 | .00059405 | .00983418 |
| Sham | 0 | .00060732 | .00998472 |

External support stayed on. The imposed shock's source transfer canceled
by sign with mean absolute size .00574445. Matched input leaves mechanical
work unequal and sensing cost uncalibrated. [Sampling](strength_paths.py)
used common seeds by release with a restart on each path's own links at
4. Rejection sampling can separate subsequent draws. This finite simulation
establishes neither autonomous stability nor a coupling to gravity.

### Verification

* [Pre-run review](review-003v.md) and [lock](receipts/cb-003v/lock.json)
  at `e8628b730142eb911de30e456b59175e7b66e2ae` with Foundation
  `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf`. Pre-run bundle SHA-256
  `d2a1d85a959d53b20143603c8c92f396e4e2ecc1cbb249e403b66c7932e53dc8`.
* [Seven local proofs](StrengthPulse.lean) check the allocation threshold,
  monotonicity, positive reserve and equal total storage. [Axiom report](receipts/lean-003v.log).
  Warnings were fatal. Only standard axioms were used.
* All 16,384 live updates and 270,336 sweeps including warmup completed.
  Maximum discrepancies were below 8.35×10⁻¹⁸ for jumps, 4.88×10⁻¹⁵
  for work, 4.45×10⁻¹⁶ for state and 3.42×10⁻¹³ for source.
  [Independent reconstruction](strength_audit.py) verified all 768
  trajectories and eight adjusted comparisons. [Check log](receipts/check-003v.log).
* [Summary](receipts/cb-003v/summary.json) SHA-256
  `123d1d2ded1baf9610708ba9dea8931d3b7d512cd248aecd291cc0fc8500811b`.
  [Raw manifest](receipts/cb-003v/SHA256SUMS) SHA-256
  `69c21df68a3e0174619e8125f7c4ecdad876a54fa174447d0ab3632130b6e72f`.
* The [clean replay](receipts/replay-003v.log) matched the
  [original run](receipts/run-003v.log) byte for byte in all 36 files.
  All 32 original archives remain in local commit `31b8a733a`.
  The verified duplicate and temporary checkout were removed.
  [Reproduction instructions](README.md#reproduce-cb-003v).
