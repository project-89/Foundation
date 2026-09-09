/-
SH-04b finite reward-only candidate: two controlled predecessor starts, one
conjunctive terminal return, and the unchanged local SH-01 EP update. The
reward environment is explicit and informative. No general causal discovery,
recurrent policy gradient, repeated-training stability or runtime credit.
-/
import Foundation.Rung0_Substrate.SuccessorTrajectoryPushforward

namespace Foundation.Rung0.RewardGatedSuccessorCredit

open BoundedLocalAssociationLearning ObservedSuccessorAssociationLearning
open BoundedSuccessorActuation FiniteSuccessorTrajectories
open SuccessorTrajectoryPushforward MeasureTheory
open scoped BigOperators ENNReal
noncomputable section

abbrev Actions := Bool × Bool

def task (a : Actions) : Successor := fun i => if i = 0 then a.1 else a.2

@[simp] theorem task_zero (a : Actions) : task a 0 = a.1 := by simp [task]
@[simp] theorem task_one (a : Actions) : task a 1 = a.2 := by simp [task]

/-- Only the environment has the hidden map. This terminal bit is the student's
sole outcome input; in this task both executed choices must be correct. -/
def success (target actual : Actions) : Bool := decide (actual = target)

theorem success_iff (target actual : Actions) : success target actual = true ↔ actual = target := by
  simp [success]

theorem both_events_causally_necessary (a : Actions) :
    success a a = true ∧ success a (!a.1,a.2) = false ∧
      success a (a.1,!a.2) = false := by
  rcases a with ⟨a,b⟩
  cases a <;> cases b <;> decide

structure Trace where
  action : Bool
  trainingCue : Bool
  remaining : Fin 19
  deriving Fintype

structure Job where
  action : Bool
  trainingCue : Bool
  deriving Fintype

abbrev Slots := Cell → Option Trace
abbrev Jobs := Cell → Option Job

structure Machine where
  memory : State
  pending : Slots

def empty (k : State) : Machine := ⟨k, fun _ => none⟩

def afterTicks (p : Trace) (n : ℕ) : Option Trace :=
  if h : n < p.remaining.val then
    some {p with remaining := ⟨p.remaining.val-n, by have := p.remaining.isLt; omega⟩}
  else none

def tick (m : Machine) : Machine :=
  ⟨m.memory, fun i => (m.pending i).bind (fun p => afterTicks p 1)⟩

def ticks : ℕ → Machine → Machine
  | 0,m => m
  | n+1,m => tick (ticks n m)

def remember (m : Machine) (i : Cell) (action cue : Bool) (lifetime : Fin 19) : Machine :=
  ⟨m.memory, Function.update m.pending i (afterTicks ⟨action,cue,lifetime⟩ 0)⟩

/-- Rejected/quarantined physical execution drops the episode's eligibility.
Only the actual admitted output is recorded; there is no target input. -/
def observeAdmitted (m : Machine) (i : Cell) (cue : Bool) (lifetime : Fin 19)
    (outcome : Option Reached) : Machine :=
  match outcome with
  | none => empty m.memory
  | some after => remember m i after.current cue lifetime

theorem invalid_execution_no_eligibility (m : Machine) (i : Cell) (cue : Bool)
    (lifetime : Fin 19) : (observeAdmitted m i cue lifetime none).pending = fun _ => none := rfl

theorem admitted_records_physical_action (m : Machine) (i : Cell) (cue : Bool)
    (lifetime : Fin 19) (k : State) (s : Reached) (q : Query) (e : Errors)
    (he : SmallErrors e) :
    observeAdmitted m i cue lifetime (safeHop k s q e) =
      remember m i (hop k s q e).current cue lifetime := by
  rw [safe_hop_admits_bounded k s q e he]
  rfl

theorem ticks_memory_unchanged (n : ℕ) (m : Machine) : (ticks n m).memory = m.memory := by
  induction n with
  | zero => rfl
  | succ n ih => exact ih

