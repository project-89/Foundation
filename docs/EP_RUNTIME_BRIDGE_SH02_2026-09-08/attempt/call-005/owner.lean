/-
SH-02 branch-local author candidate: observed successor acquisition by the
unchanged SH-01 learner. The four tasks, two controlled predecessor starts,
noiseless observations and fixed temporal ports are explicit. No supplied
successful map is an input to the student. No physical routing, arbitrary
new-edge generalization, repeated-training or runtime capability claim.

This module and SH-01 await a shared independent review; no NodeMeta promotion.
-/
import Foundation.Rung0_Substrate.BoundedLocalAssociationLearning

namespace Foundation.Rung0.ObservedSuccessorAssociationLearning

open BoundedLocalAssociationLearning MeasureTheory
open scoped BigOperators ENNReal
noncomputable section

def address (s : Bool) : Cell := if s then 1 else 0
def symbol (i : Cell) : Bool := decide (i = 1)

@[simp] theorem address_symbol (i : Cell) : address (symbol i) = i := by
  fin_cases i <;> rfl

@[simp] theorem symbol_address (s : Bool) : symbol (address s) = s := by
  cases s <;> rfl

theorem address_injective : Function.Injective address := by
  intro a b h
  simpa using congrArg symbol h

def zero : State := fun _ => 0

theorem zero_initial : Initial zero := by intro i; norm_num [zero]

/-- The latch contains only the already observed predecessor and its code polarity. -/
structure Pending where
  previous : Bool
  cue : Bool

inductive Observation where
  | previous (value cue : Bool)
  | current (value : Bool)

structure Machine where
  memory : State
  pending : Option Pending

/-- Observation order constructs the delay. No task map or evaluation target is an argument. -/
def advance (m : Machine) (o : Observation) (w : TrainingWords) : Machine :=
  match o with
  | .previous p c => ⟨m.memory, some ⟨p, c⟩⟩
  | .current y => match m.pending with
    | none => m
    | some p => ⟨train m.memory (address p.previous) p.cue (alignment y p.cue) w, none⟩

@[simp] theorem previous_does_not_write (m : Machine) (p c : Bool) (w : TrainingWords) :
    (advance m (.previous p c) w).memory = m.memory := rfl

theorem previous_latches_only_past (m : Machine) (p c : Bool) (w : TrainingWords) :
    (advance m (.previous p c) w).pending = some ⟨p, c⟩ := rfl

@[simp] theorem unmatched_current_no_write (k : State) (y : Bool) (w : TrainingWords) :
    advance ⟨k, none⟩ (.current y) w = ⟨k, none⟩ := rfl

theorem observed_outcome_calls_same_learner (k : State) (p c y : Bool)
    (u w : TrainingWords) :
    advance (advance ⟨k, none⟩ (.previous p c) u) (.current y) w =
      ⟨train k (address p) c (alignment y c) w, none⟩ := rfl

theorem observation_consumed_once (k : State) (p c y z : Bool) (u w v : TrainingWords) :
    advance (advance (advance ⟨k, none⟩ (.previous p c) u) (.current y) w)
        (.current z) v =
      advance (advance ⟨k, none⟩ (.previous p c) u) (.current y) w := rfl

/-- Raw temporal pair: stored previous observation, then stored current observation. -/
abbrev ObservedPair := Bool × Bool

def episode (k : State) (pair : ObservedPair) (c : Bool) (w : TrainingWords) : State :=
  (advance (advance ⟨k, none⟩ (.previous pair.1 c) w) (.current pair.2) w).memory

@[simp] theorem episode_exact (k : State) (pair : ObservedPair) (c : Bool)
    (w : TrainingWords) :
    episode k pair c w = train k (address pair.1) c (alignment pair.2 c) w := rfl

/-- Non-oracular student readout; output polarity is decoded back to an observed symbol. -/
def readSuccessor (k : State) (previous cue : Bool) (w : Fin 6 → Innovation) : Bool :=
  alignment cue (predict (k (address previous)) cue w)

theorem loss_is_misclassification (a b : Bool) :
    loss a b = if a = b then 0 else 1 := by
  cases a <;> cases b <;> norm_num [loss, sign]

