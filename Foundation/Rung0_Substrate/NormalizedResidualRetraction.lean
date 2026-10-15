/-
Rung 0 — normalized residual addition as an exact retraction-Euler step (LMHYP-0023).

This module isolates the discrete identity.  The map `v ↦ normalize (x + v)` retracts a
nonzero ambient increment to the unit sphere, fixes a unit base point at zero increment, and the
normalized residual update is definitionally this retraction applied to the Euler increment
`h • F x`.  A tangent increment at a unit point cannot make the pre-normalized state zero, so the
step remains on the sphere without an extra nonzero premise.

Hard boundary: no theorem below identifies a finite residual step with an exact finite-time ODE
flow, gives a local truncation estimate, models generic LayerNorm, or identifies a trained model.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.GeneralizedDirectedLoheField

namespace Foundation.Rung0

open Foundation.Meta
open NormedSpace
open scoped RealInnerProductSpace

section RetractionEuler

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Normalize an ambient increment from a sphere base point.  This is total in Lean, but its
sphere-valued guarantee requires the pre-normalized vector to be nonzero. -/
noncomputable def sphereRetraction (x v : E) : E :=
  normalize (x + v)

/-- A nonzero retraction input lands exactly on the unit sphere. -/
theorem norm_sphereRetraction (x v : E) (hne : x + v ≠ 0) :
    ‖sphereRetraction x v‖ = 1 := by
  exact norm_normalize hne

/-- At zero tangent increment, normalization fixes every unit base point. -/
theorem sphereRetraction_zero (x : E) (hx : ‖x‖ = 1) :
    sphereRetraction x 0 = x := by
  simp [sphereRetraction, normalize_eq_self_of_norm_eq_one hx]

/-- The finite normalized residual update. -/
noncomputable def normalizedResidualUpdate (h : ℝ) (F : E → E) (x : E) : E :=
  normalize (x + h • F x)

/-- Exact discrete algorithmic identity: normalized residual addition is retraction Euler. -/
theorem normalizedResidualUpdate_eq_retractionEuler
    (h : ℝ) (F : E → E) (x : E) :
    normalizedResidualUpdate h F x = sphereRetraction x (h • F x) := by
  rfl

/-- A tangent increment at an inner-product unit point cannot cancel its base point. -/
theorem add_smul_ne_zero_of_unit_tangent
    (x u : E) (h : ℝ)
    (hx : inner ℝ x x = 1) (hu : inner ℝ u x = 0) :
    x + h • u ≠ 0 := by
  intro hzero
  have hi : inner ℝ (x + h • u) x = 1 := by
    rw [inner_add_left, inner_smul_left, hx, hu]
    norm_num
  rw [hzero] at hi
  simp at hi

/-- Retraction Euler preserves the unit sphere for a tangent field, for every finite step size.
This is a discrete normalization fact, not an accuracy or continuous-flow statement. -/
theorem norm_normalizedResidualUpdate_of_tangent
    (h : ℝ) (F : E → E) (x : E)
    (hx : inner ℝ x x = 1) (hF : inner ℝ (F x) x = 0) :
    ‖normalizedResidualUpdate h F x‖ = 1 := by
  rw [normalizedResidualUpdate_eq_retractionEuler]
  exact norm_sphereRetraction x (h • F x)
    (add_smul_ne_zero_of_unit_tangent x (F x) h hx hF)

/-- A zero Euler step fixes a norm-one base point exactly. -/
theorem normalizedResidualUpdate_zero_step
    (F : E → E) (x : E) (hx : ‖x‖ = 1) :
    normalizedResidualUpdate 0 F x = x := by
  rw [normalizedResidualUpdate_eq_retractionEuler]
  simpa using sphereRetraction_zero x hx

/-! ### Quadratic geometric defect of the retraction step -/

/-- Orthogonality removes the linear cross term from the squared norm of a tangent Euler step. -/
theorem norm_sq_add_smul_of_unit_tangent
    (x u : E) (h : ℝ)
    (hx : inner ℝ x x = 1) (hu : inner ℝ u x = 0) :
    ‖x + h • u‖ ^ 2 = 1 + h ^ 2 * ‖u‖ ^ 2 := by
  calc
    ‖x + h • u‖ ^ 2 = inner ℝ (x + h • u) (x + h • u) :=
      (real_inner_self_eq_norm_sq _).symm
    _ = 1 + h ^ 2 * ‖u‖ ^ 2 := by
      have hux : inner ℝ x u = 0 := by
        rw [real_inner_comm]
        exact hu
      rw [inner_add_add_self]
      simp only [real_inner_smul_left, real_inner_smul_right, hx, hu, hux,
        real_inner_self_eq_norm_sq, mul_zero, add_zero]
      simp [norm_smul, mul_pow, sq_abs]

/-- For a nonzero vector, normalization changes only its radial length. -/
theorem norm_normalize_sub_self (y : E) (hy : y ≠ 0) :
    ‖normalize y - y‖ = |1 - ‖y‖| := by
  have hn : 0 < ‖y‖ := norm_pos_iff.mpr hy
  have hsub : normalize y - y = (‖y‖⁻¹ - 1) • y := by
    simp [NormedSpace.normalize, sub_smul]
  rw [hsub, norm_smul]
  have hdiv : ‖y‖⁻¹ - 1 = (1 - ‖y‖) / ‖y‖ := by
    field_simp
  rw [hdiv, Real.norm_eq_abs, abs_div, abs_of_pos hn]
  field_simp