theorem remember_memory_unchanged (m : Machine) (i : Cell) (a c : Bool) (l : Fin 19) :
    (remember m i a c l).memory = m.memory := rfl

theorem afterTicks_step (p : Trace) (n : ℕ) :
    (afterTicks p n).bind (fun q => afterTicks q 1) = afterTicks p (n+1) := by
  by_cases hn : n < p.remaining.val
  · simp only [afterTicks, dif_pos hn, Option.bind_some]
    split_ifs <;> try congr 2 <;> omega
  · have hn1 : ¬ n+1 < p.remaining.val := by omega
    simp [afterTicks, hn, hn1]

theorem ticks_pending (m : Machine) (i : Cell) (p : Trace) (age n : ℕ)
    (hp : m.pending i = afterTicks p age) :
    (ticks n m).pending i = afterTicks p (age+n) := by
  induction n with
  | zero => simpa only [ticks, Nat.add_zero] using hp
  | succ n ih =>
      change ((ticks n m).pending i).bind _ = _
      rw [ih, afterTicks_step]
      congr 1

/-- The first latch really ages through the second nine-step physical query.
The fixed training cues are independent of the fair exploration cues. -/
def prepared (a : Actions) (cue : Cell → Bool) (lifetime : Fin 19) : Machine :=
  remember (ticks 9 (remember (empty zero) 0 a.1 (cue 0) lifetime))
    1 a.2 (cue 1) lifetime

/-- Literal admitted two-start acquisition. Either failed physical admission
aborts the episode. The payload contains the measured actions, not a task map. -/
def physicalAcquisition (s : Reached) (q : Query × Query) (e : Cell → Errors)
    (cue : Cell → Bool) (life : Fin 19) : Option (Machine × Actions) :=
  match safeHop zero {s with current := false} q.1 (e 0) with
  | none => none
  | some first =>
    match safeHop zero {first with current := true} q.2 (e 1) with
    | none => none
    | some second =>
      some (remember (ticks 9 (remember (empty zero) 0 first.current (cue 0) life))
        1 second.current (cue 1) life, (first.current,second.current))

theorem physical_acquisition_refines (s : Reached) (q : Query × Query) (e : Cell → Errors)
    (he : ∀ i, SmallErrors (e i)) (cue : Cell → Bool) (life : Fin 19) :
    physicalAcquisition s q e cue life =
      some (prepared (controlledPair s q e) cue life, controlledPair s q e) := by
  unfold physicalAcquisition
  rw [safe_hop_admits_bounded zero _ _ _ (he 0)]
  dsimp only
  rw [safe_hop_admits_bounded zero _ _ _ (he 1)]
  rfl

theorem physical_first_rejection_aborts (s : Reached) (q : Query × Query)
    (e : Cell → Errors) (cue : Cell → Bool) (life : Fin 19)
    (h : safeHop zero {s with current := false} q.1 (e 0) = none) :
    physicalAcquisition s q e cue life = none := by simp only [physicalAcquisition, h]

theorem physical_second_rejection_aborts (s first : Reached) (q : Query × Query)
    (e : Cell → Errors) (cue : Cell → Bool) (life : Fin 19)
    (h0 : safeHop zero {s with current := false} q.1 (e 0) = some first)
    (h1 : safeHop zero {first with current := true} q.2 (e 1) = none) :
    physicalAcquisition s q e cue life = none := by simp only [physicalAcquisition, h0, h1]

theorem prepared_memory (a : Actions) (cue : Cell → Bool) (life : Fin 19) :
    (prepared a cue life).memory = zero := by
  simp only [prepared, remember_memory_unchanged, ticks_memory_unchanged, empty]

theorem first_actual_age (a : Actions) (cue : Cell → Bool) (life : Fin 19) (delay : ℕ) :
    (ticks delay (prepared a cue life)).pending 0 =
      afterTicks ⟨a.1,cue 0,life⟩ (9+delay) := by
  apply ticks_pending
  change (Function.update
    (ticks 9 (remember (empty zero) 0 a.1 (cue 0) life)).pending
    1 (afterTicks ⟨a.2,cue 1,life⟩ 0)) 0 = _
  rw [Function.update_of_ne (by decide : (0:Cell) ≠ 1)]
  simpa only [Nat.zero_add] using
    ticks_pending (remember (empty zero) 0 a.1 (cue 0) life) 0
      ⟨a.1,cue 0,life⟩ 0 9 (by simp [remember])

