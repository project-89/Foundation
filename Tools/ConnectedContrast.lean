/-
A binary hidden state and three visible coordinates with two levels each.
This is a restriction of the energy surface to eight points. It makes no
assumption that a binary variable suffices in a specific physical system.
-/
import Foundation.Rung0_Substrate.FiniteNonequilibriumFreeEnergy

set_option autoImplicit false
noncomputable section
namespace ConnectedContrast
open Foundation.Rung0.FiniteNonequilibriumFreeEnergy

abbrev Table := Bool → Bool → Bool → ℝ

/-- Arbitrary pair interactions, including any one-coordinate or constant offsets. -/
def IsPairwise (f : Table) : Prop :=
  ∃ a b c : Bool → Bool → ℝ, ∀ i j k, f i j k = a i j + b i k + c j k

/-- Third mixed difference, positive on corners with an odd number of high levels. -/
def contrast (f : Table) : ℝ :=
  f true true true - f true true false - f true false true - f false true true +
  f true false false + f false true false + f false false true - f false false false

/-- On this grid the test is complete. Any seven corners prescribe the eighth
for a pairwise table. Agreement here says nothing about points off this grid. -/
theorem pairwise_iff (f : Table) : IsPairwise f ↔ contrast f = 0 := by
  constructor
  · rintro ⟨a, b, c, h⟩
    simp only [contrast, h]
    ring
  · intro h
    refine ⟨(fun i j => f i j false), (fun i k => f i false k - f i false false),
      (fun j k => f false j k - f false j false - f false false k + f false false false), ?_⟩
    intro i j k
    unfold contrast at h
    cases i <;> cases j <;> cases k <;> linarith

/-- Sharp worst-corner error of the best unrestricted pairwise approximation.
Subtracting an equal-magnitude alternating correction exhibits an optimizer. -/
theorem pairwise_error_iff (f : Table) (ε : ℝ) :
    (∃ g : Table, IsPairwise g ∧ ∀ i j k, |f i j k - g i j k| ≤ ε) ↔
      |contrast f| / 8 ≤ ε := by
  constructor
  · rintro ⟨g, hg, he⟩
    have hz := (pairwise_iff g).mp hg
    have h (i j k : Bool) := abs_le.mp (he i j k)
    rw [div_le_iff₀ (by norm_num : (0:ℝ) < 8), abs_le]
    unfold contrast at *
    constructor <;> linarith [h true true true, h true true false, h true false true,
      h false true true, h true false false, h false true false, h false false true,
      h false false false]
  · intro h
    let g : Table := fun i j k =>
      f i j k - if xor (xor i j) k then contrast f / 8 else -(contrast f / 8)
    refine ⟨g, (pairwise_iff g).mpr ?_, ?_⟩
    · simp only [contrast, g, Bool.xor_true, Bool.xor_false, Bool.not_true, Bool.not_false,
        if_true, Bool.false_eq_true, if_false]
      ring
    · intro i j k
      dsimp only [g]
      rw [sub_sub_cancel]
      split <;> simpa only [abs_neg, abs_div, abs_of_pos (by norm_num : (0:ℝ) < 8)] using h

/-- Odds of the second hidden state relative to the first. Each visible
coordinate independently multiplies the odds when switched to its high level. -/
def odds (z x y w : ℝ) (i j k : Bool) : ℝ :=
  z * (if i then x else 1) * (if j then y else 1) * (if k then w else 1)

def logTerm (z x y w : ℝ) : Table := fun i j k => Real.log (1 + odds z x y w i j k)

def oddProduct (z x y w : ℝ) : ℝ :=
  (1 + z*x*y*w) * (1 + z*x) * (1 + z*y) * (1 + z*w)

def evenProduct (z x y w : ℝ) : ℝ :=
  (1 + z*x*y) * (1 + z*x*w) * (1 + z*y*w) * (1 + z)

theorem product_difference (z x y w : ℝ) :
    oddProduct z x y w - evenProduct z x y w =
      z * (x - 1) * (y - 1) * (w - 1) * (1 - z^2*x*y*w) := by
  unfold oddProduct evenProduct
  ring

private theorem log_four {a b c d : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d) :
    Real.log (a*b*c*d) = Real.log a + Real.log b + Real.log c + Real.log d := by
  rw [Real.log_mul (by positivity) hd.ne', Real.log_mul (by positivity) hc.ne',
    Real.log_mul ha.ne' hb.ne']

