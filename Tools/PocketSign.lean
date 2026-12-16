/-
A contact score u lies in [0,1]. An attractive edge uses alignment u,
a repulsive edge uses 1-u. The weight is nonnegative in both cases.
The subtracted reference d is independent of u and K within a comparison.
The order results concern a common instantaneous K or separately minimized
energies. They do not compare arbitrary unequal strengths along trajectories.
-/
import Foundation.Rung3_Biology.LivingPeptideCliffordRotorsAndKineticAnnealing

set_option autoImplicit false
noncomputable section
namespace PocketSign
open Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing
  (edgeClrPotential log_I0_nonneg log_I0_pos edgeClrPotential_unique_min_subcrit
   edgeClrPotential_unique_min_supercrit)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1_existsUnique_iff)

def cost (w d c K : ℝ) : ℝ := w * edgeClrPotential 6 c K - d

variable {w K a b : ℝ}

theorem alignment_order (hw : 0 ≤ w) (d : ℝ) (hK : 0 ≤ K) (hab : a ≤ b) :
    cost w d b K ≤ cost w d a K := by
  unfold cost edgeClrPotential
  exact sub_le_sub_right (mul_le_mul_of_nonneg_left
    (sub_le_sub_left (mul_le_mul_of_nonneg_right hab (log_I0_nonneg hK)) _) hw) d

/-- At positive weight and strength, increasing alignment strictly lowers cost. -/
theorem alignment_strict (hw : 0 < w) (d : ℝ) (hK : 0 < K) (hab : a < b) :
    cost w d b K < cost w d a K := by
  unfold cost edgeClrPotential
  exact sub_lt_sub_right (mul_lt_mul_of_pos_left
    (sub_lt_sub_left (mul_lt_mul_of_pos_right hab (log_I0_pos hK)) _) hw) d

theorem fixed_signs (hw : 0 ≤ w) (d : ℝ) (hK : 0 ≤ K) :
    AntitoneOn (fun u => cost w d u K) (Set.Icc (0 : ℝ) 1) ∧
    MonotoneOn (fun u => cost w d (1-u) K) (Set.Icc (0 : ℝ) 1) :=
  ⟨fun _ _ _ _ h => alignment_order hw d hK h,
   fun _ _ _ _ h => alignment_order hw d hK (sub_le_sub_left h 1)⟩

def Optimal (c x : ℝ) : Prop :=
  0 ≤ x ∧ ∀ y : ℝ, 0 ≤ y → edgeClrPotential 6 c x ≤ edgeClrPotential 6 c y

/-- Both branches of the actual living law attain the minimum over K ≥ 0.
At the critical value the minimizing strength is zero. -/
theorem exists_optimal (ha : 0 ≤ a) : ∃ x, Optimal a x := by
  have h6 : (0 : ℝ) < 6 := by norm_num
  rcases le_or_gt (a * 6) 4 with h | h
  · refine ⟨0, le_rfl, fun y hy => ?_⟩
    rcases hy.eq_or_lt with rfl | hp
    · exact le_rfl
    · exact (edgeClrPotential_unique_min_subcrit h6 ha h hp).le
  · have hap : 0 < a := by linarith
    obtain ⟨x, ⟨hx, he⟩, _⟩ :=
      (alignedCliffordCLR_U1_existsUnique_iff one_pos h6 hap).2 h
    refine ⟨x, hx.le, fun y hy => ?_⟩
    rcases eq_or_ne y x with rfl | hne
    · exact le_rfl
    · exact ((edgeClrPotential_unique_min_supercrit one_pos h6 hap hx he).1 y hy hne).le

/-- Comparing optima allows different strengths on the two sides. -/
theorem optimum_order (hw : 0 ≤ w) (d : ℝ) (hab : a ≤ b) {x y : ℝ}
    (hx : Optimal a x) (hy : Optimal b y) :
    cost w d b y ≤ cost w d a x := by
  refine le_trans ?_ (alignment_order hw d hx.1 hab)
  exact sub_le_sub_right (mul_le_mul_of_nonneg_left (hy.2 x hx.1) hw) d

/-- Both signs persist under minimization. Weak order allows flat regions
when different alignments share the zero optimum. -/
theorem minimum_signs (hw : 0 ≤ w) (d : ℝ) (opt : ℝ → ℝ)
    (ho : ∀ c ∈ Set.Icc (0 : ℝ) 1, Optimal c (opt c)) :
    AntitoneOn (fun u => cost w d u (opt u)) (Set.Icc (0 : ℝ) 1) ∧
    MonotoneOn (fun u => cost w d (1-u) (opt (1-u))) (Set.Icc (0 : ℝ) 1) := by
  have comp : ∀ u ∈ Set.Icc (0 : ℝ) 1, 1-u ∈ Set.Icc (0 : ℝ) 1 :=
    fun _ hu => ⟨sub_nonneg.mpr hu.2, sub_le_self _ hu.1⟩
  exact ⟨fun u hu v hv h => optimum_order hw d h (ho u hu) (ho v hv),
    fun u hu v hv h => optimum_order hw d (sub_le_sub_left h 1)
      (ho _ (comp v hv)) (ho _ (comp u hu))⟩

#print axioms alignment_order
#print axioms alignment_strict
#print axioms fixed_signs
#print axioms exists_optimal
#print axioms optimum_order
#print axioms minimum_signs

end PocketSign
