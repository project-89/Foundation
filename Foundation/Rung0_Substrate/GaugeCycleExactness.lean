import Mathlib
import Foundation.Meta

namespace Foundation.Rung0

/-- A real-lift twist is exact when it is the coboundary of a site potential. -/
def IsExactRealTwist {ι : Type*} (Δ : ι → ι → ℝ) : Prop :=
  ∃ χ : ι → ℝ, ∀ i j, Δ i j = χ i - χ j

/-- Reversing an oriented edge negates its real-lift twist. -/
def IsAntisymmetricRealTwist {ι : Type*} (Δ : ι → ι → ℝ) : Prop :=
  ∀ i j, Δ i j = -Δ j i

/-- Every oriented triangle on three distinct sites has zero real-lift sum.
The distinctness restriction keeps antisymmetry load-bearing on one- and two-site types. -/
def HasZeroDistinctTriangleSums {ι : Type*} (Δ : ι → ι → ℝ) : Prop :=
  ∀ i j k, i ≠ j → j ≠ k → k ≠ i → Δ i j + Δ j k + Δ k i = 0

/-- Exact real-lift twists are antisymmetric. -/
theorem exactRealTwist_antisymmetric {ι : Type*} {Δ : ι → ι → ℝ}
    (hΔ : IsExactRealTwist Δ) : IsAntisymmetricRealTwist Δ := by
  rcases hΔ with ⟨χ, hχ⟩
  intro i j
  rw [hχ i j, hχ j i]
  ring

/-- Exact real-lift twists have zero sum on every distinct oriented triangle. -/
theorem exactRealTwist_zeroDistinctTriangleSums {ι : Type*} {Δ : ι → ι → ℝ}
    (hΔ : IsExactRealTwist Δ) : HasZeroDistinctTriangleSums Δ := by
  rcases hΔ with ⟨χ, hχ⟩
  intro i j k _ _ _
  rw [hχ i j, hχ j k, hχ k i]
  ring

/-- The potential normalized at root `r`: `χᵣ(i)=Δ(i,r)`. -/
def rootedTwistPotential {ι : Type*} (Δ : ι → ι → ℝ) (r i : ι) : ℝ :=
  Δ i r

/-- Antisymmetry forces the rooted potential to vanish at its root. -/
theorem rootedTwistPotential_root_eq_zero {ι : Type*} {Δ : ι → ι → ℝ}
    (hanti : IsAntisymmetricRealTwist Δ) (r : ι) :
    rootedTwistPotential Δ r r = 0 := by
  have h := hanti r r
  simp only [rootedTwistPotential]
  linarith

/-- Antisymmetry plus zero sums on all distinct triangles reconstructs every complete-directed
edge from the explicit rooted potential. -/
theorem rootedTwistPotential_coboundary {ι : Type*} {Δ : ι → ι → ℝ}
    (r : ι) (hanti : IsAntisymmetricRealTwist Δ)
    (htri : HasZeroDistinctTriangleSums Δ) :
    ∀ i j, Δ i j = rootedTwistPotential Δ r i - rootedTwistPotential Δ r j := by
  intro i j
  have hdiag : ∀ x, Δ x x = 0 := by
    intro x
    have h := hanti x x
    linarith
  by_cases hir : i = r
  · subst i
    rw [rootedTwistPotential_root_eq_zero hanti, rootedTwistPotential]
    simpa using hanti r j
  by_cases hjr : j = r
  · subst j
    simp only [rootedTwistPotential, hdiag r, sub_zero]
  by_cases hij : i = j
  · subst j
    simp [hdiag]
  · have hcycle := htri i j r hij hjr (Ne.symm hir)
    have hreverse := hanti r i
    simp only [rootedTwistPotential]
    linarith

/-- Complete-directed real-lift cycle criterion, with an explicit root construction. -/
theorem exactRealTwist_iff_antisymmetric_and_zeroDistinctTriangles
    {ι : Type*} [Nonempty ι] (Δ : ι → ι → ℝ) :
    IsExactRealTwist Δ ↔
      IsAntisymmetricRealTwist Δ ∧ HasZeroDistinctTriangleSums Δ := by
  constructor
  · intro h
    exact ⟨exactRealTwist_antisymmetric h, exactRealTwist_zeroDistinctTriangleSums h⟩
  · rintro ⟨hanti, htri⟩
    let r : ι := Classical.choice inferInstance
    exact ⟨rootedTwistPotential Δ r, rootedTwistPotential_coboundary r hanti htri⟩

