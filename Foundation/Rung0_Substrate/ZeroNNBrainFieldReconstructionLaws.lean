/-
Pure-Physics Spatiotemporal Brain-Field Reconstruction, Delay-Embedding Observability,
Manifold Denoising, Data-Processing & Reference/wPLI Invariance Laws
(Companion Lean 4 module for Zero-NN Brain-Field / Virtual-Electrode Reconstruction in
`platonic-manifolds/experiments/zero_nn_eeg_manifold/`, compiled against `project-89/Foundation`
Lean 4 + Mathlib, `0 sorry`, standard classical axioms `[propext, Classical.choice, Quot.sound]` only).

Honest Scope Boundary:
  These 18 kernel-checked theorems formalize exact linear-algebraic, matrix-covariance,
  dynamical-observability, discrete graph-Laplacian, information-theoretic (finite-space &
  linear-Gaussian), and complex cross-spectral laws governing sparse-to-dense scalp/cortical field
  reconstruction (e.g., 4-channel Muse headband + traveling-wave time lags -> 64-channel generalized
  cortical manifold). Every theorem below is a standalone pure-mathematics law (`root := .mathematics`);
  no theorem claims formal equivalence to a Python script, or that a biological skull, EEG headset,
  or fMRI scanner satisfies idealized linear/stationary hypotheses without empirical measurement.
  Specific idealized-model caveats are disclosed explicitly in each section.

Zero-Duplication Reuse Boundary (Checked Against All 3,040 Existing `Foundation` Nodes):
  Reuses (does NOT re-prove) `ZeroNNBCIFailureEdges.temporal_lead_field_kernel_blindspot`,
  `ZeroNNBCISpeechAndCouplingLaws.dual_gram_cross_subject_zero_label_recovery`,
  `GoCMeasurementInvarianceAndPoise.{car_balanced_dipole_cancels_first_harmonic_pas,
  nematic_second_harmonic_invariant_under_pi_flips, single_source_lead_field_forces_unity_nematic_r2,
  lyapunov_antisymmetric_drift_unidentifiable_from_static_cov}`, `PlatonicProcrustes`,
  `OrthogonalHubFactorization`, `SpectralLoheNystromDuality`, `GroundedLaplacian`,
  `IsotropySNRTradeoffLaws`, and `CoherenceLLMPlugAndPlay.ridge_tuning_fork_optimality_and_zero_drift`.

Six Theorem Families (Edges 12–17 · 18 Kernel-Checked Theorems, ALL audited via `#print axioms`):
  Edge 12 — Exact Linear-MMSE / Wiener Conditional Field Reconstruction, Schur Error & Blind-Spot Ceiling (3):
    12a. `wiener_reconstruction_exact_square_completion_and_loewner_optimality`
    12b. `schur_conditional_cov_sandwich_and_noise_monotonicity`
    12c. `wiener_blind_spot_zero_recoverable_variance_and_span_exactness`
  Edge 13 — Arbitrary-Basis Rank-r Manifold-Projection Denoising (D/r SNR Gain) & Leak Crossover (3):
    13a. `orthonormal_manifold_projector_noise_trace_and_snr_gain`
    13b. `manifold_projection_anatomical_leak_mse_crossover`
    13c. `wiener_mode_shrinkage_strictly_beats_hard_subspace_projection`
  Edge 14 — Delay-Embedding / Observability Traveling-Wave Rank Lift vs. Static-Mode Obstruction (3):
    14a. `delay_observability_rank_ceiling_and_kalman_unobservable_obstruction`
    14b. `static_and_degenerate_mode_zero_lag_lift_obstruction`
    14c. `traveling_wave_ring_delay_embedding_full_rank_lift`
  Edge 15 — Graph-Laplacian Harmonic Interpolation Maximum Principle vs. Extrapolation Blowup (3):
    15a. `discrete_harmonic_interpolation_maximum_principle`
    15b. `bandlimited_extrapolation_sigma_min_blowup_and_ridge_cap`
    15c. `perimeter_arc_extrapolation_amplification_witness`
  Edge 16 — Universal Data Processing (Zero-Info-Creation) & Cross-Human Prior Advantage Crossover (3):
    16a. `bayes_risk_and_finite_tv_kl_data_processing_inequality`
    16b. `linear_gaussian_fisher_information_dpi`
    16c. `cross_human_prior_shrinkage_exact_crossover`
  Edge 17 — Reference-Free CAR/Bipolar Rank-(m-1) Bottleneck & Instantaneous vs. Lagged wPLI Law (3):
    17a. `car_projector_idempotent_trace_and_reference_shift_invariance`
    17b. `wiener_virtual_lifting_commutes_with_target_car_and_input_ref_invariance`
    17c. `instantaneous_real_lifting_preserves_zero_imag_vs_lagged_wpli_fabrication`
-/

import Mathlib
import Foundation.Meta

open scoped BigOperators Matrix
open Finset Real Matrix Foundation.Meta

namespace Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws

/-! ## Shared Matrix & Quadratic-Form Helpers -/

section SharedHelpers

/-- Quadratic form `vᵀ M v` on `Fin n → ℝ`. -/
def quadForm {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ) (v : Fin n → ℝ) : ℝ :=
  dotProduct v (M.mulVec v)

/-- Symmetric matrix PSD predicate `∀ v, 0 ≤ vᵀ M v`. -/
def IsMatPSD {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ) : Prop :=
  Mᵀ = M ∧ ∀ v : Fin n → ℝ, 0 ≤ quadForm M v

/-- Symmetric matrix PD predicate `∀ v ≠ 0, 0 < vᵀ M v`. -/
def IsMatPD {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ) : Prop :=
  Mᵀ = M ∧ ∀ v : Fin n → ℝ, v ≠ 0 → 0 < quadForm M v

/-- Matrix Loewner order `A ⪯ B` via `∀ v, vᵀ A v ≤ vᵀ B v`. -/
def MatLe {n : ℕ} (A B : Matrix (Fin n) (Fin n) ℝ) : Prop :=
  ∀ v : Fin n → ℝ, quadForm A v ≤ quadForm B v

/-- Euclidean squared norm `∑ i, (v i)² = v ⬝ᵥ v` on `Fin n → ℝ`. -/
def vecNormSq {n : ℕ} (v : Fin n → ℝ) : ℝ :=
  dotProduct v v

lemma vecNormSq_eq_sum {n : ℕ} (v : Fin n → ℝ) :
    vecNormSq v = ∑ i : Fin n, (v i) ^ 2 := by
  simp [vecNormSq, dotProduct, sq]

lemma vecNormSq_nonneg {n : ℕ} (v : Fin n → ℝ) : 0 ≤ vecNormSq v := by
  rw [vecNormSq_eq_sum]
  exact Finset.sum_nonneg (fun _ _ => sq_nonneg _)

lemma vecNormSq_eq_zero_iff {n : ℕ} (v : Fin n → ℝ) :
    vecNormSq v = 0 ↔ v = 0 := by
  rw [vecNormSq_eq_sum]
  constructor
  · intro h
    ext i
    have hi : (v i) ^ 2 = 0 := by
      have hle := Finset.single_le_sum (f := fun j : Fin n => (v j) ^ 2)
        (fun j _ => sq_nonneg (v j)) (Finset.mem_univ i)
      linarith [sq_nonneg (v i)]
    exact sq_eq_zero_iff.mp hi
  · intro h
    simp [h]

lemma vecNormSq_pos_of_ne_zero {n : ℕ} {v : Fin n → ℝ} (hv : v ≠ 0) :
    0 < vecNormSq v := by
  have hge := vecNormSq_nonneg v
  have hne : vecNormSq v ≠ 0 := by
    intro h0
    exact hv ((vecNormSq_eq_zero_iff v).mp h0)
  exact lt_of_le_of_ne hge (Ne.symm hne)

lemma quadForm_add {n : ℕ} (A B : Matrix (Fin n) (Fin n) ℝ) (v : Fin n → ℝ) :
    quadForm (A + B) v = quadForm A v + quadForm B v := by
  simp [quadForm, Matrix.add_mulVec, dotProduct_add]

lemma quadForm_sub {n : ℕ} (A B : Matrix (Fin n) (Fin n) ℝ) (v : Fin n → ℝ) :
    quadForm (A - B) v = quadForm A v - quadForm B v := by
  simp [quadForm, Matrix.sub_mulVec, dotProduct_sub]

lemma quadForm_congr {n m : ℕ} (A : Matrix (Fin n) (Fin m) ℝ)
    (M : Matrix (Fin m) (Fin m) ℝ) (v : Fin n → ℝ) :
    quadForm (A * M * Aᵀ) v = quadForm M (Aᵀ.mulVec v) := by
  unfold quadForm
  rw [Matrix.mul_assoc, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec,
    ← Matrix.mulVec_transpose]

lemma dotProduct_mulVec_transpose {n m : ℕ} (A : Matrix (Fin m) (Fin n) ℝ)
    (x : Fin n → ℝ) (y : Fin m → ℝ) :
    dotProduct x (Aᵀ.mulVec y) = dotProduct (A.mulVec x) y := by
  rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.transpose_transpose]

lemma quadForm_symm_bilin {n : ℕ} {M : Matrix (Fin n) (Fin n) ℝ} (hM : Mᵀ = M)
    (x y : Fin n → ℝ) :
    dotProduct x (M.mulVec y) = dotProduct y (M.mulVec x) := by
  rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, hM, dotProduct_comm]

lemma trace_eq_sum_quadForm_std {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ) :
    M.trace = ∑ i : Fin n, quadForm M (Pi.single i (1 : ℝ)) := by
  rw [Matrix.trace]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  simp [quadForm, Matrix.mulVec, dotProduct, Pi.single_apply]

lemma trace_le_of_matLe {n : ℕ} {A B : Matrix (Fin n) (Fin n) ℝ} (h : MatLe A B) :
    A.trace ≤ B.trace := by
  rw [trace_eq_sum_quadForm_std A, trace_eq_sum_quadForm_std B]
  exact Finset.sum_le_sum (fun i _ => h (Pi.single i (1 : ℝ)))

lemma inv_symm_of_symm {n : ℕ} {S S_inv : Matrix (Fin n) (Fin n) ℝ}
    (hS : Sᵀ = S) (hL : S_inv * S = 1) :
    S_invᵀ = S_inv := by
  have h1 : S * S_invᵀ = 1 := by
    have ht := congrArg Matrix.transpose hL
    rw [Matrix.transpose_mul, hS, Matrix.transpose_one] at ht
    exact ht
  calc
    S_invᵀ = 1 * S_invᵀ := by rw [Matrix.one_mul]
    _ = (S_inv * S) * S_invᵀ := by rw [hL]
    _ = S_inv * (S * S_invᵀ) := by rw [Matrix.mul_assoc]
    _ = S_inv * 1 := by rw [h1]
    _ = S_inv := by rw [Matrix.mul_one]

lemma isMatPSD_of_pd {n : ℕ} {S : Matrix (Fin n) (Fin n) ℝ} (hPD : IsMatPD S) :
    IsMatPSD S := by
  refine ⟨hPD.1, fun v => ?_⟩
  by_cases hv : v = 0
  · simp [hv, quadForm]
  · exact le_of_lt (hPD.2 v hv)

lemma quadForm_inv_nonneg {n : ℕ} {S S_inv : Matrix (Fin n) (Fin n) ℝ}
    (hPSD : IsMatPSD S) (hR : S * S_inv = 1) (u : Fin n → ℝ) :
    0 ≤ quadForm S_inv u := by
  have hEq : quadForm S_inv u = quadForm S (S_inv.mulVec u) := by
    unfold quadForm
    have h1 : S.mulVec (S_inv.mulVec u) = u := by
      rw [Matrix.mulVec_mulVec, hR, Matrix.one_mulVec]
    rw [h1, dotProduct_comm]
  rw [hEq]
  exact hPSD.2 (S_inv.mulVec u)

lemma inv_antitone_quadForm {n : ℕ} {S1 S1_inv S2 S2_inv : Matrix (Fin n) (Fin n) ℝ}
    (h1PSD : IsMatPSD S1) (h2Sym : S2ᵀ = S2)
    (h1R : S1 * S1_inv = 1)
    (h2R : S2 * S2_inv = 1)
    (hLe : MatLe S1 S2) (u : Fin n → ℝ) :
    quadForm S2_inv u ≤ quadForm S1_inv u := by
  set y : Fin n → ℝ := S1_inv.mulVec u
  set x : Fin n → ℝ := S2_inv.mulVec u
  have hS1y : S1.mulVec y = u := by
    change S1.mulVec (S1_inv.mulVec u) = u
    rw [Matrix.mulVec_mulVec, h1R, Matrix.one_mulVec]
  have hS2x : S2.mulVec x = u := by
    change S2.mulVec (S2_inv.mulVec u) = u
    rw [Matrix.mulVec_mulVec, h2R, Matrix.one_mulVec]
  have hq1 : quadForm S1_inv u = quadForm S1 y := by
    unfold quadForm
    rw [hS1y, dotProduct_comm]
  have hq2 : quadForm S2_inv u = quadForm S2 x := by
    unfold quadForm
    rw [hS2x, dotProduct_comm]
  have hCross : dotProduct y (S1.mulVec x) = quadForm S2 x := by
    rw [quadForm_symm_bilin h1PSD.1 y x, hS1y, ← hS2x, quadForm_symm_bilin h2Sym x x]
    rfl
  have hDiffId : quadForm S1 (y - x) + (quadForm S2 x - quadForm S1 x) =
      quadForm S1 y - quadForm S2 x := by
    have hExp : quadForm S1 (y - x) =
        quadForm S1 y - 2 * dotProduct y (S1.mulVec x) + quadForm S1 x := by
      unfold quadForm
      rw [Matrix.mulVec_sub, sub_dotProduct, dotProduct_sub, dotProduct_sub]
      have hsym : dotProduct x (S1.mulVec y) = dotProduct y (S1.mulVec x) :=
        quadForm_symm_bilin h1PSD.1 x y
      linarith
    rw [hExp, hCross]
    ring
  have hNonneg1 : 0 ≤ quadForm S1 (y - x) := h1PSD.2 (y - x)
  have hNonneg2 : 0 ≤ quadForm S2 x - quadForm S1 x := sub_nonneg.mpr (hLe x)
  rw [hq1, hq2]
  linarith

end SharedHelpers

/-! ## Edge 12: Exact Linear-MMSE / Wiener Conditional Field Reconstruction & Blind-Spot Ceiling

