---
doc_id: foundation-continuous-choice-protocol-001
version: 1.0.0
last_updated: 2026-12-17
status: preregistered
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
sync_notes: Local synthetic mechanism test. No registry change.
---

# Does a moving latch carry information about the paths it leaves open?

A latch can turn toward whichever neighbor pulls hardest. We want to know
whether its movement also tells us what would happen if it turned toward
the others. We will watch it move on its own, briefly alter specific incoming
signals, and only afterward test the alternatives from the same earlier state.

Ordinary filtering can steer motion. Evidence for something more requires
useful information about the paths left behind, including cases where a
change behind a neighbor changes which choice pays off.

## Technical Details & Receipts

### Scope and custody

The [earlier model](../equal-partners/README.md) computed explicit alternative
trajectories to decide. Here only the evaluator does so after sealing.
The [autonomous mechanism](../../../Tools/free_latch.py) receives no menu,
target, simulation horizon, future scores, previous test labels, selector,
branch index or imposed release. It has a **designed threefold geometry**,
an active motor, common initial kinetic excitation and physical parameters.
It has one ongoing state per world. Its field never calls the evaluator.
The threefold geometry is prior structure. There is no claim of discovering
the space of actions, perpetual exploration, goal-conditioned planning,
biochemical fidelity or general optimality. No neural nets or trained rules.

This is a synthetic development panel. Every arm uses one predeclared
setting without tuning. The earlier studies informed the question and
geometry. Only off-panel checks on artificial fixtures precede the lock.
Retain every failure, no exclusions, no population inference. The paired
rotations are label checks, not additional independent physical settings.

### Mechanics

The [six-site structural graph](../partner-choice/protocol.md) retains its
anchor, latch, hub and three tips, including dormant edges. Replace the
externally imposed latch angle and tip mask by a planar displacement.
The three dᵢ are its projections at 120°, with zero sum. A radial change
turns the latch. An internal Rayleigh term powers hub fluctuations. There
is no oscillator phase used as a signal to start or stop selection.

```text
s(a) = u²(3−2u), u = clip((a−.50)/.40,0,1)
r² = 2 Σ dᵢ² / 3,  h = s(r),  gᵢ = .04(1−h) + s(dᵢ)
c = (1−h, h sin y, gᵢ sin zᵢ, cos(y−zᵢ)),   λ = (1,.8,b,b,b,4/3,4/3,4/3)
L(k) = log I₀(k),  Sᵢ = b L(Kᵢ) sin zᵢ,   Jᵢ = (4/3)L(Dᵢ) sin(y−zᵢ)
K̇ₑ = .5(cₑ I₁(Kₑ)/I₀(Kₑ) − Kₑ/3) on all eight links
ẏ = w,   ẇ = .8 h L(Khub) cos y − Σ Jᵢ + (.25−2w²)w
żᵢ = vᵢ (b gᵢ L(Kᵢ) cos zᵢ + Jᵢ − pᵢ sin zᵢ)
ḋᵢ = (1−2.4r²)dᵢ + 1.4(2dᵢ²−r²) + .60(1−h)(Sᵢ−mean S)
```

Subtract the mean motor rate for numerical zero-sum preservation. The
threefold angular term is the projection of the conjugate-square of the
planar displacement. Linear instability can amplify tiny differential
currents. The finite radial equilibria can act as detents. This active
normal form is a design assumption. It is not a derivation from the
mother primitive or an energy-ascent guarantee. Once seated the drive
turns off. This trial tests precommitment competition.

Initialize d,y,z=0, w=.60, old and brace D strengths at 2.2, hub and tip
strengths at seed. Common b ∈ {2.9,3.6,4.3}, seed ∈ {1.2,1.6,2.0}.
Every pairing below has the same initial state and first derivative.
Change only the third pin between variants. Cycle all labels through
three rotations. Shuffle all 216 rows with PCG64 seed 314159.

```text
                   speeds v              common pins     third pin
A                  .75,1.05,1.4          .02,.07         .01 or .42
B                  1.15,1.15,1.15        .035,.12        .008 or .40
C                  .48,.92,1.22          .12,.06         .02 or .33
D                  .95,1.35,1.10         .025,.18        .015 or .28
```

Use explicit midpoint dt=.05 to absolute time 48. An observer records
the first r>.50 (onset) and first dᵢ≥.90 (seating), with noncrossers
labeled hold at the end. No event code writes into the state. Track any
subsequent loss of seating. At r≤1.0001 two tips cannot both seat.
Retain all early samples through 2 and every integer frame thereafter.

### Controls and interventions

- Untreated living motion is primary. Also run frozen K, zero initial
  hub velocity and disconnected motor inputs (S=0). Weak contact torque
  remains in the quiet condition.
