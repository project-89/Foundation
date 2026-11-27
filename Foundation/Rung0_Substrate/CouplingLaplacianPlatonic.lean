/-
Rung 0 (substrate) — COUPLING LAPLACIAN, DIRICHLET–LOHE IDENTITY, UNIFORM-REPULSION
POLAR-ORDER DECOMPOSITION, AND ORTHONORMAL-COORDINATE (PARSEVAL) DECOMPOSITION.

This module establishes the exact algebraic and inner-product-space bridge from weighted
coupling graph Laplacians and vector Dirichlet energy on the unit sphere `S(E)` to the
Lohe / vector Kuramoto coupling Hamiltonian, uniform-shift polar-order repulsion, and
Foundation's existing `Fiedler`, `FiedlerEdgeIntegrity`, `GroundedLaplacian`, `Kuramoto`,
and `SpineSU2` primitives.

WHAT IS PROVEN (kernel-checked; zero `sorry`, standard axioms only):
1. **Exact Dirichlet-Energy = Lohe-Hamiltonian Identity on `S(E)`:**
   - `couplingDirichletEnergy_eq_inner_vectorLaplacian` (plus helper
     `couplingDirichletEnergy_eq_weightedNormSq_sub_loheHamiltonian`, unregistered):
     For symmetric coupling `K`, `couplingDirichletEnergy K z = ∑_i ⟪z_i, (L_K z)_i⟫`.
   - `couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian`:
     On the unit sphere (`∀ i, ‖z i‖ = 1`),
       `couplingDirichletEnergy K z = couplingDegreeSum K - couplingLoheHamiltonian K z`.
   - `couplingDirichletEnergy_nonneg`, `couplingDirichletEnergy_eq_zero_iff`,
     `couplingLoheHamiltonian_le_degreeSum`, `couplingLoheHamiltonian_eq_degreeSum_iff`,
     `constant_unit_attains_dirichlet_zero_and_lohe_max`, &
     `couplingDirichletEnergy_eq_zero_consensus_of_connected` (plus concrete witness helper
     `lohe_max_nonvacuity_witness_real`, unregistered):
     When `K ≥ 0`, Dirichlet energy is nonnegative and vanishes iff every positively
     coupled pair is in-phase synchronized / in consensus (`z i = z j`); on unit states
     (`∀ i, ‖z i‖ = 1`), this holds iff `couplingLoheHamiltonian K z` attains its global
     unit-sphere upper bound `couplingDegreeSum K` (witnessed by any constant unit
     configuration, and implying global consensus on connected positive-weight graphs).
2. **Uniform-Repulsion Polar-Order Decomposition & Extremality:**
   - `repulsiveLoheHamiltonian_decomposition` (plus named-operator helper
     `couplingLoheHamiltonian_centeredCoupling`, unregistered):
       `couplingLoheHamiltonian (fun i j => K i j - γ) z = couplingLoheHamiltonian K z - γ * ‖∑ i, z i‖²`.
   - `orderParam_norm_sq_le_card_sq` & `orderParam_norm_sq_eq_card_sq_iff` (plus witness
     helper `collapsed_unit_orderParam_sq`, unregistered):
     On unit states (`∀ i, ‖z i‖ = 1`), the unnormalized squared polar order parameter
     (`‖∑ i, z i‖² = |ι|² R²` where `R = ‖∑ z_i‖ / |ι|`) satisfies `‖∑ i, z i‖² ≤ |ι|²`,
     with equality IF AND ONLY IF all sites are in consensus (`∀ i j, z i = z j`).
   - `repulsiveDirichletEnergy_decomposition` & `repulsiveDirichletEnergy_shift_bounds`:
     On unit states, subtracting a uniform constant `γ` from every entry of `K` (including
     diagonal `i = j` terms) shifts Dirichlet energy by `-γ * (|ι|² - ‖∑ i, z i‖²)`.
     For `γ ≥ 0`, this shift lies in `[-γ * |ι|², 0]`; for `γ > 0`, the maximum reduction
     `-γ * |ι|²` is attained iff `∑ i, z i = 0`, and zero reduction is attained iff
     `∀ i j, z i = z j`.
   - `centered_mean_zero_maximizes_repulsion_bonus` (for `γ > 0`) and weak helper
     `centered_mean_zero_ge_repulsiveLohe` (for `γ ≥ 0`, unregistered):
     For `γ > 0`, a zero-mean configuration (`∑ i, z₀ i = 0`) pays zero polar repulsion
     penalty, strictly improving `couplingLoheHamiltonian (centeredCoupling K γ)` over any
     non-centered configuration of equal attractive Hamiltonian.
   - `exists_zero_mean_unit_euclidean2_iff` (using helper
     `not_exists_zero_mean_unit_of_card_eq_one`, unregistered):
     Non-vacuity dichotomy: a zero-mean unit configuration `Fin n → EuclideanSpace ℝ (Fin 2)`
     exists IF AND ONLY IF `n ≠ 1` (impossible at `n = 1`, witnessed by roots of unity for `n ≥ 2`).
   - `fiedlerCentered_zero_repulsion_penalty` (helper; unregistered):
     Connects directly to `Fiedler.fiedlerCentered` / `Fiedler.fiedler_sum_zero`.
3. **Orthonormal-Coordinate (Parseval) Decomposition & Bridge to `FiedlerEdgeIntegrity`, `GroundedLaplacian`:**
   - `couplingDirichletEnergy_of_simpleFiedler` (using helpers
     `couplingDirichletEnergy_real_eq_laplacian_quadForm` and
     `couplingDirichletEnergy_of_laplacianEigenpair`, unregistered):
     A unit Fiedler eigenvector has Dirichlet energy equal to its Fiedler eigenvalue `λ`.
   - `couplingDirichletEnergy_eq_sum_laplacian_quadForms` (using helper
     `couplingDirichletEnergy_eq_sum_coords`, plus helper `couplingLoheHamiltonian_eq_sum_coords`,
     both unregistered):
     For symmetric `K` and ANY orthonormal basis `b : OrthonormalBasis κ ℝ E` (implicitly
     finite-dimensional via `[Fintype κ]`), vector Dirichlet energy decomposes identically as the
     Parseval sum of 1D scalar Laplacian quadratic forms
     `∑ k, ∑ i, ⟪b k, z i⟫ * weightedLaplacianApply K (fun j => ⟪b k, z j⟫) i`.
   - `couplingDirichletEnergy_pos_of_clamped`:
     For scalar `x : ι → ℝ`, weights `w ≥ 0` on off-diagonal edges touching `F`, and
     positive-weight paths from every `i ∈ F` to some clamped vertex `b ∉ F`, every nonzero
     `F`-supported `x` satisfies `0 < couplingDirichletEnergy w x`, via
     `GroundedLaplacian.clamped_dirichlet_posDef`.
4. **Spine-Rooted Links to `SpineSU2.su2Energy` and `Kuramoto.kuramotoEnergy`:**
   - `su2Energy_ofQuat_eq_neg_two_loheHamiltonian` &
     `su2Energy_ofQuat_unit_eq_neg_two_loheHamiltonian` (primary `.rooted` bridges):
     On quaternion-realized `SU(2)` states with arbitrary amplitudes `a : Fin n → NNReal`,
     `SpineSU2.su2Energy K (ofQuat q hq a) = -2 * couplingLoheHamiltonian (Kr K) (fun i => (a i : ℝ) • q i)`;
     for unit amplitudes `a ≡ 1`, `su2Energy = -2 * couplingLoheHamiltonian (Kr K) q`.
   - `couplingDirichletEnergy_eq_degreeSum_add_half_su2Energy` (`.rooted` unit-sphere corollary):
     On unit-amplitude quaternion states, `couplingDirichletEnergy (Kr K) q = couplingDegreeSum (Kr K) + su2Energy / 2`.
   - `kuramotoLine_secondDeriv_eq_two_couplingDirichletEnergy` (`.rooted`):
     For `kuramotoEnergy K φ = -∑_i ∑_j K i j * cos(φ i - φ j)`, the second directional
     derivative along `x` at `θ` equals `2 * couplingDirichletEnergy` with effective
     (possibly signed) weights `K i j * cos (θ i - θ j)`.

HARD BOUNDARY (do not round up):
- Proves exact finite-graph algebraic and real inner-product-space identities (no
  `CompleteSpace` hypothesis is required).
