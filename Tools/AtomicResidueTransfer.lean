/-
Finite hidden-state reductions at the Module 99 interface. Standalone checks,
outside the production registry. No assumption that a PDB ensemble is Gibbs.
Run with lake env lean -DwarningAsError=true Tools/AtomicResidueTransfer.lean.
-/
import Foundation.Rung0_Substrate.GibbsMetric
import Foundation.Rung0_Substrate.HellmannFeynman
import Foundation.Rung0_Substrate.FiniteNonequilibriumFreeEnergy
import Foundation.Rung3_Biology.LivingPeptideCliffordRotorsAndKineticAnnealing

set_option autoImplicit false
noncomputable section
namespace AtomicResidueTransfer
open Foundation.Rung0
open Foundation.Rung0.FiniteNonequilibriumFreeEnergy
open Foundation.Rung0.CliffordMotherPrimitive (R_U1 R_U1_eq_R0)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1)
open Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing
  (edgeClrPotential edgeClrPotential_hasDerivAt_K)

variable {H : Type*} [Fintype H] [Nonempty H]

omit [Nonempty H] in
/-- The unit removed by GibbsMetric has log weight -βF. Its states use counting measure. -/
theorem unit_log_weight {X : Type*} (β : ℝ) (hβ : 0 < β) (E : X × H → ℝ) (x : X) :
    unitFree β (fun p => -E p) x =
      -β * equilibriumFreeEnergy β (fun i => E (x, i)) := by
  unfold unitFree equilibriumFreeEnergy gibbsPartition
  simp only [mul_neg, neg_mul]
  field_simp

/-- Negative microscopic energy for a visible living edge at fixed geometry.
Hidden states may have different background energies and alignments. Neither of
these inputs varies with K. The energy scale and coordination are shared. -/
def score (r Λ : ℝ) (U c : H → ℝ) (K : ℝ) (i : H) : ℝ :=
  -(U i + Λ * edgeClrPotential r (c i) K)

def effectiveAlignment (β r Λ : ℝ) (U c : H → ℝ) (K : ℝ) : ℝ :=
  gibbsMeanOf β (score r Λ U c K) c

omit [Fintype H] [Nonempty H] in
private theorem score_deriv (r Λ : ℝ) (U c : H → ℝ) (K : ℝ) (i : H) :
    HasDerivAt (fun k => score r Λ U c k i)
      (Λ * R_U1 K * c i + -(Λ * (2 * K / r))) K := by
  have h := (((edgeClrPotential_hasDerivAt_K one_ne_zero r (c i) K).const_mul Λ).const_add (U i)).neg
  unfold score
  convert h using 1
  unfold alignedCliffordCLR_U1
  ring

/-- Exact free-energy gradient for a finite conditional ensemble. With mobility η/Λ
and positive Λ, the reduced rate is the living CLR evaluated at the conditional mean. -/
theorem reduced_gradient (β r Λ : ℝ) (hβ : 0 < β) (U c : H → ℝ) (K : ℝ) :
    HasDerivAt (fun k => equilibriumFreeEnergy β (fun i => -score r Λ U c k i))
      (-Λ * alignedCliffordCLR_U1 1 r (effectiveAlignment β r Λ U c K) K) K := by
  have h := gibbsFree_hasDerivAt β hβ.ne' (score r Λ U c)
    (fun i => Λ * R_U1 K * c i + -(Λ * (2 * K / r))) K (score_deriv r Λ U c K)
  have hm := gibbsMeanOf_add β (score r Λ U c K)
    (fun i => Λ * R_U1 K * c i) (fun _ => -(Λ * (2 * K / r)))
  rw [gibbsMeanOf_smul, gibbsMeanOf_const] at hm
  unfold equilibriumFreeEnergy gibbsPartition
  simp only [neg_mul_neg]
  convert h using 1
  rw [neg_div, ← gibbsMeanOf, hm]
  unfold alignedCliffordCLR_U1 effectiveAlignment
  ring

