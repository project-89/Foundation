/-
Rung 0 (substrate) — Group Coboundary / Hub Factorization, Quantitative Triangle
Holonomy Obstruction, and Affine Hub-Centroid vs. Target-Space Ensemble Equivalence.

This module lifts the abelian real-lift cycle criterion of `GaugeCycleExactness.lean`
to arbitrary (possibly non-abelian) groups `G` and specifically to the linear isometry
group `E ≃ₗᵢ[ℝ] E` of any real inner-product space `E` (which specializes to `O(d)`,
including reflections, when `finrank ℝ E = d`):

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta + GaugeCycleExactness only, zero `sorry`):
1. **Arbitrary-Group Hub Factorization & Gauge Uniqueness:**
   - `exactGroupCocycle_iff_inv_and_triangle`: For ANY group `G` and ANY index type `ι`
     (empty or nonempty), pairwise transition maps `R : ι → ι → G` factor through a
     `G`-valued hub (`∃ U : ι → G, ∀ i j, R i j = (U i)⁻¹ * U j`) IF AND ONLY IF they are
     inverse-consistent (`R j i = (R i j)⁻¹`) and every oriented triangle closes to the
     identity (`R i j * R j k * R k i = 1`; note that degenerate triangles `i = j = k`
     together with inverse consistency enforce `R i i = 1`, while inverse consistency is
     NOT redundant, witnessed by `invConsistent_not_implied_by_triangle` on
     `Multiplicative (ZMod 3)` with `R ≡ Multiplicative.ofAdd (1 : ZMod 3)`).
   - `exactGroupCocycle_gauge_invariant` & `exactGroupCocycle_unique_up_to_gauge`:
     Global hub gauge transformations `U i ↦ Q * U i` leave every induced pairwise
     transition `(U i)⁻¹ * U j` identical, and conversely any two hubs generating the same
     pairwise transitions differ by a global left gauge element `Q : G` (`∀ i, V i = Q * U i`).
   - `not_exactGroupCocycle_of_triangle_ne_one`: Any non-trivial triangle holonomy
     obstructs exact hub factorization.
   - `exactRealTwist_iff_exactGroupCocycle_multiplicative`: Direct specialization bridge
     proving that `GaugeCycleExactness.IsExactRealTwist` is the `Multiplicative ℝ` special
     case of `IsExactGroupCocycle`.
2. **Concrete Instantiation on the Linear Isometry Group `E ≃ₗᵢ[ℝ] E`:**
   - `exactIsometryHub_iff_symm_and_triangle`: Derived directly from the group theorem via
     the group structure on `E ≃ₗᵢ[ℝ] E` (`R i j = (U j).trans (U i).symm`).
   - `isometryHub_gauge_invariant`, `isometryHub_gauge_invariant_equiv`, &
     `exactIsometryHub_unique_up_to_gauge`: Global hub gauge invariance and uniqueness up
     to a single global linear isometry `Q : E ≃ₗᵢ[ℝ] E` (`∀ i, V i = (U i).trans Q`).
3. **Quantitative Two-Sided Triangle Holonomy–Hub Obstruction Bounds:**
   - `triangleHolonomy_le_sum_hub_errors`: For ANY candidate hub maps `U : ι → (E ≃ₗᵢ[ℝ] E)`,
     ANY triple `(i, j, k)`, and ANY vector `x : E`, the triangle holonomy defect
     `‖R i j (R j k (R k i x)) - x‖` is bounded above by the sum of the three pairwise
     hub-routing errors along the orbit of `x`.
   - `exists_hub_error_ge_third_holonomy` & `third_holonomy_le_max_hub_errors`:
     Explicit lower bound: at least one of the three pairwise edges along the orbit of `x`
     has hub-routing error `≥ ‖R i j (R j k (R k i x)) - x‖ / 3`.
   - `triangleHolonomy_le_three_mul_of_hub_errors_le`: Uniform edge-error upper bound: if
     all three pairwise hub-routing errors along the orbit of `x` are `≤ ε`, then the
     triangle holonomy defect is `≤ 3 * ε`.
   - `rootedIsometryHub_edge_error_eq_triangleHolonomy`,
     `triangleHolonomy_le_three_mul_of_uniform_hub_error`, &
     `rootedIsometryHub_error_le_of_uniform_holonomy`:
     Converse-side exact identity and normalized two-sided factor-3 bounds: under
     `IsSymmConsistent R`, the rooted hub `U_r(i) = R r i` achieves edge-`(i, j)` routing
     error at `y` equal to the triangle-`(r, i, j)` holonomy defect at `R r j y`. Hence
     any uniform relative hub-error bound `≤ ε ‖y‖` forces relative triangle holonomy
     `≤ 3 ε ‖x‖`, while any uniform relative triangle-holonomy bound `≤ η ‖x‖` yields
     relative rooted-hub edge error `≤ η ‖y‖`.
4. **Affine Hub-Centroid vs. Target-Space Ensemble Equivalence:**
   - `affineHubCentroid_eq_targetEnsemble`: Any affine map `v ↦ μ_B + L v` preserves
     affine combinations (`∑ w_d = 1`), with `affineHubCentroid_requires_unit_weight`
     witnessing that `∑ w_d = 1` cannot be dropped when `μ_B ≠ 0`.
   - `factorized_affineHubCentroid_eq_targetEnsemble`: Explicit donor-map factorization
     form: when `T_direct d (z d) = μ_B + L (T_to_H d (z d))` for every donor `d`, mapping
     the weighted hub centroid into `B` equals the weighted `B`-space ensemble identically.

