/-
Rung 0 (substrate) — UNIVERSAL COUPLING MANIFOLD: O(E) GAUGE INVARIANCE,
SITEWISE CONSTRAINED RIEMANNIAN GRADIENT OF DIRICHLET ENERGY, SPINE-ROOTED
UNIT-QUATERNION / SU(2) VECTOR-FIELD BRIDGE, AND GRAM-RIGID COUPLING-GRAPH ISOMETRY.

This module bridges weighted coupling graphs and vector Dirichlet energy
(`CouplingLaplacianPlatonic`) through the coupled Lohe / vector Kuramoto vector fields
(`BridgeLohe`, `GeneralizedDirectedLoheField`, `SpineSU2`) to linear-isometry Gram
rigidity (`PlatonicProcrustes`, `OrthogonalHubFactorization`, `PlatonicOscillatorBridge`).

SIGN CONVENTION (read carefully):
- Inheriting `BridgeLohe.loheVelocity z g = -tangentProj z g`, the operator
  `coupledLoheGradField K z k := loheVelocity (z k) (∑ j, K k j • z j)` equals
  `+tangentProj (z k) (vectorLaplacianApply K z k)` on unit states (`⟪z k, z k⟫ = 1`);
  for row-`k`-symmetric `K` (`∀ j, K k j = K j k`), unit `z k`, and `[CompleteSpace E]`,
  it is **HALF the sitewise constrained Riemannian gradient (UPHILL direction) of
  `couplingDirichletEnergy K`** at `z k`.
- Its negative, `coupledLoheDescentField K z k := -coupledLoheGradField K z k =
  generalizedDirectedLoheField (fun _ => K) id z k = +tangentProj (z k) (∑ j, K k j • z j)`,
  is for row-`k`-symmetric `K`, unit `z k`, and `[CompleteSpace E]` the **DOWNHILL
  Dirichlet-descent direction (synchronizing for `K ≥ 0`)** at `z k`.
- For row-`k`-symmetric `K : Coupling (Fin n)` (`∀ j, K.K k j = K.K j k`) and
  unit-amplitude quaternion-realized `SU(2)` states (`SpineSU2.ofQuat q hq 1`),
  `SpineSU2.su2Flow K (ofQuat q hq 1) k = toMatrixℂ ((-2) • coupledLoheGradRHS (Kr K) q k) =
  toMatrixℂ (-t)`, where `t` is the unique sitewise constrained gradient of
  `couplingDirichletEnergy (Kr K)` at `q k` (descending `couplingDirichletEnergy` and
  `su2Energy`).
- Legacy names `coupledLoheField` and `coupledLoheRHS` (and `@[deprecated]` theorem aliases)
  are retained as definitional aliases for `coupledLoheGradField` and `coupledLoheGradRHS`.

WHAT IS PROVEN (kernel-checked; zero `sorry`, standard axioms only):
1. **Linear-Isometry Gauge Invariance & Coupled Gradient/Descent Vector Fields:**
   - `couplingDirichletEnergy_linearIsometry`, `couplingLoheHamiltonian_linearIsometry`,
     `repulsiveLoheHamiltonian_linearIsometry` (and unregistered `…_linearIsometryEquiv`
     corollaries):
     Every linear isometry `R : E →ₗᵢ[ℝ] F` (not necessarily surjective) preserves
     Dirichlet energy, Lohe Hamiltonian, and the uniform-repulsion polar-order Hamiltonian
     for every `γ : ℝ`.
   - `coupledLoheGradField`, `coupledLoheDescentField`,
     `coupledLoheDescentField_eq_generalizedDirectedLoheField`,
     `coupledLoheGradField_eq_neg_generalizedDirectedLoheField`,
     `coupledLoheGradField_eq_tangentProj_vectorLaplacian`,
     `coupledLoheGradField_tangent`, `coupledLoheGradField_linearIsometry`
     (plus unregistered `Equiv` corollary `coupledLoheGradField_linearIsometryEquiv`),
     & `coe_coupledLoheGradField_submodule`:
     Proves tangency to the unit sphere `S(E)`, linear-isometry equivariance,
     exact equality with `tangentProj (z i) (vectorLaplacianApply K z i)` on unit states,
     coercion compatibility between a subspace `W ≤ E` and ambient `E`, and sign-exact
     identities linking `coupledLoheDescentField = -coupledLoheGradField = generalizedDirectedLoheField`.
2. **Static Sitewise Constrained Riemannian Gradient of `couplingDirichletEnergy` on `S(E)`:**
   - `couplingDirichletEnergy_update_expansion` & `hasGradientAt_couplingDirichletEnergy_update`:
     For row-`k`-symmetric `K`, the exact sitewise expansion holds and (on `[CompleteSpace E]`)
     the ambient Fréchet gradient of `x ↦ couplingDirichletEnergy K (Function.update z k x)`
     at `z k` is `2 • vectorLaplacianApply K z k`.
   - `isConstrainedGradientFor_unique`,
     `couplingDirichletEnergy_constrainedGradient_eq_two_coupledLoheField`,
     `couplingDirichletEnergy_constrainedGradient_iff`, &
     `couplingDirichletEnergy_descent_eq_two_directedLohe`:
     On the unit sphere `‖z k‖ = 1` (with `[CompleteSpace E]` and row-`k`-symmetric `K`),
     `t` is a constrained gradient (`IsConstrainedGradientFor`) of `couplingDirichletEnergy K`
     at `z k` IF AND ONLY IF `t = 2 • coupledLoheGradField K z k`, so its downhill descent
     direction is `-t = 2 • coupledLoheDescentField K z k = 2 • generalizedDirectedLoheField (fun _ => K) id z k`.
3. **Spine-Rooted Unit-Quaternion (`S³ ⊂ ℍ`) & `SpineSU2.su2Flow` Bridges (`root := .rooted`):**
   - `coupledLoheGradRHS K z i := loheRHS (z i) (∑ j, K i j • z j)`:
     Matches `coupledLoheGradField` on unit quaternions (`coupledLoheGradRHS_eq_coupledLoheGradField`),
     is tangent (`coupledLoheGradRHS_tangent`), is `O(4)`-equivariant
     (`coupledLoheGradRHS_linearIsometryEquiv`, giving pairwise and hub-chart intertwining
     for any linear isometry), and for any inverse-consistent, zero-triangle-holonomy family
     `R : μ → μ → (ℍ ≃ₗᵢ[ℝ] ℍ)` factors through a hub `U` (unique up to global `O(4)`) so
     that transfers decompose through `U` and `R`-related unit configurations yield identical
     hub-frame velocities (`isometryHub_intertwines_coupledLoheRHS`).
   - `su2Flow_ofQuat_unit_eq_coupledLoheRHS` &
     `su2Flow_ofQuat_unit_eq_neg_constrainedGradient_dirichlet`:
     For row-`k`-symmetric `K : Coupling (Fin n)` and unit-amplitude quaternion states
     `ofQuat q hq 1`, `SpineSU2.su2Flow` equals `toMatrixℂ ((-2) • coupledLoheGradRHS (Kr K) q k)`
     and equals `toMatrixℂ (-t)` where `t` is the unique sitewise constrained gradient of
     `couplingDirichletEnergy (Kr K)` at `q k`.
4. **Coupling-Graph Isomorphism, Ambient `O(4)` Extension, & Gram-Rigid Field Intertwining:**
   - `couplingIsomorphism_intertwines_energies_and_lohe` &
     `couplingIsomorphism_intertwines_energies_and_loheRHS` (both `.mathematics`, pure
     node-relabeling equivariance on a fixed substrate):
     Any graph isomorphism `σ : ι ≃ κ` (`∀ i j, K' (σ i) (σ j) = K i j`) preserves
     `couplingDegreeSum`, `couplingDirichletEnergy`, `couplingLoheHamiltonian`, and the
     uniform-repulsion Hamiltonian, and intertwines `coupledLoheGradField` / `coupledLoheGradRHS`.
   - `exists_ambient_isometry_extending_submodule` &
     `exists_ambient_quat_isometry_of_gram_eq` (both `.mathematics`):
     In any finite-dimensional real inner-product space `E` (and in `ℍ`, `dim = 4`), extends
     any subspace isometry (or span isometry from Gram equality) to an ambient linear isometry
     `R : E ≃ₗᵢ[ℝ] E` / `R : ℍ ≃ₗᵢ[ℝ] ℍ` (unique on `span(range a)`, non-unique on its
     orthogonal complement when the span is proper).
   - `universal_coupling_manifold_isometry` (`.mathematics`):
     Combines coupling-graph isomorphism with `PlatonicProcrustes` Gram rigidity across
     arbitrary real inner-product spaces `E, F`:
     (1) there exists a UNIQUE (`∃!`) linear isometry `R : span(range a) ≃ₗᵢ[ℝ] span(range b)`
         mapping `a i ↦ b (σ i)`;
     (2) `a` and `b` have identical Dirichlet, Lohe, and uniform-repulsion energies;
     (3) every span linear isometry (in particular that unique `R`; Gram data is used only
         for clauses 1–2) intertwines the **entire** vector field `coupledLoheGradField`
         across ALL configurations `z : ι → span(range a)`.
   - `universal_coupling_manifold_isometry_loheRHS_of_gram` &
     `universal_coupling_manifold_isometry_loheRHS` (both `.rooted`):
     In finite-dimensional `ℍ`, pairs the ambient `O(4)` linear isometry `R : ℍ ≃ₗᵢ[ℝ] ℍ`
     mapping `a i ↦ b (σ i)` with preservation of all coupling energies and field-level
     intertwining of spine-rooted `coupledLoheGradRHS` across ALL unit quaternion
     configurations `z : ι → ℍ` (intertwining holds for every ambient `R`; Gram data supplies
     existence of `R` matching `a` to `b ∘ σ`).

HARD BOUNDARY (do not round up):
- Proves exact finite-graph algebraic symmetries, STATIC sitewise constrained gradients
  (one site varied while all other sites are held fixed; NO ODE existence/uniqueness, NO
  product-manifold Riemannian gradient, and NO trajectory flow), coupling-graph relabeling,
  and Gram-rigid linear-isometry intertwining.
- Linear isometries `E ≃ₗᵢ[ℝ] E` and `ℍ ≃ₗᵢ[ℝ] ℍ` belong to the full orthogonal group
  `O(E)` / `O(4)` (reflections included), NOT exclusively proper rotations.
- `ℍ` is a 4-dimensional real division algebra, isometric to `ℝ⁴` as a real inner-product
  space; ONLY the unit quaternions `S³ ⊂ ℍ` (`‖q‖ = 1` / `⟪q, q⟫ = 1`) are isomorphic as a
  group to `SU(2)` via `Quaternion.toMatrixℂ` (`SpineSU2.ofQuat`).
- `IsConstrainedGradientFor f x t` (`Foundation.Upstream.SphereGradient`) is defined using
  `fderiv ℝ f x` (which returns the junk value `0` if `f` is non-differentiable); every
  application here is backed by an explicit `HasGradientAt` proof
  (`hasGradientAt_couplingDirichletEnergy_update`).
- Partial modelling correspondence to `universal_plm_manifold.md` Theorem 8.1: ONLY the
  finite-graph coupling-isomorphism and Gram-rigid linear-isometry core is formalized here;
  Fenichel slow-manifold persistence (`O(ε)` adiabatic shadowing), continuous-time ODE
  flows, and empirical SGD convergence to exact Gram equality are NOT formalized (flagged
  in `NodeMeta.imports` on the corresponding nodes).
- `NodeMeta.imports := []` on all other nodes follows `Foundation/Meta.lean` L58–59.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.GeneralizedDirectedLoheField
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.OrthogonalHubFactorization
import Foundation.Rung0_Substrate.PlatonicProcrustes
import Foundation.Rung0_Substrate.PlatonicOscillatorBridge
import Foundation.Rung0_Substrate.CouplingLaplacianPlatonic

namespace Foundation.Rung0.UniversalCouplingManifold

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.OrthogonalHub
open Foundation.Rung0.PlatonicProcrustes
open Foundation.Rung0.PlatonicOscillatorBridge
open Foundation.Rung0.CouplingLaplacianPlatonic
open scoped RealInnerProductSpace Quaternion

/-! ## 1. Linear-Isometry Gauge Invariance & Coupled Gradient / Descent Vector Fields -/

section GaugeInvarianceAndLoheField

variable {ι E F : Type*} [Fintype ι]
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- Every linear isometry `R : E →ₗᵢ[ℝ] F` (not necessarily surjective) preserves
`couplingDirichletEnergy K`. -/
theorem couplingDirichletEnergy_linearIsometry
    (R : E →ₗᵢ[ℝ] F) (K : ι → ι → ℝ) (z : ι → E) :
    couplingDirichletEnergy K (fun i => R (z i)) = couplingDirichletEnergy K z := by
  unfold couplingDirichletEnergy
  congr 1
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [← map_sub, R.norm_map]

