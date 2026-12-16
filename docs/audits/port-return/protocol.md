---
doc_id: foundation-port-return-protocol-001
version: 1.0.0
last_updated: 2026-12-16
status: preregistered
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-prospective-dynamics-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, remote response, elasticity, protein refinement]
last_sync: 2026-12-16
sync_notes: Local numerical development study. No registry changes.
---

# Can a brief nudge reveal which support will give way?

A strong contact can sit on a flexible support. We will keep the nearby contacts
the same and exchange only the distant supports. We ask whether the returning
motion reveals which side will yield more under a separate sustained load.
A simple elastic calculation might do just as well.

We will also ask whether moving the more flexible part of a displaced protein
helps the structure settle. Predicting flexibility, choosing lower energy and
moving toward the measured shape each have their own test. Failure at any
stage remains visible. The experiment supplies the nudge and the alternatives.

## Technical Details & Receipts

### Scope and shared physics

Exploratory numerical test of [the proposed mechanism](../prospective-dynamics/README.md).
No fitting, development runs, threshold search, learning, native contacts or
reference-based decisions. All rules get identical alternatives and terminal
rollouts. No rule sees those outcomes in choosing. Cheaper controls receive
the same input and need no extra simulation. No runtime advantage is claimed.
No independent population inference, significance tests or new Lean claims.

[Simulator](../../../Tools/port_lattice.py) with lifted U(1) phase x and
reciprocal bond K uses synchronous explicit steps from a common old state.
The pin is an external potential. Edge weight w is fixed geometric multiplicity.

```text
Δx_i = .1 [ Σ_j w_ij K_ij sin(x_j−x_i) − pin_i sin(x_i) + drive_i ]
ΔK_ij = .1 · .25 [ cos(x_j−x_i) I₁(K_ij)/I₀(K_ij) − K_ij/3 ]
```

No clipping. Start aligned. Kick one port per copy to .25 rad at t=0. Read
only the kicked site's phase for 200 updates. Compare two copies A and B via
an engineered local accumulator z initially 0. For n=0..200 add
`.1 (x_A(n)−x_B(n)) cos z` using the old z. Positive selects A, the predicted
softer site, which is equivalent to protecting B in a binary choice. This
accumulator reads adjacent inputs. It does not affect lattice evolution.
The independent target starts over at rest with living K, a persistent +.18
port torque for 400 steps, and grades higher mean port angle over the last
80 steps divided by .18 as greater compliance. Report peak excursion.
This is finite-time angular response, not equilibrium compliance.

Controls use the same selector with K frozen at its initial value, or driven
by the unperturbed trajectory (alignment 1, open loop), or with phases beyond
one hop clamped to zero after each step. Reverse both input wires as a sign
control. Compare first-step response, lower initial diagonal stiffness and a
strong full-network static control, the larger port diagonal of the inverse
pinned weighted Laplacian at initial K. The latter knows the full graph.
For all games treat absolute differences ≤1e−10 as ties, score them half,
and split tied choices uniformly. Regret is best utility minus selected
utility. All strict regret comparisons require more than 1e−10 advantage.

### Small fork

Two separate length-d chains. d=1..4, first K=2.4 or 1.6 respectively, all
others 2, unit weights. Only the remote endpoints are pinned. Swap .125 vs 2,
.75 vs 1.25 or .97 vs 1.03 across the chains. Reflect port order too as a
validation only. Count 12 paired contrasts (24 worlds) with no replicate
interpretation. Compare loaded preferences within each pair.

For matched initial states the remote pin changes an on-site map. The
earliest possible port split is 2d+1 updates. This follows by dependency
propagation on these particular chains. Check the exact timing numerically
at threshold 1e−12 and report cancellations. The separate one-way control
initially nudges only the remote site (earliest arrival d). The draft
`RemoteReturn.lean` at `6008b0756` treats localized changes in linear maps.
We use its timing question without importing a nonlinear guarantee.

Swap only the accumulator inputs with the paired world's from step 2d+1 on.
Sham swaps just the earlier identical prefix. Cut replaces the suffix with
identical inputs on both channels. All physical outcomes remain fixed.
**Return-use gate** requires all 4 wide (.125,2) contrasts to reverse the
loaded winner, living and sham right on all 8 worlds, swap wrong on all 8,
cut at chance and all load excursions below π. The wider grid deliberately
includes cases where local strength may suffice. **Living edge** requires
strictly lower mean regret than each of frozen, open loop and full static
elasticity over all 24 worlds. External exchange of signals tests the installed
selector, with no claim of spontaneous planning. A correct returning signal
can be entirely ordinary elastic transmission.

