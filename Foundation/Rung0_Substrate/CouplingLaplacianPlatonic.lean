/-
Rung 0 (substrate) — COUPLING LAPLACIAN, DIRICHLET–LOHE IDENTITY, REPULSIVE
LIQUID-CRYSTAL EQUILIBRIUM, AND ORTHONORMAL-BASIS SPECTRAL DECOMPOSITION.

This module establishes the exact algebraic and spectral bridge from weighted coupling
graph Laplacians and vector Dirichlet energy on the unit sphere `S(E)` to the Lohe /
vector Kuramoto coupling Hamiltonian, centered/repulsive liquid-crystal coupling, and
Foundation's existing Fiedler, GroundedLaplacian, and SU(2) oscillator spine.

WHAT IS PROVEN (kernel-checked; zero `sorry`, standard axioms only):
1. **Exact Dirichlet-Energy = Lohe-Hamiltonian Identity on `S(E)` (The Mathematical Key):**
   - `couplingDirichletEnergy_eq_weightedNormSq_sub_loheHamiltonian` &
     `couplingDirichletEnergy_eq_inner_vectorLaplacian`:
     For symmetric coupling `K`, `couplingDirichletEnergy K z = ∑_i ⟪z_i, (L_K z)_i⟫`.
   - `couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian`:
     On the unit sphere (`∀ i, ‖z i‖ = 1`),
       `couplingDirichletEnergy K z = couplingDegreeSum K - couplingLoheHamiltonian K z`.
   - `couplingDirichletEnergy_nonneg`, `couplingDirichletEnergy_eq_zero_iff`,
     `couplingLoheHamiltonian_le_degreeSum`, `couplingLoheHamiltonian_eq_degreeSum_iff`:
     When `K ≥ 0`, Dirichlet energy is nonnegative and vanishes iff every positively
     coupled pair is phase-locked (`z i = z j`), equivalently `couplingLoheHamiltonian K z`
     attains its global upper bound `couplingDegreeSum K`.
2. **Centered / Repulsive Liquid-Crystal Coupling Equilibrium:**
   - `repulsiveLoheHamiltonian_decomposition` & `couplingLoheHamiltonian_centeredCoupling`:
       `couplingLoheHamiltonian (fun i j => K i j - γ) z = couplingLoheHamiltonian K z - γ * ‖∑ i, z i‖²`.
   - `repulsiveDirichletEnergy_decomposition`:
     On unit states, subtracting uniform repulsion `γ` shifts Dirichlet energy by
     `-γ * (|ι|² - ‖∑ i, z i‖²)`.
   - `centered_mean_zero_maximizes_repulsion_bonus` & `collapsed_unit_orderParam_sq`:
     Zero-mean balanced configurations (`∑ i, z i = 0`) pay zero repulsion penalty, strictly
     improving the repulsive Lohe objective over any non-centered configuration with equal
     attractive Hamiltonian, whereas full single-point collapse pays the maximum penalty
     `γ * |ι|²`.
   - `fiedlerCentered_zero_repulsion_penalty`:
     Connects directly to `Fiedler.fiedlerCentered` / `Fiedler.fiedler_sum_zero`.
3. **Bridge to `FiedlerEdgeIntegrity`, `GroundedLaplacian`, & Orthonormal-Basis Sum:**
   - `couplingDirichletEnergy_real_eq_laplacian_quadForm`:
     In 1D (`E = ℝ`), `couplingDirichletEnergy K x = ∑ i, x i * weightedLaplacianApply K x i`.
   - `couplingDirichletEnergy_of_laplacianEigenpair` &
     `couplingDirichletEnergy_of_simpleFiedler`:
     A unit Fiedler eigenvector has Dirichlet energy equal to its Fiedler eigenvalue `λ`.
   - `couplingDirichletEnergy_eq_sum_coords`, `couplingLoheHamiltonian_eq_sum_coords`, &
     `couplingDirichletEnergy_eq_sum_laplacian_quadForms`:
     Across ANY orthonormal basis `b : OrthonormalBasis κ ℝ E`, vector Dirichlet energy on
     `E` decomposes EXACTLY as the coordinatewise sum of scalar Laplacian quadratic forms
     `∑ k, ∑ i, ⟪b k, z i⟫ * weightedLaplacianApply K (fun j => ⟪b k, z j⟫) i`.
   - `couplingDirichletEnergy_pos_of_clamped`:
     Links directly to `GroundedLaplacian.clamped_dirichlet_posDef`.
