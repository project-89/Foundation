/-
SH-04b controls on fresh task risk. All four task maps and all fair acquisition
pairs are included with zero selection budget. The positive is conditional on
one common training event; the nonlinear control equalities hold for every
fixed training-word bank. No unconditional claim over bad training draws.
-/
import Foundation.Rung0_Substrate.RewardGatedSuccessorCredit

namespace Foundation.Rung0.RewardCreditControls

open BoundedLocalAssociationLearning ObservedSuccessorAssociationLearning
open BoundedSuccessorActuation FiniteSuccessorTrajectories
open SuccessorTrajectoryPushforward RewardGatedSuccessorCredit MeasureTheory
open scoped BigOperators ENNReal
noncomputable section

def average (f : Actions → ℝ) : ℝ :=
  (f (false,false)+f (false,true)+f (true,false)+f (true,true))/4

theorem average_const (x : ℝ) : average (fun _ => x) = x := by unfold average; ring

theorem average_affine (f : Actions → ℝ) (a b : ℝ) :
    average (fun x => a*f x+b) = a*average f+b := by unfold average; ring

theorem average_comm (f : Actions → Actions → ℝ) :
    average (fun a => average (f a)) = average (fun b => average (fun a => f a b)) := by
  unfold average
  ring

/-- Every comparison may receive the same independent reference pair. Treatment
and wrong-owner arms discard it; only shuffled consequence uses its return.
Thus paying for matched reference queries cannot change their scores. -/
theorem matched_reference_padding (f : Actions → ℝ) :
    average (fun actual => average (fun _reference => f actual)) = average f := by
  simp_rw [average_const]

/-- Reference queries are generated before the episode's eligibility clock.
These are query/servo and training-sampler operation counts, not hardware time,
training arithmetic counts, allocation size, heat or thermodynamic work. -/
theorem matched_sampler_budget (delay : ℕ) :
    4*(1+6+2)+delay+2*(2*16384*6) = 393252+delay ∧
    4*(1+6*17)+2*(2*16384*6*17) = 6685084 := by omega

theorem average_select (target : Actions) (yes no : ℝ) :
    average (fun actual => if actual = target then yes else no) = (yes+3*no)/4 := by
  rcases target with ⟨a,b⟩
  cases a <;> cases b <;> norm_num [average] <;> ring

theorem average_is_fair_integral (f : Actions → ℝ) :
    (∫ a, f a ∂fairPair.toMeasure) = average f := by
  rw [PMF.integral_eq_sum]
  simp only [Fintype.sum_prod_type, Fintype.sum_bool,
    fair_pair_mass,
    smul_eq_mul]
  norm_num [average]
  ring

theorem terminal_success_probability (target : Actions) :
    fairPair.toMeasure {a | success target a = true} = (1/4:ℝ≥0∞) := by
  have hs : {a | success target a = true} = {target} := by ext a; simp [success]
  rw [hs, PMF.toMeasure_apply_singleton _ _ (measurableSet_singleton _)]
  exact fair_pair_mass target.1 target.2

theorem zero_bank_risk (target : Actions) : bankRisk zero (task target) = 1/2 :=
  (zero_state_nonvacuity (task target)).2

theorem risk_false (k : ℤ) (c : Bool) :
    predictionRisk k c false = 1-predictionRisk k c true :=
  predictionRisk_opposite_task k c true

theorem bank_risk_coordinates (k : State) (a b : Bool) :
    bankRisk k (task (a,b)) =
      (predictionRisk (k 0) false a + predictionRisk (k 0) true a +
        predictionRisk (k 1) false b + predictionRisk (k 1) true b)/4 := by
  simp [bankRisk, Fin.sum_univ_succ, task]
  ring

/-- Direct nonlinear risk cancellation, for any fixed bank, not a claim about
mean K or an assumed linear readout. -/
theorem task_average_chance (k : State) : average (fun target => bankRisk k (task target)) = 1/2 := by
  simp only [average, bank_risk_coordinates, risk_false]
  ring

def CommonGood (cue : Cell → Bool) (words : BankWords) : Prop :=
  GoodAcquisition (fun _ => false) cue words ∧ GoodAcquisition (fun _ => true) cue words

theorem common_good_all_tasks (cue : Cell → Bool) (words : BankWords)
    (hg : CommonGood cue words) (next : Successor) : GoodAcquisition next cue words := by
  intro i
  cases h : next i
  · simpa only [h] using hg.1 i
  · simpa only [h] using hg.2 i

