/-
Rung 0 (substrate) — Glottal Return-Phase & Aero-Acoustic Coupling Laws for Pure-Physics Speech Synthesis:
1. Liljencrants–Fant (LF) Return-Phase Glottal Spectral-Tilt & Bounded-Phase / Decaying-Group-Delay Law
2. Subglottal Pressure (`P_s`) → Glottal Spectral-Tilt & Corner-Frequency Monotonicity Law
3. Exact `C¹` Voicing/Noise Parseval Power Partition, Complementary Crossover & Breathiness Floor
4. Constriction Aerodynamic Reynolds-Number Turbulence Threshold & Area-Scaling Law

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta + AcousticLowSpectrumPhysics only, zero `sorry`):
1. **Liljencrants–Fant (LF) Return-Phase Glottal Spectral-Tilt & Bounded Group Delay:**
   - `lfReturnPower_pos`, `lfReturnPower_le_one`, `lfReturnPower_zero_eq_one`,
     `lfReturnPower_ta_zero_eq_one`, `lfReturnPower_normSq_eq`:
     The return-phase power transfer `lfReturnPower ta ω = 1 / (1 + (ω * ta)²)` equals the exact
     squared modulus `‖(1 + i ω ta)⁻¹‖²`, lies strictly in `(0, 1]`, and equals `1` at DC (`ω = 0`)
     or instantaneous return (`ta = 0`).
   - `lfReturnPower_strictAntiOn_freq`, `lfReturnPower_strictAntiOn_ta`,
     `lfReturnPower_cutoff_half`:
     `lfReturnPower` is strictly decreasing in frequency `ω ≥ 0` (for `ta > 0`), strictly decreasing
     in return time `ta ≥ 0` (for `ω > 0`), and attains exact `-3 dB` half-power `1 / 2` at the
     corner frequency `ω = 1 / ta`.
   - `lfReturnPhase_mem_Ioc`, `lfReturnPhase_abs_lt_pi_div_two`, `lfReturnPhase_hasDerivAt`,
     `lfReturnGroupDelay_eq_neg_deriv`, `lfReturnGroupDelay_bounds`,
     `lfReturnGroupDelay_strictAntiOn`, `lfReturnGroupDelay_tendsto_zero`:
     The LF return phase `lfReturnPhase ta ω = -arctan(ω * ta)` is uniformly bounded in `(-π/2, 0]`
     for `ω * ta ≥ 0` (and in `(-π/2, π/2)` everywhere), has exact derivative
     `-ta / (1 + (ω * ta)²)` everywhere, and yields a strictly positive, strictly decreasing group
     delay `τ_g(ω) = ta / (1 + (ω * ta)²) ∈ (0, ta]` that decays to `0` as `ω → ∞` (contrasting
     with quadratic chirp phase `quadraticPhase_groupDelay_unbounded`, whose group delay grows
     linearly without bound).
2. **Subglottal Pressure (`P_s`) → Glottal Spectral-Tilt Monotonicity Law:**
   - `lfReturnPower_tiltRatio_strictAntiOn_ta`:
     For any `0 < ω_lo < ω_hi`, the high-to-low spectral tilt ratio
     `lfReturnPower ta ω_hi / lfReturnPower ta ω_lo` is strictly decreasing in `ta ≥ 0`.
   - `subglottal_pressure_increases_lfPower`, `subglottal_pressure_increases_cutoff_freq`,
     `subglottal_pressure_increases_spectral_tilt_ratio`, `subglottal_pressure_reduces_phase_lag`:
     For any strictly decreasing positive return-time response `taOfPressure : ℝ → ℝ` on `(0, ∞)`,
     raising subglottal pressure `0 < P₁ < P₂` strictly increases high-frequency glottal harmonic
     power `lfReturnPower (taOfPressure P₁) ω < lfReturnPower (taOfPressure P₂) ω` for every `ω > 0`,
     strictly increases the `-3 dB` cutoff frequency `1 / taOfPressure P`, strictly boosts the
     high-to-low spectral tilt ratio `lfReturnPower ... ω_hi / lfReturnPower ... ω_lo` for all
     `0 < ω_lo < ω_hi`, and strictly reduces return-phase lag `|lfReturnPhase ... ω|`.
3. **Exact `C¹` Voicing/Noise Parseval Power Partition & Complementary Crossover:**
   - `clampedSmoothstep_mem_Icc`, `clampedSmoothstep_mono`:
     Reusing `clampedSmoothstep` from `AcousticLowSpectrumPhysics`, proves `0 ≤ clampedSmoothstep u ≤ 1`
     and global monotonicity for all `u ∈ ℝ`.
   - `voicingWeight_contDiff_one`, `voicingWeight_boundary_values`,
     `voicingWeight_noiseComplement_parseval`, `uncorrelated_voicing_noise_power_invariant`:
     `voicingWeight u = clampedSmoothstep u` is globally `C¹`, pairs with
     `noiseComplement u = √(1 - (clampedSmoothstep u)²)` to conserve exact unit Parseval power
     `(voicingWeight u)² + (noiseComplement u)² = 1` everywhere, and preserves total squared norm
     identically for any orthogonal equal-energy voiced/noise basis signals.
   - `crossover_parseval_partition`, `crossover_breathiness_floor_bounds`:
     The complementary amplitude crossover `w_harm u = √(1 - s(u))`, `w_noise u = √(s(u))` obeys
     exact unit Parseval partition `w_harm(u)² + w_noise(u)² = 1`, and adding a breathiness floor
     `b ∈ [0, 1]` keeps total noise power `s(u) + (1 - s(u)) b² ∈ [b², 1] ⊆ [0, 1]`.
4. **Constriction Aerodynamic Reynolds-Number Turbulence Law:**
   - `constrictionReynolds_pos`, `constrictionReynolds_strictAntiOn_area`,
     `constrictionReynolds_strictMono_flow`, `constrictionReynolds_quarter_area_doubles`:
     For positive volume flow `U > 0` and kinematic viscosity `ν > 0`, the constriction Reynolds
     number `Re(U, ν, A_min) = U / (ν √A_min)` is strictly positive, strictly antitone in minimal
     constriction area `A_min > 0`, strictly monotone in flow `U`, and exactly doubles when
     `A_min ↦ A_min / 4` (halving hydraulic diameter).
   - `constrictionReynolds_gt_threshold_iff`, `constrictionReynolds_ge_threshold_iff`,
     `turbulenceExcess_pos_iff`:
     `Re` exceeds any critical turbulence threshold `Re_crit > 0` iff
     `A_min < (U / (ν * Re_crit))²` (and `≥ Re_crit` iff `A_min ≤ (U / (ν * Re_crit))²`), giving
     exact necessary and sufficient aerodynamic onset criteria for positive `turbulenceExcess`.

HARD BOUNDARY (do not round up):
- Proves exact deterministic calculus, order, inner-product, and algebraic laws of the idealized
  LF return-phase filter, subglottal tilt map, `C¹` smoothstep power partition, and scalar
  constriction Reynolds-number threshold defined below.
