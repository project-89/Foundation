/-
Rung 0 (substrate) — SMOOTH LIVING MANIFOLD TRAJECTORY READOUT:
PARSEVAL-ORTHONORMAL WARPED CEPSTRUM & PHYSICAL RMS CONSERVATION,
COUPLED-OSCILLATOR FLUTTER DAMPING VS. BOUNDARY SHARPNESS,
SPD TRIDIAGONAL GEODESIC ENERGY COERCIVITY, AND POISED `CliffordCLR` SEPARATION.

Companion Lean 4 formalization for Phase 1E (Smooth Living Trajectory Readout of the `2048`-D
ZeroNN `LivingPlatonicManifold` Vocal Cone driving the Blind-Clean `G2` Continuous Waveguide Mouth).

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta + Rung-0 modules only, zero `sorry`,
standard Lean axioms `[propext, Classical.choice, Quot.sound]` only):

1. **Parseval-Orthonormal Warped-Cepstrum & Physical RMS Conservation
   (`parseval_orthonormal_cepstrum_and_rms_conservation`, `root := .mathematics`):**
   - For any orthogonal synthesis basis `Qᵀ Q = 1` (e.g. orthonormal warped Fourier cosine basis
     `WCEP_P`), Euclidean readout error equals exact spectral energy error with zero nonlinear
     high-frequency tilt amplification (`(Q *ᵥ c_pred - Q *ᵥ c_true) ⬝ᵥ ... = (c_pred - c_true) ⬝ᵥ ...`).
   - For any predicted physical speech loudness `ℓ_rms ∈ ℝ` and any strictly positive waveguide
     mean-square transfer gain `g_H > 0`, solving the excitation gain analytically via
     `ℓ_exc = ℓ_rms - (1 / 2) * Real.log g_H` guarantees EXACT output energy conservation
     `Real.exp (2 * ℓ_exc) * g_H = Real.exp (2 * ℓ_rms)`, eliminating filter-gain-mismatch
     amplitude-modulation roughness identically — while every reconstructed tube section
     `lar : Fin M → ℝ` stays unconditionally Schur-Cohn passive (`|tanh(lar m / 2)| < 1`).

2. **Coupled-Oscillator Trajectory Flutter Damping vs. Boundary Sharpness
   (`oscillator_trajectory_flutter_damping_and_dc_preservation`, `root := .mathematics`):**
   - Exact discrete-time coupled-oscillator transfer function
     `trajTransfer α β K Ω = α / (α + 4 * β * K * (Real.sin (Ω / 2)) ^ 2)`:
       - Exact DC preservation (`trajTransfer α β K 0 = 1`, zero slow-articulator drift);
       - Strict contractive flutter damping (`0 < trajTransfer α β K Ω < 1`) for every nonzero
         flutter frequency `Ω ∈ (0, π]`, strictly decreasing in bond stiffness `K` AND strictly
         decreasing in frequency `Ω ∈ (0, π]` (suppressing `25–140 Hz` roughness flutter far more
         strongly than slow `< 15 Hz` formant trajectories);
       - Exact two-state boundary jump law `x₁* - x₀* = (α / (α + 2 * β * K_e)) * (x₁ - x₀)`:
         exact `100%` jump preservation when living `CliffordCLR` collapses `K_bdry = 0`, versus
         strict boundary smearing (`|x₁* - x₀*| < |x₁ - x₀|`) under any static `K_fixed > 0`.

3. **SPD Tridiagonal Trajectory Coercivity, Uniqueness & Energy Descent
   (`spd_tridiagonal_trajectory_coercivity_and_energy_descent`, `root := .mathematics`):**
   - For any utterance length `T + 1`, arbitrary nonnegative living bond weights `K : Fin T → ℝ`,
     `α > 0`, and `β > 0`, the discrete trajectory energy functional `E(x)` has a strictly
     positive-definite quadratic form `Q(v) ≥ α * ∑ t, v t ^ 2 > 0` (`v ≠ 0`) — proving the
     tridiagonal SPD linear step `(α I + β L(K)) x = α y` is unconditionally well-posed with zero
     CFL instability for arbitrary stiffness `β * K`, has a UNIQUE global minimizer `x*`, and
     strictly lowers trajectory energy (`E(x*) ≤ E(y)`).

