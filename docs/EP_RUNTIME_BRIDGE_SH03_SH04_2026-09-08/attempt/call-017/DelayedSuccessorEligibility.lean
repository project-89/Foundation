/-
SH-04b PREPARATORY ONLY: bounded delayed observations refine the existing
one-shot SH-02 learner. No reward-only temporal credit, discovered event
ownership, repeated learning invariant, or SH-04/SH-05 closure is claimed.
-/
import Foundation.Rung0_Substrate.FiniteSuccessorTrajectories
import Foundation.Rung0_Substrate.NullBroadcast

namespace Foundation.Rung0.DelayedSuccessorEligibility

open BoundedLocalAssociationLearning ObservedSuccessorAssociationLearning
open MeasureTheory
open scoped BigOperators ENNReal
noncomputable section

/-- The token is an observed correlation port, not proof of causal ownership. -/
structure Eligibility where
  previous : Bool
  cue : Bool
  token : Bool
  remaining : Fin 9
  deriving Fintype

structure DelayedMachine where
  memory : State
  pending : Option Eligibility

/-- Closed-form expiry specification used to verify the forward tick recursion. -/
def afterTicks (p : Eligibility) (n : ℕ) : Option Eligibility :=
  if h : n < p.remaining.val then
    some {p with remaining := ⟨p.remaining.val-n, by have := p.remaining.isLt; omega⟩}
  else none

def tick (m : DelayedMachine) : DelayedMachine :=
  ⟨m.memory, m.pending.bind (fun p => afterTicks p 1)⟩

def ticks : ℕ → DelayedMachine → DelayedMachine
  | 0, m => m
  | n+1, m => tick (ticks n m)

def start (k : State) (previous cue token : Bool) (lifetime : Fin 9) : DelayedMachine :=
  ⟨k, afterTicks ⟨previous, cue, token, lifetime⟩ 0⟩

/-- A matching later observed label performs exactly one inherited local write.
Mismatched token observations neither write nor consume the rightful latch. -/
def receive (m : DelayedMachine) (token observed : Bool) (w : TrainingWords) : DelayedMachine :=
  match m.pending with
  | none => m
  | some p => if token = p.token then
      ⟨episode m.memory (p.previous, observed) p.cue w, none⟩ else m

theorem ticks_memory_unchanged (n : ℕ) (m : DelayedMachine) :
    (ticks n m).memory = m.memory := by
  induction n with
  | zero => rfl
  | succ n ih => exact ih

theorem afterTicks_step (p : Eligibility) (n : ℕ) :
    (afterTicks p n).bind (fun q => afterTicks q 1) = afterTicks p (n+1) := by
  by_cases hn : n < p.remaining.val
  · simp only [afterTicks, dif_pos hn, Option.bind_some]
    split_ifs <;> try congr 2 <;> omega
  · have hn1 : ¬ n+1 < p.remaining.val := by omega
    simp [afterTicks, hn, hn1]

theorem ticks_start_pending (n : ℕ) (k : State) (previous cue token : Bool)
    (lifetime : Fin 9) :
    (ticks n (start k previous cue token lifetime)).pending =
      afterTicks ⟨previous, cue, token, lifetime⟩ n := by
  induction n with
  | zero => rfl
  | succ n ih =>
      change (ticks n (start k previous cue token lifetime)).pending.bind _ = _
      rw [ih, afterTicks_step]

def delayedEpisode (k : State) (pair : ObservedPair) (cue token : Bool)
    (lifetime : Fin 9) (delay : ℕ) (w : TrainingWords) : State :=
  (receive (ticks delay (start k pair.1 cue token lifetime)) token pair.2 w).memory

theorem delayed_refines_same_episode (k : State) (pair : ObservedPair) (cue token : Bool)
    (lifetime : Fin 9) (delay : ℕ) (h : delay < lifetime.val) (w : TrainingWords) :
    delayedEpisode k pair cue token lifetime delay w = episode k pair cue w := by
  unfold delayedEpisode receive
  rw [ticks_start_pending]
  simp [afterTicks, h, ticks_memory_unchanged, start]

theorem expired_no_write (k : State) (pair : ObservedPair) (cue token : Bool)
    (lifetime : Fin 9) (delay : ℕ) (h : lifetime.val ≤ delay) (w : TrainingWords) :
    delayedEpisode k pair cue token lifetime delay w = k := by
  unfold delayedEpisode receive
  rw [ticks_start_pending]
  simp [afterTicks, Nat.not_lt.mpr h, ticks_memory_unchanged, start]

