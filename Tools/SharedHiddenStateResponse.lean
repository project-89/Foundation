/-
Analytical extension of the atomic transfer audit. Two additive Module 99 edges
can interact through an equilibrium hidden variable. No new data or fitted terms.
-/
import Foundation.Rung0_Substrate.GibbsMetric
import Foundation.Rung3_Biology.LivingPeptideCliffordRotorsAndKineticAnnealing

set_option autoImplicit false
noncomputable section
namespace SharedHiddenStateResponse
open Foundation.Rung0
open Foundation.Rung0.CliffordMotherPrimitive (R_U1 R_U1_eq_R0)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1)
open Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing
  (edgeClrPotential edgeClrPotential_hasDerivAt_K)

variable {H : Type*} [Fintype H] [Nonempty H]

/-- Negative energy at fixed geometry. Each edge has its own coupling, and
neither edge's microscopic alignment depends explicitly on the other coupling. -/
def joint (U a b : H → ℝ) (r s A B K L : ℝ) (i : H) : ℝ :=
  -(U i + A * edgeClrPotential r (a i) K + B * edgeClrPotential s (b i) L)

/-- How the first edge's reduced CLR velocity changes with the second coupling.
The two edges enter the energy additively. The covariance is conditional on both. -/
theorem cross_response (β η : ℝ) (U a b : H → ℝ) (r s A B K L : ℝ) :
    HasDerivAt (fun l => alignedCliffordCLR_U1 η r
        (gibbsMeanOf β (joint U a b r s A B K l) a) K)
      ((η * β * B * R_U1 K * R_U1 L) *
        gibbsCov β (joint U a b r s A B K L) a b) L := by
  have du (i : H) : HasDerivAt (fun l => joint U a b r s A B K l i)
      (B * R_U1 L * b i + -(B * (2 * L / s))) L := by
    have h := (((edgeClrPotential_hasDerivAt_K one_ne_zero s (b i) L).const_mul B).const_add
      (U i + A * edgeClrPotential r (a i) K)).neg
    unfold joint
    convert h using 1
    unfold alignedCliffordCLR_U1
    ring
  have h := gibbsLossGrad_hasDerivAt β (joint U a b r s A B K)
    (fun i => B * R_U1 L * b i + -(B * (2 * L / s))) a L du
  rw [gibbsCov_symm, gibbsCov_add_left, gibbsCov_smul_left, gibbsCov_const_left,
      gibbsCov_symm β _ b a] at h
  unfold alignedCliffordCLR_U1
  convert (((h.mul_const (R_U1 K)).sub_const (2 * K / r)).const_mul η) using 1
  ring

theorem positive_multiplier {β η B K L : ℝ} (hβ : 0 < β) (hη : 0 < η)
    (hB : 0 < B) (hK : 0 < K) (hL : 0 < L) :
    0 < η * β * B * R_U1 K * R_U1 L := by
  have pos (x : ℝ) (hx : 0 < x) : 0 < R_U1 x := by
    rw [R_U1_eq_R0]
    exact div_pos (Foundation.Bessel.I1_pos x hx) (Foundation.Bessel.I0_pos x)
  exact mul_pos (mul_pos (mul_pos (mul_pos hη hβ) hB) (pos K hK)) (pos L hL)

/-- With two hidden states the covariance sign is set by whether their two
alignment differences have equal or opposite signs. The prefactor is positive. -/
theorem two_state_covariance (β : ℝ) (u a b : Bool → ℝ) :
    ∃ p : ℝ, 0 < p ∧ gibbsCov β u a b =
      p * (a true - a false) * (b true - b false) := by
  let x := Real.exp (β * u true)
  let y := Real.exp (β * u false)
  have hx : 0 < x := Real.exp_pos _
  have hy : 0 < y := Real.exp_pos _
  refine ⟨x * y / (x + y)^2, by positivity, ?_⟩
  simp only [gibbsCov, gibbsMeanOf, Fintype.sum_bool]
  dsimp [x, y] at *
  field_simp
  ring

#print axioms cross_response
#print axioms positive_multiplier
#print axioms two_state_covariance
end SharedHiddenStateResponse