- For every i in advance and only in the laboratory window [.5,1.5),
  (a) replace Sᵢ at the motor by the mean of the other two currents,
  (b) add that same increment divided by √3 to every input, a common
  shift matched in raw Euclidean perturbation norm at the same state,
  and (c) swap Sᵢ and Sᵢ₊₁ with cyclic indexing. Never reroute actual
  spring forces or tip labels. Replacement removes a differential cue.
  It can **increase** raw input. Match size before centering, not after.
- Define unchosen relative to untreated seating only, after all treatments
  are run. Retain every trial. Report any change, timing change, changes
  toward the targeted tip, and gains or losses in fixed reference utility.
  These last comparisons concern changed actions at the common landmark,
  not physical returns along a newly modified trajectory.
- Compare accumulated latch d with current S, tip motion, current tip K,
  mean centered S, exponentially discounted and amplified centered S
  (unit rate), true speed and inverse pin order. The parameter controls
  have privileged information. Also record last signal, unweighted,
  exponentially discounted and amplified sums from the untreated path
  through the last frame before onset, labeling non-openers hold.
  These controls receive the system's stopping time and cannot establish
  their own autonomous timing. No learned sign, weights or readout.

### Independent grading after the seal

At .5 (primary) and 1.5 (replication) take the untreated state. As an
observer, clamp d to zero or to each of the three unit orientations
(1,−.5,−.5) and rotations. Advance every other variable under the same law
to 24 and 48. These are interventions from a common state, not a replay
of the free motion. The latch activation can affect energy. Compare
realized unforced returns with these forced alternatives separately.

Use the canonical C with phases (0, πh, π/2+y, π/2+zᵢ) and the same
λK undirected structural graph and dials as before. F is the contact
diagnostic Σλ(c L(K)−K²/6)−.65 sin²(πh)−Σpᵢ(1−cos zᵢ).
It omits active power and kinetic terms. Neither C nor F must ascend.
Keep [prior minimum-margin utility](../partner-choice/protocol.md)
at 48 with initial pre-motion C and the fixed prior F scale. Positive
requires C above initial, concurrent hold and own 24, plus F above hold.
Hold gets zero by definition. Count ties within 1e−9 as correct for
utility. For directional shortcuts use first-index tie breaking.
Measure pre-onset C ordering on all three candidate pairs and separately
the two tips left unchosen by the untreated motion. Unresolved reads earn
half credit, terminal ties are counted in coverage and omitted from
accuracy. Report both landmark results. All choice and regret comparisons,
including shortcuts observed at 1.5 and onset, use the **same** outcomes
from time .5. The later readings can exploit the additional free motion.
Only the signal-ordering tests use separate snapshot-specific C labels. A perfect rule for deciding
when to hold is not evidence of ranking later consequences.

### Preregistered gates

Score independently. No aggregate promotion for passing a subset.

- Autonomy requires ≥80% seated, no losses of seating, no untreated onset
  through 1.5 and zero disconnected choices.
- Prediction at **both** landmarks requires ≥80% unchosen-pair coverage,
  no onset by that landmark, ≥70% accuracy for d on each ordering task
  and >2 percentage points over every simple readout on each task.
- Choice needs ≥10% with a profitable option, ≥70% best when profitable
  and strictly lower regret (by >1e−9) than hold, frozen K, all four
  onset-matched controls and all simple landmark choices at 1.5.
- Wiring requires ≥216 swaps involving the untreated winner, ≥50% direct
  redirections among them, no treated onset by 1.5 and no sham identity
  or timing changes. The separate unchosen perturbation gate requires
  ≥10% changed choices when removing an unchosen differential cue and
  zero unchosen sham changes.
- Reversal requires ≥12 paired settings switching between profitable
  partners, ≥70% correct on both sides by the latch and by the 1.5
  readout. Report the subset where the changed pin belongs to a tip
  originally passed over and now best.
- Realized recovery requires ≥50% of all worlds to have a positive
  realized margin and physical exchange. Check old K<.55, seated tip
  sin z>2/3 and selected K above its earlier sampled minimum by >1e−9.

Compare the free and clamped endpoints with an independent midpoint
implementation. Halve the step on the untreated path and primary forks.
Verify all reported totals from the sealed data and compare two clean
runs byte for byte. [Local Lean laws](../../../Tools/EndogenousChoice.lean)
govern recurrences under their stated premises. They do not certify the
simulator or imply planning.

### Review before the lock

R1 identified unequal reference times in the comparison of decision regret.
All rules now use the .5 outcome table for that comparison. R2 verified
the correction in the protocol and implementation. No panel runs preceded
the lock.
