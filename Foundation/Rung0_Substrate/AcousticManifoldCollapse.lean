/-
Rung 0 (substrate) — Mathematical Obstructions to Coarse Conditioning & Chart-Switching in
Acoustic Manifold Synthesis:
1. Finite-Sample Law of Total Variance & Strict Variance-Collapse Obstruction in Any Real
   `InnerProductSpace ℝ E`
2. Strict Prosodic-Conditioning Refinement Theorem (Exact 3-Way Hierarchical Partition Law)
3. Chart-Switching Spectral-Jump First-Difference Energy Obstruction (`≥ K δ² / M`, `M×` Abrupt
   Penalty vs. `0` Unbroken Dynamical Penalty)

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta + Rung-0 modules only, zero `sorry`):
1. **Finite-Sample Law of Total Variance & Strict Variance-Collapse Obstruction (`InnerProductSpace ℝ E`):**
   - `law_of_total_variance_ss`:
     For any finite collection `G` of conditioning cells (e.g., coarse 5-phoneme windows `X`),
     nonempty realization sets `U g`, and vectors `y g i : E`:
       `totalSS G U y = betweenSS G U y + withinSS G U y`
     (reusing `multispeaker_base_fiber_pythagorean` from `AcousticArticulatoryManifold`).
   - `condMean_variance_le_total`:
     `betweenSS G U y ≤ totalSS G U y` (and normalized conditional-mean variance is bounded above
     by total sample variance).
   - `cell_withinSS_ge_half_pair_dist_sq` & `withinSS_ge_half_pair_dist_sq`:
     Any two distinct indices `i ≠ j` in the same conditioning cell `U g₀` force
     `‖y g₀ i - y g₀ j‖² / 2 ≤ withinSS G U y`.
   - `condMean_strict_variance_collapse`:
     Whenever ANY conditioning cell `g₀ ∈ G` contains two distinct realizations `y g₀ i ≠ y g₀ j`
     (e.g., stressed vs. reduced realization of the same phoneme window), `0 < withinSS G U y` and
     `betweenSS G U y < totalSS G U y` strictly.
   - `condMean_unexplained_residual_pos`:
     Under the same distinct-realization condition, `0 < totalSS G U y`, the explained variance
     ratio satisfies `betweenSS G U y / totalSS G U y < 1`, the unexplained residual fraction is
     strictly positive (`0 < withinSS G U y / totalSS G U y`), and the two fractions sum to `1`.
   - `condMean_is_unique_cell_mse_minimizer`:
     For any cell-constant predictor `c : γ → E`,
     `∑_g ∑_i ‖y g i - c g‖² = withinSS G U y + ∑_g |U g| ‖cellMean (U g) (y g) - c g‖² ≥ withinSS G U y`,
     showing the conditional mean is the exact MSE minimizer on coarse bins `X` and necessarily
     incurs the variance-collapse gap.
2. **Strict Prosodic-Conditioning Refinement Theorem (Hierarchical Partition Law):**
   - `prosodic_refinement_within_pythagorean`:
     When each coarse cell `g ∈ G` is refined into nonempty prosodic sub-cells `h ∈ H g` with
     nonempty realization sets `V g h`,
       `coarseWithinSS G H V y = prosodicGainSS G H V y + fineWithinSS G H V y`.
   - `prosodic_refinement_between_pythagorean`:
     `fineBetweenSS G H V y = coarseBetweenSS G H V y + prosodicGainSS G H V y`.
   - `hier_three_way_pythagorean`:
     Exact 3-way orthogonal Pythagorean decomposition:
       `hierTotalSS G H V y = coarseBetweenSS G H V y + prosodicGainSS G H V y + fineWithinSS G H V y`.
   - `prosodic_refinement_reduces_unexplained_ss` & `prosodic_refinement_increases_explained_ss`:
     `fineWithinSS G H V y ≤ coarseWithinSS G H V y` and
     `coarseBetweenSS G H V y ≤ fineBetweenSS G H V y`.
   - `prosodic_refinement_gain_ge_weighted_pair_sq` & `prosodic_refinement_strict_gain`:
     Whenever ANY coarse cell `g₀ ∈ G` contains two prosodic sub-cells `h₁, h₂ ∈ H g₀` with
     distinct means `fineMean V y g₀ h₁ ≠ fineMean V y g₀ h₂`,
     `0 < prosodicGainSS G H V y`, `fineWithinSS < coarseWithinSS`, and
     `coarseBetweenSS < fineBetweenSS` strictly.
3. **Chart-Switching Spectral-Jump Energy Obstruction:**
   - `vector_seam_jump_energy_identity` & `vector_seam_jump_energy_lower_bound`:
     In any real `InnerProductSpace ℝ E`, an `M`-step discrete path (`M > 0`) from `a` to `b` obeys
     `∑_i ‖x_{i+1} - x_i‖² = ‖b - a‖² / M + ∑_i ‖(x_{i+1} - x_i) - (1/M)•(b - a)‖² ≥ ‖b - a‖² / M`.
   - `vector_window_jump_energy_lower_bound` & `scalar_chart_switch_energy_lower_bound`:
     Window-level lower bound on `Finset.Ico s (s + m)` and scalar `K`-switch lower bound reusing
     `AcousticLowSpectrumPhysics.seam_jump_firstDiff_energy_lower_bound`.
   - `chart_switching_spectral_jump_obstruction`:
     Any discrete spectral trajectory `x : ℕ → E` containing `K` disjoint chart-switching windows
     `(s k, m k)` inside `range N`, each of length `1 ≤ m k ≤ M` with jump norm
     `‖x (s k + m k) - x (s k)‖ ≥ δ ≥ 0`, has total first-difference transition energy
     `trajFirstDiffEnergy x N ≥ K * δ² / M`, growing linearly with switch count `K`.
   - `abrupt_chart_switch_M_fold_penalty` & `unbroken_trajectory_zero_switching_penalty`:
     Abrupt `M = 1` chart switches incur at least `K * δ² = M * (K * δ² / M)` (`M×` worse than
     `M`-step bridged transitions), whereas an unbroken `K = 0` dynamical trajectory incurs `0`
     switching penalty (and `0` first-difference energy on stationary equilibrium trajectories).

HARD BOUNDARY (do not round up):
- Proves exact deterministic finite-sample Hilbert-space variance, hierarchical partition, and
  discrete first-difference transition-energy identities.
- Family 1 proves variance collapse of exact empirical conditional-mean predictors on coarse
  conditioning partitions `X`; asymptotic generalization error, sampling variance of finite-sample
  means, and perceptual dullness/over-smoothing scores are empirical properties outside theorem
  scope.
- Family 2 proves strict variance-recovery gain whenever prosodic sub-cell means differ on a fixed
  finite corpus; out-of-sample data sparsity under over-fine conditioning partitions is not
  formalized here.
- Family 3 proves exact first-difference squared-norm lower bounds across disjoint transition
  windows; perceptual audibility of spectral discontinuities or clicks depends on psychoacoustic
  masking beyond the squared-norm energy functional.
- Every registered `NodeMeta` node whose title invokes physical/acoustic interpretation carries an
  explicit `modelling-correspondence: ...` tag in `NodeMeta.imports`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.AcousticArticulatoryManifold
import Foundation.Rung0_Substrate.AcousticLowSpectrumPhysics

set_option autoImplicit false

namespace Foundation.Rung0.AcousticManifoldCollapse

open Foundation.Meta Finset
open Foundation.Rung0.AcousticArticulatory
open Foundation.Rung0.AcousticLowSpectrumPhysics

/-! ## 1. Finite-Sample Law of Total Variance & Strict Variance-Collapse Obstruction -/

section LawOfTotalVarianceCollapse

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Finite-sample conditional mean inside a single conditioning cell `S`. -/
noncomputable def cellMean {ι : Type*} (S : Finset ι) (f : ι → E) : E :=
  (1 / (S.card : ℝ)) • ∑ i ∈ S, f i

/-- Total realization count across conditioning cells `G`. -/
def totalCount {γ ι : Type*} (G : Finset γ) (U : γ → Finset ι) : ℝ :=
  ∑ g ∈ G, ((U g).card : ℝ)

/-- Pooled global sample mean across all conditioning cells `G`. -/
noncomputable def pooledMean {γ ι : Type*} (G : Finset γ) (U : γ → Finset ι)
    (y : γ → ι → E) : E :=
  (1 / totalCount G U) • ∑ g ∈ G, ∑ i ∈ U g, y g i

/-- Total sum of squared deviations around the pooled global mean `E[Y]`. -/
noncomputable def totalSS {γ ι : Type*} (G : Finset γ) (U : γ → Finset ι)
    (y : γ → ι → E) : ℝ :=
  ∑ g ∈ G, ∑ i ∈ U g, ‖y g i - pooledMean G U y‖ ^ 2

