/-
Can stiffness hide a downhill translation from a single-site search?
We compare spatial variations at one instant of a living lattice. Couplings
may evolve between instants under CliffordCLR. No derivative below includes
that time evolution. The quadratic is an illustrative local energy. The
block result requires a translation gradient of the exterior energy and
internal energy depending only on relative positions. Neither result
guarantees that a particular search finds a direction or reaches a target.
-/
import Mathlib.Analysis.Calculus.Gradient.Basic
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Slope
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

set_option autoImplicit false
noncomputable section
namespace CollectiveReturn
open Filter Set Topology

section Pair

/-- Displacements x, y start at zero. Each site has the same external
quadratic load. The internal spring penalizes a change in separation. -/
def energy (a k f x y : ℝ) : ℝ :=
  a * (x ^ 2 + y ^ 2) - 2 * f * (x + y) + k * (x - y) ^ 2

variable {a k f h : ℝ}

theorem symmetry (a k f x y : ℝ) : energy a k f x y = energy a k f y x := by
  unfold energy
  ring

/-- Exact optimum over both choices of site and all real step lengths. -/
theorem single_best (ha : 0 < a) (hk : 0 ≤ k) (f : ℝ) :
    IsGreatest {r : ℝ | ∃ x y, (x = 0 ∨ y = 0) ∧
      r = energy a k f 0 0 - energy a k f x y} (f ^ 2 / (a + k)) := by
  have hp := add_pos_of_pos_of_nonneg ha hk
  have gap (x : ℝ) : f ^ 2 / (a + k) - (energy a k f 0 0 - energy a k f x 0) =
      (a + k) * (x - f / (a + k)) ^ 2 := by
    unfold energy
    field_simp
    ring
  constructor
  · refine ⟨f / (a + k), 0, Or.inr rfl, sub_eq_zero.mp ?_⟩
    rw [gap, sub_self, zero_pow (by decide), mul_zero]
  · have bound (x : ℝ) : energy a k f 0 0 - energy a k f x 0 ≤ f ^ 2 / (a + k) := by
      rw [← sub_nonneg, gap]
      exact mul_nonneg hp.le (sq_nonneg _)
    rintro _ ⟨x, y, rfl | rfl, rfl⟩
    · rw [symmetry a k f 0 y]
      exact bound y
    · exact bound x

/-- Vary stiffness at fixed load. This is a parameter limit. -/
theorem single_limit (a f : ℝ) :
    Tendsto (fun k : ℝ => f ^ 2 / (a + k)) atTop (𝓝 0) :=
  tendsto_const_nhds.div_atTop (tendsto_atTop_add_const_left _ a tendsto_id)

