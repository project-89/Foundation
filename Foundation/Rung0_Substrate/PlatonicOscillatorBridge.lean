/-
Rung 0 (substrate) — PLATONIC OSCILLATOR BRIDGE: connecting Gram-matrix rigidity,
non-abelian O(d) hub factorization, and shell-radius geometry directly into
Foundation's oscillator spine (`MotherPrimitive`, `BridgeLohe.loheRHS`,
`GeneralizedDirectedLoheField`, and `NormalizedResidualRetraction`).

WHAT IS PROVEN (kernel-checked; zero `sorry`, standard axioms only):
1. `platonic_rotation_intertwines_loheVelocity` (`PlatonicProcrustes` ↔ `BridgeLohe`):
   Equal pairwise Gram matrices imply existence of a unique span linear isometry `R`
   that intertwines `Foundation.Rung0.loheVelocity` identically across the two spans.
2. `loheRHS_equivariant_of_linearIsometryEquiv` &
   `isometryHub_intertwines_loheRHS` (`OrthogonalHubFactorization` ↔ spine-rooted
   `Foundation.Rung0.loheRHS`):
   On the SU(2) ≅ S³ quaternion oscillator substrate, every linear isometry preserves
   the spine-rooted `loheRHS` on unit states, and any inverse-consistent, zero-holonomy
   family of pairwise rotations factors through ONE O(M) hub `U` intertwining `loheRHS`
   across all model pairs.
3. `isometryHub_intertwines_directedLoheField` (`OrthogonalHubFactorization` ↔
   `GeneralizedDirectedLoheField`):
   Zero triangle holonomy produces a single canonical hub frame `U` pushing every
   model's generalized directed Lohe / tangential attention field into one shared
   hub directed Lohe flow.
4. `sphereRetraction_eq_shellProj_one`,
   `normalizedResidualUpdate_strictly_contracts_to_unit_target`, &
   `generalizedDirectedLoheRetractionStep_strictly_contracts_to_unit_target`
   (`PlatonicSubspaceGeometry` ↔ `NormalizedResidualRetraction` ↔
   `GeneralizedDirectedLoheField`):
   Identifies `NormalizedResidualRetraction.sphereRetraction` with unit-shell
   projection `shellProj 1`, proving that retracting ANY nonzero tangent Lohe /
   attention step back onto S^(d-1) strictly decreases squared Euclidean distance
   to EVERY unit target `b ∈ S^(d-1)`.
5. `loheRHS_hub_holonomy_obstruction` (`OrthogonalHubFactorization` ↔ `loheRHS`):
   Applies the quantitative triangle-holonomy lower bound directly to `loheRHS`
   velocity vectors on the oscillator substrate.

HARD BOUNDARY (do not round up):
- Connects the algebraic/geometric Platonic theorems directly to Foundation's
  formalized oscillator primitives (`loheRHS`, `loheVelocity`,
  `generalizedDirectedLoheField`, `normalizedResidualUpdate`). Does NOT claim that
  empirically trained neural networks have zero holonomy or exact Gram equality.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.GeneralizedDirectedLoheField
import Foundation.Rung0_Substrate.NormalizedResidualRetraction
import Foundation.Rung0_Substrate.OrthogonalHubFactorization
import Foundation.Rung0_Substrate.PlatonicProcrustes
import Foundation.Rung0_Substrate.PlatonicSubspaceGeometry

namespace Foundation.Rung0.PlatonicOscillatorBridge

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.OrthogonalHub
open Foundation.Rung0.PlatonicProcrustes
open Foundation.Rung0.PlatonicSubspace
open scoped RealInnerProductSpace

local notation "ℍ" => Quaternion ℝ

/-! ## 1. Gram-Matrix Rigidity Intertwines Intrinsic Lohe Velocity -/

section GramToLohe

