/-
Local mathematical draft. The budget is expressed in capital units.
Each comparison in a minimum must use a declared scale if its magnitude
affects choice. Its sign alone tests whether every comparison passes.

Inputs are endpoint measurements or forecasts with supplied error bounds.
These results do not derive error bounds from noisy probes, prove monotone
capital along the path or supply a mechanism that generates the actions.
-/
import Foundation.Rung0_Substrate.PersistenceQualifiedRichness

set_option autoImplicit false
noncomputable section
namespace RecoveryMargin

open Foundation.Rung0
open Foundation.Rung0.PersistenceQualifiedRichness (capital_difference_eq_sector_exchange)

/-! ## Strict recovery of the canonical product -/

/-- An alignment decrease incurs a density debt. This threshold includes a
fixed charge and uses a positive final alignment, even if the path dipped. -/
theorem recovery_iff {i r j s cost : ℝ} (hj : 0 < j) :
    capital i r + cost < capital j s ↔
      (r * (i - j) + cost) / j < s - r := by
  rw [div_lt_iff₀ hj, mul_comm (s - r)]
  constructor <;> intro h <;>
    linarith only [h, capital_difference_eq_sector_exchange i j r s]

/-- With no remaining alignment no amount of density pays a nonnegative
baseline and charge. This endpoint requires separate treatment at division. -/
theorem zero_alignment {i r cost : ℝ} (hi : 0 ≤ i) (hr : 0 ≤ r) (hc : 0 ≤ cost) (s : ℝ) :
    ¬ capital i r + cost < capital 0 s := by
  rw [capital_both_required (Or.inl rfl : (0 : ℝ) = 0 ∨ s = 0)]
  exact not_lt.mpr (add_nonneg (mul_nonneg hi hr) hc)

/-- Error radius computed from the forecasts alone, including the mixed term. -/
def radius (i r di dr : ℝ) : ℝ := |i| * dr + |r| * di + di * dr

/-- Both factors may change. Neither their signs nor independence are needed. -/
theorem capital_error {i r j s di dr : ℝ} (hi : |j - i| ≤ di) (hr : |s - r| ≤ dr) :
    |capital j s - capital i r| ≤ radius i r di dr := by
  have hd := (abs_nonneg _).trans hi
  rw [show capital j s - capital i r =
    i * (s-r) + r * (j-i) + (j-i) * (s-r) by unfold capital; ring]
  refine (abs_add_le _ _).trans (add_le_add ((abs_add_le _ _).trans (add_le_add ?_ ?_)) ?_)
  · rw [abs_mul]
    exact mul_le_mul_of_nonneg_left hr (abs_nonneg _)
  · rw [abs_mul]
    exact mul_le_mul_of_nonneg_left hi (abs_nonneg _)
  · rw [abs_mul]
    exact mul_le_mul hi hr (abs_nonneg _) hd

/-- On the unrestricted rectangular uncertainty set around nonnegative
forecasts the upper corner attains the bound. Extra constraints may rule it out. -/
theorem radius_attained {i r di dr : ℝ} (hi : 0 ≤ i) (hr : 0 ≤ r)
    (hd : 0 ≤ di) (he : 0 ≤ dr) :
    ∃ j s, |j - i| ≤ di ∧ |s - r| ≤ dr ∧
      capital j s - capital i r = radius i r di dr := by
  refine ⟨i + di, r + dr, ?_, ?_, ?_⟩
  · simp [abs_of_nonneg hd]
  · simp [abs_of_nonneg he]
  · unfold capital radius
    rw [abs_of_nonneg hi, abs_of_nonneg hr]
    ring

/-- Compare any two quantities on a common scale. A shared exact cost
cancels in the error. For a noisy cost, apply this result again. -/
theorem gap_error {x y u v dx dy : ℝ}
    (hx : |x - u| ≤ dx) (hy : |y - v| ≤ dy) (cost : ℝ) :
    |(x-y-cost) - (u-v-cost)| ≤ dx + dy := by
  rw [show x-y-cost - (u-v-cost) = (x-u) - (y-v) by ring]
  exact (abs_sub _ _).trans (add_le_add hx hy)

/-! ## Simultaneous requirements -/

section Requirements

variable {T : Type*} {tests : Finset T} (ht : tests.Nonempty)

/-- Typical tests are final capital minus each of initial, held and earlier
capital, initial minus trough capital, and the separate mechanical advantage.
Each test can deduct its own threshold. Positivity demands all tests pass. -/
theorem minimum_passes (x : T → ℝ) :
    0 < tests.inf' ht x ↔ ∀ t ∈ tests, 0 < x t :=
  Finset.lt_inf'_iff ht

