/-
Rung 0 (substrate) — versioned repair contract for the projected reciprocal
engine adapter after the v1 binary32/runtime refinement was refereed FATAL.

The repair has three deliberately separate mathematical pieces:

1. an accepted plan carries the *visible* arithmetic observation and its rail
   proof instead of pretending that exact-real subtraction/addition proves an
   IEEE-754 reconstruction;
2. every named EP early exit clears current fired state before returning; and
3. all four cumulative EP observations live in a bounded u64 carrier with a
   total saturating successor (MAX-1 -> MAX and MAX -> MAX).

HONEST SCOPE: `EngineVisibleArithmetic` and an accepted plan are premises. Lean
does not formalize Rust f32 evaluation, prove the candidate validator, establish
evaluation order, seed a runtime, or integrate a production object. Adjacent
content-pinned Rust/Python controls test those refinement seams. Nothing here
proves settling, a finite-depth gradient, retention, language, continual
learning, a BODY/LEARNING rung, or a living mind.
-/
import Foundation.Rung0_Substrate.EngineProjectedPairAdapter
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta

noncomputable section

/-- Abstract observation seam for stored binary arithmetic. This is explicitly
not an IEEE-754 formalization. -/
structure EngineVisibleArithmetic where
  representable : ℝ → Prop
  visibleAdd : ℝ → ℝ → ℝ

/-- Evidence required from every accepted runtime plan. The actual reconstructed
visible total, rather than an exact-real surrogate, must be representable and on
the inclusive rails. -/
structure EngineProjectedPairAcceptedPlanV2
    {Edge Frozen : Type*}
    (arith : EngineVisibleArithmetic)
    (cfg : ProjectedReciprocalConfig)
    (s : ProjectedReciprocalState Edge Frozen) where
  storedFast : Edge → ℝ
  storedFast_reciprocal : ∀ e, storedFast (s.reverse e) = storedFast e
  inactive_identity : ∀ e, s.active e = false → storedFast e = s.fast e
  storedFast_representable :
    ∀ e, s.active e = true → arith.representable (storedFast e)
  visibleTotal_representable :
    ∀ e, s.active e = true →
      arith.representable (arith.visibleAdd (s.slow e) (storedFast e))
  visibleTotal_bounds :
    ∀ e, s.active e = true →
      cfg.lowerBound ≤ arith.visibleAdd (s.slow e) (storedFast e) ∧
        arith.visibleAdd (s.slow e) (storedFast e) ≤ cfg.upperBound

/-- Commit only the externally validated stored-fast plan. No equality to the
exact-real projected residual is asserted. -/
def commitEngineProjectedPairPlanV2
    {Edge Frozen : Type*} {arith : EngineVisibleArithmetic}
    {cfg : ProjectedReciprocalConfig}
    {s : ProjectedReciprocalState Edge Frozen}
    (plan : EngineProjectedPairAcceptedPlanV2 arith cfg s) :
    ProjectedReciprocalState Edge Frozen :=
  { s with
    fast := plan.storedFast
    fast_reciprocal := plan.storedFast_reciprocal }

/-- Conditional visible contract: an accepted plan reconstructs a representable
total on both inclusive rails in the declared observation arithmetic. -/
theorem commitEngineProjectedPairPlanV2_visible_contract
    {Edge Frozen : Type*} {arith : EngineVisibleArithmetic}
    {cfg : ProjectedReciprocalConfig}
    {s : ProjectedReciprocalState Edge Frozen}
    (plan : EngineProjectedPairAcceptedPlanV2 arith cfg s)
    (e : Edge) (h : s.active e = true) :
    arith.representable
        (arith.visibleAdd
          ((commitEngineProjectedPairPlanV2 plan).slow e)
          ((commitEngineProjectedPairPlanV2 plan).fast e)) ∧
      cfg.lowerBound ≤
        arith.visibleAdd
          ((commitEngineProjectedPairPlanV2 plan).slow e)
          ((commitEngineProjectedPairPlanV2 plan).fast e) ∧
      arith.visibleAdd
          ((commitEngineProjectedPairPlanV2 plan).slow e)
          ((commitEngineProjectedPairPlanV2 plan).fast e) ≤ cfg.upperBound := by
  simpa [commitEngineProjectedPairPlanV2] using
    ⟨plan.visibleTotal_representable e h, plan.visibleTotal_bounds e h⟩

