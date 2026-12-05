/-
Rung 0 (substrate) — exact-real state-machine contract for a pair-atomic engine
adapter candidate.

`ProjectedReciprocalUpdate` specifies the accepted mathematical transaction.  This
module adds the smaller runtime boundary around it: preflight either rejects before
any substrate write, or accepts exactly one projected reciprocal transaction.  Fired
masks, update/rejection counters, and the last typed disposition are derived from that
outcome rather than from mere invocation.

HONEST SCOPE: `EngineProjectedPairPreflight.accept` is an explicit premise.  Lean does
not prove that the Rust binary32 validator returns it, nor that an engine scheduler
excludes every competing writer.  The adjacent content-pinned patch, compiled harness,
negative controls, and mutation certificate test one apply-ready candidate outside the
kernel.  The patch is not production integration.  This module proves no settling,
finite-depth gradient, retention, language, architecture-rung, or living-mind claim.
-/
import Foundation.Rung0_Substrate.ProjectedReciprocalUpdate
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta

noncomputable section

/-- Typed reasons for rejecting the binary32 pair transaction.  Their names mirror the
apply-ready Rust candidate; the exact-real carrier treats the preflight verdict as an
input rather than pretending to formalize IEEE-754 validation. -/
inductive EngineProjectedPairReject where
  | emptyBatch
  | shape
  | bounds
  | reverseMap
  | nonFiniteInput
  | slowAsymmetry
  | fastAsymmetry
  | deltaAsymmetry
  | nonFiniteIntermediate
  deriving Repr, DecidableEq

/-- The only two legal preflight outcomes. -/
inductive EngineProjectedPairPreflight where
  | reject (reason : EngineProjectedPairReject)
  | accept
  deriving Repr, DecidableEq

/-- Outcome exposed by the adapter.  Applied-but-unchanged is distinct from rejection
because a valid projected transaction can land on the value it already stores. -/
inductive EngineProjectedPairDisposition where
  | rejected (reason : EngineProjectedPairReject)
  | appliedUnchanged
  | appliedChanged
  deriving Repr, DecidableEq

/-- Substrate plus the telemetry owned by this isolated write boundary. -/
structure EngineProjectedPairAdapterState (Edge : Type*) (Frozen : Type*) where
  substrate : ProjectedReciprocalState Edge Frozen
  fired : Edge → Bool
  updates : Nat
  rejections : Nat
  lastDisposition : Option EngineProjectedPairDisposition

/-- Extensional meaning of a changed accepted transaction. -/
def engineProjectedPairChanged
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) : Prop :=
  ∃ e, projectedReciprocalCommittedFast cfg s e ≠ s.fast e

/-- Applied disposition computed from the actual mathematical write result. -/
noncomputable def engineProjectedPairAcceptedDisposition
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) : EngineProjectedPairDisposition :=
  by
    classical
    exact if engineProjectedPairChanged cfg s then
      .appliedChanged
    else
      .appliedUnchanged

/-- Pair-adapter transition.  Rejection clears the current fired mask and increments
only the rejection counter.  Acceptance applies exactly the projected reciprocal
transaction, marks exactly active half-edges fired, and increments only updates. -/
def applyEngineProjectedPairAdapter
    {Edge Frozen : Type*} (preflight : EngineProjectedPairPreflight)
    (cfg : ProjectedReciprocalConfig)
    (s : EngineProjectedPairAdapterState Edge Frozen) :
    EngineProjectedPairAdapterState Edge Frozen :=
  match preflight with
  | .reject reason =>
      { s with
        fired := fun _ => false
        rejections := s.rejections + 1
        lastDisposition := some (.rejected reason) }
  | .accept =>
      { substrate := applyProjectedReciprocalUpdate cfg s.substrate
        fired := s.substrate.active
        updates := s.updates + 1
        rejections := s.rejections
        lastDisposition := some (engineProjectedPairAcceptedDisposition cfg s.substrate) }