4. **Spine-Rooted Links to `SpineSU2.su2Energy` and `Kuramoto.kuramotoEnergy`:**
   - `su2Energy_ofQuat_unit_eq_neg_two_loheHamiltonian` &
     `couplingDirichletEnergy_eq_degreeSum_add_half_su2Energy`:
     On unit quaternions (`SU(2) ≅ S³`), `su2Energy = -2 * couplingLoheHamiltonian` and
     `couplingDirichletEnergy = couplingDegreeSum + su2Energy / 2`.
   - `kuramotoLine_secondDeriv_eq_two_couplingDirichletEnergy`:
     The second directional derivative of `kuramotoEnergy` IS `2 * couplingDirichletEnergy`
     with effective weights `K i j * cos (θ i - θ j)`.

HARD BOUNDARY (do not round up):
- Proves exact finite-graph algebraic, Hilbert-space, and spectral identities. Does NOT
  claim that empirical neural-network couplings are symmetric, nonnegative, or converge
  to global Dirichlet minima under SGD.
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
  `E_Dir(K, z) = (1 / 2) * ∑_i ∑_j K i j * ‖z i - z j‖²`. -/
noncomputable def couplingDirichletEnergy (K : ι → ι → ℝ) (z : ι → E) : ℝ :=
  (1 / 2 : ℝ) * ∑ i, ∑ j, K i j * ‖z i - z j‖ ^ 2

/-- **Coupling Lohe / vector Kuramoto Hamiltonian**:
  `H_Lohe(K, z) = ∑_i ∑_j K i j * ⟪z i, z j⟫_ℝ`. -/
noncomputable def couplingLoheHamiltonian (K : ι → ι → ℝ) (z : ι → E) : ℝ :=
  ∑ i, ∑ j, K i j * inner ℝ (z i) (z j)

/-- **Total coupling degree weight**: `D(K) = ∑_i ∑_j K i j`. -/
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

/-- For symmetric couplings `K`, the vector Dirichlet energy is literally the Hilbert-space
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

/-- **THE MATHEMATICAL KEY — Exact Dirichlet-Energy = Lohe-Hamiltonian Identity on `S(E)`.**
Whenever every oscillator lies on the unit sphere (`∀ i, ‖z i‖ = 1`),
  `couplingDirichletEnergy K z = couplingDegreeSum K - couplingLoheHamiltonian K z`.
Minimizing the graph Dirichlet energy on the unit sphere is identically maximizing the
Lohe / vector Kuramoto coupling Hamiltonian. -/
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
/-- **Phase-Locking Characterization of Zero Dirichlet Energy.**
For nonnegative coupling weights `K ≥ 0`, `couplingDirichletEnergy K z = 0` IF AND ONLY IF
every positively coupled edge is phase-locked (`∀ i j, 0 < K i j → z i = z j`). -/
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
if and only if every positively coupled pair is phase-locked (`z i = z j`). -/
theorem couplingLoheHamiltonian_eq_degreeSum_iff
    (K : ι → ι → ℝ) (z : ι → E) (hK : ∀ i j, 0 ≤ K i j) (hz : ∀ i, ‖z i‖ = 1) :
    couplingLoheHamiltonian K z = couplingDegreeSum K ↔ ∀ i j, 0 < K i j → z i = z j := by
  rw [← couplingDirichletEnergy_eq_zero_iff K z hK,
    couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian K z hz, sub_eq_zero, eq_comm]

end DirichletLoheKey

/-! ## 2. Centered / Repulsive Liquid-Crystal Coupling Equilibrium -/

section RepulsiveEquilibrium

variable {ι E : Type*} [Fintype ι]
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **Mean-centered (repulsive) coupling operator**: subtracts a uniform global repulsion `γ`
from every entry of `K`, preventing trivial collapse of all oscillators to a single point. -/
def centeredCoupling (K : ι → ι → ℝ) (γ : ℝ) (i j : ι) : ℝ :=
  K i j - γ

/-- Exact order-parameter norm-squared identity: `‖∑_i z i‖² = ∑_i ∑_j ⟪z i, z j⟫_ℝ`. -/
theorem norm_sq_sum_eq_sum_inner (z : ι → E) :
    ‖∑ i, z i‖ ^ 2 = ∑ i, ∑ j, inner ℝ (z i) (z j) := by
  rw [← real_inner_self_eq_norm_sq, sum_inner]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [inner_sum]

/-- **Repulsive Lohe Hamiltonian Decomposition (Anti-Collapse Law).**
Subtracting uniform global repulsion `γ` from every bond of `K` penalizes the order-parameter
norm squared `‖∑_i z i‖²` by exactly `γ`:
  `couplingLoheHamiltonian (fun i j => K i j - γ) z = couplingLoheHamiltonian K z - γ * ‖∑ i, z i‖²`. -/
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

