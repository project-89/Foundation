---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003l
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
  - doc_id: coherence-bridge-result-003k
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [CliffordCLR, fluctuation averaging, matched recovery, elastic exchange]

# SYNCHRONIZATION
last_sync: 2026-12-16
sync_notes: Report equal-work comparisons, auxiliary dynamics and repeated recovery.
---

# Can quieter walls come home more reliably?

We pushed copies of the same lattice in opposite directions and watched
whether they came home and stayed there. We let every copy move for just
as long. Some responded to a selection of the measurements, others to
the full average. We also tried giving each coupling a moving partner
that took up part of its motion.

**Full averaging helped keep the copies closer together. Recovery was
still unreliable.** The moving partner gave us the most lasting returns
in this sample. But it also took up some of the motion pulling the walls
back home. The copies wandered less on average while retaining more of
their original separation.

The difference matters. A pair can miss because it drifts off center or
because the copies are too far apart. Even a modest drift can cause a
miss if the gap leaves little room to spare. Most misses with the moving
partner were of this last kind.

Next we should try smoothing brief disturbances while letting a steady
restoring pull through at full strength. That would test whether we can
keep the quieter motion without slowing the return as much.

## Technical Details & Receipts

### What passed?

Of the 6 [locked endpoint tests](cb-003l.md),
only the reduction in peak half-gap under full averaging versus subset
sampling passed Holm adjustment. Neither treatment met all improvement
criteria. No mode met the sustained reliability target. These results
concern a finite, externally supported simulation.

| Per 32 matched starting states | Subset | Full mean | Elastic |
| --- | ---: | ---: | ---: |
| Sustained in both releases | 3 | 9 | 15 |
| Sustained in A / B separately | 7 / 7 | 15 / 21 | 24 / 19 |
| Joint at the final update in both releases | 5 | 13 | 20 |
| Gap too wide at any late update in either release | 20 | 6 | 6 |
| Mean peak half-gap, in kick units | 0.878 | 0.596 | 0.666 |
| Within-start midpoint scatter, squared kick units | 0.3764 | 0.1469 | 0.0396 |
| Total midpoint mean square, squared kick units | 0.5068 | 0.1672 | 0.0491 |
| Untouched mean square, squared kick units | 0.7897 | 0.3276 | 0.1352 |

Wall strength is the mean of the two outer horizontal couplings on one
copy. Both pushed strengths must be strictly inside x ± (h−10⁻¹²) for
x = 0.9575 and h = 0.02. Sustained means every update from 24 through
32 inclusive. A held start succeeds in both independent releases. Each
start contributes once, including when only one release succeeds. See
the [time series and matched starts](average-003l.html).

For each release, m is the signed error of the midpoint of the pushed
strengths and g is their absolute half-gap. Peak gap takes the maximum
g/h over the late window separately for each release, then averages the
two. Scatter averages (m_A−m_B)²/(2h²) over the window. Under independent
releases with the same conditional distribution it estimates the mean
within-start variance. The total mean square also includes persistent bias.
Growth in scatter over this horizon does not establish a random walk.

### Paired tests

| Treatment vs reference | Endpoint | Wins / losses / ties | Raw p | Adjusted p |
| --- | --- | ---: | ---: | ---: |
| Full vs subset | Sustained in both | 7 / 1 / 24 | 0.03516 | 0.17578 |
| Full vs subset | Lower scatter | 16 / 16 / 0 | 0.56997 | 1.00000 |
| Full vs subset | Lower peak gap | 25 / 7 / 0 | 0.00105 | **0.00631** |
| Elastic vs full | Sustained in both | 10 / 4 / 18 | 0.08978 | 0.26935 |
| Elastic vs full | Lower scatter | 21 / 11 / 0 | 0.05509 | 0.22037 |
| Elastic vs full | Lower peak gap | 12 / 20 / 0 | 0.94491 | 1.00000 |

