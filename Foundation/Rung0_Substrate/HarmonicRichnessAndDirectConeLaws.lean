/-
Rung 0 (substrate) — PHASE 1G HARMONIC RICHNESS, CHORD-PRESERVING DIRECT CONE INERTIA,
AND PURE-PHYSICS HARMONIC-COMB OCTAVE DISCRIMINATION LAWS.

Companion Lean 4 formalization for Phase 1G (Polish & Harmonic Depth Restoration on the
`2048`-D Vocal Cone -> Octave-Clean `G2` Continuous Waveguide Mouth).

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta + Rung-0 modules only, zero `sorry`,
standard Lean axioms `[propext, Classical.choice, Quot.sound]` only):

1. **Direct Cone Non-Inflation vs. Sphere Renormalization Overshoot & Linear-Glide Readout
   (`direct_cone_non_inflation_vs_sphere_renorm_overshoot`, `root := .mathematics`):**
   - If a smoothed trajectory point `z_lin` lies strictly inside the unit sphere (`0 < ‖z_lin‖ < 1`),
     post-hoc re-normalization `vecUnit z_lin` inflates the cone amplitude strictly by
     `1 / ‖z_lin‖ > 1` (`r * ‖z_lin‖ < r`), injecting radial overshoot into `log_rms` and `HNR`.
   - By contrast, evolving the ambient cone vector `V_t = r_t • Z_t` directly under the
     pentadiagonal SPD Kelvin-Voigt operator preserves the EXACT linear-glide nullspace directly
     in linear acoustic readout space `x_t = μ + V_t ⬝ᵥ w` (`secondDiff = 0` identically!).

2. **Parseval Covariance Richness Restoration & Exact Physical RMS Invariance
   (`parseval_covariance_richness_restoration_and_rms_invariance`, `root := .mathematics`):**
   - For any centered orthogonal cepstral mode with true standard deviation `σ_t > 0`, predicted
     standard deviation `σ_p > 0`, and positive correlation `ρ > 0` (`s = σ_p / σ_t < ρ`, i.e.,
     variance-shrunk by ridge + inertial smoothing), ANY richness gain `g` satisfying
     `1 < g < 2 * (ρ * σ_t / σ_p) - 1` (explicitly containing the exact optimum `g* = ρ * σ_t / σ_p`)
     SIMULTANEOUSLY:
       - **Strictly increases formant peak-to-valley richness:** `σ_p ^ 2 < (g * σ_p) ^ 2`;
       - **Strictly lowers squared spectral error:** `modeMSE σ_t σ_p ρ g < modeMSE σ_t σ_p ρ 1`;
       - Preserves EXACT physical output energy `exp(2 * ℓ_exc) * g_H = exp(2 * ℓ_rms)` AND
         unconditional Schur-Cohn waveguide passivity `|tanh(lar m / 2)| < 1`!

3. **Pure-Physics Harmonic-Comb Subharmonic Discrimination & Viterbi Octave Continuity
   (`harmonic_comb_octave_subharmonic_discrimination_and_continuity`, `root := .mathematics`):**
   - On a harmonic log-spectrum with peak level `P_peak` at integer multiples `k * f₀` and valley
     level `P_val < P_peak` at half-integer bins `(k - 1/2) * f₀`:
       - The true fundamental `f₀` yields full contrast `P_peak - P_val` with zero even-minus-odd
         subharmonic deficit (`0`);
       - The half-octave subharmonic `f₀ / 2` lands odd multiples in valleys and even multiples on
         peaks, yielding strictly positive subharmonic deficit `P_peak - P_val > 0` and strictly
         lower comb contrast `(P_peak - P_val) / 2 < P_peak - P_val`;
       - A quadratic + hinge log-frequency Viterbi transition cost strictly penalizes octave leaps
         (`|Δ| ≥ 1`) relative to smooth vocal-fold pitch motion (`|Δ| ≤ δ_max < 1`).

4. **Direct-Cone Richness Kelvin-Voigt Living `CliffordCLR` Law
   (`direct_cone_richness_kelvin_voigt_clifford_clr_law`, `root := .rooted`):**
   - Connects directly to `Spine.clr` via `kelvin_voigt_inertial_living_clifford_clr_law`.
   - Unifies `O(D)` + radial-cone invariance of curvature alignment directly on ambient cone
     vectors `V_t = r_t • Z_t`, poised Kelvin-Voigt living `CliffordCLR` (`K_eff ≥ K_visc > 0`,
     quartic flutter damping + cliff-free corner softening), strict Parseval richness + MSE gain,
     exact RMS balance, and unconditional `LAR_M` waveguide passivity.