/-- Between-cell (conditional-mean explained) sum of squares `∑_g |U g| ‖E[Y|X=g] - E[Y]‖²`. -/
noncomputable def betweenSS {γ ι : Type*} (G : Finset γ) (U : γ → Finset ι)
    (y : γ → ι → E) : ℝ :=
  ∑ g ∈ G, ((U g).card : ℝ) * ‖cellMean (U g) (y g) - pooledMean G U y‖ ^ 2

/-- Within-cell (unexplained conditional-variance) sum of squares
`∑_g ∑_{i ∈ U g} ‖Y_{g,i} - E[Y|X=g]‖²`. -/
noncomputable def withinSS {γ ι : Type*} (G : Finset γ) (U : γ → Finset ι)
    (y : γ → ι → E) : ℝ :=
  ∑ g ∈ G, ∑ i ∈ U g, ‖y g i - cellMean (U g) (y g)‖ ^ 2

theorem betweenSS_nonneg {γ ι : Type*} (G : Finset γ) (U : γ → Finset ι) (y : γ → ι → E) :
    0 ≤ betweenSS G U y :=
  Finset.sum_nonneg fun _ _ => mul_nonneg (Nat.cast_nonneg _) (sq_nonneg _)

theorem withinSS_nonneg {γ ι : Type*} (G : Finset γ) (U : γ → Finset ι) (y : γ → ι → E) :
    0 ≤ withinSS G U y :=
  Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _

theorem totalSS_nonneg {γ ι : Type*} (G : Finset γ) (U : γ → Finset ι) (y : γ → ι → E) :
    0 ≤ totalSS G U y :=
  Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _

/-- **Finite-Sample Law of Total Variance in Any Real `InnerProductSpace ℝ E`.**
For any finite partition of conditioning cells `G` with nonempty realization sets `U g`:
  `totalSS G U y = betweenSS G U y + withinSS G U y`
(reusing `multispeaker_base_fiber_pythagorean`). -/
theorem law_of_total_variance_ss {γ ι : Type*}
    (G : Finset γ) (U : γ → Finset ι) (hU : ∀ g ∈ G, (U g).Nonempty)
    (y : γ → ι → E) :
    totalSS G U y = betweenSS G U y + withinSS G U y :=
  multispeaker_base_fiber_pythagorean G U hU y

/-- **Conditional-Mean Variance Is Always Bounded Above by Total Variance (`betweenSS ≤ totalSS`).** -/
theorem condMean_variance_le_total {γ ι : Type*}
    (G : Finset γ) (U : γ → Finset ι) (hU : ∀ g ∈ G, (U g).Nonempty)
    (y : γ → ι → E) :
    betweenSS G U y ≤ totalSS G U y := by
  rw [law_of_total_variance_ss G U hU y]
  linarith [withinSS_nonneg G U y]

/-- Helper: in any real inner-product space, `‖a - b‖² ≤ 2 ‖a‖² + 2 ‖b‖²`. -/
private lemma norm_sub_sq_le_two_mul_add {a b : E} :
    ‖a - b‖ ^ 2 ≤ 2 * ‖a‖ ^ 2 + 2 * ‖b‖ ^ 2 := by
  have h1 : ‖a + b‖ ^ 2 = ‖a‖ ^ 2 + 2 * inner ℝ a b + ‖b‖ ^ 2 := norm_add_sq_real a b
  have h2 : ‖a - b‖ ^ 2 = ‖a‖ ^ 2 - 2 * inner ℝ a b + ‖b‖ ^ 2 := norm_sub_sq_real a b
  linarith [sq_nonneg ‖a + b‖]

/-- **Quantitative Pairwise Lower Bound on Single-Cell Within-Group Sum of Squares.**
For any two distinct indices `i ≠ j` inside a cell `S`,
  `‖f i - f j‖² / 2 ≤ ∑ k ∈ S, ‖f k - cellMean S f‖²`. -/
theorem cell_withinSS_ge_half_pair_dist_sq {ι : Type*} [DecidableEq ι]
    (S : Finset ι) (f : ι → E) {i j : ι} (hi : i ∈ S) (hj : j ∈ S) (hne : i ≠ j) :
    ‖f i - f j‖ ^ 2 / 2 ≤ ∑ k ∈ S, ‖f k - cellMean S f‖ ^ 2 := by
  have hpar : ‖f i - f j‖ ^ 2 ≤
      2 * ‖f i - cellMean S f‖ ^ 2 + 2 * ‖f j - cellMean S f‖ ^ 2 := by
    have hdiff : f i - f j = (f i - cellMean S f) - (f j - cellMean S f) := by abel
    rw [hdiff]
    exact norm_sub_sq_le_two_mul_add
  have hsub : ({i, j} : Finset ι) ⊆ S := by
    intro k hk
    simp only [Finset.mem_insert, Finset.mem_singleton] at hk
    rcases hk with rfl | rfl
    · exact hi
    · exact hj
  have hpair_le :
      ‖f i - cellMean S f‖ ^ 2 + ‖f j - cellMean S f‖ ^ 2 ≤
        ∑ k ∈ S, ‖f k - cellMean S f‖ ^ 2 := by
    have hsum_pair :
        ∑ k ∈ ({i, j} : Finset ι), ‖f k - cellMean S f‖ ^ 2 =
          ‖f i - cellMean S f‖ ^ 2 + ‖f j - cellMean S f‖ ^ 2 := by
      rw [Finset.sum_pair hne]
    rw [← hsum_pair]
    exact Finset.sum_le_sum_of_subset_of_nonneg hsub fun k _ _ => sq_nonneg _
  linarith

/-- **Quantitative Lower Bound on Total Within-Cell Sum of Squares From Any Distinct Pair.**
If conditioning cell `g₀ ∈ G` contains two indices `i ≠ j` in `U g₀`, then
  `‖y g₀ i - y g₀ j‖² / 2 ≤ withinSS G U y`. -/
theorem withinSS_ge_half_pair_dist_sq {γ ι : Type*}
    (G : Finset γ) (U : γ → Finset ι) (y : γ → ι → E)
    {g₀ : γ} {i j : ι} (hg₀ : g₀ ∈ G) (hi : i ∈ U g₀) (hj : j ∈ U g₀) (hne : i ≠ j) :
    ‖y g₀ i - y g₀ j‖ ^ 2 / 2 ≤ withinSS G U y := by
  classical
  have hcell : ‖y g₀ i - y g₀ j‖ ^ 2 / 2 ≤ ∑ k ∈ U g₀, ‖y g₀ k - cellMean (U g₀) (y g₀)‖ ^ 2 :=
    cell_withinSS_ge_half_pair_dist_sq (U g₀) (y g₀) hi hj hne
  have hsingle :
      (∑ k ∈ U g₀, ‖y g₀ k - cellMean (U g₀) (y g₀)‖ ^ 2) ≤ withinSS G U y :=
    Finset.single_le_sum
      (f := fun g => ∑ k ∈ U g, ‖y g k - cellMean (U g) (y g)‖ ^ 2)
      (fun g _ => Finset.sum_nonneg fun k _ => sq_nonneg _) hg₀
  linarith

/-- **Strict Variance-Collapse Obstruction for Conditional-Mean Synthesis.**
Whenever ANY conditioning cell `g₀ ∈ G` contains two distinct realizations `y g₀ i ≠ y g₀ j`
(such as stressed vs. reduced realizations of the same coarse phoneme window `X`), the within-cell
sum of squares is strictly positive (`0 < withinSS G U y`), forcing strict variance collapse:
  `betweenSS G U y < totalSS G U y`. -/
theorem condMean_strict_variance_collapse {γ ι : Type*}
    (G : Finset γ) (U : γ → Finset ι) (hU : ∀ g ∈ G, (U g).Nonempty)
    (y : γ → ι → E)
    {g₀ : γ} {i j : ι} (hg₀ : g₀ ∈ G) (hi : i ∈ U g₀) (hj : j ∈ U g₀)
    (hdist : y g₀ i ≠ y g₀ j) :
    0 < withinSS G U y ∧ betweenSS G U y < totalSS G U y := by
  have hne : i ≠ j := fun h => hdist (by rw [h])
  have hdiff_ne : y g₀ i - y g₀ j ≠ 0 := sub_ne_zero.mpr hdist
  have hnorm_pos : 0 < ‖y g₀ i - y g₀ j‖ ^ 2 / 2 := by
    have hpos : 0 < ‖y g₀ i - y g₀ j‖ := norm_pos_iff.mpr hdiff_ne
    positivity
  have hwithin_pos : 0 < withinSS G U y :=
    lt_of_lt_of_le hnorm_pos (withinSS_ge_half_pair_dist_sq G U y hg₀ hi hj hne)
  have hlt : betweenSS G U y < totalSS G U y := by
    rw [law_of_total_variance_ss G U hU y]
    linarith
  exact ⟨hwithin_pos, hlt⟩

