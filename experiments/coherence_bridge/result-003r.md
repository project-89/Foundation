---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003r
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
  - doc_id: coherence-bridge-study-003r
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [memory intervention, causal response, matched storage]

# SYNCHRONIZATION
last_sync: 2026-12-16
sync_notes: Report the supported interior intervention and distinguish imposed memory from natural history.
---

# A stored change inside the lattice helped its walls recover

**The intervention worked.** We copied the same lattice while it was
recovering from a push. The copies shared the same history, the same
visible arrangement and the same walls. We changed only the slow partners
inside the slab. The walls initially moved together across copies. Then
they separated in the direction predicted from the earlier study.

A broad change helped more walls stay near home when we aimed it against
the disturbance. An alternating pattern with the same added storage did
much less. Reversing the broad change made recovery worse.

The slow partners kept a trace of the past through their ongoing exchange
with the live lattice. The direct trace faded quickly while the live
couplings carried some of it forward and fed it back. We deliberately
added a large signal to an existing memory mechanism. We still need to
learn what the smaller signals that arise naturally can accomplish.

The next experiment should introduce a surprise after launch. We should
compare a correction chosen from the current state with one planned from
the original push, and include changes as small as the naturally occurring
traces. That would tell us when sensing actually pays off.

## Technical Details & Receipts

### Locked result

[CB-003R](cb-003r.md) passed all three registered requirements. The signed
response cleared its direction and both pattern comparisons. A single
correction improved **individual-wall** stays over all three alternatives.
The corrected **mean-wall** stay count and both endpoint checks also passed
the original target. [View the response, memory split and recovery](interior-003r.html).

This is a causal intervention on the augmented, externally supported
simulation. It identifies a pathway from an imposed interior partner
state to later wall motion. It cannot establish that the pathway operates
at the same strength for natural fluctuations, that the apparatus must
adapt, or that a structure maintains itself.

### What changed and what stayed fixed

The [runner](interior_study.py) used 32 fresh starts. Each start supplied
four histories, comprising two independent releases of each of the two
initial pushes. After update 16 we made five continuations per history
from identical visible K, gauge links, wall partners, source and post-fork
random seed. The preceding samples exist once per history. The common seed
can produce different later draws through rejection sampling.