theorem log_contrast {z x y w : ℝ} (hz : 0 < z) (hx : 0 < x) (hy : 0 < y) (hw : 0 < w) :
    contrast (logTerm z x y w) = Real.log (oddProduct z x y w) -
      Real.log (evenProduct z x y w) := by
  unfold oddProduct evenProduct
  rw [log_four (by positivity) (by positivity) (by positivity) (by positivity),
    log_four (by positivity) (by positivity) (by positivity) (by positivity)]
  simp [contrast, logTerm, odds]
  ring

/-- A nontrivial cancellation is possible when opposite corners have reciprocal
odds. Any of the three switches having no effect also makes the test vanish. -/
theorem log_contrast_zero_iff {z x y w : ℝ}
    (hz : 0 < z) (hx : 0 < x) (hy : 0 < y) (hw : 0 < w) :
    contrast (logTerm z x y w) = 0 ↔ x = 1 ∨ y = 1 ∨ w = 1 ∨ z^2*x*y*w = 1 := by
  have ho : 0 < oddProduct z x y w := by unfold oddProduct; positivity
  have he : 0 < evenProduct z x y w := by unfold evenProduct; positivity
  rw [log_contrast hz hx hy hw, sub_eq_zero,
    Real.log_injOn_pos.eq_iff (Set.mem_Ioi.mpr ho) (Set.mem_Ioi.mpr he),
    ← sub_eq_zero, product_difference]
  simp only [mul_eq_zero, hz.ne', false_or, sub_eq_zero, or_assoc, eq_comm (a := (1 : ℝ))]

/-- The finite Gibbs free energy of two internal states at each visible corner. -/
def marginal (β : ℝ) (e₀ e₁ : Table) : Table := fun i j k =>
  equilibriumFreeEnergy β (fun h : Bool => if h then e₁ i j k else e₀ i j k)

/-- The logarithmic contribution is fixed by the ratio of Gibbs weights. -/
theorem marginal_eq {β z x y w : ℝ} (hβ : 0 < β) (e₀ e₁ : Table)
    (hr : ∀ i j k, Real.exp (β * (e₀ i j k - e₁ i j k)) = odds z x y w i j k) :
    marginal β e₀ e₁ = fun i j k => e₀ i j k - logTerm z x y w i j k / β := by
  funext i j k
  have hh := Real.exp_pos (β * (e₀ i j k - e₁ i j k))
  rw [hr] at hh
  have hZ : Real.exp (-β * e₁ i j k) + Real.exp (-β * e₀ i j k) =
      Real.exp (-β * e₀ i j k) * (1 + odds z x y w i j k) := by
    rw [← hr, mul_add, mul_one, ← Real.exp_add, add_comm,
      show -β * e₀ i j k + β * (e₀ i j k - e₁ i j k) = -β * e₁ i j k by ring]
  simp only [marginal, equilibriumFreeEnergy, gibbsPartition, Fintype.sum_bool,
    if_true, Bool.false_eq_true, if_false, hZ, logTerm]
  rw [Real.log_mul (Real.exp_pos _).ne' (by positivity), Real.log_exp]
  field_simp
  ring

/-- Exact criterion for pairwise representability of the marginalized energy.
The reference energy may already include arbitrary pair interactions. -/
theorem marginal_pairwise_iff {β z x y w : ℝ} (hβ : 0 < β)
    (hz : 0 < z) (hx : 0 < x) (hy : 0 < y) (hw : 0 < w)
    (e₀ e₁ : Table) (hp : IsPairwise e₀)
    (hr : ∀ i j k, Real.exp (β * (e₀ i j k - e₁ i j k)) = odds z x y w i j k) :
    IsPairwise (marginal β e₀ e₁) ↔ x = 1 ∨ y = 1 ∨ w = 1 ∨ z^2*x*y*w = 1 := by
  have h : contrast (marginal β e₀ e₁) = contrast e₀ - contrast (logTerm z x y w) / β := by
    rw [marginal_eq hβ e₀ e₁ hr]
    unfold contrast
    ring
  rw [pairwise_iff, h, (pairwise_iff e₀).mp hp, zero_sub, neg_eq_zero, div_eq_zero_iff,
    or_iff_left hβ.ne', log_contrast_zero_iff hz hx hy hw]

#print axioms marginal_eq
#print axioms marginal_pairwise_iff
#print axioms pairwise_iff
#print axioms pairwise_error_iff
#print axioms product_difference
#print axioms log_contrast
#print axioms log_contrast_zero_iff
end ConnectedContrast