/-- Every linear isometry equivalence `R : E ≃ₗᵢ[ℝ] F` preserves `couplingDirichletEnergy K`. -/
theorem couplingDirichletEnergy_linearIsometryEquiv
    (R : E ≃ₗᵢ[ℝ] F) (K : ι → ι → ℝ) (z : ι → E) :
    couplingDirichletEnergy K (fun i => R (z i)) = couplingDirichletEnergy K z :=
  couplingDirichletEnergy_linearIsometry R.toLinearIsometry K z

/-- Every linear isometry `R : E →ₗᵢ[ℝ] F` preserves `couplingLoheHamiltonian K`. -/
theorem couplingLoheHamiltonian_linearIsometry
    (R : E →ₗᵢ[ℝ] F) (K : ι → ι → ℝ) (z : ι → E) :
    couplingLoheHamiltonian K (fun i => R (z i)) = couplingLoheHamiltonian K z := by
  unfold couplingLoheHamiltonian
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [R.inner_map_map]

/-- Every linear isometry equivalence `R : E ≃ₗᵢ[ℝ] F` preserves `couplingLoheHamiltonian K`. -/
theorem couplingLoheHamiltonian_linearIsometryEquiv
    (R : E ≃ₗᵢ[ℝ] F) (K : ι → ι → ℝ) (z : ι → E) :
    couplingLoheHamiltonian K (fun i => R (z i)) = couplingLoheHamiltonian K z :=
  couplingLoheHamiltonian_linearIsometry R.toLinearIsometry K z

/-- Every linear isometry `R : E →ₗᵢ[ℝ] F` preserves the uniform-repulsion polar-order
Hamiltonian `couplingLoheHamiltonian (centeredCoupling K γ)` for every `γ : ℝ`. -/
theorem repulsiveLoheHamiltonian_linearIsometry
    (R : E →ₗᵢ[ℝ] F) (K : ι → ι → ℝ) (γ : ℝ) (z : ι → E) :
    couplingLoheHamiltonian (centeredCoupling K γ) (fun i => R (z i)) =
      couplingLoheHamiltonian (centeredCoupling K γ) z :=
  couplingLoheHamiltonian_linearIsometry R (centeredCoupling K γ) z

/-- Equivalence form of `repulsiveLoheHamiltonian_linearIsometry`. -/
theorem repulsiveLoheHamiltonian_linearIsometryEquiv
    (R : E ≃ₗᵢ[ℝ] F) (K : ι → ι → ℝ) (γ : ℝ) (z : ι → E) :
    couplingLoheHamiltonian (centeredCoupling K γ) (fun i => R (z i)) =
      couplingLoheHamiltonian (centeredCoupling K γ) z :=
  repulsiveLoheHamiltonian_linearIsometry R.toLinearIsometry K γ z

/-- **Coupled Dirichlet Half-Gradient Field** (`coupledLoheGradField`):
  `coupledLoheGradField K z i := loheVelocity (z i) (∑ j, K i j • z j) = -tangentProj (z i) (∑ j, K i j • z j)`.
SIGN WARNING: on unit states (`⟪z i, z i⟫ = 1`), `coupledLoheGradField K z i = +tangentProj (z i) (vectorLaplacianApply K z i)`;
for row-`i`-symmetric `K` (`∀ j, K i j = K j i`), unit `z i`, and `[CompleteSpace E]`, it is
HALF the sitewise constrained Riemannian gradient (UPHILL in `couplingDirichletEnergy`),
i.e. the NEGATIVE of the synchronizing Lohe descent field `coupledLoheDescentField`. -/
noncomputable def coupledLoheGradField (K : ι → ι → ℝ) (z : ι → E) (i : ι) : E :=
  loheVelocity (z i) (∑ j, K i j • z j)

/-- Backward-compatible alias for `coupledLoheGradField` (note: uphill Dirichlet half-gradient). -/
noncomputable abbrev coupledLoheField (K : ι → ι → ℝ) (z : ι → E) (i : ι) : E :=
  coupledLoheGradField K z i

/-- **Coupled Dirichlet Descent Vector Field** (synchronizing for `K ≥ 0`):
  `coupledLoheDescentField K z i := -coupledLoheGradField K z i = tangentProj (z i) (∑ j, K i j • z j)`.
For row-`i`-symmetric `K` (`∀ j, K i j = K j i`), unit `z i` (`‖z i‖ = 1`), and `[CompleteSpace E]`,
points DOWNHILL in `couplingDirichletEnergy` (matching `generalizedDirectedLoheField (fun _ => K) id z i`). -/
noncomputable def coupledLoheDescentField (K : ι → ι → ℝ) (z : ι → E) (i : ι) : E :=
  - coupledLoheGradField K z i

/-- Definitional bridge to `BridgeLohe.loheVelocity`. -/
theorem coupledLoheField_eq_loheVelocity (K : ι → ι → ℝ) (z : ι → E) (i : ι) :
    coupledLoheGradField K z i = loheVelocity (z i) (∑ j, K i j • z j) :=
  rfl

/-- Exact bridge: `coupledLoheDescentField K = generalizedDirectedLoheField (fun _ => K) id`. -/
theorem coupledLoheDescentField_eq_generalizedDirectedLoheField
    (K : ι → ι → ℝ) (z : ι → E) (i : ι) :
    coupledLoheDescentField K z i =
      generalizedDirectedLoheField (fun _ => K) (fun _ _ => ContinuousLinearMap.id ℝ E) z i := by
  unfold coupledLoheDescentField coupledLoheGradField loheVelocity
    generalizedDirectedLoheField directedMatrixCoupling
  simp only [ContinuousLinearMap.id_apply, neg_neg]

/-- Sign-explicit bridge: `coupledLoheGradField K = -generalizedDirectedLoheField (fun _ => K) id`. -/
theorem coupledLoheGradField_eq_neg_generalizedDirectedLoheField
    (K : ι → ι → ℝ) (z : ι → E) (i : ι) :
    coupledLoheGradField K z i =
      - generalizedDirectedLoheField (fun _ => K) (fun _ _ => ContinuousLinearMap.id ℝ E) z i := by
  unfold coupledLoheGradField loheVelocity generalizedDirectedLoheField directedMatrixCoupling
  simp only [ContinuousLinearMap.id_apply]

@[deprecated coupledLoheGradField_eq_neg_generalizedDirectedLoheField (since := "2026-11-26")]
alias coupledLoheField_eq_neg_generalizedDirectedLoheField :=
  coupledLoheGradField_eq_neg_generalizedDirectedLoheField

/-- Equivalent sign-absorbed form: `coupledLoheGradField K` equals `generalizedDirectedLoheField`
with weights `-K` and identity transport. -/
theorem coupledLoheField_eq_generalizedDirectedLoheField_neg
    (K : ι → ι → ℝ) (z : ι → E) (i : ι) :
    coupledLoheGradField K z i =
      generalizedDirectedLoheField (fun _ p q => -(K p q))
        (fun _ _ => ContinuousLinearMap.id ℝ E) z i := by
  unfold coupledLoheGradField loheVelocity generalizedDirectedLoheField
    directedMatrixCoupling tangentProj
  simp only [ContinuousLinearMap.id_apply, neg_smul, Finset.sum_neg_distrib, inner_neg_left,
    neg_sub]
  abel

/-- **Exact Laplacian–Lohe Tangent Equivalence on `S(E)`.**
On any unit state `⟪z i, z i⟫ = 1`, the radial degree term `(∑ j, K i j) • z i` of the vector
graph Laplacian is annihilated by `tangentProj (z i)`, so `coupledLoheGradField K z i` equals
the unit-sphere tangent projection of `vectorLaplacianApply K z i`. -/
theorem coupledLoheGradField_eq_tangentProj_vectorLaplacian
    (K : ι → ι → ℝ) (z : ι → E) (i : ι) (hi : inner ℝ (z i) (z i) = 1) :
    coupledLoheGradField K z i = tangentProj (z i) (vectorLaplacianApply K z i) := by
  have hlap : vectorLaplacianApply K z i = (∑ j, K i j) • z i - ∑ j, K i j • z j := by
    unfold vectorLaplacianApply
    simp_rw [smul_sub, Finset.sum_sub_distrib, ← Finset.sum_smul]
  rw [hlap]
  unfold coupledLoheGradField loheVelocity tangentProj
  rw [inner_sub_left, real_inner_smul_left, hi, mul_one, sub_smul]
  abel

@[deprecated coupledLoheGradField_eq_tangentProj_vectorLaplacian (since := "2026-11-26")]
alias coupledLoheField_eq_tangentProj_vectorLaplacian :=
  coupledLoheGradField_eq_tangentProj_vectorLaplacian

/-- **Tangency to the Unit Sphere `S(E)`.**
Whenever `⟪z i, z i⟫ = 1`, `coupledLoheGradField K z i` (and `coupledLoheDescentField K z i`)
is orthogonal to `z i`. -/
theorem coupledLoheGradField_tangent
    (K : ι → ι → ℝ) (z : ι → E) (i : ι) (hi : inner ℝ (z i) (z i) = 1) :
    inner ℝ (coupledLoheGradField K z i) (z i) = 0 := by
  unfold coupledLoheGradField loheVelocity
  rw [inner_neg_left, tangentProj_tangent _ _ hi, neg_zero]

@[deprecated coupledLoheGradField_tangent (since := "2026-11-26")]
alias coupledLoheField_tangent := coupledLoheGradField_tangent

/-- **Linear-Isometry Equivariance of `coupledLoheGradField`.**
`coupledLoheGradField K` is equivariant under EVERY linear isometry `R : E →ₗᵢ[ℝ] F`
(not necessarily surjective). -/
theorem coupledLoheGradField_linearIsometry
    (R : E →ₗᵢ[ℝ] F) (K : ι → ι → ℝ) (z : ι → E) (i : ι) :
    R (coupledLoheGradField K z i) = coupledLoheGradField K (fun j => R (z j)) i := by
  unfold coupledLoheGradField loheVelocity tangentProj
  rw [map_neg, map_sub, map_smul, map_sum]
  have hsum : (∑ j, R (K i j • z j)) = ∑ j, K i j • R (z j) :=
    Finset.sum_congr rfl fun j _ => map_smul R (K i j) (z j)
  rw [← R.inner_map_map (∑ j, K i j • z j) (z i), map_sum, hsum]

@[deprecated coupledLoheGradField_linearIsometry (since := "2026-11-26")]
alias coupledLoheField_linearIsometry := coupledLoheGradField_linearIsometry

/-- Equivalence form of `coupledLoheGradField_linearIsometry`. -/
theorem coupledLoheGradField_linearIsometryEquiv
    (R : E ≃ₗᵢ[ℝ] F) (K : ι → ι → ℝ) (z : ι → E) (i : ι) :
    R (coupledLoheGradField K z i) = coupledLoheGradField K (fun j => R (z j)) i :=
  coupledLoheGradField_linearIsometry R.toLinearIsometry K z i

@[deprecated coupledLoheGradField_linearIsometryEquiv (since := "2026-11-26")]
alias coupledLoheField_linearIsometryEquiv := coupledLoheGradField_linearIsometryEquiv

/-- **Subspace-to-Ambient Coercion Compatibility.**
Evaluating `coupledLoheGradField K` inside any submodule `W : Submodule ℝ E` and coercing
to ambient `E` equals evaluating `coupledLoheGradField K` directly in `E` (since the
inclusion `W →ₗᵢ[ℝ] E` is a linear isometry). -/
theorem coe_coupledLoheGradField_submodule
    (W : Submodule ℝ E) (K : ι → ι → ℝ) (z : ι → W) (i : ι) :
    ((coupledLoheGradField K z i : W) : E) =
      coupledLoheGradField K (fun j => (z j : E)) i :=
  coupledLoheGradField_linearIsometry W.subtypeₗᵢ K z i

@[deprecated coe_coupledLoheGradField_submodule (since := "2026-11-26")]
alias coe_coupledLoheField_submodule := coe_coupledLoheGradField_submodule

end GaugeInvarianceAndLoheField

/-! ## 2. Static Sitewise Constrained Riemannian Gradient of `couplingDirichletEnergy` on `S(E)` -/

section DirichletSitewiseGradient

