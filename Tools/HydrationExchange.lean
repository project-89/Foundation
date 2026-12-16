/-
At one polar site the exposed fraction stays with water. Only the buried
fraction can use internal directional satisfaction. The remainder is a
deficit. The comparison between structures requires sitewise coverage.
It makes no prediction of which geometry the chain will select.

During a CLR step only, geometry and the energy reference stay fixed.
Strength evolves under the existing alignment-dependent rotor law.
All statements concern exact reals.
-/
import Tools.PeptideWater

set_option autoImplicit false
noncomputable section
namespace HydrationExchange

def exposure (B : ℝ) : ℝ := 1 - B
def credit (B I : ℝ) : ℝ := min B I
def deficit (B I : ℝ) : ℝ := max 0 (B - I)

section Site
variable {B I : ℝ}

/-- The previous shell occupancy and directional partner scores give
admissible burial and internal satisfaction, including no partners. -/
theorem fractions {A : Type*} [Fintype A] {s : ℝ} (hs : 0 ≤ s)
    (b : A → ℝ) (hb : ∀ j, b j ∈ Set.Icc (0 : ℝ) 1) :
    s / (6 + s) ∈ Set.Icc (0 : ℝ) 1 ∧
    1 - (∏ j, (1 - b j)) ∈ Set.Icc (0 : ℝ) 1 := by
  obtain ⟨hB, hu⟩ := PeptideWater.water_fractions hs b hb
  exact ⟨hB, sub_nonneg.mpr hu.2, sub_le_self _ hu.1⟩

theorem credit_mem (hB : B ∈ Set.Icc (0 : ℝ) 1) (hI : I ∈ Set.Icc (0 : ℝ) 1) :
    credit B I ∈ Set.Icc (0 : ℝ) 1 :=
  ⟨le_min hB.1 hI.1, (min_le_left B I).trans hB.2⟩

theorem partition (hB : B ∈ Set.Icc (0 : ℝ) 1) (hI : I ∈ Set.Icc (0 : ℝ) 1) :
    0 ≤ exposure B ∧ 0 ≤ credit B I ∧ 0 ≤ deficit B I ∧
    exposure B + credit B I + deficit B I = 1 := by
  refine ⟨sub_nonneg.mpr hB.2, (credit_mem hB hI).1, le_max_left _ _, ?_⟩
  unfold exposure credit deficit
  rcases le_total B I with h | h
  · rw [min_eq_left h, max_eq_left (sub_nonpos.mpr h)]
    ring
  · rw [min_eq_right h, max_eq_right (sub_nonneg.mpr h)]
    ring

/-- Sitewise upper bound by the previous independent product charge. -/
theorem deficit_bounds (hB : B ∈ Set.Icc (0 : ℝ) 1) (hI : I ∈ Set.Icc (0 : ℝ) 1) :
    0 ≤ deficit B I ∧ deficit B I ≤ B * (1 - I) := by
  refine ⟨le_max_left _ _, max_le (mul_nonneg hB.1 (sub_nonneg.mpr hI.2)) ?_⟩
  linarith only [mul_nonneg (sub_nonneg.mpr hB.2) hI.1]

theorem deficit_pos_iff : 0 < deficit B I ↔ I < B := by
  simp [deficit]

theorem unpaired (hB : 0 < B) : deficit B 0 = B ∧ 0 < deficit B 0 := by
  exact ⟨by simp [deficit, hB.le], deficit_pos_iff.mpr hB⟩

end Site

/-- Either the entire buried fraction is satisfied in the final geometry or the
increase in satisfaction covers the increase in burial. This disjunction
is necessary and sufficient for that site's deficit to stay level or fall. -/
theorem deficit_le_iff {B₀ I₀ B₁ I₁ : ℝ} :
    deficit B₁ I₁ ≤ deficit B₀ I₀ ↔ B₁ ≤ I₁ ∨ B₁ - B₀ ≤ I₁ - I₀ := by
  unfold deficit
  rw [max_le_iff, and_iff_right (le_max_left _ _), le_max_iff, sub_nonpos]
  apply or_congr_right
  constructor <;> intro h <;> linarith