theorem second_actual_age (a : Actions) (cue : Cell → Bool) (life : Fin 19) (delay : ℕ) :
    (ticks delay (prepared a cue life)).pending 1 =
      afterTicks ⟨a.2,cue 1,life⟩ delay := by
  simpa only [Nat.zero_add] using
    ticks_pending (prepared a cue life) 1 ⟨a.2,cue 1,life⟩ 0 delay
      (by simp [prepared, remember])

def toJob (p : Trace) : Job := ⟨p.action,p.trainingCue⟩

/-- This is the terminal permission snapshot, before either expensive train.
All latches are consumed together. No return renews a lifetime. -/
def authorize (m : Machine) (reward : Bool) : Jobs × Machine :=
  (if reward then fun i =>
      ((m.pending i).bind (fun p => afterTicks p 0)).map toJob else fun _ => none,
   empty m.memory)

def executeJob (k : State) (i : Cell) (job : Option Job) (w : TrainingWords) : State :=
  match job with
  | none => k
  | some j => train k i j.trainingCue (alignment j.action j.trainingCue) w

def execute (k : State) (jobs : Jobs) (words : BankWords) : State :=
  executeJob (executeJob k 0 (jobs 0) (words 0)) 1 (jobs 1) (words 1)

def finish (m : Machine) (reward : Bool) (words : BankWords) : Machine :=
  let receipt := authorize m reward
  empty (execute receipt.2.memory receipt.1 words)

theorem terminal_consumes_all (m : Machine) (reward : Bool) :
    (authorize m reward).2.pending = fun _ => none := rfl

theorem failure_no_write (m : Machine) (words : BankWords) :
    finish m false words = empty m.memory := rfl

theorem return_consumed_once (m : Machine) (reward later : Bool) (words more : BankWords) :
    finish (finish m reward words) later more = finish m reward words := by
  cases later <;> rfl

theorem same_local_information (m n : Machine) (reward : Bool) (i : Cell)
    (hp : m.pending i = n.pending i) :
    (authorize m reward).1 i = (authorize n reward).1 i := by
  cases reward <;> simp only [authorize, Bool.false_eq_true, ↓reduceIte, hp]

theorem live_job (p : Trace) (age : ℕ) (h : age < p.remaining.val) :
    ((afterTicks p age).bind (fun q => afterTicks q 0)).map toJob = some (toJob p) := by
  have hpos : 0 < p.remaining.val-age := by omega
  simp only [afterTicks, dif_pos h, Option.bind_some, hpos, ↓reduceDIte, Option.map_some]
  rfl

def fullJobs (a : Actions) (cue : Cell → Bool) : Jobs := fun i => some ⟨task a i,cue i⟩

theorem live_permissions (a : Actions) (cue : Cell → Bool) (delay : ℕ) (hd : delay ≤ 8) :
    (authorize (ticks delay (prepared a cue 18)) true).1 = fullJobs a cue := by
  funext i
  fin_cases i
  · change (((ticks delay (prepared a cue 18)).pending 0).bind _).map _ = _
    rw [first_actual_age, live_job _ _ (by norm_num; omega)]
    rfl
  · change (((ticks delay (prepared a cue 18)).pending 1).bind _).map _ = _
    rw [second_actual_age, live_job _ _ (by norm_num; omega)]
    rfl

theorem full_jobs_same_learner (a : Actions) (cue : Cell → Bool) (words : BankWords) :
    execute zero (fullJobs a cue) words = learned (task a) cue words := by
  rw [learned_replay]
  rfl

