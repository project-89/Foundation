---
doc_id: foundation-reversible-choice-laws-001
version: 1.0.0
last_updated: 2026-12-17
status: verified-local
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
sync_notes: Standalone proof handoff. No registry change.
---

# What a spring can remember

A sustained push can leave a trace that grows, persists briefly after
release and fades on its own. We proved that behavior for a simple
memory responding to a load. We also proved when exchanging the memories
of competing partners is enough to reverse the turning force.

A reversal of force might be too small or brief to change a connection.
Even changing a connection could hurt. Those questions belong to the
separate motion test.

## Technical Details & Receipts

### Local Mode B handoff

[ReversibleResistance.lean](../../../Tools/ReversibleResistance.lean)
at `a440edc035801998fc247020b10611abe3ab20db`, local Foundation branch
`exp/rung31-multiscale-protein-folding`, namespace `ReversibleResistance`.
This is an isolated draft for overlap review. Shared source and registry
remain unchanged.

- `load_range` bounds the bearing reaction times deflection between zero
  and the spring stiffness for a nonnegative pin and bounded projection.
- `port_balance` under τ v = L − m gives L v = m v + τ v². With positive
  relaxation time the difference is strictly positive iff the rate is
  nonzero. Storage is m²/2 in this scalar port.
- `held_balance` gives the analogous exact finite storage and loss identity
  for retention ρ in [0,1]. The extra loss is (1 − ρ²)(L − m)²/2.
- `memory_range`, `held_response` and `reversible_pulse` give invariant
  bounds, the closed form under constant input, and crossing followed by
  recovery for sufficiently long excitation and release when 0 ≤ ρ < 1.
  They extend the earlier [history bounds](../continuous-choice/laws.md)
  with storage and reversal under a pulse.
- `swap_effect` gives the instantaneous torque change 2(j − k)(a − b)
  for exchange of two traces a,b on projections j,k. `swap_reverses`
  characterizes reversal for positive original torque. The state, other
  drives and projections must remain fixed for this comparison.

The held-input recurrence idealizes a constant load during a step.
The simulator uses simultaneous explicit midpoint with varying load.
The proofs neither verify that integrator nor supply bounds on numerical
error. The filter identity does not certify passivity of the powered
motor, optimal decision making or biological behavior.

### Verification

`lake env lean -DwarningAsError=true Tools/ReversibleResistance.lean`
passed. All 8 [axiom reports](axioms.txt) contain only `propext`,
`Classical.choice` and `Quot.sound`.

- Source SHA-256 `61985ebb4254ce86c0011dff19ca8a28f4f2560a39ff74644de2e718b8ba338c`
- Output SHA-256 `55f92af7d4cee2b3024f643bd421fefaad2f02d622aaacad182c8c0fbc44ea4b`


### Additional mathematics after the delay diagnostic

[InactiveLinkBudget.lean](../../../Tools/InactiveLinkBudget.lean) invokes
[SettledLattice.R0_lt_half](../../../Foundation/Rung0_Substrate/SettledLattice.lean#L268)
for the actual Bessel response. This is a supplemental result outside
the experiment lock. It reuses the substrate `clrDrift` at rate 1/2
and coordination 6.

For positive K, alignment c ≤ 1 and R₀(K) = I₁(K)/I₀(K), the bound
R₀(K) < K/2 implies

```text
K̇ = (c R₀(K) − K/3) / 2
c = 0     ⇒ K̇ = −K/6
c ≤ 1     ⇒ K̇ < K/12.
```

The log-slope mean value theorem on each window gives the cumulative
bound K(T) ≤ K(0) exp(−a/6 + b/12) for idle duration a followed by
at most b active time. For a > 0 and T − a ≤ 2a the final link is
strictly weaker than it started, including equality in the duration
constraint. The link must be positive and continuous on each closed
window and obey the dynamics on each interior. The alignment can
change during the second window. An external jump that replenishes
K breaks the hypotheses. The bound cannot be transferred directly
to total C, the numerical stepper or a decision score.

`lake env lean -DwarningAsError=true Tools/InactiveLinkBudget.lean`
passed. All 9 [additional reports](budget-axioms.txt) use the same allowlist.

- Source SHA-256 `55991ef2f838a2b286eb005ebc458dd16812dc33415dd757852bd820048bf711`
- Output SHA-256 `bfd4d0eb67ac912039892db4b54476c1c4cc10e40fa34324248f66e9625fcc26`
