/-
Why can the same starting energy give opposite advice about a move?
A spatial variation holds the current coupling state fixed. The living
CliffordCLR update between moves is a separate variation. Holding the water
environment fixed during a move is the control studied here.

The local calculus assumes differentiability at the base point. It makes
no smoothness claim across discrete rotamer choices or contact switches.
A decrease in the composite energy need not reduce distance to a reference.
-/
import Mathlib.Analysis.Calculus.Gradient.Basic
import Mathlib.Analysis.Calculus.FDeriv.Prod
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Slope
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Linarith

set_option autoImplicit false
noncomputable section
namespace WaterResponse
open Filter Set Topology
open scoped Gradient

variable {X Y : Type*}

/-- Freeze the shell at the initial configuration x for every proposed q. -/
def frozen (E : X × Y → ℝ) (S : X → Y) (x q : X) : ℝ := E (q, S x)

/-- Recompute the shell at the proposed q. -/
def live (E : X × Y → ℝ) (S : X → Y) (q : X) : ℝ := E (q, S q)

variable {E : X × Y → ℝ} {S : X → Y} {x : X}

theorem same_start (E : X × Y → ℝ) (S : X → Y) (x : X) :
    frozen E S x x = live E S x := rfl

/-- Exact trial criterion even at a kink or a discrete switch. True descent
requires the cost of changing the shell at the endpoint to be less than
the drop computed with the initial shell. This makes no smoothness assumption. -/
theorem trial_drop_iff (E : X × Y → ℝ) (S : X → Y) (x q : X) :
    live E S q < live E S x ↔
      E (q, S q) - E (q, S x) < frozen E S x x - frozen E S x q := by
  unfold live frozen
  exact (sub_lt_sub_iff_right _).symm

variable [NormedAddCommGroup X] [NormedAddCommGroup Y] [NormedSpace ℝ Y]

section Chain
variable [NormedSpace ℝ X]

/-- Pull back the partial derivative in the shell coordinate by the
configuration-to-shell derivative. This is a covector on configurations. -/
def response (E : X × Y → ℝ) (S : X → Y) (x : X) : X →L[ℝ] ℝ :=
  (fderiv ℝ (fun s => E (x, s)) (S x)).comp (fderiv ℝ S x)

/-- The frozen control only differentiates in the first slot. -/
theorem frozen_derivative (hE : DifferentiableAt ℝ E (x, S x)) :
    HasFDerivAt (frozen E S x)
      ((fderiv ℝ E (x, S x)).comp (ContinuousLinearMap.inl ℝ X Y)) x :=
  hE.hasFDerivAt.comp x (hasFDerivAt_prodMk_left x (S x))

/-- Exact chain rule on arbitrary real normed spaces. The omitted term
may vanish, reinforce the first term or overwhelm it. -/
theorem live_derivative (hE : DifferentiableAt ℝ E (x, S x))
    (hS : DifferentiableAt ℝ S x) :
    HasFDerivAt (live E S)
      (fderiv ℝ (frozen E S x) x + response E S x) x := by
  have graph := (hasFDerivAt_id (𝕜 := ℝ) x).prodMk hS.hasFDerivAt
  have total := hE.hasFDerivAt.comp x graph
  have shell := hE.hasFDerivAt.comp (S x) (hasFDerivAt_prodMk_right x (S x))
  change HasFDerivAt (fun s => E (x, s)) _ (S x) at shell
  rw [(frozen_derivative hE).fderiv, response, shell.fderiv]
  convert total using 1
  ext v
  change fderiv ℝ E (x, S x) (v, 0) + fderiv ℝ E (x, S x) (0, fderiv ℝ S x v) =
      fderiv ℝ E (x, S x) (v, fderiv ℝ S x v)
  rw [← map_add]
  simp

/-- A curved, constrained motion only feels the response along its tangent. -/
theorem path_derivative (hE : DifferentiableAt ℝ E (x, S x))
    (hS : DifferentiableAt ℝ S x) {q : ℝ → X} {v : X}
    (hq : HasDerivAt q v 0) (hx : q 0 = x) :
    HasDerivAt (fun t => live E S (q t))
      (fderiv ℝ (frozen E S x) x v + response E S x v) 0 :=
  (live_derivative hE hS).comp_hasDerivAt_of_eq 0 hq hx.symm

/-- A strict negative derivative supplies a genuine drop for every
sufficiently small positive step. The range depends on the path. -/
theorem small_step {f : ℝ → ℝ} {m : ℝ} (hd : HasDerivAt f m 0) (hm : m < 0) :
    ∀ᶠ t : ℝ in 𝓝[>] 0, f t < f 0 := by
  have lim := (hasDerivAt_iff_tendsto_slope_left_right.mp hd).2
  filter_upwards [lim.eventually_lt_const hm, eventually_mem_nhdsWithin] with t ht hpos
  rw [slope_def_field, sub_zero, div_lt_iff₀ (mem_Ioi.mp hpos), zero_mul, sub_neg] at ht
  exact ht

