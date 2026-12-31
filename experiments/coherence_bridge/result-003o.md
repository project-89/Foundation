---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003o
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
  - doc_id: coherence-bridge-study-003o
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [late recovery, finite size, interval coverage]

# SYNCHRONIZATION
last_sync: 2026-12-16
sync_notes: Report the long supported test and a separate bound on shifting observed paths.
---

# The larger lattice was quieter, but a push still took it out of range

We asked whether a larger lattice would keep the walls near home after a push,
even when we repeated the release and watched for longer.

**It fell short.** With the outside pull unchanged, the larger lattice kept
almost every unpushed copy in range. More pushed pairs stayed in range too,
but the gain was too small to distinguish confidently from variation between
releases. A good landing often failed to repeat.

The larger lattice still remembered much of the original push. That left
little room for drift. In most failed starts, the drift and the remaining
separation each looked manageable on their own. Together they put a wall
outside the target. The copies pushed downward accounted for most of the
trouble in the larger lattice.

Even with hindsight, sliding all the recorded paths together could not
bring enough of them home. The next experiment should change how the walls
move. I would test the earlier elastic coupling in the larger lattice and
check whether it absorbs the remaining kicks without slowing the return
too much.

## Technical Details & Receipts

### Locked verdict

The [protocol](cb-003o.md) restored the original 32-update horizon after
[CB-003N](result-003n.md). A hit is a mean outer-wall coupling within
.02−10⁻¹² of .9575. A sustained start must hit at **every update 24–32,
for both push directions in both repeats**. The unpushed copy is a control.
[Explore the histories](size-003o.html) to distinguish holding from re-entry.

| Observed outcome | T=8 | T=16 |
|---|---:|---:|
| Cells per layer | 32 | 64 |
| Starts inside in both repeats at update 24 | 15/32 | 20/32 |
| Starts inside in both repeats at update 32 | 14/32 | 17/32 |
| Starts held throughout in both repeats | **10/32** | **13/32** |
| Held in exactly one repeat | 18/32 | 17/32 |
| Held in neither repeat | 4/32 | 2/32 |
| Unpushed copies inside throughout updates 1–32 | 44/64 | 63/64 |
| Unpushed copies inside throughout updates 24–32 | 46/64 | 63/64 |
| Full engineering target | Failed | Failed |

Of the larger box's 20 starts inside at update 24, 7 subsequently slipped out.
Four of the 17 starts inside at the end had missed at least one late check.
At the much earlier update 8, 24/32 larger-box starts were inside in both
repeats. That snapshot illustrates why extending the test matters.

[RepeatHold](RepeatHold.lean) proves that the two individual window counts
sum to twice the joint count plus the split count. At T=16, 18 + 25 = 43
individual passes, of which 17 came from split starts. Even perfect overlap
with that total could cover at most 21 starts twice. The 24/32 requirement
needs at least 48 individual passes even with no disagreements. This is a
sample identity. In a model of independent repeats conditional on the same
start, the population joint probability is \(E[p_i^2]\), where \(p_i\) is
that start's single-repeat pass probability. Time checks need no independence.

### Endpoint controls

Each row covers 32 starts. Minus, zero, plus, joint and four walls are
counts at update 32. Joint requires both pushed means. Four walls requires
each pushed copy's two individual walls to hit, a stricter diagnostic.
Window requires the joint event at all nine checks within the given repeat.

| T | Repeat | Minus | Zero | Plus | Joint | Four walls | Joint per load batch | Window | Endpoint gates |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| 8 | A | 27 | 25 | 29 | 25 | 22 | 7, 5, 5, 8 | 22 | Pass |
| 8 | B | 25 | 28 | 24 | 20 | 16 | 5, 6, 7, 2 | 16 | Fail |
| 16 | A | 22 | 31 | 31 | 21 | 18 | 5, 6, 3, 7 | 18 | Fail |
| 16 | B | 28 | 32 | 31 | 27 | 24 | 7, 7, 7, 6 | 25 | Pass |

Each repeat must achieve ≥26 hits per direction, ≥24 joint and ≥4 joint in
each load batch in addition to the sustained criterion. One repeat failed
the endpoint gates at each size. No path lost lattice connectivity.

