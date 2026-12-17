---
doc_id: foundation-reversible-choice-protocol-001
version: 1.0.0
last_updated: 2026-12-17
status: preregistered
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
sync_notes: Synthetic follow-up only. No shared registry changes.
---

# Does remembering spring resistance help a latch change its mind?

A fast partner can win early and prove expensive later. We will let the
latch settle on its own, then give it another chance to turn. We ask
whether the history of resistance helps it leave a poor connection,
protect a good one, and regain more than the change cost. A comparison
with immediate sensing tests whether memory helps at all.

## Technical Details & Receipts

### Scope and preparation

Local toy follow-up to [continuous choice](../continuous-choice/README.md).
See the [prior art](PRIOR_ART.md). All arms have one specified setting
and zero selection or tuning. The prior panel suggested resistance and
the choice of sign. No claim of discovery of the motor, chemistry,
planning, perpetual search or population inference. The new load
sensor is deliberately stronger than the earlier centered current.
Artificial tests exercise only consistency before lock.

The [panel](../../../Tools/swivel_study.py) has 36 initial preparations
in product order. b ∈ (3.05, 3.75, 4.45), seed ∈ (1.22, 1.48, 1.78)
and speed triples (.55,.91,1.32), (1.30,.68,.96), (.84,1.24,.63),
(.97,1.08,1.17). Pins are the 6 lexicographic permutations of
(.018,.115,.40). Preparation j uses permutation j mod 6, starting at
zero. Use [the original warm start and approach](../continuous-choice/protocol.md)
with the new load traces recorded from zero. Take the entire first
state with any dᵢ ≥ .90. A missed entry by 48 invalidates the preparation
test. Retain the failure. Do not silently exclude or replace a row.

Run **all six** pin assignments from each entry. Only stiffness can
change. The 216 rows share 36 initial histories. One assignment per
history leaves the surroundings unchanged. The 180 changes are
externally imposed load challenges and may do work on the device.
Never pass the old or new ranks to the motor. All arms share the same
contact, position, motion and living bonds at their start. Controlled
interventions below may change only the specified readout or trace.
No future integrator or scoring function participates in commitment.

### Reversible motion

In the [mechanism](../../../Tools/reversible_swivel.py), continue the
original local phase equations and all 8 CliffordCLR strengths. On
first seating engage a rotary joint with the hub remaining open. The
joint can lose all tip contact and seat another tip or return. The
original anchor cannot relatch in this variant. Half-turn crossings or
loose seats alone are insufficient evidence of a change of partner.

```text
dᵢ = r cos(θ−αᵢ), αᵢ=2πi/3, jᵢ=sin(αᵢ−θ)
sᵢ=sin zᵢ, spring torque magnitude with sign = pᵢ sᵢ
Lᵢ=(pᵢ sᵢ)sᵢ,   2 ṁᵢ=Lᵢ−mᵢ,    ṙ=1−r
θ̇=Σ jᵢ(sᵢ−2 readᵢ) − sin(3θ)/3
ḋᵢ=(1−r)dᵢ/r + r jᵢ θ̇
```

The motor sees deflection and local reaction. The environment computes
the reaction using p. This could reveal stiffness if deflection is known.
The lag is a linear relaxation of that projected reaction. The threefold
restoring potential (1−cos 3θ)/9 has unit local curvature. Mobility,
load gain 2 and time constant 2 are design assumptions. No claim of
passivity for the active device. The [local proofs](../../../Tools/ReversibleResistance.lean)
cover storage at the filter port, memory under held input and torque
changes at a fixed state. They do not certify this numerical integrator.

- **memory** reads m. **instant** reads L. **none** reads zero while
  retaining deflection and the same angular mobility. **fixed** keeps
  the initial orientation, with living links and phases. **frozen** uses
  memory but fixes all couplings only after entry.
- **erase** clears m once on entry. **pulse** swaps the two then-unchosen
  traces once, without changing current forces. **swap** exchanges those
  two readout wires continuously, leaving the stored traces on their
  physical springs. **rotate** shifts every readout cyclically by one.
  **sham** adds the root mean square of the swap difference to every
  readout. This matches the raw vector perturbation norm at a given
  state and has zero projection on the tangent.
- **restore** follows memory for 24 time units after first seating, then
  restores the preparation's pins. It is a separate response challenge.
  Compare against spontaneous returns on the matched unchanged path.
  No endpoint utility comparison across different environments.

### Grading and gates

Simultaneous explicit midpoint, dt=.025, 48 time units **after** each
first entry. All arms have equal step counts. Save sampled states and
every observed change of seat, including loss of contact. The finer run
halves the step for preparation and for memory, instant, none, fixed,
pulse, swap and restore. Hash both sets of motions before scoring.
Keep every raw run, report numerical flips and retain the locked verdict.
Replay all three core endpoints with independent unscaled Bessel functions
at primary resolution. Require max absolute error ≤1e−6. Check the sham
history and exact equality of its event log to memory. Compare two
clean runs byte for byte.

The [grader](../../../Tools/swivel_results.py) calls a final seat stable
only with dᵢ ≥ .90 throughout the last 4 units on the sampled grid.
A different stable tip is a switch. Count transient changes separately.
At entry, the outside evaluator clamps a copy to the old anchor or
each tip and evolves everything else under the same living law for 48.
These artificial interventions can jump directly to a different contact.
Holding the original anchor is a reference only. The fixed incumbent
must match its own forced value within 1e−7.

Use the [earlier minimum margin](../continuous-choice/protocol.md) on
both forced and free paths. C must beat pre-approach C₀, final anchor
C and own C at 24, normalized by C₀. Contact diagnostic F must beat
the anchor at 48 on the earlier fixed F scale. Anchor utility is zero.
For an actual recovery require all normalized margins >1e−9 and a stable
seat. Report mean actual minimum margin across **all** rows. Compare
winners separately on the common forced table. A missed final seat earns
no repair and is charged the worst tip value for regret. Report simple
privileged rules using the lowest or highest pin and highest speed.
Report the unchanged subset separately. No timing of future events,
reference scores or counterfactual rotations enter the dynamics.

Score each gate separately. A realized win requires **both** strictly
more stable recoveries and mean actual margin greater by >1e−6.

- Reversible behavior requires ≥10% final switches and ≥90% stable.
- Better selection requires ≥12 profitable missed opportunities and
  ≥12 originally optimal cases, repair of ≥25% of the former, retention
  of ≥80% of the latter, and >10% reduction in all-row mean regret
  vs staying with the incumbent (strict slack 1e−9). A repair requires
  the best action within 1e−9 on a row where any action beats zero
  by >1e−9 and the initial seat missed the best by >1e−9.
- Actual recovery requires a realized win over fixed. Memory benefit
  requires realized wins over immediate sensing **and** no reaction
  signal. Living benefit separately requires a realized win over frozen.
- Historical effect requires different stable tips from pulse in ≥5%
  of all rows. Rival routing requires ≥5% different stable tips from
  swap and a realized win over swap.
- Reversal requires ≥12 changed-load rows stably on another tip at 24.
  At least half must return stably to their first seat after restoration,
  with strictly more returns than under persistent loading.

There is no omnibus promotion. A switch without a better outcome is
steering. Historical dependence can also be harmful. External load
changes and active motor work preclude interpreting a positive score
as a closed-system energy gain.
