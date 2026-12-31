---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003i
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
  - doc_id: coherence-bridge-result-003h
    relationship: follows

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [CliffordCLR, held-out balance, paired recovery]

# SYNCHRONIZATION
last_sync: 2026-12-15
sync_notes: Record matched release outcomes, independent checks and supplementary analysis.
---

# What came back after a push?

We wanted to know whether the same steady support could make a push fade
at a stronger setting and grow at a weaker setting. To separate the push
from natural drift, we made copies of each warmed lattice, pushed them in
opposite directions and left a copy untouched.

**The stronger setting passed the recovery test for group averages.**
The pushed groups finished close to where the untouched group started.
At the weaker setting the gap grew, but even the untouched group slid
downhill farther than the original push. That fails our stricter test
for spreading out around a fixed starting point.

There is a useful clue in the order of events. Before the links adjusted,
the immediate pull was inward at either setting. As the links changed,
differences in their alignment more than offset that pull at the weaker
setting. At the stronger setting the inward pull prevailed on average.

The averages hide a limitation. In most trials at the stronger setting,
at least one pushed copy was still outside the original push range.
Even an untouched copy wandered about as far as a pushed one. Next we
should repeat the calibration from scratch and test whether the wall
reliably forgets a push amid that background motion.

## Technical Details & Receipts

### Locked decisions

[CB-003I](cb-003i.md) used a single externally supported SU(5) CliffordCLR
slab geometry with N = 11, L = 2 and T = 8. The observable x is the mean
outer coupling strength. All couplings evolved freely on release. Fixed K
was used for controls and warmup. We selected starts farther from the
[earlier turn](result-003h.md), increased the kick to h = 0.02 and used a
sudden perturbation of the outer couplings at identical links. This is a
different test from H's independently prepared rebalanced displacements.
No conclusion follows here about the 99% region, long-time stability,
propagation, gravity or an unforced field.

| Predeclared question | Outcome |
| --- | --- |
| Can the same external load pass independent checks at both starts? | **Passed** at this resolution. |
| Does the lower gap grow relative to the unpushed copies? | **Passed** the relative expansion rule. |
| Do the lower means move outward on both sides of the original center? | **Failed** the absolute divergence rule. |
| Does the higher group return by the primary comparison? | **Passed** the absolute recovery rule for means. |
| Does the complete living pair pass? | **No.** Lower absolute divergence was required. |

### Independent support calibration

We rebuilt [the starting profiles](inputs/anchors-003i.json) from the prior
study before launch. Fresh A controls estimated 0.01458959 and 0.01447878
at the fixed profiles. Their midpoint J = 0.014534180525 was
[recorded](receipts/cb-003i/calibration.json) before opening B. Each side
used 8 calibration and 16 independent validation chains. The estimates
below use B only. Ranges combine start and time splits with stratified
whole-chain jackknife sensitivity. No confidence level is assigned.

| Center | Raw j | Rebalanced j range | Direct even stiffness range | Relaxed even stiffness range |
| --- | ---: | ---: | ---: | ---: |
| 0.8500 | 0.01431207 | [0.01394283, 0.01474510] | [−0.45371, −0.33239] | [−0.46694, −0.35063] |
| 0.9575 | 0.01444062 | [0.01417587, 0.01497013] | [+0.33744, +0.42092] | [+0.32590, +0.42225] |

The displaced support ranges strictly bracketed J in opposite orders. At
the lower center the interval at x−h began at 0.01490690 and the interval at
x+h ended at 0.01407406. At the higher center the interval at x−h ended at
0.01436171 and that at x+h began at 0.01504643. Odd stiffness stayed positive.
The fitted and prescribed center interiors differed in norm by 0.000653 and
0.003177 against limits of 0.008750 and 0.007297. Both centers passed all
five checks. The envelopes allow a balance near the prescribed point.
Exact stationarity of the full starting state remains unproved.

### Primary comparison at update 32

Each of 16 triplets per setting shared a warmed microscopic link state
within the triplet. A fresh common generator seed was used at the split.
The rejection sampler can consume different numbers of draws as links
evolve. Distinct triplets used disjoint seeds. Initial order alternated.
All 96 trajectories survived through update 64, with no clipped blocks.
The [interactive comparison](matched-003i.html) shows individual triplets
and the group means at each planned checkpoint.

| Start | Down | Untouched | Up | Signed gap gain | Paired band | Center drift |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Weaker | 0.78445 | 0.82461 | 0.85369 | 1.73094 | [1.10609, 2.35578] | −0.02539 |
| Stronger | 0.95477 | 0.95644 | 0.96023 | 0.13644 | [−0.20356, 0.47644] | −0.00106 |

Gain divides the signed upward minus downward gap by 0.04. Its band is
±2 error scales computed from whole triplets within starting strata,
conditional on the chosen load. It is a sensitivity check without p-values.
The paired scales were 0.3124 and 0.1700. Ignoring pairing gives 0.4135
and 0.2097 on these samples. Matching helped at this checkpoint.

At the weaker start the downward and upward distances relative to the
untouched group averaged 2.008 and 1.454 kick lengths. But the upward
mean had fallen from 0.8700 to 0.85369, and the center drift exceeded h.
At the stronger start the corresponding relative distances were 0.083
and 0.190. Both pushed means were within 0.002732 of 0.9575. The gain
band was inside (−1,1). At update 64 the signed gains were 6.417 and
−0.229. These later outcomes cannot replace the planned comparison.

### Where the change in separation comes from

This part is supplementary. It leaves the [locked rules](cb-003i.md)
unchanged. The [launch proof](MatchedKick.lean) uses the common unloaded
alignment a and common support J. Before any new sweep, the wall rate is

    F(x,a) = R(x)(a+J) − 2x/d,   d = 6.

