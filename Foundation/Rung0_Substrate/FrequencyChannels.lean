/-
Rung 0 (pitch: why frequency separates channels, and when a frequency bank repeats) — A DRIVE DETUNED BY Δ PUSHES
A UNIT BY AT MOST 2‖K‖/|Δ| IN TOTAL, HOWEVER LONG IT ACTS, WHILE A RESONANT DRIVE'S PUSH GROWS WITHOUT BOUND; A
DAMPED UNIT'S FORCED RESPONSE IS AT MOST ‖F‖/|Δ|; A BANK OF HARMONICS REPEATS EVERY FUNDAMENTAL PERIOD, AND TWO
FREQUENCIES THAT EVER REPEAT TOGETHER HAVE A RATIONAL RATIO, SO AN IRRATIONAL PAIR NEVER DOES.

The d299 probe (v15/DESIGN.md 11.76) gave the organism's units a detuning. A register driven at detuning Δ answered
with a locked response of exactly F/Δ off resonance (A1), so memories in frequency bands 12 rad/tu apart stopped
competing (A2: 128 memories recalled 0.98 in 8 bands against 0.785 in one). A clock read from a bank of frequencies
aliased when the frequencies were harmonics of one fundamental and not when they were log-spaced (C).

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `detuned_drive_bounded`: ‖∫₀ᵀ K e^{iΔt} dt‖ ≤ 2‖K‖/|Δ| for every T (Δ ≠ 0): the accumulated push of an off-band
  drive is bounded, falling as 1/|Δ|. THE CHANNEL SEPARATION.
* `resonant_drive`: at Δ = 0 the accumulated push is K T: it grows without bound. Only the resonant drive adds up.
* `forced_response_le`: the steady response F / (γ + iΔ) of a unit with damping γ ≥ 0 has size at most ‖F‖/|Δ|: the
  F/Δ law A1 measured (equality when γ = 0).
* `harmonic_bank_recurs`: every harmonic k ω₀ returns to its phase after one fundamental period 2π/ω₀: a bank of
  harmonics repeats, and a clock read from it aliases at that period.
* `joint_recurrence_rational`, `irrational_never_recurs`: if two frequencies both complete whole cycles in the same time
  T ≠ 0, their ratio is rational; so a pair with an irrational ratio never returns to its starting phases together.