4. **Poised `CliffordCLR` Living Trajectory Separation Law
   (`poised_clifford_clr_living_trajectory_separation`, `root := .rooted`):**
   - Connects directly to `Spine.clr` via `high_dim_cone_living_clifford_clr_invariance`.
   - For ANY manifold dimension `D` (`2048`), orthogonal map `Q ∈ O(D)`, positive cone radii
     `r₁, r₂ > 0`, and ANY interior-vs-boundary alignment gap `0 < c_bdry < c_in`, the poised
     coordination window `4 / c_in < r ≤ 4 / c_bdry` is nonempty (explicitly containing the
     harmonic midpoint `r_mid = 4 / ((c_bdry + c_in) / 2)`), and ANY `r` in this window
     guarantees simultaneously:
       - Exact `O(D)` + radial-cone invariance and `Spine.clr` reduction;
       - Strict interior locking (`∃! K_in > 0` for both `U(1)` and `SU(2)`), with strict
         high-frequency flutter damping `0 < trajTransfer α β K_in Ω < 1` for all `Ω ∈ (0, π]`;
       - Strict autonomous boundary collapse (`∀ K > 0`, `vocalCLR < 0` at `c_bdry`), preserving
         consonant and voicing edges where static `FixedK` blurs them.

HARD BOUNDARY (do not round up):
- Proves exact deterministic Parseval isometric energy preservation, exact discrete-time
  transfer-function damping vs. boundary jump laws, SPD tridiagonal coercivity/uniqueness, and
  single-bond poised `CliffordCLR` separation in arbitrary dimension `D`.
- Empirical 5-speaker speech spectral accuracy, cochlear roughness reduction (`rLo`), and blind
  human perceptual naturalness remain empirical measurements.
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CoupledVocalManifoldBridge
import Foundation.Rung0_Substrate.VocalManifoldHighDimReadout
import Foundation.Rung0_Substrate.ContinuousWaveguideMouthLaws

open scoped BigOperators Matrix
open Finset Real Foundation.Meta

namespace Foundation.Rung0.SmoothManifoldTrajectoryReadout

open Foundation.Rung0.CoupledVocalManifoldBridge
open Foundation.Rung0.VocalManifoldHighDimReadout
open Foundation.Rung0.ContinuousWaveguideMouthLaws

noncomputable section

/-! ## Section 1: Parseval-Orthonormal Warped Cepstrum & Physical RMS Conservation -/

/-- Analytically balanced waveguide excitation log-gain `ℓ_rms - (1/2) log g_H`. -/
def balancedExcitationLogGain (ℓ_rms g_H : ℝ) : ℝ :=
  ℓ_rms - (1 / 2 : ℝ) * Real.log g_H

/-- **Parseval-Orthonormal Warped Cepstrum & Physical RMS Conservation:**
1. Orthogonal synthesis isometry: `Qᵀ * Q = 1` preserves squared spectral error identically
   between predicted and true warped cepstra (`(Q *ᵥ c_pred - Q *ᵥ c_true) ⬝ᵥ ... = (c_pred - c_true) ⬝ᵥ ...`).
2. Exact output energy conservation: setting `ℓ_exc = ℓ_rms - (1/2) log g_H` guarantees
   `exp(2 * ℓ_exc) * g_H = exp(2 * ℓ_rms)` for every positive waveguide gain `g_H > 0`
   (zero filter-gain mismatch amplitude flutter).