Subtracting the rates at x±h and dividing by 2h gives the secant of R
times (a+J), minus 2/d. Its sign can be negative even on the lower side.
This is a property of a sudden kick at identical links. The derivative
of the equilibrium support curve instead allows the links and interior
to adjust to each new x. There is no reason to equate these derivatives.

To follow the gap through actual updates, consider the same outer wall
in the upward and downward copies, with current couplings p and m and
unloaded alignments aₚ and aₘ. At each Euler substep the [second proof](GapBudget.lean)
splits the rate difference exactly into

    C = (R(p)−R(m)) ((aₚ+aₘ)/2 + J) − 2(p−m)/d
    A = (R(p)+R(m)) (aₚ−aₘ)/2.

C compares the two responses at the current average alignment.
A accounts for the alignment difference. Summing the increments over
substeps, averaging the two walls and dividing by 2h gives the two
contributions to gain minus one. This uses the actual evolving couplings
at each substep. It assumes no substep floor or deletion changes those
increments. The [calculation](matched_followup.py) checks positivity,
reconstructs both recorded paths and compares the sum with the observed
gap after **every** complete update.

This symmetric split is an accounting identity. The sampled alignments
and couplings depend on each other. Neither term estimates a causal effect
of intervening on the other. In particular, C alone is not an independent
fixed-alignment control. If a reversal changes the sign of the gap, its
magnitude still has to shrink for relative contraction.

At launch all 32 triplets passed the numerical sufficient inward test
with zero load error. The mean normalized rate differences before any
new sweep were −0.02123 below and −0.05717 above. After the first 4 sweeps
but before the Euler update these became +0.00578 and −0.03490. The lower
post-sweep band [−0.00675, 0.01831] spans zero.

| Mean integrated contributions at 32 | Common alignment | Alignment difference | 1 + sum |
| --- | ---: | ---: | ---: |
| Weaker | −0.95040 | +1.68134 | 1.73094 |
| Stronger | −1.51311 | +0.64955 | 0.13644 |

The largest absolute reconstruction error across complete paths was
6.92×10⁻¹⁴. The components share the same paths and are correlated.
For example, the stronger start's alignment difference has a descriptive
band [−0.095, 1.394]. Its separate sign is unresolved.

### How typical was the mean response?

These are post-lock checks of individual trials at 32. The original
decision uses group means. Here a return inside the push range means
a distance strictly below h from the initial group center.

| Individual outcomes | Weaker | Stronger |
| --- | ---: | ---: |
| Absolute gap smaller than at launch | 7/16 | 12/16 |
| Pushed copies switched order | 1/16 | 7/16 |
| Both pushed copies inside range | 0/16 | 6/16 |
| All copies including untouched inside | 0/16 | 2/16 |
| Mean absolute gap / starting gap | 1.745 | 0.603 |
| Median distance of farther pushed copy | 0.05946 | 0.02790 |
| Root mean square distance, pushed | 0.06548 | 0.02312 |
| Root mean square distance, untouched | 0.04681 | 0.02229 |

The stronger signed gain of 0.136 includes cancellation. Its mean
absolute gain of 0.603 still shows a smaller average gap. Common drift
within a triplet can move both copies out of range. Ordered and disordered
warm starts also gave different signed mean gains, 2.443 and 1.019 below
and 0.415 and −0.142 above. These small subgroups merit a fresh check.

For each triplet compute the average squared error of the two pushed
copies minus the squared error of the untouched one, in units of h².
This starts at 1. At the stronger setting it was 0.094 with a descriptive
band [−0.715, 0.903]. We cannot conclude equivalence to background motion
from a band that includes zero. All individual and paired diagnostics are
in the [supplementary receipt](receipts/followup-003i.json).

### Next discriminating test

Use independent batches, each with its own calibration and held-out
checks. Fix the time, push size and tolerance before sampling. Separate
persistent bias from run-to-run spread. Measure the fraction of individual
pushed copies returning inside the original range, compare squared
distances with unpushed controls and retain every loss. Vary warmup length
and repeat with independent post-split random streams to test whether the
observed spread depends on preparation or on the way copies are coupled.
A gain averaged across triplets alone cannot answer those questions.

### Review and reproducibility

The [pre-run review](review-003i.md) preceded the locked run. A separate
post-run reconstruction reproduced the chosen load, B fits and 20 splits
per side, with maximum interval discrepancy 1.04×10⁻¹⁴. It confirmed
the gains, center drifts, individual return counts and zero losses.
Independent substep sums agreed with both components to 2.36×10⁻¹⁴.

* The [lock](receipts/cb-003i/lock.json) identifies study commit
  `d2784afd90e9d984e69f8ef343a463ec52b3d228` and Foundation
  `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf`. Pre-run bundle SHA-256
  `197092a3ad1064847eb2bb2b8938bfa177773867e122c12bf35f1e6d9dbc58c2`.
* Lean verified [7 launch and return statements](receipts/lean-003i.log)
  and [4 supplementary identities](receipts/gap-003i.log) using only the
  standard axioms listed there. These conditional statements do not
  certify the simulation data.
* The [run](receipts/run-003i.log) recorded 48 fixed baseline chains,
  32 independent triplets, 67,584 gauge sweeps and 6,144 living updates.
  All 4 numerical checks passed. We recomputed the [summary](receipts/cb-003i/summary.json)
  and the decision from the [raw archives](receipts/cb-003i/SHA256SUMS).
* A [clean rerun](receipts/replay-003i.log) matched all 85 files byte
  for byte. This confirms deterministic replay on the same seeds. It adds
  no independent samples.
  See [reproduction instructions](README.md#reproduce-cb-003i) and
  [program checksums](SHA256SUMS).