### What improved, and how firmly

The [locked analysis](size_verdict.py) used exact one-sided sign tests on
32 preparation pairs, dropping ties. Holm adjusted all 3 tests together.
Each null requires win probability no greater than loss probability at each
matched index, conditional on these panels and independent release streams.
The matching is by preparation stratum and index, with different microscopic
links across sizes. Repeats and times were kept inside each start.

| Larger box favored by | T=8 | T=16 | Wins / losses / ties | Raw p | Holm p |
|---|---:|---:|---|---:|---:|
| More held starts | 10 | 13 | 10 / 7 / 15 | .31453 | .31453 |
| Less midpoint scatter | .12679 | .09813 | 21 / 11 / 0 | .05509 | .11018 |
| Smaller peak half-gap | .65786 | .56479 | 22 / 10 / 0 | .02505 | .07515 |

Scatter is the mean squared difference of repeat midpoints divided by twice
the squared push. Peak half-gap averages the largest late half-separation
per repeat in push units. **None cleared .05 after adjustment.** The overall
criterion required a T=16 engineering pass and a significant held improvement.
The lower unpushed spread below is descriptive, outside this test family.

### What moved

At update 32 let a be the signed mean separation of the pushed copies
divided by .04. Let b be the unpushed mean offset and Q the unpushed
variance across releases, averaged within starts. These finite-horizon
rates use \(\tau=48,\ k=(1-a)/\tau,\ D=Q/(2\tau)\).

| Endpoint measure | T=8 | T=16 |
|---|---:|---:|
| Initial signed gap remaining a | .44386 | .44464 |
| Effective k | .011586 | .011570 |
| Unpushed offset b | +.000220 | −.002199 |
| Unpushed within-start standard deviation | .014903 | .007123 |
| Effective D × 10⁶ | 2.313 | .529 |
| Pushed midpoint error | +.000225 | −.002984 |
| Mean absolute half-gap | .010369 | .009278 |

The estimated contraction was almost identical. The larger box had smaller
unpushed fluctuations but retained a downward offset. Its average negative
and positive push endpoints were −.01188 and +.00591. The late window had
15 larger-box starts with only the downward push missing, 3 with only the
upward push missing and 1 with both missing at some point. The corresponding
smaller-box counts were 5, 7 and 10. This directional breakdown is exploratory.
It cannot establish a persistent asymmetric force.

[WindowMargin](WindowMargin.lean) proves that a start holds exactly when the
window maximum of |midpoint error| + half-gap is below tolerance, including
both repeats. The locked miss categories count starts.

| What reached the tolerance in a missed start | T=8 | T=16 |
|---|---:|---:|
| Midpoint alone, never the half-gap | 2 | 1 |
| Half-gap alone, never the midpoint | 11 | 3 |
| Each on its own at some check | 0 | 0 |
| Only their simultaneous sum | 9 | 15 |

Adding the separate maxima would falsely reject 5 successful starts at
each size because those peaks can occur at different times.

### Could a shared correction have rescued the recorded paths?

This **post-lock calculation** grants access to future outcomes. It changes
only the origin used to score fixed errors. It never feeds a correction back
into the trajectories. For any group of errors e, a shared subtraction z
fits all checks at tolerance R precisely when
\(\max(e)-R<z<\min(e)+R\). [CommonShift](CommonShift.lean) proves that
testing the sets covered immediately to the right of each lower endpoint
suffices to attain the largest count. For a changing offset we intersect
these candidate sets across updates, discarding subsets already dominated
at each step. The same starts must pass the entire window.

| Allowed translation, with hindsight | T=8 | T=16 |
|---|---:|---:|
| None, observed | 10 | 13 |
| One constant across all starts | 10 | 17 |
| One shift per update, shared across all starts | 11 | 18 |
| Separate constant per load batch | 12 | 20 |
| Separate time sequence per load batch | 12 | 21 |
| Separate constant per start, across both repeats | 15 | 25 |
| Separate time sequence per start, across both repeats | 16 | 27 |
| Separate sequence per start and repeat, still shared by both signs | 21 | 29 |