SCOPE: linear drives and responses. The nonlinear mode-locking at simple ratios that B1 and B2 measured with
pulse-shaped signals (Arnold tongues, the devil's staircase) is not modelled here.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.FrequencyChannels

open Foundation.Meta Real

/-- **A DETUNED DRIVE'S TOTAL PUSH IS BOUNDED BY 2‖K‖/|Δ|, HOWEVER LONG IT ACTS.** -/
theorem detuned_drive_bounded (K : ℂ) {Δ : ℝ} (hΔ : Δ ≠ 0) (T : ℝ) :
    ‖∫ t in (0:ℝ)..T, K * Complex.exp (((Δ : ℂ) * Complex.I) * t)‖ ≤ 2 * ‖K‖ / |Δ| := by
  have hc : (Δ : ℂ) * Complex.I ≠ 0 := mul_ne_zero (Complex.ofReal_ne_zero.mpr hΔ) Complex.I_ne_zero
  rw [intervalIntegral.integral_const_mul, integral_exp_mul_complex hc]
  have h1 : ‖Complex.exp ((Δ : ℂ) * Complex.I * (T : ℂ))‖ = 1 := by
    have : (Δ : ℂ) * Complex.I * (T : ℂ) = ((Δ * T : ℝ) : ℂ) * Complex.I := by push_cast; ring
    rw [this, Complex.norm_exp_ofReal_mul_I]
  have h0 : ‖Complex.exp ((Δ : ℂ) * Complex.I * ((0 : ℝ) : ℂ))‖ = 1 := by simp
  have hnum : ‖Complex.exp ((Δ : ℂ) * Complex.I * (T : ℂ)) -
      Complex.exp ((Δ : ℂ) * Complex.I * ((0 : ℝ) : ℂ))‖ ≤ 2 := by
    calc _ ≤ ‖Complex.exp ((Δ : ℂ) * Complex.I * (T : ℂ))‖ +
          ‖Complex.exp ((Δ : ℂ) * Complex.I * ((0 : ℝ) : ℂ))‖ := norm_sub_le _ _
      _ = 2 := by rw [h1, h0]; norm_num
  have hden : ‖(Δ : ℂ) * Complex.I‖ = |Δ| := by simp
  have hpos : 0 < |Δ| := abs_pos.mpr hΔ
  rw [norm_mul, norm_div, hden]
  calc ‖K‖ * (‖Complex.exp ((Δ : ℂ) * Complex.I * (T : ℂ)) -
          Complex.exp ((Δ : ℂ) * Complex.I * ((0 : ℝ) : ℂ))‖ / |Δ|)
      ≤ ‖K‖ * (2 / |Δ|) := by gcongr
    _ = 2 * ‖K‖ / |Δ| := by ring

/-- **A RESONANT DRIVE'S PUSH GROWS WITHOUT BOUND: K T.** -/
theorem resonant_drive (K : ℂ) (T : ℝ) :
    ∫ t in (0:ℝ)..T, K * Complex.exp ((((0 : ℝ) : ℂ) * Complex.I) * t) = K * T := by
  simp [mul_comm]

/-- **THE F/Δ LAW: A DAMPED UNIT'S FORCED RESPONSE F / (γ + iΔ) HAS SIZE AT MOST ‖F‖/|Δ|.** -/
theorem forced_response_le (F : ℂ) {γ Δ : ℝ} (hΔ : Δ ≠ 0) :
    ‖F / ((γ : ℂ) + (Δ : ℂ) * Complex.I)‖ ≤ ‖F‖ / |Δ| := by
  rw [norm_div]
  have him : |((γ : ℂ) + (Δ : ℂ) * Complex.I).im| ≤ ‖(γ : ℂ) + (Δ : ℂ) * Complex.I‖ := Complex.abs_im_le_norm _
  have hre : ((γ : ℂ) + (Δ : ℂ) * Complex.I).im = Δ := by simp
  rw [hre] at him
  exact div_le_div_of_nonneg_left (norm_nonneg F) (abs_pos.mpr hΔ) him

/-- **A BANK OF HARMONICS REPEATS EVERY FUNDAMENTAL PERIOD.** -/
theorem harmonic_bank_recurs (k : ℤ) {ω₀ : ℝ} (h : ω₀ ≠ 0) (t : ℝ) :
    Complex.exp (((k * ω₀ * (t + 2 * π / ω₀) : ℝ) : ℂ) * Complex.I) =
      Complex.exp (((k * ω₀ * t : ℝ) : ℂ) * Complex.I) := by
  have hω : (ω₀ : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr h
  have e : ((k * ω₀ * (t + 2 * π / ω₀) : ℝ) : ℂ) * Complex.I =
      ((k * ω₀ * t : ℝ) : ℂ) * Complex.I + (k : ℂ) * (2 * π * Complex.I) := by
    push_cast
    field_simp
  rw [e, Complex.exp_add, Complex.exp_int_mul_two_pi_mul_I, mul_one]

/-- **TWO FREQUENCIES THAT COMPLETE WHOLE CYCLES IN THE SAME TIME HAVE A RATIONAL RATIO.** -/
theorem joint_recurrence_rational {ω₁ ω₂ T : ℝ} {m n : ℤ} (hT : T ≠ 0) (hn : n ≠ 0)
    (h1 : ω₁ * T = 2 * π * m) (h2 : ω₂ * T = 2 * π * n) : ω₁ / ω₂ = (m : ℝ) / n := by
  have hn' : (n : ℝ) ≠ 0 := Int.cast_ne_zero.mpr hn
  have hω₂ : ω₂ ≠ 0 := by
    intro h
    have hz : (2 * π * n : ℝ) = 0 := by rw [← h2, h, zero_mul]
    rcases mul_eq_zero.mp hz with h' | h'
    · exact (by positivity : (2 * π : ℝ) ≠ 0) h'
    · exact hn' h'
  rw [div_eq_div_iff hω₂ hn']
  have key : (ω₁ * n) * T = (m * ω₂) * T := by
    calc (ω₁ * n) * T = (ω₁ * T) * n := by ring
      _ = 2 * π * m * n := by rw [h1]
      _ = (ω₂ * T) * m := by rw [h2]; ring
      _ = (m * ω₂) * T := by ring
  exact mul_right_cancel₀ hT key

/-- **AN IRRATIONAL PAIR NEVER RETURNS TO ITS STARTING PHASES TOGETHER.** -/
theorem irrational_never_recurs {ω₁ ω₂ T : ℝ} (hirr : Irrational (ω₁ / ω₂)) (hT : T ≠ 0) :
    ¬ ∃ m n : ℤ, n ≠ 0 ∧ ω₁ * T = 2 * π * m ∧ ω₂ * T = 2 * π * n := by
  rintro ⟨m, n, hn, h1, h2⟩
  have hq := joint_recurrence_rational hT hn h1 h2
  exact hirr ⟨(m : ℚ) / n, by push_cast; exact hq.symm⟩

/-! ## Bounded theorem-graph surface -/

def node_detuned_drive_bounded : NodeMeta :=
  { decl := ``detuned_drive_bounded, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.76, d299 A1: the locked response of a register driven at detuning D is F/D off resonance (measured ratio 1.00 at four drives)",
                "receipt: DESIGN 11.76, d299 A2: 128 memories in 8 frequency bands 12 rad/tu apart recall 0.98 against 0.785 in one band"],
    title := "A drive detuned by Δ pushes a unit by at most 2‖K‖/|Δ| in total, however long it acts: frequency bands separate channels",
    paper := "FrequencyChannels.lean; v15/DESIGN.md 11.76" }

def node_resonant_drive : NodeMeta :=
  { decl := ``resonant_drive, rung := 0, kind := .proven, root := .mathematics,
    title := "A resonant drive's accumulated push is K T: only the resonant drive adds up",
    paper := "FrequencyChannels.lean" }

def node_forced_response_le : NodeMeta :=
  { decl := ``forced_response_le, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.76, d299 A1: coherent response x detuning / drive = 1.00 off resonance"],
    title := "A damped unit's forced response F / (γ + iΔ) has size at most ‖F‖/|Δ| (the F/Δ law)",
    paper := "FrequencyChannels.lean; v15/DESIGN.md 11.76" }

def node_harmonic_bank_recurs : NodeMeta :=
  { decl := ``harmonic_bank_recurs, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.76, d299 C: a clock read from harmonics {1..6} aliases (catastrophic errors 0.80-0.98 from t = 12 with locked populations); log-spaced frequencies stay under 0.10 to t = 40"],
    title := "Every harmonic k ω₀ returns to its phase after one fundamental period 2π/ω₀: a harmonic clock aliases",
    paper := "FrequencyChannels.lean; v15/DESIGN.md 11.76" }

def node_joint_recurrence_rational : NodeMeta :=
  { decl := ``joint_recurrence_rational, rung := 0, kind := .proven, root := .mathematics,
    title := "Two frequencies that complete whole cycles in the same time have a rational ratio",
    paper := "FrequencyChannels.lean" }

def node_irrational_never_recurs : NodeMeta :=
  { decl := ``irrational_never_recurs, rung := 0, kind := .proven, root := .mathematics,
    title := "A pair of frequencies with an irrational ratio never returns to its starting phases together",
    paper := "FrequencyChannels.lean" }

end Foundation.Rung0.FrequencyChannels
