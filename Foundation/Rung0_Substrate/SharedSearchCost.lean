/-
Rung 0 (a substrate design, stated over its own representation) — WHAT SHARING BUYS: WITH A SHARED CLASS STATE, A
CUE'S SIBLING SEARCH COSTS AT MOST (ANSWERS − 1) WRONG TRIES PER CLASS, WHATEVER THE NUMBER OF CONTEXTS; WITHOUT IT, PER
CONTEXT. T CUES THEN COST (ANSWERS − 1)(K + (T − 1) n) INSTEAD OF (ANSWERS − 1) K T.

DESIGN 11.122 (d350, the readiness echo). The ideal sibling search (SiblingSearch.lean) marks, at every wrong try, the
memory that answered as foreign where it failed, and never tries it there again. Where the marks are kept is the whole
question:
* without a shared state, a mark is about one CONTEXT (the row reads context identity: SharedContextSpan), so each of
  the K contexts must be searched on its own;
* with a shared class state (a chord every row reads: d349's oracle, d350's echo of other cues' ready memories), a mark
  made in one context of a class reads in every context of that class (chord_share_transfer), so the search runs per
  CLASS.
The model below is the search over UNITS (contexts, or classes) with per-unit marks; a visit names its unit and the
unit's right answer.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `markCount_visit`: a visit adds exactly its wrong tries to the marks (each wrong try is a new mark).
* `marks_subset`: marks only ever hold wrong answers for their unit.
* `search_total_le`: from no marks, any sequence of visits, of any length, makes at most |units| × (|answers| − 1)
  wrong tries in all.
* `shared_cost`: T cues on K contexts in n classes, the first cue searching per context and every later cue per class:
  at most (|answers| − 1)(K + (T − 1) n) wrong tries in all, against (|answers| − 1) K T when every cue searches per
  context.

SCOPE: the ideal search (a mark is never undone; the shared chord is perfect, as d349's oracle); the organism's rows,
gains, race and noise are not modelled. With 4 answers: 3 per class instead of 3 per context, the Lean form of
"contexts + cues instead of contexts x cues".
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.SharedSearchCost

open Foundation.Meta

variable {U A : Type*} [DecidableEq U] [DecidableEq A]

/-- The ideal search's state for one cue: its memories (their answers) and, per unit, the answers marked foreign. -/
structure St (U A : Type*) where
  mems : Finset A
  marks : U → Finset A

/-- The memories tried and failed in a visit to unit `u` (right answer `ans u`): those with another answer that are
not yet marked foreign for `u`. -/
def tried (ans : U → A) (s : St U A) (u : U) : Finset A :=
  (s.mems.filter (fun b => b ≠ ans u)).filter (fun b => b ∉ s.marks u)

/-- One visit to unit `u`: the tried memories are marked foreign for `u`; a memory with the right answer is found or
born. -/
def visit (ans : U → A) (s : St U A) (u : U) : St U A :=
  { mems := insert (ans u) s.mems,
    marks := Function.update s.marks u (s.marks u ∪ tried ans s u) }

/-- The wrong tries of a sequence of visits. -/
def total (ans : U → A) : St U A → List U → ℕ
  | _, [] => 0
  | s, u :: us => (tried ans s u).card + total ans (visit ans s u) us

/-- The state after a sequence of visits. -/
def run (ans : U → A) : St U A → List U → St U A
  | s, [] => s
  | s, u :: us => run ans (visit ans s u) us

/-- All marks. -/
def markCount [Fintype U] (s : St U A) : ℕ := ∑ u, (s.marks u).card

omit [DecidableEq U] in
theorem tried_disjoint (ans : U → A) (s : St U A) (u : U) : Disjoint (s.marks u) (tried ans s u) := by
  rw [Finset.disjoint_left]
  intro b hb hbt
  simp only [tried, Finset.mem_filter] at hbt
  exact hbt.2 hb

/-- **A VISIT ADDS EXACTLY ITS WRONG TRIES TO THE MARKS.** -/
theorem markCount_visit [Fintype U] (ans : U → A) (s : St U A) (u : U) :
    markCount (visit ans s u) = markCount s + (tried ans s u).card := by
  classical
  unfold markCount visit
  simp only
  rw [← Finset.add_sum_erase _ _ (Finset.mem_univ u), ← Finset.add_sum_erase _ _ (Finset.mem_univ u)]
  have hrest : ∑ x ∈ Finset.univ.erase u, (Function.update s.marks u (s.marks u ∪ tried ans s u) x).card
      = ∑ x ∈ Finset.univ.erase u, (s.marks x).card := by
    refine Finset.sum_congr rfl fun x hx => ?_
    rw [Function.update_of_ne (Finset.ne_of_mem_erase hx)]
  rw [hrest, Function.update_self, Finset.card_union_of_disjoint (tried_disjoint ans s u)]
  ring

/-- Wrong tries plus the marks before = the marks after. -/
theorem total_add_markCount [Fintype U] (ans : U → A) :
    ∀ (us : List U) (s : St U A), total ans s us + markCount s = markCount (run ans s us) := by
  intro us
  induction us with
  | nil => intro s; simp [total, run]
  | cons u us ih =>
      intro s
      have h := ih (visit ans s u)
      rw [markCount_visit] at h
      simp only [total, run]
      omega

/-- **MARKS ONLY HOLD WRONG ANSWERS.** If every unit's marks avoid its right answer, so do they after any visits. -/
theorem marks_subset (ans : U → A) :
    ∀ (us : List U) (s : St U A), (∀ v, ans v ∉ s.marks v) → ∀ v, ans v ∉ (run ans s us).marks v := by
  intro us
  induction us with
  | nil => intro s hs v; simpa [run] using hs v
  | cons u us ih =>
      intro s hs
      apply ih
      intro v
      by_cases hv : v = u
      · subst hv
        simp only [visit, Function.update_self, Finset.mem_union, not_or]
        refine ⟨hs v, ?_⟩
        simp [tried]
      · simp only [visit, Function.update_of_ne hv]
        exact hs v

/-- **THE SEARCH'S TOTAL COST.** From no marks, any sequence of visits makes at most |units| × (|answers| − 1) wrong
tries in all, whatever its length. -/
theorem search_total_le [Fintype U] [Fintype A] (ans : U → A) (us : List U) (s : St U A)
    (h0 : ∀ v, s.marks v = ∅) :
    total ans s us ≤ Fintype.card U * (Fintype.card A - 1) := by
  classical
  have hm0 : markCount s = 0 := by simp [markCount, h0]
  have key := total_add_markCount ans us s
  rw [hm0, add_zero] at key
  rw [key]
  have hsub : ∀ v, ans v ∉ (run ans s us).marks v := marks_subset ans us s (fun v => by simp [h0 v])
  unfold markCount
  calc ∑ u, ((run ans s us).marks u).card ≤ ∑ _u : U, (Fintype.card A - 1) := by
        refine Finset.sum_le_sum fun u _ => ?_
        have hle : (run ans s us).marks u ⊆ Finset.univ.erase (ans u) := by
          intro b hb
          refine Finset.mem_erase.mpr ⟨?_, Finset.mem_univ b⟩
          rintro rfl
          exact hsub u hb
        calc ((run ans s us).marks u).card ≤ (Finset.univ.erase (ans u)).card := Finset.card_le_card hle
          _ = Fintype.card A - 1 := by rw [Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ]
    _ = Fintype.card U * (Fintype.card A - 1) := by rw [Finset.sum_const, Finset.card_univ, smul_eq_mul]

/-- **WHAT SHARING BUYS (the arithmetic of the two regimes).** With per-cue costs bounded per unit, T cues on K
contexts in n classes, the first cue searching per context and the T − 1 others per class, cost at most
(a − 1)(K + (T − 1) n); if every cue searches per context, the bound is (a − 1) K T. -/
theorem shared_cost (a K n T : ℕ) (_hT : 1 ≤ T) (first : ℕ) (rest : Fin (T - 1) → ℕ)
    (hfirst : first ≤ K * (a - 1)) (hrest : ∀ i, rest i ≤ n * (a - 1)) :
    first + ∑ i, rest i ≤ (a - 1) * (K + (T - 1) * n) := by
  have hsum : ∑ i, rest i ≤ (T - 1) * (n * (a - 1)) := by
    calc ∑ i, rest i ≤ ∑ _i : Fin (T - 1), n * (a - 1) := Finset.sum_le_sum fun i _ => hrest i
      _ = (T - 1) * (n * (a - 1)) := by rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul]
  calc first + ∑ i, rest i ≤ K * (a - 1) + (T - 1) * (n * (a - 1)) := Nat.add_le_add hfirst hsum
    _ = (a - 1) * (K + (T - 1) * n) := by ring

/-- **THE ORGANISM'S NUMBERS** (4 answers, 4 classes, K = 32 contexts): a cue searching per class makes at most 12
wrong tries in a life of any length; a cue searching per context, at most 96. -/
theorem organism_shared_cost (us : List (Fin 4)) (ans : Fin 4 → Fin 4) (s : St (Fin 4) (Fin 4))
    (h0 : ∀ v, s.marks v = ∅) : total ans s us ≤ 12 := by
  simpa using search_total_le ans us s h0

theorem organism_unshared_cost (us : List (Fin 32)) (ans : Fin 32 → Fin 4) (s : St (Fin 32) (Fin 4))
    (h0 : ∀ v, s.marks v = ∅) : total ans s us ≤ 96 := by
  simpa using search_total_le ans us s h0

/-! ## Bounded theorem-graph surface -/

def node_markCount_visit : NodeMeta :=
  { decl := ``markCount_visit, rung := 0, kind := .proven, root := .mathematics,
    title := "In the ideal search every wrong try is a new foreign mark",
    paper := "SharedSearchCost.lean" }

def node_search_total_le : NodeMeta :=
  { decl := ``search_total_le, rung := 0, kind := .proven, root := .mathematics,
    title := "The ideal search makes at most units x (answers - 1) wrong tries, whatever the number of visits",
    paper := "SharedSearchCost.lean" }

def node_shared_cost : NodeMeta :=
  { decl := ``shared_cost, rung := 0, kind := .proven, root := .mathematics,
    title := "With a shared class state T cues cost (a - 1)(K + (T - 1) n) wrong tries, not (a - 1) K T",
    paper := "SharedSearchCost.lean" }

end Foundation.Rung0.SharedSearchCost