/-- With positive scale, rescale by the same mobility as the living edge. -/
theorem reduced_clr_rate (β η r Λ : ℝ) (hβ : 0 < β) (hΛ : 0 < Λ) (U c : H → ℝ) (K : ℝ) :
    -(η / Λ) * deriv (fun k => equilibriumFreeEnergy β (fun i => -score r Λ U c k i)) K =
      alignedCliffordCLR_U1 η r (effectiveAlignment β r Λ U c K) K := by
  rw [(reduced_gradient β r Λ hβ U c K).deriv]
  unfold alignedCliffordCLR_U1
  field_simp

/-- Exact response lost by freezing the hidden-state average as a function of K.
This derivative need not vanish even if each microscopic alignment is constant. -/
theorem alignment_susceptibility (β r Λ : ℝ) (U c : H → ℝ) (K : ℝ) :
    HasDerivAt (effectiveAlignment β r Λ U c)
      (β * Λ * R_U1 K * gibbsCov β (score r Λ U c K) c c) K := by
  have h := gibbsLossGrad_hasDerivAt β (score r Λ U c)
    (fun i => Λ * R_U1 K * c i + -(Λ * (2 * K / r))) c K (score_deriv r Λ U c K)
  rw [gibbsCov_symm, gibbsCov_add_left, gibbsCov_smul_left, gibbsCov_const_left] at h
  convert h using 1
  ring

theorem response_positive (β r Λ K : ℝ) (U c : H → ℝ)
    (hβ : 0 < β) (hΛ : 0 < Λ) (hK : 0 < K)
    (hv : 0 < gibbsCov β (score r Λ U c K) c c) :
    0 < deriv (effectiveAlignment β r Λ U c) K := by
  rw [(alignment_susceptibility β r Λ U c K).deriv, R_U1_eq_R0]
  exact mul_pos (mul_pos (mul_pos hβ hΛ)
    (div_pos (Foundation.Bessel.I1_pos K hK) (Foundation.Bessel.I0_pos K))) hv

/-- Monotonicity under an arbitrary common shift, proved directly on the partition sum. -/
theorem marginal_upper (β : ℝ) (hβ : 0 < β) (E G : H → ℝ) (a : ℝ)
    (h : ∀ i, G i ≤ E i + a) :
    equilibriumFreeEnergy β G ≤ equilibriumFreeEnergy β E + a := by
  have hz : Real.exp (-β * a) * gibbsPartition β E ≤ gibbsPartition β G := by
    unfold gibbsPartition
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i _
    rw [← Real.exp_add, Real.exp_le_exp]
    nlinarith [mul_le_mul_of_nonneg_left (h i) hβ.le]
  have hl := Real.log_le_log (mul_pos (Real.exp_pos _) (gibbsPartition_positive β E)) hz
  rw [Real.log_mul (Real.exp_pos _).ne' (gibbsPartition_positive β E).ne', Real.log_exp] at hl
  unfold equilibriumFreeEnergy
  field_simp
  linarith

/-- Pointwise errors after removing one global offset preserve the sign of any
larger energy gap. No assumption of a shared hidden-state set between shapes.
Within each shape the two microscopic descriptions use the same hidden states. -/
theorem ranking_survives {J : Type*} [Fintype J] [Nonempty J]
    (β : ℝ) (hβ : 0 < β) (Ex Gx : H → ℝ) (Ey Gy : J → ℝ) (a εx εy : ℝ)
    (hx : ∀ i, |Gx i - Ex i - a| ≤ εx) (hy : ∀ i, |Gy i - Ey i - a| ≤ εy)
    (gap : εx + εy < equilibriumFreeEnergy β Ey - equilibriumFreeEnergy β Ex) :
    equilibriumFreeEnergy β Gx < equilibriumFreeEnergy β Gy := by
  have h1 := marginal_upper β hβ Ex Gx (a + εx) (fun i => by linarith [(abs_le.mp (hx i)).2])
  have h2 := marginal_upper β hβ Gy Ey (εy - a) (fun i => by linarith [(abs_le.mp (hy i)).1])
  linarith

#print axioms unit_log_weight
#print axioms reduced_gradient
#print axioms reduced_clr_rate
#print axioms alignment_susceptibility
#print axioms response_positive
#print axioms marginal_upper
#print axioms ranking_survives
end AtomicResidueTransfer