Honest scope caveats:
  - Theorems 12a–12c formalize exact population second-moment (covariance) optimality over linear
    reconstructors `W : Matrix (Fin n_u) (Fin n_o) ℝ`. Finite-sample empirical covariance estimation
    introduces sampling error governed separately by Edge 16c.
-/

section Edge12_WienerSchurBlindSpot

/-- Population linear-MSE error covariance for reconstructing unobserved field `X_u` (`n_u`) from
    noisy observed field `Y_o = X_o + ε` (`n_o`) with observed covariance `S_oo = C_oo + R` and
    cross-covariance `C_ou = Cov(X_o, X_u)` (`C_uo = C_ouᵀ`). -/
def wienerErrorCov {n_o n_u : ℕ}
    (C_uu : Matrix (Fin n_u) (Fin n_u) ℝ)
    (C_ou : Matrix (Fin n_o) (Fin n_u) ℝ)
    (S_oo : Matrix (Fin n_o) (Fin n_o) ℝ)
    (W : Matrix (Fin n_u) (Fin n_o) ℝ) : Matrix (Fin n_u) (Fin n_u) ℝ :=
  C_uu - W * C_ou - C_ouᵀ * Wᵀ + W * S_oo * Wᵀ

/-- Optimal population Wiener linear reconstructor `W* = C_ouᵀ S_oo⁻¹`. -/
def wienerGain {n_o n_u : ℕ}
    (C_ou : Matrix (Fin n_o) (Fin n_u) ℝ)
    (S_oo_inv : Matrix (Fin n_o) (Fin n_o) ℝ) : Matrix (Fin n_u) (Fin n_o) ℝ :=
  C_ouᵀ * S_oo_inv

/-- Schur-complement conditional residual covariance `C_cond = C_uu - C_ouᵀ S_oo⁻¹ C_ou`. -/
def schurCondCov {n_o n_u : ℕ}
    (C_uu : Matrix (Fin n_u) (Fin n_u) ℝ)
    (C_ou : Matrix (Fin n_o) (Fin n_u) ℝ)
    (S_oo_inv : Matrix (Fin n_o) (Fin n_o) ℝ) : Matrix (Fin n_u) (Fin n_u) ℝ :=
  C_uu - C_ouᵀ * S_oo_inv * C_ou

/-- **Edge 12a (Exact Wiener Matrix Square-Completion & Loewner/Trace Global Optimality):**
    For any symmetric invertible observed covariance `S_oo` (`S_oo * S_oo_inv = 1`,
    `S_oo_inv * S_oo = 1`), the error covariance of ANY linear reconstructor `W` satisfies the exact
    matrix square-completion identity
      `E(W) = C_cond + (W - W*) S_oo (W - W*)ᵀ`.
    Consequently, whenever `S_oo` is PSD, `W* = C_ouᵀ S_oo⁻¹` is globally optimal in both Loewner
    order (`C_cond ⪯ E(W)`) and scalar MSE trace (`Tr(C_cond) ≤ Tr(E(W))`), with strict directional
    suboptimality whenever `S_oo` is PD and `(W - W*)ᵀ v ≠ 0`. -/
theorem wiener_reconstruction_exact_square_completion_and_loewner_optimality
    {n_o n_u : ℕ}
    (C_uu : Matrix (Fin n_u) (Fin n_u) ℝ)
    (C_ou : Matrix (Fin n_o) (Fin n_u) ℝ)
    (S_oo S_oo_inv : Matrix (Fin n_o) (Fin n_o) ℝ)
    (hSym : S_ooᵀ = S_oo)
    (hL : S_oo_inv * S_oo = 1) (hR : S_oo * S_oo_inv = 1)
    (W : Matrix (Fin n_u) (Fin n_o) ℝ) :
    (wienerErrorCov C_uu C_ou S_oo W =
        schurCondCov C_uu C_ou S_oo_inv +
          (W - wienerGain C_ou S_oo_inv) * S_oo * (W - wienerGain C_ou S_oo_inv)ᵀ) ∧
    (IsMatPSD S_oo →
        MatLe (schurCondCov C_uu C_ou S_oo_inv) (wienerErrorCov C_uu C_ou S_oo W) ∧
        (schurCondCov C_uu C_ou S_oo_inv).trace ≤ (wienerErrorCov C_uu C_ou S_oo W).trace) ∧
    (IsMatPD S_oo → ∀ v : Fin n_u → ℝ,
        (W - wienerGain C_ou S_oo_inv)ᵀ.mulVec v ≠ 0 →
        quadForm (schurCondCov C_uu C_ou S_oo_inv) v <
          quadForm (wienerErrorCov C_uu C_ou S_oo W) v) := by
  have hInvSym : S_oo_invᵀ = S_oo_inv := inv_symm_of_symm hSym hL
  set Wstar : Matrix (Fin n_u) (Fin n_o) ℝ := wienerGain C_ou S_oo_inv
  have h1 : Wstar * S_oo = C_ouᵀ := by
    change C_ouᵀ * S_oo_inv * S_oo = C_ouᵀ
    rw [Matrix.mul_assoc, hL, Matrix.mul_one]
  have h2 : S_oo * Wstarᵀ = C_ou := by
    change S_oo * (C_ouᵀ * S_oo_inv)ᵀ = C_ou
    rw [Matrix.transpose_mul, Matrix.transpose_transpose, hInvSym, ← Matrix.mul_assoc, hR,
      Matrix.one_mul]
  have h3 : Wstar * S_oo * Wstarᵀ = C_ouᵀ * S_oo_inv * C_ou := by
    rw [h1]
    change C_ouᵀ * (C_ouᵀ * S_oo_inv)ᵀ = C_ouᵀ * S_oo_inv * C_ou
    rw [Matrix.transpose_mul, Matrix.transpose_transpose, hInvSym, Matrix.mul_assoc]
  have hSq : wienerErrorCov C_uu C_ou S_oo W =
      schurCondCov C_uu C_ou S_oo_inv + (W - Wstar) * S_oo * (W - Wstar)ᵀ := by
    have hExp : (W - Wstar) * S_oo * (W - Wstar)ᵀ =
        W * S_oo * Wᵀ - W * C_ou - C_ouᵀ * Wᵀ + C_ouᵀ * S_oo_inv * C_ou := by
      rw [Matrix.sub_mul, Matrix.transpose_sub, Matrix.mul_sub, Matrix.sub_mul, Matrix.sub_mul]
      have hA : W * S_oo * Wstarᵀ = W * C_ou := by
        rw [Matrix.mul_assoc, h2]
      have hB : Wstar * S_oo * Wᵀ = C_ouᵀ * Wᵀ := by
        rw [h1]
      rw [hA, hB, h3]
      abel
    rw [hExp]
    unfold wienerErrorCov schurCondCov
    abel
  refine ⟨hSq, ?_, ?_⟩
  · intro hPSD
    have hLe : MatLe (schurCondCov C_uu C_ou S_oo_inv) (wienerErrorCov C_uu C_ou S_oo W) := by
      intro v
      rw [hSq, quadForm_add, quadForm_congr]
      linarith [hPSD.2 ((W - Wstar)ᵀ.mulVec v)]
    exact ⟨hLe, trace_le_of_matLe hLe⟩
  · intro hPD v hv
    rw [hSq, quadForm_add, quadForm_congr]
    linarith [hPD.2 ((W - Wstar)ᵀ.mulVec v) hv]

/-- **Edge 12b (Schur Conditional Covariance Sandwich & Sensor-Noise Monotonicity):**
    Suppose the joint signal covariance block matrix `[C_oo, C_ou; C_ouᵀ, C_uu]` is PSD (encoded
    directly via its quadratic form for all `(a, v)`), `S_oo = C_oo + R` with `R` PSD, and `S_oo` is
    invertible. Then:
      1. `0 ≤ vᵀ C_cond v ≤ vᵀ C_uu v` for every cortical direction `v` (residual variance is nonneg
         and bounded above by prior variance);
      2. For any two invertible symmetric PSD observation covariances `S₁ ⪯ S₂` (e.g. `R₁ ⪯ R₂`),
         `C_cond(S₁) ⪯ C_cond(S₂)` (lower sensor noise monotonically lowers conditional error). -/
theorem schur_conditional_cov_sandwich_and_noise_monotonicity
    {n_o n_u : ℕ}
    (C_oo R : Matrix (Fin n_o) (Fin n_o) ℝ)
    (C_uu : Matrix (Fin n_u) (Fin n_u) ℝ)
    (C_ou : Matrix (Fin n_o) (Fin n_u) ℝ)
    (S_oo_inv : Matrix (Fin n_o) (Fin n_o) ℝ)
    (hJointPSD : ∀ (a : Fin n_o → ℝ) (v : Fin n_u → ℝ),
      0 ≤ quadForm C_oo a + 2 * dotProduct a (C_ou.mulVec v) + quadForm C_uu v)
    (hCooSym : C_ooᵀ = C_oo) (hRPSD : IsMatPSD R)
    (hRinv : (C_oo + R) * S_oo_inv = 1) :
    (∀ v : Fin n_u → ℝ,
      0 ≤ quadForm (schurCondCov C_uu C_ou S_oo_inv) v ∧
      quadForm (schurCondCov C_uu C_ou S_oo_inv) v ≤ quadForm C_uu v) ∧
    (∀ (S2 S2_inv : Matrix (Fin n_o) (Fin n_o) ℝ),
      S2ᵀ = S2 → S2 * S2_inv = 1 →
      MatLe (C_oo + R) S2 →
      MatLe (schurCondCov C_uu C_ou S_oo_inv) (schurCondCov C_uu C_ou S2_inv)) := by
  have hS1Sym : (C_oo + R)ᵀ = C_oo + R := by
    rw [Matrix.transpose_add, hCooSym, hRPSD.1]
  have hS1PSD : IsMatPSD (C_oo + R) := by
    refine ⟨hS1Sym, fun a => ?_⟩
    rw [quadForm_add]
    have hSig := hJointPSD a 0
    have h0u : quadForm C_uu 0 = 0 := by simp [quadForm]
    rw [Matrix.mulVec_zero, dotProduct_zero, mul_zero, add_zero, h0u, add_zero] at hSig
    linarith [hRPSD.2 a]
  constructor
  · intro v
    set u : Fin n_o → ℝ := C_ou.mulVec v
    set a : Fin n_o → ℝ := -(S_oo_inv.mulVec u)
    have hQuadSchur : quadForm (schurCondCov C_uu C_ou S_oo_inv) v =
        quadForm C_uu v - quadForm S_oo_inv u := by
      unfold schurCondCov
      rw [quadForm_sub]
      congr 1
      unfold quadForm
      rw [Matrix.mul_assoc, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec,
        Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.transpose_transpose]
    have hUpper : quadForm (schurCondCov C_uu C_ou S_oo_inv) v ≤ quadForm C_uu v := by
      rw [hQuadSchur]
      linarith [quadForm_inv_nonneg hS1PSD hRinv u]
    have hLower : 0 ≤ quadForm (schurCondCov C_uu C_ou S_oo_inv) v := by
      have hJ := hJointPSD a v
      have hRa := hRPSD.2 a
      have hSum : 0 ≤ quadForm (C_oo + R) a + 2 * dotProduct a u + quadForm C_uu v := by
        rw [quadForm_add]
        linarith
      have hSa : (C_oo + R).mulVec a = -u := by
        change (C_oo + R).mulVec (-(S_oo_inv.mulVec u)) = -u
        rw [Matrix.mulVec_neg, Matrix.mulVec_mulVec, hRinv, Matrix.one_mulVec]
      have hQa : quadForm (C_oo + R) a = quadForm S_oo_inv u := by
        unfold quadForm
        rw [hSa]
        change dotProduct (-(S_oo_inv.mulVec u)) (-u) = dotProduct u (S_oo_inv.mulVec u)
        rw [neg_dotProduct, dotProduct_neg, neg_neg, dotProduct_comm]
      have hDot : dotProduct a u = -quadForm S_oo_inv u := by
        change dotProduct (-(S_oo_inv.mulVec u)) u = -dotProduct u (S_oo_inv.mulVec u)
        rw [neg_dotProduct, dotProduct_comm]
      rw [hQuadSchur]
      linarith
    exact ⟨hLower, hUpper⟩
  · intro S2 S2_inv h2Sym h2R hLe v
    set u : Fin n_o → ℝ := C_ou.mulVec v
    have hq1 : quadForm (schurCondCov C_uu C_ou S_oo_inv) v =
        quadForm C_uu v - quadForm S_oo_inv u := by
      unfold schurCondCov
      rw [quadForm_sub]
      congr 1
      unfold quadForm
      rw [Matrix.mul_assoc, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec,
        Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.transpose_transpose]
    have hq2 : quadForm (schurCondCov C_uu C_ou S2_inv) v =
        quadForm C_uu v - quadForm S2_inv u := by
      unfold schurCondCov
      rw [quadForm_sub]
      congr 1
      unfold quadForm
      rw [Matrix.mul_assoc, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec,
        Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.transpose_transpose]
    rw [hq1, hq2]
    linarith [inv_antitone_quadForm hS1PSD h2Sym hRinv h2R hLe u]

/-- **Edge 12c (Exact Blind-Spot Zero-Recoverable-Variance Identity & Span Exactness):**
    1. For ANY unobserved cortical direction `v ∈ ker(C_ou)` (`C_ou *ᵥ v = 0`), conditional residual
       variance equals prior variance identically (`vᵀ C_cond v = vᵀ C_uu v`, exact `0%` variance
       explained), AND the Wiener virtual-field estimate has exact zero projection onto `v` for
       every observation `y` (`(W* y) ⬝ᵥ v = 0`).
    2. Conversely, when `C_uu *ᵥ v = C_ouᵀ *ᵥ α` and `C_ou *ᵥ v = S_oo *ᵥ α` (noiseless observed
       span), conditional residual variance vanishes identically (`vᵀ C_cond v = 0`). -/