- Family 1 models the single-pole LF return-phase spectral-tilt factor `H_g(ω; t_a) = (1 + i ω t_a)⁻¹`
  with its exact power `1 / (1 + (ω t_a)²)` and phase `-arctan(ω t_a)`; it does NOT formalize the
  full 4-parameter time-domain LF glottal flow derivative (`E_e, t_p, t_e, t_a`), open-quotient
  spectral zeros, or discrete bilinear/impulse-invariant warping error.
- Family 2 assumes as an explicit hypothesis that return time `taOfPressure` is positive and
  strictly decreasing with subglottal pressure `P_s > 0` (the classical biomechanical loud-voice
  abrupt-closure law); full vocal-fold myoelastic-aerodynamic fluid-structure PDEs and empirical
  speaker-dependent `t_a(P_s)` calibration curves are outside theorem scope.
- Family 3 proves `C¹` regularity of `voicingWeight` in `u` and exact Parseval unit-power
  conservation `voicingWeight(u)² + noiseComplement(u)² = 1`; note that `noiseComplement(u) =
  √(1 - s(u)²)` is continuous on `ℝ` and smooth on `(-∞, 1)`, while its derivative at `u = 1`
  depends on how `s(u)` approaches `1`, and perceptual voice-quality / breathiness ratings are NOT
  claimed.
- Family 4 models constriction turbulence onset via the idealized circular/hydraulic-diameter
  Reynolds number `Re = U / (ν √A_min)` (up to constant geometric factor absorbed into `Re_crit`)
  with a sharp critical threshold `Re_crit`; 3D jet vorticity, Coandă attachment, vocal-tract
  wall roughness, and empirical fricative noise spectra are outside theorem scope.