variable {ι E : Type*} [Fintype ι] [DecidableEq ι]
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **Uniqueness of `InnerProductSpace.IsConstrainedGradientFor`.**
Any two tangent Riesz vectors `t₁, t₂` satisfying `IsConstrainedGradientFor f x` coincide.
(Note: `IsConstrainedGradientFor` is defined via `fderiv ℝ f x`, which is junk `0` when `f`
is non-differentiable; downstream theorems below prove differentiability via `HasGradientAt`.) -/
theorem isConstrainedGradientFor_unique {f : E → ℝ} {x t₁ t₂ : E}
    (h1 : InnerProductSpace.IsConstrainedGradientFor f x t₁)
    (h2 : InnerProductSpace.IsConstrainedGradientFor f x t₂) :
    t₁ = t₂ := by
  have hdiff_tan : inner ℝ x (t₁ - t₂) = 0 := by
    rw [inner_sub_right, h1.1, h2.1, sub_zero]
  have hzero : inner ℝ (t₁ - t₂) (t₁ - t₂) = 0 := by
    rw [inner_sub_left, h1.2 _ hdiff_tan, h2.2 _ hdiff_tan, sub_self]
  exact sub_eq_zero.mp ((inner_self_eq_zero (𝕜 := ℝ)).mp hzero)