/-- Registered finite-site capstone; the proof itself needs only nonemptiness. -/
theorem finite_exactRealTwist_iff_antisymmetric_and_zeroDistinctTriangles
    {ι : Type*} [Fintype ι] [Nonempty ι] (Δ : ι → ι → ℝ) :
    IsExactRealTwist Δ ↔
      IsAntisymmetricRealTwist Δ ∧ HasZeroDistinctTriangleSums Δ :=
  exactRealTwist_iff_antisymmetric_and_zeroDistinctTriangles Δ

/-- Sum of a real-lift twist along the first `n` directed edges of a vertex sequence. -/
def finitePathTwistSum {ι : Type*} (Δ : ι → ι → ℝ) (v : ℕ → ι) (n : ℕ) : ℝ :=
  ∑ k ∈ Finset.range n, Δ (v k) (v (k + 1))

/-- An exact twist telescopes along every finite path. -/
theorem exactRealTwist_finitePathTwistSum {ι : Type*} {Δ : ι → ι → ℝ}
    (χ : ι → ℝ) (hχ : ∀ i j, Δ i j = χ i - χ j)
    (v : ℕ → ι) (n : ℕ) :
    finitePathTwistSum Δ v n = χ (v 0) - χ (v n) := by
  unfold finitePathTwistSum
  simp_rw [hχ]
  exact Finset.sum_range_sub' (fun k => χ (v k)) n

/-- Every finite closed walk has zero real-lift sum under an exact twist. -/
theorem exactRealTwist_closedWalk_sum_zero {ι : Type*} {Δ : ι → ι → ℝ}
    (hΔ : IsExactRealTwist Δ) (v : ℕ → ι) (n : ℕ)
    (hclosed : v n = v 0) :
    finitePathTwistSum Δ v n = 0 := by
  rcases hΔ with ⟨χ, hχ⟩
  rw [exactRealTwist_finitePathTwistSum χ hχ v n, hclosed, sub_self]

/-- A nonzero oriented triangle sum obstructs exactness. -/
theorem not_exactRealTwist_of_triangle_sum_ne_zero {ι : Type*}
    (Δ : ι → ι → ℝ) (i j k : ι)
    (hcurv : Δ i j + Δ j k + Δ k i ≠ 0) :
    ¬ IsExactRealTwist Δ := by
  rintro ⟨χ, hχ⟩
  apply hcurv
  rw [hχ i j, hχ j k, hχ k i]
  ring

/-- A fixed antisymmetric three-site real-lift twist with nonzero triangle sum. -/
def triangleCurvatureWitness (i j : Fin 3) : ℝ :=
  if i = 0 ∧ j = 1 then 1 else if i = 1 ∧ j = 0 then -1 else 0

theorem triangleCurvatureWitness_antisymmetric :
    IsAntisymmetricRealTwist triangleCurvatureWitness := by
  intro i j
  fin_cases i <;> fin_cases j <;> simp [triangleCurvatureWitness]

/-- The fixed antisymmetric witness is not exact because its `0→1→2→0` sum is one. -/
theorem triangleCurvatureWitness_not_exact :
    ¬ IsExactRealTwist triangleCurvatureWitness := by
  apply not_exactRealTwist_of_triangle_sum_ne_zero triangleCurvatureWitness 0 1 2
  simp [triangleCurvatureWitness]

end Foundation.Rung0

#print axioms Foundation.Rung0.exactRealTwist_iff_antisymmetric_and_zeroDistinctTriangles
#print axioms Foundation.Rung0.finite_exactRealTwist_iff_antisymmetric_and_zeroDistinctTriangles
#print axioms Foundation.Rung0.exactRealTwist_closedWalk_sum_zero
#print axioms Foundation.Rung0.triangleCurvatureWitness_not_exact

namespace Foundation.Rung0

def node_finite_exactRealTwist_iff_antisymmetric_and_zeroDistinctTriangles :
    Foundation.Meta.NodeMeta :=
  { decl := ``finite_exactRealTwist_iff_antisymmetric_and_zeroDistinctTriangles,
    rung := 0, kind := .proven, root := .mathematics,
    title := "FINITE EXACT-REAL-TWIST CYCLE CRITERION: on a finite nonempty complete-directed real-lift site set, exactness is equivalent to antisymmetry plus zero sums on all pairwise-distinct oriented triangles",
    paper := "LMFORMAL-0015; finite nonempty complete-directed real-lift scope only; no sparse-graph, Circle-valued, non-abelian, dynamics, routing, addressing, learning, memory, experiment, or capability claim" }

end Foundation.Rung0