/-- **Unexplained Residual Fraction Positivity (`betweenSS / totalSS < 1`).**
Under the distinct-realization condition `y g₀ i ≠ y g₀ j` in a conditioning cell `g₀ ∈ G`,
total sample variance is strictly positive, the conditional-mean explained variance fraction is
strictly below `1` (`betweenSS / totalSS < 1`), the unexplained residual fraction is strictly
positive (`0 < withinSS / totalSS`), and the two fractions sum to `1`. -/
theorem condMean_unexplained_residual_pos {γ ι : Type*}
    (G : Finset γ) (U : γ → Finset ι) (hU : ∀ g ∈ G, (U g).Nonempty)
    (y : γ → ι → E)
    {g₀ : γ} {i j : ι} (hg₀ : g₀ ∈ G) (hi : i ∈ U g₀) (hj : j ∈ U g₀)
    (hdist : y g₀ i ≠ y g₀ j) :
    0 < totalSS G U y ∧
    betweenSS G U y / totalSS G U y < 1 ∧
    0 < withinSS G U y / totalSS G U y ∧
    betweenSS G U y / totalSS G U y + withinSS G U y / totalSS G U y = 1 := by
  have ⟨hwithin_pos, hlt⟩ := condMean_strict_variance_collapse G U hU y hg₀ hi hj hdist
  have htot_pos : 0 < totalSS G U y := lt_of_le_of_lt (betweenSS_nonneg G U y) hlt
  have htot_ne : totalSS G U y ≠ 0 := ne_of_gt htot_pos
  refine ⟨htot_pos, (div_lt_one htot_pos).mpr hlt, div_pos hwithin_pos htot_pos, ?_⟩
  rw [← add_div, ← law_of_total_variance_ss G U hU y, div_self htot_ne]

/-- **MSE Minimality of the Conditional Mean on Coarse Conditioning Cells.**
For ANY cell-constant predictor `c : γ → E`, total squared prediction error decomposes exactly as
`withinSS G U y + ∑ g ∈ G, |U g| ‖cellMean (U g) (y g) - c g‖² ≥ withinSS G U y`, proving that
MSE-optimal prediction on coarse bins `X` necessarily outputs the conditional mean and thus
inherits its strict variance collapse. -/
theorem condMean_is_unique_cell_mse_minimizer {γ ι : Type*}
    (G : Finset γ) (U : γ → Finset ι) (hU : ∀ g ∈ G, (U g).Nonempty)
    (y : γ → ι → E) (c : γ → E) :
    ∑ g ∈ G, ∑ i ∈ U g, ‖y g i - c g‖ ^ 2 =
      withinSS G U y + ∑ g ∈ G, ((U g).card : ℝ) * ‖cellMean (U g) (y g) - c g‖ ^ 2 ∧
    withinSS G U y ≤ ∑ g ∈ G, ∑ i ∈ U g, ‖y g i - c g‖ ^ 2 := by
  have heq :
      ∑ g ∈ G, ∑ i ∈ U g, ‖y g i - c g‖ ^ 2 =
        withinSS G U y + ∑ g ∈ G, ((U g).card : ℝ) * ‖cellMean (U g) (y g) - c g‖ ^ 2 := by
    have hcell : ∀ g ∈ G,
        ∑ i ∈ U g, ‖y g i - c g‖ ^ 2 =
          ((U g).card : ℝ) * ‖cellMean (U g) (y g) - c g‖ ^ 2 +
            ∑ i ∈ U g, ‖y g i - cellMean (U g) (y g)‖ ^ 2 :=
      fun g hg => centered_pythagorean_sum (U g) (hU g hg) (y g) (c g)
    rw [Finset.sum_congr rfl hcell, Finset.sum_add_distrib, add_comm]
    rfl
  refine ⟨heq, ?_⟩
  rw [heq]
  have hnn : 0 ≤ ∑ g ∈ G, ((U g).card : ℝ) * ‖cellMean (U g) (y g) - c g‖ ^ 2 :=
    Finset.sum_nonneg fun g _ => mul_nonneg (Nat.cast_nonneg _) (sq_nonneg _)
  linarith

end LawOfTotalVarianceCollapse

/-! ## 2. Strict Prosodic-Conditioning Refinement Theorem (Hierarchical Partition Law) -/

section ProsodicRefinementHierarchy

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Total realization count inside coarse cell `g` pooled over all prosodic sub-cells `h ∈ H g`. -/
def coarseCount {γ η ι : Type*} (H : γ → Finset η) (V : γ → η → Finset ι) (g : γ) : ℝ :=
  totalCount (H g) (V g)

/-- Total realization count across the entire hierarchical partition `(G, H, V)`. -/
def hierTotalCount {γ η ι : Type*} (G : Finset γ) (H : γ → Finset η)
    (V : γ → η → Finset ι) : ℝ :=
  ∑ g ∈ G, coarseCount H V g

/-- Fine-cell conditional mean `E[Y | X = g, Z = h]` inside prosodic sub-cell `(g, h)`. -/
noncomputable def fineMean {γ η ι : Type*} (V : γ → η → Finset ι)
    (y : γ → η → ι → E) (g : γ) (h : η) : E :=
  cellMean (V g h) (y g h)

/-- Coarse-cell conditional mean `E[Y | X = g]` pooled over all prosodic sub-cells `h ∈ H g`. -/
noncomputable def coarseMean {γ η ι : Type*} (H : γ → Finset η) (V : γ → η → Finset ι)
    (y : γ → η → ι → E) (g : γ) : E :=
  pooledMean (H g) (V g) (y g)

/-- Global pooled mean `E[Y]` across all `(g, h, i)`. -/
noncomputable def hierGlobalMean {γ η ι : Type*} (G : Finset γ) (H : γ → Finset η)
    (V : γ → η → Finset ι) (y : γ → η → ι → E) : E :=
  (1 / hierTotalCount G H V) • ∑ g ∈ G, ∑ h ∈ H g, ∑ i ∈ V g h, y g h i

/-- Total sum of squared deviations around the global mean `hierGlobalMean`. -/
noncomputable def hierTotalSS {γ η ι : Type*} (G : Finset γ) (H : γ → Finset η)
    (V : γ → η → Finset ι) (y : γ → η → ι → E) : ℝ :=
  ∑ g ∈ G, ∑ h ∈ H g, ∑ i ∈ V g h, ‖y g h i - hierGlobalMean G H V y‖ ^ 2

/-- Coarse-only explained sum of squares `∑_g N_g ‖E[Y|X=g] - E[Y]‖²`. -/
noncomputable def coarseBetweenSS {γ η ι : Type*} (G : Finset γ) (H : γ → Finset η)
    (V : γ → η → Finset ι) (y : γ → η → ι → E) : ℝ :=
  ∑ g ∈ G, coarseCount H V g * ‖coarseMean H V y g - hierGlobalMean G H V y‖ ^ 2

/-- Coarse-only unexplained sum of squares `withinSS(X) = ∑_g ∑_h ∑_i ‖Y_{g,h,i} - E[Y|X=g]‖²`. -/
noncomputable def coarseWithinSS {γ η ι : Type*} (G : Finset γ) (H : γ → Finset η)
    (V : γ → η → Finset ι) (y : γ → η → ι → E) : ℝ :=
  ∑ g ∈ G, ∑ h ∈ H g, ∑ i ∈ V g h, ‖y g h i - coarseMean H V y g‖ ^ 2

/-- Prosodic refinement variance gain `prosodicGainSS(Z | X) = ∑_g ∑_h |V_{g,h}| ‖E[Y|X=g,Z=h] - E[Y|X=g]‖²`. -/
noncomputable def prosodicGainSS {γ η ι : Type*} (G : Finset γ) (H : γ → Finset η)
    (V : γ → η → Finset ι) (y : γ → η → ι → E) : ℝ :=
  ∑ g ∈ G, ∑ h ∈ H g, ((V g h).card : ℝ) * ‖fineMean V y g h - coarseMean H V y g‖ ^ 2

/-- Refined residual sum of squares `withinSS(X, Z) = ∑_g ∑_h ∑_i ‖Y_{g,h,i} - E[Y|X=g,Z=h]‖²`. -/
noncomputable def fineWithinSS {γ η ι : Type*} (G : Finset γ) (H : γ → Finset η)
    (V : γ → η → Finset ι) (y : γ → η → ι → E) : ℝ :=
  ∑ g ∈ G, ∑ h ∈ H g, ∑ i ∈ V g h, ‖y g h i - fineMean V y g h‖ ^ 2