- Every registered `NodeMeta` node whose title invokes an acoustic/aerodynamic physical model
  carries an explicit `modelling-correspondence: ...` tag in `NodeMeta.imports` (purely mathematical
  lemmas carry `imports := []`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.AcousticLowSpectrumPhysics

set_option autoImplicit false

namespace Foundation.Rung0.AcousticAeroCoupling

open Foundation.Meta Finset
open Foundation.Rung0.AcousticLowSpectrumPhysics

/-! ## 1. Liljencrants–Fant (LF) Return-Phase Glottal Spectral-Tilt & Group-Delay Law -/

section LFReturnPhase

/-- Complex 1st-order LF return-phase transfer function `H_g(ω; ta) = (1 + i ω ta)⁻¹`. -/
noncomputable def lfReturnTransfer (ta ω : ℝ) : ℂ :=
  ((1 : ℂ) + Complex.I * ((ω * ta : ℝ) : ℂ))⁻¹

/-- Squared LF return-phase spectral-tilt power response `|H_g(ω; ta)|² = 1 / (1 + (ω ta)²)`. -/
noncomputable def lfReturnPower (ta ω : ℝ) : ℝ :=
  1 / (1 + (ω * ta) ^ 2)

/-- LF return-phase spectrum `φ_g(ω; ta) = -arctan(ω ta)`. -/
noncomputable def lfReturnPhase (ta ω : ℝ) : ℝ :=
  -Real.arctan (ω * ta)

/-- LF return-phase group delay `τ_g(ω; ta) = -dφ_g/dω = ta / (1 + (ω ta)²)`. -/
noncomputable def lfReturnGroupDelay (ta ω : ℝ) : ℝ :=
  ta / (1 + (ω * ta) ^ 2)

/-- Strict positivity of `lfReturnPower ta ω` for all `ta, ω ∈ ℝ`. -/
theorem lfReturnPower_pos (ta ω : ℝ) : 0 < lfReturnPower ta ω := by
  unfold lfReturnPower
  exact div_pos one_pos (by positivity)

/-- Unit upper bound `lfReturnPower ta ω ≤ 1` for all `ta, ω ∈ ℝ`. -/
theorem lfReturnPower_le_one (ta ω : ℝ) : lfReturnPower ta ω ≤ 1 := by
  unfold lfReturnPower
  have hden : 0 < 1 + (ω * ta) ^ 2 := by positivity
  rw [div_le_one hden]
  nlinarith [sq_nonneg (ω * ta)]

/-- Exact DC unity gain: `lfReturnPower ta 0 = 1`. -/
theorem lfReturnPower_zero_eq_one (ta : ℝ) : lfReturnPower ta 0 = 1 := by
  unfold lfReturnPower
  simp

/-- Zero return-time (instantaneous closure) yields flat unity spectrum: `lfReturnPower 0 ω = 1`. -/
theorem lfReturnPower_ta_zero_eq_one (ω : ℝ) : lfReturnPower 0 ω = 1 := by
  unfold lfReturnPower
  simp

/-- Exact correspondence between complex transfer squared norm and `lfReturnPower`:
`‖(1 + i ω ta)⁻¹‖² = 1 / (1 + (ω ta)²)`. -/
theorem lfReturnPower_normSq_eq (ta ω : ℝ) :
    ‖lfReturnTransfer ta ω‖ ^ 2 = lfReturnPower ta ω := by
  unfold lfReturnTransfer lfReturnPower
  rw [norm_inv, inv_pow, ← Complex.normSq_eq_norm_sq, Complex.normSq_apply]
  simp only [Complex.add_re, Complex.one_re, Complex.mul_re, Complex.I_re, Complex.I_im,
    Complex.ofReal_re, Complex.ofReal_im, Complex.add_im, Complex.one_im, Complex.mul_im]
  rw [one_div]
  congr 1
  ring

/-- **Strict High-Frequency Spectral Roll-Off (`StrictAntiOn` in `ω ≥ 0`).**
For any positive return time `ta > 0`, `ω ↦ lfReturnPower ta ω` is strictly decreasing on `[0, ∞)`. -/
theorem lfReturnPower_strictAntiOn_freq {ta : ℝ} (hta : 0 < ta) :
    StrictAntiOn (lfReturnPower ta) (Set.Ici 0) := by
  intro ω₁ hω₁ ω₂ _hω₂ hlt
  unfold lfReturnPower
  have h1 : 0 ≤ ω₁ := hω₁
  have hden1 : 0 < 1 + (ω₁ * ta) ^ 2 := by positivity
  have hmul : ω₁ * ta < ω₂ * ta := mul_lt_mul_of_pos_right hlt hta
  have hmul_nn : 0 ≤ ω₁ * ta := mul_nonneg h1 (le_of_lt hta)
  have hsq : (ω₁ * ta) ^ 2 < (ω₂ * ta) ^ 2 := by nlinarith
  rw [one_div, one_div]
  exact inv_strictAnti₀ hden1 (by linarith)

/-- **Strict Return-Time Spectral-Tilt Attenuation (`StrictAntiOn` in `ta ≥ 0`).**
For any positive angular frequency `ω > 0`, `ta ↦ lfReturnPower ta ω` is strictly decreasing on `[0, ∞)`. -/
theorem lfReturnPower_strictAntiOn_ta {ω : ℝ} (hω : 0 < ω) :
    StrictAntiOn (fun ta => lfReturnPower ta ω) (Set.Ici 0) := by
  intro t₁ ht₁ t₂ _ht₂ hlt
  dsimp only
  unfold lfReturnPower
  have h1 : 0 ≤ t₁ := ht₁
  have hden1 : 0 < 1 + (ω * t₁) ^ 2 := by positivity
  have hmul : ω * t₁ < ω * t₂ := mul_lt_mul_of_pos_left hlt hω
  have hmul_nn : 0 ≤ ω * t₁ := mul_nonneg (le_of_lt hω) h1
  have hsq : (ω * t₁) ^ 2 < (ω * t₂) ^ 2 := by nlinarith
  rw [one_div, one_div]
  exact inv_strictAnti₀ hden1 (by linarith)

/-- **Exact `-3 dB` Half-Power Corner Frequency (`ω_c = 1 / ta`).**
For any `ta > 0`, `lfReturnPower ta (1 / ta) = 1 / 2`. -/
theorem lfReturnPower_cutoff_half {ta : ℝ} (hta : 0 < ta) :
    lfReturnPower ta (1 / ta) = 1 / 2 := by
  unfold lfReturnPower
  have hne : ta ≠ 0 := ne_of_gt hta
  have hmul : 1 / ta * ta = 1 := one_div_mul_cancel hne
  rw [hmul]
  norm_num

/-- **Bounded Compact LF Return Phase on `ω * ta ≥ 0` (`φ_g ∈ (-π/2, 0]`).** -/
theorem lfReturnPhase_mem_Ioc {ta ω : ℝ} (h : 0 ≤ ω * ta) :
    -(Real.pi / 2) < lfReturnPhase ta ω ∧ lfReturnPhase ta ω ≤ 0 := by
  unfold lfReturnPhase
  have hlt : Real.arctan (ω * ta) < Real.pi / 2 := Real.arctan_lt_pi_div_two (ω * ta)
  have hnn : 0 ≤ Real.arctan (ω * ta) := Real.arctan_nonneg.mpr h
  exact ⟨by linarith, by linarith⟩

/-- Uniform strict phase bound `|lfReturnPhase ta ω| < π / 2` for all `ta, ω ∈ ℝ`. -/
theorem lfReturnPhase_abs_lt_pi_div_two (ta ω : ℝ) :
    |lfReturnPhase ta ω| < Real.pi / 2 := by
  unfold lfReturnPhase
  rw [abs_neg, abs_lt]
  exact ⟨Real.neg_pi_div_two_lt_arctan (ω * ta), Real.arctan_lt_pi_div_two (ω * ta)⟩

/-- **Exact Frequency Derivative of LF Return Phase (`dφ_g/dω = -ta / (1 + (ω ta)²)`).** -/
theorem lfReturnPhase_hasDerivAt (ta ω : ℝ) :
    HasDerivAt (fun x => lfReturnPhase ta x) (-ta / (1 + (ω * ta) ^ 2)) ω := by
  unfold lfReturnPhase
  have hlin : HasDerivAt (fun x : ℝ => x * ta) ta ω := by
    simpa using (hasDerivAt_id ω).mul_const ta
  have hatan : HasDerivAt (fun x : ℝ => Real.arctan (x * ta))
      (1 / (1 + (ω * ta) ^ 2) * ta) ω := by
    simpa only [Function.comp_def] using (Real.hasDerivAt_arctan (ω * ta)).comp ω hlin
  have hneg := hatan.neg
  have hval : -(1 / (1 + (ω * ta) ^ 2) * ta) = -ta / (1 + (ω * ta) ^ 2) := by
    ring
  rwa [hval] at hneg

/-- Exact identification of `lfReturnGroupDelay` with `-deriv (lfReturnPhase ta) ω`. -/
theorem lfReturnGroupDelay_eq_neg_deriv (ta ω : ℝ) :
    lfReturnGroupDelay ta ω = -deriv (lfReturnPhase ta) ω := by
  rw [(lfReturnPhase_hasDerivAt ta ω).deriv]
  unfold lfReturnGroupDelay
  ring

/-- **Strict Positivity & Compact Upper Bound of LF Return Group Delay (`0 < τ_g(ω) ≤ ta`).** -/
theorem lfReturnGroupDelay_bounds {ta : ℝ} (hta : 0 < ta) (ω : ℝ) :
    0 < lfReturnGroupDelay ta ω ∧ lfReturnGroupDelay ta ω ≤ ta := by
  unfold lfReturnGroupDelay
  have hden : 0 < 1 + (ω * ta) ^ 2 := by positivity
  refine ⟨div_pos hta hden, ?_⟩
  rw [div_le_iff₀ hden]
  nlinarith [sq_nonneg (ω * ta)]

/-- **Strict High-Frequency Decay of LF Group Delay (`StrictAntiOn` on `[0, ∞)`).** -/
theorem lfReturnGroupDelay_strictAntiOn {ta : ℝ} (hta : 0 < ta) :
    StrictAntiOn (lfReturnGroupDelay ta) (Set.Ici 0) := by
  intro ω₁ hω₁ ω₂ hω₂ hlt
  have hp := lfReturnPower_strictAntiOn_freq hta hω₁ hω₂ hlt
  unfold lfReturnGroupDelay lfReturnPower at *
  have h1 : ta / (1 + (ω₁ * ta) ^ 2) = ta * (1 / (1 + (ω₁ * ta) ^ 2)) := by ring
  have h2 : ta / (1 + (ω₂ * ta) ^ 2) = ta * (1 / (1 + (ω₂ * ta) ^ 2)) := by ring
  rw [h1, h2]
  exact mul_lt_mul_of_pos_left hp hta

/-- **Asymptotic Group-Delay Vanishing (`τ_g(ω) → 0` as `ω → ∞`).**
For any `ta > 0`, the LF return-phase group delay vanishes asymptotically at high frequency,
keeping glottal pulse energy temporally compact (in contrast to quadratic Schroeder chirp phase). -/
theorem lfReturnGroupDelay_tendsto_zero {ta : ℝ} (hta : 0 < ta) :
    Filter.Tendsto (lfReturnGroupDelay ta) Filter.atTop (nhds 0) := by
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds tendsto_inv_atTop_zero ?_ ?_
  · exact Filter.Eventually.of_forall fun ω => le_of_lt (lfReturnGroupDelay_bounds hta ω).1
  · filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with ω hω
    unfold lfReturnGroupDelay
    have hden : 0 < 1 + (ω * ta) ^ 2 := by positivity
    have hquad : ω * ta ≤ 1 + (ω * ta) ^ 2 := by nlinarith [sq_nonneg (ω * ta - 1)]
    rw [div_le_iff₀ hden, inv_mul_eq_div, le_div_iff₀ hω]
    nlinarith

/-- **Quadratic Schroeder Chirp Contrast: Linearly Unbounded Group Delay.**
For any quadratic phase `φ_S(ω) = -(c / 2) ω²` (`c > 0`), its group delay `-φ_S'(ω) = c ω`
diverges to `+∞` as `ω → ∞`, exceeding every finite delay bound `B`. -/
theorem quadraticPhase_groupDelay_unbounded {c : ℝ} (hc : 0 < c) :
    (∀ ω : ℝ, HasDerivAt (fun x : ℝ => -(c / 2) * x ^ 2) (-(c * ω)) ω) ∧
    ∀ B : ℝ, ∃ ω : ℝ, 0 < ω ∧ B < c * ω := by
  constructor
  · intro ω
    have hpow : HasDerivAt (fun x : ℝ => x ^ 2) (2 * ω) ω := by
      simpa using (hasDerivAt_id ω).fun_pow 2
    have hmul := hpow.const_mul (-(c / 2))
    have hval : -(c / 2) * (2 * ω) = -(c * ω) := by ring
    rwa [hval] at hmul
  · intro B
    refine ⟨max 1 (B / c + 1), lt_of_lt_of_le one_pos (le_max_left _ _), ?_⟩
    have hle : B / c + 1 ≤ max 1 (B / c + 1) := le_max_right _ _
    have hmul : c * (B / c + 1) ≤ c * max 1 (B / c + 1) :=
      mul_le_mul_of_nonneg_left hle (le_of_lt hc)
    have hsimp : c * (B / c + 1) = B + c := by field_simp [ne_of_gt hc]
    linarith

end LFReturnPhase

/-! ## 2. Subglottal Pressure (`P_s`) → Glottal Spectral-Tilt Monotonicity Law -/

section SubglottalPressureTilt

/-- **Strict Anti-Monotonicity of High-to-Low LF Spectral Tilt Ratio in Return Time `ta`.**
For any `0 < ω_lo < ω_hi`, the ratio `lfReturnPower ta ω_hi / lfReturnPower ta ω_lo` is strictly
decreasing in `ta ≥ 0`. -/
theorem lfReturnPower_tiltRatio_strictAntiOn_ta {ω_lo ω_hi : ℝ}
    (hlo : 0 < ω_lo) (hfreq : ω_lo < ω_hi) :
    StrictAntiOn (fun ta => lfReturnPower ta ω_hi / lfReturnPower ta ω_lo) (Set.Ici 0) := by
  intro t₁ ht₁ t₂ _ht₂ hlt
  dsimp only
  have ht1_nn : 0 ≤ t₁ := ht₁
  unfold lfReturnPower
  have hd_lo1 : 0 < 1 + (ω_lo * t₁) ^ 2 := by positivity
  have hd_hi1 : 0 < 1 + (ω_hi * t₁) ^ 2 := by positivity
  have hd_lo2 : 0 < 1 + (ω_lo * t₂) ^ 2 := by positivity
  have hd_hi2 : 0 < 1 + (ω_hi * t₂) ^ 2 := by positivity
  have hrat1 : (1 / (1 + (ω_hi * t₁) ^ 2)) / (1 / (1 + (ω_lo * t₁) ^ 2)) =
      (1 + (ω_lo * t₁) ^ 2) / (1 + (ω_hi * t₁) ^ 2) := by
    field_simp [ne_of_gt hd_lo1, ne_of_gt hd_hi1]
  have hrat2 : (1 / (1 + (ω_hi * t₂) ^ 2)) / (1 / (1 + (ω_lo * t₂) ^ 2)) =
      (1 + (ω_lo * t₂) ^ 2) / (1 + (ω_hi * t₂) ^ 2) := by
    field_simp [ne_of_gt hd_lo2, ne_of_gt hd_hi2]
  rw [hrat1, hrat2, div_lt_div_iff₀ hd_hi2 hd_hi1]
  have hdiff :
      (1 + (ω_lo * t₁) ^ 2) * (1 + (ω_hi * t₂) ^ 2) -
        (1 + (ω_lo * t₂) ^ 2) * (1 + (ω_hi * t₁) ^ 2) =
      (ω_hi ^ 2 - ω_lo ^ 2) * (t₂ ^ 2 - t₁ ^ 2) := by
    ring
  have hω_sq : 0 < ω_hi ^ 2 - ω_lo ^ 2 := by nlinarith
  have ht_sq : 0 < t₂ ^ 2 - t₁ ^ 2 := by nlinarith
  have hprod : 0 < (ω_hi ^ 2 - ω_lo ^ 2) * (t₂ ^ 2 - t₁ ^ 2) := mul_pos hω_sq ht_sq
  linarith

/-- **Subglottal Pressure Raises High-Frequency Glottal Harmonic Power.**
If return time `taOfPressure : ℝ → ℝ` is positive and strictly decreasing in subglottal pressure
`P > 0`, then raising subglottal pressure `0 < P₁ < P₂` strictly increases `lfReturnPower` at every
positive frequency `ω > 0`. -/
theorem subglottal_pressure_increases_lfPower
    {taOfPressure : ℝ → ℝ}
    (hanti : StrictAntiOn taOfPressure (Set.Ioi 0))
    (hpos : ∀ P : ℝ, 0 < P → 0 < taOfPressure P)
    {P₁ P₂ ω : ℝ} (hP₁ : 0 < P₁) (hP : P₁ < P₂) (hω : 0 < ω) :
    lfReturnPower (taOfPressure P₁) ω < lfReturnPower (taOfPressure P₂) ω := by
  have hP₂ : 0 < P₂ := lt_trans hP₁ hP
  have hta_lt : taOfPressure P₂ < taOfPressure P₁ := hanti hP₁ hP₂ hP
  have hta2_nn : 0 ≤ taOfPressure P₂ := le_of_lt (hpos P₂ hP₂)
  have hta1_nn : 0 ≤ taOfPressure P₁ := le_of_lt (hpos P₁ hP₁)
  exact lfReturnPower_strictAntiOn_ta hω hta2_nn hta1_nn hta_lt

/-- **Subglottal Pressure Raises the `-3 dB` Spectral-Tilt Cutoff Frequency (`1 / ta`).** -/
theorem subglottal_pressure_increases_cutoff_freq
    {taOfPressure : ℝ → ℝ}
    (hanti : StrictAntiOn taOfPressure (Set.Ioi 0))
    (hpos : ∀ P : ℝ, 0 < P → 0 < taOfPressure P)
    {P₁ P₂ : ℝ} (hP₁ : 0 < P₁) (hP : P₁ < P₂) :
    1 / taOfPressure P₁ < 1 / taOfPressure P₂ := by
  have hP₂ : 0 < P₂ := lt_trans hP₁ hP
  have hta_lt : taOfPressure P₂ < taOfPressure P₁ := hanti hP₁ hP₂ hP
  rw [one_div, one_div]
  exact inv_strictAnti₀ (hpos P₂ hP₂) hta_lt

/-- **Subglottal Pressure Strictly Flattens Spectral Tilt (Boosts High-to-Low Energy Ratio).**
For any `0 < P₁ < P₂` and `0 < ω_lo < ω_hi`,
`lfReturnPower (taOfPressure P₁) ω_hi / lfReturnPower (taOfPressure P₁) ω_lo <
 lfReturnPower (taOfPressure P₂) ω_hi / lfReturnPower (taOfPressure P₂) ω_lo`. -/
theorem subglottal_pressure_increases_spectral_tilt_ratio
    {taOfPressure : ℝ → ℝ}
    (hanti : StrictAntiOn taOfPressure (Set.Ioi 0))
    (hpos : ∀ P : ℝ, 0 < P → 0 < taOfPressure P)
    {P₁ P₂ ω_lo ω_hi : ℝ} (hP₁ : 0 < P₁) (hP : P₁ < P₂)
    (hlo : 0 < ω_lo) (hfreq : ω_lo < ω_hi) :
    lfReturnPower (taOfPressure P₁) ω_hi / lfReturnPower (taOfPressure P₁) ω_lo <
      lfReturnPower (taOfPressure P₂) ω_hi / lfReturnPower (taOfPressure P₂) ω_lo := by
  have hP₂ : 0 < P₂ := lt_trans hP₁ hP
  have hta_lt : taOfPressure P₂ < taOfPressure P₁ := hanti hP₁ hP₂ hP
  exact lfReturnPower_tiltRatio_strictAntiOn_ta hlo hfreq
    (le_of_lt (hpos P₂ hP₂)) (le_of_lt (hpos P₁ hP₁)) hta_lt

/-- **Subglottal Pressure Reduces Return-Phase Lag Magnitude.** -/
theorem subglottal_pressure_reduces_phase_lag
    {taOfPressure : ℝ → ℝ}
    (hanti : StrictAntiOn taOfPressure (Set.Ioi 0))
    (hpos : ∀ P : ℝ, 0 < P → 0 < taOfPressure P)
    {P₁ P₂ ω : ℝ} (hP₁ : 0 < P₁) (hP : P₁ < P₂) (hω : 0 < ω) :
    lfReturnPhase (taOfPressure P₁) ω < lfReturnPhase (taOfPressure P₂) ω ∧
    |lfReturnPhase (taOfPressure P₂) ω| < |lfReturnPhase (taOfPressure P₁) ω| := by
  have hP₂ : 0 < P₂ := lt_trans hP₁ hP
  have hta_lt : taOfPressure P₂ < taOfPressure P₁ := hanti hP₁ hP₂ hP
  have hmul_lt : ω * taOfPressure P₂ < ω * taOfPressure P₁ := mul_lt_mul_of_pos_left hta_lt hω
  have hatan_lt : Real.arctan (ω * taOfPressure P₂) < Real.arctan (ω * taOfPressure P₁) :=
    Real.arctan_strictMono hmul_lt
  have hnn2 : 0 ≤ Real.arctan (ω * taOfPressure P₂) :=
    Real.arctan_nonneg.mpr (mul_nonneg (le_of_lt hω) (le_of_lt (hpos P₂ hP₂)))
  have hnn1 : 0 ≤ Real.arctan (ω * taOfPressure P₁) :=
    Real.arctan_nonneg.mpr (mul_nonneg (le_of_lt hω) (le_of_lt (hpos P₁ hP₁)))
  unfold lfReturnPhase
  rw [abs_neg, abs_neg, abs_of_nonneg hnn2, abs_of_nonneg hnn1]
  exact ⟨by linarith, hatan_lt⟩

end SubglottalPressureTilt

/-! ## 3. Exact `C¹` Voicing/Noise Parseval Power Partition & Complementary Crossover -/

section VoicingNoiseParseval

/-- `C¹` clamped-smoothstep voicing amplitude weight `voicingWeight u = clampedSmoothstep u`. -/
noncomputable def voicingWeight (u : ℝ) : ℝ :=
  clampedSmoothstep u

/-- Complementary noise amplitude weight `noiseComplement u = √(1 - voicingWeight(u)²)`. -/
noncomputable def noiseComplement (u : ℝ) : ℝ :=
  Real.sqrt (1 - (clampedSmoothstep u) ^ 2)

/-- Harmonic frequency-crossover amplitude weight `w_harm(u) = √(1 - s(u))`. -/
noncomputable def harmCrossoverWeight (u : ℝ) : ℝ :=
  Real.sqrt (1 - clampedSmoothstep u)

/-- Aspiration/noise frequency-crossover amplitude weight `w_noise(u) = √(s(u))`. -/
noncomputable def noiseCrossoverWeight (u : ℝ) : ℝ :=
  Real.sqrt (clampedSmoothstep u)

/-- **Unit-Interval Invariance of `clampedSmoothstep` (`0 ≤ clampedSmoothstep u ≤ 1`).** -/
theorem clampedSmoothstep_mem_Icc (u : ℝ) :
    0 ≤ clampedSmoothstep u ∧ clampedSmoothstep u ≤ 1 := by
  unfold clampedSmoothstep
  by_cases hu0 : u ≤ 0
  · simp [hu0]
  · by_cases hu1 : 1 ≤ u
    · simp [hu0, hu1]
    · simp only [hu0, hu1, ↓reduceIte]
      push Not at hu0 hu1
      constructor
      · have hfac : 3 * u ^ 2 - 2 * u ^ 3 = u ^ 2 * (3 - 2 * u) := by ring
        rw [hfac]
        exact mul_nonneg (sq_nonneg u) (by linarith)
      · have hfac : 1 - (3 * u ^ 2 - 2 * u ^ 3) = (1 - u) ^ 2 * (1 + 2 * u) := by ring
        have hnn : 0 ≤ (1 - u) ^ 2 * (1 + 2 * u) := mul_nonneg (sq_nonneg _) (by linarith)
        linarith

/-- Global monotonicity of `clampedSmoothstep` on `ℝ`. -/
theorem clampedSmoothstep_mono : Monotone clampedSmoothstep := by
  refine monotone_of_deriv_nonneg (fun u => (clampedSmoothstep_hasDerivAt u).differentiableAt) ?_
  intro u
  rw [(clampedSmoothstep_hasDerivAt u).deriv]
  exact (clampedSmoothstepDeriv_bounds u).1

/-- **Global `C¹` Regularity of `voicingWeight`.** -/
theorem voicingWeight_contDiff_one : ContDiff ℝ 1 voicingWeight :=
  clampedSmoothstep_contDiff_one

/-- Exact unvoiced (`u = 0`) and fully voiced (`u = 1`) boundary values of `voicingWeight` and
`noiseComplement`. -/
theorem voicingWeight_boundary_values :
    voicingWeight 0 = 0 ∧ voicingWeight 1 = 1 ∧
    noiseComplement 0 = 1 ∧ noiseComplement 1 = 0 := by
  unfold voicingWeight noiseComplement clampedSmoothstep
  norm_num

/-- **Exact Parseval Unit-Power Conservation (`voicingWeight(u)² + noiseComplement(u)² = 1`).** -/
theorem voicingWeight_noiseComplement_parseval (u : ℝ) :
    (voicingWeight u) ^ 2 + (noiseComplement u) ^ 2 = 1 := by
  unfold voicingWeight noiseComplement
  have hmem := clampedSmoothstep_mem_Icc u
  have hnn : 0 ≤ 1 - (clampedSmoothstep u) ^ 2 := by nlinarith [hmem.1, hmem.2]
  rw [Real.sq_sqrt hnn]
  ring

/-- **Exact Parseval Harmonic-to-Aspiration Frequency Crossover Partition
(`w_harm(u)² + w_noise(u)² = 1`).** -/
theorem crossover_parseval_partition (u : ℝ) :
    (harmCrossoverWeight u) ^ 2 + (noiseCrossoverWeight u) ^ 2 = 1 := by
  unfold harmCrossoverWeight noiseCrossoverWeight
  have hmem := clampedSmoothstep_mem_Icc u
  rw [Real.sq_sqrt (by linarith [hmem.2]), Real.sq_sqrt hmem.1]
  ring

/-- **Breathiness-Floor Noise-Power Partition Bounds (`b² ≤ s(u) + (1 - s(u)) b² ≤ 1`).**
For any breathiness floor `b ∈ [0, 1]` and any crossover argument `u ∈ ℝ`, total noise power
`s(u) + (1 - s(u)) * b²` remains bounded in `[b², 1]` (hence nonnegative and `≤ 1`). -/
theorem crossover_breathiness_floor_bounds (u : ℝ) {b : ℝ} (hb0 : 0 ≤ b) (hb1 : b ≤ 1) :
    0 ≤ clampedSmoothstep u + (1 - clampedSmoothstep u) * b ^ 2 ∧
    b ^ 2 ≤ clampedSmoothstep u + (1 - clampedSmoothstep u) * b ^ 2 ∧
    clampedSmoothstep u + (1 - clampedSmoothstep u) * b ^ 2 ≤ 1 := by
  have hmem := clampedSmoothstep_mem_Icc u
  have hb_sq : b ^ 2 ≤ 1 := by nlinarith
  have h1ms : 0 ≤ 1 - clampedSmoothstep u := by linarith [hmem.2]
  have h1mb : 0 ≤ 1 - b ^ 2 := by linarith
  refine ⟨by nlinarith [sq_nonneg b], ?_, ?_⟩
  · have hdiff : clampedSmoothstep u + (1 - clampedSmoothstep u) * b ^ 2 - b ^ 2 =
        clampedSmoothstep u * (1 - b ^ 2) := by ring
    have hnn : 0 ≤ clampedSmoothstep u * (1 - b ^ 2) := mul_nonneg hmem.1 h1mb
    linarith
  · have hdiff : 1 - (clampedSmoothstep u + (1 - clampedSmoothstep u) * b ^ 2) =
        (1 - clampedSmoothstep u) * (1 - b ^ 2) := by ring
    have hnn : 0 ≤ (1 - clampedSmoothstep u) * (1 - b ^ 2) := mul_nonneg h1ms h1mb
    linarith

/-- **Exact Energy Preservation for Orthogonal Voiced + Noise Basis Mixing.**
In any real inner-product space `E`, if voiced signal `v` and noise signal `n` are orthogonal
(`inner ℝ v n = 0`) with equal energy `‖v‖² = E` and `‖n‖² = E`, then their Parseval blend
`voicingWeight u • v + noiseComplement u • n` preserves exact total energy `E` for all `u ∈ ℝ`. -/
theorem uncorrelated_voicing_noise_power_invariant
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (v n : E) (u P : ℝ)
    (horth : inner ℝ v n = 0) (hv : ‖v‖ ^ 2 = P) (hn : ‖n‖ ^ 2 = P) :
    ‖voicingWeight u • v + noiseComplement u • n‖ ^ 2 = P := by
  rw [norm_add_sq_real, inner_smul_left, inner_smul_right, horth, mul_zero, mul_zero,
      mul_zero, add_zero, norm_smul, norm_smul, Real.norm_eq_abs, Real.norm_eq_abs,
      mul_pow, mul_pow, sq_abs, sq_abs, hv, hn, ← add_mul,
      voicingWeight_noiseComplement_parseval u, one_mul]

end VoicingNoiseParseval

/-! ## 4. Constriction Aerodynamic Reynolds-Number Turbulence Law -/

section ConstrictionReynolds

/-- Constriction aerodynamic Reynolds number `Re = U / (ν * √A_min)` for volume velocity `U`,
kinematic viscosity `ν`, and minimal vocal-tract constriction cross-sectional area `A_min`. -/
noncomputable def constrictionReynolds (U ν A_min : ℝ) : ℝ :=
  U / (ν * Real.sqrt A_min)

/-- Positive turbulence excess above critical Reynolds threshold `Re_crit`:
`turbulenceExcess U ν A_min Re_crit = max 0 (constrictionReynolds U ν A_min - Re_crit)`. -/
noncomputable def turbulenceExcess (U ν A_min Re_crit : ℝ) : ℝ :=
  max 0 (constrictionReynolds U ν A_min - Re_crit)

/-- Strict positivity of `constrictionReynolds U ν A_min` for `U > 0, ν > 0, A_min > 0`. -/
theorem constrictionReynolds_pos {U ν A_min : ℝ} (hU : 0 < U) (hν : 0 < ν) (hA : 0 < A_min) :
    0 < constrictionReynolds U ν A_min := by
  unfold constrictionReynolds
  exact div_pos hU (mul_pos hν (Real.sqrt_pos.mpr hA))

/-- **Strict Anti-Monotonicity of Reynolds Number in Constriction Area (`A_min > 0`).**
Narrowing a vocal-tract constriction (`0 < A₁ < A₂`) at fixed positive flow `U > 0` and viscosity
`ν > 0` strictly increases the aerodynamic Reynolds number. -/
theorem constrictionReynolds_strictAntiOn_area {U ν : ℝ} (hU : 0 < U) (hν : 0 < ν) :
    StrictAntiOn (constrictionReynolds U ν) (Set.Ioi 0) := by
  intro A₁ hA₁ A₂ hA₂ hlt
  unfold constrictionReynolds
  have hsqrt_pos : 0 < Real.sqrt A₁ := Real.sqrt_pos.mpr hA₁
  have hsqrt_lt : Real.sqrt A₁ < Real.sqrt A₂ := Real.sqrt_lt_sqrt (le_of_lt hA₁) hlt
  exact div_lt_div_of_pos_left hU (mul_pos hν hsqrt_pos) (mul_lt_mul_of_pos_left hsqrt_lt hν)

/-- **Strict Monotonicity of Reynolds Number in Volume Velocity `U`.** -/
theorem constrictionReynolds_strictMono_flow {ν A_min : ℝ} (hν : 0 < ν) (hA : 0 < A_min) :
    StrictMono (fun U => constrictionReynolds U ν A_min) := by
  intro U₁ U₂ hlt
  unfold constrictionReynolds
  exact div_lt_div_of_pos_right hlt (mul_pos hν (Real.sqrt_pos.mpr hA))

/-- **Exact Hydraulic-Diameter Doubling Law (`A_min ↦ A_min / 4` Doubles `Re`).** -/
theorem constrictionReynolds_quarter_area_doubles {U ν A_min : ℝ}
    (hν : ν ≠ 0) (hA : 0 < A_min) :
    constrictionReynolds U ν (A_min / 4) = 2 * constrictionReynolds U ν A_min := by
  unfold constrictionReynolds
  have hsqrt4 : Real.sqrt (A_min / 4) = Real.sqrt A_min / 2 := by
    rw [Real.sqrt_div (le_of_lt hA)]
    have h4 : Real.sqrt 4 = 2 := by
      rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.sqrt_sq (by norm_num : (0 : ℝ) ≤ 2)]
    rw [h4]
  have hs_ne : Real.sqrt A_min ≠ 0 := ne_of_gt (Real.sqrt_pos.mpr hA)
  rw [hsqrt4]
  field_simp [hν, hs_ne]

