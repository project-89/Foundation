/-
Phase51: deterministic finite-range replay infrastructure. Probability-one
barrier existence and the all-time construction are separate obligations.
-/
import Foundation.Rung0_Substrate.CountableMarkedLocalClocks

namespace Foundation.Rung0
namespace FiniteRangeLineGraphicalProcess

open MeasureTheory ProbabilityTheory Filter Set
open scoped BigOperators ENNReal Topology

noncomputable section

abbrev Configuration (Alphabet : Type*) := ℕ → Alphabet

def InFootprint (center coordinate : ℕ) : Prop :=
  coordinate ≤ center + 1 ∧ center ≤ coordinate + 1

/-- Structural read/write constraints only. No success, finite influence,
existence, convergence or path-law conclusion is part of this interface. -/
structure RadiusOneRule (Alphabet Mark : Type*) where
  update : ℕ → Mark → Configuration Alphabet → Configuration Alphabet
  unchanged : ∀ center mark state coordinate,
    ¬ InFootprint center coordinate → update center mark state coordinate = state coordinate
  local : ∀ center mark state other,
    (∀ coordinate, InFootprint center coordinate → state coordinate = other coordinate) →
    ∀ coordinate, InFootprint center coordinate →
      update center mark state coordinate = update center mark other coordinate

variable {Alphabet Mark : Type*}

def PrefixAgree (boundary : ℕ) (state other : Configuration Alphabet) : Prop :=
  ∀ coordinate, coordinate ≤ boundary → state coordinate = other coordinate

def replay (rule : RadiusOneRule Alphabet Mark) (state : Configuration Alphabet)
    (events : List (ℕ × Mark)) : Configuration Alphabet :=
  events.foldl (fun current event => rule.update event.1 event.2 current) state

theorem update_prefix_local (rule : RadiusOneRule Alphabet Mark)
    {boundary center : ℕ} (hcenter : center < boundary) (mark : Mark)
    {state other : Configuration Alphabet} (hagree : PrefixAgree boundary state other) :
    PrefixAgree boundary (rule.update center mark state) (rule.update center mark other) := by
  intro coordinate hc
  by_cases hfoot : InFootprint center coordinate
  · apply rule.local center mark state other
    · intro j hj
      exact hagree j (by rcases hj with ⟨hj, _⟩; omega)
    · exact hfoot
  · rw [rule.unchanged center mark state coordinate hfoot,
      rule.unchanged center mark other coordinate hfoot]
    exact hagree coordinate hc

theorem update_right_inert (rule : RadiusOneRule Alphabet Mark)
    {boundary center : ℕ} (hcenter : boundary + 1 < center) (mark : Mark)
    (state : Configuration Alphabet) :
    PrefixAgree boundary (rule.update center mark state) state := by
  intro coordinate hc
  apply rule.unchanged
  unfold InFootprint
  omega

/-- An actual radius-one footprint crossing a cut requires one of the two
centers excluded by the barrier. One inactive center would not suffice. -/
theorem footprint_crossing_requires_barrier_center
    (boundary center left right : ℕ) (hleft : left ≤ boundary) (hright : boundary < right)
    (hl : InFootprint center left) (hr : InFootprint center right) :
    center = boundary ∨ center = boundary + 1 := by
  rcases hl with ⟨_, hl⟩
  rcases hr with ⟨hr, _⟩
  omega

theorem replay_prefix_filter (rule : RadiusOneRule Alphabet Mark)
    (boundary : ℕ) (events : List (ℕ × Mark))
    (hinactive : ∀ event ∈ events, event.1 ≠ boundary ∧ event.1 ≠ boundary + 1)
    {state other : Configuration Alphabet} (hagree : PrefixAgree boundary state other) :
    PrefixAgree boundary (replay rule state events)
      (replay rule other (events.filter (fun event => event.1 < boundary))) := by
  induction events generalizing state other with
  | nil => exact hagree
  | cons event tail ih =>
    have he := hinactive event (by simp)
    have ht : ∀ e ∈ tail, e.1 ≠ boundary ∧ e.1 ≠ boundary + 1 :=
      fun e h => hinactive e (by simp [h])
    by_cases hleft : event.1 < boundary
    · simp only [replay, List.foldl_cons, List.filter_cons, hleft, decide_true, Bool.true_eq,
        if_true]
      exact ih ht (update_prefix_local rule hleft event.2 hagree)
    · have hright : boundary + 1 < event.1 := by omega
      have hnew : PrefixAgree boundary (rule.update event.1 event.2 state) other := by
        intro coordinate hc
        exact (update_right_inert rule hright event.2 state coordinate hc).trans
          (hagree coordinate hc)
      simp only [replay, List.foldl_cons, List.filter_cons, hleft, decide_false, Bool.false_eq,
        if_false]
      exact ih ht hnew

/-- Replay consistency is an equality of the actual local updates, not an
assumed graph-separation or convergence property. -/
theorem finiteReplay_barrier_consistent (rule : RadiusOneRule Alphabet Mark)
    (boundary : ℕ) (events : List (ℕ × Mark))
    (hinactive : ∀ event ∈ events, event.1 ≠ boundary ∧ event.1 ≠ boundary + 1)
    (state : Configuration Alphabet) :
    PrefixAgree boundary (replay rule state events)
      (replay rule state (events.filter (fun event => event.1 < boundary))) ∧
    (∀ center left right, left ≤ boundary → boundary < right →
      InFootprint center left → InFootprint center right →
      center = boundary ∨ center = boundary + 1) :=
  ⟨replay_prefix_filter rule boundary events hinactive (fun _ _ => rfl),
    footprint_crossing_requires_barrier_center boundary⟩

end
end FiniteRangeLineGraphicalProcess
end Foundation.Rung0
