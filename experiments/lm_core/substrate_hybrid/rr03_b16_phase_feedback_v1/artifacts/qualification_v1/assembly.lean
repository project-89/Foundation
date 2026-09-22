import Mathlib

/- B14 finite error-certificate consumer. Not Python/GS/hardware refinement,
   and not a premise that an oscillator reader meets the readout error bound.
   An admitted revision starts a new finite segment; refused attempted labels
   and expired history do not inherit its correctness guarantee. -/
noncomputable section
namespace Foundation.Rung0.RR03FinitePrecisionBridge

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN Vec"
  s.flush

abbrev Vec (n : ℕ) := Fin n → ℝ

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN dot"
  s.flush

def dot {n : ℕ} (w c : Vec n) : ℝ := ∑ i, w i * c i

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN update"
  s.flush

def update {n : ℕ} (w v r : Vec n) (e : ℝ) : Vec n :=
  fun i => w i + e * v i + r i

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN decode"
  s.flush

def decode (x : ℝ) : Option Bool := by
  classical
  exact if (1 / 2 : ℝ) < x then some true else
    if x < (-1 / 2 : ℝ) then some false else none

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN scale"
  s.flush

def scale : ℝ := 16777216
#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN rho"
  s.flush

def rho : ℝ := 1 / (2 * scale)
#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN eta"
  s.flush

def eta : ℝ := 1 / 65536
#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN driftBudget"
  s.flush

def driftBudget : ℝ := 256 * eta + 2 / scale

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN dot_update"
  s.flush

theorem dot_update {n : ℕ} (w v r p : Vec n) (e : ℝ) :
    dot (update w v r e) p = dot w p + e * dot v p + dot r p := by
  unfold dot update
  simp only [add_mul, mul_assoc, Finset.sum_add_distrib, Finset.mul_sum]

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN target_identity"
  s.flush

theorem target_identity {n : ℕ} (w v r c : Vec n) (y z : ℝ) :
    dot (update w v r (y-z)) c - y =
      (dot w c-z) + (y-z) * (dot v c-1) + dot r c := by
  rw [dot_update]
  ring

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN collateral_identity"
  s.flush

theorem collateral_identity {n : ℕ} (w v r p : Vec n) (e : ℝ) :
    dot (update w v r e) p - dot w p = e * dot v p + dot r p := by
  rw [dot_update]
  ring

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN abs_three"
  s.flush

theorem abs_three (a b c : ℝ) : |a+b+c| ≤ |a|+|b|+|c| := by
  calc
    |a+b+c| ≤ |a+b|+|c| := abs_add_le _ _
    _ ≤ |a|+|b|+|c| := by linarith [abs_add_le a b]

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN product_bound"
  s.flush

theorem product_bound (a b E t : ℝ) (ha : |a| ≤ E) (hb : |b| ≤ t) :
    |a*b| ≤ E*t := by
  rw [abs_mul]
  exact mul_le_mul ha hb (abs_nonneg b) (le_trans (abs_nonneg a) ha)

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN rounding_dot_bound"
  s.flush

theorem rounding_dot_bound {n : ℕ} (r c : Vec n) (d : ℝ)
    (h : ∀ i, |r i| ≤ d) : |dot r c| ≤ d * (∑ i, |c i|) := by
  calc
    |dot r c| ≤ ∑ i, |r i*c i| := Finset.abs_sum_le_sum_abs _ _
    _ = ∑ i, |r i| * |c i| := by simp_rw [abs_mul]
    _ ≤ ∑ i, d*|c i| := Finset.sum_le_sum (fun i _ =>
      mul_le_mul_of_nonneg_right (h i) (abs_nonneg _))
    _ = d * (∑ i, |c i|) := by rw [Finset.mul_sum]

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN signed_cue_l1"
  s.flush

