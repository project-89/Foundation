/-
Rung 0 (substrate) — UNIVERSAL COUPLING MANIFOLD: O(d) GAUGE INVARIANCE,
COUPLED LOHE GRADIENT FLOW, SPINE-ROOTED SU(2) HUB INTERTWINING, AND
COUPLING-ISOMORPHISM / PLATONIC PROCRUSTES UNIVERSALITY.

This module completes the mathematical bridge from weighted coupling graphs and vector
Dirichlet energy (`CouplingLaplacianPlatonic`) through the coupled Lohe / vector Kuramoto
vector field (`BridgeLohe`, `GeneralizedDirectedLoheField`, `SpineSU2`) to `O(d)` Platonic
Procrustes rigidity (`PlatonicProcrustes`, `OrthogonalHubFactorization`,
`PlatonicOscillatorBridge`) and substrate universality (formalizing the exact algebraic/
geometric core of Theorem 8.1 of `universal_plm_manifold.md`).

WHAT IS PROVEN (kernel-checked; zero `sorry`, standard axioms only):
1. **Exact `O(d)` Gauge Invariance & Coupled Lohe Vector Field:**
   - `couplingDirichletEnergy_linearIsometryEquiv`,
     `couplingLoheHamiltonian_linearIsometryEquiv`, &
     `repulsiveLoheHamiltonian_linearIsometryEquiv`:
     Every linear isometry `R : E ≃ₗᵢ[ℝ] F` strictly preserves Dirichlet energy, Lohe
     Hamiltonian, and repulsive centered Lohe Hamiltonian.
   - `coupledLoheField K z i := loheVelocity (z i) (∑ j, K i j • z j)`:
     Proven tangent to `S(E)` (`coupledLoheField_tangent`), strictly equivariant under
     every linear isometry `R : E ≃ₗᵢ[ℝ] F` (`coupledLoheField_linearIsometryEquiv`),
     identically equal to `tangentProj (z i) (vectorLaplacianApply K z i)` on unit states
     (`coupledLoheField_eq_tangentProj_vectorLaplacian`), and directly bridged to
     `GeneralizedDirectedLoheField` with identity transport (`ContinuousLinearMap.id ℝ E`).
2. **Sitewise Riemannian Gradient Flow Bridge (Dirichlet Energy → Coupled Lohe):**
   - `hasGradientAt_couplingDirichletEnergy_update`:
     For symmetric `K`, the sitewise Fréchet gradient of `couplingDirichletEnergy K` at `z k`
     is `2 • vectorLaplacianApply K z k`.
   - `couplingDirichletEnergy_constrainedGradient_eq_two_coupledLoheField` &
     `couplingDirichletEnergy_descent_eq_two_directedLohe`:
     On the unit sphere `‖z k‖ = 1`, the unique induced-metric constrained Riemannian gradient
     of `couplingDirichletEnergy K` is `2 • coupledLoheField K z k`, and its negative
     (gradient descent) is `2 • generalizedDirectedLoheField (fun _ => K) id z k`.
3. **Spine-Rooted SU(2) ≅ S³ Coupled Lohe RHS & O(M) Hub Intertwining (`root := .rooted`):**
   - `coupledLoheRHS K z i := loheRHS (z i) (∑ j, K i j • z j)`:
     Matches `coupledLoheField` on unit quaternions (`coupledLoheRHS_eq_coupledLoheField`),
     is tangent (`coupledLoheRHS_tangent`), is strictly `O(4)`-equivariant
     (`coupledLoheRHS_linearIsometryEquiv`), is intertwined by any zero-holonomy O(M) hub `U`
     from `OrthogonalHubFactorization` (`isometryHub_intertwines_coupledLoheRHS`), and matches
     `SpineSU2.su2Flow` on unit-amplitude symmetric states
     (`su2Flow_ofQuat_unit_eq_coupledLoheRHS`).
4. **Coupling-Graph Isomorphism & Universal Coupling Manifold Isometry:**
   - `couplingIsomorphism_intertwines_energies_and_lohe` &
     `couplingIsomorphism_intertwines_energies_and_loheRHS`:
     Any graph isomorphism `σ : ι ≃ κ` (`∀ i j, K' (σ i) (σ j) = K i j`) preserves Dirichlet
     energy, Lohe Hamiltonian, repulsive Lohe Hamiltonian, and intertwines `coupledLoheField`
     (and spine-rooted `coupledLoheRHS` on `ℍ`).
   - `universal_coupling_manifold_isometry`:
     Combines coupling-graph isomorphism with `PlatonicProcrustes` Gram rigidity: any two
     embeddings `a : ι → E` and `b : κ → F` of isomorphic coupling graphs with matching Gram
     matrices (`⟪a i, a j⟫ = ⟪b (σ i), b (σ j)⟫`) are conjugated by a UNIQUE span linear
     isometry `R : span(range a) ≃ₗᵢ[ℝ] span(range b)` preserving all energies and
     intertwining the full coupled Lohe vector field across the two substrates.
   - `universal_coupling_manifold_isometry_loheRHS` (`root := .rooted`):
     Spine-rooted quaternion counterpart for `coupledLoheRHS` on `ℍ ≅ SU(2)`.