/-- Largest value representable by the runtime's u64 EP counters. -/
def engineU64Max : Nat := 18446744073709551615

/-- Mathematical carrier corresponding to one runtime u64 counter. -/
abbrev EngineU64Counter := { n : Nat // n ≤ engineU64Max }

def engineU64CounterMax : EngineU64Counter :=
  ⟨engineU64Max, le_rfl⟩

def engineU64CounterMaxMinusOne : EngineU64Counter :=
  ⟨18446744073709551614, by norm_num [engineU64Max]⟩

/-- Total bounded successor matching Rust `u64::saturating_add(1)`. -/
def engineU64SaturatingSucc (n : EngineU64Counter) : EngineU64Counter :=
  ⟨min (n.1 + 1) engineU64Max, min_le_right _ _⟩

theorem engineU64SaturatingSucc_maxMinusOne :
    engineU64SaturatingSucc engineU64CounterMaxMinusOne =
      engineU64CounterMax := by
  apply Subtype.ext
  norm_num [engineU64SaturatingSucc, engineU64CounterMaxMinusOne,
    engineU64CounterMax, engineU64Max]

theorem engineU64SaturatingSucc_max :
    engineU64SaturatingSucc engineU64CounterMax =
      engineU64CounterMax := by
  apply Subtype.ext
  norm_num [engineU64SaturatingSucc, engineU64CounterMax, engineU64Max]

/-- Boundary behavior required of all four runtime EP counters. -/
theorem engineU64SaturatingSucc_boundaries :
    engineU64SaturatingSucc engineU64CounterMaxMinusOne =
        engineU64CounterMax ∧
      engineU64SaturatingSucc engineU64CounterMax =
        engineU64CounterMax :=
  ⟨engineU64SaturatingSucc_maxMinusOne,
    engineU64SaturatingSucc_max⟩

/-- The complete cumulative EP counter surface in the candidate runtime. -/
structure EngineEpCountersV2 where
  phaseSkips : EngineU64Counter
  gateSkips : EngineU64Counter
  updates : EngineU64Counter
  writeRejections : EngineU64Counter

inductive EngineEpCounterEventV2 where
  | phaseSkip
  | gateSkip
  | update
  | writeRejection
  deriving Repr, DecidableEq

/-- Exactly one designated bounded counter advances per observed EP event. -/
def advanceEngineEpCountersV2
    (event : EngineEpCounterEventV2)
    (c : EngineEpCountersV2) : EngineEpCountersV2 :=
  match event with
  | .phaseSkip =>
      { c with phaseSkips := engineU64SaturatingSucc c.phaseSkips }
  | .gateSkip =>
      { c with gateSkips := engineU64SaturatingSucc c.gateSkips }
  | .update =>
      { c with updates := engineU64SaturatingSucc c.updates }
  | .writeRejection =>
      { c with
        writeRejections := engineU64SaturatingSucc c.writeRejections }

/-- Adapter state including the complete bounded counter surface. -/
structure EngineProjectedPairAdapterStateV2 (Edge Frozen : Type*) where
  substrate : ProjectedReciprocalState Edge Frozen
  fired : Edge → Bool
  counters : EngineEpCountersV2
  lastDisposition : Option EngineProjectedPairDisposition

inductive EngineProjectedPairEarlyExitV2 where
  | disabledOrInactive
  | phaseSkip
  | gateSkip
  deriving Repr, DecidableEq

/-- Entry action shared by every window path: all modeled current-fire bits and
the prior disposition are cleared before any guard may return. -/
def clearEngineProjectedPairWindowV2
    {Edge Frozen : Type*}
    (s : EngineProjectedPairAdapterStateV2 Edge Frozen) :
    EngineProjectedPairAdapterStateV2 Edge Frozen :=
  { s with
    fired := fun _ => false
    lastDisposition := none }

/-- Named early exits after the common clear. Only the matching skip observation
advances, and it advances by the total saturating successor. -/
def applyEngineProjectedPairEarlyExitV2
    {Edge Frozen : Type*}
    (reason : EngineProjectedPairEarlyExitV2)
    (s : EngineProjectedPairAdapterStateV2 Edge Frozen) :
    EngineProjectedPairAdapterStateV2 Edge Frozen :=
  let cleared := clearEngineProjectedPairWindowV2 s
  match reason with
  | .disabledOrInactive => cleared
  | .phaseSkip =>
      { cleared with
        counters := advanceEngineEpCountersV2 .phaseSkip s.counters }
  | .gateSkip =>
      { cleared with
        counters := advanceEngineEpCountersV2 .gateSkip s.counters }

/-- Every modeled early exit clears every current fired bit. -/
theorem applyEngineProjectedPairEarlyExitV2_clears_fired
    {Edge Frozen : Type*}
    (reason : EngineProjectedPairEarlyExitV2)
    (s : EngineProjectedPairAdapterStateV2 Edge Frozen) :
    ∀ e, (applyEngineProjectedPairEarlyExitV2 reason s).fired e = false := by
  intro e
  cases reason <;>
    simp [applyEngineProjectedPairEarlyExitV2,
      clearEngineProjectedPairWindowV2]

theorem applyEngineProjectedPairEarlyExitV2_preserves_substrate
    {Edge Frozen : Type*}
    (reason : EngineProjectedPairEarlyExitV2)
    (s : EngineProjectedPairAdapterStateV2 Edge Frozen) :
    (applyEngineProjectedPairEarlyExitV2 reason s).substrate =
      s.substrate := by
  cases reason <;> rfl

/-! ### Node records — conditional visible seam and total telemetry model. -/

def node_commitEngineProjectedPairPlanV2_visible_contract : NodeMeta :=
  { decl := ``commitEngineProjectedPairPlanV2_visible_contract
    rung := 0
    kind := .proven
    root := .controller
    title := "ENGINE PROJECTED PAIR V2 VISIBLE CONTRACT (ABSTRACT ARITHMETIC, CONDITIONAL): an accepted plan carries representability and inclusive rail evidence for the actually reconstructed stored total; no IEEE-754 validator, Rust conformance, or integration claim"
    paper := "docs/EP_RUNTIME_BRIDGE_PAIR_ADAPTER_V2_CANDIDATE_2026-07-18.md sections 2-8" }

def node_applyEngineProjectedPairEarlyExitV2_clears_fired : NodeMeta :=
  { decl := ``applyEngineProjectedPairEarlyExitV2_clears_fired
    rung := 0
    kind := .proven
    root := .controller
    title := "ENGINE PROJECTED PAIR V2 EARLY EXIT (TOTAL MODEL): disabled/inactive, cold-phase, and coherence-gate exits all clear every modeled current fired bit before returning; runtime source conformance remains separately certified"
    paper := "docs/EP_RUNTIME_BRIDGE_PAIR_ADAPTER_V2_CANDIDATE_2026-07-18.md sections 2-8" }

def node_engineU64SaturatingSucc_boundaries : NodeMeta :=
  { decl := ``engineU64SaturatingSucc_boundaries
    rung := 0
    kind := .proven
    root := .controller
    title := "ENGINE EP V2 BOUNDED COUNTER (TOTAL MODEL): the u64-corresponding saturating successor maps MAX-1 to MAX and MAX to MAX, so the model cannot wrap or panic; Rust refinement remains separately certified"
    paper := "docs/EP_RUNTIME_BRIDGE_PAIR_ADAPTER_V2_CANDIDATE_2026-07-18.md sections 2-8" }

end

end Foundation.Rung0