/-- **Repulsive Dirichlet Energy Decomposition on `S(E)`.**
On unit states, subtracting uniform repulsion `γ` shifts the Dirichlet energy by
`-γ * (|ι|² - ‖∑ i, z i‖²)`. Balanced zero-mean configurations receive the maximum energy
reduction `-γ * |ι|²`, whereas single-point collapse receives zero reduction. -/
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

/-- **Zero-Mean Repulsion Optimality (Strict Form).**
For any `γ > 0`, a balanced zero-mean configuration (`∑ i, z₀ i = 0`) pays zero repulsion
penalty and STRICTLY improves the repulsive Lohe Hamiltonian over any non-centered
configuration (`∑ i, z i ≠ 0`) having the same attractive Hamiltonian `couplingLoheHamiltonian K`. -/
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
attractive Hamiltonian achieves at least as large repulsive Lohe Hamiltonian. -/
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

/-- Complete collapse to a single unit direction `u` (`‖u‖ = 1`) maximizes the order-parameter
squared norm at `|ι|²`, incurring the maximum repulsion penalty `γ * |ι|²`. -/
theorem collapsed_unit_orderParam_sq (u : E) (hu : ‖u‖ = 1) :
    ‖∑ _i : ι, u‖ ^ 2 = (Fintype.card ι : ℝ) ^ 2 := by
  rw [Finset.sum_const, Finset.card_univ, ← Nat.cast_smul_eq_nsmul ℝ, norm_smul,
    Real.norm_eq_abs, Nat.abs_cast, hu, mul_one]

/-- **Bridge to `Fiedler.fiedlerCentered`**: every mean-centered structural profile
`fiedlerCentered g` (`0 < n`) satisfies `∑ i, fiedlerCentered g i = 0` (`fiedler_sum_zero`)
and therefore incurs ZERO uniform repulsion penalty in `centeredCoupling K γ`. -/
theorem fiedlerCentered_zero_repulsion_penalty
    {n : ℕ} (hn : 0 < n) (g : Fin n → ℝ) (K : Fin n → Fin n → ℝ) (γ : ℝ) :
    couplingLoheHamiltonian (centeredCoupling K γ) (fiedlerCentered g) =
      couplingLoheHamiltonian K (fiedlerCentered g) := by
  rw [couplingLoheHamiltonian_centeredCoupling, fiedler_sum_zero hn g]
  simp

end RepulsiveEquilibrium

/-! ## 3. Bridge to `FiedlerEdgeIntegrity`, `GroundedLaplacian`, & Orthonormal-Basis Sum -/

section SpectralAndFiedlerBridge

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
the coupling Dirichlet energy of the Fiedler mode IS literally the Fiedler eigenvalue `λ`. -/
theorem couplingDirichletEnergy_of_simpleFiedler
    (K : ι → ι → ℝ) (lam : ℝ) (f : ι → ℝ)
    (hFiedler : IsSimpleFiedlerEigenpair K lam f) :
    couplingDirichletEnergy K f = lam := by
  rcases hFiedler with ⟨hK, _hnn, heig, _hpos, _hzero, hnorm, _hmin, _hsimple⟩
  rw [couplingDirichletEnergy_of_laplacianEigenpair K hK lam f heig, hnorm, mul_one]

/-- **Orthonormal-Basis Coordinatewise Sum Theorem (Dirichlet Energy).**
Across ANY orthonormal basis `b : OrthonormalBasis κ ℝ E`, the vector Dirichlet energy on `E`
decomposes identically as the sum of 1D scalar Dirichlet energies of its coordinate projections. -/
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

/-- **Orthonormal-Basis Coordinatewise Sum Theorem (Lohe Hamiltonian).**
Across ANY orthonormal basis `b : OrthonormalBasis κ ℝ E`, the vector Lohe Hamiltonian
decomposes identically as the sum of 1D scalar Lohe Hamiltonians across coordinates. -/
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

/-- **Vector Dirichlet Energy = Sum of Scalar Graph Laplacian Quadratic Forms.**
For symmetric `K` and any orthonormal basis `b : OrthonormalBasis κ ℝ E`,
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

/-- **Bridge to `GroundedLaplacian.clamped_dirichlet_posDef`**: on a grounded free set `F`,
every nonzero free-supported scalar configuration has strictly positive coupling Dirichlet energy. -/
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

end SpectralAndFiedlerBridge

/-! ## 4. Spine-Rooted Links to `SpineSU2.su2Energy` and `Kuramoto.kuramotoEnergy` -/

section SpineEnergyBridges

variable {n : ℕ}