theorem decoded_loss (target cue actual : Bool) :
    loss target (alignment cue actual) = loss (alignment target cue) actual := by
  cases target <;> cases cue <;> cases actual <;> norm_num [loss, sign, alignment]

/-- The error metric is the literal zero-one loss of a fresh six-step teacher-free read. -/
theorem fresh_readout_error (k : State) (i : Cell) (c target : Bool) :
    (∫ w, (if readSuccessor k (symbol i) c w = target then (0 : ℝ) else 1)
      ∂stepProductMeasure 6) = predictionRisk (k i) c target := by
  have he : (fun w => if readSuccessor k (symbol i) c w = target then (0 : ℝ) else 1) =
      (fun w => loss (alignment target c) (predict (k i) c w)) := by
    funext w
    rw [← decoded_loss, loss_is_misclassification]
    simp only [readSuccessor, address_symbol, eq_comm]
  rw [he]
  exact predictionRisk_is_actual_readout (k i) c target

abbrev Successor := Cell → Bool
abbrev BankWords := Cell → TrainingWords

/-- A pair of observed episodes, not a private target table, is the student's training input. -/
def acquireRecords (records : Cell → ObservedPair) (cue : Cell → Bool)
    (words : BankWords) : State :=
  episode (episode zero (records 0) (cue 0) (words 0)) (records 1) (cue 1) (words 1)

/-- External noiseless task/coverage model. Each predecessor is deliberately exposed once. -/
def observedPairs (next : Successor) (i : Cell) : ObservedPair := (symbol i, next i)

def learned (next : Successor) (cue : Cell → Bool) (words : BankWords) : State :=
  acquireRecords (observedPairs next) cue words

theorem learned_replay (next : Successor) (cue : Cell → Bool) (words : BankWords) :
    learned next cue words =
      train (train zero 0 (cue 0) (alignment (next 0) (cue 0)) (words 0))
        1 (cue 1) (alignment (next 1) (cue 1)) (words 1) := by
  simp only [learned, acquireRecords, observedPairs, episode_exact, address_symbol]

theorem train_initial_of_fresh_cell (k : State) (hk : Initial k) (i : Cell)
    (hi : k i = 0) (c y : Bool) (w : TrainingWords) : Initial (train k i c y w) := by
  intro j
  by_cases h : j = i
  · subst j
    simp only [train, write_selected, hi]
    have hm := abs_le.mp (total_bound (trainingObservations 0 c y false (w false)))
    have hp := abs_le.mp (total_bound (trainingObservations 0 c y true (w true)))
    apply abs_le.mpr
    omega
  · rw [train_other_cell k i j h]
    exact hk j

/-- Separate cells really compose: the second episode does not disturb the first write. -/
theorem learned_coordinate (next : Successor) (cue : Cell → Bool) (words : BankWords)
    (i : Cell) :
    learned next cue words i =
      train zero i (cue i) (alignment (next i) (cue i)) (words i) i := by
  rw [learned_replay]
  fin_cases i
  · exact train_other_cell _ 1 0 (by decide) _ _ _
  · apply selected_update_locality
    exact train_other_cell zero 0 1 (by decide) _ _ _

theorem first_episode_initial (next : Successor) (cue : Cell → Bool) (words : BankWords) :
    Initial (episode zero (observedPairs next 0) (cue 0) (words 0)) := by
  simp only [episode_exact, observedPairs, address_symbol]
  exact train_initial_of_fresh_cell zero zero_initial 0 rfl _ _ _

/-- All paths remain initial here because each zero cell is written exactly once.
This does not establish invariance under repeated writes of an already trained cell. -/
theorem learned_initial_all_paths (next : Successor) (cue : Cell → Bool) (words : BankWords) :
    Initial (learned next cue words) := by
  intro i
  rw [learned_coordinate]
  exact train_initial_of_fresh_cell zero zero_initial i rfl _ _ _ i

theorem learned_physical_all_paths (next : Successor) (cue : Cell → Bool) (words : BankWords) :
    Physical (learned next cue words) := by
  intro i
  exact (learned_initial_all_paths next cue words i).trans (by norm_num)

theorem learned_coupling_reciprocal (next : Successor) (cue : Cell → Bool) (words : BankWords)
    (v w : Cell × Fin 3) :
    primitiveCoupling (learned next cue words) (learned_physical_all_paths next cue words) v w =
      primitiveCoupling (learned next cue words) (learned_physical_all_paths next cue words) w v :=
  primitiveCoupling_reciprocal _ _ v w