The [decision code](average_verdict.py) uses one-sided binomial upper
tails over discordant starts. Conditional on the fixed preparation and
load, each null requires that no start has a higher win than loss
probability. Independent post-launch streams across starts support this
bound. Holm controls the family at 0.05 including both uses of full.
Rejection does not establish an effect at every start or a population
rate. There was no planned direct test of elastic versus subset.

The distinction between size and consistency is especially visible in
the full versus subset scatter test. The mean reduction on 16 winning
starts was 0.6000 squared kick units. On the other 16 the mean increase
was 0.1412. Both numbers are descriptive. The planned sign test weights
each start equally regardless of the size of its change.

Full improved all aggregate directions. Elastic improved the sustained
count and the two midpoint averages, increased mean peak half-gap and
left the wide count unchanged. The full decision required favorable
aggregate directions and all 3 adjusted tests per comparison.

### Endpoint checks and sustained misses

| Mode / repeat | Minus | Plus | Joint | Untouched | All three | Four pushed walls | Joint by load |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Subset A | 20 | 19 | 9 | 21 | 8 | 4 | 1, 2, 3, 3 |
| Subset B | 20 | 20 | 12 | 24 | 8 | 9 | 5, 2, 3, 2 |
| Full A | 26 | 26 | 21 | 27 | 18 | 16 | 4, 5, 6, 6 |
| Full B | 25 | 29 | 22 | 31 | 21 | 19 | 4, 5, 7, 6 |
| Elastic A | 26 | 30 | 24 | 32 | 24 | 24 | 7, 7, 5, 5 |
| Elastic B | 28 | 28 | 25 | 31 | 25 | 17 | 6, 5, 6, 8 |

Only elastic met the earlier J endpoint counts in each release at update
32. Those require ≥26/32 on each push, ≥24/32 joint, ≥4/8 joint in
every load batch and no disconnections. The stronger L target also
requires ≥24/32 sustained successes across both releases. Elastic fell
9 starts short. These are engineering thresholds. The separate
per-wall check is stricter than checking the average of two walls.

For a pushed pair the largest absolute error equals |m|+g by the
[return identity](MatchedKick.lean). Classify each failed start by the
first applicable row below, considering the entire late window in both
releases. This priority prevents double counting.

| Cause sufficient for a miss | Subset | Full mean | Elastic |
| --- | ---: | ---: | ---: |
| Gap alone reached the threshold somewhere | 20 | 6 | 6 |
| Otherwise, midpoint alone reached it | 6 | 2 | 0 |
| Otherwise, only the sum reached it | 3 | 15 | 11 |

### Why fluctuations and restoration can move in opposite directions

The [paths](average_paths.py) all advance 16 gauge sweeps, 32 Euler
substeps over 1.5 and one coupling update per block. A subset consists of
positions {i,9−i,8+i,17−i}, independently drawing i uniformly in 1…4 each
block. Every choice spans all quarters with mean position 8.5. Across the
4 choices each of the 16 positions appears exactly once. Thus the comparison
isolates how the measured block drives the next live update at equal work.
Both the number and temporal spacing of the retained observations change.

The [locked proof](DriveAveraging.lean) gives the exact extra conditional
variance from selecting a subset of a fixed block. As a post-lock check
we evaluated all 4 subset choices on the 6,144 full-arm blocks, using the
unchanged pre-step K. None required alignment clipping. The root mean
square deviation of the instantaneous average wall rate from its full
value was 0.001697, compared with 0.001405 for the full rate itself.
That quantifies an input perturbation on a fixed path. Actual feedback
changes later samples, so this calculation does not predict the endpoint.

Elastic uses the full mean and a moving coordinate S for each K, launched
at **that arm's own kicked K**. With ordinary rate F and simultaneous
substeps d = 3/64, it evolves by

    K_next = K + d(F − (K−S))
    S_next = S + d(K−S).

The exchange cancels from the sum. The internal difference is multiplied
by 29/32 before adding dF. This difference is between a coupling and its
own partner. It is distinct from the observed separation of pushed copies.
There is no communication between copies and no target in the exchange.

