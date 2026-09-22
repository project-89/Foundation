import Mathlib

/- Real clamped dual-rail readout and conditional finite-error composition.
   The equilibrium is an analytic object, never a runtime initial condition.
   This is not a proof of Euler convergence, f32/libm accuracy or learning. -/
noncomputable section
namespace Foundation.Rung0.RR03PhaseReadoutBridge

def cuePhase : Bool → ℝ
  | true => Real.pi / 2
  | false => 3 * Real.pi / 2

def cueSign : Bool → ℝ
  | true => 1
  | false => -1

def railTerm (w : ℝ) (s : Bool) (θ : ℝ) : ℝ :=
  max w 0 / 512 * Real.sin (cuePhase s - θ) +
    max (-w) 0 / 512 * Real.sin (cuePhase (!s) - θ)

def score {n : ℕ} (w : Fin n → ℝ) (s : Fin n → Bool) : ℝ :=
  (∑ i, w i * cueSign (s i)) / 4

def networkDrift {n : ℕ} (w : Fin n → ℝ) (s : Fin n → Bool) (θ : ℝ) : ℝ :=
  (∑ i, railTerm (w i) (s i) θ) + Real.sin (0 - θ)

def drift (z θ : ℝ) : ℝ := z / 128 * Real.cos θ - Real.sin θ
def equilibrium (z : ℝ) : ℝ := Real.arctan (z / 128)
def decoder (θ : ℝ) : ℝ := 128 * Real.tan θ

def decode (x : ℝ) : Option Bool := by
  classical
  exact if (1 / 2 : ℝ) < x then some true else
    if x < (-1 / 2 : ℝ) then some false else none

theorem rails_nonnegative (w : ℝ) :
    0 ≤ max w 0 / 512 ∧ 0 ≤ max (-w) 0 / 512 := by
  constructor <;> positivity

theorem rails_difference (w : ℝ) : max w 0 - max (-w) 0 = w := by
  by_cases h : 0 ≤ w
  · rw [max_eq_left h, max_eq_right (neg_nonpos.mpr h)]
    ring
  · have hw : w ≤ 0 := le_of_lt (lt_of_not_ge h)
    rw [max_eq_right hw, max_eq_left (neg_nonneg.mpr hw)]
    ring

theorem positive_phase_sine (θ : ℝ) :
    Real.sin (Real.pi / 2 - θ) = Real.cos θ :=
  Real.sin_pi_div_two_sub θ

theorem negative_phase_sine (θ : ℝ) :
    Real.sin (3 * Real.pi / 2 - θ) = -Real.cos θ := by
  have h : 3 * Real.pi / 2 - θ = Real.pi + (Real.pi / 2 - θ) := by ring
  rw [h, Real.sin_add]
  simp [Real.sin_pi_div_two_sub]

theorem rail_term_identity (w : ℝ) (s : Bool) (θ : ℝ) :
    railTerm w s θ = (w * cueSign s / 512) * Real.cos θ := by
  cases s with
  | false =>
    change max w 0 / 512 * Real.sin (3 * Real.pi / 2 - θ) +
      max (-w) 0 / 512 * Real.sin (Real.pi / 2 - θ) =
      (w * (-1) / 512) * Real.cos θ
    rw [negative_phase_sine, positive_phase_sine]
    calc
      _ = -(max w 0 - max (-w) 0) / 512 * Real.cos θ := by ring
      _ = _ := by rw [rails_difference]; ring
  | true =>
    change max w 0 / 512 * Real.sin (Real.pi / 2 - θ) +
      max (-w) 0 / 512 * Real.sin (3 * Real.pi / 2 - θ) =
      (w * 1 / 512) * Real.cos θ
    rw [positive_phase_sine, negative_phase_sine]
    calc
      _ = (max w 0 - max (-w) 0) / 512 * Real.cos θ := by ring
      _ = _ := by rw [rails_difference]; ring

theorem network_drift_identity {n : ℕ} (w : Fin n → ℝ) (s : Fin n → Bool)
    (θ : ℝ) : networkDrift w s θ = drift (score w s) θ := by
  unfold networkDrift
  simp_rw [rail_term_identity]
  simp only [zero_sub, Real.sin_neg, ← Finset.sum_mul, ← Finset.sum_div]
  unfold drift score
  ring

theorem cue_sign_abs (s : Bool) : |cueSign s| = 1 := by
  cases s <;> norm_num [cueSign]