/-- Refined explained sum of squares `betweenSS(X, Z) = ∑_g ∑_h |V_{g,h}| ‖E[Y|X=g,Z=h] - E[Y]‖²`. -/
noncomputable def fineBetweenSS {γ η ι : Type*} (G : Finset γ) (H : γ → Finset η)
    (V : γ → η → Finset ι) (y : γ → η → ι → E) : ℝ :=
  ∑ g ∈ G, ∑ h ∈ H g, ((V g h).card : ℝ) * ‖fineMean V y g h - hierGlobalMean G H V y‖ ^ 2

theorem prosodicGainSS_nonneg {γ η ι : Type*} (G : Finset γ) (H : γ → Finset η)
    (V : γ → η → Finset ι) (y : γ → η → ι → E) :
    0 ≤ prosodicGainSS G H V y :=
  Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ =>
    mul_nonneg (Nat.cast_nonneg _) (sq_nonneg _)

theorem fineWithinSS_nonneg {γ η ι : Type*} (G : Finset γ) (H : γ → Finset η)
    (V : γ → η → Finset ι) (y : γ → η → ι → E) :
    0 ≤ fineWithinSS G H V y :=
  Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ =>
    Finset.sum_nonneg fun _ _ => sq_nonneg _

/-- **Orthogonal Within-Cell Refinement Identity (`withinSS(X) = prosodicGainSS(Z|X) + withinSS(X,Z)`).**
Conditioning each coarse cell `g ∈ G` on prosodic sub-cells `h ∈ H g` orthogonally splits the
coarse unexplained variance into the exact prosodic variance gain plus the remaining fine-cell
within-group variance. -/
theorem prosodic_refinement_within_pythagorean {γ η ι : Type*}
    (G : Finset γ) (H : γ → Finset η) (V : γ → η → Finset ι)
    (hV : ∀ g ∈ G, ∀ h ∈ H g, (V g h).Nonempty)
    (y : γ → η → ι → E) :
    coarseWithinSS G H V y = prosodicGainSS G H V y + fineWithinSS G H V y := by
  unfold coarseWithinSS prosodicGainSS fineWithinSS
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun g hg => ?_
  exact law_of_total_variance_ss (H g) (V g) (hV g hg) (y g)

/-- **Orthogonal Between-Cell Refinement Identity (`betweenSS(X,Z) = betweenSS(X) + prosodicGainSS(Z|X)`).**
Every coarse cell `g ∈ G` has zero weighted sub-cell residual `∑_h |V_{g,h}| • (μ_{g,h} - μ_g) = 0`,
so the fine-cell explained sum of squares decomposes orthogonally into coarse explained variance
plus prosodic refinement gain. -/
theorem prosodic_refinement_between_pythagorean {γ η ι : Type*}
    (G : Finset γ) (H : γ → Finset η) (hH : ∀ g ∈ G, (H g).Nonempty)
    (V : γ → η → Finset ι) (hV : ∀ g ∈ G, ∀ h ∈ H g, (V g h).Nonempty)
    (y : γ → η → ι → E) :
    fineBetweenSS G H V y = coarseBetweenSS G H V y + prosodicGainSS G H V y := by
  unfold fineBetweenSS coarseBetweenSS prosodicGainSS
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun g hg => ?_
  have hzero_vec :
      ∑ h ∈ H g, ((V g h).card : ℝ) • (fineMean V y g h - coarseMean H V y g) = 0 :=
    (multispeaker_globalMean_eq_weighted_spkMean (H g) (hH g hg) (V g) (hV g hg) (y g)).2
  have hpt : ∀ h ∈ H g,
      ((V g h).card : ℝ) * ‖fineMean V y g h - hierGlobalMean G H V y‖ ^ 2 =
        ((V g h).card : ℝ) * ‖coarseMean H V y g - hierGlobalMean G H V y‖ ^ 2 +
        ((V g h).card : ℝ) * ‖fineMean V y g h - coarseMean H V y g‖ ^ 2 +
        2 * inner ℝ (((V g h).card : ℝ) • (fineMean V y g h - coarseMean H V y g))
          (coarseMean H V y g - hierGlobalMean G H V y) := by
    intro h _
    have hdecomp :
        fineMean V y g h - hierGlobalMean G H V y =
          (fineMean V y g h - coarseMean H V y g) +
            (coarseMean H V y g - hierGlobalMean G H V y) := by abel
    rw [hdecomp, norm_add_sq_real, real_inner_smul_left]
    ring
  rw [Finset.sum_congr rfl hpt, Finset.sum_add_distrib, Finset.sum_add_distrib,
      ← Finset.sum_mul, ← Finset.mul_sum, ← sum_inner, hzero_vec, inner_zero_left,
      mul_zero, add_zero]
  rfl

/-- **Exact 3-Way Orthogonal Hierarchical Pythagorean Variance Decomposition.**
Total sample variance around `hierGlobalMean` decomposes orthogonally into three exact nonnegative
components:
  `hierTotalSS = coarseBetweenSS (X) + prosodicGainSS (Z | X) + fineWithinSS (X, Z)`. -/
theorem hier_three_way_pythagorean {γ η ι : Type*}
    (G : Finset γ) (H : γ → Finset η) (hH : ∀ g ∈ G, (H g).Nonempty)
    (V : γ → η → Finset ι) (hV : ∀ g ∈ G, ∀ h ∈ H g, (V g h).Nonempty)
    (y : γ → η → ι → E) :
    hierTotalSS G H V y =
      coarseBetweenSS G H V y + prosodicGainSS G H V y + fineWithinSS G H V y ∧
    hierTotalSS G H V y = coarseBetweenSS G H V y + coarseWithinSS G H V y ∧
    hierTotalSS G H V y = fineBetweenSS G H V y + fineWithinSS G H V y := by
  have hfine : hierTotalSS G H V y = fineBetweenSS G H V y + fineWithinSS G H V y := by
    unfold hierTotalSS fineBetweenSS fineWithinSS
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun g hg => ?_
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun h hh => ?_
    exact centered_pythagorean_sum (V g h) (hV g hg h hh) (y g h) (hierGlobalMean G H V y)
  have hbet := prosodic_refinement_between_pythagorean G H hH V hV y
  have hwin := prosodic_refinement_within_pythagorean G H V hV y
  refine ⟨?_, ?_, hfine⟩
  · linarith
  · linarith

/-- **Prosodic Conditioning Never Increases Unexplained Variance (`withinSS(X,Z) ≤ withinSS(X)`).** -/
theorem prosodic_refinement_reduces_unexplained_ss {γ η ι : Type*}
    (G : Finset γ) (H : γ → Finset η) (V : γ → η → Finset ι)
    (hV : ∀ g ∈ G, ∀ h ∈ H g, (V g h).Nonempty)
    (y : γ → η → ι → E) :
    fineWithinSS G H V y ≤ coarseWithinSS G H V y := by
  rw [prosodic_refinement_within_pythagorean G H V hV y]
  linarith [prosodicGainSS_nonneg G H V y]

/-- **Prosodic Conditioning Never Decreases Explained Variance (`betweenSS(X) ≤ betweenSS(X,Z)`).** -/
theorem prosodic_refinement_increases_explained_ss {γ η ι : Type*}
    (G : Finset γ) (H : γ → Finset η) (hH : ∀ g ∈ G, (H g).Nonempty)
    (V : γ → η → Finset ι) (hV : ∀ g ∈ G, ∀ h ∈ H g, (V g h).Nonempty)
    (y : γ → η → ι → E) :
    coarseBetweenSS G H V y ≤ fineBetweenSS G H V y := by
  rw [prosodic_refinement_between_pythagorean G H hH V hV y]
  linarith [prosodicGainSS_nonneg G H V y]

/-- **Quantitative Lower Bound on Prosodic Variance Gain From Distinct Sub-Cell Means.**
For any two distinct prosodic sub-cells `h₁ ≠ h₂` inside coarse cell `g₀ ∈ G`:
  `min |V g₀ h₁| |V g₀ h₂| * ‖μ_{g₀,h₁} - μ_{g₀,h₂}‖² / 2 ≤ prosodicGainSS G H V y`. -/