The supplementary [history proof](ElasticHistory.lean) shows that, on
unclipped paths starting at K₀=S₀, a contribution dF of age a substeps
appears in K−K₀ with weight (1+(29/32)^a)/2. Its weight initially equals
1 and approaches 1/2. This holds for the actual nonlinear sequence of
ordinary rates. It does not hold F fixed under an intervention.

At update 32 the signed half-gap in kick units on elastic paths averaged
1 + (−0.875682 − 0.004337)/2 = 0.559990. The two terms are the integrated
ordinary rate contrast and its geometrically weighted recent part.
Reconstructing both wall coordinates and their partners from this identity
agreed within 1.56×10⁻¹⁵. The following decomposition uses all 64 pushed
pairs per mode for descriptive moments, with no independence assumption.

| Final signed half-gap, in kick units | Subset | Full mean | Elastic |
| --- | ---: | ---: | ---: |
| Mean | 0.5045 | 0.3950 | 0.5600 |
| Standard deviation | 0.6030 | 0.3943 | 0.2672 |
| Root mean square | 0.7862 | 0.5581 | 0.6205 |

Elastic has less variation around a larger remaining separation. The
root mean square combines both by adding their squares before taking
the square root. This explains how steadier motion can coincide with
larger gaps. The endpoint decomposition and [diagnostic receipt](receipts/followup-003l.json)
are supplementary. The primary gap test uses the peak over the late window.

### Scope and next test

The [earlier drift test](result-003k.md) found no reliable launch
predictor in its two tests. It did not exclude weaker starting-state
effects. L reused the same 32 warmed states and 4 prior checked loads,
with fresh independent releases. The N = 11, L = 2, T = 8 SU(5)
CliffordCLR simulation used frozen K only in preparation. All K evolved
on release, with the external wall support −10J(K_L+K_R) per cell still
applied. Elastic adds degrees of freedom. This work establishes neither
self-support, long-time stability, a new scalar field nor a coupling to
gravity.

Next compare the full schedule to a filter with unit response to a
constant input. A candidate is a normalized moving average of the ordinary
rate within each arm, with a predeclared time scale and startup rule.
Check its response to steady and alternating inputs before new releases.
Keep the matched work, unpushed controls, late repeat requirement and
peak-gap test. A filter introduces delay, so retaining static response
alone cannot guarantee better recovery.

### Technical verification

* The [independent pre-run review](review-003l.md) preceded local lock
  `181706832a3f800acdab3f3ed4d876d7ad0f0689`. The [environment record](receipts/cb-003l/lock.json)
  pins Foundation at `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf` and the
  pre-run bundle at `700c9237607afac89571b29a28a5d06e82e162dd25c3eabbb13fdc75230726bf`.
* The [run](receipts/run-003l.log) contains 576 paths, each with 512
  post-launch sweeps and 48 integration units. Totals were 303,104 sweeps
  including 8,192 warmup sweeps and 18,432 living updates. No losses or
  clipped alignment blocks. Source and trajectory discrepancies were
  below 3.42×10⁻¹³ and 3.56×10⁻¹⁵. Minimum motion exceeded 6.79×10⁻⁵.
* The [locked proof log](receipts/lean-003l.log) and [supplementary log](receipts/history-003l.log)
  verify 7 and 3 Lean statements respectively with warnings fatal and
  only standard axioms. These identities do not prove a stochastic effect.
* The [driver](average_study.py) rebuilt the [summary](receipts/cb-003l/summary.json)
  from [raw files](receipts/cb-003l/SHA256SUMS). Independent reconstruction
  confirmed work, launch identities, stream assignments, per-start metrics,
  counts, adjusted tails and decisions. [Supplementary calculations](average_followup.py)
  did not enter the locked decisions.
* The [clean replay](receipts/replay-003l.log) matched all 36 files byte
  for byte. Replaying the original seeds adds no new evidence. See the
  [reproduction steps](README.md#reproduce-cb-003l) and [program checksums](SHA256SUMS).