theorem signed_cue_l1 (c : Vec 16)
    (h : ∀ i, c i = (1/4 : ℝ) ∨ c i = (-1/4 : ℝ)) :
    (∑ i, |c i|) = 4 := by
  have hi : ∀ i, |c i| = (1/4 : ℝ) := by
    intro i
    rcases h i with hp | hn
    · rw [hp]; norm_num
    · rw [hn]; norm_num
  simp_rw [hi]
  norm_num

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN coordinate_rounding_effect"
  s.flush

theorem coordinate_rounding_effect {n : ℕ} (r c : Vec n) (S : ℝ)
    (hs : 0 < S) (hc : (∑ i, |c i|) = 4)
    (hr : ∀ i, |r i| ≤ 1/(2*S)) : |dot r c| ≤ 2/S := by
  have h := rounding_dot_bound r c (1/(2*S)) hr
  rw [hc] at h
  convert h using 1 <;> field_simp [ne_of_gt hs] <;> ring

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN target_bound"
  s.flush

theorem target_bound {n : ℕ} (w v r c : Vec n) (y z E t d readError : ℝ)
    (hz : |dot w c-z| ≤ readError) (he : |y-z| ≤ E)
    (hv : |dot v c-1| ≤ t) (hr : |dot r c| ≤ d) :
    |dot (update w v r (y-z)) c-y| ≤ readError+E*t+d := by
  rw [target_identity]
  have hp := product_bound (y-z) (dot v c-1) E t he hv
  calc
    |(dot w c-z)+(y-z)*(dot v c-1)+dot r c| ≤
        |dot w c-z|+|(y-z)*(dot v c-1)|+|dot r c| := abs_three _ _ _
    _ ≤ readError+E*t+d := by linarith

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN protected_bound"
  s.flush

theorem protected_bound {n : ℕ} (w v r p : Vec n) (e E t d : ℝ)
    (he : |e| ≤ E) (hv : |dot v p| ≤ t) (hr : |dot r p| ≤ d) :
    |dot (update w v r e) p-dot w p| ≤ E*t+d := by
  rw [collateral_identity]
  have hp := product_bound e (dot v p) E t he hv
  calc
    |e*dot v p+dot r p| ≤ |e*dot v p|+|dot r p| := abs_add_le _ _
    _ ≤ E*t+d := by linarith

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN finite_accumulation"
  s.flush

theorem finite_accumulation (f : ℕ → ℝ) (truth A D : ℝ) (n : ℕ)
    (h0 : |f 0-truth| ≤ A)
    (hstep : ∀ k, k < n → |f (k+1)-f k| ≤ D) :
    |f n-truth| ≤ A+(n : ℝ)*D := by
  revert hstep
  induction n with
  | zero => intro _; simpa using h0
  | succ n ih =>
      intro hstep
      have hn := ih (fun k hk => hstep k (Nat.lt_trans hk (Nat.lt_succ_self n)))
      have hs := hstep n (Nat.lt_succ_self n)
      have hsum := abs_add_le (f (n+1)-f n) (f n-truth)
      have hid : f (n+1)-f n+(f n-truth) = f (n+1)-truth := by ring
      rw [hid] at hsum
      push_cast
      nlinarith

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN reader_composition"
  s.flush

theorem reader_composition (score reading truth A R : ℝ)
    (hs : |score-truth| ≤ A) (hr : |reading-score| ≤ R) :
    |reading-truth| ≤ A+R := by
  have h := abs_add_le (reading-score) (score-truth)
  have hid : reading-score+(score-truth) = reading-truth := by ring
  rw [hid] at h
  linarith

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN true_threshold"
  s.flush

theorem true_threshold (x error : ℝ) (h : |x-1| ≤ error)
    (he : error < 1/2) : decode x = some true := by
  have hx := (abs_lt.mp (lt_of_le_of_lt h he)).1
  have hp : (1/2 : ℝ) < x := by linarith
  unfold decode
  rw [if_pos hp]

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN false_threshold"
  s.flush

