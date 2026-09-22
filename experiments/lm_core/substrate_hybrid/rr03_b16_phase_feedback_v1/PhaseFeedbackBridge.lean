/- B16: appended to the exact accepted B14 Mathlib-only source by reversible
   assembly. R binds the actual consumed binary64 score, not a reconstruction.
   Integer/float bit identities and phase accuracy remain checked premises. -/
noncomputable section
namespace Foundation.Rung0.RR03PhaseFeedbackBridge
open Foundation.Rung0.RR03FinitePrecisionBridge

def phaseError : ℝ := 1/64

theorem consumed_feedback_composition (bankScore consumed quantized R Q : ℝ)
    (hr : |bankScore-consumed| ≤ R) (hq : |consumed-quantized| ≤ Q) :
    |bankScore-quantized| ≤ R+Q := by
  have h := abs_add_le (bankScore-consumed) (consumed-quantized)
  have hid : bankScore-consumed+(consumed-quantized) = bankScore-quantized := by ring
  rw [hid] at h
  linarith

theorem bounded_division_conversion (a b k : ℤ) (consumed : ℝ)
    (hb : 0 < b) (hround : 2*|b*k-a| ≤ b)
    (hdecoded : consumed = (a : ℝ)/(b : ℝ)/scale) :
    |consumed-(k : ℝ)/scale| ≤ rho := by
  have h := integer_rounding_certificate a b k hb hround
  have hs : (0 : ℝ) < scale := by norm_num [scale]
  rw [hdecoded]
  have hid : (a : ℝ)/(b : ℝ)/scale-(k : ℝ)/scale =
      -((k : ℝ)-(a : ℝ)/(b : ℝ))/scale := by ring
  rw [hid, abs_div, abs_neg, abs_of_pos hs]
  apply (div_le_iff₀ hs).2
  norm_num [rho, scale] at *
  exact h

theorem tiny_divisor_bound (M D : ℝ) (hm0 : 0 ≤ M)
    (hm : M < 9007199254740992) (hd : 36028797018963968 ≤ D) :
    |M/D| < 1/4 := by
  have hd0 : 0 < D := by linarith
  rw [abs_of_nonneg (div_nonneg hm0 (le_of_lt hd0))]
  apply (div_lt_iff₀ hd0).2
  linarith

theorem tiny_conversion (consumed magnitude : ℝ)
    (hm : |magnitude| < 1/4) (hdecoded : |consumed| = |magnitude|/scale) :
    |consumed-(0 : ℝ)/scale| ≤ rho := by
  simp only [zero_div, sub_zero]
  rw [hdecoded]
  norm_num [rho, scale]
  linarith

theorem divisor_from_exponent (d : ℕ) (hd : 55 ≤ d) :
    (36028797018963968 : ℝ) ≤ 2^d := by
  have hp : (2 : ℝ)^55 ≤ 2^d := pow_le_pow_right₀ (by norm_num) hd
  norm_num at hp
  exact hp

theorem bounded_divisor_width (d : ℕ) (hd : d < 55) :
    (0 : ℤ) < 2^d ∧ (2 : ℤ)^d < 2^55 := by
  constructor
  · positivity
  · exact pow_lt_pow_right₀ (by norm_num) hd

theorem phase_target_bound {n : ℕ} (w v r c : Vec n) (y consumed quantized : ℝ)
    (hp : |dot w c-consumed| ≤ phaseError)
    (hq : |consumed-quantized| ≤ rho) (he : |y-quantized| ≤ 256)
    (hv : |dot v c-1| ≤ eta) (hr : |dot r c| ≤ 2/scale) :
    |dot (update w v r (y-quantized)) c-y| ≤ phaseError+rho+driftBudget := by
  have hz := consumed_feedback_composition (dot w c) consumed quantized phaseError rho hp hq
  have h := target_bound w v r c y quantized 256 eta (2/scale) (phaseError+rho) hz he hv hr
  simpa [driftBudget, add_assoc] using h

theorem phase_protected_bound {n : ℕ} (w v r p : Vec n) (e : ℝ)
    (he : |e| ≤ 256) (hv : |dot v p| ≤ eta) (hr : |dot r p| ≤ 2/scale) :
    |dot (update w v r e) p-dot w p| ≤ driftBudget := by
  exact protected_bound w v r p e 256 eta (2/scale) he hv hr

theorem concrete_phase_budget :
    0 ≤ driftBudget ∧ 2*phaseError+rho+32*driftBudget < 1/4 ∧ (1/4 : ℝ) < 1/2 := by
  norm_num [phaseError, rho, driftBudget, eta, scale]

theorem phase_episode_margin (f : ℕ → ℝ) (truth reading : ℝ) (n : ℕ)
    (hn : n ≤ 31) (h0 : |f 0-truth| ≤ phaseError+rho+driftBudget)
    (hstep : ∀ k, k < n → |f (k+1)-f k| ≤ driftBudget)
    (hr : |reading-f n| ≤ phaseError) : |reading-truth| < 1/4 := by
  have ha := finite_accumulation f truth (phaseError+rho+driftBudget) driftBudget n h0 hstep
  have h := reader_composition (f n) reading truth
    (phaseError+rho+driftBudget+(n : ℝ)*driftBudget) phaseError ha hr
  have hn' : (n : ℝ) ≤ 31 := by exact_mod_cast hn
  have hd := concrete_phase_budget.1
  have hm := mul_le_mul_of_nonneg_right hn' hd
  have hb := concrete_phase_budget.2.1
  linarith

theorem phase_true (f : ℕ → ℝ) (reading : ℝ) (n : ℕ)
    (hn : n ≤ 31) (h0 : |f 0-1| ≤ phaseError+rho+driftBudget)
    (hstep : ∀ k, k < n → |f (k+1)-f k| ≤ driftBudget)
    (hr : |reading-f n| ≤ phaseError) : decode reading = some true := by
  have h := phase_episode_margin f 1 reading n hn h0 hstep hr
  exact true_threshold reading (1/4) (le_of_lt h) (by norm_num)

theorem phase_false (f : ℕ → ℝ) (reading : ℝ) (n : ℕ)
    (hn : n ≤ 31) (h0 : |f 0-(-1)| ≤ phaseError+rho+driftBudget)
    (hstep : ∀ k, k < n → |f (k+1)-f k| ≤ driftBudget)
    (hr : |reading-f n| ≤ phaseError) : decode reading = some false := by
  have h := phase_episode_margin f (-1) reading n hn h0 hstep hr
  exact false_threshold reading (1/4) (le_of_lt h) (by norm_num)

#print axioms consumed_feedback_composition
#print axioms bounded_division_conversion
#print axioms tiny_divisor_bound
#print axioms tiny_conversion
#print axioms divisor_from_exponent
#print axioms bounded_divisor_width
#print axioms phase_target_bound
#print axioms phase_protected_bound
#print axioms concrete_phase_budget
#print axioms phase_episode_margin
#print axioms phase_true
#print axioms phase_false

end Foundation.Rung0.RR03PhaseFeedbackBridge
end
