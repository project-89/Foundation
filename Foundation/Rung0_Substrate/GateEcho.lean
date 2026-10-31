/-
Rung 0 (a substrate design, stated over its own representation) — THE WRITE GATE'S ECHO MUST STAY OPEN, AND THE GATE'S
LEARNING RULE IS THE SUCCESSOR RULE WHEN ONE HOME RINGS.

The write gate (DESIGN 11.146 "successor"; its physical form 11.155 "bells") keeps an expected arrival from striking the
slow bells. Its physical form reads the expectation from the fastest bells, which still ring with what just struck. If
the gate also closed the channel into those fast bells, a suppressed arrival would leave no echo, so the next arrival
could not be predicted and would strike: suppressions would alternate. This file states that, and the learning rule's
reduction to the scaffold's.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `count_le_of_no_two_adjacent`: a run of n arrivals in which no two consecutive ones are both suppressed holds at most
  (n + 1) / 2 suppressions.
* `gated_echo_count`: the gated echo's dynamics (the head unpredictable; an arrival suppressed exactly when the one
  before it was not, since only an unsuppressed arrival leaves the echo that predicts its successor) suppress exactly
  n / 2 of n arrivals, so about half of a predictable middle still strikes.
* `open_echo_count`: with the echo always open, every arrival after the head is predicted: n - 1 of n are suppressed.
* `delta_single_row`, `delta_single_other`: the gate's delta rule S <- S + r p (e - pS) with p the indicator of one
  ringing home a moves that home's row to (1 - r) S[a] + r e (the successor rule) and leaves every other row alone.

SCOPE (what is NOT shown): that the chain's successor is learned (the delta rule's convergence), the barrier that
decides which homes ring, duplicate homes (which split a prediction), and the organism's learning with the gate.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.GateEcho

open Foundation.Meta
open Finset

/-- The number of suppressed arrivals among the first `n`. -/
def suppressed (s : ℕ → Bool) (n : ℕ) : ℕ := ((range n).filter (fun k => s k = true)).card

theorem suppressed_succ (s : ℕ → Bool) (n : ℕ) :
    suppressed s (n + 1) = suppressed s n + (if s n = true then 1 else 0) := by
  unfold suppressed
  rw [Finset.card_filter, Finset.card_filter, Finset.sum_range_succ]

/-- **NO TWO ADJACENT SUPPRESSIONS: AT MOST HALF.** -/
theorem count_le_of_no_two_adjacent (s : ℕ → Bool) (h : ∀ k, s k = true → s (k + 1) = false) :
    ∀ n, suppressed s n ≤ (n + 1) / 2 := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    match n, ih with
    | 0, _ => simp [suppressed]
    | 1, _ =>
      rw [suppressed_succ]
      simp only [suppressed, range_zero, filter_empty, card_empty, zero_add]
      split_ifs <;> omega
    | m + 2, ih =>
      have hm := ih m (by omega)
      rw [suppressed_succ, suppressed_succ]
      by_cases h1 : s m = true
      · have h2 : s (m + 1) = false := h m h1
        simp only [h1, h2, if_true, Bool.false_eq_true, if_false]
        omega
      · simp only [h1, Bool.false_eq_true, if_false]
        split_ifs <;> omega

/-- **THE GATED ECHO SUPPRESSES EXACTLY HALF.** The head is unpredictable (`s 0 = false`), and an arrival is suppressed
exactly when the one before it was not (only an unsuppressed arrival leaves the echo that predicts its successor). -/
theorem gated_echo_count (s : ℕ → Bool) (h0 : s 0 = false) (hs : ∀ k, s (k + 1) = !s k) :
    ∀ n, suppressed s n = n / 2 := by
  have hval : ∀ k, s k = decide (k % 2 = 1) := by
    intro k
    induction k with
    | zero => simp [h0]
    | succ k ih =>
      rw [hs k, ih]
      rcases Nat.mod_two_eq_zero_or_one k with hk | hk
      · have : (k + 1) % 2 = 1 := by omega
        simp [hk, this]
      · have : (k + 1) % 2 = 0 := by omega
        simp [hk, this]
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    match n, ih with
    | 0, _ => simp [suppressed]
    | 1, _ =>
      rw [suppressed_succ]
      simp [suppressed, h0]
    | m + 2, ih =>
      have hm := ih m (by omega)
      rw [suppressed_succ, suppressed_succ, hm, hval m, hval (m + 1)]
      rcases Nat.mod_two_eq_zero_or_one m with hk | hk
      · have : (m + 1) % 2 = 1 := by omega
        simp [hk, this]
      · have : (m + 1) % 2 = 0 := by omega
        simp [hk, this]