- `centeredCoupling K γ i j := K i j - γ` is a uniform constant shift across ALL `(i, j)`
  (including diagonal `i = j` terms, so on unit states the polar penalty is
  `γ * (|ι| + ∑_{i≠j} ⟪z_i, z_j⟫)`), NOT subtraction of the empirical mean of `K`.
  Subtracting `γ > 0` penalizes the unnormalized polar order parameter `‖∑ i, z i‖²`
  (where conventional normalized polar order is `R = ‖∑ z_i‖ / |ι|`), NOT nematic
  liquid-crystal order (`Q = ⟨zzᵀ⟩ - I/d`), does NOT prevent collapse for arbitrary `K`
  (e.g. if `K i j = k > γ > 0`, consensus still maximizes `couplingLoheHamiltonian (centeredCoupling K γ)`),
  and no dynamical critical point or equilibrium is characterized in this module.
- `couplingDirichletEnergy_eq_sum_coords` and `couplingDirichletEnergy_eq_sum_laplacian_quadForms`
  are Parseval coordinate decompositions in an orthonormal basis of a finite-dimensional
  substrate `E`, NOT a spectral eigendecomposition of the graph Laplacian `L_K`.
- In `kuramotoLine_secondDeriv_eq_two_couplingDirichletEnergy`, the effective weights
  `K i j * cos (θ i - θ j)` can be negative away from synchronization, so the resulting
  Dirichlet form is signed.
- Does NOT claim that empirical couplings are symmetric, nonnegative, or converge to global
  Dirichlet minima.
