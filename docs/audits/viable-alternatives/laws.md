---
doc_id: foundation-viable-alternatives-laws-001
version: 1.0.0
last_updated: 2026-12-17
status: verified-local
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-reversible-choice-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, storage, allocation, oscillator, coherence capital]
last_sync: 2026-12-17
sync_notes: Local Mode B draft only. Shared registry unchanged.
---

# How much does it cost to keep a connection available?

The question was whether bursts of power could maintain a dormant
connection more cheaply than steady support. We proved the least
amount needed to keep a connection from ever falling below its starting
strength. A steady replacement of what leaks away reaches that limit.

When the aim is to protect the weakest retained fraction across two
unused connections, dividing constant power according to their initial
storage is optimal. Whether either connection is worth saving is a
separate question for the experiment.

## Technical Details & Receipts

### Local proof handoff

[StandbyPower.lean](../../../Tools/StandbyPower.lean) at
`835736753ca82e52486a81a1afc78583dc621313`, namespace `StandbyPower`, local Foundation
branch `exp/rung31-multiscale-protein-folding`. The port adds 3P/(bK)
to `Foundation.Rung0.clrDrift` at rate 1/2 and coordination 6. The
quadratic coupling term in [CLR](../../../Foundation/Rung0_Substrate/CLR.lean)
motivates the choice of storage E = bK²/6. This definition does not
specify the conversion price for whole-system outcomes.

- `storage_deriv` verifies the powered storage law for b, K > 0.
  `idle_deriv` specializes it to E′ = P − E/3 at zero alignment.
- `floor_cost` bounds the total draw W(D) − W(0) below by
  E(D) − E(0) + D f/3 when E(t) ≥ f on the entire interval, with
  continuous E and W obeying the storage and draw laws on its interior.
  `maintain_cost` takes f = E(0). `maintain_attained` constructs constant
  strength and a linear draw at exactly that price.
- `idle_endpoint` gives E(D) = 3P + (E(0) − 3P) exp(−D/3) at constant
  power P. `fractional` specializes to P = λ E(0)/3. Thus the storage
  fraction retained is λ + (1 − λ) exp(−D/3). The strength fraction
  is its square root.
- `optimal_split` gives the largest possible smaller **fraction** of
  initial storage retained at a common deadline among two positive
  initial stores under constant funding. At least one channel can
  receive no more than its proportional share. Funding both in those
  proportions attains the bound. It is not a theorem about an adaptive
  schedule, recovery, motor control, or net payoffs.

`lake env lean -DwarningAsError=true Tools/StandbyPower.lean` passed.
All 8 [axiom reports](axioms.txt) use only `propext`, `Classical.choice`
and `Quot.sound`. This is a local draft outside the shared registry.

- Source SHA-256 `7698c73dda2738e3f45297033ed961e4838f8d1c221b50481176119b45adb8e4`
- Output SHA-256 `3231854e9706cb52c169462f6c9fa399dda299c4510a9d591c2f60ed092b94bb`


### Can sharing the contact replace external support?

The supplemental [SharedContact.lean](../../../Tools/SharedContact.lean)
uses `SettledLattice.R0_lt_half` from
[SettledLattice](../../../Foundation/Rung0_Substrate/SettledLattice.lean#L268).
Suppose K₁ and K₂ are continuous and positive on the closed interval and
follow the stated funded law on its interior. Each alignment is bounded
above by a nonnegative gate, and the gates sum to at most one. The
gates may vary through time wherever those derivatives exist.

- `log_rate`, `shared_response` and `pair_rate` bound the instantaneous
  log-product derivative strictly below
  −1/12 + P₁/(2E₁) + P₂/(2E₂).
- `endpoint` integrates this inequality using an upper account on the
  normalized external draw and the mean value theorem.
- `unfunded` proves K₁(T)K₂(T) < K₁(0)K₂(0) exp(−T/12) for T > 0
  without supplemental power. Redistribution of the same unit contact
  alone cannot keep both strengths at their initial values. One can grow
  while the other shrinks.
- `required_draw` proves that if both storages stay above a positive floor
  f, both powers are nonnegative and the endpoint product has not fallen,
  then W(T) − W(0) > T f/6 with W′ = P₁ + P₂. This is a necessary bound,
  with no claim of attainability.

These conditional continuous-time results do not certify numerical paths
or the angular controller. They make no prediction about the payoff or
required number of open contacts. They do not cover discontinuous jumps.

`lake env lean -DwarningAsError=true Tools/SharedContact.lean` passed.
The verified sources reproduced both axiom reports byte for byte.
All 6 [additional reports](shared-axioms.txt) use the same allowlist.

- Source SHA-256 `b2ef8c392c0cb0724cbf4abc7b621ae86835ff40d03ff5baae3384e03189198e`
- Output SHA-256 `0360d4c807be6b117f6ea597c8153ed213fedc08b432380294195291e7c2aa1e`