theorem wrong_token_ignored (m : DelayedMachine) (p : Eligibility)
    (hp : m.pending = some p) (token observed : Bool) (hne : token ≠ p.token)
    (w : TrainingWords) : receive m token observed w = m := by
  simp [receive, hp, hne]

theorem matched_consumed_once (k : State) (p : Eligibility) (observed later token : Bool)
    (w v : TrainingWords) :
    receive (receive ⟨k, some p⟩ p.token observed w) token later v =
      receive ⟨k, some p⟩ p.token observed w := by
  simp [receive]

theorem delayed_locality (k : State) (pair : ObservedPair) (cue token : Bool)
    (lifetime : Fin 9) (delay : ℕ) (h : delay < lifetime.val) (w : TrainingWords)
    (j : Cell) (hj : j ≠ address pair.1) :
    delayedEpisode k pair cue token lifetime delay w j = k j := by
  rw [delayed_refines_same_episode k pair cue token lifetime delay h w]
  exact unobserved_address_unchanged k pair cue w j hj

theorem delayed_physical_once (k : State) (hk : Initial k) (pair : ObservedPair)
    (cue token : Bool) (lifetime : Fin 9) (delay : ℕ) (h : delay < lifetime.val)
    (w : TrainingWords) : Physical (delayedEpisode k pair cue token lifetime delay w) := by
  rw [delayed_refines_same_episode k pair cue token lifetime delay h w, episode_exact]
  exact train_physical_all_paths k hk _ _ _ w

theorem delayed_useful_on_good_event (pair : ObservedPair) (cue token : Bool)
    (lifetime : Fin 9) (delay : ℕ) (h : delay < lifetime.val) (w : TrainingWords)
    (hg : GoodTraining 0 cue (alignment pair.2 cue) w) (queryCue : Bool) :
    predictionRisk (delayedEpisode zero pair cue token lifetime delay w (address pair.1))
      queryCue pair.2 ≤ predictionRisk 0 queryCue pair.2-1/2048 := by
  rw [delayed_refines_same_episode zero pair cue token lifetime delay h w]
  exact forward_episode_improves pair cue w hg queryCue

theorem delayed_improvement_probability (pair : ObservedPair) (cue token : Bool)
    (lifetime : Fin 9) (delay : ℕ) (h : delay < lifetime.val) :
    (31/32:ℝ≥0∞) ≤ trainingMeasure {w | ∀ queryCue,
      predictionRisk (delayedEpisode zero pair cue token lifetime delay w (address pair.1))
        queryCue pair.2 ≤ predictionRisk 0 queryCue pair.2-1/2048} := by
  apply (goodTraining_probability 0 cue (alignment pair.2 cue)).trans
  apply measure_mono
  intro w hg queryCue
  exact delayed_useful_on_good_event pair cue token lifetime delay h w hg queryCue

/-- Same delayed proposal is computed then discarded; no parameter update. -/
def passiveArm (k : State) (pair : ObservedPair) (cue token : Bool)
    (lifetime : Fin 9) (delay : ℕ) (w : TrainingWords) : State × State :=
  (delayedEpisode k pair cue token lifetime delay w, k)

theorem passive_same_proposal (k : State) (pair : ObservedPair) (cue token : Bool)
    (lifetime : Fin 9) (delay : ℕ) (w : TrainingWords) :
    (passiveArm k pair cue token lifetime delay w).1 =
      delayedEpisode k pair cue token lifetime delay w ∧
    (passiveArm k pair cue token lifetime delay w).2 = k := ⟨rfl, rfl⟩

theorem one_step_control_expires (k : State) (pair : ObservedPair) (cue token : Bool)
    (delay : ℕ) (h : 1 ≤ delay) (w : TrainingWords) :
    delayedEpisode k pair cue token 1 delay w = k :=
  expired_no_write k pair cue token 1 delay h w

theorem delayed_beats_one_step (pair : ObservedPair) (cue token : Bool)
    (lifetime : Fin 9) (delay : ℕ) (h0 : 1 ≤ delay) (h1 : delay < lifetime.val)
    (w : TrainingWords) (hg : GoodTraining 0 cue (alignment pair.2 cue) w)
    (queryCue : Bool) :
    predictionRisk (delayedEpisode zero pair cue token lifetime delay w (address pair.1))
      queryCue pair.2 + 1/2048 ≤
    predictionRisk (delayedEpisode zero pair cue token 1 delay w (address pair.1))
      queryCue pair.2 := by
  rw [one_step_control_expires zero pair cue token delay h0 w]
  have hi := delayed_useful_on_good_event pair cue token lifetime delay h1 w hg queryCue
  change predictionRisk (delayedEpisode zero pair cue token lifetime delay w (address pair.1))
    queryCue pair.2 + 1/2048 ≤ predictionRisk 0 queryCue pair.2
  linarith

