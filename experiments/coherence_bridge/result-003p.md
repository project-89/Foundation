---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003p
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
  - doc_id: coherence-bridge-study-003p
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [elastic exchange, return, paired reliability]

# SYNCHRONIZATION
last_sync: 2026-12-16
sync_notes: Report the registered large-box trial and separate descriptive checks of peak errors and individual walls.
---

# The elastic partner quieted the walls and slowed their return

We asked whether sharing motion with an elastic partner would help the larger
lattice recover after a push. We wanted the same starting material to stay
near home when we released it again.

**The elastic version met the reliability target. We still cannot tell with
confidence whether it wins more often than ordinary averaging.** Some starts
that failed with ordinary averaging succeeded with the partner, and a few
changed the other way.

The partner reduced wandering. It also absorbed some of the movement that
was bringing the walls home. The opposite releases stayed farther apart,
but the middle of the pair moved around less. Every remaining elastic miss
came from a downward push. In each case, drift and separation combined to
take the release out of range.

The target uses the average of the walls. Checking each wall separately
revealed extra escapes. I would now repeat the unchanged comparison with
new starting material and record both versions of the score from the outset.

## Technical Details & Receipts

### Decisions fixed before release

The [locked protocol](cb-003p.md) compares the original unit elastic exchange
with full averaging alone on the larger T=16 box. Both use the same support,
starts, kicks, sampling, averaging and time. All results below use fresh
releases. The previous T=16 result of 13/32 in [O](result-003o.md) is
historical. The concurrent control for this test achieved 20/32.

* **Engineering criterion passed for elastic.** Held starts were 25/32,
  one above the required 24. Both endpoint gates passed. The control
  passed the endpoint gates but fell short on sustained recovery.
* **Overall rule failed.** The additional requirement was an adjusted
  improvement in held starts. At 8 wins, 3 losses and 21 ties the two-sided
  exact p was .22656. This leaves the reliability difference unresolved.
* **Two opposing changes were resolved.** Midpoint scatter fell by 49.9%.
  The peak half-gap increased by 27.9%. Both effects passed the adjustment
  for three tests, in opposite directions for reliability.

| Matched outcome | Full averaging | With elastic | Favorable / adverse / tied | Raw p | Holm p |
|---|---:|---:|---:|---:|---:|
| Held starts | 20/32 | 25/32 | 8 / 3 / 21 | .22656 | .22656 |
| Midpoint scatter | .05452 | .02733 | 24 / 8 / 0 | .00700 | .01400 |
| Peak half-gap | .48746 | .62328 | 6 / 26 / 0 | .000535 | .001605 |

The [analysis](exchange_verdict.py) counts each preparation once. Scatter
is the late mean squared difference between repeat midpoints divided by
twice the squared push. Peak half-gap averages the largest absolute
half-separation in each repeat, in units of the push. Smaller favors
elastic for both measures. With a possible cost to return speed, we
registered two-sided sign tests for all three outcomes. These assume
independent indices and equally probable favorable and adverse signs
conditional on discordance under the null. Ties are excluded. The
conclusions are conditional on the 32 fixed starting states and loads.

### How the releases scored

A copy hits when its mean outer K differs from .9575 by less than .02−10⁻¹².
Joint requires both pushed copies. A held start requires both directions
at all 9 checks from update 24 to 32 in both independent repeats. The
unpushed copies are controls. [Inspect the time histories](exchange-003p.html).

| Starts or releases | Full averaging | With elastic |
|---|---:|---:|
| Joint in both repeats at update 24 | 21/32 | 27/32 |
| Joint in both repeats at update 32 | 25/32 | 28/32 |
| Held throughout in both repeats | 20/32 | 25/32 |
| Held in exactly one repeat | 8/32 | 7/32 |
| Held in neither repeat | 4/32 | 0/32 |
| Unpushed inside throughout updates 1–32 | 64/64 | 64/64 |

Each repeat at update 32 requires at least 26/32 per push direction,
24/32 joint and 4/8 joint in each of four load batches. The window column
requires joint hits across all late updates of that repeat. The four-wall
column checks both edges of each pushed copy individually at the endpoint.