HARD BOUNDARY (do not round up):
- Formalizes exact finite-graph symmetries, sitewise Riemannian gradients on `S(E)`,
  coupling-graph isomorphisms, and Gram-rigid Platonic rotations. Does NOT prove Fenichel
  slow-manifold persistence (`O(ε)` adiabatic shadowing) or that empirical SGD trajectories
  attain exact Gram equality.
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
open scoped BigOperators RealInnerProductSpace Quaternion

/-! ## 1. Exact `O(d)` Gauge Invariance & Coupled Lohe Vector Field -/

section GaugeInvarianceAndLoheField

variable {ι E F : Type*} [Fintype ι]
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- Every linear isometry `R : E ≃ₗᵢ[ℝ] F` strictly preserves `couplingDirichletEnergy K`. -/
theorem couplingDirichletEnergy_linearIsometryEquiv
    (R : E ≃ₗᵢ[ℝ] F) (K : ι → ι → ℝ) (z : ι → E) :
    couplingDirichletEnergy K (fun i => R (z i)) = couplingDirichletEnergy K z := by
  unfold couplingDirichletEnergy
  congr 1
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [← map_sub, R.norm_map]

/-- Every linear isometry `R : E ≃ₗᵢ[ℝ] F` strictly preserves `couplingLoheHamiltonian K`. -/
theorem couplingLoheHamiltonian_linearIsometryEquiv
    (R : E ≃ₗᵢ[ℝ] F) (K : ι → ι → ℝ) (z : ι → E) :
    couplingLoheHamiltonian K (fun i => R (z i)) = couplingLoheHamiltonian K z := by
  unfold couplingLoheHamiltonian
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [R.inner_map_map]

/-- Every linear isometry `R : E ≃ₗᵢ[ℝ] F` preserves the repulsive centered Lohe Hamiltonian
(and hence preserves all balanced liquid-crystal equilibria up to global `O(d)` rotation). -/
theorem repulsiveLoheHamiltonian_linearIsometryEquiv
    (R : E ≃ₗᵢ[ℝ] F) (K : ι → ι → ℝ) (γ : ℝ) (z : ι → E) :
    couplingLoheHamiltonian (centeredCoupling K γ) (fun i => R (z i)) =
      couplingLoheHamiltonian (centeredCoupling K γ) z :=
  couplingLoheHamiltonian_linearIsometryEquiv R (centeredCoupling K γ) z

/-- **The Coupled Lohe Vector Field** built from `BridgeLohe.loheVelocity`:
  `coupledLoheField K z i := loheVelocity (z i) (∑ j, K i j • z j)`.
Note the sign convention inherited from `BridgeLohe`: `loheVelocity z g = -tangentProj z g`,
so on unit states `coupledLoheField K z i = tangentProj (z i) (vectorLaplacianApply K z i)`
is half the constrained Riemannian gradient of `couplingDirichletEnergy K`, while
`-coupledLoheField K z i = generalizedDirectedLoheField (fun _ => K) id z i` is the downhill
Dirichlet-descent / coherence-ascent direction. -/
noncomputable def coupledLoheField (K : ι → ι → ℝ) (z : ι → E) (i : ι) : E :=
  loheVelocity (z i) (∑ j, K i j • z j)

/-- Definitional bridge to `BridgeLohe.loheVelocity`. -/
theorem coupledLoheField_eq_loheVelocity (K : ι → ι → ℝ) (z : ι → E) (i : ι) :
    coupledLoheField K z i = loheVelocity (z i) (∑ j, K i j • z j) :=
  rfl

/-- Exact bridge to `GeneralizedDirectedLoheField` with constant weights `K` and identity
transport `ContinuousLinearMap.id ℝ E`. -/
theorem coupledLoheField_eq_neg_generalizedDirectedLoheField
    (K : ι → ι → ℝ) (z : ι → E) (i : ι) :
    coupledLoheField K z i =
      - generalizedDirectedLoheField (fun _ => K) (fun _ _ => ContinuousLinearMap.id ℝ E) z i := by
  unfold coupledLoheField loheVelocity generalizedDirectedLoheField directedMatrixCoupling
  simp only [ContinuousLinearMap.id_apply]

/-- Equivalent sign-absorbed form: `coupledLoheField K` IS `generalizedDirectedLoheField` with
weights `-K` and identity transport `ContinuousLinearMap.id ℝ E`. -/
theorem coupledLoheField_eq_generalizedDirectedLoheField_neg
    (K : ι → ι → ℝ) (z : ι → E) (i : ι) :
    coupledLoheField K z i =
      generalizedDirectedLoheField (fun _ p q => -(K p q))
        (fun _ _ => ContinuousLinearMap.id ℝ E) z i := by
  unfold coupledLoheField loheVelocity generalizedDirectedLoheField directedMatrixCoupling tangentProj
  simp only [ContinuousLinearMap.id_apply, neg_smul, Finset.sum_neg_distrib, inner_neg_left,
    neg_sub]
  abel