/-- The sphere retraction differs from its ambient tangent Euler state by at most
`(1/2) h² ‖u‖²`.  This is a geometric one-step defect bound, not an ODE local truncation theorem:
no exact continuous flow appears in the statement. -/
theorem sphereRetraction_euler_defect_le
    (x u : E) (h : ℝ)
    (hx : inner ℝ x x = 1) (hu : inner ℝ u x = 0) :
    ‖sphereRetraction x (h • u) - (x + h • u)‖ ≤
      (1 / 2 : ℝ) * h ^ 2 * ‖u‖ ^ 2 := by
  have hne := add_smul_ne_zero_of_unit_tangent x u h hx hu
  have hsq := norm_sq_add_smul_of_unit_tangent x u h hx hu
  have hq : 0 ≤ h ^ 2 * ‖u‖ ^ 2 :=
    mul_nonneg (sq_nonneg h) (sq_nonneg ‖u‖)
  have hn : 1 ≤ ‖x + h • u‖ := by
    nlinarith [norm_nonneg (x + h • u)]
  rw [sphereRetraction, norm_normalize_sub_self _ hne,
    abs_of_nonpos (by linarith : 1 - ‖x + h • u‖ ≤ 0)]
  nlinarith [sq_nonneg (‖x + h • u‖ - 1)]

/-- The concrete normalized residual update has the same quadratic defect from its ambient Euler
state whenever the model write is tangent at a unit state. -/
theorem normalizedResidualUpdate_euler_defect_le
    (h : ℝ) (F : E → E) (x : E)
    (hx : inner ℝ x x = 1) (hF : inner ℝ (F x) x = 0) :
    ‖normalizedResidualUpdate h F x - (x + h • F x)‖ ≤
      (1 / 2 : ℝ) * h ^ 2 * ‖F x‖ ^ 2 := by
  rw [normalizedResidualUpdate_eq_retractionEuler]
  exact sphereRetraction_euler_defect_le x (F x) h hx hF

end RetractionEuler

section DirectedLoheStep

variable {ι E : Type*} [Fintype ι]
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- One token's exact normalized residual step under a generalized directed Lohe field. -/
noncomputable def generalizedDirectedLoheRetractionStep
    (a : (ι → E) → ι → ι → ℝ) (B : ι → ι → E →L[ℝ] E)
    (h : ℝ) (x : ι → E) (i : ι) : E :=
  sphereRetraction (x i) (h • generalizedDirectedLoheField a B x i)

/-- The directed Lohe residual step is exactly retraction Euler for its tangent field. -/
theorem generalizedDirectedLoheRetractionStep_eq
    (a : (ι → E) → ι → ι → ℝ) (B : ι → ι → E →L[ℝ] E)
    (h : ℝ) (x : ι → E) (i : ι) :
    generalizedDirectedLoheRetractionStep a B h x i =
      normalize (x i + h • generalizedDirectedLoheField a B x i) := by
  rfl

/-- Every generalized directed Lohe retraction step remains on the unit sphere. -/
theorem norm_generalizedDirectedLoheRetractionStep
    (a : (ι → E) → ι → ι → ℝ) (B : ι → ι → E →L[ℝ] E)
    (h : ℝ) (x : ι → E) (i : ι)
    (hi : inner ℝ (x i) (x i) = 1) :
    ‖generalizedDirectedLoheRetractionStep a B h x i‖ = 1 := by
  exact norm_sphereRetraction _ _
    (add_smul_ne_zero_of_unit_tangent _ _ _ hi
      (generalizedDirectedLoheField_tangent a B x i hi))

/-- A generalized directed Lohe retraction step has quadratic geometric defect from its ambient
tangent Euler state.  This still makes no comparison with an exact ODE flow. -/
theorem generalizedDirectedLoheRetractionStep_euler_defect_le
    (a : (ι → E) → ι → ι → ℝ) (B : ι → ι → E →L[ℝ] E)
    (h : ℝ) (x : ι → E) (i : ι)
    (hi : inner ℝ (x i) (x i) = 1) :
    ‖generalizedDirectedLoheRetractionStep a B h x i -
        (x i + h • generalizedDirectedLoheField a B x i)‖ ≤
      (1 / 2 : ℝ) * h ^ 2 * ‖generalizedDirectedLoheField a B x i‖ ^ 2 := by
  exact sphereRetraction_euler_defect_le _ _ h hi
    (generalizedDirectedLoheField_tangent a B x i hi)

end DirectedLoheStep

/-! ## Node metadata -/

def node_normalizedResidualUpdate_eq_retractionEuler : NodeMeta :=
  { decl := ``normalizedResidualUpdate_eq_retractionEuler, rung := 0, kind := .proven, root := .mathematics,
    title := "Normalized residual addition is exactly a sphere retraction-Euler step; no exact ODE-flow claim",
    paper := "docs/intake/TRANSFORMER_LOHE_2026-08-18/README.md; LMHYP-0023" }

def node_norm_normalizedResidualUpdate_of_tangent : NodeMeta :=
  { decl := ``norm_normalizedResidualUpdate_of_tangent, rung := 0, kind := .proven, root := .mathematics,
    title := "Retraction Euler preserves the unit sphere for every tangent finite increment",
    paper := "docs/intake/TRANSFORMER_LOHE_2026-08-18/README.md; LMHYP-0023" }

def node_norm_generalizedDirectedLoheRetractionStep : NodeMeta :=
  { decl := ``norm_generalizedDirectedLoheRetractionStep, rung := 0, kind := .proven, root := .unrooted,
    title := "A generalized directed Lohe tangent field gives an exact sphere-valued normalized residual step",
    paper := "docs/intake/TRANSFORMER_LOHE_2026-08-18/README.md; LMHYP-0023" }

end Foundation.Rung0
