---
doc_id: foundation-reversible-choice-001
version: 1.0.0
last_updated: 2026-12-17
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-continuous-choice-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, causal intervention, oscillator, first passage, coherence capital]
last_sync: 2026-12-17
sync_notes: Local synthetic development evidence. No registry changes.
---

# What happens when a latch gets a chance to reconsider?

We wanted to know if a system could use its memory of strain to leave a
bad connection and keep a good one. It could change partners. **Remembering
the strain made no improvement over feeling the current strain.** The
latch often abandoned a connection that would have worked.

Every lasting switch went to the easiest partner to move. Each of those
partners would have done worse than staying, even if chosen immediately.
The latch also waited while the unused connections weakened. By the time
it began to let go, the earlier opportunities had disappeared in our
sampled delay tests.

The useful distinction is between remembering an option and keeping it
available. A spring can retain a signal about another contact while the
contact itself loses the strength needed to recover. The next test should
let a weak contact stay active before the first commitment and charge the
system for maintaining it. It must also distinguish a useful partner from
one that simply offers little resistance.

## Technical Details & Receipts

### Test boundary

[Preregistered design](protocol.md) at `a440edc035801998fc247020b10611abe3ab20db`.
[Prior work](PRIOR_ART.md) and [mechanics](../../../Tools/reversible_swivel.py).
R1 independent source review found no blocking defect. The off-panel
checks covered the shared approach, symmetry, radial motion, sham,
independent endpoints and outcome reconstruction. There was no sweep.

One living lattice evolves from its own starting state until first
contact. That contact engages a reversible angular joint. Each pin yields
a local spring reaction. A fading memory of the reaction projected on
deflection competes with instantaneous alignment and a threefold restoring
torque. Initial kinetic excitation, motor law, contact geometry, reaction
sensor and relaxation time are supplied. The new sensor has access to
load that the [previous latch](../continuous-choice/README.md) lacked.

Each of 36 preparations faces all 6 assignments of the same three spring
stiffnesses after engagement. These are 216 dependent cases, including 36
with unchanged pins. Time to initial contact ranged from 3.1 to 6.45,
median 4.225. The fastest tip won every initial contact. Every arm gets
the same mechanical state at that event. The device can turn among the
tips or fail to settle. Only the external evaluator can restore the old
anchor. This is a powered synthetic system. No evidence of biochemical
folding, internal forecasts or general optimality follows.

### Locked outcomes

The [sealed motions](motions.json.gz) precede [forced alternatives](alternatives.json.gz).
A stable tip requires uninterrupted contact through the final 4 time
units. A repair means that the final tip would have yielded the best
available margin if chosen at engagement, on a case the first tip missed.
**Actual recovery** uses the free trajectory, requiring stable contact,
final capital C above its pre-approach, anchor and midpoint values, and
contact diagnostic F above the anchor. The mean is the smallest normalized
margin averaged over all rows, including failures. Higher is better.

| Rule | Stable | Switched | Repaired / 26 | Retained / 24 | Actual recoveries | Mean margin |
|---|---:|---:|---:|---:|---:|---:|
| Keep first contact | 216 | 0 | 0 | 24 | 26 | -0.570055 |
| Turn without reaction | 216 | 0 | 0 | 24 | 26 | -0.570055 |
| Immediate reaction | 196 | 38 | 0 | 2 | 4 | -0.760659 |
| Remembered reaction | 199 | 41 | 0 | 2 | 4 | -0.761027 |
| Erase memory at entry | 199 | 41 | 0 | 2 | 4 | -0.761027 |
| Swap rival traces once | 199 | 41 | 0 | 2 | 4 | -0.761026 |
| Swap rival wires throughout | 214 | 22 | 0 | 6 | 8 | -0.655586 |
| Rotate all wires | 208 | 11 | 0 | 15 | 17 | -0.621649 |
| Matched common shift | 199 | 41 | 0 | 2 | 4 | -0.761027 |
| Frozen strengths after entry | 204 | 16 | 0 | 10 | 0 | -1.045556 |