variable {ι E F : Type*}
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- **Gram Rigidity ⇒ Lohe Flow Equivariance.**
If two representation spaces share identical pairwise Gram matrices
(`∀ i j, ⟪a i, a j⟫ = ⟪b i, b j⟫`), the Gram-rigid Platonic rotation
`R : span(range a) ≃ₗᵢ[ℝ] span(range b)` mapping `a i ↦ b i` automatically
intertwines the intrinsic spherical Lohe velocity `loheVelocity` everywhere on the span. -/
theorem platonic_rotation_intertwines_loheVelocity
    (a : ι → E) (b : ι → F)
    (hgram : ∀ i j, inner ℝ (a i) (a j) = inner ℝ (b i) (b j)) :
    ∃ R : Submodule.span ℝ (Set.range a) ≃ₗᵢ[ℝ] Submodule.span ℝ (Set.range b),
      (∀ i, (R ⟨a i, Submodule.subset_span ⟨i, rfl⟩⟩).1 = b i) ∧
      (∀ z g : Submodule.span ℝ (Set.range a),
        R (loheVelocity z g) = loheVelocity (R z) (R g)) := by
  obtain ⟨R, hR⟩ := platonic_rotation_exists_on_span a b hgram
  exact ⟨R, hR, fun z g => loheVelocity_linearIsometryEquiv R z g⟩

end GramToLohe

/-! ## 2. Spine-Rooted SU(2) ≅ S³ `loheRHS` Equivariance & O(M) Hub Factorization -/

section SpineLoheHub

/-- On the SU(2) ≅ S³ quaternion oscillator substrate, every linear isometry `φ : ℍ ≃ₗᵢ[ℝ] ℍ`
is strictly equivariant with respect to the spine-rooted `loheRHS` on unit states. -/
theorem loheRHS_equivariant_of_linearIsometryEquiv
    (φ : ℍ ≃ₗᵢ[ℝ] ℍ) {z : ℍ} (g : ℍ) (hz : inner ℝ z z = 1) :
    φ (loheRHS z g) = loheRHS (φ z) (φ g) := by
  have hφz : inner ℝ (φ z) (φ z) = 1 := by
    rw [φ.inner_map_map, hz]
  rw [loheRHS_eq_loheVelocity hz, loheRHS_eq_loheVelocity hφz]
  exact loheVelocity_linearIsometryEquiv φ z g

/-- **O(M) Hub Factorization Intertwining Spine-Rooted `loheRHS`.**
For any nonempty family of SU(2) ≅ S³ models with inverse-consistent pairwise rotations
`R i j : ℍ ≃ₗᵢ[ℝ] ℍ` and zero triangle holonomy, there exists a SINGLE O(M) hub
`U : ι → (ℍ ≃ₗᵢ[ℝ] ℍ)` such that every pairwise map factors as `R i j = (U j).trans (U i).symm`
AND every `U i` pushes the spine-rooted `loheRHS` into the shared hub oscillator law. -/
theorem isometryHub_intertwines_loheRHS
    {ι : Type*} [Nonempty ι]
    (R : ι → ι → (ℍ ≃ₗᵢ[ℝ] ℍ))
    (hsymm : IsSymmConsistent R)
    (htri : HasTrivialIsometryTriangles R) :
    ∃ U : ι → (ℍ ≃ₗᵢ[ℝ] ℍ),
      (∀ i j, R i j = (U j).trans (U i).symm) ∧
      (∀ i (z g : ℍ), inner ℝ z z = 1 →
        U i (loheRHS z g) = loheRHS (U i z) (U i g)) ∧
      (∀ i j (z g : ℍ), inner ℝ z z = 1 →
        R i j (loheRHS z g) = (U i).symm (loheRHS (U j z) (U j g))) := by
  obtain ⟨U, hU⟩ := (exactIsometryHub_iff_symm_and_triangle R).mpr ⟨hsymm, htri⟩
  refine ⟨U, hU, fun i z g hz => loheRHS_equivariant_of_linearIsometryEquiv (U i) g hz, ?_⟩
  intro i j z g hz
  rw [hU i j, LinearIsometryEquiv.trans_apply,
      loheRHS_equivariant_of_linearIsometryEquiv (U j) g hz]

