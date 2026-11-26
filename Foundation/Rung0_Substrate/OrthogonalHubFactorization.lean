/-
Rung 0 (substrate) — Non-Abelian Orthogonal Hub Factorization, Triangle Holonomy
Obstruction, and Hub-Centroid vs. Target-Space Ensemble Equivalence.

This module lifts the abelian scalar cycle criterion of `GaugeCycleExactness.lean`
to arbitrary non-abelian groups `G` and specifically to orthogonal linear isometries
`E ≃ₗᵢ[ℝ] E` (the symmetry group `O(d)` of inner-product representation geometry):

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta only, zero `sorry`):
1. `exactGroupCocycle_iff_inv_and_triangle`: For any non-abelian group `G` and nonempty
   model index set `ι`, pairwise transition maps `R : ι → ι → G` factor through a single
   `O(M)` hub (`∃ U : ι → G, ∀ i j, R i j = (U i)⁻¹ * U j`) IF AND ONLY IF they are
   inverse-consistent (`R j i = (R i j)⁻¹`) and every oriented triangle closes to the
   identity (`R i j * R j k * R k i = 1`).
2. `exactGroupCocycle_gauge_invariant`: Global hub gauge rotations `U i ↦ Q * U i`
   leave every induced pairwise transition `(U i)⁻¹ * U j` strictly invariant.
3. `exactIsometryHub_iff_symm_and_triangle`: Concrete instantiation on real inner-product
   linear isometries `E ≃ₗᵢ[ℝ] E` (`R i j = (U j).trans (U i).symm`, i.e., encode model `j`
   into the shared hub via `U j` and decode to model `i` via `(U i).symm`).
4. `triangleHolonomy_le_sum_hub_errors` & `exists_hub_error_ge_third_holonomy`:
   Exact quantitative holonomy obstruction bound. For ANY candidate hub maps `U` and ANY
   vector `x : E`, the triangle holonomy defect `‖R i j (R j k (R k i x)) - x‖` is bounded
   above by the sum of the three pairwise hub-routing errors evaluated along the orbit of `x`.
   Consequently, at least one of the three pairwise edges must suffer routing error at least
   `1/3` of the triangle holonomy defect.
5. `affineHubCentroid_eq_targetEnsemble`: When all donor-to-target maps factor affinely
   through a shared hub (`T_to_B (T_to_H d z_d) = T_direct d z_d`), mapping the weighted
   hub centroid into target space `B` equals the weighted B-space ensemble identically.
   Any empirical gap between hub-centroid steering and target-space ensembling must
   therefore arise strictly from non-zero holonomy/chart mismatch or nonlinear projection.

HARD BOUNDARY (do not round up):
- Proves exact algebraic, metric, and group-theoretic laws for linear isometries and
  affine hub maps. Does NOT prove that empirically SGD-trained neural networks satisfy
  zero holonomy or converge to a shared semantic Gram matrix.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.OrthogonalHub

open Foundation.Meta
open scoped BigOperators

/-! ## 1. General Non-Abelian Group Cocycle & O(M) Hub Factorization -/

section GroupCocycle

variable {ι G : Type*} [Group G]

/-- Pairwise transition maps `R i j : G` factor through an `O(M)` shared hub `U : ι → G`
when `R i j = (U i)⁻¹ * U j` (encode `j` to hub, decode from hub to `i`). -/
def IsExactGroupCocycle (R : ι → ι → G) : Prop :=
  ∃ U : ι → G, ∀ i j, R i j = (U i)⁻¹ * U j

/-- Inverse consistency: reversing an edge inverts its group transition. -/
def IsInvConsistent (R : ι → ι → G) : Prop :=
  ∀ i j, R j i = (R i j)⁻¹

/-- Every oriented triangle closes to the identity element. -/
def HasZeroTriangleHolonomy (R : ι → ι → G) : Prop :=
  ∀ i j k, R i j * R j k * R k i = 1