/-- **Exact Strict Turbulence-Onset Constriction Threshold (`Re > Re_crit ↔ A_min < (U / (ν Re_crit))²`).** -/
theorem constrictionReynolds_gt_threshold_iff {U ν A_min Re_crit : ℝ}
    (hU : 0 < U) (hν : 0 < ν) (hA : 0 < A_min) (hRe : 0 < Re_crit) :
    Re_crit < constrictionReynolds U ν A_min ↔ A_min < (U / (ν * Re_crit)) ^ 2 := by
  unfold constrictionReynolds
  have hden_pos : 0 < ν * Real.sqrt A_min := mul_pos hν (Real.sqrt_pos.mpr hA)
  have hνRe_pos : 0 < ν * Re_crit := mul_pos hν hRe
  have hrhs_pos : 0 < U / (ν * Re_crit) := div_pos hU hνRe_pos
  rw [lt_div_iff₀ hden_pos]
  have hstep : Re_crit * (ν * Real.sqrt A_min) < U ↔ Real.sqrt A_min < U / (ν * Re_crit) := by
    rw [lt_div_iff₀ hνRe_pos]
    constructor <;> intro h <;> linarith
  rw [hstep]
  constructor
  · intro h
    have hsq := sq_lt_sq' (by linarith [Real.sqrt_nonneg A_min]) h
    rwa [Real.sq_sqrt (le_of_lt hA)] at hsq
  · intro h
    have hsq : (Real.sqrt A_min) ^ 2 < (U / (ν * Re_crit)) ^ 2 := by
      rwa [Real.sq_sqrt (le_of_lt hA)]
    nlinarith [Real.sqrt_nonneg A_min, hrhs_pos]

