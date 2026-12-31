/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.Endpoint`
- Milestone: `CB-001` (Symmetric-graph endpoint Laplacian response identity)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `post-lock` (`wayfaring` `experiments/physics/coherence_bridge/Endpoint.lean`, sha256 `c43e0224d5589059080848a89a03951d126ff3c0957999fb95f2559eb809f687`)
- Declarations: `5` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
Exploratory follow-up to CB-001, outside its preregistered tests.
Here t is the disturbance amplitude at a snapshot of the living field.
The operator is the spatial part of the common inertia, endpoint prescription.
-/
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.Endpoint
noncomputable section
variable {ι : Type*} [Fintype ι]

/-- A weighted graph Laplacian with no restrictions on the graph geometry. -/
def lap (w : ι → ι → ℝ) (u : ι → ℝ) (i : ι) : ℝ :=
  ∑ j, w i j * (u i - u j)

/-- The normalized action on a probe x. The background factor b is held fixed
during this derivative. An unchanged diagonal mass term cancels separately. -/
def op (w : ι → ι → ℝ) (b u x : ι → ℝ) (t : ℝ) (i : ι) : ℝ :=
  ∑ j, b i * Real.exp (-(t * u i / 2)) *
    (w i j * Real.exp (t * (u i + u j) / 2)) *
    (b i * Real.exp (-(t * u i / 2)) * x i - b j * Real.exp (-(t * u j / 2)) * x j)

def potential (w : ι → ι → ℝ) (u : ι → ℝ) (t : ℝ) (i : ι) : ℝ :=
  ∑ j, w i j * (Real.exp (t * ((u j - u i) / 2)) - 1)

/-- All off-diagonal changes cancel exactly, for arbitrary finite amplitude. -/
theorem diagonal_only (w : ι → ι → ℝ) (b u x : ι → ℝ) (t : ℝ) (i : ι) :
    op w b u x t i = op w b u x 0 i + b i ^ 2 * x i * potential w u t i := by
  unfold op potential
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro j _
  have e : Real.exp (-(t * u i / 2)) * Real.exp (t * (u i + u j) / 2) =
      Real.exp (t * u j / 2) := by rw [← Real.exp_add]; congr 1; ring
  have f : Real.exp (t * u j / 2) * Real.exp (-(t * u i / 2)) =
      Real.exp (t * ((u j - u i) / 2)) := by rw [← Real.exp_add]; congr 1; ring
  have g : Real.exp (t * u j / 2) * Real.exp (-(t * u j / 2)) = 1 := by
    rw [← Real.exp_add, add_neg_cancel, Real.exp_zero]
  simp only [zero_mul, zero_div, neg_zero, Real.exp_zero]
  rw [mul_mul_mul_comm (b i) _ (w i j), e]
  linear_combination b i ^ 2 * w i j * x i * f - b i * w i j * b j * x j * g

/-- The first residual insertion is minus half the graph Laplacian of the drive. -/
theorem potential_tangent (w : ι → ι → ℝ) (u : ι → ℝ) (i : ι) :
    HasDerivAt (fun t => potential w u t i) (-(lap w u i) / 2) 0 := by
  unfold potential lap
  rw [← Finset.sum_neg_distrib, div_eq_mul_inv, Finset.sum_mul]
  apply HasDerivAt.fun_sum
  intro j _
  have d := ((((hasDerivAt_id' (0 : ℝ)).mul_const ((u j - u i) / 2)).exp).sub_const 1).const_mul (w i j)
  convert d using 1
  rw [zero_mul, Real.exp_zero]
  ring

/-- A spatially uniform weight on the linear insertion integrates to zero
on a closed finite graph with symmetric bonds. -/
theorem total_lap_zero (w : ι → ι → ℝ) (h : ∀ i j, w i j = w j i) (u : ι → ℝ) :
    ∑ i, lap w u i = 0 := by
  let s := ∑ i, lap w u i
  have he : s = -s := by
    unfold s lap
    conv => lhs; rw [Finset.sum_comm]
    rw [← Finset.sum_neg_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rw [← Finset.sum_neg_distrib]
    apply Finset.sum_congr rfl
    intro j _
    rw [h j i]
    ring
  exact eq_zero_of_neg_eq (Eq.symm he)

/-- The surviving linear coupling to a nonuniform weight is a correlation of
edge differences. This is independent of a model for the weight itself. -/
theorem weighted_lap (w : ι → ι → ℝ) (h : ∀ i j, w i j = w j i) (u v : ι → ℝ) :
    2 * (∑ i, v i * lap w u i) =
      ∑ i, ∑ j, w i j * (v i - v j) * (u i - u j) := by
  unfold lap
  rw [two_mul]
  simp only [Finset.mul_sum]
  conv => lhs; rhs; rw [Finset.sum_comm]
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro j _
  rw [h j i]
  ring

/-- After uniform summation the entire finite residual is an even sum
of weighted squares. Nonnegative bonds therefore give a nonnegative sum.
No sign for a determinant or an acceleration follows from this identity. -/
theorem total_potential_squares (w : ι → ι → ℝ) (h : ∀ i j, w i j = w j i)
    (u : ι → ℝ) (t : ℝ) :
    2 * (∑ i, potential w u t i) = ∑ i, ∑ j, w i j *
      (Real.exp (t * (u j - u i) / 4) - Real.exp (t * (u i - u j) / 4)) ^ 2 := by
  unfold potential
  rw [two_mul]
  conv => lhs; rhs; rw [Finset.sum_comm]
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro j _
  have sq (a b : ℝ) : Real.exp (t * ((a - b) / 2)) = Real.exp (t * (a - b) / 4) ^ 2 := by
    rw [sq, ← Real.exp_add]
    congr 1
    ring
  have inv : Real.exp (t * (u j - u i) / 4) * Real.exp (t * (u i - u j) / 4) = 1 := by
    rw [← Real.exp_add, show t * (u j - u i) / 4 + t * (u i - u j) / 4 = 0 by ring,
      Real.exp_zero]
  rw [h j i, sq (u j) (u i), sq (u i) (u j)]
  linear_combination 2 * w i j * inv

#print axioms total_potential_squares
#print axioms weighted_lap
#print axioms diagonal_only
#print axioms potential_tangent
#print axioms total_lap_zero
end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_potential_tangent : NodeMeta :=
  { decl := ``potential_tangent,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: symmetric nearest-neighbor graph; SCOPE: post-lock CB-001 spatial contrast", "PROVENANCE: post-lock (CB-001, sha256=c43e0224d5589059)"],
    title := "CB-001 [post-lock] — Symmetric-graph endpoint Laplacian response tangent",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Endpoint.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.Endpoint
