---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003m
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
  - doc_id: coherence-bridge-result-003l
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [rate filters, steady response, drift, work, reliability]

# SYNCHRONIZATION
last_sync: 2026-12-16
sync_notes: Report matched recovery, independent accounting and the limit of impulse smoothing.
---

# Does letting a steady pull through bring the walls home?

We tried to soften brief disturbances without weakening the pull that
brings a wall back. The filter passed that test when we supplied the
pull ourselves. **The walls still missed home too often when the lattice
supplied the motion.**

Using all the measurements helped when the filter was already in place.
Adding the filter to an already averaged signal gave no reliable advantage.
The earlier moving partner still had the most lasting returns in this run.

The catch is that a filter can make each step much quieter by spreading
a push over time. The wall can keep moving after the push ends. A steady
restoring pull and a disturbance that keeps nudging the wall the same way
can both get through.

Next we should measure how hard the lattice pulls back at different wall
positions, and how long the disturbances persist. That would tell us
whether to look for a stronger restoring response or a less noisy source.
This result does not establish a fundamental limit on recovery.

## Technical Details & Receipts

### Verdict

The [locked protocol](cb-003m.md) tested 4 treatments on the same 32
microscopic starts. Both repeats used fresh streams. The [L results](result-003l.md)
of 9/32 for full averaging and 15/32 for elastic exchange served only as
historical references. This is a new comparison.

| Measure | A · Full mean | B · Elastic | C · Filter, single | D · Filter, full |
| --- | ---: | ---: | ---: | ---: |
| Held throughout in both repeats | 7 | 14 | 0 | **12** |
| Held separately in repeats 1 / 2 | 16 / 19 | 19 / 23 | 3 / 2 | 24 / 17 |
| Joint at 32 in both repeats | 14 | 18 | 0 | 16 |
| Starts with an excessive gap anywhere late | 9 | 1 | 25 | 4 |
| Mean peak half-gap / h | 0.5951 | 0.6748 | 1.2746 | 0.5398 |
| Midpoint scatter / h² | 0.1939 | 0.0550 | 1.1215 | 0.1572 |
| Total midpoint mean square / h² | 0.1678 | 0.0612 | 1.0923 | 0.1863 |
| Untouched mean square / h² | 0.2597 | 0.1004 | 3.2923 | 0.2823 |

The primary requirement was ≥24/32 held starts plus the older endpoint
checks on **each** repeat. No treatment passed. In particular, D's 24
sustained successes on the first release fell to 12 when both releases
were required. The [interactive outcomes](filter-003m.html) preserve the
individual starts. Do not pool repeats as independent preparations.

A strength is the mean of both outer horizontal K of one copy. A hit
requires absolute error from x = 0.9575 below h−10⁻¹² with h = 0.02.
Joint return requires both pushed copies inside. Held means this is true
at all updates 24…32. Each start counts once. The signed midpoint error
m averages the two pushed errors. Scatter is the time and start mean of
(m₁−m₂)²/(2h²), an estimate of within-start release variance for independent
identically distributed repeats. Two observations can give a noisy estimate,
even one larger than the total sample mean square. The peak measure averages
the maximum absolute half-gap per release over repeats and starts.

### What the controlled comparisons establish

| D versus | Endpoint | Wins / losses / ties | Raw p | Holm p |
| --- | --- | ---: | ---: | ---: |
| A | Held in both | 9 / 4 / 19 | 0.13342 | 0.66711 |
| A | Lower scatter | 16 / 16 / 0 | 0.56997 | 1 |
| A | Lower peak gap | 17 / 15 / 0 | 0.43003 | 1 |
| B | Held in both | 6 / 8 / 18 | 0.78802 | 1 |
| B | Lower scatter | 11 / 21 / 0 | 0.97495 | 1 |
| B | Lower peak gap | 23 / 9 / 0 | 0.01003 | 0.06018 |
| C | Held in both | 12 / 0 / 20 | 0.000244 | 0.001953 |
| C | Lower scatter | 26 / 6 / 0 | 0.000268 | 0.001953 |
| C | Lower peak gap | 30 / 2 / 0 | 1.232×10⁻⁷ | 1.109×10⁻⁶ |

The [decision](filter_verdict.py) used one-sided binomial upper tails on
discordant starts and Holm correction over all 9 tests at 0.05. Each
null says that, conditional on the prepared states and loads, no start
has higher probability of a win than a loss. Independence across starts
supports this bound. Rejecting it does not establish a benefit at every
start. The protocol also required favorable aggregate directions on all
3 endpoints plus total midpoint mean square and excessive-gap incidence.

