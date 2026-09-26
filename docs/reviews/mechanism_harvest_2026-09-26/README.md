# Mechanism harvest: last month's work against the v0.3 problems (2026-09-26)

## Method

- **Readers:** five Sonnet readers covered the work since 2026-08-26, one cluster each:
  - Nursery experiments;
  - formal learning results in Lean;
  - capital, NPD and thermodynamics in Lean;
  - the RR01–RR03 / SH06 substrate-hybrid work;
  - the wayfaring coherence_lattice repo.
- **Verification:** one Sonnet verifier checked the 12 top-ranked candidates against their sources. Ten were
  confirmed. Two were confirmed with narrowing: one citation-status phrase, and one file date and quote.
- **Coverage:** 51 mechanisms and 30 negative results. The raw findings are in `harvest.json`. Only the top
  12 were independently verified.

This is a creditless survey. The evidence types it cites carry different weight:

- **Lean theorems** are kernel-checked but mostly small witnesses (2–4 oscillators or a finite toy).
- **Adjudicated experiments** are rung-0 and usually credit-false.
- **Wayfaring results** are unadjudicated.
- **None of these mechanisms has yet been shown inside the Nursery organism.**

## Findings by v0.3 problem

### Learning B erases A (R4)

- **Forced by the setup.** `RetentionPlasticity.lean`: `retention_forces_zero_plasticity` shows that in one
  shared coupling with overlapping codes, perfect retention forces the new write to be trivial.
  `segregated_escape` shows that the only escape is a genuinely orthogonal (segregated) write direction.
- **Exact damage law.** `NonorthogonalAddressedLearning.lean`: interference equals address overlap × write
  gain × pre-write error. It is zero only under orthogonal addressing, zero gain or zero error.
- **Repairs shown in miniature:**
  - *Port/mismatch-gated writes* (`ContinualAssociationControls.lean` `B_preserves_A_fresh_law`). A write
    opens only when the cue decodes to that port and the prediction was wrong. A's answer law is then
    exactly preserved after B.
  - *B13 projected learner* (Decision RR03_B13_PROJECTED_LEARNER_TOY_V1). It kept 784/784 facts; a matched
    delta rule lost 122. A key-value store ties it.
  - *Segregated per-task consolidation* (wayfaring CONTINUAL_LOOP, unadjudicated). A is retained at 1.000
    through 8 tasks. Shared-store controls fall to 0.25–0.35, and rehearsal through the shared store reaches
    only 0.58.
- **EP and protected writes are linked exactly.** `CenteredEPRefinesTwoSlotProtectedUpdate.lean`: our
  centered-EP write equals an address-protected write plus 8 named residual terms. This gives an audit
  contract for our ΔC.

### Hidden oscillators are not recruited

- **Formal account.** `CLRCouplingFieldDynamics.lean`: a bond with zero address component provably cannot
  move, and one drift direction cannot serve two targets.
- **Proven local alternative.** `CLR.lean` `clrDrift_eq_neg_grad_vonMisesPotential`: the per-bond CLR rule is
  an exact gradient flow. `OscillatorLearningRealizationBridge.lean` `clrExpectedTaskLoss_localDescent` shows
  task-loss descent. This is a local rule with no contrast pass.
  - Keep CLR's nonlinear alignment-feedback term. A linearized version is a documented failure.
- **Demonstrated alternative.** Complex NLMS, a local teacher-clamped rule rather than EP, learned
  cue→target associations in three Nursery experiments:
  - V1.4 passed through P5 on all 4 seeds.
  - Arbitrary association scored 320/320.
- **Write timing matters.** Decayed eligibility traces, and sampling the target only after settling (CRM),
  fully repaired a write-timing failure. Running longer or keeping coupling on longer did not help.

### Separation and addressing

- **Stored wells survive insertion.** `MultiwellPhaseMemory.lean`: inserting a memory multiplies each old
  well's curvature by a discrimination factor, and an exact gap collision zeroes it.
- **Entry is the bottleneck.** Multiwell append V2 (adjudicated): old memories are not erased by append. The
  failure is the cue *entering* the right well.
- **Recall after entry is proven.** `StrongPLMBasin.lean` and `CueWithdrawalRecall.lean` give exponential
  recall once a cue has entered a certified basin. Two premises remain open: the monotonicity radius, and
  where noisy cues land.

### NPD instrument and capital

- **Locked modules are single oscillators.** `WeightedDirectedQuotient.lean`: a perfectly locked cluster is
  exactly one meta-oscillator, whose coupling to others is the mass-weighted sum of its members' bonds.
- **Near-locked modules are approximately so.** `ApproximateLockedQuotient.lean` gives an explicit error
  bound for ε-locked clusters. v0.3's modules lock at 0.995, so an error-bounded meta-level NPD is available.
- **Depth alone does not grow capital.** `OscillatoryStructuralCapitalGrowth.lean`: structural capital grows
  only with an energy-descent receipt and β > 0; depth alone is invisible to capital. This is consistent with
  what v0.3 measured.
- **Consolidation needs a resource input.** Passive relaxation cannot raise calibrated capital.

## Negative lessons worth keeping

- **Reward delivery.** A single global reward scalar is provably inert on this substrate (NullBroadcast).
  Credit must be per-bond.
- **Overwrite and rehearsal.** Plain overwrite fails. Rehearsing old items through the same shared store does
  not prevent interference.
- **Structure needs a write law first.** Structural depth without a working write law does not raise capacity
  (NPD capacity surface V1).
- **Module coupling ceiling.** Module independence collapses non-gracefully above an inter-module coupling
  threshold (wayfaring FACTORIZED_SUBSTRATE).
- **Fiedler under pruning.** The Fiedler/spectral channel degenerates to a disconnected-graph fallback when
  couplings are pruned or gated.
- **Admission rate.** Admitting more writes is not the same as better accuracy (B11).
