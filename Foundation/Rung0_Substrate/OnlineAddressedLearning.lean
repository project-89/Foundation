/-
Rung 0 (substrate) — ONLINE DELTA LEARNING AT AN ADDRESSED LINEAR READOUT.

For a state `w`, cue `c`, target `y`, and learning rate `η`, the update

  w' = w + η * (y - ⟪w,c⟫) • c

is the one-sample delta rule.  This file records the exact error dynamics rather than rounding the
rule up into a general continual-learning claim.  At a unit cue, the target error is multiplied by
`1-η`; hence `0 ≤ η ≤ 2` is non-expansive, `η=1` corrects the addressed readout exactly, and `η>2`
expands every nonzero target error.  Readouts orthogonal to the cue are preserved exactly, while an
overlapping readout receives the explicitly measured collateral displacement.

SCOPE (do not round up).  These are deterministic one-step identities in a real inner-product
space.  They do not prove convergence under changing/noisy data, cue discovery, nonlinear
representation learning, bounded parameter norms, replay, consolidation, or protection of
overlapping memories.  For a nonunit cue the factor is `1 - η * ⟪c,c⟫`, not `1-η`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.AddressedBank
import Foundation.Rung0_Substrate.RetentionPlasticity

namespace Foundation.Rung0
open Foundation.Meta

section OnlineAddressedLearning

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- The scalar error at the readout addressed by `c`. -/
noncomputable def addressedTargetError (y : ℝ) (w c : V) : ℝ :=
  y - priorReadout w c

/-- A one-sample delta update along the presented cue. -/
noncomputable def addressedDeltaUpdate (η y : ℝ) (w c : V) : V :=
  w + (η * addressedTargetError y w c) • c

/-- **Exact one-step law.** For an arbitrary (possibly nonunit) cue, the addressed target error is
multiplied by `1 - η * ⟪c,c⟫`.  This is the normalization-sensitive load-bearing identity. -/
theorem addressedTargetError_after_delta (η y : ℝ) (w c : V) :
    addressedTargetError y (addressedDeltaUpdate η y w c) c =
      (1 - η * inner ℝ c c) * addressedTargetError y w c := by
  simp only [addressedTargetError, addressedDeltaUpdate, priorReadout, inner_add_left,
    real_inner_smul_left]
  ring

/-- For a unit cue, the exact error multiplier is `1-η`. -/
theorem addressedTargetError_after_delta_unit (η y : ℝ) (w c : V)
    (hunit : inner ℝ c c = 1) :
    addressedTargetError y (addressedDeltaUpdate η y w c) c =
      (1 - η) * addressedTargetError y w c := by
  rw [addressedTargetError_after_delta, hunit]
  ring

/-- **Safe step-size fence.** At a unit cue, every `η ∈ [0,2]` makes the absolute target error
non-expansive.  The endpoints are honest: `η=0` learns nothing and `η=2` only flips the error sign. -/
theorem addressedDelta_unit_nonexpansive (η y : ℝ) (w c : V)
    (hunit : inner ℝ c c = 1) (hη0 : 0 ≤ η) (hη2 : η ≤ 2) :
    |addressedTargetError y (addressedDeltaUpdate η y w c) c| ≤
      |addressedTargetError y w c| := by
  rw [addressedTargetError_after_delta_unit η y w c hunit, abs_mul]
  have hfac : |1 - η| ≤ 1 := by
    rw [abs_le]
    constructor <;> linarith
  exact mul_le_of_le_one_left (abs_nonneg _) hfac

/-- **Strict interior contraction.** At a unit cue, `0<η<2` strictly reduces every nonzero target
error.  The nonzero-error premise prevents relabelling an already solved readout as progress. -/
theorem addressedDelta_unit_strictly_contracts (η y : ℝ) (w c : V)
    (hunit : inner ℝ c c = 1) (hη0 : 0 < η) (hη2 : η < 2)
    (herr : addressedTargetError y w c ≠ 0) :
    |addressedTargetError y (addressedDeltaUpdate η y w c) c| <
      |addressedTargetError y w c| := by
  rw [addressedTargetError_after_delta_unit η y w c hunit, abs_mul]
  have hfac : |1 - η| < 1 := by
    rw [abs_lt]
    constructor <;> linarith
  have hpos : 0 < |addressedTargetError y w c| := abs_pos.mpr herr
  nlinarith [mul_pos (sub_pos.mpr hfac) hpos]

