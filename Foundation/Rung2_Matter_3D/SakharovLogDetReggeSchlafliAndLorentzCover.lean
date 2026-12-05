/-
Rung 2 (matter / 3D) — FINITE-GRAPH 1-LOOP SAKHAROV `log det` JACOBI DERIVATIVE, 2D GAUSS–BONNET &
3D TETRAHEDRON SCHLÄFLI–REGGE VARIATION, & FULL SURJECTIVE `SL(2, ℂ) →* SO⁺(1, 3)` LORENTZ DOUBLE COVER
(Module 38 — Gap 4B).

Directly extends:
- `Foundation.Rung2_Matter_3D.SakharovInducedConformalGravity` (Module 32: `conformalEffectivePotential`,
  `sakharovInducedCoshAction`), addressing the finite-graph first-order `Tr(G · V)` derivative portion
  of its primary `HARD BOUNDARY` by proving the exact 1-loop `(1/2) log det(A + ε V_conf)` Jacobi
  derivative equals `sakharovInducedCoshAction S₀ K σ` on any vertex-transitive Green's function
  (`A⁻¹ i i = S₀`);
- `Foundation.Rung2_Matter_3D.BellChshTsirelsonAndSpinDoubleCover` (Module 36: `pauliVec`,
  `su2PauliToSO3`, `su2PauliToSO3_surjective_and_kernel`) and
  `Foundation.Rung2_Matter_3D.ZeroKleinmanSymanzikElasticAndLinearizedEinstein` (Module 37: `eta4`,
  `minkNormSq`), lifting `SU(2) →* SO(3)` and Module 28's 1D collinear boosts to the full continuous
  **surjective** 6-parameter proper orthochronous Lorentz double cover
  `sl2cToSOPlus13 : SL(2, ℂ) →* SOPlus13`;
- Background-free discrete simplicial gravity (`EXP-LP-018`): 2D discrete Gauss–Bonnet topological
  invariance AND a first-principles proof of the 3D Euclidean tetrahedron Schläfli identity directly
  from bare 4-vertex coordinates `v : Fin 4 → ℝ → (Fin 3 → ℝ)`, feeding directly into background-free
  closed 3D Regge–Einstein action variation `d/dt (∑ ℓ_e ε_e) = ∑ ℓ'_e ε_e` via
  `regge_3d_action_variation_from_vertex_coords`.

WHAT IS PROVEN (3 registered Rung-2 headline theorems with `NodeMeta`; `0 sorry`, standard Lean
axioms `[propext, Classical.choice, Quot.sound]` only; all `root := .mathematics`):

