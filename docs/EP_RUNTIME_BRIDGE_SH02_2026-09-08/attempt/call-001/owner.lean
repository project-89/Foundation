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
open scoped BigOperators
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
  cases target <;> cases cue <;> cases actual <;> rfl

/-- The error metric is the literal zero-one loss of a fresh six-step teacher-free read. -/
theorem fresh_readout_error (k : State) (i : Cell) (c target : Bool) :
    (∫ w, (if readSuccessor k (symbol i) c w = target then (0 : ℝ) else 1)
      ∂stepProductMeasure 6) = predictionRisk (k i) c target := by
  have he : (fun w => if readSuccessor k (symbol i) c w = target then (0 : ℝ) else 1) =
      (fun w => loss (alignment target c) (predict (k i) c w)) := by
    funext w
    rw [← decoded_loss, loss_is_misclassification]
    simp only [readSuccessor, address_symbol]
    rw [eq_comm]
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

end
end Foundation.Rung0.ObservedSuccessorAssociationLearning