/-- **Exact Laplacian–Lohe Tangent Equivalence on `S(E)`.**
On any unit state `⟪z i, z i⟫ = 1`, the radial degree term `(∑ j, K i j) • z i` of the vector
graph Laplacian is annihilated by `tangentProj (z i)`, so `coupledLoheField K z i` equals
the unit-sphere tangent projection of `vectorLaplacianApply K z i`. -/
theorem coupledLoheField_eq_tangentProj_vectorLaplacian
    (K : ι → ι → ℝ) (z : ι → E) (i : ι) (hi : inner ℝ (z i) (z i) = 1) :
    coupledLoheField K z i = tangentProj (z i) (vectorLaplacianApply K z i) := by
  have hlap : vectorLaplacianApply K z i = (∑ j, K i j) • z i - ∑ j, K i j • z j := by
    unfold vectorLaplacianApply
    simp_rw [smul_sub, Finset.sum_sub_distrib, ← Finset.sum_smul]
  rw [hlap]
  unfold coupledLoheField loheVelocity tangentProj
  rw [inner_sub_left, real_inner_smul_left, hi, mul_one, sub_smul]
  abel

/-- **(a) Tangency to the Unit Sphere.**
Whenever `⟪z i, z i⟫ = 1`, `coupledLoheField K z i` is orthogonal to `z i`. -/
theorem coupledLoheField_tangent
    (K : ι → ι → ℝ) (z : ι → E) (i : ι) (hi : inner ℝ (z i) (z i) = 1) :
    inner ℝ (coupledLoheField K z i) (z i) = 0 := by
  unfold coupledLoheField loheVelocity
  rw [inner_neg_left, tangentProj_tangent _ _ hi, neg_zero]

/-- **(b) Exact `O(d)` Equivariance.**
`coupledLoheField K` is strictly equivariant under EVERY linear isometry `R : E ≃ₗᵢ[ℝ] F`. -/
theorem coupledLoheField_linearIsometryEquiv
    (R : E ≃ₗᵢ[ℝ] F) (K : ι → ι → ℝ) (z : ι → E) (i : ι) :
    R (coupledLoheField K z i) = coupledLoheField K (fun j => R (z j)) i := by
  unfold coupledLoheField
  rw [loheVelocity_linearIsometryEquiv, map_sum]
  congr 1
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [map_smul]

end GaugeInvarianceAndLoheField

/-! ## 2. Exact Sitewise Riemannian Gradient Flow of `couplingDirichletEnergy` on `S(E)` -/

section DirichletGradientFlow

variable {ι E : Type*} [Fintype ι] [DecidableEq ι]
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Exact all-orders sitewise perturbation expansion of `couplingDirichletEnergy K` under
symmetric couplings (`∀ j, K k j = K j k`). The linear term is `2 ⟪(L_K z)_k, v⟫` and the
exact quadratic remainder is `((∑ j, K k j) - K k k) * ‖v‖²`. -/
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
For symmetric couplings `K` on a Hilbert space `E`, the ambient Fréchet gradient of
`x ↦ couplingDirichletEnergy K (Function.update z k x)` at `z k` is
`2 • vectorLaplacianApply K z k`. -/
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

/-- **THE GRADIENT FLOW BRIDGE — Constrained Riemannian Gradient of Dirichlet Energy IS
`2 • coupledLoheField`.**
At any unit state `‖z k‖ = 1`, the unique induced-metric constrained gradient of
`x ↦ couplingDirichletEnergy K (Function.update z k x)` on the unit sphere `S(E)` is
`2 • coupledLoheField K z k`. -/
theorem couplingDirichletEnergy_constrainedGradient_eq_two_coupledLoheField [CompleteSpace E]
    (K : ι → ι → ℝ) (z : ι → E) (k : ι)
    (hK : ∀ j, K k j = K j k) (hk : ‖z k‖ = 1) :
    InnerProductSpace.IsConstrainedGradientFor
      (fun x => couplingDirichletEnergy K (Function.update z k x)) (z k)
      ((2 : ℝ) • coupledLoheField K z k) := by
  have hgrad := InnerProductSpace.HasGradientAt.isConstrainedGradient_sphere hk
    (hasGradientAt_couplingDirichletEnergy_update K z k hK)
  have hzz : inner ℝ (z k) (z k) = 1 := by
    rw [real_inner_self_eq_norm_sq, hk]; norm_num
  have hproj :
      InnerProductSpace.projTangent (z k) ((2 : ℝ) • vectorLaplacianApply K z k) =
        (2 : ℝ) • coupledLoheField K z k := by
    rw [← tangentProj_eq_projTangent, coupledLoheField_eq_tangentProj_vectorLaplacian K z k hzz]
    unfold tangentProj
    rw [real_inner_smul_left, smul_sub, smul_smul]
  rw [hproj] at hgrad
  exact hgrad

