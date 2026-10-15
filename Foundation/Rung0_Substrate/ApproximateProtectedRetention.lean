/-
Rung 0 scratch — quantitative retention and target-error bounds for an imperfect physical write.

The physical state is required to lie within an explicit norm error of the ideal regularized
protected-innovation update.  No device is claimed to satisfy that refinement bound here.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.RegularizedProtectedInnovation

namespace Foundation.Rung0.PhysicalNursery

open Foundation.Meta

variable {Iota V : Type*} [Fintype Iota]
  [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- A norm error in state realization induces a query-norm-scaled readout error. -/
theorem abs_priorReadout_sub_le_of_norm_sub_le
    (physical ideal query : V) (epsilon : ℝ)
    (hrefine : ‖physical - ideal‖ ≤ epsilon) :
    |priorReadout physical query - priorReadout ideal query| ≤ epsilon * ‖query‖ := by
  have hinner :
      |inner ℝ (physical - ideal) query| ≤ ‖physical - ideal‖ * ‖query‖ :=
    abs_real_inner_le_norm _ _
  have hnorm : 0 ≤ ‖query‖ := norm_nonneg _
  rw [priorReadout, priorReadout, ← inner_sub_left]
  exact hinner.trans (mul_le_mul_of_nonneg_right hrefine hnorm)

/-- If the ideal update preserves a protected readout exactly, an epsilon-close physical write
forgets that readout by at most `epsilon * ‖cue‖`. -/
theorem approximateProtectedRetention
    (cue : Iota → V) (before newCue physicalAfter : V)
    (target lambda epsilon : ℝ)
    (hcue : Orthonormal ℝ cue)
    (hrefine :
      ‖physicalAfter -
        regularizedProtectedInnovationUpdate cue before newCue target lambda‖ ≤ epsilon)
    (address : Iota) :
    |priorReadout physicalAfter (cue address) -
        priorReadout before (cue address)| ≤ epsilon * ‖cue address‖ := by
  have hphysical := abs_priorReadout_sub_le_of_norm_sub_le
    physicalAfter
    (regularizedProtectedInnovationUpdate cue before newCue target lambda)
    (cue address) epsilon hrefine
  rw [regularizedProtectedInnovationUpdate_preserves_readout
    cue before newCue target lambda hcue address] at hphysical
  exact hphysical

/-- For unit protected cues, implementation error directly bounds per-memory forgetting. -/
theorem approximateProtectedRetention_unit
    (cue : Iota → V) (before newCue physicalAfter : V)
    (target lambda epsilon : ℝ)
    (hcue : Orthonormal ℝ cue)
    (hrefine :
      ‖physicalAfter -
        regularizedProtectedInnovationUpdate cue before newCue target lambda‖ ≤ epsilon)
    (address : Iota) :
    |priorReadout physicalAfter (cue address) -
        priorReadout before (cue address)| ≤ epsilon := by
  simpa [hcue.norm_eq_one address] using
    approximateProtectedRetention cue before newCue physicalAfter target lambda epsilon
      hcue hrefine address

/-- Endpoint observation errors add linearly to the implementation-forgetting budget. -/
theorem observedProtectedForgetting_le
    (cue : Iota → V) (before newCue physicalAfter : V)
    (target lambda writeError observedBefore observedAfter
      observationErrorBefore observationErrorAfter : ℝ)
    (hcue : Orthonormal ℝ cue)
    (hrefine :
      ‖physicalAfter -
        regularizedProtectedInnovationUpdate cue before newCue target lambda‖ ≤ writeError)
    (address : Iota)
    (hobserveBefore :
      |observedBefore - priorReadout before (cue address)| ≤ observationErrorBefore)
    (hobserveAfter :
      |observedAfter - priorReadout physicalAfter (cue address)| ≤ observationErrorAfter) :
    |observedAfter - observedBefore| ≤
      observationErrorAfter + writeError * ‖cue address‖ + observationErrorBefore := by
  have hwrite := approximateProtectedRetention cue before newCue physicalAfter
    target lambda writeError hcue hrefine address
  have hdecomp : observedAfter - observedBefore =
      (observedAfter - priorReadout physicalAfter (cue address)) +
      (priorReadout physicalAfter (cue address) - priorReadout before (cue address)) +
      (priorReadout before (cue address) - observedBefore) := by ring
  rw [hdecomp]
  calc
    |(observedAfter - priorReadout physicalAfter (cue address)) +
        (priorReadout physicalAfter (cue address) - priorReadout before (cue address)) +
        (priorReadout before (cue address) - observedBefore)| ≤
      |(observedAfter - priorReadout physicalAfter (cue address)) +
        (priorReadout physicalAfter (cue address) - priorReadout before (cue address))| +
        |priorReadout before (cue address) - observedBefore| := abs_add_le _ _
    _ ≤
      |observedAfter - priorReadout physicalAfter (cue address)| +
        |priorReadout physicalAfter (cue address) - priorReadout before (cue address)| +
        |priorReadout before (cue address) - observedBefore| := by
      exact add_le_add (abs_add_le _ _) (le_refl _)
    _ ≤ observationErrorAfter + writeError * ‖cue address‖ + observationErrorBefore := by
      exact add_le_add (add_le_add hobserveAfter hwrite) (by simpa [abs_sub_comm] using hobserveBefore)

/-- Target-error perturbation is controlled by the same state-refinement error. -/
theorem abs_addressedTargetError_sub_le_of_norm_sub_le
    (target : ℝ) (physical ideal query : V) (epsilon : ℝ)
    (hrefine : ‖physical - ideal‖ ≤ epsilon) :
    |addressedTargetError target physical query -
        addressedTargetError target ideal query| ≤ epsilon * ‖query‖ := by
  unfold addressedTargetError
  rw [sub_sub_sub_cancel_left]
  simpa [abs_sub_comm] using
    abs_priorReadout_sub_le_of_norm_sub_le physical ideal query epsilon hrefine

/-- Approximate physical write law: ideal ridge contraction survives with an additive
implementation-error term. -/
theorem physicalTargetError_le_regularizedFactor_add
    (cue : Iota → V) (before newCue physicalAfter : V)
    (target lambda epsilon : ℝ)
    (hcue : Orthonormal ℝ cue) (hlambda : 0 < lambda)
    (hrefine :
      ‖physicalAfter -
        regularizedProtectedInnovationUpdate cue before newCue target lambda‖ ≤ epsilon) :
    |addressedTargetError target physicalAfter newCue| ≤
      (lambda / (‖protectedInnovation cue newCue‖ ^ 2 + lambda)) *
          |addressedTargetError target before newCue| + epsilon * ‖newCue‖ := by
  let idealAfter :=
    regularizedProtectedInnovationUpdate cue before newCue target lambda
  have hperturb :
      |addressedTargetError target physicalAfter newCue -
          addressedTargetError target idealAfter newCue| ≤ epsilon * ‖newCue‖ :=
    abs_addressedTargetError_sub_le_of_norm_sub_le
      target physicalAfter idealAfter newCue epsilon hrefine
  have htriangle :
      |addressedTargetError target physicalAfter newCue| ≤
        |addressedTargetError target idealAfter newCue| +
          |addressedTargetError target physicalAfter newCue -
            addressedTargetError target idealAfter newCue| := by
    have hdecomp : addressedTargetError target physicalAfter newCue =
        addressedTargetError target idealAfter newCue +
          (addressedTargetError target physicalAfter newCue -
            addressedTargetError target idealAfter newCue) := by ring
    calc
      |addressedTargetError target physicalAfter newCue| =
          |addressedTargetError target idealAfter newCue +
            (addressedTargetError target physicalAfter newCue -
              addressedTargetError target idealAfter newCue)| := congrArg abs hdecomp
      _ ≤ |addressedTargetError target idealAfter newCue| +
          |addressedTargetError target physicalAfter newCue -
            addressedTargetError target idealAfter newCue| := abs_add_le _ _
  have henergy : 0 ≤ ‖protectedInnovation cue newCue‖ ^ 2 := sq_nonneg _
  have hdenom : 0 < ‖protectedInnovation cue newCue‖ ^ 2 + lambda := by linarith
  have hfactor : 0 < lambda / (‖protectedInnovation cue newCue‖ ^ 2 + lambda) :=
    div_pos hlambda hdenom
  have hideal :
      |addressedTargetError target idealAfter newCue| =
        (lambda / (‖protectedInnovation cue newCue‖ ^ 2 + lambda)) *
          |addressedTargetError target before newCue| := by
    dsimp [idealAfter]
    rw [addressedTargetError_after_regularizedProtectedInnovation
      cue before newCue target lambda hcue hlambda, abs_mul, abs_of_pos hfactor]
  calc
    |addressedTargetError target physicalAfter newCue| ≤
        |addressedTargetError target idealAfter newCue| +
          |addressedTargetError target physicalAfter newCue -
            addressedTargetError target idealAfter newCue| := htriangle
    _ ≤ |addressedTargetError target idealAfter newCue| + epsilon * ‖newCue‖ :=
      add_le_add (le_refl _) hperturb
    _ = (lambda / (‖protectedInnovation cue newCue‖ ^ 2 + lambda)) *
          |addressedTargetError target before newCue| + epsilon * ‖newCue‖ := by rw [hideal]

/-- A measured target-error channel pays one additional explicit observation-error term. -/
theorem observedTargetError_le_regularizedFactor_add
    (cue : Iota → V) (before newCue physicalAfter : V)
    (target lambda writeError observedError observationError : ℝ)
    (hcue : Orthonormal ℝ cue) (hlambda : 0 < lambda)
    (hrefine :
      ‖physicalAfter -
        regularizedProtectedInnovationUpdate cue before newCue target lambda‖ ≤ writeError)
    (hobserve :
      |observedError - addressedTargetError target physicalAfter newCue| ≤ observationError) :
    |observedError| ≤
      (lambda / (‖protectedInnovation cue newCue‖ ^ 2 + lambda)) *
          |addressedTargetError target before newCue| +
        writeError * ‖newCue‖ + observationError := by
  have hphysical := physicalTargetError_le_regularizedFactor_add
    cue before newCue physicalAfter target lambda writeError hcue hlambda hrefine
  have hdecomp : observedError =
      (observedError - addressedTargetError target physicalAfter newCue) +
        addressedTargetError target physicalAfter newCue := by ring
  rw [hdecomp]
  calc
    |(observedError - addressedTargetError target physicalAfter newCue) +
        addressedTargetError target physicalAfter newCue| ≤
      |observedError - addressedTargetError target physicalAfter newCue| +
        |addressedTargetError target physicalAfter newCue| := abs_add_le _ _
    _ ≤ observationError +
        ((lambda / (‖protectedInnovation cue newCue‖ ^ 2 + lambda)) *
          |addressedTargetError target before newCue| + writeError * ‖newCue‖) :=
      add_le_add hobserve hphysical
    _ = (lambda / (‖protectedInnovation cue newCue‖ ^ 2 + lambda)) *
          |addressedTargetError target before newCue| +
        writeError * ‖newCue‖ + observationError := by ring

/-! ## Bounded theorem-graph surface -/

def node_observedTargetError_le_regularizedFactor_add : NodeMeta :=
  { decl := ``observedTargetError_le_regularizedFactor_add
    rung := 0
    kind := .proven
    root := .scaffold
    title := "APPROXIMATE PHYSICAL TARGET LAW: exact ridge contraction survives supplied state-refinement and observation errors as explicit additive terms; no substrate error bound or deployed retention guarantee is inferred"
    paper := "ApproximateProtectedRetention.lean; RegularizedProtectedInnovation.lean" }

end Foundation.Rung0.PhysicalNursery