theorem prosodic_refinement_gain_ge_weighted_pair_sq {γ η ι : Type*}
    (G : Finset γ) (H : γ → Finset η) (V : γ → η → Finset ι)
    (y : γ → η → ι → E)
    {g₀ : γ} {h₁ h₂ : η} (hg₀ : g₀ ∈ G) (hh₁ : h₁ ∈ H g₀) (hh₂ : h₂ ∈ H g₀) (hne : h₁ ≠ h₂) :
    min ((V g₀ h₁).card : ℝ) ((V g₀ h₂).card : ℝ) *
        ‖fineMean V y g₀ h₁ - fineMean V y g₀ h₂‖ ^ 2 / 2 ≤
      prosodicGainSS G H V y := by
  classical
  set w_min : ℝ := min ((V g₀ h₁).card : ℝ) ((V g₀ h₂).card : ℝ)
  have hw_nn : 0 ≤ w_min := le_min (Nat.cast_nonneg _) (Nat.cast_nonneg _)
  have hpar :
      ‖fineMean V y g₀ h₁ - fineMean V y g₀ h₂‖ ^ 2 ≤
        2 * ‖fineMean V y g₀ h₁ - coarseMean H V y g₀‖ ^ 2 +
          2 * ‖fineMean V y g₀ h₂ - coarseMean H V y g₀‖ ^ 2 := by
    have hdiff :
        fineMean V y g₀ h₁ - fineMean V y g₀ h₂ =
          (fineMean V y g₀ h₁ - coarseMean H V y g₀) -
            (fineMean V y g₀ h₂ - coarseMean H V y g₀) := by abel
    rw [hdiff]
    exact norm_sub_sq_le_two_mul_add
  have hsub : ({h₁, h₂} : Finset η) ⊆ H g₀ := by
    intro h hh
    simp only [Finset.mem_insert, Finset.mem_singleton] at hh
    rcases hh with rfl | rfl
    · exact hh₁
    · exact hh₂
  have hpair_sum :
      ((V g₀ h₁).card : ℝ) * ‖fineMean V y g₀ h₁ - coarseMean H V y g₀‖ ^ 2 +
        ((V g₀ h₂).card : ℝ) * ‖fineMean V y g₀ h₂ - coarseMean H V y g₀‖ ^ 2 ≤
      ∑ h ∈ H g₀, ((V g₀ h).card : ℝ) * ‖fineMean V y g₀ h - coarseMean H V y g₀‖ ^ 2 := by
    have hpair_eq :
        ∑ h ∈ ({h₁, h₂} : Finset η),
          ((V g₀ h).card : ℝ) * ‖fineMean V y g₀ h - coarseMean H V y g₀‖ ^ 2 =
        ((V g₀ h₁).card : ℝ) * ‖fineMean V y g₀ h₁ - coarseMean H V y g₀‖ ^ 2 +
          ((V g₀ h₂).card : ℝ) * ‖fineMean V y g₀ h₂ - coarseMean H V y g₀‖ ^ 2 :=
      Finset.sum_pair hne
    rw [← hpair_eq]
    exact Finset.sum_le_sum_of_subset_of_nonneg hsub fun h _ _ =>
      mul_nonneg (Nat.cast_nonneg _) (sq_nonneg _)
  have hcell_le :
      (∑ h ∈ H g₀, ((V g₀ h).card : ℝ) * ‖fineMean V y g₀ h - coarseMean H V y g₀‖ ^ 2) ≤
        prosodicGainSS G H V y :=
    Finset.single_le_sum
      (f := fun g => ∑ h ∈ H g, ((V g h).card : ℝ) * ‖fineMean V y g h - coarseMean H V y g‖ ^ 2)
      (fun g _ => Finset.sum_nonneg fun h _ => mul_nonneg (Nat.cast_nonneg _) (sq_nonneg _)) hg₀
  have h1 : w_min * ‖fineMean V y g₀ h₁ - coarseMean H V y g₀‖ ^ 2 ≤
      ((V g₀ h₁).card : ℝ) * ‖fineMean V y g₀ h₁ - coarseMean H V y g₀‖ ^ 2 :=
    mul_le_mul_of_nonneg_right (min_le_left _ _) (sq_nonneg _)
  have h2 : w_min * ‖fineMean V y g₀ h₂ - coarseMean H V y g₀‖ ^ 2 ≤
      ((V g₀ h₂).card : ℝ) * ‖fineMean V y g₀ h₂ - coarseMean H V y g₀‖ ^ 2 :=
    mul_le_mul_of_nonneg_right (min_le_right _ _) (sq_nonneg _)
  have hmul := mul_le_mul_of_nonneg_left hpar hw_nn
  linarith

/-- **Strict Prosodic-Conditioning Gain Theorem.**
Whenever ANY coarse cell `g₀ ∈ G` contains two prosodic sub-cells `h₁, h₂ ∈ H g₀` with distinct
conditional means `fineMean V y g₀ h₁ ≠ fineMean V y g₀ h₂` (e.g., stressed vs. unstressed
realizations of the same phoneme window), prosodic conditioning yields a strictly positive variance
gain (`0 < prosodicGainSS`), strictly reduces unexplained variance
(`fineWithinSS < coarseWithinSS`), and strictly increases explained variance
(`coarseBetweenSS < fineBetweenSS`). -/
theorem prosodic_refinement_strict_gain {γ η ι : Type*}
    (G : Finset γ) (H : γ → Finset η) (hH : ∀ g ∈ G, (H g).Nonempty)
    (V : γ → η → Finset ι) (hV : ∀ g ∈ G, ∀ h ∈ H g, (V g h).Nonempty)
    (y : γ → η → ι → E)
    {g₀ : γ} {h₁ h₂ : η} (hg₀ : g₀ ∈ G) (hh₁ : h₁ ∈ H g₀) (hh₂ : h₂ ∈ H g₀)
    (hdist : fineMean V y g₀ h₁ ≠ fineMean V y g₀ h₂) :
    0 < prosodicGainSS G H V y ∧
    fineWithinSS G H V y < coarseWithinSS G H V y ∧
    coarseBetweenSS G H V y < fineBetweenSS G H V y := by
  have hne : h₁ ≠ h₂ := fun h => hdist (by rw [h])
  have hc1 : (0 : ℝ) < ((V g₀ h₁).card : ℝ) := Nat.cast_pos.mpr (hV g₀ hg₀ h₁ hh₁).card_pos
  have hc2 : (0 : ℝ) < ((V g₀ h₂).card : ℝ) := Nat.cast_pos.mpr (hV g₀ hg₀ h₂ hh₂).card_pos
  have hmin_pos : 0 < min ((V g₀ h₁).card : ℝ) ((V g₀ h₂).card : ℝ) := lt_min hc1 hc2
  have hnorm_pos : 0 < ‖fineMean V y g₀ h₁ - fineMean V y g₀ h₂‖ :=
    norm_pos_iff.mpr (sub_ne_zero.mpr hdist)
  have hlb_pos :
      0 < min ((V g₀ h₁).card : ℝ) ((V g₀ h₂).card : ℝ) *
        ‖fineMean V y g₀ h₁ - fineMean V y g₀ h₂‖ ^ 2 / 2 := by positivity
  have hgain_pos : 0 < prosodicGainSS G H V y :=
    lt_of_lt_of_le hlb_pos
      (prosodic_refinement_gain_ge_weighted_pair_sq G H V y hg₀ hh₁ hh₂ hne)
  have hwin := prosodic_refinement_within_pythagorean G H V hV y
  have hbet := prosodic_refinement_between_pythagorean G H hH V hV y
  exact ⟨hgain_pos, by linarith, by linarith⟩

end ProsodicRefinementHierarchy

/-! ## 3. Chart-Switching Spectral-Jump Energy Obstruction -/

section ChartSwitchingObstruction

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Total discrete first-difference transition energy of a trajectory `x : ℕ → E` over the first
`N` transitions `0, 1, …, N - 1`: `∑_{t=0}^{N-1} ‖x(t + 1) - x(t)‖²`. -/
noncomputable def trajFirstDiffEnergy (x : ℕ → E) (N : ℕ) : ℝ :=
  ∑ t ∈ Finset.range N, ‖x (t + 1) - x t‖ ^ 2

omit [InnerProductSpace ℝ E] in
/-- Helper: telescoping sum of vector first differences along `Fin (M + 1) → E`. -/
private lemma vector_firstDiff_telescope {M : ℕ} (x : Fin (M + 1) → E) :
    ∑ i : Fin M, (x i.succ - x i.castSucc) = x (Fin.last M) - x 0 := by
  induction M with
  | zero => simp
  | succ m ih =>
    rw [Fin.sum_univ_castSucc]
    have hprev := ih (fun k => x k.castSucc)
    simp only [Fin.succ_castSucc] at hprev ⊢
    rw [hprev]
    have hcast0 : (0 : Fin (m + 1)).castSucc = 0 := rfl
    have hsucc_last : (Fin.last m).succ = Fin.last (m + 1) := rfl
    rw [hcast0, hsucc_last]
    abel

/-- **Hilbert-Space Seam-Jump First-Difference Energy Identity.**
For any `M > 0` and any vector path `x : Fin (M + 1) → E` from `a` to `b`:
  `∑_i ‖x_{i+1} - x_i‖² = ‖b - a‖² / M + ∑_i ‖(x_{i+1} - x_i) - (1 / M) • (b - a)‖²`. -/
