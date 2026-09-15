/- RR03-B1 finite bank/controller candidate. Architecture unassigned.
   Exact imported primitive; no sampled-margin, semantic or physical-law claim. -/
import Foundation.Rung0_Substrate.ExecutableAssociationKernel

namespace Foundation.Rung0.RR03BankController

open BoundedLocalAssociationLearning

abbrev Bank (n : ℕ) := Fin n → ℤ
abbrev Cue (n : ℕ) := Fin n → Option Bool

def Bounded {n : ℕ} (k : Bank n) : Prop := ∀ i, |k i| ≤ 32768

def localState (x : ℤ) : State := fun i => if i = 0 then x else 0

theorem local_initial (x : ℤ) (h : |x| ≤ 32768) : Initial (localState x) := by
  intro i
  by_cases hi : i = 0
  · simpa [localState, hi] using h
  · simp [localState, hi]

def oriented (positive observed : Bool) : Bool := if positive then observed else !observed

def proposal {n : ℕ} (k : Bank n) (cue : Cue n) (observed : Bool)
    (words : Fin n → TrainingWords) : Bank n := fun i =>
  match cue i with
  | none => k i
  | some positive =>
    ExecutableAssociationKernel.guardedTrain (localState (k i)) 0 false (!(oriented positive observed)) (words i) 0

theorem proposal_bounded {n : ℕ} (k : Bank n) (hk : Bounded k)
    (cue : Cue n) (observed : Bool) (words : Fin n → TrainingWords) :
    Bounded (proposal k cue observed words) := by
  intro i
  cases hc : cue i with
  | none => simpa [proposal, hc] using hk i
  | some positive =>
    simpa [proposal, hc] using
      (ExecutableAssociationKernel.initial_preserved (localState (k i)) (local_initial (k i) (hk i))
        0 false (!(oriented positive observed)) (words i) 0)

theorem zero_support_locality {n : ℕ} (k : Bank n) (cue : Cue n)
    (observed : Bool) (words : Fin n → TrainingWords) (i : Fin n)
    (h : cue i = none) : proposal k cue observed words i = k i := by
  simp [proposal, h]

theorem disjoint_active_coordinates {n : ℕ} (k : Bank n) (writer reader : Cue n)
    (observed : Bool) (words : Fin n → TrainingWords)
    (disjoint : ∀ i, reader i ≠ none → writer i = none) :
    ∀ i, reader i ≠ none → proposal k writer observed words i = k i := by
  intro i hi
  exact zero_support_locality k writer observed words i (disjoint i hi)

def oneHot {n : ℕ} (j : Fin n) : Cue n := fun i => if i = j then some true else none

theorem one_hot_positive_refinement {n : ℕ} (k : Bank n) (j : Fin n)
    (observed : Bool) (words : Fin n → TrainingWords) :
    proposal k (oneHot j) observed words =
      Function.update k j (ExecutableAssociationKernel.guardedTrain (localState (k j)) 0 false (!observed) (words j) 0) := by
  funext i
  by_cases h : i = j
  · subst i
    simp [proposal, oneHot, oriented]
  · simp [proposal, oneHot, h, Function.update_of_ne h]

def step {n : ℕ} (enabled : Bool) (k : Bank n) (cue : Cue n)
    (observed : Bool) (words : Fin n → TrainingWords) : Bank n :=
  if enabled then proposal k cue observed words else k

theorem disabled_identity {n : ℕ} (k : Bank n) (cue : Cue n)
    (observed : Bool) (words : Fin n → TrainingWords) :
    step false k cue observed words = k := rfl

theorem step_bounded {n : ℕ} (enabled : Bool) (k : Bank n) (hk : Bounded k)
    (cue : Cue n) (observed : Bool) (words : Fin n → TrainingWords) :
    Bounded (step enabled k cue observed words) := by
  cases enabled
  · exact hk
  · exact proposal_bounded k hk cue observed words

structure Input (n : ℕ) where
  cue : Cue n
  observed : Bool
  words : Fin n → TrainingWords

def run {n : ℕ} (enabled : Bool) (k : Bank n) (xs : List (Input n)) : Bank n :=
  xs.foldl (fun s x => step enabled s x.cue x.observed x.words) k

theorem run_bounded {n : ℕ} (enabled : Bool) (xs : List (Input n))
    (k : Bank n) (hk : Bounded k) : Bounded (run enabled k xs) := by
  induction xs generalizing k with
  | nil => exact hk
  | cons x xs ih =>
    exact ih (step enabled k x.cue x.observed x.words)
      (step_bounded enabled k hk x.cue x.observed x.words)

theorem disabled_run_identity {n : ℕ} (xs : List (Input n)) (k : Bank n) :
    run false k xs = k := by
  induction xs generalizing k with
  | nil => rfl
  | cons x xs ih => exact ih k

inductive Mode where
  | acquire | reacquire | revise | agree
  deriving DecidableEq

def permission (known : Bool) (prediction : Option Bool) (observed : Bool) : Mode :=
  match known, prediction with
  | false, _ => .acquire
  | true, none => .reacquire
  | true, some p => if p = observed then .agree else .revise

def rounds : Mode → ℕ
  | .acquire => 2
  | .reacquire => 8
  | .revise => 8
  | .agree => 0

theorem unseen_acquires (prediction : Option Bool) (observed : Bool) :
    permission false prediction observed = .acquire := by
  cases prediction <;> rfl

theorem abstention_reacquires (observed : Bool) :
    permission true none observed = .reacquire := rfl

theorem agreement_holds (observed : Bool) :
    permission true (some observed) observed = .agree := by
  simp [permission]

theorem disagreement_revises (predicted observed : Bool) (h : predicted ≠ observed) :
    permission true (some predicted) observed = .revise := by
  simp [permission, h]

theorem proposal_round_bound (mode : Mode) : rounds mode ≤ 8 := by
  cases mode <;> decide

theorem agreement_zero_proposals (observed : Bool) :
    rounds (permission true (some observed) observed) = 0 := by
  rw [agreement_holds]
  rfl

theorem identical_cue_opposite_label_obstruction {n : ℕ}
    (output : Bank n → Cue n → Option Bool) (k : Bank n) (left right : Cue n)
    (same : left = right) :
    ¬ (output k left = some true ∧ output k right = some false) := by
  subst right
  intro h
  have impossible : (some true : Option Bool) = some false := h.1.symm.trans h.2
  cases impossible

#print axioms local_initial
#print axioms proposal_bounded
#print axioms zero_support_locality
#print axioms disjoint_active_coordinates
#print axioms one_hot_positive_refinement
#print axioms disabled_identity
#print axioms step_bounded
#print axioms run_bounded
#print axioms disabled_run_identity
#print axioms unseen_acquires
#print axioms abstention_reacquires
#print axioms agreement_holds
#print axioms disagreement_revises
#print axioms proposal_round_bound
#print axioms agreement_zero_proposals
#print axioms identical_cue_opposite_label_obstruction

end Foundation.Rung0.RR03BankController