theorem common_good_probability (cue : Cell → Bool) :
    (7/8:ℝ≥0∞) ≤ acquisitionMeasure {w | CommonGood cue w} := by
  let A : Set BankWords := {w | GoodAcquisition (fun _ => false) cue w}
  let B : Set BankWords := {w | GoodAcquisition (fun _ => true) cue w}
  have h0 := good_acquisition_probability (fun _ => false) cue
  have h1 := good_acquisition_probability (fun _ => true) cue
  have hU : acquisitionMeasure (A ∪ B) ≤ 1 := prob_le_one
  have hsum := measure_union_add_inter (μ := acquisitionMeasure) A (Set.toFinite B).measurableSet
  have hsumR : (acquisitionMeasure (A ∪ B)).toReal +
      (acquisitionMeasure (A ∩ B)).toReal =
      (acquisitionMeasure A).toReal + (acquisitionMeasure B).toReal := by
    rw [← ENNReal.toReal_add (measure_ne_top _ _) (measure_ne_top _ _), hsum,
      ENNReal.toReal_add (measure_ne_top _ _) (measure_ne_top _ _)]
  have h0R := (ENNReal.toReal_le_toReal (by finiteness) (measure_ne_top _ _)).mpr h0
  have h1R := (ENNReal.toReal_le_toReal (by finiteness) (measure_ne_top _ _)).mpr h1
  have hUR := (ENNReal.toReal_le_toReal (measure_ne_top _ _) (by simp)).mpr hU
  apply (ENNReal.toReal_le_toReal (by finiteness) (measure_ne_top _ _)).mp
  change (7/8:ℝ≥0∞).toReal ≤ (acquisitionMeasure (A ∩ B)).toReal
  norm_num at h0R h1R hUR ⊢
  change (15/16:ℝ) ≤ (acquisitionMeasure A).toReal at h0R
  change (15/16:ℝ) ≤ (acquisitionMeasure B).toReal at h1R
  linarith

def rewardRisk (target : Actions) (cue : Cell → Bool) (delay : ℕ) (words : BankWords) : ℝ :=
  average (fun actual => bankRisk (rewarded target actual cue delay words) (task target))

theorem reward_risk_exact (target : Actions) (cue : Cell → Bool) (delay : ℕ)
    (hd : delay ≤ 8) (words : BankWords) :
    rewardRisk target cue delay words =
      (bankRisk (learned (task target) cue words) (task target)+3/2)/4 := by
  unfold rewardRisk
  have hf : (fun actual => bankRisk (rewarded target actual cue delay words) (task target)) =
      (fun actual => if actual = target then
        bankRisk (learned (task target) cue words) (task target) else 1/2) := by
    funext actual
    rw [rewarded_refinement target actual cue delay hd words]
    split_ifs <;> simp only [zero_bank_risk]
  rw [hf, average_select]
  ring

theorem actual_pair_expectation (s : Reached) (e : Cell → Errors)
    (he : ∀ i, SmallErrors (e i)) (f : Actions → ℝ) :
    (∫ q, f (controlledPair s q e) ∂rawPair.toMeasure) = average f := by
  rw [← integral_map (measurable_of_finite _).aemeasurable
    (measurable_of_finite f).aestronglyMeasurable,
    PMF.toMeasure_map _ _ (measurable_of_finite _), actual_pair_uniform s e he]
  exact average_is_fair_integral f

/-- The hidden target occurs only in the environment's scalar success bit and
the external score. The learned bank is tested with new teacher-free queries;
neither action-phase carry nor pending jobs are arguments of bankRisk. -/
def literalRewardRisk (target : Actions) (s : Reached) (e : Cell → Errors)
    (cue : Cell → Bool) (delay : ℕ) (words : BankWords) : ℝ :=
  ∫ q, bankRisk
    (physicalFinish s q e cue 18 delay (success target (controlledPair s q e)) words)
    (task target) ∂rawPair.toMeasure

theorem literal_reward_risk_exact (target : Actions) (s : Reached) (e : Cell → Errors)
    (he : ∀ i, SmallErrors (e i)) (cue : Cell → Bool) (delay : ℕ) (words : BankWords) :
    literalRewardRisk target s e cue delay words = rewardRisk target cue delay words := by
  unfold literalRewardRisk
  simp_rw [physical_finish_refines s _ e he cue 18 delay]
  change (∫ q, (fun a => bankRisk (rewarded target a cue delay words) (task target))
    (controlledPair s q e) ∂rawPair.toMeasure) = _
  exact actual_pair_expectation s e he
    (fun a => bankRisk (rewarded target a cue delay words) (task target))

theorem reward_improves_each_task (target : Actions) (cue : Cell → Bool) (delay : ℕ)
    (hd : delay ≤ 8) (words : BankWords) (hg : CommonGood cue words) :
    rewardRisk target cue delay words ≤ 1/2-1/8192 := by
  rw [reward_risk_exact target cue delay hd words]
  have h := learned_bank_error (task target) cue words (common_good_all_tasks cue words hg _)
  linarith