/-- **Exact Non-Strict Turbulence Threshold (`Re ≥ Re_crit ↔ A_min ≤ (U / (ν Re_crit))²`).** -/
theorem constrictionReynolds_ge_threshold_iff {U ν A_min Re_crit : ℝ}
    (hU : 0 < U) (hν : 0 < ν) (hA : 0 < A_min) (hRe : 0 < Re_crit) :
    Re_crit ≤ constrictionReynolds U ν A_min ↔ A_min ≤ (U / (ν * Re_crit)) ^ 2 := by
  unfold constrictionReynolds
  have hden_pos : 0 < ν * Real.sqrt A_min := mul_pos hν (Real.sqrt_pos.mpr hA)
  have hνRe_pos : 0 < ν * Re_crit := mul_pos hν hRe
  have hrhs_pos : 0 < U / (ν * Re_crit) := div_pos hU hνRe_pos
  rw [le_div_iff₀ hden_pos]
  have hstep : Re_crit * (ν * Real.sqrt A_min) ≤ U ↔ Real.sqrt A_min ≤ U / (ν * Re_crit) := by
    rw [le_div_iff₀ hνRe_pos]
    constructor <;> intro h <;> linarith
  rw [hstep]
  constructor
  · intro h
    have hsq : (Real.sqrt A_min) ^ 2 ≤ (U / (ν * Re_crit)) ^ 2 :=
      sq_le_sq' (by linarith [Real.sqrt_nonneg A_min]) h
    rwa [Real.sq_sqrt (le_of_lt hA)] at hsq
  · intro h
    have hsq : (Real.sqrt A_min) ^ 2 ≤ (U / (ν * Re_crit)) ^ 2 := by
      rwa [Real.sq_sqrt (le_of_lt hA)]
    nlinarith [Real.sqrt_nonneg A_min, hrhs_pos]

