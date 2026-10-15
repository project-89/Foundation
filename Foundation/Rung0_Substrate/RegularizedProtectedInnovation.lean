/-
Rung 0 scratch — bounded protected-innovation correction.

The exact protected correction divides by innovation energy and can therefore demand an arbitrarily
large gain near a saturated protected span.  This module replaces that denominator by
`innovation energy + lambda`, for positive `lambda`.  Protected readouts are still preserved
exactly, while the proposed-cue error is multiplied exactly by `lambda / (energy + lambda)`.

SCOPE (do not round up).  The protected orthonormal family, proposed cue, target, and positive
regularization parameter are supplied.  This is deterministic finite-family Hilbert-space algebra,
not cue discovery, noisy-data convergence, outcome credit, consolidation, or a Nursery capability.
Regularization deliberately sacrifices exact one-step correction.  Zero innovation is the hostile
saturation control: the update is a no-op and the target error does not contract.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.SequentialAddressedLearning

namespace Foundation.Rung0
open Foundation.Meta

section RegularizedProtectedInnovation

variable {ι V : Type*} [Fintype ι]
  [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- Ridge-regularized gain for writing along the protected innovation. -/
noncomputable def regularizedProtectedInnovationGain
    (cue : ι → V) (state newCue : V) (target lambda : ℝ) : ℝ :=
  addressedTargetError target state newCue /
    (‖protectedInnovation cue newCue‖ ^ 2 + lambda)

/-- Protected-innovation update with a positive ridge in the gain denominator. -/
noncomputable def regularizedProtectedInnovationUpdate
    (cue : ι → V) (state newCue : V) (target lambda : ℝ) : V :=
  protectedInnovationUpdate cue state newCue
    (regularizedProtectedInnovationGain cue state newCue target lambda)

/-- Ridge regularization does not disturb exact protection of old addressed readouts. -/
theorem regularizedProtectedInnovationUpdate_preserves_readout
    (cue : ι → V) (state newCue : V) (target lambda : ℝ)
    (hcue : Orthonormal ℝ cue) (address : ι) :
    priorReadout
        (regularizedProtectedInnovationUpdate cue state newCue target lambda)
        (cue address) =
      priorReadout state (cue address) := by
  exact protectedInnovationUpdate_preserves_readout cue state newCue
    (regularizedProtectedInnovationGain cue state newCue target lambda) hcue address

/-- Positive regularization bounds the absolute gain by current error divided by `lambda`. -/
theorem abs_regularizedProtectedInnovationGain_le
    (cue : ι → V) (state newCue : V) (target lambda : ℝ)
    (hlambda : 0 < lambda) :
    |regularizedProtectedInnovationGain cue state newCue target lambda| ≤
      |addressedTargetError target state newCue| / lambda := by
  have henergy : 0 ≤ ‖protectedInnovation cue newCue‖ ^ 2 := sq_nonneg _
  have hdenom : 0 < ‖protectedInnovation cue newCue‖ ^ 2 + lambda := by linarith
  rw [regularizedProtectedInnovationGain, abs_div, abs_of_pos hdenom]
  exact div_le_div_of_nonneg_left (abs_nonneg _) hlambda (by linarith)

/-- The actual state displacement is bounded by the regularized gain cap times innovation norm.
Unlike exact inverse-energy correction, this bound tends to zero with the innovation norm for fixed
current error and positive `lambda`. -/
theorem norm_regularizedProtectedInnovationUpdate_sub_le
    (cue : ι → V) (state newCue : V) (target lambda : ℝ)
    (hlambda : 0 < lambda) :
    ‖regularizedProtectedInnovationUpdate cue state newCue target lambda - state‖ ≤
      (|addressedTargetError target state newCue| / lambda) *
        ‖protectedInnovation cue newCue‖ := by
  rw [regularizedProtectedInnovationUpdate, protectedInnovationUpdate]
  have hg := abs_regularizedProtectedInnovationGain_le
    cue state newCue target lambda hlambda
  calc
    ‖state + regularizedProtectedInnovationGain cue state newCue target lambda •
          protectedInnovation cue newCue - state‖ =
        |regularizedProtectedInnovationGain cue state newCue target lambda| *
          ‖protectedInnovation cue newCue‖ := by
      rw [add_sub_cancel_left, norm_smul, Real.norm_eq_abs]
    _ ≤ (|addressedTargetError target state newCue| / lambda) *
          ‖protectedInnovation cue newCue‖ :=
      mul_le_mul_of_nonneg_right hg (norm_nonneg _)

/-- Exact regularized residual law: the new-cue target error retains the ridge fraction of its
previous value. -/
theorem addressedTargetError_after_regularizedProtectedInnovation
    (cue : ι → V) (state newCue : V) (target lambda : ℝ)
    (hcue : Orthonormal ℝ cue) (hlambda : 0 < lambda) :
    addressedTargetError target
        (regularizedProtectedInnovationUpdate cue state newCue target lambda) newCue =
      (lambda / (‖protectedInnovation cue newCue‖ ^ 2 + lambda)) *
        addressedTargetError target state newCue := by
  have hdenom : ‖protectedInnovation cue newCue‖ ^ 2 + lambda ≠ 0 := by
    have henergy : 0 ≤ ‖protectedInnovation cue newCue‖ ^ 2 := sq_nonneg _
    positivity
  rw [regularizedProtectedInnovationUpdate,
    show addressedTargetError target
        (protectedInnovationUpdate cue state newCue
          (regularizedProtectedInnovationGain cue state newCue target lambda)) newCue =
      addressedTargetError target state newCue -
        regularizedProtectedInnovationGain cue state newCue target lambda *
          ‖protectedInnovation cue newCue‖ ^ 2 by
      unfold addressedTargetError
      rw [protectedInnovationUpdate_newCue_readout cue state newCue
        (regularizedProtectedInnovationGain cue state newCue target lambda) hcue]
      ring]
  rw [regularizedProtectedInnovationGain]
  field_simp
  ring

/-- With nonzero innovation, positive regularization gives a strict contraction of every nonzero
new-cue target error. -/
theorem regularizedProtectedInnovation_strictly_contracts
    (cue : ι → V) (state newCue : V) (target lambda : ℝ)
    (hcue : Orthonormal ℝ cue) (hlambda : 0 < lambda)
    (hinnovation : protectedInnovation cue newCue ≠ 0)
    (herror : addressedTargetError target state newCue ≠ 0) :
    |addressedTargetError target
        (regularizedProtectedInnovationUpdate cue state newCue target lambda) newCue| <
      |addressedTargetError target state newCue| := by
  rw [addressedTargetError_after_regularizedProtectedInnovation
    cue state newCue target lambda hcue hlambda, abs_mul]
  have hnorm : 0 < ‖protectedInnovation cue newCue‖ :=
    norm_pos_iff.mpr hinnovation
  have henergy : 0 < ‖protectedInnovation cue newCue‖ ^ 2 := sq_pos_of_pos hnorm
  have hdenom : 0 < ‖protectedInnovation cue newCue‖ ^ 2 + lambda := by linarith
  have hfactor0 : 0 < lambda / (‖protectedInnovation cue newCue‖ ^ 2 + lambda) :=
    div_pos hlambda hdenom
  have hfactor1 : lambda / (‖protectedInnovation cue newCue‖ ^ 2 + lambda) < 1 := by
    rw [div_lt_one hdenom]
    linarith
  rw [abs_of_pos hfactor0]
  have herrpos : 0 < |addressedTargetError target state newCue| := abs_pos.mpr herror
  nlinarith [mul_pos (sub_pos.mpr hfactor1) herrpos]

/-- Hostile saturation control: an already-protected cue has zero innovation, hence the
regularized channel remains a no-op rather than pretending to learn. -/
theorem regularizedProtectedInnovationUpdate_protectedCue_eq
    [DecidableEq ι] (cue : ι → V) (state : V) (target lambda : ℝ)
    (hcue : Orthonormal ℝ cue) (address : ι) :
    regularizedProtectedInnovationUpdate cue state (cue address) target lambda = state := by
  unfold regularizedProtectedInnovationUpdate
  exact protectedInnovationUpdate_protectedCue_eq cue state
    (regularizedProtectedInnovationGain cue state (cue address) target lambda) hcue address

end RegularizedProtectedInnovation

/-! ### Candidate theorem-graph nodes — scratch only. -/

def node_regularizedProtectedInnovationUpdate_preserves_readout : NodeMeta :=
  { decl := ``regularizedProtectedInnovationUpdate_preserves_readout, rung := 0, kind := .proven, root := .scaffold,
    title := "REGULARIZED PROTECTION LAW: ridge-bounded protected-innovation writes exactly preserve every supplied protected-cue readout; SCOPE: deterministic linear algebra, not empirical retention",
    paper := "bounded successor to SequentialAddressedLearning protected correction" }

def node_abs_regularizedProtectedInnovationGain_le : NodeMeta :=
  { decl := ``abs_regularizedProtectedInnovationGain_le, rung := 0, kind := .proven, root := .scaffold,
    title := "REGULARIZED GAIN BOUND: positive ridge lambda bounds protected-innovation gain magnitude by current target error divided by lambda, removing the inverse-innovation-energy blow-up",
    paper := "explicit stability/plasticity tradeoff for protected innovation" }

def node_addressedTargetError_after_regularizedProtectedInnovation : NodeMeta :=
  { decl := ``addressedTargetError_after_regularizedProtectedInnovation, rung := 0, kind := .proven, root := .scaffold,
    title := "REGULARIZED RESIDUAL LAW: new-cue target error is multiplied exactly by lambda/(innovation-energy+lambda); exact one-step correction is deliberately sacrificed",
    paper := "quantified bounded protected-learning frontier" }

end Foundation.Rung0
