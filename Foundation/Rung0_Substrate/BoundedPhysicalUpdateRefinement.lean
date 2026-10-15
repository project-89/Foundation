/-
Rung 0 scratch — data-only physical bridge and deterministic shadowing laws.

Normalized dynamical state and additive learned state are intentionally distinct.  A sphere
retraction generally rescales protected linear readouts and therefore cannot silently implement an
additive protected-memory write.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.LoheContinuousDepthLimit
import Foundation.Rung0_Substrate.CertifiedCoherenceGrowth

namespace Foundation.Rung0.PhysicalNursery

open Foundation.Meta
open CertifiedCoherenceGrowth

/-- Substrate-polymorphic data interface.  It contains no conformance laws. -/
structure PhysicalLearningBridge
    (DynamicState LearnedState DeviceState Candidate : Type*) where
  dynamicState : DeviceState → DynamicState
  learnedState : DeviceState → LearnedState
  execute : Candidate → DeviceState → DeviceState
  score : DeviceState → Candidate → ℝ
  phaseAlignment : DeviceState → ℝ
  structuralRichness : DeviceState → ℝ
  workCost : Candidate → DeviceState → ℝ

/-- Primitive receipt that one physical write shadows one ideal learned-state update. -/
structure UpdateRefinementReceipt
    {DynamicState LearnedState DeviceState Candidate : Type*}
    [PseudoMetricSpace LearnedState]
    (bridge : PhysicalLearningBridge DynamicState LearnedState DeviceState Candidate)
    (request : Candidate) (before : DeviceState) (idealAfter : LearnedState) where
  writeError : ℝ
  writeError_nonnegative : 0 ≤ writeError
  learnedStateError :
    dist (bridge.learnedState (bridge.execute request before)) idealAfter ≤ writeError

/-- An implementation defect at the physical input plus ideal-step stability yields the standard
one-step shadow recurrence. -/
theorem idealPhysicalUpdate_errorPropagation
    {S : Type*} [PseudoMetricSpace S]
    (idealStep physicalStep : S → S)
    (idealBefore physicalBefore : S) (gain implementationError : ℝ)
    (himplementation :
      dist (physicalStep physicalBefore) (idealStep physicalBefore) ≤ implementationError)
    (hidealStable :
      dist (idealStep physicalBefore) (idealStep idealBefore) ≤
        gain * dist physicalBefore idealBefore) :
    dist (physicalStep physicalBefore) (idealStep idealBefore) ≤
      gain * dist physicalBefore idealBefore + implementationError := by
  calc
    dist (physicalStep physicalBefore) (idealStep idealBefore) ≤
        dist (physicalStep physicalBefore) (idealStep physicalBefore) +
          dist (idealStep physicalBefore) (idealStep idealBefore) :=
      dist_triangle _ _ _
    _ ≤ implementationError + gain * dist physicalBefore idealBefore :=
      add_le_add himplementation hidealStable
    _ = gain * dist physicalBefore idealBefore + implementationError := by ring

/-- Finite deterministic shadowing under a uniform stability factor and a uniform local defect.
This is the project-facing reuse of the landed discrete Grönwall theorem. -/
theorem finiteTrace_shadowing_le
    {S : Type*} [PseudoMetricSpace S]
    (idealStep physicalStep : ℕ → S → S)
    (idealRun physicalRun : ℕ → S)
    (h L localDefect : ℝ) (N : ℕ)
    (hinitial : physicalRun 0 = idealRun 0)
    (hidealRun : ∀ n, idealRun (n + 1) = idealStep n (idealRun n))
    (hphysicalRun : ∀ n, physicalRun (n + 1) = physicalStep n (physicalRun n))
    (himplementation : ∀ n,
      dist (physicalStep n (physicalRun n)) (idealStep n (physicalRun n)) ≤
        localDefect * h ^ 2)
    (hidealStable : ∀ n,
      dist (idealStep n (physicalRun n)) (idealStep n (idealRun n)) ≤
        (1 + h * L) * dist (physicalRun n) (idealRun n))
    (hh : 0 ≤ h) (hL : 0 ≤ L) (hlocalDefect : 0 ≤ localDefect) :
    dist (physicalRun N) (idealRun N) ≤
      ((N : ℝ) * localDefect * h ^ 2) * Real.exp ((N : ℝ) * (h * L)) := by
  apply endpointError_le_discreteGronwall
    (fun n => dist (physicalRun n) (idealRun n)) h L localDefect N
  · simp [hinitial]
  · intro n
    rw [hphysicalRun n, hidealRun n]
    exact idealPhysicalUpdate_errorPropagation
      (idealStep n) (physicalStep n) (idealRun n) (physicalRun n)
      (1 + h * L) (localDefect * h ^ 2)
      (himplementation n) (hidealStable n)
  · exact hh
  · exact hL
  · exact hlocalDefect

/-- If an ideal capital gain pays both endpoint bridge errors, the true physical step is legal.
The lower-bound relation is a bridge receipt, not inferred from an arbitrary device. -/
theorem physicalCapitalLegal_of_idealGain_margin
    {DeviceState : Type*} (physicalCapital : DeviceState → ℝ)
    (before after : DeviceState) (idealGain errorBefore errorAfter : ℝ)
    (hlower : idealGain - errorBefore - errorAfter ≤
      physicalCapital after - physicalCapital before)
    (hmargin : errorBefore + errorAfter ≤ idealGain) :
    CapitalLegal physicalCapital before after := by
  unfold CapitalLegal
  linarith

/-! ## Bounded theorem-graph surface -/

def node_finiteTrace_shadowing_le : NodeMeta :=
  { decl := ``finiteTrace_shadowing_le
    rung := 0
    kind := .proven
    root := .mathematics
    title := "FINITE PHYSICAL TRACE SHADOWING: supplied uniform ideal-step stability and quadratic implementation defect yield the canonical discrete-Gronwall endpoint bound; no infinite-horizon or hardware conformance claim"
    paper := "BoundedPhysicalUpdateRefinement.lean; LoheContinuousDepthLimit.lean" }

end Foundation.Rung0.PhysicalNursery