- **Reversible motion passed.** Memory led to 58 departures, 47 entries
  into a different tip and 41 stable switches. 17 ended without a stable
  seat. No case entered a second distinct replacement during ordinary
  motion. The 199 stable contacts and 41 switches crossed the preset gates.
- **Selection and actual recovery failed.** Of 50 rows with a profitable
  tip at first engagement, 24 already had the best one. Memory kept 2 of
  those, repaired none of the remaining 26, and made all 41 stable switches
  to a lower-scoring tip. Mean regret increased from 0.58138 to 0.64658.
  The anchor sets a zero reference even though it cannot be reselected.
  No stable outcome is credited to an unresolved seat. Its regret uses
  the worst forced tip. Against keeping the first contact, actual margin
  worsened on 58 rows and improved on none. There were 22 lost recoveries
  and no rescues. Overall C at the end averaged 24.96% of initial C
  with memory versus 43.04% when staying.
- **Memory and historical effect failed.** Against immediate force sensing
  there were 3 differences in settlement status and no case with two
  distinct stable winners. The mean margin difference was −0.000367.
  Erasing all entry traces or exchanging only the two rival traces once
  left every final code unchanged. This tests pre-entry history and this
  particular lag. It does not rule out other forms of memory.
- **Rival routing failed the benefit test.** Swapping the rival readouts
  throughout produced 39 distinct stable winners relative to the original
  wiring. The original wiring had worse mean margin and 4 fewer recoveries.
  Equal-size common shifts produced identical events, maximum state gap
  1.51e−14. A drive can steer the device without improving the outcome.
- **Restoration was underpowered by design criteria.** Only 9 changed-load
  rows had stably switched by time 24, below the required 12. None returned
  stably to the initial tip by 48 in either the restored or persistent
  environment. This does not establish irreversibility.
- **Living versus frozen passed** on the specified mean margin and stable
  recovery criteria. Frozen strengths had a higher mean C ratio (45.64%)
  but zero recoveries. That comparison cannot establish a benefit of the
  added memory.
- With no pin reassignment, 6/36 switched, 32/36 were stable and recoveries
  fell from 3 to 0. Across the 180 external changes, 35 switched, 167 were
  stable and recoveries fell from 23 to 4. The failure extends to the
  unperturbed subgroup.
- As a diagnostic using privileged parameters, committing immediately to
  the stiffest tip would pick 42/50 profitable winners, yet increase
  overall regret to 0.71107. The softest would pick 2/50. Neither rule
  knows when to avoid all three. These comparison rules do not run the
  swivel or earn credit for actual recovery.

### After grading, why did switching fail?

Two distinct failures appeared. These are exploratory comparisons.

**Direction.** All 41 stable switches chose the lowest stiffness, below
the incumbent in every case. Of these, 20 gave up a profitable initial
choice. In 12 there was a better profitable option at entry, yet the
chosen destination scored worse than the first contact even under an
immediate forced switch. Avoiding resistance by itself is a poor rule
here. An intervention that merely makes alternatives easier to reach
cannot fix that preference.

**Timing.** The earliest loss of first contact occurred 9.95 units after
entry. Among the 41 stable changes the median first loss was 14.95.
The [delay diagnostic](../../../Tools/swivel_delay.py) takes the fixed
path up to each sampled delay. An evaluator then imposes either of the
other two contacts **immediately**, keeping the entered state otherwise
unchanged. The paired intervention restores only the chosen dormant
link's K to its value at initial engagement. This adds strength externally.
An oracle chooses the better alternative for diagnosis only.

The [original horizon](delay.json.gz) ends at 48 after engagement.
The [equal recovery window](followup.json.gz) ends 48 after each
imposed change. The latter [extends the anchor and incumbent](../../../Tools/swivel_followup.py)
to that same endpoint, with midpoint 24 after the change. Both retain
the original pre-approach C. Each count below is the number of rows
out of 216 with a profitable alternative strictly better than staying.
The two columns for each horizon differ only in the intervention on K.