def acquisitionMeasure : Measure BankWords := Measure.pi (fun _ : Cell => trainingMeasure)

instance acquisitionMeasure_probability : IsProbabilityMeasure acquisitionMeasure := by
  unfold acquisitionMeasure
  infer_instance

def GoodAcquisition (next : Successor) (cue : Cell → Bool) (words : BankWords) : Prop :=
  ∀ i, GoodTraining 0 (cue i) (alignment (next i) (cue i)) (words i)

theorem good_acquisition_probability (next : Successor) (cue : Cell → Bool) :
    (15/16 : ℝ≥0∞) ≤ acquisitionMeasure {words | GoodAcquisition next cue words} := by
  have hs : {words | GoodAcquisition next cue words} =
      Set.pi Set.univ (fun i : Cell =>
        {w | GoodTraining 0 (cue i) (alignment (next i) (cue i)) w}) := by
    ext words
    simp only [GoodAcquisition, Set.mem_setOf_eq, Set.mem_pi, Set.mem_univ, true_implies]
  rw [hs, acquisitionMeasure, Measure.pi_pi]
  calc (15/16 : ℝ≥0∞) ≤ ∏ _i : Cell, (31/32 : ℝ≥0∞) := by
        norm_num [Fin.prod_univ_succ]
        apply (ENNReal.toReal_le_toReal (by finiteness) (by finiteness)).mp
        norm_num
    _ ≤ ∏ i : Cell, trainingMeasure
          {w | GoodTraining 0 (cue i) (alignment (next i) (cue i)) w} := by
        apply Finset.prod_le_prod'
        intro i _
        exact goodTraining_probability 0 (cue i) (alignment (next i) (cue i))

theorem learned_fresh_query_improves (next : Successor) (cue : Cell → Bool)
    (words : BankWords) (hg : GoodAcquisition next cue words) (i : Cell) (e : Bool) :
    predictionRisk (learned next cue words i) e (next i) ≤
      predictionRisk 0 e (next i) - 1/2048 := by
  rw [learned_coordinate]
  exact finite_prediction_improves_on_good_estimate zero zero_initial i _ _ (next i)
    (goodTraining_estimator_error 0 (by norm_num) (cue i) (next i) (words i) (hg i)) e

theorem learned_bank_error (next : Successor) (cue : Cell → Bool) (words : BankWords)
    (hg : GoodAcquisition next cue words) :
    bankRisk (learned next cue words) next ≤ 1/2 - 1/2048 := by
  have h0t := learned_fresh_query_improves next cue words hg 0 true
  have h0f := learned_fresh_query_improves next cue words hg 0 false
  have h1t := learned_fresh_query_improves next cue words hg 1 true
  have h1f := learned_fresh_query_improves next cue words hg 1 false
  have hz := (zero_state_nonvacuity next).2
  simp only [bankRisk, Fin.sum_univ_succ, Fintype.sum_bool] at hz ⊢
  norm_num at hz ⊢
  linarith

/-- The joint finite headline includes every fresh polarity on one common event.
The random argument contains only the two literal SH-01 training products. -/
theorem sh02_observed_successor_probability (next : Successor) (cue : Cell → Bool) :
    (15/16 : ℝ≥0∞) ≤ acquisitionMeasure
      {words | Initial (learned next cue words) ∧
        Physical (learned next cue words) ∧
        (∀ i e, predictionRisk (learned next cue words i) e (next i) ≤
          predictionRisk 0 e (next i) - 1/2048) ∧
        bankRisk (learned next cue words) next ≤ 1/2 - 1/2048} := by
  apply (good_acquisition_probability next cue).trans
  apply measure_mono
  intro words hg
  exact ⟨learned_initial_all_paths next cue words, learned_physical_all_paths next cue words,
    learned_fresh_query_improves next cue words hg, learned_bank_error next cue words hg⟩

