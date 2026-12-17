---
doc_id: foundation-partner-choice-laws-001
version: 1.0.0
last_updated: 2026-12-16
status: verified-local
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-partner-choice-protocol-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, partner choice, noisy observation, coherence capital]
last_sync: 2026-12-16
sync_notes: Mode B intake brief for the Foundation Lean Steward. Local drafts only.
---

# What makes an uncertain exchange defensible?

A forecast that promises a gain can still lose if its error is large.
We proved a way to choose safely when the errors are bounded. Keep the
fallback among the options and judge each action by its weakest guarantee.
We also proved a limit. If different situations can produce the same
reading and require incompatible decisions, even a perfect decision rule
can be forced to lose something.

The next step is to establish which errors can be bounded in an actual
evolving system. The proofs allow the probe itself to change the world.
They leave the physical effects of that change to the model.

## Technical Details & Receipts

### Mode B handoff for overlap review

- Local branch `exp/rung31-multiscale-protein-folding`, source
  `df99be8e22306c86d7dfaa2596ec4dfdddfdee0a`. No trunk or registry edits.
- [RecoveryMargin.lean](../../../Tools/RecoveryMargin.lean) SHA-256
  `3c4acabd505d129d4d96bf630830742d22a6f1aff669cc57ce92ac8393fcfbf8`.
- [NoisyPartnerChoice.lean](../../../Tools/NoisyPartnerChoice.lean) SHA-256
  `5a7769e31cdad0caf4e0099f78dd12e8665acf9dabc809b5b5b5d8d218a3471a`.
- [Concatenated axiom reports](axioms.txt) SHA-256
  `08fd9d110cbe0a6815897aba094182a40bf17f919baeaddc30a91870020de7cc`.
  Each of 15 declarations checked under warnings-as-errors. Only
  `propext`, `Classical.choice` and `Quot.sound` appeared.
  Run the following from the root, in order.

```sh
lake env lean -DwarningAsError=true Tools/RecoveryMargin.lean
lake env lean -DwarningAsError=true Tools/NoisyPartnerChoice.lean
```

### Recovering a product and choosing an action

Namespace `RecoveryMargin` reuses
[PersistenceQualifiedRichness.capital_difference_eq_sector_exchange](../../../Foundation/Rung0_Substrate/PersistenceQualifiedRichness.lean#L151).
Its variables are generic endpoint measurements. There is no new dynamical
law requiring C to ascend.

1. `recovery_iff`, `zero_alignment`. For initial alignment i, density r,
   final alignment j > 0, final density s and cost k, strict recovery
   j s > i r + k holds exactly when s − r > (r(i − j) + k)/j.
   With j = 0, nonnegative baseline and nonnegative cost, strict recovery
   is impossible. The dip between endpoints may be arbitrary.
2. `capital_error`, `radius_attained`, `gap_error`. Given forecast factors
   i, r and component errors bounded by dᵢ, dᵣ, the product radius is
   |i|dᵣ + |r|dᵢ + dᵢdᵣ. The upper corner attains it for nonnegative
   forecasts on an unrestricted rectangle. A difference costs the sum
   of the two endpoint errors.
3. `minimum_passes`, `minimum_error`, `robust_pass_iff`. Strictly positive
   minimum means every test passed. Taking minima preserves a uniform
   additive error. Positive worst lower margin is necessary and sufficient
   for strict success over the full rectangular uncertainty set. For a
   restricted subset, sufficiency remains.
4. `finite_regret`, `conservative_choice`, `safe_menu`. For a forecast
   maximizer, regret against a rival is bounded by the two radii minus
   the observed lead. For action a, test t, forecast q and valid error e,
   maximize minₜ(qₐₜ − eₐₜ) with an exact zero fallback. The selected action
   has nonnegative true margins on every test. Regret in the minimum
   against **any** rival b is at most 2 maxₜ eᵦₜ. This remains true under
   dependent errors. A fallback must actually be available and score
   zero on the chosen scale. Positive recovery needs a strictly positive
   lower bound. Holding can still lose capital in absolute terms.

The existing remote-return ranking lemma compares two separated estimates.
This draft handles a finite menu and simultaneous tests. The applied score
normalizes each component and gives hold zero by convention. For the
[experiment](protocol.md), noise on angles is known, while deterministic
forecast errors in capital and F are not. The numerical buffer is a test
of a heuristic. No Lean result turns it into a certified radius.

### Limits from the observations

Namespace `NoisyPartnerChoice` treats worlds, observation maps and losses
abstractly. There is no assumption about how quickly a remote signal returns.

1. `uniform_iff`. A deterministic rule below a given loss ceiling exists
   exactly when every reading admits a common feasible action across all
   consistent worlds. For more than two worlds, pairwise tests alone can
   miss an empty joint intersection.
2. `common_box_iff`. Two signals admit a common noisy observation exactly
   when every coordinate difference is at most twice its error radius.
   The midpoint is a witness including boundary equality.
3. `collision_value`. For overlapping boxes and a finite nonempty action
   set, exact deterministic worst-case loss on this pair is
   minₐ max(loss₁(a), loss₂(a)). The lower bound comes from a common reading.
   A constant action realizes it on the pair.
4. `lottery_floor`. At the shared reading, the worst expected loss over
   the two worlds for any lottery is at least half the minimum summed
   action loss. This is a bound, with no general equality claim.

Compare [ControlledResponse.sharp_regret](../../../Tools/ControlledResponse.lean#L153),
a specific binary example. The new laws handle arbitrary actions and
coordinatewise sensor limits. Worst-case noise can be chosen adversarially.
These are separate from average performance under random measurement errors.