theorem false_threshold (x error : ℝ) (h : |x-(-1)| ≤ error)
    (he : error < 1/2) : decode x = some false := by
  have hx := (abs_lt.mp (lt_of_le_of_lt h he)).2
  have hn : x < (-1/2 : ℝ) := by linarith
  have hp : ¬ (1/2 : ℝ) < x := by linarith
  unfold decode
  rw [if_neg hp, if_pos hn]

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN integer_rounding_certificate"
  s.flush

theorem integer_rounding_certificate (a b q : ℤ) (hb : 0 < b)
    (h : 2*|b*q-a| ≤ b) : |(q : ℝ)-(a : ℝ)/(b : ℝ)| ≤ 1/2 := by
  have hb' : (0 : ℝ) < b := by exact_mod_cast hb
  have h' : (2 : ℝ)*|(b : ℝ)*(q : ℝ)-(a : ℝ)| ≤ (b : ℝ) := by exact_mod_cast h
  have hid : (q : ℝ)-(a : ℝ)/(b : ℝ) =
      ((b : ℝ)*(q : ℝ)-(a : ℝ))/(b : ℝ) := by
    field_simp [ne_of_gt hb'] <;> ring
  rw [hid, abs_div, abs_of_pos hb']
  apply (div_le_iff₀ hb').2
  linarith

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN scaled_rounding_certificate"
  s.flush

theorem scaled_rounding_certificate (a S q : ℤ) (hs : 0 < S)
    (h : 2*|S*q-a| ≤ S) :
    |(q : ℝ)/(S : ℝ)-(a : ℝ)/(S : ℝ)^2| ≤ 1/(2*(S : ℝ)) := by
  have hs' : (0 : ℝ) < S := by exact_mod_cast hs
  have h' := integer_rounding_certificate a S q hs h
  have hid : (q : ℝ)/(S : ℝ)-(a : ℝ)/(S : ℝ)^2 =
      ((q : ℝ)-(a : ℝ)/(S : ℝ))/(S : ℝ) := by
    field_simp [ne_of_gt hs'] <;> ring
  rw [hid, abs_div, abs_of_pos hs']
  apply (div_le_iff₀ hs').2
  calc
    |(q : ℝ)-(a : ℝ)/(S : ℝ)| ≤ 1/2 := h'
    _ = 1/(2*(S : ℝ))*(S : ℝ) := by field_simp

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN target_guard_decode"
  s.flush

theorem target_guard_decode (d : ℤ) (h : |d-281474976710656| ≤ 4294967296) :
    |(d : ℝ)/scale^2-1| ≤ eta := by
  have h' : |(d : ℝ)-281474976710656| ≤ 4294967296 := by exact_mod_cast h
  rw [abs_le] at h' ⊢
  norm_num [scale, eta]
  constructor <;> linarith [h'.1, h'.2]

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN protected_guard_decode"
  s.flush

theorem protected_guard_decode (d : ℤ) (h : |d| ≤ 4294967296) :
    |(d : ℝ)/scale^2| ≤ eta := by
  have h' : |(d : ℝ)| ≤ 4294967296 := by exact_mod_cast h
  rw [abs_le] at h' ⊢
  norm_num [scale, eta]
  constructor <;> linarith [h'.1, h'.2]

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN error_guard_decode"
  s.flush

theorem error_guard_decode (e : ℤ) (h : |e| ≤ 4294967296) :
    |(e : ℝ)/scale| ≤ 256 := by
  have h' : |(e : ℝ)| ≤ 4294967296 := by exact_mod_cast h
  rw [abs_le] at h' ⊢
  norm_num [scale]
  constructor <;> linarith [h'.1, h'.2]

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN concrete_budget"
  s.flush

theorem concrete_budget :
    scale = (2 : ℝ)^24 ∧ 0 ≤ driftBudget ∧
      rho+32*driftBudget+rho = 1/8+65/16777216 ∧
      rho+32*driftBudget+rho < 1/4 := by
  norm_num [scale, rho, eta, driftBudget]

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN thirty_two_with_reader"
  s.flush

theorem thirty_two_with_reader (f : ℕ → ℝ) (truth reading : ℝ) (n : ℕ)
    (hn : n ≤ 31) (h0 : |f 0-truth| ≤ rho+driftBudget)
    (hstep : ∀ k, k < n → |f (k+1)-f k| ≤ driftBudget)
    (hr : |reading-f n| ≤ rho) : |reading-truth| < 1/4 := by
  have ha := finite_accumulation f truth (rho+driftBudget) driftBudget n h0 hstep
  have hread := reader_composition (f n) reading truth
    (rho+driftBudget+(n : ℝ)*driftBudget) rho ha hr
  have hn' : (n : ℝ) ≤ 31 := by exact_mod_cast hn
  have hd := concrete_budget.2.1
  have hmul := mul_le_mul_of_nonneg_right hn' hd
  have hbudget := concrete_budget.2.2.2
  linarith

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN episode_true"
  s.flush

theorem episode_true (f : ℕ → ℝ) (reading : ℝ) (n : ℕ)
    (hn : n ≤ 31) (h0 : |f 0-1| ≤ rho+driftBudget)
    (hstep : ∀ k, k < n → |f (k+1)-f k| ≤ driftBudget)
    (hr : |reading-f n| ≤ rho) : decode reading = some true := by
  have h := thirty_two_with_reader f 1 reading n hn h0 hstep hr
  exact true_threshold reading (1/4) (le_of_lt h) (by norm_num)

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN episode_false"
  s.flush

theorem episode_false (f : ℕ → ℝ) (reading : ℝ) (n : ℕ)
    (hn : n ≤ 31) (h0 : |f 0-(-1)| ≤ rho+driftBudget)
    (hstep : ∀ k, k < n → |f (k+1)-f k| ≤ driftBudget)
    (hr : |reading-f n| ≤ rho) : decode reading = some false := by
  have h := thirty_two_with_reader f (-1) reading n hn h0 hstep hr
  exact false_threshold reading (1/4) (le_of_lt h) (by norm_num)

#print axioms dot_update
#print axioms target_identity
#print axioms collateral_identity
#print axioms abs_three
#print axioms product_bound
#print axioms rounding_dot_bound
#print axioms signed_cue_l1
#print axioms coordinate_rounding_effect
#print axioms target_bound
#print axioms protected_bound
#print axioms finite_accumulation
#print axioms reader_composition
#print axioms true_threshold
#print axioms false_threshold
#print axioms integer_rounding_certificate
#print axioms scaled_rounding_certificate
#print axioms target_guard_decode
#print axioms protected_guard_decode
#print axioms error_guard_decode
#print axioms concrete_budget
#print axioms thirty_two_with_reader
#print axioms episode_true
#print axioms episode_false

end Foundation.Rung0.RR03FinitePrecisionBridge
end

/- B16: appended to the exact accepted B14 Mathlib-only source by reversible
   assembly. R binds the actual consumed binary64 score, not a reconstruction.
   Integer/float bit identities and phase accuracy remain checked premises. -/
noncomputable section
namespace Foundation.Rung0.RR03PhaseFeedbackBridge
open Foundation.Rung0.RR03FinitePrecisionBridge

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN phaseError"
  s.flush

def phaseError : ℝ := 1/64

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN consumed_feedback_composition"
  s.flush

theorem consumed_feedback_composition (bankScore consumed quantized R Q : ℝ)
    (hr : |bankScore-consumed| ≤ R) (hq : |consumed-quantized| ≤ Q) :
    |bankScore-quantized| ≤ R+Q := by
  have h := abs_add_le (bankScore-consumed) (consumed-quantized)
  have hid : bankScore-consumed+(consumed-quantized) = bankScore-quantized := by ring
  rw [hid] at h
  linarith

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN bounded_division_conversion"
  s.flush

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

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN tiny_divisor_bound"
  s.flush

theorem tiny_divisor_bound (M D : ℝ) (hm0 : 0 ≤ M)
    (hm : M < 9007199254740992) (hd : 36028797018963968 ≤ D) :
    |M/D| < 1/4 := by
  have hd0 : 0 < D := by linarith
  rw [abs_of_nonneg (div_nonneg hm0 (le_of_lt hd0))]
  apply (div_lt_iff₀ hd0).2
  linarith

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN tiny_conversion"
  s.flush

theorem tiny_conversion (consumed magnitude : ℝ)
    (hm : |magnitude| < 1/4) (hdecoded : |consumed| = |magnitude|/scale) :
    |consumed-(0 : ℝ)/scale| ≤ rho := by
  simp only [zero_div, sub_zero]
  rw [hdecoded]
  norm_num [rho, scale]
  linarith

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN divisor_from_exponent"
  s.flush

theorem divisor_from_exponent (d : ℕ) (hd : 55 ≤ d) :
    (36028797018963968 : ℝ) ≤ 2^d := by
  have hp : (2 : ℝ)^55 ≤ 2^d := pow_le_pow_right₀ (by norm_num) hd
  norm_num at hp
  exact hp

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN bounded_divisor_width"
  s.flush

theorem bounded_divisor_width (d : ℕ) (hd : d < 55) :
    (0 : ℤ) < 2^d ∧ (2 : ℤ)^d < 2^55 := by
  constructor
  · positivity
  · exact pow_lt_pow_right₀ (by norm_num) hd

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN phase_target_bound"
  s.flush

theorem phase_target_bound {n : ℕ} (w v r c : Vec n) (y consumed quantized : ℝ)
    (hp : |dot w c-consumed| ≤ phaseError)
    (hq : |consumed-quantized| ≤ rho) (he : |y-quantized| ≤ 256)
    (hv : |dot v c-1| ≤ eta) (hr : |dot r c| ≤ 2/scale) :
    |dot (update w v r (y-quantized)) c-y| ≤ phaseError+rho+driftBudget := by
  have hz := consumed_feedback_composition (dot w c) consumed quantized phaseError rho hp hq
  have h := target_bound w v r c y quantized 256 eta (2/scale) (phaseError+rho) hz he hv hr
  simpa [driftBudget, add_assoc] using h

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN phase_protected_bound"
  s.flush

theorem phase_protected_bound {n : ℕ} (w v r p : Vec n) (e : ℝ)
    (he : |e| ≤ 256) (hv : |dot v p| ≤ eta) (hr : |dot r p| ≤ 2/scale) :
    |dot (update w v r e) p-dot w p| ≤ driftBudget := by
  exact protected_bound w v r p e 256 eta (2/scale) he hv hr

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN concrete_phase_budget"
  s.flush

theorem concrete_phase_budget :
    0 ≤ driftBudget ∧ 2*phaseError+rho+32*driftBudget < 1/4 ∧ (1/4 : ℝ) < 1/2 := by
  norm_num [phaseError, rho, driftBudget, eta, scale]

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN phase_episode_margin"
  s.flush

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

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN phase_true"
  s.flush

theorem phase_true (f : ℕ → ℝ) (reading : ℝ) (n : ℕ)
    (hn : n ≤ 31) (h0 : |f 0-1| ≤ phaseError+rho+driftBudget)
    (hstep : ∀ k, k < n → |f (k+1)-f k| ≤ driftBudget)
    (hr : |reading-f n| ≤ phaseError) : decode reading = some true := by
  have h := phase_episode_margin f 1 reading n hn h0 hstep hr
  exact true_threshold reading (1/4) (le_of_lt h) (by norm_num)

#eval do
  let s ← IO.getStderr
  s.putStrLn "RR03_B16_BEGIN phase_false"
  s.flush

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