/-- Subscripts 0 and 1 denote open and compact. Checking only newly
buried sites would miss any loss of partners at the other sites.
This comparison concerns the deficit alone, excluding transient lag. -/
theorem compact_sum_le {A : Type*} [Fintype A] (B₀ I₀ B₁ I₁ : A → ℝ)
    (hmore : ∀ i, B₀ i < B₁ i → B₁ i ≤ I₁ i ∨ B₁ i - B₀ i ≤ I₁ i - I₀ i)
    (hrest : ∀ i, B₁ i ≤ B₀ i → deficit (B₁ i) (I₁ i) ≤ deficit (B₀ i) (I₀ i)) :
    (∑ i, deficit (B₁ i) (I₁ i)) ≤ ∑ i, deficit (B₀ i) (I₀ i) := by
  refine Finset.sum_le_sum fun i _ => ?_
  rcases lt_or_ge (B₀ i) (B₁ i) with h | h
  · exact deficit_le_iff.mpr (hmore i h)
  · exact hrest i h

section Coupling
open RotorBondStep (step step_mem descent)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1_existsUnique_iff)
open Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing
  (edgeClrPotential edgeClrPotential_unique_min_subcrit edgeClrPotential_unique_min_supercrit)

/-- The reference minimizes the potential over nonnegative strengths.
It may be zero even though a live step starts from positive strength. -/
def Minimizer (e k : ℝ) : Prop :=
  0 ≤ k ∧ ∀ x : ℝ, 0 ≤ x → edgeClrPotential 6 e k ≤ edgeClrPotential 6 e x

theorem exists_minimizer {e : ℝ} (he : 0 ≤ e) : ∃ k, Minimizer e k := by
  have hr : (0 : ℝ) < 6 := by norm_num
  rcases le_or_gt (e * 6) 4 with h | h
  · refine ⟨0, le_rfl, fun x hx => ?_⟩
    rcases hx.eq_or_lt with h0 | hp
    · exact h0 ▸ le_rfl
    · exact (edgeClrPotential_unique_min_subcrit hr he h hp).le
  · have hp : 0 < e := by linarith
    obtain ⟨k, ⟨hk, heq⟩, _⟩ := (alignedCliffordCLR_U1_existsUnique_iff one_pos hr hp).2 h
    refine ⟨k, hk.le, fun x hx => ?_⟩
    rcases eq_or_ne x k with rfl | hne
    · exact le_rfl
    · exact ((edgeClrPotential_unique_min_supercrit one_pos hr hp hk heq).1 x hx hne).le

def lag (e K k : ℝ) : ℝ :=
  1.60 * (edgeClrPotential 6 e K - edgeClrPotential 6 e k)

theorem lag_nonneg {e K k : ℝ} (hk : Minimizer e k) (hK : 0 ≤ K) : 0 ≤ lag e K k :=
  mul_nonneg (by norm_num) (sub_nonneg.mpr (hk.2 K hK))

/-- Holding geometry fixed, subtracting the equilibrium reference leaves
the exact weighted potential drop unchanged. A nonzero CLR step spends
at least the stated positive amount of lag. -/
theorem lag_step {B I K k : ℝ} (hB : B ∈ Set.Icc (0 : ℝ) 1)
    (hI : I ∈ Set.Icc (0 : ℝ) 1) (hk : Minimizer (credit B I) k)
    (hK : K ∈ Set.Ioc (0 : ℝ) 3) :
    let e := credit B I
    let t := step e K
    t ∈ Set.Ioc (0 : ℝ) 3 ∧ 0 ≤ lag e t k ∧
    lag e K k - lag e t k = 1.60 * (edgeClrPotential 6 e K - edgeClrPotential 6 e t) ∧
    lag e t k + 1.60 * (5 / 6) * (t - K)^2 ≤ lag e K k := by
  have he := credit_mem hB hI
  have ht := step_mem he hK
  refine ⟨ht, lag_nonneg hk ht.1.le, ?_, ?_⟩
  · unfold lag
    ring
  · unfold lag
    linarith only [descent he hK]

end Coupling

#print axioms fractions
#print axioms credit_mem
#print axioms partition
#print axioms deficit_bounds
#print axioms deficit_pos_iff
#print axioms unpaired
#print axioms deficit_le_iff
#print axioms compact_sum_le
#print axioms exists_minimizer
#print axioms lag_nonneg
#print axioms lag_step

end HydrationExchange
