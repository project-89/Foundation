/-
At a balanced star the local thermal generator is the symmetric discrete
Laplacian for one phase interval. Couplings and exterior phases are advanced
synchronously from the old state. The spectral identity is conditional on
this update order and thermal rule. The exterior clock and the central clock
are permitted to differ.
-/
import Foundation.Rung0_Substrate.FinitePhaseGridGeneratorConsistency

set_option autoImplicit false
noncomputable section
namespace BalancedClock
open Real Set
open Foundation.Rung0.FinitePhaseGridGeneratorConsistency

theorem zero_field (k θ : ℝ) :
    k * cos θ + k * cos (θ - π/2) + k * cos (θ - π) + k * cos (θ - 3*π/2) = 0 := by
  rw [show θ - 3*π/2 = θ - π/2 - π by ring, cos_sub_pi, cos_sub_pi]
  ring

/-- The opposing probe torques cancel from the alternating contrast.
B is the exterior mobility times the sampling interval. -/
theorem exterior_scale (B k x y f₀ f₁ f₂ f₃ : ℝ)
    (hf : f₀ - f₁ + f₂ - f₃ ≠ 0) :
    (B * (f₀ + k*y) - B * (f₁ - k*x) + B * (f₂ - k*y) - B * (f₃ + k*x)) /
      (f₀ - f₁ + f₂ - f₃) = B := by
  apply (div_eq_iff hf).mpr
  ring

def factor (d : ℝ) := 2 * (1 - cos d) / d^2

theorem factor_pos {d : ℝ} (hd : 0 < d) (hπ : d ≤ π) : 0 < factor d := by
  have h := cos_lt_cos_of_nonneg_of_le_pi (le_refl 0) hπ hd
  rw [cos_zero] at h
  exact div_pos (mul_pos (by norm_num) (sub_pos.mpr h)) (sq_pos_of_pos hd)

/-- Unit temperature, zero angular energy and nearest-neighbor thermal moves. -/
def flat (μ d : ℝ) (f : ℝ → ℝ) (x : ℝ) :=
  localJumpGenerator (thermalEdgeRate μ 1 d (fun _ => 0) x (x+d))
    (thermalEdgeRate μ 1 d (fun _ => 0) x (x-d)) (f x) (f (x+d)) (f (x-d))

theorem first_eigenfunctions (μ d x : ℝ) :
    flat μ d cos x = -(μ * factor d) * cos x ∧
    flat μ d sin x = -(μ * factor d) * sin x := by
  simp only [flat, localJumpGenerator, thermalEdgeRate, sub_self, mul_zero, exp_zero,
    one_mul, mul_one, factor, cos_add, cos_sub, sin_add, sin_sub]
  constructor <;> ring

/-- The finite weak equation for an eigen-observable gives a scalar ODE. -/
theorem moment_slope {ι : Type*} [Fintype ι] (p : ℝ → ι → ℝ) (θ : ι → ℝ)
    (μ d t : ℝ) (f : ℝ → ℝ)
    (weak : HasDerivAt (fun s => ∑ i, p s i * f (θ i))
      (∑ i, p t i * flat μ d f (θ i)) t)
    (eig : ∀ x, flat μ d f x = -(μ * factor d) * f x) :
    HasDerivAt (fun s => ∑ i, p s i * f (θ i))
      (-(μ * factor d) * ∑ i, p t i * f (θ i)) t := by
  convert weak using 1
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by rw [eig]; ring

/-- Integrate just over this phase interval, allowing later fields to move. -/
theorem decay {h : ℝ} (hh : 0 ≤ h) (a : ℝ) (u : ℝ → ℝ)
    (hu : ∀ t ∈ Icc 0 h, HasDerivAt u (-a * u t) t) :
    u h = exp (-a * h) * u 0 := by
  let g := fun t => exp (a*t) * u t
  have dg (t : ℝ) (ht : t ∈ Icc 0 h) : HasDerivAt g 0 t := by
    have de := ((hasDerivAt_id' t).const_mul a).exp
    unfold g
    convert de.mul (hu t ht) using 1
    ring
  have hc : ContinuousOn g (Icc 0 h) := fun t ht => (dg t ht).continuousAt.continuousWithinAt
  have w := constant_of_has_deriv_right_zero hc
    (fun t ht => (dg t (Ico_subset_Icc_self ht)).hasDerivWithinAt) h (right_mem_Icc.mpr hh)
  simp only [g, mul_zero, exp_zero, one_mul] at w
  rw [← w, ← mul_assoc, ← exp_add, neg_mul, neg_add_cancel, exp_zero, one_mul]

/-- Recover hμ from a nonzero vector. The phase step alone does not supply h. -/
theorem identify {d x y : ℝ} (B : ℝ) (hd : 0 < d) (hπ : d ≤ π)
    (hxy : x^2+y^2 ≠ 0) :
    let z := exp (-(B * factor d));
    -log (((z*x)^2+(z*y)^2)/(x^2+y^2)) / (2*factor d) = B := by
  dsimp only
  rw [mul_pow, mul_pow, ← mul_add, mul_div_cancel_right₀ _ hxy,
    Real.log_pow, log_exp]
  have hf := (factor_pos hd hπ).ne'
  norm_num
  field_simp

#print axioms zero_field
#print axioms exterior_scale
#print axioms factor_pos
#print axioms first_eigenfunctions
#print axioms moment_slope
#print axioms decay
#print axioms identify
end BalancedClock
