/-
Rung 0 (substrate) — HETEROSCEDASTIC FISHER D-OPTIMALITY & NOISE-TRAP LAW,
VERIFIER-FREE SELF-CONSISTENCY PURITY & DISAGREEMENT ENRICHMENT LAW,
UNSUPERVISED TRANSITION-GRAPH EQUIVARIANT FIBER LAW, AND
NOISY TRANSITION-MOMENT PROCRUSTES DENOISING LAW
(Wave 17-B formalization directly closing `EXP-NEXT-12`'s two empirical boundaries and generating
exact falsifiable predictions for `EXP-NEXT-13`; rooted onto `MotherPrimitive`, `SpineSU2`,
`BridgeLohe`, `CausalBurgSM`, `PlatonicProcrustes`, `ChiralStrategyAndGaugeComposition`, and
`TraceManifoldTransferAndAnchorGeometry`).

WHAT THIS MODULE PROVES (4 kernel-checked `NodeMeta` theorems; all `kind := .proven`,
`root := .rooted`; zero `sorry`, zero custom axioms):

1. **Heteroscedastic Precision-Weighted Fisher D-Optimality & Homoscedastic Noise-Trap Law
   (`heteroscedastic_fisher_dopt_and_noise_trap_law`, `.rooted` via `CausalBurgSM` →
   `SpineSU2.su2Flow` + `BridgeLohe.loheRHS`):**
   - **(a) Exact precision-weighted Sherman–Morrison determinant increment, strict precision
     monotonicity, and multi-step submodularity:**
     For every `A : Matrix (Fin D) (Fin D) ℝ` with `A.PosDef`, precision `0 < τ`, and `v : Fin D → ℝ`,
     `A + τ • v vᵀ` is `PosDef`, `weightedSMUpdate A⁻¹ τ v = (A + τ • v vᵀ)⁻¹` is `PosDef`,
     `det (A + τ • v vᵀ) = det A * (1 + τ * vᵀ A⁻¹ v)`,
     `log det (A + τ • v vᵀ) - log det A = weightedLogDetGain A τ v ≥ 0` (`> 0 ↔ v ≠ 0`),
     `weightedLogDetGain A τ₁ v < weightedLogDetGain A τ₂ v` strictly whenever `0 < τ₁ < τ₂` and
     `v ≠ 0`, and rank-1 update `A' = A + τ_j • v_j v_jᵀ` obeys strict submodular diminishing
     returns `weightedLogDetGain A' τ v ≤ weightedLogDetGain A τ v` (`<` iff `vᵀ A⁻¹ v_j ≠ 0`).
     For any finite candidate pool `x : Fin M → Fin D → ℝ` and `τ : Fin M → ℝ` (`∀ i, 0 < τ i`),
     both `fisherDesign S τ x = 1 + ∑ i ∈ S, τ i • x_i x_iᵀ` and `unweightedDesign S x` are
     `PosDef`, nested subsets `S₁ ⊆ S₂` obey diminishing marginal gain
     `weightedLogDetGain (fisherDesign S₂ τ x) (τ i) (x i) ≤ weightedLogDetGain (fisherDesign S₁ τ x) (τ i) (x i)`,
     and greedy precision-weighted selection exists whenever `0 < M`;
   - **(b) Homoscedastic Noise-Trap Theorem (Explaining `EXP-NEXT-12` `H6b` Refutation):**
     General exact characterization: given `A.PosDef`, candidates `x_noisy, x_clean` with precisions
     `0 < τ_noisy, 0 < τ_clean` and leverages `q_noisy, q_clean`, unweighted D-optimal ranks
     `x_noisy` strictly above `x_clean` iff `q_clean < q_noisy`, while true Fisher D-optimal ranks
     `x_clean` strictly above `x_noisy` iff `τ_noisy * q_noisy < τ_clean * q_clean`.
     Concrete `D = 2, M = 4, k = 2` finite witness (`noiseTrapX`, `noiseTrapTau`): high-spread noisy
     sector `{0, 1}` (`‖x‖ = 2, τ = 1/16`) vs clean sector `{2, 3}` (`‖x‖ = 1, τ = 1`). Over ALL
     2-element subsets `S : Finset (Fin 4)` (`S.card = 2`), unweighted D-optimal uniquely selects
     `S_unw = {0, 1}` (`det G = 25`), true Fisher D-optimal uniquely selects `S_prec = {2, 3}`
     (`det F = 4`), and `S_unw` achieves strictly lower true Fisher volume
     `log det F(S_unw; τ) = log (25 / 16) < log 4 = log det F(S_prec; τ)`;
   - **(c) Spine Rooting (`D = 4` `SpineSU2.su2Flow` + `BridgeLohe.loheRHS` + non-vacuous witness):**
     Post-query precision `P' = weightedSMUpdate A⁻¹ τ v = (A + τ • v vᵀ)⁻¹` feeds
     `CausalBurgSM.causal_burg_quat_flow_eq_loheRHS_add_burg` directly on `S³ ⊂ ℍ` (including the
     exact ridge-covariance formula `A = G + ε • 1 → G' = G + τ • v vᵀ`), with a concrete `D = 4`
     non-vacuous witness producing a strictly nonzero Burg `BridgeLohe.loheRHS` term.

2. **Verifier-Free Self-Consistency Purity Amplification & Disagreement Error-Enrichment Law
   (`verifier_free_self_consistency_purity_and_disagreement_law`, `.rooted` via
   `TraceManifoldTransferAndAnchorGeometry.competing_basin_shifted_goldilocks_escape`,
   `MotherPrimitive.motherEnergy`, and `BridgeLohe.loheRHS`):**
   For any discrete distribution `p : Fin K → ℝ` (`2 ≤ K`, `∀ k, 0 ≤ p k`, `∑ k, p k = 1`),
   target index `k_star` with `q = p k_star`, rival square-sum `E₂ = ∑_{e ≠ k*} p_e²`,
   and max rival `r = max_{e ≠ k*} p_e`:
   - **(a) Agreement decomposition, exact variance identity, & tight sandwich:**
     `A(p) = q² + E₂`, `E₂ - (1 - q)² / (K - 1) = ∑_{e ≠ k*} (p_e - (1 - q)/(K - 1))² ≥ 0`,
     and `q² + (1 - q)² / (K - 1) ≤ A(p) ≤ q² + r * (1 - q)`;
   - **(b) Quadratic Bayes purity amplification & systematic-bias converse:**
     Exact purity shift `q² / A(p) - q = q * (q * (1 - q) - E₂) / A(p)` (strict amplification iff
     `E₂ < q * (1 - q)` when `0 < q`). Whenever `r < q` and `q < 1`:
     `q < q² / A(p)` and strict odds amplification `q² / E₂ ≥ (q / r) * (q / (1 - q)) > q / (1 - q)`.
     Systematic-bias converse: whenever `0 < q` and some rival `e₀ ≠ k_star` has
     `q * (1 - q) < (p e₀)²` (in particular, concentrated error `p e₀ = 1 - q` with `0 < q < 1/2`),
     agreement strictly DEGRADES target accuracy (`q² / A(p) < q`), and if `e₀` strictly dominates
     every other mode, agreement strictly amplifies the error mode (`(p e₀)² / A(p) > p e₀`);
   - **(c) Disagreement error-enrichment law:**
     On disagreement pairs (`y₁ ≠ y₂`), both-draws-correct has probability `0`, at-least-one-wrong
     has conditional probability `1`, and conditional per-draw error probability
     `disagreeErrorRate p k_star = ((1 - q) - E₂) / (1 - A(p))` satisfies
     `disagreeErrorRate p k_star = 1 / 2 + ((1 - q)² - E₂) / (2 * (1 - A(p))) ≥ 1 / 2`,
     strictly exceeding raw error rate `1 - q` whenever `1 / 2 < q` (and more generally obeying the
     exact enrichment identity `disagreeErrorRate p k_star - (1 - q) = q * (q * (1 - q) - E₂) / (1 - A(p)) > 0`
     whenever `r < q < 1`);
   - **(d) Spine Rooting & concrete witnesses:**
     Roots agreement-filtered rival weight `w_agree = E₂ / q² < (1 - q) / q = w_raw` directly into
     `competing_basin_shifted_goldilocks_escape`, `MotherPrimitive.motherEnergy`, and
     `BridgeLohe.loheRHS`: strict margin improvement, strict lowering of the shifted-Goldilocks
     threshold `w_agree + c² < w_raw + c²`, rival-basin capture reversal whenever `w_agree < 1 < w_raw`,
     and exact `S³ ⊂ ℍ` `BridgeLohe.loheRHS` constrained-gradient flow; verified on 3 concrete
     rational witnesses (`K = 6, q = 3/5, p_e = 2/25`; `K = 3, q = 1/3, p_1 = 1/2, p_2 = 1/6`;
     `K = 6, q = 2/5, p_e = 3/25`).

3. **Unsupervised Transition-Graph Equivariant Fiber Transport & Holonomy Law
   (`unsupervised_transition_graph_equivariant_fiber_law`, `.rooted` via
   `MotherPrimitive.motherEnergy` and `SpineSU2.su2Energy`):**
   For orthogonal `P ∈ O(N)` and orthonormal-column `Z : Matrix (Fin N) (Fin d) ℝ` (`Zᵀ * Z = 1`)
   whose Gram matrix `G = Z * Zᵀ` is `P`-equivariant (`P * G * Pᵀ = G`), with `R := Zᵀ * P * Z`:
   - **(a)** Exact zero-error fiber transport `P * Z = Z * R` (via `frobSq (P * Z - Z * R) = 0`);
   - **(b)** Exact orthogonality `IsOrthogonal R` (`Rᵀ * R = 1 ∧ R * Rᵀ = 1`), `R_1 = 1`, `R_{Pᵀ} = R_Pᵀ`;
   - **(c)** Group homomorphism `R_{P_a * P_b} = R_{P_a} * R_{P_b}` and isometric non-Abelian
     commutator preservation `frobSq [R_a, R_b] = frobSq ((P_a * P_b - P_b * P_a) * Z)` and
     `frobNorm [R_a, R_b] = frobNorm ((P_a * P_b - P_b * P_a) * Z)`;
   - **(d)** General finite-group Cayley transition-graph left-equivariance: for any finite group `G`
     and generator subset `S : Finset G`, left-translation matrices `L_g` are orthogonal, form a
     homomorphism `L_{g * h} = L_g * L_h`, and satisfy `L_g * W_S * L_gᵀ = W_S` (and
     `L_g * (W_S + W_Sᵀ) * L_gᵀ = W_S + W_Sᵀ`), transferring via any `Fin N ≃ G` to `Matrix (Fin N) (Fin N) ℝ`;
   - **(e)** Universal `MotherPrimitive.motherEnergy` global optimality (`R` uniquely achieves `-d`
     over all `Q ∈ O(d)`), plus concrete non-Abelian `D_4` (`N = 8, d = 2`) Cayley-eigenspace
     witness (`W * Z = Z`, `Zᵀ * Z = 1`, `P_r * W * P_rᵀ = W`, `P_s * W * P_sᵀ = W`,
     `frobSq [R_r, R_s] = 8 > 0`, `MotherPrimitive` holonomy gap `-2` vs `+2`), AND exact `SU(2) ≅ S³`
     double-cover `SpineSU2` realization (`d4SpinUr, d4SpinUs` conjugating `(j, k)` by `R_r, R_s`
     with orthogonal holonomies and `SpineSU2.su2Energy = motherEnergy` gap `-2` vs `0`).

4. **Noisy Transition-Moment Orthogonal Procrustes Denoising & Polar-Factor Proximity Law
   (`noisy_transition_moment_procrustes_denoising_law`, `.rooted` via
   `MotherPrimitive.motherEnergy` and `BridgeLohe.loheRHS`):**
   For `R* ∈ O(d)`, arbitrary `E : Matrix (Fin d) (Fin d) ℝ`, `η : ℝ`, and
   `M_hat = (1 - η) • R* + η • E`:
   - **(a)** Exact Procrustes margin identity for ALL `Q ∈ O(d)`:
     `tr((R*)ᵀ * M_hat) - tr(Qᵀ * M_hat) = ((1 - η) / 2) * frobSq (Q - R*) + η * tr((R* - Q)ᵀ * E)`,
     mirrored identically in `MotherPrimitive.motherEnergy` on `procrustesBondCoupling`;
   - **(b1)** Continuous-`O(d)` unbiased / irrep-cancelled global uniqueness: whenever `E = c • R*`
     with `0 < (1 - η) + η * c` (in particular `E = 0` for all `η < 1`), `R*` is the UNIQUE global
     Procrustes maximizer (and unique `MotherPrimitive.motherEnergy` minimizer) over ALL of `O(d)`.
     Includes the finite-group irrep cancellation theorem: for any finite group `G` and matrix
     homomorphism `ρ : G → Matrix (Fin d) (Fin d) ℝ` with `∃ g₀, IsUnit (ρ g₀ - 1).det` (e.g.
     `ρ g₀ = -1`), the uniform average `(1 / |G|) • ∑ g, ρ g = 0` identically;
   - **(b2)** Adversarial rival-operator dominance & arbitrary-dimension polar-factor strict
     proximity: for ANY rival `E ∈ O(d)` with `E ≠ R*`:
     - Exact gap `tr((R*)ᵀ * M_hat) - tr(Eᵀ * M_hat) = ((1 - 2 * η) / 2) * frobSq (E - R*)`,
       strictly positive iff `η < 1 / 2` (break-even iff `η = 1 / 2`, strictly negative iff
       `1 / 2 < η`), mirrored identically in `MotherPrimitive.motherEnergy`;
     - For `0 ≤ η < 1 / 2`, constructive existence (via `PlatonicProcrustes.exists_real_svd`) and
       uniqueness of the global Procrustes polar factor `U ∈ O(d)` with `(Uᵀ * M_hat).PosDef`,
       quantitative strong-concavity margin `((1 - 2 * η) / 2) * frobSq (Q - U)`, and strict
       proximity `frobSq (U - R*) < frobSq (U - E)` (`frobNorm (U - R*) < frobNorm (U - E)`);
   - **(c)** Concrete `2 × 2` witness at `η = 1 / 3` (`R* = 1`, `E = quarterTurn2D`, exact polar
     factor `U = (1 / √5) • !![2, -1; 1, 2]`, `Uᵀ * M_hat = (√5 / 3) • 1`, exact distances
     `4 - 8 / √5 < 4 - 4 / √5`) AND `BridgeLohe.loheRHS` `S³ ⊂ ℍ` noisy-drive equilibrium rooting
     (`q_U = ‖h_hat‖⁻¹ • h_hat` satisfies `loheRHS q_U h_hat = 0` and `‖q_U - q*‖² < ‖q_U - q_E‖²`
     for all `0 ≤ η < 1 / 2`).

SCOPE (honest; do not round up):
- **External code boundary:** This module formalizes exact mathematical and geometric laws closing
  `EXP-NEXT-12` boundaries and predicting `EXP-NEXT-13` behavior. No formal equivalence between
  these Lean definitions and any external Python script or empirical dataset is claimed here.
- **Theorem 1 scope:** Models exact heteroscedastic Fisher information `F(S; τ)` with known positive
  precisions `τ i > 0`. Submodularity is proved for single-step rank-1 updates and arbitrary nested
  subsets `S₁ ⊆ S₂`; no `(1 - 1/e)` multi-step greedy approximation guarantee is claimed here.
- **Theorem 2 scope:** Exact discrete finite-support probability algebra over `Fin K` (`2 ≤ K`) for
  two i.i.d. draws from `p`. Rooting into `competing_basin_shifted_goldilocks_escape` and
  `BridgeLohe.loheRHS` analyzes the exact static competing-basin potential and constrained spherical
  gradient at `w_agree = E₂ / q²` vs `w_raw = (1 - q) / q` (no continuous-time ODE convergence proof).
- **Theorem 3 scope:** Exact finite-dimensional orthogonal/Gram/Cayley linear algebra. The `D_4`
  witness verifies an exact eigenspace `W * Z = Z` of the 8-node Cayley graph and its `Spin(3) ≅ SU(2)`
  double cover inside `SpineSU2`; no noisy spectral perturbation bound (Davis–Kahan) is claimed here.
- **Theorem 4 scope:** Exact finite-dimensional orthogonal Procrustes geometry via real SVD
  (`PlatonicProcrustes.exists_real_svd`), exact `MotherPrimitive.motherEnergy` duality, and static
  `S³ ⊂ ℍ` `BridgeLohe.loheRHS` equilibrium characterization.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.PlatonicProcrustes
import Foundation.Rung0_Substrate.CausalBurgShermanMorrison
import Foundation.Rung0_Substrate.MetricCompatibilityAndShrinkage
import Foundation.Rung0_Substrate.ChiralStrategyAndGaugeComposition
import Foundation.Rung0_Substrate.TraceManifoldTransferAndAnchorGeometry

namespace Foundation.Rung0.HeteroscedasticFisherAndUnsupervisedFiber

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.PlatonicProcrustes
open Foundation.Rung0.CausalBurgSM
open Foundation.Rung0.MetricCompatibilityAndShrinkage
open Foundation.Rung0.ChiralStrategyAndGaugeComposition
open Foundation.Rung0.TraceManifoldTransferAndAnchorGeometry
open Foundation.Rung0.SpectralLoheNystrom
open InnerProductSpace
open scoped BigOperators Matrix RealInnerProductSpace

local notation "ℍ" => Quaternion ℝ

/-! ============================================================================
    SHARED PRIVATE HELPERS (FROBENIUS, TRACE, ORTHOGONALITY, MOTHERPRIMITIVE)
    ============================================================================ -/

section SharedHelpers