1. **Finite-Graph 1-Loop Sakharov `log det(A + ε B)` Jacobi Derivative & Exact Vertex-Transitive
   Bridge to Module 32 (`sakharov_log_det_jacobi_derivative_and_vertex_transitive_bridge`,
   `rung := 2, root := .mathematics`):**
   - **(1a) Universal Finite-Dimensional Jacobi Determinant & `log det` Derivatives:**
     For ANY finite index type `ι` (`[Fintype ι] [DecidableEq ι]`), ANY matrix `A : Matrix ι ι ℝ`
     with `IsUnit A.det`, and ANY perturbation `B : Matrix ι ι ℝ`:
     1. Standalone lemma `hasDerivAt_det_one_add_smul`: `HasDerivAt (fun ε => (1 + ε • B).det) B.trace 0`;
     2. General Jacobi formula (conjunct 1): `HasDerivAt (fun ε => (A + ε • B).det) (A.det * (A⁻¹ * B).trace) 0`;
     3. Moving-basepoint `log det` derivative (conjunct 2): at every `ε₀` with `0 < (A + ε₀ • B).det`,
        `HasDerivAt (fun ε => Real.log (A + ε • B).det) (((A + ε₀ • B)⁻¹ * B).trace) ε₀`;
     4. General 1-loop `(1/2) log det` derivative at `ε = 0` (conjunct 3, when `0 < A.det`):
        `HasDerivAt (fun ε => (1 / 2 : ℝ) * Real.log (A + ε • B).det) ((1 / 2 : ℝ) * (A⁻¹ * B).trace) 0`.
   - **(1b) Exact Vertex-Transitive Conformal Bridge to Module 32 (`sakharovInducedCoshAction`):**
     1. Standalone lemma `sum_conformalEffectivePotential_exp` on ANY symmetric weighted graph `K`:
        `∑ i, conformalEffectivePotential K (fun k => Real.exp (σ k)) i = ∑ i, ∑ j, K i j * (Real.cosh (σ i - σ j) - 1)`;
     2. Whenever `0 < A.det` and `A⁻¹` has uniform diagonal `∀ i, A⁻¹ i i = S₀` (vertex-transitive
        lattice Green's function!), proves the exact 1-loop Sakharov derivative identity (conjunct 4):
        `HasDerivAt (fun ε => (1 / 2 : ℝ) * Real.log (A + ε • Matrix.diagonal (conformalEffectivePotential K (fun k => Real.exp (σ k)))).det) (sakharovInducedCoshAction S₀ K σ) 0`;
     3. Explicit SPD non-vacuity witness on a concrete 2-site symmetric ring Laplacian `ring2LaplacianMass k m`
        with `ring2Coupling k` (`k ≥ 0, m > 0`, conjunct 5), certifying symmetry `Aᵀ = A`, strict
        positive-definiteness `∀ v ≠ 0, 0 < vᵀ A v`, `0 < A.det`, exact equal Green diagonals
        `A⁻¹ 0 0 = A⁻¹ 1 1 = S₀ > 0`, direct instantiation of the 1-loop `log det` bridge for all `σ`,
        AND a strictly nonzero derivative witness `sakharovInducedCoshAction S₀ K ![0, log 2] = k * S₀ / 4 > 0`
        for `k > 0`.

2. **Background-Free Discrete Gravity: 2D Discrete Gauss–Bonnet, First-Principles 3D Euclidean
   Tetrahedron Schläfli Identity, & Direct Coordinate-to-Regge–Einstein Variation
   (`discrete_gauss_bonnet_tetrahedron_schlafli_and_regge_variation`,
   `rung := 2, root := .mathematics`):**
   - **(2a) Exact 2D Discrete Gauss–Bonnet & Topological Invariance:**
     For ANY finite closed triangulation `(V, F, E)` (`3 * |F| = 2 * E`) with face-corner vertex map
     `cornerVert : F → Fin 3 → V` and Euclidean triangle angles `∀ f, ∑ c, ang f c = π`:
     1. Exact Gauss–Bonnet identity `∑ v, deficit2D cornerVert ang v = 2 * π * (|V| - E + |F|)`;
     2. Exact topological invariance (`HasDerivAt (fun t => ∑ v, deficit2D cornerVert (ang t) v) 0 t₀`)
        for any 1-parameter angle deformation keeping triangle sums `= π`;
     3. Explicit `S²` regular-tetrahedron witness (`|V| = 4, E = 6, |F| = 4`, `χ = 2`, total deficit `= 4π`,
        plus face-vertex injectivity `∀ f, Function.Injective (tetSurfCornerVert f)`).
   - **(2b) First-Principles 3D Euclidean Tetrahedron Schläfli Identity & Exact 3D Regge Variation:**
     Directly from bare 4-vertex coordinates `v : Fin 4 → (Fin 3 → ℝ)` of ANY positively oriented
     non-degenerate Euclidean tetrahedron (`tetSignedVol6 v > 0`):
     1. Standalone lemmas `tet_exact_vector_identities`, `tet_geometry_of_vol_pos`,
        `differentiableAt_tetEdgeLen`, `differentiableAt_tetDihedral`: outward double-area face normals
        `tetRawNormal v i` (`∑ i, tetRawNormal v i = 0`), directed face-boundary edges `tetEdge v i j`
        (`∑ j, tetEdge v i j = 0`), `cross3 (tetRawNormal v i) (tetRawNormal v j) = tetSignedVol6 v • tetEdge v i j`,
        unit normals `tetUnitNormal v i`, edge lengths `tetEdgeLen v i j > 0`, interior dihedral angles
        `tetDihedral v i j = arccos (-(tetUnitNormal v i · tetUnitNormal v j))`, sine law, in-plane
        normal identity, and per-edge differentiability of `tetEdgeLen` and `tetDihedral`;
     2. **Exact 3D Schläfli Differential Identity:** For ANY differentiable 1-parameter tetrahedron
        deformation `v : Fin 4 → ℝ → (Fin 3 → ℝ)` with `tetSignedVol6 (v · t₀) > 0`, proves:
        `HasDerivAt (fun t => ∑ e : Fin 6, tetEdgeLen (v · t₀) (tetPair e).1 (tetPair e).2 * tetDihedral (v · t) (tetPair e).1 (tetPair e).2) 0 t₀`;
     3. **Concrete Interior-Dihedral & Nontrivial-Deformation Witness (`unitCornerTet`, `unitCornerTetDeform`):**
        Certifies `tetSignedVol6 unitCornerTet = 1`, exact interior dihedral angles `tetDihedral 1 2 = π/2`
        and `tetDihedral 0 1 = arccos (1/√3)`, strictly nonzero individual dihedral derivative
        `θ'_{01}(1) = -1/(3√2) ≠ 0` under `v₃(t) = (0, 0, t)`, and exact Schläfli sum cancellation `0`;
     4. **Exact Closed 3D Regge–Einstein Action Variation (Abstract + Direct Vertex-Coordinate Bridge):**
        Proves both abstract `regge_3d_action_variation` AND direct coordinate-to-Regge
        `regge_3d_action_variation_from_vertex_coords` feeding `tetrahedron_schlafli_identity` directly
        into `HasDerivAt (fun t => ∑ e, ℓ e t * ε e t) (∑ e, ℓ' e * ε e t₀) t₀` on any closed finite
        3D simplicial complex `(V, E, T)` with interior hinges (`ε_e = 2π - ∑_τ inc τ e · θ τ e t`).

3. **Full 6-Parameter Surjective Proper Orthochronous Lorentz Double Cover
   `sl2cToSOPlus13 : SL(2, ℂ) →* SOPlus13`
   (`sl2c_lorentz_double_cover_kernel_and_boost_rotation_lifts`,
   `rung := 2, root := .mathematics`):**
   Built directly atop Module 36 (`pauliVec`, `su2PauliToSO3`, `su2PauliToSO3_surjective_and_kernel`)
   and Module 37 (`eta4`, `minkNormSq`):
   - **(3a) Exact Hermitian 4-Vector Bijection `ℝ⁴ ↔ Herm₂(ℂ)` & Minkowski Interval Determinant:**
     `herm4Vec x := (x 0 : ℂ) • 1 + pauliVec ![x 1, x 2, x 3]` is Hermitian, bijective with inverse
     `vec4OfHerm`, and satisfies `(herm4Vec x).det = ((-minkNormSq x : ℝ) : ℂ)`.
   - **(3b) Continuous Surjective Group Homomorphism `sl2cToSOPlus13 : SL(2, ℂ) →* SOPlus13`:**
     From the unbundled spinor-adjoint map `sl2cToLorentzMat : Matrix (Fin 2) (Fin 2) ℂ → Matrix (Fin 4) (Fin 4) ℝ`,
     constructs the bundled proper orthochronous Lorentz group `SOPlus13 : Submonoid (Matrix (Fin 4) (Fin 4) ℝ)`
     (also closed under Lorentz inverse `η Lᵀ η`) and the bundled `MonoidHom` `sl2cToSOPlus13`:
     1. Exact spinor-adjoint action `A * herm4Vec x * Aᴴ = herm4Vec (sl2cToLorentzMat A *ᵥ x)`,
        continuity `Continuous sl2cToSOPlus13`, and **full surjectivity**
        `Function.Surjective sl2cToSOPlus13` onto all of `SO⁺(1, 3)` via Cartan decomposition
        `L = R₁ · B_z(η) · R₂` using Module 36's `su2PauliToSO3` surjectivity and `boostZSL2`;
     2. **Full Proper Orthochronous Lorentz Membership `SO⁺(1, 3)`** for EVERY `A : SL(2, ℂ)`:
        `minkNormSq` preservation, `Lᵀ * eta4Mat * L = eta4Mat`, orthochronous `1 ≤ L 0 0`, and
        proper orientation `L.det = 1` (via exact algebraic Bruhat factorization);
     3. **Exact Nontrivial Kernel `{1, -1}` (`(-1 : M₂(ℂ)) ≠ 1`) & Antipodal Fibers:**
        `sl2cToSOPlus13 A = 1 ↔ A.1 = 1 ∨ A.1 = -1` and
        `sl2cToSOPlus13 A = sl2cToSOPlus13 B ↔ A.1 = B.1 ∨ A.1 = -B.1`;
     4. **Exact Restriction to Module 36's `SU(2) →* SO(3)`:** For EVERY `U : SU(2)`,
        `sl2cToSOPlus13 (su2ToSL2C U)` fixes time and agrees identically with `(su2PauliToSO3 U).1`
        on the spatial `3 × 3` block;
     5. **Explicit Continuous 1-Parameter Boost Subgroups Along ALL 3 Spatial Axes
        (`boostXSL2`, `boostYSL2`, `boostZSL2 : ℝ → SL(2, ℂ)`):**
        Continuity, `boost(0) = 1`, exact rapidity additivity `boost(η₁ + η₂) = boost(η₁) * boost(η₂)`,
        and exact hyperbolic Lorentz boost matrices `lorentzBoostX/Y/Z η`!

HARD BOUNDARY (do not round up):
- **1-Loop Sakharov Scope (Part 1):** Certifies exact finite-matrix first-order `(1/2) log det(A + ε B)`
  Jacobi derivatives and exact reduction to Module 32's `sakharovInducedCoshAction` whenever `A⁻¹`
  has constant diagonal `S₀` (vertex-transitive lattice). Does NOT formalize infinite-volume continuum
  regularization, the Watson-integral value of `S₀`, second-order `O(ε²)` curvature fluctuations, or
  curved-manifold Seeley–DeWitt asymptotic expansions.
- **Discrete Gravity / Regge Scope (Part 2):** Certifies exact 2D discrete Gauss–Bonnet, exact
  first-principles 3D Euclidean tetrahedron Schläfli identity, and exact closed (boundaryless interior-hinge)
  3D Regge action variation `d/dt (∑ ℓ_e ε_e) = ∑ ℓ'_e ε_e` (both abstract and directly from smooth 3D
  vertex coordinates via `regge_3d_action_variation_from_vertex_coords`). Does NOT formalize 4D Regge
  calculus (`∑ A_t ε_t` over triangle hinges), boundary GHY terms, or dynamical simplicial Pachner moves.
- **Lorentz Double-Cover Scope (Part 3):** Certifies the continuous **surjective** `MonoidHom`
  `sl2cToSOPlus13 : SL(2, ℂ) →* SOPlus13` (`Lᵀ η L = η`, `1 ≤ L 0 0`, `L.det = 1`, closed under
  Lorentz inverse `η Lᵀ η`), exact nontrivial kernel `{±1}` (`-1 ≠ 1`) and antipodal fibers, exact
  restriction to Module 36's `su2PauliToSO3`, and explicit 3-axis boost subgroups. Does NOT formalize
  Mathlib's topological `IsCoveringMap` or relativistic Dirac 4-spinor QFT.
- **Rooting classification:** All three master theorems are honestly marked `root := .mathematics`.

HONEST STATUS: `proven` (kernel-certified, no axioms beyond `[propext, Classical.choice, Quot.sound]`,
zero `sorry`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.SakharovInducedConformalGravity
import Foundation.Rung2_Matter_3D.BellChshTsirelsonAndSpinDoubleCover
import Foundation.Rung2_Matter_3D.ZeroKleinmanSymanzikElasticAndLinearizedEinstein

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover

open scoped Matrix
open Foundation.Meta
open Foundation.Rung2.SakharovInducedConformalGravity
open Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover
open Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein

noncomputable section

/-! ## Part 1: Finite-Graph 1-Loop Sakharov `log det(A + ε B)` Jacobi Derivative & Module 32 Bridge -/

section SakharovLogDetJacobi

/-- **Jacobi Determinant Derivative at the Identity:**
For any finite index type `ι` and real matrix `B : Matrix ι ι ℝ`,
`d/dε det(1 + ε B)|_{ε=0} = Tr(B)`. -/
theorem hasDerivAt_det_one_add_smul {ι : Type*} [Fintype ι] [DecidableEq ι]
    (B : Matrix ι ι ℝ) :
    HasDerivAt (fun ε : ℝ => ((1 : Matrix ι ι ℝ) + ε • B).det) B.trace 0 := by
  have hfn : (fun ε : ℝ => ((1 : Matrix ι ι ℝ) + ε • B).det) =
      fun ε => ∑ σ : Equiv.Perm ι,
        ((Equiv.Perm.sign σ : ℤ) : ℝ) * ∏ i : ι, ((1 : Matrix ι ι ℝ) (σ i) i + ε * B (σ i) i) := by
    ext ε
    rw [Matrix.det_apply']
    refine Finset.sum_congr rfl fun σ _ => ?_
    congr 1
  rw [hfn]
  have hterm : ∀ σ : Equiv.Perm ι,
      HasDerivAt
        (fun ε : ℝ => ((Equiv.Perm.sign σ : ℤ) : ℝ) *
          ∏ i : ι, ((1 : Matrix ι ι ℝ) (σ i) i + ε * B (σ i) i))
        (if σ = 1 then B.trace else 0) 0 := by
    intro σ
    have hprod_raw : HasDerivAt
        (∏ i ∈ (Finset.univ : Finset ι), fun ε : ℝ => (1 : Matrix ι ι ℝ) (σ i) i + ε * B (σ i) i)
        (∑ i ∈ (Finset.univ : Finset ι),
          (∏ j ∈ (Finset.univ : Finset ι).erase i, ((1 : Matrix ι ι ℝ) (σ j) j + (0 : ℝ) * B (σ j) j)) •
            B (σ i) i) 0 := by
      refine HasDerivAt.finsetProd fun i _ => ?_
      rw [hasDerivAt_const_add_iff]
      simpa using (hasDerivAt_id (0 : ℝ)).mul_const (B (σ i) i)
    have hprod : HasDerivAt
        (fun ε : ℝ => ∏ i ∈ (Finset.univ : Finset ι), ((1 : Matrix ι ι ℝ) (σ i) i + ε * B (σ i) i))
        (∑ i ∈ (Finset.univ : Finset ι),
          (∏ j ∈ (Finset.univ : Finset ι).erase i, ((1 : Matrix ι ι ℝ) (σ j) j + (0 : ℝ) * B (σ j) j)) *
            B (σ i) i) 0 := by
      convert hprod_raw using 1
      ext ε; simp [Finset.prod_apply]
    have hmul := hprod.const_mul ((Equiv.Perm.sign σ : ℤ) : ℝ)
    convert hmul using 1
    by_cases hσ : σ = 1
    · subst hσ
      simp [Matrix.trace, Matrix.diag, Matrix.one_apply]
    · simp only [hσ, ↓reduceIte]
      have hzero_sum : (∑ i : ι,
          (∏ j ∈ (Finset.univ : Finset ι).erase i, ((1 : Matrix ι ι ℝ) (σ j) j + 0 * B (σ j) j)) *
            B (σ i) i) = 0 := by
        refine Finset.sum_eq_zero fun i _ => ?_
        have hex : ∃ j : ι, j ≠ i ∧ σ j ≠ j := by
          have hmove : ∃ a : ι, σ a ≠ a := by
            by_contra hall
            push Not at hall
            exact hσ (Equiv.ext hall)
          rcases hmove with ⟨a, ha⟩
          by_cases hai : a = i
          · subst hai
            refine ⟨σ a, ha, ?_⟩
            intro heq
            exact ha (σ.injective heq)
          · exact ⟨a, hai, ha⟩
        rcases hex with ⟨j, hji, hjσ⟩
        have hprod0 : (∏ k ∈ (Finset.univ : Finset ι).erase i,
            ((1 : Matrix ι ι ℝ) (σ k) k + 0 * B (σ k) k)) = 0 := by
          refine Finset.prod_eq_zero (Finset.mem_erase.mpr ⟨hji, Finset.mem_univ j⟩) ?_
          simp [hjσ]
        rw [hprod0, zero_mul]
      rw [hzero_sum, mul_zero]
  have hsum := HasDerivAt.sum (u := (Finset.univ : Finset (Equiv.Perm ι)))
    (fun σ _ => hterm σ)
  convert hsum using 1
  · ext ε; simp [Finset.sum_apply]
  · simp

/-- **General Finite-Matrix Jacobi Determinant Derivative:**
For any invertible `A : Matrix ι ι ℝ` (`IsUnit A.det`) and any `B : Matrix ι ι ℝ`,
`d/dε det(A + ε B)|_{ε=0} = det(A) * Tr(A⁻¹ B)`. -/
theorem hasDerivAt_det_add_smul {ι : Type*} [Fintype ι] [DecidableEq ι]
    (A B : Matrix ι ι ℝ) (hA : IsUnit A.det) :
    HasDerivAt (fun ε : ℝ => (A + ε • B).det) (A.det * (A⁻¹ * B).trace) 0 := by
  have hinv : A * A⁻¹ = 1 := Matrix.mul_nonsing_inv A hA
  have hfn : (fun ε : ℝ => (A + ε • B).det) =
      fun ε => A.det * ((1 : Matrix ι ι ℝ) + ε • (A⁻¹ * B)).det := by
    ext ε
    rw [← Matrix.det_mul, mul_add, mul_one, Matrix.mul_smul, ← Matrix.mul_assoc, hinv, one_mul]
  rw [hfn]
  exact (hasDerivAt_det_one_add_smul (A⁻¹ * B)).const_mul A.det

/-- **1-Loop Finite-Graph `log det(A + ε B)` Derivative (Moving Basepoint):**
For any `A, B : Matrix ι ι ℝ` and any `ε₀ : ℝ` with `0 < (A + ε₀ • B).det`,
`d/dε log det(A + ε B)|_{ε=ε₀} = Tr((A + ε₀ B)⁻¹ B)`. -/
theorem hasDerivAt_log_det_add_smul {ι : Type*} [Fintype ι] [DecidableEq ι]
    (A B : Matrix ι ι ℝ) (ε₀ : ℝ) (hpos : 0 < (A + ε₀ • B).det) :
    HasDerivAt (fun ε : ℝ => Real.log (A + ε • B).det)
      (((A + ε₀ • B)⁻¹ * B).trace) ε₀ := by
  have hunit : IsUnit (A + ε₀ • B).det := isUnit_iff_ne_zero.mpr (ne_of_gt hpos)
  have hshift : (fun ε : ℝ => Real.log (A + ε • B).det) =
      fun ε => Real.log ((A + ε₀ • B) + (ε - ε₀) • B).det := by
    ext ε
    congr 2
    rw [sub_smul]
    abel
  rw [hshift]
  have hdet0 := hasDerivAt_det_add_smul (A + ε₀ • B) B hunit
  have hpos0 : ((A + ε₀ • B) + (0 : ℝ) • B).det ≠ 0 := by simpa using ne_of_gt hpos
  have hlog0 : HasDerivAt (fun δ : ℝ => Real.log ((A + ε₀ • B) + δ • B).det)
      (((A + ε₀ • B).det * ((A + ε₀ • B)⁻¹ * B).trace) / (A + ε₀ • B).det) 0 := by
    have hd := (Real.hasDerivAt_log hpos0).comp (0 : ℝ) hdet0
    convert hd using 1
    simp [div_eq_mul_inv, mul_comm]
  have hlog0' : HasDerivAt (fun δ : ℝ => Real.log ((A + ε₀ • B) + δ • B).det)
      (((A + ε₀ • B).det * ((A + ε₀ • B)⁻¹ * B).trace) / (A + ε₀ • B).det) (ε₀ - ε₀) := by
    simpa using hlog0
  have hlin : HasDerivAt (fun ε : ℝ => ε - ε₀) 1 ε₀ :=
    (hasDerivAt_id ε₀).sub_const ε₀
  have hcomp : HasDerivAt
      ((fun δ : ℝ => Real.log ((A + ε₀ • B) + δ • B).det) ∘ (fun ε : ℝ => ε - ε₀))
      ((((A + ε₀ • B).det * ((A + ε₀ • B)⁻¹ * B).trace) / (A + ε₀ • B).det) * 1) ε₀ :=
    HasDerivAt.comp ε₀ hlog0' hlin
  convert hcomp using 1
  have hne : (A + ε₀ • B).det ≠ 0 := ne_of_gt hpos
  field_simp [hne]

/-- **1-Loop `(1/2) log det(A + ε B)` Derivative at `ε = 0`:**
For any `A, B : Matrix ι ι ℝ` with `0 < A.det`,
`d/dε ((1/2) log det(A + ε B))|_{ε=0} = (1/2) Tr(A⁻¹ B)`. -/
theorem hasDerivAt_half_log_det_add_smul {ι : Type*} [Fintype ι] [DecidableEq ι]
    (A B : Matrix ι ι ℝ) (hpos : 0 < A.det) :
    HasDerivAt (fun ε : ℝ => (1 / 2 : ℝ) * Real.log (A + ε • B).det)
      ((1 / 2 : ℝ) * (A⁻¹ * B).trace) 0 := by
  have h := (hasDerivAt_log_det_add_smul A B 0 (by simpa using hpos)).const_mul (1 / 2 : ℝ)
  simpa using h

/-- Exact sum identity for Module 32's `conformalEffectivePotential` on any symmetric weighted graph:
`∑ i, V_conf(K, exp σ)_i = ∑ i, ∑ j, K_{ij} (cosh(σ_i - σ_j) - 1)`. -/
lemma sum_conformalEffectivePotential_exp {n : ℕ} (K : Fin n → Fin n → ℝ)
    (hKsym : ∀ i j, K i j = K j i) (σ : Fin n → ℝ) :
    (∑ i : Fin n, conformalEffectivePotential K (fun k => Real.exp (σ k)) i) =
      ∑ i : Fin n, ∑ j : Fin n, K i j * (Real.cosh (σ i - σ j) - 1) := by
  have hterm : ∀ i : Fin n,
      conformalEffectivePotential K (fun k => Real.exp (σ k)) i =
        ∑ j : Fin n, K i j * (Real.exp (σ j - σ i) - 1) := by
    intro i
    rw [conformalEffectivePotential, Finset.sum_div]
    refine Finset.sum_congr rfl fun j _ => ?_
    have hpos : Real.exp (σ i) ≠ 0 := ne_of_gt (Real.exp_pos _)
    rw [mul_div_assoc, sub_div, ← Real.exp_sub, div_self hpos]
  simp_rw [hterm]
  have hswap : (∑ i : Fin n, ∑ j : Fin n, K i j * (Real.exp (σ j - σ i) - 1)) =
      ∑ i : Fin n, ∑ j : Fin n, K i j * (Real.exp (σ i - σ j) - 1) := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [hKsym j i]
  have h2 : 2 * (∑ i : Fin n, ∑ j : Fin n, K i j * (Real.exp (σ j - σ i) - 1)) =
      2 * (∑ i : Fin n, ∑ j : Fin n, K i j * (Real.cosh (σ i - σ j) - 1)) := by
    calc 2 * (∑ i : Fin n, ∑ j : Fin n, K i j * (Real.exp (σ j - σ i) - 1))
        = (∑ i : Fin n, ∑ j : Fin n, K i j * (Real.exp (σ j - σ i) - 1)) +
          (∑ i : Fin n, ∑ j : Fin n, K i j * (Real.exp (σ i - σ j) - 1)) := by
            conv_rhs => rw [← hswap]
            ring
      _ = ∑ i : Fin n, ∑ j : Fin n,
            K i j * ((Real.exp (σ j - σ i) - 1) + (Real.exp (σ i - σ j) - 1)) := by
            rw [← Finset.sum_add_distrib]
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [← Finset.sum_add_distrib]
            refine Finset.sum_congr rfl fun j _ => by ring
      _ = 2 * (∑ i : Fin n, ∑ j : Fin n, K i j * (Real.cosh (σ i - σ j) - 1)) := by
            rw [Finset.mul_sum]
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [Finset.mul_sum]
            refine Finset.sum_congr rfl fun j _ => ?_
            rw [Real.cosh_eq, show -(σ i - σ j) = σ j - σ i by ring]
            ring
  linarith

/-- **Exact Vertex-Transitive 1-Loop Sakharov Bridge to Module 32 (`sakharovInducedCoshAction`):**
For ANY finite symmetric weighted graph `K` and ANY invertible operator `A` (`0 < A.det`) whose
Green's function `G = A⁻¹` has uniform site-diagonal `G i i = S₀` (vertex-transitive lattice!),
the exact first derivative of the 1-loop effective action `(1/2) log det(A + ε diag(V_conf))`
at `ε = 0` is **identically** Module 32's `sakharovInducedCoshAction S₀ K σ`! -/
theorem sakharov_one_loop_log_det_eq_induced_cosh {n : ℕ}
    (A : Matrix (Fin n) (Fin n) ℝ) (S₀ : ℝ)
    (hdet : 0 < A.det) (hdiag : ∀ i : Fin n, A⁻¹ i i = S₀)
    (K : Fin n → Fin n → ℝ) (hKsym : ∀ i j, K i j = K j i) (σ : Fin n → ℝ) :
    let V := Matrix.diagonal (conformalEffectivePotential K (fun k => Real.exp (σ k)))
    HasDerivAt (fun ε : ℝ => (1 / 2 : ℝ) * Real.log (A + ε • V).det)
      (sakharovInducedCoshAction S₀ K σ) 0 := by
  dsimp only
  have hlog := hasDerivAt_log_det_add_smul A
    (Matrix.diagonal (conformalEffectivePotential K (fun k => Real.exp (σ k)))) 0 (by simpa using hdet)
  have hhalf := hlog.const_mul (1 / 2 : ℝ)
  convert hhalf using 1
  simp only [zero_smul, add_zero]
  have htr : (A⁻¹ * Matrix.diagonal (conformalEffectivePotential K (fun k => Real.exp (σ k)))).trace =
      S₀ * ∑ i : Fin n, conformalEffectivePotential K (fun k => Real.exp (σ k)) i := by
    rw [Matrix.trace, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp [Matrix.diag, Matrix.mul_diagonal, hdiag i]
  rw [htr, sum_conformalEffectivePotential_exp K hKsym σ, sakharovInducedCoshAction]
  ring

/-- Concrete non-vacuity witness: 2-site symmetric ring coupling `K₂(k)` and massive Laplacian
`A = L₂(k) + m² I₂` (`k ≥ 0, m > 0`). Certifies symmetry, strict positive-definiteness, `0 < A.det`,
uniform vertex-transitive Green diagonal `A⁻¹ 0 0 = A⁻¹ 1 1 = (k + m²) / (m² (2k + m²)) > 0`,
direct instantiation of the 1-loop `log det` Sakharov bridge, AND a strictly nonzero derivative
witness `sakharovInducedCoshAction S₀ (ring2Coupling k) ![0, log 2] = k * S₀ / 4 > 0` for `k > 0`. -/
def ring2Coupling (k : ℝ) : Fin 2 → Fin 2 → ℝ :=
  !![0, k;
     k, 0]

def ring2LaplacianMass (k m : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![k + m ^ 2, -k;
     -k, k + m ^ 2]

lemma ring2LaplacianMass_vertex_transitive_witness (k m : ℝ) (hk : 0 ≤ k) (hm : 0 < m) :
    let A := ring2LaplacianMass k m
    let K := ring2Coupling k
    let S₀ := (k + m ^ 2) / (m ^ 2 * (2 * k + m ^ 2))
    Aᵀ = A ∧
    (∀ v : Fin 2 → ℝ, v ≠ 0 → 0 < dotProduct v (A *ᵥ v)) ∧
    0 < A.det ∧
    0 < S₀ ∧
    (∀ i : Fin 2, A⁻¹ i i = S₀) ∧
    (∀ σ : Fin 2 → ℝ,
      let V := Matrix.diagonal (conformalEffectivePotential K (fun i => Real.exp (σ i)))
      HasDerivAt (fun ε : ℝ => (1 / 2 : ℝ) * Real.log (A + ε • V).det)
        (sakharovInducedCoshAction S₀ K σ) 0) ∧
    (0 < k → sakharovInducedCoshAction S₀ K ![0, Real.log 2] = k * S₀ / 4 ∧ 0 < k * S₀ / 4) := by
  dsimp only
  have hsym : (ring2LaplacianMass k m)ᵀ = ring2LaplacianMass k m := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [ring2LaplacianMass]
  have hspd : ∀ v : Fin 2 → ℝ, v ≠ 0 → 0 < dotProduct v (ring2LaplacianMass k m *ᵥ v) := by
    intro v hv
    have hq : dotProduct v (ring2LaplacianMass k m *ᵥ v) =
        k * (v 0 - v 1) ^ 2 + m ^ 2 * (v 0 ^ 2 + v 1 ^ 2) := by
      simp [ring2LaplacianMass, Matrix.mulVec, dotProduct, Fin.sum_univ_two]; ring
    have hvsq : 0 < v 0 ^ 2 + v 1 ^ 2 := by
      by_contra hle
      push Not at hle
      have h0 : v 0 = 0 := sq_eq_zero_iff.mp (by nlinarith [sq_nonneg (v 0), sq_nonneg (v 1)])
      have h1 : v 1 = 0 := sq_eq_zero_iff.mp (by nlinarith [sq_nonneg (v 0), sq_nonneg (v 1)])
      exact hv (funext fun i => by fin_cases i <;> assumption)
    rw [hq]
    have h1 : 0 ≤ k * (v 0 - v 1) ^ 2 := mul_nonneg hk (sq_nonneg _)
    have h2 : 0 < m ^ 2 * (v 0 ^ 2 + v 1 ^ 2) := mul_pos (sq_pos_of_pos hm) hvsq
    linarith
  have hdenom : 0 < m ^ 2 * (2 * k + m ^ 2) := by positivity
  have hdet : (ring2LaplacianMass k m).det = m ^ 2 * (2 * k + m ^ 2) := by
    simp [ring2LaplacianMass, Matrix.det_fin_two]; ring
  have hdet_pos : 0 < (ring2LaplacianMass k m).det := by rw [hdet]; exact hdenom
  have hS0_pos : 0 < (k + m ^ 2) / (m ^ 2 * (2 * k + m ^ 2)) := by positivity
  let invA : Matrix (Fin 2) (Fin 2) ℝ :=
    !![(k + m ^ 2) / (m ^ 2 * (2 * k + m ^ 2)), k / (m ^ 2 * (2 * k + m ^ 2));
       k / (m ^ 2 * (2 * k + m ^ 2)), (k + m ^ 2) / (m ^ 2 * (2 * k + m ^ 2))]
  have hmul : invA * ring2LaplacianMass k m = 1 := by
    have hdne : m ^ 2 * (2 * k + m ^ 2) ≠ 0 := ne_of_gt hdenom
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [invA, ring2LaplacianMass, Matrix.mul_apply, Fin.sum_univ_two] <;>
      field_simp [hdne] <;> ring
  have hinv : (ring2LaplacianMass k m)⁻¹ = invA := Matrix.inv_eq_left_inv hmul
  have hdiag : ∀ i : Fin 2, (ring2LaplacianMass k m)⁻¹ i i =
      (k + m ^ 2) / (m ^ 2 * (2 * k + m ^ 2)) := by
    intro i; rw [hinv]; fin_cases i <;> simp [invA]
  have hKsym : ∀ i j : Fin 2, ring2Coupling k i j = ring2Coupling k j i := by
    intro i j; fin_cases i <;> fin_cases j <;> simp [ring2Coupling]
  have hbridge : ∀ σ : Fin 2 → ℝ,
      let V := Matrix.diagonal (conformalEffectivePotential (ring2Coupling k) (fun i => Real.exp (σ i)))
      HasDerivAt (fun ε : ℝ => (1 / 2 : ℝ) * Real.log (ring2LaplacianMass k m + ε • V).det)
        (sakharovInducedCoshAction ((k + m ^ 2) / (m ^ 2 * (2 * k + m ^ 2))) (ring2Coupling k) σ) 0 :=
    fun σ => sakharov_one_loop_log_det_eq_induced_cosh (ring2LaplacianMass k m)
      ((k + m ^ 2) / (m ^ 2 * (2 * k + m ^ 2))) hdet_pos hdiag (ring2Coupling k) hKsym σ
  have hnonzero : 0 < k →
      sakharovInducedCoshAction ((k + m ^ 2) / (m ^ 2 * (2 * k + m ^ 2))) (ring2Coupling k) ![0, Real.log 2] =
        k * ((k + m ^ 2) / (m ^ 2 * (2 * k + m ^ 2))) / 4 ∧
      0 < k * ((k + m ^ 2) / (m ^ 2 * (2 * k + m ^ 2))) / 4 := by
    intro hkpos
    have hcosh : Real.cosh (Real.log 2) = 5 / 4 := by
      rw [Real.cosh_eq, Real.exp_neg, Real.exp_log (by norm_num : (0 : ℝ) < 2)]
      norm_num
    refine ⟨?_, by positivity⟩
    simp [sakharovInducedCoshAction, ring2Coupling, Fin.sum_univ_two, Real.cosh_neg, hcosh]
    ring
  exact ⟨hsym, hspd, hdet_pos, hS0_pos, hdiag, hbridge, hnonzero⟩

/-- **Master Packaged Theorem 1 (Module 38 — Finite-Graph 1-Loop Sakharov `log det` Jacobi Derivative
& Vertex-Transitive Bridge to Module 32):**
Proves the universal finite-dimensional Jacobi determinant, moving-basepoint `log det`, and
`(1/2) log det` derivatives, the exact equality of the 1-loop `(1/2) log det(A + ε diag(V_conf))`
derivative with `sakharovInducedCoshAction S₀ K σ` on any vertex-transitive Green's function
(`A⁻¹ i i = S₀`), and a concrete symmetric positive-definite 2-site Laplacian witness directly
instantiating the 1-loop bridge with a strictly nonzero derivative witness. -/
theorem sakharov_log_det_jacobi_derivative_and_vertex_transitive_bridge :
    (∀ (ι : Type) [Fintype ι] [DecidableEq ι] (A B : Matrix ι ι ℝ), IsUnit A.det →
      HasDerivAt (fun ε : ℝ => (A + ε • B).det) (A.det * (A⁻¹ * B).trace) 0) ∧
    (∀ (ι : Type) [Fintype ι] [DecidableEq ι] (A B : Matrix ι ι ℝ) (ε₀ : ℝ),
      0 < (A + ε₀ • B).det →
      HasDerivAt (fun ε : ℝ => Real.log (A + ε • B).det) (((A + ε₀ • B)⁻¹ * B).trace) ε₀) ∧
    (∀ (ι : Type) [Fintype ι] [DecidableEq ι] (A B : Matrix ι ι ℝ),
      0 < A.det →
      HasDerivAt (fun ε : ℝ => (1 / 2 : ℝ) * Real.log (A + ε • B).det)
        ((1 / 2 : ℝ) * (A⁻¹ * B).trace) 0) ∧
    (∀ (n : ℕ) (A : Matrix (Fin n) (Fin n) ℝ) (S₀ : ℝ), 0 < A.det → (∀ i, A⁻¹ i i = S₀) →
      ∀ (K : Fin n → Fin n → ℝ), (∀ i j, K i j = K j i) → ∀ (σ : Fin n → ℝ),
        let V := Matrix.diagonal (conformalEffectivePotential K (fun k => Real.exp (σ k)))
        HasDerivAt (fun ε : ℝ => (1 / 2 : ℝ) * Real.log (A + ε • V).det)
          (sakharovInducedCoshAction S₀ K σ) 0) ∧
    (∀ k m : ℝ, 0 ≤ k → 0 < m →
      let A := ring2LaplacianMass k m
      let K := ring2Coupling k
      let S₀ := (k + m ^ 2) / (m ^ 2 * (2 * k + m ^ 2))
      Aᵀ = A ∧
      (∀ v : Fin 2 → ℝ, v ≠ 0 → 0 < dotProduct v (A *ᵥ v)) ∧
      0 < A.det ∧
      0 < S₀ ∧
      (∀ i : Fin 2, A⁻¹ i i = S₀) ∧
      (∀ σ : Fin 2 → ℝ,
        let V := Matrix.diagonal (conformalEffectivePotential K (fun i => Real.exp (σ i)))
        HasDerivAt (fun ε : ℝ => (1 / 2 : ℝ) * Real.log (A + ε • V).det)
          (sakharovInducedCoshAction S₀ K σ) 0) ∧
      (0 < k → sakharovInducedCoshAction S₀ K ![0, Real.log 2] = k * S₀ / 4 ∧ 0 < k * S₀ / 4)) :=
  ⟨fun _ _ _ A B hA => hasDerivAt_det_add_smul A B hA,
   fun _ _ _ A B ε₀ h => hasDerivAt_log_det_add_smul A B ε₀ h,
   fun _ _ _ A B h => hasDerivAt_half_log_det_add_smul A B h,
   fun _ A S₀ hd hdiag K hK σ => sakharov_one_loop_log_det_eq_induced_cosh A S₀ hd hdiag K hK σ,
   ring2LaplacianMass_vertex_transitive_witness⟩

end SakharovLogDetJacobi

/-! ## Part 2: Background-Free Discrete Gravity — 2D Gauss–Bonnet & 3D Schläfli–Regge Variation -/

section DiscreteGaussBonnetAndReggeSchlafli

/-- Vertex deficit angle on a finite 2D triangulated surface with face-corner vertex incidence
`cornerVert : F → Fin 3 → V` and interior corner angles `ang : F → Fin 3 → ℝ`. -/
def deficit2D {V F : Type*} [Fintype F] [DecidableEq V]
    (cornerVert : F → Fin 3 → V) (ang : F → Fin 3 → ℝ) (v : V) : ℝ :=
  2 * Real.pi - ∑ f : F, ∑ c : Fin 3, if cornerVert f c = v then ang f c else 0

/-- **Exact 2D Discrete Gauss–Bonnet Theorem (`EXP-LP-018` Part 2):**
On any finite closed triangulated 2-manifold (`3 |F| = 2 E`) with Euclidean triangle angle sums
`∀ f, ∑ c, ang f c = π`, the total deficit angle equals `2π χ = 2π (|V| - E + |F|)`. -/
theorem discrete_gauss_bonnet_2d {V F : Type*} [Fintype V] [Fintype F] [DecidableEq V]
    (E : ℕ) (hclosed : 3 * Fintype.card F = 2 * E)
    (cornerVert : F → Fin 3 → V) (ang : F → Fin 3 → ℝ)
    (hang : ∀ f : F, ∑ c : Fin 3, ang f c = Real.pi) :
    (∑ v : V, deficit2D cornerVert ang v) =
      2 * Real.pi * ((Fintype.card V : ℝ) - (E : ℝ) + (Fintype.card F : ℝ)) := by
  have hsum_ang : (∑ v : V, ∑ f : F, ∑ c : Fin 3, if cornerVert f c = v then ang f c else 0) =
      (Fintype.card F : ℝ) * Real.pi := by
    calc (∑ v : V, ∑ f : F, ∑ c : Fin 3, if cornerVert f c = v then ang f c else 0)
        = ∑ f : F, ∑ v : V, ∑ c : Fin 3, if cornerVert f c = v then ang f c else 0 :=
            Finset.sum_comm
      _ = ∑ f : F, ∑ c : Fin 3, ∑ v : V, if cornerVert f c = v then ang f c else 0 := by
            refine Finset.sum_congr rfl fun f _ => Finset.sum_comm
      _ = ∑ f : F, ∑ c : Fin 3, ang f c := by
            refine Finset.sum_congr rfl fun f _ => Finset.sum_congr rfl fun c _ => ?_
            simp
      _ = ∑ _f : F, Real.pi := Finset.sum_congr rfl fun f _ => hang f
      _ = (Fintype.card F : ℝ) * Real.pi := by simp
  have hE : (2 : ℝ) * (E : ℝ) = 3 * (Fintype.card F : ℝ) := by
    exact_mod_cast hclosed.symm
  simp only [deficit2D, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  rw [hsum_ang]
  linear_combination Real.pi * hE

/-- Concrete `S²` tetrahedron-boundary witness (`|V| = 4, E = 6, |F| = 4, χ = 2`, total deficit `= 4π`). -/
def tetSurfCornerVert : Fin 4 → Fin 3 → Fin 4
  | 0 => ![1, 2, 3]
  | 1 => ![0, 2, 3]
  | 2 => ![0, 1, 3]
  | 3 => ![0, 1, 2]

lemma tetSurf_gauss_bonnet_witness :
    (∑ v : Fin 4, deficit2D tetSurfCornerVert (fun _ _ => Real.pi / 3) v) = 4 * Real.pi ∧
    (∀ f : Fin 4, Function.Injective (tetSurfCornerVert f)) := by
  refine ⟨?_, ?_⟩
  · have h := discrete_gauss_bonnet_2d (V := Fin 4) (F := Fin 4) 6 (by norm_num)
      tetSurfCornerVert (fun _ _ => Real.pi / 3) (fun _ => by simp; ring)
    simp only [Fintype.card_fin] at h
    linarith
  · intro f a b hab
    fin_cases f <;> fin_cases a <;> fin_cases b <;>
      first | rfl | exact absurd hab (by decide)

/-- Standard 3D cross product `u × v` on `Fin 3 → ℝ`. -/
def cross3 (u v : Fin 3 → ℝ) : Fin 3 → ℝ :=
  ![u 1 * v 2 - u 2 * v 1, u 2 * v 0 - u 0 * v 2, u 0 * v 1 - u 1 * v 0]

lemma cross3_triple_right (a b : Fin 3 → ℝ) (ha : dotProduct a a = 1) :
    cross3 (cross3 a b) a = b - dotProduct a b • a := by
  ext i
  have ha' : a 0 * a 0 + a 1 * a 1 + a 2 * a 2 = 1 := by
    simpa [dotProduct, Fin.sum_univ_three] using ha
  fin_cases i
  · simp [cross3, dotProduct, Fin.sum_univ_three]; linear_combination b 0 * ha'
  · simp [cross3, dotProduct, Fin.sum_univ_three]; linear_combination b 1 * ha'
  · simp [cross3, dotProduct, Fin.sum_univ_three]; linear_combination b 2 * ha'

lemma cross3_normSq_lagrange (u v : Fin 3 → ℝ) :
    dotProduct (cross3 u v) (cross3 u v) =
      dotProduct u u * dotProduct v v - (dotProduct u v) ^ 2 := by
  simp [cross3, dotProduct, Fin.sum_univ_three]; ring

/-- 6× oriented signed volume `det[v₁ - v₀, v₂ - v₀, v₃ - v₀]` of a 3D tetrahedron. -/
def tetSignedVol6 (v : Fin 4 → Fin 3 → ℝ) : ℝ :=
  dotProduct (v 1 - v 0) (cross3 (v 2 - v 0) (v 3 - v 0))

/-- Raw outward double-area face normals `N_i` of a positively oriented 3D tetrahedron `v`. -/
def tetRawNormal (v : Fin 4 → Fin 3 → ℝ) : Fin 4 → Fin 3 → ℝ
  | 0 => cross3 (v 2 - v 1) (v 3 - v 1)
  | 1 => cross3 (v 3 - v 0) (v 2 - v 0)
  | 2 => cross3 (v 1 - v 0) (v 3 - v 0)
  | 3 => cross3 (v 2 - v 0) (v 1 - v 0)

/-- Directed boundary edge vector `tetEdge v i j` along the intersection of faces `i` and `j`,
oriented consistently with the outward face normal `tetRawNormal v i` (`∑_j tetEdge v i j = 0`). -/
def tetEdge (v : Fin 4 → Fin 3 → ℝ) : Fin 4 → Fin 4 → Fin 3 → ℝ
  | 0, 1 => v 3 - v 2
  | 0, 2 => v 1 - v 3
  | 0, 3 => v 2 - v 1
  | 1, 0 => v 2 - v 3
  | 1, 2 => v 3 - v 0
  | 1, 3 => v 0 - v 2
  | 2, 0 => v 3 - v 1
  | 2, 1 => v 0 - v 3
  | 2, 3 => v 1 - v 0
  | 3, 0 => v 1 - v 2
  | 3, 1 => v 2 - v 0
  | 3, 2 => v 0 - v 1
  | _, _ => 0

/-- Minkowski closed-polyhedron identity (`∑_i N_i = 0`), closed face boundary (`∑_j e_{ij} = 0`),
antisymmetry `e_{ji} = -e_{ij}`, and exact cross-product identity `N_i × N_j = 6V · e_{ij}`. -/
lemma tet_exact_vector_identities (v : Fin 4 → Fin 3 → ℝ) :
    (∑ i : Fin 4, tetRawNormal v i = 0) ∧
    (∀ i : Fin 4, ∑ j : Fin 4, tetEdge v i j = 0) ∧
    (∀ i j : Fin 4, tetEdge v j i = -tetEdge v i j) ∧
    (∀ i j : Fin 4, cross3 (tetRawNormal v i) (tetRawNormal v j) = tetSignedVol6 v • tetEdge v i j) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · ext μ
    fin_cases μ <;> simp [tetRawNormal, cross3, Fin.sum_univ_four] <;> ring
  · intro i
    ext μ
    fin_cases i <;> fin_cases μ <;> simp [tetEdge, Fin.sum_univ_four]
  · intro i j
    ext μ
    fin_cases i <;> fin_cases j <;> fin_cases μ <;> simp [tetEdge]
  · intro i j
    ext μ
    fin_cases i <;> fin_cases j <;> fin_cases μ <;>
      simp [tetRawNormal, tetEdge, tetSignedVol6, cross3, dotProduct, Fin.sum_univ_three] <;> ring

/-- Euclidean norm `‖w‖₂ = √(w · w)` on `Fin 3 → ℝ`. -/
def norm3 (w : Fin 3 → ℝ) : ℝ := Real.sqrt (dotProduct w w)

lemma norm3_sq (w : Fin 3 → ℝ) : norm3 w ^ 2 = dotProduct w w :=
  Real.sq_sqrt (by
    simp only [dotProduct, Fin.sum_univ_three]
    nlinarith [sq_nonneg (w 0), sq_nonneg (w 1), sq_nonneg (w 2)])

lemma norm3_pos_of_ne_zero (w : Fin 3 → ℝ) (hw : w ≠ 0) : 0 < norm3 w := by
  apply Real.sqrt_pos.mpr
  have hex : ∃ μ : Fin 3, w μ ≠ 0 := by
    by_contra hall; push Not at hall; exact hw (funext hall)
  rcases hex with ⟨μ₀, hμ₀⟩
  have hsum : dotProduct w w = ∑ μ : Fin 3, w μ ^ 2 := by simp [dotProduct, sq]
  rw [hsum]
  exact Finset.sum_pos' (fun μ _ => sq_nonneg _) ⟨μ₀, Finset.mem_univ μ₀, sq_pos_of_ne_zero hμ₀⟩

/-- Outward unit face normal `n_i = N_i / ‖N_i‖₂`, edge length `ℓ_{ij} = ‖e_{ij}‖₂`, and interior
dihedral angle `θ_{ij} = arccos(-(n_i · n_j))` of a 3D Euclidean tetrahedron. -/
def tetUnitNormal (v : Fin 4 → Fin 3 → ℝ) (i : Fin 4) : Fin 3 → ℝ :=
  (norm3 (tetRawNormal v i))⁻¹ • tetRawNormal v i

def tetEdgeLen (v : Fin 4 → Fin 3 → ℝ) (i j : Fin 4) : ℝ :=
  norm3 (tetEdge v i j)

def tetDihedral (v : Fin 4 → Fin 3 → ℝ) (i j : Fin 4) : ℝ :=
  Real.arccos (-dotProduct (tetUnitNormal v i) (tetUnitNormal v j))

/-- Canonical enumeration of the 6 unordered face-pairs (edges) of a tetrahedron, reusing
Module 29B's `diamondFccPair : Fin 6 → Fin 4 × Fin 4` (`(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)`). -/
abbrev tetPair : Fin 6 → Fin 4 × Fin 4 :=
  Foundation.Rung2.DiamondEmergentMetric.diamondFccPair

/-- Non-degeneracy, unit normals, exact sine law, and in-plane edge-normal identity on ANY
positively oriented 3D Euclidean tetrahedron (`tetSignedVol6 v > 0`). -/
lemma tet_geometry_of_vol_pos (v : Fin 4 → Fin 3 → ℝ) (hV : 0 < tetSignedVol6 v) :
    (∀ i : Fin 4, 0 < norm3 (tetRawNormal v i) ∧ dotProduct (tetUnitNormal v i) (tetUnitNormal v i) = 1) ∧
    (∀ i j : Fin 4, i ≠ j →
      0 < tetEdgeLen v i j ∧
      tetEdgeLen v i j = tetEdgeLen v j i ∧
      tetDihedral v i j = tetDihedral v j i ∧
      |dotProduct (tetUnitNormal v i) (tetUnitNormal v j)| < 1 ∧
      Real.sin (tetDihedral v i j) =
        (tetSignedVol6 v / (norm3 (tetRawNormal v i) * norm3 (tetRawNormal v j))) * tetEdgeLen v i j ∧
      0 < Real.sin (tetDihedral v i j) ∧
      tetEdgeLen v i j • (tetUnitNormal v j - dotProduct (tetUnitNormal v i) (tetUnitNormal v j) • tetUnitNormal v i) =
        Real.sin (tetDihedral v i j) • cross3 (tetEdge v i j) (tetUnitNormal v i)) := by
  have hvec := tet_exact_vector_identities v
  -- No edge between distinct faces can be zero when `tetSignedVol6 v > 0`:
  have hvol_eq : ∀ a b : Fin 4, a ≠ b → v a = v b → tetSignedVol6 v = 0 := by
    intro a b hab heq
    match a, b with
    | 0, 1 | 0, 2 | 0, 3 | 1, 0 | 1, 2 | 1, 3 | 2, 0 | 2, 1 | 2, 3 | 3, 0 | 3, 1 | 3, 2 =>
      simp [tetSignedVol6, cross3, dotProduct, Fin.sum_univ_three, heq]
      try ring
    | 0, 0 | 1, 1 | 2, 2 | 3, 3 => exact absurd rfl hab
  have hedge_ne : ∀ i j : Fin 4, i ≠ j → tetEdge v i j ≠ 0 := by
    intro i j hij h0
    have hvol0 : tetSignedVol6 v = 0 := by
      fin_cases i <;> fin_cases j <;> try exact absurd rfl hij
      all_goals
        simp only [tetEdge] at h0
        exact hvol_eq _ _ (by decide) (sub_eq_zero.mp h0)
    linarith
  have hnorm_pos : ∀ i : Fin 4, 0 < norm3 (tetRawNormal v i) := by
    intro i
    apply norm3_pos_of_ne_zero
    intro h0
    obtain ⟨j, hij⟩ : ∃ j : Fin 4, i ≠ j := by
      fin_cases i
      · exact ⟨1, by decide⟩
      · exact ⟨0, by decide⟩
      · exact ⟨0, by decide⟩
      · exact ⟨0, by decide⟩
    have hc := hvec.2.2.2 i j
    rw [h0] at hc
    have hl0 : cross3 (0 : Fin 3 → ℝ) (tetRawNormal v j) = 0 := by
      ext μ; fin_cases μ <;> simp [cross3]
    rw [hl0] at hc
    have he0 : tetEdge v i j = 0 := by
      have hne : tetSignedVol6 v ≠ 0 := ne_of_gt hV
      exact (smul_eq_zero.mp hc.symm).resolve_left hne
    exact hedge_ne i j hij he0
  have hunit : ∀ i : Fin 4, dotProduct (tetUnitNormal v i) (tetUnitNormal v i) = 1 := by
    intro i
    have hp := hnorm_pos i
    have hne : norm3 (tetRawNormal v i) ≠ 0 := ne_of_gt hp
    rw [tetUnitNormal, smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul,
      ← norm3_sq (tetRawNormal v i)]
    field_simp [hne]
  refine ⟨fun i => ⟨hnorm_pos i, hunit i⟩, fun i j hij => ?_⟩
  have hlen_pos : 0 < tetEdgeLen v i j := norm3_pos_of_ne_zero _ (hedge_ne i j hij)
  have hlen_sym : tetEdgeLen v i j = tetEdgeLen v j i := by
    rw [tetEdgeLen, tetEdgeLen, hvec.2.2.1 i j, norm3, norm3]
    simp [dotProduct]
  have hdih_sym : tetDihedral v i j = tetDihedral v j i := by
    rw [tetDihedral, tetDihedral, dotProduct_comm]
  have hni_pos := hnorm_pos i
  have hnj_pos := hnorm_pos j
  have hni_ne : norm3 (tetRawNormal v i) ≠ 0 := ne_of_gt hni_pos
  have hnj_ne : norm3 (tetRawNormal v j) ≠ 0 := ne_of_gt hnj_pos
  have hcross_unit : cross3 (tetUnitNormal v i) (tetUnitNormal v j) =
      (tetSignedVol6 v / (norm3 (tetRawNormal v i) * norm3 (tetRawNormal v j))) • tetEdge v i j := by
    have hsc : cross3 (tetUnitNormal v i) (tetUnitNormal v j) =
        ((norm3 (tetRawNormal v i))⁻¹ * (norm3 (tetRawNormal v j))⁻¹) •
          cross3 (tetRawNormal v i) (tetRawNormal v j) := by
      ext μ; fin_cases μ <;> simp [tetUnitNormal, cross3] <;> ring
    rw [hsc, hvec.2.2.2 i j, smul_smul]
    congr 1; field_simp [hni_ne, hnj_ne]
  have hlag := cross3_normSq_lagrange (tetUnitNormal v i) (tetUnitNormal v j)
  rw [hunit i, hunit j, one_mul, hcross_unit, smul_dotProduct, dotProduct_smul,
    smul_eq_mul, smul_eq_mul, ← norm3_sq (tetEdge v i j)] at hlag
  have hsin_rhs_pos : 0 < (tetSignedVol6 v / (norm3 (tetRawNormal v i) * norm3 (tetRawNormal v j))) *
      tetEdgeLen v i j := by
    rw [tetEdgeLen]; positivity
  have hdot_sq_lt : (dotProduct (tetUnitNormal v i) (tetUnitNormal v j)) ^ 2 < 1 := by
    have hpos_sq : 0 < ((tetSignedVol6 v / (norm3 (tetRawNormal v i) * norm3 (tetRawNormal v j))) *
        tetEdgeLen v i j) ^ 2 := sq_pos_of_pos hsin_rhs_pos
    rw [tetEdgeLen] at hpos_sq
    nlinarith
  have habs_lt : |dotProduct (tetUnitNormal v i) (tetUnitNormal v j)| < 1 := by
    have h1 : |dotProduct (tetUnitNormal v i) (tetUnitNormal v j)| ^ 2 < 1 ^ 2 := by
      rw [sq_abs]; linarith
    nlinarith [abs_nonneg (dotProduct (tetUnitNormal v i) (tetUnitNormal v j))]
  have hsin_eq : Real.sin (tetDihedral v i j) =
      (tetSignedVol6 v / (norm3 (tetRawNormal v i) * norm3 (tetRawNormal v j))) * tetEdgeLen v i j := by
    rw [tetDihedral, Real.sin_arccos]
    have hsub : 1 - (-dotProduct (tetUnitNormal v i) (tetUnitNormal v j)) ^ 2 =
        ((tetSignedVol6 v / (norm3 (tetRawNormal v i) * norm3 (tetRawNormal v j))) * tetEdgeLen v i j) ^ 2 := by
      rw [neg_sq, tetEdgeLen]; linarith
    rw [hsub, Real.sqrt_sq (le_of_lt hsin_rhs_pos)]
  have hsin_pos : 0 < Real.sin (tetDihedral v i j) := by rw [hsin_eq]; exact hsin_rhs_pos
  have hinplane : tetEdgeLen v i j •
      (tetUnitNormal v j - dotProduct (tetUnitNormal v i) (tetUnitNormal v j) • tetUnitNormal v i) =
      Real.sin (tetDihedral v i j) • cross3 (tetEdge v i j) (tetUnitNormal v i) := by
    rw [← cross3_triple_right (tetUnitNormal v i) (tetUnitNormal v j) (hunit i),
      hcross_unit, hsin_eq]
    ext μ
    fin_cases μ <;> simp [cross3] <;> ring
  exact ⟨hlen_pos, hlen_sym, hdih_sym, habs_lt, hsin_eq, hsin_pos, hinplane⟩

/-- Public differentiability of `tetEdgeLen` along any differentiable 1-parameter tetrahedron
deformation `v : Fin 4 → ℝ → (Fin 3 → ℝ)` with `tetSignedVol6 (v · t₀) > 0`. -/
lemma differentiableAt_tetEdgeLen
    (v : Fin 4 → ℝ → Fin 3 → ℝ) (v' : Fin 4 → Fin 3 → ℝ) (t₀ : ℝ)
    (hv : ∀ i μ, HasDerivAt (fun t => v i t μ) (v' i μ) t₀)
    (hV : 0 < tetSignedVol6 (fun i => v i t₀)) (i j : Fin 4) (hij : i ≠ j) :
    DifferentiableAt ℝ (fun t => tetEdgeLen (fun k => v k t) i j) t₀ := by
  have hvd : ∀ a μ, DifferentiableAt ℝ (fun t => v a t μ) t₀ := fun a μ => (hv a μ).differentiableAt
  have he_diff : ∀ μ : Fin 3, DifferentiableAt ℝ (fun t => tetEdge (fun k => v k t) i j μ) t₀ := by
    intro μ
    fin_cases i <;> fin_cases j <;> fin_cases μ <;>
      simp [tetEdge] <;> fun_prop (disch := assumption)
  have hsq_pos : 0 < dotProduct (tetEdge (fun k => v k t₀) i j) (tetEdge (fun k => v k t₀) i j) := by
    rw [← norm3_sq]
    exact sq_pos_of_pos ((tet_geometry_of_vol_pos (fun k => v k t₀) hV).2 i j hij).1
  have hsq_diff : DifferentiableAt ℝ (fun t =>
      dotProduct (tetEdge (fun k => v k t) i j) (tetEdge (fun k => v k t) i j)) t₀ := by
    simp only [dotProduct, Fin.sum_univ_three]
    exact (((he_diff 0).mul (he_diff 0)).add ((he_diff 1).mul (he_diff 1))).add
      ((he_diff 2).mul (he_diff 2))
  exact hsq_diff.sqrt (ne_of_gt hsq_pos)

/-- Public differentiability of `tetDihedral` along any differentiable 1-parameter tetrahedron
deformation `v : Fin 4 → ℝ → (Fin 3 → ℝ)` with `tetSignedVol6 (v · t₀) > 0`. -/
lemma differentiableAt_tetDihedral
    (v : Fin 4 → ℝ → Fin 3 → ℝ) (v' : Fin 4 → Fin 3 → ℝ) (t₀ : ℝ)
    (hv : ∀ i μ, HasDerivAt (fun t => v i t μ) (v' i μ) t₀)
    (hV : 0 < tetSignedVol6 (fun i => v i t₀)) (i j : Fin 4) (hij : i ≠ j) :
    DifferentiableAt ℝ (fun t => tetDihedral (fun k => v k t) i j) t₀ := by
  let v0 : Fin 4 → Fin 3 → ℝ := fun k => v k t₀
  have hgeom := tet_geometry_of_vol_pos v0 hV
  have hvd : ∀ a μ, DifferentiableAt ℝ (fun t => v a t μ) t₀ := fun a μ => (hv a μ).differentiableAt
  have hN_diff : ∀ a μ, DifferentiableAt ℝ (fun t => tetRawNormal (fun k => v k t) a μ) t₀ := by
    intro a μ
    fin_cases a <;> fin_cases μ <;> simp [tetRawNormal, cross3] <;> fun_prop (disch := assumption)
  have hnorm_diff : ∀ a, DifferentiableAt ℝ (fun t => norm3 (tetRawNormal (fun k => v k t) a)) t₀ := by
    intro a
    have hsq_pos : 0 < dotProduct (tetRawNormal v0 a) (tetRawNormal v0 a) := by
      rw [← norm3_sq]; exact sq_pos_of_pos (hgeom.1 a).1
    have hsq_diff : DifferentiableAt ℝ (fun t => dotProduct (tetRawNormal (fun k => v k t) a)
        (tetRawNormal (fun k => v k t) a)) t₀ := by
      simp only [dotProduct, Fin.sum_univ_three]
      exact (((hN_diff a 0).mul (hN_diff a 0)).add ((hN_diff a 1).mul (hN_diff a 1))).add
        ((hN_diff a 2).mul (hN_diff a 2))
    exact hsq_diff.sqrt (ne_of_gt hsq_pos)
  have hn_diff : ∀ a μ, DifferentiableAt ℝ (fun t => tetUnitNormal (fun k => v k t) a μ) t₀ := by
    intro a μ
    simp only [tetUnitNormal, Pi.smul_apply, smul_eq_mul]
    exact ((hnorm_diff a).inv (ne_of_gt (hgeom.1 a).1)).mul (hN_diff a μ)
  have hdot_diff : DifferentiableAt ℝ
      (fun t => -dotProduct (tetUnitNormal (fun k => v k t) i) (tetUnitNormal (fun k => v k t) j)) t₀ := by
    simp only [dotProduct, Fin.sum_univ_three]
    exact ((((hn_diff i 0).mul (hn_diff j 0)).add ((hn_diff i 1).mul (hn_diff j 1))).add
      ((hn_diff i 2).mul (hn_diff j 2))).neg
  have habs : |-dotProduct (tetUnitNormal v0 i) (tetUnitNormal v0 j)| < 1 := by
    simpa using (hgeom.2 i j hij).2.2.2.1
  have hne1 : -dotProduct (tetUnitNormal v0 i) (tetUnitNormal v0 j) ≠ -1 := by
    linarith [(abs_lt.mp habs).1]
  have hne2 : -dotProduct (tetUnitNormal v0 i) (tetUnitNormal v0 j) ≠ 1 := by
    linarith [(abs_lt.mp habs).2]
  exact ((Real.hasDerivAt_arccos hne1 hne2).comp t₀ hdot_diff.hasDerivAt).differentiableAt

/-- **First-Principles 3D Euclidean Tetrahedron Schläfli Differential Identity:**
For ANY differentiable 1-parameter deformation `v : Fin 4 → ℝ → (Fin 3 → ℝ)` of a positively
oriented 3D Euclidean tetrahedron (`tetSignedVol6 (fun i => v i t₀) > 0`), the edge-length-weighted
sum of dihedral-angle derivatives vanishes identically:
`d/dt (∑_{e=0}^5 ℓ_e(t₀) · θ_e(t))|_{t=t₀} = 0`! -/
theorem tetrahedron_schlafli_identity
    (v : Fin 4 → ℝ → Fin 3 → ℝ) (v' : Fin 4 → Fin 3 → ℝ) (t₀ : ℝ)
    (hv : ∀ i μ, HasDerivAt (fun t => v i t μ) (v' i μ) t₀)
    (hV : 0 < tetSignedVol6 (fun i => v i t₀)) :
    HasDerivAt
      (fun t : ℝ => ∑ e : Fin 6,
        tetEdgeLen (fun i => v i t₀) (tetPair e).1 (tetPair e).2 *
        tetDihedral (fun i => v i t) (tetPair e).1 (tetPair e).2)
      0 t₀ := by
  let v0 : Fin 4 → Fin 3 → ℝ := fun i => v i t₀
  have hgeom := tet_geometry_of_vol_pos v0 hV
  -- Step 1: Differentiability of `tetUnitNormal (v · t) i μ` at `t₀`:
  have hN_diff : ∀ i μ, DifferentiableAt ℝ (fun t => tetRawNormal (fun k => v k t) i μ) t₀ := by
    have hvd : ∀ i μ, DifferentiableAt ℝ (fun t => v i t μ) t₀ := fun i μ => (hv i μ).differentiableAt
    intro i μ
    fin_cases i <;> fin_cases μ <;> simp [tetRawNormal, cross3] <;> fun_prop (disch := assumption)
  have hnorm_diff : ∀ i, DifferentiableAt ℝ (fun t => norm3 (tetRawNormal (fun k => v k t) i)) t₀ := by
    intro i
    have hsq_pos : 0 < dotProduct (tetRawNormal v0 i) (tetRawNormal v0 i) := by
      have hp := (hgeom.1 i).1
      rw [← norm3_sq]; exact sq_pos_of_pos hp
    have hsq_diff : DifferentiableAt ℝ (fun t => dotProduct (tetRawNormal (fun k => v k t) i)
        (tetRawNormal (fun k => v k t) i)) t₀ := by
      simp only [dotProduct, Fin.sum_univ_three]
      exact (((hN_diff i 0).mul (hN_diff i 0)).add ((hN_diff i 1).mul (hN_diff i 1))).add
        ((hN_diff i 2).mul (hN_diff i 2))
    exact hsq_diff.sqrt (ne_of_gt hsq_pos)
  have hn_diff : ∀ i μ, DifferentiableAt ℝ (fun t => tetUnitNormal (fun k => v k t) i μ) t₀ := by
    intro i μ
    have hne : norm3 (tetRawNormal v0 i) ≠ 0 := ne_of_gt (hgeom.1 i).1
    simp only [tetUnitNormal, Pi.smul_apply, smul_eq_mul]
    exact ((hnorm_diff i).inv hne).mul (hN_diff i μ)
  let n' : Fin 4 → Fin 3 → ℝ := fun i μ => deriv (fun t => tetUnitNormal (fun k => v k t) i μ) t₀
  have hn_deriv : ∀ i μ, HasDerivAt (fun t => tetUnitNormal (fun k => v k t) i μ) (n' i μ) t₀ :=
    fun i μ => (hn_diff i μ).hasDerivAt
  -- Step 2: Orthogonality `n'_i · n_i = 0` by differentiating `‖n_i(t)‖² = 1` near `t₀`:
  have hn_orth : ∀ i : Fin 4, dotProduct (n' i) (tetUnitNormal v0 i) = 0 := by
    intro i
    have hN_cont : ContinuousAt (fun t => dotProduct (tetRawNormal (fun k => v k t) i)
        (tetRawNormal (fun k => v k t) i)) t₀ := by
      have hd : DifferentiableAt ℝ (fun t => dotProduct (tetRawNormal (fun k => v k t) i)
          (tetRawNormal (fun k => v k t) i)) t₀ := by
        simp only [dotProduct, Fin.sum_univ_three]
        exact (((hN_diff i 0).mul (hN_diff i 0)).add ((hN_diff i 1).mul (hN_diff i 1))).add
          ((hN_diff i 2).mul (hN_diff i 2))
      exact hd.continuousAt
    have hsq_pos : 0 < dotProduct (tetRawNormal v0 i) (tetRawNormal v0 i) := by
      rw [← norm3_sq]; exact sq_pos_of_pos (hgeom.1 i).1
    have hev : ∀ᶠ t in nhds t₀,
        dotProduct (tetUnitNormal (fun k => v k t) i) (tetUnitNormal (fun k => v k t) i) = 1 := by
      filter_upwards [hN_cont.eventually (lt_mem_nhds hsq_pos)] with t ht
      have hnp : 0 < norm3 (tetRawNormal (fun k => v k t) i) := Real.sqrt_pos.mpr ht
      have hne : norm3 (tetRawNormal (fun k => v k t) i) ≠ 0 := ne_of_gt hnp
      rw [tetUnitNormal, smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul, ← norm3_sq]
      field_simp [hne]
    have hconst_d : HasDerivAt
        (fun t => dotProduct (tetUnitNormal (fun k => v k t) i) (tetUnitNormal (fun k => v k t) i)) 0 t₀ :=
      (hasDerivAt_const t₀ (1 : ℝ)).congr_of_eventuallyEq hev
    have hprod_d : HasDerivAt
        (fun t => dotProduct (tetUnitNormal (fun k => v k t) i) (tetUnitNormal (fun k => v k t) i))
        (2 * dotProduct (n' i) (tetUnitNormal v0 i)) t₀ := by
      have hs : (fun t => dotProduct (tetUnitNormal (fun k => v k t) i) (tetUnitNormal (fun k => v k t) i)) =
          fun t => ∑ μ : Fin 3, tetUnitNormal (fun k => v k t) i μ * tetUnitNormal (fun k => v k t) i μ := by
        ext t; rfl
      rw [hs]
      have hd := HasDerivAt.sum (u := (Finset.univ : Finset (Fin 3))) fun μ _ =>
        (hn_deriv i μ).mul (hn_deriv i μ)
      convert hd using 1
      simp [dotProduct, Fin.sum_univ_three]; ring
    have heq := hprod_d.unique hconst_d
    linarith
  -- Step 3: Exact derivative of `ℓ_{ij} · θ_{ij}(t)` at `t₀`:
  have hdih_deriv : ∀ i j : Fin 4, i ≠ j →
      HasDerivAt (fun t => tetEdgeLen v0 i j * tetDihedral (fun k => v k t) i j)
        (dotProduct (n' i) (cross3 (tetEdge v0 i j) (tetUnitNormal v0 i)) +
         dotProduct (n' j) (cross3 (tetEdge v0 j i) (tetUnitNormal v0 j))) t₀ := by
    intro i j hij
    have hg := hgeom.2 i j hij
    have hgj := hgeom.2 j i hij.symm
    have hdot_d : HasDerivAt
        (fun t => -dotProduct (tetUnitNormal (fun k => v k t) i) (tetUnitNormal (fun k => v k t) j))
        (-(dotProduct (n' i) (tetUnitNormal v0 j) + dotProduct (tetUnitNormal v0 i) (n' j))) t₀ := by
      have hd := (HasDerivAt.sum (u := (Finset.univ : Finset (Fin 3))) fun μ _ =>
        (hn_deriv i μ).mul (hn_deriv j μ)).neg
      convert hd using 1
      simp [dotProduct, Fin.sum_univ_three]; ring
    have habs : |-dotProduct (tetUnitNormal v0 i) (tetUnitNormal v0 j)| < 1 := by
      simpa using hg.2.2.2.1
    have hne1 : -dotProduct (tetUnitNormal v0 i) (tetUnitNormal v0 j) ≠ -1 := by
      linarith [(abs_lt.mp habs).1]
    have hne2 : -dotProduct (tetUnitNormal v0 i) (tetUnitNormal v0 j) ≠ 1 := by
      linarith [(abs_lt.mp habs).2]
    have harc := (Real.hasDerivAt_arccos hne1 hne2).comp t₀ hdot_d
    have hmul := harc.const_mul (tetEdgeLen v0 i j)
    convert hmul using 1
    have hsin_eq : Real.sqrt (1 - (-dotProduct (tetUnitNormal v0 i) (tetUnitNormal v0 j)) ^ 2) =
        Real.sin (tetDihedral v0 i j) := by
      rw [tetDihedral, Real.sin_arccos]
    have hsin_ne : Real.sin (tetDihedral v0 i j) ≠ 0 := ne_of_gt hg.2.2.2.2.2.1
    -- Project `n'_i · n_j` and `n'_j · n_i` using `n'_i · n_i = 0` and the in-plane normal identity:
    have hproj_i : tetEdgeLen v0 i j * dotProduct (n' i) (tetUnitNormal v0 j) =
        Real.sin (tetDihedral v0 i j) * dotProduct (n' i) (cross3 (tetEdge v0 i j) (tetUnitNormal v0 i)) := by
      have h1 : dotProduct (n' i) (tetEdgeLen v0 i j •
          (tetUnitNormal v0 j - dotProduct (tetUnitNormal v0 i) (tetUnitNormal v0 j) • tetUnitNormal v0 i)) =
          dotProduct (n' i) (Real.sin (tetDihedral v0 i j) • cross3 (tetEdge v0 i j) (tetUnitNormal v0 i)) :=
        congrArg (dotProduct (n' i)) hg.2.2.2.2.2.2
      rw [dotProduct_smul, dotProduct_sub, dotProduct_smul, dotProduct_smul, hn_orth i] at h1
      simpa [smul_eq_mul] using h1
    have hproj_j : tetEdgeLen v0 i j * dotProduct (tetUnitNormal v0 i) (n' j) =
        Real.sin (tetDihedral v0 i j) * dotProduct (n' j) (cross3 (tetEdge v0 j i) (tetUnitNormal v0 j)) := by
      have h1 : dotProduct (n' j) (tetEdgeLen v0 j i •
          (tetUnitNormal v0 i - dotProduct (tetUnitNormal v0 j) (tetUnitNormal v0 i) • tetUnitNormal v0 j)) =
          dotProduct (n' j) (Real.sin (tetDihedral v0 j i) • cross3 (tetEdge v0 j i) (tetUnitNormal v0 j)) :=
        congrArg (dotProduct (n' j)) hgj.2.2.2.2.2.2
      rw [dotProduct_smul, dotProduct_sub, dotProduct_smul, dotProduct_smul, hn_orth j] at h1
      rw [hg.2.1, hg.2.2.1, dotProduct_comm (tetUnitNormal v0 i) (n' j)]
      simpa [smul_eq_mul] using h1
    rw [hsin_eq]
    field_simp [hsin_ne]
    linarith
  -- Step 4: Sum over all 6 edges and regroup by the 4 faces (`∑_j e_{ij} = 0 ⇒ ∑_j (e_{ij} × n_i) = 0`)!
  have hsum := HasDerivAt.sum (u := (Finset.univ : Finset (Fin 6))) fun e _ =>
    hdih_deriv (tetPair e).1 (tetPair e).2 (by fin_cases e <;> decide)
  convert hsum using 1
  have hface_zero : ∀ i : Fin 4,
      (∑ j : Fin 4, dotProduct (n' i) (cross3 (tetEdge v0 i j) (tetUnitNormal v0 i))) = 0 := by
    intro i
    have hclosed := (tet_exact_vector_identities v0).2.1 i
    have h0 : ∑ j : Fin 4, tetEdge v0 i j 0 = 0 := by
      simpa using congrFun hclosed 0
    have h1 : ∑ j : Fin 4, tetEdge v0 i j 1 = 0 := by
      simpa using congrFun hclosed 1
    have h2 : ∑ j : Fin 4, tetEdge v0 i j 2 = 0 := by
      simpa using congrFun hclosed 2
    simp only [Fin.sum_univ_four] at h0 h1 h2 ⊢
    simp [dotProduct, cross3, Fin.sum_univ_three]
    linear_combination
      (tetUnitNormal v0 i 1 * n' i 2 - tetUnitNormal v0 i 2 * n' i 1) * h0 +
      (tetUnitNormal v0 i 2 * n' i 0 - tetUnitNormal v0 i 0 * n' i 2) * h1 +
      (tetUnitNormal v0 i 0 * n' i 1 - tetUnitNormal v0 i 1 * n' i 0) * h2
  have htot := hface_zero 0
  have htot1 := hface_zero 1
  have htot2 := hface_zero 2
  have htot3 := hface_zero 3
  have hdiag0 : ∀ i : Fin 4,
      dotProduct (n' i) (cross3 (tetEdge v0 i i) (tetUnitNormal v0 i)) = 0 := by
    intro i; fin_cases i <;> simp [tetEdge, cross3, dotProduct, Fin.sum_univ_three]
  simp only [Fin.sum_univ_four, hdiag0] at htot htot1 htot2 htot3
  simp only [Fin.sum_univ_six, tetPair, Foundation.Rung2.DiamondEmergentMetric.diamondFccPair]
  linarith

/-- Non-vacuity witness: unit right-corner tetrahedron `v₀ = 0, v₁ = e₁, v₂ = e₂, v₃ = e₃` and its
nontrivial 1-parameter height deformation `v₃(t) = (0, 0, t)` at `t₀ = 1`.
Certifies `tetSignedVol6 = 1`, exact interior dihedral angles (`π/2` on orthogonal edges,
`arccos(1/√3)` on hypotenuse edges — distinguishing interior angles `θ` from exterior `π - θ`),
strictly nonzero individual dihedral derivative `θ'_{01}(1) = -1/(3√2) ≠ 0`, and exact Schläfli
cancellation `d/dt (∑ ℓ_e(1) θ_e(t))|_{t=1} = 0`. -/
def unitCornerTet : Fin 4 → Fin 3 → ℝ
  | 0 => ![0, 0, 0]
  | 1 => ![1, 0, 0]
  | 2 => ![0, 1, 0]
  | 3 => ![0, 0, 1]

def unitCornerTetDeform : Fin 4 → ℝ → Fin 3 → ℝ
  | 0, _ => ![0, 0, 0]
  | 1, _ => ![1, 0, 0]
  | 2, _ => ![0, 1, 0]
  | 3, t => ![0, 0, t]

lemma unitCornerTet_dihedrals_and_nontrivial_deform :
    tetSignedVol6 unitCornerTet = 1 ∧
    tetDihedral unitCornerTet 1 2 = Real.pi / 2 ∧
    tetDihedral unitCornerTet 0 1 = Real.arccos (1 / Real.sqrt 3) ∧
    HasDerivAt (fun t => tetDihedral (fun k => unitCornerTetDeform k t) 0 1)
      (-1 / (3 * Real.sqrt 2)) 1 ∧
    (-1 / (3 * Real.sqrt 2) : ℝ) ≠ 0 ∧
    HasDerivAt
      (fun t : ℝ => ∑ e : Fin 6,
        tetEdgeLen unitCornerTet (tetPair e).1 (tetPair e).2 *
        tetDihedral (fun k => unitCornerTetDeform k t) (tetPair e).1 (tetPair e).2)
      0 1 := by
  have hvol : tetSignedVol6 unitCornerTet = 1 := by
    simp [tetSignedVol6, unitCornerTet, cross3, dotProduct, Fin.sum_univ_three]
  have hd12 : tetDihedral unitCornerTet 1 2 = Real.pi / 2 := by
    have hdot : -dotProduct (tetUnitNormal unitCornerTet 1) (tetUnitNormal unitCornerTet 2) = 0 := by
      simp [tetUnitNormal, tetRawNormal, unitCornerTet, cross3, dotProduct, Fin.sum_univ_three]
    rw [tetDihedral, hdot, Real.arccos_zero]
  have hd01 : tetDihedral unitCornerTet 0 1 = Real.arccos (1 / Real.sqrt 3) := by
    have hdot : -dotProduct (tetUnitNormal unitCornerTet 0) (tetUnitNormal unitCornerTet 1) =
        1 / Real.sqrt 3 := by
      have h3 : (1 : ℝ) + 1 + 1 = 3 := by norm_num
      simp [tetUnitNormal, tetRawNormal, unitCornerTet, norm3, cross3, dotProduct,
        Fin.sum_univ_three, h3]
    rw [tetDihedral, hdot]
  have hderiv01 : HasDerivAt (fun t => tetDihedral (fun k => unitCornerTetDeform k t) 0 1)
      (-1 / (3 * Real.sqrt 2)) 1 := by
    have hev : (fun t => tetDihedral (fun k => unitCornerTetDeform k t) 0 1) =ᶠ[nhds (1 : ℝ)]
        (fun t => Real.arccos (t / Real.sqrt (2 * t ^ 2 + 1))) := by
      filter_upwards [Ioi_mem_nhds (by norm_num : (0 : ℝ) < 1)] with t ht
      rw [Set.mem_Ioi] at ht
      have hne : t ≠ 0 := ne_of_gt ht
      have hN0 : tetRawNormal (fun k => unitCornerTetDeform k t) 0 = ![t, t, 1] := by
        ext μ; fin_cases μ <;> simp [tetRawNormal, unitCornerTetDeform, cross3]
      have hN1 : tetRawNormal (fun k => unitCornerTetDeform k t) 1 = ![-t, 0, 0] := by
        ext μ; fin_cases μ <;> simp [tetRawNormal, unitCornerTetDeform, cross3]
      have hn0 : norm3 (tetRawNormal (fun k => unitCornerTetDeform k t) 0) =
          Real.sqrt (2 * t ^ 2 + 1) := by
        rw [hN0, norm3]; congr 1
        simp [dotProduct, Fin.sum_univ_three]; ring
      have hn1 : norm3 (tetRawNormal (fun k => unitCornerTetDeform k t) 1) = t := by
        rw [hN1, norm3]
        have hsq : dotProduct ![-t, 0, 0] ![-t, 0, 0] = t ^ 2 := by
          simp [dotProduct, Fin.sum_univ_three]; ring
        rw [hsq, Real.sqrt_sq (le_of_lt ht)]
      rw [tetDihedral]; congr 1
      rw [tetUnitNormal, tetUnitNormal, hn0, hn1, hN0, hN1]
      simp [dotProduct, Fin.sum_univ_three]
      field_simp [hne]
    have hinner : HasDerivAt (fun t : ℝ => 2 * t ^ 2 + 1) 4 1 := by
      have h1 := ((hasDerivAt_pow 2 (1 : ℝ)).const_mul (2 : ℝ)).add_const (1 : ℝ)
      convert h1 using 1; norm_num
    have hsqrt : HasDerivAt (fun t : ℝ => Real.sqrt (2 * t ^ 2 + 1)) (2 / Real.sqrt 3) 1 := by
      have h1 := hinner.sqrt (by norm_num)
      convert h1 using 1
      rw [show (2 : ℝ) * 1 ^ 2 + 1 = 3 by norm_num]
      ring
    have hfrac : HasDerivAt (fun t : ℝ => t / Real.sqrt (2 * t ^ 2 + 1))
        (1 / (3 * Real.sqrt 3)) 1 := by
      have hne3 : Real.sqrt ((2 : ℝ) * 1 ^ 2 + 1) ≠ 0 := by positivity
      have h1 := (hasDerivAt_id (1 : ℝ)).div hsqrt hne3
      convert h1 using 1
      rw [show (2 : ℝ) * 1 ^ 2 + 1 = 3 by norm_num]
      dsimp only [id]
      have hsq3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
      have hs3 : Real.sqrt 3 ≠ 0 := by positivity
      field_simp [hs3]
      nlinarith [hsq3]
    have hval1 : (1 : ℝ) / Real.sqrt (2 * 1 ^ 2 + 1) = 1 / Real.sqrt 3 := by norm_num
    have hlt1 : 1 / Real.sqrt 3 < 1 := by
      rw [div_lt_one (by positivity)]
      calc (1 : ℝ) = Real.sqrt 1 := by simp
        _ < Real.sqrt 3 := Real.sqrt_lt_sqrt (by norm_num) (by norm_num)
    have hne_neg : (1 : ℝ) / Real.sqrt (2 * 1 ^ 2 + 1) ≠ -1 := by
      rw [hval1]
      have hpos : (0 : ℝ) < 1 / Real.sqrt 3 := by positivity
      linarith
    have hne_pos : (1 : ℝ) / Real.sqrt (2 * 1 ^ 2 + 1) ≠ 1 := by rw [hval1]; exact ne_of_lt hlt1
    have harc := (Real.hasDerivAt_arccos hne_neg hne_pos).comp (1 : ℝ) hfrac
    have harc' : HasDerivAt (fun t : ℝ => Real.arccos (t / Real.sqrt (2 * t ^ 2 + 1)))
        (-1 / (3 * Real.sqrt 2)) 1 := by
      convert harc using 1
      rw [hval1]
      have hsq3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
      have hsub : (1 : ℝ) - (1 / Real.sqrt 3) ^ 2 = 2 / 3 := by
        rw [div_pow, one_pow, hsq3]; norm_num
      rw [hsub]
      have hmul : Real.sqrt (2 / 3) * Real.sqrt 3 = Real.sqrt 2 := by
        rw [← Real.sqrt_mul (by norm_num)]; norm_num
      have hs23 : Real.sqrt (2 / 3) ≠ 0 := by positivity
      have hs3 : Real.sqrt 3 ≠ 0 := by positivity
      have hs2 : Real.sqrt 2 ≠ 0 := by positivity
      field_simp [hs23, hs3, hs2]
      linarith [hmul]
    exact harc'.congr_of_eventuallyEq hev
  have hne_deriv : (-1 / (3 * Real.sqrt 2) : ℝ) ≠ 0 := by
    have hs2 : (3 * Real.sqrt 2 : ℝ) ≠ 0 := by positivity
    exact div_ne_zero (by norm_num) hs2
  have hschlafli_def : HasDerivAt
      (fun t : ℝ => ∑ e : Fin 6,
        tetEdgeLen unitCornerTet (tetPair e).1 (tetPair e).2 *
        tetDihedral (fun k => unitCornerTetDeform k t) (tetPair e).1 (tetPair e).2)
      0 1 := by
    have hv_eq : (fun i => unitCornerTetDeform i 1) = unitCornerTet := by
      ext i μ; fin_cases i <;> fin_cases μ <;> simp [unitCornerTetDeform, unitCornerTet]
    have hV1 : 0 < tetSignedVol6 (fun i => unitCornerTetDeform i 1) := by
      rw [hv_eq, hvol]; norm_num
    let v' : Fin 4 → Fin 3 → ℝ := fun i => if i = 3 then ![0, 0, 1] else ![0, 0, 0]
    have hv : ∀ i μ, HasDerivAt (fun t => unitCornerTetDeform i t μ) (v' i μ) 1 := by
      intro i μ
      fin_cases i <;> fin_cases μ <;>
        simp [unitCornerTetDeform, v'] <;> first | exact hasDerivAt_const 1 _ | exact hasDerivAt_id 1
    simpa [hv_eq] using tetrahedron_schlafli_identity unitCornerTetDeform v' 1 hv hV1
  exact ⟨hvol, hd12, hd01, hderiv01, hne_deriv, hschlafli_def⟩

/-- **Exact Background-Free 3D Regge–Einstein Action Variation (Closed Interior Hinges):**
On ANY finite closed (boundaryless) 3D simplicial complex `(E, T)` where edge lengths `ℓ e t` have
derivatives `ℓ' e`, dihedral angles `θ τ e t` have derivatives `θ' τ e`, and every tetrahedron
`τ : T` satisfies the Schläfli identity `∑_e ℓ e t₀ * (inc τ e * θ' τ e) = 0`, the derivative of
the discrete 3D Regge–Einstein–Hilbert action `S_Regge(t) = ∑_e ℓ_e(t) · (2π - ∑_τ inc τ e · θ τ e t)`
cancels ALL curvature-variation terms `∑_e ℓ_e ε'_e` identically:
`d/dt S_Regge(t)|_{t=t₀} = ∑_e ℓ'_e · ε_e(t₀)`! -/
theorem regge_3d_action_variation {E T : Type*} [Fintype E] [Fintype T]
    (ℓ : E → ℝ → ℝ) (ℓ' : E → ℝ)
    (inc : T → E → ℝ) (θ : T → E → ℝ → ℝ) (θ' : T → E → ℝ) (t₀ : ℝ)
    (hℓ : ∀ e, HasDerivAt (ℓ e) (ℓ' e) t₀)
    (hθ : ∀ τ e, HasDerivAt (θ τ e) (θ' τ e) t₀)
    (hschlafli : ∀ τ : T, ∑ e : E, ℓ e t₀ * (inc τ e * θ' τ e) = 0) :
    let ε := fun e t => 2 * Real.pi - ∑ τ : T, inc τ e * θ τ e t
    HasDerivAt (fun t : ℝ => ∑ e : E, ℓ e t * ε e t)
      (∑ e : E, ℓ' e * ε e t₀) t₀ := by
  dsimp only
  have hε : ∀ e : E,
      HasDerivAt (fun t => 2 * Real.pi - ∑ τ : T, inc τ e * θ τ e t)
        (-(∑ τ : T, inc τ e * θ' τ e)) t₀ := by
    intro e
    have hs := HasDerivAt.sum (u := (Finset.univ : Finset T)) fun τ _ => (hθ τ e).const_mul (inc τ e)
    have hsub := (hasDerivAt_const t₀ (2 * Real.pi)).sub hs
    convert hsub using 1
    · ext t; simp [Finset.sum_apply]
    · ring
  have hsum := HasDerivAt.sum (u := (Finset.univ : Finset E)) fun e _ => (hℓ e).mul (hε e)
  convert hsum using 1
  · ext t; simp [Finset.sum_apply]
  have hcancel : (∑ e : E, ℓ e t₀ * (-(∑ τ : T, inc τ e * θ' τ e))) = 0 := by
    calc (∑ e : E, ℓ e t₀ * (-(∑ τ : T, inc τ e * θ' τ e)))
        = -(∑ e : E, ∑ τ : T, ℓ e t₀ * (inc τ e * θ' τ e)) := by
            rw [← Finset.sum_neg_distrib]
            refine Finset.sum_congr rfl fun e _ => ?_
            rw [mul_neg, Finset.mul_sum]
      _ = -(∑ τ : T, ∑ e : E, ℓ e t₀ * (inc τ e * θ' τ e)) := by rw [Finset.sum_comm]
      _ = 0 := by simp [hschlafli]
  rw [Finset.sum_add_distrib, hcancel, add_zero]

/-- **Direct Coordinate-to-Regge Bridge Theorem:**
Instantiates `regge_3d_action_variation` directly from bare 3D vertex coordinates `pos : V → ℝ → Fin 3 → ℝ`
on ANY finite closed 3D simplicial complex `(V, E, T)` with positively oriented tetrahedra (`tetSignedVol6 > 0`)
and injective local-to-global edge incidence `tetEdgeOf : T → Fin 6 ↪ E`, invoking
`tetrahedron_schlafli_identity` on each tetrahedron `τ : T` to eliminate all `∑_e ℓ_e ε'_e` terms! -/
theorem regge_3d_action_variation_from_vertex_coords
    {V E T : Type*} [Fintype E] [Fintype T] [DecidableEq E]
    (pos : V → ℝ → Fin 3 → ℝ) (pos' : V → Fin 3 → ℝ) (t₀ : ℝ)
    (hpos : ∀ a μ, HasDerivAt (fun t => pos a t μ) (pos' a μ) t₀)
    (edgeVerts : E → V × V)
    (hEdgePos : ∀ e : E, 0 < norm3 (pos (edgeVerts e).2 t₀ - pos (edgeVerts e).1 t₀))
    (tetVerts : T → Fin 4 → V)
    (hTetVol : ∀ τ : T, 0 < tetSignedVol6 (fun i => pos (tetVerts τ i) t₀))
    (tetEdgeOf : T → Fin 6 ↪ E)
    (hEdgeCompat : ∀ (τ : T) (k : Fin 6),
      norm3 (pos (edgeVerts (tetEdgeOf τ k)).2 t₀ - pos (edgeVerts (tetEdgeOf τ k)).1 t₀) =
        tetEdgeLen (fun i => pos (tetVerts τ i) t₀) (tetPair k).1 (tetPair k).2) :
    let ℓ := fun e t => norm3 (pos (edgeVerts e).2 t - pos (edgeVerts e).1 t)
    let ℓ' := fun e => deriv (ℓ e) t₀
    let inc := fun τ e => if ∃ k : Fin 6, tetEdgeOf τ k = e then (1 : ℝ) else 0
    let θ := fun τ e t => ∑ k : Fin 6,
      if tetEdgeOf τ k = e then
        tetDihedral (fun i => pos (tetVerts τ i) t) (tetPair k).1 (tetPair k).2
      else 0
    let ε := fun e t => 2 * Real.pi - ∑ τ : T, inc τ e * θ τ e t
    HasDerivAt (fun t : ℝ => ∑ e : E, ℓ e t * ε e t) (∑ e : E, ℓ' e * ε e t₀) t₀ := by
  dsimp only
  let ℓ : E → ℝ → ℝ := fun e t => norm3 (pos (edgeVerts e).2 t - pos (edgeVerts e).1 t)
  let inc : T → E → ℝ := fun τ e => if ∃ k : Fin 6, tetEdgeOf τ k = e then 1 else 0
  let θ : T → E → ℝ → ℝ := fun τ e t => ∑ k : Fin 6,
    if tetEdgeOf τ k = e then
      tetDihedral (fun i => pos (tetVerts τ i) t) (tetPair k).1 (tetPair k).2
    else 0
  have hℓ : ∀ e : E, HasDerivAt (ℓ e) (deriv (ℓ e) t₀) t₀ := by
    intro e
    have hd_coord : ∀ μ : Fin 3, DifferentiableAt ℝ
        (fun t => (pos (edgeVerts e).2 t - pos (edgeVerts e).1 t) μ) t₀ := fun μ =>
      ((hpos (edgeVerts e).2 μ).differentiableAt).sub ((hpos (edgeVerts e).1 μ).differentiableAt)
    have hsq_pos : 0 < dotProduct (pos (edgeVerts e).2 t₀ - pos (edgeVerts e).1 t₀)
        (pos (edgeVerts e).2 t₀ - pos (edgeVerts e).1 t₀) := by
      rw [← norm3_sq]; exact sq_pos_of_pos (hEdgePos e)
    have hsq_diff : DifferentiableAt ℝ (fun t =>
        dotProduct (pos (edgeVerts e).2 t - pos (edgeVerts e).1 t)
          (pos (edgeVerts e).2 t - pos (edgeVerts e).1 t)) t₀ := by
      simp only [dotProduct, Fin.sum_univ_three]
      exact (((hd_coord 0).mul (hd_coord 0)).add ((hd_coord 1).mul (hd_coord 1))).add
        ((hd_coord 2).mul (hd_coord 2))
    exact (hsq_diff.sqrt (ne_of_gt hsq_pos)).hasDerivAt
  have hdih_diff : ∀ (τ : T) (k : Fin 6), DifferentiableAt ℝ
      (fun t => tetDihedral (fun i => pos (tetVerts τ i) t) (tetPair k).1 (tetPair k).2) t₀ := by
    intro τ k
    exact differentiableAt_tetDihedral (fun i => pos (tetVerts τ i)) (fun i => pos' (tetVerts τ i)) t₀
      (fun i μ => hpos (tetVerts τ i) μ) (hTetVol τ) (tetPair k).1 (tetPair k).2
      (by fin_cases k <;> decide)
  have hθ : ∀ (τ : T) (e : E), HasDerivAt (θ τ e) (deriv (θ τ e) t₀) t₀ := by
    intro τ e
    have hdiff : DifferentiableAt ℝ (θ τ e) t₀ := by
      change DifferentiableAt ℝ (fun t => ∑ k ∈ (Finset.univ : Finset (Fin 6)),
        if tetEdgeOf τ k = e then
          tetDihedral (fun i => pos (tetVerts τ i) t) (tetPair k).1 (tetPair k).2
        else 0) t₀
      refine DifferentiableAt.fun_sum fun k _ => ?_
      by_cases hke : tetEdgeOf τ k = e
      · simp only [hke, ↓reduceIte]; exact hdih_diff τ k
      · simp only [hke, ↓reduceIte]; exact differentiableAt_const 0
    exact hdiff.hasDerivAt
  have hschlafli : ∀ τ : T, ∑ e : E, ℓ e t₀ * (inc τ e * deriv (θ τ e) t₀) = 0 := by
    intro τ
    have hθ_at : ∀ k : Fin 6, θ τ (tetEdgeOf τ k) =
        fun t => tetDihedral (fun i => pos (tetVerts τ i) t) (tetPair k).1 (tetPair k).2 := by
      intro k
      ext t
      simp only [θ, (tetEdgeOf τ).injective.eq_iff]
      simp
    have hsum_eq : (∑ e : E, ℓ e t₀ * (inc τ e * deriv (θ τ e) t₀)) =
        ∑ k : Fin 6, tetEdgeLen (fun i => pos (tetVerts τ i) t₀) (tetPair k).1 (tetPair k).2 *
          deriv (fun t => tetDihedral (fun i => pos (tetVerts τ i) t) (tetPair k).1 (tetPair k).2) t₀ := by
      have hsupp : ∀ e : E, e ∉ Finset.image (tetEdgeOf τ) Finset.univ →
          ℓ e t₀ * (inc τ e * deriv (θ τ e) t₀) = 0 := by
        intro e he
        have hno : ¬ ∃ k : Fin 6, tetEdgeOf τ k = e := by
          intro ⟨k, hk⟩
          exact he (Finset.mem_image.mpr ⟨k, Finset.mem_univ k, hk⟩)
        simp [inc, hno]
      rw [← Finset.sum_subset (Finset.subset_univ (Finset.image (tetEdgeOf τ) Finset.univ))
        (fun e _ he => hsupp e he)]
      rw [Finset.sum_image (fun a _ b _ hab => (tetEdgeOf τ).injective hab)]
      refine Finset.sum_congr rfl fun k _ => ?_
      have hmem : ∃ k' : Fin 6, tetEdgeOf τ k' = tetEdgeOf τ k := ⟨k, rfl⟩
      simp only [inc, hmem, ↓reduceIte, one_mul, hθ_at k, ℓ, hEdgeCompat τ k]
    rw [hsum_eq]
    have hd_sum : HasDerivAt
        (fun t : ℝ => ∑ k : Fin 6,
          tetEdgeLen (fun i => pos (tetVerts τ i) t₀) (tetPair k).1 (tetPair k).2 *
          tetDihedral (fun i => pos (tetVerts τ i) t) (tetPair k).1 (tetPair k).2)
        (∑ k : Fin 6, tetEdgeLen (fun i => pos (tetVerts τ i) t₀) (tetPair k).1 (tetPair k).2 *
          deriv (fun t => tetDihedral (fun i => pos (tetVerts τ i) t) (tetPair k).1 (tetPair k).2) t₀) t₀ := by
      have hs := HasDerivAt.sum (u := (Finset.univ : Finset (Fin 6))) fun k _ =>
        (hdih_diff τ k).hasDerivAt.const_mul
          (tetEdgeLen (fun i => pos (tetVerts τ i) t₀) (tetPair k).1 (tetPair k).2)
      exact hs
    have hd_zero := tetrahedron_schlafli_identity (fun i => pos (tetVerts τ i))
      (fun i => pos' (tetVerts τ i)) t₀ (fun i μ => hpos (tetVerts τ i) μ) (hTetVol τ)
    exact hd_sum.unique hd_zero
  exact regge_3d_action_variation ℓ (fun e => deriv (ℓ e) t₀) inc θ (fun τ e => deriv (θ τ e) t₀)
    t₀ hℓ hθ hschlafli

/-- **Master Packaged Theorem 2 (Module 38 — 2D Discrete Gauss–Bonnet, First-Principles 3D
Tetrahedron Schläfli Identity & Direct Coordinate-to-Regge–Einstein Variation):** -/
theorem discrete_gauss_bonnet_tetrahedron_schlafli_and_regge_variation :
    -- (2a) Exact 2D discrete Gauss–Bonnet, topological invariance & S² witness
    ((∀ (V F : Type) [Fintype V] [Fintype F] [DecidableEq V] (E : ℕ),
        3 * Fintype.card F = 2 * E →
        ∀ (cornerVert : F → Fin 3 → V) (ang : F → Fin 3 → ℝ),
          (∀ f : F, ∑ c : Fin 3, ang f c = Real.pi) →
          (∑ v : V, deficit2D cornerVert ang v) =
            2 * Real.pi * ((Fintype.card V : ℝ) - (E : ℝ) + (Fintype.card F : ℝ))) ∧
     (∀ (V F : Type) [Fintype V] [Fintype F] [DecidableEq V] (E : ℕ),
        3 * Fintype.card F = 2 * E →
        ∀ (cornerVert : F → Fin 3 → V) (ang : ℝ → F → Fin 3 → ℝ) (t₀ : ℝ),
          (∀ t f, ∑ c : Fin 3, ang t f c = Real.pi) →
          HasDerivAt (fun t => ∑ v : V, deficit2D cornerVert (ang t) v) 0 t₀) ∧
     ((∑ v : Fin 4, deficit2D tetSurfCornerVert (fun _ _ => Real.pi / 3) v) = 4 * Real.pi ∧
      (∀ f : Fin 4, Function.Injective (tetSurfCornerVert f)))) ∧
    -- (2b) First-principles 3D tetrahedron Schläfli identity, nontrivial witness & Regge bridges
    ((∀ (v : Fin 4 → ℝ → Fin 3 → ℝ) (v' : Fin 4 → Fin 3 → ℝ) (t₀ : ℝ),
        (∀ i μ, HasDerivAt (fun t => v i t μ) (v' i μ) t₀) →
        0 < tetSignedVol6 (fun i => v i t₀) →
        HasDerivAt
          (fun t : ℝ => ∑ e : Fin 6,
            tetEdgeLen (fun i => v i t₀) (tetPair e).1 (tetPair e).2 *
            tetDihedral (fun i => v i t) (tetPair e).1 (tetPair e).2)
          0 t₀) ∧
     (tetSignedVol6 unitCornerTet = 1 ∧
      tetDihedral unitCornerTet 1 2 = Real.pi / 2 ∧
      tetDihedral unitCornerTet 0 1 = Real.arccos (1 / Real.sqrt 3) ∧
      HasDerivAt (fun t => tetDihedral (fun k => unitCornerTetDeform k t) 0 1)
        (-1 / (3 * Real.sqrt 2)) 1 ∧
      (-1 / (3 * Real.sqrt 2) : ℝ) ≠ 0 ∧
      HasDerivAt
        (fun t : ℝ => ∑ e : Fin 6,
          tetEdgeLen unitCornerTet (tetPair e).1 (tetPair e).2 *
          tetDihedral (fun k => unitCornerTetDeform k t) (tetPair e).1 (tetPair e).2)
        0 1) ∧
     (∀ (E T : Type) [Fintype E] [Fintype T]
        (ℓ : E → ℝ → ℝ) (ℓ' : E → ℝ) (inc : T → E → ℝ) (θ : T → E → ℝ → ℝ) (θ' : T → E → ℝ) (t₀ : ℝ),
        (∀ e, HasDerivAt (ℓ e) (ℓ' e) t₀) →
        (∀ τ e, HasDerivAt (θ τ e) (θ' τ e) t₀) →
        (∀ τ : T, ∑ e : E, ℓ e t₀ * (inc τ e * θ' τ e) = 0) →
        let ε := fun e t => 2 * Real.pi - ∑ τ : T, inc τ e * θ τ e t
        HasDerivAt (fun t : ℝ => ∑ e : E, ℓ e t * ε e t) (∑ e : E, ℓ' e * ε e t₀) t₀) ∧
     (∀ (V E T : Type) [Fintype E] [Fintype T] [DecidableEq E]
        (pos : V → ℝ → Fin 3 → ℝ) (pos' : V → Fin 3 → ℝ) (t₀ : ℝ),
        (∀ a μ, HasDerivAt (fun t => pos a t μ) (pos' a μ) t₀) →
        ∀ (edgeVerts : E → V × V),
          (∀ e : E, 0 < norm3 (pos (edgeVerts e).2 t₀ - pos (edgeVerts e).1 t₀)) →
        ∀ (tetVerts : T → Fin 4 → V),
          (∀ τ : T, 0 < tetSignedVol6 (fun i => pos (tetVerts τ i) t₀)) →
        ∀ (tetEdgeOf : T → Fin 6 ↪ E),
          (∀ (τ : T) (k : Fin 6),
            norm3 (pos (edgeVerts (tetEdgeOf τ k)).2 t₀ - pos (edgeVerts (tetEdgeOf τ k)).1 t₀) =
              tetEdgeLen (fun i => pos (tetVerts τ i) t₀) (tetPair k).1 (tetPair k).2) →
        let ℓ := fun e t => norm3 (pos (edgeVerts e).2 t - pos (edgeVerts e).1 t)
        let ℓ' := fun e => deriv (ℓ e) t₀
        let inc := fun τ e => if ∃ k : Fin 6, tetEdgeOf τ k = e then (1 : ℝ) else 0
        let θ := fun τ e t => ∑ k : Fin 6,
          if tetEdgeOf τ k = e then
            tetDihedral (fun i => pos (tetVerts τ i) t) (tetPair k).1 (tetPair k).2
          else 0
        let ε := fun e t => 2 * Real.pi - ∑ τ : T, inc τ e * θ τ e t
        HasDerivAt (fun t : ℝ => ∑ e : E, ℓ e t * ε e t) (∑ e : E, ℓ' e * ε e t₀) t₀)) := by
  refine ⟨⟨fun _ _ _ _ _ E hE cv ang hang => discrete_gauss_bonnet_2d E hE cv ang hang,
      ?_, tetSurf_gauss_bonnet_witness⟩,
    ⟨tetrahedron_schlafli_identity, unitCornerTet_dihedrals_and_nontrivial_deform,
      fun _ _ _ _ ℓ ℓ' inc θ θ' t₀ hℓ hθ hs => regge_3d_action_variation ℓ ℓ' inc θ θ' t₀ hℓ hθ hs,
      fun _ _ _ _ _ _ pos pos' t₀ hpos ev hEP tv hTV te hEC =>
        regge_3d_action_variation_from_vertex_coords pos pos' t₀ hpos ev hEP tv hTV te hEC⟩⟩
  intro V F _ _ _ E hE cv ang t₀ hang
  have hconst : (fun t : ℝ => ∑ v : V, deficit2D cv (ang t) v) =
      fun _ => 2 * Real.pi * ((Fintype.card V : ℝ) - (E : ℝ) + (Fintype.card F : ℝ)) := by
    ext t; exact discrete_gauss_bonnet_2d E hE cv (ang t) (hang t)
  rw [hconst]
  exact hasDerivAt_const t₀ _

end DiscreteGaussBonnetAndReggeSchlafli

/-! ## Part 3: Full 6-Parameter Proper Orthochronous Lorentz Double Cover `SL(2, ℂ) →* SO⁺(1, 3)` -/

section SL2CLorentzDoubleCover

/-- Hermitian `2 × 2` Minkowski 4-vector representation `X(x) = x₀ I₂ + x₁ σ_x + x₂ σ_y + x₃ σ_z`,
built directly atop Module 36's `pauliVec`. -/
def herm4Vec (x : Fin 4 → ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  ((x 0 : ℝ) : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) + pauliVec ![x 1, x 2, x 3]

/-- Inverse coordinate extraction `Herm₂(ℂ) → ℝ⁴` recovering `x` from `herm4Vec x`. -/
def vec4OfHerm (H : Matrix (Fin 2) (Fin 2) ℂ) : Fin 4 → ℝ :=
  ![(H 0 0 + H 1 1).re / 2,
    (H 0 1 + H 1 0).re / 2,
    (H 1 0 - H 0 1).im / 2,
    (H 0 0 - H 1 1).re / 2]

lemma herm4Vec_eq_matrix (x : Fin 4 → ℝ) :
    herm4Vec x =
      !![((x 0 + x 3 : ℝ) : ℂ), ((x 1 : ℝ) : ℂ) - ((x 2 : ℝ) : ℂ) * Complex.I;
         ((x 1 : ℝ) : ℂ) + ((x 2 : ℝ) : ℂ) * Complex.I, ((x 0 - x 3 : ℝ) : ℂ)] := by
  rw [herm4Vec, pauliVec_eq_matrix]
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Complex.ofReal_add, Complex.ofReal_sub] <;> ring

lemma herm4Vec_properties (x : Fin 4 → ℝ) :
    (herm4Vec x)ᴴ = herm4Vec x ∧
    vec4OfHerm (herm4Vec x) = x ∧
    (herm4Vec x).det = ((-minkNormSq x : ℝ) : ℂ) := by
  refine ⟨?_, ?_, ?_⟩
  · rw [herm4Vec_eq_matrix]
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [Matrix.conjTranspose_apply, Complex.conj_ofReal, sub_eq_add_neg]
  · rw [herm4Vec_eq_matrix]
    ext μ
    fin_cases μ <;> simp [vec4OfHerm]
  · rw [herm4Vec_eq_matrix, Matrix.det_fin_two]
    apply Complex.ext <;> simp [minkNormSq, eta4, Fin.sum_univ_four] <;> ring

lemma herm4Vec_vec4OfHerm (H : Matrix (Fin 2) (Fin 2) ℂ) (hH : Hᴴ = H) :
    herm4Vec (vec4OfHerm H) = H := by
  have h00 : (H 0 0).im = 0 := by
    have := congrArg Complex.im (congrFun (congrFun hH 0) 0)
    simp [Matrix.conjTranspose_apply] at this; linarith
  have h11 : (H 1 1).im = 0 := by
    have := congrArg Complex.im (congrFun (congrFun hH 1) 1)
    simp [Matrix.conjTranspose_apply] at this; linarith
  have h01r : (H 1 0).re = (H 0 1).re := by
    have := congrArg Complex.re (congrFun (congrFun hH 0) 1)
    simpa [Matrix.conjTranspose_apply] using this
  have h01i : (H 1 0).im = -(H 0 1).im := by
    have := congrArg Complex.im (congrFun (congrFun hH 0) 1)
    simp [Matrix.conjTranspose_apply] at this; linarith
  rw [herm4Vec_eq_matrix]
  ext i j
  fin_cases i <;> fin_cases j <;> apply Complex.ext <;>
    simp [vec4OfHerm, h00, h11, h01r, h01i] <;> ring

/-- Spinor-adjoint `4 × 4` real matrix `L(A)` representing `H ↦ A H Aᴴ` on Minkowski `ℝ⁴`. -/
def sl2cToLorentzMat (A : Matrix (Fin 2) (Fin 2) ℂ) : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.of fun μ ν => vec4OfHerm (A * herm4Vec (Pi.single ν 1) * Aᴴ) μ

/-- Exact spinor-adjoint intertwining identity `A * herm4Vec x * Aᴴ = herm4Vec (L(A) *ᵥ x)`. -/
theorem sl2cToLorentzMat_action (A : Matrix (Fin 2) (Fin 2) ℂ) (x : Fin 4 → ℝ) :
    A * herm4Vec x * Aᴴ = herm4Vec (sl2cToLorentzMat A *ᵥ x) := by
  have hlin : herm4Vec x = ∑ ν : Fin 4, (x ν : ℂ) • herm4Vec (Pi.single ν 1) := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [herm4Vec_eq_matrix, Fin.sum_univ_four, Pi.single_apply] <;> ring
  have hH : (A * herm4Vec x * Aᴴ)ᴴ = A * herm4Vec x * Aᴴ := by
    simp [Matrix.conjTranspose_mul, (herm4Vec_properties x).1, Matrix.mul_assoc]
  rw [← herm4Vec_vec4OfHerm _ hH]
  congr 1
  ext μ
  have hvec : vec4OfHerm (A * herm4Vec x * Aᴴ) μ =
      ∑ ν : Fin 4, vec4OfHerm (A * herm4Vec (Pi.single ν 1) * Aᴴ) μ * x ν := by
    rw [hlin, Matrix.mul_sum, Matrix.sum_mul]
    have hsmul : ∀ ν : Fin 4, A * ((x ν : ℂ) • herm4Vec (Pi.single ν 1)) * Aᴴ =
        (x ν : ℂ) • (A * herm4Vec (Pi.single ν 1) * Aᴴ) := fun ν => by
      rw [Matrix.mul_smul, Matrix.smul_mul]
    simp_rw [hsmul]
    fin_cases μ <;> simp [vec4OfHerm, Fin.sum_univ_four] <;> ring
  rw [hvec]
  simp [Matrix.mulVec, dotProduct, sl2cToLorentzMat, mul_comm]

lemma sl2cToLorentzMat_eq_of_action (A : Matrix (Fin 2) (Fin 2) ℂ) (L : Matrix (Fin 4) (Fin 4) ℝ)
    (h : ∀ x : Fin 4 → ℝ, A * herm4Vec x * Aᴴ = herm4Vec (L *ᵥ x)) :
    sl2cToLorentzMat A = L := by
  ext μ ν
  have h1 := congrArg (fun H => vec4OfHerm H μ)
    ((sl2cToLorentzMat_action A (Pi.single ν 1)).symm.trans (h (Pi.single ν 1)))
  simpa [(herm4Vec_properties _).2.1, Matrix.mulVec, dotProduct_single] using h1

lemma sl2cToLorentzMat_one : sl2cToLorentzMat 1 = 1 := by
  ext μ ν
  simp [sl2cToLorentzMat, (herm4Vec_properties _).2.1, Pi.single_apply, Matrix.one_apply]

lemma sl2cToLorentzMat_mul (A B : Matrix (Fin 2) (Fin 2) ℂ) :
    sl2cToLorentzMat (A * B) = sl2cToLorentzMat A * sl2cToLorentzMat B := by
  refine sl2cToLorentzMat_eq_of_action (A * B) (sl2cToLorentzMat A * sl2cToLorentzMat B) fun x => ?_
  rw [Matrix.conjTranspose_mul,
    show (A * B) * herm4Vec x * (Bᴴ * Aᴴ) = A * (B * herm4Vec x * Bᴴ) * Aᴴ by
      simp [Matrix.mul_assoc],
    sl2cToLorentzMat_action B x, sl2cToLorentzMat_action A, Matrix.mulVec_mulVec]

lemma continuous_sl2cToLorentzMat : Continuous sl2cToLorentzMat := by
  refine continuous_matrix fun μ ν => ?_
  change Continuous (fun A : Matrix (Fin 2) (Fin 2) ℂ =>
    vec4OfHerm (A * herm4Vec (Pi.single ν 1) * Aᴴ) μ)
  have hent : ∀ i j : Fin 2, Continuous (fun A : Matrix (Fin 2) (Fin 2) ℂ =>
      (A * herm4Vec (Pi.single ν 1) * Aᴴ) i j) := by
    intro i j
    have hc : Continuous (fun A : Matrix (Fin 2) (Fin 2) ℂ => A * herm4Vec (Pi.single ν 1) * Aᴴ) :=
      (continuous_id.mul continuous_const).mul
        (continuous_matrix fun r s => Complex.continuous_conj.comp ((continuous_apply r).comp (continuous_apply s)))
    exact (continuous_apply j).comp ((continuous_apply i).comp hc)
  fin_cases μ <;> simp only [vec4OfHerm]
  · exact ((Complex.continuous_re.comp ((hent 0 0).add (hent 1 1))).div_const 2)
  · exact ((Complex.continuous_re.comp ((hent 0 1).add (hent 1 0))).div_const 2)
  · exact ((Complex.continuous_im.comp ((hent 1 0).sub (hent 0 1))).div_const 2)
  · exact ((Complex.continuous_re.comp ((hent 0 0).sub (hent 1 1))).div_const 2)

/-- Diagonal `4 × 4` Minkowski metric matrix `η = diag(-1, +1, +1, +1)`. -/
def eta4Mat : Matrix (Fin 4) (Fin 4) ℝ := Matrix.diagonal eta4

lemma det_fin_four_eq {R : Type*} [CommRing R] (M : Matrix (Fin 4) (Fin 4) R) :
    M.det =
      M 0 0 * (M 1 1 * (M 2 2 * M 3 3 - M 2 3 * M 3 2) - M 1 2 * (M 2 1 * M 3 3 - M 2 3 * M 3 1) +
               M 1 3 * (M 2 1 * M 3 2 - M 2 2 * M 3 1)) -
      M 0 1 * (M 1 0 * (M 2 2 * M 3 3 - M 2 3 * M 3 2) - M 1 2 * (M 2 0 * M 3 3 - M 2 3 * M 3 0) +
               M 1 3 * (M 2 0 * M 3 2 - M 2 2 * M 3 0)) +
      M 0 2 * (M 1 0 * (M 2 1 * M 3 3 - M 2 3 * M 3 1) - M 1 1 * (M 2 0 * M 3 3 - M 2 3 * M 3 0) +
               M 1 3 * (M 2 0 * M 3 1 - M 2 1 * M 3 0)) -
      M 0 3 * (M 1 0 * (M 2 1 * M 3 2 - M 2 2 * M 3 1) - M 1 1 * (M 2 0 * M 3 2 - M 2 2 * M 3 0) +
               M 1 2 * (M 2 0 * M 3 1 - M 2 1 * M 3 0)) := by
  rw [Matrix.det_succ_row_zero]
  simp [Fin.sum_univ_four, Matrix.det_fin_three, Matrix.submatrix_apply, Fin.succAbove]
  ring

private lemma sl2cToLorentzMat_swap_det :
    (sl2cToLorentzMat !![(0 : ℂ), -1; 1, 0]).det = 1 := by
  have hW : sl2cToLorentzMat !![(0 : ℂ), -1; 1, 0] = Matrix.diagonal ![1, -1, 1, -1] := by
    refine sl2cToLorentzMat_eq_of_action _ _ fun x => ?_
    ext i j
    fin_cases i <;> fin_cases j <;> apply Complex.ext <;>
      (simp [herm4Vec_eq_matrix, Matrix.mul_apply, Matrix.conjTranspose_apply, Matrix.mulVec,
        dotProduct, Fin.sum_univ_two, Matrix.diagonal_apply]; try ring)
  rw [hW, Matrix.det_diagonal]
  simp [Fin.prod_univ_four]

private lemma sl2cToLorentzMat_upper_det (z : ℂ) :
    (sl2cToLorentzMat !![1, z; 0, 1]).det = 1 := by
  set u := z.re
  set v := z.im
  set r2 := u ^ 2 + v ^ 2
  set LU : Matrix (Fin 4) (Fin 4) ℝ :=
    !![1 + r2 / 2, u, -v, -(r2 / 2);
       u,          1,  0, -u;
       -v,         0,  1,  v;
       r2 / 2,     u, -v, 1 - r2 / 2]
  have hU : sl2cToLorentzMat !![1, z; 0, 1] = LU := by
    refine sl2cToLorentzMat_eq_of_action _ _ fun x => ?_
    ext i j
    fin_cases i <;> fin_cases j <;> apply Complex.ext <;>
      simp [LU, r2, u, v, herm4Vec_eq_matrix, Matrix.mul_apply, Matrix.conjTranspose_apply,
        dotProduct, Fin.sum_univ_two, Fin.sum_univ_four, -Complex.ofReal_pow] <;> ring
  rw [hU, det_fin_four_eq]
  simp [LU]
  ring

private lemma sl2cToLorentzMat_lower_det (z : ℂ) :
    (sl2cToLorentzMat !![1, 0; z, 1]).det = 1 := by
  have hWWinv : !![(0 : ℂ), 1; -1, 0] * !![(0 : ℂ), -1; 1, 0] = 1 := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]
  have hdet_Winv : (sl2cToLorentzMat !![(0 : ℂ), 1; -1, 0]).det = 1 := by
    have h1 := congrArg Matrix.det (congrArg sl2cToLorentzMat hWWinv)
    rw [sl2cToLorentzMat_mul, sl2cToLorentzMat_one, Matrix.det_mul, Matrix.det_one,
      sl2cToLorentzMat_swap_det, mul_one] at h1
    exact h1
  have hconj : !![(1 : ℂ), 0; z, 1] =
      !![(0 : ℂ), -1; 1, 0] * !![1, -z; 0, 1] * !![(0 : ℂ), 1; -1, 0] := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]
  rw [hconj, sl2cToLorentzMat_mul, sl2cToLorentzMat_mul, Matrix.det_mul, Matrix.det_mul,
    sl2cToLorentzMat_swap_det, sl2cToLorentzMat_upper_det (-z), hdet_Winv]
  ring

private lemma sl2cToLorentzMat_diag_det (z : ℂ) (hz : z ≠ 0) :
    (sl2cToLorentzMat !![z, 0; 0, z⁻¹]).det = 1 := by
  set s := z.re ^ 2 + z.im ^ 2
  have hnormz : s ≠ 0 := by
    intro h0
    apply hz
    apply Complex.ext
    · exact sq_eq_zero_iff.mp (by nlinarith [sq_nonneg z.re, sq_nonneg z.im])
    · exact sq_eq_zero_iff.mp (by nlinarith [sq_nonneg z.re, sq_nonneg z.im])
  have hnormSq_eq : Complex.normSq z = s := by
    simp [s, Complex.normSq_apply, sq]
  have hinv_re : (z⁻¹).re = z.re / s := by
    simp [s, Complex.inv_re, Complex.normSq_apply, sq]
  have hinv_im : (z⁻¹).im = -z.im / s := by
    simp [s, Complex.inv_im, Complex.normSq_apply, sq]
  set a := (s + s⁻¹) / 2
  set b := (s - s⁻¹) / 2
  set c := (z.re ^ 2 - z.im ^ 2) / s
  set d := (2 * z.re * z.im) / s
  set LD : Matrix (Fin 4) (Fin 4) ℝ :=
    !![a, 0, 0, b;
       0, c, d, 0;
       0, -d, c, 0;
       b, 0, 0, a]
  have hLDx : ∀ x : Fin 4 → ℝ, LD *ᵥ x =
      ![a * x 0 + b * x 3, c * x 1 + d * x 2, -d * x 1 + c * x 2, b * x 0 + a * x 3] := by
    intro x
    ext μ
    fin_cases μ <;> simp [LD, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
  have hD : sl2cToLorentzMat !![z, 0; 0, z⁻¹] = LD := by
    refine sl2cToLorentzMat_eq_of_action _ _ fun x => ?_
    rw [hLDx x]
    ext i j
    fin_cases i <;> fin_cases j <;> apply Complex.ext <;>
      simp [herm4Vec_eq_matrix, Matrix.mul_apply, Matrix.conjTranspose_apply, Fin.sum_univ_two,
        hinv_re, hinv_im, hnormSq_eq] <;>
      ((try dsimp only [a, b, c, d]); (try field_simp [hnormz]); (try dsimp only [s]); ring)
  have hdet_LD : LD.det = (a ^ 2 - b ^ 2) * (c ^ 2 + d ^ 2) := by
    rw [det_fin_four_eq]
    simp [LD]
    ring
  have hab : a ^ 2 - b ^ 2 = 1 := by
    dsimp only [a, b]; field_simp [hnormz]; ring
  have hcd : c ^ 2 + d ^ 2 = 1 := by
    dsimp only [c, d]; field_simp [hnormz]; dsimp only [s]; ring
  rw [hD, hdet_LD, hab, hcd, one_mul]

/-- **Minkowski Metric Preservation, Orthochronous Inequality `1 ≤ L 0 0`, & Proper Orientation
`L.det = 1` (`SO⁺(1, 3)`) for EVERY `A : SL(2, ℂ)`!** -/
theorem sl2c_in_proper_orthochronous_lorentz (A : Matrix.SpecialLinearGroup (Fin 2) ℂ) :
    let L := sl2cToLorentzMat A.1
    (∀ x : Fin 4 → ℝ, minkNormSq (L *ᵥ x) = minkNormSq x) ∧
    Lᵀ * eta4Mat * L = eta4Mat ∧
    1 ≤ L 0 0 ∧
    L.det = 1 := by
  dsimp only
  have hdetA : A.1.det = 1 := A.2
  have hdetA_exp : A.1 0 0 * A.1 1 1 - A.1 0 1 * A.1 1 0 = 1 := by
    have hd : A.1.det = 1 := A.2
    rw [Matrix.det_fin_two] at hd
    exact hd
  have hnorm : ∀ x : Fin 4 → ℝ, minkNormSq (sl2cToLorentzMat A.1 *ᵥ x) = minkNormSq x := by
    intro x
    have hd := congrArg Matrix.det (sl2cToLorentzMat_action A.1 x)
    rw [Matrix.det_mul, Matrix.det_mul, Matrix.det_conjTranspose, hdetA, star_one, one_mul, mul_one,
      (herm4Vec_properties x).2.2, (herm4Vec_properties _).2.2] at hd
    have hre := congrArg Complex.re hd
    simp at hre
    linarith
  have hmat : (sl2cToLorentzMat A.1)ᵀ * eta4Mat * sl2cToLorentzMat A.1 = eta4Mat := by
    -- Polarization of `minkNormSq (L *ᵥ x) = minkNormSq x`:
    have hquad : ∀ x : Fin 4 → ℝ,
        dotProduct x (((sl2cToLorentzMat A.1)ᵀ * eta4Mat * sl2cToLorentzMat A.1) *ᵥ x) =
        dotProduct x (eta4Mat *ᵥ x) := by
      intro x
      have hL : dotProduct x (((sl2cToLorentzMat A.1)ᵀ * eta4Mat * sl2cToLorentzMat A.1) *ᵥ x) =
          minkNormSq (sl2cToLorentzMat A.1 *ᵥ x) := by
        rw [Matrix.mul_assoc, ← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec,
          Matrix.vecMul_transpose, ← Matrix.mulVec_mulVec]
        simp [dotProduct, Matrix.mulVec, eta4Mat, Matrix.diagonal_apply, minkNormSq,
          Fin.sum_univ_four, eta4]
        ring
      have hR : dotProduct x (eta4Mat *ᵥ x) = minkNormSq x := by
        simp [dotProduct, Matrix.mulVec, eta4Mat, Matrix.diagonal_apply, minkNormSq,
          Fin.sum_univ_four, eta4]
      rw [hL, hR, hnorm x]
    set M := (sl2cToLorentzMat A.1)ᵀ * eta4Mat * sl2cToLorentzMat A.1
    have hMsym : Mᵀ = M := by
      simp [M, eta4Mat, Matrix.transpose_mul, Matrix.mul_assoc]
    have hbil : ∀ (N : Matrix (Fin 4) (Fin 4) ℝ) (α β : Fin 4),
        dotProduct (Pi.single α (1 : ℝ)) (N *ᵥ Pi.single β 1) = N α β := fun N α β => by
      simp [single_dotProduct]
    ext μ ν
    have hdiag : ∀ α : Fin 4, M α α = eta4Mat α α := fun α => by
      simpa [hbil] using hquad (Pi.single α 1)
    by_cases heq : μ = ν
    · subst heq; exact hdiag μ
    · have hpol := hquad (Pi.single μ 1 + Pi.single ν 1)
      have hMνμ : M ν μ = M μ ν := by
        simpa [Matrix.transpose_apply] using congrFun (congrFun hMsym μ) ν
      have hEνμ : eta4Mat ν μ = 0 := by simp [eta4Mat, Ne.symm heq]
      have hEμν : eta4Mat μ ν = 0 := by simp [eta4Mat, heq]
      simp only [Matrix.mulVec_add, dotProduct_add, add_dotProduct, hbil, hdiag μ, hdiag ν,
        hMνμ, hEνμ, hEμν] at hpol
      linarith
  have horth : 1 ≤ sl2cToLorentzMat A.1 0 0 := by
    have h00 : sl2cToLorentzMat A.1 0 0 =
        ((A.1 0 0).re ^ 2 + (A.1 0 0).im ^ 2 + (A.1 0 1).re ^ 2 + (A.1 0 1).im ^ 2 +
         (A.1 1 0).re ^ 2 + (A.1 1 0).im ^ 2 + (A.1 1 1).re ^ 2 + (A.1 1 1).im ^ 2) / 2 := by
      simp [sl2cToLorentzMat, vec4OfHerm, herm4Vec_eq_matrix, Matrix.mul_apply,
        Matrix.conjTranspose_apply, Fin.sum_univ_two, Pi.single_apply]
      ring
    have hre1 : (A.1 0 0).re * (A.1 1 1).re - (A.1 0 0).im * (A.1 1 1).im -
        ((A.1 0 1).re * (A.1 1 0).re - (A.1 0 1).im * (A.1 1 0).im) = 1 := by
      have := congrArg Complex.re hdetA_exp
      simpa using this
    rw [h00]
    nlinarith [sq_nonneg ((A.1 0 0).re - (A.1 1 1).re),
               sq_nonneg ((A.1 0 0).im + (A.1 1 1).im),
               sq_nonneg ((A.1 0 1).re + (A.1 1 0).re),
               sq_nonneg ((A.1 0 1).im - (A.1 1 0).im)]
  -- Proper orientation `det L = 1` via exact Bruhat decomposition of `SL(2, ℂ)`!
  have hdet1 : (sl2cToLorentzMat A.1).det = 1 := by
    set a := A.1 0 0
    set b := A.1 0 1
    set c := A.1 1 0
    set d := A.1 1 1
    have hadbc : a * d - b * c = 1 := hdetA_exp
    have hAmat : A.1 = !![a, b; c, d] := by
      ext i j; fin_cases i <;> fin_cases j <;> rfl
    by_cases ha : a ≠ 0
    · have hfac : A.1 = !![(1 : ℂ), 0; c / a, 1] * !![a, 0; 0, a⁻¹] * !![1, b / a; 0, 1] := by
        rw [hAmat]
        ext i j
        fin_cases i <;> fin_cases j <;>
          simp [Matrix.mul_apply, Fin.sum_univ_two]
        · field_simp [ha]
        · field_simp [ha]
        · field_simp [ha]; linear_combination hadbc
      rw [hfac, sl2cToLorentzMat_mul, sl2cToLorentzMat_mul, Matrix.det_mul, Matrix.det_mul,
        sl2cToLorentzMat_lower_det, sl2cToLorentzMat_diag_det a ha, sl2cToLorentzMat_upper_det]
      ring
    · push Not at ha
      have hbc : b * c = -1 := by rw [ha, zero_mul, zero_sub] at hadbc; linear_combination -hadbc
      have hb : b ≠ 0 := by intro hb0; rw [hb0, zero_mul] at hbc; norm_num at hbc
      have hnb : -b ≠ 0 := neg_ne_zero.mpr hb
      have hfac : A.1 =
          !![(0 : ℂ), -1; 1, 0] * !![(-b)⁻¹, 0; 0, ((-b)⁻¹)⁻¹] * !![1, -(b * d); 0, 1] := by
        rw [hAmat]
        ext i j
        fin_cases i <;> fin_cases j <;>
          simp [Matrix.mul_apply, Fin.sum_univ_two]
        · exact ha
        · field_simp [hnb]; linear_combination hbc
        · field_simp [hnb]
      rw [hfac, sl2cToLorentzMat_mul, sl2cToLorentzMat_mul, Matrix.det_mul, Matrix.det_mul,
        sl2cToLorentzMat_swap_det, sl2cToLorentzMat_diag_det (-b)⁻¹ (inv_ne_zero hnb),
        sl2cToLorentzMat_upper_det]
      ring
  exact ⟨hnorm, hmat, horth, hdet1⟩

/-- **Exact Kernel `{1, -1}` & Antipodal Fibers of `SL(2, ℂ) →* SO⁺(1, 3)`:** -/
theorem sl2c_lorentz_kernel_and_fibers :
    (∀ A : Matrix.SpecialLinearGroup (Fin 2) ℂ,
      sl2cToLorentzMat A.1 = 1 ↔ A.1 = 1 ∨ A.1 = -1) ∧
    (∀ A B : Matrix.SpecialLinearGroup (Fin 2) ℂ,
      sl2cToLorentzMat A.1 = sl2cToLorentzMat B.1 ↔ A.1 = B.1 ∨ A.1 = -B.1) := by
  have hker : ∀ A : Matrix.SpecialLinearGroup (Fin 2) ℂ,
      sl2cToLorentzMat A.1 = 1 ↔ A.1 = 1 ∨ A.1 = -1 := by
    intro A
    constructor
    · intro h1
      have hact : ∀ x : Fin 4 → ℝ, A.1 * herm4Vec x * A.1ᴴ = herm4Vec x := fun x => by
        rw [sl2cToLorentzMat_action, h1, Matrix.one_mulVec]
      have hU : A.1 * A.1ᴴ = 1 := by
        have h := hact ![1, 0, 0, 0]
        have he1 : herm4Vec ![1, 0, 0, 0] = 1 := by
          rw [herm4Vec_eq_matrix]; ext i j; fin_cases i <;> fin_cases j <;> simp
        rw [he1, mul_one] at h; exact h
      have hcomm : ∀ x : Fin 4 → ℝ, A.1 * herm4Vec x = herm4Vec x * A.1 := fun x => by
        calc A.1 * herm4Vec x = (A.1 * herm4Vec x) * (A.1ᴴ * A.1) := by
              have hU' : A.1ᴴ * A.1 = 1 := mul_eq_one_comm.mp hU
              rw [hU', mul_one]
          _ = (A.1 * herm4Vec x * A.1ᴴ) * A.1 := by simp [Matrix.mul_assoc]
          _ = herm4Vec x * A.1 := by rw [hact x]
      have hcz := hcomm ![0, 0, 0, 1]
      have hcx := hcomm ![0, 1, 0, 0]
      have hz01 := congrFun (congrFun hcz 0) 1
      have hz10 := congrFun (congrFun hcz 1) 0
      have hx01 := congrFun (congrFun hcx 0) 1
      simp [herm4Vec_eq_matrix, Matrix.mul_apply, Fin.sum_univ_two] at hz01 hz10 hx01
      have h01 : A.1 0 1 = 0 := by
        have hr := congrArg Complex.re hz01; have hi := congrArg Complex.im hz01
        simp at hr hi; apply Complex.ext <;> simp <;> linarith
      have h10 : A.1 1 0 = 0 := by
        have hr := congrArg Complex.re hz10; have hi := congrArg Complex.im hz10
        simp at hr hi; apply Complex.ext <;> simp <;> linarith
      have hdiag : A.1 0 0 = A.1 1 1 := by linear_combination hx01
      have hdetA : A.1 0 0 * A.1 1 1 - A.1 0 1 * A.1 1 0 = 1 := by
        have hd : A.1.det = 1 := A.2
        rw [Matrix.det_fin_two] at hd
        exact hd
      rw [h01, h10, ← hdiag] at hdetA
      have hsq : (A.1 0 0 - 1) * (A.1 0 0 + 1) = 0 := by linear_combination hdetA
      rcases mul_eq_zero.mp hsq with hpos | hneg
      · left
        have ha : A.1 0 0 = 1 := sub_eq_zero.mp hpos
        ext i j; fin_cases i <;> fin_cases j <;> simp [ha, ← hdiag, h01, h10]
      · right
        have ha : A.1 0 0 = -1 := eq_neg_of_add_eq_zero_left hneg
        ext i j; fin_cases i <;> fin_cases j <;> simp [ha, ← hdiag, h01, h10]
    · rintro (h | h)
      · rw [h, sl2cToLorentzMat_one]
      · ext μ ν
        simp [sl2cToLorentzMat, h, (herm4Vec_properties _).2.1, Pi.single_apply,
          Matrix.one_apply]
  refine ⟨hker, fun A B => ?_⟩
  have hinvB : sl2cToLorentzMat (B⁻¹).1 * sl2cToLorentzMat B.1 = 1 := by
    rw [← sl2cToLorentzMat_mul]
    have : (B⁻¹).1 * B.1 = 1 := congrArg Subtype.val (inv_mul_cancel B)
    rw [this, sl2cToLorentzMat_one]
  have hBinv : sl2cToLorentzMat B.1 * sl2cToLorentzMat (B⁻¹).1 = 1 := by
    rw [← sl2cToLorentzMat_mul]
    have : B.1 * (B⁻¹).1 = 1 := congrArg Subtype.val (mul_inv_cancel B)
    rw [this, sl2cToLorentzMat_one]
  have hAB : sl2cToLorentzMat A.1 = sl2cToLorentzMat B.1 ↔ sl2cToLorentzMat (A * B⁻¹).1 = 1 := by
    have hmul : (A * B⁻¹).1 = A.1 * (B⁻¹).1 := rfl
    rw [hmul, sl2cToLorentzMat_mul]
    constructor
    · intro h; rw [h, hBinv]
    · intro h
      calc sl2cToLorentzMat A.1 = sl2cToLorentzMat A.1 * (sl2cToLorentzMat (B⁻¹).1 * sl2cToLorentzMat B.1) := by
            rw [hinvB, mul_one]
        _ = (sl2cToLorentzMat A.1 * sl2cToLorentzMat (B⁻¹).1) * sl2cToLorentzMat B.1 := by
            rw [Matrix.mul_assoc]
        _ = sl2cToLorentzMat B.1 := by rw [h, one_mul]
  rw [hAB, hker (A * B⁻¹)]
  have hmul : (A * B⁻¹).1 = A.1 * (B⁻¹).1 := rfl
  have hB1 : (B⁻¹).1 * B.1 = 1 := congrArg Subtype.val (inv_mul_cancel B)
  have hB2 : B.1 * (B⁻¹).1 = 1 := congrArg Subtype.val (mul_inv_cancel B)
  rw [hmul]
  constructor
  · rintro (h | h)
    · left
      calc A.1 = A.1 * ((B⁻¹).1 * B.1) := by rw [hB1, mul_one]
        _ = (A.1 * (B⁻¹).1) * B.1 := by rw [Matrix.mul_assoc]
        _ = B.1 := by rw [h, one_mul]
    · right
      calc A.1 = A.1 * ((B⁻¹).1 * B.1) := by rw [hB1, mul_one]
        _ = (A.1 * (B⁻¹).1) * B.1 := by rw [Matrix.mul_assoc]
        _ = -B.1 := by rw [h, neg_mul, one_mul]
  · rintro (h | h)
    · left; rw [h, hB2]
    · right; rw [h, neg_mul, hB2]

/-- **Exact Restriction of `SL(2, ℂ) → SO⁺(1, 3)` to Module 36's `su2PauliToSO3 : SU(2) →* SO(3)`:**
Every `U ∈ SU(2)` fixes the time coordinate and acts identically to `su2PauliToSO3 U` on space! -/
theorem sl2c_restricts_to_su2PauliToSO3 (U : Matrix.specialUnitaryGroup (Fin 2) ℂ) :
    sl2cToLorentzMat U.1 0 0 = 1 ∧
    (∀ i : Fin 3, sl2cToLorentzMat U.1 0 i.succ = 0 ∧ sl2cToLorentzMat U.1 i.succ 0 = 0) ∧
    (∀ i j : Fin 3, sl2cToLorentzMat U.1 i.succ j.succ = (su2PauliToSO3 U).1 i j) := by
  have hUU : U.1 * U.1ᴴ = 1 :=
    Matrix.mem_unitaryGroup_iff.mp (Matrix.mem_specialUnitaryGroup_iff.mp U.2).1
  have hact_all : ∀ x : Fin 4 → ℝ,
      sl2cToLorentzMat U.1 *ᵥ x =
        ![x 0,
          ((su2PauliToSO3 U).1 *ᵥ ![x 1, x 2, x 3]) 0,
          ((su2PauliToSO3 U).1 *ᵥ ![x 1, x 2, x 3]) 1,
          ((su2PauliToSO3 U).1 *ᵥ ![x 1, x 2, x 3]) 2] := by
    intro x
    have hv : herm4Vec ![x 0,
        ((su2PauliToSO3 U).1 *ᵥ ![x 1, x 2, x 3]) 0,
        ((su2PauliToSO3 U).1 *ᵥ ![x 1, x 2, x 3]) 1,
        ((su2PauliToSO3 U).1 *ᵥ ![x 1, x 2, x 3]) 2] =
        (x 0 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) +
          pauliVec ((su2PauliToSO3 U).1 *ᵥ ![x 1, x 2, x 3]) := by
      rw [herm4Vec]
      exact congrArg (((x 0 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)) + pauliVec ·)
        (by ext k; fin_cases k <;> rfl)
    have h1 : U.1 * herm4Vec x * U.1ᴴ =
        herm4Vec ![x 0,
          ((su2PauliToSO3 U).1 *ᵥ ![x 1, x 2, x 3]) 0,
          ((su2PauliToSO3 U).1 *ᵥ ![x 1, x 2, x 3]) 1,
          ((su2PauliToSO3 U).1 *ᵥ ![x 1, x 2, x 3]) 2] := by
      rw [hv, herm4Vec, Matrix.mul_add, Matrix.add_mul, Matrix.mul_smul,
        Matrix.smul_mul, mul_one, hUU, su2_pauli_adjoint_action U ![x 1, x 2, x 3]]
    have h2 := congrArg vec4OfHerm ((sl2cToLorentzMat_action U.1 x).symm.trans h1)
    simpa [(herm4Vec_properties _).2.1] using h2
  have hcol0 := hact_all (Pi.single 0 1)
  have hcol : ∀ j : Fin 3, sl2cToLorentzMat U.1 *ᵥ Pi.single j.succ 1 =
      ![0, (su2PauliToSO3 U).1 0 j, (su2PauliToSO3 U).1 1 j, (su2PauliToSO3 U).1 2 j] := by
    intro j
    have hj := hact_all (Pi.single j.succ 1)
    have hsp : ![(Pi.single j.succ (1 : ℝ) : Fin 4 → ℝ) 1,
        (Pi.single j.succ (1 : ℝ) : Fin 4 → ℝ) 2,
        (Pi.single j.succ (1 : ℝ) : Fin 4 → ℝ) 3] = Pi.single j 1 := by
      ext k; fin_cases j <;> fin_cases k <;> simp
    have hmul : ∀ i : Fin 3, ((su2PauliToSO3 U).1 *ᵥ Pi.single j (1 : ℝ)) i =
        (su2PauliToSO3 U).1 i j := fun i => by
      simp [Matrix.mulVec, dotProduct_single]
    rw [hsp] at hj
    simpa [hmul, Pi.single_apply] using hj
  have hmv : ∀ (M : Matrix (Fin 4) (Fin 4) ℝ) (α β : Fin 4),
      (M *ᵥ Pi.single β (1 : ℝ)) α = M α β := fun M α β => by
    simp [Matrix.mulVec, dotProduct_single]
  refine ⟨?_, ?_, ?_⟩
  · have := congrFun hcol0 0; simpa [hmv, Pi.single_apply] using this
  · intro i
    refine ⟨?_, ?_⟩
    · have := congrFun (hcol i) 0; simpa [hmv] using this
    · have := congrFun hcol0 i.succ
      have hsp0 : ![(Pi.single (0 : Fin 4) (1 : ℝ) : Fin 4 → ℝ) 1,
          (Pi.single (0 : Fin 4) (1 : ℝ) : Fin 4 → ℝ) 2,
          (Pi.single (0 : Fin 4) (1 : ℝ) : Fin 4 → ℝ) 3] = 0 := by
        ext k; fin_cases k <;> simp
      rw [hsp0, Matrix.mulVec_zero] at this
      fin_cases i <;> simpa [hmv] using this
  · intro i j
    have := congrFun (hcol j) i.succ
    fin_cases i <;> simpa [hmv] using this

/-- Explicit continuous 1-parameter `SL(2, ℂ)` pure Lorentz boost subgroups along `x`, `y`, and `z`. -/
def boostZSL2 (η : ℝ) : Matrix.SpecialLinearGroup (Fin 2) ℂ :=
  ⟨!![((Real.exp (η / 2) : ℝ) : ℂ), 0; 0, ((Real.exp (-(η / 2)) : ℝ) : ℂ)], by
    rw [Matrix.det_fin_two]
    simp only [Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
      mul_zero, sub_zero, ← Complex.ofReal_mul, ← Real.exp_add]
    simp⟩

def boostXSL2 (η : ℝ) : Matrix.SpecialLinearGroup (Fin 2) ℂ :=
  ⟨!![((Real.cosh (η / 2) : ℝ) : ℂ), ((Real.sinh (η / 2) : ℝ) : ℂ);
      ((Real.sinh (η / 2) : ℝ) : ℂ), ((Real.cosh (η / 2) : ℝ) : ℂ)], by
    rw [Matrix.det_fin_two]
    simp only [Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one]
    norm_cast
    rw [← sq, ← sq, Real.cosh_sq_sub_sinh_sq]⟩

def boostYSL2 (η : ℝ) : Matrix.SpecialLinearGroup (Fin 2) ℂ :=
  ⟨!![((Real.cosh (η / 2) : ℝ) : ℂ), -((Real.sinh (η / 2) : ℝ) : ℂ) * Complex.I;
      ((Real.sinh (η / 2) : ℝ) : ℂ) * Complex.I, ((Real.cosh (η / 2) : ℝ) : ℂ)], by
    rw [Matrix.det_fin_two]
    apply Complex.ext <;>
      simp [-Complex.ofReal_cosh, -Complex.ofReal_sinh]
    nlinarith [Real.cosh_sq_sub_sinh_sq (η / 2)]⟩

/-- Standard `4 × 4` hyperbolic Lorentz boost matrices along `x`, `y`, and `z` (rapidity `η`). -/
def lorentzBoostX (η : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![Real.cosh η, Real.sinh η, 0, 0;
     Real.sinh η, Real.cosh η, 0, 0;
     0,           0,           1, 0;
     0,           0,           0, 1]

def lorentzBoostY (η : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![Real.cosh η, 0, Real.sinh η, 0;
     0,           1, 0,           0;
     Real.sinh η, 0, Real.cosh η, 0;
     0,           0, 0,           1]

def lorentzBoostZ (η : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![Real.cosh η, 0, 0, Real.sinh η;
     0,           1, 0, 0;
     0,           0, 1, 0;
     Real.sinh η, 0, 0, Real.cosh η]

/-- **Exact 3-Axis Continuous Lorentz Boost Lift Theorem:**
`boostXSL2`, `boostYSL2`, `boostZSL2` are continuous 1-parameter subgroups in `SL(2, ℂ)` lifting
the exact hyperbolic Lorentz boosts `lorentzBoostX`, `lorentzBoostY`, `lorentzBoostZ` in `SO⁺(1, 3)`. -/
theorem sl2c_three_axis_boost_lifts :
    (Continuous boostXSL2 ∧ Continuous boostYSL2 ∧ Continuous boostZSL2) ∧
    ((boostXSL2 0).1 = 1 ∧ (boostYSL2 0).1 = 1 ∧ (boostZSL2 0).1 = 1) ∧
    (∀ η₁ η₂ : ℝ,
      boostXSL2 (η₁ + η₂) = boostXSL2 η₁ * boostXSL2 η₂ ∧
      boostYSL2 (η₁ + η₂) = boostYSL2 η₁ * boostYSL2 η₂ ∧
      boostZSL2 (η₁ + η₂) = boostZSL2 η₁ * boostZSL2 η₂) ∧
    (∀ η : ℝ,
      sl2cToLorentzMat (boostXSL2 η).1 = lorentzBoostX η ∧
      sl2cToLorentzMat (boostYSL2 η).1 = lorentzBoostY η ∧
      sl2cToLorentzMat (boostZSL2 η).1 = lorentzBoostZ η) := by
  have hcontX : Continuous boostXSL2 := by
    refine Continuous.subtype_mk (continuous_matrix fun i j => ?_) _
    fin_cases i <;> fin_cases j <;> dsimp [boostXSL2] <;> fun_prop
  have hcontY : Continuous boostYSL2 := by
    refine Continuous.subtype_mk (continuous_matrix fun i j => ?_) _
    fin_cases i <;> fin_cases j <;> dsimp [boostYSL2] <;> fun_prop
  have hcontZ : Continuous boostZSL2 := by
    refine Continuous.subtype_mk (continuous_matrix fun i j => ?_) _
    fin_cases i <;> fin_cases j <;> dsimp [boostZSL2] <;> fun_prop
  have h0 : (boostXSL2 0).1 = 1 ∧ (boostYSL2 0).1 = 1 ∧ (boostZSL2 0).1 = 1 := by
    refine ⟨?_, ?_, ?_⟩ <;>
      (ext i j; fin_cases i <;> fin_cases j <;> simp [boostXSL2, boostYSL2, boostZSL2])
  have hadd : ∀ η₁ η₂ : ℝ,
      boostXSL2 (η₁ + η₂) = boostXSL2 η₁ * boostXSL2 η₂ ∧
      boostYSL2 (η₁ + η₂) = boostYSL2 η₁ * boostYSL2 η₂ ∧
      boostZSL2 (η₁ + η₂) = boostZSL2 η₁ * boostZSL2 η₂ := by
    intro η₁ η₂
    have hsplit : (η₁ + η₂) / 2 = η₁ / 2 + η₂ / 2 := by ring
    refine ⟨?_, ?_, ?_⟩
    · apply Subtype.ext; ext i j
      fin_cases i <;> fin_cases j <;>
        simp [boostXSL2, hsplit, Real.cosh_add, Real.sinh_add, Matrix.mul_apply, Fin.sum_univ_two] <;> ring
    · apply Subtype.ext; ext i j
      fin_cases i <;> fin_cases j <;>
        simp [boostYSL2, hsplit, Real.cosh_add, Real.sinh_add, Matrix.mul_apply, Fin.sum_univ_two] <;>
        (apply Complex.ext <;> simp <;> ring)
    · apply Subtype.ext; ext i j
      fin_cases i <;> fin_cases j <;>
        simp [boostZSL2, Matrix.mul_apply, Fin.sum_univ_two, -Complex.ofReal_exp,
          ← Complex.ofReal_mul, ← Real.exp_add, add_div]
      ring
  have hlift : ∀ η : ℝ,
      sl2cToLorentzMat (boostXSL2 η).1 = lorentzBoostX η ∧
      sl2cToLorentzMat (boostYSL2 η).1 = lorentzBoostY η ∧
      sl2cToLorentzMat (boostZSL2 η).1 = lorentzBoostZ η := by
    intro η
    have hc : Real.cosh η = Real.cosh (η / 2) ^ 2 + Real.sinh (η / 2) ^ 2 := by
      have h2 : η = η / 2 + η / 2 := by ring
      conv_lhs => rw [h2, Real.cosh_add]
      ring
    have hs : Real.sinh η = 2 * Real.sinh (η / 2) * Real.cosh (η / 2) := by
      have h2 : η = η / 2 + η / 2 := by ring
      conv_lhs => rw [h2, Real.sinh_add]
      ring
    have hc2 : Real.cosh (η / 2) ^ 2 = 1 + Real.sinh (η / 2) ^ 2 := by
      linarith [Real.cosh_sq_sub_sinh_sq (η / 2)]
    have hc2' : Real.cosh (η * (1 / 2)) ^ 2 = 1 + Real.sinh (η * (1 / 2)) ^ 2 := by
      rw [show η * (1 / 2) = η / 2 by ring]; exact hc2
    have hcz : Real.cosh η = (Real.exp (η / 2) ^ 2 + Real.exp (-(η / 2)) ^ 2) / 2 := by
      rw [Real.cosh_eq, sq, sq, ← Real.exp_add, ← Real.exp_add]
      congr 1; congr 1 <;> congr 1 <;> ring
    have hsz : Real.sinh η = (Real.exp (η / 2) ^ 2 - Real.exp (-(η / 2)) ^ 2) / 2 := by
      rw [Real.sinh_eq, sq, sq, ← Real.exp_add, ← Real.exp_add]
      congr 1; congr 1 <;> congr 1 <;> ring
    refine ⟨?_, ?_, ?_⟩
    · refine sl2cToLorentzMat_eq_of_action _ _ fun x => ?_
      ext i j
      fin_cases i <;> fin_cases j <;> apply Complex.ext <;>
        simp [boostXSL2, lorentzBoostX, herm4Vec_eq_matrix, Matrix.mul_apply,
          Matrix.conjTranspose_apply, dotProduct, Fin.sum_univ_two, Fin.sum_univ_four,
          -Complex.ofReal_cosh, -Complex.ofReal_sinh, -Complex.ofReal_pow, hc, hs, hc2] <;>
        (ring_nf; try rw [hc2']; ring)
    · refine sl2cToLorentzMat_eq_of_action _ _ fun x => ?_
      ext i j
      fin_cases i <;> fin_cases j <;> apply Complex.ext <;>
        simp [boostYSL2, lorentzBoostY, herm4Vec_eq_matrix, Matrix.mul_apply,
          Matrix.conjTranspose_apply, dotProduct, Fin.sum_univ_two, Fin.sum_univ_four,
          -Complex.ofReal_cosh, -Complex.ofReal_sinh, -Complex.ofReal_pow, hc, hs, hc2] <;>
        (ring_nf; try rw [hc2']; ring)
    · refine sl2cToLorentzMat_eq_of_action _ _ fun x => ?_
      ext i j
      fin_cases i <;> fin_cases j <;> apply Complex.ext <;>
        simp [boostZSL2, lorentzBoostZ, herm4Vec_eq_matrix, Matrix.mul_apply,
          Matrix.conjTranspose_apply, dotProduct, Fin.sum_univ_two, Fin.sum_univ_four,
          -Complex.ofReal_exp, -Complex.ofReal_pow, hcz, hsz, Real.exp_neg] <;>
        (field_simp [Real.exp_ne_zero]; try ring)
  exact ⟨⟨hcontX, hcontY, hcontZ⟩, h0, hadd, hlift⟩

/-! ### Bundled Proper Orthochronous Lorentz Group `SO⁺(1, 3)` & Full Surjectivity of `SL(2, ℂ) →* SO⁺(1, 3)` -/

lemma eta4Mat_sq : eta4Mat * eta4Mat = 1 := by
  ext μ ν; fin_cases μ <;> fin_cases ν <;>
    simp [eta4Mat, eta4, Matrix.mul_apply, Fin.sum_univ_four]

lemma eta4Mat_transpose : eta4Matᵀ = eta4Mat := by
  simp [eta4Mat]

lemma lorentz_row_col_norms (L : Matrix (Fin 4) (Fin 4) ℝ)
    (hL : Lᵀ * eta4Mat * L = eta4Mat) :
    (eta4Mat * Lᵀ * eta4Mat) * L = 1 ∧
    L * (eta4Mat * Lᵀ * eta4Mat) = 1 ∧
    L * eta4Mat * Lᵀ = eta4Mat ∧
    (L 1 0) ^ 2 + (L 2 0) ^ 2 + (L 3 0) ^ 2 = (L 0 0) ^ 2 - 1 ∧
    (L 0 1) ^ 2 + (L 0 2) ^ 2 + (L 0 3) ^ 2 = (L 0 0) ^ 2 - 1 := by
  have hleft : (eta4Mat * Lᵀ * eta4Mat) * L = 1 := by
    calc (eta4Mat * Lᵀ * eta4Mat) * L
        = eta4Mat * (Lᵀ * eta4Mat * L) := by simp [Matrix.mul_assoc]
      _ = eta4Mat * eta4Mat := by rw [hL]
      _ = 1 := eta4Mat_sq
  have hright : L * (eta4Mat * Lᵀ * eta4Mat) = 1 := mul_eq_one_comm.mp hleft
  have hrow : L * eta4Mat * Lᵀ = eta4Mat := by
    calc L * eta4Mat * Lᵀ
        = (L * (eta4Mat * Lᵀ * eta4Mat)) * eta4Mat := by
            simp [Matrix.mul_assoc, eta4Mat_sq]
      _ = eta4Mat := by rw [hright, one_mul]
  have hcol0 : (L 1 0) ^ 2 + (L 2 0) ^ 2 + (L 3 0) ^ 2 = (L 0 0) ^ 2 - 1 := by
    have h00 := congrFun (congrFun hL 0) 0
    simp [Matrix.mul_apply, Fin.sum_univ_four, eta4Mat, eta4] at h00
    linarith
  have hrow0 : (L 0 1) ^ 2 + (L 0 2) ^ 2 + (L 0 3) ^ 2 = (L 0 0) ^ 2 - 1 := by
    have h00 := congrFun (congrFun hrow 0) 0
    simp [Matrix.mul_apply, Fin.sum_univ_four, eta4Mat, eta4] at h00
    linarith
  exact ⟨hleft, hright, hrow, hcol0, hrow0⟩

/-- Proper orthochronous Lorentz group `SO⁺(1, 3)` as a bundled `Submonoid` of `M₄(ℝ)` (also closed
under Lorentz inverse `L⁻¹ = η Lᵀ η`). -/
def SOPlus13 : Submonoid (Matrix (Fin 4) (Fin 4) ℝ) where
  carrier := { L | Lᵀ * eta4Mat * L = eta4Mat ∧ 1 ≤ L 0 0 ∧ L.det = 1 }
  one_mem' := by simp [Matrix.det_one]
  mul_mem' := by
    intro L₁ L₂ h₁ h₂
    refine ⟨?_, ?_, ?_⟩
    · calc (L₁ * L₂)ᵀ * eta4Mat * (L₁ * L₂)
          = L₂ᵀ * (L₁ᵀ * eta4Mat * L₁) * L₂ := by simp [Matrix.transpose_mul, Matrix.mul_assoc]
        _ = L₂ᵀ * eta4Mat * L₂ := by rw [h₁.1]
        _ = eta4Mat := h₂.1
    · have h1 := (lorentz_row_col_norms L₁ h₁.1).2.2.2.2
      have h2 := (lorentz_row_col_norms L₂ h₂.1).2.2.2.1
      have h00 : (L₁ * L₂) 0 0 =
          L₁ 0 0 * L₂ 0 0 + (L₁ 0 1 * L₂ 1 0 + L₁ 0 2 * L₂ 2 0 + L₁ 0 3 * L₂ 3 0) := by
        simp [Matrix.mul_apply, Fin.sum_univ_four]; ring
      have hlag : (L₁ 0 1 * L₂ 1 0 + L₁ 0 2 * L₂ 2 0 + L₁ 0 3 * L₂ 3 0) ^ 2 ≤
          ((L₁ 0 0) ^ 2 - 1) * ((L₂ 0 0) ^ 2 - 1) := by
        nlinarith [h1, h2,
          sq_nonneg (L₁ 0 1 * L₂ 2 0 - L₁ 0 2 * L₂ 1 0),
          sq_nonneg (L₁ 0 1 * L₂ 3 0 - L₁ 0 3 * L₂ 1 0),
          sq_nonneg (L₁ 0 2 * L₂ 3 0 - L₁ 0 3 * L₂ 2 0)]
      have hbound : ((L₁ 0 0) ^ 2 - 1) * ((L₂ 0 0) ^ 2 - 1) ≤ (L₁ 0 0 * L₂ 0 0 - 1) ^ 2 := by
        nlinarith [sq_nonneg (L₁ 0 0 - L₂ 0 0)]
      have hsq : (L₁ 0 1 * L₂ 1 0 + L₁ 0 2 * L₂ 2 0 + L₁ 0 3 * L₂ 3 0) ^ 2 ≤
          (L₁ 0 0 * L₂ 0 0 - 1) ^ 2 := le_trans hlag hbound
      have hnonneg : 0 ≤ L₁ 0 0 * L₂ 0 0 - 1 := by nlinarith [h₁.2.1, h₂.2.1]
      have hge : -(L₁ 0 0 * L₂ 0 0 - 1) ≤ L₁ 0 1 * L₂ 1 0 + L₁ 0 2 * L₂ 2 0 + L₁ 0 3 * L₂ 3 0 := by
        nlinarith [hsq, hnonneg]
      linarith
    · rw [Matrix.det_mul, h₁.2.2, h₂.2.2, mul_one]

lemma SOPlus13_inv_mem (L : SOPlus13) :
    eta4Mat * L.1ᵀ * eta4Mat ∈ SOPlus13 ∧
    (eta4Mat * L.1ᵀ * eta4Mat) * L.1 = 1 ∧
    L.1 * (eta4Mat * L.1ᵀ * eta4Mat) = 1 := by
  have hrc := lorentz_row_col_norms L.1 L.2.1
  refine ⟨⟨?_, ?_, ?_⟩, hrc.1, hrc.2.1⟩
  · calc (eta4Mat * L.1ᵀ * eta4Mat)ᵀ * eta4Mat * (eta4Mat * L.1ᵀ * eta4Mat)
        = (eta4Mat * L.1 * eta4Mat) * eta4Mat * (eta4Mat * L.1ᵀ * eta4Mat) := by
            simp [Matrix.transpose_mul, eta4Mat_transpose, Matrix.mul_assoc]
      _ = eta4Mat * (L.1 * eta4Mat * L.1ᵀ) * eta4Mat := by
            have h1 : eta4Mat * eta4Mat = 1 := eta4Mat_sq
            calc (eta4Mat * L.1 * eta4Mat) * eta4Mat * (eta4Mat * L.1ᵀ * eta4Mat)
                = eta4Mat * L.1 * (eta4Mat * eta4Mat) * eta4Mat * L.1ᵀ * eta4Mat := by
                    simp [Matrix.mul_assoc]
              _ = eta4Mat * (L.1 * eta4Mat * L.1ᵀ) * eta4Mat := by
                    rw [h1, mul_one]; simp [Matrix.mul_assoc]
      _ = eta4Mat := by rw [hrc.2.2.1, Matrix.mul_assoc, eta4Mat_sq, mul_one]
  · have h00 : (eta4Mat * L.1ᵀ * eta4Mat) 0 0 = L.1 0 0 := by
      simp [Matrix.mul_apply, Fin.sum_univ_four, eta4Mat, eta4]
    rw [h00]; exact L.2.2.1
  · have hdet_eta : eta4Mat.det = -1 := by
      simp [eta4Mat, Matrix.det_diagonal, Fin.prod_univ_four, eta4]
    rw [Matrix.det_mul, Matrix.det_mul, Matrix.det_transpose, hdet_eta, L.2.2.2]
    norm_num

/-- **Bundled Proper Orthochronous Lorentz Double-Cover Homomorphism `SL(2, ℂ) →* SO⁺(1, 3)`:** -/
def sl2cToSOPlus13 : Matrix.SpecialLinearGroup (Fin 2) ℂ →* SOPlus13 where
  toFun A := ⟨sl2cToLorentzMat A.1,
    ⟨(sl2c_in_proper_orthochronous_lorentz A).2.1,
     (sl2c_in_proper_orthochronous_lorentz A).2.2.1,
     (sl2c_in_proper_orthochronous_lorentz A).2.2.2⟩⟩
  map_one' := Subtype.ext sl2cToLorentzMat_one
  map_mul' A B := Subtype.ext (sl2cToLorentzMat_mul A.1 B.1)

lemma continuous_sl2cToSOPlus13 : Continuous sl2cToSOPlus13 :=
  Continuous.subtype_mk (continuous_sl2cToLorentzMat.comp continuous_subtype_val) _

/-- Canonical inclusion `SU(2) ↪ SL(2, ℂ)`. -/
def su2ToSL2C (U : Matrix.specialUnitaryGroup (Fin 2) ℂ) : Matrix.SpecialLinearGroup (Fin 2) ℂ :=
  ⟨U.1, (Matrix.mem_specialUnitaryGroup_iff.mp U.2).2⟩

/-- Pole-safe `SO(3)` rotation constructed from an orthonormal pair `(e₁, e₃)` with `e₂ = e₃ × e₁`. -/
private def so3OfUnitPair (e₁ e₃ : Fin 3 → ℝ)
    (h1 : dotProduct e₁ e₁ = 1) (h3 : dotProduct e₃ e₃ = 1) (h13 : dotProduct e₁ e₃ = 0) :
    Matrix.specialOrthogonalGroup (Fin 3) ℝ :=
  let e₂ := cross3 e₃ e₁
  let R : Matrix (Fin 3) (Fin 3) ℝ := Matrix.of fun i j =>
    match j with
    | 0 => e₁ i
    | 1 => e₂ i
    | 2 => e₃ i
  ⟨R, by
    have h1' : e₁ 0 * e₁ 0 + e₁ 1 * e₁ 1 + e₁ 2 * e₁ 2 = 1 := by
      simpa [dotProduct, Fin.sum_univ_three] using h1
    have h3' : e₃ 0 * e₃ 0 + e₃ 1 * e₃ 1 + e₃ 2 * e₃ 2 = 1 := by
      simpa [dotProduct, Fin.sum_univ_three] using h3
    have h13' : e₁ 0 * e₃ 0 + e₁ 1 * e₃ 1 + e₁ 2 * e₃ 2 = 0 := by
      simpa [dotProduct, Fin.sum_univ_three] using h13
    have h22 : dotProduct e₂ e₂ = 1 := by
      rw [cross3_normSq_lagrange, h3, h1, dotProduct_comm e₃ e₁, h13]; norm_num
    have h21 : dotProduct e₂ e₁ = 0 := by
      simp [e₂, cross3, dotProduct, Fin.sum_univ_three]; ring
    have h23 : dotProduct e₂ e₃ = 0 := by
      simp [e₂, cross3, dotProduct, Fin.sum_univ_three]; ring
    rw [Matrix.mem_specialOrthogonalGroup_iff, Matrix.mem_orthogonalGroup_iff']
    refine ⟨?_, ?_⟩
    · ext i j
      fin_cases i <;> fin_cases j <;>
        simp [R, Matrix.mul_apply, Fin.sum_univ_three]
      · exact h1'
      · simpa [e₂, cross3, dotProduct, Fin.sum_univ_three, mul_comm] using h21
      · exact h13'
      · simpa [e₂, cross3, dotProduct, Fin.sum_univ_three] using h21
      · simpa [dotProduct, Fin.sum_univ_three] using h22
      · simpa [e₂, cross3, dotProduct, Fin.sum_univ_three] using h23
      · simpa [mul_comm] using h13'
      · simpa [e₂, cross3, dotProduct, Fin.sum_univ_three, mul_comm] using h23
      · exact h3'
    · rw [Matrix.det_fin_three]
      simp [R, e₂, cross3]
      nlinarith [h1', h3', h13']⟩

/-- For EVERY `u ∈ ℝ³`, there exists `R ∈ SO(3)` mapping `(0, 0, ‖u‖₂)` to `u`. -/
private lemma exists_so3_align_z (u : Fin 3 → ℝ) :
    ∃ R : Matrix.specialOrthogonalGroup (Fin 3) ℝ,
      R.1 *ᵥ ![0, 0, norm3 u] = u := by
  by_cases hu : u = 0
  · refine ⟨1, ?_⟩
    subst hu
    ext i; fin_cases i <;> simp [norm3, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
  · have hr_pos : 0 < norm3 u := norm3_pos_of_ne_zero u hu
    have hr_ne : norm3 u ≠ 0 := ne_of_gt hr_pos
    let e₃ : Fin 3 → ℝ := (norm3 u)⁻¹ • u
    have h3 : dotProduct e₃ e₃ = 1 := by
      rw [smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul, ← norm3_sq]
      field_simp [hr_ne]
    have hex_e1 : ∃ e₁ : Fin 3 → ℝ, dotProduct e₁ e₁ = 1 ∧ dotProduct e₁ e₃ = 0 := by
      by_cases hp : e₃ 0 ^ 2 + e₃ 1 ^ 2 = 0
      · have h0 : e₃ 0 = 0 := sq_eq_zero_iff.mp (by nlinarith [sq_nonneg (e₃ 0), sq_nonneg (e₃ 1)])
        refine ⟨![1, 0, 0], ?_, ?_⟩
        · simp [dotProduct, Fin.sum_univ_three]
        · simp [dotProduct, Fin.sum_univ_three, h0]
      · have hp_pos : 0 < e₃ 0 ^ 2 + e₃ 1 ^ 2 :=
          lt_of_le_of_ne (by positivity) (Ne.symm hp)
        let p := Real.sqrt (e₃ 0 ^ 2 + e₃ 1 ^ 2)
        have hp_ne : p ≠ 0 := ne_of_gt (Real.sqrt_pos.mpr hp_pos)
        have hp_sq : p ^ 2 = e₃ 0 ^ 2 + e₃ 1 ^ 2 := Real.sq_sqrt (le_of_lt hp_pos)
        refine ⟨![-(e₃ 1) / p, e₃ 0 / p, 0], ?_, ?_⟩
        · simp [dotProduct, Fin.sum_univ_three]
          field_simp [hp_ne]
          linarith [hp_sq]
        · simp [dotProduct, Fin.sum_univ_three]
          ring
    rcases hex_e1 with ⟨e₁, h1, h13⟩
    refine ⟨so3OfUnitPair e₁ e₃ h1 h3 h13, ?_⟩
    ext i
    simp [so3OfUnitPair, e₃, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
    field_simp [hr_ne]

/-- **Full Surjectivity of `sl2cToSOPlus13 : SL(2, ℂ) →* SO⁺(1, 3)` (Cartan `R₁ · B_z(η) · R₂`
Decomposition):** Every proper orthochronous Lorentz transformation `L ∈ SO⁺(1, 3)` is the image
of an explicit `A = U₁ · B_z(η) · U₂ ∈ SL(2, ℂ)`! -/
theorem sl2cToSOPlus13_surjective : Function.Surjective sl2cToSOPlus13 := by
  intro L
  set γ := L.1 0 0
  have hγ : 1 ≤ γ := L.2.2.1
  let u : Fin 3 → ℝ := ![L.1 1 0, L.1 2 0, L.1 3 0]
  set r := norm3 u
  have hr_nonneg : 0 ≤ r := Real.sqrt_nonneg _
  have hr_sq : r ^ 2 = γ ^ 2 - 1 := by
    rw [norm3_sq]
    have hcol := (lorentz_row_col_norms L.1 L.2.1).2.2.2.1
    simpa [u, dotProduct, Fin.sum_univ_three, sq] using hcol
  -- Step 1: Align the spatial boost direction `u` with `+z` via `U₁ ∈ SU(2)` (`su2PauliToSO3` surjective).
  rcases exists_so3_align_z u with ⟨R₁, hR₁⟩
  rcases su2PauliToSO3_surjective_and_kernel.1 R₁ with ⟨U₁, hU₁⟩
  let A₁ := su2ToSL2C U₁
  let L₁ : SOPlus13 := sl2cToSOPlus13 A₁⁻¹ * L
  have hA₁L₁ : sl2cToSOPlus13 A₁ * L₁ = L := by
    simp only [L₁, ← mul_assoc, ← map_mul, mul_inv_cancel, map_one, one_mul]
  have hA₁_act : (sl2cToSOPlus13 A₁).1 *ᵥ ![γ, 0, 0, r] = L.1 *ᵥ ![1, 0, 0, 0] := by
    have hres := sl2c_restricts_to_su2PauliToSO3 U₁
    ext μ
    refine Fin.cases ?_ (fun i => ?_) μ
    · simp only [sl2cToSOPlus13, A₁, su2ToSL2C, Matrix.mulVec, dotProduct,
        MonoidHom.coe_mk, OneHom.coe_mk]
      rw [Fin.sum_univ_succ (n := 3), Fin.sum_univ_succ (n := 3)]
      have htail : (∑ j : Fin 3, sl2cToLorentzMat U₁.1 0 j.succ * (![γ, 0, 0, r] j.succ)) = 0 :=
        Finset.sum_eq_zero fun j _ => by rw [(hres.2.1 j).1, zero_mul]
      have hrtail : (∑ j : Fin 3, L.1 0 j.succ * (![1, 0, 0, 0] j.succ)) = 0 :=
        Finset.sum_eq_zero fun j _ => by fin_cases j <;> simp
      rw [htail, hrtail, hres.1]; simp [γ]
    · simp only [sl2cToSOPlus13, A₁, su2ToSL2C, Matrix.mulVec, dotProduct,
        MonoidHom.coe_mk, OneHom.coe_mk]
      rw [Fin.sum_univ_succ (n := 3), Fin.sum_univ_succ (n := 3)]
      have hrtail : (∑ j : Fin 3, L.1 i.succ j.succ * (![1, 0, 0, 0] j.succ)) = 0 :=
        Finset.sum_eq_zero fun j _ => by fin_cases j <;> simp
      rw [(hres.2.1 i).2, zero_mul, zero_add, hrtail, Matrix.cons_val_zero, mul_one, add_zero]
      have hvec : ∀ j : Fin 3, (![γ, 0, 0, r] : Fin 4 → ℝ) j.succ = (![0, 0, r] : Fin 3 → ℝ) j :=
        fun j => by fin_cases j <;> rfl
      have hsum : (∑ j : Fin 3, sl2cToLorentzMat U₁.1 i.succ j.succ * (![γ, 0, 0, r] j.succ)) =
          ((su2PauliToSO3 U₁).1 *ᵥ ![0, 0, r]) i := by
        simp only [Matrix.mulVec, dotProduct]
        refine Finset.sum_congr rfl fun j _ => by rw [hres.2.2 i j, hvec j]
      rw [hsum, hU₁, hR₁]
      fin_cases i <;> rfl
  have hL₁_col0 : L₁.1 *ᵥ ![1, 0, 0, 0] = ![γ, 0, 0, r] := by
    have hmul : (sl2cToSOPlus13 A₁⁻¹).1 * (sl2cToSOPlus13 A₁).1 = 1 := by
      have : sl2cToSOPlus13 A₁⁻¹ * sl2cToSOPlus13 A₁ = 1 := by
        rw [← map_mul, inv_mul_cancel, map_one]
      exact congrArg Subtype.val this
    calc L₁.1 *ᵥ ![1, 0, 0, 0]
        = (sl2cToSOPlus13 A₁⁻¹).1 *ᵥ (L.1 *ᵥ ![1, 0, 0, 0]) := by
            simp [L₁, Matrix.mulVec_mulVec]
      _ = (sl2cToSOPlus13 A₁⁻¹).1 *ᵥ ((sl2cToSOPlus13 A₁).1 *ᵥ ![γ, 0, 0, r]) := by
            rw [← hA₁_act]
      _ = ![γ, 0, 0, r] := by rw [Matrix.mulVec_mulVec, hmul, Matrix.one_mulVec]
  -- Step 2: Undo the `z`-boost via `boostZSL2 η` with `η = log (γ + r)`.
  have hγr_pos : 0 < γ + r := by linarith
  have hγr_inv : (γ + r)⁻¹ = γ - r := by
    have hprod : (γ + r) * (γ - r) = 1 := by nlinarith [hr_sq]
    exact eq_inv_of_mul_eq_one_right hprod |>.symm
  let η := Real.log (γ + r)
  have hcosh_η : Real.cosh η = γ := by
    rw [Real.cosh_eq, Real.exp_neg, Real.exp_log hγr_pos, hγr_inv]; ring
  have hsinh_η : Real.sinh η = r := by
    rw [Real.sinh_eq, Real.exp_neg, Real.exp_log hγr_pos, hγr_inv]; ring
  let B := boostZSL2 η
  let L₂ : SOPlus13 := sl2cToSOPlus13 B⁻¹ * L₁
  have hBL₂ : sl2cToSOPlus13 B * L₂ = L₁ := by
    simp only [L₂, ← mul_assoc, ← map_mul, mul_inv_cancel, map_one, one_mul]
  have hB_act : (sl2cToSOPlus13 B).1 *ᵥ ![1, 0, 0, 0] = L₁.1 *ᵥ ![1, 0, 0, 0] := by
    rw [hL₁_col0]
    have hBz : (sl2cToSOPlus13 B).1 = lorentzBoostZ η := (sl2c_three_axis_boost_lifts.2.2.2 η).2.2
    rw [hBz]
    ext μ; fin_cases μ <;>
      simp [lorentzBoostZ, Matrix.mulVec, dotProduct, Fin.sum_univ_four, hcosh_η, hsinh_η]
  have hL₂_col0 : L₂.1 *ᵥ ![1, 0, 0, 0] = ![1, 0, 0, 0] := by
    have hmul : (sl2cToSOPlus13 B⁻¹).1 * (sl2cToSOPlus13 B).1 = 1 := by
      have : sl2cToSOPlus13 B⁻¹ * sl2cToSOPlus13 B = 1 := by
        rw [← map_mul, inv_mul_cancel, map_one]
      exact congrArg Subtype.val this
    calc L₂.1 *ᵥ ![1, 0, 0, 0]
        = (sl2cToSOPlus13 B⁻¹).1 *ᵥ (L₁.1 *ᵥ ![1, 0, 0, 0]) := by
            simp [L₂, Matrix.mulVec_mulVec]
      _ = (sl2cToSOPlus13 B⁻¹).1 *ᵥ ((sl2cToSOPlus13 B).1 *ᵥ ![1, 0, 0, 0]) := by
            rw [← hB_act]
      _ = ![1, 0, 0, 0] := by rw [Matrix.mulVec_mulVec, hmul, Matrix.one_mulVec]
  -- Step 3: `L₂` fixes `e₀`, so `L₂` is block-diagonal with `3 × 3` spatial block `R₂ ∈ SO(3)`.
  have hL₂_00 : L₂.1 0 0 = 1 := by
    have := congrFun hL₂_col0 0
    simpa [Matrix.mulVec, dotProduct, Fin.sum_univ_four] using this
  have hL₂_i0 : ∀ i : Fin 3, L₂.1 i.succ 0 = 0 := by
    intro i
    have := congrFun hL₂_col0 i.succ
    fin_cases i <;> simpa [Matrix.mulVec, dotProduct, Fin.sum_univ_four] using this
  have hL₂_0j : ∀ j : Fin 3, L₂.1 0 j.succ = 0 := by
    intro j
    have h0j := congrFun (congrFun L₂.2.1 0) j.succ
    have hlhs : (L₂.1ᵀ * eta4Mat * L₂.1) 0 j.succ = -L₂.1 0 j.succ := by
      rw [Matrix.mul_assoc, Matrix.mul_apply, Fin.sum_univ_succ]
      simp only [Matrix.transpose_apply, eta4Mat, Matrix.diagonal_mul, hL₂_00]
      have htail : (∑ i : Fin 3, L₂.1 i.succ 0 * (eta4 i.succ * L₂.1 i.succ j.succ)) = 0 :=
        Finset.sum_eq_zero fun i _ => by rw [hL₂_i0 i, zero_mul]
      have he0 : eta4 0 = -1 := rfl
      rw [htail, he0]; ring
    have hrhs : eta4Mat 0 j.succ = 0 := by
      simp [eta4Mat, Fin.succ_ne_zero j |>.symm]
    linarith
  let R₂mat : Matrix (Fin 3) (Fin 3) ℝ := Matrix.of fun i j => L₂.1 i.succ j.succ
  have hR₂_mem : R₂mat ∈ Matrix.specialOrthogonalGroup (Fin 3) ℝ := by
    rw [Matrix.mem_specialOrthogonalGroup_iff, Matrix.mem_orthogonalGroup_iff']
    refine ⟨?_, ?_⟩
    · ext i j
      have hij := congrFun (congrFun L₂.2.1 i.succ) j.succ
      have hlhs : (L₂.1ᵀ * eta4Mat * L₂.1) i.succ j.succ = (R₂matᵀ * R₂mat) i j := by
        rw [Matrix.mul_assoc, Matrix.mul_apply, Fin.sum_univ_succ]
        simp only [Matrix.transpose_apply, eta4Mat, Matrix.diagonal_mul, hL₂_0j i, zero_mul, zero_add]
        rw [Matrix.mul_apply]
        refine Finset.sum_congr rfl fun k _ => ?_
        have hek : eta4 k.succ = 1 := by fin_cases k <;> rfl
        rw [hek, one_mul]; rfl
      have hrhs : eta4Mat i.succ j.succ = (1 : Matrix (Fin 3) (Fin 3) ℝ) i j := by
        simp only [eta4Mat, Matrix.diagonal_apply, Matrix.one_apply, Fin.succ_inj]
        by_cases h : i = j
        · subst h; simp only [↓reduceIte]; fin_cases i <;> rfl
        · simp [h]
      rw [← hlhs, hij, hrhs]
    · have hdet4 := L₂.2.2.2
      have h01 : L₂.1 0 1 = 0 := hL₂_0j 0
      have h02 : L₂.1 0 2 = 0 := hL₂_0j 1
      have h03 : L₂.1 0 3 = 0 := hL₂_0j 2
      rw [det_fin_four_eq, hL₂_00, h01, h02, h03] at hdet4
      rw [Matrix.det_fin_three]
      simp only [R₂mat, Matrix.of_apply, Fin.succ_zero_eq_one,
        show (1 : Fin 3).succ = 2 from rfl, show (2 : Fin 3).succ = 3 from rfl]
      linarith
  rcases su2PauliToSO3_surjective_and_kernel.1 ⟨R₂mat, hR₂_mem⟩ with ⟨U₂, hU₂⟩
  let A₂ := su2ToSL2C U₂
  have hA₂_eq : sl2cToSOPlus13 A₂ = L₂ := by
    apply Subtype.ext
    have hres := sl2c_restricts_to_su2PauliToSO3 U₂
    ext μ ν
    refine Fin.cases ?_ (fun i => ?_) μ <;> refine Fin.cases ?_ (fun j => ?_) ν
    · exact hres.1.trans hL₂_00.symm
    · exact (hres.2.1 j).1.trans (hL₂_0j j).symm
    · exact (hres.2.1 i).2.trans (hL₂_i0 i).symm
    · have hij := congrFun (congrFun (congrArg Subtype.val hU₂) i) j
      exact (hres.2.2 i j).trans hij
  refine ⟨A₁ * B * A₂, ?_⟩
  rw [map_mul, map_mul, hA₂_eq, mul_assoc, hBL₂, hA₁L₁]

/-- **Master Packaged Theorem 3 (Module 38 — Full 6-Parameter Surjective Proper Orthochronous
Lorentz Double Cover `sl2cToSOPlus13 : SL(2, ℂ) →* SO⁺(1, 3)`):** -/
theorem sl2c_lorentz_double_cover_kernel_and_boost_rotation_lifts :
    -- (3a) Hermitian 4-vector bijection & Minkowski interval determinant
    ((∀ x : Fin 4 → ℝ, (herm4Vec x)ᴴ = herm4Vec x ∧ vec4OfHerm (herm4Vec x) = x ∧
        (herm4Vec x).det = ((-minkNormSq x : ℝ) : ℂ)) ∧
     (∀ H : Matrix (Fin 2) (Fin 2) ℂ, Hᴴ = H → herm4Vec (vec4OfHerm H) = H)) ∧
    -- (3b) Continuous surjective MonoidHom SL(2,ℂ) →* SO⁺(1,3), nontrivial kernel {±1} & antipodal fibers
    ((∀ (A : Matrix (Fin 2) (Fin 2) ℂ) (x : Fin 4 → ℝ),
        A * herm4Vec x * Aᴴ = herm4Vec (sl2cToLorentzMat A *ᵥ x)) ∧
     Continuous sl2cToSOPlus13 ∧
     Function.Surjective sl2cToSOPlus13 ∧
     (∀ L : SOPlus13, eta4Mat * L.1ᵀ * eta4Mat ∈ SOPlus13 ∧
        (eta4Mat * L.1ᵀ * eta4Mat) * L.1 = 1 ∧ L.1 * (eta4Mat * L.1ᵀ * eta4Mat) = 1) ∧
     (∀ A : Matrix.SpecialLinearGroup (Fin 2) ℂ,
        (∀ x : Fin 4 → ℝ, minkNormSq ((sl2cToSOPlus13 A).1 *ᵥ x) = minkNormSq x) ∧
        (sl2cToSOPlus13 A).1ᵀ * eta4Mat * (sl2cToSOPlus13 A).1 = eta4Mat ∧
        1 ≤ (sl2cToSOPlus13 A).1 0 0 ∧
        (sl2cToSOPlus13 A).1.det = 1) ∧
     (∀ A : Matrix.SpecialLinearGroup (Fin 2) ℂ,
        sl2cToSOPlus13 A = 1 ↔ A.1 = 1 ∨ A.1 = -1) ∧
     ((-1 : Matrix (Fin 2) (Fin 2) ℂ) ≠ 1) ∧
     (∀ A B : Matrix.SpecialLinearGroup (Fin 2) ℂ,
        sl2cToSOPlus13 A = sl2cToSOPlus13 B ↔ A.1 = B.1 ∨ A.1 = -B.1)) ∧
    -- (3c) Exact restriction to Module 36's SU(2) →* SO(3) & continuous 3-axis boost subgroups
    ((∀ U : Matrix.specialUnitaryGroup (Fin 2) ℂ,
        (sl2cToSOPlus13 (su2ToSL2C U)).1 0 0 = 1 ∧
        (∀ i : Fin 3, (sl2cToSOPlus13 (su2ToSL2C U)).1 0 i.succ = 0 ∧
          (sl2cToSOPlus13 (su2ToSL2C U)).1 i.succ 0 = 0) ∧
        (∀ i j : Fin 3, (sl2cToSOPlus13 (su2ToSL2C U)).1 i.succ j.succ = (su2PauliToSO3 U).1 i j)) ∧
     (Continuous boostXSL2 ∧ Continuous boostYSL2 ∧ Continuous boostZSL2) ∧
     ((boostXSL2 0).1 = 1 ∧ (boostYSL2 0).1 = 1 ∧ (boostZSL2 0).1 = 1) ∧
     (∀ η₁ η₂ : ℝ,
        boostXSL2 (η₁ + η₂) = boostXSL2 η₁ * boostXSL2 η₂ ∧
        boostYSL2 (η₁ + η₂) = boostYSL2 η₁ * boostYSL2 η₂ ∧
        boostZSL2 (η₁ + η₂) = boostZSL2 η₁ * boostZSL2 η₂) ∧
     (∀ η : ℝ,
        (sl2cToSOPlus13 (boostXSL2 η)).1 = lorentzBoostX η ∧
        (sl2cToSOPlus13 (boostYSL2 η)).1 = lorentzBoostY η ∧
        (sl2cToSOPlus13 (boostZSL2 η)).1 = lorentzBoostZ η)) :=
  ⟨⟨herm4Vec_properties, herm4Vec_vec4OfHerm⟩,
   ⟨sl2cToLorentzMat_action, continuous_sl2cToSOPlus13, sl2cToSOPlus13_surjective,
    SOPlus13_inv_mem, sl2c_in_proper_orthochronous_lorentz,
    fun A => by simpa [Subtype.ext_iff, sl2cToSOPlus13] using sl2c_lorentz_kernel_and_fibers.1 A,
    su2PauliToSO3_surjective_and_kernel.2.2.2,
    fun A B => by simpa [Subtype.ext_iff, sl2cToSOPlus13] using sl2c_lorentz_kernel_and_fibers.2 A B⟩,
   ⟨sl2c_restricts_to_su2PauliToSO3, sl2c_three_axis_boost_lifts.1,
    sl2c_three_axis_boost_lifts.2.1, sl2c_three_axis_boost_lifts.2.2.1,
    sl2c_three_axis_boost_lifts.2.2.2⟩⟩

end SL2CLorentzDoubleCover

/-! ## Registered Rung-2 NodeMeta Entries -/

section RegisteredNodes

def node_sakharov_log_det_jacobi_derivative_and_vertex_transitive_bridge : NodeMeta :=
  { decl := ``sakharov_log_det_jacobi_derivative_and_vertex_transitive_bridge,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: arbitrary finite real matrices A, B : Matrix ι ι ℝ with IsUnit A.det / 0 < A.det, Module 32 conformalEffectivePotential & sakharovInducedCoshAction on symmetric graphs K, and concrete 2-site symmetric ring Laplacian ring2LaplacianMass + ring2Coupling",
      "SCOPE: exact finite-matrix Jacobi determinant derivative d/dε det(A+εB)|_0 = det(A) Tr(A⁻¹B), moving-basepoint log det and (1/2) log det derivatives, exact equality of 1-loop d/dε ((1/2) log det(A+ε diag(V_conf)))|_0 with Module 32's sakharovInducedCoshAction S₀ K σ whenever A⁻¹ i i = S₀ (vertex-transitive lattice), and explicit SPD 2-site Laplacian witness directly instantiating the 1-loop bridge with nonzero derivative k*S₀/4 > 0 at σ=![0, log 2]; does NOT formalize infinite-volume regularization, Watson-integral S₀, or O(ε²) curvature fluctuations"
    ],
    title := "FINITE-GRAPH 1-LOOP SAKHAROV log det JACOBI DERIVATIVE & EXACT VERTEX-TRANSITIVE BRIDGE TO MODULE 32: proves d/dε det(A+εB)|_0 = det(A) Tr(A⁻¹B), d/dε log det(A+εB) = Tr((A+εB)⁻¹B), and exact equality of d/dε ((1/2) log det(A+ε diag(V_conf)))|_0 with Module 32's sakharovInducedCoshAction S₀ K σ on any vertex-transitive Green's function A⁻¹ i i = S₀, plus a certified SPD 2-site witness with nonzero derivative",
    paper := "Foundation/Rung2_Matter_3D/SakharovLogDetReggeSchlafliAndLorentzCover.lean (Module 38, Part 1)" }

def node_discrete_gauss_bonnet_tetrahedron_schlafli_and_regge_variation : NodeMeta :=
  { decl := ``discrete_gauss_bonnet_tetrahedron_schlafli_and_regge_variation,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: closed finite triangulated 2-manifolds (V, E, F) with 3|F|=2E, bare 4-vertex positively oriented 3D Euclidean tetrahedra v : Fin 4 → ℝ → (Fin 3 → ℝ) (tetSignedVol6 > 0), exact interior dihedral angles arccos(-(n_i·n_j)), and closed finite 3D simplicial complexes (V, E, T) with Regge action ∑ ℓ_e ε_e",
      "SCOPE: exact 2D discrete Gauss–Bonnet ∑ ε_v = 2π(|V|-E+|F|) + topological invariance + injective-face S² tetrahedron witness, first-principles 3D Euclidean tetrahedron Schläfli differential identity d/dt(∑ ℓ_e(t₀) θ_e(t))|_t₀ = 0 proved directly from 4-vertex coordinates (+ unitCornerTet interior dihedral angles π/2, arccos(1/√3) and nontrivial deformation θ'_{01} = -1/(3√2) ≠ 0 canceling to 0), abstract 3D Regge variation AND direct coordinate-to-Regge bridge regge_3d_action_variation_from_vertex_coords feeding tetrahedron_schlafli_identity into d/dt(∑ ℓ_e ε_e) = ∑ ℓ'_e ε_e; does NOT formalize 4D Regge triangle-hinge calculus, boundary GHY terms, or Pachner-move dynamics"
    ],
    title := "2D DISCRETE GAUSS–BONNET, FIRST-PRINCIPLES 3D EUCLIDEAN TETRAHEDRON SCHLÄFLI IDENTITY & DIRECT COORDINATE-TO-REGGE–EINSTEIN VARIATION: proves exact 2D Gauss–Bonnet ∑ ε_v = 2πχ and topological invariance, proves the exact 3D tetrahedron Schläfli identity ∑ ℓ_e θ'_e = 0 directly from bare 4-vertex coordinates with interior dihedral & nontrivial deformation witnesses, and feeds it directly into closed 3D Regge–Einstein action variation d/dt(∑ ℓ_e ε_e) = ∑ ℓ'_e ε_e",
    paper := "Foundation/Rung2_Matter_3D/SakharovLogDetReggeSchlafliAndLorentzCover.lean (Module 38, Part 2)" }

def node_sl2c_lorentz_double_cover_kernel_and_boost_rotation_lifts : NodeMeta :=
  { decl := ``sl2c_lorentz_double_cover_kernel_and_boost_rotation_lifts,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: Hermitian 2×2 Minkowski representation herm4Vec x = x₀ I + pauliVec x⃗ (atop Module 36 Dirac/pauliVec & Module 37 eta4/minkNormSq), bundled proper orthochronous Lorentz group SOPlus13 (with Lorentz inverse η Lᵀ η), bundled MonoidHom sl2cToSOPlus13 : SL(2,ℂ) →* SOPlus13 (from unbundled sl2cToLorentzMat : M₂(ℂ) → M₄(ℝ)), Module 36 su2PauliToSO3, and 3-axis boost subgroups boostXSL2/Y/Z",
      "SCOPE: exact ℝ⁴ ↔ Herm₂(ℂ) bijection with det(herm4Vec x) = -minkNormSq x, continuous SURJECTIVE MonoidHom sl2cToSOPlus13 : SL(2,ℂ) →* SOPlus13 (Lᵀ η L = η, 1 ≤ L 0 0, L.det = 1 via Bruhat factorization; full surjectivity onto all of SO⁺(1,3) via Cartan R₁·B_z(η)·R₂ decomposition), exact nontrivial kernel {1,-1} (-1 ≠ 1) & antipodal fibers, exact restriction to Module 36's su2PauliToSO3 on SU(2), and continuous 3-axis boost subgroup lifts; does NOT formalize Mathlib's topological IsCoveringMap or relativistic 4-spinor QFT"
    ],
    title := "FULL 6-PARAMETER SURJECTIVE PROPER ORTHOCHRONOUS LORENTZ DOUBLE COVER sl2cToSOPlus13 : SL(2,ℂ) →* SO⁺(1,3): proves herm4Vec bijection and det = -minkNormSq, proves bundled sl2cToSOPlus13 : SL(2,ℂ) →* SOPlus13 is a continuous surjective group homomorphism (Bruhat L.det = 1 + Cartan R₁·B_z(η)·R₂ surjectivity) with exact nontrivial kernel {±1} and antipodal fibers, proves exact restriction to Module 36's SU(2) →* SO(3), and certifies continuous 1-parameter boost lifts along all three spatial axes",
    paper := "Foundation/Rung2_Matter_3D/SakharovLogDetReggeSchlafliAndLorentzCover.lean (Module 38, Part 3)" }

end RegisteredNodes

end

end Foundation.Rung2.SakharovLogDetReggeSchlafliAndLorentzCover