/-- **Constrained Gradient Descent of Dirichlet Energy IS `2 • generalizedDirectedLoheField`.**
If `t` is the constrained Riemannian gradient of `couplingDirichletEnergy K` at unit `z k`,
then the downhill gradient-descent velocity `-t` equals
`2 • generalizedDirectedLoheField (fun _ => K) (fun _ _ => ContinuousLinearMap.id ℝ E) z k`. -/
theorem couplingDirichletEnergy_descent_eq_two_directedLohe [CompleteSpace E]
    (K : ι → ι → ℝ) (z : ι → E) (k : ι)
    (hK : ∀ j, K k j = K j k) (hk : ‖z k‖ = 1) {t : E}
    (ht : InnerProductSpace.IsConstrainedGradientFor
      (fun x => couplingDirichletEnergy K (Function.update z k x)) (z k) t) :
    - t = (2 : ℝ) • generalizedDirectedLoheField
      (fun _ => K) (fun _ _ => ContinuousLinearMap.id ℝ E) z k := by
  have ht2 := couplingDirichletEnergy_constrainedGradient_eq_two_coupledLoheField K z k hK hk
  have huniq : t = (2 : ℝ) • coupledLoheField K z k := by
    have hdiff_tan : inner ℝ (z k) (t - (2 : ℝ) • coupledLoheField K z k) = 0 := by
      rw [inner_sub_right, ht.1, ht2.1, sub_zero]
    have hzero : inner ℝ (t - (2 : ℝ) • coupledLoheField K z k)
        (t - (2 : ℝ) • coupledLoheField K z k) = 0 := by
      rw [inner_sub_left, ht.2 _ hdiff_tan, ht2.2 _ hdiff_tan, sub_self]
    exact sub_eq_zero.mp ((inner_self_eq_zero (𝕜 := ℝ)).mp hzero)
  rw [huniq, coupledLoheField_eq_neg_generalizedDirectedLoheField, smul_neg, neg_neg]

end DirichletGradientFlow

/-! ## 3. Spine-Rooted SU(2) ≅ S³ Coupled Lohe RHS & O(M) Hub Factorization -/

section SpineCoupledLoheRHS

variable {ι : Type*} [Fintype ι]

/-- **Spine-Rooted Coupled Lohe RHS on `ℍ ≅ SU(2)`**:
  `coupledLoheRHS K z i := loheRHS (z i) (∑ j, K i j • z j)`,
built directly from the independent `𝔰𝔲(2)` Lie-algebra projection `BridgeLohe.loheRHS`. -/
noncomputable def coupledLoheRHS (K : ι → ι → ℝ) (z : ι → ℍ) (i : ι) : ℍ :=
  loheRHS (z i) (∑ j, K i j • z j)

/-- On unit quaternions, the spine-rooted `coupledLoheRHS` equals `coupledLoheField`. -/
theorem coupledLoheRHS_eq_coupledLoheField
    (K : ι → ι → ℝ) (z : ι → ℍ) (i : ι) (hi : inner ℝ (z i) (z i) = 1) :
    coupledLoheRHS K z i = coupledLoheField K z i :=
  loheRHS_eq_loheVelocity hi

/-- On unit quaternions, the spine-rooted `coupledLoheRHS` is tangent to `S³ ≅ SU(2)`. -/
theorem coupledLoheRHS_tangent
    (K : ι → ι → ℝ) (z : ι → ℍ) (i : ι) (hi : inner ℝ (z i) (z i) = 1) :
    inner ℝ (coupledLoheRHS K z i) (z i) = 0 := by
  rw [coupledLoheRHS_eq_coupledLoheField K z i hi]
  exact coupledLoheField_tangent K z i hi

/-- **SPINE-ROOTED `O(4)` EQUIVARIANCE OF `coupledLoheRHS`.**
Every linear isometry `R : ℍ ≃ₗᵢ[ℝ] ℍ` is strictly equivariant with respect to the
spine-rooted `coupledLoheRHS K` on unit states. -/
theorem coupledLoheRHS_linearIsometryEquiv
    (R : ℍ ≃ₗᵢ[ℝ] ℍ) (K : ι → ι → ℝ) (z : ι → ℍ) (i : ι)
    (hi : inner ℝ (z i) (z i) = 1) :
    R (coupledLoheRHS K z i) = coupledLoheRHS K (fun j => R (z j)) i := by
  unfold coupledLoheRHS
  rw [loheRHS_equivariant_of_linearIsometryEquiv R _ hi, map_sum]
  congr 1
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [map_smul]