private lemma frobSq_nonneg {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    0 ≤ frobSq X := by
  unfold frobSq
  exact Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _

private lemma frobNorm_nonneg {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    0 ≤ frobNorm X :=
  Real.sqrt_nonneg _

private lemma frobSq_eq_zero_iff {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    frobSq X = 0 ↔ X = 0 := by
  constructor
  · intro h
    ext i j
    have hrow : ∀ r ∈ (Finset.univ : Finset (Fin m)), 0 ≤ ∑ c : Fin n, (X r c) ^ 2 :=
      fun r _ => Finset.sum_nonneg fun c _ => sq_nonneg _
    have hri := (Finset.sum_eq_zero_iff_of_nonneg hrow).mp h i (Finset.mem_univ i)
    have hcij := (Finset.sum_eq_zero_iff_of_nonneg (fun c _ => sq_nonneg (X i c))).mp hri j
      (Finset.mem_univ j)
    exact sq_eq_zero_iff.mp hcij
  · intro h
    subst h
    simp [frobSq]

private lemma frobSq_pos_iff {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    0 < frobSq X ↔ X ≠ 0 := by
  constructor
  · intro hpos h0
    subst h0
    simp [frobSq] at hpos
  · intro hne
    rcases (frobSq_nonneg X).lt_or_eq with hlt | heq
    · exact hlt
    · exact absurd ((frobSq_eq_zero_iff X).mp heq.symm) hne

private lemma frobSq_transpose {m n : ℕ} (X : Matrix (Fin m) (Fin n) ℝ) :
    frobSq Xᵀ = frobSq X := by
  unfold frobSq
  rw [Finset.sum_comm]
  rfl

private lemma isOrthogonal_transpose {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ}
    (hQ : IsOrthogonal Q) : IsOrthogonal Qᵀ :=
  ⟨by simpa using hQ.2, by simpa using hQ.1⟩

private lemma isOrthogonal_mul {D : ℕ} {A B : Matrix (Fin D) (Fin D) ℝ}
    (hA : IsOrthogonal A) (hB : IsOrthogonal B) : IsOrthogonal (A * B) := by
  constructor
  · calc (A * B)ᵀ * (A * B)
        = Bᵀ * (Aᵀ * A) * B := by simp [Matrix.transpose_mul, Matrix.mul_assoc]
      _ = Bᵀ * 1 * B := by rw [hA.1]
      _ = Bᵀ * B := by simp
      _ = 1 := hB.1
  · calc (A * B) * (A * B)ᵀ
        = A * (B * Bᵀ) * Aᵀ := by simp [Matrix.transpose_mul, Matrix.mul_assoc]
      _ = A * 1 * Aᵀ := by rw [hB.2]
      _ = A * Aᵀ := by simp
      _ = 1 := hA.2

private lemma isOrthogonal_one {D : ℕ} : IsOrthogonal (1 : Matrix (Fin D) (Fin D) ℝ) :=
  ⟨by simp, by simp⟩

private lemma trace_one_fin {D : ℕ} :
    Matrix.trace (1 : Matrix (Fin D) (Fin D) ℝ) = (D : ℝ) := by
  simp [Matrix.trace, Matrix.diag_apply]

private lemma frobSq_sub_orthogonal {D : ℕ} {Q R : Matrix (Fin D) (Fin D) ℝ}
    (hQ : IsOrthogonal Q) (hR : IsOrthogonal R) :
    frobSq (Q - R) = 2 * ((D : ℝ) - Matrix.trace (Qᵀ * R)) := by
  rw [frobSq_eq_trace_transpose_mul]
  have hexp : (Q - R)ᵀ * (Q - R) = Qᵀ * Q - Qᵀ * R - Rᵀ * Q + Rᵀ * R := by
    simp only [Matrix.transpose_sub, Matrix.sub_mul, Matrix.mul_sub]
    abel
  rw [hexp, hQ.1, hR.1, Matrix.trace_add, Matrix.trace_sub, Matrix.trace_sub, trace_one_fin]
  have hsym : Matrix.trace (Rᵀ * Q) = Matrix.trace (Qᵀ * R) := by
    rw [← Matrix.trace_transpose (Rᵀ * Q), Matrix.transpose_mul, Matrix.transpose_transpose]
  rw [hsym]
  ring

private lemma motherEnergy_mat_eq_neg_trace {D : ℕ} (R M : Matrix (Fin D) (Fin D) ℝ) :
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := D) R)
        ![embedRectToComplex M, embedRectToComplex (1 : Matrix (Fin D) (Fin D) ℝ)]
      = -Matrix.trace (Rᵀ * M) := by
  have hm := (procrustes_gauge_transport_exact_optimality_and_noncommutativity.1
    (1 : Matrix (Fin D) (Fin D) ℝ) M).1 R
  simpa using hm.2

private lemma vecMulVec_self_posSemidef_local {D : ℕ} (v : Fin D → ℝ) :
    (Matrix.vecMulVec v v).PosSemidef := by
  have hHerm : (Matrix.vecMulVec v v).IsHermitian := by
    ext i j
    simp [Matrix.conjTranspose_apply, Matrix.vecMulVec_apply, mul_comm]
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hHerm ?_
  intro x
  have hquad : star x ⬝ᵥ (Matrix.vecMulVec v v *ᵥ x) = (dotProduct v x) ^ 2 := by
    simp only [star_trivial, dotProduct, Matrix.mulVec, Matrix.vecMulVec_apply]
    have hpt : ∀ i : Fin D, x i * ∑ j : Fin D, v i * v j * x j =
        (v i * x i) * ∑ j : Fin D, v j * x j := by
      intro i
      rw [Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => by ring
    simp_rw [hpt, ← Finset.sum_mul, sq]
  rw [hquad]
  exact sq_nonneg _

private lemma smul_vecMulVec_eq_sqrt {D : ℕ} {τ : ℝ} (hτ : 0 ≤ τ) (v : Fin D → ℝ) :
    τ • Matrix.vecMulVec v v = Matrix.vecMulVec (Real.sqrt τ • v) (Real.sqrt τ • v) := by
  ext i j
  simp only [Matrix.smul_apply, Matrix.vecMulVec_apply, Pi.smul_apply, smul_eq_mul]
  have hsq : Real.sqrt τ * Real.sqrt τ = τ := Real.mul_self_sqrt hτ
  calc τ * (v i * v j)
      = (Real.sqrt τ * Real.sqrt τ) * (v i * v j) := by rw [hsq]
    _ = Real.sqrt τ * v i * (Real.sqrt τ * v j) := by ring

private lemma dotProduct_sqrt_smul {D : ℕ} {τ : ℝ} (hτ : 0 ≤ τ)
    (M : Matrix (Fin D) (Fin D) ℝ) (v : Fin D → ℝ) :
    dotProduct (Real.sqrt τ • v) (M *ᵥ (Real.sqrt τ • v)) = τ * dotProduct v (M *ᵥ v) := by
  rw [Matrix.mulVec_smul, dotProduct_smul, smul_dotProduct, smul_eq_mul, smul_eq_mul, ← mul_assoc,
    Real.mul_self_sqrt hτ]

private lemma smul_vecMulVec_posSemidef {D : ℕ} {τ : ℝ} (hτ : 0 ≤ τ) (v : Fin D → ℝ) :
    (τ • Matrix.vecMulVec v v).PosSemidef := by
  rw [smul_vecMulVec_eq_sqrt hτ v]
  exact vecMulVec_self_posSemidef_local (Real.sqrt τ • v)

end SharedHelpers

/-! ============================================================================
    SECTION 1 — HETEROSCEDASTIC FISHER D-OPTIMALITY & NOISE-TRAP LAW
    ============================================================================ -/

section HeteroscedasticFisher

/-- Heteroscedastic precision-weighted Fisher design matrix
  `F(S; τ) = I + ∑ i ∈ S, τ_i • x_i x_iᵀ`. -/
def fisherDesign {M D : ℕ} (S : Finset (Fin M)) (τ : Fin M → ℝ) (x : Fin M → Fin D → ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  (1 : Matrix (Fin D) (Fin D) ℝ) + ∑ i ∈ S, τ i • Matrix.vecMulVec (x i) (x i)

/-- Homoscedastic (unweighted) design matrix `G(S) = I + ∑ i ∈ S, x_i x_iᵀ`. -/
def unweightedDesign {M D : ℕ} (S : Finset (Fin M)) (x : Fin M → Fin D → ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  (1 : Matrix (Fin D) (Fin D) ℝ) + ∑ i ∈ S, Matrix.vecMulVec (x i) (x i)

/-- Precision-weighted Sherman–Morrison rank-1 log-determinant increment
  `log(1 + τ * vᵀ A⁻¹ v)`. -/
noncomputable def weightedLogDetGain {D : ℕ}
    (A : Matrix (Fin D) (Fin D) ℝ) (τ : ℝ) (v : Fin D → ℝ) : ℝ :=
  Real.log (1 + τ * dotProduct v (A⁻¹ *ᵥ v))

/-- Precision-weighted Sherman–Morrison rank-1 precision inverse update:
  `P - (τ / (1 + τ * vᵀ P v)) • (P v)(P v)ᵀ`. -/
noncomputable def weightedSMUpdate {D : ℕ}
    (P : Matrix (Fin D) (Fin D) ℝ) (τ : ℝ) (v : Fin D → ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  P - (τ / (1 + τ * dotProduct v (P *ᵥ v))) •
    Matrix.vecMulVec (P *ᵥ v) (P *ᵥ v)

/-- Concrete `D = 2, M = 4` noise-trap candidate pool:
indices `0, 1` form a high-spread noisy sector (`‖x‖ = 2`), while indices `2, 3` form a
lower-spread clean sector (`‖x‖ = 1`). -/
def noiseTrapX : Fin 4 → Fin 2 → ℝ
  | ⟨0, _⟩ => ![2, 0]
  | ⟨1, _⟩ => ![0, 2]
  | ⟨2, _⟩ => ![1, 0]
  | ⟨3, _⟩ => ![0, 1]

/-- Precision weights for the `D = 2, M = 4` noise-trap witness:
noisy sector (`0, 1`) has precision `1 / 16`; clean sector (`2, 3`) has precision `1`. -/
noncomputable def noiseTrapTau : Fin 4 → ℝ
  | ⟨0, _⟩ => 1 / 16
  | ⟨1, _⟩ => 1 / 16
  | ⟨2, _⟩ => 1
  | ⟨3, _⟩ => 1

private lemma weightedSMUpdate_eq_smUpdate_sqrt {D : ℕ} {τ : ℝ} (hτ : 0 ≤ τ)
    (P : Matrix (Fin D) (Fin D) ℝ) (v : Fin D → ℝ) :
    weightedSMUpdate P τ v = smUpdate P (Real.sqrt τ • v) := by
  unfold weightedSMUpdate smUpdate
  rw [dotProduct_sqrt_smul hτ P v, Matrix.mulVec_smul]
  congr 1
  ext i j
  simp only [Matrix.smul_apply, Matrix.vecMulVec_apply, Pi.smul_apply, smul_eq_mul]
  have hsq : Real.sqrt τ * Real.sqrt τ = τ := Real.mul_self_sqrt hτ
  calc (τ / (1 + τ * dotProduct v (P *ᵥ v))) * ((P *ᵥ v) i * (P *ᵥ v) j)
      = (1 / (1 + τ * dotProduct v (P *ᵥ v))) *
          ((Real.sqrt τ * Real.sqrt τ) * ((P *ᵥ v) i * (P *ᵥ v) j)) := by
            rw [hsq]; ring
    _ = (1 / (1 + τ * dotProduct v (P *ᵥ v))) *
          (Real.sqrt τ * (P *ᵥ v) i * (Real.sqrt τ * (P *ᵥ v) j)) := by ring

private lemma sqrt_smul_ne_zero_iff {D : ℕ} {τ : ℝ} (hτ : 0 < τ) (v : Fin D → ℝ) :
    Real.sqrt τ • v ≠ 0 ↔ v ≠ 0 := by
  have hs : Real.sqrt τ ≠ 0 := (Real.sqrt_pos.mpr hτ).ne'
  simp [hs]

private lemma weighted_rankOne_basic {D : ℕ} {A : Matrix (Fin D) (Fin D) ℝ} (hA : A.PosDef)
    {τ : ℝ} (hτ : 0 < τ) (v : Fin D → ℝ) :
    (A + τ • Matrix.vecMulVec v v).PosDef ∧
    weightedSMUpdate A⁻¹ τ v = (A + τ • Matrix.vecMulVec v v)⁻¹ ∧
    (weightedSMUpdate A⁻¹ τ v).PosDef ∧
    (A + τ • Matrix.vecMulVec v v).det = A.det * (1 + τ * dotProduct v (A⁻¹ *ᵥ v)) ∧
    Real.log (A + τ • Matrix.vecMulVec v v).det - Real.log A.det = weightedLogDetGain A τ v ∧
    0 ≤ weightedLogDetGain A τ v ∧
    (0 < weightedLogDetGain A τ v ↔ v ≠ 0) := by
  set z : Fin D → ℝ := Real.sqrt τ • v
  have hτ0 : 0 ≤ τ := le_of_lt hτ
  have hmat : A + τ • Matrix.vecMulVec v v = A + Matrix.vecMulVec z z := by
    rw [smul_vecMulVec_eq_sqrt hτ0 v]
  have hq : dotProduct z (A⁻¹ *ᵥ z) = τ * dotProduct v (A⁻¹ *ᵥ v) :=
    dotProduct_sqrt_smul hτ0 A⁻¹ v
  have hpd : (A + τ • Matrix.vecMulVec v v).PosDef := by
    rw [hmat]; exact rankOneUpdate_posDef hA z
  have hinv_sm := shermanMorrison_rankOne_inv hA z
  have hinv : weightedSMUpdate A⁻¹ τ v = (A + τ • Matrix.vecMulVec v v)⁻¹ := by
    rw [weightedSMUpdate_eq_smUpdate_sqrt hτ0, hmat]
    exact hinv_sm.2.2.1.symm
  have hinv_pd : (weightedSMUpdate A⁻¹ τ v).PosDef := by
    rw [hinv]; exact hpd.inv
  have hdet : (A + τ • Matrix.vecMulVec v v).det = A.det * (1 + τ * dotProduct v (A⁻¹ *ᵥ v)) := by
    rw [hmat, ← hq]; exact matrix_determinant_lemma_rankOne hA z
  have hsm := shermanMorrison_denom_ge_one hA z
  have hden_ge : 1 ≤ 1 + τ * dotProduct v (A⁻¹ *ᵥ v) := by rw [← hq]; exact hsm.1
  have hden_pos : 0 < 1 + τ * dotProduct v (A⁻¹ *ᵥ v) := by rw [← hq]; exact hsm.2.1
  have hAdet_pos : 0 < A.det := hA.det_pos
  have hlog : Real.log (A + τ • Matrix.vecMulVec v v).det - Real.log A.det
      = weightedLogDetGain A τ v := by
    unfold weightedLogDetGain
    rw [hdet, Real.log_mul hAdet_pos.ne' hden_pos.ne']
    ring
  have hnn : 0 ≤ weightedLogDetGain A τ v := Real.log_nonneg hden_ge
  have hpos_iff : 0 < weightedLogDetGain A τ v ↔ v ≠ 0 := by
    unfold weightedLogDetGain
    rw [Real.log_pos_iff (le_of_lt hden_pos), ← hq]
    constructor
    · intro hlt hv0
      subst hv0
      simp [z] at hlt
    · intro hne
      exact hsm.2.2 ((sqrt_smul_ne_zero_iff hτ v).mpr hne)
  exact ⟨hpd, hinv, hinv_pd, hdet, hlog, hnn, hpos_iff⟩

private lemma weighted_logDetGain_submod_step {D : ℕ} {A : Matrix (Fin D) (Fin D) ℝ}
    (hA : A.PosDef) {τ τ_j : ℝ} (hτ : 0 < τ) (hτj : 0 < τ_j) (v v_j : Fin D → ℝ) :
    let A' := A + τ_j • Matrix.vecMulVec v_j v_j
    weightedLogDetGain A' τ v ≤ weightedLogDetGain A τ v ∧
    (weightedLogDetGain A' τ v < weightedLogDetGain A τ v ↔ dotProduct v (A⁻¹ *ᵥ v_j) ≠ 0) := by
  dsimp only
  set z_j : Fin D → ℝ := Real.sqrt τ_j • v_j
  have hτj0 : 0 ≤ τ_j := le_of_lt hτj
  have hA'_eq : A + τ_j • Matrix.vecMulVec v_j v_j = A + Matrix.vecMulVec z_j z_j := by
    rw [smul_vecMulVec_eq_sqrt hτj0 v_j]
  have hinv := (shermanMorrison_rankOne_inv hA z_j).2.2.1
  have hloew := shermanMorrison_loewner_contraction hA z_j v
  have hden_pos : 0 < 1 + dotProduct z_j (A⁻¹ *ᵥ z_j) :=
    (shermanMorrison_denom_ge_one hA z_j).2.1
  have hq'_eq :
      dotProduct v ((A + τ_j • Matrix.vecMulVec v_j v_j)⁻¹ *ᵥ v)
        = dotProduct v (A⁻¹ *ᵥ v)
          - (dotProduct v (A⁻¹ *ᵥ z_j)) ^ 2 / (1 + dotProduct z_j (A⁻¹ *ᵥ z_j)) := by
    rw [hA'_eq, hinv]
    exact hloew.1
  have hq'_nn : 0 ≤ dotProduct v ((A + τ_j • Matrix.vecMulVec v_j v_j)⁻¹ *ᵥ v) := by
    rw [hA'_eq, hinv]; exact hloew.2.1
  have hq'_le : dotProduct v ((A + τ_j • Matrix.vecMulVec v_j v_j)⁻¹ *ᵥ v)
      ≤ dotProduct v (A⁻¹ *ᵥ v) := by
    rw [hA'_eq, hinv]; exact hloew.2.2
  have h1p'_pos : 0 < 1 + τ * dotProduct v ((A + τ_j • Matrix.vecMulVec v_j v_j)⁻¹ *ᵥ v) := by
    nlinarith
  have h1p_pos : 0 < 1 + τ * dotProduct v (A⁻¹ *ᵥ v) := by
    nlinarith
  refine ⟨Real.log_le_log h1p'_pos (by nlinarith), ?_⟩
  unfold weightedLogDetGain
  rw [Real.log_lt_log_iff h1p'_pos h1p_pos, hq'_eq]
  have hcross : dotProduct v (A⁻¹ *ᵥ z_j) = Real.sqrt τ_j * dotProduct v (A⁻¹ *ᵥ v_j) := by
    simp only [z_j, Matrix.mulVec_smul, dotProduct_smul, smul_eq_mul]
  have hs_ne : Real.sqrt τ_j ≠ 0 := (Real.sqrt_pos.mpr hτj).ne'
  constructor
  · intro hlt hzero
    rw [hcross, hzero, mul_zero] at hlt
    simp at hlt
  · intro hne
    have hcz : dotProduct v (A⁻¹ *ᵥ z_j) ≠ 0 := by
      rw [hcross]; exact mul_ne_zero hs_ne hne
    have hdrop_pos : 0 < (dotProduct v (A⁻¹ *ᵥ z_j)) ^ 2 / (1 + dotProduct z_j (A⁻¹ *ᵥ z_j)) :=
      div_pos (sq_pos_of_ne_zero hcz) hden_pos
    nlinarith

private lemma fisherDesign_posDef {M D : ℕ} (S : Finset (Fin M)) (τ : Fin M → ℝ)
    (x : Fin M → Fin D → ℝ) (hτ : ∀ i, 0 < τ i) :
    (fisherDesign S τ x).PosDef := by
  classical
  induction S using Finset.induction_on with
  | empty =>
    simp only [fisherDesign, Finset.sum_empty, add_zero]
    exact Matrix.PosDef.one
  | @insert a s ha ih =>
    have heq : fisherDesign (insert a s) τ x
        = fisherDesign s τ x + τ a • Matrix.vecMulVec (x a) (x a) := by
      unfold fisherDesign
      rw [Finset.sum_insert ha]
      abel
    rw [heq]
    exact (weighted_rankOne_basic ih (hτ a) (x a)).1

private lemma fisherDesign_subset_submod {M D : ℕ} {S₁ S₂ : Finset (Fin M)} (hsub : S₁ ⊆ S₂)
    (τ : Fin M → ℝ) (x : Fin M → Fin D → ℝ) (hτ : ∀ i, 0 < τ i) (i : Fin M) :
    weightedLogDetGain (fisherDesign S₂ τ x) (τ i) (x i)
      ≤ weightedLogDetGain (fisherDesign S₁ τ x) (τ i) (x i) := by
  classical
  have hdiff : ∀ T : Finset (Fin M), Disjoint S₁ T →
      weightedLogDetGain (fisherDesign (S₁ ∪ T) τ x) (τ i) (x i)
        ≤ weightedLogDetGain (fisherDesign S₁ τ x) (τ i) (x i) := by
    intro T
    induction T using Finset.induction_on with
    | empty =>
      intro _
      simp
    | @insert a t hat ih =>
      intro hdisj
      have hdisj_t : Disjoint S₁ t :=
        Finset.disjoint_of_subset_right (Finset.subset_insert a t) hdisj
      have ha_not_S1 : a ∉ S₁ :=
        Finset.disjoint_right.mp hdisj (Finset.mem_insert_self a t)
      have ha_not_union : a ∉ S₁ ∪ t := by
        simp [ha_not_S1, hat]
      have hunion : S₁ ∪ insert a t = insert a (S₁ ∪ t) := by
        ext k; simp
      have hstep_mat : fisherDesign (S₁ ∪ insert a t) τ x
          = fisherDesign (S₁ ∪ t) τ x + τ a • Matrix.vecMulVec (x a) (x a) := by
        rw [hunion]
        unfold fisherDesign
        rw [Finset.sum_insert ha_not_union]
        abel
      have hpd := fisherDesign_posDef (S₁ ∪ t) τ x hτ
      have h1 := (weighted_logDetGain_submod_step hpd (hτ i) (hτ a) (x i) (x a)).1
      rw [← hstep_mat] at h1
      exact le_trans h1 (ih hdisj_t)
  have hEq : S₁ ∪ (S₂ \ S₁) = S₂ := Finset.union_sdiff_of_subset hsub
  rw [← hEq]
  exact hdiff (S₂ \ S₁) Finset.disjoint_sdiff

private lemma unweightedDesign_eq_fisherDesign_one {M D : ℕ}
    (S : Finset (Fin M)) (x : Fin M → Fin D → ℝ) :
    unweightedDesign S x = fisherDesign S (fun _ => 1) x := by
  simp [unweightedDesign, fisherDesign]

private lemma noiseTrap_det_unw (S : Finset (Fin 4)) (hcard : S.card = 2) :
    (unweightedDesign S noiseTrapX).det ≤ 25 ∧
    (S ≠ ({0, 1} : Finset (Fin 4)) → (unweightedDesign S noiseTrapX).det < 25) ∧
    (fisherDesign S noiseTrapTau noiseTrapX).det ≤ 4 ∧
    (S ≠ ({2, 3} : Finset (Fin 4)) → (fisherDesign S noiseTrapTau noiseTrapX).det < 4) := by
  have hmem : S ∈ (Finset.univ : Finset (Fin 4)).powersetCard 2 := by
    rw [Finset.mem_powersetCard]
    exact ⟨Finset.subset_univ S, hcard⟩
  have hcases :
      S = {0, 1} ∨ S = {0, 2} ∨ S = {0, 3} ∨ S = {1, 2} ∨ S = {1, 3} ∨ S = {2, 3} := by
    revert S hmem
    decide
  rcases hcases with rfl | rfl | rfl | rfl | rfl | rfl <;>
    refine ⟨?_, ?_, ?_, ?_⟩
  · -- {0, 1}
    have h1 : (unweightedDesign ({0, 1} : Finset (Fin 4)) noiseTrapX).det = 25 := by
      simp [unweightedDesign, noiseTrapX, Matrix.det_fin_two]; norm_num
    linarith
  · intro hne; exact absurd rfl hne
  · have h2 : (fisherDesign ({0, 1} : Finset (Fin 4)) noiseTrapTau noiseTrapX).det = 25 / 16 := by
      simp [fisherDesign, noiseTrapTau, noiseTrapX, Matrix.det_fin_two]
      norm_num
    linarith
  · intro _
    have h2 : (fisherDesign ({0, 1} : Finset (Fin 4)) noiseTrapTau noiseTrapX).det = 25 / 16 := by
      simp [fisherDesign, noiseTrapTau, noiseTrapX, Matrix.det_fin_two]
      norm_num
    linarith
  · -- {0, 2}
    have h1 : (unweightedDesign ({0, 2} : Finset (Fin 4)) noiseTrapX).det = 6 := by
      simp [unweightedDesign, noiseTrapX, Matrix.det_fin_two]; norm_num
    linarith
  · intro _
    have h1 : (unweightedDesign ({0, 2} : Finset (Fin 4)) noiseTrapX).det = 6 := by
      simp [unweightedDesign, noiseTrapX, Matrix.det_fin_two]; norm_num
    linarith
  · have h2 : (fisherDesign ({0, 2} : Finset (Fin 4)) noiseTrapTau noiseTrapX).det = 9 / 4 := by
      simp [fisherDesign, noiseTrapTau, noiseTrapX, Matrix.det_fin_two]
      norm_num
    linarith
  · intro _
    have h2 : (fisherDesign ({0, 2} : Finset (Fin 4)) noiseTrapTau noiseTrapX).det = 9 / 4 := by
      simp [fisherDesign, noiseTrapTau, noiseTrapX, Matrix.det_fin_two]
      norm_num
    linarith
  · -- {0, 3}
    have h1 : (unweightedDesign ({0, 3} : Finset (Fin 4)) noiseTrapX).det = 10 := by
      simp [unweightedDesign, noiseTrapX, Matrix.det_fin_two]; norm_num
    linarith
  · intro _
    have h1 : (unweightedDesign ({0, 3} : Finset (Fin 4)) noiseTrapX).det = 10 := by
      simp [unweightedDesign, noiseTrapX, Matrix.det_fin_two]; norm_num
    linarith
  · have h2 : (fisherDesign ({0, 3} : Finset (Fin 4)) noiseTrapTau noiseTrapX).det = 5 / 2 := by
      simp [fisherDesign, noiseTrapTau, noiseTrapX, Matrix.det_fin_two]
      norm_num
    linarith
  · intro _
    have h2 : (fisherDesign ({0, 3} : Finset (Fin 4)) noiseTrapTau noiseTrapX).det = 5 / 2 := by
      simp [fisherDesign, noiseTrapTau, noiseTrapX, Matrix.det_fin_two]
      norm_num
    linarith
  · -- {1, 2}
    have h1 : (unweightedDesign ({1, 2} : Finset (Fin 4)) noiseTrapX).det = 10 := by
      simp [unweightedDesign, noiseTrapX, Matrix.det_fin_two]; norm_num
    linarith
  · intro _
    have h1 : (unweightedDesign ({1, 2} : Finset (Fin 4)) noiseTrapX).det = 10 := by
      simp [unweightedDesign, noiseTrapX, Matrix.det_fin_two]; norm_num
    linarith
  · have h2 : (fisherDesign ({1, 2} : Finset (Fin 4)) noiseTrapTau noiseTrapX).det = 5 / 2 := by
      simp [fisherDesign, noiseTrapTau, noiseTrapX, Matrix.det_fin_two]
      norm_num
    linarith
  · intro _
    have h2 : (fisherDesign ({1, 2} : Finset (Fin 4)) noiseTrapTau noiseTrapX).det = 5 / 2 := by
      simp [fisherDesign, noiseTrapTau, noiseTrapX, Matrix.det_fin_two]
      norm_num
    linarith
  · -- {1, 3}
    have h1 : (unweightedDesign ({1, 3} : Finset (Fin 4)) noiseTrapX).det = 6 := by
      simp [unweightedDesign, noiseTrapX, Matrix.det_fin_two]; norm_num
    linarith
  · intro _
    have h1 : (unweightedDesign ({1, 3} : Finset (Fin 4)) noiseTrapX).det = 6 := by
      simp [unweightedDesign, noiseTrapX, Matrix.det_fin_two]; norm_num
    linarith
  · have h2 : (fisherDesign ({1, 3} : Finset (Fin 4)) noiseTrapTau noiseTrapX).det = 9 / 4 := by
      simp [fisherDesign, noiseTrapTau, noiseTrapX, Matrix.det_fin_two]
      norm_num
    linarith
  · intro _
    have h2 : (fisherDesign ({1, 3} : Finset (Fin 4)) noiseTrapTau noiseTrapX).det = 9 / 4 := by
      simp [fisherDesign, noiseTrapTau, noiseTrapX, Matrix.det_fin_two]
      norm_num
    linarith
  · -- {2, 3}
    have h1 : (unweightedDesign ({2, 3} : Finset (Fin 4)) noiseTrapX).det = 4 := by
      simp [unweightedDesign, noiseTrapX, Matrix.det_fin_two]; norm_num
    linarith
  · intro _
    have h1 : (unweightedDesign ({2, 3} : Finset (Fin 4)) noiseTrapX).det = 4 := by
      simp [unweightedDesign, noiseTrapX, Matrix.det_fin_two]; norm_num
    linarith
  · have h2 : (fisherDesign ({2, 3} : Finset (Fin 4)) noiseTrapTau noiseTrapX).det = 4 := by
      simp [fisherDesign, noiseTrapTau, noiseTrapX, Matrix.det_fin_two]
      norm_num
    linarith
  · intro hne; exact absurd rfl hne

/-- **THEOREM 1 (HETEROSCEDASTIC PRECISION-WEIGHTED FISHER D-OPTIMALITY & NOISE-TRAP LAW;
`SpineSU2` & `BridgeLohe` SPINE ROOTED).**
Formalizes the heteroscedastic Fisher matrix `F(S; τ) = I + ∑_{i ∈ S} τ_i x_i x_iᵀ` against
unweighted homoscedastic design `G(S) = I + ∑_{i ∈ S} x_i x_iᵀ`, proving:
- **(a)** exact precision-weighted Sherman–Morrison inverse, determinant increment, strict
  monotonicity in precision `τ > 0` (`v ≠ 0`), rank-1 strict submodularity, and finite-subset
  submodularity (`S₁ ⊆ S₂`);
- **(b)** general homoscedastic noise-trap criterion AND a concrete `D = 2, M = 4, k = 2` witness
  proving over all 2-element subsets that unweighted D-optimal uniquely selects the noisy sector
  `{0, 1}` while achieving strictly lower true Fisher volume (`log(25/16) < log 4`) than
  precision-weighted Fisher D-optimal (`{2, 3}`);
- **(c)** `D = 4` post-query precision Spine rooting into
  `CausalBurgSM.causal_burg_quat_flow_eq_loheRHS_add_burg` (`SpineSU2.su2Flow` +
  `BridgeLohe.loheRHS`) with a non-vacuous concrete `D = 4` witness. -/
theorem heteroscedastic_fisher_dopt_and_noise_trap_law :
    -- (a1) Precision-weighted Sherman-Morrison increment, precision monotonicity & rank-1 submodularity
    (∀ {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ), A.PosDef →
      (∀ (τ : ℝ), 0 < τ → ∀ (v : Fin D → ℝ),
        (A + τ • Matrix.vecMulVec v v).PosDef ∧
        weightedSMUpdate A⁻¹ τ v = (A + τ • Matrix.vecMulVec v v)⁻¹ ∧
        (weightedSMUpdate A⁻¹ τ v).PosDef ∧
        (A + τ • Matrix.vecMulVec v v).det = A.det * (1 + τ * dotProduct v (A⁻¹ *ᵥ v)) ∧
        Real.log (A + τ • Matrix.vecMulVec v v).det - Real.log A.det
          = weightedLogDetGain A τ v ∧
        0 ≤ weightedLogDetGain A τ v ∧
        (0 < weightedLogDetGain A τ v ↔ v ≠ 0)) ∧
      (∀ (τ₁ τ₂ : ℝ), 0 < τ₁ → τ₁ < τ₂ → ∀ (v : Fin D → ℝ),
        weightedLogDetGain A τ₁ v ≤ weightedLogDetGain A τ₂ v ∧
        (weightedLogDetGain A τ₁ v < weightedLogDetGain A τ₂ v ↔ v ≠ 0)) ∧
      (∀ (τ τ_j : ℝ), 0 < τ → 0 < τ_j → ∀ (v v_j : Fin D → ℝ),
        let A' := A + τ_j • Matrix.vecMulVec v_j v_j
        weightedLogDetGain A' τ v ≤ weightedLogDetGain A τ v ∧
        (weightedLogDetGain A' τ v < weightedLogDetGain A τ v
          ↔ dotProduct v (A⁻¹ *ᵥ v_j) ≠ 0))) ∧
    -- (a2) Finite-pool Fisher design PosDef, nested-subset submodularity, & greedy selection
    (∀ {M D : ℕ} (τ : Fin M → ℝ) (x : Fin M → Fin D → ℝ), (∀ i, 0 < τ i) →
      (∀ S : Finset (Fin M), (fisherDesign S τ x).PosDef ∧ (unweightedDesign S x).PosDef) ∧
      (∀ S₁ S₂ : Finset (Fin M), S₁ ⊆ S₂ → ∀ i : Fin M,
        weightedLogDetGain (fisherDesign S₂ τ x) (τ i) (x i)
          ≤ weightedLogDetGain (fisherDesign S₁ τ x) (τ i) (x i)) ∧
      (0 < M → ∀ A : Matrix (Fin D) (Fin D) ℝ, A.PosDef →
        ∃ i_star : Fin M, ∀ i : Fin M,
          weightedLogDetGain A (τ i) (x i) ≤ weightedLogDetGain A (τ i_star) (x i_star))) ∧
    -- (b1) General Homoscedastic Noise-Trap characterization
    (∀ {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ), A.PosDef →
      ∀ (x_noisy x_clean : Fin D → ℝ) (τ_noisy τ_clean : ℝ),
        0 < τ_noisy → 0 < τ_clean →
        let q_noisy := dotProduct x_noisy (A⁻¹ *ᵥ x_noisy)
        let q_clean := dotProduct x_clean (A⁻¹ *ᵥ x_clean)
        (weightedLogDetGain A 1 x_clean < weightedLogDetGain A 1 x_noisy ↔ q_clean < q_noisy) ∧
        (weightedLogDetGain A τ_noisy x_noisy < weightedLogDetGain A τ_clean x_clean
          ↔ τ_noisy * q_noisy < τ_clean * q_clean) ∧
        (q_clean < q_noisy → τ_noisy * q_noisy < τ_clean * q_clean →
          Real.log (A + Matrix.vecMulVec x_clean x_clean).det
            < Real.log (A + Matrix.vecMulVec x_noisy x_noisy).det ∧
          Real.log (A + τ_noisy • Matrix.vecMulVec x_noisy x_noisy).det
            < Real.log (A + τ_clean • Matrix.vecMulVec x_clean x_clean).det)) ∧
    -- (b2) Concrete D = 2, M = 4, k = 2 Homoscedastic Noise-Trap witness
    (let S_unw : Finset (Fin 4) := {0, 1}
     let S_prec : Finset (Fin 4) := {2, 3}
     (∀ i : Fin 4, 0 < noiseTrapTau i) ∧
     S_unw.card = 2 ∧ S_prec.card = 2 ∧
     (unweightedDesign S_unw noiseTrapX).det = 25 ∧
     (unweightedDesign S_prec noiseTrapX).det = 4 ∧
     (fisherDesign S_unw noiseTrapTau noiseTrapX).det = 25 / 16 ∧
     (fisherDesign S_prec noiseTrapTau noiseTrapX).det = 4 ∧
     (∀ S : Finset (Fin 4), S.card = 2 → S ≠ S_unw →
       Real.log (unweightedDesign S noiseTrapX).det
         < Real.log (unweightedDesign S_unw noiseTrapX).det) ∧
     (∀ S : Finset (Fin 4), S.card = 2 → S ≠ S_prec →
       Real.log (fisherDesign S noiseTrapTau noiseTrapX).det
         < Real.log (fisherDesign S_prec noiseTrapTau noiseTrapX).det) ∧
     Real.log (fisherDesign S_unw noiseTrapTau noiseTrapX).det
       < Real.log (fisherDesign S_prec noiseTrapTau noiseTrapX).det) ∧
    -- (c1) D = 4 post-query precision Spine rooting onto SpineSU2.su2Flow + BridgeLohe.loheRHS
    (∀ (A : Matrix (Fin 4) (Fin 4) ℝ), A.PosDef →
      ∀ (τ : ℝ), 0 < τ → ∀ (v : Fin 4 → ℝ),
        let A' := A + τ • Matrix.vecMulVec v v
        let P' := weightedSMUpdate A⁻¹ τ v
        A'.PosDef ∧ P' = A'⁻¹ ∧ P'.PosDef ∧
        (∀ {N : ℕ} (K : Coupling (Fin N)) (α ε : ℝ)
            (q_u : Fin N → ℍ) (hq : ∀ i : Fin N, ‖q_u i‖ = 1)
            (i₀ : Fin N), (∀ i : Fin N, K i₀ i = K i i₀) →
          let f : ℍ → ℝ := fun u =>
            -(1 / 2 : ℝ) *
                frobInner (Matrix.of (Spine.Kr K)) (innerGram (Function.update q_u i₀ u)) -
              ((α * ε) / 2) * inner ℝ u (quatMatApply P' u)
          let g : ℍ :=
            -(∑ i : Fin N, Spine.Kr K i₀ i • q_u i) - (α * ε) • quatMatApply P' (q_u i₀)
          HasGradientAt f g (q_u i₀) ∧
          InnerProductSpace.IsConstrainedGradientFor f (q_u i₀)
            (InnerProductSpace.projTangent (q_u i₀) g) ∧
          (∀ t : ℍ, InnerProductSpace.IsConstrainedGradientFor f (q_u i₀) t →
            -t = -UniversalCouplingManifold.coupledLoheGradRHS (Spine.Kr K) q_u i₀ -
                  loheRHS (q_u i₀) ((α * ε) • quatMatApply P' (q_u i₀)) ∧
            Quaternion.toMatrixℂ ((2 : ℝ) • (-t)) =
              SpineSU2.su2Flow K (SpineSU2.ofQuat q_u hq (fun _ => 1)) i₀ +
                Quaternion.toMatrixℂ ((2 : ℝ) •
                  InnerProductSpace.projTangent (q_u i₀) ((α * ε) • quatMatApply P' (q_u i₀))) ∧
            (∀ G : Matrix (Fin 4) (Fin 4) ℝ, G.PosSemidef → 0 < ε → A = G + ε • 1 →
              Quaternion.toMatrixℂ ((2 : ℝ) • (-t)) =
                SpineSU2.su2Flow K (SpineSU2.ofQuat q_u hq (fun _ => 1)) i₀ +
                  Quaternion.toMatrixℂ ((2 : ℝ) •
                    loheRHS (q_u i₀)
                      (α • quatMatApply ((G + τ • Matrix.vecMulVec v v) * P') (q_u i₀))))))) ∧
    -- (c2) Concrete D = 4 Spine-rooting non-vacuity witness
    (let A : Matrix (Fin 4) (Fin 4) ℝ := 1
     let τ : ℝ := 1 / 4
     let v : Fin 4 → ℝ := ![0, 2, 0, 0]
     let P' := weightedSMUpdate A⁻¹ τ v
     let q_u : Fin 2 → ℍ := ![⟨3 / 5, 4 / 5, 0, 0⟩, ⟨1, 0, 0, 0⟩]
     P'.PosDef ∧
     (A + τ • Matrix.vecMulVec v v).det = 2 ∧
     (∀ i : Fin 2, ‖q_u i‖ = 1) ∧
     loheRHS (q_u 0) ((1 : ℝ) • quatMatApply ((τ • Matrix.vecMulVec v v) * P') (q_u 0)) ≠ 0) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · -- (a1)
    intro D A hA
    refine ⟨fun τ hτ v => weighted_rankOne_basic hA hτ v, ?_, ?_⟩
    · intro τ₁ τ₂ hτ₁ hlt v
      have hq_nn : 0 ≤ dotProduct v (A⁻¹ *ᵥ v) := by
        linarith [(shermanMorrison_denom_ge_one hA v).1]
      have hq_pos_iff : 0 < dotProduct v (A⁻¹ *ᵥ v) ↔ v ≠ 0 := by
        constructor
        · intro hpos hv0; subst hv0; simp at hpos
        · intro hne; linarith [(shermanMorrison_denom_ge_one hA v).2.2 hne]
      have h1 : 0 < 1 + τ₁ * dotProduct v (A⁻¹ *ᵥ v) := by nlinarith
      have h2 : 0 < 1 + τ₂ * dotProduct v (A⁻¹ *ᵥ v) := by nlinarith
      refine ⟨Real.log_le_log h1 (by nlinarith), ?_⟩
      unfold weightedLogDetGain
      rw [Real.log_lt_log_iff h1 h2]
      constructor
      · intro hlt' hv0; subst hv0; simp at hlt'
      · intro hne
        have hqp := hq_pos_iff.mpr hne
        nlinarith
    · intro τ τ_j hτ hτj v v_j
      exact weighted_logDetGain_submod_step hA hτ hτj v v_j
  · -- (a2)
    intro M D τ x hτ
    refine ⟨fun S => ⟨fisherDesign_posDef S τ x hτ, ?_⟩,
      fun S₁ S₂ hsub i => fisherDesign_subset_submod hsub τ x hτ i, ?_⟩
    · rw [unweightedDesign_eq_fisherDesign_one]
      exact fisherDesign_posDef S (fun _ => 1) x (fun _ => one_pos)
    · intro hM A _
      have hne : (Finset.univ : Finset (Fin M)).Nonempty := ⟨⟨0, hM⟩, Finset.mem_univ _⟩
      rcases Finset.exists_max_image Finset.univ
        (fun i => weightedLogDetGain A (τ i) (x i)) hne with ⟨i_star, _, hmax⟩
      exact ⟨i_star, fun i => hmax i (Finset.mem_univ i)⟩
  · -- (b1)
    intro D A hA x_noisy x_clean τ_noisy τ_clean hτn hτc
    dsimp only
    have hqn_nn : 0 ≤ dotProduct x_noisy (A⁻¹ *ᵥ x_noisy) := by
      linarith [(shermanMorrison_denom_ge_one hA x_noisy).1]
    have hqc_nn : 0 ≤ dotProduct x_clean (A⁻¹ *ᵥ x_clean) := by
      linarith [(shermanMorrison_denom_ge_one hA x_clean).1]
    have h1n : 0 < 1 + 1 * dotProduct x_noisy (A⁻¹ *ᵥ x_noisy) := by linarith
    have h1c : 0 < 1 + 1 * dotProduct x_clean (A⁻¹ *ᵥ x_clean) := by linarith
    have htn : 0 < 1 + τ_noisy * dotProduct x_noisy (A⁻¹ *ᵥ x_noisy) := by nlinarith
    have htc : 0 < 1 + τ_clean * dotProduct x_clean (A⁻¹ *ᵥ x_clean) := by nlinarith
    have hunw_iff : weightedLogDetGain A 1 x_clean < weightedLogDetGain A 1 x_noisy
        ↔ dotProduct x_clean (A⁻¹ *ᵥ x_clean) < dotProduct x_noisy (A⁻¹ *ᵥ x_noisy) := by
      unfold weightedLogDetGain
      rw [Real.log_lt_log_iff h1c h1n]
      constructor <;> intro h <;> linarith
    have hprec_iff : weightedLogDetGain A τ_noisy x_noisy < weightedLogDetGain A τ_clean x_clean
        ↔ τ_noisy * dotProduct x_noisy (A⁻¹ *ᵥ x_noisy)
          < τ_clean * dotProduct x_clean (A⁻¹ *ᵥ x_clean) := by
      unfold weightedLogDetGain
      rw [Real.log_lt_log_iff htn htc]
      constructor <;> intro h <;> linarith
    refine ⟨hunw_iff, hprec_iff, fun hq hτq => ?_⟩
    have h1 := (weighted_rankOne_basic hA one_pos x_clean).2.2.2.2.1
    have h2 := (weighted_rankOne_basic hA one_pos x_noisy).2.2.2.2.1
    have h3 := (weighted_rankOne_basic hA hτn x_noisy).2.2.2.2.1
    have h4 := (weighted_rankOne_basic hA hτc x_clean).2.2.2.2.1
    simp only [one_smul] at h1 h2
    exact ⟨by linarith [hunw_iff.mpr hq], by linarith [hprec_iff.mpr hτq]⟩
  · -- (b2) Concrete D = 2, M = 4, k = 2 noise-trap witness
    dsimp only
    have hτ_pos : ∀ i : Fin 4, 0 < noiseTrapTau i := by
      intro i; fin_cases i <;> (simp [noiseTrapTau]; try norm_num)
    have hcard_u : ({0, 1} : Finset (Fin 4)).card = 2 := by decide
    have hcard_p : ({2, 3} : Finset (Fin 4)).card = 2 := by decide
    have hdet_uu : (unweightedDesign ({0, 1} : Finset (Fin 4)) noiseTrapX).det = 25 := by
      simp [unweightedDesign, noiseTrapX, Matrix.det_fin_two]; norm_num
    have hdet_up : (unweightedDesign ({2, 3} : Finset (Fin 4)) noiseTrapX).det = 4 := by
      simp [unweightedDesign, noiseTrapX, Matrix.det_fin_two]; norm_num
    have hdet_fu : (fisherDesign ({0, 1} : Finset (Fin 4)) noiseTrapTau noiseTrapX).det = 25 / 16 := by
      simp [fisherDesign, noiseTrapTau, noiseTrapX, Matrix.det_fin_two]
      norm_num
    have hdet_fp : (fisherDesign ({2, 3} : Finset (Fin 4)) noiseTrapTau noiseTrapX).det = 4 := by
      simp [fisherDesign, noiseTrapTau, noiseTrapX, Matrix.det_fin_two]
      norm_num
    refine ⟨hτ_pos, hcard_u, hcard_p, hdet_uu, hdet_up, hdet_fu, hdet_fp, ?_, ?_, ?_⟩
    · intro S hcard hne
      have hpd : (unweightedDesign S noiseTrapX).PosDef := by
        rw [unweightedDesign_eq_fisherDesign_one]
        exact fisherDesign_posDef S (fun _ => 1) noiseTrapX (fun _ => one_pos)
      rw [hdet_uu]
      exact Real.log_lt_log hpd.det_pos ((noiseTrap_det_unw S hcard).2.1 hne)
    · intro S hcard hne
      have hpd := fisherDesign_posDef S noiseTrapTau noiseTrapX hτ_pos
      rw [hdet_fp]
      exact Real.log_lt_log hpd.det_pos ((noiseTrap_det_unw S hcard).2.2.2 hne)
    · rw [hdet_fu, hdet_fp]
      exact Real.log_lt_log (by norm_num) (by norm_num)
  · -- (c1) D = 4 post-query precision Spine rooting
    intro A hA τ hτ v
    dsimp only
    have hbas := weighted_rankOne_basic hA hτ v
    refine ⟨hbas.1, hbas.2.1, hbas.2.2.1, ?_⟩
    intro N K α ε q_u hq i₀ hK
    have hburg := causal_burg_quat_flow_eq_loheRHS_add_burg K α ε hbas.2.2.1 q_u hq i₀ hK
    refine ⟨hburg.1, hburg.2.1, fun t ht => ?_⟩
    have ht_all := hburg.2.2 t ht
    refine ⟨ht_all.2.1, ht_all.2.2.1, fun G hG hε hAG => ?_⟩
    have hG'_psd : (G + τ • Matrix.vecMulVec v v).PosSemidef :=
      hG.add (smul_vecMulVec_posSemidef (le_of_lt hτ) v)
    have hP'_ridge : weightedSMUpdate A⁻¹ τ v
        = (G + τ • Matrix.vecMulVec v v + ε • (1 : Matrix (Fin 4) (Fin 4) ℝ))⁻¹ := by
      rw [hbas.2.1]
      congr 1
      rw [hAG]
      abel
    exact ht_all.2.2.2 (G + τ • Matrix.vecMulVec v v) hG'_psd hε hP'_ridge
  · -- (c2) Concrete D = 4 Spine-rooting witness
    dsimp only
    set A : Matrix (Fin 4) (Fin 4) ℝ := 1
    set τ : ℝ := 1 / 4
    set v : Fin 4 → ℝ := ![0, 2, 0, 0]
    set P' := weightedSMUpdate A⁻¹ τ v
    set q_u : Fin 2 → ℍ := ![⟨3 / 5, 4 / 5, 0, 0⟩, ⟨1, 0, 0, 0⟩]
    have hA : A.PosDef := Matrix.PosDef.one
    have hτ : (0 : ℝ) < τ := by norm_num [τ]
    have hbas := weighted_rankOne_basic hA hτ v
    have hdet : (A + τ • Matrix.vecMulVec v v).det = 2 := by
      rw [hbas.2.2.2.1]
      have hAinv : A⁻¹ = 1 := by simp [A]
      have hAdet : A.det = 1 := Matrix.det_one
      rw [hAdet, hAinv]
      simp [τ, v, dotProduct, Fin.sum_univ_four]
      norm_num
    have hq_unit : ∀ i : Fin 2, ‖q_u i‖ = 1 := by
      intro i
      fin_cases i
      · rw [norm_eq_sqrt_real_inner, Quaternion.inner_def]
        simp [q_u]; norm_num
      · rw [norm_eq_sqrt_real_inner, Quaternion.inner_def]
        simp [q_u]
    have hburg_vec :
        ((τ • Matrix.vecMulVec v v) * P') *ᵥ quatCoords (q_u 0) = ![0, 2 / 5, 0, 0] := by
      have hAinv : A⁻¹ = 1 := by simp [A]
      ext i
      fin_cases i <;>
        (simp [P', weightedSMUpdate, hAinv, τ, v, q_u, quatCoords, Matrix.mul_apply,
          Matrix.mulVec, dotProduct, Fin.sum_univ_four]; try norm_num)
    have hburg_quat :
        quatMatApply ((τ • Matrix.vecMulVec v v) * P') (q_u 0) = ⟨0, 2 / 5, 0, 0⟩ := by
      unfold quatMatApply
      rw [hburg_vec]
      apply Quaternion.linearIsometryEquivTuple.injective
      rw [LinearIsometryEquiv.apply_symm_apply]
      ext k
      fin_cases k <;> rfl
    have hburg_nz :
        loheRHS (q_u 0) ((1 : ℝ) • quatMatApply ((τ • Matrix.vecMulVec v v) * P') (q_u 0)) ≠ 0 := by
      have hq0_in : inner ℝ (q_u 0) (q_u 0) = 1 := by
        rw [Quaternion.inner_def]; simp [q_u]; norm_num
      rw [hburg_quat, one_smul, loheRHS_eq_neg_tangentProj hq0_in]
      intro h0
      have hre := congrArg (fun q : ℍ => q.re) h0
      simp [tangentProj, Quaternion.inner_def, q_u] at hre
      change (2 / 5 : ℝ) * (4 / 5) * (3 / 5) = 0 at hre
      norm_num at hre
    exact ⟨hbas.2.2.1, hdet, hq_unit, hburg_nz⟩

end HeteroscedasticFisher

/-! ============================================================================
    SECTION 2 — VERIFIER-FREE SELF-CONSISTENCY PURITY & DISAGREEMENT LAW
    ============================================================================ -/

section SelfConsistencyPurity

/-- Two-draw self-consistency agreement probability `A(p) = ∑_k p_k²`. -/
def agreementProb {K : ℕ} (p : Fin K → ℝ) : ℝ :=
  ∑ k : Fin K, (p k) ^ 2

/-- Sum of squared rival error probabilities `E₂(p, k*) = ∑_{e ≠ k*} p_e²`. -/
def rivalSqSum {K : ℕ} (p : Fin K → ℝ) (k_star : Fin K) : ℝ :=
  ∑ e ∈ Finset.univ.erase k_star, (p e) ^ 2

/-- Maximum rival error probability `r(p, k*) = max_{e ≠ k*} p_e` for `2 ≤ K`. -/
def maxRivalProb {K : ℕ} (hK : 2 ≤ K) (p : Fin K → ℝ) (k_star : Fin K) : ℝ :=
  (Finset.univ.erase k_star).sup'
    (by
      rw [← Finset.card_pos, Finset.card_erase_of_mem (Finset.mem_univ k_star),
        Finset.card_univ, Fintype.card_fin]
      omega)
    p

/-- Bayes posterior target purity conditioned on two-draw self-consistency (`y₁ = y₂`):
  `q² / A(p)`. -/
noncomputable def agreePurity {K : ℕ} (p : Fin K → ℝ) (k_star : Fin K) : ℝ :=
  (p k_star) ^ 2 / agreementProb p

/-- Conditional per-draw error probability given two-draw disagreement (`y₁ ≠ y₂`):
  `((1 - q) - E₂) / (1 - A(p))`. -/
noncomputable def disagreeErrorRate {K : ℕ} (p : Fin K → ℝ) (k_star : Fin K) : ℝ :=
  ((1 - p k_star) - rivalSqSum p k_star) / (1 - agreementProb p)

/-- Concrete `K = 6` zero-verifier purity-amplification witness (`q = 3/5`, 5 uniform rivals `2/25`). -/
noncomputable def scWitnessDist (k : Fin 6) : ℝ :=
  if k = 0 then 3 / 5 else 2 / 25

/-- Concrete `K = 3` systematic-bias converse witness (`q = 1/3`, dominant rival `1/2`, minor `1/6`). -/
noncomputable def biasConverseDist : Fin 3 → ℝ :=
  ![1 / 3, 1 / 2, 1 / 6]

/-- Concrete `K = 6` rival-basin capture-reversal witness (`q = 2/5`, 5 uniform rivals `3/25`):
raw error-to-signal weight `w_raw = 3/2 > 1` (rival-basin capture), while agreement-filtered
weight drops to `w_agree = 9/20 < 1` (strictly flipping target preference). -/
noncomputable def captureFlipDist (k : Fin 6) : ℝ :=
  if k = 0 then 2 / 5 else 3 / 25

private lemma sum_rivals_eq_one_sub {K : ℕ} (p : Fin K → ℝ) (hsum : ∑ k : Fin K, p k = 1)
    (k_star : Fin K) :
    ∑ e ∈ Finset.univ.erase k_star, p e = 1 - p k_star := by
  have h := Finset.add_sum_erase Finset.univ p (Finset.mem_univ k_star)
  linarith

private lemma agreementProb_decomp {K : ℕ} (p : Fin K → ℝ) (k_star : Fin K) :
    agreementProb p = (p k_star) ^ 2 + rivalSqSum p k_star := by
  unfold agreementProb rivalSqSum
  exact (Finset.add_sum_erase Finset.univ (fun k => (p k) ^ 2) (Finset.mem_univ k_star)).symm

private lemma rivalSqSum_variance_identity {K : ℕ} (hK : 2 ≤ K) (p : Fin K → ℝ)
    (hsum : ∑ k : Fin K, p k = 1) (k_star : Fin K) :
    rivalSqSum p k_star - (1 - p k_star) ^ 2 / ((K : ℝ) - 1)
      = ∑ e ∈ Finset.univ.erase k_star, (p e - (1 - p k_star) / ((K : ℝ) - 1)) ^ 2 := by
  set S := Finset.univ.erase k_star
  set q := p k_star
  set μ := (1 - q) / ((K : ℝ) - 1)
  have hcard_nat : S.card = K - 1 := by
    simp [S, Finset.card_erase_of_mem (Finset.mem_univ k_star), Fintype.card_fin]
  have hcard_real : (S.card : ℝ) = (K : ℝ) - 1 := by
    rw [hcard_nat, Nat.cast_sub (by omega : 1 ≤ K), Nat.cast_one]
  have hKm1_pos : (0 : ℝ) < (K : ℝ) - 1 := by
    have hK2 : (2 : ℝ) ≤ (K : ℝ) := by exact_mod_cast hK
    linarith
  have hS_sum : ∑ e ∈ S, p e = 1 - q := sum_rivals_eq_one_sub p hsum k_star
  have hexp : ∑ e ∈ S, (p e - μ) ^ 2
      = (∑ e ∈ S, (p e) ^ 2) - 2 * μ * (∑ e ∈ S, p e) + (S.card : ℝ) * μ ^ 2 := by
    have hpt : ∀ e ∈ S, (p e - μ) ^ 2 = (p e) ^ 2 - 2 * μ * p e + μ ^ 2 := fun _ _ => by ring
    rw [Finset.sum_congr rfl hpt, Finset.sum_add_distrib, Finset.sum_sub_distrib,
      ← Finset.mul_sum, Finset.sum_const, nsmul_eq_mul]
  rw [hexp, hS_sum, hcard_real]
  unfold rivalSqSum
  dsimp only [μ]
  field_simp [hKm1_pos.ne']
  ring

private lemma rivalSqSum_le_sq_one_sub {K : ℕ} (p : Fin K → ℝ)
    (hp : ∀ k, 0 ≤ p k) (hsum : ∑ k : Fin K, p k = 1) (k_star : Fin K) :
    rivalSqSum p k_star ≤ (1 - p k_star) ^ 2 := by
  have hS : ∑ e ∈ Finset.univ.erase k_star, p e = 1 - p k_star :=
    sum_rivals_eq_one_sub p hsum k_star
  rw [← hS]
  unfold rivalSqSum
  have hsq : ∑ e ∈ Finset.univ.erase k_star, (p e) ^ 2
      ≤ (∑ e ∈ Finset.univ.erase k_star, p e) ^ 2 := by
    have hle : ∀ e ∈ Finset.univ.erase k_star,
        p e * p e ≤ p e * ∑ e' ∈ Finset.univ.erase k_star, p e' := fun e he =>
      mul_le_mul_of_nonneg_left
        (Finset.single_le_sum (fun e' _ => hp e') he) (hp e)
    calc ∑ e ∈ Finset.univ.erase k_star, (p e) ^ 2
        = ∑ e ∈ Finset.univ.erase k_star, p e * p e := by simp [sq]
      _ ≤ ∑ e ∈ Finset.univ.erase k_star, p e * ∑ e' ∈ Finset.univ.erase k_star, p e' :=
          Finset.sum_le_sum hle
      _ = (∑ e ∈ Finset.univ.erase k_star, p e) ^ 2 := by rw [← Finset.sum_mul, sq]
  exact hsq

private lemma disagree_events_identities {K : ℕ} (p : Fin K → ℝ)
    (hsum : ∑ k : Fin K, p k = 1) (k_star : Fin K) :
    (∑ k₁ : Fin K, ∑ k₂ : Fin K,
        if k₁ ≠ k₂ ∧ k₁ = k_star ∧ k₂ = k_star then p k₁ * p k₂ else 0) = 0 ∧
    (∑ k₁ : Fin K, ∑ k₂ : Fin K,
        if k₁ ≠ k₂ then p k₁ * p k₂ else 0) = 1 - agreementProb p ∧
    (∑ k₁ : Fin K, ∑ k₂ : Fin K,
        if k₁ ≠ k₂ ∧ (k₁ ≠ k_star ∨ k₂ ≠ k_star) then p k₁ * p k₂ else 0)
      = 1 - agreementProb p ∧
    (∑ k₁ : Fin K, ∑ k₂ : Fin K,
        if k₁ ≠ k₂ ∧ k₁ ≠ k_star then p k₁ * p k₂ else 0)
      = (1 - p k_star) - rivalSqSum p k_star := by
  have h1 : (∑ k₁ : Fin K, ∑ k₂ : Fin K,
      if k₁ ≠ k₂ ∧ k₁ = k_star ∧ k₂ = k_star then p k₁ * p k₂ else 0) = 0 := by
    refine Finset.sum_eq_zero fun k₁ _ => Finset.sum_eq_zero fun k₂ _ => ?_
    split_ifs with h
    · exact absurd (h.2.1.trans h.2.2.symm) h.1
    · rfl
  have htot : ∑ k₁ : Fin K, ∑ k₂ : Fin K, p k₁ * p k₂ = 1 := by
    simp_rw [← Finset.mul_sum, hsum, mul_one, hsum]
  have h2 : (∑ k₁ : Fin K, ∑ k₂ : Fin K, if k₁ ≠ k₂ then p k₁ * p k₂ else 0)
      = 1 - agreementProb p := by
    have hsplit : ∀ k₁ : Fin K,
        (∑ k₂ : Fin K, if k₁ ≠ k₂ then p k₁ * p k₂ else 0) + (p k₁) ^ 2
          = ∑ k₂ : Fin K, p k₁ * p k₂ := by
      intro k₁
      have hterm : ∑ k₂ : Fin K, (if k₁ ≠ k₂ then p k₁ * p k₂ else 0)
            + ∑ k₂ : Fin K, (if k₁ = k₂ then p k₁ * p k₂ else 0)
          = ∑ k₂ : Fin K, p k₁ * p k₂ := by
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun k₂ _ => ?_
        by_cases h : k₁ = k₂ <;> simp [h]
      have hdiag : ∑ k₂ : Fin K, (if k₁ = k₂ then p k₁ * p k₂ else 0) = (p k₁) ^ 2 := by
        simp [sq]
      linarith
    have hsum_split :
        (∑ k₁ : Fin K, ∑ k₂ : Fin K, if k₁ ≠ k₂ then p k₁ * p k₂ else 0) + agreementProb p
          = ∑ k₁ : Fin K, ∑ k₂ : Fin K, p k₁ * p k₂ := by
      unfold agreementProb
      rw [← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun k₁ _ => hsplit k₁
    linarith
  have h3 : (∑ k₁ : Fin K, ∑ k₂ : Fin K,
      if k₁ ≠ k₂ ∧ (k₁ ≠ k_star ∨ k₂ ≠ k_star) then p k₁ * p k₂ else 0)
      = 1 - agreementProb p := by
    rw [← h2]
    refine Finset.sum_congr rfl fun k₁ _ => Finset.sum_congr rfl fun k₂ _ => ?_
    by_cases hne : k₁ ≠ k₂
    · have hor : k₁ ≠ k_star ∨ k₂ ≠ k_star := by
        by_contra hc; push Not at hc; exact hne (hc.1.trans hc.2.symm)
      simp [hne, hor]
    · simp [hne]
  have h4 : (∑ k₁ : Fin K, ∑ k₂ : Fin K,
      if k₁ ≠ k₂ ∧ k₁ ≠ k_star then p k₁ * p k₂ else 0)
      = (1 - p k_star) - rivalSqSum p k_star := by
    have hrow : ∀ k₁ : Fin K,
        (∑ k₂ : Fin K, if k₁ ≠ k₂ ∧ k₁ ≠ k_star then p k₁ * p k₂ else 0)
          = if k₁ ≠ k_star then p k₁ - (p k₁) ^ 2 else 0 := by
      intro k₁
      by_cases hk : k₁ ≠ k_star
      · have hrow_eq : (∑ k₂ : Fin K, if k₁ ≠ k₂ ∧ k₁ ≠ k_star then p k₁ * p k₂ else 0)
            = ∑ k₂ : Fin K, if k₁ ≠ k₂ then p k₁ * p k₂ else 0 :=
          Finset.sum_congr rfl fun k₂ _ => by simp [hk]
        rw [hrow_eq, if_pos hk]
        have hsum_all : ∑ k₂ : Fin K, p k₁ * p k₂ = p k₁ := by
          rw [← Finset.mul_sum, hsum, mul_one]
        have hdiag : ∑ k₂ : Fin K, (if k₁ = k₂ then p k₁ * p k₂ else 0) = (p k₁) ^ 2 := by
          simp [sq]
        have hsplit : (∑ k₂ : Fin K, if k₁ ≠ k₂ then p k₁ * p k₂ else 0)
            + (∑ k₂ : Fin K, if k₁ = k₂ then p k₁ * p k₂ else 0)
            = ∑ k₂ : Fin K, p k₁ * p k₂ := by
          rw [← Finset.sum_add_distrib]
          refine Finset.sum_congr rfl fun k₂ _ => ?_
          by_cases h : k₁ = k₂ <;> simp [h]
        linarith
      · simp [hk]
    simp_rw [hrow]
    have hfilt : (∑ k₁ : Fin K, if k₁ ≠ k_star then p k₁ - (p k₁) ^ 2 else 0)
        = ∑ e ∈ Finset.univ.erase k_star, (p e - (p e) ^ 2) := by
      rw [← Finset.sum_filter]
      congr 1
      ext e
      simp
    rw [hfilt, Finset.sum_sub_distrib, sum_rivals_eq_one_sub p hsum k_star]
    rfl
  exact ⟨h1, h2, h3, h4⟩

/-- **THEOREM 2 (VERIFIER-FREE SELF-CONSISTENCY PURITY AMPLIFICATION & DISAGREEMENT
ERROR-ENRICHMENT LAW; `competing_basin_shifted_goldilocks_escape`, `MotherPrimitive`, &
`BridgeLohe.loheRHS` SPINE ROOTED).** -/
theorem verifier_free_self_consistency_purity_and_disagreement_law :
    -- (a) Agreement decomposition, exact variance identity, & tight lower/upper bounds
    (∀ {K : ℕ} (hK : 2 ≤ K) (p : Fin K → ℝ),
      (∀ k, 0 ≤ p k) → (∑ k : Fin K, p k = 1) →
      ∀ (k_star : Fin K),
        let q := p k_star
        let E₂ := rivalSqSum p k_star
        let r := maxRivalProb hK p k_star
        agreementProb p = q ^ 2 + E₂ ∧
        E₂ - (1 - q) ^ 2 / ((K : ℝ) - 1)
          = ∑ e ∈ Finset.univ.erase k_star, (p e - (1 - q) / ((K : ℝ) - 1)) ^ 2 ∧
        q ^ 2 + (1 - q) ^ 2 / ((K : ℝ) - 1) ≤ agreementProb p ∧
        agreementProb p ≤ q ^ 2 + r * (1 - q) ∧
        (∀ e, e ≠ k_star → p e ≤ r) ∧
        (∃ e, e ≠ k_star ∧ p e = r)) ∧
    -- (b) Quadratic Bayes purity amplification, strict odds amplification, & systematic-bias converse
    (∀ {K : ℕ} (hK : 2 ≤ K) (p : Fin K → ℝ),
      (∀ k, 0 ≤ p k) → (∑ k : Fin K, p k = 1) →
      ∀ (k_star : Fin K),
        let q := p k_star
        let E₂ := rivalSqSum p k_star
        let r := maxRivalProb hK p k_star
        (0 < q →
          0 < agreementProb p ∧
          agreePurity p k_star - q = q * (q * (1 - q) - E₂) / agreementProb p ∧
          (q < agreePurity p k_star ↔ E₂ < q * (1 - q)) ∧
          (agreePurity p k_star < q ↔ q * (1 - q) < E₂)) ∧
        (r < q → q < 1 →
          0 < r ∧ 0 < E₂ ∧
          q < agreePurity p k_star ∧
          q ^ 2 / (q ^ 2 + r * (1 - q)) ≤ agreePurity p k_star ∧
          (q / r) * (q / (1 - q)) ≤ q ^ 2 / E₂ ∧
          q / (1 - q) < (q / r) * (q / (1 - q)) ∧
          q / (1 - q) < q ^ 2 / E₂) ∧
        (0 < q → ∀ e₀ : Fin K, e₀ ≠ k_star → q * (1 - q) < (p e₀) ^ 2 →
          agreePurity p k_star < q ∧
          ((∀ k, k ≠ e₀ → p k < p e₀) → p e₀ < agreePurity p e₀))) ∧
    -- (c) Disagreement error-enrichment law
    (∀ {K : ℕ} (hK : 2 ≤ K) (p : Fin K → ℝ),
      (∀ k, 0 ≤ p k) → (∑ k : Fin K, p k = 1) →
      ∀ (k_star : Fin K),
        let q := p k_star
        let E₂ := rivalSqSum p k_star
        let r := maxRivalProb hK p k_star
        (∑ k₁ : Fin K, ∑ k₂ : Fin K,
            if k₁ ≠ k₂ ∧ k₁ = k_star ∧ k₂ = k_star then p k₁ * p k₂ else 0) = 0 ∧
        (∑ k₁ : Fin K, ∑ k₂ : Fin K, if k₁ ≠ k₂ then p k₁ * p k₂ else 0) = 1 - agreementProb p ∧
        (∑ k₁ : Fin K, ∑ k₂ : Fin K,
            if k₁ ≠ k₂ ∧ k₁ ≠ k_star then p k₁ * p k₂ else 0) = (1 - q) - E₂ ∧
        (0 < 1 - agreementProb p →
          (∑ k₁ : Fin K, ∑ k₂ : Fin K,
              if k₁ ≠ k₂ ∧ (k₁ ≠ k_star ∨ k₂ ≠ k_star) then p k₁ * p k₂ else 0)
            / (1 - agreementProb p) = 1 ∧
          disagreeErrorRate p k_star
            = 1 / 2 + ((1 - q) ^ 2 - E₂) / (2 * (1 - agreementProb p)) ∧
          (1 / 2 : ℝ) ≤ disagreeErrorRate p k_star ∧
          (1 / 2 < q → 1 - q < disagreeErrorRate p k_star) ∧
          disagreeErrorRate p k_star - (1 - q)
            = q * (q * (1 - q) - E₂) / (1 - agreementProb p) ∧
          (r < q → q < 1 → 1 - q < disagreeErrorRate p k_star))) ∧
    -- (d1) Spine rooting into competing_basin_shifted_goldilocks_escape, MotherPrimitive, & BridgeLohe
    (∀ {K : ℕ} (hK : 2 ≤ K) (p : Fin K → ℝ),
      (∀ k, 0 ≤ p k) → (∑ k : Fin K, p k = 1) →
      ∀ (k_star : Fin K),
        let q := p k_star
        let E₂ := rivalSqSum p k_star
        let r := maxRivalProb hK p k_star
        let w_raw := (1 - q) / q
        let w_agree := E₂ / q ^ 2
        r < q → q < 1 →
        0 < w_agree ∧ w_agree < w_raw ∧
        (∀ {D : ℕ} (z_pos z_err : Fin D → ℝ),
          dotProduct z_pos z_pos = 1 → dotProduct z_err z_err = 1 →
          0 < dotProduct z_pos z_err → dotProduct z_pos z_err < 1 →
          let c := dotProduct z_pos z_err
          w_agree + c ^ 2 < w_raw + c ^ 2 ∧
          competingBasinEnergy w_raw 0 z_pos z_err z_err
              - competingBasinEnergy w_raw 0 z_pos z_err z_pos
            < competingBasinEnergy w_agree 0 z_pos z_err z_err
                - competingBasinEnergy w_agree 0 z_pos z_err z_pos ∧
          (w_agree < 1 → 1 < w_raw →
            competingBasinEnergy w_raw 0 z_pos z_err z_err
              < competingBasinEnergy w_raw 0 z_pos z_err z_pos ∧
            competingBasinEnergy w_agree 0 z_pos z_err z_pos
              < competingBasinEnergy w_agree 0 z_pos z_err z_err) ∧
          (∀ α_ctrl z,
            competingBasinEnergy w_agree α_ctrl z_pos z_err z
              = (1 / 2 : ℝ) * motherEnergy (Spine.Kr procrustesBondCoupling)
                  (procrustesConn (N := 1) (competingBasinCouplingMat w_agree α_ctrl z_pos z_err))
                  ![embedRectToComplex (colVec z), embedRectToComplex (colVec z)])) ∧
        (∀ (α_ctrl : ℝ) (q_pos q_err q_s : ℍ), inner ℝ q_s q_s = 1 →
          HasGradientAt (quatCompetingEnergy w_agree α_ctrl q_pos q_err)
            (quatCompetingGrad w_agree α_ctrl q_pos q_err q_s) q_s ∧
          (∃! t : ℍ,
            IsConstrainedGradientFor (quatCompetingEnergy w_agree α_ctrl q_pos q_err) q_s t) ∧
          (∀ t : ℍ,
            IsConstrainedGradientFor (quatCompetingEnergy w_agree α_ctrl q_pos q_err) q_s t →
              -t = loheRHS q_s (quatCompetingGrad w_agree α_ctrl q_pos q_err q_s)))) ∧
    -- (d2) Concrete rational witnesses (K = 6 amplification, K = 3 bias converse, K = 6 capture flip)
    ((∀ k : Fin 6, 0 ≤ scWitnessDist k) ∧
      (∑ k : Fin 6, scWitnessDist k = 1) ∧
      agreementProb scWitnessDist = 49 / 125 ∧
      agreePurity scWitnessDist 0 = 45 / 49 ∧
      (3 / 5 : ℝ) < agreePurity scWitnessDist 0 ∧
      disagreeErrorRate scWitnessDist 0 = 23 / 38 ∧
      (1 / 2 : ℝ) < disagreeErrorRate scWitnessDist 0 ∧
      (∀ k : Fin 3, 0 ≤ biasConverseDist k) ∧
      (∑ k : Fin 3, biasConverseDist k = 1) ∧
      agreePurity biasConverseDist 0 = 2 / 7 ∧
      agreePurity biasConverseDist 0 < 1 / 3 ∧
      agreePurity biasConverseDist 1 = 9 / 14 ∧
      (1 / 2 : ℝ) < agreePurity biasConverseDist 1 ∧
      (∀ k : Fin 6, 0 ≤ captureFlipDist k) ∧
      (∑ k : Fin 6, captureFlipDist k = 1) ∧
      (1 - captureFlipDist 0) / captureFlipDist 0 = 3 / 2 ∧
      rivalSqSum captureFlipDist 0 / (captureFlipDist 0) ^ 2 = 9 / 20) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · -- (a)
    intro K hK p hp hsum k_star
    dsimp only
    have hdecomp := agreementProb_decomp p k_star
    have hvar := rivalSqSum_variance_identity hK p hsum k_star
    have hlow : (p k_star) ^ 2 + (1 - p k_star) ^ 2 / ((K : ℝ) - 1) ≤ agreementProb p := by
      have hnn : 0 ≤ ∑ e ∈ Finset.univ.erase k_star,
          (p e - (1 - p k_star) / ((K : ℝ) - 1)) ^ 2 :=
        Finset.sum_nonneg fun _ _ => sq_nonneg _
      linarith
    have hne : (Finset.univ.erase k_star).Nonempty := by
      rw [Finset.nonempty_iff_ne_empty]
      intro hempty
      have hcard := congrArg Finset.card hempty
      simp [Finset.card_erase_of_mem (Finset.mem_univ k_star), Fintype.card_fin] at hcard
      omega
    have hle_r : ∀ e, e ≠ k_star → p e ≤ maxRivalProb hK p k_star := by
      intro e he
      exact Finset.le_sup' p (Finset.mem_erase.mpr ⟨he, Finset.mem_univ e⟩)
    have hex_r : ∃ e, e ≠ k_star ∧ p e = maxRivalProb hK p k_star := by
      rcases Finset.exists_mem_eq_sup' hne p with ⟨e, he, hpe⟩
      exact ⟨e, (Finset.mem_erase.mp he).1, hpe.symm⟩
    have hup : agreementProb p ≤ (p k_star) ^ 2 + maxRivalProb hK p k_star * (1 - p k_star) := by
      rw [hdecomp]
      have hE2_le : rivalSqSum p k_star ≤ maxRivalProb hK p k_star * (1 - p k_star) := by
        rw [← sum_rivals_eq_one_sub p hsum k_star, Finset.mul_sum]
        unfold rivalSqSum
        refine Finset.sum_le_sum fun e he => ?_
        have hpe := hle_r e (Finset.mem_erase.mp he).1
        have hnn := hp e
        nlinarith
      linarith
    exact ⟨hdecomp, hvar, hlow, hup, hle_r, hex_r⟩
  · -- (b)
    intro K hK p hp hsum k_star
    dsimp only
    have hdecomp := agreementProb_decomp p k_star
    have hE2_nn : 0 ≤ rivalSqSum p k_star := Finset.sum_nonneg fun _ _ => sq_nonneg _
    have hne : (Finset.univ.erase k_star).Nonempty := by
      rw [Finset.nonempty_iff_ne_empty]
      intro hempty
      have hcard := congrArg Finset.card hempty
      simp [Finset.card_erase_of_mem (Finset.mem_univ k_star), Fintype.card_fin] at hcard
      omega
    have hle_r : ∀ e, e ≠ k_star → p e ≤ maxRivalProb hK p k_star := fun e he =>
      Finset.le_sup' p (Finset.mem_erase.mpr ⟨he, Finset.mem_univ e⟩)
    have hr_nn : 0 ≤ maxRivalProb hK p k_star := by
      rcases hne with ⟨e, he⟩
      exact le_trans (hp e) (hle_r e (Finset.mem_erase.mp he).1)
    have hE2_le : rivalSqSum p k_star ≤ maxRivalProb hK p k_star * (1 - p k_star) := by
      rw [← sum_rivals_eq_one_sub p hsum k_star, Finset.mul_sum]
      unfold rivalSqSum
      refine Finset.sum_le_sum fun e he => ?_
      have hpe := hle_r e (Finset.mem_erase.mp he).1
      nlinarith [hp e]
    have hpart1 : 0 < p k_star →
        0 < agreementProb p ∧
        agreePurity p k_star - p k_star
          = p k_star * (p k_star * (1 - p k_star) - rivalSqSum p k_star) / agreementProb p ∧
        (p k_star < agreePurity p k_star ↔ rivalSqSum p k_star < p k_star * (1 - p k_star)) ∧
        (agreePurity p k_star < p k_star ↔ p k_star * (1 - p k_star) < rivalSqSum p k_star) := by
      intro hq_pos
      have hA_pos : 0 < agreementProb p := by rw [hdecomp]; positivity
      have hdiff : agreePurity p k_star - p k_star
          = p k_star * (p k_star * (1 - p k_star) - rivalSqSum p k_star) / agreementProb p := by
        unfold agreePurity
        rw [hdecomp] at hA_pos ⊢
        field_simp [hA_pos.ne']
        ring
      have hgt_iff : p k_star < agreePurity p k_star
          ↔ rivalSqSum p k_star < p k_star * (1 - p k_star) := by
        rw [← sub_pos, hdiff, div_pos_iff_of_pos_right hA_pos, mul_pos_iff_of_pos_left hq_pos,
          sub_pos]
      have hlt_iff : agreePurity p k_star < p k_star
          ↔ p k_star * (1 - p k_star) < rivalSqSum p k_star := by
        rw [← sub_neg, hdiff, div_neg_iff]
        constructor
        · rintro (⟨_, hneg⟩ | ⟨hneg, _⟩)
          · linarith
          · have hsub_neg : p k_star * (1 - p k_star) - rivalSqSum p k_star < 0 := by nlinarith
            linarith
        · intro hlt
          right
          exact ⟨by nlinarith, hA_pos⟩
      exact ⟨hA_pos, hdiff, hgt_iff, hlt_iff⟩
    refine ⟨hpart1, ?_, ?_⟩
    · intro hrq hq1
      have hq_pos : 0 < p k_star := lt_of_le_of_lt hr_nn hrq
      have h1mq_pos : 0 < 1 - p k_star := by linarith
      have hKm1_pos : (0 : ℝ) < (K : ℝ) - 1 := by
        have hK2 : (2 : ℝ) ≤ (K : ℝ) := by exact_mod_cast hK
        linarith
      have hE2_pos : 0 < rivalSqSum p k_star := by
        have hvar := rivalSqSum_variance_identity hK p hsum k_star
        have hnn : 0 ≤ ∑ e ∈ Finset.univ.erase k_star,
            (p e - (1 - p k_star) / ((K : ℝ) - 1)) ^ 2 :=
          Finset.sum_nonneg fun _ _ => sq_nonneg _
        have hlb : 0 < (1 - p k_star) ^ 2 / ((K : ℝ) - 1) := div_pos (sq_pos_of_pos h1mq_pos) hKm1_pos
        linarith
      have hr_pos : 0 < maxRivalProb hK p k_star := by
        by_contra hle
        push Not at hle
        have hr0 : maxRivalProb hK p k_star = 0 := le_antisymm hle hr_nn
        rw [hr0, zero_mul] at hE2_le
        linarith
      have hE2_lt : rivalSqSum p k_star < p k_star * (1 - p k_star) := by
        calc rivalSqSum p k_star ≤ maxRivalProb hK p k_star * (1 - p k_star) := hE2_le
          _ < p k_star * (1 - p k_star) := mul_lt_mul_of_pos_right hrq h1mq_pos
      have hpur_gt : p k_star < agreePurity p k_star := (hpart1 hq_pos).2.2.1.mpr hE2_lt
      have hA_pos : 0 < agreementProb p := (hpart1 hq_pos).1
      have hpur_lb : (p k_star) ^ 2 / ((p k_star) ^ 2 + maxRivalProb hK p k_star * (1 - p k_star))
          ≤ agreePurity p k_star := by
        unfold agreePurity
        exact div_le_div_of_nonneg_left (sq_nonneg _) hA_pos (by linarith)
      have hodds_le : (p k_star / maxRivalProb hK p k_star) * (p k_star / (1 - p k_star))
          ≤ (p k_star) ^ 2 / rivalSqSum p k_star := by
        have hEq : (p k_star / maxRivalProb hK p k_star) * (p k_star / (1 - p k_star))
            = (p k_star) ^ 2 / (maxRivalProb hK p k_star * (1 - p k_star)) := by
          rw [div_mul_div_comm, sq]
        rw [hEq]
        exact div_le_div_of_nonneg_left (sq_nonneg _) hE2_pos hE2_le
      have hqr_gt1 : (1 : ℝ) < p k_star / maxRivalProb hK p k_star :=
        (one_lt_div hr_pos).mpr hrq
      have hodds_raw_pos : 0 < p k_star / (1 - p k_star) := div_pos hq_pos h1mq_pos
      have hodds_strict :
          p k_star / (1 - p k_star)
            < (p k_star / maxRivalProb hK p k_star) * (p k_star / (1 - p k_star)) := by
        nlinarith
      exact ⟨hr_pos, hE2_pos, hpur_gt, hpur_lb, hodds_le, hodds_strict,
        lt_of_lt_of_le hodds_strict hodds_le⟩
    · intro hq_pos e₀ he₀ hsq
      have hE2_ge : (p e₀) ^ 2 ≤ rivalSqSum p k_star :=
        Finset.single_le_sum (fun e _ => sq_nonneg (p e))
          (Finset.mem_erase.mpr ⟨he₀, Finset.mem_univ e₀⟩)
      have hdeg : agreePurity p k_star < p k_star :=
        (hpart1 hq_pos).2.2.2.mpr (lt_of_lt_of_le hsq hE2_ge)
      refine ⟨hdeg, fun hdom => ?_⟩
      have hpe0_pos : 0 < p e₀ := lt_of_lt_of_le hq_pos (le_of_lt (hdom k_star he₀.symm))
      have hA_pos : 0 < agreementProb p := (hpart1 hq_pos).1
      have hE2_e0_lt : rivalSqSum p e₀ < p e₀ * (1 - p e₀) := by
        have hsum_e0 : ∑ k ∈ Finset.univ.erase e₀, p k = 1 - p e₀ :=
          sum_rivals_eq_one_sub p hsum e₀
        rw [← hsum_e0, Finset.mul_sum]
        unfold rivalSqSum
        refine Finset.sum_lt_sum (fun k hk => ?_) ⟨k_star,
          Finset.mem_erase.mpr ⟨he₀.symm, Finset.mem_univ k_star⟩, ?_⟩
        · have hlt := hdom k (Finset.mem_erase.mp hk).1
          nlinarith [hp k]
        · have hlt := hdom k_star he₀.symm
          nlinarith
      have hdecomp_e0 := agreementProb_decomp p e₀
      have hdiff_e0 : agreePurity p e₀ - p e₀
          = p e₀ * (p e₀ * (1 - p e₀) - rivalSqSum p e₀) / agreementProb p := by
        unfold agreePurity
        rw [hdecomp_e0] at hA_pos ⊢
        field_simp [hA_pos.ne']
        ring
      have hpos : 0 < agreePurity p e₀ - p e₀ := by
        rw [hdiff_e0]
        exact div_pos (mul_pos hpe0_pos (sub_pos.mpr hE2_e0_lt)) hA_pos
      linarith
  · -- (c) Disagreement error-enrichment law
    intro K hK p hp hsum k_star
    dsimp only
    have hev := disagree_events_identities p hsum k_star
    refine ⟨hev.1, hev.2.1, hev.2.2.2, fun hD_pos => ?_⟩
    have hdecomp := agreementProb_decomp p k_star
    have hcond1 : (∑ k₁ : Fin K, ∑ k₂ : Fin K,
        if k₁ ≠ k₂ ∧ (k₁ ≠ k_star ∨ k₂ ≠ k_star) then p k₁ * p k₂ else 0)
        / (1 - agreementProb p) = 1 := by
      rw [hev.2.2.1, div_self hD_pos.ne']
    have hhalf_eq : disagreeErrorRate p k_star
        = 1 / 2 + ((1 - p k_star) ^ 2 - rivalSqSum p k_star) / (2 * (1 - agreementProb p)) := by
      unfold disagreeErrorRate
      rw [hdecomp] at hD_pos ⊢
      field_simp [hD_pos.ne']
      ring
    have hge_half : (1 / 2 : ℝ) ≤ disagreeErrorRate p k_star := by
      rw [hhalf_eq]
      have hnn := sub_nonneg.mpr (rivalSqSum_le_sq_one_sub p hp hsum k_star)
      have hdiv_nn : 0 ≤ ((1 - p k_star) ^ 2 - rivalSqSum p k_star) / (2 * (1 - agreementProb p)) :=
        div_nonneg hnn (by linarith)
      linarith
    have hgt_raw_half : 1 / 2 < p k_star → 1 - p k_star < disagreeErrorRate p k_star := fun hq => by
      linarith
    have henrich_eq : disagreeErrorRate p k_star - (1 - p k_star)
        = p k_star * (p k_star * (1 - p k_star) - rivalSqSum p k_star)
            / (1 - agreementProb p) := by
      unfold disagreeErrorRate
      rw [hdecomp] at hD_pos ⊢
      field_simp [hD_pos.ne']
      ring
    have hgt_raw_rq : maxRivalProb hK p k_star < p k_star → p k_star < 1 →
        1 - p k_star < disagreeErrorRate p k_star := by
      intro hrq hq1
      have hne : (Finset.univ.erase k_star).Nonempty := by
        rw [Finset.nonempty_iff_ne_empty]
        intro hempty
        have hcard := congrArg Finset.card hempty
        simp [Finset.card_erase_of_mem (Finset.mem_univ k_star), Fintype.card_fin] at hcard
        omega
      have hle_r : ∀ e, e ≠ k_star → p e ≤ maxRivalProb hK p k_star := fun e he =>
        Finset.le_sup' p (Finset.mem_erase.mpr ⟨he, Finset.mem_univ e⟩)
      have hr_nn : 0 ≤ maxRivalProb hK p k_star := by
        rcases hne with ⟨e, he⟩
        exact le_trans (hp e) (hle_r e (Finset.mem_erase.mp he).1)
      have hq_pos : 0 < p k_star := lt_of_le_of_lt hr_nn hrq
      have h1mq_pos : 0 < 1 - p k_star := by linarith
      have hE2_le : rivalSqSum p k_star ≤ maxRivalProb hK p k_star * (1 - p k_star) := by
        rw [← sum_rivals_eq_one_sub p hsum k_star, Finset.mul_sum]
        unfold rivalSqSum
        refine Finset.sum_le_sum fun e he => ?_
        nlinarith [hp e, hle_r e (Finset.mem_erase.mp he).1]
      have hE2_lt : rivalSqSum p k_star < p k_star * (1 - p k_star) :=
        lt_of_le_of_lt hE2_le (mul_lt_mul_of_pos_right hrq h1mq_pos)
      have hpos : 0 < disagreeErrorRate p k_star - (1 - p k_star) := by
        rw [henrich_eq]
        exact div_pos (mul_pos hq_pos (sub_pos.mpr hE2_lt)) hD_pos
      linarith
    exact ⟨hcond1, hhalf_eq, hge_half, hgt_raw_half, henrich_eq, hgt_raw_rq⟩
  · -- (d1) Spine rooting into competing_basin_shifted_goldilocks_escape, MotherPrimitive, & BridgeLohe
    intro K hK p hp hsum k_star
    dsimp only
    intro hrq hq1
    have hne : (Finset.univ.erase k_star).Nonempty := by
      rw [Finset.nonempty_iff_ne_empty]
      intro hempty
      have hcard := congrArg Finset.card hempty
      simp [Finset.card_erase_of_mem (Finset.mem_univ k_star), Fintype.card_fin] at hcard
      omega
    have hle_r : ∀ e, e ≠ k_star → p e ≤ maxRivalProb hK p k_star := fun e he =>
      Finset.le_sup' p (Finset.mem_erase.mpr ⟨he, Finset.mem_univ e⟩)
    have hr_nn : 0 ≤ maxRivalProb hK p k_star := by
      rcases hne with ⟨e, he⟩
      exact le_trans (hp e) (hle_r e (Finset.mem_erase.mp he).1)
    have hq_pos : 0 < p k_star := lt_of_le_of_lt hr_nn hrq
    have h1mq_pos : 0 < 1 - p k_star := by linarith
    have hKm1_pos : (0 : ℝ) < (K : ℝ) - 1 := by
      have hK2 : (2 : ℝ) ≤ (K : ℝ) := by exact_mod_cast hK
      linarith
    have hE2_pos : 0 < rivalSqSum p k_star := by
      have hvar := rivalSqSum_variance_identity hK p hsum k_star
      have hnn : 0 ≤ ∑ e ∈ Finset.univ.erase k_star,
          (p e - (1 - p k_star) / ((K : ℝ) - 1)) ^ 2 :=
        Finset.sum_nonneg fun _ _ => sq_nonneg _
      have hlb : 0 < (1 - p k_star) ^ 2 / ((K : ℝ) - 1) := div_pos (sq_pos_of_pos h1mq_pos) hKm1_pos
      linarith
    have hE2_le : rivalSqSum p k_star ≤ maxRivalProb hK p k_star * (1 - p k_star) := by
      rw [← sum_rivals_eq_one_sub p hsum k_star, Finset.mul_sum]
      unfold rivalSqSum
      refine Finset.sum_le_sum fun e he => ?_
      nlinarith [hp e, hle_r e (Finset.mem_erase.mp he).1]
    have hE2_lt : rivalSqSum p k_star < p k_star * (1 - p k_star) :=
      lt_of_le_of_lt hE2_le (mul_lt_mul_of_pos_right hrq h1mq_pos)
    have hw_pos : 0 < rivalSqSum p k_star / (p k_star) ^ 2 := div_pos hE2_pos (sq_pos_of_pos hq_pos)
    have hw_lt : rivalSqSum p k_star / (p k_star) ^ 2 < (1 - p k_star) / p k_star := by
      rw [div_lt_div_iff₀ (sq_pos_of_pos hq_pos) hq_pos]
      nlinarith
    refine ⟨hw_pos, hw_lt, ?_, ?_⟩
    · intro D z_pos z_err hzp hze hc0 hc1
      set c := dotProduct z_pos z_err
      have hdiff_eq : ∀ w : ℝ,
          competingBasinEnergy w 0 z_pos z_err z_err
            - competingBasinEnergy w 0 z_pos z_err z_pos
            = ((1 - w) / 2) * (1 - c ^ 2) := by
        intro w
        have hcomp_err : competingBasinEnergy w 0 z_pos z_err z_err = -(w + c ^ 2) / 2 := by
          unfold competingBasinEnergy
          rw [hze]; ring
        have hcomp_pos : competingBasinEnergy w 0 z_pos z_err z_pos = -(1 + w * c ^ 2) / 2 := by
          unfold competingBasinEnergy
          rw [hzp, dotProduct_comm z_err z_pos]; ring
        rw [hcomp_err, hcomp_pos]
        ring
      have h1mc2_pos : 0 < 1 - c ^ 2 := by nlinarith
      refine ⟨by linarith, ?_, ?_, ?_⟩
      · rw [hdiff_eq, hdiff_eq]
        nlinarith
      · intro hw_a hw_r
        have hcb_raw := (competing_basin_shifted_goldilocks_escape.1
          ((1 - p k_star) / p k_star) z_pos z_err hzp hze hc0 hc1).2.2.2 hw_r
        have hflip : competingBasinEnergy (rivalSqSum p k_star / (p k_star) ^ 2) 0 z_pos z_err z_pos
            < competingBasinEnergy (rivalSqSum p k_star / (p k_star) ^ 2) 0 z_pos z_err z_err := by
          have hgap := hdiff_eq (rivalSqSum p k_star / (p k_star) ^ 2)
          nlinarith
        exact ⟨hcb_raw.1, hflip⟩
      · intro α_ctrl z
        exact competing_basin_shifted_goldilocks_escape.2.2.1
          (rivalSqSum p k_star / (p k_star) ^ 2) α_ctrl z_pos z_err z
    · intro α_ctrl q_pos q_err q_s hq_s
      have hc2 := competing_basin_shifted_goldilocks_escape.2.2.2
        (rivalSqSum p k_star / (p k_star) ^ 2) α_ctrl q_pos q_err q_s hq_s
      exact ⟨hc2.2.1, hc2.2.2.1, hc2.2.2.2.1⟩
  · -- (d2) Concrete rational witnesses
    have hsc_nn : ∀ k : Fin 6, 0 ≤ scWitnessDist k := by
      intro k; fin_cases k <;> (simp [scWitnessDist]; norm_num)
    have hsc_sum : ∑ k : Fin 6, scWitnessDist k = 1 := by
      simp [Fin.sum_univ_six, scWitnessDist]; norm_num
    have hsc_A : agreementProb scWitnessDist = 49 / 125 := by
      simp [agreementProb, Fin.sum_univ_six, scWitnessDist]; norm_num
    have hsc_pur : agreePurity scWitnessDist 0 = 45 / 49 := by
      unfold agreePurity; rw [hsc_A]; simp [scWitnessDist]; norm_num
    have hsc_E2 : rivalSqSum scWitnessDist 0 = 4 / 125 := by
      have h := agreementProb_decomp scWitnessDist 0
      rw [hsc_A] at h
      simp [scWitnessDist] at h
      linarith
    have hsc_dis : disagreeErrorRate scWitnessDist 0 = 23 / 38 := by
      unfold disagreeErrorRate; rw [hsc_A, hsc_E2]; simp [scWitnessDist]; norm_num
    have hbc_nn : ∀ k : Fin 3, 0 ≤ biasConverseDist k := by
      intro k; fin_cases k <;> (simp [biasConverseDist]; try norm_num)
    have hbc_sum : ∑ k : Fin 3, biasConverseDist k = 1 := by
      simp [Fin.sum_univ_three, biasConverseDist]; norm_num
    have hbc_A : agreementProb biasConverseDist = 7 / 18 := by
      simp [agreementProb, Fin.sum_univ_three, biasConverseDist]; norm_num
    have hbc_p0 : agreePurity biasConverseDist 0 = 2 / 7 := by
      unfold agreePurity; rw [hbc_A]; simp [biasConverseDist]; norm_num
    have hbc_p1 : agreePurity biasConverseDist 1 = 9 / 14 := by
      unfold agreePurity; rw [hbc_A]; simp [biasConverseDist]; norm_num
    have hcf_nn : ∀ k : Fin 6, 0 ≤ captureFlipDist k := by
      intro k; fin_cases k <;> (simp [captureFlipDist]; norm_num)
    have hcf_sum : ∑ k : Fin 6, captureFlipDist k = 1 := by
      simp [Fin.sum_univ_six, captureFlipDist]; norm_num
    have hcf_A : agreementProb captureFlipDist = 29 / 125 := by
      simp [agreementProb, Fin.sum_univ_six, captureFlipDist]; norm_num
    have hcf_E2 : rivalSqSum captureFlipDist 0 = 9 / 125 := by
      have h := agreementProb_decomp captureFlipDist 0
      rw [hcf_A] at h
      simp [captureFlipDist] at h
      linarith
    have hcf_raw : (1 - captureFlipDist 0) / captureFlipDist 0 = 3 / 2 := by
      simp [captureFlipDist]; norm_num
    have hcf_agree : rivalSqSum captureFlipDist 0 / (captureFlipDist 0) ^ 2 = 9 / 20 := by
      rw [hcf_E2]; simp [captureFlipDist]; norm_num
    exact ⟨hsc_nn, hsc_sum, hsc_A, hsc_pur, by linarith, hsc_dis, by linarith,
      hbc_nn, hbc_sum, hbc_p0, by linarith, hbc_p1, by linarith,
      hcf_nn, hcf_sum, hcf_raw, hcf_agree⟩

end SelfConsistencyPurity

/-! ============================================================================
    SECTION 3 — UNSUPERVISED TRANSITION-GRAPH EQUIVARIANT FIBER LAW
    ============================================================================ -/

section UnsupervisedEquivariantFiber

/-- Induced fiber transport operator `R_P = Zᵀ * P * Z` on a `d`-dimensional orthonormal fiber. -/
def fiberTransport {N d : ℕ}
    (Z : Matrix (Fin N) (Fin d) ℝ) (P : Matrix (Fin N) (Fin N) ℝ) : Matrix (Fin d) (Fin d) ℝ :=
  Zᵀ * P * Z

/-- Cayley transition-graph adjacency matrix for a finite group `G` and generator subset `S`:
  `W_S(x, y) = ∑ s ∈ S, 1[y = x * s]`. -/
def cayleyAdj {G : Type*} [Group G] [Fintype G] [DecidableEq G] (S : Finset G) :
    Matrix G G ℝ :=
  Matrix.of fun x y => ∑ s ∈ S, if y = x * s then (1 : ℝ) else 0

/-- Left-translation permutation matrix `(L_g)_{x, y} = 1[x = g * y]` on a finite group `G`. -/
def leftTransMat {G : Type*} [Group G] [Fintype G] [DecidableEq G] (g : G) :
    Matrix G G ℝ :=
  Matrix.of fun x y => if x = g * y then (1 : ℝ) else 0

/-- Concrete `D_4` (`N = 8`) left-multiplication permutation matrix for the 90° rotation generator `r`
under indexing `0..3 ↔ r^0..r^3`, `4..7 ↔ s r^0..s r^3`. -/
def d4RotPerm : Fin 8 → Fin 8
  | ⟨0, _⟩ => ⟨1, by omega⟩
  | ⟨1, _⟩ => ⟨2, by omega⟩
  | ⟨2, _⟩ => ⟨3, by omega⟩
  | ⟨3, _⟩ => ⟨0, by omega⟩
  | ⟨4, _⟩ => ⟨7, by omega⟩
  | ⟨5, _⟩ => ⟨4, by omega⟩
  | ⟨6, _⟩ => ⟨5, by omega⟩
  | ⟨7, _⟩ => ⟨6, by omega⟩

/-- Concrete `D_4` (`N = 8`) left-multiplication permutation matrix for the reflection generator `s`. -/
def d4ReflPerm : Fin 8 → Fin 8
  | ⟨0, _⟩ => ⟨4, by omega⟩
  | ⟨1, _⟩ => ⟨5, by omega⟩
  | ⟨2, _⟩ => ⟨6, by omega⟩
  | ⟨3, _⟩ => ⟨7, by omega⟩
  | ⟨4, _⟩ => ⟨0, by omega⟩
  | ⟨5, _⟩ => ⟨1, by omega⟩
  | ⟨6, _⟩ => ⟨2, by omega⟩
  | ⟨7, _⟩ => ⟨3, by omega⟩

/-- Permutation matrix of `d4RotPerm` on `Fin 8`. -/
def d4RotMat : Matrix (Fin 8) (Fin 8) ℝ :=
  Matrix.of fun x y => if x = d4RotPerm y then 1 else 0

/-- Permutation matrix of `d4ReflPerm` on `Fin 8`. -/
def d4ReflMat : Matrix (Fin 8) (Fin 8) ℝ :=
  Matrix.of fun x y => if x = d4ReflPerm y then 1 else 0

/-- Right-multiplication by `r` on `D_4` (`0..3 ↔ r^0..r^3`, `4..7 ↔ s r^0..s r^3`). -/
def d4RightR : Fin 8 → Fin 8
  | ⟨0, _⟩ => ⟨1, by omega⟩
  | ⟨1, _⟩ => ⟨2, by omega⟩
  | ⟨2, _⟩ => ⟨3, by omega⟩
  | ⟨3, _⟩ => ⟨0, by omega⟩
  | ⟨4, _⟩ => ⟨5, by omega⟩
  | ⟨5, _⟩ => ⟨6, by omega⟩
  | ⟨6, _⟩ => ⟨7, by omega⟩
  | ⟨7, _⟩ => ⟨4, by omega⟩

/-- Right-multiplication by `r^3` on `D_4`. -/
def d4RightR3 : Fin 8 → Fin 8
  | ⟨0, _⟩ => ⟨3, by omega⟩
  | ⟨1, _⟩ => ⟨0, by omega⟩
  | ⟨2, _⟩ => ⟨1, by omega⟩
  | ⟨3, _⟩ => ⟨2, by omega⟩
  | ⟨4, _⟩ => ⟨7, by omega⟩
  | ⟨5, _⟩ => ⟨4, by omega⟩
  | ⟨6, _⟩ => ⟨5, by omega⟩
  | ⟨7, _⟩ => ⟨6, by omega⟩

/-- Right-multiplication by `s` on `D_4`. -/
def d4RightS : Fin 8 → Fin 8
  | ⟨0, _⟩ => ⟨4, by omega⟩
  | ⟨1, _⟩ => ⟨7, by omega⟩
  | ⟨2, _⟩ => ⟨6, by omega⟩
  | ⟨3, _⟩ => ⟨5, by omega⟩
  | ⟨4, _⟩ => ⟨0, by omega⟩
  | ⟨5, _⟩ => ⟨3, by omega⟩
  | ⟨6, _⟩ => ⟨2, by omega⟩
  | ⟨7, _⟩ => ⟨1, by omega⟩

/-- Symmetric Cayley adjacency matrix of `D_4` for generating set `{r, r^3, s}` on `Fin 8`. -/
def d4CayleyW : Matrix (Fin 8) (Fin 8) ℝ :=
  Matrix.of fun x y =>
    (if y = d4RightR x then 1 else 0) +
    (if y = d4RightR3 x then 1 else 0) +
    (if y = d4RightS x then 1 else 0)

/-- Orthonormal-column (`8 × 2`) unsupervised spectral eigenspace (`W * Z = Z`, `Zᵀ * Z = 1`)
of the `D_4` Cayley transition graph. -/
noncomputable def d4FiberZ : Matrix (Fin 8) (Fin 2) ℝ :=
  !![1 / 2, 0;
     0, 1 / 2;
     -(1 / 2), 0;
     0, -(1 / 2);
     1 / 2, 0;
     0, -(1 / 2);
     -(1 / 2), 0;
     0, 1 / 2]

/-- `SU(2) ≅ S³` double-cover generator `u_r = (1/√2)(1 + i)` realizing `R_r` by conjugation on
`span {j, k} ⊂ Im ℍ`. -/
noncomputable def d4SpinUr : ℍ := ⟨1 / Real.sqrt 2, 1 / Real.sqrt 2, 0, 0⟩

/-- `SU(2) ≅ S³` double-cover generator `u_s = j` realizing `R_s` by conjugation on
`span {j, k} ⊂ Im ℍ`. -/
def d4SpinUs : ℍ := ⟨0, 0, 1, 0⟩

/-- Pure imaginary `(j, k)`-plane quaternion `y·j + z·k : ℍ`. -/
def pureJKQuat (y z : ℝ) : ℍ := ⟨0, 0, y, z⟩

private def d4RotInv : Fin 8 → Fin 8
  | ⟨0, _⟩ => ⟨3, by omega⟩
  | ⟨1, _⟩ => ⟨0, by omega⟩
  | ⟨2, _⟩ => ⟨1, by omega⟩
  | ⟨3, _⟩ => ⟨2, by omega⟩
  | ⟨4, _⟩ => ⟨5, by omega⟩
  | ⟨5, _⟩ => ⟨6, by omega⟩
  | ⟨6, _⟩ => ⟨7, by omega⟩
  | ⟨7, _⟩ => ⟨4, by omega⟩

private lemma permMat_laws {N : ℕ} (π π_inv : Fin N → Fin N)
    (hl : ∀ x, π_inv (π x) = x) (hr : ∀ x, π (π_inv x) = x) :
    let P : Matrix (Fin N) (Fin N) ℝ := Matrix.of fun x y => if x = π y then 1 else 0
    IsOrthogonal P ∧
    (∀ {K : ℕ} (M : Matrix (Fin N) (Fin K) ℝ) (i : Fin N) (j : Fin K),
      (P * M) i j = M (π_inv i) j) ∧
    (∀ (M : Matrix (Fin N) (Fin N) ℝ) (i j : Fin N),
      (P * M * Pᵀ) i j = M (π_inv i) (π_inv j)) ∧
    (∀ {d : ℕ} (Z : Matrix (Fin N) (Fin d) ℝ) (a b : Fin d),
      fiberTransport Z P a b = ∑ y : Fin N, Z (π y) a * Z y b) := by
  dsimp only
  set P : Matrix (Fin N) (Fin N) ℝ := Matrix.of fun x y => if x = π y then 1 else 0
  have hiff : ∀ x y : Fin N, x = π y ↔ y = π_inv x := fun x y =>
    ⟨fun h => by rw [h, hl], fun h => by rw [h, hr]⟩
  have hPtP : Pᵀ * P = 1 := by
    ext u v
    simp only [Matrix.mul_apply, Matrix.transpose_apply, P, Matrix.of_apply, Matrix.one_apply]
    have hpt : ∀ x : Fin N, (if x = π u then (1 : ℝ) else 0) * (if x = π v then 1 else 0)
        = if x = π u then (if π u = π v then 1 else 0) else 0 := by
      intro x; by_cases h : x = π u
      · subst h; split_ifs <;> simp
      · simp [h]
    simp_rw [hpt, Finset.sum_ite_eq']
    simp only [Finset.mem_univ, ↓reduceIte]
    have hinj : π u = π v ↔ u = v :=
      ⟨fun h => by simpa [hl] using congrArg π_inv h, fun h => by rw [h]⟩
    simp [hinj]
  have hPPt : P * Pᵀ = 1 := by
    ext x y
    simp only [Matrix.mul_apply, Matrix.transpose_apply, P, Matrix.of_apply, Matrix.one_apply]
    have hpt : ∀ u : Fin N, (if x = π u then (1 : ℝ) else 0) * (if y = π u then 1 else 0)
        = if u = π_inv x then (if y = x then 1 else 0) else 0 := by
      intro u
      by_cases h : u = π_inv x
      · subst h; simp [hr]
      · have hne : x ≠ π u := fun heq => h ((hiff x u).mp heq)
        simp [h, hne]
    simp_rw [hpt, Finset.sum_ite_eq']
    simp only [Finset.mem_univ, ↓reduceIte]
    by_cases hxy : x = y <;> simp [hxy, eq_comm]
  have hPM : ∀ {K : ℕ} (M : Matrix (Fin N) (Fin K) ℝ) (i : Fin N) (j : Fin K),
      (P * M) i j = M (π_inv i) j := by
    intro K M i j
    simp only [Matrix.mul_apply, P, Matrix.of_apply]
    have hpt : ∀ u : Fin N, (if i = π u then (1 : ℝ) else 0) * M u j
        = if u = π_inv i then M u j else 0 := by
      intro u
      by_cases h : u = π_inv i
      · subst h; simp [hr]
      · have hne : i ≠ π u := fun heq => h ((hiff i u).mp heq)
        simp [h, hne]
    simp_rw [hpt, Finset.sum_ite_eq']
    simp
  have hPMPt : ∀ (M : Matrix (Fin N) (Fin N) ℝ) (i j : Fin N),
      (P * M * Pᵀ) i j = M (π_inv i) (π_inv j) := by
    intro M i j
    rw [Matrix.mul_apply]
    have hpt : ∀ u : Fin N, (P * M) i u * Pᵀ u j
        = if u = π_inv j then M (π_inv i) u else 0 := by
      intro u
      rw [hPM M i u, Matrix.transpose_apply]
      simp only [P, Matrix.of_apply]
      by_cases h : u = π_inv j
      · subst h; simp [hr]
      · have hne : j ≠ π u := fun heq => h ((hiff j u).mp heq)
        simp [h, hne]
    simp_rw [hpt, Finset.sum_ite_eq']
    simp
  have htrans : ∀ {d : ℕ} (Z : Matrix (Fin N) (Fin d) ℝ) (a b : Fin d),
      fiberTransport Z P a b = ∑ y : Fin N, Z (π y) a * Z y b := by
    intro d Z a b
    unfold fiberTransport
    rw [Matrix.mul_assoc, Matrix.mul_apply]
    have hpt : ∀ x : Fin N, Zᵀ a x * (P * Z) x b = Z x a * Z (π_inv x) b := by
      intro x; rw [Matrix.transpose_apply, hPM Z x b]
    simp_rw [hpt]
    have hbij := Equiv.sum_comp ⟨π, π_inv, hl, hr⟩ (fun x : Fin N => Z x a * Z (π_inv x) b)
    rw [← hbij]
    refine Finset.sum_congr rfl fun y _ => ?_
    simp [hl]
  exact ⟨⟨hPtP, hPPt⟩, hPM, hPMPt, htrans⟩

private lemma fiber_orth_and_transport {N d : ℕ}
    {P : Matrix (Fin N) (Fin N) ℝ} (hP : IsOrthogonal P)
    {Z : Matrix (Fin N) (Fin d) ℝ} (hZ : Zᵀ * Z = 1)
    (hEquiv : P * (Z * Zᵀ) * Pᵀ = Z * Zᵀ) :
    let R := fiberTransport Z P
    P * Z = Z * R ∧
    IsOrthogonal R ∧
    fiberTransport Z Pᵀ = Rᵀ := by
  dsimp only
  set R := fiberTransport Z P
  have hEquiv' : Pᵀ * (Z * Zᵀ) * P = Z * Zᵀ := by
    calc Pᵀ * (Z * Zᵀ) * P
        = Pᵀ * (P * (Z * Zᵀ) * Pᵀ) * P := by rw [hEquiv]
      _ = (Pᵀ * P) * (Z * Zᵀ) * (Pᵀ * P) := by simp [Matrix.mul_assoc]
      _ = 1 * (Z * Zᵀ) * 1 := by rw [hP.1]
      _ = Z * Zᵀ := by simp
  have hRt : Rᵀ = Zᵀ * Pᵀ * Z := by
    simp [R, fiberTransport, Matrix.transpose_mul, Matrix.mul_assoc]
  have hRtR : Rᵀ * R = 1 := by
    calc Rᵀ * R
        = (Zᵀ * Pᵀ * Z) * (Zᵀ * P * Z) := by rw [hRt]; rfl
      _ = Zᵀ * (Pᵀ * (Z * Zᵀ) * P) * Z := by simp [Matrix.mul_assoc]
      _ = Zᵀ * (Z * Zᵀ) * Z := by rw [hEquiv']
      _ = (Zᵀ * Z) * (Zᵀ * Z) := by simp [Matrix.mul_assoc]
      _ = 1 * 1 := by rw [hZ]
      _ = 1 := by simp
  have hRRt : R * Rᵀ = 1 := by
    calc R * Rᵀ
        = (Zᵀ * P * Z) * (Zᵀ * Pᵀ * Z) := by rw [hRt]; rfl
      _ = Zᵀ * (P * (Z * Zᵀ) * Pᵀ) * Z := by simp [Matrix.mul_assoc]
      _ = Zᵀ * (Z * Zᵀ) * Z := by rw [hEquiv]
      _ = (Zᵀ * Z) * (Zᵀ * Z) := by simp [Matrix.mul_assoc]
      _ = 1 * 1 := by rw [hZ]
      _ = 1 := by simp
  have hX_sq : (P * Z - Z * R)ᵀ * (P * Z - Z * R) = 0 := by
    have h1 : (P * Z - Z * R)ᵀ * (P * Z - Z * R)
        = Zᵀ * (Pᵀ * P) * Z - (Zᵀ * Pᵀ * Z) * R - Rᵀ * (Zᵀ * P * Z) + Rᵀ * (Zᵀ * Z) * R := by
      simp only [Matrix.transpose_sub, Matrix.transpose_mul, Matrix.sub_mul, Matrix.mul_sub,
        Matrix.mul_assoc]
      abel
    rw [h1, hP.1, hZ, ← hRt]
    change Zᵀ * 1 * Z - Rᵀ * R - Rᵀ * R + Rᵀ * 1 * R = 0
    simp [hZ, hRtR]
  have hfrob : frobSq (P * Z - Z * R) = 0 := by
    rw [frobSq_eq_trace_transpose_mul, hX_sq, Matrix.trace_zero]
  have htrans : P * Z = Z * R := sub_eq_zero.mp ((frobSq_eq_zero_iff _).mp hfrob)
  exact ⟨htrans, ⟨hRtR, hRRt⟩, hRt.symm⟩

private lemma frobSq_orthonormal_left_mul {N d : ℕ}
    {Z : Matrix (Fin N) (Fin d) ℝ} (hZ : Zᵀ * Z = 1) (M : Matrix (Fin d) (Fin d) ℝ) :
    frobSq (Z * M) = frobSq M := by
  rw [frobSq_eq_trace_transpose_mul, frobSq_eq_trace_transpose_mul]
  have h1 : (Z * M)ᵀ * (Z * M) = Mᵀ * (Zᵀ * Z) * M := by
    simp [Matrix.transpose_mul, Matrix.mul_assoc]
  rw [h1, hZ, Matrix.mul_one]

private lemma leftTransMat_laws {G : Type*} [Group G] [Fintype G] [DecidableEq G]
    (S : Finset G) (g h : G) :
    (leftTransMat g)ᵀ * leftTransMat g = 1 ∧
    leftTransMat g * (leftTransMat g)ᵀ = 1 ∧
    leftTransMat (g * h) = leftTransMat g * leftTransMat h ∧
    leftTransMat g * cayleyAdj S * (leftTransMat g)ᵀ = cayleyAdj S ∧
    leftTransMat g * (cayleyAdj S + (cayleyAdj S)ᵀ) * (leftTransMat g)ᵀ
      = cayleyAdj S + (cayleyAdj S)ᵀ := by
  have hLtL : (leftTransMat g)ᵀ * leftTransMat g = 1 := by
    ext u v
    simp only [Matrix.mul_apply, Matrix.transpose_apply, leftTransMat, Matrix.of_apply,
      Matrix.one_apply]
    have hpt : ∀ x : G, (if x = g * u then (1 : ℝ) else 0) * (if x = g * v then 1 else 0)
        = if x = g * u then (if g * u = g * v then 1 else 0) else 0 := by
      intro x
      by_cases h1 : x = g * u
      · subst h1; split_ifs <;> simp
      · simp [h1]
    simp_rw [hpt, Finset.sum_ite_eq']
    simp [mul_right_inj]
  have hLLt : leftTransMat g * (leftTransMat g)ᵀ = 1 := by
    ext x y
    simp only [Matrix.mul_apply, Matrix.transpose_apply, leftTransMat, Matrix.of_apply,
      Matrix.one_apply]
    have hpt : ∀ u : G, (if x = g * u then (1 : ℝ) else 0) * (if y = g * u then 1 else 0)
        = if u = g⁻¹ * x then (if y = x then 1 else 0) else 0 := by
      intro u
      by_cases h1 : u = g⁻¹ * x
      · subst h1
        simp
      · have hne : x ≠ g * u := fun heq => h1 (by simp [heq])
        simp [h1, hne]
    simp_rw [hpt, Finset.sum_ite_eq']
    simp only [Finset.mem_univ, ↓reduceIte]
    by_cases hxy : x = y <;> simp [hxy, eq_comm]
  have hhom : leftTransMat (g * h) = leftTransMat g * leftTransMat h := by
    ext x z
    simp only [leftTransMat, Matrix.of_apply, Matrix.mul_apply]
    have hpt : ∀ y : G, (if x = g * y then (1 : ℝ) else 0) * (if y = h * z then 1 else 0)
        = if y = h * z then (if x = g * (h * z) then 1 else 0) else 0 := by
      intro y
      by_cases h1 : y = h * z
      · subst h1; split_ifs <;> simp
      · simp [h1]
    simp_rw [hpt, Finset.sum_ite_eq']
    simp [mul_assoc]
  have hequiv : leftTransMat g * cayleyAdj S * (leftTransMat g)ᵀ = cayleyAdj S := by
    ext x y
    simp only [Matrix.mul_apply, Matrix.transpose_apply, leftTransMat, Matrix.of_apply]
    have hinner : ∀ v : G,
        (∑ u : G, (if x = g * u then (1 : ℝ) else 0) * cayleyAdj S u v)
          = cayleyAdj S (g⁻¹ * x) v := by
      intro v
      have hpt : ∀ u : G, (if x = g * u then (1 : ℝ) else 0) * cayleyAdj S u v
          = if u = g⁻¹ * x then cayleyAdj S u v else 0 := by
        intro u
        by_cases h1 : u = g⁻¹ * x
        · subst h1; simp
        · have hne : x ≠ g * u := fun heq => h1 (by simp [heq])
          simp [h1, hne]
      simp_rw [hpt, Finset.sum_ite_eq']
      simp
    simp_rw [hinner]
    have houter : ∀ v : G,
        cayleyAdj S (g⁻¹ * x) v * (if y = g * v then (1 : ℝ) else 0)
          = if v = g⁻¹ * y then cayleyAdj S (g⁻¹ * x) v else 0 := by
      intro v
      by_cases h1 : v = g⁻¹ * y
      · subst h1; simp
      · have hne : y ≠ g * v := fun heq => h1 (by simp [heq])
        simp [h1, hne]
    simp_rw [houter, Finset.sum_ite_eq']
    simp only [Finset.mem_univ, ↓reduceIte, cayleyAdj, Matrix.of_apply]
    refine Finset.sum_congr rfl fun s _ => ?_
    have hiff : g⁻¹ * y = g⁻¹ * x * s ↔ y = x * s := by
      rw [mul_assoc, mul_right_inj]
    simp [hiff]
  have hequiv_t : leftTransMat g * (cayleyAdj S)ᵀ * (leftTransMat g)ᵀ = (cayleyAdj S)ᵀ := by
    have h := congrArg Matrix.transpose hequiv
    simpa [Matrix.transpose_mul, Matrix.mul_assoc] using h
  have hsym : leftTransMat g * (cayleyAdj S + (cayleyAdj S)ᵀ) * (leftTransMat g)ᵀ
      = cayleyAdj S + (cayleyAdj S)ᵀ := by
    rw [Matrix.mul_add, Matrix.add_mul, hequiv, hequiv_t]
  exact ⟨hLtL, hLLt, hhom, hequiv, hsym⟩

private lemma d4CayleyW_mul_apply {d : ℕ} (Z : Matrix (Fin 8) (Fin d) ℝ) (i : Fin 8) (j : Fin d) :
    (d4CayleyW * Z) i j = Z (d4RightR i) j + Z (d4RightR3 i) j + Z (d4RightS i) j := by
  rw [Matrix.mul_apply]
  have hpt : ∀ y : Fin 8, d4CayleyW i y * Z y j
      = (if y = d4RightR i then Z y j else 0) +
        (if y = d4RightR3 i then Z y j else 0) +
        (if y = d4RightS i then Z y j else 0) := by
    intro y
    simp only [d4CayleyW, Matrix.of_apply, add_mul, ite_mul, one_mul, zero_mul]
  simp_rw [hpt, Finset.sum_add_distrib, Finset.sum_ite_eq']
  simp

private lemma d4CayleyW_equiv_of_commute (π π_inv : Fin 8 → Fin 8)
    (hl : ∀ x, π_inv (π x) = x) (hr : ∀ x, π (π_inv x) = x)
    (hcR : ∀ x, d4RightR (π_inv x) = π_inv (d4RightR x))
    (hcR3 : ∀ x, d4RightR3 (π_inv x) = π_inv (d4RightR3 x))
    (hcS : ∀ x, d4RightS (π_inv x) = π_inv (d4RightS x)) :
    let P : Matrix (Fin 8) (Fin 8) ℝ := Matrix.of fun x y => if x = π y then 1 else 0
    P * d4CayleyW * Pᵀ = d4CayleyW := by
  dsimp only
  have hlaw := (permMat_laws π π_inv hl hr).2.2.1
  have hinj : ∀ a b : Fin 8, π_inv a = π_inv b ↔ a = b := fun a b =>
    ⟨fun h => by simpa [hr] using congrArg π h, fun h => by rw [h]⟩
  ext i j
  rw [hlaw d4CayleyW i j]
  simp only [d4CayleyW, Matrix.of_apply, hcR, hcR3, hcS, hinj]

private lemma d4_cayley_witness_proof :
    let R_r := fiberTransport d4FiberZ d4RotMat
    let R_s := fiberTransport d4FiberZ d4ReflMat
    d4FiberZᵀ * d4FiberZ = 1 ∧
    d4CayleyW * d4FiberZ = d4FiberZ ∧
    IsOrthogonal d4RotMat ∧ IsOrthogonal d4ReflMat ∧
    d4RotMat * d4CayleyW * d4RotMatᵀ = d4CayleyW ∧
    d4ReflMat * d4CayleyW * d4ReflMatᵀ = d4CayleyW ∧
    d4RotMat * (d4FiberZ * d4FiberZᵀ) * d4RotMatᵀ = d4FiberZ * d4FiberZᵀ ∧
    d4ReflMat * (d4FiberZ * d4FiberZᵀ) * d4ReflMatᵀ = d4FiberZ * d4FiberZᵀ ∧
    R_r = !![0, -1; 1, 0] ∧ R_s = !![1, 0; 0, -1] ∧
    frobSq (R_r * R_s - R_s * R_r) = 8 ∧
    frobSq ((d4RotMat * d4ReflMat - d4ReflMat * d4RotMat) * d4FiberZ) = 8 ∧
    0 < frobNorm (R_r * R_s - R_s * R_r) ∧
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 8) (R_r * R_s)ᵀ)
        ![embedRectToComplex ((d4RotMat * d4ReflMat) * d4FiberZ)ᵀ, embedRectToComplex d4FiberZᵀ]
      = -2 ∧
    motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 8) (R_s * R_r)ᵀ)
        ![embedRectToComplex ((d4RotMat * d4ReflMat) * d4FiberZ)ᵀ, embedRectToComplex d4FiberZᵀ]
      = 2 ∧
    ‖d4SpinUr‖ = 1 ∧ ‖d4SpinUs‖ = 1 ∧
    (∀ y z : ℝ,
      d4SpinUr * pureJKQuat y z * star d4SpinUr
        = pureJKQuat ((R_r *ᵥ ![y, z]) 0) ((R_r *ᵥ ![y, z]) 1) ∧
      d4SpinUs * pureJKQuat y z * star d4SpinUs
        = pureJKQuat ((R_s *ᵥ ![y, z]) 0) ((R_s *ᵥ ![y, z]) 1)) ∧
    (∃ hq_same : ∀ i : Fin 2, ‖(![d4SpinUr * d4SpinUs, d4SpinUr * d4SpinUs] : Fin 2 → ℍ) i‖ = 1,
      SpineSU2.su2Energy procrustesBondCoupling
        (SpineSU2.ofQuat ![d4SpinUr * d4SpinUs, d4SpinUr * d4SpinUs] hq_same (fun _ => 1)) = -2) ∧
    (∃ hq_swap : ∀ i : Fin 2, ‖(![d4SpinUr * d4SpinUs, d4SpinUs * d4SpinUr] : Fin 2 → ℍ) i‖ = 1,
      SpineSU2.su2Energy procrustesBondCoupling
        (SpineSU2.ofQuat ![d4SpinUr * d4SpinUs, d4SpinUs * d4SpinUr] hq_swap (fun _ => 1)) = 0) := by
  dsimp only
  have hrot_laws := permMat_laws d4RotPerm d4RotInv (by decide) (by decide)
  have hrefl_laws := permMat_laws d4ReflPerm d4ReflPerm (by decide) (by decide)
  have hZ_orth : d4FiberZᵀ * d4FiberZ = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      (simp [d4FiberZ, Matrix.mul_apply, Fin.sum_univ_eight]; try norm_num)
  have hWZ : d4CayleyW * d4FiberZ = d4FiberZ := by
    ext i j
    rw [d4CayleyW_mul_apply]
    fin_cases i <;> fin_cases j <;>
      (simp [d4RightR, d4RightR3, d4RightS, d4FiberZ]; try norm_num)
  have hPr_orth : IsOrthogonal d4RotMat := hrot_laws.1
  have hPs_orth : IsOrthogonal d4ReflMat := hrefl_laws.1
  have hPrW : d4RotMat * d4CayleyW * d4RotMatᵀ = d4CayleyW :=
    d4CayleyW_equiv_of_commute d4RotPerm d4RotInv
      (by decide) (by decide) (by decide) (by decide) (by decide)
  have hPsW : d4ReflMat * d4CayleyW * d4ReflMatᵀ = d4CayleyW :=
    d4CayleyW_equiv_of_commute d4ReflPerm d4ReflPerm
      (by decide) (by decide) (by decide) (by decide) (by decide)
  have hRr_eq : fiberTransport d4FiberZ d4RotMat = !![0, -1; 1, 0] := by
    ext i j
    rw [d4RotMat, hrot_laws.2.2.2 d4FiberZ i j]
    fin_cases i <;> fin_cases j <;>
      (simp [d4FiberZ, d4RotPerm, Fin.sum_univ_eight]; try norm_num)
  have hRs_eq : fiberTransport d4FiberZ d4ReflMat = !![1, 0; 0, -1] := by
    ext i j
    rw [d4ReflMat, hrefl_laws.2.2.2 d4FiberZ i j]
    fin_cases i <;> fin_cases j <;>
      (simp [d4FiberZ, d4ReflPerm, Fin.sum_univ_eight]; try norm_num)
  have hPrZ : d4RotMat * d4FiberZ = d4FiberZ * fiberTransport d4FiberZ d4RotMat := by
    rw [hRr_eq]
    ext i j
    rw [d4RotMat, hrot_laws.2.1 d4FiberZ i j]
    fin_cases i <;> fin_cases j <;>
      (simp [d4RotInv, d4FiberZ, Matrix.mul_apply, Fin.sum_univ_two]; try norm_num)
  have hPsZ : d4ReflMat * d4FiberZ = d4FiberZ * fiberTransport d4FiberZ d4ReflMat := by
    rw [hRs_eq]
    ext i j
    rw [d4ReflMat, hrefl_laws.2.1 d4FiberZ i j]
    fin_cases i <;> fin_cases j <;>
      (simp [d4ReflPerm, d4FiberZ, Matrix.mul_apply, Fin.sum_univ_two]; try norm_num)
  have hRr_orth : IsOrthogonal (fiberTransport d4FiberZ d4RotMat) := by
    rw [hRr_eq]
    constructor <;> (ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply])
  have hRs_orth : IsOrthogonal (fiberTransport d4FiberZ d4ReflMat) := by
    rw [hRs_eq]
    constructor <;> (ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply])
  have hPrG : d4RotMat * (d4FiberZ * d4FiberZᵀ) * d4RotMatᵀ = d4FiberZ * d4FiberZᵀ := by
    calc d4RotMat * (d4FiberZ * d4FiberZᵀ) * d4RotMatᵀ
        = (d4RotMat * d4FiberZ) * (d4RotMat * d4FiberZ)ᵀ := by
            simp [Matrix.transpose_mul, Matrix.mul_assoc]
      _ = (d4FiberZ * fiberTransport d4FiberZ d4RotMat)
            * (d4FiberZ * fiberTransport d4FiberZ d4RotMat)ᵀ := by rw [hPrZ]
      _ = d4FiberZ * (fiberTransport d4FiberZ d4RotMat
            * (fiberTransport d4FiberZ d4RotMat)ᵀ) * d4FiberZᵀ := by
            simp [Matrix.transpose_mul, Matrix.mul_assoc]
      _ = d4FiberZ * (1 : Matrix (Fin 2) (Fin 2) ℝ) * d4FiberZᵀ := by rw [hRr_orth.2]
      _ = d4FiberZ * d4FiberZᵀ := by simp
  have hPsG : d4ReflMat * (d4FiberZ * d4FiberZᵀ) * d4ReflMatᵀ = d4FiberZ * d4FiberZᵀ := by
    calc d4ReflMat * (d4FiberZ * d4FiberZᵀ) * d4ReflMatᵀ
        = (d4ReflMat * d4FiberZ) * (d4ReflMat * d4FiberZ)ᵀ := by
            simp [Matrix.transpose_mul, Matrix.mul_assoc]
      _ = (d4FiberZ * fiberTransport d4FiberZ d4ReflMat)
            * (d4FiberZ * fiberTransport d4FiberZ d4ReflMat)ᵀ := by rw [hPsZ]
      _ = d4FiberZ * (fiberTransport d4FiberZ d4ReflMat
            * (fiberTransport d4FiberZ d4ReflMat)ᵀ) * d4FiberZᵀ := by
            simp [Matrix.transpose_mul, Matrix.mul_assoc]
      _ = d4FiberZ * (1 : Matrix (Fin 2) (Fin 2) ℝ) * d4FiberZᵀ := by rw [hRs_orth.2]
      _ = d4FiberZ * d4FiberZᵀ := by simp
  have hcomm_sq : frobSq (fiberTransport d4FiberZ d4RotMat * fiberTransport d4FiberZ d4ReflMat
      - fiberTransport d4FiberZ d4ReflMat * fiberTransport d4FiberZ d4RotMat) = 8 := by
    rw [hRr_eq, hRs_eq]
    simp [frobSq, Fin.sum_univ_two]
    norm_num
  have hcomm_PZ_sq :
      frobSq ((d4RotMat * d4ReflMat - d4ReflMat * d4RotMat) * d4FiberZ) = 8 := by
    have hcomm_mat : (d4RotMat * d4ReflMat - d4ReflMat * d4RotMat) * d4FiberZ
        = d4FiberZ * (fiberTransport d4FiberZ d4RotMat * fiberTransport d4FiberZ d4ReflMat
            - fiberTransport d4FiberZ d4ReflMat * fiberTransport d4FiberZ d4RotMat) := by
      have h1 : (d4RotMat * d4ReflMat) * d4FiberZ
          = d4FiberZ * (fiberTransport d4FiberZ d4RotMat * fiberTransport d4FiberZ d4ReflMat) := by
        calc (d4RotMat * d4ReflMat) * d4FiberZ
            = d4RotMat * (d4ReflMat * d4FiberZ) := by rw [Matrix.mul_assoc]
          _ = d4RotMat * (d4FiberZ * fiberTransport d4FiberZ d4ReflMat) := by rw [hPsZ]
          _ = (d4RotMat * d4FiberZ) * fiberTransport d4FiberZ d4ReflMat := by rw [Matrix.mul_assoc]
          _ = (d4FiberZ * fiberTransport d4FiberZ d4RotMat) * fiberTransport d4FiberZ d4ReflMat := by rw [hPrZ]
          _ = d4FiberZ * (fiberTransport d4FiberZ d4RotMat * fiberTransport d4FiberZ d4ReflMat) := by rw [Matrix.mul_assoc]
      have h2 : (d4ReflMat * d4RotMat) * d4FiberZ
          = d4FiberZ * (fiberTransport d4FiberZ d4ReflMat * fiberTransport d4FiberZ d4RotMat) := by
        calc (d4ReflMat * d4RotMat) * d4FiberZ
            = d4ReflMat * (d4RotMat * d4FiberZ) := by rw [Matrix.mul_assoc]
          _ = d4ReflMat * (d4FiberZ * fiberTransport d4FiberZ d4RotMat) := by rw [hPrZ]
          _ = (d4ReflMat * d4FiberZ) * fiberTransport d4FiberZ d4RotMat := by rw [Matrix.mul_assoc]
          _ = (d4FiberZ * fiberTransport d4FiberZ d4ReflMat) * fiberTransport d4FiberZ d4RotMat := by rw [hPsZ]
          _ = d4FiberZ * (fiberTransport d4FiberZ d4ReflMat * fiberTransport d4FiberZ d4RotMat) := by rw [Matrix.mul_assoc]
      rw [Matrix.sub_mul, Matrix.mul_sub, h1, h2]
    rw [hcomm_mat, frobSq_orthonormal_left_mul hZ_orth, hcomm_sq]
  have hcomm_norm_pos :
      0 < frobNorm (fiberTransport d4FiberZ d4RotMat * fiberTransport d4FiberZ d4ReflMat
        - fiberTransport d4FiberZ d4ReflMat * fiberTransport d4FiberZ d4RotMat) := by
    unfold frobNorm; rw [hcomm_sq]; positivity
  have hZ_frob : frobSq d4FiberZ = 2 := by
    rw [frobSq_eq_trace_transpose_mul, hZ_orth, trace_one_fin]; norm_num
  have hPab_orth : IsOrthogonal (d4RotMat * d4ReflMat) := isOrthogonal_mul hPr_orth hPs_orth
  have hPabZ_eq : (d4RotMat * d4ReflMat) * d4FiberZ
      = d4FiberZ * (fiberTransport d4FiberZ d4RotMat * fiberTransport d4FiberZ d4ReflMat) := by
    rw [Matrix.mul_assoc, hPsZ, ← Matrix.mul_assoc, hPrZ, Matrix.mul_assoc]
  have hPabZ_frob : frobSq ((d4RotMat * d4ReflMat) * d4FiberZ) = 2 := by
    rw [frobSq_eq_trace_transpose_mul]
    have h1 : ((d4RotMat * d4ReflMat) * d4FiberZ)ᵀ * ((d4RotMat * d4ReflMat) * d4FiberZ)
        = d4FiberZᵀ * ((d4RotMat * d4ReflMat)ᵀ * (d4RotMat * d4ReflMat)) * d4FiberZ := by
      simp [Matrix.transpose_mul, Matrix.mul_assoc]
    rw [h1, hPab_orth.1, Matrix.mul_one, hZ_orth, trace_one_fin]; norm_num
  have hmother_gen : ∀ Q : Matrix (Fin 2) (Fin 2) ℝ, IsOrthogonal Q →
      motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 8) Qᵀ)
          ![embedRectToComplex ((d4RotMat * d4ReflMat) * d4FiberZ)ᵀ, embedRectToComplex d4FiberZᵀ]
        = -2 + (1 / 2 : ℝ) * frobSq (d4FiberZ * Q - (d4RotMat * d4ReflMat) * d4FiberZ) := by
    intro Q hQ
    have hm := ((procrustes_gauge_transport_exact_optimality_and_noncommutativity.1
      d4FiberZᵀ ((d4RotMat * d4ReflMat) * d4FiberZ)ᵀ).2.1 Qᵀ (isOrthogonal_transpose hQ)).2.2.2
    have hsub : (d4FiberZ * Q - (d4RotMat * d4ReflMat) * d4FiberZ)ᵀ
        = Qᵀ * d4FiberZᵀ - ((d4RotMat * d4ReflMat) * d4FiberZ)ᵀ := by
      simp [Matrix.transpose_sub, Matrix.transpose_mul]
    rw [← frobSq_transpose (d4FiberZ * Q - (d4RotMat * d4ReflMat) * d4FiberZ), hsub, hm,
      frobSq_transpose, frobSq_transpose, hZ_frob, hPabZ_frob]
    ring
  have hmother_good :
      motherEnergy (Spine.Kr procrustesBondCoupling)
          (procrustesConn (N := 8) (fiberTransport d4FiberZ d4RotMat * fiberTransport d4FiberZ d4ReflMat)ᵀ)
          ![embedRectToComplex ((d4RotMat * d4ReflMat) * d4FiberZ)ᵀ, embedRectToComplex d4FiberZᵀ]
        = -2 := by
    rw [hmother_gen _ (isOrthogonal_mul hRr_orth hRs_orth), hPabZ_eq, sub_self,
      (frobSq_eq_zero_iff _).mpr rfl]
    ring
  have hmother_bad :
      motherEnergy (Spine.Kr procrustesBondCoupling)
          (procrustesConn (N := 8) (fiberTransport d4FiberZ d4ReflMat * fiberTransport d4FiberZ d4RotMat)ᵀ)
          ![embedRectToComplex ((d4RotMat * d4ReflMat) * d4FiberZ)ᵀ, embedRectToComplex d4FiberZᵀ]
        = 2 := by
    rw [hmother_gen _ (isOrthogonal_mul hRs_orth hRr_orth), hPabZ_eq, ← Matrix.mul_sub,
      frobSq_orthonormal_left_mul hZ_orth]
    have hsq_bad : frobSq (fiberTransport d4FiberZ d4ReflMat * fiberTransport d4FiberZ d4RotMat
        - fiberTransport d4FiberZ d4RotMat * fiberTransport d4FiberZ d4ReflMat) = 8 := by
      rw [hRr_eq, hRs_eq]
      simp [frobSq, Fin.sum_univ_two]
      norm_num
    rw [hsq_bad]
    norm_num
  have hur_norm : ‖d4SpinUr‖ = 1 := by
    rw [norm_eq_sqrt_real_inner, Quaternion.inner_def]
    simp [d4SpinUr]
    have h2 : (Real.sqrt 2) ^ 2 = 2 := Real.sq_sqrt (by norm_num)
    have hsum : (Real.sqrt 2)⁻¹ * (Real.sqrt 2)⁻¹ + (Real.sqrt 2)⁻¹ * (Real.sqrt 2)⁻¹ = 1 := by
      have : (Real.sqrt 2)⁻¹ * (Real.sqrt 2)⁻¹ = ((Real.sqrt 2) ^ 2)⁻¹ := by
        rw [sq, mul_inv]
      rw [this, h2]; norm_num
    simp [hsum]
  have hus_norm : ‖d4SpinUs‖ = 1 := by
    rw [norm_eq_sqrt_real_inner, Quaternion.inner_def]
    simp [d4SpinUs]
  have hconj : ∀ y z : ℝ,
      d4SpinUr * pureJKQuat y z * star d4SpinUr
        = pureJKQuat ((fiberTransport d4FiberZ d4RotMat *ᵥ ![y, z]) 0)
            ((fiberTransport d4FiberZ d4RotMat *ᵥ ![y, z]) 1) ∧
      d4SpinUs * pureJKQuat y z * star d4SpinUs
        = pureJKQuat ((fiberTransport d4FiberZ d4ReflMat *ᵥ ![y, z]) 0)
            ((fiberTransport d4FiberZ d4ReflMat *ᵥ ![y, z]) 1) := by
    intro y z
    rw [hRr_eq, hRs_eq]
    have h2 : ((Real.sqrt 2)⁻¹) ^ 2 = 1 / 2 := by
      rw [inv_pow, Real.sq_sqrt (by norm_num)]; norm_num
    constructor
    · ext <;>
        (simp [d4SpinUr, pureJKQuat, Matrix.mulVec, dotProduct, Fin.sum_univ_two];
         try (ring_nf; simp [h2]; ring))
    · ext <;>
        simp [d4SpinUs, pureJKQuat, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  have hurs_norm : ‖d4SpinUr * d4SpinUs‖ = 1 := by
    rw [norm_mul, hur_norm, hus_norm, mul_one]
  have husr_norm : ‖d4SpinUs * d4SpinUr‖ = 1 := by
    rw [norm_mul, hus_norm, hur_norm, mul_one]
  have hq_same : ∀ i : Fin 2, ‖(![d4SpinUr * d4SpinUs, d4SpinUr * d4SpinUs] : Fin 2 → ℍ) i‖ = 1 := by
    intro i; fin_cases i <;> exact hurs_norm
  have hq_swap : ∀ i : Fin 2, ‖(![d4SpinUr * d4SpinUs, d4SpinUs * d4SpinUr] : Fin 2 → ℍ) i‖ = 1 := by
    intro i; fin_cases i
    · exact hurs_norm
    · exact husr_norm
  have hsu2_same :
      SpineSU2.su2Energy procrustesBondCoupling
        (SpineSU2.ofQuat ![d4SpinUr * d4SpinUs, d4SpinUr * d4SpinUs] hq_same (fun _ => 1))
      = -2 := by
    rw [SpineSU2.su2Energy_ofQuat]
    have hK00 : Spine.Kr procrustesBondCoupling 0 0 = 0 := rfl
    have hK01 : Spine.Kr procrustesBondCoupling 0 1 = 1 / 2 := rfl
    have hK10 : Spine.Kr procrustesBondCoupling 1 0 = 1 / 2 := rfl
    have hK11 : Spine.Kr procrustesBondCoupling 1 1 = 0 := rfl
    unfold quatEnergy
    simp [Fin.sum_univ_two, hK00, hK01, hK10, hK11, hur_norm, hus_norm]
    norm_num
  have hsu2_swap :
      SpineSU2.su2Energy procrustesBondCoupling
        (SpineSU2.ofQuat ![d4SpinUr * d4SpinUs, d4SpinUs * d4SpinUr] hq_swap (fun _ => 1))
      = 0 := by
    rw [SpineSU2.su2Energy_ofQuat]
    have horth_in : inner ℝ (d4SpinUr * d4SpinUs) (d4SpinUs * d4SpinUr) = 0 := by
      rw [Quaternion.inner_def]
      simp [d4SpinUr, d4SpinUs]
    have horth_in' : inner ℝ (d4SpinUs * d4SpinUr) (d4SpinUr * d4SpinUs) = 0 := by
      rw [real_inner_comm]; exact horth_in
    unfold quatEnergy
    simp [Fin.sum_univ_two, Spine.Kr, procrustesBondCoupling, horth_in, horth_in']
  exact ⟨hZ_orth, hWZ, hPr_orth, hPs_orth, hPrW, hPsW, hPrG, hPsG, hRr_eq, hRs_eq,
    hcomm_sq, hcomm_PZ_sq, hcomm_norm_pos, hmother_good, hmother_bad,
    hur_norm, hus_norm, hconj, ⟨hq_same, hsu2_same⟩, ⟨hq_swap, hsu2_swap⟩⟩

/-- **THEOREM 3 (UNSUPERVISED TRANSITION-GRAPH EQUIVARIANT FIBER TRANSPORT & HOLONOMY LAW;
`MotherPrimitive` & `SpineSU2` SPINE ROOTED).** -/
theorem unsupervised_transition_graph_equivariant_fiber_law :
    -- (a)-(c) Exact fiber transport, orthogonality, homomorphism, commutator isometry, & MotherPrimitive optimality
    (∀ {N d : ℕ} (Z : Matrix (Fin N) (Fin d) ℝ), Zᵀ * Z = 1 →
      (fiberTransport Z 1 = 1) ∧
      (∀ (P : Matrix (Fin N) (Fin N) ℝ), IsOrthogonal P → P * (Z * Zᵀ) * Pᵀ = Z * Zᵀ →
        let R := fiberTransport Z P
        P * Z = Z * R ∧
        IsOrthogonal R ∧
        fiberTransport Z Pᵀ = Rᵀ ∧
        motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) Rᵀ)
            ![embedRectToComplex (P * Z)ᵀ, embedRectToComplex Zᵀ] = -(d : ℝ) ∧
        (∀ Q : Matrix (Fin d) (Fin d) ℝ, IsOrthogonal Q →
          motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) Qᵀ)
              ![embedRectToComplex (P * Z)ᵀ, embedRectToComplex Zᵀ]
            = -(d : ℝ) + (1 / 2 : ℝ) * frobSq (Z * Q - P * Z) ∧
          -(d : ℝ) ≤ motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) Qᵀ)
              ![embedRectToComplex (P * Z)ᵀ, embedRectToComplex Zᵀ] ∧
          (motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) Qᵀ)
              ![embedRectToComplex (P * Z)ᵀ, embedRectToComplex Zᵀ] = -(d : ℝ) ↔ Q = R))) ∧
      (∀ (P_a P_b : Matrix (Fin N) (Fin N) ℝ),
        IsOrthogonal P_a → P_a * (Z * Zᵀ) * P_aᵀ = Z * Zᵀ →
        IsOrthogonal P_b → P_b * (Z * Zᵀ) * P_bᵀ = Z * Zᵀ →
        let R_a := fiberTransport Z P_a
        let R_b := fiberTransport Z P_b
        IsOrthogonal (P_a * P_b) ∧
        (P_a * P_b) * (Z * Zᵀ) * (P_a * P_b)ᵀ = Z * Zᵀ ∧
        fiberTransport Z (P_a * P_b) = R_a * R_b ∧
        frobSq (R_a * R_b - R_b * R_a) = frobSq ((P_a * P_b - P_b * P_a) * Z) ∧
        frobNorm (R_a * R_b - R_b * R_a) = frobNorm ((P_a * P_b - P_b * P_a) * Z))) ∧
    -- (d) General finite-group Cayley transition-graph left-equivariance (including Fin N reindexing)
    (∀ {G : Type*} [Group G] [Fintype G] [DecidableEq G] (S : Finset G) (g h : G),
      (leftTransMat g)ᵀ * leftTransMat g = 1 ∧
      leftTransMat g * (leftTransMat g)ᵀ = 1 ∧
      leftTransMat (g * h) = leftTransMat g * leftTransMat h ∧
      leftTransMat g * cayleyAdj S * (leftTransMat g)ᵀ = cayleyAdj S ∧
      leftTransMat g * (cayleyAdj S + (cayleyAdj S)ᵀ) * (leftTransMat g)ᵀ
        = cayleyAdj S + (cayleyAdj S)ᵀ ∧
      (∀ {N : ℕ} (e : Fin N ≃ G),
        let P_fin : Matrix (Fin N) (Fin N) ℝ := (leftTransMat g).submatrix e e
        let W_fin : Matrix (Fin N) (Fin N) ℝ := (cayleyAdj S).submatrix e e
        IsOrthogonal P_fin ∧ P_fin * W_fin * P_finᵀ = W_fin)) ∧
    -- (e) Concrete non-Abelian D_4 (N = 8, d = 2) Cayley-eigenspace witness & SpineSU2 double-cover
    (let R_r := fiberTransport d4FiberZ d4RotMat
     let R_s := fiberTransport d4FiberZ d4ReflMat
     d4FiberZᵀ * d4FiberZ = 1 ∧
     d4CayleyW * d4FiberZ = d4FiberZ ∧
     IsOrthogonal d4RotMat ∧ IsOrthogonal d4ReflMat ∧
     d4RotMat * d4CayleyW * d4RotMatᵀ = d4CayleyW ∧
     d4ReflMat * d4CayleyW * d4ReflMatᵀ = d4CayleyW ∧
     d4RotMat * (d4FiberZ * d4FiberZᵀ) * d4RotMatᵀ = d4FiberZ * d4FiberZᵀ ∧
     d4ReflMat * (d4FiberZ * d4FiberZᵀ) * d4ReflMatᵀ = d4FiberZ * d4FiberZᵀ ∧
     R_r = !![0, -1; 1, 0] ∧ R_s = !![1, 0; 0, -1] ∧
     frobSq (R_r * R_s - R_s * R_r) = 8 ∧
     frobSq ((d4RotMat * d4ReflMat - d4ReflMat * d4RotMat) * d4FiberZ) = 8 ∧
     0 < frobNorm (R_r * R_s - R_s * R_r) ∧
     motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 8) (R_r * R_s)ᵀ)
         ![embedRectToComplex ((d4RotMat * d4ReflMat) * d4FiberZ)ᵀ, embedRectToComplex d4FiberZᵀ]
       = -2 ∧
     motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := 8) (R_s * R_r)ᵀ)
         ![embedRectToComplex ((d4RotMat * d4ReflMat) * d4FiberZ)ᵀ, embedRectToComplex d4FiberZᵀ]
       = 2 ∧
     ‖d4SpinUr‖ = 1 ∧ ‖d4SpinUs‖ = 1 ∧
     (∀ y z : ℝ,
       d4SpinUr * pureJKQuat y z * star d4SpinUr
         = pureJKQuat ((R_r *ᵥ ![y, z]) 0) ((R_r *ᵥ ![y, z]) 1) ∧
       d4SpinUs * pureJKQuat y z * star d4SpinUs
         = pureJKQuat ((R_s *ᵥ ![y, z]) 0) ((R_s *ᵥ ![y, z]) 1)) ∧
     (∃ hq_same : ∀ i : Fin 2, ‖(![d4SpinUr * d4SpinUs, d4SpinUr * d4SpinUs] : Fin 2 → ℍ) i‖ = 1,
       SpineSU2.su2Energy procrustesBondCoupling
         (SpineSU2.ofQuat ![d4SpinUr * d4SpinUs, d4SpinUr * d4SpinUs] hq_same (fun _ => 1)) = -2) ∧
     (∃ hq_swap : ∀ i : Fin 2, ‖(![d4SpinUr * d4SpinUs, d4SpinUs * d4SpinUr] : Fin 2 → ℍ) i‖ = 1,
       SpineSU2.su2Energy procrustesBondCoupling
         (SpineSU2.ofQuat ![d4SpinUr * d4SpinUs, d4SpinUs * d4SpinUr] hq_swap (fun _ => 1)) = 0)) := by
  refine ⟨?_, ?_, ?_⟩
  · -- (a)-(c)
    intro N d Z hZ
    have hR1 : fiberTransport Z 1 = 1 := by simp [fiberTransport, hZ]
    have hZ_frob : frobSq Z = (d : ℝ) := by
      rw [frobSq_eq_trace_transpose_mul, hZ, trace_one_fin]
    refine ⟨hR1, ?_, ?_⟩
    · intro P hP hEquiv
      dsimp only
      have hcore := fiber_orth_and_transport hP hZ hEquiv
      set R := fiberTransport Z P
      have hPZ_frob : frobSq (P * Z) = (d : ℝ) := by
        rw [frobSq_eq_trace_transpose_mul]
        have h1 : (P * Z)ᵀ * (P * Z) = Zᵀ * (Pᵀ * P) * Z := by
          simp [Matrix.transpose_mul, Matrix.mul_assoc]
        rw [h1, hP.1, Matrix.mul_one, hZ, trace_one_fin]
      have hQ_mother : ∀ Q : Matrix (Fin d) (Fin d) ℝ, IsOrthogonal Q →
          motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) Qᵀ)
              ![embedRectToComplex (P * Z)ᵀ, embedRectToComplex Zᵀ]
            = -(d : ℝ) + (1 / 2 : ℝ) * frobSq (Z * Q - P * Z) := by
        intro Q hQ
        have hQt : IsOrthogonal Qᵀ := isOrthogonal_transpose hQ
        have hm := ((procrustes_gauge_transport_exact_optimality_and_noncommutativity.1 Zᵀ (P * Z)ᵀ).2.1
          Qᵀ hQt).2.2.2
        have hsub : (Z * Q - P * Z)ᵀ = Qᵀ * Zᵀ - (P * Z)ᵀ := by
          simp [Matrix.transpose_sub, Matrix.transpose_mul]
        rw [← frobSq_transpose (Z * Q - P * Z), hsub, hm, frobSq_transpose, frobSq_transpose,
          hZ_frob, hPZ_frob]
        ring
      have hR_mother : motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) Rᵀ)
          ![embedRectToComplex (P * Z)ᵀ, embedRectToComplex Zᵀ] = -(d : ℝ) := by
        rw [hQ_mother R hcore.2.1, ← hcore.1, sub_self, (frobSq_eq_zero_iff _).mpr rfl]
        ring
      refine ⟨hcore.1, hcore.2.1, hcore.2.2, hR_mother, fun Q hQ => ?_⟩
      have hQm := hQ_mother Q hQ
      have hge : -(d : ℝ) ≤ motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) Qᵀ)
          ![embedRectToComplex (P * Z)ᵀ, embedRectToComplex Zᵀ] := by
        rw [hQm]; linarith [frobSq_nonneg (Z * Q - P * Z)]
      have heq_iff :
          motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := N) Qᵀ)
              ![embedRectToComplex (P * Z)ᵀ, embedRectToComplex Zᵀ] = -(d : ℝ) ↔ Q = R := by
        rw [hQm]
        constructor
        · intro h
          have hf0 : frobSq (Z * Q - P * Z) = 0 := by linarith
          have hZQ : Z * Q = P * Z := sub_eq_zero.mp ((frobSq_eq_zero_iff _).mp hf0)
          calc Q = (Zᵀ * Z) * Q := by rw [hZ, Matrix.one_mul]
            _ = Zᵀ * (Z * Q) := by rw [Matrix.mul_assoc]
            _ = Zᵀ * (P * Z) := by rw [hZQ]
            _ = R := by simp [R, fiberTransport, Matrix.mul_assoc]
        · intro hQR
          subst hQR
          rw [← hcore.1, sub_self, (frobSq_eq_zero_iff _).mpr rfl]
          ring
      exact ⟨hQm, hge, heq_iff⟩
    · intro P_a P_b hPa hEa hPb hEb
      dsimp only
      have ha := fiber_orth_and_transport hPa hZ hEa
      have hb := fiber_orth_and_transport hPb hZ hEb
      have hPab : IsOrthogonal (P_a * P_b) := isOrthogonal_mul hPa hPb
      have hEab : (P_a * P_b) * (Z * Zᵀ) * (P_a * P_b)ᵀ = Z * Zᵀ := by
        calc (P_a * P_b) * (Z * Zᵀ) * (P_a * P_b)ᵀ
            = P_a * (P_b * (Z * Zᵀ) * P_bᵀ) * P_aᵀ := by
                simp [Matrix.transpose_mul, Matrix.mul_assoc]
          _ = P_a * (Z * Zᵀ) * P_aᵀ := by rw [hEb]
          _ = Z * Zᵀ := hEa
      have hhom : fiberTransport Z (P_a * P_b) = fiberTransport Z P_a * fiberTransport Z P_b := by
        calc fiberTransport Z (P_a * P_b)
            = Zᵀ * P_a * (P_b * Z) := by simp [fiberTransport, Matrix.mul_assoc]
          _ = Zᵀ * P_a * (Z * fiberTransport Z P_b) := by rw [hb.1]
          _ = fiberTransport Z P_a * fiberTransport Z P_b := by simp [fiberTransport, Matrix.mul_assoc]
      have hcomm_mat : (P_a * P_b - P_b * P_a) * Z
          = Z * (fiberTransport Z P_a * fiberTransport Z P_b
              - fiberTransport Z P_b * fiberTransport Z P_a) := by
        have h1 : (P_a * P_b) * Z = Z * (fiberTransport Z P_a * fiberTransport Z P_b) := by
          calc (P_a * P_b) * Z = P_a * (P_b * Z) := by rw [Matrix.mul_assoc]
            _ = P_a * (Z * fiberTransport Z P_b) := by rw [hb.1]
            _ = (P_a * Z) * fiberTransport Z P_b := by rw [Matrix.mul_assoc]
            _ = (Z * fiberTransport Z P_a) * fiberTransport Z P_b := by rw [ha.1]
            _ = Z * (fiberTransport Z P_a * fiberTransport Z P_b) := by rw [Matrix.mul_assoc]
        have h2 : (P_b * P_a) * Z = Z * (fiberTransport Z P_b * fiberTransport Z P_a) := by
          calc (P_b * P_a) * Z = P_b * (P_a * Z) := by rw [Matrix.mul_assoc]
            _ = P_b * (Z * fiberTransport Z P_a) := by rw [ha.1]
            _ = (P_b * Z) * fiberTransport Z P_a := by rw [Matrix.mul_assoc]
            _ = (Z * fiberTransport Z P_b) * fiberTransport Z P_a := by rw [hb.1]
            _ = Z * (fiberTransport Z P_b * fiberTransport Z P_a) := by rw [Matrix.mul_assoc]
        rw [Matrix.sub_mul, Matrix.mul_sub, h1, h2]
      have hfsq : frobSq (fiberTransport Z P_a * fiberTransport Z P_b
            - fiberTransport Z P_b * fiberTransport Z P_a)
          = frobSq ((P_a * P_b - P_b * P_a) * Z) := by
        rw [hcomm_mat, frobSq_orthonormal_left_mul hZ]
      have hfnorm : frobNorm (fiberTransport Z P_a * fiberTransport Z P_b
            - fiberTransport Z P_b * fiberTransport Z P_a)
          = frobNorm ((P_a * P_b - P_b * P_a) * Z) := by
        unfold frobNorm; rw [hfsq]
      exact ⟨hPab, hEab, hhom, hfsq, hfnorm⟩
  · -- (d) General finite-group Cayley transition-graph left-equivariance
    intro G _ _ _ S g h
    have hL := leftTransMat_laws S g h
    refine ⟨hL.1, hL.2.1, hL.2.2.1, hL.2.2.2.1, hL.2.2.2.2, fun {N} e => ?_⟩
    dsimp only
    have hsub_mul : ∀ A B : Matrix G G ℝ,
        A.submatrix e e * B.submatrix e e = (A * B).submatrix e e := by
      intro A B
      ext i j
      simp only [Matrix.mul_apply, Matrix.submatrix_apply]
      exact Equiv.sum_comp e (fun k => A (e i) k * B k (e j))
    have hsub_tr : ∀ A : Matrix G G ℝ, (A.submatrix e e)ᵀ = Aᵀ.submatrix e e := by
      intro A; ext i j; rfl
    have hsub_one : (1 : Matrix G G ℝ).submatrix e e = 1 := by
      ext i j; simp [Matrix.one_apply]
    have hP_orth : IsOrthogonal ((leftTransMat g).submatrix e e) := by
      constructor
      · rw [hsub_tr, hsub_mul, hL.1, hsub_one]
      · rw [hsub_tr, hsub_mul, hL.2.1, hsub_one]
    have hP_eq : (leftTransMat g).submatrix e e * (cayleyAdj S).submatrix e e
          * ((leftTransMat g).submatrix e e)ᵀ = (cayleyAdj S).submatrix e e := by
      rw [hsub_tr, hsub_mul, hsub_mul, hL.2.2.2.1]
    exact ⟨hP_orth, hP_eq⟩
  · -- (e) Concrete non-Abelian D_4 (N = 8, d = 2) Cayley-eigenspace witness & SpineSU2 double-cover
    exact d4_cayley_witness_proof

end UnsupervisedEquivariantFiber

/-! ============================================================================
    SECTION 4 — NOISY TRANSITION-MOMENT PROCRUSTES DENOISING LAW
    ============================================================================ -/

section NoisyProcrustesDenoising

/-- Noisy transition cross-moment `M_hat(η, R*, E) = (1 - η) • R* + η • E`. -/
def noisyMoment {d : ℕ} (η : ℝ) (R_star E : Matrix (Fin d) (Fin d) ℝ) :
    Matrix (Fin d) (Fin d) ℝ :=
  (1 - η) • R_star + η • E

/-- Exact `SO(2)` polar factor `(1 / √5) • !![2, -1; 1, 2]` of `(2/3) • I + (1/3) • quarterTurn2D`. -/
noncomputable def procrustesPolarWitnessU : Matrix (Fin 2) (Fin 2) ℝ :=
  (1 / Real.sqrt 5) • !![2, -1; 1, 2]

private lemma dotProduct_mulVec_orthogonal {d : ℕ} {Q : Matrix (Fin d) (Fin d) ℝ}
    (hQ : IsOrthogonal Q) (v : Fin d → ℝ) :
    dotProduct (Q *ᵥ v) (Q *ᵥ v) = dotProduct v v := by
  calc dotProduct (Q *ᵥ v) (Q *ᵥ v)
      = dotProduct ((Q *ᵥ v) ᵥ* Q) v := by rw [Matrix.dotProduct_mulVec]
    _ = dotProduct ((Q *ᵥ v) ᵥ* Qᵀᵀ) v := by rw [Matrix.transpose_transpose]
    _ = dotProduct (Qᵀ *ᵥ (Q *ᵥ v)) v := by rw [Matrix.vecMul_transpose]
    _ = dotProduct ((Qᵀ * Q) *ᵥ v) v := by rw [Matrix.mulVec_mulVec]
    _ = dotProduct v v := by rw [hQ.1, Matrix.one_mulVec]

private lemma dotProduct_cauchy_schwarz {d : ℕ} (u v : Fin d → ℝ) :
    (dotProduct u v) ^ 2 ≤ dotProduct u u * dotProduct v v := by
  simpa [dotProduct, sq] using Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset (Fin d)) u v

private lemma noisyMoment_svd_singular_values_ge {d : ℕ}
    {R_star E U₀ V₀ : Matrix (Fin d) (Fin d) ℝ} {σ : Fin d → ℝ} {η : ℝ}
    (hR : IsOrthogonal R_star) (hE : IsOrthogonal E)
    (hU₀ : IsOrthogonal U₀) (hV₀ : IsOrthogonal V₀)
    (hσ : ∀ k, 0 ≤ σ k) (hη0 : 0 ≤ η) (hηhalf : η < 1 / 2)
    (hSVD : noisyMoment η R_star E = U₀ * Matrix.diagonal σ * V₀ᵀ) (k : Fin d) :
    1 - 2 * η ≤ σ k := by
  set ek : Fin d → ℝ := Pi.single k (1 : ℝ)
  set vk : Fin d → ℝ := V₀ *ᵥ ek
  have hek_norm : dotProduct ek ek = 1 := by
    simp [ek, dotProduct, Pi.single_apply]
  have hvk_norm : dotProduct vk vk = 1 := by
    rw [dotProduct_mulVec_orthogonal hV₀, hek_norm]
  have hMvk : noisyMoment η R_star E *ᵥ vk = (σ k) • (U₀ *ᵥ ek) := by
    rw [hSVD, Matrix.mul_assoc, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
    have hVtvk : V₀ᵀ *ᵥ vk = ek := by
      simp [vk, Matrix.mulVec_mulVec, hV₀.1]
    rw [hVtvk]
    have hdiag : Matrix.diagonal σ *ᵥ ek = (σ k) • ek := by
      ext i
      simp only [ek, Matrix.mulVec_diagonal, Pi.smul_apply, smul_eq_mul, Pi.single_apply]
      by_cases hik : i = k <;> simp [hik]
    rw [hdiag, Matrix.mulVec_smul]
  have hnorm_lhs : dotProduct (noisyMoment η R_star E *ᵥ vk) (noisyMoment η R_star E *ᵥ vk)
      = (σ k) ^ 2 := by
    rw [hMvk, dotProduct_smul, smul_dotProduct, dotProduct_mulVec_orthogonal hU₀, hek_norm]
    simp [sq]
  have hnorm_rhs : dotProduct (noisyMoment η R_star E *ᵥ vk) (noisyMoment η R_star E *ᵥ vk)
      = (1 - η) ^ 2 + η ^ 2
          + 2 * (1 - η) * η * dotProduct (R_star *ᵥ vk) (E *ᵥ vk) := by
    have hlin : noisyMoment η R_star E *ᵥ vk = (1 - η) • (R_star *ᵥ vk) + η • (E *ᵥ vk) := by
      simp [noisyMoment, Matrix.add_mulVec, Matrix.smul_mulVec]
    rw [hlin, add_dotProduct, dotProduct_add, dotProduct_add,
      smul_dotProduct, smul_dotProduct, smul_dotProduct, smul_dotProduct,
      dotProduct_smul, dotProduct_smul, dotProduct_smul, dotProduct_smul,
      dotProduct_mulVec_orthogonal hR, dotProduct_mulVec_orthogonal hE, hvk_norm,
      dotProduct_comm (E *ᵥ vk) (R_star *ᵥ vk)]
    simp only [smul_eq_mul]
    ring
  have hcs : (dotProduct (R_star *ᵥ vk) (E *ᵥ vk)) ^ 2 ≤ 1 := by
    have h := dotProduct_cauchy_schwarz (R_star *ᵥ vk) (E *ᵥ vk)
    rwa [dotProduct_mulVec_orthogonal hR, dotProduct_mulVec_orthogonal hE, hvk_norm, mul_one] at h
  have hge_neg1 : (-1 : ℝ) ≤ dotProduct (R_star *ᵥ vk) (E *ᵥ vk) := by nlinarith
  have hprod_nn : 0 ≤ 2 * (1 - η) * η := by nlinarith
  have hsq_ge : (1 - 2 * η) ^ 2 ≤ (σ k) ^ 2 := by
    have h1 : (1 - 2 * η) ^ 2 = (1 - η) ^ 2 + η ^ 2 + 2 * (1 - η) * η * (-1) := by ring
    rw [← hnorm_lhs, hnorm_rhs, h1]
    nlinarith
  have h1m2_pos : 0 < 1 - 2 * η := by linarith
  nlinarith [hσ k]

private lemma finite_group_irrep_zero_avg {G : Type*} [Group G] [Fintype G] {d : ℕ}
    (ρ : G → Matrix (Fin d) (Fin d) ℝ)
    (hmul : ∀ g h : G, ρ (g * h) = ρ g * ρ h)
    (g₀ : G) (hunit : IsUnit (ρ g₀ - 1).det) :
    ((1 : ℝ) / (Fintype.card G : ℝ)) • (∑ g : G, ρ g) = 0 := by
  set S : Matrix (Fin d) (Fin d) ℝ := ∑ g : G, ρ g
  have hinv : ρ g₀ * S = S := by
    calc ρ g₀ * S
        = ∑ g : G, ρ g₀ * ρ g := by rw [Matrix.mul_sum]
      _ = ∑ g : G, ρ (g₀ * g) := Finset.sum_congr rfl fun g _ => (hmul g₀ g).symm
      _ = ∑ g : G, ρ g := Equiv.sum_comp (Equiv.mulLeft g₀) ρ
  have hzero_mul : (ρ g₀ - 1) * S = 0 := by
    rw [Matrix.sub_mul, Matrix.one_mul, hinv, sub_self]
  have hS0 : S = 0 := by
    have hmul_inv := congrArg (fun M => (ρ g₀ - 1)⁻¹ * M) hzero_mul
    rw [← Matrix.mul_assoc, Matrix.nonsing_inv_mul _ hunit, Matrix.one_mul, Matrix.mul_zero] at hmul_inv
    exact hmul_inv
  simp [S, hS0]

/-- **THEOREM 4 (NOISY TRANSITION-MOMENT PROCRUSTES DENOISING & POLAR-FACTOR PROXIMITY LAW;
`MotherPrimitive` & `BridgeLohe.loheRHS` SPINE ROOTED).** -/
theorem noisy_transition_moment_procrustes_denoising_law :
    -- (a) Exact Procrustes margin identity & MotherPrimitive energy weld
    (∀ {d : ℕ} (R_star Q : Matrix (Fin d) (Fin d) ℝ),
      IsOrthogonal R_star → IsOrthogonal Q →
      ∀ (E : Matrix (Fin d) (Fin d) ℝ) (η : ℝ),
        let M_hat := noisyMoment η R_star E
        Matrix.trace (R_starᵀ * M_hat) - Matrix.trace (Qᵀ * M_hat)
          = ((1 - η) / 2) * frobSq (Q - R_star) + η * Matrix.trace ((R_star - Q)ᵀ * E) ∧
        motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := d) Q)
              ![embedRectToComplex M_hat, embedRectToComplex (1 : Matrix (Fin d) (Fin d) ℝ)]
            - motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := d) R_star)
              ![embedRectToComplex M_hat, embedRectToComplex (1 : Matrix (Fin d) (Fin d) ℝ)]
          = ((1 - η) / 2) * frobSq (Q - R_star) + η * Matrix.trace ((R_star - Q)ᵀ * E)) ∧
    -- (b1) Continuous-O(d) unbiased/irrep-cancelled global uniqueness & finite-group irrep zero-average
    ((∀ {d : ℕ} (R_star : Matrix (Fin d) (Fin d) ℝ), IsOrthogonal R_star →
      ∀ (c η : ℝ), 0 < (1 - η) + η * c →
        let M_hat := noisyMoment η R_star (c • R_star)
        ∀ Q : Matrix (Fin d) (Fin d) ℝ, IsOrthogonal Q →
          Matrix.trace (R_starᵀ * M_hat) - Matrix.trace (Qᵀ * M_hat)
            = (((1 - η) + η * c) / 2) * frobSq (Q - R_star) ∧
          Matrix.trace (Qᵀ * M_hat) ≤ Matrix.trace (R_starᵀ * M_hat) ∧
          (Matrix.trace (Qᵀ * M_hat) < Matrix.trace (R_starᵀ * M_hat) ↔ Q ≠ R_star) ∧
          motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := d) R_star)
              ![embedRectToComplex M_hat, embedRectToComplex (1 : Matrix (Fin d) (Fin d) ℝ)]
            ≤ motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := d) Q)
              ![embedRectToComplex M_hat, embedRectToComplex (1 : Matrix (Fin d) (Fin d) ℝ)]) ∧
     (∀ {G : Type*} [Group G] [Fintype G] {d : ℕ}
        (ρ : G → Matrix (Fin d) (Fin d) ℝ),
        (∀ g h : G, ρ (g * h) = ρ g * ρ h) →
        (∃ g₀ : G, IsUnit (ρ g₀ - 1).det) →
        ((1 : ℝ) / (Fintype.card G : ℝ)) • (∑ g : G, ρ g) = 0)) ∧
    -- (b2) Adversarial rival-operator dominance (sharp η < 1/2) & unique polar-factor proximity
    (∀ {d : ℕ} (R_star E : Matrix (Fin d) (Fin d) ℝ),
      IsOrthogonal R_star → IsOrthogonal E → E ≠ R_star →
      ∀ (η : ℝ),
        let M_hat := noisyMoment η R_star E
        Matrix.trace (R_starᵀ * M_hat) - Matrix.trace (Eᵀ * M_hat)
          = ((1 - 2 * η) / 2) * frobSq (E - R_star) ∧
        (Matrix.trace (Eᵀ * M_hat) < Matrix.trace (R_starᵀ * M_hat) ↔ η < 1 / 2) ∧
        (Matrix.trace (Eᵀ * M_hat) = Matrix.trace (R_starᵀ * M_hat) ↔ η = 1 / 2) ∧
        (Matrix.trace (R_starᵀ * M_hat) < Matrix.trace (Eᵀ * M_hat) ↔ 1 / 2 < η) ∧
        (0 ≤ η → η < 1 / 2 →
          ∃! U : Matrix (Fin d) (Fin d) ℝ,
            IsOrthogonal U ∧
            (Uᵀ * M_hat).PosDef ∧
            (∀ Q : Matrix (Fin d) (Fin d) ℝ, IsOrthogonal Q →
              ((1 - 2 * η) / 2) * frobSq (Q - U)
                ≤ Matrix.trace (Uᵀ * M_hat) - Matrix.trace (Qᵀ * M_hat)) ∧
            frobSq (U - R_star) < frobSq (U - E) ∧
            frobNorm (U - R_star) < frobNorm (U - E))) ∧
    -- (c1) Concrete 2 × 2 polar-factor witness at η = 1 / 3
    (let R_star : Matrix (Fin 2) (Fin 2) ℝ := 1
     let E : Matrix (Fin 2) (Fin 2) ℝ := quarterTurn2D
     let M_hat := noisyMoment (1 / 3) R_star E
     let U := procrustesPolarWitnessU
     IsOrthogonal R_star ∧ IsOrthogonal E ∧ E ≠ R_star ∧ IsOrthogonal U ∧
     Uᵀ * M_hat = (Real.sqrt 5 / 3) • (1 : Matrix (Fin 2) (Fin 2) ℝ) ∧
     (Uᵀ * M_hat).PosDef ∧
     Matrix.trace (R_starᵀ * M_hat) - Matrix.trace (Eᵀ * M_hat) = 2 / 3 ∧
     frobSq (U - R_star) = 4 - 8 / Real.sqrt 5 ∧
     frobSq (U - E) = 4 - 4 / Real.sqrt 5 ∧
     frobSq (U - R_star) < frobSq (U - E)) ∧
    -- (c2) BridgeLohe.loheRHS S³ ⊂ ℍ noisy-drive equilibrium rooting
    (∀ (q_star q_E : ℍ), ‖q_star‖ = 1 → ‖q_E‖ = 1 → q_star ≠ q_E →
      ∀ (η : ℝ), 0 ≤ η → η < 1 / 2 →
        let h_hat : ℍ := (1 - η) • q_star + η • q_E
        let q_U : ℍ := (‖h_hat‖)⁻¹ • h_hat
        0 < ‖h_hat‖ ∧
        ‖q_U‖ = 1 ∧
        loheRHS q_U h_hat = 0 ∧
        ‖q_U - q_star‖ ^ 2 < ‖q_U - q_E‖ ^ 2) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · -- (a) Exact Procrustes margin identity & MotherPrimitive energy weld
    intro d R_star Q hR hQ E η
    dsimp only
    have htr_id :
        Matrix.trace (R_starᵀ * noisyMoment η R_star E)
            - Matrix.trace (Qᵀ * noisyMoment η R_star E)
          = ((1 - η) / 2) * frobSq (Q - R_star) + η * Matrix.trace ((R_star - Q)ᵀ * E) := by
      have h1 : R_starᵀ * noisyMoment η R_star E - Qᵀ * noisyMoment η R_star E
          = (1 - η) • (R_starᵀ * R_star - Qᵀ * R_star) + η • ((R_star - Q)ᵀ * E) := by
        simp only [noisyMoment, Matrix.mul_add, Matrix.mul_smul, Matrix.transpose_sub,
          Matrix.sub_mul, smul_sub]
        abel
      rw [← Matrix.trace_sub, h1, Matrix.trace_add, Matrix.trace_smul, Matrix.trace_smul,
        Matrix.trace_sub, hR.1, trace_one_fin, frobSq_sub_orthogonal hQ hR]
      simp only [smul_eq_mul]
      ring
    have hme_id :
        motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := d) Q)
              ![embedRectToComplex (noisyMoment η R_star E),
                embedRectToComplex (1 : Matrix (Fin d) (Fin d) ℝ)]
            - motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := d) R_star)
              ![embedRectToComplex (noisyMoment η R_star E),
                embedRectToComplex (1 : Matrix (Fin d) (Fin d) ℝ)]
          = ((1 - η) / 2) * frobSq (Q - R_star) + η * Matrix.trace ((R_star - Q)ᵀ * E) := by
      rw [motherEnergy_mat_eq_neg_trace, motherEnergy_mat_eq_neg_trace]
      linarith
    exact ⟨htr_id, hme_id⟩
  · -- (b1) Continuous-O(d) unbiased/irrep-cancelled global uniqueness & group irrep cancellation
    refine ⟨?_, fun {G} _ _ {d} ρ hmul ⟨g₀, hunit⟩ => finite_group_irrep_zero_avg ρ hmul g₀ hunit⟩
    intro d R_star hR c η hpos
    dsimp only
    intro Q hQ
    have hM : noisyMoment η R_star (c • R_star) = ((1 - η) + η * c) • R_star := by
      simp only [noisyMoment, smul_smul, ← add_smul]
    have hgap : Matrix.trace (R_starᵀ * noisyMoment η R_star (c • R_star))
          - Matrix.trace (Qᵀ * noisyMoment η R_star (c • R_star))
        = (((1 - η) + η * c) / 2) * frobSq (Q - R_star) := by
      rw [hM, Matrix.mul_smul, Matrix.mul_smul, Matrix.trace_smul, Matrix.trace_smul,
        hR.1, trace_one_fin, frobSq_sub_orthogonal hQ hR]
      simp only [smul_eq_mul]
      ring
    have hle : Matrix.trace (Qᵀ * noisyMoment η R_star (c • R_star))
        ≤ Matrix.trace (R_starᵀ * noisyMoment η R_star (c • R_star)) := by
      have hnn := mul_nonneg (by linarith : 0 ≤ ((1 - η) + η * c) / 2) (frobSq_nonneg (Q - R_star))
      linarith
    have hlt_iff : Matrix.trace (Qᵀ * noisyMoment η R_star (c • R_star))
        < Matrix.trace (R_starᵀ * noisyMoment η R_star (c • R_star)) ↔ Q ≠ R_star := by
      rw [← sub_pos, hgap, mul_pos_iff_of_pos_left (by linarith : 0 < ((1 - η) + η * c) / 2),
        frobSq_pos_iff, sub_ne_zero]
    have hme : motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := d) R_star)
          ![embedRectToComplex (noisyMoment η R_star (c • R_star)),
            embedRectToComplex (1 : Matrix (Fin d) (Fin d) ℝ)]
        ≤ motherEnergy (Spine.Kr procrustesBondCoupling) (procrustesConn (N := d) Q)
          ![embedRectToComplex (noisyMoment η R_star (c • R_star)),
            embedRectToComplex (1 : Matrix (Fin d) (Fin d) ℝ)] := by
      rw [motherEnergy_mat_eq_neg_trace, motherEnergy_mat_eq_neg_trace]
      linarith
    exact ⟨hgap, hle, hlt_iff, hme⟩
  · -- (b2) Adversarial rival-operator dominance & arbitrary-dimension polar-factor proximity
    intro d R_star E hR hE hne η
    dsimp only
    have hfrob_pos : 0 < frobSq (E - R_star) := (frobSq_pos_iff _).mpr (sub_ne_zero.mpr hne)
    have htr_sym : Matrix.trace (R_starᵀ * E) = Matrix.trace (Eᵀ * R_star) := by
      rw [← Matrix.trace_transpose (R_starᵀ * E), Matrix.transpose_mul, Matrix.transpose_transpose]
    have hgap : Matrix.trace (R_starᵀ * noisyMoment η R_star E)
          - Matrix.trace (Eᵀ * noisyMoment η R_star E)
        = ((1 - 2 * η) / 2) * frobSq (E - R_star) := by
      simp only [noisyMoment, Matrix.mul_add, Matrix.mul_smul, Matrix.trace_add, Matrix.trace_smul,
        hR.1, hE.1, trace_one_fin, htr_sym, frobSq_sub_orthogonal hE hR]
      simp only [smul_eq_mul]
      ring
    have hlt_iff : Matrix.trace (Eᵀ * noisyMoment η R_star E)
        < Matrix.trace (R_starᵀ * noisyMoment η R_star E) ↔ η < 1 / 2 := by
      rw [← sub_pos, hgap, mul_pos_iff_of_pos_right hfrob_pos]
      constructor <;> intro h <;> linarith
    have heq_iff : Matrix.trace (Eᵀ * noisyMoment η R_star E)
        = Matrix.trace (R_starᵀ * noisyMoment η R_star E) ↔ η = 1 / 2 := by
      rw [eq_comm, ← sub_eq_zero, hgap, mul_eq_zero]
      constructor
      · rintro (h | h)
        · linarith
        · linarith
      · intro h; left; linarith
    have hgt_iff : Matrix.trace (R_starᵀ * noisyMoment η R_star E)
        < Matrix.trace (Eᵀ * noisyMoment η R_star E) ↔ 1 / 2 < η := by
      rw [← sub_neg, hgap, mul_neg_iff]
      constructor
      · rintro (⟨_, h2⟩ | ⟨h1, _⟩) <;> linarith
      · intro h; right; exact ⟨by linarith, hfrob_pos⟩
    refine ⟨hgap, hlt_iff, heq_iff, hgt_iff, fun hη0 hηhalf => ?_⟩
    rcases exists_real_svd (noisyMoment η R_star E) with ⟨U₀, V₀, σ, hU₀, hV₀, hσ, hSVD⟩
    set U : Matrix (Fin d) (Fin d) ℝ := U₀ * V₀ᵀ
    have hU_orth : IsOrthogonal U := isOrthogonal_mul_transpose hU₀ hV₀
    have hσ_ge : ∀ k : Fin d, 1 - 2 * η ≤ σ k :=
      noisyMoment_svd_singular_values_ge hR hE hU₀ hV₀ hσ hη0 hηhalf hSVD
    have hUtM : Uᵀ * noisyMoment η R_star E = V₀ * Matrix.diagonal σ * V₀ᵀ := by
      calc Uᵀ * noisyMoment η R_star E
          = (V₀ * U₀ᵀ) * (U₀ * Matrix.diagonal σ * V₀ᵀ) := by
              rw [hSVD]; simp [U, Matrix.transpose_mul]
        _ = V₀ * (U₀ᵀ * U₀) * Matrix.diagonal σ * V₀ᵀ := by simp [Matrix.mul_assoc]
        _ = V₀ * 1 * Matrix.diagonal σ * V₀ᵀ := by rw [hU₀.1]
        _ = V₀ * Matrix.diagonal σ * V₀ᵀ := by simp [Matrix.mul_assoc]
    have hUtM_pd : (Uᵀ * noisyMoment η R_star E).PosDef := by
      rw [hUtM]
      have hHerm : (V₀ * Matrix.diagonal σ * V₀ᵀ).IsHermitian := by
        simp [Matrix.IsHermitian, Matrix.conjTranspose_eq_transpose_of_trivial,
          Matrix.transpose_mul, Matrix.mul_assoc]
      refine Matrix.PosDef.of_dotProduct_mulVec_pos hHerm ?_
      intro x hx
      set y := V₀ᵀ *ᵥ x
      have hy_sq : dotProduct y y = dotProduct x x :=
        dotProduct_mulVec_orthogonal (isOrthogonal_transpose hV₀) x
      have hquad : star x ⬝ᵥ ((V₀ * Matrix.diagonal σ * V₀ᵀ) *ᵥ x)
          = ∑ k : Fin d, σ k * (y k) ^ 2 := by
        have h1 : (V₀ * Matrix.diagonal σ * V₀ᵀ) *ᵥ x = V₀ *ᵥ (Matrix.diagonal σ *ᵥ y) := by
          simp [y, Matrix.mulVec_mulVec, Matrix.mul_assoc]
        rw [h1, star_trivial, Matrix.dotProduct_mulVec]
        have hvm : x ᵥ* V₀ = y := by
          rw [← Matrix.transpose_transpose V₀, Matrix.vecMul_transpose]
        rw [hvm]
        simp only [dotProduct, Matrix.mulVec_diagonal]
        refine Finset.sum_congr rfl fun k _ => by ring
      rw [hquad]
      have hsum_ge : (1 - 2 * η) * dotProduct y y ≤ ∑ k : Fin d, σ k * (y k) ^ 2 := by
        rw [dotProduct, Finset.mul_sum]
        refine Finset.sum_le_sum fun k _ => ?_
        have hsk := hσ_ge k
        nlinarith [sq_nonneg (y k)]
      have hxx_pos : 0 < dotProduct x x := by
        have hnn : 0 ≤ dotProduct x x :=
          Finset.sum_nonneg fun i _ => mul_self_nonneg (x i)
        rcases hnn.lt_or_eq with hlt | heq
        · exact hlt
        · exfalso; apply hx; ext i
          have hi := (Finset.sum_eq_zero_iff_of_nonneg
            (fun j _ => mul_self_nonneg (x j))).mp heq.symm i (Finset.mem_univ i)
          exact mul_self_eq_zero.mp hi
      have h1m2_pos : 0 < 1 - 2 * η := by linarith
      nlinarith [hy_sq]
    have hmargin : ∀ Q : Matrix (Fin d) (Fin d) ℝ, IsOrthogonal Q →
        ((1 - 2 * η) / 2) * frobSq (Q - U)
          ≤ Matrix.trace (Uᵀ * noisyMoment η R_star E)
            - Matrix.trace (Qᵀ * noisyMoment η R_star E) := by
      intro Q hQ
      set W : Matrix (Fin d) (Fin d) ℝ := V₀ᵀ * Qᵀ * U₀
      have hW_orth : W * Wᵀ = 1 := by
        calc (V₀ᵀ * Qᵀ * U₀) * (V₀ᵀ * Qᵀ * U₀)ᵀ
            = V₀ᵀ * (Qᵀ * (U₀ * U₀ᵀ) * Q) * V₀ := by simp [Matrix.transpose_mul, Matrix.mul_assoc]
          _ = V₀ᵀ * (Qᵀ * 1 * Q) * V₀ := by rw [hU₀.2]
          _ = V₀ᵀ * (Qᵀ * Q) * V₀ := by simp [Matrix.mul_assoc]
          _ = V₀ᵀ * 1 * V₀ := by rw [hQ.1]
          _ = V₀ᵀ * V₀ := by simp
          _ = 1 := hV₀.1
      have htr_U : Matrix.trace (Uᵀ * noisyMoment η R_star E) = ∑ k : Fin d, σ k := by
        rw [hSVD]
        exact trace_mul_svd_eq_at_UVt σ hU₀ hV₀
      have htr_Q : Matrix.trace (Qᵀ * noisyMoment η R_star E) = ∑ k : Fin d, W k k * σ k := by
        rw [hSVD]
        have h1 : Matrix.trace (Qᵀ * (U₀ * Matrix.diagonal σ * V₀ᵀ))
            = Matrix.trace (W * Matrix.diagonal σ) := by
          dsimp only [W]
          calc Matrix.trace (Qᵀ * (U₀ * Matrix.diagonal σ * V₀ᵀ))
              = Matrix.trace ((Qᵀ * U₀ * Matrix.diagonal σ) * V₀ᵀ) := by simp [Matrix.mul_assoc]
            _ = Matrix.trace (V₀ᵀ * (Qᵀ * U₀ * Matrix.diagonal σ)) := Matrix.trace_mul_comm _ _
            _ = Matrix.trace ((V₀ᵀ * Qᵀ * U₀) * Matrix.diagonal σ) := by simp [Matrix.mul_assoc]
        rw [h1]
        simp [Matrix.trace, Matrix.diag_apply, Matrix.mul_diagonal]
      have htr_W : Matrix.trace W = Matrix.trace (Qᵀ * U) := by
        dsimp only [W, U]
        calc Matrix.trace (V₀ᵀ * Qᵀ * U₀)
            = Matrix.trace (V₀ᵀ * (Qᵀ * U₀)) := by simp [Matrix.mul_assoc]
          _ = Matrix.trace ((Qᵀ * U₀) * V₀ᵀ) := Matrix.trace_mul_comm _ _
          _ = Matrix.trace (Qᵀ * (U₀ * V₀ᵀ)) := by simp [Matrix.mul_assoc]
      have hsum_diff : Matrix.trace (Uᵀ * noisyMoment η R_star E)
            - Matrix.trace (Qᵀ * noisyMoment η R_star E)
          = ∑ k : Fin d, σ k * (1 - W k k) := by
        rw [htr_U, htr_Q, ← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun k _ => by ring
      have hlb_sum : (1 - 2 * η) * ((d : ℝ) - Matrix.trace (Qᵀ * U))
          ≤ ∑ k : Fin d, σ k * (1 - W k k) := by
        have hsum_1mW : ∑ k : Fin d, (1 - W k k) = (d : ℝ) - Matrix.trace (Qᵀ * U) := by
          rw [← htr_W, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
            nsmul_eq_mul, mul_one]
          rfl
        rw [← hsum_1mW, Finset.mul_sum]
        refine Finset.sum_le_sum fun k _ => ?_
        have hwk : W k k ≤ 1 := orthogonal_diag_le_one hW_orth k
        have hsk := hσ_ge k
        nlinarith
      rw [hsum_diff, frobSq_sub_orthogonal hQ hU_orth]
      linarith
    -- Swap competitor Q_swap := E * Uᵀ * R_star ∈ O(d)
    set Q_swap : Matrix (Fin d) (Fin d) ℝ := E * Uᵀ * R_star
    have hQswap_orth : IsOrthogonal Q_swap :=
      isOrthogonal_mul (isOrthogonal_mul hE (isOrthogonal_transpose hU_orth)) hR
    have hQswap_ne : Q_swap ≠ U := by
      intro heq
      set V : Matrix (Fin d) (Fin d) ℝ := Uᵀ * R_star
      have hUtE_eq : Uᵀ * E = Vᵀ := by
        have h1 := congrArg (fun M => Uᵀ * M * R_starᵀ) heq
        have hlhs : Uᵀ * (E * Uᵀ * R_star) * R_starᵀ = Uᵀ * E * Uᵀ := by
          calc Uᵀ * (E * Uᵀ * R_star) * R_starᵀ
              = Uᵀ * E * Uᵀ * (R_star * R_starᵀ) := by simp [Matrix.mul_assoc]
            _ = Uᵀ * E * Uᵀ * 1 := by rw [hR.2]
            _ = Uᵀ * E * Uᵀ := by simp
        have hrhs : Uᵀ * U * R_starᵀ = R_starᵀ := by rw [hU_orth.1, Matrix.one_mul]
        rw [hlhs, hrhs] at h1
        have h2 := congrArg (fun M => M * U) h1
        calc Uᵀ * E
            = Uᵀ * E * (Uᵀ * U) := by rw [hU_orth.1, Matrix.mul_one]
          _ = Uᵀ * E * Uᵀ * U := by simp [Matrix.mul_assoc]
          _ = R_starᵀ * U := h2
          _ = Vᵀ := by simp [V, Matrix.transpose_mul]
      have hS_sym : (Uᵀ * noisyMoment η R_star E)ᵀ = Uᵀ * noisyMoment η R_star E := by
        have hH := hUtM_pd.isHermitian
        simpa [Matrix.IsHermitian, Matrix.conjTranspose_eq_transpose_of_trivial] using hH
      have hS_expr : Uᵀ * noisyMoment η R_star E = (1 - η) • V + η • Vᵀ := by
        simp only [noisyMoment, Matrix.mul_add, Matrix.mul_smul, hUtE_eq, V]
      have hsym_eq : (1 - η) • Vᵀ + η • V = (1 - η) • V + η • Vᵀ := by
        have h := hS_sym
        rw [hS_expr, Matrix.transpose_add, Matrix.transpose_smul, Matrix.transpose_smul,
          Matrix.transpose_transpose] at h
        exact h
      have hV_sym : V = Vᵀ := by
        ext i j
        have hij := congrArg (fun M : Matrix (Fin d) (Fin d) ℝ => M i j) hsym_eq
        simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul] at hij
        nlinarith
      have hER : E = R_star := by
        calc E = U * (Uᵀ * E) := by rw [← Matrix.mul_assoc, hU_orth.2, Matrix.one_mul]
          _ = U * Vᵀ := by rw [hUtE_eq]
          _ = U * V := by rw [← hV_sym]
          _ = (U * Uᵀ) * R_star := by simp [V, Matrix.mul_assoc]
          _ = R_star := by rw [hU_orth.2, Matrix.one_mul]
      exact hne hER
    have htr_swap_R : Matrix.trace (Q_swapᵀ * R_star) = Matrix.trace (Uᵀ * E) := by
      calc Matrix.trace (Q_swapᵀ * R_star)
          = Matrix.trace (R_starᵀ * U * Eᵀ * R_star) := by
              simp [Q_swap, Matrix.transpose_mul, Matrix.mul_assoc]
        _ = Matrix.trace (R_star * (R_starᵀ * U * Eᵀ)) := Matrix.trace_mul_comm _ _
        _ = Matrix.trace ((R_star * R_starᵀ) * U * Eᵀ) := by simp [Matrix.mul_assoc]
        _ = Matrix.trace (U * Eᵀ) := by rw [hR.2, Matrix.one_mul]
        _ = Matrix.trace (Eᵀ * U) := Matrix.trace_mul_comm _ _
        _ = Matrix.trace (Uᵀ * E) := by
            rw [← Matrix.trace_transpose (Eᵀ * U), Matrix.transpose_mul, Matrix.transpose_transpose]
    have htr_swap_E : Matrix.trace (Q_swapᵀ * E) = Matrix.trace (Uᵀ * R_star) := by
      calc Matrix.trace (Q_swapᵀ * E)
          = Matrix.trace (R_starᵀ * U * (Eᵀ * E)) := by
              simp [Q_swap, Matrix.transpose_mul, Matrix.mul_assoc]
        _ = Matrix.trace (R_starᵀ * U) := by rw [hE.1, Matrix.mul_one]
        _ = Matrix.trace (Uᵀ * R_star) := by
            rw [← Matrix.trace_transpose (R_starᵀ * U), Matrix.transpose_mul,
              Matrix.transpose_transpose]
    have hswap_id :
        Matrix.trace (Uᵀ * noisyMoment η R_star E) - Matrix.trace (Q_swapᵀ * noisyMoment η R_star E)
          = ((1 - 2 * η) / 2) * (frobSq (U - E) - frobSq (U - R_star)) := by
      simp only [noisyMoment, Matrix.mul_add, Matrix.mul_smul, Matrix.trace_add, Matrix.trace_smul,
        htr_swap_R, htr_swap_E, frobSq_sub_orthogonal hU_orth hE, frobSq_sub_orthogonal hU_orth hR]
      simp only [smul_eq_mul]
      ring
    have hswap_lb := hmargin Q_swap hQswap_orth
    rw [hswap_id] at hswap_lb
    have hqswap_pos : 0 < frobSq (Q_swap - U) := (frobSq_pos_iff _).mpr (sub_ne_zero.mpr hQswap_ne)
    have h1m2_pos : 0 < (1 - 2 * η) / 2 := by linarith
    have hdist_sq_lt : frobSq (U - R_star) < frobSq (U - E) := by nlinarith
    have hdist_norm_lt : frobNorm (U - R_star) < frobNorm (U - E) := by
      unfold frobNorm
      exact Real.sqrt_lt_sqrt (frobSq_nonneg _) hdist_sq_lt
    refine ⟨U, ⟨hU_orth, hUtM_pd, hmargin, hdist_sq_lt, hdist_norm_lt⟩, ?_⟩
    intro U' ⟨hU'_orth, _, hU'_margin, _, _⟩
    have h1 := hmargin U' hU'_orth
    have h2 := hU'_margin U hU_orth
    have hf0 : frobSq (U' - U) = 0 := by
      have hnn1 := frobSq_nonneg (U' - U)
      have hnn2 := frobSq_nonneg (U - U')
      nlinarith
    exact sub_eq_zero.mp ((frobSq_eq_zero_iff _).mp hf0)
  · -- (c1) Concrete 2 × 2 polar-factor witness at η = 1 / 3
    dsimp only
    have hR : IsOrthogonal (1 : Matrix (Fin 2) (Fin 2) ℝ) := isOrthogonal_one
    have hE : IsOrthogonal quarterTurn2D := by
      constructor <;> (ext i j; fin_cases i <;> fin_cases j <;> simp [quarterTurn2D, Matrix.mul_apply])
    have hne : quarterTurn2D ≠ (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
      intro h
      have h00 := congrArg (fun M : Matrix (Fin 2) (Fin 2) ℝ => M 0 0) h
      simp [quarterTurn2D] at h00
    have hs5 : (Real.sqrt 5) ^ 2 = 5 := Real.sq_sqrt (by norm_num)
    have hs5_pos : (0 : ℝ) < Real.sqrt 5 := Real.sqrt_pos.mpr (by norm_num)
    have hinv5 : (Real.sqrt 5)⁻¹ * (Real.sqrt 5)⁻¹ = 1 / 5 := by
      have : (Real.sqrt 5)⁻¹ * (Real.sqrt 5)⁻¹ = ((Real.sqrt 5) ^ 2)⁻¹ := by rw [sq, mul_inv]
      rw [this, hs5]; norm_num
    have hU : IsOrthogonal procrustesPolarWitnessU := by
      constructor <;>
        (ext i j; fin_cases i <;> fin_cases j <;>
          (simp [procrustesPolarWitnessU, Matrix.mul_apply]; nlinarith [hinv5]))
    have hUtM : procrustesPolarWitnessUᵀ * noisyMoment (1 / 3) 1 quarterTurn2D
        = (Real.sqrt 5 / 3) • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
      ext i j
      fin_cases i <;> fin_cases j <;>
        (simp [procrustesPolarWitnessU, noisyMoment, quarterTurn2D, Matrix.mul_apply];
         field_simp [hs5_pos.ne']; nlinarith [hs5])
    have hUtM_pd : (procrustesPolarWitnessUᵀ * noisyMoment (1 / 3) 1 quarterTurn2D).PosDef := by
      rw [hUtM]
      exact Matrix.PosDef.one.smul (by positivity)
    have hgap : Matrix.trace ((1 : Matrix (Fin 2) (Fin 2) ℝ)ᵀ * noisyMoment (1 / 3) 1 quarterTurn2D)
        - Matrix.trace (quarterTurn2Dᵀ * noisyMoment (1 / 3) 1 quarterTurn2D) = 2 / 3 := by
      simp [noisyMoment, quarterTurn2D, Matrix.trace, Matrix.diag_apply, Matrix.mul_apply]
      norm_num
    have hfUR : frobSq (procrustesPolarWitnessU - 1) = 4 - 8 / Real.sqrt 5 := by
      rw [frobSq_sub_orthogonal hU hR]
      have htr : Matrix.trace (procrustesPolarWitnessUᵀ * 1) = 4 / Real.sqrt 5 := by
        simp [procrustesPolarWitnessU, Matrix.trace, Matrix.diag_apply]
        ring
      rw [htr]; norm_num; ring
    have hfUE : frobSq (procrustesPolarWitnessU - quarterTurn2D) = 4 - 4 / Real.sqrt 5 := by
      rw [frobSq_sub_orthogonal hU hE]
      have htr : Matrix.trace (procrustesPolarWitnessUᵀ * quarterTurn2D) = 2 / Real.sqrt 5 := by
        simp [procrustesPolarWitnessU, quarterTurn2D, Matrix.trace, Matrix.diag_apply,
          Matrix.mul_apply]
        ring
      rw [htr]; norm_num; ring
    have hlt : frobSq (procrustesPolarWitnessU - 1)
        < frobSq (procrustesPolarWitnessU - quarterTurn2D) := by
      rw [hfUR, hfUE]
      have hpos : (0 : ℝ) < 4 / Real.sqrt 5 := by positivity
      have h8 : (8 : ℝ) / Real.sqrt 5 = 2 * (4 / Real.sqrt 5) := by ring
      linarith
    exact ⟨hR, hE, hne, hU, hUtM, hUtM_pd, hgap, hfUR, hfUE, hlt⟩
  · -- (c2) BridgeLohe.loheRHS S³ ⊂ ℍ noisy-drive equilibrium rooting
    intro q_star q_E hqs hqE hne η hη0 hηhalf
    dsimp only
    set h_hat : ℍ := (1 - η) • q_star + η • q_E
    set q_U : ℍ := (‖h_hat‖)⁻¹ • h_hat
    have hnorm_pos : 0 < ‖h_hat‖ := by
      have htri : ‖(1 - η) • q_star‖ - ‖-(η • q_E)‖ ≤ ‖(1 - η) • q_star - (-(η • q_E))‖ :=
        norm_sub_norm_le _ _
      have hsub : (1 - η) • q_star - (-(η • q_E)) = h_hat := by simp [h_hat]
      rw [hsub, norm_neg, norm_smul, norm_smul, hqs, hqE, Real.norm_of_nonneg (by linarith),
        Real.norm_of_nonneg hη0] at htri
      linarith
    have hqU_norm : ‖q_U‖ = 1 := by
      rw [norm_smul, Real.norm_of_nonneg (inv_nonneg.mpr (le_of_lt hnorm_pos)),
        inv_mul_cancel₀ hnorm_pos.ne']
    have hqU_in : inner ℝ q_U q_U = 1 := by
      rw [real_inner_self_eq_norm_sq, hqU_norm]; norm_num
    have hlohe : loheRHS q_U h_hat = 0 := by
      rw [loheRHS_eq_neg_tangentProj hqU_in]
      unfold tangentProj
      have h_eq : h_hat = ‖h_hat‖ • q_U := by
        simp [q_U, smul_smul, mul_inv_cancel₀ hnorm_pos.ne']
      rw [h_eq, real_inner_smul_left, hqU_in, mul_one, sub_self, neg_zero]
    have hdiff_ne : ‖q_star - q_E‖ ≠ 0 := norm_ne_zero_iff.mpr (sub_ne_zero.mpr hne)
    have hdiff_sq_pos : 0 < ‖q_star - q_E‖ ^ 2 := sq_pos_of_ne_zero hdiff_ne
    have hin_lt1 : inner ℝ q_star q_E < 1 := by
      have hexp : ‖q_star - q_E‖ ^ 2 = 2 - 2 * inner ℝ q_star q_E := by
        rw [norm_sub_sq_real, hqs, hqE]; ring
      linarith
    have hin_gap : inner ℝ q_U q_E < inner ℝ q_U q_star := by
      have hgap : inner ℝ q_U q_star - inner ℝ q_U q_E
          = (‖h_hat‖)⁻¹ * ((1 - 2 * η) * (1 - inner ℝ q_star q_E)) := by
        simp only [q_U, h_hat, real_inner_smul_left, inner_add_left,
          real_inner_self_eq_norm_sq, hqs, hqE]
        rw [real_inner_comm q_E q_star]
        ring
      have hpos : 0 < (‖h_hat‖)⁻¹ * ((1 - 2 * η) * (1 - inner ℝ q_star q_E)) :=
        mul_pos (inv_pos.mpr hnorm_pos) (mul_pos (by linarith) (by linarith))
      linarith
    have hdist_lt : ‖q_U - q_star‖ ^ 2 < ‖q_U - q_E‖ ^ 2 := by
      rw [norm_sub_sq_real, norm_sub_sq_real, hqU_norm, hqs, hqE]
      linarith
    exact ⟨hnorm_pos, hqU_norm, hlohe, hdist_lt⟩

end NoisyProcrustesDenoising

/-! ============================================================================
    REGISTERED RUNG-0 NODES (4 KERNEL-CHECKED `NodeMeta` THEOREMS — ALL `.rooted`)
    ============================================================================ -/

def node_heteroscedastic_fisher_dopt_and_noise_trap_law : NodeMeta :=
  { decl := ``heteroscedastic_fisher_dopt_and_noise_trap_law, rung := 0, kind := .proven,
    root := .rooted,
    title := "HETEROSCEDASTIC FISHER D-OPTIMALITY & HOMOSCEDASTIC NOISE-TRAP LAW (SPINESU2 & BRIDGELOHE ROOTING) - proves exact precision-weighted Sherman-Morrison inverse, determinant increment det(A + tau v v^T) = det(A)(1 + tau v^T A^-1 v), strict monotonicity in precision tau > 0 (iff v != 0), rank-1 and nested-subset submodularity for F(S; tau) = I + sum_{i in S} tau_i x_i x_i^T; proves the general homoscedastic noise-trap iff (q_clean < q_noisy and tau_noisy * q_noisy < tau_clean * q_clean) and constructs a concrete D = 2, M = 4, k = 2 witness over all 2-subsets where unweighted D-optimal uniquely selects the noisy sector {0,1} (det G = 25) yet achieves strictly lower true Fisher volume log(25/16) < log 4 than precision-weighted Fisher D-optimal {2,3}; and roots D = 4 post-query precision P' = weightedSMUpdate A^-1 tau v into CausalBurgSM.causal_burg_quat_flow_eq_loheRHS_add_burg onto SpineSU2.su2Flow + BridgeLohe.loheRHS with a concrete D = 4 non-vacuity witness",
    paper := "HeteroscedasticFisherAndUnsupervisedFiber.lean; CausalBurgShermanMorrison.lean; TraceManifoldTransferAndAnchorGeometry.lean; SpineSU2.lean; BridgeLohe.lean" }

def node_verifier_free_self_consistency_purity_and_disagreement_law : NodeMeta :=
  { decl := ``verifier_free_self_consistency_purity_and_disagreement_law, rung := 0, kind := .proven,
    root := .rooted,
    title := "VERIFIER-FREE SELF-CONSISTENCY PURITY AMPLIFICATION & DISAGREEMENT ERROR-ENRICHMENT LAW (COMPETING-BASIN, MOTHERPRIMITIVE, & BRIDGELOHE ROOTING) - for any discrete distribution p on Fin K (K >= 2) with target q = p k*, rival square-sum E2, and max rival r, proves exact agreement decomposition A(p) = q^2 + E2, variance identity E2 - (1-q)^2/(K-1) = sum (p_e - (1-q)/(K-1))^2, and bounds q^2 + (1-q)^2/(K-1) <= A(p) <= q^2 + r(1-q); proves exact Bayes purity shift q^2/A(p) - q = q(q(1-q)-E2)/A(p), strict purity and odds amplification q^2/E2 >= (q/r)(q/(1-q)) > q/(1-q) for r < q < 1, and exact systematic-bias converse (degradation iff q(1-q) < E2, with dominant error amplification); proves disagreement error-enrichment (both-correct = 0, at-least-one-wrong = 1, conditional per-draw error ((1-q)-E2)/(1-A(p)) = 1/2 + ((1-q)^2-E2)/(2(1-A(p))) >= 1/2 > 1-q for q > 1/2 and > 1-q for r < q < 1); and roots w_agree = E2/q^2 < (1-q)/q = w_raw into competing_basin_shifted_goldilocks_escape, MotherPrimitive.motherEnergy, and BridgeLohe.loheRHS with concrete K=6 and K=3 witnesses",
    paper := "HeteroscedasticFisherAndUnsupervisedFiber.lean; TraceManifoldTransferAndAnchorGeometry.lean; MotherPrimitive.lean; BridgeLohe.lean" }

def node_unsupervised_transition_graph_equivariant_fiber_law : NodeMeta :=
  { decl := ``unsupervised_transition_graph_equivariant_fiber_law, rung := 0, kind := .proven,
    root := .rooted,
    title := "UNSUPERVISED TRANSITION-GRAPH EQUIVARIANT FIBER TRANSPORT & HOLONOMY LAW (MOTHERPRIMITIVE & SPINESU2 ROOTING) - for orthogonal P in O(N) and orthonormal-column Z (Z^T Z = 1) with P-equivariant Gram matrix P (Z Z^T) P^T = Z Z^T, proves R = Z^T P Z satisfies exact zero-error transport P Z = Z R, exact orthogonality R in O(d), group homomorphism R_{P_a P_b} = R_{P_a} R_{P_b}, isometric commutator preservation ||[R_a, R_b]||_F = ||(P_a P_b - P_b P_a) Z||_F, and unique global MotherPrimitive.motherEnergy minimality -d over O(d); proves finite-group Cayley transition-graph left-equivariance L_g W_S L_g^T = W_S (and symmetrization + Fin N reindexing); and constructs a concrete non-Abelian D_4 (N = 8, d = 2) Cayley-eigenspace witness (W Z = Z, ||[R_r, R_s]||_F^2 = 8, MotherPrimitive holonomy gap -2 vs +2) together with its exact Spin(3) ~= SU(2) double-cover realization in SpineSU2",
    paper := "HeteroscedasticFisherAndUnsupervisedFiber.lean; MotherPrimitive.lean; SpineSU2.lean; PlatonicProcrustes.lean; ChiralStrategyAndGaugeComposition.lean" }

def node_noisy_transition_moment_procrustes_denoising_law : NodeMeta :=
  { decl := ``noisy_transition_moment_procrustes_denoising_law, rung := 0, kind := .proven,
    root := .rooted,
    title := "NOISY TRANSITION-MOMENT ORTHOGONAL PROCRUSTES DENOISING & POLAR-FACTOR PROXIMITY LAW (MOTHERPRIMITIVE & BRIDGELOHE ROOTING) - for R* in O(d) and noisy moment M_hat = (1-eta) R* + eta E, proves exact Procrustes margin identity tr((R*)^T M_hat) - tr(Q^T M_hat) = ((1-eta)/2)||Q - R*||_F^2 + eta tr((R* - Q)^T E) mirrored identically in MotherPrimitive.motherEnergy; proves continuous-O(d) unique global maximality of R* under unbiased/irrep-cancelled errors E = c R* (0 < (1-eta) + eta c) plus finite-group irrep zero-average cancellation; proves for any adversarial rival E in O(d) (E != R*) the exact gap ((1-2*eta)/2)||E - R*||_F^2 (sharp eta < 1/2 threshold) and, for 0 <= eta < 1/2, constructive existence (via real SVD) and uniqueness of the polar factor U in O(d) with (U^T M_hat).PosDef, quantitative strong-concavity margin ((1-2*eta)/2)||Q - U||_F^2, and strict proximity ||U - R*||_F < ||U - E||_F; verified on a concrete 2x2 witness at eta = 1/3 and rooted into BridgeLohe.loheRHS equilibrium geometry on S^3 subset H",
    paper := "HeteroscedasticFisherAndUnsupervisedFiber.lean; PlatonicProcrustes.lean; MotherPrimitive.lean; BridgeLohe.lean; TraceManifoldTransferAndAnchorGeometry.lean" }

end Foundation.Rung0.HeteroscedasticFisherAndUnsupervisedFiber