/-- **Exact Positive Turbulence-Excess Equivalence (`turbulenceExcess > 0 ↔ A_min < (U / (ν Re_crit))²`).** -/
theorem turbulenceExcess_pos_iff {U ν A_min Re_crit : ℝ}
    (hU : 0 < U) (hν : 0 < ν) (hA : 0 < A_min) (hRe : 0 < Re_crit) :
    0 < turbulenceExcess U ν A_min Re_crit ↔ A_min < (U / (ν * Re_crit)) ^ 2 := by
  unfold turbulenceExcess
  rw [lt_max_iff]
  simp only [lt_self_iff_false, false_or, sub_pos]
  exact constrictionReynolds_gt_threshold_iff hU hν hA hRe

end ConstrictionReynolds

/-! ## Registered Foundation Nodes -/

section RegisteredNodes

def node_lfReturnPower_strictAntiOn_freq : Foundation.Meta.NodeMeta :=
  { decl := ``lfReturnPower_strictAntiOn_freq,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: single-pole Liljencrants–Fant (LF) return-phase spectral-tilt power 1 / (1 + (ω ta)²)"],
    title := "LF RETURN-PHASE SPECTRAL ROLL-OFF: for ta > 0, ω ↦ lfReturnPower ta ω is strictly decreasing on [0, ∞)",
    paper := "Acoustic Aero-Coupling Lean Formalization 2026-12-04" }