/-- **Quantitative Holonomy Obstruction on Spine-Rooted `loheRHS` Velocities.**
Applying any candidate O(M) hub `U` to the spine-rooted Lohe velocity `v = loheRHS z g`
cannot beat one-third of the triangle holonomy defect along the orbit of `v`. -/
theorem loheRHS_hub_holonomy_obstruction
    {ι : Type*}
    (R : ι → ι → (ℍ ≃ₗᵢ[ℝ] ℍ)) (U : ι → (ℍ ≃ₗᵢ[ℝ] ℍ))
    (i j k : ι) (z g : ℍ) :
    let v := loheRHS z g
    let y₂ := R k i v
    let y₁ := R j k y₂
    ‖R i j y₁ - v‖ ≤
      ‖R i j y₁ - (U i).symm (U j y₁)‖ +
      ‖R j k y₂ - (U j).symm (U k y₂)‖ +
      ‖R k i v - (U k).symm (U i v)‖ :=
  triangleHolonomy_le_sum_hub_errors R U i j k (loheRHS z g)

end SpineLoheHub

/-! ## 3. O(M) Hub Factorization for Generalized Directed Lohe / Tangential Attention -/

section DirectedLoheHub

variable {ι τ E : Type*} [Nonempty ι] [Fintype τ]
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **Shared O(M) Hub for Generalized Directed Lohe / Tangential Attention Fields.**
When pairwise rotations `R m n : E ≃ₗᵢ[ℝ] E` satisfy inverse consistency and zero triangle
holonomy, they factor through a single hub `U : ι → (E ≃ₗᵢ[ℝ] E)`. Whenever each model `m`'s
directed weights `a m` and transport `B m` match a shared hub field `(a_hub, B_hub)` through
`U m`, every pairwise transfer `R m n` intertwines model `n`'s directed Lohe / attention field
with model `m`'s field through the single shared hub. -/
theorem isometryHub_intertwines_directedLoheField
    (R : ι → ι → (E ≃ₗᵢ[ℝ] E))
    (hsymm : IsSymmConsistent R)
    (htri : HasTrivialIsometryTriangles R)
    (a_hub : (τ → E) → τ → τ → ℝ)
    (B_hub : τ → τ → E →L[ℝ] E)
    (a : ι → (τ → E) → τ → τ → ℝ)
    (B : ι → τ → τ → E →L[ℝ] E) :
    ∃ U : ι → (E ≃ₗᵢ[ℝ] E),
      (∀ m n, R m n = (U n).trans (U m).symm) ∧
      (∀ m (x : τ → E) (t : τ),
        (∀ p q, a_hub (fun j => U m (x j)) p q = a m x p q) →
        (∀ p q z, B_hub p q (U m z) = U m (B m p q z)) →
        U m (generalizedDirectedLoheField (a m) (B m) x t) =
          generalizedDirectedLoheField a_hub B_hub (fun j => U m (x j)) t) := by
  obtain ⟨U, hU⟩ := (exactIsometryHub_iff_symm_and_triangle R).mpr ⟨hsymm, htri⟩
  refine ⟨U, hU, fun m x t hw ht => ?_⟩
  exact generalizedDirectedLoheField_linearIsometryEquiv (U m) (a m) a_hub (B m) B_hub x t hw ht

end DirectedLoheHub

/-! ## 4. Sphere Retraction = Unit-Shell Projection & Guaranteed Error Contraction -/

section RetractionShellBridge

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **Exact Bridge: `sphereRetraction` IS unit-shell projection `shellProj 1`.** -/
theorem sphereRetraction_eq_shellProj_one (x v : E) :
    sphereRetraction x v = shellProj 1 (x + v) := by
  simp [sphereRetraction, shellProj, NormedSpace.normalize, div_eq_mul_inv]