### Blind transfer to the existing development panel

Run this separate diagnostic regardless of fork results. Use all 144
[anonymous inputs](../water-response/inputs.json.gz) from 1VII, 1CRN and
1PGB, previously examined native-derived perturbations. Each target has
24 near and 24 far. No tuning or generalization claim. Panels were built
using references. Neither native coordinates nor labels enter prediction.

[Mechanical alternatives](../../../Tools/port_moves.cpp) reuse the full
exchange, flexible H-bond, live water and living side-chain model at start
index 0. After 4 shared packing sweeps, try ±0.5° turns at every eligible
width-4 crankshaft with the inherited angular and .4 Å motion checks.
Keep the lowest instantaneous search cost then the lowest disjoint second
window. Stable ties follow enumeration. No favorable-pair filtering. Each
center residue is a port. Use a Cα graph of the **original candidate**.
Adjacent weight .4, skip sequence separation 2, and for separation ≥3
weight .15 times clip((8−distance in Å)/4,0,1). Use K=2 and pin=.125
everywhere. These are modeling assumptions. The pulse estimates where
to yield, and the earlier mechanical scan supplies direction. Test the same
finite loading target. Measure spatial spread at the last pulse sample by
`(Σx²)²/Σx⁴` and fraction of squared amplitude outside the closed one-hop
neighborhood. Neither measures a separate autonomous oscillator.

Commit choices to disk before computing loaded trials or continuations.
For each candidate run both turns plus a hold at the first opportunity.
Permit an uphill first step. Complete the same 32 total packing sweeps,
with 3 remaining ordinary block opportunities for each. The inherited
optimizer is sequential and makes global choices. It is an outside assay
and does not obey the pulse timing assumption. Primary mechanical score
uses the shared starting offset plus final search cost less coupling lag,
as in [water response](../water-response/README.md). Compare only within
candidate. Hold gets the same continuation. Record group contacts ≥.5
at the fork, after each window and at termination. Report lost, new, lost
with a new partner on a common endpoint, and lost then restored contacts.
These descriptive threshold crossings imply neither a reaction nor escape
from a certified local minimum.

Seal all endpoint scores, coordinates and contact histories before opening
labels and measured PDBs. Use properly aligned Cα RMSD, also after rescaling
to reference radius. Report both bands, each target and all inputs. Score
the two choices separately from hold. Treat ties by the above common rule.

- **Panel load** requires >72/144 correct and lower mean load regret than
  both local stiffness and one-hop clamp.
- **Panel energy** requires >72/144 correct and lower delayed energy regret
  than both local stiffness and immediate greedy choice.
- **Panel feedback** requires lower regret than frozen, open loop and static
  elasticity on both load and delayed energy.
- **Structural restoration** requires lower mean final RMSD than the start
  and hold on every near target, and lower regret than greedy, local,
  frozen and clamped on both raw and normalized RMSD on each near target.

Later reversals of immediate and local ordering are descriptive subsets
only. Target-specific measurements share backbones and are not independent
replicates. Mechanical energy descent cannot stand in for structural improvement.

### Verification

[Driver](../../../Tools/port_study.py) requires clean Git entry and exit,
pins anonymous and grading inputs separately and records source digests.
Save compressed, checksummed predictions before outcomes. Recompute gates
from raw rows. Independently reconstruct the toy dynamics, dose, timing,
shams and selectors. Verify panel timing, anchors, contact snapshots,
energy accounting and proper rotation fits. Repeat from the same clean
commit to an independent directory and require byte-identical outputs.
Retain failures and nulls. No automatic extension of gates.

### Pre-run review

One read-only scientific review found no decision-changing defect in the
locality test, matched physical trials or blinding. The reviewer flagged that
swapping identical-prefix inputs reproduces the opposite world's choice by
construction. The independent evidence is the relationship to withheld
outcomes. The final source adds dependency digests and contact snapshot
checks. The compiler, library entry point, synthetic tie and regret arithmetic
and zero-input selector were checked before the run.
