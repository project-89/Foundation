/-
Rung 0 (substrate) — RESIDUAL-VARIANCE CONTEXT LIFTING, VOCAB-INVARIANT MAX-PAIRWISE
QUARTIC COMMUTATOR CURVATURE, & MIXED REVERSIBLE-SINGULAR OPERATOR FIBER RECOVERY (Module 28).

Formalizes three deterministic finite-dimensional algebraic laws underlying Experiments 26 and 26B:
  1. **Residual-Variance Context-Lift Law (Pythagorean Operator Variance Decomposition):**
     For any finite context distribution `(w, A)` (`∑ w_c = 1, w_c ≥ 0`) and any single
     unigram linear operator `B : Mat_D(ℝ)`, proves the exact Pythagorean identity
       `unigramResidual w A B = contextSplitEnergy w A + frobSq (unigramMean w A - B)`.
     Hence `B = unigramMean w A` is the unique global minimizer, `contextSplitEnergy w A = 0`
     iff all positive-weight contexts share a single operator, oracle lifting achieves
     `contextLiftedResidual w A A = 0` without requiring ambiguity, and any genuine context-dependent
     token (`∃ c₁ c₂, w c₁ > 0 ∧ w c₂ > 0 ∧ A c₁ ≠ A c₂`) suffers strictly positive irreducible
     unigram residual `0 < contextSplitEnergy w A ≤ unigramResidual w A B` for every `B`. Proves
     exact left-orthogonal (`Uᵀ * U = 1`, hence `O(D)`) conjugation invariance, an explicit `D = 4`
     phrase-ambiguity witness `phraseContexts4` (`0 ↦ 1`, `1 ↦ s3R12`, where `s3R12` is the `SO(4)`
     signed transposition swapping coords `0, 1` and negating coord `3`) with `halfWeights2` whose
     unigram mean is singular (`det = 0`) with irreducible residual `2 > 0` (`∀ B, 2 ≤ unigramResidual`)
     vs. lifted residual `0`, and a deterministic constant-operator identity (`0 + σ_sq = σ_sq`)
     where both `unigramResidual w (fun _ => A₀) A₀ + σ_sq` and
     `contextLiftedResidual w (fun _ => A₀) (fun _ => A₀) + σ_sq` equal `σ_sq`.
  2. **Vocab-Size-Invariant `ℓ_∞` Max-Pairwise Quartic Commutator Law & `O(V)` Sum-Inflation
     Obstruction:**
     Defines `maxPairCommCurv A a = sup'_{b} frobSq (matComm (A a) (A b))` for any non-empty
     family `A : Fin (M + 1) → Mat_D(ℝ)`. Proves nonnegativity, exact `O(D)` conjugation
     invariance, exact vanishing iff `A a` commutes with every `A b`, and the uniform quartic
     ceiling `maxPairCommCurv A a ≤ 4 * frobSq (A a - 1) * ε²` (for any `ε : ℝ`, independent of `M`
     for a uniform radius `ε`) whenever every non-commuting partner sits within `frobSq (A b - 1) ≤ ε²`.
     Contrasts this with an explicit `D = 2` parameterized family `decoyFillerFamily V ε` (orthogonal
     reflection `decoy2 = diag(-1, 1)` at index `0` plus `V` identical deterministic perturbations
     `filler2 ε` at indices `1..V`) where at decoy index `0`, `marginalGroupCurv` (`sum` over `V`)
     equals `V * (8 * ε²)` and exceeds any threshold `T > 8 * ε²` for sufficiently large `V`
     whenever `ε ≠ 0`, whereas at decoy index `0`, `maxPairCommCurv` stays uniformly bounded by
     `8 * ε²` (`= 8 * ε²` for all `V > 0`) for ALL `V : ℕ` (strictly `< T` whenever `8 * ε² < T`).
  3. **Mixed Reversible-Plus-Singular Generator Classification & Two-Sided Normalized Fiber Recovery:**
     Defines `O(D)`-invariant `orthDefect A = frobSq (Aᵀ * A - 1)` and `idempDefect A = frobSq (A * A - A)`,
     proving nonnegativity, exact `O(D)` invariance, exact zero characterizations, and
     **Involution–Idempotent Mutual Exclusivity**: any matrix satisfying both `A * A = 1` and
     `A * A = A` equals `1`, so no non-identity operator (`A ≠ 1`) can vanish on both
     `involutionDefect` and `idempDefect`. Constructs the concrete `D = 4` 5-generator mixed family
     `mixedSemiOps4` (`s3R12, s3R23, s3R13, copy01_4, reset0_4`), proving `copy01_4, reset0_4` are
     singular (`det = 0`), non-orthogonal (`orthDefect = 2, 1`), exact idempotents (`idempDefect = 0`),
     `copy01_4` is non-normal (`Aᵀ A ≠ A Aᵀ`), `s3R12` has `orthDefect = involutionDefect = 0` and
     `idempDefect = 8`, and the three cross-commutators `[copy01_4, reset0_4]`, `[copy01_4, s3R12]`,
     and `[reset0_4, s3R12]` have strictly positive Frobenius squares `1, 4, 2` respectively.
     Proves the exact two-sided activity Gram kernel theorem
     (`vᵀ (twoSidedActGram ops) v = 0 ↔ ∀ k, (ops k) *ᵥ v = v ∧ (ops k)ᵀ *ᵥ v = v`), exhibits an
     explicit one-sided kernel witness vector `vCopyKernel = ![1, 1, 0, 0]` for the non-normal
     operator `copy01_4` missed by one-sided `(Eᵀ E)` (`= 0`) yet detected (`= 2 > 0`) by two-sided
     `Eᵀ E + E Eᵀ`, proves `vS3Sum = ![1, 1, 1, 0]` (`≠ 0`, `‖vS3Sum‖² = 3`) lies in the kernel of
     `twoSidedActGram pureS3Ops4` (`= 0`) while both `twoSidedActGram mixedSemiOps4` and
     `normTwoSidedActGram mixedSemiOps4` are strictly positive definite on all `v ≠ 0`, and proves
     both the exact unnormalized quadratic forms on `(vS3Sum, vE3)` (`(4, 24) → (3, 3)`) and the
     exact norm-independent Rayleigh quotients `rayleighQuot G v = (vᵀ G v) / (vᵀ v)` along those
     two directions `(vS3Sum, vE3)` (`(4/3, 24) → (1, 3)`), compressing the **two-direction**
     Rayleigh-quotient ratio `R(vE3) / R(vS3Sum)` by an exact factor of `6×` from `18` down to `3`
     (see HARD BOUNDARY for the full 4×4 matrix spectral spread).

Imports: `Mathlib`, `Foundation.Meta`, `Foundation.Rung0_Substrate.ZeroNNFrontierTheorems`,
`Foundation.Rung0_Substrate.UnifiedGaugeMetriplecticAscent`,
`Foundation.Rung0_Substrate.ChiralGaugeCrystalStabilityAndHolonomyPrecision`.

WHAT IS PROVEN (3 registered Rung-0 headline theorems with `NodeMeta` declarations; 0 `sorry`,
standard Lean axioms `[propext, Classical.choice, Quot.sound]` only; all `root := .mathematics`):

1. **Residual-Variance Context-Lift Law (`context_lift_operator_pythagorean_residual_and_ambiguity_separation`,
   `root := .mathematics`)**
2. **Vocab-Invariant Max-Pairwise Quartic Commutator & `O(V)` Sum-Inflation Obstruction
   (`max_pairwise_commutator_vocab_invariance_and_sum_inflation_obstruction`, `root := .mathematics`)**
3. **Mixed Reversible-Singular Generator Classification & Two-Sided Normalized Fiber Recovery
   (`mixed_semigroup_self_classification_and_two_sided_fiber_recovery`, `root := .mathematics`)**

HARD BOUNDARY (do not round up):
- Theorem 1 proves exact deterministic population-level Frobenius operator variance decomposition
  (corresponding to isotropic state covariance `E[x xᵀ] = I`). In `(1b)`, `contextLiftedResidual w A A = 0`
  is the exact oracle-operator identity (`B_c = A_c`), saying nothing about practical estimability.
  In `(1c)`, `σ_sq : ℝ` is an unconstrained deterministic additive scalar (`0 + σ_sq = σ_sq`; no
  probability space, random noise variables, or lower bound). Stochastic chaos (`CHAOS_TOKEN`)
  rejection via empirical residual-collapse ratio (`rho_lift > 0.45`), finite-sample OLS/ridge
  estimation variance and in-sample overfitting, and non-isotropic state-covariance conditioning
  are NOT proved here (tested empirically in Exp 26/26B).
- Theorem 2 proves exact deterministic `maxPairCommCurv` bounds under a uniform partner radius `ε`
  and the `O(V)` linear growth of `marginalGroupCurv` at decoy index `0` on the deterministic
  identical-perturbation family `decoyFillerFamily V ε`. With random finite-sample fillers, the
  maximum perturbation radius `ε = max_b ‖A_b - 1‖_F` grows with vocabulary size `V`; probabilistic
  concentration bounds, extreme-value scaling in `V`, empirical detection thresholds (`ambig_thresh`,
  `hard_min` / `bg_p99` gap selection), and the empirical noise phase wall (`σ ≈ 0.24`) are NOT
  proved here.
- Theorem 3 proves exact algebraic classification defects (`orthDefect`, `idempDefect`, and mutual
  exclusivity of `involutionDefect = 0` and `idempDefect = 0` for `A ≠ 1`; note `orthDefect = 0 ∧
  idempDefect = 0 → A = 1` is not separately stated), the three named cross-commutators
  `[copy01_4, reset0_4]`, `[copy01_4, s3R12]`, `[reset0_4, s3R12]` on the 5-generator tuple
  `mixedSemiOps4` (informally, `reset0_4` commutes with `s3R23`, not proved in Lean), two-sided
  activity Gram kernel characterization, one-sided-miss vs. two-sided-detection on the single
  non-normal generator `copy01_4` (note that positive definiteness on `mixedSemiOps4` already
  follows from its left action `ops k *ᵥ v = v`), and exact quadratic-form and Rayleigh-quotient
  values on the two chosen directions `(vS3Sum, vE3)`.
  **Two-direction ratio vs. full matrix condition number:** Theorem (3c) proves the two-direction
  Rayleigh-quotient ratio `R(vE3) / R(vS3Sum)` drops `6×` from `18` (`24 / (4/3)`) to `3` (`3 / 1`);
  it does NOT prove a `6×` reduction of the full 4×4 matrix spectral condition number. Informally
  (not proved in Lean), `twoSidedActGram mixedSemiOps4` has eigenvalues
  `{7 - √33 ≈ 1.255, 7 + √33 ≈ 12.745, 16, 24}` (condition number `≈ 19.12`) while
  `normTwoSidedActGram mixedSemiOps4` has eigenvalues `≈ {0.618, 2.256, 3, 4.127}` (condition
  number `≈ 6.68`, an `≈ 2.86×` full-spectrum spread reduction, and `vS3Sum` is not an eigenvector
  of the normalized Gram).
  Note also that `normTwoSidedActGram` divides each term by `frobSq (ops k - 1)` (in Lean, `1 / 0 = 0`,
  so any identity operator `ops k = 1` contributes `0`; informally, each non-identity operator
  `ops k ≠ 1` has `tr = 2`, not proved here, which is trace-weight rather than per-eigenvalue
  subspace equalization).
  General spectral-gap perturbation bounds (Davis-Kahan), empirical classification/dimensioning
  heuristics (`orth_defect < 0.65`, eigenvalue-gap fiber dimensioning, polar orthogonal snapping),
  errors-in-variables (EIV) noise de-attenuation consistency, 4,000-token streaming rollouts, and
  real-corpus (WikiText-2) benchmarks are NOT proved here.