/-- Corrupting the event's predecessor changes the addressed cell, not its time budget. -/
theorem wrong_event_address_witness (cue token : Bool) (lifetime : Fin 9) (delay : ℕ)
    (h : delay < lifetime.val) (w : TrainingWords)
    (hg : GoodTraining 0 cue (alignment true cue) w) (queryCue : Bool) :
    predictionRisk (delayedEpisode zero (false,true) cue token lifetime delay w 0) queryCue true
      + 1/2048 ≤
    predictionRisk (delayedEpisode zero (true,false) cue token lifetime delay w 0) queryCue true := by
  rw [delayed_refines_same_episode zero (false,true) cue token lifetime delay h w,
    delayed_refines_same_episode zero (true,false) cue token lifetime delay h w]
  exact one_sided_swap_strictly_worse cue w hg queryCue

/-- Isolated address corruption: the later label itself is unchanged. -/
theorem wrong_address_same_label (cue token : Bool) (lifetime : Fin 9) (delay : ℕ)
    (h : delay < lifetime.val) (w : TrainingWords)
    (hg : GoodTraining 0 cue (alignment true cue) w) (queryCue : Bool) :
    predictionRisk (delayedEpisode zero (false,true) cue token lifetime delay w 0) queryCue true
      + 1/2048 ≤
    predictionRisk (delayedEpisode zero (true,true) cue token lifetime delay w 0) queryCue true := by
  rw [delayed_refines_same_episode zero (false,true) cue token lifetime delay h w,
    delayed_refines_same_episode zero (true,true) cue token lifetime delay h w]
  have hother : episode zero (true,true) cue w 0 = 0 :=
    unobserved_address_unchanged zero (true,true) cue w 0 (by decide)
  rw [hother]
  have hi := forward_episode_improves (false,true) cue w hg queryCue
  change predictionRisk (episode zero (false,true) cue w 0) queryCue true ≤
    predictionRisk 0 queryCue true-1/2048 at hi
  linarith

def shuffledDelayed (k : State) (pair : ObservedPair) (cue token : Bool)
    (lifetime : Fin 9) (delay : ℕ) (r : Bool × TrainingWords) : State :=
  delayedEpisode k (pair.1, if r.1 then pair.2 else !pair.2) cue token lifetime delay r.2

theorem shuffled_delayed_zero_mean_write (k : State) (pair : ObservedPair) (cue token : Bool)
    (lifetime : Fin 9) (delay : ℕ) (h : delay < lifetime.val) :
    (∫ r : Bool × TrainingWords,
      decode (shuffledDelayed k pair cue token lifetime delay r (address pair.1)) -
        decode (k (address pair.1))
      ∂(PMF.uniformOfFintype Bool).toMeasure.prod trainingMeasure) = 0 := by
  have hf : shuffledDelayed k pair cue token lifetime delay = shuffledEpisode k pair cue := by
    funext r
    exact delayed_refines_same_episode k _ cue token lifetime delay h r.2
  rw [hf]
  exact shuffled_transition_zero_mean_write k pair cue

def encoding : Eligibility ≃ Bool × Bool × Bool × Fin 9 where
  toFun p := (p.previous, p.cue, p.token, p.remaining)
  invFun p := ⟨p.1, p.2.1, p.2.2.1, p.2.2.2⟩
  left_inv p := by cases p; rfl
  right_inv p := by rcases p with ⟨a,b,c,d⟩; rfl

theorem eligibility_cardinality : Fintype.card (Option Eligibility) = 73 := by
  rw [Fintype.card_option, Fintype.card_congr encoding]
  norm_num

theorem finite_eligibility_memory : 73 ≤ (2:ℕ)^7 := by norm_num

theorem declared_lifetimes :
    ∀ n ∈ ([1,2,4,8] : List ℕ), n < 9 := by decide

/-- No new reward law is obtained by extending the age of the null XY trace. -/
theorem antisymmetric_scalar_debt {n : ℕ} (κ η reward : ℝ)
    (theta : ℕ → Fin n → ℝ) (delay : ℕ) :
    symPart (fun i j => reward * eligibility κ η
      (fun t i j => Real.sin (theta t i-theta t j)) delay i j) = fun _ _ => 0 :=
  traceLaw_globalScalar_null κ η reward theta delay

end
end Foundation.Rung0.DelayedSuccessorEligibility
