---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-result-003w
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
  - doc_id: coherence-bridge-study-003w
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [adaptive timing, propagation delay, sustained recovery]

# SYNCHRONIZATION
last_sync: 2026-12-17
sync_notes: Compare live, planned, exchanged and fixed delivery times.
---

# The generator often acted before the walls could respond

We let the generator choose when to use its last correction. We wanted
to know whether acting early on a warning and waiting for a better
reading otherwise would help the walls stay home. **The timing rule
failed to show an advantage.** It met the goal for the center, as did
every schedule we tried.

The warning picked up many of the difficult cases. But it usually told
the generator to act at the earliest opportunity, when the previous
correction had changed the inside of the lattice and had yet to reach
the walls. Fresh readings changed the plan only in cases where every
available time would have worked.

When we went back to the saved paths and required a short wait, more
starts recovered. A simple fixed schedule did just as well. The next
test should compare those schedules on fresh starts and check whether
waiting for a visible response helps more than just allowing time to pass.

## Technical Details & Receipts

### Registered result

[CB-003W](cb-003w.md) failed the full rule. Live timing sustained
both walls on **18/32** starts and the midpoint on **24/32**. None
of the 12 adjusted comparisons showed an advantage for live timing.
Every policy passed the midpoint bar. Fixed delivery at update 6 had
the lowest observed wall mean squared error, the most center stays
and a tie with exchanged timing for the most both-wall stays. These
ranks do not establish superiority. The earlier [V policy](result-003v.md)
is fixed at 8 in this paired experiment. [Compare the timing choices](clock-003w.html).

| Final delivery | Both at first | Both throughout | Both at last | Center throughout | Wall MSE × 10⁶ |
|---|---:|---:|---:|---:|---:|
| Live warning | 21 | 18 | 24 | 24 | 142.78 |
| Plan at 4 | 21 | 18 | 24 | 24 | 142.11 |
| Other release's trigger | 22 | 21 | 25 | 24 | 143.05 |
| Fixed at 5 | 21 | 18 | 24 | 24 | 139.75 |
| Fixed at 6 | 24 | 21 | 28 | 28 | 136.21 |
| Fixed at 7 | 22 | 20 | 27 | 25 | 141.66 |
| Fixed at 8 | 23 | 20 | 25 | 26 | 142.55 |

A preparation passes only if the stated condition holds under both signs
of the .02 displacement and both releases. First and last are snapshots.
A stay requires every check at updates 12 through 20 inside the open
tolerance .02−10⁻¹² about .9575. Both-wall error uses all 72 individual
measurements per preparation. For live timing, 11 of 14 both-wall misses
had already occurred by the first check. Six missed a wall while keeping
the midpoint in range throughout.

The midpoint bar requires 24/32 sustained stays plus final checks in each
release. Live timing reached 30/32 joint in each, at least 30/32 per sign
and at least 7/8 joint per batch, against floors of 24, 26 and 4.
This is a finite engineering target. A passing center can hide an escape.

### What changed