/-- A rejected preflight is pair-atomic: no substrate field changes. -/
theorem applyEngineProjectedPairAdapter_reject_atomic
    {Edge Frozen : Type*} (reason : EngineProjectedPairReject)
    (cfg : ProjectedReciprocalConfig)
    (s : EngineProjectedPairAdapterState Edge Frozen) :
    (applyEngineProjectedPairAdapter (.reject reason) cfg s).substrate = s.substrate := by
  rfl

/-- Rejection telemetry is honest: no edge is fired, updates do not advance, exactly
one rejection is counted, and the typed reason is retained. -/
theorem applyEngineProjectedPairAdapter_reject_telemetry
    {Edge Frozen : Type*} (reason : EngineProjectedPairReject)
    (cfg : ProjectedReciprocalConfig)
    (s : EngineProjectedPairAdapterState Edge Frozen) :
    (∀ e, (applyEngineProjectedPairAdapter (.reject reason) cfg s).fired e = false) ∧
      (applyEngineProjectedPairAdapter (.reject reason) cfg s).updates = s.updates ∧
      (applyEngineProjectedPairAdapter (.reject reason) cfg s).rejections =
        s.rejections + 1 ∧
      (applyEngineProjectedPairAdapter (.reject reason) cfg s).lastDisposition =
        some (.rejected reason) := by
  exact ⟨fun _ => rfl, rfl, rfl, rfl⟩

/-- Acceptance calls the already-proved projected reciprocal transaction exactly once
and derives its fired mask and counters from acceptance. -/
theorem applyEngineProjectedPairAdapter_accept_transition
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : EngineProjectedPairAdapterState Edge Frozen) :
    (applyEngineProjectedPairAdapter .accept cfg s).substrate =
        applyProjectedReciprocalUpdate cfg s.substrate ∧
      (applyEngineProjectedPairAdapter .accept cfg s).fired = s.substrate.active ∧
      (applyEngineProjectedPairAdapter .accept cfg s).updates = s.updates + 1 ∧
      (applyEngineProjectedPairAdapter .accept cfg s).rejections = s.rejections := by
  exact ⟨rfl, rfl, rfl, rfl⟩

/-- The accepted adapter inherits the exact substrate write set: frozen payload,
topology, activity, slow field, and both measurements are unchanged. -/
theorem applyEngineProjectedPairAdapter_accept_write_set
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : EngineProjectedPairAdapterState Edge Frozen) :
    (applyEngineProjectedPairAdapter .accept cfg s).substrate.frozen =
        s.substrate.frozen ∧
      (applyEngineProjectedPairAdapter .accept cfg s).substrate.reverse =
        s.substrate.reverse ∧
      (applyEngineProjectedPairAdapter .accept cfg s).substrate.active =
        s.substrate.active ∧
      (applyEngineProjectedPairAdapter .accept cfg s).substrate.slow =
        s.substrate.slow ∧
      (applyEngineProjectedPairAdapter .accept cfg s).substrate.cosMinus =
        s.substrate.cosMinus ∧
      (applyEngineProjectedPairAdapter .accept cfg s).substrate.cosPlus =
        s.substrate.cosPlus := by
  exact applyProjectedReciprocalUpdate_write_set cfg s.substrate

/-- The accepted adapter inherits exact reciprocal pair preservation. -/
theorem applyEngineProjectedPairAdapter_accept_preserves_reciprocity
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : EngineProjectedPairAdapterState Edge Frozen) (e : Edge) :
    (applyEngineProjectedPairAdapter .accept cfg s).substrate.fast
        ((applyEngineProjectedPairAdapter .accept cfg s).substrate.reverse e) =
      (applyEngineProjectedPairAdapter .accept cfg s).substrate.fast e := by
  exact applyProjectedReciprocalUpdate_preserves_reciprocity cfg s.substrate e