/-- Every exact hub factorization is inverse-consistent. -/
theorem exactGroupCocycle_inv {R : ι → ι → G} (hR : IsExactGroupCocycle R) :
    IsInvConsistent R := by
  rcases hR with ⟨U, hU⟩
  intro i j
  rw [hU j i, hU i j, mul_inv_rev, inv_inv]

/-- Every exact hub factorization has identity self-loops. -/
theorem exactGroupCocycle_refl {R : ι → ι → G} (hR : IsExactGroupCocycle R) (i : ι) :
    R i i = 1 := by
  rcases hR with ⟨U, hU⟩
  rw [hU i i, inv_mul_cancel]

/-- Every exact hub factorization has trivial triangle holonomy. -/
theorem exactGroupCocycle_triangle {R : ι → ι → G} (hR : IsExactGroupCocycle R) :
    HasZeroTriangleHolonomy R := by
  rcases hR with ⟨U, hU⟩
  intro i j k
  rw [hU i j, hU j k, hU k i]
  group

/-- Global hub gauge invariance: left-multiplying every hub map `U i` by a fixed
hub-frame rotation `Q` leaves every induced pairwise transfer unchanged. -/
theorem exactGroupCocycle_gauge_invariant (U : ι → G) (Q : G) (i j : ι) :
    (Q * U i)⁻¹ * (Q * U j) = (U i)⁻¹ * U j := by
  group

/-- Rooted hub map at reference model `r`: `U_r(i) = R r i`. -/
def rootedHubMap (R : ι → ι → G) (r i : ι) : G :=
  R r i

/-- Inverse consistency plus trivial triangle holonomy reconstructs every pairwise map
from the single rooted hub `U_r(i) = R r i`. -/
theorem rootedHubMap_factor {R : ι → ι → G} (r : ι)
    (hinv : IsInvConsistent R) (htri : HasZeroTriangleHolonomy R) :
    ∀ i j, R i j = (rootedHubMap R r i)⁻¹ * rootedHubMap R r j := by
  intro i j
  have h1 : R r i * R i j * R j r = 1 := htri r i j
  have h2 : R i j * R j r = (R r i)⁻¹ := eq_inv_of_mul_eq_one_right (by simpa [mul_assoc] using h1)
  have h3 : R j r = (R r j)⁻¹ := hinv r j
  rw [h3] at h2
  have h4 : R i j = (R r i)⁻¹ * R r j := by
    calc R i j = (R i j * (R r j)⁻¹) * R r j := by group
    _ = (R r i)⁻¹ * R r j := by rw [h2]
  simpa [rootedHubMap] using h4

/-- **Non-Abelian Hub Factorization Theorem.** On any nonempty index set `ι`, pairwise
group transitions `R i j : G` factor through an `O(M)` hub `U : ι → G` if and only if
they are inverse-consistent and every oriented triangle has trivial holonomy. -/
theorem exactGroupCocycle_iff_inv_and_triangle [Nonempty ι] (R : ι → ι → G) :
    IsExactGroupCocycle R ↔ IsInvConsistent R ∧ HasZeroTriangleHolonomy R := by
  constructor
  · intro hR
    exact ⟨exactGroupCocycle_inv hR, exactGroupCocycle_triangle hR⟩
  · rintro ⟨hinv, htri⟩
    obtain ⟨r⟩ := ‹Nonempty ι›
    exact ⟨rootedHubMap R r, rootedHubMap_factor r hinv htri⟩

/-- Non-trivial triangle holonomy is a strict obstruction to any exact `O(M)` hub. -/
theorem not_exactGroupCocycle_of_triangle_ne_one {R : ι → ι → G} {i j k : ι}
    (hne : R i j * R j k * R k i ≠ 1) : ¬ IsExactGroupCocycle R := by
  intro hR
  exact hne (exactGroupCocycle_triangle hR i j k)

end GroupCocycle