theorem vector_seam_jump_energy_identity {M : ℕ} (hM : 0 < M)
    (x : Fin (M + 1) → E) {a b : E} (ha : x 0 = a) (hb : x (Fin.last M) = b) :
    ∑ i : Fin M, ‖x i.succ - x i.castSucc‖ ^ 2 =
      ‖b - a‖ ^ 2 / (M : ℝ) +
      ∑ i : Fin M, ‖(x i.succ - x i.castSucc) - (1 / (M : ℝ)) • (b - a)‖ ^ 2 := by
  haveI : Nonempty (Fin M) := ⟨⟨0, hM⟩⟩
  have hM_pos : (0 : ℝ) < (M : ℝ) := Nat.cast_pos.mpr hM
  have hM_ne : (M : ℝ) ≠ 0 := ne_of_gt hM_pos
  have hpyth := centered_pythagorean_sum (Finset.univ : Finset (Fin M)) Finset.univ_nonempty
    (fun i : Fin M => x i.succ - x i.castSucc) (0 : E)
  have htel : ∑ i : Fin M, (x i.succ - x i.castSucc) = b - a := by
    rw [vector_firstDiff_telescope, ha, hb]
  simp only [Finset.card_univ, Fintype.card_fin, sub_zero, htel] at hpyth
  rw [hpyth]
  congr 1
  rw [norm_smul, Real.norm_eq_abs, abs_of_pos (one_div_pos.mpr hM_pos), mul_pow, one_div_pow]
  field_simp [hM_ne]

/-- **Hilbert-Space Seam-Jump First-Difference Energy Lower Bound (`‖b - a‖² / M`).** -/
theorem vector_seam_jump_energy_lower_bound {M : ℕ} (hM : 0 < M)
    (x : Fin (M + 1) → E) {a b : E} (ha : x 0 = a) (hb : x (Fin.last M) = b) :
    ‖b - a‖ ^ 2 / (M : ℝ) ≤ ∑ i : Fin M, ‖x i.succ - x i.castSucc‖ ^ 2 := by
  rw [vector_seam_jump_energy_identity hM x ha hb]
  have hnn : 0 ≤ ∑ i : Fin M, ‖(x i.succ - x i.castSucc) - (1 / (M : ℝ)) • (b - a)‖ ^ 2 :=
    Finset.sum_nonneg fun i _ => sq_nonneg _
  linarith

/-- Helper: reindexing `Finset.Ico s (s + m)` to `Fin m` for any `f : ℕ → ℝ`. -/
private lemma sum_Ico_eq_sum_fin (s m : ℕ) (f : ℕ → ℝ) :
    ∑ t ∈ Finset.Ico s (s + m), f t = ∑ i : Fin m, f (s + i.val) := by
  rw [Fin.sum_univ_eq_sum_range (fun i => f (s + i))]
  refine Finset.sum_bij (fun t _ => t - s) ?_ ?_ ?_ ?_
  · intro t ht
    rw [Finset.mem_Ico] at ht
    rw [Finset.mem_range]
    omega
  · intro t₁ ht₁ t₂ ht₂ h
    rw [Finset.mem_Ico] at ht₁ ht₂
    omega
  · intro i hi
    rw [Finset.mem_range] at hi
    refine ⟨s + i, Finset.mem_Ico.mpr ⟨by omega, by omega⟩, by omega⟩
  · intro t ht
    rw [Finset.mem_Ico] at ht
    congr 1
    omega

/-- **Window-Level Spectral-Jump Energy Lower Bound on `[s, s + m)`.**
For any trajectory `x : ℕ → E`, window start `s`, and bridge length `0 < m`:
  `‖x (s + m) - x s‖² / m ≤ ∑_{t ∈ [s, s + m)} ‖x (t + 1) - x t‖²`. -/
theorem vector_window_jump_energy_lower_bound (x : ℕ → E) (s : ℕ) {m : ℕ} (hm : 0 < m) :
    ‖x (s + m) - x s‖ ^ 2 / (m : ℝ) ≤
      ∑ t ∈ Finset.Ico s (s + m), ‖x (t + 1) - x t‖ ^ 2 := by
  rw [sum_Ico_eq_sum_fin]
  let p : Fin (m + 1) → E := fun k => x (s + k.val)
  have h0 : p 0 = x s := by simp [p]
  have hlast : p (Fin.last m) = x (s + m) := by simp [p]
  have hlb := vector_seam_jump_energy_lower_bound hm p h0 hlast
  have hsum :
      ∑ i : Fin m, ‖p i.succ - p i.castSucc‖ ^ 2 =
        ∑ i : Fin m, ‖x (s + i.val + 1) - x (s + i.val)‖ ^ 2 := by
    refine Finset.sum_congr rfl fun i _ => ?_
    dsimp only [p]
    simp only [Fin.val_succ, Fin.val_castSucc, Nat.add_assoc]
  rwa [hsum] at hlb

/-- **Scalar Chart-Switching Energy Lower Bound (Reusing `seam_jump_firstDiff_energy_lower_bound`).**
Given a scalar trajectory `x : ℕ → ℝ` over `range N` with `K` pairwise disjoint switching windows
`[s k, s k + m k) ⊆ range N`, each bridged over `1 ≤ m k ≤ M` steps with jump magnitude
`δ ≤ |x (s k + m k) - x (s k)|` (`0 ≤ δ`):
  `(K : ℝ) * δ² / M ≤ ∑_{t ∈ range N} (x (t + 1) - x t)²`. -/
theorem scalar_chart_switch_energy_lower_bound
    (x : ℕ → ℝ) {N K M : ℕ} {δ : ℝ} (hM : 0 < M) (hδ : 0 ≤ δ)
    (s m : Fin K → ℕ)
    (hm_pos : ∀ k : Fin K, 0 < m k)
    (hm_le : ∀ k : Fin K, m k ≤ M)
    (hin : ∀ k : Fin K, s k + m k ≤ N)
    (hdisj : Pairwise fun k₁ k₂ : Fin K =>
      Disjoint (Finset.Ico (s k₁) (s k₁ + m k₁)) (Finset.Ico (s k₂) (s k₂ + m k₂)))
    (hjump : ∀ k : Fin K, δ ≤ |x (s k + m k) - x (s k)|) :
    (K : ℝ) * δ ^ 2 / (M : ℝ) ≤ ∑ t ∈ Finset.range N, (x (t + 1) - x t) ^ 2 := by
  have hM_pos : (0 : ℝ) < (M : ℝ) := Nat.cast_pos.mpr hM
  have hsub :
      (Finset.univ : Finset (Fin K)).biUnion (fun k => Finset.Ico (s k) (s k + m k)) ⊆
        Finset.range N := by
    intro t ht
    rw [Finset.mem_biUnion] at ht
    obtain ⟨k, _, htk⟩ := ht
    rw [Finset.mem_Ico] at htk
    rw [Finset.mem_range]
    have hk := hin k
    omega
  have hstep1 :
      ∑ k : Fin K, ∑ t ∈ Finset.Ico (s k) (s k + m k), (x (t + 1) - x t) ^ 2 ≤
        ∑ t ∈ Finset.range N, (x (t + 1) - x t) ^ 2 := by
    rw [← Finset.sum_biUnion (fun k₁ _ k₂ _ hne => hdisj hne)]
    exact Finset.sum_le_sum_of_subset_of_nonneg hsub fun t _ _ => sq_nonneg _
  have hper_win : ∀ k : Fin K,
      δ ^ 2 / (M : ℝ) ≤ ∑ t ∈ Finset.Ico (s k) (s k + m k), (x (t + 1) - x t) ^ 2 := by
    intro k
    rw [sum_Ico_eq_sum_fin]
    let p : Fin (m k + 1) → ℝ := fun i => x (s k + i.val)
    have h0 : p 0 = x (s k) := by simp [p]
    have hlast : p (Fin.last (m k)) = x (s k + m k) := by simp [p]
    have hlb := seam_jump_firstDiff_energy_lower_bound (hm_pos k) p h0 hlast
    have hsum_eq :
        ∑ i : Fin (m k), (p i.succ - p i.castSucc) ^ 2 =
          ∑ i : Fin (m k), (x (s k + i.val + 1) - x (s k + i.val)) ^ 2 := by
      refine Finset.sum_congr rfl fun i _ => ?_
      dsimp only [p]
      simp only [Fin.val_succ, Fin.val_castSucc, Nat.add_assoc]
    rw [hsum_eq] at hlb
    have hm_pos_r : (0 : ℝ) < (m k : ℝ) := Nat.cast_pos.mpr (hm_pos k)
    have hm_le_r : (m k : ℝ) ≤ (M : ℝ) := Nat.cast_le.mpr (hm_le k)
    have hsq_le : δ ^ 2 ≤ (x (s k + m k) - x (s k)) ^ 2 := by
      have h1 := sq_le_sq' (by linarith [hjump k, abs_nonneg (x (s k + m k) - x (s k))]) (hjump k)
      simpa [sq_abs] using h1
    have hdiv1 : δ ^ 2 / (M : ℝ) ≤ δ ^ 2 / (m k : ℝ) :=
      div_le_div_of_nonneg_left (sq_nonneg δ) hm_pos_r hm_le_r
    have hdiv2 : δ ^ 2 / (m k : ℝ) ≤ (x (s k + m k) - x (s k)) ^ 2 / (m k : ℝ) :=
      div_le_div_of_nonneg_right hsq_le (le_of_lt hm_pos_r)
    linarith
  have hsum_lb : (K : ℝ) * δ ^ 2 / (M : ℝ) ≤
      ∑ k : Fin K, ∑ t ∈ Finset.Ico (s k) (s k + m k), (x (t + 1) - x t) ^ 2 := by
    have hconst : ∑ _k : Fin K, (δ ^ 2 / (M : ℝ)) = (K : ℝ) * δ ^ 2 / (M : ℝ) := by
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      ring
    rw [← hconst]
    exact Finset.sum_le_sum fun k _ => hper_win k
  linarith