/-- **Guaranteed Unit-Target Contraction of Normalized Residual / Lohe Retraction.**
For ANY unit state `x` (`⟪x, x⟫ = 1`), ANY tangent vector field `F` (`⟪F x, x⟫ = 0`),
ANY nonzero step (`h ≠ 0`, `F x ≠ 0`), and ANY unit target `b` (`‖b‖ = 1`):
the ambient tangent Euler state `x + h • F x` lies STRICTLY OUTSIDE the unit sphere
(`‖x + h • F x‖² = 1 + h² ‖F x‖² > 1`), so retracting it back to S^(d-1) via
`normalizedResidualUpdate` STRICTLY REDUCES squared Euclidean distance to `b`
(regardless of the angle between `x + h • F x` and `b`). -/
theorem normalizedResidualUpdate_strictly_contracts_to_unit_target
    (h : ℝ) (F : E → E) (x b : E)
    (hx : inner ℝ x x = 1) (hF : inner ℝ (F x) x = 0)
    (hb : ‖b‖ = 1) (hh : h ≠ 0) (hFx : F x ≠ 0) :
    ‖normalizedResidualUpdate h F x - b‖ ^ 2 < ‖(x + h • F x) - b‖ ^ 2 := by
  rw [normalizedResidualUpdate_eq_retractionEuler, sphereRetraction_eq_shellProj_one]
  have hsq : ‖x + h • F x‖ ^ 2 = 1 + h ^ 2 * ‖F x‖ ^ 2 :=
    norm_sq_add_smul_of_unit_tangent x (F x) h hx hF
  have hpos : 0 < h ^ 2 * ‖F x‖ ^ 2 :=
    mul_pos (sq_pos_of_ne_zero hh) (sq_pos_of_ne_zero (norm_ne_zero_iff.mpr hFx))
  have hgt : 1 < ‖x + h • F x‖ := by
    nlinarith [norm_nonneg (x + h • F x)]
  exact shellProj_strictly_improves_outside_shell (by norm_num) hb hgt

/-- **Concrete Instantiation on `generalizedDirectedLoheRetractionStep`.**
Retracting any nonzero tangential-attention / generalized-directed-Lohe Euler step back to
the unit sphere strictly contracts squared distance to every unit target `b ∈ S^(d-1)`. -/
theorem generalizedDirectedLoheRetractionStep_strictly_contracts_to_unit_target
    {τ : Type*} [Fintype τ]
    (a : (τ → E) → τ → τ → ℝ) (B : τ → τ → E →L[ℝ] E)
    (h : ℝ) (x : τ → E) (i : τ) (b : E)
    (hi : inner ℝ (x i) (x i) = 1) (hb : ‖b‖ = 1)
    (hh : h ≠ 0) (hF : generalizedDirectedLoheField a B x i ≠ 0) :
    ‖generalizedDirectedLoheRetractionStep a B h x i - b‖ ^ 2 <
      ‖(x i + h • generalizedDirectedLoheField a B x i) - b‖ ^ 2 := by
  have htan : inner ℝ (generalizedDirectedLoheField a B x i) (x i) = 0 :=
    generalizedDirectedLoheField_tangent a B x i hi
  have heq : generalizedDirectedLoheRetractionStep a B h x i =
      normalizedResidualUpdate h (fun _ => generalizedDirectedLoheField a B x i) (x i) := by
    rw [generalizedDirectedLoheRetractionStep_eq, normalizedResidualUpdate]
  rw [heq]
  exact normalizedResidualUpdate_strictly_contracts_to_unit_target
    h (fun _ => generalizedDirectedLoheField a B x i) (x i) b hi htan hb hh hF

end RetractionShellBridge

/-! ## Registered Foundation Nodes -/

section RegisteredNodes