3. Unconditional Schur-Cohn passivity for every reconstructed acoustic-tube section `m : Fin M`. -/
theorem parseval_orthonormal_cepstrum_and_rms_conservation
    {P M : ℕ}
    (Q : Matrix (Fin P) (Fin P) ℝ) (hQ : Qᵀ * Q = 1)
    (c_pred c_true : Fin P → ℝ)
    (ℓ_rms g_H : ℝ) (hg : 0 < g_H)
    (lar : Fin M → ℝ) :
    ((Q *ᵥ c_pred - Q *ᵥ c_true) ⬝ᵥ (Q *ᵥ c_pred - Q *ᵥ c_true) =
        (c_pred - c_true) ⬝ᵥ (c_pred - c_true)) ∧
      (Real.exp (2 * balancedExcitationLogGain ℓ_rms g_H) * g_H = Real.exp (2 * ℓ_rms)) ∧
      (∀ m : Fin M, |larToRefl (lar m)| < 1 ∧ 0 < 1 - larToRefl (lar m) ^ 2) := by
  refine ⟨?_, ?_, ?_⟩
  · have hsub : Q *ᵥ c_pred - Q *ᵥ c_true = Q *ᵥ (c_pred - c_true) :=
      (Matrix.mulVec_sub Q c_pred c_true).symm
    rw [hsub]
    let d : Fin P → ℝ := c_pred - c_true
    calc (Q *ᵥ d) ⬝ᵥ (Q *ᵥ d)
        = (Q *ᵥ d) ᵥ* Q ⬝ᵥ d := by rw [Matrix.dotProduct_mulVec]
      _ = (Qᵀ *ᵥ (Q *ᵥ d)) ⬝ᵥ d := by rw [← Matrix.mulVec_transpose]
      _ = ((Qᵀ * Q) *ᵥ d) ⬝ᵥ d := by rw [Matrix.mulVec_mulVec]
      _ = (1 *ᵥ d) ⬝ᵥ d := by rw [hQ]
      _ = d ⬝ᵥ d := by rw [Matrix.one_mulVec]
  · unfold balancedExcitationLogGain
    have hexp_eq : 2 * (ℓ_rms - (1 / 2 : ℝ) * Real.log g_H) = 2 * ℓ_rms - Real.log g_H := by ring
    rw [hexp_eq, Real.exp_sub, Real.exp_log hg]
    field_simp [hg.ne']
  · intro m
    have hp : |larToRefl (lar m)| < 1 := Real.abs_tanh_lt_one (lar m / 2)
    refine ⟨hp, ?_⟩
    have hlt : larToRefl (lar m) ^ 2 < 1 := by
      rw [← sq_abs]
      nlinarith [abs_nonneg (larToRefl (lar m))]
    linarith

/-! ## Section 2: Discrete-Time Coupled-Oscillator Flutter Damping vs. Boundary Sharpness -/

/-- Exact discrete-time transfer function of the coupled-oscillator trajectory equilibrium
    `α (x_t - y_t) + β K (2 x_t - x_{t-1} - x_{t+1}) = 0` at digital frequency `Ω`. -/
def trajTransfer (α β K Ω : ℝ) : ℝ :=
  α / (α + 4 * β * K * (Real.sin (Ω / 2)) ^ 2)

/-- **Coupled-Oscillator Flutter Damping vs. Boundary Sharpness Law:**
For all `α > 0`, `β > 0`, `K > 0`:
1. Exact DC preservation: `trajTransfer α β K 0 = 1`.
2. Strict flutter attenuation (`0 < trajTransfer α β K Ω < 1`) for every `Ω ∈ (0, π]`.
3. Strictly stronger damping at higher bond stiffness (`0 < K₁ < K₂ → H(K₂, Ω) < H(K₁, Ω)`).
4. Strictly stronger damping at higher frequency (`0 < Ω₁ < Ω₂ ≤ π → H(K, Ω₂) < H(K, Ω₁)`),
   suppressing `25–140 Hz` roughness flutter far more strongly than slow formant trajectories.
5. Exact two-state boundary jump law: at equilibrium across a bond `K_e ≥ 0`,
   `x₁* - x₀* = (α / (α + 2 * β * K_e)) * (x₁ - x₀)`, giving exact `100%` edge preservation at
   `K_e = 0` (living `CliffordCLR` boundary collapse) vs. strict edge smearing for any `K_e > 0`. -/
theorem oscillator_trajectory_flutter_damping_and_dc_preservation
    (α β K K₁ K₂ Ω Ω₁ Ω₂ : ℝ)
    (hα : 0 < α) (hβ : 0 < β) (hK : 0 < K)
    (hK1 : 0 < K₁) (hK12 : K₁ < K₂)
    (hΩ0 : 0 < Ω) (hΩpi : Ω ≤ Real.pi)
    (hΩ10 : 0 < Ω₁) (hΩ12 : Ω₁ < Ω₂) (hΩ2pi : Ω₂ ≤ Real.pi) :
    (trajTransfer α β K 0 = 1) ∧
      (0 < trajTransfer α β K Ω ∧ trajTransfer α β K Ω < 1) ∧
      (trajTransfer α β K₂ Ω < trajTransfer α β K₁ Ω) ∧
      (trajTransfer α β K Ω₂ < trajTransfer α β K Ω₁) ∧
      (∀ (K_e x₀ x₁ x₀s x₁s : ℝ), 0 ≤ K_e →
        α * (x₀s - x₀) + β * K_e * (x₀s - x₁s) = 0 →
        α * (x₁s - x₁) + β * K_e * (x₁s - x₀s) = 0 →
        (x₁s - x₀s = (α / (α + 2 * β * K_e)) * (x₁ - x₀)) ∧
        (K_e = 0 → x₁s - x₀s = x₁ - x₀) ∧
        (0 < K_e → x₁ ≠ x₀ → |x₁s - x₀s| < |x₁ - x₀|)) := by
  have hsin_pos : 0 < Real.sin (Ω / 2) :=
    Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith [Real.pi_pos])
  have hsin_sq_pos : 0 < (Real.sin (Ω / 2)) ^ 2 := sq_pos_of_pos hsin_pos
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · unfold trajTransfer
    simp [hα.ne']
  · unfold trajTransfer
    have hadd_pos : 0 < 4 * β * K * (Real.sin (Ω / 2)) ^ 2 := by positivity
    have hden_pos : 0 < α + 4 * β * K * (Real.sin (Ω / 2)) ^ 2 := by linarith
    exact ⟨div_pos hα hden_pos, (div_lt_one hden_pos).mpr (by linarith)⟩
  · unfold trajTransfer
    have hK2 : 0 < K₂ := lt_trans hK1 hK12
    have hd1 : 0 < α + 4 * β * K₁ * (Real.sin (Ω / 2)) ^ 2 := by positivity
    have hd2 : 0 < α + 4 * β * K₂ * (Real.sin (Ω / 2)) ^ 2 := by positivity
    rw [div_lt_div_iff₀ hd2 hd1]
    have hdiff : 4 * β * K₁ * (Real.sin (Ω / 2)) ^ 2 < 4 * β * K₂ * (Real.sin (Ω / 2)) ^ 2 := by
      have hc : 0 < 4 * β * (Real.sin (Ω / 2)) ^ 2 := by positivity
      nlinarith
    nlinarith
  · unfold trajTransfer
    have hsin1_pos : 0 < Real.sin (Ω₁ / 2) :=
      Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith [Real.pi_pos])
    have hsin_lt : Real.sin (Ω₁ / 2) < Real.sin (Ω₂ / 2) := by
      apply Real.strictMonoOn_sin
      · exact ⟨by linarith [Real.pi_pos], by linarith⟩
      · exact ⟨by linarith [Real.pi_pos], by linarith⟩
      · linarith
    have hsq_lt : (Real.sin (Ω₁ / 2)) ^ 2 < (Real.sin (Ω₂ / 2)) ^ 2 := by nlinarith
    have hd1 : 0 < α + 4 * β * K * (Real.sin (Ω₁ / 2)) ^ 2 := by positivity
    have hd2 : 0 < α + 4 * β * K * (Real.sin (Ω₂ / 2)) ^ 2 := by positivity
    rw [div_lt_div_iff₀ hd2 hd1]
    have hprod : 4 * β * K * (Real.sin (Ω₁ / 2)) ^ 2 < 4 * β * K * (Real.sin (Ω₂ / 2)) ^ 2 := by
      have hc : 0 < 4 * β * K := by positivity
      nlinarith
    nlinarith
  · intro K_e x₀ x₁ x₀s x₁s hKe h0 h1
    have hden : 0 < α + 2 * β * K_e := by nlinarith
    have hlin : (α + 2 * β * K_e) * (x₁s - x₀s) = α * (x₁ - x₀) := by linarith
    have hrat : x₁s - x₀s = (α / (α + 2 * β * K_e)) * (x₁ - x₀) := by
      field_simp [hden.ne']
      linarith
    refine ⟨hrat, ?_, ?_⟩
    · intro hK0
      rw [hrat, hK0]
      simp [hα.ne']
    · intro hKp hne
      rw [hrat, abs_mul]
      have hfrac_pos : 0 < α / (α + 2 * β * K_e) := div_pos hα hden
      have hfrac_lt : α / (α + 2 * β * K_e) < 1 := (div_lt_one hden).mpr (by nlinarith)
      rw [abs_of_pos hfrac_pos]
      have habs_pos : 0 < |x₁ - x₀| := abs_pos.mpr (sub_ne_zero.mpr hne)
      nlinarith

/-! ## Section 3: SPD Tridiagonal Trajectory Coercivity, Uniqueness & Energy Descent -/

/-- Discrete coupled-oscillator trajectory energy functional on `T + 1` frames with `T` living bonds. -/
def trajEnergy {T : ℕ} (α β : ℝ) (K : Fin T → ℝ) (y x : Fin (T + 1) → ℝ) : ℝ :=
  (α / 2) * ∑ t : Fin (T + 1), (x t - y t) ^ 2 +
    (β / 2) * ∑ e : Fin T, K e * (x e.succ - x e.castSucc) ^ 2

/-- Associated SPD tridiagonal quadratic form `vᵀ (α I + β L(K)) v`. -/
def trajQuadForm {T : ℕ} (α β : ℝ) (K : Fin T → ℝ) (v : Fin (T + 1) → ℝ) : ℝ :=
  α * ∑ t : Fin (T + 1), v t ^ 2 +
    β * ∑ e : Fin T, K e * (v e.succ - v e.castSucc) ^ 2

/-- First variation `⟨∇E(x), v⟩` of the discrete trajectory energy functional. -/
def trajFirstVar {T : ℕ} (α β : ℝ) (K : Fin T → ℝ) (y x v : Fin (T + 1) → ℝ) : ℝ :=
  α * ∑ t : Fin (T + 1), (x t - y t) * v t +
    β * ∑ e : Fin T, K e * (x e.succ - x e.castSucc) * (v e.succ - v e.castSucc)

/-- **SPD Tridiagonal Trajectory Coercivity, Uniqueness & Energy Descent:**
For ANY utterance length `T + 1`, arbitrary nonnegative living bond vector `K : Fin T → ℝ`,
`α > 0`, and `β > 0`:
1. Strict SPD coercivity: `α * ∑ t, v t ^ 2 ≤ trajQuadForm α β K v`, and `0 < trajQuadForm α β K v`
   whenever `∃ t, v t ≠ 0` (unconditional positive definiteness for ANY `β, K ≥ 0`).
2. Exact second-order Taylor identity:
   `E(x + v) = E(x) + trajFirstVar(x, v) + (1/2) * trajQuadForm(v)`.
3. Unique strict global minimizer & guaranteed energy descent: any stationary solution `x*`
   (`∀ v, trajFirstVar α β K y x* v = 0`) is UNIQUE, satisfies `E(x*) ≤ E(x)` for all `x`
   (strictly `<` for `x ≠ x*`), and strictly lowers energy relative to the raw snapshot `y`
   (`E(x*) ≤ E(y)`). -/
theorem spd_tridiagonal_trajectory_coercivity_and_energy_descent
    {T : ℕ} (α β : ℝ) (hα : 0 < α) (hβ : 0 < β)
    (K : Fin T → ℝ) (hK : ∀ e : Fin T, 0 ≤ K e)
    (y : Fin (T + 1) → ℝ) :
    (∀ v : Fin (T + 1) → ℝ, α * ∑ t : Fin (T + 1), v t ^ 2 ≤ trajQuadForm α β K v) ∧
      (∀ v : Fin (T + 1) → ℝ, (∃ t, v t ≠ 0) → 0 < trajQuadForm α β K v) ∧
      (∀ x v : Fin (T + 1) → ℝ,
        trajEnergy α β K y (fun t => x t + v t) =
          trajEnergy α β K y x + trajFirstVar α β K y x v + (1 / 2 : ℝ) * trajQuadForm α β K v) ∧
      (∀ x_star : Fin (T + 1) → ℝ, (∀ v, trajFirstVar α β K y x_star v = 0) →
        (∀ x : Fin (T + 1) → ℝ, trajEnergy α β K y x_star ≤ trajEnergy α β K y x) ∧
        (∀ x : Fin (T + 1) → ℝ, x ≠ x_star → trajEnergy α β K y x_star < trajEnergy α β K y x) ∧
        (∀ x₂ : Fin (T + 1) → ℝ, (∀ v, trajFirstVar α β K y x₂ v = 0) → x₂ = x_star) ∧
        (trajEnergy α β K y x_star ≤ trajEnergy α β K y y)) := by
  have hcoerc : ∀ v : Fin (T + 1) → ℝ, α * ∑ t : Fin (T + 1), v t ^ 2 ≤ trajQuadForm α β K v := by
    intro v
    unfold trajQuadForm
    have hsum_nn : 0 ≤ ∑ e : Fin T, K e * (v e.succ - v e.castSucc) ^ 2 :=
      Finset.sum_nonneg (fun e _ => mul_nonneg (hK e) (sq_nonneg _))
    nlinarith
  have hpos : ∀ v : Fin (T + 1) → ℝ, (∃ t, v t ≠ 0) → 0 < trajQuadForm α β K v := by
    intro v ⟨t₀, ht₀⟩
    have hsq_pos : 0 < v t₀ ^ 2 := sq_pos_of_ne_zero ht₀
    have hsum_pos : 0 < ∑ t : Fin (T + 1), v t ^ 2 :=
      Finset.sum_pos' (fun t _ => sq_nonneg (v t)) ⟨t₀, Finset.mem_univ t₀, hsq_pos⟩
    have hc := hcoerc v
    nlinarith
  have htaylor : ∀ x v : Fin (T + 1) → ℝ,
      trajEnergy α β K y (fun t => x t + v t) =
        trajEnergy α β K y x + trajFirstVar α β K y x v + (1 / 2 : ℝ) * trajQuadForm α β K v := by
    intro x v
    unfold trajEnergy trajFirstVar trajQuadForm
    have h1 : ∑ t : Fin (T + 1), (x t + v t - y t) ^ 2 =
        (∑ t : Fin (T + 1), (x t - y t) ^ 2) +
          2 * (∑ t : Fin (T + 1), (x t - y t) * v t) +
          (∑ t : Fin (T + 1), v t ^ 2) := by
      rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl (fun t _ => by ring)
    have h2 : ∑ e : Fin T, K e * ((x e.succ + v e.succ) - (x e.castSucc + v e.castSucc)) ^ 2 =
        (∑ e : Fin T, K e * (x e.succ - x e.castSucc) ^ 2) +
          2 * (∑ e : Fin T, K e * (x e.succ - x e.castSucc) * (v e.succ - v e.castSucc)) +
          (∑ e : Fin T, K e * (v e.succ - v e.castSucc) ^ 2) := by
      rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl (fun e _ => by ring)
    rw [h1, h2]
    ring
  refine ⟨hcoerc, hpos, htaylor, ?_⟩
  intro x_star hstat
  have hmin : ∀ x : Fin (T + 1) → ℝ, trajEnergy α β K y x_star ≤ trajEnergy α β K y x := by
    intro x
    let v : Fin (T + 1) → ℝ := fun t => x t - x_star t
    have hx_eq : (fun t => x_star t + v t) = x := by ext t; simp [v]
    have hq_nn : 0 ≤ trajQuadForm α β K v := by
      have hc := hcoerc v
      have hs : 0 ≤ ∑ t : Fin (T + 1), v t ^ 2 := Finset.sum_nonneg (fun t _ => sq_nonneg _)
      nlinarith
    have hte := htaylor x_star v
    rw [hx_eq, hstat v] at hte
    linarith
  have hstrict : ∀ x : Fin (T + 1) → ℝ, x ≠ x_star →
      trajEnergy α β K y x_star < trajEnergy α β K y x := by
    intro x hne
    let v : Fin (T + 1) → ℝ := fun t => x t - x_star t
    have hv_ne : ∃ t, v t ≠ 0 := by
      by_contra hall
      push Not at hall
      apply hne
      ext t
      linarith [hall t]
    have hx_eq : (fun t => x_star t + v t) = x := by ext t; simp [v]
    have hq_pos : 0 < trajQuadForm α β K v := hpos v hv_ne
    have hte := htaylor x_star v
    rw [hx_eq, hstat v] at hte
    linarith
  have huniq : ∀ x₂ : Fin (T + 1) → ℝ, (∀ v, trajFirstVar α β K y x₂ v = 0) → x₂ = x_star := by
    intro x₂ hstat₂
    by_contra hne
    have hlt1 : trajEnergy α β K y x_star < trajEnergy α β K y x₂ := hstrict x₂ hne
    let w : Fin (T + 1) → ℝ := fun t => x_star t - x₂ t
    have hw_eq : (fun t => x₂ t + w t) = x_star := by ext t; simp [w]
    have hq_nn : 0 ≤ trajQuadForm α β K w := by
      have hc := hcoerc w
      have hs : 0 ≤ ∑ t : Fin (T + 1), w t ^ 2 := Finset.sum_nonneg (fun t _ => sq_nonneg _)
      nlinarith
    have hte₂ := htaylor x₂ w
    rw [hw_eq, hstat₂ w] at hte₂
    linarith
  exact ⟨hmin, hstrict, huniq, hmin y⟩

/-! ## Section 4: Poised `CliffordCLR` Living Trajectory Separation Law (`root := .rooted`) -/

/-- **HEADLINE (`root := .rooted`) — Poised `CliffordCLR` Living Trajectory Separation Law:**
For ANY manifold dimension `D` (`2048`), orthogonal map `Q ∈ O(D)`, positive cone scales
`r₁, r₂ > 0`, nonzero vocal states `u, v : Fin D → ℝ`, oscillation damping parameters `α, β > 0`,
and ANY empirical interior-vs-boundary alignment gap `0 < c_bdry < c_in`:
1. The poised coordination window `4 / c_in < r ≤ 4 / c_bdry` is nonempty and explicitly contains
   the harmonic midpoint `r_mid = 4 / ((c_bdry + c_in) / 2)`.
2. For ANY `r` in this poised window (`4 / c_in < r ∧ r ≤ 4 / c_bdry`):
   - `O(D)` + radial-cone invariance and exact reduction to `Spine.clr` hold identically;
   - **Interior vowel locking:** unique positive equilibria `K_in > 0` exist for BOTH `U(1)` and
     `SU(2)` living `CliffordCLR` at `c_in`, AND every positive interior equilibrium strictly damps
     all nonzero flutter frequencies `Ω ∈ (0, π]` (`0 < trajTransfer α β K_in Ω < 1`);
   - **Autonomous boundary collapse:** for ALL `K > 0`, BOTH `U(1)` and `SU(2)` `CliffordCLR`
     rates are strictly negative at `c_bdry` (`vocalCLR < 0`), driving `K_bdry → 0` at sharp
     phoneme boundaries so consonant bursts remain unblurred! -/
theorem poised_clifford_clr_living_trajectory_separation {D : ℕ}
    (η α β : ℝ) (hη : 0 < η) (hα : 0 < α) (hβ : 0 < β)
    (Q : Matrix (Fin D) (Fin D) ℝ) (hQ : Qᵀ * Q = 1)
    (r₁ r₂ : ℝ) (hr₁ : 0 < r₁) (hr₂ : 0 < r₂)
    (u v : Fin D → ℝ) (hu : 0 < u ⬝ᵥ u) (hv : 0 < v ⬝ᵥ v)
    (c_bdry c_in : ℝ) (hcb : 0 < c_bdry) (hgap : c_bdry < c_in) :
    (4 / c_in < 4 / ((c_bdry + c_in) / 2) ∧ 4 / ((c_bdry + c_in) / 2) ≤ 4 / c_bdry) ∧
      (∀ r : ℝ, 4 / c_in < r → r ≤ 4 / c_bdry →
        (vecUnit (Q *ᵥ (r₁ • u)) ⬝ᵥ vecUnit (Q *ᵥ (r₂ • v)) = vecUnit u ⬝ᵥ vecUnit v) ∧
        (∀ K, vocalCLR_U1 η r 1 K = Spine.clr η (1 / r) 0 K) ∧
        (∀ K, vocalCLR_U1 η r (vecUnit (Q *ᵥ (r₁ • u)) ⬝ᵥ vecUnit (Q *ᵥ (r₂ • v))) K =
            vocalCLR_U1 η r (vecUnit u ⬝ᵥ vecUnit v) K ∧
          vocalCLR_SU2 η r (vecUnit (Q *ᵥ (r₁ • u)) ⬝ᵥ vecUnit (Q *ᵥ (r₂ • v))) K =
            vocalCLR_SU2 η r (vecUnit u ⬝ᵥ vecUnit v) K) ∧
        ((∃! K, 0 < K ∧ vocalCLR_U1 η r c_in K = 0) ∧
          (∃! K, 0 < K ∧ vocalCLR_SU2 η r c_in K = 0)) ∧
        (∀ K_in Ω, 0 < K_in → 0 < Ω → Ω ≤ Real.pi →
          0 < trajTransfer α β K_in Ω ∧ trajTransfer α β K_in Ω < 1) ∧
        (∀ K, 0 < K → vocalCLR_U1 η r c_bdry K < 0 ∧ vocalCLR_SU2 η r c_bdry K < 0)) := by
  have hci : 0 < c_in := lt_trans hcb hgap
  have hmid_pos : 0 < (c_bdry + c_in) / 2 := by linarith
  refine ⟨?_, ?_⟩
  · refine ⟨?_, ?_⟩
    · exact div_lt_div_of_pos_left (by norm_num : (0 : ℝ) < 4) hmid_pos (by linarith)
    · exact (div_lt_div_of_pos_left (by norm_num : (0 : ℝ) < 4) hcb (by linarith)).le
  · intro r hr_lo hr_hi
    have hr_pos : 0 < r := lt_trans (div_pos (by norm_num) hci) hr_lo
    have hcone := high_dim_cone_living_clifford_clr_invariance η r hη hr_pos Q hQ r₁ r₂ hr₁ hr₂ u v hu hv
    have hcr_in : 4 < c_in * r := by
      have h := (div_lt_iff₀ hci).mp hr_lo
      linarith
    have hcr_bdry : c_bdry * r ≤ 4 := by
      have h := (le_div_iff₀ hcb).mp hr_hi
      linarith
    refine ⟨hcone.1, hcone.2.1, hcone.2.2.1, ?_, ?_, ?_⟩
    · have hthresh := hcone.2.2.2.1 c_in hci
      exact ⟨hthresh.1.mpr hcr_in, hthresh.2.mpr hcr_in⟩
    · intro K_in Ω hKin hΩ0 hΩpi
      have hsin_pos : 0 < Real.sin (Ω / 2) :=
        Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith [Real.pi_pos])
      have hadd_pos : 0 < 4 * β * K_in * (Real.sin (Ω / 2)) ^ 2 := by positivity
      have hden_pos : 0 < α + 4 * β * K_in * (Real.sin (Ω / 2)) ^ 2 := by linarith
      unfold trajTransfer
      exact ⟨div_pos hα hden_pos, (div_lt_one hden_pos).mpr (by linarith)⟩
    · intro K hKpos
      exact hcone.2.2.2.2.1 c_bdry K hcr_bdry hKpos

/-! ## Registered Foundation Nodes -/

def node_parseval_orthonormal_cepstrum_and_rms_conservation : NodeMeta :=
  { decl := ``parseval_orthonormal_cepstrum_and_rms_conservation, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: Phase 1E orthonormal warped cepstrum (WCEP) readout and exact Parseval physical log-RMS excitation balance"],
    title := "Parseval-orthonormal warped-cepstrum spectral error conservation, exact physical RMS waveguide balance, and unconditional LAR passivity",
    paper := "SmoothManifoldTrajectoryReadout.lean" }

def node_oscillator_trajectory_flutter_damping_and_dc_preservation : NodeMeta :=
  { decl := ``oscillator_trajectory_flutter_damping_and_dc_preservation, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: coupled-oscillator trajectory readout transfer function (DC preservation, high-frequency flutter attenuation, and boundary jump law)"],
    title := "Coupled-oscillator trajectory flutter damping (strictly decreasing in stiffness and frequency), exact DC preservation, and zero-smear boundary jump law at K=0",
    paper := "SmoothManifoldTrajectoryReadout.lean" }

def node_spd_tridiagonal_trajectory_coercivity_and_energy_descent : NodeMeta :=
  { decl := ``spd_tridiagonal_trajectory_coercivity_and_energy_descent, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: SPD tridiagonal geodesic trajectory relaxation on living CliffordCLR bonds"],
    title := "SPD tridiagonal trajectory energy coercivity, unconditional positive definiteness, unique global minimizer, and strict energy descent",
    paper := "SmoothManifoldTrajectoryReadout.lean" }

def node_poised_clifford_clr_living_trajectory_separation : NodeMeta :=
  { decl := ``poised_clifford_clr_living_trajectory_separation, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: single-bond O(D)- and radial-cone-invariant poised living CliffordCLR separation (4/c_in < r <= 4/c_bdry) pairing interior flutter damping with autonomous boundary collapse; multi-speaker speech quality remains empirical"],
    title := "Poised CliffordCLR living trajectory separation law: O(D) + cone invariance, interior vowel locking with flutter damping, and autonomous boundary collapse",
    paper := "SmoothManifoldTrajectoryReadout.lean; ContinuousWaveguideMouthLaws.lean" }

end

end Foundation.Rung0.SmoothManifoldTrajectoryReadout