theorem reward_improves_task_average (cue : Cell → Bool) (delay : ℕ) (hd : delay ≤ 8)
    (words : BankWords) (hg : CommonGood cue words) :
    average (fun target => rewardRisk target cue delay words) ≤ 1/2-1/8192 := by
  have h00 := reward_improves_each_task (false,false) cue delay hd words hg
  have h01 := reward_improves_each_task (false,true) cue delay hd words hg
  have h10 := reward_improves_each_task (true,false) cue delay hd words hg
  have h11 := reward_improves_each_task (true,true) cue delay hd words hg
  unfold average
  linarith

theorem reward_improvement_probability (cue : Cell → Bool) (delay : ℕ) (hd : delay ≤ 8) :
    (7/8:ℝ≥0∞) ≤ acquisitionMeasure
      {words | ∀ target, rewardRisk target cue delay words ≤ 1/2-1/8192} := by
  apply (common_good_probability cue).trans
  apply measure_mono
  intro words hg target
  exact reward_improves_each_task target cue delay hd words hg

theorem literal_physical_reward_improvement (s : Reached) (e : Cell → Errors)
    (he : ∀ i, SmallErrors (e i)) (cue : Cell → Bool) (delay : ℕ) (hd : delay ≤ 8) :
    (7/8:ℝ≥0∞) ≤ acquisitionMeasure {words | ∀ target,
      literalRewardRisk target s e cue delay words ≤ 1/2-1/8192} := by
  simp_rw [literal_reward_risk_exact _ s e he cue delay]
  exact reward_improvement_probability cue delay hd

/-- Genuine return is retained; only event-to-local-action association is corrupted. -/
def swapActions (a : Actions) : Actions := (a.2,a.1)

def wrongEvent (target actual : Actions) (cue : Cell → Bool) (delay : ℕ)
    (words : BankWords) : State :=
  credit (swapActions actual) cue 18 delay (success target actual) words

def wrongRisk (target : Actions) (cue : Cell → Bool) (delay : ℕ) (words : BankWords) : ℝ :=
  average (fun actual => bankRisk (wrongEvent target actual cue delay words) (task target))

theorem wrong_risk_exact (target : Actions) (cue : Cell → Bool) (delay : ℕ)
    (hd : delay ≤ 8) (words : BankWords) :
    wrongRisk target cue delay words =
      (bankRisk (learned (task (swapActions target)) cue words) (task target)+3/2)/4 := by
  unfold wrongRisk
  have hf : (fun actual => bankRisk (wrongEvent target actual cue delay words) (task target)) =
      (fun actual => if actual = target then
        bankRisk (learned (task (swapActions target)) cue words) (task target) else 1/2) := by
    funext actual
    rw [wrongEvent, credit_live _ cue delay hd, success]
    by_cases h : actual = target <;> simp [h, zero_bank_risk]
  rw [hf, average_select]
  ring

theorem swapped_bank_task_average (cue : Cell → Bool) (words : BankWords) :
    average (fun target => bankRisk (learned (task (swapActions target)) cue words)
      (task target)) = 1/2 := by
  simp only [average, bank_risk_coordinates]
  simp only [learned_coordinate, swapActions, task_zero, task_one, risk_false]
  ring

theorem wrong_event_chance (cue : Cell → Bool) (delay : ℕ) (hd : delay ≤ 8)
    (words : BankWords) : average (fun target => wrongRisk target cue delay words) = 1/2 := by
  have hf : (fun target => wrongRisk target cue delay words) =
      (fun target => (1/4)*bankRisk (learned (task (swapActions target)) cue words)
        (task target)+3/8) := by
    funext target
    rw [wrong_risk_exact target cue delay hd words]
    ring
  rw [hf, average_affine, swapped_bank_task_average]
  norm_num

theorem diagonal_wrong_event_ties (b : Bool) (cue : Cell → Bool) (delay : ℕ)
    (hd : delay ≤ 8) (words : BankWords) :
    wrongRisk (b,b) cue delay words = rewardRisk (b,b) cue delay words := by
  rw [wrong_risk_exact _ cue delay hd words, reward_risk_exact _ cue delay hd words]
  rfl

/-- The return is generated by a separate independent pair. Frequency is still
one quarter for every hidden target, but it carries no information about actual. -/
def shuffled (target actual independent : Actions) (cue : Cell → Bool) (delay : ℕ)
    (words : BankWords) : State :=
  credit actual cue 18 delay (success target independent) words

def shuffledRisk (target : Actions) (cue : Cell → Bool) (delay : ℕ) (words : BankWords) : ℝ :=
  average (fun actual => average (fun independent =>
    bankRisk (shuffled target actual independent cue delay words) (task target)))

