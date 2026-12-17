---
doc_id: foundation-continuous-choice-001
version: 1.0.0
last_updated: 2026-12-17
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-equal-partners-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, causal intervention, oscillator, first passage, coherence capital]
last_sync: 2026-12-17
sync_notes: Local synthetic mechanism study. No shared registry changes.
---

# Can a moving system compare futures before it commits?

We asked whether a system pulled in several directions can tell which
connection will pay off after it lets go of the old one. We let the
system move on its own. Only after we recorded its decisions did we
try the alternatives from an earlier point.

**The competing pulls steered the decision. The test for foresight failed.**
The first lean usually gave away where the latch would go. It was poor
at telling which of the paths left behind would turn out better. Changing
a signal attached to a losing path rarely changed the choice.

There was a useful surprise. After grading, we found that an outside
observer who knew the mechanics could read how stiff each neighbor was
from the way its pull changed. That helped predict which connection
would end with the most coherence. The stiffest connection often left
less room for further growth or carried a higher mechanical cost. The
latch itself showed no evidence of doing this reconstruction.

The next test should hold the early pull nearly equal and vary the later
cost of switching. Give the latch a reversible way to respond to resistance
and test whether disturbing that response selectively spoils its choices.
A good test would include settings where stiffness alone gives the wrong answer.

## Technical Details & Receipts

### What moved and what was sealed

The [protocol](protocol.md) and [implementation](../../../Tools/free_latch.py)
were locked at `8068c321242a6097df8c7fcdc1577a23c165e615`. The living
six-site oscillator has one evolving state per row, a powered hub and
a designed threefold planar latch. All 8 links adapt under the Bessel
response law in the primary run. There is no internal branching solver,
decision clock, score input or trigger to open. The 3 directions, energy
source and startup conditions are supplied. Differential drive switches off
once fully engaged. This tests a single commitment in a synthetic system.
It cannot establish perpetual exploration, biological folding or planning.

We ran 72 physical settings with 3 cyclic label rotations each. These
are 36 paired changes in pin stiffness before rotation. The two variants
share the same initial state and first derivative. The 216 rows are
dependent designed settings. No population inference is intended.

The [decision archive](decisions.json.gz) was hashed before the evaluator
clamped any direction. From each untreated state at .5 and 1.5 the
[evaluator](../../../Tools/latch_outcomes.py) forces hold or a tip from
that point onward. It saves [continuations](continuations.json.gz) at
24 and 48. Ordering means comparing terminal coherence capital C.
Choice utility is the smallest normalized margin over starting C,
concurrent hold C, own earlier C and hold contact score F. Holding
earns zero. All decisions use the .5 utility table. **Forcing an early
choice and letting the device move freely give different trajectories.**

### Locked results

| Test | Result | Observation |
|---|---|---|
| Autonomous commitment | Pass | 216/216 seated, 72 per direction, no seat lost. With motor inputs disconnected, 0/216 seated. |
| Prediction | Fail | The unchosen pair was ordered correctly in 87/216 then 93/216. The simple average matched both totals. |
| Useful choice | Fail | 60/144 best where an exchange could pay off. Required 70% and a strict regret advantage. |
| Signal routing | Pass | 246/432 winner swaps redirected directly to the other tip. Common shifts changed neither choice nor timing. |
| Unchosen intervention | Fail | 15/432 changed choices against the required 10%. None switched to the perturbed tip. |
| Reversal | Fail | 12/51 correct on both variants when the profitable winner switched. The early read also got 12/51. |
| Realized recovery | Fail | 42/216 both recovered and exchanged. Required at least half. |

All untreated and perturbed rows were pre-opening through 1.5. First
seating ranged from 3.1 to 9.05, median 4.9. Swaps changed 390/648 choices,
with 189 gains and 201 losses under the common early utility. Swapping
the two losing signals never displaced the winner. The unchosen
intervention replaces one signal by the mean of the other two. It can
raise its raw input. Of the 15 changed decisions, 3 gained and 12 lost
utility. The matched common shift is equal in raw input norm and cancels
by construction after centering. It controls for implementation errors.
The tests establish steering by differential signals.