| Treatment | Repeat | Minus | Zero | Plus | Joint | Joint by batch | Four walls | Window |
|---|---|---:|---:|---:|---:|---|---:|---:|
| Full | A | 29 | 32 | 32 | 29 | 7, 8, 7, 7 | 26 | 25 |
| Full | B | 27 | 32 | 31 | 26 | 6, 7, 7, 6 | 22 | 23 |
| Elastic | A | 31 | 32 | 32 | 31 | 8, 7, 8, 8 | 30 | 30 |
| Elastic | B | 29 | 32 | 32 | 29 | 7, 8, 7, 7 | 26 | 27 |

### What changed mechanically

Let h=.02. For the positive minus negative arm contrast Δ, define
\(a=\Delta K/(2h)\), the fraction of the signed initial separation remaining.
At elapsed interval \(\tau=48\), \(k=(1-a)/\tau\) is the effective closing rate.
Q is the unpushed variance across independent repeats within a start, averaged
over starts. The finite-horizon wandering measure is \(D=Q/(2\tau)\).

| Endpoint quantity | Full averaging | With elastic |
|---|---:|---:|
| Signed initial gap remaining a | .35121 | .53268 |
| Effective closing rate k | .013517 | .009736 |
| Unpushed mean error | −.002722 | −.000091 |
| Unpushed Q × 10⁶ | 76.54 | 18.69 |
| Effective D × 10⁶ | .7973 | .1947 |
| Pushed midpoint mean error | −.001676 | −.001631 |
| Mean absolute half-gap | .007652 | .010654 |

The mean pushed midpoint ended at nearly the same offset. Its variation
across releases was smaller with exchange. The price was a slower return.
These endpoints describe finite motion. They give no long-run diffusion law.

For each live K the partner S starts at the same kicked value. Use lag
\(r=K-S\) and integrate ordinary drive f along the observed elastic path,
\(I=\sum d f\) with \(d=3/64\). [ExchangeReturn](ExchangeReturn.lean)
proves \(2(K_n-K_0)=I+r_n\). The elastic closing rate is therefore
\(-\Delta I/(4h\tau)-\Delta r_n/(4h\tau)\). Measured contributions
were .00972081 and .00001505 respectively. The ordinary control has
\(K_n-K_0=I\). A small final lag can coexist with a substantial transfer
to the partner. The feedback drives differ across the two paths, so
doubling the elastic contribution would not predict the control.

### Where the remaining misses came from

At any recorded check the larger of the two pushed absolute errors is
\(|m|+g\), with signed midpoint error m and absolute half-gap g. Across
the 12 missed control starts, one reached tolerance by gap alone and
11 failed only in combination. For all 7 elastic misses, both terms
individually remained below tolerance. Their simultaneous sum crossed it.

The following [diagnostics](exchange_followup.py) were added after locking.
They do not affect any registered decision.

* The downward push alone missed on 8 control starts and the upward alone
  on 4. All 7 elastic misses occurred below the band on the downward arm.
  This pattern merits replication before inferring a persistent asymmetry.
* **Separate walls.** Requiring each of the four pushed walls to stay inside
  at every late check in both repeats gave 10/32 control and 17/32 elastic.
  Averaging therefore concealed at least one edge excursion in 10 control
  and 8 elastic starts that passed the original criterion. This stricter
  measure was exploratory.
* **Peak versus average.** [PeakBalance](PeakBalance.lean) gives the pushed
  mean squared error \(m^2+g^2\) and the worse copy's squared error
  \(m^2+g^2+2|m|g\). Relative to the control, average late squared error
  rose even while average worst-case squared error fell. The timing and
  overlap of drift and gap matter.

| Squared error in units of h² | Full averaging | With elastic |
|---|---:|---:|
| Mean over all late checks and both signs | .31385 | .37595 |
| Midpoint term at each start's worst check | .16185 | .06172 |
| Half-gap term there | .39285 | .48398 |
| Simultaneous contribution there | .43758 | .29678 |
| Mean of the squared peak per start | .99228 | .84249 |

Each treatment uses its own worst repeat and update per start. The peak
was smaller on 18 starts and larger on 14. The observed mean change in
absolute peak error was −.04691 push units. Evaluating both treatments at
the control's worst times gives a lower bound of −.15826. Using the elastic
treatment's worst times gives an upper bound of +.14626. A single set of
peak times can misstate the change.