| Delay | Dormant K left | Original | Restore K | Full window | Full window, restore K |
|---:|---:|---:|---:|---:|---:|
| 0 | 100.00% | 26 | 26 | 26 | 26 |
| 2 | 71.65% | 12 | 35 | 12 | 36 |
| 4 | 51.34% | 0 | 37 | 0 | 40 |
| 8 | 26.36% | 0 | 34 | 0 | 46 |
| 12 | 13.53% | 0 | 30 | 0 | 46 |
| 16 | 6.95% | 0 | 27 | 0 | 43 |
| 24 | 1.83% | 0 | 20 | 0 | 50 |
| 32 | 0.48% | 0 | 10 | 0 | 60 |

At delay 4 the original-window restoration recovered all 26 earlier
opportunities and added 11 others. Leaving the link untouched gave
none. None of the later sampled delays yielded a profitable alternative
even in the full recovery window. We did not test every intermediate
delay. These interventions branch from the fixed history. They cannot
identify the exact deadline on a freely turning trajectory or show that
a device could restore a link without paying for it.

The [continuous-time theorem](laws.md) explains why this is a concern.
A dormant link loses log strength at 1/6 per unit. Even under perfect
alignment its log strength grows more slowly than 1/12. A positive idle
period therefore takes more than twice its duration to undo under this
law. This bound is for a single link. It neither predicts the observed
delay cutoff nor bounds whole-system coherence capital.

### Next discriminating test

Provide a small, measured budget for maintaining alternate contacts
before commitment. Compare preserving their strength with spending the
same budget on the incumbent and with simply delaying engagement. Keep
immediate sensing as a control. Independently test whether a move can
be justified by the expected gain after paying the switch cost. Count
success only on free trajectories with maintenance costs included.

### Checks and reproduction

The [locked summary](results.json) includes all rows and separate fine
outcomes. Two clean runs at the [source lock](source.json) matched byte
for byte. [Independent midpoint replay](../../../Tools/alternate_swivel.py)
using unscaled Bessel functions matched the three primary free endpoints
within 1.43e−13. Halving the step changed no first seat, best action,
or final code in the matched arms. The fine memory arm had 41 stable
changes and 4 recoveries. The strict Foundation check passed on the
lock. The [proof handoff](laws.md) records 8 initial and 9 additional
local Lean theorems with the standard axiom allowlist.

The exploratory diagnostics ran separately after grading and replayed
byte-identically. An initial serialization failure in the equal-window
diagnostic mixed integer time keys with a text key. Changing the outer
time keys to strings fixed output without changing the calculation.
The primary measurements and gates were unchanged.

- Bundle SHA-256 `0d910f60cd1837d945ae2109e2e77fa1e25cd91079efe13c85b0b162a5b73672`
- Motion SHA-256 `1d3aa85fd54043281fe2dcff931c52a4d464651d22c7eacc74c39093be1516c4`
- Result SHA-256 `e5fc3d0f0220c230d6f87c866c0722bec4c607494903e7f8aae63c8ced1b1148`

To generate the original run at the clean source lock use
`python Tools/swivel_study.py run DIR` with a new ignored output path.
At the result commit verify the saved data as follows.

```sh
D=docs/audits/reversible-choice
out=$(mktemp -d .lake/swivel-check.XXXXXXXX)
python Tools/test_swivel.py
python Tools/swivel_study.py check "$D"
(cd "$D" && shasum -a 256 -c ./*.sha256)
python Tools/swivel_delay.py "$D" "$out/delay.json.gz"
cmp "$D/delay.json.gz" "$out/delay.json.gz"
python Tools/swivel_followup.py "$D" "$out/followup.json.gz"
cmp "$D/followup.json.gz" "$out/followup.json.gz"
```