/-- **SPINE-ROOTED SU(2) ENERGY BRIDGE.**
On unit-amplitude quaternion states (`SU(2) ≅ S³`), the spine energy `SpineSU2.su2Energy`
equals `-2 * couplingLoheHamiltonian (Spine.Kr K) q`. -/
theorem su2Energy_ofQuat_unit_eq_neg_two_loheHamiltonian
    (K : Coupling (Fin n)) (q : Fin n → ℍ) (hq : ∀ i, ‖q i‖ = 1) :
    SpineSU2.su2Energy K (SpineSU2.ofQuat q hq (fun _ => 1)) =
      -2 * couplingLoheHamiltonian (Spine.Kr K) q := by
  rw [SpineSU2.su2Energy_ofQuat]
  unfold quatEnergy couplingLoheHamiltonian
  simp only [NNReal.coe_one, one_smul, one_mul]
  ring

/-- **SPINE-ROOTED DIRICHLET–SU(2) IDENTITY.**
On unit-amplitude quaternion states (`SU(2) ≅ S³`), the coupling Dirichlet energy is
explicitly determined by the spine energy `SpineSU2.su2Energy`:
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
The second directional derivative of `kuramotoEnergy K` along `x` at `θ` equals twice the
coupling Dirichlet energy with effective phase-coherence weights `K i j * cos (θ i - θ j)`. -/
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

def node_couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian : NodeMeta :=
  { decl := ``couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "DIRICHLET–LOHE IDENTITY ON S(E): for unit states, couplingDirichletEnergy K z = couplingDegreeSum K - couplingLoheHamiltonian K z",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_couplingDirichletEnergy_eq_zero_iff : NodeMeta :=
  { decl := ``couplingDirichletEnergy_eq_zero_iff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "PHASE-LOCKED ZERO DIRICHLET ENERGY: for K ≥ 0, couplingDirichletEnergy K z = 0 iff every positively coupled pair satisfies z_i = z_j",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_couplingLoheHamiltonian_le_degreeSum : NodeMeta :=
  { decl := ``couplingLoheHamiltonian_le_degreeSum,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "LOHE HAMILTONIAN UPPER BOUND ON S(E): for K ≥ 0 and unit states, couplingLoheHamiltonian K z ≤ couplingDegreeSum K",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_repulsiveLoheHamiltonian_decomposition : NodeMeta :=
  { decl := ``repulsiveLoheHamiltonian_decomposition,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "REPULSIVE LIQUID-CRYSTAL DECOMPOSITION: couplingLoheHamiltonian (K - γ) z = couplingLoheHamiltonian K z - γ * ‖∑ z_i‖²",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_centered_mean_zero_maximizes_repulsion_bonus : NodeMeta :=
  { decl := ``centered_mean_zero_maximizes_repulsion_bonus,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ZERO-MEAN REPULSION OPTIMALITY: for γ > 0, zero-mean configurations strictly beat non-centered states of equal attractive Hamiltonian",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26" }

def node_couplingDirichletEnergy_eq_sum_laplacian_quadForms : NodeMeta :=
  { decl := ``couplingDirichletEnergy_eq_sum_laplacian_quadForms,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "VECTOR DIRICHLET = SUM OF SCALAR LAPLACIAN FORMS: across any orthonormal basis b, vector Dirichlet energy equals ∑_k ⟨z_k, L_K z_k⟩",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; bridges to FiedlerEdgeIntegrity" }

def node_couplingDirichletEnergy_eq_degreeSum_add_half_su2Energy : NodeMeta :=
  { decl := ``couplingDirichletEnergy_eq_degreeSum_add_half_su2Energy,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED DIRICHLET–SU(2) IDENTITY: on unit quaternions, couplingDirichletEnergy (Kr K) q = couplingDegreeSum (Kr K) + SpineSU2.su2Energy / 2",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; connects directly to SpineSU2.su2Energy" }

def node_kuramotoLine_secondDeriv_eq_two_couplingDirichletEnergy : NodeMeta :=
  { decl := ``kuramotoLine_secondDeriv_eq_two_couplingDirichletEnergy,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED KURAMOTO HESSIAN–DIRICHLET LINK: second directional derivative of kuramotoEnergy equals 2 * couplingDirichletEnergy with effective weights K_ij cos(θ_i - θ_j)",
    paper := "Platonic Rotation & Universal Coupling Manifold Formalization 2026-11-26; connects GroundedLaplacian to couplingDirichletEnergy" }

end RegisteredNodes

end Foundation.Rung0.CouplingLaplacianPlatonic

#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.couplingDirichletEnergy_eq_zero_iff
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.couplingLoheHamiltonian_le_degreeSum
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.repulsiveLoheHamiltonian_decomposition
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.centered_mean_zero_maximizes_repulsion_bonus
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.couplingDirichletEnergy_eq_sum_laplacian_quadForms
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.couplingDirichletEnergy_eq_degreeSum_add_half_su2Energy
#print axioms Foundation.Rung0.CouplingLaplacianPlatonic.kuramotoLine_secondDeriv_eq_two_couplingDirichletEnergy