Of 108 labeled pairs the free choice changed in 39. The best action
changed in 51. The changed tip was a winner on one side in 42 of those.
In 30 it was initially passed over on the inferior side. In 15 of those
30 the latch chose it on the side where it became best.

### What an early reading predicted

All 648 terminal pair comparisons and all 216 unchosen comparisons were
resolved at each time. A readout tie earns half credit. Column pairs give
all pairs and unchosen pairs. Each time uses its own continuation labels.

| Reading | .5 all | .5 unchosen | 1.5 all | 1.5 unchosen |
|---|---:|---:|---:|---:|
| Latch direction | 43.1% | 40.3% | 44.9% | 43.1% |
| Running mean | 43.1% | 40.3% | 44.9% | 43.1% |
| Amplified sum | 43.1% | 40.3% | 44.9% | 43.1% |
| Discounted sum | 43.1% | 40.3% | 38.4% | 33.3% |
| Instantaneous pull | 43.1% | 40.3% | 31.9% | 33.3% |
| Tip angle | 43.1% | 40.3% | 31.9% | 33.3% |
| Current coupling | 43.1% | 40.3% | 43.1% | 37.5% |
| Speed (privileged) | 55.6% | 52.8% | 56.5% | 54.2% |
| Lowest resistance (privileged) | 1.4% | 2.8% | 8.8% | 11.1% |

The latch predicted its own eventual choice in 204/216 settings at
each time. Its ordering of eventual C failed both the 70% threshold
and the required advantage over simple readings. The exact
[gap identity](../../../Tools/ResistanceReadout.lean) explains why a
direction can persist. An early lead can amplify under the motor law
even without a sustained advantage in current.

| Choice rule | Best of 144 opportunities | Profitable | Harmful | Mean regret |
|---|---:|---:|---:|---:|
| Living latch | 60 | 138 | 78 | 0.027860 |
| Frozen couplings | 60 | 138 | 78 | 0.029251 |
| Zero initial hub velocity | 60 | 138 | 78 | 0.029251 |
| Amplified sum | 60 | 138 | 78 | 0.029251 |
| Running sum | 93 | 144 | 72 | 0.027547 |
| Discounted sum | 99 | 144 | 72 | 0.028760 |
| Last observed pull | 105 | 144 | 72 | 0.028896 |
| Hold | 0 | 0 | 0 | 0.072054 |

The passive sums and last reading get the untreated stopping time
immediately before onset. The amplified sum matched 201/216 free
choices. The running sum incurred slightly less regret than the latch.
The frozen control scored the same number of optimal choices as the
living system. A gain from changing couplings is unestablished here.

In the actual free motion, all 216 beat the held endpoint in C, yet
only 42 beat the starting C. The mean final/start ratio was 0.5833.
Of 135 exchanges meeting the link and orientation checks, 42 cleared
all recovery margins. The mean absolute difference between free C and
C after forcing the same action at .5 was 0.1744. The 138 profitable
early forced choices in the table therefore cannot be counted as 138
realized recoveries. Holding leaves several links to decay, so beating
hold alone is a weak criterion.

### Exploratory checks after grading

**Numerical sensitivity.** The independent midpoint implementation
matched untreated and forced final states within 2.21e−13. Halving the
step changed no primary fork profitability sign or best action. It
changed the *free* decision on rows 24, 79 and 138 (zero-based). These
are rotations of family A, b = 3.6, seed = 1.6, third pin = .42. At
the finer step the middle-speed tip wins instead of the fastest.
[Half step](halfstep.json.gz), quarter step and adaptive DOP853 agree on
all 216 free choices, giving **63/144** best, with 42 realized successes
on the adaptive check. The quarter-step check runs to time 12 and
requires sustained seating through that time. DOP853 samples through 48.
The [sensitivity check](../../../Tools/check_free_choices.py) found
243/432 direct redirections, 12/432 changes under unchosen intervention
(all 12 lost utility) and 15/51 correct reversals at quarter step.
None of these changes would reverse the conclusions. The
[diagnostic data](detail.json.gz) retain both results.