Only the nine horizontal, interior slow partners changed. The broad pattern
uses [Q's](result-003q.md) wall sensitivity. The control projects an
alternating pattern perpendicular to that sensitivity. For both signs of
both active patterns, the increase in the discrete lag storage was .0008
per history. The untreated branch received no write. These matched storage
increments do not guarantee equal physical energy or equal work during
relaxation.

The first 16 gauge sweeps and the first post-write wall states matched
exactly across all five continuations at every fork. The [Lean checks](InteriorWrite.lean)
explain the delay. The intervention can immediately change an interior
coupling, but the common block supplies identical input to both walls.
The earliest sampled wall difference is therefore at the next block.
The timing is specific to this update schedule.

### A prediction before release

The [prior calculation](interior_design.py) used only the P preparation
measurements. It extended the static response from Q into a linear
approximation across all layers, with a constant gauge response per block.
The forecast curve per unit write was locked. The following prediction
uses the observed mean write radius .04003654, as registered. At the
nominal .04 radius the broad prediction was .00161178.

A shift is half the difference between opposite signs of the same pattern,
averaging the two wall K values, signs of the original push and repeats
within each preparation. These shifts compare the positive and negative
writes. They are not absolute changes from the untreated branch.

| Updates after write | Broad prediction | Broad measured | Alternating prediction | Alternating measured |
|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 | 0 |
| 2 | .000355 | .000377 | .00000048 | −.00000597 |
| 4 | .000857 | .000874 | .00000034 | .00002379 |
| 8 | .001613 | .001652 | −.00000277 | −.00003543 |
| 16 | .002478 | .002444 | −.00000975 | −.00016605 |

At the registered 8-update horizon the broad response was 2.38% above
the scaled prediction. The match in magnitude is descriptive. The
alternating response was small but its point estimate was larger in
absolute value than predicted. No numerical agreement margin or exact
zero was established. Of the 128 individual histories, 116 had a positive
mean-wall response and 99 had both walls respond positively. Every one
of the 32 start averages was positive.

The [stored wall ledger](receipts/cb-003r/summary.json) splits the broad
response into .00159894 from the accumulated ordinary drive and .00005278
from the final lag contrast. Equal initial wall states imply
2 ΔK = Σ d Δf + Δ(K−S) for the signed comparison. In a separate
[rehearsal](interior_rehearse.py) with Q's gauge observations held to their
recorded paths, all wall contrasts vanished. This tests isolation of
the code path. Those replayed observations cannot substitute for a
live feedback intervention.

### Sustained recovery

The selection uses the mean wall position at the fork. If it is below
.9575, apply the positive broad write, otherwise the negative one.
The alternating policy uses the same sign rule. The opposite policy
reverses the broad choice. Evaluate all policies on the five common
continuations. The fixed tolerance is .02−10⁻¹² at every update 24–32,
for both initial pushes in both independent repeats. All counts are per
32 preparations.

| Policy | Both walls throughout | Wall mean throughout | Mean worst individual error |
|---|---:|---:|---:|
| Corrective broad write | 24 | 30 | .01762 |
| No write | 16 | 25 | .02027 |
| Alternating write | 15 | 22 | .02026 |
| Opposite broad write | 10 | 16 | .02195 |

In the corrected branch all 32 starts also passed the **mean** endpoint
check in each repeat for both push signs. Six starts that passed the
sustained mean check had an individual escape. Relative to no write,
nine gained an individual pass and one lost it. The improvement is an
aggregate result.

A critical limitation emerged in the [prefix reconstruction](receipts/origin-003r.json).
**All 128 corrective signs agreed with simply opposing the original push.**
This design did not distinguish reacting to the current error from choosing
the sign in advance. The write radius also uses the measured old lag to
match storage. No continuous controller was active.

### Registered comparisons

The [decision code](interior_score.py) gives each preparation one vote.
D and E denote the broad and alternating signed half-contrasts. For
recovery, contrast the individual-wall stay indicators. Use two-sided
exact sign tests, omitting ties and assuming independent preparations
with equiprobable non-tie signs under each null. One Holm family covers
all six comparisons. The decision also requires positive pooled mean
changes and more wins than losses. There are no independent votes for
overlapping checks, kicks, branches or walls.

| Difference | Wins / losses / ties | Raw p | Holm p |
|---|---:|---:|---:|
| D | 32 / 0 / 0 | 4.657×10⁻¹⁰ | 2.794×10⁻⁹ |
| D − E | 32 / 0 / 0 | 4.657×10⁻¹⁰ | 2.794×10⁻⁹ |
| D + E | 31 / 1 / 0 | 1.537×10⁻⁸ | 6.147×10⁻⁸ |
| Correction minus no write | 9 / 1 / 22 | .021484 | .023438 |
| Correction minus alternating | 10 / 1 / 21 | .011719 | .023438 |
| Correction minus opposite | 14 / 0 / 18 | .000122 | .000366 |

### What the memory statement means

These checks are descriptive and followed the lock. The elastic partner
has an explicit recent-history rule. With substep size d=3/64 and
q=1−d, the update S′=qS+dK gives

    S_n = qⁿ S₀ + d Σᵢ₌₀ⁿ⁻¹ qⁿ⁻¹⁻ⁱ K_i .

This is an exponentially weighted summary. Many trajectories can leave
the same value. The [pre-write reconstruction](interior_origin.py) also
recovered the natural lag from the weighted sequence of live increments.
It checked the internal path from initial conditions and measured gauge
blocks, then verified the direct sum against the recorded partners within
1.34×10⁻¹⁵. The memory variable is part of this model by construction.

For the [post-write decomposition](interior_followup.py), take half the
difference of opposite writes, project on their common broad pattern,
divide by that fork's radius, then average. Each update is 32 substeps.
Here is how much of the unit starting contrast was present later.

| Updates | Direct initial term | From later live K | Total in slow S | Live K projection |
|---:|---:|---:|---:|---:|
| 1 | .215177 | .279954 | .495130 | .418613 |
| 3 | .009963 | .403099 | .413062 | .396559 |
| 8 | .00000460 | .316676 | .316681 | .305960 |
| 16 | 2.11×10⁻¹¹ | .206322 | .206322 | .199772 |

These are projections of a state difference, with no interpretation as
percentages of energy or recovered information. The decomposition separates
the direct initial term algebraically. The later live path itself depends
on the write. A persistent contrast here does not imply a new independent
memory store, a permanent record or long-run stability.

At the fork the median natural lag norm was .001372 and its maximum
.004554. The median written lag norm was .040024, about 29 times the
natural median. The median absolute natural projection on the chosen
pattern was only .001029. The study shows that the path can transmit
an intentionally enlarged signal. The value of natural memory is open.

### Work, checks and preservation

The [accounts](receipts/followup-003r.json) include the common prefix once
per evaluated path. Pattern rows average over both signs of the original
wall push and both repeats. The two work definitions carry different
weights. Here are model amounts per trajectory.

| Branch | Added lag storage | Rate work | Weighted work | Fixed source net | Final storage |
|---|---:|---:|---:|---:|---:|
| No write | 0 | .00054298 | .0089455 | −.0005881 | .00000168 |
| Broad up | .0008 | .00052027 | .0086251 | .0000981 | .00000160 |
| Broad down | .0008 | .00052155 | .0086588 | −.0013051 | .00000163 |
| Alternating up | .0008 | .00053678 | .0088583 | −.0005465 | .00000182 |
| Alternating down | .0008 | .00053652 | .0088528 | −.0004498 | .00000183 |

The [segment ledger](interior_ledger.py) and full path reconstruction
verified rate work plus write input against terminal storage, live and
partner dissipation and the Euler correction. The external load stayed on.
The jump left the wall potential unchanged. Gauge clocks, sensing and
work have no laboratory calibration. There is no demonstration of
self-maintenance, a new propagating scalar or gravitational coupling.

* [R1 review](review-003r.md), [locked source](receipts/cb-003r/lock.json)
  at `c1481d0bcb09a3aa92388c933f6aec458efc2bba`, Foundation
  `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf`. Pre-run bundle
  `7c18932fe73270b29ac4ae27f5976641ecd58de4e02e54eb7813e804546ee1fd`.
* [Five local statements](receipts/lean-003r.log) compiled with warnings
  fatal and only propext, Classical.choice and Quot.sound.
* All 128 prefixes and 640 continuations completed, giving 12,288
  living updates and 204,800 sweeps including preparation. Every live
  coordinate moved by more than 3.18×10⁻⁵ in at least one update of
  every segment. Maximum state, source and work residuals were below
  6.67×10⁻¹⁶, 3.42×10⁻¹³ and 4.58×10⁻¹⁵ respectively.
* [Independent audit](interior_audit.py) rebuilt the four nonzero write
  costs per fork, controls, scores and all six tests with closed Bonferroni.
  Largest independent write error below 9.22×10⁻¹⁸. The [checks](receipts/check-003r.log)
  also rebuilt the primary summary. An identity check caught an index
  offset in the supplemental impulse calculation that counted sham as up.
  We corrected the column selection and checked the identity on all starts.
  This left the locked analysis and observations unchanged.
* [Summary](receipts/cb-003r/summary.json) SHA-256
  `24df20cc37800cc6c234f5035c9868a2c7ae9c9d43c07f4e41a49e76dc57e6b9`.
  [Raw manifest](receipts/cb-003r/SHA256SUMS) SHA-256
  `0bee7ee837d0b3e99dc993ae1f8b35e2d1dcb2a77d013d6ae20bd42fa16a7ad1`.

* The full [clean replay](receipts/replay-003r.log) matched the
  [original](receipts/run-003r.log) in all 36 files, including all 32
  per-preparation archives. Reusing seeds contributes no new observations.
  See the [reproduction instructions](README.md#reproduce-cb-003r).