/-- Finite stiffness never removes the infinitesimal descent at nonzero load. -/
theorem single_slope (a k : ℝ) (hf : f ≠ 0) :
    HasDerivAt (fun t => energy a k f (t * f) 0) (-(2 * f ^ 2)) 0 ∧
      -(2 * f ^ 2) < 0 := by
  refine ⟨?_, neg_neg_of_pos (by positivity)⟩
  have d := (hasDerivAt_id' (0 : ℝ)).mul_const f
  simp only [energy, add_zero, sub_zero, zero_pow (by decide : 2 ≠ 0)]
  convert (((d.pow 2).const_mul a).sub (d.const_mul (2 * f))).add
    ((d.pow 2).const_mul k) using 1
  norm_num
  ring

/-- The rigid displacement f/a recovers a gain independent of stiffness. -/
theorem rigid_gain (ha : 0 < a) (k f : ℝ) :
    energy a k f 0 0 - energy a k f (f / a) (f / a) = 2 * f ^ 2 / a := by
  unfold energy
  field_simp
  ring

/-- Orient the axis along the positive pull. If the smallest allowed
displacement h exceeds or ties the single-site break-even distance, no
move of that size or larger works on either site. The same h still works
on both together when it is below the rigid break-even distance. -/
theorem discrete_stall (ha : 0 < a) (hk : 0 ≤ k) (hh : 0 < h)
    (stall : 2 * f ≤ (a + k) * h) (escape : a * h < 2 * f) :
    (∀ x : ℝ, h ≤ |x| → energy a k f 0 0 ≤ energy a k f x 0 ∧
      energy a k f 0 0 ≤ energy a k f 0 x) ∧
    energy a k f h h < energy a k f 0 0 := by
  constructor
  · intro x hx
    rw [symmetry a k f 0 x, and_self]
    have load := (mul_pos ha hh).trans escape
    have thresh := stall.trans (mul_le_mul_of_nonneg_left hx (add_nonneg ha.le hk))
    have bound := mul_le_mul_of_nonneg_right thresh (abs_nonneg x)
    rw [mul_assoc (a + k), ← sq, sq_abs] at bound
    unfold energy
    linarith only [bound, mul_le_mul_of_nonneg_left (le_abs_self x) load.le]
  · unfold energy
    linarith only [mul_lt_mul_of_pos_right escape hh]

/-- A family with a real stall. The full rigid optimum is accessible,
but the best improving one-site step is strictly below the resolution. -/
theorem stall_at_rigid_optimum (ha : 0 < a) (hk : a ≤ k) (hf : 0 < f) :
    (∀ x : ℝ, f / a ≤ |x| → energy a k f 0 0 ≤ energy a k f x 0 ∧
      energy a k f 0 0 ≤ energy a k f 0 x) ∧
    energy a k f (f / a) (f / a) < energy a k f 0 0 ∧
    (∀ x y, energy a k f (f / a) (f / a) ≤ energy a k f x y) ∧
    0 < f / (a + k) ∧ f / (a + k) < f / a ∧
    energy a k f (f / (a + k)) 0 < energy a k f 0 0 := by
  have kp := ha.trans_le hk
  have h := div_pos hf ha
  have eq := mul_div_cancel₀ f ha.ne'
  have stall : 2 * f ≤ (a + k) * (f / a) := by
    linarith only [eq, mul_le_mul_of_nonneg_right hk h.le]
  have escape : a * (f / a) < 2 * f := by linarith only [eq, hf]
  obtain ⟨hs, he⟩ := discrete_stall ha kp.le h stall escape
  refine ⟨hs, he, ?_, div_pos hf (add_pos ha kp),
    div_lt_div_of_pos_left hf ha (lt_add_of_pos_right a kp), ?_⟩
  · intro x y
    apply sub_nonneg.mp
    have gap : energy a k f x y - energy a k f (f / a) (f / a) =
        a * ((x - f / a) ^ 2 + (y - f / a) ^ 2) + k * (x - y) ^ 2 := by
      unfold energy
      field_simp
      ring
    rw [gap]
    positivity
  · apply sub_pos.mp
    have gain : energy a k f 0 0 - energy a k f (f / (a + k)) 0 = f ^ 2 / (a + k) := by
      unfold energy
      field_simp
      ring
    rw [gain]
    positivity

end Pair

section Block

variable {ι V : Type*} [NormedAddCommGroup V]

def translate (p : ι → V) (b : V) : ι → V := fun i => p i + b
def offsets (p : ι → V) : ι → ι → V := fun i j => p i - p j

/-- Every internal relative vector survives any common displacement. -/
theorem offsets_translate (p : ι → V) (b : V) :
    offsets (translate p b) = offsets p := by
  funext i j
  exact add_sub_add_right_eq_sub _ _ _

variable (inside : (ι → ι → V) → ℝ) (outside : (ι → V) → ℝ) (p : ι → V)

/-- All terms affected by interactions with the rest of the system belong
to the exterior. No smoothness is assumed for the internal terms. -/
def total (b : V) : ℝ := inside (offsets (translate p b)) + outside (translate p b)

theorem total_change (b : V) :
    total inside outside p b - total inside outside p 0 =
      outside (translate p b) - outside p := by
  simp [total, offsets_translate, show translate p 0 = p by funext i; simp [translate]]

variable [InnerProductSpace ℝ V] [CompleteSpace V] {g : V}

/-- g is the net gradient with respect to a common translation, which
can vanish even if individual sites feel nonzero forces. -/
theorem block_slope (grad : HasGradientAt (fun b => outside (translate p b)) g 0) :
    HasDerivAt (fun t : ℝ => total inside outside p (t • -g)) (-(‖g‖ ^ 2)) 0 := by
  have d : HasDerivAt (fun t : ℝ => t • -g) (-g) 0 := by
    simpa using (hasDerivAt_id' (0 : ℝ)).smul_const (-g)
  have hd := grad.hasFDerivAt.comp_hasDerivAt_of_eq 0 d (zero_smul ℝ (-g)).symm
  simpa only [total, offsets_translate, Function.comp_apply,
    InnerProductSpace.toDual_apply_apply, inner_neg_right, real_inner_self_eq_norm_sq]
    using hd.const_add (inside (offsets p))

/-- A strict negative directional derivative guarantees actual decrease
for every sufficiently small positive step along the negative gradient. -/
theorem block_descent (grad : HasGradientAt (fun b => outside (translate p b)) g 0)
    (hg : g ≠ 0) :
    -(‖g‖ ^ 2) < 0 ∧ ∀ᶠ t : ℝ in 𝓝[>] 0,
      total inside outside p (t • -g) < total inside outside p 0 := by
  have neg := neg_neg_of_pos (sq_pos_of_pos (norm_pos_iff.mpr hg))
  have lim := (hasDerivAt_iff_tendsto_slope_left_right.mp
    (block_slope inside outside p grad)).2
  refine ⟨neg, ?_⟩
  filter_upwards [lim.eventually_lt_const neg, eventually_mem_nhdsWithin] with t ht hpos
  rw [slope_def_field, sub_zero, div_lt_iff₀ (mem_Ioi.mp hpos), zero_mul,
    sub_neg, zero_smul] at ht
  exact ht

end Block

#print axioms symmetry
#print axioms single_best
#print axioms single_limit
#print axioms single_slope
#print axioms rigid_gain
#print axioms discrete_stall
#print axioms stall_at_rigid_optimum
#print axioms offsets_translate
#print axioms total_change
#print axioms block_slope
#print axioms block_descent
end CollectiveReturn