/-- If the omitted response more than cancels the predicted drop, the
same curve is downhill for the frozen control and uphill for the live model. -/
theorem reversal (hE : DifferentiableAt ℝ E (x, S x))
    (hS : DifferentiableAt ℝ S x) {q : ℝ → X} {v : X}
    (hq : HasDerivAt q v 0) (hx : q 0 = x)
    (down : fderiv ℝ (frozen E S x) x v < 0)
    (dominates : -fderiv ℝ (frozen E S x) x v < response E S x v) :
    ∀ᶠ t : ℝ in 𝓝[>] 0, frozen E S x (q t) < live E S x ∧ live E S x < live E S (q t) := by
  have ctrl := (frozen_derivative hE).differentiableAt.hasFDerivAt
  have lower := small_step (ctrl.comp_hasDerivAt_of_eq 0 hq hx.symm) down
  have higher := small_step (path_derivative hE hS hq hx).neg (by linarith)
  filter_upwards [lower, higher] with t lo hi
  simp only [Function.comp_apply, hx, same_start] at lo
  change -live E S (q t) < -live E S (q 0) at hi
  rw [hx, neg_lt_neg_iff] at hi
  exact ⟨lo, hi⟩

end Chain

section Gradient
variable [InnerProductSpace ℝ X] [CompleteSpace X]

/-- Force is the negative gradient. The missing force is the negative Riesz
representative of the shell response, including the transpose action of DS. -/
theorem force_split (hE : DifferentiableAt ℝ E (x, S x))
    (hS : DifferentiableAt ℝ S x) :
    -(∇ (live E S) x) = -(∇ (frozen E S x) x) -
      (InnerProductSpace.toDual ℝ X).symm (response E S x) := by
  unfold gradient
  rw [(live_derivative hE hS).fderiv, map_add, sub_eq_add_neg, neg_add]

/-- Along the total negative gradient the composite energy has slope
minus the squared norm. Only accessible directions can be taken in a
constrained search, where the path derivative above is the relevant test. -/
theorem live_slope (hE : DifferentiableAt ℝ E (x, S x))
    (hS : DifferentiableAt ℝ S x) :
    HasDerivAt (fun t : ℝ => live E S (x + t • -(∇ (live E S) x)))
      (-(‖∇ (live E S) x‖ ^ 2)) 0 := by
  let g := ∇ (live E S) x
  have d : HasDerivAt (fun t : ℝ => x + t • -g) (-g) 0 := by
    simpa using ((hasDerivAt_id' (0 : ℝ)).smul_const (-g)).const_add x
  have grad : HasGradientAt (live E S) g x :=
    (live_derivative hE hS).differentiableAt.hasGradientAt
  have hd := grad.hasFDerivAt.comp_hasDerivAt_of_eq 0 d (by simp)
  simp only [InnerProductSpace.toDual_apply_apply, inner_neg_right,
    real_inner_self_eq_norm_sq] at hd
  exact hd

/-- Local guarantee for nonzero total gradient at a differentiable point.
No uniform step size, long-time convergence or reference attraction follows. -/
theorem live_descent (hE : DifferentiableAt ℝ E (x, S x))
    (hS : DifferentiableAt ℝ S x) (hg : ∇ (live E S) x ≠ 0) :
    -(‖∇ (live E S) x‖ ^ 2) < 0 ∧
    ∀ᶠ t : ℝ in 𝓝[>] 0, live E S (x + t • -(∇ (live E S) x)) < live E S x := by
  have neg := neg_neg_of_pos (sq_pos_of_pos (norm_pos_iff.mpr hg))
  exact ⟨neg, by simpa using small_step (live_slope hE hS) neg⟩

end Gradient

/-- A nonnegative energy with S(x) = x gives opposite derivatives at zero. -/
def exampleEnergy (p : ℝ × ℝ) : ℝ := (1 + p.1 - 2 * p.2) ^ 2

theorem opposite_slopes :
    HasDerivAt (frozen exampleEnergy id 0) 2 0 ∧
    HasDerivAt (live exampleEnergy id) (-2) 0 := by
  have d := hasDerivAt_id' (0 : ℝ)
  constructor
  · have ctrl := (d.const_add 1).pow 2
    norm_num at ctrl
    unfold frozen exampleEnergy
    simp only [id_eq, mul_zero, sub_zero]
    exact ctrl
  · have full := ((d.const_add 1).sub (d.const_mul 2)).pow 2
    norm_num at full
    exact full

/-- The frozen model prefers moving left, which raises the live energy.
Moving right by less than two lowers it, but a larger step overshoots. -/
theorem opposite_steps {h : ℝ} (hp : 0 < h) (hu : h < 2) :
    frozen exampleEnergy id 0 (-h) < live exampleEnergy id 0 ∧
    live exampleEnergy id 0 < live exampleEnergy id (-h) ∧
    live exampleEnergy id h < live exampleEnergy id 0 ∧
    live exampleEnergy id 0 < live exampleEnergy id 3 := by
  have good := mul_pos hp (sub_pos.mpr hu)
  have bad := mul_pos hp (add_pos hp (by norm_num : (0 : ℝ) < 2))
  simp only [frozen, live, exampleEnergy, id_eq]
  exact ⟨by linarith, by linarith, by linarith, by norm_num⟩

#print axioms same_start
#print axioms trial_drop_iff
#print axioms frozen_derivative
#print axioms live_derivative
#print axioms path_derivative
#print axioms small_step
#print axioms reversal
#print axioms force_split
#print axioms live_slope
#print axioms live_descent
#print axioms opposite_slopes
#print axioms opposite_steps
end WaterResponse