/-- The same headline written directly in terms of the student's executable reference readout.
Probability is over acquisition; each error is an expectation over fresh prediction words. -/
theorem sh02_literal_fresh_readout_probability (next : Successor) (cue : Cell → Bool) :
    (15/16 : ℝ≥0∞) ≤ acquisitionMeasure
      {words | Physical (learned next cue words) ∧
        (∀ i e,
          (∫ v, (if readSuccessor (learned next cue words) (symbol i) e v = next i
            then (0 : ℝ) else 1) ∂stepProductMeasure 6) ≤
          (∫ v, (if readSuccessor zero (symbol i) e v = next i
            then (0 : ℝ) else 1) ∂stepProductMeasure 6) - 1/2048) ∧
        bankRisk (learned next cue words) next ≤ 1/2 - 1/2048} := by
  apply (sh02_observed_successor_probability next cue).trans
  apply measure_mono
  rintro words ⟨_, hp, hq, hb⟩
  refine ⟨hp, ?_, hb⟩
  intro i e
  rw [fresh_readout_error, fresh_readout_error]
  exact hq i e

/-- Training at the supplied polarity also improves its held-out opposite, without another write. -/
theorem held_out_polarity_improves (next : Successor) (cue : Cell → Bool) (words : BankWords)
    (hg : GoodAcquisition next cue words) (i : Cell) :
    predictionRisk (learned next cue words i) (!(cue i)) (next i) ≤
      predictionRisk 0 (!(cue i)) (next i) - 1/2048 :=
  learned_fresh_query_improves next cue words hg i (!(cue i))

theorem unobserved_address_unchanged (k : State) (pair : ObservedPair) (c : Bool)
    (w : TrainingWords) (j : Cell) (hj : j ≠ address pair.1) :
    episode k pair c w j = k j :=
  train_other_cell k (address pair.1) j hj c (alignment pair.2 c) w

theorem observed_data_indistinguishability (a b : Successor) (i : Cell)
    (h : a i = b i) (k : State) (c : Bool) (w : TrainingWords) :
    episode k (observedPairs a i) c w = episode k (observedPairs b i) c w := by
  simp only [observedPairs, h]

theorem zero_polarity_averaged_error (target : Bool) :
    (predictionRisk 0 false target + predictionRisk 0 true target)/2 = 1/2 := by
  cases target <;> norm_num [zero_predictionRisk, alignment, sign]

/-- An unobserved address has no average advantage under the same balanced query metric. -/
theorem unseen_edge_no_acquisition (pair : ObservedPair) (c : Bool) (w : TrainingWords)
    (j : Cell) (hj : j ≠ address pair.1) (target : Bool) :
    (predictionRisk (episode zero pair c w j) false target +
      predictionRisk (episode zero pair c w j) true target)/2 = 1/2 := by
  rw [unobserved_address_unchanged zero pair c w j hj]
  exact zero_polarity_averaged_error target

theorem four_task_capacity : Fintype.card Successor = 4 := four_independent_task_maps

/-- The permitted family includes noninjective maps: current=true does not identify its past. -/
theorem concrete_reverse_ambiguity :
    ∃ next : Successor, ∃ i j : Cell, i ≠ j ∧
      (observedPairs next i).2 = (observedPairs next j).2 ∧
      (observedPairs next i).1 ≠ (observedPairs next j).1 := by
  refine ⟨fun _ => true, 0, 1, by decide, rfl, ?_⟩
  decide

/-- Concrete maps agreeing at the seen edge can disagree at the unseen one. -/
theorem unseen_task_counterpair :
    ∃ a b : Successor, a 0 = b 0 ∧ a 1 ≠ b 1 ∧
      ∀ c w, episode zero (observedPairs a 0) c w = episode zero (observedPairs b 0) c w := by
  refine ⟨fun _ => false, symbol, rfl, by decide, ?_⟩
  intro c w
  exact observed_data_indistinguishability (fun _ => false) symbol 0 rfl zero c w

/-- The no-learning arm retains its computed proposal for equal trace accounting but discards it. -/
def noLearningArm (k : State) (pair : ObservedPair) (c : Bool) (w : TrainingWords) : State × State :=
  (episode k pair c w, k)

theorem no_learning_same_proposal (k : State) (pair : ObservedPair) (c : Bool)
    (w : TrainingWords) : (noLearningArm k pair c w).1 = episode k pair c w := rfl

theorem no_learning_no_state_change (k : State) (pair : ObservedPair) (c : Bool)
    (w : TrainingWords) : (noLearningArm k pair c w).2 = k := rfl