/-- The student's terminal operation has an executed pair and one Boolean return,
not a target map or externally supplied action labels. -/
def credit (a : Actions) (cue : Cell → Bool) (life : Fin 19) (delay : ℕ)
    (reward : Bool) (words : BankWords) : State :=
  (finish (ticks delay (prepared a cue life)) reward words).memory

def physicalFinish (s : Reached) (q : Query × Query) (e : Cell → Errors)
    (cue : Cell → Bool) (life : Fin 19) (delay : ℕ) (reward : Bool)
    (words : BankWords) : State :=
  match physicalAcquisition s q e cue life with
  | none => zero
  | some acquired => (finish (ticks delay acquired.1) reward words).memory

theorem physical_finish_refines (s : Reached) (q : Query × Query) (e : Cell → Errors)
    (he : ∀ i, SmallErrors (e i)) (cue : Cell → Bool) (life : Fin 19) (delay : ℕ)
    (reward : Bool) (words : BankWords) :
    physicalFinish s q e cue life delay reward words =
      credit (controlledPair s q e) cue life delay reward words := by
  unfold physicalFinish
  rw [physical_acquisition_refines s q e he cue life]
  rfl

theorem physical_abort_no_write (s : Reached) (q : Query × Query) (e : Cell → Errors)
    (cue : Cell → Bool) (life : Fin 19) (delay : ℕ) (reward : Bool) (words : BankWords)
    (h : physicalAcquisition s q e cue life = none) :
    physicalFinish s q e cue life delay reward words = zero := by
  simp only [physicalFinish, h]

theorem credit_live (a : Actions) (cue : Cell → Bool) (delay : ℕ) (hd : delay ≤ 8)
    (reward : Bool) (words : BankWords) :
    credit a cue 18 delay reward words = if reward then learned (task a) cue words else zero := by
  cases reward
  · simp [credit, failure_no_write, ticks_memory_unchanged, prepared_memory, empty]
  · change execute _ (authorize _ true).1 words = _
    rw [live_permissions a cue delay hd]
    change execute (ticks delay (prepared a cue 18)).memory (fullJobs a cue) words = _
    rw [ticks_memory_unchanged, prepared_memory, full_jobs_same_learner]
    rfl

def rewarded (target actual : Actions) (cue : Cell → Bool) (delay : ℕ)
    (words : BankWords) : State := credit actual cue 18 delay (success target actual) words

theorem rewarded_refinement (target actual : Actions) (cue : Cell → Bool) (delay : ℕ)
    (hd : delay ≤ 8) (words : BankWords) :
    rewarded target actual cue delay words =
      if actual = target then learned (task target) cue words else zero := by
  rw [rewarded, credit_live actual cue delay hd, success]
  by_cases h : actual = target
  · simp [h]
  · simp [h]

theorem rewarded_initial (target actual : Actions) (cue : Cell → Bool) (delay : ℕ)
    (hd : delay ≤ 8) (words : BankWords) : Initial (rewarded target actual cue delay words) := by
  rw [rewarded_refinement target actual cue delay hd words]
  split_ifs
  · exact learned_initial_all_paths _ _ _
  · exact zero_initial

theorem rewarded_physical (target actual : Actions) (cue : Cell → Bool) (delay : ℕ)
    (hd : delay ≤ 8) (words : BankWords) : Physical (rewarded target actual cue delay words) := by
  intro i
  exact (rewarded_initial target actual cue delay hd words i).trans (by norm_num)

theorem rewarded_reciprocal (target actual : Actions) (cue : Cell → Bool) (delay : ℕ)
    (hd : delay ≤ 8) (words : BankWords) (v w : Cell × Fin 3) :
    primitiveCoupling (rewarded target actual cue delay words)
      (rewarded_physical target actual cue delay hd words) v w =
    primitiveCoupling (rewarded target actual cue delay words)
      (rewarded_physical target actual cue delay hd words) w v :=
  primitiveCoupling_reciprocal _ _ v w