/-- **SPINE-ROOTED O(M) HUB INTERTWINING FOR COUPLED LOHE NETWORKS.**
For any nonempty model family with inverse-consistent, zero-holonomy pairwise rotations
`R : μ → μ → (ℍ ≃ₗᵢ[ℝ] ℍ)`, there exists ONE O(M) hub `U : μ → (ℍ ≃ₗᵢ[ℝ] ℍ)` factoring
`R m n = (U n).trans (U m).symm` AND intertwining the full coupled network dynamics
`coupledLoheRHS K` across every coupling graph `(ι, K)` and every model pair `(m, n)`. -/
theorem isometryHub_intertwines_coupledLoheRHS
    {μ : Type*} [Nonempty μ]
    (R : μ → μ → (ℍ ≃ₗᵢ[ℝ] ℍ))
    (hsymm : IsSymmConsistent R)
    (htri : HasTrivialIsometryTriangles R) :
    ∃ U : μ → (ℍ ≃ₗᵢ[ℝ] ℍ),
      (∀ m n, R m n = (U n).trans (U m).symm) ∧
      (∀ m (K : ι → ι → ℝ) (z : ι → ℍ) (i : ι), inner ℝ (z i) (z i) = 1 →
        U m (coupledLoheRHS K z i) = coupledLoheRHS K (fun j => U m (z j)) i) ∧
      (∀ m n (K : ι → ι → ℝ) (z : ι → ℍ) (i : ι), inner ℝ (z i) (z i) = 1 →
        R m n (coupledLoheRHS K z i) =
          (U m).symm (coupledLoheRHS K (fun j => U n (z j)) i)) := by
  obtain ⟨U, hU⟩ := (exactIsometryHub_iff_symm_and_triangle R).mpr ⟨hsymm, htri⟩
  refine ⟨U, hU, fun m K z i hi => coupledLoheRHS_linearIsometryEquiv (U m) K z i hi, ?_⟩
  intro m n K z i hi
  rw [hU m n, LinearIsometryEquiv.trans_apply,
    coupledLoheRHS_linearIsometryEquiv (U n) K z i hi]

/-- **SPINE-ROOTED `SpineSU2.su2Flow` EQUIVALENCE.**
For symmetric coupling `K : Coupling (Fin n)` and unit-amplitude quaternion states
`ofQuat q hq 1`, the spine's `SU(2)` flow IS literally `toMatrixℂ ((-2) • coupledLoheRHS)`. -/
theorem su2Flow_ofQuat_unit_eq_coupledLoheRHS
    {n : ℕ} (K : Coupling (Fin n)) (hK : ∀ i j, K i j = K j i)
    (q : Fin n → ℍ) (hq : ∀ i, ‖q i‖ = 1) (k : Fin n) :
    SpineSU2.su2Flow K (SpineSU2.ofQuat q hq (fun _ => 1)) k =
      Quaternion.toMatrixℂ ((-2 : ℝ) • coupledLoheRHS (Spine.Kr K) q k) := by
  rw [SpineSU2.su2Flow_ofQuat_eq_loheRHS]
  congr 2
  unfold coupledLoheRHS quatDrive SpineSU2.symAmpK
  congr 1
  refine Finset.sum_congr rfl fun j _ => ?_
  have hsymm : Spine.Kr K j k = Spine.Kr K k j := by
    unfold Spine.Kr
    rw [hK j k]
  rw [hsymm]
  simp only [NNReal.coe_one, one_mul, mul_one]
  congr 1
  ring

end SpineCoupledLoheRHS

/-! ## 4. Coupling-Graph Isomorphism & Universal Coupling Manifold Isometry -/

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
preserves `couplingDirichletEnergy` identically. -/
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

