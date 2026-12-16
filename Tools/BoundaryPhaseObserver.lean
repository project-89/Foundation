/-
Pointwise observation of a hidden phase on a living lattice. The exterior
mobilities, all incident weights and the torques from other neighbors are
known at the observation time. The normalized residual extends to arbitrary
finite population means. The velocity law assumes no unknown drift or drive.
Exact angles are read modulo a full turn, with no claim about unwrapping
or time discretization.
-/
import Foundation.Rung0_Substrate.NonreciprocalFlow

set_option autoImplicit false
noncomputable section
namespace BoundaryPhaseObserver
open Foundation.Rung0
open Real (sin cos)

def residual (velocity peer μ k : ℝ) : ℝ := (velocity / μ - peer) / k

/-- Remove the known part of the exterior phase field before inverting.
The sum omits just the hidden vertex. -/
theorem residual_direct {n : ℕ} (K : Fin n → Fin n → ℝ)
    (φ : EuclideanSpace ℝ (Fin n)) (i center : Fin n) {μ : ℝ}
    (hμ : μ ≠ 0) (hk : K i center ≠ 0) :
    residual (μ * directPhaseComponent K i φ)
      (∑ j ∈ Finset.univ.erase center, K i j * sin (φ j - φ i)) μ (K i center) =
      sin (φ center - φ i) := by
  unfold residual directPhaseComponent
  rw [mul_div_cancel_left₀ _ hμ, ← Finset.add_sum_erase _ _ (Finset.mem_univ center),
    add_sub_cancel_right, mul_div_cancel_left₀ _ hk]

/-- Observed vector coordinates in cosine, sine order. -/
def observe (a b x y : ℝ) : ℝ × ℝ :=
  ((x * cos b - y * cos a) / sin (b - a),
   (x * sin b - y * sin a) / sin (b - a))

/-- Finite phase populations give the same linear observation on their first
moments. Weights need not be normalized for this identity. -/
theorem mean_residual {ι : Type*} [Fintype ι] (w θ : ι → ℝ) (a : ℝ) :
    (∑ j, w j * sin (θ j - a)) =
      (∑ j, w j * sin (θ j)) * cos a - (∑ j, w j * cos (θ j)) * sin a := by
  simp only [Real.sin_sub, mul_sub, ← mul_assoc, Finset.sum_sub_distrib, Finset.sum_mul]

/-- C,S may be arbitrary, including the first moments of a whole distribution.
No implication that they determine that distribution. -/
theorem recover_mean {a b : ℝ} (C S : ℝ) (hd : sin (b - a) ≠ 0) :
    observe a b (S * cos a - C * sin a) (S * cos b - C * sin b) = (C, S) := by
  rw [observe, Prod.mk.injEq]
  constructor <;> apply (div_eq_iff hd).mpr <;> rw [Real.sin_sub] <;> ring

theorem recover {a b : ℝ} (θ : ℝ) (hd : sin (b - a) ≠ 0) :
    observe a b (sin (θ - a)) (sin (θ - b)) = (cos θ, sin θ) := by
  rw [Real.sin_sub θ a, Real.sin_sub θ b]
  exact recover_mean _ _ hd

/-- Squared error in the raw reconstructed vector, before normalization.
The errors x,y are in the residuals, with the probe angles held exact. -/
def errorSq (a b C S x y : ℝ) : ℝ :=
  let z := observe a b (S * cos a - C * sin a + x) (S * cos b - C * sin b + y)
  (z.1 - C)^2 + (z.2 - S)^2

theorem error_identity {a b : ℝ} (C S x y : ℝ) (hd : sin (b - a) ≠ 0) :
    errorSq a b C S x y =
      (x^2 + y^2 - 2*x*y*cos (b - a)) / sin (b - a)^2 := by
  have h := recover_mean C S hd
  have hx := congrArg Prod.fst h
  have hy := congrArg Prod.snd h
  simp only [observe] at hx hy
  have shift (u v r s : ℝ) :
      ((r + x) * v - (s + y) * u) / sin (b - a) =
      (r * v - s * u) / sin (b - a) + (x * v - y * u) / sin (b - a) := by
    rw [← add_div]
    ring
  simp only [errorSq, observe, shift, hx, hy, add_sub_cancel_left, div_pow, ← add_div]
  congr 1
  rw [Real.cos_sub]
  linear_combination x^2 * Real.sin_sq_add_cos_sq b + y^2 * Real.sin_sq_add_cos_sq a

/-- Worst-case error amplification is controlled by the probe separation. -/
theorem error_bound {a b : ℝ} (C S x y : ℝ) (hd : sin (b - a) ≠ 0) :
    errorSq a b C S x y ≤ (x^2 + y^2) / (1 - |cos (b - a)|) := by
  have ht := Real.sin_sq_add_cos_sq (b - a)
  have hab := sq_abs (cos (b - a))
  have hpos : 0 < 1 - |cos (b - a)| := by
    nlinarith [sq_pos_of_ne_zero hd, sq_nonneg (1 - |cos (b - a)|)]
  have hcross : -(2*x*y*cos (b - a)) ≤ (x^2 + y^2) * |cos (b - a)| := by
    apply le_trans (neg_le_abs _)
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_right (abs_le.mpr (by
      constructor <;> nlinarith [sq_nonneg (x+y), sq_nonneg (x-y)])) (abs_nonneg _)
  rw [error_identity C S x y hd, div_le_div_iff₀ (sq_pos_of_ne_zero hd) hpos]
  calc
    _ ≤ ((x^2 + y^2) * (1 + |cos (b - a)|)) * (1 - |cos (b - a)|) :=
      mul_le_mul_of_nonneg_right (by linarith) hpos.le
    _ = _ := by rw [mul_assoc]; congr 1; nlinarith

/-- Collinear probes at zero cannot distinguish reflected center phases.
For θ = 0 the possibilities even have opposite cosine coordinates. -/
theorem collinear_ambiguity (θ : ℝ) :
    (sin (θ - 0), sin (θ - 0)) = (sin (Real.pi - θ - 0), sin (Real.pi - θ - 0)) ∧
    cos (Real.pi - θ) = -cos θ := by
  simp [Real.sin_pi_sub, Real.cos_pi_sub]

#print axioms residual_direct
#print axioms mean_residual
#print axioms recover_mean
#print axioms recover
#print axioms error_identity
#print axioms error_bound
#print axioms collinear_ambiguity
end BoundaryPhaseObserver