theorem no_live_slot_no_credit (a : Actions) (cue : Cell → Bool) (life : Fin 19)
    (delay : ℕ) (hd : life.val ≤ delay) (reward : Bool) (words : BankWords) :
    credit a cue life delay reward words = zero := by
  have hp : (ticks delay (prepared a cue life)).pending = fun _ => none := by
    funext i
    fin_cases i
    · change (ticks delay (prepared a cue life)).pending 0 = none
      rw [first_actual_age]
      exact dif_neg (show ¬ 9+delay < life.val by omega)
    · change (ticks delay (prepared a cue life)).pending 1 = none
      rw [second_actual_age]
      exact dif_neg (Nat.not_lt.mpr hd)
  cases reward <;>
    simp [credit, finish, authorize, hp, execute, executeJob, empty,
      ticks_memory_unchanged, prepared_memory]

theorem one_step_expires (a : Actions) (cue : Cell → Bool) (delay : ℕ) (hd : 1 ≤ delay)
    (reward : Bool) (words : BankWords) : credit a cue 1 delay reward words = zero :=
  no_live_slot_no_credit a cue 1 delay hd reward words

/-- Delay zero is deliberately not called a null: the most recent event is
still eligible, although the earlier event aged through nine primitive steps. -/
theorem one_step_zero_keeps_latest (a : Actions) (cue : Cell → Bool)
    (reward : Bool) (words : BankWords) :
    credit a cue 1 0 reward words = if reward then
      train zero 1 (cue 1) (alignment a.2 (cue 1)) (words 1) else zero := by
  have h0 : (prepared a cue 1).pending 0 = none := by
    have h := first_actual_age a cue 1 0
    simpa [ticks, afterTicks] using h
  have h1 : (prepared a cue 1).pending 1 = some ⟨a.2,cue 1,1⟩ := by
    have h := second_actual_age a cue 1 0
    simpa [ticks, afterTicks] using h
  cases reward <;>
    simp [credit, ticks, finish, authorize, h0, h1, afterTicks, toJob,
      execute, executeJob, empty, prepared_memory]

theorem first_expires_at_nine (a : Actions) (cue : Cell → Bool) :
    (ticks 9 (prepared a cue 18)).pending 0 = none := by
  rw [first_actual_age]
  norm_num [afterTicks]

theorem second_still_live_at_nine (a : Actions) (cue : Cell → Bool) :
    (ticks 9 (prepared a cue 18)).pending 1 = some ⟨a.2,cue 1,9⟩ := by
  rw [second_actual_age]
  norm_num [afterTicks]
  apply Fin.ext
  rfl

def traceEncoding : Trace ≃ Bool × Bool × Fin 19 where
  toFun p := (p.action,p.trainingCue,p.remaining)
  invFun p := ⟨p.1,p.2.1,p.2.2⟩
  left_inv p := by cases p; rfl
  right_inv p := by rcases p with ⟨a,c,r⟩; rfl

def jobEncoding : Job ≃ Bool × Bool where
  toFun p := (p.action,p.trainingCue)
  invFun p := ⟨p.1,p.2⟩
  left_inv p := by cases p; rfl
  right_inv p := by cases p; rfl

/-- Information capacity of eligibility plus authorized jobs, not the compiled
representation, phases, K, or the separately charged training-word buffers. -/
theorem eligibility_job_capacity : Fintype.card (Slots × Jobs) = 148225 := by
  have ht := Fintype.card_congr traceEncoding
  have hj := Fintype.card_congr jobEncoding
  simp only [Fintype.card_prod, Fintype.card_bool, Fintype.card_fin] at ht hj
  simp [Slots, Jobs, Fintype.card_option, ht, hj, Cell]

theorem eligibility_job_bits : 148225 ≤ (2:ℕ)^18 := by norm_num

theorem finite_episode_budget (delay : ℕ) :
    2*(1+6+2)+delay+2*(2*16384*6) = 393234+delay ∧
    2*(1+6*17)+2*(2*16384*6*17) = 6684878 := by omega

theorem frozen_delay_ladder : ∀ d ∈ ([0,1,2,4,8] : List ℕ), 9+d < 18 := by decide

end
end Foundation.Rung0.RewardGatedSuccessorCredit