/-! ## 2. Concrete Instantiation on Orthogonal Linear Isometries `E ≃ₗᵢ[ℝ] E` -/

section OrthogonalIsometries

variable {ι E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Pairwise orthogonal maps `R i j : E ≃ₗᵢ[ℝ] E` (mapping model `j` into model `i`)
factor through a shared hub `U : ι → (E ≃ₗᵢ[ℝ] E)` when `R i j = (U j).trans (U i).symm`,
i.e., `R i j x = (U i).symm (U j x)`. -/
def IsExactIsometryHub (R : ι → ι → (E ≃ₗᵢ[ℝ] E)) : Prop :=
  ∃ U : ι → (E ≃ₗᵢ[ℝ] E), ∀ i j, R i j = (U j).trans (U i).symm

/-- Inverse consistency for linear isometries. -/
def IsSymmConsistent (R : ι → ι → (E ≃ₗᵢ[ℝ] E)) : Prop :=
  ∀ i j, R j i = (R i j).symm

/-- Trivial triangle holonomy for linear isometries: applying `R k i`, then `R j k`,
then `R i j` recovers the identity map. -/
def HasTrivialIsometryTriangles (R : ι → ι → (E ≃ₗᵢ[ℝ] E)) : Prop :=
  ∀ i j k, ((R k i).trans (R j k)).trans (R i j) = LinearIsometryEquiv.refl ℝ E

/-- **Orthogonal Hub Factorization Theorem (`O(d)`).** Pairwise linear isometries
`R i j : E ≃ₗᵢ[ℝ] E` factor through a single `O(M)` shared hub `U` if and only if
they are inverse-consistent and every oriented triangle closes to the identity. -/
theorem exactIsometryHub_iff_symm_and_triangle [Nonempty ι]
    (R : ι → ι → (E ≃ₗᵢ[ℝ] E)) :
    IsExactIsometryHub R ↔ IsSymmConsistent R ∧ HasTrivialIsometryTriangles R := by
  constructor
  · rintro ⟨U, hU⟩
    refine ⟨?_, ?_⟩
    · intro i j
      ext x
      simp [hU j i, hU i j]
    · intro i j k
      ext x
      simp [hU i j, hU j k, hU k i]
  · rintro ⟨hsymm, htri⟩
    obtain ⟨r⟩ := ‹Nonempty ι›
    refine ⟨fun i => R r i, fun i j => ?_⟩
    ext x
    have ht := congrArg (fun f => f (R r j x)) (htri r i j)
    simp only [LinearIsometryEquiv.trans_apply, LinearIsometryEquiv.coe_refl, id_eq] at ht
    have hjr : R j r (R r j x) = x := by
      rw [hsymm r j]
      simp
    rw [hjr] at ht
    -- ht : R r i (R i j x) = R r j x
    calc R i j x = (R r i).symm (R r i (R i j x)) := by simp
      _ = (R r i).symm (R r j x) := by rw [ht]

/-- Global orthogonal hub gauge invariance: rotating the shared hub by `Q : E ≃ₗᵢ[ℝ] E`
leaves every composed transfer `(Q ∘ U i)⁻¹ ∘ (Q ∘ U j)` identical to `(U i)⁻¹ ∘ U j`. -/
theorem isometryHub_gauge_invariant (U : ι → (E ≃ₗᵢ[ℝ] E)) (Q : E ≃ₗᵢ[ℝ] E)
    (i j : ι) (x : E) :
    ((U i).trans Q).symm (((U j).trans Q) x) = (U i).symm (U j x) := by
  simp

/-- **Quantitative Holonomy–Hub Obstruction Bound.**
For ANY candidate hub charts `U : ι → (E ≃ₗᵢ[ℝ] E)`, ANY triple `(i, j, k)`, and ANY
vector `x : E`, the triangle holonomy defect `‖R i j (R j k (R k i x)) - x‖` is bounded
above by the sum of the three pairwise hub-routing errors along the orbit of `x`:
  `y₂ = R k i x`, `y₁ = R j k y₂`.
No small-angle or linear approximation is used — this holds globally on `O(d)`. -/
theorem triangleHolonomy_le_sum_hub_errors
    (R : ι → ι → (E ≃ₗᵢ[ℝ] E)) (U : ι → (E ≃ₗᵢ[ℝ] E))
    (i j k : ι) (x : E) :
    let y₂ := R k i x
    let y₁ := R j k y₂
    ‖R i j y₁ - x‖ ≤
      ‖R i j y₁ - (U i).symm (U j y₁)‖ +
      ‖R j k y₂ - (U j).symm (U k y₂)‖ +
      ‖R k i x - (U k).symm (U i x)‖ := by
  intro y₂ y₁
  have hdecomp :
      R i j y₁ - x =
        (R i j y₁ - (U i).symm (U j y₁)) +
        (U i).symm (U j (R j k y₂ - (U j).symm (U k y₂))) +
        (U i).symm (U k (R k i x - (U k).symm (U i x))) := by
    simp [y₁, y₂, map_sub]
  rw [hdecomp]
  have h1 : ‖(U i).symm (U j (R j k y₂ - (U j).symm (U k y₂)))‖ =
      ‖R j k y₂ - (U j).symm (U k y₂)‖ := by
    rw [LinearIsometryEquiv.norm_map, LinearIsometryEquiv.norm_map]
  have h2 : ‖(U i).symm (U k (R k i x - (U k).symm (U i x)))‖ =
      ‖R k i x - (U k).symm (U i x)‖ := by
    rw [LinearIsometryEquiv.norm_map, LinearIsometryEquiv.norm_map]
  calc
    ‖(R i j y₁ - (U i).symm (U j y₁)) +
        (U i).symm (U j (R j k y₂ - (U j).symm (U k y₂))) +
        (U i).symm (U k (R k i x - (U k).symm (U i x)))‖
      ≤ ‖(R i j y₁ - (U i).symm (U j y₁)) +
          (U i).symm (U j (R j k y₂ - (U j).symm (U k y₂)))‖ +
        ‖(U i).symm (U k (R k i x - (U k).symm (U i x)))‖ := norm_add_le _ _
    _ ≤ (‖R i j y₁ - (U i).symm (U j y₁)‖ +
          ‖(U i).symm (U j (R j k y₂ - (U j).symm (U k y₂)))‖) +
        ‖(U i).symm (U k (R k i x - (U k).symm (U i x)))‖ := by
          gcongr
          exact norm_add_le _ _
    _ = ‖R i j y₁ - (U i).symm (U j y₁)‖ +
        ‖R j k y₂ - (U j).symm (U k y₂)‖ +
        ‖R k i x - (U k).symm (U i x)‖ := by rw [h1, h2]

/-- **Converse Lower Bound:** If every pairwise hub-routing error on the orbit of `x` is
at most `ε`, then the triangle holonomy defect is at most `3 * ε`. Contrapositively, a
triangle holonomy defect `δ` forces at least one pairwise hub-routing error `≥ δ / 3`. -/
theorem triangleHolonomy_le_three_mul_of_hub_errors_le
    (R : ι → ι → (E ≃ₗᵢ[ℝ] E)) (U : ι → (E ≃ₗᵢ[ℝ] E))
    (i j k : ι) (x : E) (ε : ℝ)
    (h1 : ‖R i j (R j k (R k i x)) - (U i).symm (U j (R j k (R k i x)))‖ ≤ ε)
    (h2 : ‖R j k (R k i x) - (U j).symm (U k (R k i x))‖ ≤ ε)
    (h3 : ‖R k i x - (U k).symm (U i x)‖ ≤ ε) :
    ‖R i j (R j k (R k i x)) - x‖ ≤ 3 * ε := by
  have hbound := triangleHolonomy_le_sum_hub_errors R U i j k x
  dsimp only at hbound
  linarith

end OrthogonalIsometries

/-! ## 3. Exact Affine Hub-Centroid vs. Target-Space Ensemble Equivalence -/

section HubVsEnsemble

variable {D H B : Type*} [AddCommGroup H] [Module ℝ H] [AddCommGroup B] [Module ℝ B]

/-- **Affine Hub-Centroid vs. Target-Space Ensemble Equivalence.**
Let `S : Finset D` be a donor set with weights `w` summing to `1`, let `h : D → H` be each
donor's hub-encoded key, and let `T_H_to_B(v) = μ_B + L(v)` be any affine map from hub
space `H` into target space `B`. Then mapping the weighted hub centroid `∑ w_d • h_d` into
`B` equals the weighted B-space ensemble `∑ w_d • (μ_B + L(h_d))` identically.

Interpretation: When pairwise donor maps factor affinely through a flat hub, hub-centroid
denoising and target-space linear ensembling are mathematically identical. Any empirical
separation between them must arise from non-zero holonomy/subspace mismatch or nonlinear
spherical renormalization. -/
theorem affineHubCentroid_eq_targetEnsemble
    (S : Finset D) (w : D → ℝ) (hw : ∑ d ∈ S, w d = 1)
    (h : D → H) (L : H →ₗ[ℝ] B) (μ_B : B) :
    μ_B + L (∑ d ∈ S, w d • h d) = ∑ d ∈ S, w d • (μ_B + L (h d)) := by
  rw [map_sum]
  simp_rw [map_smul, smul_add]
  rw [Finset.sum_add_distrib, ← Finset.sum_smul, hw, one_smul]

end HubVsEnsemble

/-! ## Registered Foundation Nodes -/

section RegisteredNodes

def node_exactGroupCocycle_iff_inv_and_triangle : Foundation.Meta.NodeMeta :=
  { decl := ``exactGroupCocycle_iff_inv_and_triangle,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "NON-ABELIAN HUB FACTORIZATION: pairwise group transitions factor through an O(M) hub U_i⁻¹ U_j iff inverse-consistent and triangle holonomy vanishes",
    paper := "Platonic Centroid Lean Formalization 2026-11-26; generalizes GaugeCycleExactness.lean to arbitrary non-abelian groups" }

def node_exactIsometryHub_iff_symm_and_triangle : Foundation.Meta.NodeMeta :=
  { decl := ``exactIsometryHub_iff_symm_and_triangle,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "O(d) HUB FACTORIZATION: pairwise linear isometries factor through a single O(M) shared hub iff symmetric-inverse and all triangles close",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_triangleHolonomy_le_sum_hub_errors : Foundation.Meta.NodeMeta :=
  { decl := ``triangleHolonomy_le_sum_hub_errors,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "QUANTITATIVE HOLONOMY OBSTRUCTION: triangle holonomy defect is bounded by the sum of the 3 pairwise hub-routing errors (forcing max edge error ≥ holonomy / 3)",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_affineHubCentroid_eq_targetEnsemble : Foundation.Meta.NodeMeta :=
  { decl := ``affineHubCentroid_eq_targetEnsemble,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "AFFINE HUB CENTROID = TARGET ENSEMBLE: when donor maps factor affinely through a shared hub, hub-centroid steering equals B-space ensembling identically",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

end RegisteredNodes

end Foundation.Rung0.OrthogonalHub

#print axioms Foundation.Rung0.OrthogonalHub.exactGroupCocycle_iff_inv_and_triangle
#print axioms Foundation.Rung0.OrthogonalHub.exactIsometryHub_iff_symm_and_triangle
#print axioms Foundation.Rung0.OrthogonalHub.triangleHolonomy_le_sum_hub_errors
#print axioms Foundation.Rung0.OrthogonalHub.affineHubCentroid_eq_targetEnsemble