theorem no_learning_bank_error (pair : ObservedPair) (c : Bool) (w : TrainingWords)
    (next : Successor) : bankRisk (noLearningArm zero pair c w).2 next = 1/2 :=
  (zero_state_nonvacuity next).2

/-- All matched local arms get one additional fair label bit; the positive arm ignores it. -/
def matchedEpisode (k : State) (pair : ObservedPair) (c : Bool)
    (r : Bool × TrainingWords) : State := episode k pair c r.2

def shuffledEpisode (k : State) (pair : ObservedPair) (c : Bool)
    (r : Bool × TrainingWords) : State :=
  episode k (pair.1, if r.1 then pair.2 else !pair.2) c r.2

theorem matched_positive_same_learner (k : State) (pair : ObservedPair) (c : Bool)
    (r : Bool × TrainingWords) : matchedEpisode k pair c r = episode k pair c r.2 := rfl

/-- Independent balanced replacement of the observed outcome has zero mean signed write.
No Jensen step or nonlinear risk-at-chance conclusion is being claimed. -/
theorem shuffled_transition_zero_mean_write (k : State) (pair : ObservedPair) (c : Bool) :
    (∫ r : Bool × TrainingWords,
      decode (shuffledEpisode k pair c r (address pair.1)) - decode (k (address pair.1))
      ∂(PMF.uniformOfFintype Bool).toMeasure.prod trainingMeasure) = 0 := by
  have he : (fun r : Bool × TrainingWords =>
      decode (shuffledEpisode k pair c r (address pair.1)) - decode (k (address pair.1))) =
      (fun r : Bool × TrainingWords =>
        decode (train k (address pair.1) c
          (if r.1 then alignment pair.2 c else !(alignment pair.2 c)) r.2 (address pair.1)) -
          decode (k (address pair.1))) := by
    funext r
    cases h : r.1 <;>
      simp only [shuffledEpisode, episode_exact, h, Bool.false_eq_true, ↓reduceIte,
        opposite_teacher_label]
  rw [he]
  exact shuffled_teacher_zero_mean_write k (address pair.1) c (alignment pair.2 c)

/-- Swap is a coordinate operation on the observed previous/current pair, not learned steering. -/
def swapSlots (pair : ObservedPair) : ObservedPair := (pair.2, pair.1)

def interpretPorts (swapped : Bool) (pair : ObservedPair) : ObservedPair :=
  if swapped then swapSlots pair else pair

def portedEpisode (k : State) (swapped : Bool) (pair : ObservedPair) (c : Bool)
    (w : TrainingWords) : State := episode k (interpretPorts swapped pair) c w

theorem one_sided_swaps_agree (k : State) (pair : ObservedPair) (c : Bool)
    (w : TrainingWords) :
    portedEpisode k false (swapSlots pair) c w = portedEpisode k true pair c w := rfl

/-- Swapping both storage slots and their interpretation is exact covariance, not a null arm. -/
theorem simultaneous_slot_port_swap_covariance (k : State) (pair : ObservedPair) (c : Bool)
    (w : TrainingWords) : portedEpisode k true (swapSlots pair) c w = episode k pair c w := rfl

/-- On false -> true, a one-sided swap writes cell 1, leaving the original predecessor 0 fresh. -/
theorem one_sided_swap_witness_untouched (c : Bool) (w : TrainingWords) :
    portedEpisode zero true (false, true) c w 0 = 0 := by
  exact train_other_cell zero 1 0 (by decide) c (alignment false c) w

theorem forward_episode_improves (pair : ObservedPair) (c : Bool) (w : TrainingWords)
    (hg : GoodTraining 0 c (alignment pair.2 c) w) (e : Bool) :
    predictionRisk (episode zero pair c w (address pair.1)) e pair.2 ≤
      predictionRisk 0 e pair.2 - 1/2048 :=
  finite_prediction_improves_on_good_estimate zero zero_initial (address pair.1) _ _ pair.2
    (goodTraining_estimator_error 0 (by norm_num) c pair.2 w hg) e