theorem shuffled_inner_exact (target actual : Actions) (cue : Cell → Bool) (delay : ℕ)
    (hd : delay ≤ 8) (words : BankWords) :
    average (fun independent => bankRisk (shuffled target actual independent cue delay words)
      (task target)) = (1/4)*bankRisk (learned (task actual) cue words) (task target)+3/8 := by
  have hf : (fun independent => bankRisk (shuffled target actual independent cue delay words)
      (task target)) = (fun independent => if independent = target then
        bankRisk (learned (task actual) cue words) (task target) else 1/2) := by
    funext independent
    rw [shuffled, credit_live actual cue delay hd, success]
    by_cases h : independent = target <;> simp [h, zero_bank_risk]
  rw [hf, average_select]
  ring

theorem shuffled_risk_exact (target : Actions) (cue : Cell → Bool) (delay : ℕ)
    (hd : delay ≤ 8) (words : BankWords) :
    shuffledRisk target cue delay words =
      (1/4)*average (fun actual => bankRisk (learned (task actual) cue words) (task target))+3/8 := by
  unfold shuffledRisk
  simp_rw [shuffled_inner_exact target _ cue delay hd words]
  rw [average_affine]

theorem shuffled_consequence_chance (cue : Cell → Bool) (delay : ℕ) (hd : delay ≤ 8)
    (words : BankWords) : average (fun target => shuffledRisk target cue delay words) = 1/2 := by
  simp_rw [shuffled_risk_exact _ cue delay hd words]
  rw [average_affine, average_comm]
  simp_rw [task_average_chance]
  rw [average_const]
  norm_num

def passive (target actual : Actions) (cue : Cell → Bool) (delay : ℕ)
    (words : BankWords) : State × State := (rewarded target actual cue delay words,zero)

theorem passive_same_proposal (target actual : Actions) (cue : Cell → Bool) (delay : ℕ)
    (words : BankWords) : (passive target actual cue delay words).1 =
      rewarded target actual cue delay words ∧ (passive target actual cue delay words).2 = zero :=
  ⟨rfl,rfl⟩

theorem passive_fresh_risk (target actual : Actions) (cue : Cell → Bool) (delay : ℕ)
    (words : BankWords) : bankRisk (passive target actual cue delay words).2 (task target) = 1/2 :=
  zero_bank_risk target

theorem no_write_fresh_risk (target : Actions) : bankRisk zero (task target) = 1/2 :=
  zero_bank_risk target

theorem one_step_fresh_risk (target actual : Actions) (cue : Cell → Bool) (delay : ℕ)
    (hd : 1 ≤ delay) (words : BankWords) :
    bankRisk (credit actual cue 1 delay (success target actual) words) (task target) = 1/2 := by
  rw [one_step_expires actual cue delay hd, zero_bank_risk]

theorem treatment_beats_strongest_null (cue : Cell → Bool) (delay : ℕ) (hd : delay ≤ 8)
    (words : BankWords) (hg : CommonGood cue words) :
    average (fun target => rewardRisk target cue delay words)+1/8192 ≤
      average (fun target => wrongRisk target cue delay words) ∧
    average (fun target => rewardRisk target cue delay words)+1/8192 ≤
      average (fun target => shuffledRisk target cue delay words) := by
  rw [wrong_event_chance cue delay hd words, shuffled_consequence_chance cue delay hd words]
  have h := reward_improves_task_average cue delay hd words hg
  constructor <;> linarith

/-- The informative direct-supervision ceiling is stronger, not a strawman.
It pays the same maximum pair of training jobs without waiting for success. -/
theorem direct_supervision_beats_reward (target : Actions) (cue : Cell → Bool) (delay : ℕ)
    (hd : delay ≤ 8) (words : BankWords) (hg : CommonGood cue words) :
    bankRisk (learned (task target) cue words) (task target)+3/8192 ≤
      rewardRisk target cue delay words := by
  rw [reward_risk_exact target cue delay hd words]
  have h := learned_bank_error (task target) cue words (common_good_all_tasks cue words hg _)
  linarith

/-- The reward-acquired bank is the same object deployed by SH-04a, with K
frozen after this one episode. This is conditional on the terminal success. -/
theorem reward_acquired_physical_trajectory (target actual : Actions) (cue : Cell → Bool)
    (delay : ℕ) (hd : delay ≤ 8) (words : BankWords) (hg : CommonGood cue words)
    (hr : success target actual = true) (s : Reached) (e : ℕ → Errors)
    (he : ∀ t, SmallErrors (e t)) (t n : ℕ) :
    (1025/2048:ℝ)^n ≤ ((rawWords n).map
      (correctTrace (task target) s.current ∘
        physicalTrace (rewarded target actual cue delay words) s e t) true).toReal := by
  have ha := (success_iff target actual).mp hr
  rw [rewarded_refinement target actual cue delay hd words, if_pos ha]
  exact learned_raw_physical_path_bound (task target) cue words
    (common_good_all_tasks cue words hg _) s e he t n

end
end Foundation.Rung0.RewardCreditControls