def node_lfReturnPower_strictAntiOn_ta : Foundation.Meta.NodeMeta :=
  { decl := ``lfReturnPower_strictAntiOn_ta,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: single-pole LF return-phase spectral-tilt power as a function of glottal return time ta"],
    title := "LF RETURN-TIME ATTENUATION LAW: for ω > 0, ta ↦ lfReturnPower ta ω is strictly decreasing on [0, ∞)",
    paper := "Acoustic Aero-Coupling Lean Formalization 2026-12-04" }

def node_lfReturnPower_cutoff_half : Foundation.Meta.NodeMeta :=
  { decl := ``lfReturnPower_cutoff_half,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: -3 dB corner frequency ω_c = 1 / ta of the LF return-phase spectral-tilt filter"],
    title := "LF RETURN-PHASE EXACT -3 dB CUTOFF: for ta > 0, lfReturnPower ta (1 / ta) = 1 / 2",
    paper := "Acoustic Aero-Coupling Lean Formalization 2026-12-04" }

def node_lfReturnPhase_mem_Ioc : Foundation.Meta.NodeMeta :=
  { decl := ``lfReturnPhase_mem_Ioc,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: compact bounded LF glottal return-phase law φ_g(ω) = -arctan(ω ta)"],
    title := "LF RETURN-PHASE BOUNDEDNESS: for ω ta ≥ 0, -π/2 < lfReturnPhase ta ω ≤ 0",
    paper := "Acoustic Aero-Coupling Lean Formalization 2026-12-04" }

def node_lfReturnPhase_hasDerivAt : Foundation.Meta.NodeMeta :=
  { decl := ``lfReturnPhase_hasDerivAt,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "NEGATED ARCTAN FREQUENCY DERIVATIVE: HasDerivAt (fun x => -arctan(x ta)) (-ta / (1 + (ω ta)²)) ω",
    paper := "Acoustic Aero-Coupling Lean Formalization 2026-12-04" }