/-- A literal nondegeneracy witness on the learned state and original forward query. -/
theorem one_sided_swap_strictly_worse (c : Bool) (w : TrainingWords)
    (hg : GoodTraining 0 c (alignment true c) w) (e : Bool) :
    predictionRisk (episode zero (false, true) c w 0) e true + 1/2048 ≤
      predictionRisk (portedEpisode zero true (false, true) c w 0) e true := by
  rw [one_sided_swap_witness_untouched]
  have h := forward_episode_improves (false, true) c w hg e
  change predictionRisk (episode zero (false, true) c w 0) e true ≤
    predictionRisk 0 e true - 1/2048 at h
  linarith

theorem one_sided_swap_changes_learned_state (c : Bool) (w : TrainingWords)
    (hg : GoodTraining 0 c (alignment true c) w) :
    episode zero (false, true) c w ≠ portedEpisode zero true (false, true) c w := by
  intro h
  have hb := one_sided_swap_strictly_worse c w hg true
  rw [h] at hb
  linarith

/-- The destructive control's nondegenerate event is itself derived from the finite sampler. -/
theorem one_sided_swap_witness_probability (c : Bool) :
    (31/32 : ℝ≥0∞) ≤ trainingMeasure
      {w | episode zero (false, true) c w ≠ portedEpisode zero true (false, true) c w ∧
        ∀ e, predictionRisk (episode zero (false, true) c w 0) e true + 1/2048 ≤
          predictionRisk (portedEpisode zero true (false, true) c w 0) e true} := by
  apply (goodTraining_probability 0 c (alignment true c)).trans
  apply measure_mono
  intro w hg
  exact ⟨one_sided_swap_changes_learned_state c w hg, one_sided_swap_strictly_worse c w hg⟩

theorem learned_coupling_mass (next : Successor) (cue : Cell → Bool) (words : BankWords) :
    (∑ v : Cell × Fin 3, ∑ w : Cell × Fin 3,
      (primitiveCoupling (learned next cue words) (learned_physical_all_paths next cue words)
        v w : ℝ)) = 1 := primitiveCoupling_total_mass _ _

theorem learned_six_site_energy (next : Successor) (cue : Cell → Bool) (words : BankWords)
    (c s : Cell → Bool) :
    kuramotoEnergy (fun v w =>
      (primitiveCoupling (learned next cue words) (learned_physical_all_paths next cue words)
        (sixSite v) (sixSite w) : ℝ)) (sixPhases c s) =
      ∑ i : Cell, -decode (learned next cue words i)*sign (c i)*sign (s i) :=
  six_site_energy _ _ c s

theorem acquisition_trace_counts (words : BankWords) :
    (∑ i : Cell, ∑ plus : Bool, ∑ j : Fin 16384,
      (wordHistories (words i) plus j).length) = 393216 ∧
    (∑ i : Cell, ∑ plus : Bool, ∑ j : Fin 16384,
      (wordHistories (words i) plus j).length*17) = 6684672 := by
  simp only [wordHistories, branchHistories, List.length_ofFn, Finset.sum_const,
    Finset.card_univ, Fintype.card_fin, Fintype.card_bool, nsmul_eq_mul]
  norm_num

theorem acquisition_resource_ledger :
    2*2*16384 = (65536 : ℕ) ∧
    2*2 = (4 : ℕ) ∧
    6*17 = (102 : ℕ) ∧
    1+3342336 = (3342337 : ℕ) := by norm_num

/-- Actual four-observation schedule, with no extra teacher query between training and readout. -/
def observationSchedule (records : Cell → ObservedPair) (cue : Cell → Bool) : List Observation :=
  [.previous (records 0).1 (cue 0), .current (records 0).2,
    .previous (records 1).1 (cue 1), .current (records 1).2]

theorem observation_schedule_length (records : Cell → ObservedPair) (cue : Cell → Bool) :
    (observationSchedule records cue).length = 4 := rfl

theorem acquisition_trial_reset_count :
    (∑ _i : Cell, ∑ _plus : Bool, Fintype.card (Fin 16384)) = 65536 := by
  norm_num

#check sh02_observed_successor_probability
#check sh02_literal_fresh_readout_probability
#check fresh_readout_error
#check one_sided_swap_strictly_worse
#check simultaneous_slot_port_swap_covariance
#check shuffled_transition_zero_mean_write

end
end Foundation.Rung0.ObservedSuccessorAssociationLearning
