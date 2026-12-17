/-
Local mathematics for a choice made after one noisy observation.
The world may include the full dynamic state after the probe. A loss can be
regret relative to the best action in that world. No dynamical assumptions
or distribution over worlds are required. Bounds concern worst-case noise.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

set_option autoImplicit false
noncomputable section
namespace NoisyPartnerChoice

variable {W Y A I : Type*}

/-- A deterministic rule succeeds uniformly exactly when the worlds consistent
with each observation have some acceptable action in common. No requirement
that the acceptable action be unique, or even the same for other readings. -/
theorem uniform_iff (menu : Set A) (canSee : W → Y → Prop) (loss : W → A → ℝ) (r : ℝ) :
    (∃ rule : Y → A, (∀ y, rule y ∈ menu) ∧
      ∀ w y, canSee w y → loss w (rule y) ≤ r) ↔
    ∀ y, ∃ a ∈ menu, ∀ w, canSee w y → loss w a ≤ r := by
  constructor
  · rintro ⟨rule, legal, safe⟩ y
    exact ⟨rule y, legal y, fun w h => safe w y h⟩
  · intro h
    choose rule legal safe using h
    exact ⟨rule, legal, fun w y hy => safe y w hy⟩

def within (signal read radius : I → ℝ) : Prop :=
  ∀ i, |signal i - read i| ≤ radius i

/-- With coordinatewise bounded errors, two records can be made identical
exactly up to the inclusive twice-radius boundary. -/
theorem common_box_iff (x y e : I → ℝ) :
    (∃ read, within x read e ∧ within y read e) ↔
      ∀ i, |x i - y i| ≤ 2 * e i := by
  constructor
  · rintro ⟨z, hx, hy⟩ i
    obtain ⟨a, b⟩ := abs_le.mp (hx i)
    obtain ⟨c, d⟩ := abs_le.mp (hy i)
    exact abs_le.mpr ⟨by linarith, by linarith⟩
  · intro h
    refine ⟨fun i => (x i + y i) / 2, ?_, ?_⟩
    · intro i
      obtain ⟨a, b⟩ := abs_le.mp (h i)
      exact abs_le.mpr ⟨by linarith, by linarith⟩
    · intro i
      obtain ⟨a, b⟩ := abs_le.mp (h i)
      exact abs_le.mpr ⟨by linarith, by linarith⟩

/-- Exact deterministic minimax loss for two worlds whose sensor boxes
intersect. The lower bound uses their common reading. A constant rule
achieves the bound for this pair, even if other readings distinguish them. -/
theorem collision_value {menu : Finset A} (hm : menu.Nonempty) (f g : A → ℝ)
    {x y e : I → ℝ} (overlap : ∀ i, |x i - y i| ≤ 2 * e i) (r : ℝ) :
    (∃ rule : (I → ℝ) → A, (∀ z, rule z ∈ menu) ∧
      (∀ z, within x z e → f (rule z) ≤ r) ∧
      (∀ z, within y z e → g (rule z) ≤ r)) ↔
    menu.inf' hm (fun a => max (f a) (g a)) ≤ r := by
  constructor
  · rintro ⟨rule, legal, h₁, h₂⟩
    obtain ⟨z, hx, hy⟩ := (common_box_iff x y e).mpr overlap
    exact (Finset.inf'_le (fun a => max (f a) (g a)) (legal z)).trans
      (max_le (h₁ z hx) (h₂ z hy))
  · intro h
    obtain ⟨a, ha, heq⟩ := Finset.exists_mem_eq_inf' hm (fun a => max (f a) (g a))
    have ok : max (f a) (g a) ≤ r := heq.ge.trans h
    exact ⟨fun _ => a, fun _ => ha, fun _ _ => (max_le_iff.mp ok).1,
      fun _ _ => (max_le_iff.mp ok).2⟩

/-- A lottery at a common reading cannot avoid paying at least half the
smallest sum of losses in one of the two worlds. No claim of sharpness. -/
theorem lottery_floor {menu : Finset A} (p f g : A → ℝ)
    (hp : ∀ a ∈ menu, 0 ≤ p a) (mass : ∑ a ∈ menu, p a = 1)
    {r : ℝ} (gap : ∀ a ∈ menu, 2 * r ≤ f a + g a) :
    r ≤ max (∑ a ∈ menu, p a * f a) (∑ a ∈ menu, p a * g a) := by
  have h : ∑ a ∈ menu, p a * (2 * r) ≤ ∑ a ∈ menu, p a * (f a + g a) :=
    Finset.sum_le_sum fun a ha => mul_le_mul_of_nonneg_left (gap a ha) (hp a ha)
  simp only [← Finset.sum_mul, mass, one_mul, mul_add, Finset.sum_add_distrib] at h
  rcases le_total (∑ a ∈ menu, p a * f a) (∑ a ∈ menu, p a * g a) with h' | h'
  · rw [max_eq_right h']
    linarith
  · rw [max_eq_left h']
    linarith

end NoisyPartnerChoice

open NoisyPartnerChoice
#print axioms uniform_iff
#print axioms common_box_iff
#print axioms collision_value
#print axioms lottery_floor
