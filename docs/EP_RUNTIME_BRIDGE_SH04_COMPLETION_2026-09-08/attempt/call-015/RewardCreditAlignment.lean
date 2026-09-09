/-
Diagnostic forward-score/ideal-Gibbs derivative correspondence and an actual
useful reciprocal EP write. The ideal derivative is not a gradient certificate
for the quantized sampler, and the EP update is not replaced by that score.
-/
import Foundation.Rung0_Substrate.RewardCreditControls

namespace Foundation.Rung0.RewardCreditAlignment

open BoundedLocalAssociationLearning ObservedSuccessorAssociationLearning
open BoundedSuccessorActuation FiniteSuccessorTrajectories
open SuccessorTrajectoryPushforward RewardGatedSuccessorCredit RewardCreditControls
open MeasureTheory
open scoped BigOperators ENNReal
noncomputable section

/-- A local forward score observable at the time of the executed action.
No target or later return is present in this function. -/
def eventScore (actual : Actions) (i : Cell) : ℝ := sign (task actual i)

def modulatedScore (actual : Actions) (reward : Bool) (i : Cell) : ℝ :=
  if reward then eventScore actual i else 0

theorem forward_reward_score (target : Actions) (i : Cell) :
    average (fun actual => modulatedScore actual (success target actual) i) =
      sign (task target i)/4 := by
  have hf : (fun actual => modulatedScore actual (success target actual) i) =
      (fun actual => if actual = target then sign (task target i) else 0) := by
    funext actual
    unfold modulatedScore success eventScore
    by_cases h : actual = target <;> simp [h]
  rw [hf, average_select]
  ring

/-- The normalized two-action ideal Gibbs family is a diagnostic ceiling.
It is not the integer polynomial/threshold six-step runtime law. -/
def idealChoice (d : ℝ) (a : Bool) : ℝ := (1+sign a*Real.tanh d)/2

def idealReturn (target : Actions) (d0 d1 : ℝ) : ℝ :=
  ∑ a : Bool, ∑ b : Bool,
    (if success target (a,b) then (1:ℝ) else 0) * idealChoice d0 a * idealChoice d1 b

theorem ideal_return_factorization (target : Actions) (d0 d1 : ℝ) :
    idealReturn target d0 d1 = idealChoice d0 target.1 * idealChoice d1 target.2 := by
  rcases target with ⟨a,b⟩
  cases a <;> cases b <;> simp [idealReturn, Fintype.sum_bool, success]

theorem ideal_choice_zero (a : Bool) : idealChoice 0 a = 1/2 := by
  simp [idealChoice]

theorem ideal_choice_derivative (d : ℝ) (a : Bool) :
    HasDerivAt (fun x => idealChoice x a) (sign a*(1-Real.tanh d^2)/2) d := by
  exact (((hasDerivAt_tanh d).const_mul (sign a)).const_add 1).div_const 2

def idealCoordinateReturn (target : Actions) (i : Cell) (x : ℝ) : ℝ :=
  if i = 0 then idealReturn target x 0 else idealReturn target 0 x

/-- A reverse-mode differentiation of this tiny ideal objective gives the same
number as the causal score expectation at zero. Neither computation is used
by the student's terminal snapshot or actual EP training jobs. -/
theorem ideal_bptt_diagnostic (target : Actions) (i : Cell) :
    HasDerivAt (idealCoordinateReturn target i)
      (average (fun actual => modulatedScore actual (success target actual) i)) 0 := by
  rw [forward_reward_score]
  fin_cases i
  · have h := (ideal_choice_derivative 0 target.1).mul_const (idealChoice 0 target.2)
    convert h using 1
    · funext x
      simp [idealCoordinateReturn, ideal_return_factorization]
    · simp [ideal_choice_zero, task]
      ring
  · have h := (ideal_choice_derivative 0 target.2).const_mul (idealChoice 0 target.1)
    convert h using 1
    · funext x
      simp [idealCoordinateReturn, ideal_return_factorization]
    · simp [ideal_choice_zero, task]
      ring

theorem useful_forward_alignment (target : Actions) :
    (∑ i : Cell, sign (task target i) *
      average (fun actual => modulatedScore actual (success target actual) i)) = 1/2 := by
  simp_rw [forward_reward_score]
  have h (i : Cell) : sign (task target i) * (sign (task target i)/4) = 1/4 := by
    nlinarith [sign_sq (task target i)]
  simp_rw [h]
  norm_num

/-- The actual unchanged EP update has its own metric proof, separately from
the ideal diagnostic derivative. -/
theorem actual_rewarded_bank_improves (target : Actions) (cue : Cell → Bool)
    (delay : ℕ) (hd : delay ≤ 8) (words : BankWords) (hg : CommonGood cue words) :
    bankRisk (rewarded target target cue delay words) (task target) ≤ 1/2-1/2048 := by
  rw [rewarded_refinement target target cue delay hd words, if_pos rfl]
  exact learned_bank_error _ _ _ (common_good_all_tasks cue words hg _)

theorem actual_rewarded_write_nonzero (target : Actions) (cue : Cell → Bool)
    (delay : ℕ) (hd : delay ≤ 8) (words : BankWords) (hg : CommonGood cue words) :
    rewarded target target cue delay words ≠ zero := by
  intro hz
  have h := actual_rewarded_bank_improves target cue delay hd words hg
  rw [hz, zero_bank_risk] at h
  linarith

def localBondDelta (k : State) (i : Cell) (p q : Fin 3) : ℝ :=
  localCoupling (decode (k i)) p q-localCoupling 0 p q

theorem actual_bond_delta_symmetric (k : State) (i : Cell) (p q : Fin 3) :
    localBondDelta k i p q = localBondDelta k i q p := by
  unfold localBondDelta
  rw [localCoupling_symmetric _ p q, localCoupling_symmetric 0 p q]

theorem nonzero_bank_has_active_bond (k : State) (hk : k ≠ zero) :
    ∃ i : Cell, localBondDelta k i 0 2 ≠ 0 := by
  by_contra h
  push_neg at h
  apply hk
  funext i
  have hi := h i
  norm_num [localBondDelta, localCoupling] at hi
  have hd : decode (k i) = 0 := by linarith
  have hz : (k i : ℝ) = 0 := by unfold decode at hd; linarith
  exact_mod_cast hz

theorem actual_rewarded_symmetric_active (target : Actions) (cue : Cell → Bool)
    (delay : ℕ) (hd : delay ≤ 8) (words : BankWords) (hg : CommonGood cue words) :
    ∃ i : Cell, localBondDelta (rewarded target target cue delay words) i 0 2 ≠ 0 :=
  nonzero_bank_has_active_bond _ (actual_rewarded_write_nonzero target cue delay hd words hg)

/-- The old null channel is still identically null. Eligibility lifetime and
a global scalar cannot convert antisymmetric XY torque into reciprocal credit. -/
theorem null_broadcast_preserved {n : ℕ} (κ η reward : ℝ)
    (theta : ℕ → Fin n → ℝ) (delay : ℕ) :
    symPart (fun i j => reward * eligibility κ η
      (fun t i j => Real.sin (theta t i-theta t j)) delay i j) = fun _ _ => 0 :=
  traceLaw_globalScalar_null κ η reward theta delay

end
end Foundation.Rung0.RewardCreditAlignment