- All 3 headline theorems are finite-dimensional matrix/linear-algebra mathematics (`root := .mathematics`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems
import Foundation.Rung0_Substrate.UnifiedGaugeMetriplecticAscent
import Foundation.Rung0_Substrate.ChiralGaugeCrystalStabilityAndHolonomyPrecision

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.ContextLiftSemigroupCurvatureAndFiberRecovery

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.UnifiedGaugeMetriplecticAscent
open Foundation.Rung0.ChiralGaugeCrystalStabilityAndHolonomyPrecision
open scoped Matrix

noncomputable section

/-! ## Core Definitions -/

section CoreDefinitions

/-- Weighted mean unigram operator `Ā = ∑_c w_c • A_c`. -/
def unigramMean {C D : ℕ} (w : Fin C → ℝ) (A : Fin C → Matrix (Fin D) (Fin D) ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  ∑ c : Fin C, w c • A c

/-- Expected squared Frobenius residual of a single unigram matrix `B` across context operators `A`. -/
def unigramResidual {C D : ℕ} (w : Fin C → ℝ) (A : Fin C → Matrix (Fin D) (Fin D) ℝ)
    (B : Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  ∑ c : Fin C, w c * ZeroNNFrontier.frobSq (A c - B)

/-- Intrinsic context-splitting energy `∑_c w_c ‖A_c - Ā‖_F²` (irreducible unigram ambiguity). -/
def contextSplitEnergy {C D : ℕ} (w : Fin C → ℝ) (A : Fin C → Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  unigramResidual w A (unigramMean w A)

/-- Context-lifted residual when each context `c` uses its own operator `B_c`. -/
def contextLiftedResidual {C D : ℕ} (w : Fin C → ℝ)
    (A B : Fin C → Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  ∑ c : Fin C, w c * ZeroNNFrontier.frobSq (A c - B c)

/-- Concrete `D = 4` two-context phrase family (`0 ↦ 1`, `1 ↦ s3R12`, the `SO(4)` signed transposition). -/
def phraseContexts4 : Fin 2 → Matrix (Fin 4) (Fin 4) ℝ
  | 0 => 1
  | 1 => s3R12

/-- Uniform weights `(1/2, 1/2)` on `Fin 2`. -/
def halfWeights2 : Fin 2 → ℝ
  | 0 => 1 / 2
  | 1 => 1 / 2

/-- `ℓ_∞` max-pairwise group-commutator curvature `max_b ‖[A_a, A_b]‖_F²`. -/
def maxPairCommCurv {M D : ℕ} (A : Fin (M + 1) → Matrix (Fin D) (Fin D) ℝ) (a : Fin (M + 1)) : ℝ :=
  Finset.univ.sup' Finset.univ_nonempty (fun b : Fin (M + 1) =>
    ZeroNNFrontier.frobSq (matComm (A a) (A b)))

/-- Explicit `D = 2` orthogonal reflection decoy `diag(-1, 1)` (`Rᵀ R = 1`, `det = -1`, `‖R - 1‖_F² = 4`). -/
def decoy2 : Matrix (Fin 2) (Fin 2) ℝ :=
  ![![-1, 0], ![0, 1]]

/-- Explicit `D = 2` deterministic near-identity perturbation `I + ε J` (`‖A - 1‖_F² = 2 ε²`). -/
def filler2 (ε : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  ![![1, ε], ![-ε, 1]]

/-- Parameterized family with 1 reflection decoy at index `0` and `V` identical perturbations at `1..V`. -/
def decoyFillerFamily (V : ℕ) (ε : ℝ) (i : Fin (V + 1)) : Matrix (Fin 2) (Fin 2) ℝ :=
  if i = 0 then decoy2 else filler2 ε

/-- Zero-verifier `O(D)`-invariant orthogonality defect `‖Aᵀ A - 1‖_F²`. -/
def orthDefect {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  ZeroNNFrontier.frobSq (Aᵀ * A - 1)

/-- Zero-verifier `O(D)`-invariant idempotence defect `‖A² - A‖_F²` (semigroup projection holonomy). -/
def idempDefect {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  ZeroNNFrontier.frobSq (A * A - A)

/-- Explicit `D = 4` non-normal singular idempotent `copy01_4`: `(x₀, x₁, x₂, x₃) ↦ (x₀, x₀, x₂, x₃)`. -/
def copy01_4 : Matrix (Fin 4) (Fin 4) ℝ :=
  ![![1, 0, 0, 0], ![1, 0, 0, 0], ![0, 0, 1, 0], ![0, 0, 0, 1]]

/-- Explicit `D = 4` symmetric singular orthogonal projection `reset0_4`: `(x₀, x₁, x₂, x₃) ↦ (0, x₁, x₂, x₃)`. -/
def reset0_4 : Matrix (Fin 4) (Fin 4) ℝ :=
  ![![0, 0, 0, 0], ![0, 1, 0, 0], ![0, 0, 1, 0], ![0, 0, 0, 1]]

/-- Pattern-matched pure-$S_3$ transposition triple `(s3R12, s3R23, s3R13)`. -/
def pureS3Ops4 : Fin 3 → Matrix (Fin 4) (Fin 4) ℝ
  | 0 => s3R12
  | 1 => s3R23
  | 2 => s3R13

/-- Pattern-matched 5-operator mixed reversible + singular semigroup algebra
`(s3R12, s3R23, s3R13, copy01_4, reset0_4)`. -/
def mixedSemiOps4 : Fin 5 → Matrix (Fin 4) (Fin 4) ℝ
  | 0 => s3R12
  | 1 => s3R23
  | 2 => s3R13
  | 3 => copy01_4
  | 4 => reset0_4

/-- One-sided activity Gram `∑_k (A_k - 1)ᵀ (A_k - 1)` (domain-only). -/
def oneSidedActGram {M D : ℕ} (ops : Fin M → Matrix (Fin D) (Fin D) ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  ∑ k : Fin M, (ops k - 1)ᵀ * (ops k - 1)

/-- Two-sided symmetric activity Gram `∑_k [(A_k - 1)ᵀ (A_k - 1) + (A_k - 1) (A_k - 1)ᵀ]`
(captures both domain and range for non-normal singular operators). -/
def twoSidedActGram {M D : ℕ} (ops : Fin M → Matrix (Fin D) (Fin D) ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  ∑ k : Fin M, ((ops k - 1)ᵀ * (ops k - 1) + (ops k - 1) * (ops k - 1)ᵀ)

/-- Frobenius-normalized two-sided symmetric activity Gram: divides each operator's two-sided
activity term by `frobSq (ops k - 1)`. Under Lean's real division (`1 / 0 = 0`), any identity
operator (`ops k = 1`) contributes `0`. -/
def normTwoSidedActGram {M D : ℕ} (ops : Fin M → Matrix (Fin D) (Fin D) ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  ∑ k : Fin M, (1 / ZeroNNFrontier.frobSq (ops k - 1)) •
    ((ops k - 1)ᵀ * (ops k - 1) + (ops k - 1) * (ops k - 1)ᵀ)

/-- Norm-independent Rayleigh quotient `(vᵀ G v) / (vᵀ v)` of a matrix `G` along direction `v`. -/
def rayleighQuot {D : ℕ} (G : Matrix (Fin D) (Fin D) ℝ) (v : Fin D → ℝ) : ℝ :=
  dotProduct v (G.mulVec v) / dotProduct v v

/-- One-sided kernel witness vector `v_inv = ![1, 1, 0, 0]` for the non-normal operator `copy01_4`. -/
def vCopyKernel : Fin 4 → ℝ := ![1, 1, 0, 0]

/-- Pure-$S_3$ invariant sum line `v_sum = ![1, 1, 1, 0]`. -/
def vS3Sum : Fin 4 → ℝ := ![1, 1, 1, 0]

/-- 4th coordinate basis vector `e_3 = ![0, 0, 0, 1]`. -/
def vE3 : Fin 4 → ℝ := ![0, 0, 0, 1]

end CoreDefinitions

/-! ## Shared Matrix / Frobenius Helpers -/

private lemma frobSq_nonneg_m28 {D : ℕ} (X : Matrix (Fin D) (Fin D) ℝ) :
    0 ≤ ZeroNNFrontier.frobSq X :=
  Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _

private lemma frobSq_eq_zero_iff_m28 {D : ℕ} (X : Matrix (Fin D) (Fin D) ℝ) :
    ZeroNNFrontier.frobSq X = 0 ↔ X = 0 := by
  constructor
  · intro h
    unfold ZeroNNFrontier.frobSq at h
    have hi : ∀ i ∈ (Finset.univ : Finset (Fin D)),
        ∑ j : Fin D, (X i j) ^ 2 = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg fun i _ =>
        Finset.sum_nonneg fun j _ => sq_nonneg _).mp h
    ext i j
    have hj : ∀ j' ∈ (Finset.univ : Finset (Fin D)), (X i j') ^ 2 = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg fun j' _ => sq_nonneg _).mp (hi i (Finset.mem_univ i))
    exact sq_eq_zero_iff.mp (hj j (Finset.mem_univ j))
  · intro h; subst h; unfold ZeroNNFrontier.frobSq; simp

private lemma frobSq_smul_m28 {D : ℕ} (c : ℝ) (X : Matrix (Fin D) (Fin D) ℝ) :
    ZeroNNFrontier.frobSq (c • X) = c ^ 2 * ZeroNNFrontier.frobSq X := by
  unfold ZeroNNFrontier.frobSq
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  simp only [Matrix.smul_apply, smul_eq_mul]
  ring

private lemma frobInner_self_m28 {D : ℕ} (X : Matrix (Fin D) (Fin D) ℝ) :
    frobInner X X = ZeroNNFrontier.frobSq X := by
  unfold frobInner ZeroNNFrontier.frobSq
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => (sq _).symm

private lemma frobInner_eq_trace_mul_transpose_m28 {D : ℕ} (X Y : Matrix (Fin D) (Fin D) ℝ) :
    frobInner X Y = Matrix.trace (X * Yᵀ) := by
  unfold frobInner
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply]

private lemma frobSq_conj_orth_m28 {D : ℕ} (U X : Matrix (Fin D) (Fin D) ℝ)
    (hUtU : Uᵀ * U = 1) :
    ZeroNNFrontier.frobSq (U * X * Uᵀ) = ZeroNNFrontier.frobSq X := by
  rw [← frobInner_self_m28, ← frobInner_self_m28,
    frobInner_eq_trace_mul_transpose_m28, frobInner_eq_trace_mul_transpose_m28]
  have hT : (U * X * Uᵀ)ᵀ = U * Xᵀ * Uᵀ := by simp [Matrix.transpose_mul, Matrix.mul_assoc]
  rw [hT]
  have h1 : U * X * Uᵀ * (U * Xᵀ * Uᵀ) = U * (X * Xᵀ) * Uᵀ := by
    calc U * X * Uᵀ * (U * Xᵀ * Uᵀ)
        = U * X * (Uᵀ * U) * Xᵀ * Uᵀ := by simp [Matrix.mul_assoc]
      _ = U * X * 1 * Xᵀ * Uᵀ := by rw [hUtU]
      _ = U * (X * Xᵀ) * Uᵀ := by simp [Matrix.mul_assoc]
  rw [h1, Matrix.trace_mul_cycle, hUtU, Matrix.one_mul]

private lemma conj_mul_orth_m28 {D : ℕ} (U A B : Matrix (Fin D) (Fin D) ℝ) (hUtU : Uᵀ * U = 1) :
    (U * A * Uᵀ) * (U * B * Uᵀ) = U * (A * B) * Uᵀ := by
  calc (U * A * Uᵀ) * (U * B * Uᵀ)
      = U * A * (Uᵀ * U) * B * Uᵀ := by simp [Matrix.mul_assoc]
    _ = U * A * 1 * B * Uᵀ := by rw [hUtU]
    _ = U * (A * B) * Uᵀ := by simp [Matrix.mul_assoc]

private lemma conj_sub_one_orth_m28 {D : ℕ} (U X : Matrix (Fin D) (Fin D) ℝ) (hUUt : U * Uᵀ = 1) :
    U * X * Uᵀ - 1 = U * (X - 1) * Uᵀ := by
  rw [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one, hUUt]

private lemma vec_sq_norm_eq_dot {D : ℕ} (v : Fin D → ℝ) :
    dotProduct v v = ∑ i : Fin D, (v i) ^ 2 := by
  unfold dotProduct
  refine Finset.sum_congr rfl fun i _ => (sq _).symm

private lemma dot_self_nonneg {D : ℕ} (v : Fin D → ℝ) : 0 ≤ dotProduct v v := by
  rw [vec_sq_norm_eq_dot]
  exact Finset.sum_nonneg fun _ _ => sq_nonneg _

private lemma dot_self_eq_zero_iff {D : ℕ} (v : Fin D → ℝ) : dotProduct v v = 0 ↔ v = 0 := by
  rw [vec_sq_norm_eq_dot]
  constructor
  · intro h
    have hi := (Finset.sum_eq_zero_iff_of_nonneg fun i _ => sq_nonneg (v i)).mp h
    ext i
    exact sq_eq_zero_iff.mp (hi i (Finset.mem_univ i))
  · intro h; subst h; simp

/-! ## Part 1: Residual-Variance Context-Lift Law -/

private lemma thm1_a_pythagorean {C D : ℕ} (w : Fin C → ℝ)
    (A : Fin C → Matrix (Fin D) (Fin D) ℝ) (B : Matrix (Fin D) (Fin D) ℝ)
    (hw_sum : ∑ c : Fin C, w c = 1) :
    unigramResidual w A B = contextSplitEnergy w A + ZeroNNFrontier.frobSq (unigramMean w A - B) := by
  set M := unigramMean w A
  unfold unigramResidual contextSplitEnergy unigramResidual ZeroNNFrontier.frobSq
  have hpoint : ∀ c : Fin C,
      w c * ∑ i : Fin D, ∑ j : Fin D, ((A c - B) i j) ^ 2 =
        w c * ∑ i : Fin D, ∑ j : Fin D, ((A c - M) i j) ^ 2 +
        w c * ∑ i : Fin D, ∑ j : Fin D, ((M - B) i j) ^ 2 +
        2 * ∑ i : Fin D, ∑ j : Fin D, (w c * (A c i j - M i j)) * (M i j - B i j) := by
    intro c
    have hin : ∀ i j : Fin D,
        ((A c - B) i j) ^ 2 =
          ((A c - M) i j) ^ 2 + ((M - B) i j) ^ 2 + 2 * (A c i j - M i j) * (M i j - B i j) := by
      intro i j; simp only [Matrix.sub_apply]; ring
    simp_rw [hin, Finset.sum_add_distrib, mul_add]
    congr 1
    rw [Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => by ring
  simp_rw [hpoint, Finset.sum_add_distrib]
  have h1 : ∑ c : Fin C, w c * ∑ i : Fin D, ∑ j : Fin D, ((M - B) i j) ^ 2 =
      ∑ i : Fin D, ∑ j : Fin D, ((M - B) i j) ^ 2 := by
    rw [← Finset.sum_mul, hw_sum, one_mul]
  have hcross : ∑ c : Fin C,
      2 * ∑ i : Fin D, ∑ j : Fin D, (w c * (A c i j - M i j)) * (M i j - B i j) = 0 := by
    rw [← Finset.mul_sum]
    have hzero : ∑ c : Fin C, ∑ i : Fin D, ∑ j : Fin D,
        (w c * (A c i j - M i j)) * (M i j - B i j) = 0 := by
      rw [Finset.sum_comm]
      refine Finset.sum_eq_zero fun i _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_eq_zero fun j _ => ?_
      rw [← Finset.sum_mul]
      have hcent : ∑ c : Fin C, w c * (A c i j - M i j) = 0 := by
        have hsub : ∀ c : Fin C, w c * (A c i j - M i j) = w c * A c i j - w c * M i j :=
          fun c => mul_sub _ _ _
        simp_rw [hsub, Finset.sum_sub_distrib, ← Finset.sum_mul, hw_sum, one_mul]
        have hMij : M i j = ∑ c : Fin C, w c * A c i j := by
          simp only [M, unigramMean, Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul]
        rw [hMij, sub_self]
      rw [hcent, zero_mul]
    rw [hzero, mul_zero]
  rw [h1, hcross, add_zero]

private lemma thm1_b_ambiguity {C D : ℕ} (w : Fin C → ℝ)
    (A : Fin C → Matrix (Fin D) (Fin D) ℝ)
    (hw_nn : ∀ c, 0 ≤ w c) (hw_sum : ∑ c : Fin C, w c = 1) :
    0 ≤ contextSplitEnergy w A ∧
    contextLiftedResidual w A A = 0 ∧
    (∀ B : Matrix (Fin D) (Fin D) ℝ,
      contextSplitEnergy w A ≤ unigramResidual w A B ∧
      (unigramResidual w A B = contextSplitEnergy w A ↔ B = unigramMean w A)) ∧
    (contextSplitEnergy w A = 0 ↔ ∀ c : Fin C, 0 < w c → A c = unigramMean w A) ∧
    ((∃ c₁ c₂ : Fin C, 0 < w c₁ ∧ 0 < w c₂ ∧ A c₁ ≠ A c₂) →
      0 < contextSplitEnergy w A ∧
      (∀ B : Matrix (Fin D) (Fin D) ℝ, 0 < unigramResidual w A B)) := by
  have hnn : 0 ≤ contextSplitEnergy w A := by
    unfold contextSplitEnergy unigramResidual
    exact Finset.sum_nonneg fun c _ => mul_nonneg (hw_nn c) (frobSq_nonneg_m28 _)
  have hlift : contextLiftedResidual w A A = 0 := by
    unfold contextLiftedResidual
    refine Finset.sum_eq_zero fun c _ => ?_
    rw [sub_self, (frobSq_eq_zero_iff_m28 0).mpr rfl, mul_zero]
  have hopt : ∀ B : Matrix (Fin D) (Fin D) ℝ,
      contextSplitEnergy w A ≤ unigramResidual w A B ∧
      (unigramResidual w A B = contextSplitEnergy w A ↔ B = unigramMean w A) := by
    intro B
    rw [thm1_a_pythagorean w A B hw_sum]
    have hfb := frobSq_nonneg_m28 (unigramMean w A - B)
    refine ⟨by linarith, ?_⟩
    constructor
    · intro h
      have h0 : ZeroNNFrontier.frobSq (unigramMean w A - B) = 0 := by linarith
      have hsub := (frobSq_eq_zero_iff_m28 _).mp h0
      exact (sub_eq_zero.mp hsub).symm
    · intro h; subst h; rw [sub_self, (frobSq_eq_zero_iff_m28 0).mpr rfl, add_zero]
  have hzero : contextSplitEnergy w A = 0 ↔ ∀ c : Fin C, 0 < w c → A c = unigramMean w A := by
    unfold contextSplitEnergy unigramResidual
    rw [Finset.sum_eq_zero_iff_of_nonneg fun c _ => mul_nonneg (hw_nn c) (frobSq_nonneg_m28 _)]
    constructor
    · intro h c hwc
      have hmul := h c (Finset.mem_univ c)
      rcases mul_eq_zero.mp hmul with h0 | h0
      · linarith
      · exact sub_eq_zero.mp ((frobSq_eq_zero_iff_m28 _).mp h0)
    · intro h c _
      rcases eq_or_lt_of_le (hw_nn c) with h0 | hpos
      · rw [← h0, zero_mul]
      · rw [h c hpos, sub_self, (frobSq_eq_zero_iff_m28 0).mpr rfl, mul_zero]
  have hstrict : (∃ c₁ c₂ : Fin C, 0 < w c₁ ∧ 0 < w c₂ ∧ A c₁ ≠ A c₂) →
      0 < contextSplitEnergy w A ∧
      (∀ B : Matrix (Fin D) (Fin D) ℝ, 0 < unigramResidual w A B) := by
    rintro ⟨c₁, c₂, hw1, hw2, hne⟩
    have hne0 : contextSplitEnergy w A ≠ 0 := by
      intro h0
      have hall := hzero.mp h0
      exact hne ((hall c₁ hw1).trans (hall c₂ hw2).symm)
    have hpos : 0 < contextSplitEnergy w A := lt_of_le_of_ne hnn hne0.symm
    exact ⟨hpos, fun B => lt_of_lt_of_le hpos (hopt B).1⟩
  exact ⟨hnn, hlift, hopt, hzero, hstrict⟩

private lemma thm1_c_invariance_and_witness :
    (∀ {C D : ℕ} (U : Matrix (Fin D) (Fin D) ℝ) (w : Fin C → ℝ)
        (A : Fin C → Matrix (Fin D) (Fin D) ℝ) (B : Matrix (Fin D) (Fin D) ℝ),
      Uᵀ * U = 1 →
      unigramResidual w (fun c => U * A c * Uᵀ) (U * B * Uᵀ) = unigramResidual w A B ∧
      contextSplitEnergy w (fun c => U * A c * Uᵀ) = contextSplitEnergy w A) ∧
    -- Concrete D = 4 phrase-ambiguity witness (phraseContexts4: 0 ↦ 1, 1 ↦ s3R12)
    ((∀ c : Fin 2, 0 ≤ halfWeights2 c) ∧
     (∑ c : Fin 2, halfWeights2 c = 1) ∧
     (unigramMean halfWeights2 phraseContexts4).det = 0 ∧
     contextSplitEnergy halfWeights2 phraseContexts4 = 2 ∧
     (∀ B : Matrix (Fin 4) (Fin 4) ℝ, 2 ≤ unigramResidual halfWeights2 phraseContexts4 B) ∧
     contextLiftedResidual halfWeights2 phraseContexts4 phraseContexts4 = 0) ∧
    -- Deterministic constant-operator plus additive scalar floor σ_sq contrast
    (∀ {C D : ℕ} (w : Fin C → ℝ) (A₀ : Matrix (Fin D) (Fin D) ℝ) (σ_sq : ℝ),
      unigramResidual w (fun _ => A₀) A₀ + σ_sq = σ_sq ∧
      contextLiftedResidual w (fun _ => A₀) (fun _ => A₀) + σ_sq = σ_sq) := by
  refine ⟨?_, ?_, ?_⟩
  · intro C D U w A B hUtU
    have hres : ∀ X : Matrix (Fin D) (Fin D) ℝ,
        unigramResidual w (fun c => U * A c * Uᵀ) (U * X * Uᵀ) = unigramResidual w A X := by
      intro X
      unfold unigramResidual
      refine Finset.sum_congr rfl fun c _ => ?_
      have hsub : U * A c * Uᵀ - U * X * Uᵀ = U * (A c - X) * Uᵀ := by
        rw [Matrix.mul_sub, Matrix.sub_mul]
      rw [hsub, frobSq_conj_orth_m28 U _ hUtU]
    have hmean : unigramMean w (fun c => U * A c * Uᵀ) = U * unigramMean w A * Uᵀ := by
      unfold unigramMean
      rw [Matrix.mul_sum, Matrix.sum_mul]
      refine Finset.sum_congr rfl fun c _ => ?_
      simp
    refine ⟨hres B, ?_⟩
    unfold contextSplitEnergy
    rw [hmean, hres (unigramMean w A)]
  · have hnn : ∀ c : Fin 2, 0 ≤ halfWeights2 c := fun c => by
      match c with | 0 => norm_num [halfWeights2] | 1 => norm_num [halfWeights2]
    have hsum : ∑ c : Fin 2, halfWeights2 c = 1 := by
      rw [Fin.sum_univ_two]; norm_num [halfWeights2]
    have hmean_eq : unigramMean halfWeights2 phraseContexts4 =
        (1 / 2 : ℝ) • (1 : Matrix (Fin 4) (Fin 4) ℝ) + (1 / 2 : ℝ) • s3R12 := by
      unfold unigramMean; rw [Fin.sum_univ_two]; rfl
    have hdet0 : (unigramMean halfWeights2 phraseContexts4).det = 0 := by
      apply Matrix.det_eq_zero_of_row_eq_zero (3 : Fin 4)
      intro j
      rw [hmean_eq]
      fin_cases j <;> simp [s3R12]
    have hfsq12 : ZeroNNFrontier.frobSq (s3R12 - 1) = 8 := by
      unfold ZeroNNFrontier.frobSq; simp [s3R12, Fin.sum_univ_four]; norm_num
    have hfsq_neg : ZeroNNFrontier.frobSq ((1 : Matrix (Fin 4) (Fin 4) ℝ) - s3R12) = 8 := by
      have h : (1 : Matrix (Fin 4) (Fin 4) ℝ) - s3R12 = -(s3R12 - 1) := by abel
      have hn : ∀ X : Matrix (Fin 4) (Fin 4) ℝ, ZeroNNFrontier.frobSq (-X) = ZeroNNFrontier.frobSq X :=
        fun X => by unfold ZeroNNFrontier.frobSq; simp
      rw [h, hn, hfsq12]
    have hsplit : contextSplitEnergy halfWeights2 phraseContexts4 = 2 := by
      unfold contextSplitEnergy unigramResidual
      rw [Fin.sum_univ_two, hmean_eq]
      have hd0 : phraseContexts4 0 - ((1 / 2 : ℝ) • (1 : Matrix (Fin 4) (Fin 4) ℝ) + (1 / 2 : ℝ) • s3R12) =
          (1 / 2 : ℝ) • ((1 : Matrix (Fin 4) (Fin 4) ℝ) - s3R12) := by
        ext i j; simp [phraseContexts4]; ring
      have hd1 : phraseContexts4 1 - ((1 / 2 : ℝ) • (1 : Matrix (Fin 4) (Fin 4) ℝ) + (1 / 2 : ℝ) • s3R12) =
          (1 / 2 : ℝ) • (s3R12 - 1) := by
        ext i j; simp [phraseContexts4]; ring
      rw [hd0, hd1, frobSq_smul_m28, frobSq_smul_m28, hfsq_neg, hfsq12]
      norm_num [halfWeights2]
    have hlb : ∀ B : Matrix (Fin 4) (Fin 4) ℝ, 2 ≤ unigramResidual halfWeights2 phraseContexts4 B := by
      intro B
      have h := (thm1_b_ambiguity halfWeights2 phraseContexts4 hnn hsum).2.2.1 B
      linarith [h.1]
    have hlift0 : contextLiftedResidual halfWeights2 phraseContexts4 phraseContexts4 = 0 := by
      unfold contextLiftedResidual
      refine Finset.sum_eq_zero fun c _ => ?_
      rw [sub_self, (frobSq_eq_zero_iff_m28 0).mpr rfl, mul_zero]
    exact ⟨hnn, hsum, hdet0, hsplit, hlb, hlift0⟩
  · intro C D w A₀ σ_sq
    have h0 : unigramResidual w (fun _ => A₀) A₀ = 0 := by
      unfold unigramResidual
      refine Finset.sum_eq_zero fun c _ => ?_
      rw [sub_self, (frobSq_eq_zero_iff_m28 0).mpr rfl, mul_zero]
    have h1 : contextLiftedResidual w (fun _ => A₀) (fun _ => A₀) = 0 := by
      unfold contextLiftedResidual
      refine Finset.sum_eq_zero fun c _ => ?_
      rw [sub_self, (frobSq_eq_zero_iff_m28 0).mpr rfl, mul_zero]
    rw [h0, h1, zero_add]
    exact ⟨rfl, rfl⟩

/-- **THEOREM 1 (`root := .mathematics`):**
Residual-Variance Context-Lift Law (Pythagorean Operator Splitting & Ambiguity Separation):
1. **(1a) Exact Pythagorean Operator Variance Decomposition:** For any weights `∑ w_c = 1`, any
   context operators `A : Fin C → Mat_D(ℝ)`, and any unigram operator `B`,
     `unigramResidual w A B = contextSplitEnergy w A + frobSq (unigramMean w A - B)`.
2. **(1b) Global Optimality & Strict Irreducible Ambiguity:** When `∀ c, 0 ≤ w c`, `contextSplitEnergy ≥ 0`,
   oracle lifting gives `contextLiftedResidual w A A = 0` without requiring ambiguity,
   `B = unigramMean w A` is the unique global minimizer, `contextSplitEnergy = 0` iff all
   positive-weight contexts share a single operator, and any two distinct positive-weight contexts
   guarantee `0 < contextSplitEnergy ≤ unigramResidual w A B` for every `B`.
3. **(1c) Left-Orthogonal (`Uᵀ * U = 1`) Conjugation Invariance, Concrete `D = 4` Phrase Witness, &
   Deterministic Constant-Operator Plus Additive Scalar `σ_sq` Identity:**
   Proves exact invariance under `Uᵀ * U = 1`, proves `phraseContexts4` (`0 ↦ 1`, `1 ↦ s3R12`) with
   `halfWeights2` has singular unigram mean (`det = 0`), irreducible residual `contextSplitEnergy = 2`
   (`∀ B, 2 ≤ unigramResidual`), and lifted residual `0`, alongside the deterministic identity
   `unigramResidual w (fun _ => A₀) A₀ + σ_sq = σ_sq` and
   `contextLiftedResidual w (fun _ => A₀) (fun _ => A₀) + σ_sq = σ_sq`. -/
theorem context_lift_operator_pythagorean_residual_and_ambiguity_separation :
    -- (1a) Exact Pythagorean operator variance decomposition
    (∀ {C D : ℕ} (w : Fin C → ℝ) (A : Fin C → Matrix (Fin D) (Fin D) ℝ)
        (B : Matrix (Fin D) (Fin D) ℝ),
      (∑ c : Fin C, w c = 1) →
      unigramResidual w A B =
        contextSplitEnergy w A + ZeroNNFrontier.frobSq (unigramMean w A - B)) ∧
    -- (1b) Nonnegativity, zero lifted residual, unique global minimizer, zero-iff, & strict ambiguity
    (∀ {C D : ℕ} (w : Fin C → ℝ) (A : Fin C → Matrix (Fin D) (Fin D) ℝ),
      (∀ c, 0 ≤ w c) → (∑ c : Fin C, w c = 1) →
      0 ≤ contextSplitEnergy w A ∧
      contextLiftedResidual w A A = 0 ∧
      (∀ B : Matrix (Fin D) (Fin D) ℝ,
        contextSplitEnergy w A ≤ unigramResidual w A B ∧
        (unigramResidual w A B = contextSplitEnergy w A ↔ B = unigramMean w A)) ∧
      (contextSplitEnergy w A = 0 ↔ ∀ c : Fin C, 0 < w c → A c = unigramMean w A) ∧
      ((∃ c₁ c₂ : Fin C, 0 < w c₁ ∧ 0 < w c₂ ∧ A c₁ ≠ A c₂) →
        0 < contextSplitEnergy w A ∧
        (∀ B : Matrix (Fin D) (Fin D) ℝ, 0 < unigramResidual w A B))) ∧
    -- (1c) Left-orthogonal invariance, concrete D = 4 phrase witness, & deterministic constant+floor contrast
    ((∀ {C D : ℕ} (U : Matrix (Fin D) (Fin D) ℝ) (w : Fin C → ℝ)
        (A : Fin C → Matrix (Fin D) (Fin D) ℝ) (B : Matrix (Fin D) (Fin D) ℝ),
      Uᵀ * U = 1 →
      unigramResidual w (fun c => U * A c * Uᵀ) (U * B * Uᵀ) = unigramResidual w A B ∧
      contextSplitEnergy w (fun c => U * A c * Uᵀ) = contextSplitEnergy w A) ∧
     ((∀ c : Fin 2, 0 ≤ halfWeights2 c) ∧
      (∑ c : Fin 2, halfWeights2 c = 1) ∧
      (unigramMean halfWeights2 phraseContexts4).det = 0 ∧
      contextSplitEnergy halfWeights2 phraseContexts4 = 2 ∧
      (∀ B : Matrix (Fin 4) (Fin 4) ℝ, 2 ≤ unigramResidual halfWeights2 phraseContexts4 B) ∧
      contextLiftedResidual halfWeights2 phraseContexts4 phraseContexts4 = 0) ∧
     (∀ {C D : ℕ} (w : Fin C → ℝ) (A₀ : Matrix (Fin D) (Fin D) ℝ) (σ_sq : ℝ),
      unigramResidual w (fun _ => A₀) A₀ + σ_sq = σ_sq ∧
      contextLiftedResidual w (fun _ => A₀) (fun _ => A₀) + σ_sq = σ_sq)) :=
  ⟨fun w A B hsum => thm1_a_pythagorean w A B hsum,
   fun w A hnn hsum => thm1_b_ambiguity w A hnn hsum,
   thm1_c_invariance_and_witness⟩

/-! ## Part 2: Vocab-Size-Invariant Max-Pairwise Quartic Commutator & `O(V)` Sum-Inflation Obstruction -/

private lemma thm2_a_maxpair_laws :
    (∀ {M D : ℕ} (A : Fin (M + 1) → Matrix (Fin D) (Fin D) ℝ) (a : Fin (M + 1)),
      0 ≤ maxPairCommCurv A a ∧
      (maxPairCommCurv A a = 0 ↔ ∀ b : Fin (M + 1), A a * A b = A b * A a)) ∧
    (∀ {M D : ℕ} (U : Matrix (Fin D) (Fin D) ℝ)
        (A : Fin (M + 1) → Matrix (Fin D) (Fin D) ℝ) (a : Fin (M + 1)),
      Uᵀ * U = 1 → U * Uᵀ = 1 →
      maxPairCommCurv (fun k => U * A k * Uᵀ) a = maxPairCommCurv A a) ∧
    (∀ {M D : ℕ} (A : Fin (M + 1) → Matrix (Fin D) (Fin D) ℝ) (a : Fin (M + 1)) (ε : ℝ),
      (∀ b : Fin (M + 1), A a * A b = A b * A a ∨ ZeroNNFrontier.frobSq (A b - 1) ≤ ε ^ 2) →
      maxPairCommCurv A a ≤ 4 * ZeroNNFrontier.frobSq (A a - 1) * ε ^ 2) := by
  have hquart : ∀ {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ),
      ZeroNNFrontier.frobSq (matComm A B) ≤
        4 * ZeroNNFrontier.frobSq (A - 1) * ZeroNNFrontier.frobSq (B - 1) :=
    group_commutator_quartic_filler_suppression_and_abelian_blindness.2.1.2.2.1
  have hconj : ∀ {D : ℕ} (U A B : Matrix (Fin D) (Fin D) ℝ),
      Uᵀ * U = 1 → U * Uᵀ = 1 →
      ZeroNNFrontier.frobSq (matComm (U * A * Uᵀ) (U * B * Uᵀ)) =
        ZeroNNFrontier.frobSq (matComm A B) :=
    group_commutator_quartic_filler_suppression_and_abelian_blindness.2.1.2.1
  refine ⟨?_, ?_, ?_⟩
  · intro M D A a
    have hnn : 0 ≤ maxPairCommCurv A a := by
      unfold maxPairCommCurv
      exact le_trans (frobSq_nonneg_m28 (matComm (A a) (A a)))
        (Finset.le_sup' (fun b => ZeroNNFrontier.frobSq (matComm (A a) (A b))) (Finset.mem_univ a))
    refine ⟨hnn, ?_⟩
    constructor
    · intro h0 b
      have hle : ZeroNNFrontier.frobSq (matComm (A a) (A b)) ≤ 0 := by
        rw [← h0]
        exact Finset.le_sup' (fun k => ZeroNNFrontier.frobSq (matComm (A a) (A k))) (Finset.mem_univ b)
      have heq : ZeroNNFrontier.frobSq (matComm (A a) (A b)) = 0 :=
        le_antisymm hle (frobSq_nonneg_m28 _)
      exact sub_eq_zero.mp ((frobSq_eq_zero_iff_m28 _).mp heq)
    · intro hcomm
      apply le_antisymm _ hnn
      unfold maxPairCommCurv
      rw [Finset.sup'_le_iff]
      intro b _
      have hc : matComm (A a) (A b) = 0 := by unfold matComm; rw [hcomm b, sub_self]
      rw [hc, (frobSq_eq_zero_iff_m28 0).mpr rfl]
  · intro M D U A a hUtU hUUt
    unfold maxPairCommCurv
    congr 1
    funext b
    exact hconj U (A a) (A b) hUtU hUUt
  · intro M D A a ε hpart
    unfold maxPairCommCurv
    rw [Finset.sup'_le_iff]
    intro b _
    rcases hpart b with hcomm | hfill
    · have hc : matComm (A a) (A b) = 0 := by unfold matComm; rw [hcomm, sub_self]
      rw [hc, (frobSq_eq_zero_iff_m28 0).mpr rfl]
      exact mul_nonneg (mul_nonneg (by norm_num) (frobSq_nonneg_m28 _)) (sq_nonneg ε)
    · have hq := hquart (A a) (A b)
      have hmul : 4 * ZeroNNFrontier.frobSq (A a - 1) * ZeroNNFrontier.frobSq (A b - 1) ≤
          4 * ZeroNNFrontier.frobSq (A a - 1) * ε ^ 2 :=
        mul_le_mul_of_nonneg_left hfill (mul_nonneg (by norm_num) (frobSq_nonneg_m28 _))
      exact le_trans hq hmul

private lemma thm2_b_sum_inflation_obstruction :
    decoy2ᵀ * decoy2 = 1 ∧
    ZeroNNFrontier.frobSq (decoy2 - 1) = 4 ∧
    (∀ ε : ℝ, ZeroNNFrontier.frobSq (filler2 ε - 1) = 2 * ε ^ 2) ∧
    (∀ ε : ℝ, ZeroNNFrontier.frobSq (matComm decoy2 (filler2 ε)) = 8 * ε ^ 2) ∧
    (∀ (V : ℕ) (ε : ℝ),
      marginalGroupCurv (decoyFillerFamily V ε) 0 = (V : ℝ) * (8 * ε ^ 2)) ∧
    (∀ (V : ℕ) (ε : ℝ),
      maxPairCommCurv (decoyFillerFamily V ε) 0 ≤ 8 * ε ^ 2) ∧
    (∀ (V : ℕ) (ε : ℝ), 0 < V →
      maxPairCommCurv (decoyFillerFamily V ε) 0 = 8 * ε ^ 2) ∧
    -- Exact separation: for any ε ≠ 0 and any threshold T > 8 ε², sum beats T for large V while max stays < T for ALL V!
    (∀ (ε T : ℝ), ε ≠ 0 → 8 * ε ^ 2 < T →
      (∀ V : ℕ, maxPairCommCurv (decoyFillerFamily V ε) 0 < T) ∧
      (∃ V : ℕ, T < marginalGroupCurv (decoyFillerFamily V ε) 0)) := by
  have hd_orth : decoy2ᵀ * decoy2 = 1 := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [decoy2, Matrix.mul_apply, Fin.sum_univ_two]
  have hd_dist : ZeroNNFrontier.frobSq (decoy2 - 1) = 4 := by
    unfold ZeroNNFrontier.frobSq; simp [decoy2, Fin.sum_univ_two]; norm_num
  have hf_dist : ∀ ε : ℝ, ZeroNNFrontier.frobSq (filler2 ε - 1) = 2 * ε ^ 2 := fun ε => by
    unfold ZeroNNFrontier.frobSq; simp [filler2, Fin.sum_univ_two]; ring
  have hmc_df : ∀ ε : ℝ, matComm decoy2 (filler2 ε) = ![![0, -(2 * ε)], ![-(2 * ε), 0]] := fun ε => by
    ext i j
    match i, j with
    | 0, 0 | 1, 1 => simp [matComm, decoy2, filler2, Matrix.mul_apply, Fin.sum_univ_two]
    | 0, 1 | 1, 0 => simp [matComm, decoy2, filler2, Matrix.mul_apply, Fin.sum_univ_two]; ring
  have hcomm_sq : ∀ ε : ℝ, ZeroNNFrontier.frobSq (matComm decoy2 (filler2 ε)) = 8 * ε ^ 2 := fun ε => by
    rw [hmc_df ε]; unfold ZeroNNFrontier.frobSq; simp [Fin.sum_univ_two]; ring
  have hself0 : ZeroNNFrontier.frobSq (matComm decoy2 decoy2) = 0 := by
    have h : matComm decoy2 decoy2 = 0 := by unfold matComm; simp
    rw [h, (frobSq_eq_zero_iff_m28 0).mpr rfl]
  have hsum_V : ∀ (V : ℕ) (ε : ℝ),
      marginalGroupCurv (decoyFillerFamily V ε) 0 = (V : ℝ) * (8 * ε ^ 2) := by
    intro V ε
    unfold marginalGroupCurv
    rw [Fin.sum_univ_succ]
    simp only [decoyFillerFamily, if_true, Fin.succ_ne_zero, if_false, hself0, hcomm_sq ε, zero_add]
    rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  have hmax_le : ∀ (V : ℕ) (ε : ℝ),
      maxPairCommCurv (decoyFillerFamily V ε) 0 ≤ 8 * ε ^ 2 := by
    intro V ε
    unfold maxPairCommCurv
    rw [Finset.sup'_le_iff]
    intro b _
    by_cases hb : b = 0
    · subst hb; simp only [decoyFillerFamily, if_true, hself0]; positivity
    · simp only [decoyFillerFamily, if_true, hb, if_false, hcomm_sq ε]; exact le_rfl
  have hmax_eq : ∀ (V : ℕ) (ε : ℝ), 0 < V →
      maxPairCommCurv (decoyFillerFamily V ε) 0 = 8 * ε ^ 2 := by
    intro V ε hV
    apply le_antisymm (hmax_le V ε)
    let b1 : Fin (V + 1) := ⟨1, Nat.succ_lt_succ hV⟩
    have hb1 : b1 ≠ 0 := by intro h; exact Nat.one_ne_zero (congr_arg Fin.val h)
    have hval : ZeroNNFrontier.frobSq
        (matComm (decoyFillerFamily V ε 0) (decoyFillerFamily V ε b1)) = 8 * ε ^ 2 := by
      simp only [decoyFillerFamily, if_true, hb1, if_false, hcomm_sq ε]
    rw [← hval]
    exact Finset.le_sup'
      (f := fun b : Fin (V + 1) =>
        ZeroNNFrontier.frobSq (matComm (decoyFillerFamily V ε 0) (decoyFillerFamily V ε b)))
      (Finset.mem_univ b1)
  have hsep : ∀ (ε T : ℝ), ε ≠ 0 → 8 * ε ^ 2 < T →
      (∀ V : ℕ, maxPairCommCurv (decoyFillerFamily V ε) 0 < T) ∧
      (∃ V : ℕ, T < marginalGroupCurv (decoyFillerFamily V ε) 0) := by
    intro ε T hε hT
    refine ⟨fun V => lt_of_le_of_lt (hmax_le V ε) hT, ?_⟩
    have hpos : 0 < 8 * ε ^ 2 := by positivity
    rcases exists_nat_gt (T / (8 * ε ^ 2)) with ⟨V, hV⟩
    refine ⟨V, ?_⟩
    rw [hsum_V V ε]
    exact (div_lt_iff₀ hpos).mp hV
  exact ⟨hd_orth, hd_dist, hf_dist, hcomm_sq, hsum_V, hmax_le, hmax_eq, hsep⟩

/-- **THEOREM 2 (`root := .mathematics`):**
Vocab-Size-Invariant `ℓ_∞` Max-Pairwise Quartic Commutator Law & `O(V)` Sum-Inflation Obstruction:
1. **(2a) Nonnegativity, `O(D)` Invariance, Zero Characterization, & Vocab-Independent Ceiling:**
   For every non-empty matrix family `A : Fin (M + 1) → Mat_D(ℝ)`, `maxPairCommCurv A a ≥ 0`,
   equals `0` iff `A a` commutes with every `A b`, is identically invariant under `O(D)` conjugation
   `U A Uᵀ`, and satisfies the vocab-size-independent quartic ceiling
   `maxPairCommCurv A a ≤ 4 * frobSq (A a - 1) * ε²` (for any `ε : ℝ`) whenever every non-commuting
   partner satisfies `frobSq (A b - 1) ≤ ε²`.
2. **(2b) Exact `O(V)` Sum-Curvature Inflation Obstruction vs. Uniform `maxPairCommCurv` Stability:**
   On the explicit `D = 2` decoy-plus-`V`-fillers family `decoyFillerFamily V ε`, proves at decoy
   index `0` that `marginalGroupCurv (decoyFillerFamily V ε) 0 = V * (8 * ε²)` (growing linearly
   without bound in `V`, exceeding any fixed threshold `T` for large enough `V` whenever `ε ≠ 0`),
   whereas `maxPairCommCurv (decoyFillerFamily V ε) 0 ≤ 8 * ε²` (`= 8 * ε²` for all `V > 0`),
   remaining strictly `< T` for ALL `V : ℕ` whenever `8 * ε² < T`. -/
theorem max_pairwise_commutator_vocab_invariance_and_sum_inflation_obstruction :
    -- (2a) General maxPairCommCurv laws
    ((∀ {M D : ℕ} (A : Fin (M + 1) → Matrix (Fin D) (Fin D) ℝ) (a : Fin (M + 1)),
        0 ≤ maxPairCommCurv A a ∧
        (maxPairCommCurv A a = 0 ↔ ∀ b : Fin (M + 1), A a * A b = A b * A a)) ∧
     (∀ {M D : ℕ} (U : Matrix (Fin D) (Fin D) ℝ)
        (A : Fin (M + 1) → Matrix (Fin D) (Fin D) ℝ) (a : Fin (M + 1)),
        Uᵀ * U = 1 → U * Uᵀ = 1 →
        maxPairCommCurv (fun k => U * A k * Uᵀ) a = maxPairCommCurv A a) ∧
     (∀ {M D : ℕ} (A : Fin (M + 1) → Matrix (Fin D) (Fin D) ℝ) (a : Fin (M + 1)) (ε : ℝ),
        (∀ b : Fin (M + 1), A a * A b = A b * A a ∨ ZeroNNFrontier.frobSq (A b - 1) ≤ ε ^ 2) →
        maxPairCommCurv A a ≤ 4 * ZeroNNFrontier.frobSq (A a - 1) * ε ^ 2)) ∧
    -- (2b) Exact O(V) sum-curvature decoy inflation vs vocab-invariant max-pairwise stability
    (decoy2ᵀ * decoy2 = 1 ∧
     ZeroNNFrontier.frobSq (decoy2 - 1) = 4 ∧
     (∀ ε : ℝ, ZeroNNFrontier.frobSq (filler2 ε - 1) = 2 * ε ^ 2) ∧
     (∀ ε : ℝ, ZeroNNFrontier.frobSq (matComm decoy2 (filler2 ε)) = 8 * ε ^ 2) ∧
     (∀ (V : ℕ) (ε : ℝ),
       marginalGroupCurv (decoyFillerFamily V ε) 0 = (V : ℝ) * (8 * ε ^ 2)) ∧
     (∀ (V : ℕ) (ε : ℝ),
       maxPairCommCurv (decoyFillerFamily V ε) 0 ≤ 8 * ε ^ 2) ∧
     (∀ (V : ℕ) (ε : ℝ), 0 < V →
       maxPairCommCurv (decoyFillerFamily V ε) 0 = 8 * ε ^ 2) ∧
     (∀ (ε T : ℝ), ε ≠ 0 → 8 * ε ^ 2 < T →
       (∀ V : ℕ, maxPairCommCurv (decoyFillerFamily V ε) 0 < T) ∧
       (∃ V : ℕ, T < marginalGroupCurv (decoyFillerFamily V ε) 0))) :=
  ⟨thm2_a_maxpair_laws, thm2_b_sum_inflation_obstruction⟩

/-! ## Part 3: Mixed Reversible-Singular Semigroup Self-Classification & Two-Sided Fiber Recovery -/

private lemma thm3_a_defect_dichotomy :
    (∀ {D : ℕ} (U A : Matrix (Fin D) (Fin D) ℝ),
      Uᵀ * U = 1 → U * Uᵀ = 1 →
      0 ≤ orthDefect A ∧
      0 ≤ idempDefect A ∧
      orthDefect (U * A * Uᵀ) = orthDefect A ∧
      idempDefect (U * A * Uᵀ) = idempDefect A) ∧
    (∀ {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ),
      (orthDefect A = 0 ↔ Aᵀ * A = 1) ∧
      (idempDefect A = 0 ↔ A * A = A)) ∧
    (∀ {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ),
      involutionDefect A = 0 → idempDefect A = 0 → A = 1) ∧
    (∀ {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ),
      A ≠ 1 → ¬ (involutionDefect A = 0 ∧ idempDefect A = 0)) := by
  have hinv_iff : ∀ {D : ℕ} (R : Matrix (Fin D) (Fin D) ℝ),
      involutionDefect R = 0 ↔ R * R = 1 :=
    fun R => (holonomy_defect_gauge_invariance_and_zero_verifier_misconception_detection.2.1 R R R R R R).1
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro D U A hUtU hUUt
    refine ⟨frobSq_nonneg_m28 _, frobSq_nonneg_m28 _, ?_, ?_⟩
    · unfold orthDefect
      have hT : (U * A * Uᵀ)ᵀ = U * Aᵀ * Uᵀ := by simp [Matrix.transpose_mul, Matrix.mul_assoc]
      rw [hT, conj_mul_orth_m28 U Aᵀ A hUtU, conj_sub_one_orth_m28 U (Aᵀ * A) hUUt]
      exact frobSq_conj_orth_m28 U _ hUtU
    · unfold idempDefect
      rw [conj_mul_orth_m28 U A A hUtU]
      have hsub : U * (A * A) * Uᵀ - U * A * Uᵀ = U * (A * A - A) * Uᵀ := by
        rw [Matrix.mul_sub, Matrix.sub_mul]
      rw [hsub]
      exact frobSq_conj_orth_m28 U _ hUtU
  · intro D A
    constructor <;> simp only [orthDefect, idempDefect, frobSq_eq_zero_iff_m28, sub_eq_zero]
  · intro D A hinv hidemp
    have h1 : A * A = 1 := (hinv_iff A).mp hinv
    have h2 : A * A = A := sub_eq_zero.mp ((frobSq_eq_zero_iff_m28 _).mp hidemp)
    exact h2.symm.trans h1
  · intro D A hne ⟨hinv, hidemp⟩
    have h1 : A * A = 1 := (hinv_iff A).mp hinv
    have h2 : A * A = A := sub_eq_zero.mp ((frobSq_eq_zero_iff_m28 _).mp hidemp)
    exact hne (h2.symm.trans h1)

private lemma thm3_b_mixed_witness :
    copy01_4.det = 0 ∧
    reset0_4.det = 0 ∧
    idempDefect copy01_4 = 0 ∧
    idempDefect reset0_4 = 0 ∧
    orthDefect copy01_4 = 2 ∧
    orthDefect reset0_4 = 1 ∧
    copy01_4ᵀ * copy01_4 ≠ copy01_4 * copy01_4ᵀ ∧
    orthDefect s3R12 = 0 ∧
    involutionDefect s3R12 = 0 ∧
    idempDefect s3R12 = 8 ∧
    ZeroNNFrontier.frobSq (matComm copy01_4 reset0_4) = 1 ∧
    ZeroNNFrontier.frobSq (matComm copy01_4 s3R12) = 4 ∧
    ZeroNNFrontier.frobSq (matComm reset0_4 s3R12) = 2 := by
  have hc_det : copy01_4.det = 0 := by
    apply Matrix.det_eq_zero_of_column_eq_zero (1 : Fin 4)
    intro i; fin_cases i <;> simp [copy01_4]
  have hr_det : reset0_4.det = 0 := by
    apply Matrix.det_eq_zero_of_row_eq_zero (0 : Fin 4)
    intro j; fin_cases j <;> simp [reset0_4]
  have hc_sq : copy01_4 * copy01_4 = copy01_4 := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [copy01_4, Matrix.mul_apply, Fin.sum_univ_four]
  have hr_sq : reset0_4 * reset0_4 = reset0_4 := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [reset0_4, Matrix.mul_apply, Fin.sum_univ_four]
  have hc_idemp : idempDefect copy01_4 = 0 := by
    unfold idempDefect; rw [hc_sq, sub_self, (frobSq_eq_zero_iff_m28 0).mpr rfl]
  have hr_idemp : idempDefect reset0_4 = 0 := by
    unfold idempDefect; rw [hr_sq, sub_self, (frobSq_eq_zero_iff_m28 0).mpr rfl]
  have hc_ctc : copy01_4ᵀ * copy01_4 = ![![2, 0, 0, 0], ![0, 0, 0, 0], ![0, 0, 1, 0], ![0, 0, 0, 1]] := by
    ext i j; fin_cases i <;> fin_cases j <;>
      (simp [copy01_4, Matrix.mul_apply, Fin.sum_univ_four]; try norm_num)
  have hc_cct : copy01_4 * copy01_4ᵀ = ![![1, 1, 0, 0], ![1, 1, 0, 0], ![0, 0, 1, 0], ![0, 0, 0, 1]] := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [copy01_4, Matrix.mul_apply, Fin.sum_univ_four]
  have hc_orth : orthDefect copy01_4 = 2 := by
    unfold orthDefect ZeroNNFrontier.frobSq; rw [hc_ctc]; simp [Fin.sum_univ_four]; norm_num
  have hr_rtr : reset0_4ᵀ * reset0_4 = reset0_4 := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [reset0_4, Matrix.mul_apply, Fin.sum_univ_four]
  have hr_orth : orthDefect reset0_4 = 1 := by
    unfold orthDefect ZeroNNFrontier.frobSq; rw [hr_rtr]; simp [reset0_4, Fin.sum_univ_four]
  have hc_nonnormal : copy01_4ᵀ * copy01_4 ≠ copy01_4 * copy01_4ᵀ := by
    rw [hc_ctc, hc_cct]
    intro h
    have h01 := congr_fun (congr_fun h 0) 1
    simp at h01
  have h12_orth_eq : s3R12ᵀ * s3R12 = 1 :=
    group_commutator_quartic_filler_suppression_and_abelian_blindness.1.2.2.2.2.1
  have h12_sq_eq : s3R12 * s3R12 = 1 :=
    group_commutator_quartic_filler_suppression_and_abelian_blindness.1.2.2.2.2.2.2.2.1
  have h12_orth : orthDefect s3R12 = 0 := by
    unfold orthDefect; rw [h12_orth_eq, sub_self, (frobSq_eq_zero_iff_m28 0).mpr rfl]
  have h12_inv : involutionDefect s3R12 = 0 := by
    unfold involutionDefect; rw [h12_sq_eq, sub_self, (frobSq_eq_zero_iff_m28 0).mpr rfl]
  have h12_idemp : idempDefect s3R12 = 8 := by
    unfold idempDefect ZeroNNFrontier.frobSq; rw [h12_sq_eq]; simp [s3R12, Fin.sum_univ_four]; norm_num
  have hm_cr : matComm copy01_4 reset0_4 =
      ![![0, 0, 0, 0], ![-1, 0, 0, 0], ![0, 0, 0, 0], ![0, 0, 0, 0]] := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [matComm, copy01_4, reset0_4, Matrix.mul_apply, Fin.sum_univ_four]
  have hm_cs : matComm copy01_4 s3R12 =
      ![![-1, 1, 0, 0], ![-1, 1, 0, 0], ![0, 0, 0, 0], ![0, 0, 0, 0]] := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [matComm, copy01_4, s3R12, Matrix.mul_apply, Fin.sum_univ_four]
  have hm_rs : matComm reset0_4 s3R12 =
      ![![0, -1, 0, 0], ![1, 0, 0, 0], ![0, 0, 0, 0], ![0, 0, 0, 0]] := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [matComm, reset0_4, s3R12, Matrix.mul_apply, Fin.sum_univ_four]
  have hcr : ZeroNNFrontier.frobSq (matComm copy01_4 reset0_4) = 1 := by
    rw [hm_cr]; unfold ZeroNNFrontier.frobSq; simp [Fin.sum_univ_four]
  have hcs : ZeroNNFrontier.frobSq (matComm copy01_4 s3R12) = 4 := by
    rw [hm_cs]; unfold ZeroNNFrontier.frobSq; simp [Fin.sum_univ_four]; norm_num
  have hrs : ZeroNNFrontier.frobSq (matComm reset0_4 s3R12) = 2 := by
    rw [hm_rs]; unfold ZeroNNFrontier.frobSq; simp [Fin.sum_univ_four]; norm_num
  exact ⟨hc_det, hr_det, hc_idemp, hr_idemp, hc_orth, hr_orth, hc_nonnormal,
    h12_orth, h12_inv, h12_idemp, hcr, hcs, hrs⟩

private lemma quad_EtE {D : ℕ} (E : Matrix (Fin D) (Fin D) ℝ) (v : Fin D → ℝ) :
    dotProduct v ((Eᵀ * E).mulVec v) = dotProduct (E.mulVec v) (E.mulVec v) := by
  rw [← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec, Matrix.vecMul_transpose]

private lemma quad_EEt {D : ℕ} (E : Matrix (Fin D) (Fin D) ℝ) (v : Fin D → ℝ) :
    dotProduct v ((E * Eᵀ).mulVec v) = dotProduct (Eᵀ.mulVec v) (Eᵀ.mulVec v) := by
  have h := quad_EtE Eᵀ v
  simpa only [Matrix.transpose_transpose] using h

private lemma quad_twoSided {M D : ℕ} (ops : Fin M → Matrix (Fin D) (Fin D) ℝ) (v : Fin D → ℝ) :
    dotProduct v ((twoSidedActGram ops).mulVec v) =
      ∑ k : Fin M, (dotProduct ((ops k - 1).mulVec v) ((ops k - 1).mulVec v) +
                    dotProduct ((ops k - 1)ᵀ.mulVec v) ((ops k - 1)ᵀ.mulVec v)) := by
  unfold twoSidedActGram
  rw [Matrix.sum_mulVec, dotProduct_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Matrix.add_mulVec, dotProduct_add, quad_EtE, quad_EEt]

private lemma quad_normTwoSided {M D : ℕ} (ops : Fin M → Matrix (Fin D) (Fin D) ℝ) (v : Fin D → ℝ) :
    dotProduct v ((normTwoSidedActGram ops).mulVec v) =
      ∑ k : Fin M, (1 / ZeroNNFrontier.frobSq (ops k - 1)) *
        (dotProduct ((ops k - 1).mulVec v) ((ops k - 1).mulVec v) +
         dotProduct ((ops k - 1)ᵀ.mulVec v) ((ops k - 1)ᵀ.mulVec v)) := by
  unfold normTwoSidedActGram
  rw [Matrix.sum_mulVec, dotProduct_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Matrix.smul_mulVec, dotProduct_smul, smul_eq_mul, Matrix.add_mulVec, dotProduct_add,
    quad_EtE, quad_EEt]

private lemma thm3_c_two_sided_fiber_recovery :
    -- General two-sided kernel theorem
    (∀ {M D : ℕ} (ops : Fin M → Matrix (Fin D) (Fin D) ℝ) (v : Fin D → ℝ),
      0 ≤ dotProduct v ((twoSidedActGram ops).mulVec v) ∧
      (dotProduct v ((twoSidedActGram ops).mulVec v) = 0 ↔
        ∀ k : Fin M, (ops k).mulVec v = v ∧ (ops k)ᵀ.mulVec v = v)) ∧
    -- Non-normal one-sided kernel miss vs two-sided detection on copy01_4
    (dotProduct vCopyKernel ((oneSidedActGram (fun _ : Fin 1 => copy01_4)).mulVec vCopyKernel) = 0 ∧
     dotProduct vCopyKernel ((twoSidedActGram (fun _ : Fin 1 => copy01_4)).mulVec vCopyKernel) = 2) ∧
    -- Pure-S_3 3D invariant line vs full 4D positive definiteness & 6× two-direction Rayleigh-quotient ratio reduction on (vE3, vS3Sum) (18 → 3)
    (vS3Sum ≠ 0 ∧
     dotProduct vS3Sum vS3Sum = 3 ∧
     dotProduct vE3 vE3 = 1 ∧
     dotProduct vS3Sum ((twoSidedActGram pureS3Ops4).mulVec vS3Sum) = 0 ∧
     (∀ v : Fin 4 → ℝ, v ≠ 0 → 0 < dotProduct v ((twoSidedActGram mixedSemiOps4).mulVec v)) ∧
     (∀ v : Fin 4 → ℝ, v ≠ 0 → 0 < dotProduct v ((normTwoSidedActGram mixedSemiOps4).mulVec v)) ∧
     dotProduct vS3Sum ((twoSidedActGram mixedSemiOps4).mulVec vS3Sum) = 4 ∧
     dotProduct vE3 ((twoSidedActGram mixedSemiOps4).mulVec vE3) = 24 ∧
     dotProduct vS3Sum ((normTwoSidedActGram mixedSemiOps4).mulVec vS3Sum) = 3 ∧
     dotProduct vE3 ((normTwoSidedActGram mixedSemiOps4).mulVec vE3) = 3 ∧
     rayleighQuot (twoSidedActGram mixedSemiOps4) vS3Sum = 4 / 3 ∧
     rayleighQuot (twoSidedActGram mixedSemiOps4) vE3 = 24 ∧
     rayleighQuot (normTwoSidedActGram mixedSemiOps4) vS3Sum = 1 ∧
     rayleighQuot (normTwoSidedActGram mixedSemiOps4) vE3 = 3 ∧
     rayleighQuot (twoSidedActGram mixedSemiOps4) vE3 /
       rayleighQuot (twoSidedActGram mixedSemiOps4) vS3Sum = 18 ∧
     rayleighQuot (normTwoSidedActGram mixedSemiOps4) vE3 /
       rayleighQuot (normTwoSidedActGram mixedSemiOps4) vS3Sum = 3) := by
  have hgen : ∀ {M D : ℕ} (ops : Fin M → Matrix (Fin D) (Fin D) ℝ) (v : Fin D → ℝ),
      0 ≤ dotProduct v ((twoSidedActGram ops).mulVec v) ∧
      (dotProduct v ((twoSidedActGram ops).mulVec v) = 0 ↔
        ∀ k : Fin M, (ops k).mulVec v = v ∧ (ops k)ᵀ.mulVec v = v) := by
    intro M D ops v
    rw [quad_twoSided]
    have hterm_nn : ∀ k : Fin M,
        0 ≤ dotProduct ((ops k - 1).mulVec v) ((ops k - 1).mulVec v) +
            dotProduct ((ops k - 1)ᵀ.mulVec v) ((ops k - 1)ᵀ.mulVec v) :=
      fun k => add_nonneg (dot_self_nonneg _) (dot_self_nonneg _)
    refine ⟨Finset.sum_nonneg fun k _ => hterm_nn k, ?_⟩
    rw [Finset.sum_eq_zero_iff_of_nonneg fun k _ => hterm_nn k]
    constructor
    · intro h k
      have hk := h k (Finset.mem_univ k)
      have ha : dotProduct ((ops k - 1).mulVec v) ((ops k - 1).mulVec v) = 0 := by
        linarith [dot_self_nonneg ((ops k - 1).mulVec v), dot_self_nonneg ((ops k - 1)ᵀ.mulVec v)]
      have hb : dotProduct ((ops k - 1)ᵀ.mulVec v) ((ops k - 1)ᵀ.mulVec v) = 0 := by
        linarith [dot_self_nonneg ((ops k - 1).mulVec v), dot_self_nonneg ((ops k - 1)ᵀ.mulVec v)]
      have h1 : (ops k - 1).mulVec v = 0 := (dot_self_eq_zero_iff _).mp ha
      have h2 : (ops k - 1)ᵀ.mulVec v = 0 := (dot_self_eq_zero_iff _).mp hb
      rw [Matrix.sub_mulVec, Matrix.one_mulVec, sub_eq_zero] at h1
      rw [Matrix.transpose_sub, Matrix.transpose_one, Matrix.sub_mulVec, Matrix.one_mulVec, sub_eq_zero] at h2
      exact ⟨h1, h2⟩
    · intro h k _
      have h1 : (ops k - 1).mulVec v = 0 := by
        rw [Matrix.sub_mulVec, Matrix.one_mulVec, (h k).1, sub_self]
      have h2 : (ops k - 1)ᵀ.mulVec v = 0 := by
        rw [Matrix.transpose_sub, Matrix.transpose_one, Matrix.sub_mulVec, Matrix.one_mulVec, (h k).2, sub_self]
      rw [h1, h2]; simp
  have hcopy_miss :
      dotProduct vCopyKernel ((oneSidedActGram (fun _ : Fin 1 => copy01_4)).mulVec vCopyKernel) = 0 := by
    unfold oneSidedActGram
    rw [Fin.sum_univ_one, quad_EtE]
    have h0 : (copy01_4 - 1).mulVec vCopyKernel = 0 := by
      ext i; fin_cases i <;> simp [copy01_4, vCopyKernel, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
    rw [h0]; simp
  have hcopy_hit :
      dotProduct vCopyKernel ((twoSidedActGram (fun _ : Fin 1 => copy01_4)).mulVec vCopyKernel) = 2 := by
    rw [quad_twoSided, Fin.sum_univ_one]
    have h0 : (copy01_4 - 1).mulVec vCopyKernel = 0 := by
      ext i; fin_cases i <;> simp [copy01_4, vCopyKernel, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
    have h1 : (copy01_4 - 1)ᵀ.mulVec vCopyKernel = ![1, -1, 0, 0] := by
      ext i; fin_cases i <;> simp [copy01_4, vCopyKernel, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
    rw [h0, h1]
    simp [dotProduct, Fin.sum_univ_four]; norm_num
  have hvsum_ne0 : vS3Sum ≠ 0 := by
    intro h; have h0 := congr_fun h 0; simp [vS3Sum] at h0
  have hs3_fix : ∀ k : Fin 3, (pureS3Ops4 k).mulVec vS3Sum = vS3Sum ∧ (pureS3Ops4 k)ᵀ.mulVec vS3Sum = vS3Sum := by
    intro k; match k with
    | 0 => constructor <;> (ext i; fin_cases i <;> simp [pureS3Ops4, s3R12, vS3Sum, Matrix.mulVec, dotProduct, Fin.sum_univ_four])
    | 1 => constructor <;> (ext i; fin_cases i <;> simp [pureS3Ops4, s3R23, vS3Sum, Matrix.mulVec, dotProduct, Fin.sum_univ_four])
    | 2 => constructor <;> (ext i; fin_cases i <;> simp [pureS3Ops4, s3R13, vS3Sum, Matrix.mulVec, dotProduct, Fin.sum_univ_four])
  have hs3_ker : dotProduct vS3Sum ((twoSidedActGram pureS3Ops4).mulVec vS3Sum) = 0 :=
    (hgen pureS3Ops4 vS3Sum).2.mpr hs3_fix
  -- Helper: any vector fixed by s3R12, s3R23, and reset0_4 is 0!
  have hfix_zero : ∀ v : Fin 4 → ℝ,
      s3R12.mulVec v = v → s3R23.mulVec v = v → reset0_4.mulVec v = v → v = 0 := by
    intro v h12 h23 hr0
    have hv0 : v 0 = 0 := by
      have h := congr_fun hr0 0; simp [reset0_4, Matrix.mulVec, dotProduct, Fin.sum_univ_four] at h; exact h.symm
    have hv1 : v 1 = 0 := by
      have h := congr_fun h12 0; simp [s3R12, Matrix.mulVec, dotProduct, Fin.sum_univ_four] at h; linarith
    have hv2 : v 2 = 0 := by
      have h := congr_fun h23 1; simp [s3R23, Matrix.mulVec, dotProduct, Fin.sum_univ_four] at h; linarith
    have hv3 : v 3 = 0 := by
      have h := congr_fun h12 3; simp [s3R12, Matrix.mulVec, dotProduct, Fin.sum_univ_four] at h; linarith
    ext i; fin_cases i <;> simp [hv0, hv1, hv2, hv3]
  have hpd_raw : ∀ v : Fin 4 → ℝ, v ≠ 0 → 0 < dotProduct v ((twoSidedActGram mixedSemiOps4).mulVec v) := by
    intro v hv
    have hnn := (hgen mixedSemiOps4 v).1
    have hne0 : dotProduct v ((twoSidedActGram mixedSemiOps4).mulVec v) ≠ 0 := by
      intro h0
      have hall := (hgen mixedSemiOps4 v).2.mp h0
      exact hv (hfix_zero v (hall 0).1 (hall 1).1 (hall 4).1)
    exact lt_of_le_of_ne hnn hne0.symm
  -- Exact frobSq (mixedSemiOps4 k - 1) for all 5 operators: 8, 8, 8, 2, 1!
  have hf0 : ZeroNNFrontier.frobSq (s3R12 - 1) = 8 := by
    unfold ZeroNNFrontier.frobSq; simp [s3R12, Fin.sum_univ_four]; norm_num
  have hf1 : ZeroNNFrontier.frobSq (s3R23 - 1) = 8 := by
    unfold ZeroNNFrontier.frobSq; simp [s3R23, Fin.sum_univ_four]; norm_num
  have hf2 : ZeroNNFrontier.frobSq (s3R13 - 1) = 8 := by
    unfold ZeroNNFrontier.frobSq; simp [s3R13, Fin.sum_univ_four]; norm_num
  have hf3 : ZeroNNFrontier.frobSq (copy01_4 - 1) = 2 := by
    unfold ZeroNNFrontier.frobSq; simp [copy01_4, Fin.sum_univ_four]; norm_num
  have hf4 : ZeroNNFrontier.frobSq (reset0_4 - 1) = 1 := by
    unfold ZeroNNFrontier.frobSq; simp [reset0_4, Fin.sum_univ_four]
  have hfpos : ∀ k : Fin 5, 0 < 1 / ZeroNNFrontier.frobSq (mixedSemiOps4 k - 1) := fun k => by
    match k with
    | 0 => change 0 < 1 / ZeroNNFrontier.frobSq (s3R12 - 1); rw [hf0]; norm_num
    | 1 => change 0 < 1 / ZeroNNFrontier.frobSq (s3R23 - 1); rw [hf1]; norm_num
    | 2 => change 0 < 1 / ZeroNNFrontier.frobSq (s3R13 - 1); rw [hf2]; norm_num
    | 3 => change 0 < 1 / ZeroNNFrontier.frobSq (copy01_4 - 1); rw [hf3]; norm_num
    | 4 => change 0 < 1 / ZeroNNFrontier.frobSq (reset0_4 - 1); rw [hf4]; norm_num
  have hpd_norm : ∀ v : Fin 4 → ℝ, v ≠ 0 → 0 < dotProduct v ((normTwoSidedActGram mixedSemiOps4).mulVec v) := by
    intro v hv
    rw [quad_normTwoSided]
    have htnn : ∀ k : Fin 5,
        0 ≤ (1 / ZeroNNFrontier.frobSq (mixedSemiOps4 k - 1)) *
          (dotProduct ((mixedSemiOps4 k - 1).mulVec v) ((mixedSemiOps4 k - 1).mulVec v) +
           dotProduct ((mixedSemiOps4 k - 1)ᵀ.mulVec v) ((mixedSemiOps4 k - 1)ᵀ.mulVec v)) :=
      fun k => mul_nonneg (hfpos k).le (add_nonneg (dot_self_nonneg _) (dot_self_nonneg _))
    have hnn : 0 ≤ ∑ k : Fin 5, (1 / ZeroNNFrontier.frobSq (mixedSemiOps4 k - 1)) *
        (dotProduct ((mixedSemiOps4 k - 1).mulVec v) ((mixedSemiOps4 k - 1).mulVec v) +
         dotProduct ((mixedSemiOps4 k - 1)ᵀ.mulVec v) ((mixedSemiOps4 k - 1)ᵀ.mulVec v)) :=
      Finset.sum_nonneg fun k _ => htnn k
    have hne0 : (∑ k : Fin 5, (1 / ZeroNNFrontier.frobSq (mixedSemiOps4 k - 1)) *
        (dotProduct ((mixedSemiOps4 k - 1).mulVec v) ((mixedSemiOps4 k - 1).mulVec v) +
         dotProduct ((mixedSemiOps4 k - 1)ᵀ.mulVec v) ((mixedSemiOps4 k - 1)ᵀ.mulVec v))) ≠ 0 := by
      intro h0
      have hall := (Finset.sum_eq_zero_iff_of_nonneg fun k _ => htnn k).mp h0
      have hfix : ∀ k : Fin 5, (mixedSemiOps4 k).mulVec v = v := by
        intro k
        have hk := hall k (Finset.mem_univ k)
        have hsum0 : dotProduct ((mixedSemiOps4 k - 1).mulVec v) ((mixedSemiOps4 k - 1).mulVec v) +
            dotProduct ((mixedSemiOps4 k - 1)ᵀ.mulVec v) ((mixedSemiOps4 k - 1)ᵀ.mulVec v) = 0 :=
          (mul_eq_zero.mp hk).resolve_left (hfpos k).ne'
        have ha : dotProduct ((mixedSemiOps4 k - 1).mulVec v) ((mixedSemiOps4 k - 1).mulVec v) = 0 := by
          linarith [dot_self_nonneg ((mixedSemiOps4 k - 1).mulVec v), dot_self_nonneg ((mixedSemiOps4 k - 1)ᵀ.mulVec v)]
        have hv0 := (dot_self_eq_zero_iff _).mp ha
        rw [Matrix.sub_mulVec, Matrix.one_mulVec, sub_eq_zero] at hv0
        exact hv0
      exact hv (hfix_zero v (hfix 0) (hfix 1) (hfix 4))
    exact lt_of_le_of_ne hnn hne0.symm
  -- Exact quadratic-form evaluations on vS3Sum and vE3!
  have hS_vsum : ∀ (M : Matrix (Fin 4) (Fin 4) ℝ),
      M.mulVec vS3Sum = vS3Sum → Mᵀ.mulVec vS3Sum = vS3Sum →
      dotProduct ((M - 1).mulVec vS3Sum) ((M - 1).mulVec vS3Sum) +
      dotProduct ((M - 1)ᵀ.mulVec vS3Sum) ((M - 1)ᵀ.mulVec vS3Sum) = 0 := by
    intro M h1 h2
    have ha : (M - 1).mulVec vS3Sum = 0 := by rw [Matrix.sub_mulVec, Matrix.one_mulVec, h1, sub_self]
    have hb : (M - 1)ᵀ.mulVec vS3Sum = 0 := by
      rw [Matrix.transpose_sub, Matrix.transpose_one, Matrix.sub_mulVec, Matrix.one_mulVec, h2, sub_self]
    rw [ha, hb]; simp
  have hcopy_vsum :
      dotProduct ((copy01_4 - 1).mulVec vS3Sum) ((copy01_4 - 1).mulVec vS3Sum) +
      dotProduct ((copy01_4 - 1)ᵀ.mulVec vS3Sum) ((copy01_4 - 1)ᵀ.mulVec vS3Sum) = 2 := by
    have h1 : (copy01_4 - 1).mulVec vS3Sum = 0 := by
      ext i; fin_cases i <;> simp [copy01_4, vS3Sum, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
    have h2 : (copy01_4 - 1)ᵀ.mulVec vS3Sum = ![1, -1, 0, 0] := by
      ext i; fin_cases i <;> simp [copy01_4, vS3Sum, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
    rw [h1, h2]; simp [dotProduct, Fin.sum_univ_four]; norm_num
  have hreset_vsum :
      dotProduct ((reset0_4 - 1).mulVec vS3Sum) ((reset0_4 - 1).mulVec vS3Sum) +
      dotProduct ((reset0_4 - 1)ᵀ.mulVec vS3Sum) ((reset0_4 - 1)ᵀ.mulVec vS3Sum) = 2 := by
    have h1 : (reset0_4 - 1).mulVec vS3Sum = ![-1, 0, 0, 0] := by
      ext i; fin_cases i <;> simp [reset0_4, vS3Sum, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
    have h2 : (reset0_4 - 1)ᵀ.mulVec vS3Sum = ![-1, 0, 0, 0] := by
      ext i; fin_cases i <;> simp [reset0_4, vS3Sum, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
    rw [h1, h2]; simp [dotProduct, Fin.sum_univ_four]; norm_num
  have hq_raw_vsum : dotProduct vS3Sum ((twoSidedActGram mixedSemiOps4).mulVec vS3Sum) = 4 := by
    rw [quad_twoSided, Fin.sum_univ_five]
    change (dotProduct ((s3R12 - 1).mulVec vS3Sum) ((s3R12 - 1).mulVec vS3Sum) +
            dotProduct ((s3R12 - 1)ᵀ.mulVec vS3Sum) ((s3R12 - 1)ᵀ.mulVec vS3Sum)) +
           (dotProduct ((s3R23 - 1).mulVec vS3Sum) ((s3R23 - 1).mulVec vS3Sum) +
            dotProduct ((s3R23 - 1)ᵀ.mulVec vS3Sum) ((s3R23 - 1)ᵀ.mulVec vS3Sum)) +
           (dotProduct ((s3R13 - 1).mulVec vS3Sum) ((s3R13 - 1).mulVec vS3Sum) +
            dotProduct ((s3R13 - 1)ᵀ.mulVec vS3Sum) ((s3R13 - 1)ᵀ.mulVec vS3Sum)) +
           (dotProduct ((copy01_4 - 1).mulVec vS3Sum) ((copy01_4 - 1).mulVec vS3Sum) +
            dotProduct ((copy01_4 - 1)ᵀ.mulVec vS3Sum) ((copy01_4 - 1)ᵀ.mulVec vS3Sum)) +
           (dotProduct ((reset0_4 - 1).mulVec vS3Sum) ((reset0_4 - 1).mulVec vS3Sum) +
            dotProduct ((reset0_4 - 1)ᵀ.mulVec vS3Sum) ((reset0_4 - 1)ᵀ.mulVec vS3Sum)) = 4
    rw [hS_vsum s3R12 (hs3_fix 0).1 (hs3_fix 0).2, hS_vsum s3R23 (hs3_fix 1).1 (hs3_fix 1).2,
      hS_vsum s3R13 (hs3_fix 2).1 (hs3_fix 2).2, hcopy_vsum, hreset_vsum]
    norm_num
  have hm0 : mixedSemiOps4 0 = s3R12 := rfl
  have hm1 : mixedSemiOps4 1 = s3R23 := rfl
  have hm2 : mixedSemiOps4 2 = s3R13 := rfl
  have hm3 : mixedSemiOps4 3 = copy01_4 := rfl
  have hm4 : mixedSemiOps4 4 = reset0_4 := rfl
  have hq_norm_vsum : dotProduct vS3Sum ((normTwoSidedActGram mixedSemiOps4).mulVec vS3Sum) = 3 := by
    rw [quad_normTwoSided, Fin.sum_univ_five]
    simp only [hm0, hm1, hm2, hm3, hm4]
    rw [hS_vsum s3R12 (hs3_fix 0).1 (hs3_fix 0).2, hS_vsum s3R23 (hs3_fix 1).1 (hs3_fix 1).2,
      hS_vsum s3R13 (hs3_fix 2).1 (hs3_fix 2).2, hcopy_vsum, hreset_vsum, hf3, hf4]
    norm_num
  have hs12_e3 : dotProduct ((s3R12 - 1).mulVec vE3) ((s3R12 - 1).mulVec vE3) +
      dotProduct ((s3R12 - 1)ᵀ.mulVec vE3) ((s3R12 - 1)ᵀ.mulVec vE3) = 8 := by
    have h1 : (s3R12 - 1).mulVec vE3 = ![0, 0, 0, -2] := by
      ext i
      match i with
      | 0 | 1 | 2 => simp [s3R12, vE3, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
      | 3 => simp [s3R12, vE3, Matrix.mulVec, dotProduct, Fin.sum_univ_four]; norm_num
    have h2 : (s3R12 - 1)ᵀ.mulVec vE3 = ![0, 0, 0, -2] := by
      ext i
      match i with
      | 0 | 1 | 2 => simp [s3R12, vE3, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
      | 3 => simp [s3R12, vE3, Matrix.mulVec, dotProduct, Fin.sum_univ_four]; norm_num
    rw [h1, h2]; simp [dotProduct, Fin.sum_univ_four]; norm_num
  have hs23_e3 : dotProduct ((s3R23 - 1).mulVec vE3) ((s3R23 - 1).mulVec vE3) +
      dotProduct ((s3R23 - 1)ᵀ.mulVec vE3) ((s3R23 - 1)ᵀ.mulVec vE3) = 8 := by
    have h1 : (s3R23 - 1).mulVec vE3 = ![0, 0, 0, -2] := by
      ext i
      match i with
      | 0 | 1 | 2 => simp [s3R23, vE3, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
      | 3 => simp [s3R23, vE3, Matrix.mulVec, dotProduct, Fin.sum_univ_four]; norm_num
    have h2 : (s3R23 - 1)ᵀ.mulVec vE3 = ![0, 0, 0, -2] := by
      ext i
      match i with
      | 0 | 1 | 2 => simp [s3R23, vE3, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
      | 3 => simp [s3R23, vE3, Matrix.mulVec, dotProduct, Fin.sum_univ_four]; norm_num
    rw [h1, h2]; simp [dotProduct, Fin.sum_univ_four]; norm_num
  have hs13_e3 : dotProduct ((s3R13 - 1).mulVec vE3) ((s3R13 - 1).mulVec vE3) +
      dotProduct ((s3R13 - 1)ᵀ.mulVec vE3) ((s3R13 - 1)ᵀ.mulVec vE3) = 8 := by
    have h1 : (s3R13 - 1).mulVec vE3 = ![0, 0, 0, -2] := by
      ext i
      match i with
      | 0 | 1 | 2 => simp [s3R13, vE3, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
      | 3 => simp [s3R13, vE3, Matrix.mulVec, dotProduct, Fin.sum_univ_four]; norm_num
    have h2 : (s3R13 - 1)ᵀ.mulVec vE3 = ![0, 0, 0, -2] := by
      ext i
      match i with
      | 0 | 1 | 2 => simp [s3R13, vE3, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
      | 3 => simp [s3R13, vE3, Matrix.mulVec, dotProduct, Fin.sum_univ_four]; norm_num
    rw [h1, h2]; simp [dotProduct, Fin.sum_univ_four]; norm_num
  have hcopy_e3 : dotProduct ((copy01_4 - 1).mulVec vE3) ((copy01_4 - 1).mulVec vE3) +
      dotProduct ((copy01_4 - 1)ᵀ.mulVec vE3) ((copy01_4 - 1)ᵀ.mulVec vE3) = 0 := by
    have h1 : (copy01_4 - 1).mulVec vE3 = 0 := by
      ext i; fin_cases i <;> simp [copy01_4, vE3, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
    have h2 : (copy01_4 - 1)ᵀ.mulVec vE3 = 0 := by
      ext i; fin_cases i <;> simp [copy01_4, vE3, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
    rw [h1, h2]; simp
  have hreset_e3 : dotProduct ((reset0_4 - 1).mulVec vE3) ((reset0_4 - 1).mulVec vE3) +
      dotProduct ((reset0_4 - 1)ᵀ.mulVec vE3) ((reset0_4 - 1)ᵀ.mulVec vE3) = 0 := by
    have h1 : (reset0_4 - 1).mulVec vE3 = 0 := by
      ext i; fin_cases i <;> simp [reset0_4, vE3, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
    have h2 : (reset0_4 - 1)ᵀ.mulVec vE3 = 0 := by
      ext i; fin_cases i <;> simp [reset0_4, vE3, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
    rw [h1, h2]; simp
  have hq_raw_e3 : dotProduct vE3 ((twoSidedActGram mixedSemiOps4).mulVec vE3) = 24 := by
    rw [quad_twoSided, Fin.sum_univ_five]
    simp only [hm0, hm1, hm2, hm3, hm4]
    rw [hs12_e3, hs23_e3, hs13_e3, hcopy_e3, hreset_e3]
    norm_num
  have hq_norm_e3 : dotProduct vE3 ((normTwoSidedActGram mixedSemiOps4).mulVec vE3) = 3 := by
    rw [quad_normTwoSided, Fin.sum_univ_five]
    simp only [hm0, hm1, hm2, hm3, hm4]
    rw [hs12_e3, hs23_e3, hs13_e3, hcopy_e3, hreset_e3, hf0, hf1, hf2]
    norm_num
  have hnorm_vsum : dotProduct vS3Sum vS3Sum = 3 := by
    simp [vS3Sum, dotProduct, Fin.sum_univ_four]; norm_num
  have hnorm_e3 : dotProduct vE3 vE3 = 1 := by
    simp [vE3, dotProduct, Fin.sum_univ_four]
  have hr_raw_vsum : rayleighQuot (twoSidedActGram mixedSemiOps4) vS3Sum = 4 / 3 := by
    unfold rayleighQuot; rw [hq_raw_vsum, hnorm_vsum]
  have hr_raw_e3 : rayleighQuot (twoSidedActGram mixedSemiOps4) vE3 = 24 := by
    unfold rayleighQuot; rw [hq_raw_e3, hnorm_e3, div_one]
  have hr_norm_vsum : rayleighQuot (normTwoSidedActGram mixedSemiOps4) vS3Sum = 1 := by
    unfold rayleighQuot; rw [hq_norm_vsum, hnorm_vsum]; norm_num
  have hr_norm_e3 : rayleighQuot (normTwoSidedActGram mixedSemiOps4) vE3 = 3 := by
    unfold rayleighQuot; rw [hq_norm_e3, hnorm_e3, div_one]
  have hratio_raw :
      rayleighQuot (twoSidedActGram mixedSemiOps4) vE3 /
        rayleighQuot (twoSidedActGram mixedSemiOps4) vS3Sum = 18 := by
    rw [hr_raw_e3, hr_raw_vsum]; norm_num
  have hratio_norm :
      rayleighQuot (normTwoSidedActGram mixedSemiOps4) vE3 /
        rayleighQuot (normTwoSidedActGram mixedSemiOps4) vS3Sum = 3 := by
    rw [hr_norm_e3, hr_norm_vsum]; norm_num
  exact ⟨hgen, ⟨hcopy_miss, hcopy_hit⟩,
    ⟨hvsum_ne0, hnorm_vsum, hnorm_e3, hs3_ker, hpd_raw, hpd_norm,
     hq_raw_vsum, hq_raw_e3, hq_norm_vsum, hq_norm_e3,
     hr_raw_vsum, hr_raw_e3, hr_norm_vsum, hr_norm_e3, hratio_raw, hratio_norm⟩⟩

/-- **THEOREM 3 (`root := .mathematics`):**
Mixed Reversible-Plus-Singular Generator Classification & Two-Sided Normalized Fiber Recovery:
1. **(3a) `O(D)`-Invariant Classification Defects & Involution–Idempotent Mutual Exclusivity:**
   Proves `orthDefect` and `idempDefect` are `≥ 0`, identically invariant under `O(D)` conjugation,
   vanish iff `Aᵀ A = 1` / `A² = A`, and no non-identity matrix (`A ≠ 1`) can have both
   `involutionDefect A = 0` and `idempDefect A = 0`.
2. **(3b) Concrete `D = 4` Mixed Generator Family (`s3R12, copy01_4, reset0_4`):** Proves `copy01_4`
   and `reset0_4` are singular (`det = 0`), exact idempotents (`idempDefect = 0`), non-orthogonal
   (`orthDefect = 2, 1`), `copy01_4` is non-normal (`Aᵀ A ≠ A Aᵀ`), `s3R12` has `orthDefect = 0`,
   `involutionDefect = 0`, `idempDefect = 8`, and the three cross-commutators `[copy01_4, reset0_4]`,
   `[copy01_4, s3R12]`, and `[reset0_4, s3R12]` have strictly positive Frobenius squares `1, 4, 2`.
3. **(3c) Two-Sided Activity Gram Kernel Theorem, Single-Generator Non-Normal Witness, & Full 4D
   Fiber Expansion:** Proves `vᵀ (twoSidedActGram ops) v ≥ 0` and
   `= 0 ↔ ∀ k, (ops k) *ᵥ v = v ∧ (ops k)ᵀ *ᵥ v = v`; proves `vCopyKernel = ![1, 1, 0, 0]` has `0`
   one-sided energy yet `2` two-sided energy on the single non-normal generator `copy01_4`; proves
   `vS3Sum = ![1, 1, 1, 0]` (`≠ 0`, `‖vS3Sum‖² = 3`) lies in the kernel of
   `twoSidedActGram pureS3Ops4`, whereas both `twoSidedActGram mixedSemiOps4` and
   `normTwoSidedActGram mixedSemiOps4` are strictly positive definite on all `v ≠ 0`; proves exact
   unnormalized quadratic-form values `(4, 24) → (3, 3)` on `(vS3Sum, vE3)` (`‖vE3‖² = 1`) and exact
   norm-independent Rayleigh quotients `(4/3, 24) → (1, 3)`, compressing the **two-direction**
   Rayleigh-quotient ratio `R(vE3) / R(vS3Sum)` by an exact factor of `6×` from `18` down to `3`
   (see HARD BOUNDARY for the full 4×4 matrix eigenvalue spread `≈ 19.12 → 6.68`). -/
theorem mixed_semigroup_self_classification_and_two_sided_fiber_recovery :
    -- (3a) O(D)-invariant classification defects & involution-idempotent mutual exclusivity
    ((∀ {D : ℕ} (U A : Matrix (Fin D) (Fin D) ℝ),
        Uᵀ * U = 1 → U * Uᵀ = 1 →
        0 ≤ orthDefect A ∧
        0 ≤ idempDefect A ∧
        orthDefect (U * A * Uᵀ) = orthDefect A ∧
        idempDefect (U * A * Uᵀ) = idempDefect A) ∧
     (∀ {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ),
        (orthDefect A = 0 ↔ Aᵀ * A = 1) ∧
        (idempDefect A = 0 ↔ A * A = A)) ∧
     (∀ {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ),
        involutionDefect A = 0 → idempDefect A = 0 → A = 1) ∧
     (∀ {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ),
        A ≠ 1 → ¬ (involutionDefect A = 0 ∧ idempDefect A = 0))) ∧
    -- (3b) Concrete D = 4 mixed reversible + singular idempotent generator witness
    (copy01_4.det = 0 ∧
     reset0_4.det = 0 ∧
     idempDefect copy01_4 = 0 ∧
     idempDefect reset0_4 = 0 ∧
     orthDefect copy01_4 = 2 ∧
     orthDefect reset0_4 = 1 ∧
     copy01_4ᵀ * copy01_4 ≠ copy01_4 * copy01_4ᵀ ∧
     orthDefect s3R12 = 0 ∧
     involutionDefect s3R12 = 0 ∧
     idempDefect s3R12 = 8 ∧
     ZeroNNFrontier.frobSq (matComm copy01_4 reset0_4) = 1 ∧
     ZeroNNFrontier.frobSq (matComm copy01_4 s3R12) = 4 ∧
     ZeroNNFrontier.frobSq (matComm reset0_4 s3R12) = 2) ∧
    -- (3c) Two-sided activity Gram kernel theorem, non-normal witness, 4D fiber expansion, & two-direction Rayleigh ratio
    ((∀ {M D : ℕ} (ops : Fin M → Matrix (Fin D) (Fin D) ℝ) (v : Fin D → ℝ),
        0 ≤ dotProduct v ((twoSidedActGram ops).mulVec v) ∧
        (dotProduct v ((twoSidedActGram ops).mulVec v) = 0 ↔
          ∀ k : Fin M, (ops k).mulVec v = v ∧ (ops k)ᵀ.mulVec v = v)) ∧
     (dotProduct vCopyKernel ((oneSidedActGram (fun _ : Fin 1 => copy01_4)).mulVec vCopyKernel) = 0 ∧
      dotProduct vCopyKernel ((twoSidedActGram (fun _ : Fin 1 => copy01_4)).mulVec vCopyKernel) = 2) ∧
     (vS3Sum ≠ 0 ∧
      dotProduct vS3Sum vS3Sum = 3 ∧
      dotProduct vE3 vE3 = 1 ∧
      dotProduct vS3Sum ((twoSidedActGram pureS3Ops4).mulVec vS3Sum) = 0 ∧
      (∀ v : Fin 4 → ℝ, v ≠ 0 → 0 < dotProduct v ((twoSidedActGram mixedSemiOps4).mulVec v)) ∧
      (∀ v : Fin 4 → ℝ, v ≠ 0 → 0 < dotProduct v ((normTwoSidedActGram mixedSemiOps4).mulVec v)) ∧
      dotProduct vS3Sum ((twoSidedActGram mixedSemiOps4).mulVec vS3Sum) = 4 ∧
      dotProduct vE3 ((twoSidedActGram mixedSemiOps4).mulVec vE3) = 24 ∧
      dotProduct vS3Sum ((normTwoSidedActGram mixedSemiOps4).mulVec vS3Sum) = 3 ∧
      dotProduct vE3 ((normTwoSidedActGram mixedSemiOps4).mulVec vE3) = 3 ∧
      rayleighQuot (twoSidedActGram mixedSemiOps4) vS3Sum = 4 / 3 ∧
      rayleighQuot (twoSidedActGram mixedSemiOps4) vE3 = 24 ∧
      rayleighQuot (normTwoSidedActGram mixedSemiOps4) vS3Sum = 1 ∧
      rayleighQuot (normTwoSidedActGram mixedSemiOps4) vE3 = 3 ∧
      rayleighQuot (twoSidedActGram mixedSemiOps4) vE3 /
        rayleighQuot (twoSidedActGram mixedSemiOps4) vS3Sum = 18 ∧
      rayleighQuot (normTwoSidedActGram mixedSemiOps4) vE3 /
        rayleighQuot (normTwoSidedActGram mixedSemiOps4) vS3Sum = 3)) :=
  ⟨thm3_a_defect_dichotomy, thm3_b_mixed_witness, thm3_c_two_sided_fiber_recovery⟩

/-! ## Registered Rung-0 NodeMeta Entries -/

section RegisteredNodes

def node_context_lift_operator_pythagorean_residual_and_ambiguity_separation : NodeMeta :=
  { decl := ``context_lift_operator_pythagorean_residual_and_ambiguity_separation,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "RESIDUAL-VARIANCE CONTEXT-LIFT LAW (PYTHAGOREAN OPERATOR SPLITTING): proves exact Pythagorean operator variance decomposition unigramResidual w A B = contextSplitEnergy w A + frobSq (unigramMean w A - B) for any weights summing to 1; proves oracle lifting gives contextLiftedResidual w A A = 0, B = unigramMean w A is the unique global minimizer, contextSplitEnergy = 0 iff all positive-weight contexts share a single operator, and any two distinct positive-weight contexts yield strictly positive irreducible residual 0 < contextSplitEnergy ≤ unigramResidual w A B for every unigram B; proves left-orthogonal (UᵀU = 1) conjugation invariance, concrete D = 4 phrase witness phraseContexts4 (0 ↦ 1, 1 ↦ s3R12) with singular unigram mean (det = 0), contextSplitEnergy = 2, and lifted residual 0, alongside the deterministic constant-operator identity 0 + σ_sq = σ_sq",
    paper := "Foundation/Rung0_Substrate/ContextLiftSemigroupCurvatureAndFiberRecovery.lean (Module 28, Part 1)" }

def node_max_pairwise_commutator_vocab_invariance_and_sum_inflation_obstruction : NodeMeta :=
  { decl := ``max_pairwise_commutator_vocab_invariance_and_sum_inflation_obstruction,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "MAX-PAIRWISE QUARTIC COMMUTATOR CEILING & O(V) SUM-INFLATION OBSTRUCTION: defines maxPairCommCurv A a = sup'_b ‖[A_a, A_b]‖_F² on non-empty matrix families; proves nonnegativity, exact O(D) conjugation invariance, exact vanishing iff A_a commutes with every A_b, and the uniform quartic ceiling maxPairCommCurv A a ≤ 4 ‖A_a - 1‖_F² ε² (for any ε : ℝ) whenever every non-commuting partner has ‖A_b - 1‖_F² ≤ ε²; proves on the explicit D = 2 deterministic family decoyFillerFamily V ε (orthogonal reflection diag(-1,1) at index 0 plus V identical perturbations filler2 ε) that at decoy index 0, summed marginalGroupCurv = V · (8 ε²) exceeds any threshold T > 8 ε² for large enough V (whenever ε ≠ 0), whereas maxPairCommCurv ≤ 8 ε² (= 8 ε² for all V > 0) stays strictly < T for every V : ℕ",
    paper := "Foundation/Rung0_Substrate/ContextLiftSemigroupCurvatureAndFiberRecovery.lean (Module 28, Part 2)" }

def node_mixed_semigroup_self_classification_and_two_sided_fiber_recovery : NodeMeta :=
  { decl := ``mixed_semigroup_self_classification_and_two_sided_fiber_recovery,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "MIXED REVERSIBLE-SINGULAR GENERATOR CLASSIFICATION & TWO-SIDED NORMALIZED FIBER RECOVERY: proves nonnegativity, O(D) conjugation invariance, and zero characterizations of orthDefect ‖AᵀA - 1‖_F² and idempDefect ‖A² - A‖_F², plus involution-idempotent mutual exclusivity (no A ≠ 1 can have both involutionDefect = 0 and idempDefect = 0); constructs D = 4 5-generator mixed family mixedSemiOps4 (s3R12, s3R23, s3R13, copy01_4, reset0_4) proving copy01_4 and reset0_4 are singular (det = 0), exact idempotents (idempDefect = 0), non-orthogonal (orthDefect = 2, 1), copy01_4 is non-normal (AᵀA ≠ AAᵀ), s3R12 has orthDefect = involutionDefect = 0 and idempDefect = 8, and the three cross-commutators [copy01_4, reset0_4], [copy01_4, s3R12], [reset0_4, s3R12] have frobSq = 1, 4, 2; proves exact two-sided activity Gram kernel theorem (vᵀ (twoSidedActGram ops) v = 0 ↔ ∀ k, ops_k v = v ∧ ops_kᵀ v = v), single-generator one-sided kernel miss vs two-sided detection (0 vs 2 on vCopyKernel for copy01_4), pure-S_3 kernel vS3Sum ≠ 0 (‖vS3Sum‖² = 3) vs full 4D positive definiteness of both twoSidedActGram and normTwoSidedActGram on mixedSemiOps4, unnormalized quadratic forms (4, 24) → (3, 3) on (vS3Sum, vE3), and exact 6× two-direction Rayleigh-quotient ratio reduction R(vE3)/R(vS3Sum) from 18 (24 vs 4/3) down to 3 (3 vs 1) (full 4×4 spectral spread ≈ 19.12 → 6.68, ≈ 2.86×)",
    paper := "Foundation/Rung0_Substrate/ContextLiftSemigroupCurvatureAndFiberRecovery.lean (Module 28, Part 3)" }

end RegisteredNodes

end

end Foundation.Rung0.ContextLiftSemigroupCurvatureAndFiberRecovery