/-- Active accepted totals remain within the declared rails. -/
theorem applyEngineProjectedPairAdapter_accept_total_bounds
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : EngineProjectedPairAdapterState Edge Frozen) (e : Edge)
    (h : s.substrate.active e = true) :
    cfg.lowerBound ≤
        (applyEngineProjectedPairAdapter .accept cfg s).substrate.slow e +
          (applyEngineProjectedPairAdapter .accept cfg s).substrate.fast e ∧
      (applyEngineProjectedPairAdapter .accept cfg s).substrate.slow e +
          (applyEngineProjectedPairAdapter .accept cfg s).substrate.fast e ≤
        cfg.upperBound := by
  exact applyProjectedReciprocalUpdate_total_bounds cfg s.substrate e h

/-- `appliedChanged` is emitted exactly when some accepted fast value differs from its
pre-state; an invocation alone cannot manufacture a changed receipt. -/
theorem applyEngineProjectedPairAdapter_changed_iff
    {Edge Frozen : Type*} (cfg : ProjectedReciprocalConfig)
    (s : EngineProjectedPairAdapterState Edge Frozen) :
    (applyEngineProjectedPairAdapter .accept cfg s).lastDisposition =
        some .appliedChanged ↔
      ∃ e,
        (applyEngineProjectedPairAdapter .accept cfg s).substrate.fast e ≠
          s.substrate.fast e := by
  classical
  simp only [applyEngineProjectedPairAdapter]
  unfold engineProjectedPairAcceptedDisposition
  split_ifs with h
  · simpa [engineProjectedPairChanged, applyProjectedReciprocalUpdate] using h
  · constructor
    · intro impossible
      cases impossible
    · intro changed
      have hchanged : engineProjectedPairChanged cfg s.substrate := by
        simpa [engineProjectedPairChanged, applyProjectedReciprocalUpdate] using changed
      exact (h hchanged).elim

/-! ### Node records — exact-real adapter contract plus separately certified candidate. -/

def node_applyEngineProjectedPairAdapter_reject_atomic : NodeMeta :=
  { decl := ``applyEngineProjectedPairAdapter_reject_atomic
    rung := 0
    kind := .proven
    root := .controller
    title := "ENGINE PROJECTED PAIR ADAPTER REJECTION (EXACT REAL, CANDIDATE CONTRACT): a typed rejected preflight leaves the entire substrate unchanged; separately pinned Rust negative controls test late-invalid rollback and dishonest telemetry, but no production integration is claimed"
    paper := "docs/EP_RUNTIME_BRIDGE_PAIR_ADAPTER_CANDIDATE_2026-07-18.md sections 2-7" }

def node_applyEngineProjectedPairAdapter_accept_preserves_reciprocity : NodeMeta :=
  { decl := ``applyEngineProjectedPairAdapter_accept_preserves_reciprocity
    rung := 0
    kind := .proven
    root := .controller
    title := "ENGINE PROJECTED PAIR ADAPTER ACCEPTANCE (EXACT REAL, CONDITIONAL): an explicitly accepted preflight applies the projected reciprocal transaction and preserves exact pair reciprocity; Lean does not certify the binary32 validator or production scheduler"
    paper := "docs/EP_RUNTIME_BRIDGE_PAIR_ADAPTER_CANDIDATE_2026-07-18.md sections 2-7" }

def node_applyEngineProjectedPairAdapter_changed_iff : NodeMeta :=
  { decl := ``applyEngineProjectedPairAdapter_changed_iff
    rung := 0
    kind := .proven
    root := .controller
    title := "ENGINE PROJECTED PAIR ADAPTER DISPOSITION (EXACT REAL, CANDIDATE CONTRACT): appliedChanged is exposed exactly when an accepted fast field actually differs; mere invocation cannot create a changed receipt"
    paper := "docs/EP_RUNTIME_BRIDGE_PAIR_ADAPTER_CANDIDATE_2026-07-18.md sections 2-7" }

end

end Foundation.Rung0