/-- **Chart-Switching Spectral-Jump Energy Obstruction in Any Real `InnerProductSpace ℝ E`.**
Any discrete spectral trajectory `x : ℕ → E` over `range N` that executes `K` disjoint chart
switches over windows `[s k, s k + m k) ⊆ range N`, each bridged across `1 ≤ m k ≤ M` frames with
minimum spectral jump norm `δ ≤ ‖x (s k + m k) - x (s k)‖` (`0 ≤ δ`), incurs total first-difference
transition energy at least `K * δ² / M`, scaling linearly with the number of chart switches `K`. -/
theorem chart_switching_spectral_jump_obstruction
    (x : ℕ → E) {N K M : ℕ} {δ : ℝ} (_hM : 0 < M) (hδ : 0 ≤ δ)
    (s m : Fin K → ℕ)
    (hm_pos : ∀ k : Fin K, 0 < m k)
    (hm_le : ∀ k : Fin K, m k ≤ M)
    (hin : ∀ k : Fin K, s k + m k ≤ N)
    (hdisj : Pairwise fun k₁ k₂ : Fin K =>
      Disjoint (Finset.Ico (s k₁) (s k₁ + m k₁)) (Finset.Ico (s k₂) (s k₂ + m k₂)))
    (hjump : ∀ k : Fin K, δ ≤ ‖x (s k + m k) - x (s k)‖) :
    (K : ℝ) * δ ^ 2 / (M : ℝ) ≤ trajFirstDiffEnergy x N := by
  unfold trajFirstDiffEnergy
  have hsub :
      (Finset.univ : Finset (Fin K)).biUnion (fun k => Finset.Ico (s k) (s k + m k)) ⊆
        Finset.range N := by
    intro t ht
    rw [Finset.mem_biUnion] at ht
    obtain ⟨k, _, htk⟩ := ht
    rw [Finset.mem_Ico] at htk
    rw [Finset.mem_range]
    have hk := hin k
    omega
  have hstep1 :
      ∑ k : Fin K, ∑ t ∈ Finset.Ico (s k) (s k + m k), ‖x (t + 1) - x t‖ ^ 2 ≤
        ∑ t ∈ Finset.range N, ‖x (t + 1) - x t‖ ^ 2 := by
    rw [← Finset.sum_biUnion (fun k₁ _ k₂ _ hne => hdisj hne)]
    exact Finset.sum_le_sum_of_subset_of_nonneg hsub fun t _ _ => sq_nonneg _
  have hper_win : ∀ k : Fin K,
      δ ^ 2 / (M : ℝ) ≤ ∑ t ∈ Finset.Ico (s k) (s k + m k), ‖x (t + 1) - x t‖ ^ 2 := by
    intro k
    have hlb := vector_window_jump_energy_lower_bound x (s k) (hm_pos k)
    have hm_pos_r : (0 : ℝ) < (m k : ℝ) := Nat.cast_pos.mpr (hm_pos k)
    have hm_le_r : (m k : ℝ) ≤ (M : ℝ) := Nat.cast_le.mpr (hm_le k)
    have hsq_le : δ ^ 2 ≤ ‖x (s k + m k) - x (s k)‖ ^ 2 :=
      pow_le_pow_left₀ hδ (hjump k) 2
    have hdiv1 : δ ^ 2 / (M : ℝ) ≤ δ ^ 2 / (m k : ℝ) :=
      div_le_div_of_nonneg_left (sq_nonneg δ) hm_pos_r hm_le_r
    have hdiv2 : δ ^ 2 / (m k : ℝ) ≤ ‖x (s k + m k) - x (s k)‖ ^ 2 / (m k : ℝ) :=
      div_le_div_of_nonneg_right hsq_le (le_of_lt hm_pos_r)
    linarith
  have hsum_lb : (K : ℝ) * δ ^ 2 / (M : ℝ) ≤
      ∑ k : Fin K, ∑ t ∈ Finset.Ico (s k) (s k + m k), ‖x (t + 1) - x t‖ ^ 2 := by
    have hconst : ∑ _k : Fin K, (δ ^ 2 / (M : ℝ)) = (K : ℝ) * δ ^ 2 / (M : ℝ) := by
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      ring
    rw [← hconst]
    exact Finset.sum_le_sum fun k _ => hper_win k
  linarith

/-- **Abrupt (`M = 1`) Chart-Switch `M`-Fold Energy Penalty.**
When `K` chart switches occur abruptly in a single step (`m k = 1`) at distinct frame indices
`s : Fin K → ℕ` (`s k < N`, `Function.Injective s`) with jump norm `δ ≤ ‖x (s k + 1) - x (s k)‖`:
1. `trajFirstDiffEnergy x N ≥ K * δ²`,
2. for any bridge length `M > 0`, this lower bound is exactly `M` times the `M`-step bridged bound
   `K * δ² = M * (K * δ² / M)`, and
3. when `0 < K`, `0 < δ`, and `1 < M`, the abrupt penalty is strictly larger than the `M`-step
   bridged lower bound. -/
theorem abrupt_chart_switch_M_fold_penalty
    (x : ℕ → E) {N K M : ℕ} {δ : ℝ} (hM : 0 < M) (hδ : 0 ≤ δ)
    (s : Fin K → ℕ) (hs_lt : ∀ k : Fin K, s k < N) (hs_inj : Function.Injective s)
    (hjump : ∀ k : Fin K, δ ≤ ‖x (s k + 1) - x (s k)‖) :
    (K : ℝ) * δ ^ 2 ≤ trajFirstDiffEnergy x N ∧
    (K : ℝ) * δ ^ 2 = (M : ℝ) * ((K : ℝ) * δ ^ 2 / (M : ℝ)) ∧
    ((0 < K ∧ 0 < δ ∧ 1 < M) → (K : ℝ) * δ ^ 2 / (M : ℝ) < (K : ℝ) * δ ^ 2) := by
  have hdisj : Pairwise fun k₁ k₂ : Fin K =>
      Disjoint (Finset.Ico (s k₁) (s k₁ + 1)) (Finset.Ico (s k₂) (s k₂ + 1)) := by
    intro k₁ k₂ hne
    rw [Finset.disjoint_left]
    intro t ht1 ht2
    rw [Finset.mem_Ico] at ht1 ht2
    have heq : s k₁ = s k₂ := by omega
    exact hne (hs_inj heq)
  have hlb := chart_switching_spectral_jump_obstruction x (N := N) (M := 1) (by omega) hδ
    s (fun _ => 1) (fun _ => by omega) (fun _ => le_rfl)
    (fun k => by have := hs_lt k; omega) hdisj hjump
  simp only [Nat.cast_one, div_one] at hlb
  have hM_ne : (M : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.pos_iff_ne_zero.mp hM)
  refine ⟨hlb, ?_, ?_⟩
  · field_simp [hM_ne]
  · rintro ⟨hKpos, hδpos, hMgt1⟩
    have hK_r : (0 : ℝ) < (K : ℝ) := Nat.cast_pos.mpr hKpos
    have hM_r : (1 : ℝ) < (M : ℝ) := by exact_mod_cast hMgt1
    have hnum_pos : 0 < (K : ℝ) * δ ^ 2 := mul_pos hK_r (sq_pos_of_pos hδpos)
    exact div_lt_self hnum_pos hM_r