/-- The minimum is stable even if the identity of its minimizing test changes. -/
theorem minimum_error {actual estimate : T → ℝ} {e : ℝ}
    (bound : ∀ t ∈ tests, |actual t - estimate t| ≤ e) :
    |tests.inf' ht actual - tests.inf' ht estimate| ≤ e := by
  rw [abs_le]
  obtain ⟨i, hi, hx⟩ := Finset.exists_mem_eq_inf' ht actual
  obtain ⟨j, hj, hy⟩ := Finset.exists_mem_eq_inf' ht estimate
  constructor
  · rw [hx]
    linarith only [Finset.inf'_le estimate hi, (abs_le.mp (bound i hi)).1]
  · rw [hy]
    linarith only [Finset.inf'_le actual hj, (abs_le.mp (bound j hj)).2]

/-- Exact worst-case pass criterion for a rectangular family of independent
test intervals. For correlated errors the forward implication still applies. -/
theorem robust_pass_iff {estimate err : T → ℝ} (he : ∀ t ∈ tests, 0 ≤ err t) :
    0 < tests.inf' ht (fun t => estimate t - err t) ↔
      ∀ actual : T → ℝ, (∀ t ∈ tests, |actual t - estimate t| ≤ err t) →
        0 < tests.inf' ht actual := by
  constructor
  · intro hp actual bound
    apply (minimum_passes ht actual).mpr
    intro t hm
    have pos := (minimum_passes ht _).mp hp t hm
    linarith only [pos, (abs_le.mp (bound t hm)).1]
  · intro h
    apply h
    intro t hm
    simp [abs_of_nonneg (he t hm)]

end Requirements

/-! ## Choice among finitely many projected alternatives -/

section Actions

variable {A : Type*} {menu : Finset A} {actual estimate err : A → ℝ}

/-- A forecast maximizer exists. For every comparison, its regret costs
at most the two relevant error radii minus the *observed* lead. -/
theorem finite_regret (hm : menu.Nonempty)
    (bound : ∀ a ∈ menu, |actual a - estimate a| ≤ err a) :
    ∃ pick ∈ menu, (∀ a ∈ menu, estimate a ≤ estimate pick) ∧
      ∀ a ∈ menu, actual a - actual pick ≤
        err a + err pick - (estimate pick - estimate a) := by
  obtain ⟨pick, hp, hmax⟩ := menu.exists_max_image estimate hm
  refine ⟨pick, hp, hmax, ?_⟩
  intro a ha
  linarith only [(abs_le.mp (bound a ha)).2, (abs_le.mp (bound pick hp)).1]

/-- With hold's lower endpoint at zero, *any* maximizer of lower endpoints
has nonnegative true score. Its regret against any alternative is bounded
using only that alternative's radius, regardless of the chosen radius. -/
theorem conservative_choice {hold pick : A} (hh : hold ∈ menu)
    (zero : estimate hold - err hold = 0) (hp : pick ∈ menu)
    (best : ∀ a ∈ menu, estimate a - err a ≤ estimate pick - err pick)
    (bound : ∀ a ∈ menu, |actual a - estimate a| ≤ err a) :
    0 ≤ actual pick ∧ ∀ a ∈ menu, actual a - actual pick ≤ 2 * err a := by
  have safe : estimate pick - err pick ≤ actual pick := by
    linarith only [(abs_le.mp (bound pick hp)).1]
  constructor
  · exact zero ▸ (best hold hh).trans safe
  · intro a ha
    linarith only [safe, best a ha, (abs_le.mp (bound a ha)).2]

/-- Compose the bounds for a finite menu of actions with a finite set of tests.
A distinct radius is allowed for every action and every test. Include an
exact zero fallback. Maximizing the smallest certified lower endpoint gives
a nonnegative true margin on every test. Regret in the minimum is at most
twice the comparator's largest radius. No independence is required. -/
theorem safe_menu {T : Type*} {tests : Finset T} (ht : tests.Nonempty)
    {hold : A} (hh : hold ∈ menu) (truth forecast noise : A → T → ℝ)
    (fallback : ∀ t ∈ tests, forecast hold t = 0 ∧ noise hold t = 0)
    (bound : ∀ a ∈ menu, ∀ t ∈ tests, |truth a t - forecast a t| ≤ noise a t) :
    let lower := fun a => tests.inf' ht fun t => forecast a t - noise a t
    ∃ pick ∈ menu, (∀ a ∈ menu, lower a ≤ lower pick) ∧
      (∀ t ∈ tests, 0 ≤ truth pick t) ∧
      (∀ a ∈ menu, tests.inf' ht (truth a) - tests.inf' ht (truth pick) ≤
        2 * tests.sup' ht (noise a)) := by
  intro lower
  obtain ⟨pick, hp, hmax⟩ := menu.exists_max_image lower ⟨hold, hh⟩
  have h0 : 0 ≤ lower hold := by
    apply Finset.le_inf'
    intro t hm
    rw [(fallback t hm).1, (fallback t hm).2, sub_zero]
  have safe (t : T) (hm : t ∈ tests) : lower pick ≤ truth pick t := by
    refine (Finset.inf'_le (fun u => forecast pick u - noise pick u) hm).trans ?_
    linarith only [(abs_le.mp (bound pick hp t hm)).1]
  refine ⟨pick, hp, hmax, fun t hm => h0.trans ((hmax hold hh).trans (safe t hm)), ?_⟩
  intro a ha
  have hscore : lower pick ≤ tests.inf' ht (truth pick) := Finset.le_inf' ht _ safe
  obtain ⟨i, hi, heq⟩ := Finset.exists_mem_eq_inf' ht (fun t => forecast a t - noise a t)
  have hlow : forecast a i - noise a i ≤ lower pick := heq.ge.trans (hmax a ha)
  linarith only [hscore, hlow, Finset.inf'_le (truth a) hi,
    (abs_le.mp (bound a ha i hi)).2, Finset.le_sup' (noise a) hi]

end Actions
end RecoveryMargin

open RecoveryMargin
#print axioms recovery_iff
#print axioms zero_alignment
#print axioms capital_error
#print axioms radius_attained
#print axioms gap_error
#print axioms minimum_passes
#print axioms minimum_error
#print axioms robust_pass_iff
#print axioms finite_regret
#print axioms conservative_choice
#print axioms safe_menu