**What was present in the signals?** The preregistered low-resistance
rule was almost perfectly reversed for terminal C. This motivated a
post hoc diagnostic. The [outside observer](../../../Tools/read_latch_currents.py)
sees the three **uncentered**, noiseless current histories up to each
landmark, the known common strength b, starting seed, startup state and
equations. The latch receives only the centered drive in its movement
equation. We have not established identifiability from that reduced signal.

Before opening, h = 0 and g = .04. Recover sin z from S / (b log I₀(K)),
using the known K dynamics driven by this ratio. Integrate the hub and
braces with those reconstructed angles on the principal arc. Let A be
the integral of contact and brace torque before the pin correction and
B the integral of sin z. For constant speed v and pin p, z = v(A − p B).
Using the halfway and final readings of each past window identifies v
and p when the determinant is nonzero. The observer interpolates only
within the recorded prefix. No future continuations enter this inversion.

- Both windows recovered the order of all 3 pins in 216/216 rows, also
  at half step. Maximum pin errors were below .02832 and .00940 at the locked
  resolution. They fell below .00732 and .00233 at half step.
  The minimum absolute determinants were .0001258 and .01161 at the
  original step. The early inversion can amplify noise.
- Ranking by **higher** inferred resistance ordered terminal C correctly
  on 639/648 and 591/648 pairs. On the unchosen pair the counts were
  210/216 and 192/216. The direction of this rule was chosen after
  looking at the panel. The [readings](resistance.json.gz) show an
  available cue. There is no held-out test or evidence the latch
  reconstructs these parameters internally.
- The stiffest rule only got **15/144** best actions by minimum margin.
  Even selecting the highest terminal C with hindsight got 15/144.
  Among the 144 opportunities, 24 such highest-C picks failed the F
  hurdle. At the best utility action the binding comparison was C against
  start in 6 cases, C against own earlier value in 78 and F against hold
  in 60. These counts follow from taking the minimum of the
  [four margins](../../../Tools/partner_physics.py) on the .5 continuations.
- For example, in archived row 4, the stiffest tip reached 1.438 times
  starting C. Its F margin was only .0461. The middle-speed tip reached
  1.353 times starting C with an F margin of .0903. Both cleared every
  hurdle. The second choice retained a larger worst-case margin across
  the four criteria. F is a contact diagnostic, not a full accounting
  of the powered system's energy.

A sharp follow-up would vary support and contact cost independently
on new settings where the initial pull agrees. Keep the same observation
access for a reversible physical response and its simple controls. Test
whether disrupting only the part that carries load history impairs
selection of higher-margin routes, including cases where stiffness
and eventual benefit disagree. Recheck realized recovery separately.

### Reproduction and local proofs

[Source manifest](source.json) and [all gates and scores](results.json).
Two clean runs at the source lock were byte-identical. The decisions
preceded grading on each run. Both exploratory checks replayed
byte-identically in separate output files. The [proof handoff](laws.md)
records 10 preregistered and 3 exploratory local Lean theorems with
warnings as errors and the standard axiom allowlist. The Foundation
strict program check passed at the lock. Shared registry unchanged.

- Bundle SHA-256 `fdc75696150aa6b1a816e198f4c0448d68457440cb0d4ae79947f9ac54985fe8`
- Sealed decisions SHA-256 `cb38ed2586a1cb098cec626c8b6deaa4d911fb0ba0e1c4e30bf0b0c553091bd0`
- Result SHA-256 `5dce9cd72cd925ce457e8d5e09ddfccb10279a2696577c147f1ab47258976df0`

For the primary experiment use `python Tools/latch_trial.py run DIR`
from the clean source lock with a new path in an ignored directory.
At the result commit the following commands verify the archived data
and reproduce the two exploratory checks into fresh files.

```sh
D=docs/audits/continuous-choice
out=$(mktemp -d .lake/choice-check.XXXXXXXX)
python Tools/test_free_latch.py
python Tools/latch_trial.py check "$D"
(cd "$D" && shasum -a 256 -c ./*.sha256)
python Tools/check_free_choices.py "$D" "$out/detail.json.gz"
python Tools/read_latch_currents.py "$D" "$out/resistance.json.gz"
cmp "$D/detail.json.gz" "$out/detail.json.gz"
cmp "$D/resistance.json.gz" "$out/resistance.json.gz"
```