theorem wiener_blind_spot_zero_recoverable_variance_and_span_exactness
    {n_o n_u : ℕ}
    (C_uu : Matrix (Fin n_u) (Fin n_u) ℝ)
    (C_ou : Matrix (Fin n_o) (Fin n_u) ℝ)
    (S_oo S_oo_inv : Matrix (Fin n_o) (Fin n_o) ℝ)
    (hL : S_oo_inv * S_oo = 1) :
    (∀ v : Fin n_u → ℝ, C_ou.mulVec v = 0 →
      quadForm (schurCondCov C_uu C_ou S_oo_inv) v = quadForm C_uu v ∧
      ∀ y : Fin n_o → ℝ, dotProduct ((wienerGain C_ou S_oo_inv).mulVec y) v = 0) ∧
    (∀ (v : Fin n_u → ℝ) (α : Fin n_o → ℝ),
      C_uu.mulVec v = C_ouᵀ.mulVec α →
      C_ou.mulVec v = S_oo.mulVec α →
      quadForm (schurCondCov C_uu C_ou S_oo_inv) v = 0) := by
  constructor
  · intro v hv
    refine ⟨?_, ?_⟩
    · unfold schurCondCov
      rw [quadForm_sub]
      have h0 : quadForm (C_ouᵀ * S_oo_inv * C_ou) v = 0 := by
        unfold quadForm
        rw [Matrix.mul_assoc, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, hv,
          Matrix.mulVec_zero, Matrix.mulVec_zero, dotProduct_zero]
      linarith
    · intro y
      unfold wienerGain
      rw [dotProduct_comm, ← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec,
        ← Matrix.mulVec_transpose, Matrix.transpose_transpose, hv, zero_dotProduct]
  · intro v α h1 h2
    unfold schurCondCov
    rw [quadForm_sub]
    have hEq : (C_ouᵀ * S_oo_inv * C_ou).mulVec v = C_uu.mulVec v := by
      calc
        (C_ouᵀ * S_oo_inv * C_ou).mulVec v
            = C_ouᵀ.mulVec (S_oo_inv.mulVec (C_ou.mulVec v)) := by
              rw [Matrix.mul_assoc, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
        _ = C_ouᵀ.mulVec (S_oo_inv.mulVec (S_oo.mulVec α)) := by rw [h2]
        _ = C_ouᵀ.mulVec ((S_oo_inv * S_oo).mulVec α) := by
              rw [Matrix.mulVec_mulVec α S_oo_inv S_oo]
        _ = C_uu.mulVec v := by rw [hL, Matrix.one_mulVec, ← h1]
    unfold quadForm
    rw [hEq, sub_self]

end Edge12_WienerSchurBlindSpot

/-! ## Edge 13: Arbitrary-Basis Rank-r Manifold-Projection Denoising & Anatomical-Leak Crossover

Honest scope caveats:
  - Theorems 13a–13c assume isotropic non-cortical noise `σ² I_D` independent of cortical signal
    `C_S`. Colored/anisotropic EMG noise reduces to isotropic noise after rest whitening
    (`ZeroNNBCIFailureEdges.symmetric_whitening_log_spd_orthogonal_invariance`).
-/

section Edge13_ManifoldProjectionDenoising

/-- **Edge 13a (Arbitrary-Basis Rank-r Projector Noise Trace & Exact D/r SNR Gain):**
    For ANY orthonormal cortical manifold frame `U : Matrix (Fin D) (Fin r) ℝ` (`Uᵀ * U = 1`,
    arbitrary basis—not restricted to coordinate axes), its orthogonal projector `P_U := U * Uᵀ`
    satisfies `P_Uᵀ = P_U`, `P_U² = P_U`, `Tr(P_U) = r`, exact isotropic noise contraction
      `Tr(P_U (σ² I_D) P_Uᵀ) = r σ² = (r / D) · Tr(σ² I_D)`,
    and whenever the cortical signal lies inside `im(U)` (`P_U C_S P_Uᵀ = C_S`), exact **`D / r`
    trace-SNR gain**. -/
theorem orthonormal_manifold_projector_noise_trace_and_snr_gain
    {D r : ℕ} (hD : 0 < D) (hr : 0 < r)
    (U : Matrix (Fin D) (Fin r) ℝ) (hU : Uᵀ * U = 1)
    (σ2 : ℝ) (hσ : 0 < σ2) :
    let P : Matrix (Fin D) (Fin D) ℝ := U * Uᵀ
    Pᵀ = P ∧
    P * P = P ∧
    P.trace = (r : ℝ) ∧
    (P * (σ2 • (1 : Matrix (Fin D) (Fin D) ℝ)) * Pᵀ).trace = (r : ℝ) * σ2 ∧
    (P * (σ2 • (1 : Matrix (Fin D) (Fin D) ℝ)) * Pᵀ).trace =
      ((r : ℝ) / (D : ℝ)) * (σ2 • (1 : Matrix (Fin D) (Fin D) ℝ)).trace ∧
    (∀ C_S : Matrix (Fin D) (Fin D) ℝ, P * C_S * Pᵀ = C_S →
      (P * C_S * Pᵀ).trace / (P * (σ2 • (1 : Matrix (Fin D) (Fin D) ℝ)) * Pᵀ).trace =
        ((D : ℝ) / (r : ℝ)) * (C_S.trace / (σ2 • (1 : Matrix (Fin D) (Fin D) ℝ)).trace)) := by
  intro P
  have hPsym : Pᵀ = P := by
    change (U * Uᵀ)ᵀ = U * Uᵀ
    rw [Matrix.transpose_mul, Matrix.transpose_transpose]
  have hPid : P * P = P := by
    change (U * Uᵀ) * (U * Uᵀ) = U * Uᵀ
    calc
      (U * Uᵀ) * (U * Uᵀ) = U * (Uᵀ * U) * Uᵀ := by simp only [Matrix.mul_assoc]
      _ = U * (1 : Matrix (Fin r) (Fin r) ℝ) * Uᵀ := by rw [hU]
      _ = U * Uᵀ := by rw [Matrix.mul_one]
  have hPtr : P.trace = (r : ℝ) := by
    change (U * Uᵀ).trace = (r : ℝ)
    rw [Matrix.trace_mul_comm, hU, Matrix.trace_one, Fintype.card_fin]
  have hNoise : (P * (σ2 • (1 : Matrix (Fin D) (Fin D) ℝ)) * Pᵀ).trace = (r : ℝ) * σ2 := by
    rw [hPsym, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_one, hPid, Matrix.trace_smul, hPtr,
      smul_eq_mul, mul_comm]
  have hRawNoise : (σ2 • (1 : Matrix (Fin D) (Fin D) ℝ)).trace = (D : ℝ) * σ2 := by
    rw [Matrix.trace_smul, Matrix.trace_one, Fintype.card_fin, smul_eq_mul, mul_comm]
  have hDne : (D : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hD)
  have hrne : (r : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hr)
  have hσne : σ2 ≠ 0 := ne_of_gt hσ
  refine ⟨hPsym, hPid, hPtr, hNoise, ?_, ?_⟩
  · rw [hNoise, hRawNoise]
    field_simp [hDne]
  · intro C_S hIn
    rw [hIn, hNoise, hRawNoise]
    field_simp [hDne, hrne, hσne]

/-- **Edge 13b (Anatomical-Mismatch MSE Crossover for Rank-r Manifold Projection):**
    For any orthonormal frame `U` (`P := U * Uᵀ`), symmetric cortical signal covariance `C_S`, and
    independent isotropic sensor noise `σ² I_D`, proves the exact error-covariance decomposition of
    `E[‖P(S+N) - S‖²]` via Edge 12's `wienerErrorCov`:
      `wienerErrorCov C_S C_S (C_S + σ² I_D) P = (I - P) C_S (I - P)ᵀ + P (σ² I_D) Pᵀ`,
      `wienerErrorCov C_S C_S (C_S + σ² I_D) I = σ² I_D`,
    so `projMSE = ε_leak + r σ²` and `rawMSE = D σ²`, and manifold projection strictly reduces total
    MSE **if and only if** the anatomical leak `ε_leak := Tr((I - P) C_S (I - P)ᵀ)` satisfies
    `ε_leak < (D - r) σ²`. -/
theorem manifold_projection_anatomical_leak_mse_crossover
    {D r : ℕ}
    (U : Matrix (Fin D) (Fin r) ℝ) (hU : Uᵀ * U = 1)
    (C_S : Matrix (Fin D) (Fin D) ℝ) (hCS : C_Sᵀ = C_S) (σ2 : ℝ) :
    let P : Matrix (Fin D) (Fin D) ℝ := U * Uᵀ
    let Q : Matrix (Fin D) (Fin D) ℝ := (1 : Matrix (Fin D) (Fin D) ℝ) - P
    let ε_leak : ℝ := (Q * C_S * Qᵀ).trace
    let projErrCov := wienerErrorCov C_S C_S (C_S + σ2 • (1 : Matrix (Fin D) (Fin D) ℝ)) P
    let rawErrCov := wienerErrorCov C_S C_S (C_S + σ2 • (1 : Matrix (Fin D) (Fin D) ℝ)) 1
    projErrCov = Q * C_S * Qᵀ + P * (σ2 • (1 : Matrix (Fin D) (Fin D) ℝ)) * Pᵀ ∧
    rawErrCov = σ2 • (1 : Matrix (Fin D) (Fin D) ℝ) ∧
    projErrCov.trace = ε_leak + (r : ℝ) * σ2 ∧
    rawErrCov.trace = (D : ℝ) * σ2 ∧
    (projErrCov.trace < rawErrCov.trace ↔ ε_leak < ((D : ℝ) - (r : ℝ)) * σ2) := by
  intro P Q ε_leak projErrCov rawErrCov
  have hPsym : Pᵀ = P := by
    change (U * Uᵀ)ᵀ = U * Uᵀ
    rw [Matrix.transpose_mul, Matrix.transpose_transpose]
  have hPid : P * P = P := by
    change (U * Uᵀ) * (U * Uᵀ) = U * Uᵀ
    calc
      (U * Uᵀ) * (U * Uᵀ) = U * (Uᵀ * U) * Uᵀ := by simp only [Matrix.mul_assoc]
      _ = U * (1 : Matrix (Fin r) (Fin r) ℝ) * Uᵀ := by rw [hU]
      _ = U * Uᵀ := by rw [Matrix.mul_one]
  have hPtr : P.trace = (r : ℝ) := by
    change (U * Uᵀ).trace = (r : ℝ)
    rw [Matrix.trace_mul_comm, hU, Matrix.trace_one, Fintype.card_fin]
  have hProjCov : projErrCov = Q * C_S * Qᵀ + P * (σ2 • (1 : Matrix (Fin D) (Fin D) ℝ)) * Pᵀ := by
    change C_S - P * C_S - C_Sᵀ * Pᵀ + P * (C_S + σ2 • 1) * Pᵀ =
      (1 - P) * C_S * (1 - P)ᵀ + P * (σ2 • 1) * Pᵀ
    rw [hCS, hPsym, Matrix.transpose_sub, Matrix.transpose_one, hPsym,
      Matrix.mul_add, Matrix.add_mul, Matrix.sub_mul, Matrix.one_mul,
      Matrix.mul_sub, Matrix.mul_one, Matrix.sub_mul]
    abel
  have hRawCov : rawErrCov = σ2 • (1 : Matrix (Fin D) (Fin D) ℝ) := by
    change C_S - 1 * C_S - C_Sᵀ * 1ᵀ + 1 * (C_S + σ2 • 1) * 1ᵀ = σ2 • 1
    rw [hCS, Matrix.transpose_one, Matrix.one_mul, Matrix.mul_one, Matrix.one_mul, Matrix.mul_one]
    abel
  have hNoise : (P * (σ2 • (1 : Matrix (Fin D) (Fin D) ℝ)) * Pᵀ).trace = (r : ℝ) * σ2 := by
    rw [hPsym, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_one, hPid, Matrix.trace_smul, hPtr,
      smul_eq_mul, mul_comm]
  have hRawTr : rawErrCov.trace = (D : ℝ) * σ2 := by
    rw [hRawCov, Matrix.trace_smul, Matrix.trace_one, Fintype.card_fin, smul_eq_mul, mul_comm]
  have hProjTr : projErrCov.trace = ε_leak + (r : ℝ) * σ2 := by
    rw [hProjCov, Matrix.trace_add, hNoise]
  refine ⟨hProjCov, hRawCov, hProjTr, hRawTr, ?_⟩
  rw [hProjTr, hRawTr]
  constructor <;> intro h <;> linarith

/-- **Edge 13c (Wiener Subspace Shrinkage Strictly Beats Hard Rank-r Projection):**
    Within the rank-`r` manifold (`r ≥ 1`), for mode variances `λ k ≥ 0` and noise variance `σ² > 0`,
    replacing hard projection (`w_k = 1`, MSE `r σ²`) by optimal Wiener shrinkage
    `w_k = λ_k / (λ_k + σ²)` strictly lowers in-subspace MSE by the exact positive gap
      `∑ k, σ⁴ / (λ k + σ²) > 0`,
    and is globally optimal over ALL diagonal mode filters `w : Fin r → ℝ`. -/
theorem wiener_mode_shrinkage_strictly_beats_hard_subspace_projection
    {r : ℕ} (hr : 0 < r) (lam : Fin r → ℝ) (hlam : ∀ k, 0 ≤ lam k)
    (σ2 : ℝ) (hσ : 0 < σ2) :
    let modeMSE := fun (w : Fin r → ℝ) => ∑ k : Fin r, ((1 - w k) ^ 2 * lam k + (w k) ^ 2 * σ2)
    let wOpt := fun k : Fin r => lam k / (lam k + σ2)
    (modeMSE (fun _ => 1) - modeMSE wOpt = ∑ k : Fin r, σ2 ^ 2 / (lam k + σ2)) ∧
    modeMSE wOpt < modeMSE (fun _ => 1) ∧
    (∀ w : Fin r → ℝ, modeMSE wOpt ≤ modeMSE w) := by
  intro modeMSE wOpt
  have hDenPos : ∀ k : Fin r, 0 < lam k + σ2 := fun k => by linarith [hlam k]
  have hGap : modeMSE (fun _ => 1) - modeMSE wOpt = ∑ k : Fin r, σ2 ^ 2 / (lam k + σ2) := by
    dsimp only [modeMSE, wOpt]
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl (fun k _ => ?_)
    have hd : lam k + σ2 ≠ 0 := ne_of_gt (hDenPos k)
    field_simp [hd]
    ring
  have hStrict : modeMSE wOpt < modeMSE (fun _ => 1) := by
    have hPos : 0 < ∑ k : Fin r, σ2 ^ 2 / (lam k + σ2) := by
      refine Finset.sum_pos (fun k _ => div_pos (sq_pos_of_pos hσ) (hDenPos k)) ?_
      exact ⟨⟨0, hr⟩, Finset.mem_univ _⟩
    linarith
  have hOpt : ∀ w : Fin r → ℝ, modeMSE wOpt ≤ modeMSE w := by
    intro w
    dsimp only [modeMSE, wOpt]
    refine Finset.sum_le_sum (fun k _ => ?_)
    have hd : lam k + σ2 ≠ 0 := ne_of_gt (hDenPos k)
    have hId : ((1 - w k) ^ 2 * lam k + (w k) ^ 2 * σ2) -
        ((1 - lam k / (lam k + σ2)) ^ 2 * lam k + (lam k / (lam k + σ2)) ^ 2 * σ2) =
        (lam k + σ2) * (w k - lam k / (lam k + σ2)) ^ 2 := by
      field_simp [hd]
      ring
    have hnn : 0 ≤ (lam k + σ2) * (w k - lam k / (lam k + σ2)) ^ 2 :=
      mul_nonneg (le_of_lt (hDenPos k)) (sq_nonneg _)
    linarith
  exact ⟨hGap, hStrict, hOpt⟩

end Edge13_ManifoldProjectionDenoising

/-! ## Edge 14: Spatiotemporal Delay-Embedding / Observability Traveling-Wave Rank Lift

Honest scope caveats:
  - Theorems 14a–14c analyze noiseless linear dynamics `x_{t+1} = A x_t` observed by `m` linear
    sensors `C x_t`. In biological EEG, finite noise, nonstationarity, and finite wave coherence
    limit practical useful lag depth `L`, while Theorem 14b gives the exact algebraic obstruction
    for static/standing modes.
-/

section Edge14_DelayEmbeddingObservability

/-- `L`-lag spatiotemporal delay-embedding / observability linear map
    `(obsMap C A L x) (ℓ, i) = (C (A^ℓ x))_i`. -/
def obsMap {N m : ℕ}
    (C : Matrix (Fin m) (Fin N) ℝ)
    (A : Matrix (Fin N) (Fin N) ℝ)
    (L : ℕ) : (Fin N → ℝ) →ₗ[ℝ] (Fin L × Fin m → ℝ) where
  toFun x p := (C.mulVec ((A ^ p.1.val).mulVec x)) p.2
  map_add' x y := by
    ext p
    simp [Matrix.mulVec_add]
  map_smul' r x := by
    ext p
    simp [Matrix.mulVec_smul]

/-- **Edge 14a (Observability Rank Ceiling & Kalman Unobservable-Subspace Obstruction):**
    1. Instantaneous sensor readout has rank `≤ m`, while `L`-lag delay embedding has rank
       `≤ min (m * L) N`.
    2. **Kalman Unobservability Obstruction:** Any `A`-invariant subspace `V` contained in `ker C`
       remains strictly inside `ker(obsMap C A L)` for **EVERY** lag depth `L : ℕ` (time lags can
       never lift an `A`-invariant blind spot). -/
theorem delay_observability_rank_ceiling_and_kalman_unobservable_obstruction
    {N m : ℕ}
    (C : Matrix (Fin m) (Fin N) ℝ)
    (A : Matrix (Fin N) (Fin N) ℝ)
    (L : ℕ) :
    Module.finrank ℝ (LinearMap.range C.mulVecLin) ≤ m ∧
    Module.finrank ℝ (LinearMap.range (obsMap C A L)) ≤ min (m * L) N ∧
    (∀ V : Submodule ℝ (Fin N → ℝ),
      (∀ x ∈ V, A.mulVec x ∈ V) →
      (∀ x ∈ V, C.mulVec x = 0) →
      V ≤ LinearMap.ker (obsMap C A L)) := by
  have hInst : Module.finrank ℝ (LinearMap.range C.mulVecLin) ≤ m := by
    calc
      Module.finrank ℝ (LinearMap.range C.mulVecLin)
          ≤ Module.finrank ℝ (Fin m → ℝ) := Submodule.finrank_le _
      _ = m := by simp
  have hL1 : Module.finrank ℝ (LinearMap.range (obsMap C A L)) ≤ m * L := by
    calc
      Module.finrank ℝ (LinearMap.range (obsMap C A L))
          ≤ Module.finrank ℝ (Fin L × Fin m → ℝ) := Submodule.finrank_le _
      _ = L * m := by simp [Fintype.card_prod]
      _ = m * L := Nat.mul_comm L m
  have hL2 : Module.finrank ℝ (LinearMap.range (obsMap C A L)) ≤ N := by
    calc
      Module.finrank ℝ (LinearMap.range (obsMap C A L))
          ≤ Module.finrank ℝ (Fin N → ℝ) := LinearMap.finrank_range_le (obsMap C A L)
      _ = N := by simp
  refine ⟨hInst, le_min hL1 hL2, ?_⟩
  intro V hInv hKer x hx
  rw [LinearMap.mem_ker]
  ext ⟨ℓ, i⟩
  have hPow : ∀ k : ℕ, (A ^ k).mulVec x ∈ V := by
    intro k
    induction k with
    | zero => simpa using hx
    | succ k ih =>
      rw [pow_succ', ← Matrix.mulVec_mulVec]
      exact hInv _ ih
  have hZero : C.mulVec ((A ^ ℓ.val).mulVec x) = 0 := hKer _ (hPow ℓ.val)
  change (C.mulVec ((A ^ ℓ.val).mulVec x)) i = 0
  rw [hZero]
  rfl

/-- **Edge 14b (Static / Scalar-Commuting & Standing-Node Zero-Lag-Lift Obstruction):**
    1. If cortical dynamics are static or scalar-commuting (`A = c • I`, covering `A = I`), then
       for EVERY lag depth `L ≥ 1`, `ker(obsMap C A L) = ker C` and
       `finrank(range(obsMap C A L)) = finrank(range C) ≤ m` — stacking arbitrarily many time lags
       yields **EXACT ZERO** rank lift!
    2. **Standing-Wave Node & Frequency-Degeneracy Aliasing:** Any eigenvector `A v = μ v` with
       `C v = 0` stays in `ker(obsMap C A L)` for all `L`; any two eigenvectors `v₁, v₂` sharing the
       same eigenvalue `μ` with `C v₁ = C v₂` satisfy `v₁ - v₂ ∈ ker(obsMap C A L)` for all `L`. -/
theorem static_and_degenerate_mode_zero_lag_lift_obstruction
    {N m : ℕ}
    (C : Matrix (Fin m) (Fin N) ℝ) :
    (∀ (c : ℝ) (L : ℕ), 0 < L →
      LinearMap.ker (obsMap C (c • (1 : Matrix (Fin N) (Fin N) ℝ)) L) =
        LinearMap.ker C.mulVecLin ∧
      Module.finrank ℝ (LinearMap.range (obsMap C (c • (1 : Matrix (Fin N) (Fin N) ℝ)) L)) =
        Module.finrank ℝ (LinearMap.range C.mulVecLin)) ∧
    (∀ (A : Matrix (Fin N) (Fin N) ℝ) (L : ℕ) (μ : ℝ) (v : Fin N → ℝ),
      A.mulVec v = μ • v → C.mulVec v = 0 → v ∈ LinearMap.ker (obsMap C A L)) ∧
    (∀ (A : Matrix (Fin N) (Fin N) ℝ) (L : ℕ) (μ : ℝ) (v1 v2 : Fin N → ℝ),
      A.mulVec v1 = μ • v1 → A.mulVec v2 = μ • v2 → C.mulVec v1 = C.mulVec v2 →
      v1 - v2 ∈ LinearMap.ker (obsMap C A L)) := by
  have hEigPow : ∀ (A : Matrix (Fin N) (Fin N) ℝ) (μ : ℝ) (v : Fin N → ℝ),
      A.mulVec v = μ • v → ∀ k : ℕ, (A ^ k).mulVec v = (μ ^ k) • v := by
    intro A μ v hv k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [pow_succ', ← Matrix.mulVec_mulVec, ih, Matrix.mulVec_smul, hv, smul_smul, pow_succ',
        mul_comm]
  refine ⟨?_, ?_, ?_⟩
  · intro c L hL
    have hKerEq : LinearMap.ker (obsMap C (c • (1 : Matrix (Fin N) (Fin N) ℝ)) L) =
        LinearMap.ker C.mulVecLin := by
      ext x
      simp only [LinearMap.mem_ker]
      constructor
      · intro h
        have h0 : (obsMap C (c • (1 : Matrix (Fin N) (Fin N) ℝ)) L x) = 0 := h
        ext i
        have hi := congrFun h0 (⟨0, hL⟩, i)
        simpa [obsMap] using hi
      · intro h
        ext ⟨ℓ, i⟩
        have hPow : ((c • (1 : Matrix (Fin N) (Fin N) ℝ)) ^ ℓ.val).mulVec x = (c ^ ℓ.val) • x := by
          rw [smul_pow, one_pow, Matrix.smul_mulVec, Matrix.one_mulVec]
        change (C.mulVec (((c • (1 : Matrix (Fin N) (Fin N) ℝ)) ^ ℓ.val).mulVec x)) i = 0
        rw [hPow, Matrix.mulVec_smul]
        have hx : C.mulVec x = 0 := h
        rw [hx]
        simp
    have hRankEq :
        Module.finrank ℝ (LinearMap.range (obsMap C (c • (1 : Matrix (Fin N) (Fin N) ℝ)) L)) =
        Module.finrank ℝ (LinearMap.range C.mulVecLin) := by
      have h1 := LinearMap.finrank_range_add_finrank_ker
        (obsMap C (c • (1 : Matrix (Fin N) (Fin N) ℝ)) L)
      have h2 := LinearMap.finrank_range_add_finrank_ker C.mulVecLin
      rw [hKerEq] at h1
      omega
    exact ⟨hKerEq, hRankEq⟩
  · intro A L μ v hv hCv
    rw [LinearMap.mem_ker]
    ext ⟨ℓ, i⟩
    change (C.mulVec ((A ^ ℓ.val).mulVec v)) i = 0
    rw [hEigPow A μ v hv ℓ.val, Matrix.mulVec_smul, hCv]
    simp
  · intro A L μ v1 v2 hv1 hv2 hCeq
    rw [LinearMap.mem_ker]
    ext ⟨ℓ, i⟩
    change (C.mulVec ((A ^ ℓ.val).mulVec (v1 - v2))) i = 0
    rw [Matrix.mulVec_sub, hEigPow A μ v1 hv1 ℓ.val, hEigPow A μ v2 hv2 ℓ.val,
      Matrix.mulVec_sub, Matrix.mulVec_smul, Matrix.mulVec_smul, hCeq, sub_self]
    rfl

/-- Discrete ring cyclic traveling-wave shift operator on `Fin N`:
    `(ringShift N *ᵥ x) i = x ((i + 1) mod N)`. -/
def ringShift (N : ℕ) : Matrix (Fin N) (Fin N) ℝ :=
  Matrix.of (fun i j => if j.val = (i.val + 1) % N then (1 : ℝ) else 0)

/-- Equispaced `m`-sensor readout on a ring of `m * K` cortical sites:
    sensor `s` reads cortical site `s * K`. -/
def equispacedReadout (m K : ℕ) : Matrix (Fin m) (Fin (m * K)) ℝ :=
  Matrix.of (fun s j => if j.val = s.val * K then (1 : ℝ) else 0)

lemma ringShift_mulVec {N : ℕ} (hN : 0 < N) (x : Fin N → ℝ) (i : Fin N) :
    ((ringShift N).mulVec x) i = x ⟨(i.val + 1) % N, Nat.mod_lt _ hN⟩ := by
  unfold ringShift Matrix.mulVec dotProduct
  simp only [Matrix.of_apply]
  rw [Finset.sum_eq_single ⟨(i.val + 1) % N, Nat.mod_lt _ hN⟩]
  · simp
  · intro b _ hne
    have hnv : b.val ≠ (i.val + 1) % N := fun h => hne (Fin.ext h)
    simp [hnv]
  · intro h
    exact absurd (Finset.mem_univ _) h

lemma ringShift_pow_mulVec {N : ℕ} (hN : 0 < N) (x : Fin N → ℝ) (k : ℕ) (i : Fin N) :
    (((ringShift N) ^ k).mulVec x) i = x ⟨(i.val + k) % N, Nat.mod_lt _ hN⟩ := by
  induction k generalizing i with
  | zero =>
    have hi : i.val % N = i.val := Nat.mod_eq_of_lt i.isLt
    simp [hi]
  | succ k ih =>
    rw [pow_succ', ← Matrix.mulVec_mulVec, ringShift_mulVec hN]
    rw [ih ⟨(i.val + 1) % N, Nat.mod_lt _ hN⟩]
    congr 1
    ext
    dsimp only
    rw [Nat.mod_add_mod]
    congr 1
    omega

/-- **Edge 14c (Constructive Traveling-Wave Delay-Embedding Full-Rank Lift):**
    On a cortical ring of `N = m * K` sites (`m ≥ 1`, `K ≥ 1`, e.g., `m = 4` Muse electrodes and
    `K = 16 -> N = 64` virtual sites) governed by a traveling-wave shift `A = ringShift (m * K)` and
    observed ONLY at `m` equispaced sensors `C = equispacedReadout m K`:
      1. Instantaneous sensor readout has rank exactly `m` (blind to `m * (K - 1)` cortical sites);
      2. At lag depth `L = K`, the delay-embedding observability map `obsMap C A K` has **trivial
         kernel (`ker = ⊥`) and EXACT FULL RANK `m * K`** — breaking the static `m`-channel ceiling
         strictly via traveling-wave propagation! -/
theorem traveling_wave_ring_delay_embedding_full_rank_lift
    {m K : ℕ} (hm : 0 < m) (hK : 0 < K) :
    let N := m * K
    let A := ringShift N
    let C := equispacedReadout m K
    Module.finrank ℝ (LinearMap.range C.mulVecLin) = m ∧
    LinearMap.ker (obsMap C A K) = ⊥ ∧
    Module.finrank ℝ (LinearMap.range (obsMap C A K)) = m * K := by
  intro N A C
  have hN : 0 < N := Nat.mul_pos hm hK
  have hCeval : ∀ (x : Fin N → ℝ) (s : Fin m),
      (C.mulVec x) s = x ⟨s.val * K, by
        calc
          s.val * K < m * K := Nat.mul_lt_mul_of_pos_right s.isLt hK⟩ := by
    intro x s
    unfold C equispacedReadout Matrix.mulVec dotProduct
    simp only [Matrix.of_apply]
    have hlt : s.val * K < N := Nat.mul_lt_mul_of_pos_right s.isLt hK
    rw [Finset.sum_eq_single ⟨s.val * K, hlt⟩]
    · simp
    · intro b _ hne
      have hnv : b.val ≠ s.val * K := fun h => hne (Fin.ext h)
      simp [hnv]
    · intro h
      exact absurd (Finset.mem_univ _) h
  have hSurjC : Function.Surjective C.mulVecLin := by
    intro y
    refine ⟨fun j => if j.val % K = 0 then y ⟨j.val / K, Nat.div_lt_of_lt_mul
      (Nat.lt_of_lt_of_eq j.isLt (Nat.mul_comm m K))⟩ else 0, ?_⟩
    ext s
    change (C.mulVec _) s = y s
    rw [hCeval]
    have hmod : (s.val * K) % K = 0 := Nat.mul_mod_left s.val K
    have hdiv : (s.val * K) / K = s.val := Nat.mul_div_cancel s.val hK
    simp [hmod, hdiv]
  have hRankC : Module.finrank ℝ (LinearMap.range C.mulVecLin) = m := by
    rw [LinearMap.range_eq_top.mpr hSurjC, finrank_top]
    simp
  have hKerBot : LinearMap.ker (obsMap C A K) = ⊥ := by
    rw [Submodule.eq_bot_iff]
    intro x hx
    rw [LinearMap.mem_ker] at hx
    ext j
    set s_val : ℕ := j.val / K
    set l_val : ℕ := j.val % K
    have hs_lt : s_val < m := Nat.div_lt_of_lt_mul (Nat.lt_of_lt_of_eq j.isLt (Nat.mul_comm m K))
    have hl_lt : l_val < K := Nat.mod_lt j.val hK
    have h0 := congrFun hx (⟨l_val, hl_lt⟩, ⟨s_val, hs_lt⟩)
    change (C.mulVec ((A ^ l_val).mulVec x)) ⟨s_val, hs_lt⟩ = 0 at h0
    rw [hCeval, ringShift_pow_mulVec hN] at h0
    have hIdx : (s_val * K + l_val) % N = j.val := by
      have hdivmod : s_val * K + l_val = j.val := by
        have hdm := Nat.div_add_mod j.val K
        rw [Nat.mul_comm] at hdm
        exact hdm
      rw [hdivmod]
      exact Nat.mod_eq_of_lt j.isLt
    have hFin : (⟨(s_val * K + l_val) % N, Nat.mod_lt _ hN⟩ : Fin N) = j := Fin.ext hIdx
    rw [hFin] at h0
    exact h0
  have hRankObs : Module.finrank ℝ (LinearMap.range (obsMap C A K)) = m * K := by
    have hRN := LinearMap.finrank_range_add_finrank_ker (obsMap C A K)
    rw [hKerBot, finrank_bot, add_zero] at hRN
    simp at hRN
    exact hRN
  exact ⟨hRankC, hKerBot, hRankObs⟩

end Edge14_DelayEmbeddingObservability

/-! ## Edge 15: Graph-Laplacian Harmonic Interpolation Maximum Principle vs. Extrapolation Blowup

Honest scope caveats:
  - Theorem 15a proves the discrete maximum principle for nonnegative-weight graph harmonic
    interpolation (within-hull interpolation). Theorems 15b–15c characterize band-limited linear
    inversion noise amplification `1 / σ_min(Φ_obs)` and the exact ridge uniform cap `1/(2√λ)`.
-/

section Edge15_HarmonicInterpolationVsExtrapolation

/-- Reachability from node `u` to boundary set `O` along positive-weight edges in `d` steps. -/
inductive PosPathTo {N : ℕ} (w : Fin N → Fin N → ℝ) (O : Finset (Fin N)) : ℕ → Fin N → Prop
  | base {u : Fin N} (hu : u ∈ O) : PosPathTo w O 0 u
  | step {d : ℕ} {u v : Fin N} (hw : 0 < w u v) (hrest : PosPathTo w O d v) :
      PosPathTo w O (d + 1) u

/-- **Edge 15a (Discrete Graph-Laplacian Harmonic Interpolation Maximum Principle):**
    On a finite weighted sensor graph (`w i j ≥ 0`) with observed sensor boundary `O` (where every
    unobserved interior site `u ∉ O` is reachable from `O` via a positive-weight path), ANY
    discrete harmonic interpolant (`∀ u ∉ O, ∑ j, w u j * (f u - f j) = 0`) attains its global
    maximum and minimum on the observed boundary `O`:
      `∀ u, (∃ o₁ ∈ O, f o₁ ≤ f u) ∧ (∃ o₂ ∈ O, f u ≤ f o₂)`,
    so `|f u| ≤ max_{o ∈ O} |f o|` (within-hull `ℓ_∞` noise gain `≤ 1`!). -/
theorem discrete_harmonic_interpolation_maximum_principle
    {N : ℕ} (hN : 0 < N)
    (w : Fin N → Fin N → ℝ) (hw : ∀ i j, 0 ≤ w i j)
    (O : Finset (Fin N))
    (hReach : ∀ u : Fin N, ∃ d : ℕ, PosPathTo w O d u)
    (f : Fin N → ℝ)
    (hHarm : ∀ u : Fin N, u ∉ O → ∑ j : Fin N, w u j * (f u - f j) = 0) :
    (∀ u : Fin N, (∃ o1 ∈ O, f o1 ≤ f u) ∧ (∃ o2 ∈ O, f u ≤ f o2)) ∧
    (∀ u : Fin N, ∃ o ∈ O, |f u| ≤ |f o|) := by
  have hUnivNe : (Finset.univ : Finset (Fin N)).Nonempty := ⟨⟨0, hN⟩, Finset.mem_univ _⟩
  -- Helper: global max is attained on O.
  have hMaxOnO : ∀ g : Fin N → ℝ,
      (∀ u : Fin N, u ∉ O → ∑ j : Fin N, w u j * (g u - g j) = 0) →
      ∃ o ∈ O, ∀ u : Fin N, g u ≤ g o := by
    intro g hg
    obtain ⟨u_max, _, hMax⟩ := Finset.exists_max_image Finset.univ g hUnivNe
    have hMaxAll : ∀ j : Fin N, g j ≤ g u_max := fun j => hMax j (Finset.mem_univ j)
    have hProp : ∀ d : ℕ, ∀ u : Fin N, PosPathTo w O d u → g u = g u_max →
        ∃ o ∈ O, g o = g u_max := by
      intro d
      induction d with
      | zero =>
        intro u hp hgu
        cases hp with
        | base hu => exact ⟨u, hu, hgu⟩
      | succ d ih =>
        intro u hp hgu
        cases hp with
        | step hwuv hrest =>
          rename_i v
          by_cases huO : u ∈ O
          · exact ⟨u, huO, hgu⟩
          · have hsum := hg u huO
            have hterm_nn : ∀ j ∈ (Finset.univ : Finset (Fin N)),
                0 ≤ w u j * (g u - g j) := fun j _ =>
              mul_nonneg (hw u j) (sub_nonneg.mpr (by rw [hgu]; exact hMaxAll j))
            have hv0 : w u v * (g u - g v) = 0 := by
              have hle := Finset.single_le_sum hterm_nn (Finset.mem_univ v)
              linarith [hterm_nn v (Finset.mem_univ v)]
            have hgv : g v = g u_max := by
              have hsub0 : g u - g v = 0 := (mul_eq_zero.mp hv0).resolve_left (ne_of_gt hwuv)
              linarith
            exact ih v hrest hgv
    obtain ⟨d, hd⟩ := hReach u_max
    obtain ⟨o, hoO, hgo⟩ := hProp d u_max hd rfl
    exact ⟨o, hoO, fun u => by rw [hgo]; exact hMaxAll u⟩
  obtain ⟨o_hi, ho_hi_O, hHi⟩ := hMaxOnO f hHarm
  have hNegHarm : ∀ u : Fin N, u ∉ O → ∑ j : Fin N, w u j * ((-f u) - (-f j)) = 0 := by
    intro u hu
    have h := hHarm u hu
    have hrew : (∑ j : Fin N, w u j * ((-f u) - (-f j))) =
        -(∑ j : Fin N, w u j * (f u - f j)) := by
      rw [← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl (fun j _ => by ring)
    rw [hrew, h, neg_zero]
  obtain ⟨o_lo, ho_lo_O, hLo⟩ := hMaxOnO (fun u => -f u) hNegHarm
  have hBounds : ∀ u : Fin N, (∃ o1 ∈ O, f o1 ≤ f u) ∧ (∃ o2 ∈ O, f u ≤ f o2) := by
    intro u
    exact ⟨⟨o_lo, ho_lo_O, by linarith [hLo u]⟩, ⟨o_hi, ho_hi_O, hHi u⟩⟩
  refine ⟨hBounds, ?_⟩
  intro u
  rcases le_total 0 (f u) with hfu | hfu
  · refine ⟨o_hi, ho_hi_O, ?_⟩
    rw [abs_of_nonneg hfu]
    exact le_trans (hHi u) (le_abs_self (f o_hi))
  · refine ⟨o_lo, ho_lo_O, ?_⟩
    rw [abs_of_nonpos hfu]
    have hle : -f u ≤ -f o_lo := hLo u
    exact le_trans hle (neg_le_abs (f o_lo))

/-- **Edge 15b (Band-Limited Extrapolation `1 / σ_min` Noise Blowup & Exact Ridge Cap `1 / (2√λ)`):**
    For an orthonormal `K`-mode cortical basis `Φ : Matrix (Fin N) (Fin K) ℝ` (`Φᵀ * Φ = 1`)
    observed on `m` sensors via `Φ_obs : Matrix (Fin m) (Fin K) ℝ`:
      1. If `m < K`, then `∃ c ≠ 0, Φ_obs *ᵥ c = 0` (underdetermined aliasing).
      2. If unit mode `c` (`vecNormSq c = 1`) has restricted sensor norm `σ_min > 0`
         (`vecNormSq (Φ_obs *ᵥ c) = σ_min²`), then **EVERY** exact band-limited reconstructor `R`
         (`R * Φ_obs = Φ`) amplifies sensor noise `η := Φ_obs *ᵥ c` by exact factor `1 / σ_min`:
           `vecNormSq (R *ᵥ η) = (1 / σ_min²) * vecNormSq η`.
      3. **Ridge Uniform Gain Cap:** For every singular value `σ ≥ 0` and ridge `λ > 0`,
           `σ / (σ² + λ) ≤ 1 / (2 √λ)` (with exact equality at `σ = √λ`). -/
theorem bandlimited_extrapolation_sigma_min_blowup_and_ridge_cap
    {N m K : ℕ}
    (Φ : Matrix (Fin N) (Fin K) ℝ) (hΦ : Φᵀ * Φ = 1)
    (Φ_obs : Matrix (Fin m) (Fin K) ℝ) :
    (m < K → ∃ c : Fin K → ℝ, c ≠ 0 ∧ Φ_obs.mulVec c = 0) ∧
    (∀ (R : Matrix (Fin N) (Fin m) ℝ) (c : Fin K → ℝ) (σ_min : ℝ),
      R * Φ_obs = Φ →
      vecNormSq c = 1 →
      0 < σ_min →
      vecNormSq (Φ_obs.mulVec c) = σ_min ^ 2 →
      vecNormSq (R.mulVec (Φ_obs.mulVec c)) = (1 / σ_min ^ 2) * vecNormSq (Φ_obs.mulVec c)) ∧
    (∀ (σ lam : ℝ), 0 ≤ σ → 0 < lam →
      σ / (σ ^ 2 + lam) ≤ 1 / (2 * Real.sqrt lam) ∧
      Real.sqrt lam / ((Real.sqrt lam) ^ 2 + lam) = 1 / (2 * Real.sqrt lam)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro hmK
    have hRN := LinearMap.finrank_range_add_finrank_ker Φ_obs.mulVecLin
    have hRng : Module.finrank ℝ (LinearMap.range Φ_obs.mulVecLin) ≤ m := by
      calc
        Module.finrank ℝ (LinearMap.range Φ_obs.mulVecLin)
            ≤ Module.finrank ℝ (Fin m → ℝ) := Submodule.finrank_le _
        _ = m := by simp
    have hDom : Module.finrank ℝ (Fin K → ℝ) = K := by simp
    have hKerPos : 0 < Module.finrank ℝ (LinearMap.ker Φ_obs.mulVecLin) := by omega
    have hKerNe : LinearMap.ker Φ_obs.mulVecLin ≠ ⊥ := by
      intro hbot
      rw [hbot, finrank_bot] at hKerPos
      exact Nat.lt_irrefl 0 hKerPos
    obtain ⟨c, hcMem, hcNe⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hKerNe
    exact ⟨c, hcNe, LinearMap.mem_ker.mp hcMem⟩
  · intro R c σ_min hR hc hσ hObsSq
    have hRec : R.mulVec (Φ_obs.mulVec c) = Φ.mulVec c := by
      rw [Matrix.mulVec_mulVec, hR]
    have hΦNorm : vecNormSq (Φ.mulVec c) = vecNormSq c := by
      unfold vecNormSq
      rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.mulVec_mulVec, hΦ,
        Matrix.one_mulVec]
    rw [hRec, hΦNorm, hc, hObsSq]
    have hσne : σ_min ≠ 0 := ne_of_gt hσ
    field_simp [hσne]
  · intro σ lam _ hlam
    have hSqrtPos : 0 < Real.sqrt lam := Real.sqrt_pos.mpr hlam
    have hDenPos : 0 < σ ^ 2 + lam := by nlinarith [sq_nonneg σ]
    have hSq : (σ - Real.sqrt lam) ^ 2 ≥ 0 := sq_nonneg _
    have hrl : (Real.sqrt lam) ^ 2 = lam := Real.sq_sqrt (le_of_lt hlam)
    have hAMGM : 2 * Real.sqrt lam * σ ≤ σ ^ 2 + lam := by nlinarith
    refine ⟨?_, ?_⟩
    · rw [div_le_div_iff₀ hDenPos (by linarith)]
      linarith
    · rw [hrl]
      have hSne : Real.sqrt lam ≠ 0 := ne_of_gt hSqrtPos
      have hlamne : lam ≠ 0 := ne_of_gt hlam
      field_simp [hSne, hlamne]
      linarith [hrl]

/-- **Edge 15c (Concrete Perimeter-Arc Extrapolation Blowup Witness):**
    Explicit 2-mode orthonormal cortical basis `Φ : Matrix (Fin 4) (Fin 2) ℝ` where `Φ_obs` is
    explicitly the top-2-row restriction of `Φ` onto perimeter headband sensors `{0, 1}`: Mode 0
    lives on `{0, 1}` while Mode 1 has weak perimeter bleed `ε ∈ (0, 1)` and concentrates
    `√(1 - ε²)` on unobserved crown sites `{2, 3}`. Proves `Φᵀ Φ = 1`, `Φ_obs` equals the top 2
    rows of `Φ`, exact linear reconstructor `R` exists (`R Φ_obs = Φ`), yet unit-norm noise on the
    weak mode amplifies squared norm by exact factor **`1 / ε² > 1`** (diverging as `ε → 0`,
    strictly violating the harmonic maximum-principle bound `1`!). -/
theorem perimeter_arc_extrapolation_amplification_witness
    (ε : ℝ) (hε0 : 0 < ε) (hε1 : ε < 1) :
    ∃ (Φ : Matrix (Fin 4) (Fin 2) ℝ) (Φ_obs : Matrix (Fin 2) (Fin 2) ℝ)
      (R : Matrix (Fin 4) (Fin 2) ℝ) (η : Fin 2 → ℝ),
      Φᵀ * Φ = 1 ∧
      (∀ (i j : Fin 2), Φ_obs i j = Φ ⟨i.val, by omega⟩ j) ∧
      R * Φ_obs = Φ ∧
      vecNormSq η = ε ^ 2 ∧
      vecNormSq (R.mulVec η) = 1 ∧
      vecNormSq η < vecNormSq (R.mulVec η) := by
  set β : ℝ := Real.sqrt (1 - ε ^ 2)
  have h1m : 0 < 1 - ε ^ 2 := by nlinarith
  have hβsq : β ^ 2 = 1 - ε ^ 2 := Real.sq_sqrt (le_of_lt h1m)
  let Φ : Matrix (Fin 4) (Fin 2) ℝ :=
    !![1, 0;
       0, ε;
       0, β;
       0, 0]
  let Φ_obs : Matrix (Fin 2) (Fin 2) ℝ :=
    !![1, 0;
       0, ε]
  let R : Matrix (Fin 4) (Fin 2) ℝ :=
    !![1, 0;
       0, 1;
       0, β / ε;
       0, 0]
  let η : Fin 2 → ℝ := ![0, ε]
  have hεne : ε ≠ 0 := ne_of_gt hε0
  have hEtaSq : vecNormSq η = ε ^ 2 := by
    simp [vecNormSq, η, dotProduct, Fin.sum_univ_two, sq]
  have hRηSq : vecNormSq (R.mulVec η) = 1 := by
    have hRη : R.mulVec η = ![0, ε, β, 0] := by
      ext i
      fin_cases i <;>
        (simp [R, η, Matrix.mulVec, dotProduct, Fin.sum_univ_two]; try field_simp [hεne])
    rw [hRη]
    simp [vecNormSq, dotProduct, Fin.sum_univ_four]
    nlinarith [hβsq]
  refine ⟨Φ, Φ_obs, R, η, ?_, ?_, ?_, hEtaSq, hRηSq, ?_⟩
  · ext i j
    fin_cases i <;> fin_cases j <;>
      (simp [Φ, Matrix.mul_apply, Fin.sum_univ_four]; try linarith [hβsq])
  · intro i j
    fin_cases i <;> fin_cases j <;> simp [Φ, Φ_obs]
  · ext i j
    fin_cases i <;> fin_cases j <;>
      (simp [Φ, Φ_obs, R, Matrix.mul_apply, Fin.sum_univ_two]; try field_simp [hεne])
  · rw [hEtaSq, hRηSq]
    nlinarith

end Edge15_HarmonicInterpolationVsExtrapolation

/-! ## Edge 16: Universal Data Processing (Zero-Info-Creation) & Cross-Human Prior Advantage

Honest scope caveats:
  - Theorems 16a–16b prove that deterministic virtual-electrode lifting `f(X_obs)` cannot increase
    Bayes accuracy, TV, KL, or linear-Gaussian Fisher information beyond optimal processing of
    `X_obs` itself. Theorem 16c simultaneously proves the exact finite-sample mechanism by which a
    cross-human generalized manifold prior strictly beats within-subject finite-sample estimation.
-/

section Edge16_DataProcessingAndCrossHumanPrior

/-- Pushforward mass `(f_* p)(y) = ∑_{x : f x = y} p(x)` on finite spaces. -/
def pushforward {Ω Ω' : Type*} [Fintype Ω] [DecidableEq Ω']
    (f : Ω → Ω') (p : Ω → ℝ) (y : Ω') : ℝ :=
  ∑ x ∈ Finset.univ.filter (fun x => f x = y), p x

/-- Finite-space `L¹` total variation `∑ x, |p x - q x|` (equals `2 * TV_prob`). -/
def finiteTV {Ω : Type*} [Fintype Ω] (p q : Ω → ℝ) : ℝ :=
  ∑ x : Ω, |p x - q x|

/-- Finite-space KL divergence `∑ x, p x * log (p x / q x)`. -/
noncomputable def finiteKL {Ω : Type*} [Fintype Ω] (p q : Ω → ℝ) : ℝ :=
  ∑ x : Ω, p x * Real.log (p x / q x)

/-- Helper: finite log-sum inequality `(∑ p_i) log ((∑ p_i)/(∑ q_i)) ≤ ∑ p_i log (p_i / q_i)`. -/
lemma finite_log_sum_ineq {Ω : Type*} (s : Finset Ω) (p q : Ω → ℝ)
    (hp : ∀ x ∈ s, 0 < p x) (hq : ∀ x ∈ s, 0 < q x) :
    (∑ x ∈ s, p x) * Real.log ((∑ x ∈ s, p x) / (∑ x ∈ s, q x)) ≤
      ∑ x ∈ s, p x * Real.log (p x / q x) := by
  by_cases hs : s.Nonempty
  · set P : ℝ := ∑ x ∈ s, p x
    set Q : ℝ := ∑ x ∈ s, q x
    have hP : 0 < P := Finset.sum_pos hp hs
    have hQ : 0 < Q := Finset.sum_pos hq hs
    have hTerm : ∀ x ∈ s,
        p x * Real.log (P / Q) - p x * Real.log (p x / q x) ≤ (P / Q) * q x - p x := by
      intro x hx
      have hpx : 0 < p x := hp x hx
      have hqx : 0 < q x := hq x hx
      have hratio_pos : 0 < (P * q x) / (Q * p x) :=
        div_pos (mul_pos hP hqx) (mul_pos hQ hpx)
      have hlog := Real.log_le_sub_one_of_pos hratio_pos
      have hlog_eq : Real.log ((P * q x) / (Q * p x)) =
          Real.log (P / Q) - Real.log (p x / q x) := by
        rw [← Real.log_div (ne_of_gt (div_pos hP hQ)) (ne_of_gt (div_pos hpx hqx))]
        congr 1
        field_simp [ne_of_gt hP, ne_of_gt hQ, ne_of_gt hpx, ne_of_gt hqx]
      rw [hlog_eq] at hlog
      have hmul := mul_le_mul_of_nonneg_left hlog (le_of_lt hpx)
      have hrhs : p x * ((P * q x) / (Q * p x) - 1) = (P / Q) * q x - p x := by
        field_simp [ne_of_gt hQ, ne_of_gt hpx]
      linarith
    have hSumLe := Finset.sum_le_sum hTerm
    have hLhs : (∑ x ∈ s, (p x * Real.log (P / Q) - p x * Real.log (p x / q x))) =
        P * Real.log (P / Q) - ∑ x ∈ s, p x * Real.log (p x / q x) := by
      rw [Finset.sum_sub_distrib, ← Finset.sum_mul]
    have hRhs : (∑ x ∈ s, ((P / Q) * q x - p x)) = 0 := by
      rw [Finset.sum_sub_distrib, ← Finset.mul_sum]
      change (P / Q) * Q - P = 0
      field_simp [ne_of_gt hQ]
      ring
    linarith
  · rw [Finset.not_nonempty_iff_eq_empty.mp hs]
    simp

/-- **Edge 16a (Universal Decision-Theoretic Bayes-Risk, Finite TV & Finite KL Data Processing):**
    For ANY deterministic virtual-electrode lifting map `f : X → Y`:
      1. **Bayes-Risk DPI:** Any optimal direct decoder `h_opt : X → A` achieves risk `≤` EVERY
         post-processed decoder `g ∘ f : X → A`.
      2. **Total-Variation DPI:** `TV(f_* p, f_* q) ≤ TV(p, q)`.
      3. **KL Divergence DPI:** For positive probability distributions `p, q`,
         `KL(f_* p || f_* q) ≤ KL(p || q)` (virtual lifting creates exact zero new information!). -/
theorem bayes_risk_and_finite_tv_kl_data_processing_inequality
    {X Y A : Type*} (f : X → Y) (Risk : (X → A) → ℝ) :
    (∀ h_opt : X → A, (∀ h : X → A, Risk h_opt ≤ Risk h) →
      ∀ g : Y → A, Risk h_opt ≤ Risk (g ∘ f)) ∧
    (∀ {Ω Ω' : Type*} [Fintype Ω] [Fintype Ω'] [DecidableEq Ω']
      (φ : Ω → Ω') (p q : Ω → ℝ),
      finiteTV (pushforward φ p) (pushforward φ q) ≤ finiteTV p q) ∧
    (∀ {Ω Ω' : Type*} [Fintype Ω] [Fintype Ω'] [DecidableEq Ω']
      (φ : Ω → Ω') (p q : Ω → ℝ),
      (∀ x, 0 < p x) → (∀ x, 0 < q x) →
      finiteKL (pushforward φ p) (pushforward φ q) ≤ finiteKL p q) := by
  refine ⟨?_, ?_, ?_⟩
  · intro h_opt hOpt g
    exact hOpt (g ∘ f)
  · intro Ω Ω' _ _ _ φ p q
    unfold finiteTV pushforward
    have hStep : ∀ y : Ω',
        |∑ x ∈ Finset.univ.filter (fun x => φ x = y), p x -
          ∑ x ∈ Finset.univ.filter (fun x => φ x = y), q x| ≤
        ∑ x ∈ Finset.univ.filter (fun x => φ x = y), |p x - q x| := by
      intro y
      rw [← Finset.sum_sub_distrib]
      exact Finset.abs_sum_le_sum_abs _ _
    calc
      ∑ y : Ω', |∑ x ∈ Finset.univ.filter (fun x => φ x = y), p x -
          ∑ x ∈ Finset.univ.filter (fun x => φ x = y), q x|
          ≤ ∑ y : Ω', ∑ x ∈ Finset.univ.filter (fun x => φ x = y), |p x - q x| :=
            Finset.sum_le_sum (fun y _ => hStep y)
      _ = ∑ x : Ω, |p x - q x| := by
            rw [Finset.sum_fiberwise_of_maps_to (fun _ _ => Finset.mem_univ _)]
  · intro Ω Ω' _ _ _ φ p q hp hq
    unfold finiteKL pushforward
    calc
      ∑ y : Ω',
          (∑ x ∈ Finset.univ.filter (fun x => φ x = y), p x) *
            Real.log ((∑ x ∈ Finset.univ.filter (fun x => φ x = y), p x) /
              (∑ x ∈ Finset.univ.filter (fun x => φ x = y), q x))
          ≤ ∑ y : Ω', ∑ x ∈ Finset.univ.filter (fun x => φ x = y),
              p x * Real.log (p x / q x) :=
            Finset.sum_le_sum (fun y _ =>
              finite_log_sum_ineq _ p q (fun x _ => hp x) (fun x _ => hq x))
      _ = ∑ x : Ω, p x * Real.log (p x / q x) := by
            rw [Finset.sum_fiberwise_of_maps_to (fun _ _ => Finset.mem_univ _)]

/-- **Edge 16b (Linear-Gaussian Fisher-Information Loewner Data Processing Inequality):**
    For linear-Gaussian observation model `Y_obs = H θ + ε` with symmetric PSD noise covariance `R`
    (`R * R_inv = 1`) and ANY linear virtual-electrode lifting map `L : Matrix (Fin n_v) (Fin n_o) ℝ`
    (explicitly covering sparse-to-dense `n_v > n_o`, e.g. `4 → 64`, where `S_L := L R Lᵀ` is
    singular!) with generalized/Moore–Penrose inverse `S_L_inv` satisfying the non-vacuous range
    identity `(L R Lᵀ) S_L_inv L = L` (of which invertible `S_L * S_L_inv = 1` is a special case),
    the lifted Fisher information matrix satisfies the exact Loewner bound
      `Hᵀ Lᵀ S_L_inv L H ⪯ Hᵀ R⁻¹ H`. -/
theorem linear_gaussian_fisher_information_dpi
    {p n_o n_v : ℕ}
    (H : Matrix (Fin n_o) (Fin p) ℝ)
    (R R_inv : Matrix (Fin n_o) (Fin n_o) ℝ)
    (L : Matrix (Fin n_v) (Fin n_o) ℝ)
    (S_L_inv : Matrix (Fin n_v) (Fin n_v) ℝ)
    (hRPSD : IsMatPSD R)
    (hRR : R * R_inv = 1)
    (hSL_gen : (L * R * Lᵀ) * S_L_inv * L = L) :
    MatLe (Hᵀ * Lᵀ * S_L_inv * L * H) (Hᵀ * R_inv * H) := by
  intro θ
  set u : Fin n_o → ℝ := H.mulVec θ
  set z : Fin n_o → ℝ := R_inv.mulVec u
  set v_L : Fin n_v → ℝ := S_L_inv.mulVec (L.mulVec u)
  set w : Fin n_o → ℝ := Lᵀ.mulVec v_L
  have hRz : R.mulVec z = u := by
    change R.mulVec (R_inv.mulVec u) = u
    rw [Matrix.mulVec_mulVec, hRR, Matrix.one_mulVec]
  have hSLv : (L * R * Lᵀ).mulVec v_L = L.mulVec u := by
    change (L * R * Lᵀ).mulVec (S_L_inv.mulVec (L.mulVec u)) = L.mulVec u
    rw [Matrix.mulVec_mulVec, Matrix.mulVec_mulVec, hSL_gen]
  have hQz : quadForm R z = quadForm (Hᵀ * R_inv * H) θ := by
    unfold quadForm
    rw [hRz, dotProduct_comm]
    change dotProduct (H.mulVec θ) z = dotProduct θ ((Hᵀ * R_inv * H).mulVec θ)
    rw [← dotProduct_mulVec_transpose H θ z, Matrix.mul_assoc, ← Matrix.mulVec_mulVec,
      ← Matrix.mulVec_mulVec]
  have hLhsEq : quadForm (Hᵀ * Lᵀ * S_L_inv * L * H) θ = dotProduct (L.mulVec u) v_L := by
    unfold quadForm
    have hRhs : (Hᵀ * Lᵀ * S_L_inv * L * H).mulVec θ = Hᵀ.mulVec (Lᵀ.mulVec v_L) := by
      simp only [Matrix.mul_assoc, ← Matrix.mulVec_mulVec, u, v_L]
    rw [hRhs, dotProduct_mulVec_transpose H θ (Lᵀ.mulVec v_L),
      dotProduct_mulVec_transpose L (H.mulVec θ) v_L]
  have hCross : dotProduct z (R.mulVec w) = quadForm (Hᵀ * Lᵀ * S_L_inv * L * H) θ := by
    rw [quadForm_symm_bilin hRPSD.1 z w, hRz, hLhsEq, dotProduct_comm]
    exact dotProduct_mulVec_transpose L u v_L
  have hQw : quadForm R w = quadForm (Hᵀ * Lᵀ * S_L_inv * L * H) θ := by
    have h1 : quadForm R w = dotProduct v_L ((L * R * Lᵀ).mulVec v_L) := by
      unfold quadForm
      change dotProduct (Lᵀ.mulVec v_L) (R.mulVec (Lᵀ.mulVec v_L)) =
        dotProduct v_L ((L * R * Lᵀ).mulVec v_L)
      rw [dotProduct_comm, dotProduct_mulVec_transpose L (R.mulVec (Lᵀ.mulVec v_L)) v_L,
        dotProduct_comm, Matrix.mul_assoc, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
    rw [h1, hSLv, dotProduct_comm, hLhsEq]
  have hDiff : 0 ≤ quadForm R (z - w) := hRPSD.2 (z - w)
  have hExp : quadForm R (z - w) =
      quadForm R z - 2 * dotProduct z (R.mulVec w) + quadForm R w := by
    unfold quadForm
    rw [Matrix.mulVec_sub, sub_dotProduct, dotProduct_sub, dotProduct_sub]
    have hsym := quadForm_symm_bilin hRPSD.1 w z
    linarith
  linarith

/-- Risk of shrinking a finite-sample within-subject estimator (variance `V_n`) toward a
    cross-human generalized-manifold prior (squared anatomical mismatch `Δ²`) with weight `α`. -/
def crossHumanShrinkMSE (V_n Δ2 α : ℝ) : ℝ :=
  (1 - α) ^ 2 * V_n + α ^ 2 * Δ2

/-- **Edge 16c (Exact Finite-Sample Cross-Human Prior Shrinkage Advantage & Breakdown Crossover):**
    For any finite-sample within-subject estimation variance `V_n > 0` and cross-human anatomical
    mismatch `Δ² ≥ 0`:
      1. Optimal prior weight `α* := V_n / (V_n + Δ²) ∈ (0, 1]` globally minimizes
         `crossHumanShrinkMSE V_n Δ²` and **strictly beats** within-subject-only estimation (`α = 0`)
         by exact gain `V_n² / (V_n + Δ²) > 0`.
      2. For any fixed prior weight `α ∈ (0, 1]`, cross-human shrinkage strictly beats within-subject
         estimation **if and only if** `α Δ² < (2 - α) V_n` (pinpointing exact negative transfer when
         mismatch `Δ²` is large or within-subject sample size `n → ∞`). -/
theorem cross_human_prior_shrinkage_exact_crossover
    (V_n Δ2 : ℝ) (hV : 0 < V_n) (hΔ : 0 ≤ Δ2) :
    let α_star : ℝ := V_n / (V_n + Δ2)
    (0 < α_star ∧ α_star ≤ 1) ∧
    (V_n - crossHumanShrinkMSE V_n Δ2 α_star = V_n ^ 2 / (V_n + Δ2)) ∧
    (crossHumanShrinkMSE V_n Δ2 α_star < V_n) ∧
    (∀ α : ℝ, crossHumanShrinkMSE V_n Δ2 α_star ≤ crossHumanShrinkMSE V_n Δ2 α) ∧
    (∀ α : ℝ, 0 < α → α ≤ 1 →
      (crossHumanShrinkMSE V_n Δ2 α < V_n ↔ α * Δ2 < (2 - α) * V_n)) := by
  intro α_star
  have hDen : 0 < V_n + Δ2 := by linarith
  have hDenNe : V_n + Δ2 ≠ 0 := ne_of_gt hDen
  have hαPos : 0 < α_star := div_pos hV hDen
  have hαLe1 : α_star ≤ 1 := (div_le_one hDen).mpr (by linarith)
  have hGain : V_n - crossHumanShrinkMSE V_n Δ2 α_star = V_n ^ 2 / (V_n + Δ2) := by
    dsimp only [crossHumanShrinkMSE, α_star]
    field_simp [hDenNe]
    ring
  have hStrict : crossHumanShrinkMSE V_n Δ2 α_star < V_n := by
    have hPos : 0 < V_n ^ 2 / (V_n + Δ2) := div_pos (sq_pos_of_pos hV) hDen
    linarith
  have hOpt : ∀ α : ℝ, crossHumanShrinkMSE V_n Δ2 α_star ≤ crossHumanShrinkMSE V_n Δ2 α := by
    intro α
    have hId : crossHumanShrinkMSE V_n Δ2 α - crossHumanShrinkMSE V_n Δ2 α_star =
        (V_n + Δ2) * (α - α_star) ^ 2 := by
      dsimp only [crossHumanShrinkMSE, α_star]
      field_simp [hDenNe]
      ring
    have hnn : 0 ≤ (V_n + Δ2) * (α - α_star) ^ 2 := mul_nonneg (le_of_lt hDen) (sq_nonneg _)
    linarith
  have hCross : ∀ α : ℝ, 0 < α → α ≤ 1 →
      (crossHumanShrinkMSE V_n Δ2 α < V_n ↔ α * Δ2 < (2 - α) * V_n) := by
    intro α hα _
    have hId : crossHumanShrinkMSE V_n Δ2 α - V_n = α * (α * Δ2 - (2 - α) * V_n) := by
      unfold crossHumanShrinkMSE
      ring
    constructor
    · intro hlt
      have hneg : α * (α * Δ2 - (2 - α) * V_n) < 0 := by linarith
      nlinarith
    · intro hlt
      have hneg : α * (α * Δ2 - (2 - α) * V_n) < 0 :=
        mul_neg_of_pos_of_neg hα (by linarith)
      linarith
  exact ⟨⟨hαPos, hαLe1⟩, hGain, hStrict, hOpt, hCross⟩

end Edge16_DataProcessingAndCrossHumanPrior

/-! ## Edge 17: Reference-Free CAR/Bipolar Rank-(m-1) Bottleneck & Instantaneous vs. Lagged wPLI Law

Honest scope caveats:
  - Theorem 17c formalizes frequency-domain cross-spectral imaginary part `Im(S_virt)` (the exact
    numerator of `wPLI` and `iPLV`). Part 1 guarantees instantaneous real virtual lifting never
    creates spurious non-zero-lag phase coupling from zero-lag volume conduction; Part 2 exhibits an
    explicit `m = 1, L = 2, ω = π/2` time-lagged lifting witness fabricating `100%` imaginary
    coherence out of pure zero-lag single-source noise!
-/

section Edge17_CARAndWPLIArtifactLaws

/-- Common Average Reference (CAR) centering projector `H_m = I_m - (1/m) 1 1ᵀ`. -/
noncomputable def carMatrix (m : ℕ) : Matrix (Fin m) (Fin m) ℝ :=
  1 - ((m : ℝ)⁻¹) • Matrix.of (fun _ _ => (1 : ℝ))

/-- **Edge 17a (CAR Projector Idempotence, Exact `m - 1` Trace & Reference-Shift Invariance):**
    For `m ≥ 1` electrodes, `H_m = carMatrix m` is symmetric, idempotent (`H_m² = H_m`), annihilates
    constant reference shifts (`H_m (r·1) = 0`), and has exact trace `m - 1` (proving `4`-electrode
    Muse CAR has exact rank **`3`** instantaneously!). More generally, ANY reference-free montage
    `M` (`M 1 = 0`, covering CAR and bipolar pairs) is identically invariant to arbitrary reference
    drift `x ↦ x + r·1`. -/
theorem car_projector_idempotent_trace_and_reference_shift_invariance
    {m k : ℕ} (hm : 0 < m) :
    let H := carMatrix m
    Hᵀ = H ∧
    H * H = H ∧
    H.trace = (m : ℝ) - 1 ∧
    (∀ r : ℝ, H.mulVec (fun _ => r) = 0) ∧
    (∀ (M : Matrix (Fin k) (Fin m) ℝ), M.mulVec (fun _ => (1 : ℝ)) = 0 →
      ∀ (x : Fin m → ℝ) (r : ℝ), M.mulVec (fun i => x i + r) = M.mulVec x) := by
  intro H
  have hmne : (m : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hm)
  let J : Matrix (Fin m) (Fin m) ℝ := Matrix.of (fun _ _ => (1 : ℝ))
  have hJsym : Jᵀ = J := by
    ext i j
    simp [J]
  have hJsq : J * J = (m : ℝ) • J := by
    ext i j
    simp [J, Matrix.mul_apply]
  have hHsym : Hᵀ = H := by
    change (1 - ((m : ℝ)⁻¹) • J)ᵀ = 1 - ((m : ℝ)⁻¹) • J
    rw [Matrix.transpose_sub, Matrix.transpose_one, Matrix.transpose_smul, hJsym]
  have hHid : H * H = H := by
    change (1 - ((m : ℝ)⁻¹) • J) * (1 - ((m : ℝ)⁻¹) • J) = 1 - ((m : ℝ)⁻¹) • J
    have hJJ : (((m : ℝ)⁻¹) • J) * (((m : ℝ)⁻¹) • J) = ((m : ℝ)⁻¹) • J := by
      rw [Matrix.smul_mul, Matrix.mul_smul, hJsq, smul_smul, smul_smul]
      congr 1
      field_simp [hmne]
    rw [Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_sub, Matrix.one_mul, Matrix.one_mul,
      Matrix.mul_one, hJJ]
    abel
  have hHtr : H.trace = (m : ℝ) - 1 := by
    change (1 - ((m : ℝ)⁻¹) • J).trace = (m : ℝ) - 1
    rw [Matrix.trace_sub, Matrix.trace_one, Matrix.trace_smul, Fintype.card_fin]
    have hJtr : J.trace = (m : ℝ) := by
      simp [Matrix.trace, J]
    rw [hJtr, smul_eq_mul, inv_mul_cancel₀ hmne]
  have hHconst : ∀ r : ℝ, H.mulVec (fun _ => r) = 0 := by
    intro r
    ext i
    change ((1 - ((m : ℝ)⁻¹) • J).mulVec (fun _ => r)) i = 0
    rw [Matrix.sub_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec]
    have hJr : (J.mulVec (fun _ => r)) i = (m : ℝ) * r := by
      simp [J, Matrix.mulVec, dotProduct]
    simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul, hJr]
    field_simp [hmne]
    ring
  refine ⟨hHsym, hHid, hHtr, hHconst, ?_⟩
  intro M hM1 x r
  have hSplit : (fun i : Fin m => x i + r) = x + r • (fun _ : Fin m => (1 : ℝ)) := by
    ext i
    simp
  rw [hSplit, Matrix.mulVec_add, Matrix.mulVec_smul, hM1, smul_zero, add_zero]

/-- **Edge 17b (Wiener Target-CAR Commutation & Input Reference-Drift Invariance):**
    1. Applying target CAR `H_u` to Wiener-lifted virtual electrodes commutes identically with
       computing Wiener lift directly to CAR-referenced target cross-covariance `H_u Σ_ouᵀ`.
    2. Feeding a reference-free input montage `M` (`M 1 = 0`) into ANY virtual-electrode lifter `W`
       makes the reconstructed virtual electrodes strictly invariant to unknown reference drift
       `x ↦ x + r·1`. -/
theorem wiener_virtual_lifting_commutes_with_target_car_and_input_ref_invariance
    {n_o n_u m_raw : ℕ}
    (C_ou : Matrix (Fin n_o) (Fin n_u) ℝ)
    (S_oo_inv : Matrix (Fin n_o) (Fin n_o) ℝ) :
    (carMatrix n_u * wienerGain C_ou S_oo_inv =
      wienerGain (C_ou * (carMatrix n_u)ᵀ) S_oo_inv) ∧
    (∀ (W : Matrix (Fin n_u) (Fin n_o) ℝ) (M : Matrix (Fin n_o) (Fin m_raw) ℝ),
      M.mulVec (fun _ => (1 : ℝ)) = 0 →
      ∀ (x : Fin m_raw → ℝ) (r : ℝ),
        W.mulVec (M.mulVec (fun i => x i + r)) = W.mulVec (M.mulVec x)) := by
  constructor
  · unfold wienerGain
    rw [Matrix.transpose_mul, Matrix.transpose_transpose, Matrix.mul_assoc]
  · intro W M hM1 x r
    have hSplit : (fun i : Fin m_raw => x i + r) = x + r • (fun _ : Fin m_raw => (1 : ℝ)) := by
      ext i
      simp
    rw [hSplit, Matrix.mulVec_add, Matrix.mulVec_smul, hM1, smul_zero, add_zero]

/-- **Edge 17c (Instantaneous Real Lifting Preserves Zero `Im(S)` vs. Time-Lagged `wPLI` Fabrication):**
    1. **Zero-Lag Safety (Instantaneous Real Lifting):** For ANY real linear lifting matrix
       `W : Matrix (Fin n_v) (Fin m) ℝ` and ANY observed complex cross-spectrum `S_obs` whose
       imaginary part vanishes (`∀ a b, (S_obs a b).im = 0`, e.g., pure zero-lag single-source
       volume conduction), the lifted virtual cross-spectrum `W S_obs Wᴴ` has **exact zero imaginary
       part everywhere** — instantaneous real lifting CANNOT fabricate spurious `wPLI`!
    2. **Time-Lagged `wPLI` Fabrication Obstruction Witness:** Under a 2-lag FIR virtual lifter
       `W(ω) = W₀ + exp(-i ω) W₁` at `m = 1, n_v = 2, ω = π/2` applied to a pure zero-lag single real
       source `S_obs = p · [1]` (`p > 0`, true `Im(S_obs) = 0`), the virtual cross-spectrum satisfies
       `Im(S_virt 0 1) = p > 0` and `|Im(S_virt 0 1)| = ‖S_virt 0 1‖` (`100%` fabricated `wPLI = 1`
       out of pure zero-lag volume conduction!). -/
theorem instantaneous_real_lifting_preserves_zero_imag_vs_lagged_wpli_fabrication :
    (∀ {n_v m : ℕ} (W : Matrix (Fin n_v) (Fin m) ℝ) (S_obs : Matrix (Fin m) (Fin m) ℂ),
      (∀ a b, (S_obs a b).im = 0) →
      ∀ j k, (((W.map Complex.ofReal) * S_obs * (W.map Complex.ofReal).conjTranspose) j k).im = 0) ∧
    (∀ p : ℝ, 0 < p →
      let W0 : Matrix (Fin 2) (Fin 1) ℂ := !![(1 : ℂ); 0]
      let W1 : Matrix (Fin 2) (Fin 1) ℂ := !![0; (1 : ℂ)]
      let Wf : Matrix (Fin 2) (Fin 1) ℂ :=
        W0 + Complex.exp (-(Complex.I * ((Real.pi / 2 : ℝ) : ℂ))) • W1
      let S_obs : Matrix (Fin 1) (Fin 1) ℂ := !![(p : ℂ)]
      let S_virt : Matrix (Fin 2) (Fin 2) ℂ := Wf * S_obs * Wf.conjTranspose
      (∀ a b, (S_obs a b).im = 0) ∧
      (S_virt 0 1).im = p ∧
      |(S_virt 0 1).im| = ‖S_virt 0 1‖) := by
  constructor
  · intro n_v m W S_obs hIm0 j k
    have hSre : ∀ a b, S_obs a b = ((S_obs a b).re : ℂ) := by
      intro a b
      exact Complex.ext rfl (by simp [hIm0 a b])
    simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, Matrix.map_apply, Complex.star_def,
      Complex.conj_ofReal]
    rw [Complex.im_sum]
    refine Finset.sum_eq_zero (fun b _ => ?_)
    have hInn : (∑ a : Fin m, (W j a : ℂ) * S_obs a b).im = 0 := by
      rw [Complex.im_sum]
      refine Finset.sum_eq_zero (fun a _ => ?_)
      rw [hSre a b, ← Complex.ofReal_mul, Complex.ofReal_im]
    rw [Complex.mul_im, Complex.ofReal_im, mul_zero, zero_add, hInn, zero_mul]
  · intro p hp W0 W1 Wf S_obs S_virt
    have hExp : Complex.exp (-(Complex.I * ((Real.pi / 2 : ℝ) : ℂ))) = -Complex.I := by
      rw [show -(Complex.I * ((Real.pi / 2 : ℝ) : ℂ)) = (-(Real.pi / 2 : ℝ) : ℂ) * Complex.I by
        push_cast; ring]
      rw [Complex.exp_mul_I]
      simp
    have hWfEq : Wf = !![(1 : ℂ); -Complex.I] := by
      change W0 + Complex.exp (-(Complex.I * ((Real.pi / 2 : ℝ) : ℂ))) • W1 = !![(1 : ℂ); -Complex.I]
      rw [hExp]
      ext i j
      fin_cases i <;> fin_cases j <;> simp [W0, W1]
    have hEntry : S_virt 0 1 = (p : ℂ) * Complex.I := by
      change (Wf * S_obs * Wf.conjTranspose) 0 1 = (p : ℂ) * Complex.I
      rw [hWfEq]
      simp [S_obs, Matrix.mul_apply, Matrix.conjTranspose_apply]
    refine ⟨?_, ?_, ?_⟩
    · intro a b
      fin_cases a
      fin_cases b
      simp [S_obs]
    · rw [hEntry]
      simp
    · rw [hEntry]
      simp [abs_of_pos hp]

end Edge17_CARAndWPLIArtifactLaws

/-! ## Registered Node Metadata (All 18 Theorems, `root := .mathematics`, `kind := .proven`) -/

section RegisteredNodes

def node_wiener_reconstruction_exact_square_completion_and_loewner_optimality : NodeMeta :=
  { decl := ``wiener_reconstruction_exact_square_completion_and_loewner_optimality,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 12A (WIENER RECONSTRUCTION SQUARE COMPLETION & LOEWNER OPTIMALITY): exact matrix square completion E(W) = Σ_cond + (W - W*) S_oo (W - W*)ᵀ proving global Loewner & trace optimality of W* = Σ_ouᵀ S_oo⁻¹",
    paper := "Zero-NN Spatiotemporal Brain-Field Reconstruction Laws (Edges 12-17)" }

def node_schur_conditional_cov_sandwich_and_noise_monotonicity : NodeMeta :=
  { decl := ``schur_conditional_cov_sandwich_and_noise_monotonicity,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 12B (SCHUR CONDITIONAL SANDWICH & SENSOR-NOISE MONOTONICITY): 0 ⪯ Σ_cond ⪯ Σ_uu and S₁ ⪯ S₂ => Σ_cond(S₁) ⪯ Σ_cond(S₂)",
    paper := "Zero-NN Spatiotemporal Brain-Field Reconstruction Laws (Edges 12-17)" }

def node_wiener_blind_spot_zero_recoverable_variance_and_span_exactness : NodeMeta :=
  { decl := ``wiener_blind_spot_zero_recoverable_variance_and_span_exactness,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 12C (EXACT WIENER BLIND-SPOT & SPAN EXACTNESS): v in ker(Σ_ou) forces 0% recoverable variance (vᵀ Σ_cond v = vᵀ Σ_uu v, (W* y)·v = 0), while noiseless observed span gives exact zero residual",
    paper := "Zero-NN Spatiotemporal Brain-Field Reconstruction Laws (Edges 12-17)" }

def node_orthonormal_manifold_projector_noise_trace_and_snr_gain : NodeMeta :=
  { decl := ``orthonormal_manifold_projector_noise_trace_and_snr_gain,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 13A (ARBITRARY-BASIS RANK-r MANIFOLD DENOISING SNR GAIN): P_U = U Uᵀ cuts isotropic noise trace by r/D and yields exact D/r trace-SNR gain inside im(U)",
    paper := "Zero-NN Spatiotemporal Brain-Field Reconstruction Laws (Edges 12-17)" }

def node_manifold_projection_anatomical_leak_mse_crossover : NodeMeta :=
  { decl := ``manifold_projection_anatomical_leak_mse_crossover,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 13B (ANATOMICAL-LEAK MSE CROSSOVER): rank-r manifold projection strictly lowers total MSE iff anatomical leak ε_leak < (D - r) σ²",
    paper := "Zero-NN Spatiotemporal Brain-Field Reconstruction Laws (Edges 12-17)" }

def node_wiener_mode_shrinkage_strictly_beats_hard_subspace_projection : NodeMeta :=
  { decl := ``wiener_mode_shrinkage_strictly_beats_hard_subspace_projection,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 13C (WIENER SUBSPACE SHRINKAGE DOMINANCE): mode shrinkage λ_k/(λ_k+σ²) strictly lowers in-subspace MSE below hard projection by ∑ σ⁴/(λ_k+σ²) > 0",
    paper := "Zero-NN Spatiotemporal Brain-Field Reconstruction Laws (Edges 12-17)" }

def node_delay_observability_rank_ceiling_and_kalman_unobservable_obstruction : NodeMeta :=
  { decl := ``delay_observability_rank_ceiling_and_kalman_unobservable_obstruction,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 14A (DELAY-EMBEDDING OBSERVABILITY CEILING & KALMAN OBSTRUCTION): finrank(obsMap C A L) <= min(mL, N) and any A-invariant subspace V <= ker C stays unobservable for all L",
    paper := "Zero-NN Spatiotemporal Brain-Field Reconstruction Laws (Edges 12-17)" }

def node_static_and_degenerate_mode_zero_lag_lift_obstruction : NodeMeta :=
  { decl := ``static_and_degenerate_mode_zero_lag_lift_obstruction,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 14B (STATIC & STANDING-NODE ZERO-LAG-LIFT OBSTRUCTION): A = c I gives ker(obsMap) = ker(C) and zero rank lift for all L >= 1; standing nodes and degenerate eigenmodes stay aliased",
    paper := "Zero-NN Spatiotemporal Brain-Field Reconstruction Laws (Edges 12-17)" }

def node_traveling_wave_ring_delay_embedding_full_rank_lift : NodeMeta :=
  { decl := ``traveling_wave_ring_delay_embedding_full_rank_lift,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 14C (TRAVELING-WAVE RING FULL-RANK LIFT): m equispaced sensors on an m*K cortical ring lift instantaneous rank m to full rank m*K at lag depth L = K via traveling-wave propagation",
    paper := "Zero-NN Spatiotemporal Brain-Field Reconstruction Laws (Edges 12-17)" }

def node_discrete_harmonic_interpolation_maximum_principle : NodeMeta :=
  { decl := ``discrete_harmonic_interpolation_maximum_principle,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 15A (DISCRETE HARMONIC INTERPOLATION MAXIMUM PRINCIPLE): nonnegative-weight graph harmonic interpolation attains min and max on observed sensors O (ℓ_∞ noise gain <= 1)",
    paper := "Zero-NN Spatiotemporal Brain-Field Reconstruction Laws (Edges 12-17)" }

def node_bandlimited_extrapolation_sigma_min_blowup_and_ridge_cap : NodeMeta :=
  { decl := ``bandlimited_extrapolation_sigma_min_blowup_and_ridge_cap,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 15B (EXTRAPOLATION 1/σ_min BLOWUP & RIDGE 1/(2√λ) CAP): exact band-limited inversion amplifies weak-mode noise by 1/σ_min(Φ_obs) while ridge caps gain uniformly at 1/(2√λ)",
    paper := "Zero-NN Spatiotemporal Brain-Field Reconstruction Laws (Edges 12-17)" }

def node_perimeter_arc_extrapolation_amplification_witness : NodeMeta :=
  { decl := ``perimeter_arc_extrapolation_amplification_witness,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 15C (PERIMETER-ARC EXTRAPOLATION WITNESS): explicit 2-mode orthonormal headband-to-crown witness where exact inversion blows up squared noise by 1/ε² > 1",
    paper := "Zero-NN Spatiotemporal Brain-Field Reconstruction Laws (Edges 12-17)" }

def node_bayes_risk_and_finite_tv_kl_data_processing_inequality : NodeMeta :=
  { decl := ``bayes_risk_and_finite_tv_kl_data_processing_inequality,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 16A (UNIVERSAL BAYES-RISK, TV & KL DATA PROCESSING INEQUALITY): deterministic virtual-electrode lifting cannot lower optimal Bayes risk or increase TV or KL divergence",
    paper := "Zero-NN Spatiotemporal Brain-Field Reconstruction Laws (Edges 12-17)" }

def node_linear_gaussian_fisher_information_dpi : NodeMeta :=
  { decl := ``linear_gaussian_fisher_information_dpi,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 16B (LINEAR-GAUSSIAN FISHER INFORMATION DPI FOR ARBITRARY n_v > n_o LIFTING): under generalized inverse (L R Lᵀ) S_L⁺ L = L, linear virtual lifting satisfies Hᵀ Lᵀ S_L⁺ L H ⪯ Hᵀ R⁻¹ H",
    paper := "Zero-NN Spatiotemporal Brain-Field Reconstruction Laws (Edges 12-17)" }

def node_cross_human_prior_shrinkage_exact_crossover : NodeMeta :=
  { decl := ``cross_human_prior_shrinkage_exact_crossover,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 16C (CROSS-HUMAN PRIOR SHRINKAGE CROSSOVER): optimal α* = V_n/(V_n+Δ²) strictly beats within-subject estimation by V_n²/(V_n+Δ²) > 0; fixed α wins iff α Δ² < (2 - α) V_n",
    paper := "Zero-NN Spatiotemporal Brain-Field Reconstruction Laws (Edges 12-17)" }

def node_car_projector_idempotent_trace_and_reference_shift_invariance : NodeMeta :=
  { decl := ``car_projector_idempotent_trace_and_reference_shift_invariance,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 17A (CAR PROJECTOR IDEMPOTENCE, TRACE m-1 & REFERENCE-DRIFT INVARIANCE): H_m is symmetric idempotent with trace m - 1 (3 DoF on 4ch Muse) and any M 1 = 0 cancels arbitrary reference drift",
    paper := "Zero-NN Spatiotemporal Brain-Field Reconstruction Laws (Edges 12-17)" }

def node_wiener_virtual_lifting_commutes_with_target_car_and_input_ref_invariance : NodeMeta :=
  { decl := ``wiener_virtual_lifting_commutes_with_target_car_and_input_ref_invariance,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 17B (WIENER TARGET-CAR COMMUTATION & INPUT REF INVARIANCE): H_u W* commutes with target CAR and M 1 = 0 makes lifted virtual electrodes invariant to reference drift",
    paper := "Zero-NN Spatiotemporal Brain-Field Reconstruction Laws (Edges 12-17)" }

def node_instantaneous_real_lifting_preserves_zero_imag_vs_lagged_wpli_fabrication : NodeMeta :=
  { decl := ``instantaneous_real_lifting_preserves_zero_imag_vs_lagged_wpli_fabrication,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 17C (INSTANTANEOUS ZERO-IMAG SAFETY VS. LAGGED wPLI FABRICATION): real instantaneous lifting preserves Im(S)=0 identically, whereas a 2-lag FIR virtual lifter fabricates 100% imaginary coherence (wPLI=1) from pure zero-lag single-source noise",
    paper := "Zero-NN Spatiotemporal Brain-Field Reconstruction Laws (Edges 12-17)" }

end RegisteredNodes

end Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws

/-! ## Complete Axiom Verification Checks (ALL 18 Theorems Audited) -/

#print axioms Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws.wiener_reconstruction_exact_square_completion_and_loewner_optimality
#print axioms Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws.schur_conditional_cov_sandwich_and_noise_monotonicity
#print axioms Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws.wiener_blind_spot_zero_recoverable_variance_and_span_exactness
#print axioms Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws.orthonormal_manifold_projector_noise_trace_and_snr_gain
#print axioms Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws.manifold_projection_anatomical_leak_mse_crossover
#print axioms Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws.wiener_mode_shrinkage_strictly_beats_hard_subspace_projection
#print axioms Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws.delay_observability_rank_ceiling_and_kalman_unobservable_obstruction
#print axioms Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws.static_and_degenerate_mode_zero_lag_lift_obstruction
#print axioms Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws.traveling_wave_ring_delay_embedding_full_rank_lift
#print axioms Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws.discrete_harmonic_interpolation_maximum_principle
#print axioms Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws.bandlimited_extrapolation_sigma_min_blowup_and_ridge_cap
#print axioms Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws.perimeter_arc_extrapolation_amplification_witness
#print axioms Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws.bayes_risk_and_finite_tv_kl_data_processing_inequality
#print axioms Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws.linear_gaussian_fisher_information_dpi
#print axioms Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws.cross_human_prior_shrinkage_exact_crossover
#print axioms Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws.car_projector_idempotent_trace_and_reference_shift_invariance
#print axioms Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws.wiener_virtual_lifting_commutes_with_target_car_and_input_ref_invariance
#print axioms Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws.instantaneous_real_lifting_preserves_zero_imag_vs_lagged_wpli_fabrication
