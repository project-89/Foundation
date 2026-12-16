/-
Visibility of the second angular moment after a second step of the discrete law.
All statements are conditional on the stated preparation space. The observation
matrix is computed at the shared intermediate visible vector, not fitted from
trajectory outcomes. The determinant condition must be checked separately.
-/
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds

set_option autoImplicit false
noncomputable section
namespace HarmonicReadout

open Foundation.Rung0.CliffordMotherPrimitive (R_U1 R_U1_eq_R0)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1)

def visible (h r k c : ℝ) := k + h * alignedCliffordCLR_U1 1 r c k
def read (h r k k' : ℝ) := ((k' - k) / h + 2 * k / r) / R_U1 k

/-- A pair of consecutive strengths gives one component of the old mean direction. -/
theorem read_visible (h r k c : ℝ) (hh : 0 < h) (hk : 0 < k) :
    read h r k (visible h r k c) = c := by
  have hr : 0 < R_U1 k := by
    rw [R_U1_eq_R0]
    exact div_pos (Foundation.Bessel.I1_pos _ hk) (Foundation.Bessel.I0_pos _)
  unfold read visible alignedCliffordCLR_U1
  rw [add_sub_cancel_left, mul_div_cancel_left₀ _ hh.ne', one_mul, sub_add_cancel,
      mul_div_cancel_right₀ _ hr.ne']

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

/-- Fix the observed next strengths. A phase step followed by taking a mean
is a linear functional of the old masses at these fixed strengths. -/
theorem observation (L : V →ₗ[ℝ] ℝ) (base u v : V) (x y : ℝ) :
    L (base + x • u + y • v) - L base = L u * x + L v * y := by
  simp only [map_add, map_smul, smul_eq_mul]
  ring

/-- After the first two strengths in each direction specify the base, the third
strength gives a new mean in each direction. The two residuals recover the two
unknown coefficients when the observation matrix is invertible. -/
theorem recover_second (F G : V →ₗ[ℝ] ℝ) (base u v : V) (x y : ℝ)
    (hd : F u * G v - F v * G u ≠ 0) :
    let p := base + x • u + y • v
    let a := F p - F base
    let b := G p - G base
    ((a * G v - F v * b) / (F u * G v - F v * G u),
      (F u * b - a * G u) / (F u * G v - F v * G u)) = (x, y) := by
  dsimp only
  rw [observation F, observation G]
  rw [Prod.mk.injEq]
  constructor <;> apply (div_eq_iff hd).mpr <;> ring

/-- Moving along a hidden direction that survives both observations destroys
uniqueness if both preparations are admissible. -/
theorem unobservable (F G : V →ₗ[ℝ] ℝ) (p v : V) (hv : v ≠ 0)
    (hf : F v = 0) (hg : G v = 0) :
    p + v ≠ p ∧ F (p + v) = F p ∧ G (p + v) = G p := by
  simp [hv, hf, hg]

#print axioms read_visible
#print axioms observation
#print axioms recover_second
#print axioms unobservable
end HarmonicReadout