omit [InnerProductSpace ℝ E] in
/-- **Zero Switching Penalty for an Unbroken (`K = 0`) Dynamical Trajectory.**
When `K = 0`, the chart-switching energy penalty vanishes identically (`0 * δ² / M = 0`), and a
stationary trajectory `x t = x₀` pays `trajFirstDiffEnergy = 0`; by contrast, any switching
trajectory with `K ≥ 1`, `δ > 0`, and `M ≥ 1` incurs strictly positive transition energy
`0 < K * δ² / M`. -/
theorem unbroken_trajectory_zero_switching_penalty (x₀ : E) (N M : ℕ) (δ : ℝ) :
    ((0 : ℕ) : ℝ) * δ ^ 2 / (M : ℝ) = 0 ∧
    trajFirstDiffEnergy (fun _ => x₀) N = 0 ∧
    (∀ {K : ℕ}, 0 < K → 0 < δ → 0 < M → 0 < (K : ℝ) * δ ^ 2 / (M : ℝ)) := by
  refine ⟨by simp, ?_, ?_⟩
  · unfold trajFirstDiffEnergy
    simp
  · intro K hK hδ hM
    have hK_r : (0 : ℝ) < (K : ℝ) := Nat.cast_pos.mpr hK
    have hM_r : (0 : ℝ) < (M : ℝ) := Nat.cast_pos.mpr hM
    exact div_pos (mul_pos hK_r (sq_pos_of_pos hδ)) hM_r

end ChartSwitchingObstruction

/-! ## Registered Foundation Nodes -/

section RegisteredNodes

def node_law_of_total_variance_ss : Foundation.Meta.NodeMeta :=
  { decl := ``law_of_total_variance_ss,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "HILBERT-SPACE FINITE-SAMPLE LAW OF TOTAL VARIANCE: totalSS = betweenSS + withinSS across any finite partition of nonempty cells",
    paper := "Acoustic Manifold Collapse Lean Formalization 2026-12-04" }

def node_condMean_variance_le_total : Foundation.Meta.NodeMeta :=
  { decl := ``condMean_variance_le_total,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CONDITIONAL-MEAN VARIANCE BOUND: betweenSS G U y ≤ totalSS G U y in any real InnerProductSpace",
    paper := "Acoustic Manifold Collapse Lean Formalization 2026-12-04" }

def node_withinSS_ge_half_pair_dist_sq : Foundation.Meta.NodeMeta :=
  { decl := ``withinSS_ge_half_pair_dist_sq,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "PAIRWISE WITHIN-CELL VARIANCE LOWER BOUND: any two distinct indices i ≠ j in cell g₀ force ‖y g₀ i - y g₀ j‖² / 2 ≤ withinSS",
    paper := "Acoustic Manifold Collapse Lean Formalization 2026-12-04" }

def node_condMean_strict_variance_collapse : Foundation.Meta.NodeMeta :=
  { decl := ``condMean_strict_variance_collapse,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: acoustic trajectories grouped by coarse phonetic conditioning bins X (e.g. 5-phoneme windows) containing distinct prosodic realizations"],
    title := "STRICT CONDITIONAL-MEAN VARIANCE COLLAPSE: any distinct pair y g₀ i ≠ y g₀ j inside a conditioning cell forces 0 < withinSS and betweenSS < totalSS",
    paper := "Acoustic Manifold Collapse Lean Formalization 2026-12-04" }

def node_condMean_unexplained_residual_pos : Foundation.Meta.NodeMeta :=
  { decl := ``condMean_unexplained_residual_pos,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: MSE conditional-mean acoustic predictor evaluated on coarse phonetic conditioning bins X"],
    title := "STRICTLY SUB-UNIT EXPLAINED VARIANCE RATIO: distinct intra-cell realizations force betweenSS / totalSS < 1 and 0 < withinSS / totalSS",
    paper := "Acoustic Manifold Collapse Lean Formalization 2026-12-04" }

def node_condMean_is_unique_cell_mse_minimizer : Foundation.Meta.NodeMeta :=
  { decl := ``condMean_is_unique_cell_mse_minimizer,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CELL-CONSTANT MSE OPTIMALITY OF CONDITIONAL MEAN: ∑ ‖y g i - c g‖² = withinSS + ∑ |U g| ‖cellMean - c g‖² ≥ withinSS",
    paper := "Acoustic Manifold Collapse Lean Formalization 2026-12-04" }

def node_prosodic_refinement_within_pythagorean : Foundation.Meta.NodeMeta :=
  { decl := ``prosodic_refinement_within_pythagorean,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: coarse phonetic cells X refined into prosodic sub-cells (X, Z) such as stress, boundary, speaking rate, and mode"],
    title := "PROSODIC REFINEMENT WITHIN-VARIANCE SPLIT: coarseWithinSS(X) = prosodicGainSS(Z|X) + fineWithinSS(X,Z)",
    paper := "Acoustic Manifold Collapse Lean Formalization 2026-12-04" }

def node_prosodic_refinement_between_pythagorean : Foundation.Meta.NodeMeta :=
  { decl := ``prosodic_refinement_between_pythagorean,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: coarse phonetic cells X refined into prosodic sub-cells (X, Z)"],
    title := "PROSODIC REFINEMENT EXPLAINED-VARIANCE SPLIT: fineBetweenSS(X,Z) = coarseBetweenSS(X) + prosodicGainSS(Z|X)",
    paper := "Acoustic Manifold Collapse Lean Formalization 2026-12-04" }

def node_hier_three_way_pythagorean : Foundation.Meta.NodeMeta :=
  { decl := ``hier_three_way_pythagorean,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "THREE-WAY HIERARCHICAL PYTHAGOREAN DECOMPOSITION: hierTotalSS = coarseBetweenSS + prosodicGainSS + fineWithinSS",
    paper := "Acoustic Manifold Collapse Lean Formalization 2026-12-04" }

def node_prosodic_refinement_strict_gain : Foundation.Meta.NodeMeta :=
  { decl := ``prosodic_refinement_strict_gain,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: distinct prosodic sub-cell acoustic means μ_{g,h1} ≠ μ_{g,h2} inside a coarse phoneme-window cell"],
    title := "STRICT PROSODIC-CONDITIONING VARIANCE GAIN: distinct sub-cell means force 0 < prosodicGainSS, fineWithinSS < coarseWithinSS, and coarseBetweenSS < fineBetweenSS",
    paper := "Acoustic Manifold Collapse Lean Formalization 2026-12-04" }

def node_vector_seam_jump_energy_identity : Foundation.Meta.NodeMeta :=
  { decl := ``vector_seam_jump_energy_identity,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "HILBERT-SPACE SEAM-JUMP ENERGY IDENTITY: ∑ ‖x_{i+1} - x_i‖² = ‖b - a‖² / M + ∑ ‖(x_{i+1} - x_i) - (1/M)•(b - a)‖²",
    paper := "Acoustic Manifold Collapse Lean Formalization 2026-12-04" }

def node_scalar_chart_switch_energy_lower_bound : Foundation.Meta.NodeMeta :=
  { decl := ``scalar_chart_switch_energy_lower_bound,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: scalar acoustic parameter trajectory undergoing K disjoint chart switches of jump ≥ δ bridged across ≤ M frames"],
    title := "SCALAR CHART-SWITCHING ENERGY OBSTRUCTION: K disjoint switches of jump ≥ δ over ≤ M steps incur ∑ (x_{t+1} - x_t)² ≥ K δ² / M",
    paper := "Acoustic Manifold Collapse Lean Formalization 2026-12-04" }

def node_chart_switching_spectral_jump_obstruction : Foundation.Meta.NodeMeta :=
  { decl := ``chart_switching_spectral_jump_obstruction,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: discrete spectral manifold trajectory executing K disjoint chart switches of norm jump ≥ δ bridged across ≤ M frames"],
    title := "CHART-SWITCHING SPECTRAL-JUMP OBSTRUCTION: K disjoint switches of spectral jump ≥ δ over ≤ M frames force trajFirstDiffEnergy ≥ K δ² / M",
    paper := "Acoustic Manifold Collapse Lean Formalization 2026-12-04" }

def node_abrupt_chart_switch_M_fold_penalty : Foundation.Meta.NodeMeta :=
  { decl := ``abrupt_chart_switch_M_fold_penalty,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: abrupt single-frame (M = 1) acoustic chart switches versus M-frame bridged transitions"],
    title := "ABRUPT CHART-SWITCH M-FOLD PENALTY: K abrupt single-step switches incur trajFirstDiffEnergy ≥ K δ² = M · (K δ² / M)",
    paper := "Acoustic Manifold Collapse Lean Formalization 2026-12-04" }

def node_unbroken_trajectory_zero_switching_penalty : Foundation.Meta.NodeMeta :=
  { decl := ``unbroken_trajectory_zero_switching_penalty,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: unbroken K = 0 continuous-dynamical acoustic trajectory versus K ≥ 1 chart-switching trajectory"],
    title := "UNBROKEN DYNAMICAL TRAJECTORY ZERO SWITCHING PENALTY: K = 0 incurs 0 switching penalty (0 energy at equilibrium) vs. strictly positive K δ² / M for K ≥ 1",
    paper := "Acoustic Manifold Collapse Lean Formalization 2026-12-04" }

end RegisteredNodes

end Foundation.Rung0.AcousticManifoldCollapse
