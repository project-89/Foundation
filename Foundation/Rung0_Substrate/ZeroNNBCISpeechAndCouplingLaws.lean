/-
Pure-Physics BCI Speech, Zero-Label Cross-Human Coupling & Causal Grounding Laws
(Companion Lean 4 module for Pilots J1, K1, K2, and K3 in `experiments/zero_nn_eeg_manifold/`
and `living_mind/`, compiled against `project-89/Foundation` Lean 4.31.0-rc1 + Mathlib,
`0 sorry`, standard classical axioms `[propext, Classical.choice, Quot.sound]` only).

Honest Scope Boundary:
  These 16 kernel-checked theorems formalize exact linear-algebraic, orthogonal-group,
  real-analytic (`ContDiff ℝ ⊤` / `HasDerivAt`), autocorrelation, and trajectory-geometry laws
  characterizing the mechanisms and failure edges discovered across Pilots J1–K3. Every theorem
  below is a standalone pure-mathematics or idealized-controller law; no theorem asserts formal
  equivalence to a Python script, or that a biological cortex, fMRI scanner, or empirical corpus
  satisfies idealized hypotheses without empirical measurement. Specific idealized-surrogate gaps
  relative to the Python runtime (`living_mind/organism.py`, `living_mind/thought_n2.py`, and
  `run_pilot_k3_unified_conv_causal_living_mind.py`) are disclosed explicitly in each section.