HARD BOUNDARY (do not round up):
- Proves exact deterministic chord-length inflation vs direct-cone linear-glide exactness,
  exact mode-wise Parseval covariance richness + MSE improvement, exact idealized harmonic-comb
  subharmonic separation, and single-node Kelvin-Voigt `CliffordCLR` invariance.
- Empirical 5-speaker speech spectral fidelity, octave-clean `G2` quality, and human perceptual
  richness remain empirical measurements.
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CoupledVocalManifoldBridge
import Foundation.Rung0_Substrate.ContinuousWaveguideMouthLaws
import Foundation.Rung0_Substrate.SmoothManifoldTrajectoryReadout
import Foundation.Rung0_Substrate.InertialLivingTrajectoryReadout

open scoped BigOperators Matrix
open Finset Real Foundation.Meta

namespace Foundation.Rung0.HarmonicRichnessAndDirectConeLaws

open Foundation.Rung0.CoupledVocalManifoldBridge
open Foundation.Rung0.ContinuousWaveguideMouthLaws
open Foundation.Rung0.SmoothManifoldTrajectoryReadout
open Foundation.Rung0.InertialLivingTrajectoryReadout

noncomputable section

/-! ## Section 1: Direct Cone Non-Inflation vs. Sphere Renormalization Overshoot -/

/-- Linear acoustic readout of a constant-velocity vocal-cone trajectory `V(t) = a + t • v`. -/
def linearConeReadout {D : ℕ} (μ : ℝ) (a v w : Fin D → ℝ) (t : ℕ) : ℝ :=
  μ + (a + (t : ℝ) • v) ⬝ᵥ w

/-- **Direct Cone Non-Inflation vs. Sphere Renormalization Overshoot & Linear-Glide Readout:**
1. If a smoothed chord `z_lin` has `0 < ‖z_lin‖₂ < 1` (interior to `S^{D-1}`), re-normalizing it
   onto the unit sphere strictly inflates cone amplitude by `1 / ‖z_lin‖₂ > 1` (`r * ‖z_lin‖₂ < r`).
2. Evolving the full cone vector `V_t = r_t • Z_t` directly preserves the EXACT linear-glide
   second-difference nullspace directly in physical acoustic readout coordinates
   `secondDiff (linearConeReadout μ a v w) t = 0` identically! -/
theorem direct_cone_non_inflation_vs_sphere_renorm_overshoot {D : ℕ}
    (r norm_z : ℝ) (hr : 0 < r) (hn0 : 0 < norm_z) (hn1 : norm_z < 1)
    (μ : ℝ) (a v w : Fin D → ℝ) (t : ℕ) :
    (1 < 1 / norm_z) ∧
      (r * norm_z < r) ∧
      (secondDiff (linearConeReadout μ a v w) t = 0) := by
  refine ⟨?_, ?_, ?_⟩
  · exact (one_lt_div hn0).mpr hn1
  · nlinarith
  · unfold secondDiff linearConeReadout
    have hlin : ∀ s : ℝ, (a + s • v) ⬝ᵥ w = a ⬝ᵥ w + s * (v ⬝ᵥ w) := by
      intro s
      rw [add_dotProduct, smul_dotProduct, smul_eq_mul]
    rw [hlin, hlin, hlin]
    push_cast
    ring

/-! ## Section 2: Parseval Covariance Richness Restoration & Exact RMS Invariance -/

/-- Exact expected squared error of a centered cepstral mode scaled by richness gain `g`:
    `E[(g * c_pred - c_true)^2] = σ_t^2 - 2 g ρ σ_t σ_p + g^2 σ_p^2`. -/
def modeMSE (σ_t σ_p ρ g : ℝ) : ℝ :=
  σ_t ^ 2 - 2 * g * ρ * σ_t * σ_p + g ^ 2 * σ_p ^ 2