def node_lfReturnGroupDelay_tendsto_zero : Foundation.Meta.NodeMeta :=
  { decl := ``lfReturnGroupDelay_tendsto_zero,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: LF return-phase glottal group delay τ_g(ω) = ta / (1 + (ω ta)²) preserving temporal pulse compactness"],
    title := "LF RETURN-PHASE GROUP-DELAY ASYMPTOTIC DECAY: for ta > 0, lfReturnGroupDelay ta ω → 0 as ω → ∞",
    paper := "Acoustic Aero-Coupling Lean Formalization 2026-12-04" }

def node_quadraticPhase_groupDelay_unbounded : Foundation.Meta.NodeMeta :=
  { decl := ``quadraticPhase_groupDelay_unbounded,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: quadratic Schroeder chirp phase φ_S(ω) = -(c/2) ω² contrasted with compact LF return phase"],
    title := "QUADRATIC SCHROEDER PHASE UNBOUNDED GROUP DELAY: for c > 0, group delay c ω exceeds every finite bound",
    paper := "Acoustic Aero-Coupling Lean Formalization 2026-12-04" }

def node_subglottal_pressure_increases_lfPower : Foundation.Meta.NodeMeta :=
  { decl := ``subglottal_pressure_increases_lfPower,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: strictly decreasing positive glottal return time taOfPressure(P_s) driving LF spectral power"],
    title := "SUBGLOTTAL PRESSURE HIGH-FREQUENCY POWER MONOTONICITY: 0 < P₁ < P₂ strictly increases lfReturnPower (taOfPressure P) ω for all ω > 0",
    paper := "Acoustic Aero-Coupling Lean Formalization 2026-12-04" }

def node_subglottal_pressure_increases_spectral_tilt_ratio : Foundation.Meta.NodeMeta :=
  { decl := ``subglottal_pressure_increases_spectral_tilt_ratio,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: strictly decreasing glottal return time taOfPressure(P_s) governing high-to-low harmonic spectral tilt"],
    title := "SUBGLOTTAL PRESSURE SPECTRAL-TILT FLATTENING: 0 < P₁ < P₂ strictly increases lfReturnPower ω_hi / lfReturnPower ω_lo for 0 < ω_lo < ω_hi",
    paper := "Acoustic Aero-Coupling Lean Formalization 2026-12-04" }

def node_clampedSmoothstep_mem_Icc : Foundation.Meta.NodeMeta :=
  { decl := ``clampedSmoothstep_mem_Icc,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CLAMPED SMOOTHSTEP UNIT-INTERVAL RANGE: for all u ∈ ℝ, 0 ≤ clampedSmoothstep u ≤ 1",
    paper := "Acoustic Aero-Coupling Lean Formalization 2026-12-04" }

def node_voicingWeight_noiseComplement_parseval : Foundation.Meta.NodeMeta :=
  { decl := ``voicingWeight_noiseComplement_parseval,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: C¹ clamped-smoothstep voicing weight paired with complementary aspiration/frication noise gain"],
    title := "VOICING/NOISE PARSEVAL POWER CONSERVATION: (voicingWeight u)² + (noiseComplement u)² = 1 for all u ∈ ℝ",
    paper := "Acoustic Aero-Coupling Lean Formalization 2026-12-04" }

def node_voicingWeight_contDiff_one : Foundation.Meta.NodeMeta :=
  { decl := ``voicingWeight_contDiff_one,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: C¹ smoothstep voicing gate controlling periodic excitation amplitude"],
    title := "VOICING WEIGHT GLOBAL C¹ REGULARITY: ContDiff ℝ 1 voicingWeight",
    paper := "Acoustic Aero-Coupling Lean Formalization 2026-12-04" }

def node_crossover_parseval_partition : Foundation.Meta.NodeMeta :=
  { decl := ``crossover_parseval_partition,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: complementary harmonic-to-aspiration spectral crossover weights √(1 - s(u)) and √s(u)"],
    title := "HARMONIC/NOISE CROSSOVER PARSEVAL PARTITION: (harmCrossoverWeight u)² + (noiseCrossoverWeight u)² = 1",
    paper := "Acoustic Aero-Coupling Lean Formalization 2026-12-04" }

def node_crossover_breathiness_floor_bounds : Foundation.Meta.NodeMeta :=
  { decl := ``crossover_breathiness_floor_bounds,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: aspiration breathiness floor b ∈ [0, 1] blended with C¹ crossover weight s(u)"],
    title := "BREATHINESS-FLOOR POWER PARTITION BOUNDS: for b ∈ [0, 1], b² ≤ s(u) + (1 - s(u)) b² ≤ 1",
    paper := "Acoustic Aero-Coupling Lean Formalization 2026-12-04" }

def node_uncorrelated_voicing_noise_power_invariant : Foundation.Meta.NodeMeta :=
  { decl := ``uncorrelated_voicing_noise_power_invariant,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: orthogonal equal-energy voiced periodic and noise excitation signals mixed by Parseval weights"],
    title := "ORTHOGONAL VOICING/NOISE ENERGY INVARIANCE: ‖voicingWeight u • v + noiseComplement u • n‖² = P for orthogonal equal-power v, n",
    paper := "Acoustic Aero-Coupling Lean Formalization 2026-12-04" }

def node_constrictionReynolds_strictAntiOn_area : Foundation.Meta.NodeMeta :=
  { decl := ``constrictionReynolds_strictAntiOn_area,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: vocal-tract constriction Reynolds number Re = U / (ν √A_min) at fixed volume flow U and viscosity ν"],
    title := "CONSTRICTION REYNOLDS AREA ANTI-MONOTONICITY: narrowing constriction area A_min > 0 strictly increases Re = U / (ν √A_min)",
    paper := "Acoustic Aero-Coupling Lean Formalization 2026-12-04" }

def node_constrictionReynolds_gt_threshold_iff : Foundation.Meta.NodeMeta :=
  { decl := ``constrictionReynolds_gt_threshold_iff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: critical Reynolds-number turbulence onset Re > Re_crit at a vocal-tract constriction"],
    title := "EXACT TURBULENCE-ONSET CONSTRICTION AREA CRITERION: Re > Re_crit ↔ A_min < (U / (ν Re_crit))²",
    paper := "Acoustic Aero-Coupling Lean Formalization 2026-12-04" }

def node_turbulenceExcess_pos_iff : Foundation.Meta.NodeMeta :=
  { decl := ``turbulenceExcess_pos_iff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: positive frication/aspiration turbulence excess max(0, Re - Re_crit) at a vocal-tract constriction"],
    title := "TURBULENCE-EXCESS POSITIVITY EQUIVALENCE: turbulenceExcess U ν A_min Re_crit > 0 ↔ A_min < (U / (ν Re_crit))²",
    paper := "Acoustic Aero-Coupling Lean Formalization 2026-12-04" }

end RegisteredNodes

end Foundation.Rung0.AcousticAeroCoupling