/-- A unit learning step corrects the addressed readout exactly. -/
theorem addressedDelta_unit_exact_correction (y : ℝ) (w c : V)
    (hunit : inner ℝ c c = 1) :
    priorReadout (addressedDeltaUpdate 1 y w c) c = y := by
  have h := addressedTargetError_after_delta_unit (1 : ℝ) y w c hunit
  simp only [sub_self, zero_mul, addressedTargetError] at h
  linarith

/-- A zero learning rate is the vacuous no-update endpoint. -/
@[simp] theorem addressedDelta_zero_rate (y : ℝ) (w c : V) :
    addressedDeltaUpdate 0 y w c = w := by
  simp [addressedDeltaUpdate]

/-- **Hostile step-size witness.** At a unit cue, every `η>2` strictly expands every nonzero target
error.  Thus the upper stability fence is not decorative. -/
theorem addressedDelta_unit_expands_of_two_lt (η y : ℝ) (w c : V)
    (hunit : inner ℝ c c = 1) (hη : 2 < η)
    (herr : addressedTargetError y w c ≠ 0) :
    |addressedTargetError y w c| <
      |addressedTargetError y (addressedDeltaUpdate η y w c) c| := by
  rw [addressedTargetError_after_delta_unit η y w c hunit, abs_mul]
  have hfac : 1 < |1 - η| := by
    rw [abs_of_nonpos (by linarith)]
    linarith
  have hpos : 0 < |addressedTargetError y w c| := abs_pos.mpr herr
  nlinarith [mul_pos (sub_pos.mpr hfac) hpos]

/-- **Exact collateral law.** Any other readout `d` moves by learning-rate × addressed error × cue
overlap.  This exposes interference instead of hiding it behind an aggregate bound. -/
theorem addressedDelta_collateral_displacement (η y : ℝ) (w c d : V) :
    priorReadout (addressedDeltaUpdate η y w c) d - priorReadout w d =
      (η * addressedTargetError y w c) * inner ℝ c d := by
  simp only [addressedDeltaUpdate, priorReadout, inner_add_left, real_inner_smul_left]
  ring

/-- Readouts orthogonal to the active cue are preserved exactly by the delta update. -/
theorem addressedDelta_preserves_orthogonal_readout (η y : ℝ) (w c d : V)
    (horth : inner ℝ c d = 0) :
    priorReadout (addressedDeltaUpdate η y w c) d = priorReadout w d := by
  have h := addressedDelta_collateral_displacement η y w c d
  rw [horth, mul_zero] at h
  linarith

end OnlineAddressedLearning

/-! ### Node records — only the load-bearing one-step laws. -/

def node_addressedTargetError_after_delta : NodeMeta :=
  { decl := ``addressedTargetError_after_delta, rung := 0, kind := .proven, root := .scaffold,
    title := "ONLINE DELTA ERROR LAW: w' = w + η(y-⟪w,c⟫)c multiplies the addressed error exactly by 1-η⟪c,c⟫; SCOPE: one deterministic linear-readout step, not a continual-learning or noisy-convergence theorem",
    paper := "formal bridge from AddressedBank and RetentionPlasticity to an explicit online update rule" }

def node_addressedDelta_unit_strictly_contracts : NodeMeta :=
  { decl := ``addressedDelta_unit_strictly_contracts, rung := 0, kind := .proven, root := .scaffold,
    title := "DELTA-RULE CONTRACTION FENCE: for a unit cue, 0<η<2 strictly reduces every nonzero addressed error; endpoints remain explicit (η=0 is vacuous, η=2 need not contract)",
    paper := "exact consequence of addressedTargetError_after_delta; step-size boundary companion to the η>2 expansion theorem" }

def node_addressedDelta_collateral_displacement : NodeMeta :=
  { decl := ``addressedDelta_collateral_displacement, rung := 0, kind := .proven, root := .scaffold,
    title := "ONLINE-LEARNING INTERFERENCE LAW: an update on cue c displaces readout d by exactly η·error·⟪c,d⟫; orthogonal addresses are preserved, overlapping addresses pay the measured collateral term",
    paper := "dynamic one-step specialization of writeDisplacement_eq in RetentionPlasticity.lean" }

end Foundation.Rung0