After the common preparation, [V's strength controller](strength_control.py)
acted at updates 0 and 4. It aimed against the observed initial error,
then used the latest live and slow states to steer. Every final-time
alternative kept the exact amount left over on that history. Only the
time rule varied. The same direction optimizer could choose different
aims from the states at delivery.

The [live clock](clock_control.py) forecast the larger absolute wall
error at 12 assuming no further input. It delivered at the first reading
at or above .016, .015 or .014 at updates 5, 6 or 7, and by 8 regardless.
The thresholds were chosen before the run. The plan used one forecast
immediately after the pulse at 4 for every threshold. Exchange took
only the other release's live trigger for that preparation and sign.
It kept the recipient's strengths and aim. Exchange preserves timing
frequencies and retains information about shared load and preparation.

| Trigger | At 5 | At 6 | At 7 | At 8 |
|---|---:|---:|---:|---:|
| Live | 43 | 12 | 8 | 65 |
| Plan | 42 | 10 | 6 | 70 |
| Exchange | 43 | 12 | 8 | 65 |

We [sampled](clock_paths.py) four full continuations from the same state
at 4 for each of 128 histories. Each received a copy of the same links
and the same new random seed. Later rejection sampling can separate draws.
The branch waiting until 8 supplies the pre-action state for each
decision. The live choice was recorded before advancing the relevant
step. All still-waiting branches matched through their decision, including
the first gauge block at the write. Each policy selected an entire observed
path. No future outcome was used to choose a date. The seven schedules
share data and supply only 32 independent preparation votes.

### Paired decisions

[Registered tests](clock_score.py) compare live timing with each control.
Two-sided exact sign tests assume independent preparations and equiprobable
non-tie signs under each null. Ties drop out and all ties give p=1.
One Holm family covers 12 tests. A gain requires adjusted p≤.05, more
wins than losses and a favorable average change. Full success required
all gains and the live midpoint bar. All adjusted p-values were 1.

| Control | Wall error W/L/T | Raw p | Both-wall stays W/L/T | Raw p |
|---|---:|---:|---:|---:|
| Fixed at 5 | 14/18/0 | .59661 | 0/0/32 | 1 |
| Fixed at 6 | 17/15/0 | .86005 | 2/5/25 | .45313 |
| Fixed at 7 | 16/16/0 | 1 | 2/4/26 | .68750 |
| Fixed at 8 | 18/14/0 | .59661 | 3/5/24 | .72656 |
| Plan | 8/8/16 | 1 | 0/0/32 | 1 |
| Exchange | 14/10/8 | .54126 | 1/4/27 | .37500 |

Few changed pairs limit sensitivity. Failure to show a gain does
not establish equivalence. No fixed-vs-fixed test was registered.

### Where the clock mattered

These counts describe linked histories, one per release and sign within
a start. A history passes if both walls stay home at every check.

| Number of successful fixed delivery times | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Histories | 8 | 1 | 6 | 10 | 103 |

Timing could change a both-wall pass on **17/128 histories**. Live
timing recovered 8 of those, as did the plan. Fixed at 6 recovered 13.
The live trigger changed the plan on 22 histories from 16 preparations,
15 earlier and 7 later. **All 22 succeeded at all four dates.** The
live clock and plan agreed on every timing-sensitive history. Exchange
changed 70 dates, with two histories saved and five lost by using live
timing instead of exchange. [Reconstructed counts](receipts/followup-003w.json).

With hindsight, selecting a single fixed time separately for each
preparation could yield 24/32 both-wall stays. Allowing a separate
choice for every release and sign raises the count to 25/32. For
midpoint stays the counts were 28 and 28. These are separate maxima
over observed continuations and require access to outcomes.
[Hindsight calculation](clock_followup.py).

### Exploratory diagnosis after scoring

**The earliest warning concentrated the hard cases.** Of the 17
timing-sensitive histories, 16 triggered at 5 and one at 6. All eight
histories that failed at every date triggered at 5. Among the 43 early
triggers, 19 would have passed at every time. The warning distinguished
risk in this sample. Risk alone did not tell the generator when to act.

**A wall reading at 5 cannot yet show the effect of the write at 4.**
The gauge input for that step depends on current K. The write changes
only interior slow partners S. With the same sampled input, the exchange
substeps act separately at each coordinate. We recomputed the first
step without the second write. Both walls and their slow partners were
identical on all 128 histories, while the live interior changed on every
one. Its smallest change in Euclidean norm was .007867. The controller
can see that interior change and predict a later effect. The earliest
wall response through this update scheme is at 6. This delay follows
from the simulator's clock and intervention site.

We then [rescored the saved continuations](clock_lag.py) with the
opportunity at 5 removed, retaining the later thresholds, amount and aim
rule. The delayed clock chose 6, 7 and 8 on 55, 8 and 65 histories. It
saved eight histories and lost three versus live timing. It reached
21/32 both-wall and 28/32 midpoint stays. Its dates differed from fixed
6 on 73 histories, with identical both-wall pass outcomes on all 128.
This rule was chosen after inspecting the results. Whether postponing
the decision helps on fresh histories, and whether sensing at 6 adds
anything to a fixed delay, remain open. [Lag diagnostics](receipts/lag-003w.json).

**A larger projected return did not consistently improve the actual
return.** On the 63 paths that fired before 8, the linear contribution
of the issued jump projected a larger midpoint movement against the
shock by update 12 in every case relative to fixed 8. The observed
midpoint moved farther against the push in 36 cases. Worst absolute
wall error at the first check improved in 37 and worsened in 26.
Four first-check misses were saved and four were introduced.

For this [diagnostic](clock_response.py) we propagated each recorded
change in S to 12 with U's affine model. Beginning just after the common
write at 4, the projection plus the propagated step residuals reconstructed
each measured wall value within 10⁻¹⁴. The root mean square contribution
of advancing the pulse on the triggered subset was .000144, versus
.001631 for the residual difference. The latter includes model error,
state-dependent response and diverging draws. It cannot be attributed
to irreducible noise. The recorded jumps use information available only
after those actions. [Response breakdown](receipts/response-003w.json).

### Cost and scope

All schedules added .0008 of lag storage per history, with mean shares
46.58%, 31.64% and 21.78%. The [ledger](clock_ledger.py) checks each
increment against the pre-write lag. Changing delivery time can change
that lag, the chosen direction, displacement and work.

| Schedule | Total partner distance | Rate work | Weighted work |
|---|---:|---:|---:|
| Live | .06599 | .00056312 | .00942995 |
| Plan | .06629 | .00055904 | .00937394 |
| Exchange | .06634 | .00055929 | .00937493 |
| Fixed at 5 | .06525 | .00056170 | .00942016 |
| Fixed at 6 | .06656 | .00055934 | .00937571 |
| Fixed at 7 | .06660 | .00057509 | .00960427 |
| Fixed at 8 | .06676 | .00056535 | .00945874 |

The external support remained active. Mean absolute source transfer at
the imposed shock was .00574445 and signed transfers canceled by pairing.
All schedules shared the same gauge sampling allowance and deadline.
Mechanical work and sensing costs were not equalized. These results
concern a finite externally supported simulation. They cannot establish
autonomous stability, a hidden moving equilibrium or gravitational coupling.

### Verification

* [Review](review-003w.md) and [pre-run lock](receipts/cb-003w/lock.json)
  at `1b4c617cf867d38250ea001d2830e9420d12dbea` with Foundation
  `76e72d8a6d0d240e688a1642cf198a71c2f2f4cf`. Pre-run bundle SHA-256
  `31f21ecbb32dfb6d5a1db6312d7dca14343763c17c28ac508ee4b38bbdc07c06`.
* [Seven Lean exports](ClockPulse.lean) cover trigger timing, prefix
  consistency, exchange and total prescribed storage. They compiled
  with warnings fatal and only standard axioms. [Log](receipts/lean-003w.log).
* All 9,728 live updates and 163,840 gauge sweeps including warmup
  completed. Maximum discrepancies were below 9.98×10⁻¹⁸ for jumps,
  4.49×10⁻¹⁵ for work, 6.67×10⁻¹⁶ for state and 3.42×10⁻¹³ for source.
  [Independent reconstruction](clock_audit.py) checked all 512 branches
  and the 12 adjusted comparisons. [Checks](receipts/check-003w.log).
* [Summary](receipts/cb-003w/summary.json) SHA-256
  `5789f04a713edc4ac3e8c3c782f8d457765a1c437e8d3dd0f2d34b6806976fd8`.
  [Raw manifest](receipts/cb-003w/SHA256SUMS) SHA-256
  `9a409e6acbfdee045d841b426967a6a6d5f7ef05491f927356b8e23d4a17e1c5`.
* [Clean replay](receipts/replay-003w.log) matched the [original run](receipts/run-003w.log)
  byte for byte across all 36 files. Local commit `69504fa01` preserves
  all 32 original archives. The duplicate replay and temporary checkout
  were removed after verification. [Reproduction instructions](README.md#reproduce-cb-003w).