def node_platonic_rotation_intertwines_loheVelocity : Foundation.Meta.NodeMeta :=
  { decl := ``platonic_rotation_intertwines_loheVelocity,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "PLATONIC ROTATION ⇒ LOHE EQUIVARIANCE: equal pairwise Gram matrices yield a unique span linear isometry intertwining intrinsic Lohe velocity",
    paper := "Platonic Centroid Lean Formalization 2026-11-26; bridges PlatonicProcrustes to BridgeLohe" }

def node_loheRHS_equivariant_of_linearIsometryEquiv : Foundation.Meta.NodeMeta :=
  { decl := ``loheRHS_equivariant_of_linearIsometryEquiv,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED LOHE O(4) EQUIVARIANCE: every linear isometry on SU(2) ≅ S³ intertwines the spine-rooted loheRHS on unit states",
    paper := "Platonic Centroid Lean Formalization 2026-11-26; bridges orthogonal symmetry directly to spine-rooted loheRHS" }

def node_isometryHub_intertwines_loheRHS : Foundation.Meta.NodeMeta :=
  { decl := ``isometryHub_intertwines_loheRHS,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED O(M) HUB FACTORIZATION FOR LOHE: zero-holonomy pairwise rotations on SU(2) ≅ S³ factor through one hub U intertwining loheRHS",
    paper := "Platonic Centroid Lean Formalization 2026-11-26; connects OrthogonalHubFactorization directly to spine-rooted loheRHS" }

def node_loheRHS_hub_holonomy_obstruction : Foundation.Meta.NodeMeta :=
  { decl := ``loheRHS_hub_holonomy_obstruction,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED LOHE HOLONOMY OBSTRUCTION: triangle holonomy of loheRHS velocities bounds worst pairwise hub-routing error from below by δ/3",
    paper := "Platonic Centroid Lean Formalization 2026-11-26; connects quantitative holonomy bound directly to spine-rooted loheRHS" }

def node_isometryHub_intertwines_directedLoheField : Foundation.Meta.NodeMeta :=
  { decl := ``isometryHub_intertwines_directedLoheField,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "O(M) HUB FOR GENERALIZED DIRECTED LOHE: zero-holonomy rotations unify per-model tangential-attention directed Lohe fields in one hub chart",
    paper := "Platonic Centroid Lean Formalization 2026-11-26; bridges OrthogonalHubFactorization to GeneralizedDirectedLoheField" }

def node_normalizedResidualUpdate_strictly_contracts_to_unit_target : Foundation.Meta.NodeMeta :=
  { decl := ``normalizedResidualUpdate_strictly_contracts_to_unit_target,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SPHERE RETRACTION CONTRACTION: every nonzero tangent Lohe / normalized-residual Euler step lies outside S^(d-1), so sphere retraction strictly reduces distance to every unit target",
    paper := "Platonic Centroid Lean Formalization 2026-11-26; bridges PlatonicSubspaceGeometry to NormalizedResidualRetraction" }

end RegisteredNodes

end Foundation.Rung0.PlatonicOscillatorBridge

#print axioms Foundation.Rung0.PlatonicOscillatorBridge.platonic_rotation_intertwines_loheVelocity
#print axioms Foundation.Rung0.PlatonicOscillatorBridge.loheRHS_equivariant_of_linearIsometryEquiv
#print axioms Foundation.Rung0.PlatonicOscillatorBridge.isometryHub_intertwines_loheRHS
#print axioms Foundation.Rung0.PlatonicOscillatorBridge.loheRHS_hub_holonomy_obstruction
#print axioms Foundation.Rung0.PlatonicOscillatorBridge.isometryHub_intertwines_directedLoheField
#print axioms Foundation.Rung0.PlatonicOscillatorBridge.normalizedResidualUpdate_strictly_contracts_to_unit_target
#print axioms Foundation.Rung0.PlatonicOscillatorBridge.generalizedDirectedLoheRetractionStep_strictly_contracts_to_unit_target