/-- Pulling back along a coupling-graph isomorphism preserves the repulsive centered Lohe
Hamiltonian for every repulsion strength `γ : ℝ`. -/
theorem repulsiveLoheHamiltonian_of_iso
    {K : ι → ι → ℝ} {K' : κ → κ → ℝ} {σ : ι ≃ κ}
    (hσ : IsCouplingIsomorphism K K' σ) (γ : ℝ) (z' : κ → E) :
    couplingLoheHamiltonian (centeredCoupling K γ) (z' ∘ σ) =
      couplingLoheHamiltonian (centeredCoupling K' γ) z' := by
  refine couplingLoheHamiltonian_of_iso (fun i j => ?_) z'
  unfold centeredCoupling
  rw [hσ i j]

/-- Pulling back along a coupling-graph isomorphism intertwines `coupledLoheField`. -/
theorem coupledLoheField_of_iso
    {K : ι → ι → ℝ} {K' : κ → κ → ℝ} {σ : ι ≃ κ}
    (hσ : IsCouplingIsomorphism K K' σ) (z' : κ → E) (i : ι) :
    coupledLoheField K (z' ∘ σ) i = coupledLoheField K' z' (σ i) := by
  unfold coupledLoheField
  congr 1
  symm
  rw [← Equiv.sum_comp σ]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [hσ i j]
  rfl

/-- Pulling back along a coupling-graph isomorphism intertwines spine-rooted `coupledLoheRHS`
on `ℍ ≅ SU(2)`. -/
theorem coupledLoheRHS_of_iso
    {K : ι → ι → ℝ} {K' : κ → κ → ℝ} {σ : ι ≃ κ}
    (hσ : IsCouplingIsomorphism K K' σ) (z' : κ → ℍ) (i : ι) :
    coupledLoheRHS K (z' ∘ σ) i = coupledLoheRHS K' z' (σ i) := by
  unfold coupledLoheRHS
  congr 1
  symm
  rw [← Equiv.sum_comp σ]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [hσ i j]
  rfl

/-- **Substrate Universality Bundle (Theorem 8.1 Core — General Hilbert Space `E`).**
Any coupling-graph isomorphism `σ : ι ≃ κ` (`K' (σ i) (σ j) = K i j`) simultaneously
preserves Dirichlet energy, Lohe Hamiltonian, repulsive Lohe Hamiltonian, and intertwines
the full coupled Lohe vector field. -/
theorem couplingIsomorphism_intertwines_energies_and_lohe
    {K : ι → ι → ℝ} {K' : κ → κ → ℝ} {σ : ι ≃ κ}
    (hσ : IsCouplingIsomorphism K K' σ) (z' : κ → E) :
    couplingDirichletEnergy K (z' ∘ σ) = couplingDirichletEnergy K' z' ∧
    couplingLoheHamiltonian K (z' ∘ σ) = couplingLoheHamiltonian K' z' ∧
    (∀ γ : ℝ, couplingLoheHamiltonian (centeredCoupling K γ) (z' ∘ σ) =
      couplingLoheHamiltonian (centeredCoupling K' γ) z') ∧
    (∀ i : ι, coupledLoheField K (z' ∘ σ) i = coupledLoheField K' z' (σ i)) :=
  ⟨couplingDirichletEnergy_of_iso hσ z',
   couplingLoheHamiltonian_of_iso hσ z',
   fun γ => repulsiveLoheHamiltonian_of_iso hσ γ z',
   fun i => coupledLoheField_of_iso hσ z' i⟩

/-- **SPINE-ROOTED Substrate Universality Bundle on `ℍ ≅ SU(2)`.**
Same universality bundle directly intertwining spine-rooted `coupledLoheRHS`. -/
theorem couplingIsomorphism_intertwines_energies_and_loheRHS
    {K : ι → ι → ℝ} {K' : κ → κ → ℝ} {σ : ι ≃ κ}
    (hσ : IsCouplingIsomorphism K K' σ) (z' : κ → ℍ) :
    couplingDirichletEnergy K (z' ∘ σ) = couplingDirichletEnergy K' z' ∧
    couplingLoheHamiltonian K (z' ∘ σ) = couplingLoheHamiltonian K' z' ∧
    (∀ γ : ℝ, couplingLoheHamiltonian (centeredCoupling K γ) (z' ∘ σ) =
      couplingLoheHamiltonian (centeredCoupling K' γ) z') ∧
    (∀ i : ι, coupledLoheRHS K (z' ∘ σ) i = coupledLoheRHS K' z' (σ i)) :=
  ⟨couplingDirichletEnergy_of_iso hσ z',
   couplingLoheHamiltonian_of_iso hσ z',
   fun γ => repulsiveLoheHamiltonian_of_iso hσ γ z',
   fun i => coupledLoheRHS_of_iso hσ z' i⟩

/-- **CAPSTONE — Universal Coupling Manifold Isometry (Coupling Isomorphism + Platonic Rigidity).**
Suppose two coupling graphs `(ι, K)` and `(κ, K')` are isomorphic via `σ : ι ≃ κ`, and
`a : ι → E`, `b : κ → F` are two embeddings in arbitrary real inner-product substrates `E, F`
with matching Gram matrices under `σ` (`∀ i j, ⟪a i, a j⟫ = ⟪b (σ i), b (σ j)⟫`).
Then:
1. There exists a **unique** linear isometry equivalence
   `R : span(range a) ≃ₗᵢ[ℝ] span(range b)` sending every `a i ↦ b (σ i)`;
2. `a` and `b` have identical Dirichlet energy, Lohe Hamiltonian, and repulsive centered
   Lohe Hamiltonian for every `γ : ℝ`;
3. `R` intertwines the FULL coupled Lohe vector field across the two substrates:
   `R (coupledLoheField K a_span i) = coupledLoheField K' b_span (σ i)` for every `i : ι`. -/
theorem universal_coupling_manifold_isometry
    {K : ι → ι → ℝ} {K' : κ → κ → ℝ} {σ : ι ≃ κ}
    (hσ : IsCouplingIsomorphism K K' σ)
    (a : ι → E) (b : κ → F)
    (hgram : ∀ i j, inner ℝ (a i) (a j) = inner ℝ (b (σ i)) (b (σ j))) :
    ∃! R : Submodule.span ℝ (Set.range a) ≃ₗᵢ[ℝ] Submodule.span ℝ (Set.range b),
      (∀ i, (R ⟨a i, Submodule.subset_span ⟨i, rfl⟩⟩).1 = b (σ i)) ∧
      couplingDirichletEnergy K a = couplingDirichletEnergy K' b ∧
      couplingLoheHamiltonian K a = couplingLoheHamiltonian K' b ∧
      (∀ γ : ℝ, couplingLoheHamiltonian (centeredCoupling K γ) a =
        couplingLoheHamiltonian (centeredCoupling K' γ) b) ∧
      (∀ i : ι,
        R (coupledLoheField K (fun j => (⟨a j, Submodule.subset_span ⟨j, rfl⟩⟩ :
            Submodule.span ℝ (Set.range a))) i) =
          coupledLoheField K' (fun j => (⟨b j, Submodule.subset_span ⟨j, rfl⟩⟩ :
            Submodule.span ℝ (Set.range b))) (σ i)) := by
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
  have hField : ∀ i : ι, R (coupledLoheField K a_s i) = coupledLoheField K' b_s (σ i) := by
    intro i
    rw [coupledLoheField_linearIsometryEquiv R K a_s i]
    have hfun : (fun j => R (a_s j)) = b_s ∘ σ := funext hR_sub
    rw [hfun]
    exact coupledLoheField_of_iso hσ b_s i
  refine ⟨R, ⟨hR_map, hDir, hLohe, hRep, hField⟩, ?_⟩
  intro R' hR'
  have hR'_eq : R'.trans eSpan.symm = R₀ := by
    refine platonic_rotation_unique_on_span a (b ∘ σ) (R'.trans eSpan.symm) R₀ ?_ hR₀
    intro i
    change (eSpan.symm (R' (a_s i))).1 = (b ∘ σ) i
    exact hR'.1 i
  ext x
  have hx := congrArg (fun f : Submodule.span ℝ (Set.range a) ≃ₗᵢ[ℝ]
      Submodule.span ℝ (Set.range (b ∘ σ)) => (eSpan (f x)).1) hR'_eq
  simpa [R] using hx

/-- **SPINE-ROOTED Universal Coupling Manifold Isometry on `ℍ ≅ SU(2)`.**
If an ambient `O(4)` rotation `R : ℍ ≃ₗᵢ[ℝ] ℍ` maps unit quaternion configuration `a : ι → ℍ`
to `b ∘ σ` along a coupling-graph isomorphism `σ : ι ≃ κ`, then `R` preserves Dirichlet
energy, Lohe Hamiltonian, repulsive Lohe Hamiltonian, AND intertwines spine-rooted
`coupledLoheRHS` across the two graphs. -/
theorem universal_coupling_manifold_isometry_loheRHS
    {K : ι → ι → ℝ} {K' : κ → κ → ℝ} {σ : ι ≃ κ}
    (hσ : IsCouplingIsomorphism K K' σ)
    (R : ℍ ≃ₗᵢ[ℝ] ℍ) (a : ι → ℍ) (b : κ → ℍ)
    (hmap : ∀ i, R (a i) = b (σ i))
    (ha : ∀ i, inner ℝ (a i) (a i) = 1) :
    couplingDirichletEnergy K a = couplingDirichletEnergy K' b ∧
    couplingLoheHamiltonian K a = couplingLoheHamiltonian K' b ∧
    (∀ γ : ℝ, couplingLoheHamiltonian (centeredCoupling K γ) a =
      couplingLoheHamiltonian (centeredCoupling K' γ) b) ∧
    (∀ i : ι, R (coupledLoheRHS K a i) = coupledLoheRHS K' b (σ i)) := by
  have hfun : (fun j => R (a j)) = b ∘ σ := funext hmap
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [← couplingDirichletEnergy_linearIsometryEquiv R K a, hfun]
    exact couplingDirichletEnergy_of_iso hσ b
  · rw [← couplingLoheHamiltonian_linearIsometryEquiv R K a, hfun]
    exact couplingLoheHamiltonian_of_iso hσ b
  · intro γ
    rw [← repulsiveLoheHamiltonian_linearIsometryEquiv R K γ a, hfun]
    exact repulsiveLoheHamiltonian_of_iso hσ γ b
  · intro i
    rw [coupledLoheRHS_linearIsometryEquiv R K a i (ha i), hfun]
    exact coupledLoheRHS_of_iso hσ b i

end CouplingIsomorphismAndUniversality

/-! ## Registered Foundation Nodes -/

section RegisteredNodes

def node_couplingDirichletEnergy_linearIsometryEquiv : NodeMeta :=
  { decl := ``couplingDirichletEnergy_linearIsometryEquiv,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "O(d) GAUGE INVARIANCE OF DIRICHLET ENERGY: every linear isometry R : E ≃ₗᵢ[ℝ] F strictly preserves couplingDirichletEnergy K",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_coupledLoheField_linearIsometryEquiv : NodeMeta :=
  { decl := ``coupledLoheField_linearIsometryEquiv,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "O(d) EQUIVARIANCE OF COUPLED LOHE FIELD: every linear isometry R intertwines coupledLoheField K identically",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_couplingDirichletEnergy_constrainedGradient_eq_two_coupledLoheField : NodeMeta :=
  { decl := ``couplingDirichletEnergy_constrainedGradient_eq_two_coupledLoheField,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "DIRICHLET–LOHE RIEMANNIAN GRADIENT BRIDGE: on S(E), the unique induced-metric constrained gradient of couplingDirichletEnergy K is 2 • coupledLoheField K",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_coupledLoheRHS_linearIsometryEquiv : NodeMeta :=
  { decl := ``coupledLoheRHS_linearIsometryEquiv,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED COUPLED LOHE O(4) EQUIVARIANCE: every linear isometry on ℍ ≅ SU(2) intertwines spine-rooted coupledLoheRHS K on unit states",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; rooted in BridgeLohe.loheRHS" }

def node_isometryHub_intertwines_coupledLoheRHS : NodeMeta :=
  { decl := ``isometryHub_intertwines_coupledLoheRHS,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED O(M) HUB FOR COUPLED LOHE NETWORKS: zero-holonomy pairwise rotations factor through one hub U intertwining coupledLoheRHS K across every graph",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; bridges OrthogonalHubFactorization to spine-rooted loheRHS" }

def node_su2Flow_ofQuat_unit_eq_coupledLoheRHS : NodeMeta :=
  { decl := ``su2Flow_ofQuat_unit_eq_coupledLoheRHS,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED SU(2) FLOW MATCH: on unit-amplitude symmetric states, SpineSU2.su2Flow equals toMatrixℂ ((-2) • coupledLoheRHS (Kr K) q k)",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; connects coupledLoheRHS directly to SpineSU2.su2Flow" }

def node_couplingIsomorphism_intertwines_energies_and_lohe : NodeMeta :=
  { decl := ``couplingIsomorphism_intertwines_energies_and_lohe,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SUBSTRATE UNIVERSALITY (THEOREM 8.1 CORE): coupling-graph isomorphism preserves Dirichlet, Lohe, and repulsive energies and intertwines coupledLoheField",
    paper := "universal_plm_manifold.md Theorem 8.1; Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_couplingIsomorphism_intertwines_energies_and_loheRHS : NodeMeta :=
  { decl := ``couplingIsomorphism_intertwines_energies_and_loheRHS,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED SUBSTRATE UNIVERSALITY ON SU(2) ≅ S³: coupling-graph isomorphism preserves all coupling energies and intertwines spine-rooted coupledLoheRHS",
    paper := "universal_plm_manifold.md Theorem 8.1; rooted in BridgeLohe.loheRHS" }

def node_universal_coupling_manifold_isometry : NodeMeta :=
  { decl := ``universal_coupling_manifold_isometry,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "UNIVERSAL COUPLING MANIFOLD ISOMETRY: isomorphic coupling graphs with matching Gram matrices are conjugated by a unique Platonic span isometry preserving all energies and intertwining coupledLoheField",
    paper := "universal_plm_manifold.md Theorem 8.1 + PlatonicProcrustes Gram Rigidity; Formalization 2026-11-26" }

def node_universal_coupling_manifold_isometry_loheRHS : NodeMeta :=
  { decl := ``universal_coupling_manifold_isometry_loheRHS,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED UNIVERSAL COUPLING MANIFOLD ISOMETRY ON SU(2): O(4) alignment across isomorphic coupling graphs preserves all energies and intertwines spine-rooted coupledLoheRHS",
    paper := "universal_plm_manifold.md Theorem 8.1; rooted in BridgeLohe.loheRHS" }

end RegisteredNodes

end Foundation.Rung0.UniversalCouplingManifold

#print axioms Foundation.Rung0.UniversalCouplingManifold.couplingDirichletEnergy_linearIsometryEquiv
#print axioms Foundation.Rung0.UniversalCouplingManifold.coupledLoheField_linearIsometryEquiv
#print axioms Foundation.Rung0.UniversalCouplingManifold.couplingDirichletEnergy_constrainedGradient_eq_two_coupledLoheField
#print axioms Foundation.Rung0.UniversalCouplingManifold.couplingDirichletEnergy_descent_eq_two_directedLohe
#print axioms Foundation.Rung0.UniversalCouplingManifold.coupledLoheRHS_linearIsometryEquiv
#print axioms Foundation.Rung0.UniversalCouplingManifold.isometryHub_intertwines_coupledLoheRHS
#print axioms Foundation.Rung0.UniversalCouplingManifold.su2Flow_ofQuat_unit_eq_coupledLoheRHS
#print axioms Foundation.Rung0.UniversalCouplingManifold.couplingIsomorphism_intertwines_energies_and_lohe
#print axioms Foundation.Rung0.UniversalCouplingManifold.couplingIsomorphism_intertwines_energies_and_loheRHS
#print axioms Foundation.Rung0.UniversalCouplingManifold.universal_coupling_manifold_isometry
#print axioms Foundation.Rung0.UniversalCouplingManifold.universal_coupling_manifold_isometry_loheRHS