/-- Exact all-orders sitewise perturbation expansion of `couplingDirichletEnergy K` under
row-`k`-symmetric couplings (`∀ j, K k j = K j k`). The linear term is
`2 ⟪(L_K z)_k, v⟫` and the exact quadratic remainder is `((∑ j, K k j) - K k k) * ‖v‖²`. -/
theorem couplingDirichletEnergy_update_expansion
    (K : ι → ι → ℝ) (z : ι → E) (k : ι)
    (hK : ∀ j, K k j = K j k) (v : E) :
    couplingDirichletEnergy K (Function.update z k (z k + v)) =
      couplingDirichletEnergy K z +
        2 * inner ℝ (vectorLaplacianApply K z k) v +
        ((∑ j, K k j) - K k k) * ‖v‖ ^ 2 := by
  have hupd : ∀ j, Function.update z k (z k + v) j = z j + (if j = k then v else 0) := by
    intro j
    rcases eq_or_ne j k with hj | hj
    · subst hj; simp
    · simp [hj]
  have hpair : ∀ a b : ι,
      K a b * ‖Function.update z k (z k + v) a - Function.update z k (z k + v) b‖ ^ 2 =
        K a b * ‖z a - z b‖ ^ 2 +
        (if a = k ∧ b ≠ k then K a b * (2 * inner ℝ (z a - z b) v + ‖v‖ ^ 2) else 0) +
        (if a ≠ k ∧ b = k then K a b * (2 * inner ℝ (z b - z a) v + ‖v‖ ^ 2) else 0) := by
    intro a b
    rw [hupd a, hupd b]
    by_cases ha : a = k
    · by_cases hb : b = k
      · subst ha; subst hb; simp
      · simp only [ha, hb, ne_eq, not_false_eq_true, and_self, if_true, not_true_eq_false,
          if_false, add_zero]
        have hsub : z k + v - z b = (z k - z b) + v := by abel
        rw [hsub, norm_add_sq_real]
        ring
    · by_cases hb : b = k
      · simp only [ha, hb, ne_eq, not_false_eq_true, and_self, if_true, false_and, if_false,
          add_zero]
        have hsub : z a - (z k + v) = -((z k - z a) + v) := by abel
        rw [hsub, norm_neg, norm_add_sq_real, norm_sub_rev (z a) (z k)]
        ring
      · simp [ha, hb]
  have hS1 :
      (∑ a : ι, ∑ b : ι,
        if a = k ∧ b ≠ k then K a b * (2 * inner ℝ (z a - z b) v + ‖v‖ ^ 2) else 0) =
      2 * inner ℝ (vectorLaplacianApply K z k) v + ((∑ j, K k j) - K k k) * ‖v‖ ^ 2 := by
    have hrow : ∀ a : ι,
        (∑ b : ι, if a = k ∧ b ≠ k then K a b * (2 * inner ℝ (z a - z b) v + ‖v‖ ^ 2) else 0) =
          if a = k then ∑ b : ι, if b ≠ k then K k b * (2 * inner ℝ (z k - z b) v + ‖v‖ ^ 2) else 0
          else 0 := by
      intro a
      by_cases ha : a = k
      · subst ha; simp
      · simp [ha]
    rw [Finset.sum_congr rfl fun a _ => hrow a, Finset.sum_ite_eq' Finset.univ k]
    simp only [Finset.mem_univ, if_pos]
    have hdiag : K k k * (2 * inner ℝ (z k - z k) v + ‖v‖ ^ 2) = K k k * ‖v‖ ^ 2 := by
      simp
    have hfull :
        (∑ b : ι, if b ≠ k then K k b * (2 * inner ℝ (z k - z b) v + ‖v‖ ^ 2) else 0) +
          K k k * ‖v‖ ^ 2 =
        ∑ b : ι, K k b * (2 * inner ℝ (z k - z b) v + ‖v‖ ^ 2) := by
      rw [← hdiag]
      have hsplit : ∀ b : ι,
          K k b * (2 * inner ℝ (z k - z b) v + ‖v‖ ^ 2) =
            (if b ≠ k then K k b * (2 * inner ℝ (z k - z b) v + ‖v‖ ^ 2) else 0) +
            (if b = k then K k b * (2 * inner ℝ (z k - z b) v + ‖v‖ ^ 2) else 0) := by
        intro b; by_cases hb : b = k <;> simp [hb]
      conv_rhs =>
        arg 2; ext b; rw [hsplit b]
      rw [Finset.sum_add_distrib, Finset.sum_ite_eq' Finset.univ k]
      simp
    have hlin :
        (∑ b : ι, K k b * (2 * inner ℝ (z k - z b) v + ‖v‖ ^ 2)) =
          2 * inner ℝ (vectorLaplacianApply K z k) v + (∑ b : ι, K k b) * ‖v‖ ^ 2 := by
      unfold vectorLaplacianApply
      rw [sum_inner, Finset.mul_sum, Finset.sum_mul, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun b _ => ?_
      rw [real_inner_smul_left]
      ring
    linarith
  have hS2 :
      (∑ a : ι, ∑ b : ι,
        if a ≠ k ∧ b = k then K a b * (2 * inner ℝ (z b - z a) v + ‖v‖ ^ 2) else 0) =
      2 * inner ℝ (vectorLaplacianApply K z k) v + ((∑ j, K k j) - K k k) * ‖v‖ ^ 2 := by
    rw [Finset.sum_comm, ← hS1]
    refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
    by_cases ha : a = k
    · by_cases hb : b = k
      · simp [ha, hb]
      · subst ha; simp [hb, hK b]
    · simp [ha]
  unfold couplingDirichletEnergy
  simp_rw [hpair, Finset.sum_add_distrib]
  rw [hS1, hS2]
  ring

/-- **Sitewise Ambient Fréchet Gradient of `couplingDirichletEnergy`.**
For row-`k`-symmetric couplings `K` on a Hilbert space `E` (`[CompleteSpace E]`), the
ambient Fréchet gradient of `x ↦ couplingDirichletEnergy K (Function.update z k x)` at
`z k` (holding all other sites fixed) is `2 • vectorLaplacianApply K z k`. -/
theorem hasGradientAt_couplingDirichletEnergy_update [CompleteSpace E]
    (K : ι → ι → ℝ) (z : ι → E) (k : ι)
    (hK : ∀ j, K k j = K j k) :
    HasGradientAt (fun x => couplingDirichletEnergy K (Function.update z k x))
      ((2 : ℝ) • vectorLaplacianApply K z k) (z k) := by
  set c : ℝ := (∑ j, K k j) - K k k
  have key : (fun v : E => c * ‖v‖ ^ 2) =o[nhds 0] (fun v : E => v) := by
    have hO : (fun v : E => c * ‖v‖ ^ 2) =O[nhds 0] (fun v : E => ‖v‖ * ‖v‖) := by
      refine Asymptotics.isBigO_of_le' (c := |c|) (nhds 0) fun v => ?_
      rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg (sq_nonneg ‖v‖),
        Real.norm_of_nonneg (mul_nonneg (norm_nonneg v) (norm_nonneg v)), sq]
    have hlo : (fun v : E => ‖v‖ * ‖v‖) =o[nhds 0] (fun v : E => v) := by
      rw [Asymptotics.isLittleO_iff]
      intro ε hε
      filter_upwards [Metric.ball_mem_nhds (0 : E) hε] with v hv
      rw [Metric.mem_ball, dist_zero_right] at hv
      rw [Real.norm_of_nonneg (mul_nonneg (norm_nonneg v) (norm_nonneg v))]
      nlinarith [norm_nonneg v, hv.le]
    exact hO.trans_isLittleO hlo
  have hfd : HasFDerivAt (fun x => couplingDirichletEnergy K (Function.update z k x))
      (InnerProductSpace.toDual ℝ E ((2 : ℝ) • vectorLaplacianApply K z k))
      (z k) := by
    rw [hasFDerivAt_iff_isLittleO_nhds_zero]
    refine (Asymptotics.isLittleO_congr (Filter.Eventually.of_forall fun v => ?_)
      (Filter.EventuallyEq.refl _ _)).mpr key
    show couplingDirichletEnergy K (Function.update z k (z k + v)) -
        couplingDirichletEnergy K (Function.update z k (z k)) -
        InnerProductSpace.toDual ℝ E ((2 : ℝ) • vectorLaplacianApply K z k) v =
      c * ‖v‖ ^ 2
    rw [couplingDirichletEnergy_update_expansion K z k hK v, Function.update_eq_self,
      InnerProductSpace.toDual_apply_apply, real_inner_smul_left]
    ring
  exact hasGradientAt_iff_hasFDerivAt.mpr hfd

/-- **Sitewise Constrained Riemannian Gradient of `couplingDirichletEnergy` on `S(E)`.**
For row-`k`-symmetric `K` (`∀ j, K k j = K j k`), `[CompleteSpace E]`, and unit `z k` (`‖z k‖ = 1`),
holding all other sites fixed, `2 • coupledLoheGradField K z k` satisfies
`InnerProductSpace.IsConstrainedGradientFor` for
`x ↦ couplingDirichletEnergy K (Function.update z k x)` at `z k` (and by
`isConstrainedGradientFor_unique`, it is the unique such constrained gradient; see
`couplingDirichletEnergy_constrainedGradient_iff`). Static single-site gradient; no ODE
flow or product-manifold gradient is constructed here. -/
theorem couplingDirichletEnergy_constrainedGradient_eq_two_coupledLoheField [CompleteSpace E]
    (K : ι → ι → ℝ) (z : ι → E) (k : ι)
    (hK : ∀ j, K k j = K j k) (hk : ‖z k‖ = 1) :
    InnerProductSpace.IsConstrainedGradientFor
      (fun x => couplingDirichletEnergy K (Function.update z k x)) (z k)
      ((2 : ℝ) • coupledLoheGradField K z k) := by
  have hgrad := InnerProductSpace.HasGradientAt.isConstrainedGradient_sphere hk
    (hasGradientAt_couplingDirichletEnergy_update K z k hK)
  have hzz : inner ℝ (z k) (z k) = 1 := by
    rw [real_inner_self_eq_norm_sq, hk]; norm_num
  have hproj :
      InnerProductSpace.projTangent (z k) ((2 : ℝ) • vectorLaplacianApply K z k) =
        (2 : ℝ) • coupledLoheGradField K z k := by
    rw [← tangentProj_eq_projTangent, coupledLoheGradField_eq_tangentProj_vectorLaplacian K z k hzz]
    unfold tangentProj
    rw [real_inner_smul_left, smul_sub, smul_smul]
  rw [hproj] at hgrad
  exact hgrad

/-- **Existence-and-Uniqueness Characterization of the Sitewise Constrained Gradient.**
At unit `z k` with row-`k`-symmetric `K`, `t` is the sitewise constrained gradient of
`couplingDirichletEnergy K` at `z k` IF AND ONLY IF `t = 2 • coupledLoheGradField K z k`. -/
theorem couplingDirichletEnergy_constrainedGradient_iff [CompleteSpace E]
    (K : ι → ι → ℝ) (z : ι → E) (k : ι)
    (hK : ∀ j, K k j = K j k) (hk : ‖z k‖ = 1) (t : E) :
    InnerProductSpace.IsConstrainedGradientFor
      (fun x => couplingDirichletEnergy K (Function.update z k x)) (z k) t ↔
      t = (2 : ℝ) • coupledLoheGradField K z k :=
  ⟨fun ht => isConstrainedGradientFor_unique ht
      (couplingDirichletEnergy_constrainedGradient_eq_two_coupledLoheField K z k hK hk),
   fun h => h ▸ couplingDirichletEnergy_constrainedGradient_eq_two_coupledLoheField K z k hK hk⟩

/-- **Sitewise Constrained Gradient Descent IS `2 • generalizedDirectedLoheField`
(`= 2 • coupledLoheDescentField`).**
If `t` is the sitewise constrained gradient of `couplingDirichletEnergy K` at unit `z k`
with row-`k`-symmetric `K`, then the downhill descent direction `-t` equals
`2 • generalizedDirectedLoheField (fun _ => K) (fun _ _ => ContinuousLinearMap.id ℝ E) z k`. -/
theorem couplingDirichletEnergy_descent_eq_two_directedLohe [CompleteSpace E]
    (K : ι → ι → ℝ) (z : ι → E) (k : ι)
    (hK : ∀ j, K k j = K j k) (hk : ‖z k‖ = 1) {t : E}
    (ht : InnerProductSpace.IsConstrainedGradientFor
      (fun x => couplingDirichletEnergy K (Function.update z k x)) (z k) t) :
    - t = (2 : ℝ) • generalizedDirectedLoheField
      (fun _ => K) (fun _ _ => ContinuousLinearMap.id ℝ E) z k := by
  have huniq : t = (2 : ℝ) • coupledLoheGradField K z k :=
    (couplingDirichletEnergy_constrainedGradient_iff K z k hK hk t).mp ht
  rw [huniq, coupledLoheGradField_eq_neg_generalizedDirectedLoheField, smul_neg, neg_neg]

end DirichletSitewiseGradient

/-! ## 3. Spine-Rooted Unit-Quaternion (`S³ ⊂ ℍ`) & `SpineSU2.su2Flow` Bridges -/

section SpineCoupledLoheRHS

variable {ι : Type*} [Fintype ι]

/-- **Spine-Rooted Coupled Dirichlet Half-Gradient RHS on `ℍ`**:
  `coupledLoheGradRHS K z i := loheRHS (z i) (∑ j, K i j • z j)`,
built directly from the independent `𝔰𝔲(2)` Lie-algebra projection `BridgeLohe.loheRHS`.
SIGN WARNING: on unit quaternions (`⟪z i, z i⟫ = 1`), `coupledLoheGradRHS` equals
`coupledLoheGradField` (UPHILL half-gradient of `couplingDirichletEnergy` under row-`i`
symmetry), so `SpineSU2.su2Flow` carries a factor of `-2`
(`toMatrixℂ ((-2) • coupledLoheGradRHS)`). -/
noncomputable def coupledLoheGradRHS (K : ι → ι → ℝ) (z : ι → ℍ) (i : ι) : ℍ :=
  loheRHS (z i) (∑ j, K i j • z j)

/-- Backward-compatible alias for `coupledLoheGradRHS`. -/
noncomputable abbrev coupledLoheRHS (K : ι → ι → ℝ) (z : ι → ℍ) (i : ι) : ℍ :=
  coupledLoheGradRHS K z i

/-- On unit quaternions (`⟪z i, z i⟫ = 1`), spine-rooted `coupledLoheGradRHS` equals
`coupledLoheGradField`. -/
theorem coupledLoheGradRHS_eq_coupledLoheGradField
    (K : ι → ι → ℝ) (z : ι → ℍ) (i : ι) (hi : inner ℝ (z i) (z i) = 1) :
    coupledLoheGradRHS K z i = coupledLoheGradField K z i :=
  loheRHS_eq_loheVelocity hi

@[deprecated coupledLoheGradRHS_eq_coupledLoheGradField (since := "2026-11-26")]
alias coupledLoheRHS_eq_coupledLoheField := coupledLoheGradRHS_eq_coupledLoheGradField

/-- On unit quaternions (`⟪z i, z i⟫ = 1`), spine-rooted `coupledLoheGradRHS` is tangent
to the unit sphere `S³ ⊂ ℍ`. -/
theorem coupledLoheGradRHS_tangent
    (K : ι → ι → ℝ) (z : ι → ℍ) (i : ι) (hi : inner ℝ (z i) (z i) = 1) :
    inner ℝ (coupledLoheGradRHS K z i) (z i) = 0 := by
  rw [coupledLoheGradRHS_eq_coupledLoheGradField K z i hi]
  exact coupledLoheGradField_tangent K z i hi

@[deprecated coupledLoheGradRHS_tangent (since := "2026-11-26")]
alias coupledLoheRHS_tangent := coupledLoheGradRHS_tangent

/-- **SPINE-ROOTED `O(4)` EQUIVARIANCE OF `coupledLoheGradRHS`.**
Every linear isometry `R : ℍ ≃ₗᵢ[ℝ] ℍ` (full orthogonal group `O(4)`, reflections included)
is equivariant with respect to `coupledLoheGradRHS K` on unit quaternions `S³ ⊂ ℍ`. -/
theorem coupledLoheGradRHS_linearIsometryEquiv
    (R : ℍ ≃ₗᵢ[ℝ] ℍ) (K : ι → ι → ℝ) (z : ι → ℍ) (i : ι)
    (hi : inner ℝ (z i) (z i) = 1) :
    R (coupledLoheGradRHS K z i) = coupledLoheGradRHS K (fun j => R (z j)) i := by
  unfold coupledLoheGradRHS
  rw [loheRHS_equivariant_of_linearIsometryEquiv R _ hi, map_sum]
  congr 1
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [map_smul]

@[deprecated coupledLoheGradRHS_linearIsometryEquiv (since := "2026-11-26")]
alias coupledLoheRHS_linearIsometryEquiv := coupledLoheGradRHS_linearIsometryEquiv

/-- **SPINE-ROOTED SHARED HUB INTERTWINING FOR `coupledLoheGradRHS` ON `ι`.**
For any model family with inverse-consistent, zero-holonomy pairwise orthogonal maps
`R : μ → μ → (ℍ ≃ₗᵢ[ℝ] ℍ)` (reflections included):
1. There exists a shared linear-isometry hub `U : μ → (ℍ ≃ₗᵢ[ℝ] ℍ)` factoring
   `R m n = (U n).trans (U m).symm` (unique up to global `O(4)` gauge via
   `isometryHub_unique_up_to_global_gauge`);
2. By `O(4)`-equivariance of `coupledLoheGradRHS` on unit quaternions (which holds for any
   linear isometry), every pairwise map `R m n` and every chart `U m` intertwines
   `coupledLoheGradRHS K` for every coupling matrix `K : ι → ι → ℝ` on `ι`;
3. For EVERY hub `U` factoring `R` (using `hU`), pairwise transfers decompose through `U`,
   AND any `R`-related configurations `∀ j, z_m j = R m n (z_n j)` induce identical
   hub-frame vectors `U m (coupledLoheGradRHS K z_m i) = U n (coupledLoheGradRHS K z_n i)`.
(Vector-field identity; no ODE flow is constructed here.) -/
theorem isometryHub_intertwines_coupledLoheRHS
    {μ : Type*}
    (R : μ → μ → (ℍ ≃ₗᵢ[ℝ] ℍ))
    (hsymm : IsSymmConsistent R)
    (htri : HasTrivialIsometryTriangles R) :
    (∃ U : μ → (ℍ ≃ₗᵢ[ℝ] ℍ), ∀ m n, R m n = (U n).trans (U m).symm) ∧
    (∀ U U' : μ → (ℍ ≃ₗᵢ[ℝ] ℍ),
      (∀ m n, R m n = (U n).trans (U m).symm) →
      (∀ m n, R m n = (U' n).trans (U' m).symm) →
      ∃ Q : ℍ ≃ₗᵢ[ℝ] ℍ, ∀ m, U' m = (U m).trans Q) ∧
    (∀ m n (K : ι → ι → ℝ) (z : ι → ℍ) (i : ι), inner ℝ (z i) (z i) = 1 →
      R m n (coupledLoheGradRHS K z i) = coupledLoheGradRHS K (fun j => R m n (z j)) i) ∧
    (∀ U : μ → (ℍ ≃ₗᵢ[ℝ] ℍ), (∀ m n, R m n = (U n).trans (U m).symm) →
      (∀ m (K : ι → ι → ℝ) (z : ι → ℍ) (i : ι), inner ℝ (z i) (z i) = 1 →
        U m (coupledLoheGradRHS K z i) = coupledLoheGradRHS K (fun j => U m (z j)) i) ∧
      (∀ m n (K : ι → ι → ℝ) (z : ι → ℍ) (i : ι), inner ℝ (z i) (z i) = 1 →
        R m n (coupledLoheGradRHS K z i) =
          (U m).symm (coupledLoheGradRHS K (fun j => U n (z j)) i)) ∧
      (∀ m n (K : ι → ι → ℝ) (z_m z_n : ι → ℍ) (i : ι),
        inner ℝ (z_n i) (z_n i) = 1 →
        (∀ j, z_m j = R m n (z_n j)) →
        U m (coupledLoheGradRHS K z_m i) = U n (coupledLoheGradRHS K z_n i))) := by
  refine ⟨(exactIsometryHub_iff_symm_and_triangle R).mpr ⟨hsymm, htri⟩,
    fun U U' hU hU' => isometryHub_unique_up_to_global_gauge R U U' hU hU',
    fun m n K z i hi => coupledLoheGradRHS_linearIsometryEquiv (R m n) K z i hi,
    fun U hU => ⟨?_, ?_, ?_⟩⟩
  · intro m K z i hi
    exact coupledLoheGradRHS_linearIsometryEquiv (U m) K z i hi
  · intro m n K z i hi
    rw [hU m n, LinearIsometryEquiv.trans_apply,
      coupledLoheGradRHS_linearIsometryEquiv (U n) K z i hi]
  · intro m n K z_m z_n i hzn hrel
    have hzm : inner ℝ (z_m i) (z_m i) = 1 := by
      rw [hrel i, (R m n).inner_map_map, hzn]
    have hfun : (fun j => U m (z_m j)) = fun j => U n (z_n j) := by
      funext j
      rw [hrel j, hU m n, LinearIsometryEquiv.trans_apply, LinearIsometryEquiv.apply_symm_apply]
    rw [coupledLoheGradRHS_linearIsometryEquiv (U m) K z_m i hzm,
      coupledLoheGradRHS_linearIsometryEquiv (U n) K z_n i hzn, hfun]

/-- **SPINE-ROOTED `SpineSU2.su2Flow` EQUIVALENCE (Factor `-2` Sign-Exact).**
For row-`k`-symmetric coupling `K : Coupling (Fin n)` (`∀ j, K k j = K j k`) and
unit-amplitude quaternion-realized `SU(2)` states `ofQuat q hq 1`, `SpineSU2.su2Flow`
equals `toMatrixℂ ((-2) • coupledLoheGradRHS (Spine.Kr K) q k)` (downhill Dirichlet-descent
direction, synchronizing for `K ≥ 0`, opposite in sign to the uphill half-gradient
`coupledLoheGradRHS`). -/
theorem su2Flow_ofQuat_unit_eq_coupledLoheRHS
    {n : ℕ} (K : Coupling (Fin n)) (k : Fin n) (hK : ∀ j, K k j = K j k)
    (q : Fin n → ℍ) (hq : ∀ i, ‖q i‖ = 1) :
    SpineSU2.su2Flow K (SpineSU2.ofQuat q hq (fun _ => 1)) k =
      Quaternion.toMatrixℂ ((-2 : ℝ) • coupledLoheGradRHS (Spine.Kr K) q k) := by
  rw [SpineSU2.su2Flow_ofQuat_eq_loheRHS]
  congr 2
  unfold coupledLoheGradRHS quatDrive SpineSU2.symAmpK
  congr 1
  refine Finset.sum_congr rfl fun j _ => ?_
  have hsymm : Spine.Kr K j k = Spine.Kr K k j := by
    unfold Spine.Kr
    rw [← hK j]
  rw [hsymm]
  simp only [NNReal.coe_one, one_mul, mul_one]
  congr 1
  ring

/-- **SPINE-ROOTED DIRICHLET CONSTRAINED-GRADIENT BRIDGE TO `SpineSU2.su2Flow`.**
For row-`k`-symmetric coupling `K : Coupling (Fin n)` and unit-amplitude quaternion-realized
`SU(2)` states `ofQuat q hq 1`, if `t : ℍ` is the unique sitewise induced-metric constrained
gradient of `x ↦ couplingDirichletEnergy (Spine.Kr K) (Function.update q k x)` at `q k`,
then `SpineSU2.su2Flow` equals `Quaternion.toMatrixℂ (-t)`.
(Exact factor `1`: `couplingDirichletEnergy (Kr K) q = D(Kr K) + su2Energy / 2`, matching
`SpineSU2.su2Flow_eq_neg_constrainedGradient` in the quaternion Euclidean metric, where
`toMatrixℂ` doubles both inner product and energy.) -/
theorem su2Flow_ofQuat_unit_eq_neg_constrainedGradient_dirichlet
    {n : ℕ} (K : Coupling (Fin n)) (k : Fin n) (hK : ∀ j, K k j = K j k)
    (q : Fin n → ℍ) (hq : ∀ i, ‖q i‖ = 1) {t : ℍ}
    (ht : InnerProductSpace.IsConstrainedGradientFor
      (fun x => couplingDirichletEnergy (Spine.Kr K) (Function.update q k x)) (q k) t) :
    SpineSU2.su2Flow K (SpineSU2.ofQuat q hq (fun _ => 1)) k =
      Quaternion.toMatrixℂ (-t) := by
  have hKr : ∀ j, Spine.Kr K k j = Spine.Kr K j k := fun j => by
    unfold Spine.Kr
    rw [hK j]
  have ht_eq : t = (2 : ℝ) • coupledLoheGradField (Spine.Kr K) q k :=
    (couplingDirichletEnergy_constrainedGradient_iff (Spine.Kr K) q k hKr (hq k) t).mp ht
  have hzz : inner ℝ (q k) (q k) = 1 := by
    rw [real_inner_self_eq_norm_sq, hq k]; norm_num
  rw [su2Flow_ofQuat_unit_eq_coupledLoheRHS K k hK q hq,
    coupledLoheGradRHS_eq_coupledLoheGradField (Spine.Kr K) q k hzz, ht_eq]
  congr 1
  rw [neg_smul]

end SpineCoupledLoheRHS

/-! ## 4. Coupling-Graph Isomorphism, Ambient `O(4)` Extension, & Gram-Rigid Field Intertwining -/

section CouplingIsomorphismAndUniversality

variable {ι κ E F : Type*} [Fintype ι] [Fintype κ]
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- Weighted coupling-graph isomorphism: a node bijection `σ : ι ≃ κ` preserving all edge
coupling weights `K' (σ i) (σ j) = K i j`. -/
def IsCouplingIsomorphism (K : ι → ι → ℝ) (K' : κ → κ → ℝ) (σ : ι ≃ κ) : Prop :=
  ∀ i j, K' (σ i) (σ j) = K i j

/-- Coupling-graph isomorphism preserves total degree weight `couplingDegreeSum`. -/
theorem couplingDegreeSum_of_iso
    {K : ι → ι → ℝ} {K' : κ → κ → ℝ} {σ : ι ≃ κ}
    (hσ : IsCouplingIsomorphism K K' σ) :
    couplingDegreeSum K' = couplingDegreeSum K := by
  unfold couplingDegreeSum
  rw [← Equiv.sum_comp σ]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← Equiv.sum_comp σ]
  refine Finset.sum_congr rfl fun j _ => hσ i j

omit [InnerProductSpace ℝ E] in
/-- Pulling back a configuration `z' : κ → E` along a coupling-graph isomorphism `σ : ι ≃ κ`
preserves `couplingDirichletEnergy`. -/
theorem couplingDirichletEnergy_of_iso
    {K : ι → ι → ℝ} {K' : κ → κ → ℝ} {σ : ι ≃ κ}
    (hσ : IsCouplingIsomorphism K K' σ) (z' : κ → E) :
    couplingDirichletEnergy K (z' ∘ σ) = couplingDirichletEnergy K' z' := by
  unfold couplingDirichletEnergy
  congr 1
  symm
  rw [← Equiv.sum_comp σ]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← Equiv.sum_comp σ]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [hσ i j]
  rfl

/-- Pulling back along a coupling-graph isomorphism preserves `couplingLoheHamiltonian`. -/
theorem couplingLoheHamiltonian_of_iso
    {K : ι → ι → ℝ} {K' : κ → κ → ℝ} {σ : ι ≃ κ}
    (hσ : IsCouplingIsomorphism K K' σ) (z' : κ → E) :
    couplingLoheHamiltonian K (z' ∘ σ) = couplingLoheHamiltonian K' z' := by
  unfold couplingLoheHamiltonian
  symm
  rw [← Equiv.sum_comp σ]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← Equiv.sum_comp σ]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [hσ i j]
  rfl

/-- Pulling back along a coupling-graph isomorphism preserves the uniform-repulsion
polar-order Hamiltonian for every `γ : ℝ`. -/
theorem repulsiveLoheHamiltonian_of_iso
    {K : ι → ι → ℝ} {K' : κ → κ → ℝ} {σ : ι ≃ κ}
    (hσ : IsCouplingIsomorphism K K' σ) (γ : ℝ) (z' : κ → E) :
    couplingLoheHamiltonian (centeredCoupling K γ) (z' ∘ σ) =
      couplingLoheHamiltonian (centeredCoupling K' γ) z' := by
  refine couplingLoheHamiltonian_of_iso (fun i j => ?_) z'
  unfold centeredCoupling
  rw [hσ i j]

/-- Pulling back along a coupling-graph isomorphism intertwines `coupledLoheGradField`. -/
theorem coupledLoheField_of_iso
    {K : ι → ι → ℝ} {K' : κ → κ → ℝ} {σ : ι ≃ κ}
    (hσ : IsCouplingIsomorphism K K' σ) (z' : κ → E) (i : ι) :
    coupledLoheGradField K (z' ∘ σ) i = coupledLoheGradField K' z' (σ i) := by
  unfold coupledLoheGradField
  congr 1
  symm
  rw [← Equiv.sum_comp σ]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [hσ i j]
  rfl

/-- Pulling back along a coupling-graph isomorphism intertwines `coupledLoheGradRHS` on `ℍ`
(pure node relabeling; holds identically for any sitewise function). -/
theorem coupledLoheRHS_of_iso
    {K : ι → ι → ℝ} {K' : κ → κ → ℝ} {σ : ι ≃ κ}
    (hσ : IsCouplingIsomorphism K K' σ) (z' : κ → ℍ) (i : ι) :
    coupledLoheGradRHS K (z' ∘ σ) i = coupledLoheGradRHS K' z' (σ i) := by
  unfold coupledLoheGradRHS
  congr 1
  symm
  rw [← Equiv.sum_comp σ]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [hσ i j]
  rfl

/-- **Coupling-Graph Relabeling Bundle (Real Inner-Product Space `E`).**
On a fixed real inner-product space `E` (no `CompleteSpace` needed), any coupling-graph
isomorphism `σ : ι ≃ κ` (`K' (σ i) (σ j) = K i j`) preserves `couplingDegreeSum`,
`couplingDirichletEnergy`, `couplingLoheHamiltonian`, and the uniform-repulsion Hamiltonian,
and intertwines `coupledLoheGradField`. -/
theorem couplingIsomorphism_intertwines_energies_and_lohe
    {K : ι → ι → ℝ} {K' : κ → κ → ℝ} {σ : ι ≃ κ}
    (hσ : IsCouplingIsomorphism K K' σ) (z' : κ → E) :
    couplingDegreeSum K' = couplingDegreeSum K ∧
    couplingDirichletEnergy K (z' ∘ σ) = couplingDirichletEnergy K' z' ∧
    couplingLoheHamiltonian K (z' ∘ σ) = couplingLoheHamiltonian K' z' ∧
    (∀ γ : ℝ, couplingLoheHamiltonian (centeredCoupling K γ) (z' ∘ σ) =
      couplingLoheHamiltonian (centeredCoupling K' γ) z') ∧
    (∀ i : ι, coupledLoheGradField K (z' ∘ σ) i = coupledLoheGradField K' z' (σ i)) :=
  ⟨couplingDegreeSum_of_iso hσ,
   couplingDirichletEnergy_of_iso hσ z',
   couplingLoheHamiltonian_of_iso hσ z',
   fun γ => repulsiveLoheHamiltonian_of_iso hσ γ z',
   fun i => coupledLoheField_of_iso hσ z' i⟩

/-- **Coupling-Graph Relabeling Bundle on `ℍ` (Pure Relabeling; `.mathematics`).**
Relabeling bundle for `coupledLoheGradRHS` on `ℍ`. Tagged `.mathematics` (NOT `.rooted`)
because node relabeling uses no spine-specific property of `loheRHS`. -/
theorem couplingIsomorphism_intertwines_energies_and_loheRHS
    {K : ι → ι → ℝ} {K' : κ → κ → ℝ} {σ : ι ≃ κ}
    (hσ : IsCouplingIsomorphism K K' σ) (z' : κ → ℍ) :
    couplingDegreeSum K' = couplingDegreeSum K ∧
    couplingDirichletEnergy K (z' ∘ σ) = couplingDirichletEnergy K' z' ∧
    couplingLoheHamiltonian K (z' ∘ σ) = couplingLoheHamiltonian K' z' ∧
    (∀ γ : ℝ, couplingLoheHamiltonian (centeredCoupling K γ) (z' ∘ σ) =
      couplingLoheHamiltonian (centeredCoupling K' γ) z') ∧
    (∀ i : ι, coupledLoheGradRHS K (z' ∘ σ) i = coupledLoheGradRHS K' z' (σ i)) :=
  ⟨couplingDegreeSum_of_iso hσ,
   couplingDirichletEnergy_of_iso hσ z',
   couplingLoheHamiltonian_of_iso hσ z',
   fun γ => repulsiveLoheHamiltonian_of_iso hσ γ z',
   fun i => coupledLoheRHS_of_iso hσ z' i⟩

/-- **CAPSTONE — Gram-Rigid Universal Coupling Manifold Isometry (Field-Level Intertwining).**
Suppose two coupling graphs `(ι, K)` and `(κ, K')` are isomorphic via `σ : ι ≃ κ`, and
`a : ι → E`, `b : κ → F` are configurations in arbitrary real inner-product spaces `E, F`
with matching Gram matrices under `σ` (`∀ i j, ⟪a i, a j⟫ = ⟪b (σ i), b (σ j)⟫`). Then:
1. There exists a **unique** (`∃!`) linear isometry equivalence
   `R : span(range a) ≃ₗᵢ[ℝ] span(range b)` sending every `a i ↦ b (σ i)`;
2. `a` and `b` have identical total degree, Dirichlet energy, Lohe Hamiltonian, and
   uniform-repulsion Hamiltonian for every `γ : ℝ`;
3. Every span linear isometry (in particular the unique `R` above; Gram data is used only
   for clauses 1–2) intertwines `coupledLoheGradField` across **ALL** configurations
   `z : ι → span(range a)` (pushing `z` forward via `j' ↦ R (z (σ.symm j'))`), and agrees
   with the ambient vector field on `E` / `F` via `coe_coupledLoheGradField_submodule`. -/
theorem universal_coupling_manifold_isometry
    {K : ι → ι → ℝ} {K' : κ → κ → ℝ} {σ : ι ≃ κ}
    (hσ : IsCouplingIsomorphism K K' σ)
    (a : ι → E) (b : κ → F)
    (hgram : ∀ i j, inner ℝ (a i) (a j) = inner ℝ (b (σ i)) (b (σ j))) :
    (∃! R : Submodule.span ℝ (Set.range a) ≃ₗᵢ[ℝ] Submodule.span ℝ (Set.range b),
      ∀ i, (R ⟨a i, Submodule.subset_span ⟨i, rfl⟩⟩).1 = b (σ i)) ∧
    couplingDegreeSum K' = couplingDegreeSum K ∧
    couplingDirichletEnergy K a = couplingDirichletEnergy K' b ∧
    couplingLoheHamiltonian K a = couplingLoheHamiltonian K' b ∧
    (∀ γ : ℝ, couplingLoheHamiltonian (centeredCoupling K γ) a =
      couplingLoheHamiltonian (centeredCoupling K' γ) b) ∧
    (∀ R : Submodule.span ℝ (Set.range a) ≃ₗᵢ[ℝ] Submodule.span ℝ (Set.range b),
      (∀ i, (R ⟨a i, Submodule.subset_span ⟨i, rfl⟩⟩).1 = b (σ i)) →
      ∀ (z : ι → Submodule.span ℝ (Set.range a)) (i : ι),
        R (coupledLoheGradField K z i) =
          coupledLoheGradField K' (fun j' => R (z (σ.symm j'))) (σ i)) := by
  have hrange : Set.range (b ∘ σ) = Set.range b := σ.surjective.range_comp b
  have hspan : Submodule.span ℝ (Set.range (b ∘ σ)) = Submodule.span ℝ (Set.range b) := by
    rw [hrange]
  let eSpan : Submodule.span ℝ (Set.range (b ∘ σ)) ≃ₗᵢ[ℝ] Submodule.span ℝ (Set.range b) :=
    LinearIsometryEquiv.ofEq _ _ hspan
  obtain ⟨R₀, hR₀⟩ := platonic_rotation_exists_on_span a (b ∘ σ) hgram
  let R : Submodule.span ℝ (Set.range a) ≃ₗᵢ[ℝ] Submodule.span ℝ (Set.range b) := R₀.trans eSpan
  let a_s : ι → Submodule.span ℝ (Set.range a) := fun j => ⟨a j, Submodule.subset_span ⟨j, rfl⟩⟩
  let b_s : κ → Submodule.span ℝ (Set.range b) := fun j => ⟨b j, Submodule.subset_span ⟨j, rfl⟩⟩
  have hR_map : ∀ i, (R (a_s i)).1 = b (σ i) := fun i => by
    change (eSpan (R₀ (a_s i))).1 = b (σ i)
    exact hR₀ i
  have hR_sub : ∀ i, R (a_s i) = b_s (σ i) := fun i => Subtype.ext (hR_map i)
  have hUniq : ∃! R₁ : Submodule.span ℝ (Set.range a) ≃ₗᵢ[ℝ] Submodule.span ℝ (Set.range b),
      ∀ i, (R₁ (a_s i)).1 = b (σ i) := by
    refine ⟨R, hR_map, fun R' hR' => ?_⟩
    have hR'_eq : R'.trans eSpan.symm = R₀ := by
      refine platonic_rotation_unique_on_span a (b ∘ σ) (R'.trans eSpan.symm) R₀ ?_ hR₀
      intro i
      change (eSpan.symm (R' (a_s i))).1 = (b ∘ σ) i
      exact hR' i
    ext x
    have hx := congrArg (fun f : Submodule.span ℝ (Set.range a) ≃ₗᵢ[ℝ]
        Submodule.span ℝ (Set.range (b ∘ σ)) => (eSpan (f x)).1) hR'_eq
    simpa [R] using hx
  have hDir : couplingDirichletEnergy K a = couplingDirichletEnergy K' b := by
    have ha_eq : couplingDirichletEnergy K a = couplingDirichletEnergy K a_s := rfl
    have hb_eq : couplingDirichletEnergy K' b = couplingDirichletEnergy K' b_s := rfl
    rw [ha_eq, hb_eq, ← couplingDirichletEnergy_linearIsometryEquiv R K a_s]
    have hfun : (fun i => R (a_s i)) = b_s ∘ σ := funext hR_sub
    rw [hfun]
    exact couplingDirichletEnergy_of_iso hσ b_s
  have hLohe : couplingLoheHamiltonian K a = couplingLoheHamiltonian K' b := by
    have ha_eq : couplingLoheHamiltonian K a = couplingLoheHamiltonian K a_s := rfl
    have hb_eq : couplingLoheHamiltonian K' b = couplingLoheHamiltonian K' b_s := rfl
    rw [ha_eq, hb_eq, ← couplingLoheHamiltonian_linearIsometryEquiv R K a_s]
    have hfun : (fun i => R (a_s i)) = b_s ∘ σ := funext hR_sub
    rw [hfun]
    exact couplingLoheHamiltonian_of_iso hσ b_s
  have hRep : ∀ γ : ℝ, couplingLoheHamiltonian (centeredCoupling K γ) a =
      couplingLoheHamiltonian (centeredCoupling K' γ) b := by
    intro γ
    have ha_eq : couplingLoheHamiltonian (centeredCoupling K γ) a =
        couplingLoheHamiltonian (centeredCoupling K γ) a_s := rfl
    have hb_eq : couplingLoheHamiltonian (centeredCoupling K' γ) b =
        couplingLoheHamiltonian (centeredCoupling K' γ) b_s := rfl
    rw [ha_eq, hb_eq, ← repulsiveLoheHamiltonian_linearIsometryEquiv R K γ a_s]
    have hfun : (fun i => R (a_s i)) = b_s ∘ σ := funext hR_sub
    rw [hfun]
    exact repulsiveLoheHamiltonian_of_iso hσ γ b_s
  have hField : ∀ R₁ : Submodule.span ℝ (Set.range a) ≃ₗᵢ[ℝ] Submodule.span ℝ (Set.range b),
      (∀ i, (R₁ (a_s i)).1 = b (σ i)) →
      ∀ (z : ι → Submodule.span ℝ (Set.range a)) (i : ι),
        R₁ (coupledLoheGradField K z i) =
          coupledLoheGradField K' (fun j' => R₁ (z (σ.symm j'))) (σ i) := by
    intro R₁ _ z i
    rw [coupledLoheGradField_linearIsometryEquiv R₁ K z i]
    have hcomp : (fun j => R₁ (z j)) = (fun j' => R₁ (z (σ.symm j'))) ∘ σ := by
      funext j
      simp
    rw [hcomp]
    exact coupledLoheField_of_iso hσ (fun j' => R₁ (z (σ.symm j'))) i
  exact ⟨hUniq, couplingDegreeSum_of_iso hσ, hDir, hLohe, hRep, hField⟩

/-- **Finite-Dimensional Ambient Extension of a Subspace Linear Isometry (`E ≃ₗᵢ[ℝ] E`).**
In any finite-dimensional real inner-product space `E`, every linear isometry equivalence
`Rspan : Wa ≃ₗᵢ[ℝ] Wb` between subspaces `Wa, Wb ≤ E` extends to a global ambient linear
isometry `R : E ≃ₗᵢ[ℝ] E` agreeing with `Rspan` on `Wa`. -/
theorem exists_ambient_isometry_extending_submodule
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]
    (Wa Wb : Submodule ℝ E) (Rspan : Wa ≃ₗᵢ[ℝ] Wb) :
    ∃ R : E ≃ₗᵢ[ℝ] E, ∀ x : Wa, R x.1 = (Rspan x).1 := by
  classical
  have hdimW : Module.finrank ℝ Wa = Module.finrank ℝ Wb :=
    LinearEquiv.finrank_eq Rspan.toLinearEquiv
  have hdimOrth : Module.finrank ℝ Waᗮ = Module.finrank ℝ Wbᗮ := by
    have ha := Submodule.finrank_add_finrank_orthogonal Wa
    have hb := Submodule.finrank_add_finrank_orthogonal Wb
    omega
  have horth_ex : Nonempty (Waᗮ ≃ₗᵢ[ℝ] Wbᗮ) := by
    let ba := stdOrthonormalBasis ℝ Waᗮ
    let bb := stdOrthonormalBasis ℝ Wbᗮ
    exact ⟨ba.repr.trans ((LinearIsometryEquiv.piLpCongrLeft 2 ℝ ℝ (finCongr hdimOrth)).trans
      bb.repr.symm)⟩
  obtain ⟨Rorth⟩ := horth_ex
  have hsplit : ∀ (W : Submodule ℝ E) (x : E),
      (W.orthogonalProjection x : E) + (Wᗮ.orthogonalProjection x : E) = x := by
    intro W x
    have hsub : x - (W.orthogonalProjection x : E) ∈ Wᗮ :=
      Submodule.sub_starProjection_mem_orthogonal x
    have hmem : (W.orthogonalProjection x : E) ∈ Wᗮᗮ :=
      Submodule.le_orthogonal_orthogonal W (W.orthogonalProjection x).2
    have hdecomp : x = (W.orthogonalProjection x : E) + (x - (W.orthogonalProjection x : E)) := by
      abel
    have hproj : (Wᗮ.orthogonalProjection x : E) = x - (W.orthogonalProjection x : E) := by
      conv_lhs => rw [hdecomp]
      rw [map_add,
        Submodule.orthogonalProjection_mem_subspace_orthogonalComplement_eq_zero hmem,
        Submodule.orthogonalProjection_mem_subspace_eq_self ⟨x - (W.orthogonalProjection x : E), hsub⟩,
        zero_add]
    rw [hproj]
    abel
  let toFun : E → E := fun x =>
    (Rspan (Wa.orthogonalProjection x) : E) + (Rorth (Waᗮ.orthogonalProjection x) : E)
  let invFun : E → E := fun y =>
    (Rspan.symm (Wb.orthogonalProjection y) : E) + (Rorth.symm (Wbᗮ.orthogonalProjection y) : E)
  have hleft : ∀ x : E, invFun (toFun x) = x := by
    intro x
    dsimp only [toFun, invFun]
    set u := Rspan (Wa.orthogonalProjection x)
    set v := Rorth (Waᗮ.orthogonalProjection x)
    have hmem1 : (u : E) ∈ Wb := u.2
    have hmem2 : (v : E) ∈ Wbᗮ := v.2
    have hp1 : Wb.orthogonalProjection ((u : E) + (v : E)) = u := by
      rw [map_add, Submodule.orthogonalProjection_mem_subspace_eq_self,
        Submodule.orthogonalProjection_mem_subspace_orthogonalComplement_eq_zero hmem2, add_zero]
    have hp2 : Wbᗮ.orthogonalProjection ((u : E) + (v : E)) = v := by
      have hmem1' : (u : E) ∈ Wbᗮᗮ := Submodule.le_orthogonal_orthogonal Wb hmem1
      rw [map_add,
        Submodule.orthogonalProjection_mem_subspace_orthogonalComplement_eq_zero hmem1',
        Submodule.orthogonalProjection_mem_subspace_eq_self, zero_add]
    rw [hp1, hp2]
    dsimp only [u, v]
    rw [LinearIsometryEquiv.symm_apply_apply, LinearIsometryEquiv.symm_apply_apply]
    exact hsplit Wa x
  have hright : ∀ y : E, toFun (invFun y) = y := by
    intro y
    dsimp only [toFun, invFun]
    set u := Rspan.symm (Wb.orthogonalProjection y)
    set v := Rorth.symm (Wbᗮ.orthogonalProjection y)
    have hmem1 : (u : E) ∈ Wa := u.2
    have hmem2 : (v : E) ∈ Waᗮ := v.2
    have hp1 : Wa.orthogonalProjection ((u : E) + (v : E)) = u := by
      rw [map_add, Submodule.orthogonalProjection_mem_subspace_eq_self,
        Submodule.orthogonalProjection_mem_subspace_orthogonalComplement_eq_zero hmem2, add_zero]
    have hp2 : Waᗮ.orthogonalProjection ((u : E) + (v : E)) = v := by
      have hmem1' : (u : E) ∈ Waᗮᗮ := Submodule.le_orthogonal_orthogonal Wa hmem1
      rw [map_add,
        Submodule.orthogonalProjection_mem_subspace_orthogonalComplement_eq_zero hmem1',
        Submodule.orthogonalProjection_mem_subspace_eq_self, zero_add]
    rw [hp1, hp2]
    dsimp only [u, v]
    rw [LinearIsometryEquiv.apply_symm_apply, LinearIsometryEquiv.apply_symm_apply]
    exact hsplit Wb y
  have hnorm : ∀ x : E, ‖toFun x‖ = ‖x‖ := by
    intro x
    have hsq : ‖toFun x‖ ^ 2 = ‖x‖ ^ 2 := by
      set pa := Wa.orthogonalProjection x
      set qa := Waᗮ.orthogonalProjection x
      have horth_b : inner ℝ (Rspan pa : E) (Rorth qa : E) = 0 :=
        Submodule.inner_right_of_mem_orthogonal (Rspan pa).2 (Rorth qa).2
      have horth_a : inner ℝ (pa : E) (qa : E) = 0 :=
        Submodule.inner_right_of_mem_orthogonal pa.2 qa.2
      have hx_split : x = (pa : E) + (qa : E) := (hsplit Wa x).symm
      dsimp only [toFun]
      change ‖(Rspan pa : E) + (Rorth qa : E)‖ ^ 2 = ‖x‖ ^ 2
      rw [norm_add_sq_real, horth_b]
      conv_rhs => rw [hx_split]
      rw [norm_add_sq_real, horth_a]
      have hn1 : ‖(Rspan pa : E)‖ = ‖(pa : E)‖ := Rspan.norm_map pa
      have hn2 : ‖(Rorth qa : E)‖ = ‖(qa : E)‖ := Rorth.norm_map qa
      rw [hn1, hn2]
    nlinarith [norm_nonneg (toFun x), norm_nonneg x]
  let R : E ≃ₗᵢ[ℝ] E :=
    { toFun := toFun
      invFun := invFun
      map_add' := fun x y => by
        dsimp only [toFun]
        simp only [map_add, Submodule.coe_add]
        abel
      map_smul' := fun c x => by
        dsimp only [toFun]
        simp only [map_smul, Submodule.coe_smul_of_tower, smul_add, RingHom.id_apply]
      left_inv := hleft
      right_inv := hright
      norm_map' := hnorm }
  refine ⟨R, fun x => ?_⟩
  have hmem' : (x : E) ∈ Waᗮᗮ := Submodule.le_orthogonal_orthogonal Wa x.2
  change (Rspan (Wa.orthogonalProjection (x : E)) : E) +
      (Rorth (Waᗮ.orthogonalProjection (x : E)) : E) = (Rspan x).1
  rw [Submodule.orthogonalProjection_mem_subspace_orthogonalComplement_eq_zero hmem',
    map_zero, ZeroMemClass.coe_zero, add_zero,
    Submodule.orthogonalProjection_mem_subspace_eq_self]

omit [Fintype ι] [Fintype κ] in
/-- **Ambient `O(4)` Extension of Span Gram-Rigidity on `ℍ`.**
In finite-dimensional `ℍ` (`finrank ℝ ℍ = 4`), whenever two point clouds `a : ι → ℍ` and
`b : κ → ℍ` have matching pairwise Gram matrices under a bijection `σ : ι ≃ κ`
(`∀ i j, ⟪a i, a j⟫ = ⟪b (σ i), b (σ j)⟫`), the unique span isometry extends to a global
ambient linear isometry `R : ℍ ≃ₗᵢ[ℝ] ℍ` (reflections included) satisfying `∀ i, R (a i) = b (σ i)`.
(Note: `R` is uniquely determined on `span(range a)` by `platonic_rotation_unique_on_span`,
and non-unique on `(span(range a))ᗮ` whenever `span(range a) ≠ ⊤`.) -/
theorem exists_ambient_quat_isometry_of_gram_eq
    {σ : ι ≃ κ} (a : ι → ℍ) (b : κ → ℍ)
    (hgram : ∀ i j, inner ℝ (a i) (a j) = inner ℝ (b (σ i)) (b (σ j))) :
    ∃ R : ℍ ≃ₗᵢ[ℝ] ℍ, ∀ i, R (a i) = b (σ i) := by
  have hrange : Set.range (b ∘ σ) = Set.range b := σ.surjective.range_comp b
  let Wa : Submodule ℝ ℍ := Submodule.span ℝ (Set.range a)
  let Wb : Submodule ℝ ℍ := Submodule.span ℝ (Set.range b)
  let eSpan : Submodule.span ℝ (Set.range (b ∘ σ)) ≃ₗᵢ[ℝ] Wb :=
    LinearIsometryEquiv.ofEq _ _ (by simp [Wb, hrange])
  obtain ⟨R₀, hR₀⟩ := platonic_rotation_exists_on_span a (b ∘ σ) hgram
  obtain ⟨R, hR⟩ := exists_ambient_isometry_extending_submodule Wa Wb (R₀.trans eSpan)
  refine ⟨R, fun i => ?_⟩
  have hi := hR ⟨a i, Submodule.subset_span ⟨i, rfl⟩⟩
  simpa [eSpan] using hi.trans (hR₀ i)

/-- **SPINE-ROOTED Universal Coupling Manifold Isometry on `ℍ` (Derived from Gram Equality).**
True spine-rooted counterpart of `universal_coupling_manifold_isometry`: assuming ONLY a
coupling-graph isomorphism `σ : ι ≃ κ` and matching Gram matrices on `ℍ`
(`∀ i j, ⟪a i, a j⟫ = ⟪b (σ i), b (σ j)⟫`), constructs an ambient `O(4)` linear isometry
`R : ℍ ≃ₗᵢ[ℝ] ℍ` (reflections included) mapping `a i ↦ b (σ i)`, proves equality of
`couplingDegreeSum`, `couplingDirichletEnergy`, `couplingLoheHamiltonian`, and the
uniform-repulsion Hamiltonian, AND proves **field-level** intertwining of spine-rooted
`coupledLoheGradRHS` across ALL unit quaternion configurations `z : ι → ℍ`! -/
theorem universal_coupling_manifold_isometry_loheRHS_of_gram
    {K : ι → ι → ℝ} {K' : κ → κ → ℝ} {σ : ι ≃ κ}
    (hσ : IsCouplingIsomorphism K K' σ)
    (a : ι → ℍ) (b : κ → ℍ)
    (hgram : ∀ i j, inner ℝ (a i) (a j) = inner ℝ (b (σ i)) (b (σ j))) :
    (∃ R : ℍ ≃ₗᵢ[ℝ] ℍ,
      (∀ i, R (a i) = b (σ i)) ∧
      (∀ (z : ι → ℍ) (i : ι), inner ℝ (z i) (z i) = 1 →
        R (coupledLoheGradRHS K z i) =
          coupledLoheGradRHS K' (fun j' => R (z (σ.symm j'))) (σ i))) ∧
    couplingDegreeSum K' = couplingDegreeSum K ∧
    couplingDirichletEnergy K a = couplingDirichletEnergy K' b ∧
    couplingLoheHamiltonian K a = couplingLoheHamiltonian K' b ∧
    (∀ γ : ℝ, couplingLoheHamiltonian (centeredCoupling K γ) a =
      couplingLoheHamiltonian (centeredCoupling K' γ) b) := by
  obtain ⟨R, hmap⟩ := exists_ambient_quat_isometry_of_gram_eq a b hgram
  have hfun : (fun j => R (a j)) = b ∘ σ := funext hmap
  refine ⟨⟨R, hmap, fun z i hi => ?_⟩, couplingDegreeSum_of_iso hσ, ?_, ?_, ?_⟩
  · rw [coupledLoheGradRHS_linearIsometryEquiv R K z i hi]
    have hcomp : (fun j => R (z j)) = (fun j' => R (z (σ.symm j'))) ∘ σ := by
      funext j; simp
    rw [hcomp]
    exact coupledLoheRHS_of_iso hσ (fun j' => R (z (σ.symm j'))) i
  · rw [← couplingDirichletEnergy_linearIsometryEquiv R K a, hfun]
    exact couplingDirichletEnergy_of_iso hσ b
  · rw [← couplingLoheHamiltonian_linearIsometryEquiv R K a, hfun]
    exact couplingLoheHamiltonian_of_iso hσ b
  · intro γ
    rw [← repulsiveLoheHamiltonian_linearIsometryEquiv R K γ a, hfun]
    exact repulsiveLoheHamiltonian_of_iso hσ γ b

/-- **SPINE-ROOTED Universal Coupling Manifold Isometry (Given Ambient `R : ℍ ≃ₗᵢ[ℝ] ℍ`).**
Given an ambient `O(4)` linear isometry `R : ℍ ≃ₗᵢ[ℝ] ℍ` mapping `a` to `b ∘ σ` along a
coupling-graph isomorphism `σ : ι ≃ κ`, `R` preserves all coupling energies on `(a, b)`
and intertwines spine-rooted `coupledLoheGradRHS` across ALL unit quaternion configurations
`z : ι → ℍ`. -/
theorem universal_coupling_manifold_isometry_loheRHS
    {K : ι → ι → ℝ} {K' : κ → κ → ℝ} {σ : ι ≃ κ}
    (hσ : IsCouplingIsomorphism K K' σ)
    (R : ℍ ≃ₗᵢ[ℝ] ℍ) (a : ι → ℍ) (b : κ → ℍ)
    (hmap : ∀ i, R (a i) = b (σ i)) :
    couplingDegreeSum K' = couplingDegreeSum K ∧
    couplingDirichletEnergy K a = couplingDirichletEnergy K' b ∧
    couplingLoheHamiltonian K a = couplingLoheHamiltonian K' b ∧
    (∀ γ : ℝ, couplingLoheHamiltonian (centeredCoupling K γ) a =
      couplingLoheHamiltonian (centeredCoupling K' γ) b) ∧
    (∀ (z : ι → ℍ) (i : ι), inner ℝ (z i) (z i) = 1 →
      R (coupledLoheGradRHS K z i) =
        coupledLoheGradRHS K' (fun j' => R (z (σ.symm j'))) (σ i)) := by
  have hfun : (fun j => R (a j)) = b ∘ σ := funext hmap
  refine ⟨couplingDegreeSum_of_iso hσ, ?_, ?_, ?_, ?_⟩
  · rw [← couplingDirichletEnergy_linearIsometryEquiv R K a, hfun]
    exact couplingDirichletEnergy_of_iso hσ b
  · rw [← couplingLoheHamiltonian_linearIsometryEquiv R K a, hfun]
    exact couplingLoheHamiltonian_of_iso hσ b
  · intro γ
    rw [← repulsiveLoheHamiltonian_linearIsometryEquiv R K γ a, hfun]
    exact repulsiveLoheHamiltonian_of_iso hσ γ b
  · intro z i hi
    rw [coupledLoheGradRHS_linearIsometryEquiv R K z i hi]
    have hcomp : (fun j => R (z j)) = (fun j' => R (z (σ.symm j'))) ∘ σ := by
      funext j; simp
    rw [hcomp]
    exact coupledLoheRHS_of_iso hσ (fun j' => R (z (σ.symm j'))) i

end CouplingIsomorphismAndUniversality

/-! ## Registered Foundation Nodes -/

section RegisteredNodes

def node_couplingDirichletEnergy_linearIsometry : NodeMeta :=
  { decl := ``couplingDirichletEnergy_linearIsometry,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "LINEAR-ISOMETRY INVARIANCE OF DIRICHLET ENERGY: every linear isometry R : E →ₗᵢ[ℝ] F preserves couplingDirichletEnergy K",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_couplingLoheHamiltonian_linearIsometry : NodeMeta :=
  { decl := ``couplingLoheHamiltonian_linearIsometry,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "LINEAR-ISOMETRY INVARIANCE OF LOHE HAMILTONIAN: every linear isometry R : E →ₗᵢ[ℝ] F preserves couplingLoheHamiltonian K",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_repulsiveLoheHamiltonian_linearIsometry : NodeMeta :=
  { decl := ``repulsiveLoheHamiltonian_linearIsometry,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "LINEAR-ISOMETRY INVARIANCE OF UNIFORM-REPULSION HAMILTONIAN: every linear isometry R : E →ₗᵢ[ℝ] F preserves couplingLoheHamiltonian (centeredCoupling K γ)",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_coupledLoheDescentField_eq_generalizedDirectedLoheField : NodeMeta :=
  { decl := ``coupledLoheDescentField_eq_generalizedDirectedLoheField,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SIGN-EXACT DESCENT FIELD IDENTITY: coupledLoheDescentField K (= -coupledLoheGradField K) equals generalizedDirectedLoheField (fun _ => K) id",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_coupledLoheGradField_eq_neg_generalizedDirectedLoheField : NodeMeta :=
  { decl := ``coupledLoheGradField_eq_neg_generalizedDirectedLoheField,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SIGN-EXACT HALF-GRADIENT FIELD IDENTITY: coupledLoheGradField K equals -generalizedDirectedLoheField (fun _ => K) id",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_coupledLoheGradField_linearIsometry : NodeMeta :=
  { decl := ``coupledLoheGradField_linearIsometry,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "LINEAR-ISOMETRY EQUIVARIANCE OF COUPLED HALF-GRADIENT FIELD: every linear isometry R : E →ₗᵢ[ℝ] F intertwines coupledLoheGradField K",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_coupledLoheGradField_eq_tangentProj_vectorLaplacian : NodeMeta :=
  { decl := ``coupledLoheGradField_eq_tangentProj_vectorLaplacian,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "LAPLACIAN–LOHE TANGENT EQUIVALENCE ON S(E): for unit z_i, coupledLoheGradField K z i = tangentProj (z i) (vectorLaplacianApply K z i)",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_coupledLoheGradField_tangent : NodeMeta :=
  { decl := ``coupledLoheGradField_tangent,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "TANGENCY OF COUPLED HALF-GRADIENT FIELD: for unit z_i, ⟪coupledLoheGradField K z i, z i⟫ = 0",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_coe_coupledLoheGradField_submodule : NodeMeta :=
  { decl := ``coe_coupledLoheGradField_submodule,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SUBSPACE-TO-AMBIENT COERCION COMPATIBILITY: coupledLoheGradField K evaluated in any submodule W ≤ E coerces to ambient coupledLoheGradField K",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_isConstrainedGradientFor_unique : NodeMeta :=
  { decl := ``isConstrainedGradientFor_unique,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "UNIQUENESS OF CONSTRAINED GRADIENT: any two vectors satisfying IsConstrainedGradientFor f x coincide",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_couplingDirichletEnergy_update_expansion : NodeMeta :=
  { decl := ``couplingDirichletEnergy_update_expansion,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EXACT SITEWISE DIRICHLET EXPANSION: for row-k-symmetric K, perturbing site k by v shifts couplingDirichletEnergy by 2⟪(L_K z)_k, v⟫ + (∑_j K_kj - K_kk)‖v‖²",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_hasGradientAt_couplingDirichletEnergy_update : NodeMeta :=
  { decl := ``hasGradientAt_couplingDirichletEnergy_update,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SITEWISE AMBIENT FRÉCHET GRADIENT OF DIRICHLET ENERGY: for row-k-symmetric K on CompleteSpace E, ambient gradient of couplingDirichletEnergy K at z_k is 2 • vectorLaplacianApply K z k",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_couplingDirichletEnergy_constrainedGradient_eq_two_coupledLoheField : NodeMeta :=
  { decl := ``couplingDirichletEnergy_constrainedGradient_eq_two_coupledLoheField,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SITEWISE CONSTRAINED GRADIENT OF DIRICHLET ENERGY: for row-k-symmetric K, unit z_k, and CompleteSpace E, 2 • coupledLoheGradField K z k satisfies IsConstrainedGradientFor for couplingDirichletEnergy K",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_couplingDirichletEnergy_constrainedGradient_iff : NodeMeta :=
  { decl := ``couplingDirichletEnergy_constrainedGradient_iff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "UNIQUE SITEWISE CONSTRAINED GRADIENT IFF: for row-k-symmetric K, unit z_k, and CompleteSpace E, t is the constrained gradient of couplingDirichletEnergy K iff t = 2 • coupledLoheGradField K z k",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_couplingDirichletEnergy_descent_eq_two_directedLohe : NodeMeta :=
  { decl := ``couplingDirichletEnergy_descent_eq_two_directedLohe,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SITEWISE DIRICHLET DESCENT = 2 • DIRECTED LOHE: for row-k-symmetric K, unit z_k, and CompleteSpace E, minus the constrained gradient of couplingDirichletEnergy K equals 2 • generalizedDirectedLoheField (fun _ => K) id z k",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_coupledLoheGradRHS_eq_coupledLoheGradField : NodeMeta :=
  { decl := ``coupledLoheGradRHS_eq_coupledLoheGradField,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED QUATERNION RHS = HALF-GRADIENT FIELD: on unit quaternions S³ ⊂ ℍ, coupledLoheGradRHS K z i = coupledLoheGradField K z i",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; rooted in BridgeLohe.loheRHS" }

def node_coupledLoheGradRHS_tangent : NodeMeta :=
  { decl := ``coupledLoheGradRHS_tangent,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED TANGENCY OF coupledLoheGradRHS: on unit quaternions S³ ⊂ ℍ, ⟪coupledLoheGradRHS K z i, z i⟫ = 0",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; rooted in BridgeLohe.loheRHS" }

def node_coupledLoheGradRHS_linearIsometryEquiv : NodeMeta :=
  { decl := ``coupledLoheGradRHS_linearIsometryEquiv,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED O(4) EQUIVARIANCE OF coupledLoheGradRHS: every linear isometry R : ℍ ≃ₗᵢ[ℝ] ℍ (reflections included) intertwines coupledLoheGradRHS K on unit quaternions",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; rooted in BridgeLohe.loheRHS" }

def node_isometryHub_intertwines_coupledLoheRHS : NodeMeta :=
  { decl := ``isometryHub_intertwines_coupledLoheRHS,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED SHARED HUB FOR coupledLoheGradRHS: inverse-consistent, zero-triangle-holonomy O(4) maps factor through a hub U (unique up to global O(4)); by O(4)-equivariance alone, hub charts and pairwise maps intertwine coupledLoheGradRHS on S³; via hub factorization, transfers decompose through U and R-related unit configurations give identical hub-frame coupledLoheGradRHS velocities",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; bridges OrthogonalHubFactorization to spine-rooted loheRHS" }

def node_su2Flow_ofQuat_unit_eq_coupledLoheRHS : NodeMeta :=
  { decl := ``su2Flow_ofQuat_unit_eq_coupledLoheRHS,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED SU(2) FLOW MATCH (SIGN -2): for row-k-symmetric K and unit-amplitude ofQuat states, SpineSU2.su2Flow equals toMatrixℂ ((-2) • coupledLoheGradRHS (Kr K) q k)",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; connects coupledLoheGradRHS directly to SpineSU2.su2Flow" }

def node_su2Flow_ofQuat_unit_eq_neg_constrainedGradient_dirichlet : NodeMeta :=
  { decl := ``su2Flow_ofQuat_unit_eq_neg_constrainedGradient_dirichlet,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED SU(2) FLOW = NEGATIVE DIRICHLET CONSTRAINED GRADIENT: for row-k-symmetric K and unit-amplitude ofQuat states, SpineSU2.su2Flow equals toMatrixℂ (-t) where t is the sitewise constrained gradient of couplingDirichletEnergy (Kr K)",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; connects Dirichlet constrained gradient directly to SpineSU2.su2Flow" }

def node_couplingIsomorphism_intertwines_energies_and_lohe : NodeMeta :=
  { decl := ``couplingIsomorphism_intertwines_energies_and_lohe,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: universal_plm_manifold.md Theorem 8.1 (finite-graph relabeling core only; slow-manifold shadowing not formalized)"],
    title := "COUPLING-GRAPH RELABELING EQUIVARIANCE (THEOREM 8.1 CORE): on any real inner-product space E, coupling-graph isomorphism preserves degree, Dirichlet, Lohe, and uniform-repulsion energies and intertwines coupledLoheGradField",
    paper := "universal_plm_manifold.md Theorem 8.1 (algebraic core); Formalization 2026-11-26" }

def node_couplingIsomorphism_intertwines_energies_and_loheRHS : NodeMeta :=
  { decl := ``couplingIsomorphism_intertwines_energies_and_loheRHS,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: universal_plm_manifold.md Theorem 8.1 (finite-graph relabeling core only)"],
    title := "COUPLING-GRAPH RELABELING ON ℍ (PURE RELABELING): coupling-graph isomorphism preserves degree and coupling energies and intertwines coupledLoheGradRHS",
    paper := "universal_plm_manifold.md Theorem 8.1 (algebraic core); Formalization 2026-11-26" }

def node_exists_ambient_isometry_extending_submodule : NodeMeta :=
  { decl := ``exists_ambient_isometry_extending_submodule,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FINITE-DIMENSIONAL AMBIENT ISOMETRY EXTENSION: any linear isometry equivalence between subspaces Wa, Wb ≤ E extends to a global ambient linear isometry E ≃ₗᵢ[ℝ] E",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_exists_ambient_quat_isometry_of_gram_eq : NodeMeta :=
  { decl := ``exists_ambient_quat_isometry_of_gram_eq,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "AMBIENT O(4) EXTENSION OF GRAM RIGIDITY ON ℍ: matching pairwise Gram matrices on ℍ extend from the unique span isometry to an ambient linear isometry R : ℍ ≃ₗᵢ[ℝ] ℍ mapping a_i ↦ b_(σ i)",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_universal_coupling_manifold_isometry : NodeMeta :=
  { decl := ``universal_coupling_manifold_isometry,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: universal_plm_manifold.md Theorem 8.1 (algebraic/Gram-isometry core only; Fenichel shadowing and ODE flows not formalized)"],
    title := "GRAM-RIGID UNIVERSAL COUPLING ISOMETRY (FIELD-LEVEL): isomorphic coupling graphs with matching Gram matrices induce a unique (∃!) span linear isometry sending a_i ↦ b_(σ i), preserve all energies, and intertwine coupledLoheGradField on all span configurations",
    paper := "universal_plm_manifold.md Theorem 8.1 (algebraic core) + PlatonicProcrustes; Formalization 2026-11-26" }

def node_universal_coupling_manifold_isometry_loheRHS_of_gram : NodeMeta :=
  { decl := ``universal_coupling_manifold_isometry_loheRHS_of_gram,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-correspondence: universal_plm_manifold.md Theorem 8.1 (algebraic/Gram-isometry core only; Fenichel shadowing and ODE flows not formalized)"],
    title := "SPINE-ROOTED GRAM-RIGID COUPLING ISOMETRY ON ℍ (FIELD-LEVEL): isomorphic coupling graphs with matching Gram matrices on ℍ yield an ambient O(4) linear isometry sending a_i ↦ b_(σ i), preserving all energies and intertwining coupledLoheGradRHS on all unit configurations",
    paper := "universal_plm_manifold.md Theorem 8.1 (algebraic core); rooted in BridgeLohe.loheRHS" }

def node_universal_coupling_manifold_isometry_loheRHS : NodeMeta :=
  { decl := ``universal_coupling_manifold_isometry_loheRHS,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-correspondence: universal_plm_manifold.md Theorem 8.1 (algebraic core only)"],
    title := "SPINE-ROOTED AMBIENT O(4) COUPLING ISOMETRY ON ℍ (FIELD-LEVEL): given ambient R : ℍ ≃ₗᵢ[ℝ] ℍ mapping a_i ↦ b_(σ i), R preserves all coupling energies and intertwines coupledLoheGradRHS on all unit configurations",
    paper := "universal_plm_manifold.md Theorem 8.1 (algebraic core); rooted in BridgeLohe.loheRHS" }

end RegisteredNodes

end Foundation.Rung0.UniversalCouplingManifold

#print axioms Foundation.Rung0.UniversalCouplingManifold.couplingDirichletEnergy_linearIsometry
#print axioms Foundation.Rung0.UniversalCouplingManifold.couplingLoheHamiltonian_linearIsometry
#print axioms Foundation.Rung0.UniversalCouplingManifold.repulsiveLoheHamiltonian_linearIsometry
#print axioms Foundation.Rung0.UniversalCouplingManifold.coupledLoheDescentField_eq_generalizedDirectedLoheField
#print axioms Foundation.Rung0.UniversalCouplingManifold.coupledLoheGradField_eq_neg_generalizedDirectedLoheField
#print axioms Foundation.Rung0.UniversalCouplingManifold.coupledLoheGradField_linearIsometry
#print axioms Foundation.Rung0.UniversalCouplingManifold.coupledLoheGradField_eq_tangentProj_vectorLaplacian
#print axioms Foundation.Rung0.UniversalCouplingManifold.coupledLoheGradField_tangent
#print axioms Foundation.Rung0.UniversalCouplingManifold.coe_coupledLoheGradField_submodule
#print axioms Foundation.Rung0.UniversalCouplingManifold.isConstrainedGradientFor_unique
#print axioms Foundation.Rung0.UniversalCouplingManifold.couplingDirichletEnergy_update_expansion
#print axioms Foundation.Rung0.UniversalCouplingManifold.hasGradientAt_couplingDirichletEnergy_update
#print axioms Foundation.Rung0.UniversalCouplingManifold.couplingDirichletEnergy_constrainedGradient_eq_two_coupledLoheField
#print axioms Foundation.Rung0.UniversalCouplingManifold.couplingDirichletEnergy_constrainedGradient_iff
#print axioms Foundation.Rung0.UniversalCouplingManifold.couplingDirichletEnergy_descent_eq_two_directedLohe
#print axioms Foundation.Rung0.UniversalCouplingManifold.coupledLoheGradRHS_eq_coupledLoheGradField
#print axioms Foundation.Rung0.UniversalCouplingManifold.coupledLoheGradRHS_tangent
#print axioms Foundation.Rung0.UniversalCouplingManifold.coupledLoheGradRHS_linearIsometryEquiv
#print axioms Foundation.Rung0.UniversalCouplingManifold.isometryHub_intertwines_coupledLoheRHS
#print axioms Foundation.Rung0.UniversalCouplingManifold.su2Flow_ofQuat_unit_eq_coupledLoheRHS
#print axioms Foundation.Rung0.UniversalCouplingManifold.su2Flow_ofQuat_unit_eq_neg_constrainedGradient_dirichlet
#print axioms Foundation.Rung0.UniversalCouplingManifold.couplingIsomorphism_intertwines_energies_and_lohe
#print axioms Foundation.Rung0.UniversalCouplingManifold.couplingIsomorphism_intertwines_energies_and_loheRHS
#print axioms Foundation.Rung0.UniversalCouplingManifold.exists_ambient_isometry_extending_submodule
#print axioms Foundation.Rung0.UniversalCouplingManifold.exists_ambient_quat_isometry_of_gram_eq
#print axioms Foundation.Rung0.UniversalCouplingManifold.universal_coupling_manifold_isometry
#print axioms Foundation.Rung0.UniversalCouplingManifold.universal_coupling_manifold_isometry_loheRHS_of_gram
#print axioms Foundation.Rung0.UniversalCouplingManifold.universal_coupling_manifold_isometry_loheRHS