At T=16 even the best common offset at update 27 alone fits only 22 starts.
Allowing a new common offset at every check fits at most 18 throughout.
The first row above the target needs information specific to each start,
chosen using its outcomes. There is no evidence of a usable predictor here.
These bounds cannot rule out a physical change in support or coupling that
alters the subsequent motion.

### Controls and support

[Preparation extraction](size_design.py) recovered all 64 [launch records](inputs/starts-003o.json)
from N, verified by link hashes and alignments. We matched load, hot/cold
initialization and 128/384 warm sweeps. Doubling periodic Euclidean extent
at N=11, L=2 changes the periodic geometry and the number of cells sharing a
layer coupling. This is a two-size comparison at fixed per-site conditions.
The larger box doubles the total cell work and available support per layer.

Each size used 32 starts, 2 independent repeats and 3 independent arms
(−.02, zero, +.02). All 384 release keys were fresh. Only warmup held K
fixed. The [full-average dynamics](size_paths.py) used all 16 sequential
gauge sweeps per update, 32 Euler substeps over 1.5 and no added damping.
All 12,288 updates completed, totaling 212,992 sweeps with warmups.

| Mean discrete account per path | T=8 | T=16 |
|---|---:|---:|
| Per-cell switching work | 0 | 0 |
| Source transfer in | .007519 | .004932 |
| Source transfer out | .007444 | .005706 |
| Net source transfer | +.000075 | −.000774 |
| Weighted work | .024825 | .012561 |
| Unweighted rate work | .001495 | .000758 |

The external potential per cell is −10 J times the sum of the outer
couplings. The fixed J gives equal launch transfer for a matched push
and batch at both sizes. Net transfer after launch depends on the motion.
The [discrete work checks](filter_ledger.py) keep the weighted and rate
accounts separate. Neither is a lab energy calibration. This externally
supported experiment establishes no autonomous stability, new scalar
degree of freedom or gravitational coupling.

### Verification

* [Pre-run review](review-003o.md) and local lock
  `51b795994143201060d27b9b94baea0aa33dc158`. The [environment](receipts/cb-003o/lock.json)
  pins Foundation at `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf` and bundle
  `d2fe084144cb4288e9bb0c96401b9d335365ea5959e495f57d7fc4dd16edabea`.
* The 8 [pre-launch Lean statements](receipts/lean-003o.log) and 4
  [supplementary statements](receipts/shift-003o.log) passed with warnings fatal,
  no placeholders and only propext, Classical.choice and Quot.sound.
* The [driver](size_study.py) rebuilt the [summary](receipts/cb-003o/summary.json)
  from [raw archives](receipts/cb-003o/SHA256SUMS). Both box checks and the
  response calibration passed. No clipped averages. Every K moved by more
  than 7.52×10⁻⁵ in at least one update of each trajectory. Maximum source,
  trajectory and ledger errors below 3.42×10⁻¹³, 6.67×10⁻¹⁶ and 1.64×10⁻¹⁴.
* The final independent calculation recovered every path, all 3 exact
  tails and adjusted decisions, endpoint and window counts, moments and
  signed work. Maximum state and work discrepancies below 1.12×10⁻¹⁵ and
  4.50×10⁻¹⁵. The [descriptive script](size_followup.py) produced the
  [supplement](receipts/followup-003o.json). A separate calculation from
  raw paths using incompatible pairs and binary optimization matched all
  38 shared-shift maxima and direct centering matched the 6 individual bounds.
* Summary SHA-256 `42668815a5e0adfc5109129cf569e3eb8e8179ba3550dcc72ac3d9beca8360a6`.
  Raw manifest SHA-256 `81587a401281b4f48198e646f58885e73feaf498d4f6eec9833a8acd64b70501`.
* The [replay](receipts/replay-003o.log) matched every one of the 68
  [original files](receipts/run-003o.log) byte for byte, including all
  64 trajectory archives. Repeating seeds adds no independent trials.
  See [reproduction steps](README.md#reproduce-cb-003o) and [program checksums](SHA256SUMS).
