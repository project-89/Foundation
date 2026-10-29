/-
Rung 0 (a substrate design, stated over its own representation) — THE SIBLING SEARCH'S FOLD BOUND: IF A SURE MEMORY'S
FAILURE IN A CONTEXT IT HAS NOT PROVEN HANDS THE CONTEXT TO A SIBLING, AND A NEWBORN IS BORN ONLY WHEN EVERY SIBLING
HAS FAILED THERE, A CUE KEEPS AT MOST ONE MEMORY PER ANSWER, WHATEVER THE NUMBER OF CONTEXTS, AND EACH CONTEXT COSTS AT
MOST ONE FAILURE PER WRONG ANSWER.

DESIGN 11.118 (d346). The K-context world: each context wants one of a few answers for a target cue (4 classes). FG
keeps about one memory per (context, cue) pair (11.114), K per cue; HomeDilution.lean showed why it cannot fold (a
memory spread over 7 or more contexts calls every failure home and revises). The sibling search (organism.py,
gain_split "sibling") changes what a failure means for a memory sure of its answer: where its row has not proven the
context, the failure marks the context foreign for it (its gain there falls to the floor) and leaves its answer alone;
the race then runs without it, so another sibling answers, or, if none lights, a spare is born into the context.

The IDEAL search, stated here: sure memories keep their answers; a sibling is marked foreign in a context only when its
answer is wrong there; the marked sibling no longer answers there; a newborn learns the context's answer. Then each
visit to a context either finds the memory with the context's answer or, if there is none, adds one with that answer.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `visit_nodup`, `visits_nodup`: the memories' answers stay pairwise different through any sequence of visits.
* `fold_bound`: a cue keeps at most (number of answers) memories, for any number of contexts and any order of visits.
* `search_cost`: in one context, the siblings tried and marked before the right one answers are at most
  (number of answers) - 1.
* `organism_bounds`: with 4 answers (the K-context world's classes): at most 4 memories per target cue (FG: K, 32 at
  K = 32), and at most 3 sibling-search failures per (context, cue) pair, so at most 3 K per cue in a run of any length.

SCOPE: the ideal only. The organism falls short of it where its assumptions fail: a memory unsure of its answer (below
sure_line) revises instead of searching, so memories born while answers were still being learned can duplicate an
answer; a sibling marked foreign stays marked even if its answer later changes; the race picks among unmarked siblings
by key and noise, not in a fixed order. The measured memories per target and sibling-search failures are compared with
these bounds (DESIGN 11.118).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.SiblingSearch

open Foundation.Meta

variable {α : Type*} [DecidableEq α]

/-- One visit of the ideal sibling search to a context that wants answer `a`, the cue's memories having answers `L`:
the memory with answer `a` is found if there is one; otherwise a newborn learns `a`. -/
def visit (L : List α) (a : α) : List α := if a ∈ L then L else a :: L

theorem visit_nodup {L : List α} (h : L.Nodup) (a : α) : (visit L a).Nodup := by
  unfold visit
  split_ifs with ha
  · exact h
  · exact List.nodup_cons.mpr ⟨ha, h⟩

/-- Any sequence of visits keeps the answers pairwise different. -/
theorem visits_nodup (as : List α) {L : List α} (h : L.Nodup) : (as.foldl visit L).Nodup := by
  induction as generalizing L with
  | nil => exact h
  | cons a as ih => exact ih (visit_nodup h a)

/-- **THE FOLD BOUND.** From no memories, any sequence of visits leaves at most as many memories as there are
answers. -/
theorem fold_bound [Fintype α] (as : List α) : (as.foldl visit []).length ≤ Fintype.card α :=
  (visits_nodup as List.nodup_nil).length_le_card

/-- **THE SEARCH'S COST IN ONE CONTEXT.** With pairwise different answers, the siblings with an answer other than the
context's `a` (the ones tried and marked before the right one answers) are at most (number of answers) - 1. -/
theorem search_cost [Fintype α] {L : List α} (h : L.Nodup) (a : α) :
    (L.filter (fun b => b ≠ a)).length ≤ Fintype.card α - 1 := by
  have hnd : (L.filter (fun b => b ≠ a)).Nodup := h.filter _
  have hsub : (L.filter (fun b => b ≠ a)).toFinset ⊆ Finset.univ.erase a := by
    intro b hb
    rw [List.mem_toFinset, List.mem_filter] at hb
    exact Finset.mem_erase.mpr ⟨of_decide_eq_true hb.2, Finset.mem_univ b⟩
  calc (L.filter (fun b => b ≠ a)).length = (L.filter (fun b => b ≠ a)).toFinset.card :=
        (List.toFinset_card_of_nodup hnd).symm
    _ ≤ (Finset.univ.erase a).card := Finset.card_le_card hsub
    _ = Fintype.card α - 1 := by rw [Finset.card_erase_of_mem (Finset.mem_univ a), Finset.card_univ]

/-- **THE ORGANISM'S NUMBERS.** With the K-context world's 4 answers: at most 4 memories per target cue in any run,
and at most 3 siblings tried and marked per (context, cue) pair, so at most 3 K sibling-search failures per cue. -/
theorem organism_bounds (as : List (Fin 4)) (L : List (Fin 4)) (h : L.Nodup) (a : Fin 4) (K : ℕ) :
    (as.foldl visit []).length ≤ 4 ∧ (L.filter (fun b => b ≠ a)).length ≤ 3 ∧
      K * (L.filter (fun b => b ≠ a)).length ≤ 3 * K := by
  refine ⟨?_, ?_, ?_⟩
  · simpa using fold_bound as
  · simpa using search_cost h a
  · have := search_cost h a
    simp only [Fintype.card_fin] at this
    nlinarith

/-! ## Bounded theorem-graph surface -/

def node_fold_bound : NodeMeta :=
  { decl := ``fold_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "The ideal sibling search keeps at most one memory per answer for a cue, whatever the number of contexts",
    paper := "SiblingSearch.lean" }

def node_search_cost : NodeMeta :=
  { decl := ``search_cost, rung := 0, kind := .proven, root := .mathematics,
    title := "In one context the ideal sibling search marks at most (answers - 1) siblings before the right one answers",
    paper := "SiblingSearch.lean" }

def node_organism_bounds : NodeMeta :=
  { decl := ``organism_bounds, rung := 0, kind := .proven, root := .mathematics,
    title := "With 4 answers: at most 4 memories per target cue and 3 sibling-search failures per context and cue",
    paper := "SiblingSearch.lean" }

end Foundation.Rung0.SiblingSearch