/-- **THE OPEN ECHO SUPPRESSES ALL BUT THE HEAD.** -/
theorem open_echo_count (s : ℕ → Bool) (h0 : s 0 = false) (hs : ∀ k, s (k + 1) = true) :
    ∀ n, 1 ≤ n → suppressed s n = n - 1 := by
  intro n hn
  induction n with
  | zero => omega
  | succ m ih =>
    rcases Nat.eq_zero_or_pos m with h | h
    · subst h
      rw [suppressed_succ]
      simp [suppressed, h0]
    · rw [suppressed_succ, ih h]
      obtain ⟨j, rfl⟩ : ∃ j, m = j + 1 := ⟨m - 1, by omega⟩
      simp [hs j]

/-- The gate's delta rule: S <- S + r p (e - pS), over homes `ι`. -/
def deltaStep {ι : Type*} [Fintype ι] (S : ι → ι → ℝ) (r : ℝ) (p e : ι → ℝ) : ι → ι → ℝ :=
  fun i j => S i j + r * p i * (e j - ∑ k, p k * S k j)

/-- **ONE RINGING HOME: THE SUCCESSOR RULE.** With `p` the indicator of home `a`, home `a`'s row moves to
`(1 - r) S[a] + r e`. -/
theorem delta_single_row {ι : Type*} [Fintype ι] [DecidableEq ι] (S : ι → ι → ℝ) (r : ℝ) (e : ι → ℝ) (a j : ι) :
    deltaStep S r (Pi.single a 1) e a j = (1 - r) * S a j + r * e j := by
  unfold deltaStep
  have hsum : ∑ k, (Pi.single a (1 : ℝ) : ι → ℝ) k * S k j = S a j := by
    rw [Finset.sum_eq_single a]
    · simp
    · intro b _ hb
      simp [hb]
    · intro h
      exact absurd (Finset.mem_univ a) h
  rw [hsum]
  simp
  ring

/-- ... and leaves every other row alone. -/
theorem delta_single_other {ι : Type*} [Fintype ι] [DecidableEq ι] (S : ι → ι → ℝ) (r : ℝ) (e : ι → ℝ) (a i j : ι)
    (hi : i ≠ a) : deltaStep S r (Pi.single a 1) e i j = S i j := by
  unfold deltaStep
  simp [Pi.single_apply, hi]

/-! ## Bounded theorem-graph surface -/

def node_count_le_of_no_two_adjacent : NodeMeta :=
  { decl := ``count_le_of_no_two_adjacent, rung := 0, kind := .proven, root := .mathematics,
    title := "A write gate that also silences the echo it predicts from cannot suppress two arrivals in a row: at most (n+1)/2 of n",
    paper := "GateEcho.lean; DESIGN 11.155" }

def node_gated_echo_count : NodeMeta :=
  { decl := ``gated_echo_count, rung := 0, kind := .proven, root := .mathematics,
    title := "With the echo gated, suppressions alternate: exactly n/2 of n arrivals of a predictable chain are suppressed",
    paper := "GateEcho.lean; DESIGN 11.155" }

def node_open_echo_count : NodeMeta :=
  { decl := ``open_echo_count, rung := 0, kind := .proven, root := .mathematics,
    title := "With the fast bell (the echo) always open, every arrival after the unpredictable head is suppressed: n-1 of n",
    paper := "GateEcho.lean; DESIGN 11.155" }

def node_delta_single_row : NodeMeta :=
  { decl := ``delta_single_row, rung := 0, kind := .proven, root := .mathematics,
    title := "The physical gate's delta rule with one ringing home is the scaffold's successor rule: (1-r) S[a] + r e",
    paper := "GateEcho.lean; DESIGN 11.146, 11.155" }

#print axioms count_le_of_no_two_adjacent
#print axioms gated_echo_count
#print axioms open_echo_count
#print axioms delta_single_row
#print axioms delta_single_other

end Foundation.Rung0.GateEcho