Five Theorem Families (Edges 7–11 · 16 Kernel-Checked Theorems, ALL audited via `#print axioms`):
  Edge 7 — Zero-Label Cross-Human Dual-Gram Transfer & Two-Stage Ridge Homothety (4 theorems):
    7a. `dual_gram_orthogonal_sensor_invariance`
        (`(X_A * Q) * (X_A * Q)ᵀ = X_A * X_Aᵀ` for any orthogonal sensor gauge `Q * Qᵀ = 1`)
    7b. `dual_gram_cross_subject_zero_label_recovery`
        (calibration-identifiability theorem: given spanning unlabeled calibration stimuli
        `Z_cal_pinv * Z_cal = 1` and right-invertible `A_B`, an unlabeled alignment `W_AB` exists
        AND EVERY `W_AB` solving `(Z_cal * A_B) * W_AB = Z_cal * A_A` recovers `A_B * W_AB = A_A`
        and Subject A's exact language prediction on every unseen `Z_test`, plus Gram invariance)
    7c. `dual_gram_primal_ridge_equivalence`
        (exact un-truncated dual-to-primal ridge normal-equation intertwining
        `Xᵀ (X Xᵀ + λ I) = (Xᵀ X + λ I) Xᵀ`, solution lift `W = Xᵀ α`, and cross-Gram prediction)
    7d. `two_stage_ridge_contraction_and_homothety_angle_invariance`
        (strict scalar/commuting-mode two-stage radial contraction
        `0 < (σ₁²/(σ₁²+λ₁))·(σ₂²/(σ₂²+λ₂)) < σ₂²/(σ₂²+λ₂) < 1` and exact `unitDir`/`cosSim`
        invariance under any positive radial homothety `ρ • u`)
  Edge 8 — Full `O(D)`-Invariant Hub-Discounting Specificity & `C^∞` Smooth SNR Gating (4 theorems):
    8a. `specificity_scores_full_orthogonal_invariant`
        (exact invariance of `rawScore`, `peakScore`, `meanScore`, `varScore`, `zContrast`,
        `runnerUpMargin`, and idealized linear `specificityGrounding` under ANY linear isometry
        `Q : E ≃ₗᵢ[ℝ] E`, covering both rotations and improper reflections `det(Q) = -1`)
    8b. `isotropic_hub_shift_inflates_peak_leaves_specificity_invariant`
        (uniform hub shift `h i + c` with `c > 0` strictly inflates `peakScore` by `+c`, while
        leaving centered residuals `h i - meanScore h`, `varScore`, `zContrast`, and
        `runnerUpMargin` identically invariant)
    8c. `smooth_sigmoid_snr_hasDerivAt_pos_and_strictMono`
        (`smoothSnrGate mid half kSlope` maps `ℝ → (0, 1)`, is `ContDiff ℝ ⊤` (`C^∞`), has
        strictly positive derivative `(kSlope / half) * s * (1 - s) > 0` everywhere, and is
        `StrictMono`)
    8d. `piecewise_clip_zero_slope_saturation_obstruction`
        (piecewise `clip01` collapses all `x ≤ 0` to `0` and all `1 ≤ x` to `1`, has exact zero
        derivative `HasDerivAt clip01 0 x` on `(-∞, 0)` and `(1, ∞)`, while `smoothSnrGate`
        strictly separates every `g₁ < g₂`)
  Edge 9 — Hemodynamic Autocorrelation Self-Grounding & Refractory Horizon Law (3 theorems):
    9a. `causal_foldcore_autocorrelation_self_match_saturation`
        (a causally folded lag-`τ` cold page forces combined peak coherence `≥ ρ₀` identically on
        BOTH real and circularly shifted autocorrelated streams)
    9b. `foldcore_warmup_time_threshold_inversion`
        (for `τ < T`, public-only peak coherence stays `< θ` for all ticks while post-fold
        autocorrelated ticks `τ ≤ t`—manifestly nonempty—exceed `θ` regardless of semantic match)
    9c. `refractory_horizon_or_public_only_gate_restores_separation`
        (excluding near-lag cold pages or gating strictly on public anchors restores strict
        `smoothSnrGate(real) > smoothSnrGate(shifted)` separation on the isolated `u_snr` sub-gate)
  Edge 10 — Centroid-Anisotropy Raw-Inner-Product Reversal vs. Circular-Shift Cancellation (3 theorems):
    10a. `centroid_anisotropy_raw_inner_product_reversal`
         (exact unnormalized mean inner-product formulas showing a brain-blind constant centroid
         predictor strictly beats an aligned decoder whenever `(1 - α) ‖μ‖² > β · (1/T) ∑ ‖r_t‖²`)
    10b. `circular_shift_null_average_equals_outer_mean_inner`
         (exact identity: uniform average over all `T` circular shifts `0..T-1` equals `⟪ā, b̄⟫`)
    10c. `circular_shift_excess_cancels_centroid_and_recovers_covariance`
         (`circExcess a b` equals exact centered covariance `(1/T) ∑ ⟪a_t - ā, b_t - b̄⟫`, is
         strictly invariant under arbitrary constant centroid shifts, yields `0` on boilerplate,
         recovers `β · (1/T) ∑ ‖r_t‖²`, and is strictly `> 0` whenever `β > 0` and `∃ t, r t ≠ 0`)
  Edge 11 — Ordered Trajectory-Curve (`Theorem 5a`) Strict Dominance over Bag-of-Words (2 theorems):
    11a. `ordered_trajectory_curve_bag_plus_temporal_cov`
         (exact orthogonal decomposition: unnormalized ordered curve alignment = unnormalized bag
         mean alignment + within-window temporal covariance)
    11b. `ordered_trajectory_strictly_dominates_bag_on_motion`
         (strict unnormalized dominance on any non-constant trajectory + exact bag-of-words
         permutation blindness `trajMean (b ∘ perm) = trajMean b`—which carries over identically
         to unit-normalized bag cosine—vs. strict ordered-curve drop
         `(1 / (2 K)) ∑ ‖b_t - b_{perm t}‖² > 0` under any non-fixing permutation `perm`)
-/

import Mathlib
import Foundation.Meta

open scoped BigOperators RealInnerProductSpace Matrix
open Finset Real Foundation.Meta

namespace Foundation.Rung0.ZeroNNBCISpeechAndCouplingLaws

/-! ## Shared Geometric Primitives -/

section SharedPrimitives

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Unit-sphere normalization map `u(x) = ‖x‖⁻¹ • x`. -/
noncomputable def unitDir (x : E) : E :=
  (‖x‖⁻¹ : ℝ) • x

/-- Cosine similarity `⟪u, v⟫ / (‖u‖ · ‖v‖)` on a real inner product space. -/
noncomputable def cosSim (u v : E) : ℝ :=
  inner ℝ u v / (‖u‖ * ‖v‖)

/-- Uniform trajectory mean `ā = (1 / K) • ∑ t, a t`. -/
noncomputable def trajMean {K : ℕ} (a : Fin K → E) : E :=
  ((K : ℝ)⁻¹) • (∑ t : Fin K, a t)

/-- Mean pointwise inner product `(1 / K) ∑ t, ⟪a t, b t⟫` along a `K`-step trajectory. -/
noncomputable def meanInner {K : ℕ} (a b : Fin K → E) : ℝ :=
  (∑ t : Fin K, inner ℝ (a t) (b t)) / (K : ℝ)

/-- Centered within-window temporal covariance `(1 / K) ∑ t, ⟪a t - ā, b t - b̄⟫`. -/
noncomputable def temporalCov {K : ℕ} (a b : Fin K → E) : ℝ :=
  (∑ t : Fin K, inner ℝ (a t - trajMean a) (b t - trajMean b)) / (K : ℝ)

end SharedPrimitives

/-! ## Edge 7: Zero-Label Cross-Human Dual-Gram Sync & Two-Stage Ridge Homothety

Honest scope caveats:
  - Theorem 7b formalizes exact noiseless linear calibration identifiability (`Z_cal_pinv * Z_cal = 1`).
  - Theorem 7c formalizes exact un-truncated dual-to-primal kernel ridge equivalence; Pilot K2/K3's
    Stage-1 full-cortex sync specifically uses `O(T³)` `T × T` dual-Gram eigendecomposition to extract
    the unsupervised cortical SVD basis, followed by primal GCV ridge in that truncated basis.
  - Theorem 7d(1) formalizes the scalar / commuting-mode two-stage ridge contraction factor (general
    non-commuting two-stage matrix ridge mixes singular modes); Theorem 7d(2) holds universally for
    all `u, v : E` (and strictly scales nonzero norms while preserving unit directions and cosines). -/

section Edge7DualGramAndHomothety

/-- **Theorem 7a (`dual_gram_orthogonal_sensor_invariance`):**
Transforming cortical observations `X_A` by any orthogonal sensor-space gauge matrix `Q`
(`Q * Qᵀ = 1`) leaves the `T × T` temporal Gram matrix `X * Xᵀ` identically invariant. -/
theorem dual_gram_orthogonal_sensor_invariance
    {T d : ℕ} (X_A : Matrix (Fin T) (Fin d) ℝ) (Q : Matrix (Fin d) (Fin d) ℝ)
    (hQ : Q * Qᵀ = 1) :
    (X_A * Q) * (X_A * Q)ᵀ = X_A * X_Aᵀ := by
  rw [Matrix.transpose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc Q Qᵀ, hQ, Matrix.one_mul]

/-- **Theorem 7b (`dual_gram_cross_subject_zero_label_recovery`):**
Genuine zero-language-label cross-human calibration identifiability across heterogeneous cortical
dimensions `dA, dB`:
Suppose Subject A (`X_A = Z * A_A`) and Subject B (`X_B = Z * A_B`) share a `k`-dimensional latent
semantic trajectory, Subject B's encoder admits a right-inverse `B_inv` (`A_B * B_inv = 1`), and
the unlabeled calibration stimuli `Z_cal` span the `k`-dimensional latent space
(`Z_cal_pinv * Z_cal = 1`). Then:
  (1) **Existence:** There exists a cross-subject alignment `W_AB : dB × dA` solving the unlabeled
      calibration equation `(Z_cal * A_B) * W_AB = Z_cal * A_A`;
  (2) **Universal Zero-Label Recovery:** For **EVERY** matrix `W_AB` solving the unlabeled
      calibration equation `(Z_cal * A_B) * W_AB = Z_cal * A_A` (fit purely from unlabeled shared
      stimuli without knowing `A_A`, `A_B`, `B_inv`, or `W_lang`!), we necessarily have
      `A_B * W_AB = A_A`, and therefore for **ANY** language decoder `W_lang` fit strictly on
      Subject A and **ANY** unseen test trajectory `Z_test`,
      `((Z_test * A_B) * W_AB) * W_lang = (Z_test * A_A) * W_lang`; and
  (3) **Test-Story Temporal Gram Invariance:** If `A_B * A_Bᵀ = A_A * A_Aᵀ`, then Subject B and
      Subject A share identical `T' × T'` temporal Gram matrices on EVERY unseen test story. -/
theorem dual_gram_cross_subject_zero_label_recovery
    {T T' k dA dB m : ℕ}
    (Z_cal : Matrix (Fin T) (Fin k) ℝ)
    (Z_cal_pinv : Matrix (Fin k) (Fin T) ℝ)
    (Z_test : Matrix (Fin T') (Fin k) ℝ)
    (A_A : Matrix (Fin k) (Fin dA) ℝ)
    (A_B : Matrix (Fin k) (Fin dB) ℝ)
    (B_inv : Matrix (Fin dB) (Fin k) ℝ)
    (W_lang : Matrix (Fin dA) (Fin m) ℝ)
    (hB : A_B * B_inv = 1)
    (hZcal : Z_cal_pinv * Z_cal = 1) :
    (∃ W_AB : Matrix (Fin dB) (Fin dA) ℝ, (Z_cal * A_B) * W_AB = Z_cal * A_A) ∧
    (∀ W_AB : Matrix (Fin dB) (Fin dA) ℝ,
      (Z_cal * A_B) * W_AB = Z_cal * A_A →
      A_B * W_AB = A_A ∧
      ((Z_test * A_B) * W_AB) * W_lang = (Z_test * A_A) * W_lang) ∧
    (A_B * A_Bᵀ = A_A * A_Aᵀ →
      (Z_test * A_B) * (Z_test * A_B)ᵀ = (Z_test * A_A) * (Z_test * A_A)ᵀ) := by
  refine ⟨?_, ?_, ?_⟩
  · refine ⟨B_inv * A_A, ?_⟩
    rw [Matrix.mul_assoc Z_cal A_B (B_inv * A_A), ← Matrix.mul_assoc A_B B_inv A_A, hB,
      Matrix.one_mul]
  · intro W_AB hfit
    have hAB : A_B * W_AB = A_A := by
      calc
        A_B * W_AB
            = (1 : Matrix (Fin k) (Fin k) ℝ) * (A_B * W_AB) := (Matrix.one_mul _).symm
        _ = (Z_cal_pinv * Z_cal) * (A_B * W_AB) := by rw [hZcal]
        _ = Z_cal_pinv * ((Z_cal * A_B) * W_AB) := by rw [Matrix.mul_assoc, Matrix.mul_assoc]
        _ = Z_cal_pinv * (Z_cal * A_A) := by rw [hfit]
        _ = (Z_cal_pinv * Z_cal) * A_A := by rw [Matrix.mul_assoc]
        _ = (1 : Matrix (Fin k) (Fin k) ℝ) * A_A := by rw [hZcal]
        _ = A_A := Matrix.one_mul _
    refine ⟨hAB, ?_⟩
    rw [Matrix.mul_assoc Z_test A_B W_AB, hAB]
  · intro hGram
    rw [Matrix.transpose_mul, Matrix.transpose_mul,
      Matrix.mul_assoc Z_test A_B, ← Matrix.mul_assoc A_B A_Bᵀ, hGram,
      Matrix.mul_assoc A_A A_Aᵀ, ← Matrix.mul_assoc Z_test A_A]

/-- **Theorem 7c (`dual_gram_primal_ridge_equivalence`):**
Exact un-truncated dual-to-primal ridge equivalence:
  (1) Exact intertwining identity `Xᵀ * (X * Xᵀ + λ • 1) = (Xᵀ * X + λ • 1) * Xᵀ`;
  (2) Any solution `α` of the `T × T` dual-Gram ridge system `(X * Xᵀ + λ • 1) * α = Y` lifts
      via `W := Xᵀ * α` to an exact solution of the `d × d` primal ridge system
      `(Xᵀ * X + λ • 1) * W = Xᵀ * Y`; and
  (3) Predictions on any unseen test matrix `X_test` equal the cross-Gram kernel product
      `X_test * W = (X_test * Xᵀ) * α`. -/
theorem dual_gram_primal_ridge_equivalence
    {T T' d m : ℕ}
    (X : Matrix (Fin T) (Fin d) ℝ)
    (X_test : Matrix (Fin T') (Fin d) ℝ)
    (Y : Matrix (Fin T) (Fin m) ℝ)
    (α : Matrix (Fin T) (Fin m) ℝ)
    (lam : ℝ) :
    (Xᵀ * (X * Xᵀ + lam • (1 : Matrix (Fin T) (Fin T) ℝ)) =
      (Xᵀ * X + lam • (1 : Matrix (Fin d) (Fin d) ℝ)) * Xᵀ) ∧
    ((X * Xᵀ + lam • (1 : Matrix (Fin T) (Fin T) ℝ)) * α = Y →
      (Xᵀ * X + lam • (1 : Matrix (Fin d) (Fin d) ℝ)) * (Xᵀ * α) = Xᵀ * Y) ∧
    (X_test * (Xᵀ * α) = (X_test * Xᵀ) * α) := by
  have hinter :
      Xᵀ * (X * Xᵀ + lam • (1 : Matrix (Fin T) (Fin T) ℝ)) =
        (Xᵀ * X + lam • (1 : Matrix (Fin d) (Fin d) ℝ)) * Xᵀ := by
    rw [Matrix.mul_add, Matrix.add_mul, Matrix.mul_assoc,
      Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_one, Matrix.one_mul]
  refine ⟨hinter, ?_, ?_⟩
  · intro hdual
    calc
      (Xᵀ * X + lam • (1 : Matrix (Fin d) (Fin d) ℝ)) * (Xᵀ * α)
          = ((Xᵀ * X + lam • (1 : Matrix (Fin d) (Fin d) ℝ)) * Xᵀ) * α := by
              rw [Matrix.mul_assoc]
      _ = (Xᵀ * (X * Xᵀ + lam • (1 : Matrix (Fin T) (Fin T) ℝ))) * α := by
              rw [← hinter]
      _ = Xᵀ * ((X * Xᵀ + lam • (1 : Matrix (Fin T) (Fin T) ℝ)) * α) := by
              rw [Matrix.mul_assoc]
      _ = Xᵀ * Y := by rw [hdual]
  · rw [Matrix.mul_assoc]

/-- **Theorem 7d (`two_stage_ridge_contraction_and_homothety_angle_invariance`):**
Scalar/commuting-mode two-stage ridge contraction and radial homothety invariance:
  (1) For strictly positive singular modes `σ₁, σ₂ > 0` and ridge penalties `λ₁, λ₂ > 0`, the
      chained two-stage shrinkage factor satisfies
      `0 < (σ₁² / (σ₁² + λ₁)) * (σ₂² / (σ₂² + λ₂)) < σ₂² / (σ₂² + λ₂) < 1`;
  (2) For any vectors `u, v ∈ E` and any strictly positive scale `ρ > 0`,
      `unitDir (ρ • u) = unitDir u`, `cosSim (ρ • u) v = cosSim u v`, and `‖ρ • u‖ = ρ * ‖u‖`. -/
theorem two_stage_ridge_contraction_and_homothety_angle_invariance
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (σ₁ σ₂ lam₁ lam₂ ρ : ℝ) (u v : E)
    (hσ₁ : 0 < σ₁) (hσ₂ : 0 < σ₂) (hlam₁ : 0 < lam₁) (hlam₂ : 0 < lam₂)
    (hρ : 0 < ρ) :
    (0 < (σ₁ ^ 2 / (σ₁ ^ 2 + lam₁)) * (σ₂ ^ 2 / (σ₂ ^ 2 + lam₂))) ∧
    ((σ₁ ^ 2 / (σ₁ ^ 2 + lam₁)) * (σ₂ ^ 2 / (σ₂ ^ 2 + lam₂)) < σ₂ ^ 2 / (σ₂ ^ 2 + lam₂)) ∧
    (σ₂ ^ 2 / (σ₂ ^ 2 + lam₂) < 1) ∧
    (unitDir (ρ • u) = unitDir u) ∧
    (cosSim (ρ • u) v = cosSim u v) ∧
    (‖ρ • u‖ = ρ * ‖u‖) := by
  have hs1 : 0 < σ₁ ^ 2 := sq_pos_of_pos hσ₁
  have hs2 : 0 < σ₂ ^ 2 := sq_pos_of_pos hσ₂
  have hd1 : 0 < σ₁ ^ 2 + lam₁ := by linarith
  have hd2 : 0 < σ₂ ^ 2 + lam₂ := by linarith
  have hg1_pos : 0 < σ₁ ^ 2 / (σ₁ ^ 2 + lam₁) := div_pos hs1 hd1
  have hg2_pos : 0 < σ₂ ^ 2 / (σ₂ ^ 2 + lam₂) := div_pos hs2 hd2
  have hg1_lt : σ₁ ^ 2 / (σ₁ ^ 2 + lam₁) < 1 := (div_lt_one hd1).2 (by linarith)
  have hg2_lt : σ₂ ^ 2 / (σ₂ ^ 2 + lam₂) < 1 := (div_lt_one hd2).2 (by linarith)
  have hnorm : ‖ρ • u‖ = ρ * ‖u‖ := by
    rw [norm_smul, Real.norm_of_nonneg (le_of_lt hρ)]
  refine ⟨mul_pos hg1_pos hg2_pos, ?_, hg2_lt, ?_, ?_, hnorm⟩
  · calc
      (σ₁ ^ 2 / (σ₁ ^ 2 + lam₁)) * (σ₂ ^ 2 / (σ₂ ^ 2 + lam₂))
          < 1 * (σ₂ ^ 2 / (σ₂ ^ 2 + lam₂)) :=
            mul_lt_mul_of_pos_right hg1_lt hg2_pos
      _ = σ₂ ^ 2 / (σ₂ ^ 2 + lam₂) := one_mul _
  · unfold unitDir
    rw [hnorm, mul_inv, smul_smul]
    have hρne : ρ ≠ 0 := ne_of_gt hρ
    have hcoeff : ρ⁻¹ * ‖u‖⁻¹ * ρ = ‖u‖⁻¹ := by field_simp [hρne]
    rw [hcoeff]
  · unfold cosSim
    rw [inner_smul_left, hnorm]
    simp only [RCLike.conj_to_real]
    have hρne : ρ ≠ 0 := ne_of_gt hρ
    field_simp [hρne]

end Edge7DualGramAndHomothety

/-! ## Edge 8: Full `O(D)`-Invariant Hub-Discounting Specificity & `C^∞` Smooth SNR Gating

Honest scope caveats:
  - `specificityGrounding` below is an idealized unclipped linear surrogate for the specificity
    modulator in `living_mind/organism.py` (which uses a nonlinear sigmoidal combination of
    `z_contrast` and `runner_up_margin`, amplitude/phase factors, and `C^0` clips on `[0, 1.5]`
    when `n_c >= 3`).
  - `runnerUpMargin` accepts any index `iStar : Fin M` (nonnegative when `iStar` achieves
    `peakScore`); its `O(D)` and additive-shift invariances hold for every fixed `iStar`.
  - Theorem 8c proves `ContDiff ℝ ⊤` (`C^∞`) specifically for the isolated 1D `u_snr` sub-gate
    `smoothSnrGate` (replacing `np.clip` in `living_mind/thought_n2.py`); upstream/downstream
    clamps in `living_mind/organism.py` and `living_mind/thought_n2.py` remain `C^0`. -/

section Edge8SpecificityAndSmoothGating

/-- Raw inner-product similarity bank `h_i = ⟪k_i, q⟫`. -/
def rawScore {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {M : ℕ} (k : Fin M → E) (q : E) (i : Fin M) : ℝ :=
  inner ℝ (k i) q

/-- Peak similarity `h_peak = max_i h_i` over a nonempty bank `0 < M`. -/
def peakScore {M : ℕ} (h : Fin M → ℝ) (hM : 0 < M) : ℝ :=
  Finset.univ.sup' (Finset.univ_nonempty_iff.mpr ⟨⟨0, hM⟩⟩) h

/-- Population mean similarity `μ_h = (1 / M) ∑_i h_i`. -/
noncomputable def meanScore {M : ℕ} (h : Fin M → ℝ) : ℝ :=
  (∑ i : Fin M, h i) / (M : ℝ)

/-- Population variance `v_h = (1 / M) ∑_i (h_i - μ_h)²`. -/
noncomputable def varScore {M : ℕ} (h : Fin M → ℝ) : ℝ :=
  (∑ i : Fin M, (h i - meanScore h) ^ 2) / (M : ℝ)

/-- Regularized peak z-contrast `(h_peak - μ_h) / √(v_h + ε²)`. -/
noncomputable def zContrast {M : ℕ} (h : Fin M → ℝ) (hM : 0 < M) (ε : ℝ) : ℝ :=
  (peakScore h hM - meanScore h) / Real.sqrt (varScore h + ε ^ 2)

/-- Runner-up margin `h(i*) - max_{i ≠ i*} h(i)` for `2 ≤ M` (nonnegative when `i*` is an argmax). -/
def runnerUpMargin {M : ℕ} (h : Fin M → ℝ) (iStar : Fin M) (hM2 : 2 ≤ M) : ℝ :=
  have hne : (Finset.univ.erase iStar).Nonempty := by
    rw [← Finset.card_pos, Finset.card_erase_of_mem (Finset.mem_univ iStar), Finset.card_univ,
      Fintype.card_fin]
    omega
  h iStar - (Finset.univ.erase iStar).sup' hne h

/-- Idealized linear specificity-modulated grounding scalar
`h_peak * (1 + w_spec * (α_z * z_c + α_m * m_ru))`. -/
noncomputable def specificityGrounding {M : ℕ} (h : Fin M → ℝ) (iStar : Fin M)
    (hM : 0 < M) (hM2 : 2 ≤ M) (ε w_spec α_z α_m : ℝ) : ℝ :=
  peakScore h hM * (1 + w_spec * (α_z * zContrast h hM ε + α_m * runnerUpMargin h iStar hM2))

/-- Standard `C^∞` logistic sigmoid `σ(x) = (1 + e^{-x})⁻¹`. -/
noncomputable def smoothSigmoid (x : ℝ) : ℝ :=
  (1 + Real.exp (-x))⁻¹

/-- Smooth `C^∞` SNR sub-gate replacing piecewise-linear `np.clip` in `living_mind/thought_n2.py`. -/
noncomputable def smoothSnrGate (mid half kSlope g : ℝ) : ℝ :=
  smoothSigmoid (kSlope * (g - mid) / half)

/-- Piecewise-linear unit-interval clamp `clip01(x) = max 0 (min 1 x)` (K2 legacy baseline). -/
def clip01 (x : ℝ) : ℝ :=
  max 0 (min 1 x)

/-- **Theorem 8a (`specificity_scores_full_orthogonal_invariant`):**
For ANY linear isometry `Q : E ≃ₗᵢ[ℝ] E` (covering the ENTIRE orthogonal group `O(D)`,
including improper reflections `det(Q) = -1`), simultaneously rotating/reflecting keys and query
(`k' i = Q (k i)`, `q' = Q q`) leaves `rawScore`, `peakScore`, `meanScore`, `varScore`,
`zContrast`, `runnerUpMargin`, and `specificityGrounding` IDENTICALLY INVARIANT. -/
theorem specificity_scores_full_orthogonal_invariant
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {M : ℕ} (Q : E ≃ₗᵢ[ℝ] E) (k : Fin M → E) (q : E) (iStar : Fin M)
    (hM : 0 < M) (hM2 : 2 ≤ M) (ε w_spec α_z α_m : ℝ) :
    let h  := rawScore k q
    let h' := rawScore (fun i => Q (k i)) (Q q)
    (h' = h) ∧
    (peakScore h' hM = peakScore h hM) ∧
    (meanScore h' = meanScore h) ∧
    (varScore h' = varScore h) ∧
    (zContrast h' hM ε = zContrast h hM ε) ∧
    (runnerUpMargin h' iStar hM2 = runnerUpMargin h iStar hM2) ∧
    (specificityGrounding h' iStar hM hM2 ε w_spec α_z α_m =
      specificityGrounding h iStar hM hM2 ε w_spec α_z α_m) := by
  intro h h'
  have hEq : h' = h := by
    funext i
    simp only [h', h, rawScore, LinearIsometryEquiv.inner_map_map]
  refine ⟨hEq, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> rw [hEq]

/-- Helper: `sup'` of a shifted function `h i + c` equals `sup' h + c`. -/
private lemma sup'_add_const {ι : Type*} (s : Finset ι) (hs : s.Nonempty) (h : ι → ℝ) (c : ℝ) :
    s.sup' hs (fun i => h i + c) = s.sup' hs h + c := by
  apply le_antisymm
  · rw [Finset.sup'_le_iff]
    intro i hi
    linarith [Finset.le_sup' h hi]
  · rw [← le_sub_iff_add_le, Finset.sup'_le_iff]
    intro i hi
    linarith [Finset.le_sup' (fun j => h j + c) hi]

/-- **Theorem 8b (`isotropic_hub_shift_inflates_peak_leaves_specificity_invariant`):**
Under an isotropic hub shift `h' i = h i + c` (`c > 0`):
  (1) Raw `peakScore` is strictly inflated by `+c`: `peakScore h' hM = peakScore h hM + c > peakScore h hM`;
  (2) `meanScore` shifts by `+c`, leaving every centered residual `h' i - meanScore h' = h i - meanScore h`
      and variance `varScore h' = varScore h` identically unchanged;
  (3) BOTH `zContrast` AND `runnerUpMargin` are IDENTICALLY INVARIANT under the hub shift. -/
theorem isotropic_hub_shift_inflates_peak_leaves_specificity_invariant
    {M : ℕ} (h : Fin M → ℝ) (iStar : Fin M) (hM : 0 < M) (hM2 : 2 ≤ M) (ε c : ℝ) (hc : 0 < c) :
    let h' : Fin M → ℝ := fun i => h i + c
    (peakScore h' hM = peakScore h hM + c) ∧
    (peakScore h hM < peakScore h' hM) ∧
    (meanScore h' = meanScore h + c) ∧
    (∀ i : Fin M, h' i - meanScore h' = h i - meanScore h) ∧
    (varScore h' = varScore h) ∧
    (zContrast h' hM ε = zContrast h hM ε) ∧
    (runnerUpMargin h' iStar hM2 = runnerUpMargin h iStar hM2) := by
  intro h'
  have hMpos : (0 : ℝ) < (M : ℝ) := Nat.cast_pos.mpr hM
  have hMne : (M : ℝ) ≠ 0 := ne_of_gt hMpos
  have hpeak : peakScore h' hM = peakScore h hM + c := by
    unfold peakScore
    exact sup'_add_const Finset.univ (Finset.univ_nonempty_iff.mpr ⟨⟨0, hM⟩⟩) h c
  have hmean : meanScore h' = meanScore h + c := by
    unfold meanScore
    dsimp only [h']
    rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
      add_div, mul_div_cancel_left₀ c hMne]
  have hres : ∀ i : Fin M, h' i - meanScore h' = h i - meanScore h := by
    intro i
    dsimp only [h']
    rw [hmean]
    ring
  have hvar : varScore h' = varScore h := by
    unfold varScore
    congr 1
    apply Finset.sum_congr rfl
    intro i _
    rw [hres i]
  have hz : zContrast h' hM ε = zContrast h hM ε := by
    unfold zContrast
    rw [hpeak, hmean, hvar]
    ring_nf
  have hru : runnerUpMargin h' iStar hM2 = runnerUpMargin h iStar hM2 := by
    unfold runnerUpMargin
    have hne : (Finset.univ.erase iStar).Nonempty := by
      rw [← Finset.card_pos, Finset.card_erase_of_mem (Finset.mem_univ iStar), Finset.card_univ,
        Fintype.card_fin]
      omega
    have hsup :
        (Finset.univ.erase iStar).sup' hne (fun i => h i + c) =
          (Finset.univ.erase iStar).sup' hne h + c :=
      sup'_add_const (Finset.univ.erase iStar) hne h c
    dsimp only [h']
    rw [hsup]
    ring
  refine ⟨hpeak, by linarith, hmean, hres, hvar, hz, hru⟩

/-- **Theorem 8c (`smooth_sigmoid_snr_hasDerivAt_pos_and_strictMono`):**
The smooth SNR sub-gate `smoothSnrGate mid half kSlope` (`half > 0`, `kSlope > 0`):
  (1) Maps every `g ∈ ℝ` strictly into the open unit interval `(0, 1)`;
  (2) Is `C^∞` smooth on all of `ℝ` (`ContDiff ℝ ⊤ (smoothSnrGate mid half kSlope)`);
  (3) Has exact everywhere-positive derivative
      `(kSlope / half) * s * (1 - s) > 0` where `s = smoothSnrGate mid half kSlope g`; and
  (4) Is strictly increasing (`StrictMono`), preserving exact rank / Mann-Whitney order. -/
theorem smooth_sigmoid_snr_hasDerivAt_pos_and_strictMono
    (mid half kSlope : ℝ) (hhalf : 0 < half) (hk : 0 < kSlope) :
    (∀ g : ℝ, 0 < smoothSnrGate mid half kSlope g ∧ smoothSnrGate mid half kSlope g < 1) ∧
    ContDiff ℝ ⊤ (smoothSnrGate mid half kSlope) ∧
    (∀ g : ℝ,
      let s := smoothSnrGate mid half kSlope g
      HasDerivAt (smoothSnrGate mid half kSlope) ((kSlope / half) * s * (1 - s)) g ∧
      0 < (kSlope / half) * s * (1 - s)) ∧
    StrictMono (smoothSnrGate mid half kSlope) := by
  have hsig_bounds : ∀ x : ℝ, 0 < smoothSigmoid x ∧ smoothSigmoid x < 1 := by
    intro x
    have hexp : 0 < Real.exp (-x) := Real.exp_pos (-x)
    have hden : 1 < 1 + Real.exp (-x) := by linarith
    have hden_pos : 0 < 1 + Real.exp (-x) := by linarith
    refine ⟨inv_pos.mpr hden_pos, ?_⟩
    unfold smoothSigmoid
    exact inv_lt_one_of_one_lt₀ hden
  have hcd : ContDiff ℝ ⊤ (smoothSnrGate mid half kSlope) := by
    have hsub : ContDiff ℝ ⊤ (fun t : ℝ => t - mid) := contDiff_id.sub contDiff_const
    have hmul : ContDiff ℝ ⊤ (fun t : ℝ => kSlope * (t - mid)) := contDiff_const.mul hsub
    have hdiv : ContDiff ℝ ⊤ (fun t : ℝ => kSlope * (t - mid) / half) :=
      hmul.div contDiff_const (fun _ => ne_of_gt hhalf)
    have hlin_cd : ContDiff ℝ ⊤ (fun t : ℝ => -(kSlope * (t - mid) / half)) := hdiv.neg
    have hden_cd : ContDiff ℝ ⊤ (fun t : ℝ => 1 + Real.exp (-(kSlope * (t - mid) / half))) :=
      contDiff_const.add hlin_cd.exp
    exact hden_cd.inv (fun t => by linarith [Real.exp_pos (-(kSlope * (t - mid) / half))])
  have hsig_deriv : ∀ x : ℝ,
      HasDerivAt smoothSigmoid (smoothSigmoid x * (1 - smoothSigmoid x)) x := by
    intro x
    have hexp : 0 < Real.exp (-x) := Real.exp_pos (-x)
    have hden_ne : 1 + Real.exp (-x) ≠ 0 := by linarith
    have h1 : HasDerivAt (fun t : ℝ => -t) (-1) x := (hasDerivAt_id x).neg
    have h2 : HasDerivAt (fun t : ℝ => Real.exp (-t)) (Real.exp (-x) * (-1)) x :=
      (Real.hasDerivAt_exp (-x)).comp x h1
    have h3 : HasDerivAt (fun t : ℝ => 1 + Real.exp (-t)) (Real.exp (-x) * (-1)) x := by
      simpa only [zero_add] using h2.const_add (1 : ℝ)
    have h4 : HasDerivAt smoothSigmoid (-(Real.exp (-x) * (-1)) / (1 + Real.exp (-x)) ^ 2) x :=
      h3.inv hden_ne
    have hval :
        -(Real.exp (-x) * (-1)) / (1 + Real.exp (-x)) ^ 2 =
          smoothSigmoid x * (1 - smoothSigmoid x) := by
      unfold smoothSigmoid
      field_simp [hden_ne]
      ring
    rwa [hval] at h4
  have hbounds :
      ∀ g : ℝ, 0 < smoothSnrGate mid half kSlope g ∧ smoothSnrGate mid half kSlope g < 1 :=
    fun g => hsig_bounds (kSlope * (g - mid) / half)
  have hderiv :
      ∀ g : ℝ,
        let s := smoothSnrGate mid half kSlope g
        HasDerivAt (smoothSnrGate mid half kSlope) ((kSlope / half) * s * (1 - s)) g ∧
        0 < (kSlope / half) * s * (1 - s) := by
    intro g
    dsimp only
    have hlin : HasDerivAt (fun t : ℝ => kSlope * (t - mid) / half) (kSlope / half) g := by
      have hsub : HasDerivAt (fun t : ℝ => t - mid) 1 g := (hasDerivAt_id g).sub_const mid
      have hmul : HasDerivAt (fun t : ℝ => kSlope * (t - mid)) (kSlope * 1) g :=
        hsub.const_mul kSlope
      simpa [mul_one] using hmul.div_const half
    have hcomp := (hsig_deriv (kSlope * (g - mid) / half)).comp g hlin
    change HasDerivAt (smoothSnrGate mid half kSlope)
      (smoothSnrGate mid half kSlope g * (1 - smoothSnrGate mid half kSlope g) *
        (kSlope / half)) g at hcomp
    have hprod :
        smoothSnrGate mid half kSlope g * (1 - smoothSnrGate mid half kSlope g) * (kSlope / half) =
          (kSlope / half) * smoothSnrGate mid half kSlope g *
            (1 - smoothSnrGate mid half kSlope g) := by ring
    rw [hprod] at hcomp
    have hb := hbounds g
    have hpos :
        0 < (kSlope / half) * smoothSnrGate mid half kSlope g *
          (1 - smoothSnrGate mid half kSlope g) := by
      have hkh : 0 < kSlope / half := div_pos hk hhalf
      have h1ms : 0 < 1 - smoothSnrGate mid half kSlope g := by linarith [hb.2]
      exact mul_pos (mul_pos hkh hb.1) h1ms
    exact ⟨hcomp, hpos⟩
  have hmono : StrictMono (smoothSnrGate mid half kSlope) := by
    intro g₁ g₂ hlt
    have harg : kSlope * (g₁ - mid) / half < kSlope * (g₂ - mid) / half := by
      exact div_lt_div_of_pos_right (mul_lt_mul_of_pos_left (sub_lt_sub_right hlt mid) hk) hhalf
    have hneg : -(kSlope * (g₂ - mid) / half) < -(kSlope * (g₁ - mid) / half) := neg_lt_neg harg
    have hexp :
        Real.exp (-(kSlope * (g₂ - mid) / half)) < Real.exp (-(kSlope * (g₁ - mid) / half)) :=
      Real.exp_lt_exp.mpr hneg
    have hden_pos : 0 < 1 + Real.exp (-(kSlope * (g₂ - mid) / half)) := by
      linarith [Real.exp_pos (-(kSlope * (g₂ - mid) / half))]
    have hden_lt :
        1 + Real.exp (-(kSlope * (g₂ - mid) / half)) <
          1 + Real.exp (-(kSlope * (g₁ - mid) / half)) := by linarith
    unfold smoothSnrGate smoothSigmoid
    exact inv_strictAnti₀ hden_pos hden_lt
  exact ⟨hbounds, hcd, hderiv, hmono⟩

/-- **Theorem 8d (`piecewise_clip_zero_slope_saturation_obstruction`):**
Direct contrast against K2's piecewise-linear `clip01`:
  (1) Every `x ≤ 0` collapses identically to `clip01 x = 0`, and every `x < 0` has exact zero
      derivative `HasDerivAt clip01 0 x`;
  (2) Every `1 ≤ x` collapses identically to `clip01 x = 1`, and every `1 < x` has exact zero
      derivative `HasDerivAt clip01 0 x`;
  (3) Yet `smoothSnrGate` strictly separates EVERY ordered pair `g₁ < g₂` across all of `ℝ`. -/
theorem piecewise_clip_zero_slope_saturation_obstruction
    (mid half kSlope : ℝ) (hhalf : 0 < half) (hk : 0 < kSlope) :
    (∀ x : ℝ, x ≤ 0 → clip01 x = 0) ∧
    (∀ x : ℝ, x < 0 → HasDerivAt clip01 0 x) ∧
    (∀ x : ℝ, 1 ≤ x → clip01 x = 1) ∧
    (∀ x : ℝ, 1 < x → HasDerivAt clip01 0 x) ∧
    (∀ g₁ g₂ : ℝ, g₁ < g₂ →
      smoothSnrGate mid half kSlope g₁ < smoothSnrGate mid half kSlope g₂) := by
  have hlow : ∀ x : ℝ, x ≤ 0 → clip01 x = 0 := by
    intro x hx
    unfold clip01
    exact max_eq_left (le_trans (min_le_right 1 x) hx)
  have hhigh : ∀ x : ℝ, 1 ≤ x → clip01 x = 1 := by
    intro x hx
    unfold clip01
    rw [min_eq_left hx]
    norm_num
  refine ⟨hlow, ?_, hhigh, ?_, ?_⟩
  · intro x hx
    have hev : clip01 =ᶠ[nhds x] fun _ => (0 : ℝ) :=
      Filter.mem_of_superset (Iio_mem_nhds hx) (fun y hy => hlow y (le_of_lt hy))
    exact (hasDerivAt_const x (0 : ℝ)).congr_of_eventuallyEq hev
  · intro x hx
    have hev : clip01 =ᶠ[nhds x] fun _ => (1 : ℝ) :=
      Filter.mem_of_superset (Ioi_mem_nhds hx) (fun y hy => hhigh y (le_of_lt hy))
    exact (hasDerivAt_const x (1 : ℝ)).congr_of_eventuallyEq hev
  · exact (smooth_sigmoid_snr_hasDerivAt_pos_and_strictMono mid half kSlope hhalf hk).2.2.2

end Edge8SpecificityAndSmoothGating

/-! ## Edge 9: Hemodynamic Autocorrelation Self-Grounding & Refractory Horizon Law

Honest scope caveats:
  - Theorem 9a models cyclic lag-`τ` autocorrelation; real finite-length fMRI stories have edge
    wrap effects at the single circular-shift seam, while interior ticks preserve local BOLD
    autocorrelation identically.
  - Theorem 9c abstracts the time-indexed refractory filter to a pre-filtered far-past cold key
    `k_far` and establishes strict separation on the isolated 1D `smoothSnrGate` (`u_snr`)
    sub-gate (which feeds into `living_mind/thought_n2.py`'s full 6-factor `g_speak` product). -/

section Edge9HemodynamicAutocorrelation

/-- Circular shift of a `T`-tick stream by offset `s : ℕ`. -/
def circShiftStream {E : Type*} {T : ℕ} (hT : 0 < T) (u : Fin T → E) (s : ℕ) (t : Fin T) : E :=
  u ⟨(t.val + s) % T, Nat.mod_lt _ hT⟩

/-- Combined peak coherence across public keys `K_pub` and a folded cold key `k_cold`. -/
def combinedPeakWithCold {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {M : ℕ} (K_pub : Fin M → E) (k_cold q : E) (hM : 0 < M) : ℝ :=
  max (peakScore (rawScore K_pub q) hM) (inner ℝ k_cold q)

/-- **Theorem 9a (`causal_foldcore_autocorrelation_self_match_saturation`):**
Formalizes the exact Pilot K3 Cold Audit (P1-1) mechanism:
If a causally folded cold page stores a recent smoothed state `u(t - τ)` on a stream whose local
lag-`τ` autocorrelation satisfies `⟪u(t - τ), u(t)⟫ ≥ ρ₀` (on all cyclic lag-`τ` pairs):
  (1) At every tick `t`, the combined peak coherence `combinedPeakWithCold` is forced `≥ ρ₀`
      regardless of how small the true public semantic match is; AND
  (2) For **EVERY** circular time-shift `s : ℕ` (the Shifted-Brain Control), the shifted stream
      `u_s(t) = u((t + s) mod T)` preserves the EXACT SAME lag-`τ` inner product and is therefore
      **equally forced `≥ ρ₀`** at every tick `t`. -/
theorem causal_foldcore_autocorrelation_self_match_saturation
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {T M : ℕ} (hT : 0 < T) (hM : 0 < M)
    (u : Fin T → E) (K_pub : Fin M → E) (τ : ℕ) (ρ₀ : ℝ)
    (hauto : ∀ j : Fin T,
      ρ₀ ≤ inner ℝ (u j) (u ⟨(j.val + τ) % T, Nat.mod_lt _ hT⟩)) :
    (∀ j : Fin T,
      let q_real := u ⟨(j.val + τ) % T, Nat.mod_lt _ hT⟩
      ρ₀ ≤ combinedPeakWithCold K_pub (u j) q_real hM) ∧
    (∀ (s : ℕ) (j : Fin T),
      let u_s := circShiftStream hT u s
      let q_sh := u_s ⟨(j.val + τ) % T, Nat.mod_lt _ hT⟩
      ρ₀ ≤ combinedPeakWithCold K_pub (u_s j) q_sh hM) := by
  refine ⟨?_, ?_⟩
  · intro j
    exact le_trans (hauto j) (le_max_right _ _)
  · intro s j
    dsimp only [circShiftStream]
    have hidx : ((j.val + τ) % T + s) % T = ((j.val + s) % T + τ) % T := by
      rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]
      conv_rhs => rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]
      congr 1
      omega
    have hfin :
        (⟨((j.val + τ) % T + s) % T, Nat.mod_lt _ hT⟩ : Fin T) =
          ⟨((j.val + s) % T + τ) % T, Nat.mod_lt _ hT⟩ := Fin.ext hidx
    rw [hfin]
    exact le_trans (hauto ⟨(j.val + s) % T, Nat.mod_lt _ hT⟩) (le_max_right _ _)

/-- **Theorem 9b (`foldcore_warmup_time_threshold_inversion`):**
Proves why unguarded FoldCore turns peak-threshold gating into an elapsed-time warm-up timer:
Suppose `τ < T`, public-only peak coherence is bounded by `h_pub_max < θ`, and post-fold local
autocorrelation achieves `ρ₀ > θ`. Then:
  (1) Every tick's public-only peak coherence sits strictly BELOW threshold `θ` (in particular all
      pre-fold ticks `t < τ`, even if their true semantic alignment is arbitrarily high);
  (2) Post-warmup ticks `τ ≤ t.val` are manifestly nonempty (`∃ t, τ ≤ t.val`); and
  (3) Every post-warmup tick `τ ≤ t.val` sits strictly ABOVE threshold `θ` once its lag-`τ` cold
      page is folded, even under an unaligned or shifted brain. -/
theorem foldcore_warmup_time_threshold_inversion
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {T M : ℕ} (hM : 0 < M)
    (u : Fin T → E) (K_pub : Fin M → E) (τ : ℕ) (hτ : τ < T) (h_pub_max ρ₀ θ : ℝ)
    (hpub : ∀ t : Fin T, peakScore (rawScore K_pub (u t)) hM ≤ h_pub_max)
    (hlow : h_pub_max < θ)
    (hhigh : θ < ρ₀)
    (hauto : ∀ t : Fin T, (ht : τ ≤ t.val) →
      ρ₀ ≤ inner ℝ (u ⟨t.val - τ, by omega⟩) (u t)) :
    (∀ t : Fin T, peakScore (rawScore K_pub (u t)) hM < θ) ∧
    (∃ t : Fin T, τ ≤ t.val) ∧
    (∀ t : Fin T, (ht : τ ≤ t.val) →
      θ < combinedPeakWithCold K_pub (u ⟨t.val - τ, by omega⟩) (u t) hM) := by
  refine ⟨?_, ⟨⟨τ, hτ⟩, le_rfl⟩, ?_⟩
  · intro t
    exact lt_of_le_of_lt (hpub t) hlow
  · intro t ht
    exact lt_of_lt_of_le hhigh (le_trans (hauto t ht) (le_max_right _ _))

/-- **Theorem 9c (`refractory_horizon_or_public_only_gate_restores_separation`):**
When the SNR sub-gate excludes recent cold pages within the hemodynamic refractory horizon
(abstracted to a far-past key `k_far` with `⟪k_far, q_shift⟫ ≤ ε_far`) OR gates strictly on
static public attractors `K_pub`:
if a semantically aligned real brain frame achieves public match `h_real > max h_shift ε_far`,
then `smoothSnrGate` strictly separates Real above Shifted
(`smoothSnrGate(real) > smoothSnrGate(shifted)`). -/
theorem refractory_horizon_or_public_only_gate_restores_separation
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {M : ℕ} (hM : 0 < M)
    (K_pub : Fin M → E) (k_far q_real q_shift : E)
    (mid half kSlope ε_far : ℝ) (hhalf : 0 < half) (hk : 0 < kSlope)
    (hfar : inner ℝ k_far q_shift ≤ ε_far)
    (hsep_pub : peakScore (rawScore K_pub q_shift) hM < peakScore (rawScore K_pub q_real) hM)
    (hsep_far : ε_far < peakScore (rawScore K_pub q_real) hM) :
    smoothSnrGate mid half kSlope (combinedPeakWithCold K_pub k_far q_shift hM) <
      smoothSnrGate mid half kSlope (peakScore (rawScore K_pub q_real) hM) ∧
    smoothSnrGate mid half kSlope (peakScore (rawScore K_pub q_shift) hM) <
      smoothSnrGate mid half kSlope (peakScore (rawScore K_pub q_real) hM) := by
  have hmono := (smooth_sigmoid_snr_hasDerivAt_pos_and_strictMono mid half kSlope hhalf hk).2.2.2
  have hcomb_lt :
      combinedPeakWithCold K_pub k_far q_shift hM < peakScore (rawScore K_pub q_real) hM := by
    unfold combinedPeakWithCold
    exact max_lt hsep_pub (lt_of_le_of_lt hfar hsep_far)
  exact ⟨hmono hcomb_lt, hmono hsep_pub⟩

end Edge9HemodynamicAutocorrelation

/-! ## Edge 10: Centroid-Anisotropy Raw-Inner-Product Reversal vs. Circular-Shift Cancellation

Honest scope caveats:
  - Theorem 10a models unnormalized mean inner products (`y_sev = fun _ => μ`, norm `‖μ‖`); on
    unit-normalized cosine embeddings, uniform scalar shrinkage `α = β < 1` cancels out under
    normalization, though the same qualitative centroid-anisotropy reversal occurs whenever a
    generic predictor points closer to the corpus centroid than an aligned noisy decoder.
  - Theorems 10b and 10c average uniformly over ALL `T` circular shifts `k ∈ {0, ..., T - 1}`,
    whereas `run_pilot_k3` excludes trivial near-zero lags (`|sh| < 2`) from its empirical null. -/

section Edge10CentroidAnisotropyAndCircularShift

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Uniform average of pointwise inner products over all `T` circular shifts of `a` against `b`. -/
noncomputable def circNullMean {T : ℕ} (hT : 0 < T) (a b : Fin T → E) : ℝ :=
  (∑ k : Fin T, meanInner (circShiftStream hT a k.val) b) / (T : ℝ)

/-- Circular-shift excess `meanInner a b - circNullMean a b`. -/
noncomputable def circExcess {T : ℕ} (hT : 0 < T) (a b : Fin T → E) : ℝ :=
  meanInner a b - circNullMean hT a b

/-- **Theorem 10a (`centroid_anisotropy_raw_inner_product_reversal`):**
Formalizes the unnormalized inner-product mechanism behind Pilot K3 Cold Audit (P1-3):
Let ground-truth segment vectors decompose as `y t = μ + r t` with zero-mean residuals
`∑ t, r t = 0`. Compare:
  - brain-blind constant boilerplate `y_sev t = μ` (zero temporal information); vs.
  - temporally aligned brain decoder `y_real t = α • μ + β • r t`.
Then:
  (1) `meanInner y_sev y = ‖μ‖²`;
  (2) `meanInner y_real y = α * ‖μ‖² + β * ((∑ t, ‖r t‖²) / T)`; and
  (3) Whenever `(1 - α) * ‖μ‖² > β * ((∑ t, ‖r t‖²) / T)`, brain-blind boilerplate STRICTLY
      BEATS the aligned brain decoder in raw mean inner product (`meanInner y_real y < meanInner y_sev y`). -/
theorem centroid_anisotropy_raw_inner_product_reversal
    {T : ℕ} (hT : 0 < T) (μ : E) (r : Fin T → E) (α β : ℝ)
    (hzero : ∑ t : Fin T, r t = 0) :
    let y : Fin T → E := fun t => μ + r t
    let y_sev : Fin T → E := fun _ => μ
    let y_real : Fin T → E := fun t => α • μ + β • r t
    let rVar : ℝ := (∑ t : Fin T, ‖r t‖ ^ 2) / (T : ℝ)
    (meanInner y_sev y = ‖μ‖ ^ 2) ∧
    (meanInner y_real y = α * ‖μ‖ ^ 2 + β * rVar) ∧
    (β * rVar < (1 - α) * ‖μ‖ ^ 2 → meanInner y_real y < meanInner y_sev y) := by
  intro y y_sev y_real rVar
  have hTne : (T : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (ne_of_gt hT)
  have hsum_mr : ∑ t : Fin T, inner ℝ μ (r t) = 0 := by
    rw [← inner_sum, hzero, inner_zero_right]
  have hsum_rm : ∑ t : Fin T, inner ℝ (r t) μ = 0 := by
    rw [← sum_inner, hzero, inner_zero_left]
  have hsev : meanInner y_sev y = ‖μ‖ ^ 2 := by
    unfold meanInner
    dsimp only [y_sev, y]
    have h1 :
        ∑ t : Fin T, inner ℝ μ (μ + r t) =
          ∑ t : Fin T, (‖μ‖ ^ 2 + inner ℝ μ (r t)) := by
      apply Finset.sum_congr rfl
      intro t _
      rw [inner_add_right, real_inner_self_eq_norm_sq]
    rw [h1, Finset.sum_add_distrib, hsum_mr, add_zero, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, nsmul_eq_mul, mul_div_cancel_left₀ _ hTne]
  have hreal : meanInner y_real y = α * ‖μ‖ ^ 2 + β * rVar := by
    unfold meanInner
    dsimp only [y_real, y, rVar]
    have h1 :
        ∑ t : Fin T, inner ℝ (α • μ + β • r t) (μ + r t) =
          ∑ t : Fin T,
            (α * ‖μ‖ ^ 2 + α * inner ℝ μ (r t) + β * inner ℝ (r t) μ + β * ‖r t‖ ^ 2) := by
      apply Finset.sum_congr rfl
      intro t _
      rw [inner_add_left, inner_add_right, inner_add_right,
        inner_smul_left, inner_smul_left, inner_smul_left, inner_smul_left]
      simp only [RCLike.conj_to_real, real_inner_self_eq_norm_sq]
      ring
    rw [h1, Finset.sum_add_distrib, Finset.sum_add_distrib, Finset.sum_add_distrib,
      ← Finset.mul_sum, ← Finset.mul_sum, ← Finset.mul_sum, ← Finset.mul_sum,
      hsum_mr, hsum_rm, mul_zero, mul_zero, add_zero, add_zero,
      Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    field_simp [hTne]
  refine ⟨hsev, hreal, ?_⟩
  intro hcond
  rw [hsev, hreal]
  linarith

omit [InnerProductSpace ℝ E] in
/-- Helper: For fixed `t : Fin T`, summing over circular shifts `k : Fin T` visits every index once. -/
private lemma sum_circShift_eq_sum {T : ℕ} (hT : 0 < T) (f : Fin T → E) (t : Fin T) :
    ∑ k : Fin T, f ⟨(t.val + k.val) % T, Nat.mod_lt _ hT⟩ = ∑ j : Fin T, f j := by
  let e : Fin T ≃ Fin T :=
    { toFun := fun k => ⟨(t.val + k.val) % T, Nat.mod_lt _ hT⟩
      invFun := fun j => ⟨(j.val + T - t.val) % T, Nat.mod_lt _ hT⟩
      left_inv := fun k => by
        apply Fin.ext
        dsimp only
        have hk : k.val < T := k.isLt
        have ht : t.val < T := t.isLt
        by_cases hlt : t.val + k.val < T
        · have hmod : (t.val + k.val) % T = t.val + k.val := Nat.mod_eq_of_lt hlt
          rw [hmod]
          have hsub : t.val + k.val + T - t.val = k.val + T := by omega
          rw [hsub, Nat.add_mod_right, Nat.mod_eq_of_lt hk]
        · have hge : T ≤ t.val + k.val := Nat.le_of_not_lt hlt
          have hsub1 : t.val + k.val - T < T := by omega
          have hmod : (t.val + k.val) % T = t.val + k.val - T := by
            have h1 : t.val + k.val = (t.val + k.val - T) + T := by omega
            conv_lhs => rw [h1]
            rw [Nat.add_mod_right, Nat.mod_eq_of_lt hsub1]
          rw [hmod]
          have hsub2 : t.val + k.val - T + T - t.val = k.val := by omega
          rw [hsub2, Nat.mod_eq_of_lt hk]
      right_inv := fun j => by
        apply Fin.ext
        dsimp only
        have hj : j.val < T := j.isLt
        have ht : t.val < T := t.isLt
        by_cases hle : t.val ≤ j.val
        · have hsub1 : j.val + T - t.val = (j.val - t.val) + T := by omega
          have hlt1 : j.val - t.val < T := by omega
          rw [hsub1, Nat.add_mod_right, Nat.mod_eq_of_lt hlt1]
          have hsum : t.val + (j.val - t.val) = j.val := by omega
          rw [hsum, Nat.mod_eq_of_lt hj]
        · have hlt2 : j.val + T - t.val < T := by omega
          rw [Nat.mod_eq_of_lt hlt2]
          have hsum : t.val + (j.val + T - t.val) = j.val + T := by omega
          rw [hsum, Nat.add_mod_right, Nat.mod_eq_of_lt hj] }
  exact Equiv.sum_comp e f

/-- **Theorem 10b (`circular_shift_null_average_equals_outer_mean_inner`):**
For ANY finite `T`-step trajectories `a, b : Fin T → E` (`0 < T`), the uniform average of
pointwise inner products across all `T` circular shifts equals the exact inner product of the
trajectory means `⟪trajMean a, trajMean b⟫`. -/
theorem circular_shift_null_average_equals_outer_mean_inner
    {T : ℕ} (hT : 0 < T) (a b : Fin T → E) :
    circNullMean hT a b = inner ℝ (trajMean a) (trajMean b) := by
  unfold circNullMean meanInner circShiftStream trajMean
  rw [← Finset.sum_div, Finset.sum_comm]
  have hinner :
      ∑ t : Fin T, ∑ k : Fin T, inner ℝ (a ⟨(t.val + k.val) % T, Nat.mod_lt _ hT⟩) (b t) =
        inner ℝ (∑ j : Fin T, a j) (∑ t : Fin T, b t) := by
    calc
      ∑ t : Fin T, ∑ k : Fin T, inner ℝ (a ⟨(t.val + k.val) % T, Nat.mod_lt _ hT⟩) (b t)
          = ∑ t : Fin T, inner ℝ (∑ k : Fin T, a ⟨(t.val + k.val) % T, Nat.mod_lt _ hT⟩) (b t) := by
              apply Finset.sum_congr rfl
              intro t _
              rw [sum_inner]
      _ = ∑ t : Fin T, inner ℝ (∑ j : Fin T, a j) (b t) := by
              apply Finset.sum_congr rfl
              intro t _
              rw [sum_circShift_eq_sum hT a t]
      _ = inner ℝ (∑ j : Fin T, a j) (∑ t : Fin T, b t) := by
              rw [← inner_sum]
  rw [hinner, inner_smul_left, inner_smul_right]
  simp only [RCLike.conj_to_real]
  rw [div_div]
  ring

/-- **Theorem 10c (`circular_shift_excess_cancels_centroid_and_recovers_covariance`):**
Directly resolving Theorem 10a's raw-inner-product centroid reversal:
  (1) `circExcess hT a b = temporalCov a b` identically;
  (2) `circExcess` is **strictly invariant** under arbitrary constant centroid shifts
      `a ↦ a + c₁`, `b ↦ b + c₂`; and
  (3) Under Theorem 10a's exact anisotropic model (`y t = μ + r t`, `∑ r = 0`):
      - brain-blind boilerplate has `circExcess y_sev y = 0` identically;
      - an aligned brain decoder recovers `circExcess y_real y = β * ((∑ t, ‖r t‖²) / T)`; and
      - whenever `0 < β` and `∃ t, r t ≠ 0`, `0 < circExcess y_real y` strictly! -/
theorem circular_shift_excess_cancels_centroid_and_recovers_covariance
    {T : ℕ} (hT : 0 < T) (a b : Fin T → E) (c₁ c₂ : E) :
    (circExcess hT a b = temporalCov a b) ∧
    (circExcess hT (fun t => a t + c₁) (fun t => b t + c₂) = circExcess hT a b) ∧
    (∀ (μ : E) (r : Fin T → E) (α β : ℝ),
      (∑ t : Fin T, r t = 0) →
      circExcess hT (fun _ => μ) (fun t => μ + r t) = 0 ∧
      circExcess hT (fun t => α • μ + β • r t) (fun t => μ + r t) =
        β * ((∑ t : Fin T, ‖r t‖ ^ 2) / (T : ℝ)) ∧
      (0 < β → (∃ t : Fin T, r t ≠ 0) →
        0 < circExcess hT (fun t => α • μ + β • r t) (fun t => μ + r t))) := by
  have hTne : (T : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (ne_of_gt hT)
  have hcov : ∀ u v : Fin T → E, circExcess hT u v = temporalCov u v := by
    intro u v
    unfold circExcess
    rw [circular_shift_null_average_equals_outer_mean_inner hT u v]
    unfold meanInner temporalCov
    have hsum_u : ∑ t : Fin T, u t = (T : ℝ) • trajMean u := by
      unfold trajMean
      rw [smul_smul, mul_inv_cancel₀ hTne, one_smul]
    have hsum_v : ∑ t : Fin T, v t = (T : ℝ) • trajMean v := by
      unfold trajMean
      rw [smul_smul, mul_inv_cancel₀ hTne, one_smul]
    have hexpand :
        ∑ t : Fin T, inner ℝ (u t - trajMean u) (v t - trajMean v) =
          (∑ t : Fin T, inner ℝ (u t) (v t)) - (T : ℝ) * inner ℝ (trajMean u) (trajMean v) := by
      have h1 :
          ∑ t : Fin T, inner ℝ (u t - trajMean u) (v t - trajMean v) =
            ∑ t : Fin T,
              (inner ℝ (u t) (v t) - inner ℝ (u t) (trajMean v) -
                inner ℝ (trajMean u) (v t) + inner ℝ (trajMean u) (trajMean v)) := by
        apply Finset.sum_congr rfl
        intro t _
        rw [inner_sub_left, inner_sub_right, inner_sub_right]
        ring
      rw [h1, Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_sub_distrib,
        ← sum_inner, ← inner_sum, hsum_u, hsum_v, inner_smul_left, inner_smul_right,
        Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      simp only [RCLike.conj_to_real]
      ring
    rw [hexpand, sub_div, mul_div_cancel_left₀ _ hTne]
  have hshift :
      circExcess hT (fun t => a t + c₁) (fun t => b t + c₂) = circExcess hT a b := by
    rw [hcov, hcov]
    unfold temporalCov
    have hma : trajMean (fun t => a t + c₁) = trajMean a + c₁ := by
      unfold trajMean
      rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
        ← Nat.cast_smul_eq_nsmul ℝ, smul_add, smul_smul, inv_mul_cancel₀ hTne, one_smul]
    have hmb : trajMean (fun t => b t + c₂) = trajMean b + c₂ := by
      unfold trajMean
      rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
        ← Nat.cast_smul_eq_nsmul ℝ, smul_add, smul_smul, inv_mul_cancel₀ hTne, one_smul]
    rw [hma, hmb]
    congr 1
    apply Finset.sum_congr rfl
    intro t _
    rw [add_sub_add_right_eq_sub, add_sub_add_right_eq_sub]
  refine ⟨hcov a b, hshift, ?_⟩
  intro μ r α β hzero
  have hmean_y : trajMean (fun t => μ + r t) = μ := by
    unfold trajMean
    rw [Finset.sum_add_distrib, hzero, add_zero, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, ← Nat.cast_smul_eq_nsmul ℝ, smul_smul, inv_mul_cancel₀ hTne, one_smul]
  have hmean_sev : trajMean (fun _ : Fin T => μ) = μ := by
    unfold trajMean
    rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin,
      ← Nat.cast_smul_eq_nsmul ℝ, smul_smul, inv_mul_cancel₀ hTne, one_smul]
  have hmean_real : trajMean (fun t => α • μ + β • r t) = α • μ := by
    unfold trajMean
    have hsr : ∑ t : Fin T, β • r t = 0 := by rw [← Finset.smul_sum, hzero, smul_zero]
    rw [Finset.sum_add_distrib, hsr, add_zero, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, ← Nat.cast_smul_eq_nsmul ℝ, smul_smul, inv_mul_cancel₀ hTne, one_smul]
  have hreal_eq :
      circExcess hT (fun t => α • μ + β • r t) (fun t => μ + r t) =
        β * ((∑ t : Fin T, ‖r t‖ ^ 2) / (T : ℝ)) := by
    rw [hcov]
    unfold temporalCov
    rw [hmean_real, hmean_y]
    have h1 :
        ∑ t : Fin T, inner ℝ (α • μ + β • r t - α • μ) (μ + r t - μ) =
          β * ∑ t : Fin T, ‖r t‖ ^ 2 := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro t _
      rw [add_sub_cancel_left, add_sub_cancel_left, inner_smul_left, real_inner_self_eq_norm_sq]
      simp only [RCLike.conj_to_real]
    rw [h1, mul_div_assoc]
  refine ⟨?_, hreal_eq, ?_⟩
  · rw [hcov]
    unfold temporalCov
    rw [hmean_sev, hmean_y]
    simp
  · intro hβ ⟨t0, ht0⟩
    rw [hreal_eq]
    have hsum_pos : 0 < ∑ t : Fin T, ‖r t‖ ^ 2 :=
      Finset.sum_pos' (fun t _ => sq_nonneg _)
        ⟨t0, Finset.mem_univ t0, sq_pos_of_pos (norm_pos_iff.mpr ht0)⟩
    exact mul_pos hβ (div_pos hsum_pos (Nat.cast_pos.mpr hT))

end Edge10CentroidAnisotropyAndCircularShift

/-! ## Edge 11: Ordered Trajectory-Curve (`Theorem 5a`) Strict Dominance over Bag-of-Words

Honest scope caveats:
  - Theorems 11a and 11b(1)–(2) compare unnormalized ordered alignment `meanInner a b` against
    unnormalized bag-mean alignment `⟪trajMean a, trajMean b⟫` (whereas `run_pilot_k3`'s voice
    inner-ear score compares `coh_curve` against unit-normalized `coh_bag = cosSim (trajMean a) (trajMean b)`).
  - Theorem 11b(3)'s exact permutation blindness `trajMean (b ∘ perm) = trajMean b` carries over
    identically to unit-normalized `coh_bag` (any permutation of words leaves `unitDir (trajMean b)`
    unchanged), while the ordered curve strictly penalizes every non-fixing permutation by
    `(1 / (2 K)) ∑ ‖b_t - b_{perm t}‖² > 0`. -/

section Edge11OrderedTrajectoryDominance

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **Theorem 11a (`ordered_trajectory_curve_bag_plus_temporal_cov`):**
Exact orthogonal decomposition of a `K`-step unnormalized ordered trajectory curve alignment into
its collapsed unnormalized bag-of-words alignment plus within-window temporal covariance:
  `meanInner a b = ⟪trajMean a, trajMean b⟫ + temporalCov a b`. -/
theorem ordered_trajectory_curve_bag_plus_temporal_cov
    {K : ℕ} (hK : 0 < K) (a b : Fin K → E) :
    meanInner a b = inner ℝ (trajMean a) (trajMean b) + temporalCov a b := by
  have h1 := (circular_shift_excess_cancels_centroid_and_recovers_covariance hK a b 0 0).1
  have h2 := circular_shift_null_average_equals_outer_mean_inner hK a b
  unfold circExcess at h1
  rw [h2] at h1
  linarith

/-- **Theorem 11b (`ordered_trajectory_strictly_dominates_bag_on_motion`):**
Proves algebraically why ordered trajectory curves separate temporal order where bag-of-words
averages are blind:
  (1) Whenever within-window temporal motion covariance is strictly positive (`0 < temporalCov a b`),
      unnormalized ordered curve alignment strictly exceeds unnormalized bag alignment:
      `⟪trajMean a, trajMean b⟫ < meanInner a b`;
  (2) For any proportional signal `a = c • b` (`c > 0`) on ANY non-constant trajectory
      (`∃ t₁ t₂, b t₁ ≠ b t₂`), temporal covariance is strictly positive and unnormalized ordered
      alignment strictly dominates unnormalized bag alignment;
  (3) **Bag-of-Words Permutation Blindness vs. Exact Ordered-Curve Penalty:** For ANY permutation
      `perm : Equiv.Perm (Fin K)` (e.g., time reversal), the bag-of-words mean is identically
      invariant (`trajMean (b ∘ perm) = trajMean b`, hence any function of `trajMean`—including
      unit-normalized `coh_bag`—is blind to `perm`), whereas ordered trajectory alignment drops by
      the exact squared-discrepancy gap
      `meanInner b b - meanInner (b ∘ perm) b = (1 / (2 * K)) * ∑ t, ‖b t - b (perm t)‖²`,
      which is strictly positive whenever `∃ t, b (perm t) ≠ b t`. -/
theorem ordered_trajectory_strictly_dominates_bag_on_motion
    {K : ℕ} (hK : 0 < K) (b : Fin K → E) :
    (∀ a : Fin K → E, 0 < temporalCov a b →
      inner ℝ (trajMean a) (trajMean b) < meanInner a b) ∧
    (∀ c : ℝ, 0 < c → (∃ t₁ t₂ : Fin K, b t₁ ≠ b t₂) →
      inner ℝ (trajMean (fun t => c • b t)) (trajMean b) <
        meanInner (fun t => c • b t) b) ∧
    (∀ perm : Equiv.Perm (Fin K),
      trajMean (b ∘ perm) = trajMean b ∧
      meanInner b b - meanInner (b ∘ perm) b =
        (∑ t : Fin K, ‖b t - b (perm t)‖ ^ 2) / (2 * (K : ℝ)) ∧
      ((∃ t : Fin K, b (perm t) ≠ b t) → meanInner (b ∘ perm) b < meanInner b b)) := by
  have hKpos : (0 : ℝ) < (K : ℝ) := Nat.cast_pos.mpr hK
  refine ⟨?_, ?_, ?_⟩
  · intro a hpos
    rw [ordered_trajectory_curve_bag_plus_temporal_cov hK a b]
    linarith
  · intro c hc ⟨t₁, t₂, hne⟩
    rw [ordered_trajectory_curve_bag_plus_temporal_cov hK (fun t => c • b t) b]
    have hmean_cb : trajMean (fun t => c • b t) = c • trajMean b := by
      unfold trajMean
      rw [← Finset.smul_sum, smul_comm]
    have hcov_pos : 0 < temporalCov (fun t => c • b t) b := by
      unfold temporalCov
      rw [hmean_cb]
      have hterm :
          ∑ t : Fin K, inner ℝ (c • b t - c • trajMean b) (b t - trajMean b) =
            c * ∑ t : Fin K, ‖b t - trajMean b‖ ^ 2 := by
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro t _
        rw [← smul_sub, inner_smul_left, real_inner_self_eq_norm_sq]
        simp only [RCLike.conj_to_real]
      rw [hterm]
      have hne_mean : ∃ t : Fin K, b t - trajMean b ≠ 0 := by
        by_contra hall
        push Not at hall
        have h1 : b t₁ = trajMean b := sub_eq_zero.mp (hall t₁)
        have h2 : b t₂ = trajMean b := sub_eq_zero.mp (hall t₂)
        exact hne (h1.trans h2.symm)
      rcases hne_mean with ⟨t0, ht0⟩
      have hsum_pos : 0 < ∑ t : Fin K, ‖b t - trajMean b‖ ^ 2 := by
        exact Finset.sum_pos'
          (fun t _ => sq_nonneg _)
          ⟨t0, Finset.mem_univ t0, sq_pos_of_pos (norm_pos_iff.mpr ht0)⟩
      exact div_pos (mul_pos hc hsum_pos) hKpos
    linarith
  · intro perm
    have hperm_mean : trajMean (b ∘ perm) = trajMean b := by
      unfold trajMean
      congr 1
      exact Equiv.sum_comp perm b
    have hperm_sq : ∑ t : Fin K, ‖b (perm t)‖ ^ 2 = ∑ t : Fin K, ‖b t‖ ^ 2 :=
      Equiv.sum_comp perm (fun t => ‖b t‖ ^ 2)
    have hdiff_sum :
        ∑ t : Fin K, ‖b t - b (perm t)‖ ^ 2 =
          2 * ((∑ t : Fin K, inner ℝ (b t) (b t)) -
            (∑ t : Fin K, inner ℝ (b (perm t)) (b t))) := by
      have hexp :
          ∑ t : Fin K, ‖b t - b (perm t)‖ ^ 2 =
            ∑ t : Fin K, (‖b t‖ ^ 2 - 2 * inner ℝ (b (perm t)) (b t) + ‖b (perm t)‖ ^ 2) := by
        apply Finset.sum_congr rfl
        intro t _
        rw [norm_sub_sq_real, real_inner_comm (b t) (b (perm t))]
      rw [hexp, Finset.sum_add_distrib, Finset.sum_sub_distrib, hperm_sq, ← Finset.mul_sum]
      have hsq_eq : ∑ t : Fin K, ‖b t‖ ^ 2 = ∑ t : Fin K, inner ℝ (b t) (b t) := by
        apply Finset.sum_congr rfl
        intro t _
        rw [real_inner_self_eq_norm_sq]
      rw [hsq_eq]
      ring
    have hgap :
        meanInner b b - meanInner (b ∘ perm) b =
          (∑ t : Fin K, ‖b t - b (perm t)‖ ^ 2) / (2 * (K : ℝ)) := by
      unfold meanInner
      dsimp only [Function.comp_apply]
      rw [← sub_div, hdiff_sum]
      have hKne : (K : ℝ) ≠ 0 := ne_of_gt hKpos
      field_simp [hKne]
    refine ⟨hperm_mean, hgap, ?_⟩
    intro ⟨t0, ht0⟩
    have hpos_num : 0 < ∑ t : Fin K, ‖b t - b (perm t)‖ ^ 2 := by
      refine Finset.sum_pos' (fun t _ => sq_nonneg _)
        ⟨t0, Finset.mem_univ t0, sq_pos_of_pos (norm_pos_iff.mpr ?_)⟩
      exact sub_ne_zero.mpr (Ne.symm ht0)
    have hpos_gap : 0 < meanInner b b - meanInner (b ∘ perm) b := by
      rw [hgap]
      exact div_pos hpos_num (by linarith)
    linarith

end Edge11OrderedTrajectoryDominance

/-! ## Foundation.Meta Node Registration (ALL 16 Theorems Registered) -/

section RegisteredNodes

def node_dual_gram_orthogonal_sensor_invariance : NodeMeta :=
  { decl := ``dual_gram_orthogonal_sensor_invariance,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EDGE 7A (DUAL-GRAM ORTHOGONAL SENSOR INVARIANCE): (X_A * Q)(X_A * Q)^T = X_A X_A^T for any Q Q^T = 1",
    paper := "Zero-NN BCI Speech, Cross-Human Coupling & Causal Grounding Laws (K1-K3)" }

def node_dual_gram_cross_subject_zero_label_recovery : NodeMeta :=
  { decl := ``dual_gram_cross_subject_zero_label_recovery,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EDGE 7B (ZERO-LABEL CROSS-HUMAN CALIBRATION IDENTIFIABILITY): spanning unlabeled Z_cal forces every calibration-fit W_AB to recover A_B W_AB = A_A and exact test predictions",
    paper := "Zero-NN BCI Speech, Cross-Human Coupling & Causal Grounding Laws (K1-K3)" }

def node_dual_gram_primal_ridge_equivalence : NodeMeta :=
  { decl := ``dual_gram_primal_ridge_equivalence,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EDGE 7C (DUAL-GRAM TO PRIMAL RIDGE EQUIVALENCE): X^T (X X^T + lam I) = (X^T X + lam I) X^T and exact cross-Gram prediction",
    paper := "Zero-NN BCI Speech, Cross-Human Coupling & Causal Grounding Laws (K1-K3)" }

def node_two_stage_ridge_contraction_and_homothety_angle_invariance : NodeMeta :=
  { decl := ``two_stage_ridge_contraction_and_homothety_angle_invariance,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EDGE 7D (TWO-STAGE RIDGE CONTRACTION & HOMOTHETY INVARIANCE): strict chained scalar-mode contraction and exact unitDir/cosSim invariance under positive homothety",
    paper := "Zero-NN BCI Speech, Cross-Human Coupling & Causal Grounding Laws (K1-K3)" }

def node_specificity_scores_full_orthogonal_invariant : NodeMeta :=
  { decl := ``specificity_scores_full_orthogonal_invariant,
    rung := 0, kind := .proven, root := .controller,
    imports := [],
    title := "EDGE 8A (FULL O(D) SPECIFICITY INVARIANCE): peak, mean, variance, z-contrast, runner-up margin, and idealized linear specificityGrounding invariant under all linear isometries including det(Q)=-1",
    paper := "Zero-NN BCI Speech, Cross-Human Coupling & Causal Grounding Laws (K1-K3)" }

def node_isotropic_hub_shift_inflates_peak_leaves_specificity_invariant : NodeMeta :=
  { decl := ``isotropic_hub_shift_inflates_peak_leaves_specificity_invariant,
    rung := 0, kind := .proven, root := .controller,
    imports := [],
    title := "EDGE 8B (ISOTROPIC HUB-SHIFT IMMUNITY): uniform hub bias +c inflates raw peak by +c while leaving centered residuals, varScore, zContrast, and runnerUpMargin identically invariant",
    paper := "Zero-NN BCI Speech, Cross-Human Coupling & Causal Grounding Laws (K1-K3)" }

def node_smooth_sigmoid_snr_hasDerivAt_pos_and_strictMono : NodeMeta :=
  { decl := ``smooth_sigmoid_snr_hasDerivAt_pos_and_strictMono,
    rung := 0, kind := .proven, root := .controller,
    imports := [],
    title := "EDGE 8C (C^INFTY SMOOTH SIGMOID SNR SUB-GATE): maps R -> (0, 1), ContDiff R top (C^infty), strictly positive derivative everywhere, and StrictMono",
    paper := "Zero-NN BCI Speech, Cross-Human Coupling & Causal Grounding Laws (K1-K3)" }

def node_piecewise_clip_zero_slope_saturation_obstruction : NodeMeta :=
  { decl := ``piecewise_clip_zero_slope_saturation_obstruction,
    rung := 0, kind := .proven, root := .controller,
    imports := [],
    title := "EDGE 8D (PIECEWISE CLIP ZERO-SLOPE SATURATION OBSTRUCTION): clip01 collapses x<=0 to 0 and 1<=x to 1 with exact HasDerivAt 0 outside [0,1], whereas smoothSnrGate separates every g_1 < g_2",
    paper := "Zero-NN BCI Speech, Cross-Human Coupling & Causal Grounding Laws (K1-K3)" }

def node_causal_foldcore_autocorrelation_self_match_saturation : NodeMeta :=
  { decl := ``causal_foldcore_autocorrelation_self_match_saturation,
    rung := 0, kind := .proven, root := .controller,
    imports := [],
    title := "EDGE 9A (FOLDCORE AUTOCORRELATION SELF-MATCH SATURATION): cyclic lag-tau autocorrelation forces combined peak >= rho_0 identically on both real and circularly shifted streams",
    paper := "Zero-NN BCI Speech, Cross-Human Coupling & Causal Grounding Laws (K1-K3)" }

def node_foldcore_warmup_time_threshold_inversion : NodeMeta :=
  { decl := ``foldcore_warmup_time_threshold_inversion,
    rung := 0, kind := .proven, root := .controller,
    imports := [],
    title := "EDGE 9B (FOLDCORE WARM-UP THRESHOLD INVERSION): for tau < T, public-only peaks stay < theta while nonempty post-fold autocorrelated ticks tau <= t exceed theta",
    paper := "Zero-NN BCI Speech, Cross-Human Coupling & Causal Grounding Laws (K1-K3)" }

def node_refractory_horizon_or_public_only_gate_restores_separation : NodeMeta :=
  { decl := ``refractory_horizon_or_public_only_gate_restores_separation,
    rung := 0, kind := .proven, root := .controller,
    imports := [],
    title := "EDGE 9C (REFRACTORY HORIZON / PUBLIC-ONLY SUB-GATE SEPARATION): excluding near-lag cold keys restores strict smoothSnrGate(real) > smoothSnrGate(shifted)",
    paper := "Zero-NN BCI Speech, Cross-Human Coupling & Causal Grounding Laws (K1-K3)" }

def node_centroid_anisotropy_raw_inner_product_reversal : NodeMeta :=
  { decl := ``centroid_anisotropy_raw_inner_product_reversal,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EDGE 10A (CENTROID-ANISOTROPY RAW INNER-PRODUCT REVERSAL): brain-blind centroid predictor strictly beats aligned decoder in unnormalized meanInner whenever (1-alpha)||mu||^2 > beta*var(r)",
    paper := "Zero-NN BCI Speech, Cross-Human Coupling & Causal Grounding Laws (K1-K3)" }

def node_circular_shift_null_average_equals_outer_mean_inner : NodeMeta :=
  { decl := ``circular_shift_null_average_equals_outer_mean_inner,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EDGE 10B (EXACT CIRCULAR-SHIFT NULL IDENTITY): uniform average over all T circular shifts equals exact outer mean inner product <a_bar, b_bar>",
    paper := "Zero-NN BCI Speech, Cross-Human Coupling & Causal Grounding Laws (K1-K3)" }

def node_circular_shift_excess_cancels_centroid_and_recovers_covariance : NodeMeta :=
  { decl := ``circular_shift_excess_cancels_centroid_and_recovers_covariance,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EDGE 10C (CIRCULAR-SHIFT EXCESS CENTROID CANCELLATION): circExcess = temporalCov, invariant under arbitrary constant centroid shifts, 0 on boilerplate, and strictly > 0 for beta > 0 with r != 0",
    paper := "Zero-NN BCI Speech, Cross-Human Coupling & Causal Grounding Laws (K1-K3)" }

def node_ordered_trajectory_curve_bag_plus_temporal_cov : NodeMeta :=
  { decl := ``ordered_trajectory_curve_bag_plus_temporal_cov,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EDGE 11A (ORDERED TRAJECTORY VARIANCE DECOMPOSITION): unnormalized ordered trajectory alignment = unnormalized bag-of-words alignment + within-window temporal covariance",
    paper := "Zero-NN BCI Speech, Cross-Human Coupling & Causal Grounding Laws (K1-K3)" }

def node_ordered_trajectory_strictly_dominates_bag_on_motion : NodeMeta :=
  { decl := ``ordered_trajectory_strictly_dominates_bag_on_motion,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EDGE 11B (ORDERED TRAJECTORY STRICT DOMINANCE & BAG PERMUTATION BLINDNESS): strict unnormalized dominance on non-constant motion and exact trajMean permutation blindness vs (1/(2K)) sum ||b_t - b_{perm t}||^2 drop",
    paper := "Zero-NN BCI Speech, Cross-Human Coupling & Causal Grounding Laws (K1-K3)" }

end RegisteredNodes

end Foundation.Rung0.ZeroNNBCISpeechAndCouplingLaws

/-! ## Complete Axiom Verification Checks (ALL 16 Theorems Audited) -/

#print axioms Foundation.Rung0.ZeroNNBCISpeechAndCouplingLaws.dual_gram_orthogonal_sensor_invariance
#print axioms Foundation.Rung0.ZeroNNBCISpeechAndCouplingLaws.dual_gram_cross_subject_zero_label_recovery
#print axioms Foundation.Rung0.ZeroNNBCISpeechAndCouplingLaws.dual_gram_primal_ridge_equivalence
#print axioms Foundation.Rung0.ZeroNNBCISpeechAndCouplingLaws.two_stage_ridge_contraction_and_homothety_angle_invariance
#print axioms Foundation.Rung0.ZeroNNBCISpeechAndCouplingLaws.specificity_scores_full_orthogonal_invariant
#print axioms Foundation.Rung0.ZeroNNBCISpeechAndCouplingLaws.isotropic_hub_shift_inflates_peak_leaves_specificity_invariant
#print axioms Foundation.Rung0.ZeroNNBCISpeechAndCouplingLaws.smooth_sigmoid_snr_hasDerivAt_pos_and_strictMono
#print axioms Foundation.Rung0.ZeroNNBCISpeechAndCouplingLaws.piecewise_clip_zero_slope_saturation_obstruction
#print axioms Foundation.Rung0.ZeroNNBCISpeechAndCouplingLaws.causal_foldcore_autocorrelation_self_match_saturation
#print axioms Foundation.Rung0.ZeroNNBCISpeechAndCouplingLaws.foldcore_warmup_time_threshold_inversion
#print axioms Foundation.Rung0.ZeroNNBCISpeechAndCouplingLaws.refractory_horizon_or_public_only_gate_restores_separation
#print axioms Foundation.Rung0.ZeroNNBCISpeechAndCouplingLaws.centroid_anisotropy_raw_inner_product_reversal
#print axioms Foundation.Rung0.ZeroNNBCISpeechAndCouplingLaws.circular_shift_null_average_equals_outer_mean_inner
#print axioms Foundation.Rung0.ZeroNNBCISpeechAndCouplingLaws.circular_shift_excess_cancels_centroid_and_recovers_covariance
#print axioms Foundation.Rung0.ZeroNNBCISpeechAndCouplingLaws.ordered_trajectory_curve_bag_plus_temporal_cov
#print axioms Foundation.Rung0.ZeroNNBCISpeechAndCouplingLaws.ordered_trajectory_strictly_dominates_bag_on_motion