- `NodeMeta.imports := []` follows `Foundation.Meta.NodeMeta.imports` (external carried
  results only; Lean-level dependencies are tracked mechanically by `Tools/GenViews.lean`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Fiedler
import Foundation.Rung0_Substrate.FiedlerEdgeIntegrity
import Foundation.Rung0_Substrate.GroundedLaplacian
import Foundation.Rung0_Substrate.PlatonicSubspaceGeometry
import Foundation.Rung0_Substrate.SpineSU2

namespace Foundation.Rung0.CouplingLaplacianPlatonic

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.PlatonicSubspace
open scoped BigOperators RealInnerProductSpace Quaternion

/-! ## 1. Exact Dirichlet-Energy = Lohe-Hamiltonian Identity on the Unit Sphere -/

section DirichletLoheKey

variable {ι E : Type*} [Fintype ι]
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **Coupling Dirichlet energy** of a vector configuration `z : ι → E` on a weighted graph `K`:
  `E_Dir(K, z) = (1 / 2) * ∑_i ∑_j K i j * ‖z i - z j‖²`.
Note: diagonal terms `i = j` vanish identically since `‖z i - z i‖ = 0`. -/
noncomputable def couplingDirichletEnergy (K : ι → ι → ℝ) (z : ι → E) : ℝ :=
  (1 / 2 : ℝ) * ∑ i, ∑ j, K i j * ‖z i - z j‖ ^ 2

/-- **Coupling Lohe / vector Kuramoto Hamiltonian**:
  `H_Lohe(K, z) = ∑_i ∑_j K i j * ⟪z i, z j⟫_ℝ` (ordered double sum, diagonal `i = j` included). -/
noncomputable def couplingLoheHamiltonian (K : ι → ι → ℝ) (z : ι → E) : ℝ :=
  ∑ i, ∑ j, K i j * inner ℝ (z i) (z j)

/-- **Total coupling degree weight**: `D(K) = ∑_i ∑_j K i j` (diagonal `i = j` included). -/
noncomputable def couplingDegreeSum (K : ι → ι → ℝ) : ℝ :=
  ∑ i, ∑ j, K i j

/-- **Vector-valued weighted graph Laplacian action**:
  `(L_K z)_i = ∑_j K i j • (z i - z j)`. -/
noncomputable def vectorLaplacianApply (K : ι → ι → ℝ) (z : ι → E) (i : ι) : E :=
  ∑ j, K i j • (z i - z j)

/-- For symmetric couplings `K`, the vector Dirichlet energy equals the degree-weighted
squared-norm sum minus the Lohe Hamiltonian (for arbitrary norms, not yet restricted to `S(E)`). -/
theorem couplingDirichletEnergy_eq_weightedNormSq_sub_loheHamiltonian
    (K : ι → ι → ℝ) (hK : ∀ i j, K i j = K j i) (z : ι → E) :
    couplingDirichletEnergy K z =
      (∑ i, ∑ j, K i j * ‖z i‖ ^ 2) - couplingLoheHamiltonian K z := by
  have hswap : (∑ i, ∑ j, K i j * ‖z j‖ ^ 2) = ∑ i, ∑ j, K i j * ‖z i‖ ^ 2 := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [hK j i]
  have hexp :
      (∑ i, ∑ j, K i j * ‖z i - z j‖ ^ 2) =
        (∑ i, ∑ j, K i j * ‖z i‖ ^ 2) +
        (∑ i, ∑ j, K i j * ‖z j‖ ^ 2) -
        2 * couplingLoheHamiltonian K z := by
    unfold couplingLoheHamiltonian
    rw [Finset.mul_sum]
    simp_rw [Finset.mul_sum]
    rw [← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [norm_sub_sq_real]
    ring
  unfold couplingDirichletEnergy
  rw [hexp, hswap]
  ring

/-- For symmetric couplings `K`, the vector Dirichlet energy equals the inner-product
quadratic form of the vector graph Laplacian: `E_Dir(K, z) = ∑_i ⟪z i, (L_K z) i⟫_ℝ`. -/
theorem couplingDirichletEnergy_eq_inner_vectorLaplacian
    (K : ι → ι → ℝ) (hK : ∀ i j, K i j = K j i) (z : ι → E) :
    couplingDirichletEnergy K z = ∑ i, inner ℝ (z i) (vectorLaplacianApply K z i) := by
  rw [couplingDirichletEnergy_eq_weightedNormSq_sub_loheHamiltonian K hK z]
  unfold vectorLaplacianApply couplingLoheHamiltonian
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [inner_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [real_inner_smul_right, inner_sub_right, real_inner_self_eq_norm_sq]
  ring

/-- **Exact Dirichlet-Energy = Lohe-Hamiltonian Identity on `S(E)`.**
Whenever every site lies on the unit sphere (`∀ i, ‖z i‖ = 1`),
  `couplingDirichletEnergy K z = couplingDegreeSum K - couplingLoheHamiltonian K z`.
(No symmetry assumption on `K` is needed on the unit sphere.) Minimizing the graph Dirichlet
energy on the unit sphere is identically maximizing the Lohe / vector Kuramoto coupling
Hamiltonian. -/
theorem couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian
    (K : ι → ι → ℝ) (z : ι → E) (hz : ∀ i, ‖z i‖ = 1) :
    couplingDirichletEnergy K z = couplingDegreeSum K - couplingLoheHamiltonian K z := by
  unfold couplingDirichletEnergy couplingDegreeSum couplingLoheHamiltonian
  have hpt : ∀ i j, K i j * ‖z i - z j‖ ^ 2 = 2 * (K i j - K i j * inner ℝ (z i) (z j)) := by
    intro i j
    rw [unit_sq_dist_eq_two_one_sub_inner (hz i) (hz j)]
    ring
  simp_rw [hpt, ← Finset.mul_sum]
  rw [← mul_assoc]
  norm_num

omit [InnerProductSpace ℝ E] in
/-- For nonnegative coupling weights, the coupling Dirichlet energy is always nonnegative. -/
theorem couplingDirichletEnergy_nonneg
    (K : ι → ι → ℝ) (z : ι → E) (hK : ∀ i j, 0 ≤ K i j) :
    0 ≤ couplingDirichletEnergy K z := by
  unfold couplingDirichletEnergy
  refine mul_nonneg (by norm_num) ?_
  exact Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ =>
    mul_nonneg (hK i j) (sq_nonneg _)

omit [InnerProductSpace ℝ E] in
/-- **Consensus Characterization of Zero Dirichlet Energy.**
For nonnegative coupling weights `K ≥ 0`, `couplingDirichletEnergy K z = 0` IF AND ONLY IF
every positively coupled pair is in-phase synchronized / in consensus
(`∀ i j, 0 < K i j → z i = z j`). -/
theorem couplingDirichletEnergy_eq_zero_iff
    (K : ι → ι → ℝ) (z : ι → E) (hK : ∀ i j, 0 ≤ K i j) :
    couplingDirichletEnergy K z = 0 ↔ ∀ i j, 0 < K i j → z i = z j := by
  have hterm : ∀ i j : ι, 0 ≤ K i j * ‖z i - z j‖ ^ 2 :=
    fun i j => mul_nonneg (hK i j) (sq_nonneg _)
  constructor
  · intro hzero i j hpos
    unfold couplingDirichletEnergy at hzero
    have hsum : (∑ a, ∑ b, K a b * ‖z a - z b‖ ^ 2) = 0 := by linarith
    have houter := (Finset.sum_eq_zero_iff_of_nonneg
      (fun a _ => Finset.sum_nonneg fun b _ => hterm a b)).mp hsum i (Finset.mem_univ i)
    have hinner := (Finset.sum_eq_zero_iff_of_nonneg (fun b _ => hterm i b)).mp houter j
      (Finset.mem_univ j)
    rcases mul_eq_zero.mp hinner with hK0 | hnorm0
    · exact absurd hK0 (ne_of_gt hpos)
    · have hnorm : ‖z i - z j‖ = 0 := (pow_eq_zero_iff (by norm_num : (2 : ℕ) ≠ 0)).mp hnorm0
      exact sub_eq_zero.mp (norm_eq_zero.mp hnorm)
  · intro hlock
    unfold couplingDirichletEnergy
    have hsum : (∑ i, ∑ j, K i j * ‖z i - z j‖ ^ 2) = 0 := by
      refine Finset.sum_eq_zero fun i _ => Finset.sum_eq_zero fun j _ => ?_
      rcases eq_or_lt_of_le (hK i j) with hK0 | hpos
      · rw [← hK0, zero_mul]
      · rw [hlock i j hpos, sub_self, norm_zero]
        simp
    rw [hsum, mul_zero]

omit [InnerProductSpace ℝ E] in
/-- **Connected-Graph Global Consensus Corollary.**
If `K ≥ 0`, `couplingDirichletEnergy K z = 0`, and every pair of vertices is linked by a
directed path of strictly positive weights, then `z` is globally constant (`∀ i j, z i = z j`). -/
theorem couplingDirichletEnergy_eq_zero_consensus_of_connected
    (K : ι → ι → ℝ) (z : ι → E) (hK : ∀ i j, 0 ≤ K i j)
    (hzero : couplingDirichletEnergy K z = 0)
    (hconn : ∀ i j : ι, Relation.ReflTransGen (fun a b => 0 < K a b) i j) :
    ∀ i j : ι, z i = z j := by
  have hedge := (couplingDirichletEnergy_eq_zero_iff K z hK).mp hzero
  intro i j
  induction hconn i j with
  | refl => rfl
  | tail _ hab ih => exact ih.trans (hedge _ _ hab)

/-- **Global Upper Bound on the Lohe Hamiltonian on `S(E)`.**
On unit states with nonnegative couplings, `couplingLoheHamiltonian K z ≤ couplingDegreeSum K`. -/
theorem couplingLoheHamiltonian_le_degreeSum
    (K : ι → ι → ℝ) (z : ι → E) (hK : ∀ i j, 0 ≤ K i j) (hz : ∀ i, ‖z i‖ = 1) :
    couplingLoheHamiltonian K z ≤ couplingDegreeSum K := by
  have hnn := couplingDirichletEnergy_nonneg K z hK
  rw [couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian K z hz] at hnn
  linarith

/-- **Global Maximum Characterization of the Lohe Hamiltonian on `S(E)`.**
On unit states with nonnegative couplings, `couplingLoheHamiltonian K z = couplingDegreeSum K`
if and only if every positively coupled pair is in consensus (`z i = z j`). -/
theorem couplingLoheHamiltonian_eq_degreeSum_iff
    (K : ι → ι → ℝ) (z : ι → E) (hK : ∀ i j, 0 ≤ K i j) (hz : ∀ i, ‖z i‖ = 1) :
    couplingLoheHamiltonian K z = couplingDegreeSum K ↔ ∀ i j, 0 < K i j → z i = z j := by
  rw [← couplingDirichletEnergy_eq_zero_iff K z hK,
    couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian K z hz, sub_eq_zero, eq_comm]

/-- **Attainment Witness (Constant Unit Configuration).**
Whenever `E` contains a unit vector `u` (`‖u‖ = 1`), the constant configuration `fun _ => u`
attains `couplingDirichletEnergy K = 0` and `couplingLoheHamiltonian K = couplingDegreeSum K`
simultaneously (backing non-vacuity of the global minimum / maximum bounds). -/
theorem constant_unit_attains_dirichlet_zero_and_lohe_max
    (K : ι → ι → ℝ) (u : E) (hu : ‖u‖ = 1) :
    (∀ i : ι, ‖(fun _ : ι => u) i‖ = 1) ∧
    couplingDirichletEnergy K (fun _ => u) = 0 ∧
    couplingLoheHamiltonian K (fun _ => u) = couplingDegreeSum K := by
  refine ⟨fun _ => hu, ?_, ?_⟩
  · unfold couplingDirichletEnergy
    simp
  · have hdir : couplingDirichletEnergy K (fun _ => u) = 0 := by
      unfold couplingDirichletEnergy; simp
    have hkey := couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian K (fun _ => u) (fun _ => hu)
    linarith

/-- Concrete non-vacuity witness in `E = ℝ`: `z ≡ 1` attains `E_Dir = 0` and `H_Lohe = D(K)`. -/
theorem lohe_max_nonvacuity_witness_real (K : ι → ι → ℝ) :
    (∀ i : ι, ‖(fun _ : ι => (1 : ℝ)) i‖ = 1) ∧
    couplingDirichletEnergy K (fun _ => (1 : ℝ)) = 0 ∧
    couplingLoheHamiltonian K (fun _ => (1 : ℝ)) = couplingDegreeSum K :=
  constant_unit_attains_dirichlet_zero_and_lohe_max K (1 : ℝ) (by norm_num)

end DirichletLoheKey

/-! ## 2. Uniform-Repulsion Polar-Order Decomposition & Extremality -/

section UniformRepulsionPolarOrder

variable {ι E : Type*} [Fintype ι]
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **Uniform-shift (repulsive) coupling operator**: subtracts a uniform constant `γ` from
every entry `(i, j)` of `K` (including diagonal `i = j` terms).
Note: this is a uniform constant shift by `γ`, NOT subtraction of the empirical mean of `K`.
When `γ > 0`, it subtracts the polar penalty `γ * ‖∑ i, z i‖²` from `couplingLoheHamiltonian K z`. -/
def centeredCoupling (K : ι → ι → ℝ) (γ : ℝ) (i j : ι) : ℝ :=
  K i j - γ

/-- Exact polar order-parameter norm-squared identity: `‖∑_i z i‖² = ∑_i ∑_j ⟪z i, z j⟫_ℝ`
(including diagonal `i = j` terms, so on unit states `‖∑_i z i‖² = |ι| + ∑_{i≠j} ⟪z i, z j⟫_ℝ`). -/
theorem norm_sq_sum_eq_sum_inner (z : ι → E) :
    ‖∑ i, z i‖ ^ 2 = ∑ i, ∑ j, inner ℝ (z i) (z j) := by
  rw [← real_inner_self_eq_norm_sq, sum_inner]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [inner_sum]

/-- **Polar Order-Parameter Upper Bound on `S(E)`.**
For any unit configuration `z : ι → E` (`∀ i, ‖z i‖ = 1`), the squared polar order parameter
satisfies `‖∑ i, z i‖² ≤ |ι|²`. -/
theorem orderParam_norm_sq_le_card_sq (z : ι → E) (hz : ∀ i, ‖z i‖ = 1) :
    ‖∑ i, z i‖ ^ 2 ≤ (Fintype.card ι : ℝ) ^ 2 := by
  have h1 : couplingDirichletEnergy (fun _ _ : ι => (1 : ℝ)) z =
      (Fintype.card ι : ℝ) ^ 2 - ‖∑ i, z i‖ ^ 2 := by
    rw [couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian _ z hz]
    have hdeg : couplingDegreeSum (fun _ _ : ι => (1 : ℝ)) = (Fintype.card ι : ℝ) ^ 2 := by
      unfold couplingDegreeSum
      simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one]
      ring
    have hlohe : couplingLoheHamiltonian (fun _ _ : ι => (1 : ℝ)) z = ‖∑ i, z i‖ ^ 2 := by
      rw [norm_sq_sum_eq_sum_inner]
      unfold couplingLoheHamiltonian
      simp only [one_mul]
    rw [hdeg, hlohe]
  have hnn : 0 ≤ couplingDirichletEnergy (fun _ _ : ι => (1 : ℝ)) z :=
    couplingDirichletEnergy_nonneg _ z (fun _ _ => zero_le_one)
  linarith

/-- **Polar Order-Parameter Extremality Characterization on `S(E)`.**
For any unit configuration `z : ι → E` (`∀ i, ‖z i‖ = 1`), the polar order parameter attains
its maximum `‖∑ i, z i‖² = |ι|²` IF AND ONLY IF all sites collapse to a single common unit
direction (`∀ i j, z i = z j`). -/
theorem orderParam_norm_sq_eq_card_sq_iff (z : ι → E) (hz : ∀ i, ‖z i‖ = 1) :
    ‖∑ i, z i‖ ^ 2 = (Fintype.card ι : ℝ) ^ 2 ↔ ∀ i j : ι, z i = z j := by
  have h1 : couplingDirichletEnergy (fun _ _ : ι => (1 : ℝ)) z =
      (Fintype.card ι : ℝ) ^ 2 - ‖∑ i, z i‖ ^ 2 := by
    rw [couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian _ z hz]
    have hdeg : couplingDegreeSum (fun _ _ : ι => (1 : ℝ)) = (Fintype.card ι : ℝ) ^ 2 := by
      unfold couplingDegreeSum
      simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one]
      ring
    have hlohe : couplingLoheHamiltonian (fun _ _ : ι => (1 : ℝ)) z = ‖∑ i, z i‖ ^ 2 := by
      rw [norm_sq_sum_eq_sum_inner]
      unfold couplingLoheHamiltonian
      simp only [one_mul]
    rw [hdeg, hlohe]
  have hiff := couplingDirichletEnergy_eq_zero_iff (fun _ _ : ι => (1 : ℝ)) z (fun _ _ => zero_le_one)
  rw [h1, sub_eq_zero, eq_comm] at hiff
  simpa using hiff

/-- **Uniform-Repulsion Polar-Order Hamiltonian Decomposition.**
Subtracting a uniform constant `γ` from every entry `(i, j)` of `K` shifts the Lohe
Hamiltonian by `-γ * ‖∑_i z i‖²`:
  `couplingLoheHamiltonian (fun i j => K i j - γ) z = couplingLoheHamiltonian K z - γ * ‖∑ i, z i‖²`.
When `γ > 0`, this penalizes polar alignment `‖∑_i z i‖²` (though collapse can still maximize
the shifted Hamiltonian if attractive couplings `K` dominate `γ`). -/
theorem repulsiveLoheHamiltonian_decomposition (K : ι → ι → ℝ) (γ : ℝ) (z : ι → E) :
    couplingLoheHamiltonian (fun i j => K i j - γ) z =
      couplingLoheHamiltonian K z - γ * ‖∑ i, z i‖ ^ 2 := by
  unfold couplingLoheHamiltonian
  rw [norm_sq_sum_eq_sum_inner, Finset.mul_sum]
  simp_rw [Finset.mul_sum]
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  ring

/-- Named-operator form of `repulsiveLoheHamiltonian_decomposition`. -/
theorem couplingLoheHamiltonian_centeredCoupling (K : ι → ι → ℝ) (γ : ℝ) (z : ι → E) :
    couplingLoheHamiltonian (centeredCoupling K γ) z =
      couplingLoheHamiltonian K z - γ * ‖∑ i, z i‖ ^ 2 :=
  repulsiveLoheHamiltonian_decomposition K γ z

/-- **Uniform-Repulsion Dirichlet Energy Decomposition on `S(E)`.**
On unit states (`∀ i, ‖z i‖ = 1`), subtracting a uniform constant `γ` from every entry of `K`
shifts the Dirichlet energy by `-γ * (|ι|² - ‖∑ i, z i‖²)`.
Note: the sign of the shift depends on `γ` (for `γ ≥ 0`, `couplingDirichletEnergy` is lowered
by at most `γ * |ι|²`; for `γ < 0`, the direction reverses). See `repulsiveDirichletEnergy_shift_bounds`. -/
theorem repulsiveDirichletEnergy_decomposition
    (K : ι → ι → ℝ) (γ : ℝ) (z : ι → E) (hz : ∀ i, ‖z i‖ = 1) :
    couplingDirichletEnergy (centeredCoupling K γ) z =
      couplingDirichletEnergy K z - γ * ((Fintype.card ι : ℝ) ^ 2 - ‖∑ i, z i‖ ^ 2) := by
  rw [couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian (centeredCoupling K γ) z hz,
    couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian K z hz,
    couplingLoheHamiltonian_centeredCoupling]
  have hdeg : couplingDegreeSum (centeredCoupling K γ) =
      couplingDegreeSum K - γ * (Fintype.card ι : ℝ) ^ 2 := by
    unfold couplingDegreeSum centeredCoupling
    simp_rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
    ring
  rw [hdeg]
  ring

/-- **Extremal Bounds for the Uniform-Repulsion Dirichlet Shift (`γ ≥ 0`, `γ > 0`).**
On unit states (`∀ i, ‖z i‖ = 1`):
1. For any `γ ≥ 0`, the uniform shift lowers `couplingDirichletEnergy` by between `0` and
   `γ * |ι|²`:
   `E_Dir(K, z) - γ * |ι|² ≤ E_Dir(K - γ, z) ≤ E_Dir(K, z)`.
2. For any `γ > 0`, the maximum energy reduction (`E_Dir(K - γ, z) = E_Dir(K, z) - γ * |ι|²`)
   holds IF AND ONLY IF `∑ i, z i = 0`, and zero reduction (`E_Dir(K - γ, z) = E_Dir(K, z)`)
   holds IF AND ONLY IF all sites collapse to consensus (`∀ i j, z i = z j`). -/
theorem repulsiveDirichletEnergy_shift_bounds
    (K : ι → ι → ℝ) {γ : ℝ} (hγ : 0 ≤ γ) (z : ι → E) (hz : ∀ i, ‖z i‖ = 1) :
    (couplingDirichletEnergy K z - γ * (Fintype.card ι : ℝ) ^ 2 ≤
        couplingDirichletEnergy (centeredCoupling K γ) z ∧
     couplingDirichletEnergy (centeredCoupling K γ) z ≤ couplingDirichletEnergy K z) ∧
    (0 < γ →
      (couplingDirichletEnergy (centeredCoupling K γ) z =
          couplingDirichletEnergy K z - γ * (Fintype.card ι : ℝ) ^ 2 ↔ ∑ i, z i = 0) ∧
      (couplingDirichletEnergy (centeredCoupling K γ) z = couplingDirichletEnergy K z ↔
          ∀ i j : ι, z i = z j)) := by
  have hdec := repulsiveDirichletEnergy_decomposition K γ z hz
  have hle := orderParam_norm_sq_le_card_sq z hz
  have hnn : 0 ≤ ‖∑ i, z i‖ ^ 2 := sq_nonneg _
  refine ⟨⟨?_, ?_⟩, fun hγpos => ⟨?_, ?_⟩⟩
  · rw [hdec]
    nlinarith
  · rw [hdec]
    nlinarith
  · rw [hdec]
    constructor
    · intro heq
      have hmul : γ * ‖∑ i, z i‖ ^ 2 = 0 := by linarith
      have hsq : ‖∑ i, z i‖ ^ 2 = 0 := (mul_eq_zero.mp hmul).resolve_left (ne_of_gt hγpos)
      exact norm_eq_zero.mp ((pow_eq_zero_iff (by norm_num : (2 : ℕ) ≠ 0)).mp hsq)
    · intro hsum
      rw [hsum, norm_zero, zero_pow (by norm_num)]
      ring
  · rw [hdec, ← orderParam_norm_sq_eq_card_sq_iff z hz]
    constructor
    · intro heq
      have hmul : γ * ((Fintype.card ι : ℝ) ^ 2 - ‖∑ i, z i‖ ^ 2) = 0 := by linarith
      have hsub : (Fintype.card ι : ℝ) ^ 2 - ‖∑ i, z i‖ ^ 2 = 0 :=
        (mul_eq_zero.mp hmul).resolve_left (ne_of_gt hγpos)
      linarith
    · intro heq
      rw [heq]
      ring

/-- **Zero-Mean Repulsion Optimality (Strict Form).**
For any `γ > 0`, a zero-mean configuration (`∑ i, z₀ i = 0`) pays zero polar repulsion
penalty and strictly improves `couplingLoheHamiltonian (centeredCoupling K γ)` over any
non-centered configuration (`∑ i, z i ≠ 0`) having the same attractive Hamiltonian
`couplingLoheHamiltonian K`. -/
theorem centered_mean_zero_maximizes_repulsion_bonus
    (K : ι → ι → ℝ) {γ : ℝ} (hγ : 0 < γ) (z₀ z : ι → E)
    (heq : couplingLoheHamiltonian K z₀ = couplingLoheHamiltonian K z)
    (hmean₀ : ∑ i, z₀ i = 0) (hne : ∑ i, z i ≠ 0) :
    couplingLoheHamiltonian (centeredCoupling K γ) z <
      couplingLoheHamiltonian (centeredCoupling K γ) z₀ := by
  rw [couplingLoheHamiltonian_centeredCoupling, couplingLoheHamiltonian_centeredCoupling,
    hmean₀, norm_zero, zero_pow (by norm_num), mul_zero, sub_zero, heq]
  have hpos : 0 < ‖∑ i, z i‖ ^ 2 := sq_pos_of_pos (norm_pos_iff.mpr hne)
  have hpen : 0 < γ * ‖∑ i, z i‖ ^ 2 := mul_pos hγ hpos
  linarith

/-- Weak monotonicity form: for `γ ≥ 0`, any zero-mean configuration with at least as large
attractive Hamiltonian achieves at least as large uniform-repulsion Lohe Hamiltonian. -/
theorem centered_mean_zero_ge_repulsiveLohe
    (K : ι → ι → ℝ) {γ : ℝ} (hγ : 0 ≤ γ) (z₀ z : ι → E)
    (hle : couplingLoheHamiltonian K z ≤ couplingLoheHamiltonian K z₀)
    (hmean₀ : ∑ i, z₀ i = 0) :
    couplingLoheHamiltonian (centeredCoupling K γ) z ≤
      couplingLoheHamiltonian (centeredCoupling K γ) z₀ := by
  rw [couplingLoheHamiltonian_centeredCoupling, couplingLoheHamiltonian_centeredCoupling,
    hmean₀, norm_zero, zero_pow (by norm_num), mul_zero, sub_zero]
  have hpen : 0 ≤ γ * ‖∑ i, z i‖ ^ 2 := mul_nonneg hγ (sq_nonneg _)
  linarith

/-- Complete collapse to a single unit direction `u` (`‖u‖ = 1`) attains the maximum polar
order-parameter squared norm `|ι|²` (matching `orderParam_norm_sq_le_card_sq`; hence, via
`repulsiveLoheHamiltonian_decomposition`, incurring the maximum polar repulsion penalty
`γ * |ι|²` when `γ ≥ 0`). -/
theorem collapsed_unit_orderParam_sq (u : E) (hu : ‖u‖ = 1) :
    ‖∑ _i : ι, u‖ ^ 2 = (Fintype.card ι : ℝ) ^ 2 := by
  rw [Finset.sum_const, Finset.card_univ, ← Nat.cast_smul_eq_nsmul ℝ, norm_smul,
    Real.norm_eq_abs, Nat.abs_cast, hu, mul_one]

omit [InnerProductSpace ℝ E] in
/-- **Impossibility of a Zero-Mean Unit Configuration at `|ι| = 1`.**
When there is exactly one site, `‖∑ i, z i‖ = 1 ≠ 0`, so no unit configuration has zero mean. -/
theorem not_exists_zero_mean_unit_of_card_eq_one
    (hcard : Fintype.card ι = 1) :
    ¬ ∃ z : ι → E, (∀ i, ‖z i‖ = 1) ∧ ∑ i, z i = 0 := by
  rintro ⟨z, hz, hsum⟩
  obtain ⟨i₀, hi₀⟩ := Fintype.card_eq_one_iff.mp hcard
  have huniv : (Finset.univ : Finset ι) = {i₀} := by
    ext j
    simp [hi₀ j]
  rw [huniv, Finset.sum_singleton] at hsum
  have h1 : ‖z i₀‖ = 1 := hz i₀
  rw [hsum, norm_zero] at h1
  norm_num at h1

/-- **Zero-Mean Unit Configuration Existence Dichotomy on `EuclideanSpace ℝ (Fin 2)`.**
A zero-mean unit configuration `z : Fin n → EuclideanSpace ℝ (Fin 2)` exists IF AND ONLY IF
`n ≠ 1`:
- `n = 0`: vacuously attained by `Fin.elim0`;
- `n = 1`: impossible by `not_exists_zero_mean_unit_of_card_eq_one`;
- `n ≥ 2`: explicitly witnessed by the `n`-th roots of unity on the unit circle `S¹ ⊂ ℝ²`. -/
theorem exists_zero_mean_unit_euclidean2_iff (n : ℕ) :
    (∃ z : Fin n → EuclideanSpace ℝ (Fin 2), (∀ i, ‖z i‖ = 1) ∧ ∑ i, z i = 0) ↔ n ≠ 1 := by
  constructor
  · rintro hex rfl
    exact not_exists_zero_mean_unit_of_card_eq_one (Fintype.card_fin 1) hex
  · intro hne
    rcases Nat.eq_zero_or_pos n with rfl | hpos
    · exact ⟨Fin.elim0, fun i => Fin.elim0 i, by simp⟩
    · have hge2 : 2 ≤ n := by omega
      let ζ : ℂ := Complex.exp (((2 * Real.pi / (n : ℝ) : ℝ) : ℂ) * Complex.I)
      have hζ_norm : ‖ζ‖ = 1 := Complex.norm_exp_ofReal_mul_I _
      have hζ_pow_n : ζ ^ n = 1 := by
        dsimp only [ζ]
        rw [← Complex.exp_nat_mul]
        have hn_ne : (n : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hpos)
        have harg : (n : ℂ) * (((2 * Real.pi / (n : ℝ) : ℝ) : ℂ) * Complex.I) =
            2 * ↑Real.pi * Complex.I := by
          push_cast
          field_simp [hn_ne]
        rw [harg]
        exact Complex.exp_two_pi_mul_I
      have hζ_ne_one : ζ ≠ 1 := by
        intro h1
        dsimp only [ζ] at h1
        rw [Complex.exp_eq_one_iff] at h1
        rcases h1 with ⟨m, hm⟩
        have hpi_pos : (0 : ℝ) < Real.pi := Real.pi_pos
        have hn_pos : (0 : ℝ) < (n : ℝ) := by exact_mod_cast hpos
        have hn_ge2 : (2 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hge2
        have hreal : (2 * Real.pi / (n : ℝ)) = (m : ℝ) * (2 * Real.pi) := by
          have him := congrArg Complex.im hm
          simp only [Complex.mul_im, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im,
            Complex.I_re, Complex.I_im, Complex.intCast_re, Complex.intCast_im,
            Complex.re_ofNat, Complex.im_ofNat, mul_one, mul_zero, add_zero, zero_mul,
            sub_zero] at him
          linarith
        have hm_eq : (m : ℝ) = 1 / (n : ℝ) := by
          have h2pi : (2 * Real.pi : ℝ) ≠ 0 := by positivity
          have : (m : ℝ) * (2 * Real.pi) = (1 / (n : ℝ)) * (2 * Real.pi) := by
            rw [← hreal]; ring
          exact mul_right_cancel₀ h2pi this
        have hm_pos : (0 : ℝ) < (m : ℝ) := by
          rw [hm_eq]; positivity
        have hm_lt : (m : ℝ) < 1 := by
          rw [hm_eq]
          rw [div_lt_one hn_pos]
          linarith
        have hm_int_pos : (0 : ℤ) < m := by exact_mod_cast hm_pos
        have hm_int_lt : m < (1 : ℤ) := by exact_mod_cast hm_lt
        omega
      have hsum_complex : (∑ k : Fin n, ζ ^ (k : ℕ)) = 0 := by
        rw [Fin.sum_univ_eq_sum_range (fun k : ℕ => ζ ^ k) n, geom_sum_eq hζ_ne_one,
          hζ_pow_n, sub_self, zero_div]
      let z : Fin n → EuclideanSpace ℝ (Fin 2) := fun k =>
        WithLp.toLp 2 ![(ζ ^ (k : ℕ)).re, (ζ ^ (k : ℕ)).im]
      refine ⟨z, ?_, ?_⟩
      · intro k
        have hsq : ‖z k‖ ^ 2 = 1 := by
          rw [EuclideanSpace.norm_sq_eq, Fin.sum_univ_two]
          simp only [z, Real.norm_eq_abs, sq_abs, Matrix.cons_val_zero, Matrix.cons_val_one]
          have hnsq : (ζ ^ (k : ℕ)).re ^ 2 + (ζ ^ (k : ℕ)).im ^ 2 = ‖ζ ^ (k : ℕ)‖ ^ 2 := by
            rw [Complex.sq_norm, Complex.normSq_apply]
            ring
          rw [hnsq, norm_pow, hζ_norm, one_pow, one_pow]
        nlinarith [norm_nonneg (z k)]
      · ext j
        fin_cases j
        · simp only [PiLp.zero_apply]
          have hre := congrArg Complex.re hsum_complex
          simp only [Complex.re_sum, Complex.zero_re] at hre
          simpa [z] using hre
        · simp only [PiLp.zero_apply]
          have him := congrArg Complex.im hsum_complex
          simp only [Complex.im_sum, Complex.zero_im] at him
          simpa [z] using him

/-- **Bridge to `Fiedler.fiedlerCentered`**: every mean-centered structural profile
`fiedlerCentered g` (`0 < n`) satisfies `∑ i, fiedlerCentered g i = 0` (`fiedler_sum_zero`)
and therefore incurs zero uniform polar repulsion penalty in `centeredCoupling K γ`. -/
theorem fiedlerCentered_zero_repulsion_penalty
    {n : ℕ} (hn : 0 < n) (g : Fin n → ℝ) (K : Fin n → Fin n → ℝ) (γ : ℝ) :
    couplingLoheHamiltonian (centeredCoupling K γ) (fiedlerCentered g) =
      couplingLoheHamiltonian K (fiedlerCentered g) := by
  rw [couplingLoheHamiltonian_centeredCoupling, fiedler_sum_zero hn g]
  simp

end UniformRepulsionPolarOrder

/-! ## 3. Orthonormal-Coordinate (Parseval) Decomposition & Bridge to `FiedlerEdgeIntegrity`, `GroundedLaplacian` -/

section ParsevalAndFiedlerBridge

variable {ι : Type*} [Fintype ι]

/-- **Scalar 1D Graph Laplacian Quadratic Form Identity.**
For symmetric couplings `K`, the 1D (`E = ℝ`) coupling Dirichlet energy equals the ordered-row
Laplacian quadratic form of `FiedlerEdgeIntegrity.weightedLaplacianApply` with exact factor 1:
  `couplingDirichletEnergy K x = ∑ i, x i * weightedLaplacianApply K x i`. -/
theorem couplingDirichletEnergy_real_eq_laplacian_quadForm
    (K : ι → ι → ℝ) (hK : ∀ i j, K i j = K j i) (x : ι → ℝ) :
    couplingDirichletEnergy K x = ∑ i, x i * weightedLaplacianApply K x i := by
  rw [couplingDirichletEnergy_eq_inner_vectorLaplacian K hK x]
  refine Finset.sum_congr rfl fun i _ => ?_
  unfold vectorLaplacianApply weightedLaplacianApply
  simp only [RCLike.inner_apply, conj_trivial, smul_eq_mul]
  ring

/-- On any Laplacian eigenpair `L_K v = λ v` of a symmetric coupling graph, the coupling
Dirichlet energy equals `λ * ∑ i, (v i)²`. -/
theorem couplingDirichletEnergy_of_laplacianEigenpair
    (K : ι → ι → ℝ) (hK : ∀ i j, K i j = K j i) (lam : ℝ) (v : ι → ℝ)
    (heig : IsLaplacianEigenpair K lam v) :
    couplingDirichletEnergy K v = lam * ∑ i, (v i) ^ 2 := by
  rw [couplingDirichletEnergy_real_eq_laplacian_quadForm K hK v, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [heig i]
  ring

/-- For a unit-normalized simple Fiedler eigenpair `(λ, f)` (`FiedlerEdgeIntegrity`),
the coupling Dirichlet energy of the Fiedler mode equals the Fiedler eigenvalue `λ`. -/
theorem couplingDirichletEnergy_of_simpleFiedler
    (K : ι → ι → ℝ) (lam : ℝ) (f : ι → ℝ)
    (hFiedler : IsSimpleFiedlerEigenpair K lam f) :
    couplingDirichletEnergy K f = lam := by
  rcases hFiedler with ⟨hK, _hnn, heig, _hpos, _hzero, hnorm, _hmin, _hsimple⟩
  rw [couplingDirichletEnergy_of_laplacianEigenpair K hK lam f heig, hnorm, mul_one]

/-- **Orthonormal-Coordinate (Parseval) Decomposition (Dirichlet Energy).**
Across ANY orthonormal basis `b : OrthonormalBasis κ ℝ E` of the substrate `E`, the vector
Dirichlet energy decomposes identically as the coordinatewise sum of 1D scalar Dirichlet
energies of its projections onto `b k`. (This is a Parseval split over `E`, not a graph
Laplacian eigendecomposition.) -/
theorem couplingDirichletEnergy_eq_sum_coords
    {κ E : Type*} [Fintype κ] [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (b : OrthonormalBasis κ ℝ E) (K : ι → ι → ℝ) (z : ι → E) :
    couplingDirichletEnergy K z =
      ∑ k : κ, couplingDirichletEnergy K (fun i => inner ℝ (b k) (z i)) := by
  have hnormSq : ∀ i j : ι,
      ‖z i - z j‖ ^ 2 = ∑ k : κ, ‖inner ℝ (b k) (z i) - inner ℝ (b k) (z j)‖ ^ 2 := by
    intro i j
    have h1 : ‖z i - z j‖ ^ 2 = ‖b.repr (z i - z j)‖ ^ 2 := by
      rw [b.repr.norm_map]
    rw [h1, EuclideanSpace.norm_sq_eq]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [b.repr_apply_apply, inner_sub_right]
  unfold couplingDirichletEnergy
  simp_rw [hnormSq, Finset.mul_sum]
  calc
    (∑ i : ι, ∑ j : ι, ∑ k : κ,
        (1 / 2 : ℝ) * (K i j * ‖inner ℝ (b k) (z i) - inner ℝ (b k) (z j)‖ ^ 2))
        = ∑ i : ι, ∑ k : κ, ∑ j : ι,
            (1 / 2 : ℝ) * (K i j * ‖inner ℝ (b k) (z i) - inner ℝ (b k) (z j)‖ ^ 2) :=
          Finset.sum_congr rfl fun i _ => Finset.sum_comm
    _ = ∑ k : κ, ∑ i : ι, ∑ j : ι,
          (1 / 2 : ℝ) * (K i j * ‖inner ℝ (b k) (z i) - inner ℝ (b k) (z j)‖ ^ 2) :=
        Finset.sum_comm

/-- **Orthonormal-Coordinate (Parseval) Decomposition (Lohe Hamiltonian).**
Across ANY orthonormal basis `b : OrthonormalBasis κ ℝ E` of the substrate `E`, the vector
Lohe Hamiltonian decomposes identically as the sum of 1D scalar Lohe Hamiltonians across
substrate coordinates. -/
theorem couplingLoheHamiltonian_eq_sum_coords
    {κ E : Type*} [Fintype κ] [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (b : OrthonormalBasis κ ℝ E) (K : ι → ι → ℝ) (z : ι → E) :
    couplingLoheHamiltonian K z =
      ∑ k : κ, couplingLoheHamiltonian K (fun i => inner ℝ (b k) (z i)) := by
  have hinner : ∀ i j : ι,
      inner ℝ (z i) (z j) = ∑ k : κ, inner ℝ (inner ℝ (b k) (z i)) (inner ℝ (b k) (z j)) := by
    intro i j
    have h1 : inner ℝ (z i) (z j) = inner ℝ (b.repr (z i)) (b.repr (z j)) :=
      (b.repr.inner_map_map (z i) (z j)).symm
    rw [h1, PiLp.inner_apply]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [b.repr_apply_apply, b.repr_apply_apply, real_inner_comm]
  unfold couplingLoheHamiltonian
  simp_rw [hinner, Finset.mul_sum]
  calc
    (∑ i : ι, ∑ j : ι, ∑ k : κ, K i j * inner ℝ (inner ℝ (b k) (z i)) (inner ℝ (b k) (z j)))
        = ∑ i : ι, ∑ k : κ, ∑ j : ι, K i j * inner ℝ (inner ℝ (b k) (z i)) (inner ℝ (b k) (z j)) := by
          refine Finset.sum_congr rfl fun i _ => Finset.sum_comm
    _ = ∑ k : κ, ∑ i : ι, ∑ j : ι, K i j * inner ℝ (inner ℝ (b k) (z i)) (inner ℝ (b k) (z j)) :=
          Finset.sum_comm

/-- **Vector Dirichlet Energy = Parseval Sum of Scalar Graph Laplacian Quadratic Forms.**
For symmetric `K` and any orthonormal basis `b : OrthonormalBasis κ ℝ E` of the substrate `E`,
  `couplingDirichletEnergy K z = ∑ k, ∑ i, ⟪b k, z i⟫ * weightedLaplacianApply K (fun j => ⟪b k, z j⟫) i`. -/
theorem couplingDirichletEnergy_eq_sum_laplacian_quadForms
    {κ E : Type*} [Fintype κ] [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (b : OrthonormalBasis κ ℝ E) (K : ι → ι → ℝ) (hK : ∀ i j, K i j = K j i) (z : ι → E) :
    couplingDirichletEnergy K z =
      ∑ k : κ, ∑ i, inner ℝ (b k) (z i) *
        weightedLaplacianApply K (fun j => inner ℝ (b k) (z j)) i := by
  rw [couplingDirichletEnergy_eq_sum_coords b K z]
  refine Finset.sum_congr rfl fun k _ => ?_
  exact couplingDirichletEnergy_real_eq_laplacian_quadForm K hK (fun i => inner ℝ (b k) (z i))

/-- **Bridge to `GroundedLaplacian.clamped_dirichlet_posDef`.**
For scalar `x : ι → ℝ` and weights satisfying `0 ≤ w i j` on every off-diagonal edge touching `F`
(`i ≠ j → i ∈ F ∨ j ∈ F → 0 ≤ w i j`), if every free vertex `i ∈ F` reaches some clamped
vertex `b ∉ F` along a path of strictly positive weights, then every nonzero `x` supported
on `F` has `0 < couplingDirichletEnergy w x`. (`w` need not be symmetric; edge nonnegativity
on edges touching `F` is necessary.) -/
theorem couplingDirichletEnergy_pos_of_clamped
    (w : ι → ι → ℝ) (F : Finset ι) (x : ι → ℝ)
    (hw : ∀ i j, i ≠ j → i ∈ F ∨ j ∈ F → 0 ≤ w i j)
    (hsupp : ∀ i, i ∉ F → x i = 0)
    (hconn : ∀ i ∈ F, ∃ b, b ∉ F ∧
      Relation.ReflTransGen (fun a c => 0 < w a c) i b)
    (hx : ∃ i, x i ≠ 0) :
    0 < couplingDirichletEnergy w x := by
  have hpos := clamped_dirichlet_posDef w F x hw hsupp hconn hx
  unfold couplingDirichletEnergy
  have hnorm : ∀ i j : ι, ‖x i - x j‖ ^ 2 = (x i - x j) ^ 2 := fun i j => by
    rw [Real.norm_eq_abs, sq_abs]
  simp_rw [hnorm]
  linarith

end ParsevalAndFiedlerBridge

/-! ## 4. Spine-Rooted Links to `SpineSU2.su2Energy` and `Kuramoto.kuramotoEnergy` -/

section SpineEnergyBridges

variable {n : ℕ}

/-- **PRIMARY SPINE-ROOTED SU(2) ENERGY BRIDGE (Arbitrary Amplitudes).**
On any quaternion-realized `SU(2)` state `ofQuat q hq a` (`‖q i‖ = 1`, amplitudes `a : Fin n → NNReal`),
the spine energy `SpineSU2.su2Energy` equals
`-2 * couplingLoheHamiltonian (Spine.Kr K) (fun i => (a i : ℝ) • q i)`
(where the factor `2 = tr I₂` comes from `Re tr(toMatrixℂ p · (toMatrixℂ q)ᴴ) = 2 ⟪p, q⟫_ℝ`). -/
theorem su2Energy_ofQuat_eq_neg_two_loheHamiltonian
    (K : Coupling (Fin n)) (q : Fin n → ℍ) (hq : ∀ i, ‖q i‖ = 1) (a : Fin n → NNReal) :
    SpineSU2.su2Energy K (SpineSU2.ofQuat q hq a) =
      -2 * couplingLoheHamiltonian (Spine.Kr K) (fun i => (a i : ℝ) • q i) := by
  rw [SpineSU2.su2Energy_ofQuat]
  unfold quatEnergy couplingLoheHamiltonian
  simp only [one_mul]
  ring

/-- **SPINE-ROOTED SU(2) ENERGY BRIDGE (Unit Amplitudes).**
On unit-amplitude quaternion-realized `SU(2)` states (`a ≡ 1`), the spine energy
`SpineSU2.su2Energy` equals `-2 * couplingLoheHamiltonian (Spine.Kr K) q`. -/
theorem su2Energy_ofQuat_unit_eq_neg_two_loheHamiltonian
    (K : Coupling (Fin n)) (q : Fin n → ℍ) (hq : ∀ i, ‖q i‖ = 1) :
    SpineSU2.su2Energy K (SpineSU2.ofQuat q hq (fun _ => 1)) =
      -2 * couplingLoheHamiltonian (Spine.Kr K) q := by
  simpa only [NNReal.coe_one, one_smul] using
    su2Energy_ofQuat_eq_neg_two_loheHamiltonian K q hq (fun _ => 1)

/-- **SPINE-ROOTED DIRICHLET–SU(2) COROLLARY (Unit Amplitudes).**
Immediate unit-sphere corollary of `su2Energy_ofQuat_unit_eq_neg_two_loheHamiltonian` and
`couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian`:
  `couplingDirichletEnergy (Kr K) q = couplingDegreeSum (Kr K) + su2Energy K (ofQuat q hq 1) / 2`. -/
theorem couplingDirichletEnergy_eq_degreeSum_add_half_su2Energy
    (K : Coupling (Fin n)) (q : Fin n → ℍ) (hq : ∀ i, ‖q i‖ = 1) :
    couplingDirichletEnergy (Spine.Kr K) q =
      couplingDegreeSum (Spine.Kr K) +
        SpineSU2.su2Energy K (SpineSU2.ofQuat q hq (fun _ => 1)) / 2 := by
  rw [couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian (Spine.Kr K) q hq,
    su2Energy_ofQuat_unit_eq_neg_two_loheHamiltonian K q hq]
  ring

/-- **SPINE-ROOTED KURAMOTO HESSIAN–DIRICHLET IDENTITY.**
With `Kuramoto.kuramotoEnergy K φ = -∑_i ∑_j K i j * cos(φ i - φ j)` (unhalved ordered
double sum), the second directional derivative along `x` at `θ` equals
`2 * couplingDirichletEnergy` with effective phase-coherence weights `K i j * cos (θ i - θ j)`.
Note: away from synchronization `K i j * cos (θ i - θ j)` can be negative, so this Dirichlet
form is signed. -/
theorem kuramotoLine_secondDeriv_eq_two_couplingDirichletEnergy
    (K : Fin n → Fin n → ℝ) (θ x : EuclideanSpace ℝ (Fin n)) :
    deriv (deriv (fun s : ℝ => kuramotoEnergy K (θ + s • x))) 0 =
      2 * couplingDirichletEnergy (fun i j => K i j * Real.cos (θ i - θ j)) (fun i => x i) := by
  rw [kuramotoLine_secondDeriv K θ x]
  unfold couplingDirichletEnergy
  have hnorm : ∀ i j : Fin n, ‖x i - x j‖ ^ 2 = (x i - x j) ^ 2 := fun i j => by
    rw [Real.norm_eq_abs, sq_abs]
  simp_rw [hnorm]
  ring

end SpineEnergyBridges

/-! ## Registered Foundation Nodes -/

section RegisteredNodes

def node_couplingDirichletEnergy_eq_inner_vectorLaplacian : NodeMeta :=
  { decl := ``couplingDirichletEnergy_eq_inner_vectorLaplacian,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "VECTOR DIRICHLET = VECTOR LAPLACIAN FORM: for symmetric K, couplingDirichletEnergy K z = ∑_i ⟪z_i, (L_K z)_i⟫",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian : NodeMeta :=
  { decl := ``couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "DIRICHLET–LOHE IDENTITY ON S(E): for unit states, couplingDirichletEnergy K z = couplingDegreeSum K - couplingLoheHamiltonian K z",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_couplingDirichletEnergy_nonneg : NodeMeta :=
  { decl := ``couplingDirichletEnergy_nonneg,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "NONNEGATIVITY OF COUPLING DIRICHLET ENERGY: for K ≥ 0, 0 ≤ couplingDirichletEnergy K z",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_couplingDirichletEnergy_eq_zero_iff : NodeMeta :=
  { decl := ``couplingDirichletEnergy_eq_zero_iff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CONSENSUS CHARACTERIZATION OF ZERO DIRICHLET ENERGY: for K ≥ 0, couplingDirichletEnergy K z = 0 iff every positively coupled pair satisfies z_i = z_j",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_couplingDirichletEnergy_eq_zero_consensus_of_connected : NodeMeta :=
  { decl := ``couplingDirichletEnergy_eq_zero_consensus_of_connected,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CONNECTED-GRAPH GLOBAL CONSENSUS: for K ≥ 0 with every vertex pair connected by positive-weight paths, couplingDirichletEnergy K z = 0 implies ∀ i j, z_i = z_j",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_couplingLoheHamiltonian_le_degreeSum : NodeMeta :=
  { decl := ``couplingLoheHamiltonian_le_degreeSum,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "LOHE HAMILTONIAN UPPER BOUND ON S(E): for K ≥ 0 and unit states, couplingLoheHamiltonian K z ≤ couplingDegreeSum K",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_couplingLoheHamiltonian_eq_degreeSum_iff : NodeMeta :=
  { decl := ``couplingLoheHamiltonian_eq_degreeSum_iff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "LOHE HAMILTONIAN MAXIMUM CHARACTERIZATION ON S(E): for K ≥ 0 and unit states, couplingLoheHamiltonian K z = couplingDegreeSum K iff every positively coupled pair satisfies z_i = z_j",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_constant_unit_attains_dirichlet_zero_and_lohe_max : NodeMeta :=
  { decl := ``constant_unit_attains_dirichlet_zero_and_lohe_max,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CONSTANT UNIT ATTAINMENT WITNESS: for any unit vector u, the constant configuration attains couplingDirichletEnergy K = 0 and couplingLoheHamiltonian K = couplingDegreeSum K",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_orderParam_norm_sq_le_card_sq : NodeMeta :=
  { decl := ``orderParam_norm_sq_le_card_sq,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "POLAR ORDER-PARAMETER UPPER BOUND ON S(E): on unit states, ‖∑ z_i‖² ≤ |ι|²",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_orderParam_norm_sq_eq_card_sq_iff : NodeMeta :=
  { decl := ``orderParam_norm_sq_eq_card_sq_iff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "POLAR ORDER-PARAMETER EXTREMALITY ON S(E): on unit states, ‖∑ z_i‖² = |ι|² iff all sites are in consensus (∀ i j, z_i = z_j)",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_repulsiveLoheHamiltonian_decomposition : NodeMeta :=
  { decl := ``repulsiveLoheHamiltonian_decomposition,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "UNIFORM-REPULSION POLAR-ORDER DECOMPOSITION: couplingLoheHamiltonian (K - γ) z = couplingLoheHamiltonian K z - γ * ‖∑ z_i‖²",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_repulsiveDirichletEnergy_decomposition : NodeMeta :=
  { decl := ``repulsiveDirichletEnergy_decomposition,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "UNIFORM-REPULSION DIRICHLET SHIFT ON S(E): on unit states, couplingDirichletEnergy (K - γ) z = couplingDirichletEnergy K z - γ * (|ι|² - ‖∑ z_i‖²)",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_repulsiveDirichletEnergy_shift_bounds : NodeMeta :=
  { decl := ``repulsiveDirichletEnergy_shift_bounds,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EXTREMAL BOUNDS FOR UNIFORM-REPULSION DIRICHLET SHIFT: for γ ≥ 0 on S(E), shift lies in [-γ|ι|², 0]; for γ > 0, extremes hold iff ∑ z_i = 0 resp. consensus",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_centered_mean_zero_maximizes_repulsion_bonus : NodeMeta :=
  { decl := ``centered_mean_zero_maximizes_repulsion_bonus,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ZERO-MEAN POLAR REPULSION OPTIMALITY: for γ > 0, zero-mean configurations strictly beat non-centered states of equal attractive Hamiltonian",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_exists_zero_mean_unit_euclidean2_iff : NodeMeta :=
  { decl := ``exists_zero_mean_unit_euclidean2_iff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ZERO-MEAN UNIT CONFIGURATION DICHOTOMY: a zero-mean unit configuration Fin n → ℝ² exists iff n ≠ 1",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_couplingDirichletEnergy_of_simpleFiedler : NodeMeta :=
  { decl := ``couplingDirichletEnergy_of_simpleFiedler,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SIMPLE FIEDLER DIRICHLET ENERGY: a unit simple Fiedler eigenpair (λ, f) has couplingDirichletEnergy K f = λ",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; bridges to FiedlerEdgeIntegrity" }

def node_couplingDirichletEnergy_eq_sum_laplacian_quadForms : NodeMeta :=
  { decl := ``couplingDirichletEnergy_eq_sum_laplacian_quadForms,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "PARSEVAL COORDINATE DECOMPOSITION OF VECTOR DIRICHLET ENERGY: for symmetric K and any orthonormal basis b of finite-dimensional E, couplingDirichletEnergy K z = ∑_k ∑_i ⟪b_k, z_i⟫ · (L_K (fun j => ⟪b_k, z_j⟫))_i",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; bridges to FiedlerEdgeIntegrity" }

def node_couplingDirichletEnergy_pos_of_clamped : NodeMeta :=
  { decl := ``couplingDirichletEnergy_pos_of_clamped,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CLAMPED DIRICHLET POSITIVITY: for scalar x : ι → ℝ and w ≥ 0 on edges touching F, nonzero free-supported configurations connected to the clamped boundary have strictly positive couplingDirichletEnergy",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; bridges to GroundedLaplacian" }

def node_su2Energy_ofQuat_eq_neg_two_loheHamiltonian : NodeMeta :=
  { decl := ``su2Energy_ofQuat_eq_neg_two_loheHamiltonian,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED SU(2) ENERGY BRIDGE (GENERAL AMPLITUDES): SpineSU2.su2Energy K (ofQuat q hq a) = -2 * couplingLoheHamiltonian (Kr K) (a • q)",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; primary bridge to SpineSU2.su2Energy" }

def node_su2Energy_ofQuat_unit_eq_neg_two_loheHamiltonian : NodeMeta :=
  { decl := ``su2Energy_ofQuat_unit_eq_neg_two_loheHamiltonian,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED SU(2) ENERGY BRIDGE (UNIT AMPLITUDES): SpineSU2.su2Energy K (ofQuat q hq 1) = -2 * couplingLoheHamiltonian (Kr K) q",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; unit-amplitude specialization of su2Energy bridge" }

def node_couplingDirichletEnergy_eq_degreeSum_add_half_su2Energy : NodeMeta :=
  { decl := ``couplingDirichletEnergy_eq_degreeSum_add_half_su2Energy,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED DIRICHLET–SU(2) COROLLARY: on unit-amplitude quaternions, couplingDirichletEnergy (Kr K) q = couplingDegreeSum (Kr K) + SpineSU2.su2Energy / 2",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; unit-sphere corollary of su2Energy_ofQuat_unit_eq_neg_two_loheHamiltonian" }

def node_kuramotoLine_secondDeriv_eq_two_couplingDirichletEnergy : NodeMeta :=
  { decl := ``kuramotoLine_secondDeriv_eq_two_couplingDirichletEnergy,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED KURAMOTO HESSIAN–DIRICHLET LINK: second directional derivative of kuramotoEnergy equals 2 * couplingDirichletEnergy with effective weights K_ij cos(θ_i - θ_j)",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; connects Kuramoto.kuramotoEnergy (via GroundedLaplacian.kuramotoLine_secondDeriv) to couplingDirichletEnergy" }

end RegisteredNodes

end Foundation.Rung0.CouplingLaplacianPlatonic

#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.couplingDirichletEnergy_eq_inner_vectorLaplacian
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.couplingDirichletEnergy_nonneg
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.couplingDirichletEnergy_eq_zero_iff
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.couplingDirichletEnergy_eq_zero_consensus_of_connected
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.couplingLoheHamiltonian_le_degreeSum
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.couplingLoheHamiltonian_eq_degreeSum_iff
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.constant_unit_attains_dirichlet_zero_and_lohe_max
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.orderParam_norm_sq_le_card_sq
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.orderParam_norm_sq_eq_card_sq_iff
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.repulsiveLoheHamiltonian_decomposition
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.repulsiveDirichletEnergy_decomposition
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.repulsiveDirichletEnergy_shift_bounds
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.centered_mean_zero_maximizes_repulsion_bonus
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.exists_zero_mean_unit_euclidean2_iff
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.couplingDirichletEnergy_of_simpleFiedler
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.couplingDirichletEnergy_eq_sum_laplacian_quadForms
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.couplingDirichletEnergy_pos_of_clamped
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.su2Energy_ofQuat_eq_neg_two_loheHamiltonian
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.su2Energy_ofQuat_unit_eq_neg_two_loheHamiltonian
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.couplingDirichletEnergy_eq_degreeSum_add_half_su2Energy
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.kuramotoLine_secondDeriv_eq_two_couplingDirichletEnergy