### Work, controls and scope

The [wrapper](exchange_paths.py) regenerated every large-box microscopic
start from the [O list](inputs/starts-003o.json) with matching link hashes,
alignments and loads. The box has N=11, L=2 and T=16, a periodic Euclidean
extent with 64 cells per layer. Fixed couplings were used for preparation
only. Each of 192 fresh release keys was shared between the two treatments
of one start, sign and repeat. The 16 initial gauge sweeps matched exactly
within every pair. Feedback and rejection could separate later draws.

Each path received 32 living updates, each averaging all 16 sequential
sweeps, and 32 Euler substeps per update. Elastic adds state and arithmetic.
The fixed per-cell support potential is −10 J times the sum of the wall K.
Launch transfers were matched and switching work was zero. Work done
during motion can differ. The weighted source account and unweighted
rate account must be kept separate.

| Mean account per trajectory | Full averaging | With elastic |
|---|---:|---:|
| Source transfer in | .00504141 | .00347636 |
| Source transfer out | .00561749 | .00379284 |
| Net source transfer | −.00057609 | −.00031648 |
| Weighted work | .01236933 | .00861925 |
| Unweighted rate work | .00074320 | .00052015 |
| Live dissipation | .00074320 | .00038745 |
| Partner loss | 0 | .00013715 |
| Terminal storage | 0 | .00000162 |
| Euler correction | 0 | −.00000607 |

[ExchangeWork](ExchangeWork.lean) bounds the dissipative part after the
negative Euler correction and proves that rate work covers terminal
storage plus at least half the integrated squared ordinary drive. Minimum
elastic margin above that bound was 6.18×10⁻⁵. These are discrete accounts,
without a lab energy calibration. This experiment leaves the outside pull
on, does not identify a size-by-treatment interaction and provides no
evidence of autonomous stability, a scalar field or gravitational coupling.

### Verification

* [Pre-run review](review-003p.md) and local lock
  `6ee40aefafd566bb98af95b4af61ded5f22368fd`. The [environment](receipts/cb-003p/lock.json)
  pins Foundation at `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf` and bundle
  `c7c9fcacbf10db5f650df44a98b1bedbe1d22822d6179cdd32df480a8e6ad260`.
* All 8 [pre-release Lean statements](receipts/lean-003p.log) and 4
  [supplementary statements](receipts/peak-003p.log) passed with warnings
  fatal, no placeholders and only propext, Classical.choice and Quot.sound.
* All 384 paths finished with no disconnections or clipped block averages.
  The [driver](exchange_study.py) recorded 12,288 living updates and 204,800
  sweeps including 8,192 warm sweeps. All K moved by more than 4.51×10⁻⁵
  in at least one update on each path. Box checks and response calibration
  passed. Maximum source, state and work residuals below 3.42×10⁻¹³,
  4.45×10⁻¹⁵ and 2.19×10⁻¹⁴.
* Rebuilt the [summary](receipts/cb-003p/summary.json) from the [raw archives](receipts/cb-003p/SHA256SUMS).
  A separate calculation reconstructed the trajectories and partner motion,
  passivity checks, endpoint and window counts, all 3 exact tests and closed
  Bonferroni adjustment. Maximum independent state, work and rate-split
  discrepancies below 1.12×10⁻¹⁵, 3.89×10⁻¹⁵ and 7.12×10⁻¹⁷.
  The [supplement](receipts/followup-003p.json) preserves the descriptive results.
* Summary SHA-256 `8a61d9a962bbff4efbb4d1ba17dd225fe7beb8d4163cb8a6d75db9c3c46ebeb0`.
  Raw manifest SHA-256 `d90303393f7477ace2512a496c56b358c896f9e76b4fb52d092b581572a56906`.
* The [replay](receipts/replay-003p.log) matched all 36 [original files](receipts/run-003p.log)
  byte for byte, including the 32 raw trajectory archives. Reusing seeds
  adds no independent observations. Direct reconstruction from individual
  walls confirmed the supplementary counts and peak terms. See the
  [reproduction steps](README.md#reproduce-cb-003p) and [checksums](SHA256SUMS).