* **D versus C passed.** Using the whole average instead of one randomly
  chosen observation improved all 3 outcomes with the filter in place.
  C still advanced every sweep. It differs from L's 4-position subset.
* **D versus A failed.** This isolates the added filter under full averaging.
  Scatter wins split evenly and total midpoint error increased on average.
* **D versus B failed.** D had the smallest mean peak gap but more very
  wide starts and greater scatter than B. The peak comparison missed
  adjustment. The controls do not include an unfiltered single-sample
  version, so no factorial interaction was estimated.

| Final counts, each out of 32 | Minus | Plus | Joint | Untouched | All three | Four pushed walls | Joint by load |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| A1 | 24 | 29 | 22 | 28 | 20 | 19 | 4, 6, 5, 7 |
| A2 | 25 | 27 | 22 | 31 | 21 | 20 | 4, 6, 6, 6 |
| B1 | 28 | 28 | 24 | 32 | 24 | 20 | 6, 6, 7, 5 |
| B2 | 26 | 30 | 24 | 32 | 24 | 23 | 7, 6, 5, 6 |
| C1 | 12 | 16 | 4 | 13 | 2 | 0 | 1, 1, 1, 1 |
| C2 | 19 | 12 | 8 | 9 | 4 | 2 | 3, 1, 2, 2 |
| D1 | 28 | 29 | 25 | 29 | 22 | 23 | 7, 6, 8, 4 |
| D2 | 24 | 28 | 21 | 32 | 21 | 16 | 6, 5, 5, 5 |

Only B1, B2 and D1 met the earlier endpoint counts of ≥26 per push,
≥24 joint, ≥4 joint per batch of 8 and no losses. For D, the 20 misses
on sustained recovery across both releases split into 4 starts where
the half-gap alone reached tolerance, 2 others where the midpoint alone
reached it and 14 where only their sum did. The [return identity](MatchedKick.lean)
makes this exhaustive with gap failures classified first.

### What the filter guarantees

The actual ordinary rate f includes the measured alignment and the
unchanged wall support. For d = 3/64, v₀ = 0 and q = 127/128, the filter
evolves all coordinates by

    v_next = q v + (1−q) f
    K_next = K + d v_next.

The [pre-run proof](RateFilter.lean) gives contraction q^n under the
same drive, peak boundedness and steady error q^n(v₀−f) for constant
f. A steady alternating substep input has gain 1/255. Alternating runs
of 32 constant inputs have steady endpoint gain 0.12484. These results
are about the rate filter. The actual nonlinear rate can vary even
within a block.

For constant input, after 1,024 substeps the rate reaches 99.9675% of
its steady value. From rest the displacement reaches only 87.60% of
the undelayed displacement over the same interval. Zero asymptotic
drag leaves a startup delay. [FilterWork.lean](FilterWork.lean) proves
the finite signed identity

    d Σ f = K_final − K_initial + 127d (v_final − v_initial).

If additional ordinary input were zero and no clipping occurred, the
last term from rest would eventually appear as additional displacement.
This is a mathematical diagnostic using the terminal rate. It supplied no
extra settling time or successes to the study.

| Terminal diagnostic, in units of h | C | D |
| --- | ---: | ---: |
| Observed midpoint RMS | 1.1844 | 0.4752 |
| RMS of midpoint displacement still pending | 0.3615 | 0.1139 |
| RMS of integrated ordinary midpoint drive | 1.3559 | 0.5300 |
| Pending displacement RMS of individual pushed strengths | 0.5178 | 0.1591 |
| Joint counts in both repeats now → zero-input limit | 0 → 0 | 16 → 13 |

In D, 3 starts would lose endpoint success in this calculation. The
zero-input continuation sums the stored tail only. Real subsequent
motion could instead restore the wall or drive it farther away.

### Is there a fluctuation floor?

A supplementary [block calculation](BlockMemory.lean) asks a narrower
question. Prescribe a scalar drive constant within each block and take
K and v through the same recurrence without feedback. Write r = q³² and
a = 127(1−r)/32. A block of age j has cumulative displacement weight
1−a r^j relative to direct integration. The deficit in the sum of squared
weights over N blocks is bounded by 127/16, independent of N.

For independent, equal-variance block pulls, the cross covariances vanish.
Consequently the filtered to unfiltered **displacement variance** ratio
is the average of those squared weights. It approaches 1. The
[descriptive calculation](filter_followup.py) checks each weight against
direct impulse integration. At 8, 32 and 128 blocks the ratios are
0.3824, 0.8135 and 0.9534. The extra horizons are algebraic checks only.

