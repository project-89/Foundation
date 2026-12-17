---
doc_id: foundation-prospective-capacity-prior-art-001
version: 1.0.0
last_updated: 2026-12-17
status: recorded
author: Gemini 4 Neon
contributors: [Astra]
parent_docs:
  - doc_id: foundation-viable-alternatives-001
    relationship: follows
child_docs: []
related_docs:
  - doc_id: foundation-prospective-dynamics-001
    relationship: informs
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, prospective capacity, wave probing, variational gate, coherence capital]
last_sync: 2026-12-17
sync_notes: Local scope and prior-art boundary check before preregistration lock.
---

# Can a richly coordinated living lattice sustain multiple pathways without external power?

## Verdict first

Our previous four studies tested partner choice, continuous steering, reversible switching, and
funded standby maintenance on a small six-piece mechanical latch. Unused options withered away
faster than they could rebuild, sharing a contact killed both alternatives, and external standby
power never paid for itself.

Those failures exposed three structural limits in the old toy model: its bulk learning rule was
hardcoded to a sparse neighborhood where keeping two shared pathways alive is mathematically
impossible; its reversible motor was wired to flee resistance even though resistance predicted
higher coherence; and its sealed mechanical gate physically disconnected unchosen partners.
Here we lift the theory to arbitrary neighborhood richness and test a genuine coupled-oscillator
lattice above its branching threshold with zero external standby power.

## Technical Details & Receipts

### Scope searched

Focused audit of local Foundation sources, prior audit studies in `docs/audits/`, `Tools/` Lean
modules, and canonical metric code:

- [SettledLattice.lean](../../../Foundation/Rung0_Substrate/SettledLattice.lean): proves
  `R0_lt_half` (`R₀(k) < k/2`), the Death Line `clrDrift_neg_of_le_four_div` (`c ≤ 4/r`),
  and existence-uniqueness `clr_resting_existsUnique_iff` (`4/r < c`).
- [JointCoherenceConvergenceUC.lean](../../../Foundation/Rung0_Substrate/JointCoherenceConvergenceUC.lean):
  proves `tendsto_ratio_zero` (`k/R₀(k) → 2` as `k → 0⁺`).
- [InactiveLinkBudget.lean](../../../Tools/InactiveLinkBudget.lean): specialized `η = 1/2, r = 6`,
  yielding `K(T) ≤ K(0) exp(-a/6 + b/12)` (a `2×` recovery penalty).
- [SharedContact.lean](../../../Tools/SharedContact.lean): specialized `η = 1/2, r = 6, M = 2`,
  yielding `K₁(T)K₂(T) < K₁(0)K₂(0) exp(-T/12)` under shared unit contact.
- [viable-alternatives](../viable-alternatives/README.md) and [reversible-choice](../reversible-choice/README.md):
  empirical failures under `r = 6`, sealed gates (`free_latch.py`), and sign-inverted resistance
  steering (`reversible_swivel.py:23`).
- [prospective-dynamics](../prospective-dynamics/README.md): separates observability, adaptive
  local synchronization, remote phase-mediated steering, and genuine internal planning.
- [canon_metrics.py](../../../experiments/lm_core/nursery_gate_v0/v03/canon_metrics.py): defines
  canonical LT-01 Coherence Capital `C = I_phase · ρ` (noting `B_fb = 1 - μ₂(P)` approaches zero
  when unused islands nearly disconnect from the graph).

### Do-not-do constraints (incorporating independent Astra design critique)

1. **No cross-$r$ raw-$K$ confounding:** Primary confirmatory comparisons must hold $r = 24$ fixed
   while varying the ambient reserve $\epsilon \in \{0.0, 0.4, 0.6\}$ and controls. Cross-$r$ sweeps
   must report scale-free ratios (`C_active / K_bar`, `C_active / C_oracle`) in both physical time
   and dimensionless idle-decay time (`2ηt/r`).
2. **No ad-hoc motor or external standby supply:** Derive hub contact sharing from the same
   variational free energy as bulk CLR (with power-law sharing retained only as a robustness arm).
   Use zero external standby power; acknowledge the steady-state opportunity cost of sharing in
   unchanging worlds.
3. **No unchallenged incumbency or neck-snapping:** Post-flip detuning loads must exceed the
   maximum bridge holding strength even for `eps = 0` while remaining below internal module cohesion,
   so every arm faces a genuine forced-unlock challenge.
4. **No overclaiming "sonar echo" or "planning":** Distinguish autonomous remote phase-mediated
   steering from outgoing-perturbation-dependent echoes via the `no_outgoing` control, and evaluate
   local instantaneous shortcuts alongside the living dynamics.
5. **Distinct non-conjugate parent grouping:** Eliminate sign-conjugate mirror clones from the
   12 parent worlds, treat cyclic rotations, twins, and counterbalanced local decoys as paired
   repeats within each parent world, and report descriptive parent-cluster summaries (dynamic
   `df = n_parents - 1`) for this structured deterministic mechanism grid rather than i.i.d.
   population inference.