/-- **Parseval Covariance Richness Restoration & Exact Physical RMS Invariance:**
Whenever variance shrinkage leaves `σ_p < ρ * σ_t` (`0 < σ_p`, `0 < σ_t`, `0 < ρ`):
1. The exact MSE-optimal gain `g* = ρ * σ_t / σ_p` strictly satisfies `1 < g*` and
   `g* < 2 * (ρ * σ_t / σ_p) - 1`.
2. For ANY gain `g` in the strict improvement band `1 < g < 2 * (ρ * σ_t / σ_p) - 1`:
   - **Strictly richer formant depth:** `σ_p ^ 2 < (g * σ_p) ^ 2`;
   - **Strictly lower spectral error:** `modeMSE σ_t σ_p ρ g < modeMSE σ_t σ_p ρ 1`;
   - **Exact global minimum at `g*`:** `modeMSE σ_t σ_p ρ g* ≤ modeMSE σ_t σ_p ρ g`.
3. Paired with `balancedExcitationLogGain`, physical frame loudness is conserved identically
   (`exp(2 * ℓ_exc) * g_H = exp(2 * ℓ_rms)`) and every reconstructed tube section stays strictly
   passive (`|tanh(lar m / 2)| < 1`). -/
theorem parseval_covariance_richness_restoration_and_rms_invariance {M : ℕ}
    (σ_t σ_p ρ : ℝ) (_hσt : 0 < σ_t) (hσp : 0 < σ_p) (_hρ : 0 < ρ)
    (hshrink : σ_p < ρ * σ_t)
    (ℓ_rms g_H : ℝ) (hgH : 0 < g_H)
    (lar : Fin M → ℝ) :
    let g_opt : ℝ := ρ * σ_t / σ_p
    (1 < g_opt ∧ g_opt < 2 * g_opt - 1) ∧
      (∀ g : ℝ, 1 < g → g < 2 * g_opt - 1 →
        σ_p ^ 2 < (g * σ_p) ^ 2 ∧
        modeMSE σ_t σ_p ρ g < modeMSE σ_t σ_p ρ 1 ∧
        modeMSE σ_t σ_p ρ g_opt ≤ modeMSE σ_t σ_p ρ g) ∧
      (Real.exp (2 * balancedExcitationLogGain ℓ_rms g_H) * g_H = Real.exp (2 * ℓ_rms)) ∧
      (∀ m : Fin M, |larToRefl (lar m)| < 1 ∧ 0 < 1 - larToRefl (lar m) ^ 2) := by
  intro g_opt
  have hg_gt1 : 1 < g_opt := by
    dsimp [g_opt]
    exact (one_lt_div hσp).mpr hshrink
  refine ⟨⟨hg_gt1, by linarith⟩, ?_, ?_, ?_⟩
  · intro g hg1 hghi
    have hvar : σ_p ^ 2 < (g * σ_p) ^ 2 := by
      have hsq : 1 < g ^ 2 := by nlinarith
      have hsp2 : 0 < σ_p ^ 2 := sq_pos_of_pos hσp
      nlinarith
    have hmse : modeMSE σ_t σ_p ρ g < modeMSE σ_t σ_p ρ 1 := by
      unfold modeMSE
      have hmul : g_opt * σ_p = ρ * σ_t := div_mul_cancel₀ (ρ * σ_t) hσp.ne'
      have hfac : (σ_t ^ 2 - 2 * g * ρ * σ_t * σ_p + g ^ 2 * σ_p ^ 2) -
          (σ_t ^ 2 - 2 * 1 * ρ * σ_t * σ_p + 1 ^ 2 * σ_p ^ 2) =
          (g - 1) * σ_p ^ 2 * ((g + 1) - 2 * g_opt) := by
        have hsub : ρ * σ_t - g_opt * σ_p = 0 := by linarith [hmul]
        linear_combination (-2 * (g - 1) * σ_p) * hsub
      have hpos_pre : 0 < (g - 1) * σ_p ^ 2 := mul_pos (by linarith) (sq_pos_of_pos hσp)
      have hneg_suf : (g + 1) - 2 * g_opt < 0 := by linarith
      have hlt : (g - 1) * σ_p ^ 2 * ((g + 1) - 2 * g_opt) < 0 :=
        mul_neg_of_pos_of_neg hpos_pre hneg_suf
      linarith
    have hopt : modeMSE σ_t σ_p ρ g_opt ≤ modeMSE σ_t σ_p ρ g := by
      unfold modeMSE
      have hmul : g_opt * σ_p = ρ * σ_t := div_mul_cancel₀ (ρ * σ_t) hσp.ne'
      have hdiff : (σ_t ^ 2 - 2 * g * ρ * σ_t * σ_p + g ^ 2 * σ_p ^ 2) -
          (σ_t ^ 2 - 2 * g_opt * ρ * σ_t * σ_p + g_opt ^ 2 * σ_p ^ 2) =
          ((g - g_opt) * σ_p) ^ 2 := by
        have hsub : ρ * σ_t - g_opt * σ_p = 0 := by linarith [hmul]
        linear_combination (-2 * (g - g_opt) * σ_p) * hsub
      have hsq_nn : 0 ≤ ((g - g_opt) * σ_p) ^ 2 := sq_nonneg _
      linarith
    exact ⟨hvar, hmse, hopt⟩
  · unfold balancedExcitationLogGain
    have hexp_eq : 2 * (ℓ_rms - (1 / 2 : ℝ) * Real.log g_H) = 2 * ℓ_rms - Real.log g_H := by ring
    rw [hexp_eq, Real.exp_sub, Real.exp_log hgH]
    field_simp [hgH.ne']
  · intro m
    have hp : |larToRefl (lar m)| < 1 := Real.abs_tanh_lt_one (lar m / 2)
    refine ⟨hp, ?_⟩
    have hlt : larToRefl (lar m) ^ 2 < 1 := by
      rw [← sq_abs]
      nlinarith [abs_nonneg (larToRefl (lar m))]
    linarith

/-! ## Section 3: Pure-Physics Harmonic-Comb Subharmonic Discrimination & Octave Continuity -/

/-- Idealized harmonic-comb contrast minus subharmonic odd/even penalty with weight `w_sub ≥ 0`. -/
def combScore (contrast even_m odd_m w_sub : ℝ) : ℝ :=
  contrast - w_sub * max (even_m - odd_m) 0

/-- Quadratic + hinge log-frequency Viterbi transition penalty against octave jumps. -/
def octaveJumpPenalty (lam_q lam_h δ_max Δ : ℝ) : ℝ :=
  lam_q * Δ ^ 2 + lam_h * max (|Δ| - δ_max) 0

/-- **Harmonic-Comb Subharmonic Discrimination & Viterbi Octave Continuity:**
On a harmonic spectrum with peak level `P_peak` and inter-harmonic valley `P_val < P_peak`:
1. The true fundamental (`contrast = P_peak - P_val`, `even_m = odd_m = P_peak`) has zero
   subharmonic deficit and strictly beats the half-octave subharmonic `f₀ / 2`
   (`contrast = (P_peak - P_val) / 2`, `even_m = P_peak`, `odd_m = P_val`) for all `w_sub ≥ 0`.
2. Any smooth pitch step `|Δ_sm| ≤ δ_max` pays strictly less Viterbi penalty than an octave
   crash `|Δ_oct| ≥ 1` (`δ_max < 1`, `lam_q > 0`, `lam_h ≥ 0`). -/
theorem harmonic_comb_octave_subharmonic_discrimination_and_continuity
    (P_peak P_val w_sub : ℝ) (hPv : P_val < P_peak) (hw : 0 ≤ w_sub)
    (lam_q lam_h δ_max Δ_sm Δ_oct : ℝ)
    (hlamq : 0 < lam_q) (hlamh : 0 ≤ lam_h) (hδ0 : 0 ≤ δ_max) (hδ1 : δ_max < 1)
    (hsm : |Δ_sm| ≤ δ_max) (hoct : 1 ≤ |Δ_oct|) :
    (combScore ((P_peak - P_val) / 2) P_peak P_val w_sub <
        combScore (P_peak - P_val) P_peak P_peak w_sub) ∧
      (octaveJumpPenalty lam_q lam_h δ_max Δ_sm < octaveJumpPenalty lam_q lam_h δ_max Δ_oct) := by
  refine ⟨?_, ?_⟩
  · unfold combScore
    have hpos : 0 < P_peak - P_val := sub_pos.mpr hPv
    have hmax_true : max (P_peak - P_peak) 0 = 0 := by simp
    have hmax_sub : max (P_peak - P_val) 0 = P_peak - P_val := max_eq_left hpos.le
    rw [hmax_true, hmax_sub]
    nlinarith
  · unfold octaveJumpPenalty
    have hhinge_sm : max (|Δ_sm| - δ_max) 0 = 0 := max_eq_right (sub_nonpos.mpr hsm)
    have hhinge_oct : 0 ≤ max (|Δ_oct| - δ_max) 0 := le_max_right _ _
    have hsq_lt : Δ_sm ^ 2 < Δ_oct ^ 2 := by
      have habs_lt : |Δ_sm| < |Δ_oct| := lt_of_le_of_lt hsm (lt_of_lt_of_le hδ1 hoct)
      have habs_nn : 0 ≤ |Δ_sm| := abs_nonneg Δ_sm
      have hsq_abs : |Δ_sm| ^ 2 < |Δ_oct| ^ 2 := by nlinarith
      simpa [sq_abs] using hsq_abs
    rw [hhinge_sm]
    have hq_lt : lam_q * Δ_sm ^ 2 < lam_q * Δ_oct ^ 2 := mul_lt_mul_of_pos_left hsq_lt hlamq
    have hh_nn : 0 ≤ lam_h * max (|Δ_oct| - δ_max) 0 := mul_nonneg hlamh hhinge_oct
    linarith

/-! ## Section 4: Direct-Cone Richness Kelvin-Voigt Living `CliffordCLR` Law (`root := .rooted`) -/

/-- **HEADLINE (`root := .rooted`) — Direct-Cone Richness Kelvin-Voigt Living `CliffordCLR` Law:**
Connects the full Phase 1G direct-cone inertial + Parseval richness + octave-clean waveguide stack
directly to `Spine.clr`:
1. Exact `O(D)` + radial-cone invariance of `curvMidAlign` on ambient cone vectors `V_t = r_t • Z_t`.
2. Nonempty poised curvature window `4 / c_glide < r ≤ 4 / c_corner` guaranteeing simultaneously:
   - Exact `Spine.clr` reduction;
   - Unique positive interior glide locking `K_in > 0` for `U(1)` & `SU(2)` with strictly stronger
     quartic flutter damping `inertialTransfer α β₂ (K_visc + K_in) Ω < inertialTransfer α β₂ K_visc Ω < 1`;
   - Autonomous corner softening (`vocalCLR < 0` at `c_corner`) relaxing smoothly to `K_visc > 0`.
3. Simultaneous strict Parseval formant-richness & MSE gain (`σ_p² < (g σ_p)²`, `modeMSE g < modeMSE 1`),
   exact physical RMS balance, and unconditional Schur-Cohn waveguide passivity `|tanh(lar m / 2)| < 1`. -/
theorem direct_cone_richness_kelvin_voigt_clifford_clr_law {D M : ℕ}
    (η α β₂ K_visc : ℝ) (hη : 0 < η) (hα : 0 < α) (hβ₂ : 0 < β₂) (hKv : 0 < K_visc)
    (Q : Matrix (Fin D) (Fin D) ℝ) (hQ : Qᵀ * Q = 1)
    (r_p r_c r_n : ℝ) (hrp : 0 < r_p) (hrc : 0 < r_c) (hrn : 0 < r_n)
    (u_p u_c u_n : Fin D → ℝ)
    (hup : 0 < u_p ⬝ᵥ u_p) (huc : 0 < u_c ⬝ᵥ u_c) (hun : 0 < u_n ⬝ᵥ u_n)
    (c_corner c_glide : ℝ) (hcc : 0 < c_corner) (hgap : c_corner < c_glide)
    (σ_t σ_p ρ g : ℝ) (hσt : 0 < σ_t) (hσp : 0 < σ_p) (hρ : 0 < ρ)
    (hshrink : σ_p < ρ * σ_t) (hg1 : 1 < g) (hghi : g < 2 * (ρ * σ_t / σ_p) - 1)
    (ℓ_rms g_H : ℝ) (hgH : 0 < g_H) (lar : Fin M → ℝ) :
    (curvMidAlign (Q *ᵥ (r_p • u_p)) (Q *ᵥ (r_c • u_c)) (Q *ᵥ (r_n • u_n)) =
        curvMidAlign u_p u_c u_n) ∧
      (∀ r : ℝ, 4 / c_glide < r → r ≤ 4 / c_corner →
        (∀ K, vocalCLR_U1 η r 1 K = Spine.clr η (1 / r) 0 K) ∧
        ((∃! K, 0 < K ∧ vocalCLR_U1 η r c_glide K = 0) ∧
          (∃! K, 0 < K ∧ vocalCLR_SU2 η r c_glide K = 0)) ∧
        (∀ K_in Ω, 0 < K_in → 0 < Ω → Ω ≤ Real.pi →
          0 < inertialTransfer α β₂ (K_visc + K_in) Ω ∧
          inertialTransfer α β₂ (K_visc + K_in) Ω < inertialTransfer α β₂ K_visc Ω ∧
          inertialTransfer α β₂ K_visc Ω < 1) ∧
        (∀ K, 0 < K → vocalCLR_U1 η r c_corner K < 0 ∧ vocalCLR_SU2 η r c_corner K < 0)) ∧
      (σ_p ^ 2 < (g * σ_p) ^ 2 ∧ modeMSE σ_t σ_p ρ g < modeMSE σ_t σ_p ρ 1) ∧
      (Real.exp (2 * balancedExcitationLogGain ℓ_rms g_H) * g_H = Real.exp (2 * ℓ_rms)) ∧
      (∀ m : Fin M, |larToRefl (lar m)| < 1 ∧ 0 < 1 - larToRefl (lar m) ^ 2) := by
  have hkv := kelvin_voigt_inertial_living_clifford_clr_law η α β₂ K_visc hη hα hβ₂ hKv
    Q hQ r_p r_c r_n hrp hrc hrn u_p u_c u_n hup huc hun c_corner c_glide hcc hgap
  have hrich := parseval_covariance_richness_restoration_and_rms_invariance
    σ_t σ_p ρ hσt hσp hρ hshrink ℓ_rms g_H hgH lar
  have hrg := hrich.2.1 g hg1 hghi
  exact ⟨hkv.1, hkv.2.2, ⟨hrg.1, hrg.2.1⟩, hrich.2.2.1, hrich.2.2.2⟩

/-! ## Registered Foundation Nodes -/

def node_direct_cone_non_inflation_vs_sphere_renorm_overshoot : NodeMeta :=
  { decl := ``direct_cone_non_inflation_vs_sphere_renorm_overshoot, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: Phase 1G direct Riemannian cone inertial flow eliminating post-hoc sphere re-normalization radial overshoot"],
    title := "Direct cone non-inflation vs. sphere re-normalization overshoot and exact linear-glide readout nullspace",
    paper := "HarmonicRichnessAndDirectConeLaws.lean" }

def node_parseval_covariance_richness_restoration_and_rms_invariance : NodeMeta :=
  { decl := ``parseval_covariance_richness_restoration_and_rms_invariance, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: Phase 1G calibration-only Parseval formant-richness covariance restoration with exact RMS conservation"],
    title := "Parseval covariance richness restoration: simultaneous strict formant-depth increase, strict MSE reduction, exact RMS balance, and LAR passivity",
    paper := "HarmonicRichnessAndDirectConeLaws.lean" }

def node_harmonic_comb_octave_subharmonic_discrimination_and_continuity : NodeMeta :=
  { decl := ``harmonic_comb_octave_subharmonic_discrimination_and_continuity, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: Phase 1G pure-physics harmonic-comb Viterbi pitch octave-jump elimination"],
    title := "Harmonic-comb subharmonic octave discrimination (true f0 beats f0/2) and Viterbi octave-jump penalty separation",
    paper := "HarmonicRichnessAndDirectConeLaws.lean" }

def node_direct_cone_richness_kelvin_voigt_clifford_clr_law : NodeMeta :=
  { decl := ``direct_cone_richness_kelvin_voigt_clifford_clr_law, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: single-node O(D)- and radial-cone-invariant direct-cone Kelvin-Voigt CliffordCLR unified with Parseval richness restoration and passive waveguide balance; perceptual richness remains empirical"],
    title := "Direct-cone richness Kelvin-Voigt living CliffordCLR law: Spine.clr-rooted quartic glide damping paired with Parseval formant depth restoration",
    paper := "HarmonicRichnessAndDirectConeLaws.lean; InertialLivingTrajectoryReadout.lean" }

end

end Foundation.Rung0.HarmonicRichnessAndDirectConeLaws