theorem bounded_bank_score (w : Fin 16 → ℝ) (s : Fin 16 → Bool)
    (hw : ∀ i, |w i| ≤ 32) : |score w s| ≤ 128 := by
  have he : ∀ i, |w i * cueSign (s i)| ≤ 32 := by
    intro i
    simpa [abs_mul, cue_sign_abs] using hw i
  have hs : |∑ i, w i * cueSign (s i)| ≤ 512 := by
    calc
      _ ≤ ∑ i, |w i * cueSign (s i)| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ _i : Fin 16, (32 : ℝ) := Finset.sum_le_sum (fun i _ => he i)
      _ = 512 := by norm_num
  unfold score
  rw [abs_div]
  norm_num only [Nat.abs_ofNat]
  linarith

theorem equilibrium_branch (z : ℝ) :
    -(Real.pi / 2) < equilibrium z ∧ equilibrium z < Real.pi / 2 :=
  Real.arctan_mem_Ioo (z / 128)

theorem equilibrium_cos_positive (z : ℝ) : 0 < Real.cos (equilibrium z) :=
  Real.cos_arctan_pos (z / 128)

theorem equilibrium_drift (z : ℝ) : drift z (equilibrium z) = 0 := by
  unfold drift equilibrium
  rw [Real.cos_arctan, Real.sin_arctan]
  ring

theorem equilibrium_decoder (z : ℝ) : decoder (equilibrium z) = z := by
  unfold decoder equilibrium
  rw [Real.tan_arctan]
  ring

theorem drift_derivative (z θ : ℝ) :
    HasDerivAt (drift z) (-(z / 128) * Real.sin θ - Real.cos θ) θ := by
  unfold drift
  convert ((Real.hasDerivAt_cos θ).const_mul (z / 128)).sub
    (Real.hasDerivAt_sin θ) using 1 <;> ring

theorem equilibrium_negative_linearization (z : ℝ) :
    -(z / 128) * Real.sin (equilibrium z) - Real.cos (equilibrium z) < 0 := by
  have he := equilibrium_drift z
  unfold drift at he
  have hs : Real.sin (equilibrium z) = z / 128 * Real.cos (equilibrium z) := by
    linarith
  rw [hs]
  have hp : 0 < ((z / 128) ^ 2 + 1) * Real.cos (equilibrium z) :=
    mul_pos (by positivity) (equilibrium_cos_positive z)
  nlinarith

theorem readout_error_composition (r z y er el : ℝ)
    (hr : |r-z| ≤ er) (hl : |z-y| ≤ el) : |r-y| ≤ er+el := by
  calc
    |r-y| ≤ |r-z| + |z-y| := abs_sub_le _ _ _
    _ ≤ er+el := add_le_add hr hl

theorem concrete_error_composition (r z y : ℝ)
    (hr : |r-z| ≤ (1/64 : ℝ)) (hl : |z-y| ≤ (1/4 : ℝ)) :
    |r-y| ≤ (17/64 : ℝ) := by
  convert readout_error_composition r z y (1/64) (1/4) hr hl using 1 <;> norm_num

theorem positive_bit_preserved (r z : ℝ)
    (hr : |r-z| ≤ (1/64 : ℝ)) (hl : |z-1| ≤ (1/4 : ℝ)) :
    decode r = some true := by
  have h := (abs_le.mp (concrete_error_composition r z 1 hr hl)).1
  have ht : (1/2 : ℝ) < r := by linarith
  unfold decode
  rw [if_pos ht]

theorem negative_bit_preserved (r z : ℝ)
    (hr : |r-z| ≤ (1/64 : ℝ)) (hl : |z-(-1)| ≤ (1/4 : ℝ)) :
    decode r = some false := by
  have h := (abs_le.mp (concrete_error_composition r z (-1) hr hl)).2
  have ht : r < (-1/2 : ℝ) := by linarith
  have hn : ¬(1/2 : ℝ) < r := by linarith
  unfold decode
  rw [if_neg hn, if_pos ht]

#print axioms rails_nonnegative
#print axioms rails_difference
#print axioms positive_phase_sine
#print axioms negative_phase_sine
#print axioms rail_term_identity
#print axioms network_drift_identity
#print axioms cue_sign_abs
#print axioms bounded_bank_score
#print axioms equilibrium_branch
#print axioms equilibrium_cos_positive
#print axioms equilibrium_drift
#print axioms equilibrium_decoder
#print axioms drift_derivative
#print axioms equilibrium_negative_linearization
#print axioms readout_error_composition
#print axioms concrete_error_composition
#print axioms positive_bit_preserved
#print axioms negative_bit_preserved

end Foundation.Rung0.RR03PhaseReadoutBridge