This is one mechanism by which the rate can get quieter without much
long-run reduction in wandering. It is not a fluctuation-dissipation
theorem. The living chains have state-dependent drives, temporal
correlations and restoring feedback. No universal lower bound on
their motion follows. The next test should estimate restoring slope
and disturbance correlation separately, using fixed-K baselines only
as controls and fresh living releases for validation.

### Work and support

Every treatment used the same preparation, kick, constant J, 512 gauge
sweeps and 48 integration units per path. Wall support stayed on. For
X = K_L+K_R the source potential is −10JX per cell. External switching
work is exactly zero in all arms. The source contribution during the
common initial kick was zero for the untouched arm and between
0.005671 and 0.005848 in magnitude for the pushed arms. Its sign followed
the direction of the kick and matched across treatments.

The work **delivered by the static support** during motion is 10J ΔX.
It depends on displacement. Holding that amount equal would require
changing the source or constraining the trajectory. The [ledger](filter_ledger.py)
therefore records both the matched protocol and realized transfers.
The following numbers are means across 192 paths per mode in model
units per cell, including both directions and untouched copies.

| Fixed support during release | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| Work from switching J | 0 | 0 | 0 | 0 |
| Gross delivered | 0.007231 | 0.004928 | 0.007411 | 0.002933 |
| Gross returned | 0.007378 | 0.005192 | 0.008723 | 0.003004 |
| Net delivered | −0.000147 | −0.000264 | −0.001312 | −0.000071 |

The second ledger uses ordinary rate times displacement W = Σ f ΔK
over all coordinates and substeps. These dimensionless rate quantities
must not be added to the per-cell transfers. For filtered paths,

    W = d Σ v_next² + (127d/2) ΔΣv² + (127d/2) Σ(v_next−v)²
    Σ f² = Σ v_next² + 127 ΔΣv² + 127·128 Σ(v_next−v)².

From rest, 0 ≤ W ≤ d Σ f². Squared response strictly decreases for
nonzero input over a finite horizon. The ratios Σ v_next² / Σ f²,
summing over paths and coordinates, were 0.09232 for C and 0.10248
for D. This compares each filter to its own realized input. It does not
measure a reduction in displacement variance relative to the other arms.

| Rate work per path × 10⁶ | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| W | 1447.26 | 1036.49 | 2009.94 | 208.53 |
| Squared output times d | 1447.26 | 774.65 | 1799.22 | 189.02 |
| Stored change | 0 | 3.61 | 142.73 | 13.14 |
| Additional loss | 0 | 270.45 | 67.99 | 6.36 |
| Elastic Euler correction | 0 | −12.22 | 0 | 0 |

Values are rounded. The raw accounts also check the weighted force
identity, signed impulse, local quadratic change and discrete cost in
the [protocol](cb-003m.md). Maximum absolute residual across all paths
was below 2.06×10⁻¹⁴. The tables are discrete balances. There is no
physical heat-bath energy calibration, autonomous operation, gravitational
coupling or evidence for a new propagating field.

### Verification

* [Independent review](review-003m.md) preceded lock
  `0c7af3d212a517b421fe2c1a533513924d55f079`. The [environment](receipts/cb-003m/lock.json)
  pins Foundation at `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf` and bundle
  `56590e977ea474535489b7146403f194a0d23288cec0173e079c2ffc415b6caa`.
* The 18 [locked theorems](receipts/lean-003m.log) were checked before release.
  The 6 [supplementary statements](receipts/memory-003m.log) followed the
  lock. Warnings were fatal. Only the standard axiom allowlist was used.
* All 768 [paths](filter_paths.py) finished, with 401,408 sweeps including
  warmups and 24,576 live updates. All K evolved. The frozen preparation
  controls supplied the initial links. No disconnections, corrected steps
  or clipped alignments. Source and state errors were below 3.42×10⁻¹³
  and 4.00×10⁻¹⁵, minimum motion above 2.04×10⁻⁵.
* The [driver](filter_study.py) rebuilt the [summary](receipts/cb-003m/summary.json)
  from [raw archives](receipts/cb-003m/SHA256SUMS). Independent reconstruction
  matched all 9 adjusted tests, work and scores. Maximum independent state
  and rate-work errors were below 8.89×10⁻¹⁶ and 9.89×10⁻¹⁷. The
  [supplementary diagnostics](receipts/followup-003m.json) do not change
  the locked outcome.
* The [replay](receipts/replay-003m.log) matched all 36 [original run](receipts/run-003m.log)
  files byte for byte. This uses the same seeds and adds no trials.
  See [reproduction steps](README.md#reproduce-cb-003m) and [checksums](SHA256SUMS).