HARD BOUNDARY (do not round up):
- Proves exact algebraic, metric, and group-theoretic laws for arbitrary groups, linear
  isometries on a SINGLE shared ambient inner-product space `E`, and affine maps.
- Linear isometries `E ≃ₗᵢ[ℝ] E` form the full orthogonal group `O(E)` (including
  reflections), NOT exclusively proper rotations `SO(E)`.
- In Section 2, all pairwise maps `R i j` act on the SAME ambient space `E`; heterogeneous
  model spaces require separate subspace embeddings (see `FiberBundleBaseRouting.lean`).
- Interpretation of `factorized_affineHubCentroid_eq_targetEnsemble` (that empirical
  gaps between hub-centroid steering and target-space ensembling arise from weight
  non-normalization, per-donor chart/factor mismatch, holonomy, or nonlinear projection)
  is outside the Lean theorem.
- Does NOT prove that empirically trained systems satisfy zero holonomy or converge to a
  shared semantic Gram matrix.
- `NodeMeta.imports := []` follows `Foundation.Meta.NodeMeta.imports` (external carried
  results only; Lean-level dependencies are tracked mechanically by `Tools/GenViews.lean`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.GaugeCycleExactness

namespace Foundation.Rung0.OrthogonalHub

open Foundation.Meta Foundation.Rung0

/-! ## 1. General Arbitrary-Group Coboundary / Hub Factorization -/

section GroupCocycle

variable {ι G : Type*} [Group G]

/-- Pairwise transition maps `R i j : G` factor through a `G`-valued shared hub
`U : ι → G` (a 1-coboundary) when `R i j = (U i)⁻¹ * U j` (encode `j` to hub, decode
from hub to `i`). -/
def IsExactGroupCocycle (R : ι → ι → G) : Prop :=
  ∃ U : ι → G, ∀ i j, R i j = (U i)⁻¹ * U j

/-- Inverse consistency: reversing an edge inverts its group transition. -/
def IsInvConsistent (R : ι → ι → G) : Prop :=
  ∀ i j, R j i = (R i j)⁻¹

/-- Every oriented triangle closes to the identity element.
Note: degenerate triangles `i = j = k` give `R i i * R i i * R i i = 1`, which together
with `IsInvConsistent` (`R i i = (R i i)⁻¹`) forces `R i i = 1`. Conversely, `IsInvConsistent`
is NOT implied by `HasZeroTriangleHolonomy` alone; see `invConsistent_not_implied_by_triangle`
(`G = Multiplicative (ZMod 3)`, `R ≡ Multiplicative.ofAdd (1 : ZMod 3)`). -/
def HasZeroTriangleHolonomy (R : ι → ι → G) : Prop :=
  ∀ i j k, R i j * R j k * R k i = 1

/-- **Non-Redundancy Witness for `IsInvConsistent`.**
In `G = Multiplicative (ZMod 3)` on `ι = Unit`, the constant map
`R _ _ = Multiplicative.ofAdd (1 : ZMod 3)` satisfies `g * g * g = 1` (trivial triangle
holonomy) while failing `IsInvConsistent` (`g ≠ g⁻¹`). -/
theorem invConsistent_not_implied_by_triangle :
    HasZeroTriangleHolonomy (fun _ _ : Unit => Multiplicative.ofAdd (1 : ZMod 3)) ∧
      ¬ IsInvConsistent (fun _ _ : Unit => Multiplicative.ofAdd (1 : ZMod 3)) := by
  unfold HasZeroTriangleHolonomy IsInvConsistent
  decide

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
gauge element `Q : G` leaves every induced pairwise transition unchanged. -/
theorem exactGroupCocycle_gauge_invariant (U : ι → G) (Q : G) (i j : ι) :
    (Q * U i)⁻¹ * (Q * U j) = (U i)⁻¹ * U j := by
  group

/-- **Hub Uniqueness up to Global Gauge (`G`).**
If two `G`-valued hubs `U, V : ι → G` induce the exact same pairwise transitions
`∀ i j, (U i)⁻¹ * U j = (V i)⁻¹ * V j`, then there exists a global gauge element `Q : G`
such that `∀ i, V i = Q * U i`. (Holds for both empty and nonempty `ι`.) -/
theorem exactGroupCocycle_unique_up_to_gauge (U V : ι → G)
    (h : ∀ i j, (U i)⁻¹ * U j = (V i)⁻¹ * V j) :
    ∃ Q : G, ∀ i, V i = Q * U i := by
  by_cases hne : Nonempty ι
  · obtain ⟨r⟩ := hne
    refine ⟨V r * (U r)⁻¹, fun i => ?_⟩
    have hri := h r i
    calc V i = V r * ((V r)⁻¹ * V i) := by group
      _ = V r * ((U r)⁻¹ * U i) := by rw [← hri]
      _ = (V r * (U r)⁻¹) * U i := by group
  · refine ⟨1, fun i => (hne ⟨i⟩).elim⟩

/-- Rooted hub map at reference index `r`: `U_r(i) = R r i`. -/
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

/-- **Arbitrary-Group Hub Factorization Theorem.** On ANY index type `ι` (empty or nonempty),
pairwise group transitions `R i j : G` factor through a `G`-valued hub `U : ι → G` if and
only if they are inverse-consistent and every oriented triangle has trivial holonomy. -/
theorem exactGroupCocycle_iff_inv_and_triangle (R : ι → ι → G) :
    IsExactGroupCocycle R ↔ IsInvConsistent R ∧ HasZeroTriangleHolonomy R := by
  constructor
  · intro hR
    exact ⟨exactGroupCocycle_inv hR, exactGroupCocycle_triangle hR⟩
  · rintro ⟨hinv, htri⟩
    by_cases hne : Nonempty ι
    · obtain ⟨r⟩ := hne
      exact ⟨rootedHubMap R r, rootedHubMap_factor r hinv htri⟩
    · exact ⟨fun i => (hne ⟨i⟩).elim, fun i => (hne ⟨i⟩).elim⟩

/-- Non-trivial triangle holonomy is a strict obstruction to any exact `G`-valued hub. -/
theorem not_exactGroupCocycle_of_triangle_ne_one {R : ι → ι → G} {i j k : ι}
    (hne : R i j * R j k * R k i ≠ 1) : ¬ IsExactGroupCocycle R := by
  intro hR
  exact hne (exactGroupCocycle_triangle hR i j k)

/-- **Specialization Bridge to `GaugeCycleExactness`.**
For any real-lift twist `Δ : ι → ι → ℝ`, exactness in the sense of `GaugeCycleExactness`
(`∃ χ, ∀ i j, Δ i j = χ i - χ j`) is equivalent to exact group-cocycle factorization in
the abelian group `Multiplicative ℝ` via `R i j = Multiplicative.ofAdd (Δ i j)`. -/
theorem exactRealTwist_iff_exactGroupCocycle_multiplicative (Δ : ι → ι → ℝ) :
    IsExactRealTwist Δ ↔
      IsExactGroupCocycle (fun i j => Multiplicative.ofAdd (Δ i j)) := by
  constructor
  · rintro ⟨χ, hχ⟩
    refine ⟨fun i => Multiplicative.ofAdd (-χ i), fun i j => ?_⟩
    apply Multiplicative.toAdd.injective
    simp only [toAdd_ofAdd, toAdd_mul, toAdd_inv, hχ i j]
    ring
  · rintro ⟨U, hU⟩
    refine ⟨fun i => -(Multiplicative.toAdd (U i)), fun i j => ?_⟩
    have hij := congrArg Multiplicative.toAdd (hU i j)
    simp only [toAdd_ofAdd, toAdd_mul, toAdd_inv] at hij
    linarith

end GroupCocycle

/-! ## 2. Concrete Instantiation on the Linear Isometry Group `E ≃ₗᵢ[ℝ] E` -/

section OrthogonalIsometries

variable {ι E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Pairwise linear isometries `R i j : E ≃ₗᵢ[ℝ] E` (mapping model `j` into model `i`
inside a shared ambient inner-product space `E`) factor through a shared linear-isometry
hub `U : ι → (E ≃ₗᵢ[ℝ] E)` when `R i j = (U j).trans (U i).symm`, i.e.
`R i j x = (U i).symm (U j x)`. -/
def IsExactIsometryHub (R : ι → ι → (E ≃ₗᵢ[ℝ] E)) : Prop :=
  ∃ U : ι → (E ≃ₗᵢ[ℝ] E), ∀ i j, R i j = (U j).trans (U i).symm

/-- Inverse consistency for linear isometries. -/
def IsSymmConsistent (R : ι → ι → (E ≃ₗᵢ[ℝ] E)) : Prop :=
  ∀ i j, R j i = (R i j).symm

/-- Trivial triangle holonomy for linear isometries: applying `R k i`, then `R j k`,
then `R i j` recovers the identity map. -/
def HasTrivialIsometryTriangles (R : ι → ι → (E ≃ₗᵢ[ℝ] E)) : Prop :=
  ∀ i j k, ((R k i).trans (R j k)).trans (R i j) = LinearIsometryEquiv.refl ℝ E

/-- Group-bridge equivalences connecting `E ≃ₗᵢ[ℝ] E` predicates directly to Section 1
via Mathlib's `Group (E ≃ₗᵢ[ℝ] E)` instance (`f * g = g.trans f`, `f⁻¹ = f.symm`, `1 = refl`). -/
theorem isExactIsometryHub_iff_isExactGroupCocycle (R : ι → ι → (E ≃ₗᵢ[ℝ] E)) :
    IsExactIsometryHub R ↔ IsExactGroupCocycle R := by
  rfl

theorem isSymmConsistent_iff_isInvConsistent (R : ι → ι → (E ≃ₗᵢ[ℝ] E)) :
    IsSymmConsistent R ↔ IsInvConsistent R := by
  rfl

theorem hasTrivialIsometryTriangles_iff_hasZeroTriangleHolonomy (R : ι → ι → (E ≃ₗᵢ[ℝ] E)) :
    HasTrivialIsometryTriangles R ↔ HasZeroTriangleHolonomy R := by
  constructor
  · intro h i j k
    ext x
    have hx := congrArg (fun f : E ≃ₗᵢ[ℝ] E => f x) (h i j k)
    exact hx
  · intro h i j k
    ext x
    have hx := congrArg (fun f : E ≃ₗᵢ[ℝ] E => f x) (h i j k)
    exact hx

/-- **Linear-Isometry Hub Factorization Theorem (`E ≃ₗᵢ[ℝ] E`).**
On ANY index type `ι` (empty or nonempty), pairwise linear isometries `R i j : E ≃ₗᵢ[ℝ] E`
factor through a shared linear-isometry hub `U` if and only if they are inverse-consistent
and every oriented triangle closes to the identity. Derived directly from
`exactGroupCocycle_iff_inv_and_triangle` via `Group (E ≃ₗᵢ[ℝ] E)`. -/
theorem exactIsometryHub_iff_symm_and_triangle
    (R : ι → ι → (E ≃ₗᵢ[ℝ] E)) :
    IsExactIsometryHub R ↔ IsSymmConsistent R ∧ HasTrivialIsometryTriangles R := by
  rw [isExactIsometryHub_iff_isExactGroupCocycle, isSymmConsistent_iff_isInvConsistent,
    hasTrivialIsometryTriangles_iff_hasZeroTriangleHolonomy]
  exact exactGroupCocycle_iff_inv_and_triangle R

/-- Global linear-isometry hub gauge invariance (pointwise form): post-composing every hub
map `U i` with a fixed linear isometry `Q : E ≃ₗᵢ[ℝ] E` (i.e. left gauge `U i ↦ Q ∘ U i`,
written `(U i).trans Q`) leaves every composed transfer `(Q ∘ U i)⁻¹ ∘ (Q ∘ U j)` identical
to `(U i)⁻¹ ∘ U j`. (Note: right-composing `U i ↦ U i ∘ Q` instead conjugates transfers to
`Q⁻¹ ∘ (U i)⁻¹ ∘ U j ∘ Q`, which is NOT invariant in non-abelian `O(E)`.) -/
theorem isometryHub_gauge_invariant (U : ι → (E ≃ₗᵢ[ℝ] E)) (Q : E ≃ₗᵢ[ℝ] E)
    (i j : ι) (x : E) :
    ((U i).trans Q).symm (((U j).trans Q) x) = (U i).symm (U j x) := by
  simp

/-- Global linear-isometry hub gauge invariance (equivalence-level form). -/
theorem isometryHub_gauge_invariant_equiv (U : ι → (E ≃ₗᵢ[ℝ] E)) (Q : E ≃ₗᵢ[ℝ] E) (i j : ι) :
    ((U j).trans Q).trans ((U i).trans Q).symm = (U j).trans (U i).symm := by
  ext x
  exact isometryHub_gauge_invariant U Q i j x

/-- **Linear-Isometry Hub Uniqueness up to Global Gauge (`E ≃ₗᵢ[ℝ] E`).**
Any two hubs `U, V : ι → (E ≃ₗᵢ[ℝ] E)` generating the exact same pairwise transfers differ
by a single global linear isometry `Q : E ≃ₗᵢ[ℝ] E` (`∀ i, V i = (U i).trans Q`). -/
theorem exactIsometryHub_unique_up_to_gauge (U V : ι → (E ≃ₗᵢ[ℝ] E))
    (h : ∀ i j, (U j).trans (U i).symm = (V j).trans (V i).symm) :
    ∃ Q : E ≃ₗᵢ[ℝ] E, ∀ i, V i = (U i).trans Q := by
  have hG : ∀ i j, (U i)⁻¹ * U j = (V i)⁻¹ * V j := h
  obtain ⟨Q, hQ⟩ := exactGroupCocycle_unique_up_to_gauge U V hG
  exact ⟨Q, hQ⟩

/-- **Quantitative Triangle-Holonomy Obstruction Sum Bound.**
For ANY candidate hub charts `U : ι → (E ≃ₗᵢ[ℝ] E)`, ANY triple `(i, j, k)`, and ANY
vector `x : E`, the triangle holonomy defect `‖R i j (R j k (R k i x)) - x‖` is bounded
above by the sum of the three pairwise hub-routing errors along the orbit of `x`:
  `y₂ = R k i x`, `y₁ = R j k y₂`.
No small-angle or linear approximation is used — this holds globally on `E ≃ₗᵢ[ℝ] E`. -/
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

/-- **Quantitative Lower Bound on Worst Pairwise Hub-Routing Error (`δ / 3`).**
For ANY candidate hub `U`, ANY triple `(i, j, k)`, and ANY `x : E`, at least one of the
three pairwise hub-routing errors along the orbit of `x` is at least one-third of the
triangle holonomy defect `δ = ‖R i j (R j k (R k i x)) - x‖`. -/
theorem exists_hub_error_ge_third_holonomy
    (R : ι → ι → (E ≃ₗᵢ[ℝ] E)) (U : ι → (E ≃ₗᵢ[ℝ] E))
    (i j k : ι) (x : E) :
    let y₂ := R k i x
    let y₁ := R j k y₂
    let δ := ‖R i j y₁ - x‖
    δ / 3 ≤ ‖R i j y₁ - (U i).symm (U j y₁)‖ ∨
    δ / 3 ≤ ‖R j k y₂ - (U j).symm (U k y₂)‖ ∨
    δ / 3 ≤ ‖R k i x - (U k).symm (U i x)‖ := by
  intro y₂ y₁ δ
  have hbound := triangleHolonomy_le_sum_hub_errors R U i j k x
  dsimp only at hbound
  by_contra h
  push Not at h
  rcases h with ⟨h1, h2, h3⟩
  linarith

/-- Maximum-edge form of `exists_hub_error_ge_third_holonomy`:
`‖R i j y₁ - x‖ / 3 ≤ max e_ij (max e_jk e_ki)`. -/
theorem third_holonomy_le_max_hub_errors
    (R : ι → ι → (E ≃ₗᵢ[ℝ] E)) (U : ι → (E ≃ₗᵢ[ℝ] E))
    (i j k : ι) (x : E) :
    let y₂ := R k i x
    let y₁ := R j k y₂
    ‖R i j y₁ - x‖ / 3 ≤
      max ‖R i j y₁ - (U i).symm (U j y₁)‖
        (max ‖R j k y₂ - (U j).symm (U k y₂)‖ ‖R k i x - (U k).symm (U i x)‖) := by
  intro y₂ y₁
  rcases exists_hub_error_ge_third_holonomy R U i j k x with h1 | h2 | h3
  · exact le_trans h1 (le_max_left _ _)
  · exact le_trans h2 (le_trans (le_max_left _ _) (le_max_right _ _))
  · exact le_trans h3 (le_trans (le_max_right _ _) (le_max_right _ _))

/-- **Uniform Edge-Error Upper Bound on Triangle Holonomy.**
If all three pairwise hub-routing errors along the orbit of `x` are at most `ε`, then the
triangle holonomy defect is at most `3 * ε`. -/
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

/-- **Converse-Side Exact Identity (Rooted Hub Error = Triangle Holonomy Defect).**
Under inverse consistency (`IsSymmConsistent R`), the rooted hub `U_r(i) = R r i` suffers
pairwise edge-`(i, j)` routing error at `y` EQUAL to the triangle-`(r, i, j)` holonomy
defect evaluated at `x = R r j y`:
  `‖R i j y - (R r i).symm (R r j y)‖ = ‖R r i (R i j (R j r (R r j y))) - R r j y‖`.
See `triangleHolonomy_le_three_mul_of_uniform_hub_error` and
`rootedIsometryHub_error_le_of_uniform_holonomy` for the normalized two-sided factor-3 bounds. -/
theorem rootedIsometryHub_edge_error_eq_triangleHolonomy
    (R : ι → ι → (E ≃ₗᵢ[ℝ] E)) (hsymm : IsSymmConsistent R)
    (r i j : ι) (y : E) :
    ‖R i j y - (R r i).symm (R r j y)‖ =
      ‖R r i (R i j (R j r (R r j y))) - R r j y‖ := by
  have hjr : R j r (R r j y) = y := by
    rw [hsymm r j]
    simp
  rw [hjr]
  calc ‖R i j y - (R r i).symm (R r j y)‖
      = ‖R r i (R i j y - (R r i).symm (R r j y))‖ :=
        ((R r i).norm_map _).symm
    _ = ‖R r i (R i j y) - R r j y‖ := by
        rw [map_sub, LinearIsometryEquiv.apply_symm_apply]

/-- **Normalized Factor-3 Lower-Bound Side (Uniform Relative Hub Error → Relative Holonomy).**
If a candidate hub `U` achieves uniform relative pairwise routing error
`∀ a b y, ‖R a b y - (U a).symm (U b y)‖ ≤ ε * ‖y‖`, then every triangle holonomy defect
satisfies `‖R i j (R j k (R k i x)) - x‖ ≤ 3 * ε * ‖x‖` (using isometry invariance of
norms along the orbit `‖R j k (R k i x)‖ = ‖R k i x‖ = ‖x‖`). -/
theorem triangleHolonomy_le_three_mul_of_uniform_hub_error
    (R : ι → ι → (E ≃ₗᵢ[ℝ] E)) (U : ι → (E ≃ₗᵢ[ℝ] E)) (ε : ℝ)
    (hε : ∀ a b (y : E), ‖R a b y - (U a).symm (U b y)‖ ≤ ε * ‖y‖)
    (i j k : ι) (x : E) :
    ‖R i j (R j k (R k i x)) - x‖ ≤ 3 * ε * ‖x‖ := by
  have h1 : ‖R i j (R j k (R k i x)) - (U i).symm (U j (R j k (R k i x)))‖ ≤ ε * ‖x‖ := by
    have h := hε i j (R j k (R k i x))
    rwa [(R j k).norm_map, (R k i).norm_map] at h
  have h2 : ‖R j k (R k i x) - (U j).symm (U k (R k i x))‖ ≤ ε * ‖x‖ := by
    have h := hε j k (R k i x)
    rwa [(R k i).norm_map] at h
  have h3 : ‖R k i x - (U k).symm (U i x)‖ ≤ ε * ‖x‖ := hε k i x
  have hsum := triangleHolonomy_le_three_mul_of_hub_errors_le R U i j k x (ε * ‖x‖) h1 h2 h3
  linarith

/-- **Normalized Factor-3 Upper-Bound Side (Uniform Relative Holonomy → Rooted Hub Error).**
Under inverse consistency (`IsSymmConsistent R`), if every triangle holonomy defect satisfies
`‖R a b (R b c (R c a x)) - x‖ ≤ η * ‖x‖`, then for any chosen root `r : ι`, the rooted
hub `U_r(i) = R r i` achieves uniform relative pairwise routing error
`‖R i j y - (R r i).symm (R r j y)‖ ≤ η * ‖y‖`. -/
theorem rootedIsometryHub_error_le_of_uniform_holonomy
    (R : ι → ι → (E ≃ₗᵢ[ℝ] E)) (hsymm : IsSymmConsistent R) (η : ℝ)
    (hη : ∀ a b c (x : E), ‖R a b (R b c (R c a x)) - x‖ ≤ η * ‖x‖)
    (r i j : ι) (y : E) :
    ‖R i j y - (R r i).symm (R r j y)‖ ≤ η * ‖y‖ := by
  rw [rootedIsometryHub_edge_error_eq_triangleHolonomy R hsymm r i j y]
  exact (hη r i j (R r j y)).trans_eq (by rw [(R r j).norm_map])

end OrthogonalIsometries

/-! ## 3. Exact Affine Hub-Centroid vs. Target-Space Ensemble Equivalence -/

section HubVsEnsemble

variable {D H B : Type*} [AddCommGroup H] [Module ℝ H] [AddCommGroup B] [Module ℝ B]

/-- **Affine Preservation of Affine Combinations (Hub-Centroid vs. Target Ensemble).**
Let `S : Finset D` be a donor set with weights `w` summing to `1`, `h : D → H` be vectors in
hub space `H`, and `v ↦ μ_B + L v` be any affine map from `H` to `B`. Then applying the
affine map to the weighted centroid `∑ w_d • h_d` equals the weighted ensemble
`∑ w_d • (μ_B + L (h_d))` identically. -/
theorem affineHubCentroid_eq_targetEnsemble
    (S : Finset D) (w : D → ℝ) (hw : ∑ d ∈ S, w d = 1)
    (h : D → H) (L : H →ₗ[ℝ] B) (μ_B : B) :
    μ_B + L (∑ d ∈ S, w d • h d) = ∑ d ∈ S, w d • (μ_B + L (h d)) := by
  rw [map_sum]
  simp_rw [map_smul, smul_add]
  rw [Finset.sum_add_distrib, ← Finset.sum_smul, hw, one_smul]

/-- **Factorized Donor-Map Equivalence.**
When each donor `d`'s direct map `T_direct d : A d → B` factors affinely through a shared
hub space `H` as `T_direct d (z d) = μ_B + L (T_to_H d (z d))`, decoding the weighted hub
centroid `∑ w_d • T_to_H d (z d)` into `B` equals the weighted target-space ensemble
`∑ w_d • T_direct d (z d)` identically (for any weights summing to `1`).

Interpretation (outside the formal theorem): by contrapositive, whenever hub-centroid
decoding differs from target-space ensembling, either the weights fail `∑ w_d = 1`, some
donor fails affine factorization `hfac d` (chart/holonomy mismatch), or a nonlinear
projection is applied. -/
theorem factorized_affineHubCentroid_eq_targetEnsemble
    {A : D → Type*} (z : ∀ d, A d)
    (T_to_H : ∀ d, A d → H) (T_direct : ∀ d, A d → B)
    (L : H →ₗ[ℝ] B) (μ_B : B)
    (hfac : ∀ d, T_direct d (z d) = μ_B + L (T_to_H d (z d)))
    (S : Finset D) (w : D → ℝ) (hw : ∑ d ∈ S, w d = 1) :
    μ_B + L (∑ d ∈ S, w d • T_to_H d (z d)) = ∑ d ∈ S, w d • T_direct d (z d) := by
  rw [affineHubCentroid_eq_targetEnsemble S w hw (fun d => T_to_H d (z d)) L μ_B]
  refine Finset.sum_congr rfl fun d _ => ?_
  rw [hfac d]

/-- Concrete witness that the unit-weight hypothesis `∑ w_d = 1` cannot be dropped when
`μ_B ≠ 0`: taking `S = ∅` and `μ_B = (1 : ℝ)`, the affine map of the empty centroid is `1`
whereas the empty ensemble is `0`. -/
theorem affineHubCentroid_requires_unit_weight :
    (1 : ℝ) + (LinearMap.id : ℝ →ₗ[ℝ] ℝ) (∑ d ∈ (∅ : Finset Unit), (0 : Unit → ℝ) d • (0 : ℝ)) ≠
      ∑ d ∈ (∅ : Finset Unit), (0 : Unit → ℝ) d • ((1 : ℝ) + (LinearMap.id : ℝ →ₗ[ℝ] ℝ) (0 : ℝ)) := by
  simp

end HubVsEnsemble

/-! ## Registered Foundation Nodes -/

section RegisteredNodes

def node_exactGroupCocycle_iff_inv_and_triangle : Foundation.Meta.NodeMeta :=
  { decl := ``exactGroupCocycle_iff_inv_and_triangle,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ARBITRARY-GROUP HUB FACTORIZATION: pairwise group transitions factor through a G-valued hub U_i⁻¹ U_j iff inverse-consistent and triangle holonomy vanishes",
    paper := "Platonic Centroid Lean Formalization 2026-11-26; generalizes GaugeCycleExactness.lean to arbitrary groups" }

def node_exactGroupCocycle_gauge_invariant : Foundation.Meta.NodeMeta :=
  { decl := ``exactGroupCocycle_gauge_invariant,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "GROUP HUB GAUGE INVARIANCE: global left gauge transform U_i ↦ Q * U_i preserves every induced transition (U_i)⁻¹ * U_j",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_exactGroupCocycle_unique_up_to_gauge : Foundation.Meta.NodeMeta :=
  { decl := ``exactGroupCocycle_unique_up_to_gauge,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "GROUP HUB UNIQUENESS UP TO GLOBAL GAUGE: two G-valued hubs inducing the same pairwise transitions differ by a global left gauge element Q",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_not_exactGroupCocycle_of_triangle_ne_one : Foundation.Meta.NodeMeta :=
  { decl := ``not_exactGroupCocycle_of_triangle_ne_one,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "TRIANGLE HOLONOMY OBSTRUCTION: any non-identity oriented triangle R_ij R_jk R_ki ≠ 1 obstructs exact G-valued hub factorization",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_invConsistent_not_implied_by_triangle : Foundation.Meta.NodeMeta :=
  { decl := ``invConsistent_not_implied_by_triangle,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "NON-REDUNDANCY OF INVERSE CONSISTENCY: on Multiplicative (ZMod 3), constant R ≡ ofAdd 1 has trivial triangle holonomy but fails IsInvConsistent",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_exactRealTwist_iff_exactGroupCocycle_multiplicative : Foundation.Meta.NodeMeta :=
  { decl := ``exactRealTwist_iff_exactGroupCocycle_multiplicative,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "GAUGE-CYCLE SPECIALIZATION BRIDGE: GaugeCycleExactness.IsExactRealTwist Δ iff IsExactGroupCocycle (fun i j => ofAdd (Δ i j)) in Multiplicative ℝ",
    paper := "Platonic Centroid Lean Formalization 2026-11-26; bridges to GaugeCycleExactness" }

def node_isExactIsometryHub_iff_isExactGroupCocycle : Foundation.Meta.NodeMeta :=
  { decl := ``isExactIsometryHub_iff_isExactGroupCocycle,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ISOMETRY HUB = GROUP COCYCLE BRIDGE: IsExactIsometryHub R ↔ IsExactGroupCocycle R under Group (E ≃ₗᵢ[ℝ] E)",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_isSymmConsistent_iff_isInvConsistent : Foundation.Meta.NodeMeta :=
  { decl := ``isSymmConsistent_iff_isInvConsistent,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ISOMETRY INVERSE-CONSISTENCY BRIDGE: IsSymmConsistent R ↔ IsInvConsistent R under Group (E ≃ₗᵢ[ℝ] E)",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_hasTrivialIsometryTriangles_iff_hasZeroTriangleHolonomy : Foundation.Meta.NodeMeta :=
  { decl := ``hasTrivialIsometryTriangles_iff_hasZeroTriangleHolonomy,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ISOMETRY TRIANGLE HOLONOMY BRIDGE: HasTrivialIsometryTriangles R ↔ HasZeroTriangleHolonomy R under Group (E ≃ₗᵢ[ℝ] E)",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_exactIsometryHub_iff_symm_and_triangle : Foundation.Meta.NodeMeta :=
  { decl := ``exactIsometryHub_iff_symm_and_triangle,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "LINEAR-ISOMETRY HUB FACTORIZATION: pairwise linear isometries E ≃ₗᵢ[ℝ] E factor through a shared hub iff inverse-consistent and all triangles close",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_isometryHub_gauge_invariant : Foundation.Meta.NodeMeta :=
  { decl := ``isometryHub_gauge_invariant,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "LINEAR-ISOMETRY HUB GAUGE INVARIANCE: global gauge transform U_i ↦ Q ∘ U_i leaves every induced pairwise transfer (U_i)⁻¹ ∘ U_j unchanged",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_isometryHub_gauge_invariant_equiv : Foundation.Meta.NodeMeta :=
  { decl := ``isometryHub_gauge_invariant_equiv,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "LINEAR-ISOMETRY HUB GAUGE INVARIANCE (EQUIV FORM): ((U j).trans Q).trans ((U i).trans Q).symm = (U j).trans (U i).symm",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_exactIsometryHub_unique_up_to_gauge : Foundation.Meta.NodeMeta :=
  { decl := ``exactIsometryHub_unique_up_to_gauge,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "LINEAR-ISOMETRY HUB UNIQUENESS UP TO GLOBAL GAUGE: any two hubs inducing the same pairwise transfers differ by a single global linear isometry Q",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_triangleHolonomy_le_sum_hub_errors : Foundation.Meta.NodeMeta :=
  { decl := ``triangleHolonomy_le_sum_hub_errors,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "QUANTITATIVE HOLONOMY SUM BOUND: triangle holonomy defect ‖R_ij R_jk R_ki x - x‖ is bounded above by the sum of the 3 pairwise hub-routing errors along the orbit of x",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_exists_hub_error_ge_third_holonomy : Foundation.Meta.NodeMeta :=
  { decl := ``exists_hub_error_ge_third_holonomy,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "QUANTITATIVE HOLONOMY LOWER BOUND: at least one of the 3 pairwise hub-routing errors along the orbit of x is ≥ ‖R_ij R_jk R_ki x - x‖ / 3",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_third_holonomy_le_max_hub_errors : Foundation.Meta.NodeMeta :=
  { decl := ``third_holonomy_le_max_hub_errors,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "QUANTITATIVE HOLONOMY MAX-EDGE BOUND: ‖R_ij R_jk R_ki x - x‖ / 3 ≤ max of the 3 pairwise hub-routing errors along the orbit of x",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_triangleHolonomy_le_three_mul_of_hub_errors_le : Foundation.Meta.NodeMeta :=
  { decl := ``triangleHolonomy_le_three_mul_of_hub_errors_le,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "UNIFORM EDGE-ERROR HOLONOMY BOUND: if all 3 pairwise hub-routing errors along the orbit of x are ≤ ε, then the triangle holonomy defect is ≤ 3ε",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_rootedIsometryHub_edge_error_eq_triangleHolonomy : Foundation.Meta.NodeMeta :=
  { decl := ``rootedIsometryHub_edge_error_eq_triangleHolonomy,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ROOTED HUB ERROR = TRIANGLE HOLONOMY: under inverse consistency, the rooted hub's edge-(i,j) error at y equals the (r,i,j) triangle holonomy defect at R_rj y",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_triangleHolonomy_le_three_mul_of_uniform_hub_error : Foundation.Meta.NodeMeta :=
  { decl := ``triangleHolonomy_le_three_mul_of_uniform_hub_error,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "NORMALIZED FACTOR-3 LOWER BOUND: uniform relative hub-routing error ≤ ε‖y‖ implies every triangle holonomy defect is ≤ 3ε‖x‖",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_rootedIsometryHub_error_le_of_uniform_holonomy : Foundation.Meta.NodeMeta :=
  { decl := ``rootedIsometryHub_error_le_of_uniform_holonomy,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "NORMALIZED FACTOR-3 UPPER BOUND: under inverse consistency, uniform relative triangle holonomy ≤ η‖x‖ implies rooted-hub edge error ≤ η‖y‖",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_affineHubCentroid_eq_targetEnsemble : Foundation.Meta.NodeMeta :=
  { decl := ``affineHubCentroid_eq_targetEnsemble,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "AFFINE PRESERVATION OF AFFINE COMBINATIONS: for weights summing to 1, μ_B + L(∑ w_d h_d) = ∑ w_d (μ_B + L(h_d))",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_factorized_affineHubCentroid_eq_targetEnsemble : Foundation.Meta.NodeMeta :=
  { decl := ``factorized_affineHubCentroid_eq_targetEnsemble,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FACTORIZED AFFINE HUB CENTROID = TARGET ENSEMBLE: when T_direct d (z d) = μ_B + L(T_to_H d (z d)), decoding the weighted hub centroid equals the weighted B-space ensemble",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_affineHubCentroid_requires_unit_weight : Foundation.Meta.NodeMeta :=
  { decl := ``affineHubCentroid_requires_unit_weight,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "UNIT-WEIGHT NECESSITY WITNESS: when μ_B ≠ 0, dropping ∑ w_d = 1 breaks affine hub-centroid vs target-ensemble equality",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

end RegisteredNodes

end Foundation.Rung0.OrthogonalHub

#print axioms Foundation.Rung0.OrthogonalHub.exactGroupCocycle_iff_inv_and_triangle
#print axioms Foundation.Rung0.OrthogonalHub.exactGroupCocycle_gauge_invariant
#print axioms Foundation.Rung0.OrthogonalHub.exactGroupCocycle_unique_up_to_gauge
#print axioms Foundation.Rung0.OrthogonalHub.not_exactGroupCocycle_of_triangle_ne_one
#print axioms Foundation.Rung0.OrthogonalHub.invConsistent_not_implied_by_triangle
#print axioms Foundation.Rung0.OrthogonalHub.exactRealTwist_iff_exactGroupCocycle_multiplicative
#print axioms Foundation.Rung0.OrthogonalHub.isExactIsometryHub_iff_isExactGroupCocycle
#print axioms Foundation.Rung0.OrthogonalHub.isSymmConsistent_iff_isInvConsistent
#print axioms Foundation.Rung0.OrthogonalHub.hasTrivialIsometryTriangles_iff_hasZeroTriangleHolonomy
#print axioms Foundation.Rung0.OrthogonalHub.exactIsometryHub_iff_symm_and_triangle
#print axioms Foundation.Rung0.OrthogonalHub.isometryHub_gauge_invariant
#print axioms Foundation.Rung0.OrthogonalHub.isometryHub_gauge_invariant_equiv
#print axioms Foundation.Rung0.OrthogonalHub.exactIsometryHub_unique_up_to_gauge
#print axioms Foundation.Rung0.OrthogonalHub.triangleHolonomy_le_sum_hub_errors
#print axioms Foundation.Rung0.OrthogonalHub.exists_hub_error_ge_third_holonomy
#print axioms Foundation.Rung0.OrthogonalHub.third_holonomy_le_max_hub_errors
#print axioms Foundation.Rung0.OrthogonalHub.triangleHolonomy_le_three_mul_of_hub_errors_le
#print axioms Foundation.Rung0.OrthogonalHub.rootedIsometryHub_edge_error_eq_triangleHolonomy
#print axioms Foundation.Rung0.OrthogonalHub.triangleHolonomy_le_three_mul_of_uniform_hub_error
#print axioms Foundation.Rung0.OrthogonalHub.rootedIsometryHub_error_le_of_uniform_holonomy
#print axioms Foundation.Rung0.OrthogonalHub.affineHubCentroid_eq_targetEnsemble
#print axioms Foundation.Rung0.OrthogonalHub.factorized_affineHubCentroid_eq_targetEnsemble
#print axioms Foundation.Rung0.OrthogonalHub.affineHubCentroid_requires_unit_weight
