/-
Rung 0 (a substrate design, stated over its own representation) — THE FAMILY-SIZE LAW: MARKS THAT STAY INSIDE THE
ANSWER CLASS KEEP THE SIBLING SEARCH'S FOLD BOUND EXACTLY; ONE MARK THAT CROSSES INTO A CONTEXT WANTING ANOTHER ANSWER
MAKES THE FAMILY UNBOUNDED; MARKS THAT SPREAD EVERYWHERE BUY ONE HOME PER ANSWER SWITCH; EVERY EXTRA HOME IS PAID FOR BY
A HARMFUL MARK; THE BIAS LINE CONFINES THE SPREAD EXACTLY WHEN NO TWO CONTEXTS WANTING DIFFERENT ANSWERS OVERLAP BY
θ/(η (1 − c)) ON THEIR CENTERED PARTS (3/4 AS BUILT).

DESIGN 11.206. WHY. The organism's accuracy 64 presentations back is limited by its readout. DESIGN 11.202 found the
families too big: 8.5-13.5 homes (memories) per target where SiblingSearch's `fold_bound` allows 4, one per answer.
MarkingSpread explains why one failure marks every context (the onset readings of different contexts overlap 0.57-0.89,
far above the threshold θ/η = 0.3 of `marks_iff`), and SiblingSearch proves the ideal search (a memory is marked only
where it is wrong). No theorem connected spread marks to family size. This file states the family-size law with
spreading marks: what the spread does to a family exactly, and when the fold bound survives. It is tested tonight:
DESIGN 11.203 (a) runs the bias line (ProtectedShare Part D) with the line BL3, homes per target at most 7.

THE MODEL (one target cue's family; the worst case for the race). Contexts `C` and answers `α` (finite, decidable
equality); `want c` is the answer context `c` wants. A memory (`Mem`) has an answer `ans` and the finite set `marked`
of contexts where it is marked foreign. A family is a list of memories, newest first. A spread map `sp : C → Finset C`
gives the contexts a failure at `c` marks besides `c` itself (MarkingSpread's `marks_iff`: those whose readings overlap
`c`'s by at least the threshold). A visit to `c` (`visit sp want L c`) runs the race among the memories unmarked at `c`:
every one of them whose answer is wrong is tried, fails, and is marked at `c` and at every context of `sp c` (`markAt`);
if one with the wanted answer is unmarked at `c` it answers and is left as it was; otherwise a newborn `⟨want c, ∅⟩`
joins at the front. `run sp want cs` visits the contexts `cs` in order, from no memories. A HARMFUL mark is a memory
marked at a context that wants its answer (`harm` counts a memory's harmful marks); a mark at a context wanting another
answer is harmless (the memory is wrong there too). The marks are `Finset C`, as specified.

WHAT IS PROVEN (kernel-checked; Mathlib, SiblingSearch, MarkingSpread, ProtectedShare; no new axiom, no sorry):
Part A — confined spread is the ideal search.
* `confined_never_harmful` (THE KEY INVARIANT): if every spread stays inside the answer class
  (`c' ∈ sp c → want c' = want c`), no memory is ever marked at a context that wants its answer; so wherever a memory
  with the wanted answer exists it is unmarked there and answers.
* `confined_answers` (THE BRIDGE TO THE IDEAL): then the answers of `run sp want cs` are exactly SiblingSearch's
  `(cs.map want).foldl SiblingSearch.visit []`, in order; `ideal_answers`: the ideal search is the case `sp c = ∅`.
* `confined_fold`: hence at most `Fintype.card α` memories, for any visit order and any number of contexts
  (SiblingSearch's `fold_bound`).
Part B — spread across the answer classes: the family grows.
* `full_spread_shape`, `full_spread_count` (ONE HOME PER SWITCH): if every failure marks every context
  (`sp c = univ`), then after a nonempty visit list exactly one memory is unmarked anywhere, it holds the last wanted
  answer, every other memory is marked everywhere, and there are exactly `1 + switches (cs.map want)` memories
  (`switches`: the number of consecutive pairs that differ).
* `mutual_spread_alternating` (THE FAMILY GROWS WITHOUT BOUND): two contexts wanting different answers whose failures
  mark each other (`c₂ ∈ sp c₁`, `c₁ ∈ sp c₂`), visited alternately `k` times (`alt`), leave exactly `k` memories;
  `full_spread_alternating`: the same under full spread.
* `cross_spread_grows` (ONE CROSSING IS ENOUGH): if a failure at `c` marks one context `c'` that wants another answer,
  the `k` pairs of visits `c, c', c, c', …` leave at least `k` memories.
* `bounded_iff_confined` (THE DICHOTOMY): the family is bounded over all visit lists iff the spread is confined to the
  answer classes, and then the bound is `Fintype.card α` (`confined_fold`). There is no middle ground.
Part C — every extra home is paid for by a harmful mark.
* `older_harmed`: of two memories of a run with the same answer, the older carries a harmful mark (it was marked, before
  the younger's birth, at the context the younger was born in, which wants their answer).
* `extra_le_harmful` (THE ACCOUNTING): in any run, for any spread, (number of memories) − (number of distinct answers)
  ≤ (number of harmful (memory, context) marks at the end); the marks are permanent here, so these are every harmful
  mark ever made.
* `extra_imp_harmful`: if two memories share an answer, some memory carries a harmful mark. `no_harm_fold`: if no
  memory carries one, the answers are pairwise different and there are at most `Fintype.card α` memories, whatever the
  spread.
Part D — the geometry: when the bias line confines the spread (ProtectedShare's `biasReading`, `bias_context_step`; a
mark is judged on the context part: the row's match on `√(1 − c) z'` at most `−θ`).
* `line_marks_iff`: from an empty row, a failure write on the bias reading `√(1 − c) z + √c e` marks `z'` on the context
  part iff `θ ≤ η (1 − c) ⟪z, z'⟫` (MarkingSpread's `marks_iff`: `θ ≤ η ⟪a, b⟫` on the raw readings).
* `line_marks_general`: from a row with match `m` on the failing bias reading and context-part match `p` on `z'`, the
  mark appears iff `p − η (1 + m)(1 − c) ⟪z, z'⟫ ≤ −θ`. `line_no_mark`: none appears when `⟪z, z'⟫ ≤ 0` and `p > −θ`,
  given `η ≥ 0` and `m ≥ −1` (ProtectedShare's `bias_separates` (i)). `line_threshold_general`: for `η > 0`, `m > −1`,
  `c < 1` the mark appears iff the centered overlap is at least `(p + θ)/(η (1 + m)(1 − c))`.
* `organism_line_threshold`: as built (`η = 1/2`, `θ = 3/20`, `c = 3/5`), from an empty row the line's mark spreads only
  to centered overlaps of at least `3/4`; without the line, `3/10` on raw overlaps (MarkingSpread's `organism_marks`).
  `organism_lifted_threshold`: from a row lifted to `m = 9/20` with `p = 0` the threshold is `15/29` (about 0.517,
  DESIGN 11.206's 0.52), and it is at least `15/29` from every row with `−1 ≤ m ≤ 9/20` and `p ≥ 0`.
* `line_confines` (THE COMPOSITION): for centered parts `z : C → E` and the line's power `c₀`, the spread map from an
  empty row (`lineSpread`) is `sp c = {c' | c' ≠ c ∧ θ ≤ η (1 − c₀) ⟪z c, z c'⟫}`; if every pair of contexts wanting
  different answers has centered overlap below `θ/(η (1 − c₀))`, the spread is confined, so the fold bound holds.
  `line_bounded_iff`: and only then: one pair of contexts wanting different answers at or above the threshold makes the
  family unbounded. `organism_line_fold`: as built, with 4 answers and every cross-answer centered overlap below `3/4`,
  at most 4 memories per target cue in any run.
Tools: `markAt_ans`, `markAt_of_mem`, `markAt_of_ans`, `map_ans_markAt`, `map_markAt_of_marked`, `mem_visit`,
`visit_nil`, `run_cons`, `length_visit_ge`, `noHarm_visit`, `noHarm_foldl`, `visit_ans_of_noHarm`, `foldl_ans_confined`,
`switches_singleton`, `switches_cons_cons`, `full_step`, `full_foldl`, `getLastD_map_eq`, `alt_step`, `alt_foldl`,
`cross_pair`, `cross_foldl`, `harm_pos_iff`, `harm_markAt_ge`, `paid_visit`, `paid_foldl`, `length_le_of_paid_rev`,
`mem_lineSpread`.

PLAIN READING. In the worst-case race with permanent marks there is no middle ground: a family stays at one home per
answer iff no failure's mark ever lands in a context that wants another answer (Part A, `bounded_iff_confined`); one
such crossing, repeated, grows the family without bound (Part B); and every home beyond one per answer is paid for by a
harmful mark (Part C), which traces can count. The bias line raises the crossing threshold for a first failure from
3/10 on raw overlaps to 3/4 on centered ones (Part D). A sure memory's failure spreads further: from a row lifted to
`m = 9/20` the threshold falls to 15/29, and a context already pushed toward the bar (`p < 0`) is marked from lower
overlaps still. So the line keeps the marks local exactly as far as the centered cross-answer overlaps stay under the
threshold of the rows that actually fail.

SCOPE. Worst-case race: every unmarked wrong sibling is tried before the right one (the organism's race picks by key
and noise, so it marks fewer). Permanent marks: the organism's marks fade (organism.py's `sibling_recency`, DESIGN
11.119), and a context-part match can rise back above `−θ` (a failure write raises it wherever the centered overlap is
negative, `bias_context_step`), which the model never undoes. One spread map per context: every failure at `c` marks
the same contexts, whichever memory fails and however its row has learned. Part D's geometry is one write from an empty
row; the general step is `line_marks_general` (its threshold falls with the row's lift `m` and with a negative
context-part match `p`). No unsure revisions: SiblingSearch's scope notes that memories born while answers are still
being learned can duplicate an answer, which is not a spread mark. On traces the two kinds separate at birth: a
duplicate born at a context where every memory with its answer was marked is the model's kind, paid for by those
harmful marks (Part C); one born while a memory with its answer was unmarked there is not. No slot budget. DESIGN 11.206
compares the measured families with these laws.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.SiblingSearch
import Foundation.Rung0_Substrate.MarkingSpread
import Foundation.Rung0_Substrate.ProtectedShare

namespace Foundation.Rung0.FamilySpread

open Foundation.Meta

/-! ## The model -/

/-- A memory of one target cue's family: its answer, and the contexts where it is marked foreign (it sits out their
races). -/
structure Mem (C α : Type*) where
  /-- The memory's answer. -/
  ans : α
  /-- The contexts where the memory is marked foreign. -/
  marked : Finset C

variable {C α : Type*} [DecidableEq C] [DecidableEq α]

section Race

variable (sp : C → Finset C) (want : C → α)

/-- One memory in the worst-case race at `c`: unmarked at `c` with a wrong answer, it is tried, fails, and is marked at
`c` and at every context of `sp c`; otherwise it is left as it was. -/
def markAt (c : C) (m : Mem C α) : Mem C α :=
  if c ∉ m.marked ∧ m.ans ≠ want c then ⟨m.ans, m.marked ∪ insert c (sp c)⟩ else m

/-- **ONE VISIT** to context `c`, worst case for the race: every memory unmarked at `c` with a wrong answer is tried,
fails and is marked (`markAt`); if a memory with the wanted answer is unmarked at `c` it answers; otherwise a newborn
with the wanted answer and no marks joins at the front. -/
def visit (L : List (Mem C α)) (c : C) : List (Mem C α) :=
  if ∃ m ∈ L, c ∉ m.marked ∧ m.ans = want c then L.map (markAt sp want c)
  else ⟨want c, ∅⟩ :: L.map (markAt sp want c)

/-- The family left by visiting the contexts `cs` in order, from no memories. -/
def run (cs : List C) : List (Mem C α) := cs.foldl (visit sp want) []

@[simp] theorem markAt_ans (c : C) (m : Mem C α) : (markAt sp want c m).ans = m.ans := by
  unfold markAt
  split_ifs <;> rfl

theorem markAt_of_mem {c : C} {m : Mem C α} (h : c ∈ m.marked) : markAt sp want c m = m := by
  simp [markAt, h]

theorem markAt_of_ans {c : C} {m : Mem C α} (h : m.ans = want c) : markAt sp want c m = m := by
  simp [markAt, h]

theorem map_ans_markAt (c : C) (L : List (Mem C α)) :
    (L.map (markAt sp want c)).map Mem.ans = L.map Mem.ans := by
  induction L with
  | nil => rfl
  | cons m L ih => simp [ih]

theorem map_markAt_of_marked {c : C} {L : List (Mem C α)} (h : ∀ m ∈ L, c ∈ m.marked) :
    L.map (markAt sp want c) = L := by
  induction L with
  | nil => rfl
  | cons m L ih =>
    rw [List.map_cons, markAt_of_mem sp want (h m (by simp)), ih (fun m' hm' => h m' (by simp [hm']))]

theorem mem_visit {L : List (Mem C α)} {c : C} {m : Mem C α} (hm : m ∈ visit sp want L c) :
    m = ⟨want c, ∅⟩ ∨ ∃ m₀ ∈ L, markAt sp want c m₀ = m := by
  unfold visit at hm
  split_ifs at hm
  · exact Or.inr (List.mem_map.1 hm)
  · rcases List.mem_cons.1 hm with h | h
    · exact Or.inl h
    · exact Or.inr (List.mem_map.1 h)

theorem visit_nil (c : C) : visit sp want [] c = [⟨want c, ∅⟩] := by
  simp [visit]

theorem run_cons (c : C) (cs : List C) : run sp want (c :: cs) = cs.foldl (visit sp want) [⟨want c, ∅⟩] := by
  rw [run, List.foldl_cons, visit_nil]

theorem length_visit_ge (L : List (Mem C α)) (c : C) : L.length ≤ (visit sp want L c).length := by
  unfold visit
  split_ifs <;> simp

/-! ## Part A — confined spread is the ideal search -/

/-- No memory of `L` is marked at a context that wants its answer. -/
def NoHarm (L : List (Mem C α)) : Prop := ∀ m ∈ L, ∀ x ∈ m.marked, want x ≠ m.ans

theorem noHarm_visit (hsp : ∀ c c', c' ∈ sp c → want c' = want c) {L : List (Mem C α)} (hL : NoHarm want L)
    (c : C) : NoHarm want (visit sp want L c) := by
  intro m hm x hx
  rcases mem_visit sp want hm with rfl | ⟨m₀, hm₀, rfl⟩
  · simp at hx
  · rw [markAt_ans]
    unfold markAt at hx
    split_ifs at hx with h
    · simp only [Finset.mem_union, Finset.mem_insert] at hx
      rcases hx with hx | rfl | hx
      · exact hL m₀ hm₀ x hx
      · exact fun e => h.2 e.symm
      · rw [hsp c x hx]
        exact fun e => h.2 e.symm
    · exact hL m₀ hm₀ x hx

theorem noHarm_foldl (hsp : ∀ c c', c' ∈ sp c → want c' = want c) (cs : List C) {L : List (Mem C α)}
    (hL : NoHarm want L) : NoHarm want (cs.foldl (visit sp want) L) := by
  induction cs generalizing L with
  | nil => exact hL
  | cons c cs ih => exact ih (noHarm_visit sp want hsp hL c)

/-- **THE KEY INVARIANT.** If every spread stays inside the answer class, no memory of a run is ever marked at a
context that wants its answer. -/
theorem confined_never_harmful (hsp : ∀ c c', c' ∈ sp c → want c' = want c) (cs : List C) :
    ∀ m ∈ run sp want cs, ∀ x ∈ m.marked, want x ≠ m.ans :=
  noHarm_foldl sp want hsp cs (by simp [NoHarm])

/-- Without harmful marks, a visit does to the answers exactly what the ideal search's visit does. -/
theorem visit_ans_of_noHarm {L : List (Mem C α)} (hL : NoHarm want L) (c : C) :
    (visit sp want L c).map Mem.ans = SiblingSearch.visit (L.map Mem.ans) (want c) := by
  have key : (∃ m ∈ L, c ∉ m.marked ∧ m.ans = want c) ↔ want c ∈ L.map Mem.ans := by
    constructor
    · rintro ⟨m, hm, -, he⟩
      exact List.mem_map.2 ⟨m, hm, he⟩
    · intro h
      obtain ⟨m, hm, he⟩ := List.mem_map.1 h
      exact ⟨m, hm, fun hc => hL m hm c hc he.symm, he⟩
  unfold visit SiblingSearch.visit
  by_cases h : want c ∈ L.map Mem.ans
  · rw [if_pos (key.2 h), if_pos h, map_ans_markAt]
  · rw [if_neg (mt key.1 h), if_neg h, List.map_cons, map_ans_markAt]

theorem foldl_ans_confined (hsp : ∀ c c', c' ∈ sp c → want c' = want c) (cs : List C) {L : List (Mem C α)}
    (hL : NoHarm want L) :
    (cs.foldl (visit sp want) L).map Mem.ans = (cs.map want).foldl SiblingSearch.visit (L.map Mem.ans) := by
  induction cs generalizing L with
  | nil => rfl
  | cons c cs ih =>
    rw [List.foldl_cons, List.map_cons, List.foldl_cons, ih (noHarm_visit sp want hsp hL c),
      visit_ans_of_noHarm sp want hL c]

/-- **THE BRIDGE TO THE IDEAL.** If every spread stays inside the answer class, the answers of a run are exactly those
of SiblingSearch's ideal search on the wanted answers, in order. -/
theorem confined_answers (hsp : ∀ c c', c' ∈ sp c → want c' = want c) (cs : List C) :
    (run sp want cs).map Mem.ans = (cs.map want).foldl SiblingSearch.visit [] :=
  foldl_ans_confined sp want hsp cs (L := []) (by simp [NoHarm])

/-- **CONFINED SPREAD KEEPS THE FOLD BOUND.** If every spread stays inside the answer class, a run leaves at most one
memory per answer, for any visit order and any number of contexts. -/
theorem confined_fold [Fintype α] (hsp : ∀ c c', c' ∈ sp c → want c' = want c) (cs : List C) :
    (run sp want cs).length ≤ Fintype.card α := by
  have h := congrArg List.length (confined_answers sp want hsp cs)
  rw [List.length_map] at h
  rw [h]
  exact SiblingSearch.fold_bound (cs.map want)

end Race

/-- The ideal search (a failure marks only the context where it is made) is the case `sp c = ∅`. -/
theorem ideal_answers (want : C → α) (cs : List C) :
    (run (fun _ => ∅) want cs).map Mem.ans = (cs.map want).foldl SiblingSearch.visit [] :=
  confined_answers _ want (fun _ _ h => by simp at h) cs

/-! ## Part B — spread across the answer classes: the family grows -/

/-- The number of consecutive pairs of `l` that differ: the answer switches along a visit list. -/
def switches (l : List α) : ℕ := (l.zip l.tail).countP (fun p => p.1 ≠ p.2)

theorem switches_singleton (a : α) : switches [a] = 0 := rfl

theorem switches_cons_cons (a b : α) (l : List α) :
    switches (a :: b :: l) = switches (b :: l) + if a = b then 0 else 1 := by
  by_cases h : a = b <;> simp [switches, h]

/-- The full-spread shape: one memory unmarked everywhere, at the front, with answer `a`; every other memory marked
everywhere. -/
def FullShape (L : List (Mem C α)) (a : α) : Prop :=
  ∃ rest, L = ⟨a, ∅⟩ :: rest ∧ ∀ m ∈ rest, ∀ x, x ∈ m.marked

/-- Two contexts visited alternately, `k` visits in all, starting with the first: `c₁, c₂, c₁, …`. -/
def alt : C → C → ℕ → List C
  | _, _, 0 => []
  | c₁, c₂, k + 1 => c₁ :: alt c₂ c₁ k

section Spread

variable (sp : C → Finset C) (want : C → α)

theorem full_step [Fintype C] (hsp : ∀ c, sp c = Finset.univ) {L : List (Mem C α)} {a : α} (hL : FullShape L a)
    (c : C) :
    FullShape (visit sp want L c) (want c) ∧
      (visit sp want L c).length = L.length + if a = want c then 0 else 1 := by
  obtain ⟨rest, rfl, hrest⟩ := hL
  have hr : rest.map (markAt sp want c) = rest := map_markAt_of_marked sp want (fun m hm => hrest m hm c)
  by_cases hac : a = want c
  · have hf : ∃ m ∈ (⟨a, ∅⟩ :: rest : List (Mem C α)), c ∉ m.marked ∧ m.ans = want c :=
      ⟨⟨a, ∅⟩, by simp, Finset.notMem_empty c, hac⟩
    rw [visit, if_pos hf, List.map_cons, hr, markAt_of_ans sp want (m := ⟨a, ∅⟩) hac, if_pos hac]
    exact ⟨⟨rest, by rw [hac], hrest⟩, rfl⟩
  · have hnf : ¬ ∃ m ∈ (⟨a, ∅⟩ :: rest : List (Mem C α)), c ∉ m.marked ∧ m.ans = want c := by
      rintro ⟨m, hm, hcm, hans⟩
      rcases List.mem_cons.1 hm with rfl | hm
      · exact hac hans
      · exact hcm (hrest m hm c)
    rw [visit, if_neg hnf, List.map_cons, hr, if_neg hac]
    refine ⟨⟨markAt sp want c ⟨a, ∅⟩ :: rest, rfl, ?_⟩, by simp⟩
    intro m hm x
    rcases List.mem_cons.1 hm with rfl | hm
    · simp [markAt, hac, hsp]
    · exact hrest m hm x

theorem full_foldl [Fintype C] (hsp : ∀ c, sp c = Finset.univ) (cs : List C) {L : List (Mem C α)} {a : α}
    (hL : FullShape L a) :
    FullShape (cs.foldl (visit sp want) L) ((cs.map want).getLastD a) ∧
      (cs.foldl (visit sp want) L).length = L.length + switches (a :: cs.map want) := by
  induction cs generalizing L a with
  | nil => exact ⟨hL, rfl⟩
  | cons c cs ih =>
    obtain ⟨h1, h2⟩ := full_step sp want hsp hL c
    obtain ⟨h3, h4⟩ := ih h1
    rw [List.foldl_cons, List.map_cons, List.getLastD_cons, switches_cons_cons]
    exact ⟨h3, by rw [h4, h2]; ring⟩

omit [DecidableEq C] [DecidableEq α] in
theorem getLastD_map_eq (c : C) (cs : List C) (h : c :: cs ≠ []) :
    (cs.map want).getLastD (want c) = want ((c :: cs).getLast h) := by
  induction cs generalizing c with
  | nil => rfl
  | cons d cs ih => rw [List.map_cons, List.getLastD_cons, List.getLast_cons_cons, ih d (List.cons_ne_nil _ _)]

/-- **THE FULL-SPREAD SHAPE.** If every failure marks every context, then after a nonempty visit list exactly one
memory is unmarked anywhere: it is at the front and holds the last wanted answer; every other memory is marked
everywhere. -/
theorem full_spread_shape [Fintype C] (hsp : ∀ c, sp c = Finset.univ) {cs : List C} (hcs : cs ≠ []) :
    ∃ rest, run sp want cs = ⟨want (cs.getLast hcs), ∅⟩ :: rest ∧ ∀ m ∈ rest, ∀ x, x ∈ m.marked := by
  obtain ⟨c, cs, rfl⟩ := List.exists_cons_of_ne_nil hcs
  have h0 : FullShape ([⟨want c, ∅⟩] : List (Mem C α)) (want c) := ⟨[], rfl, by simp⟩
  have h := (full_foldl sp want hsp cs h0).1
  rw [getLastD_map_eq want c cs hcs] at h
  rw [run_cons]
  exact h

/-- **ONE HOME PER SWITCH.** If every failure marks every context, a nonempty visit list leaves exactly
`1 + (number of consecutive pairs of wanted answers that differ)` memories. -/
theorem full_spread_count [Fintype C] (hsp : ∀ c, sp c = Finset.univ) {cs : List C} (hcs : cs ≠ []) :
    (run sp want cs).length = 1 + switches (cs.map want) := by
  obtain ⟨c, cs, rfl⟩ := List.exists_cons_of_ne_nil hcs
  have h0 : FullShape ([⟨want c, ∅⟩] : List (Mem C α)) (want c) := ⟨[], rfl, by simp⟩
  rw [run_cons, (full_foldl sp want hsp cs h0).2, List.map_cons]
  simp

theorem alt_step {c₁ c₂ : C} (h12 : c₂ ∈ sp c₁) (hne : want c₁ ≠ want c₂) {L : List (Mem C α)}
    (hL : ∃ rest, L = ⟨want c₂, ∅⟩ :: rest ∧ ∀ m ∈ rest, c₁ ∈ m.marked ∧ c₂ ∈ m.marked) :
    (∃ rest, visit sp want L c₁ = ⟨want c₁, ∅⟩ :: rest ∧ ∀ m ∈ rest, c₂ ∈ m.marked ∧ c₁ ∈ m.marked) ∧
      (visit sp want L c₁).length = L.length + 1 := by
  obtain ⟨rest, rfl, hrest⟩ := hL
  have hr : rest.map (markAt sp want c₁) = rest := map_markAt_of_marked sp want (fun m hm => (hrest m hm).1)
  have hnf : ¬ ∃ m ∈ (⟨want c₂, ∅⟩ :: rest : List (Mem C α)), c₁ ∉ m.marked ∧ m.ans = want c₁ := by
    rintro ⟨m, hm, hcm, hans⟩
    rcases List.mem_cons.1 hm with rfl | hm
    · exact hne hans.symm
    · exact hcm (hrest m hm).1
  rw [visit, if_neg hnf, List.map_cons, hr]
  refine ⟨⟨markAt sp want c₁ ⟨want c₂, ∅⟩ :: rest, rfl, ?_⟩, by simp⟩
  intro m hm
  rcases List.mem_cons.1 hm with rfl | hm
  · have hw : want c₂ ≠ want c₁ := Ne.symm hne
    constructor <;> simp [markAt, hw, h12]
  · exact ⟨(hrest m hm).2, (hrest m hm).1⟩

theorem alt_foldl (k : ℕ) : ∀ {c₁ c₂ : C}, c₂ ∈ sp c₁ → c₁ ∈ sp c₂ → want c₁ ≠ want c₂ →
    ∀ {L : List (Mem C α)}, (∃ rest, L = ⟨want c₂, ∅⟩ :: rest ∧ ∀ m ∈ rest, c₁ ∈ m.marked ∧ c₂ ∈ m.marked) →
    ((alt c₁ c₂ k).foldl (visit sp want) L).length = L.length + k := by
  induction k with
  | zero => intro c₁ c₂ _ _ _ L _; rfl
  | succ k ih =>
    intro c₁ c₂ h12 h21 hne L hL
    obtain ⟨h1, h2⟩ := alt_step sp want h12 hne hL
    rw [alt, List.foldl_cons, ih h21 h12 (Ne.symm hne) h1, h2]
    ring

/-- **THE FAMILY GROWS WITHOUT BOUND.** Two contexts wanting different answers whose failures mark each other, visited
alternately `k` times, leave exactly `k` memories: every visit after the first finds its right sibling marked by the
other context's failure, and a spare is born. -/
theorem mutual_spread_alternating {c₁ c₂ : C} (h12 : c₂ ∈ sp c₁) (h21 : c₁ ∈ sp c₂) (hne : want c₁ ≠ want c₂)
    (k : ℕ) : (run sp want (alt c₁ c₂ k)).length = k := by
  cases k with
  | zero => rfl
  | succ k =>
    rw [alt, run_cons, alt_foldl sp want k h21 h12 (Ne.symm hne) ⟨[], rfl, by simp⟩]
    simp only [List.length_singleton]
    omega

/-- **FULL SPREAD: THE FAMILY GROWS WITHOUT BOUND.** If every failure marks every context, two contexts wanting
different answers, visited alternately `k` times, leave `k` memories. In the organism the growth stops only where marks
fade (organism.py's `sibling_recency`, DESIGN 11.119) and at the slot budget: the regime of 8.5-13.5 homes per target
(DESIGN 11.202). -/
theorem full_spread_alternating [Fintype C] (hsp : ∀ c, sp c = Finset.univ) {c₁ c₂ : C}
    (hne : want c₁ ≠ want c₂) (k : ℕ) : (run sp want (alt c₁ c₂ k)).length = k :=
  mutual_spread_alternating sp want (by simp [hsp]) (by simp [hsp]) hne k

theorem cross_pair {c c' : C} (h : c' ∈ sp c) (hne : want c' ≠ want c) {L : List (Mem C α)}
    (hJ : ∀ m ∈ L, m.ans = want c' → c ∈ m.marked → c' ∈ m.marked) :
    (∀ m ∈ visit sp want (visit sp want L c) c', m.ans = want c' → c ∈ m.marked → c' ∈ m.marked) ∧
      L.length + 1 ≤ (visit sp want (visit sp want L c) c').length := by
  have hI : ∀ m ∈ visit sp want L c, m.ans = want c' → c ∈ m.marked ∧ c' ∈ m.marked := by
    intro m hm hans
    rcases mem_visit sp want hm with rfl | ⟨m₀, hm₀, rfl⟩
    · exact absurd hans (Ne.symm hne)
    · rw [markAt_ans] at hans
      by_cases hc : c ∈ m₀.marked
      · rw [markAt_of_mem sp want hc]
        exact ⟨hc, hJ m₀ hm₀ hans hc⟩
      · have hw : m₀.ans ≠ want c := by rw [hans]; exact hne
        constructor <;> simp [markAt, hc, hw, h]
  have hnf : ¬ ∃ m ∈ visit sp want L c, c' ∉ m.marked ∧ m.ans = want c' :=
    fun ⟨m, hm, hc', hans⟩ => hc' (hI m hm hans).2
  refine ⟨?_, ?_⟩
  · intro m hm hans _
    rw [visit, if_neg hnf] at hm
    rcases List.mem_cons.1 hm with rfl | hm
    · simp at *
    · obtain ⟨m₀, hm₀, rfl⟩ := List.mem_map.1 hm
      rw [markAt_ans] at hans
      rw [markAt_of_ans sp want hans]
      exact (hI m₀ hm₀ hans).2
  · rw [visit, if_neg hnf, List.length_cons, List.length_map]
    have := length_visit_ge sp want L c
    omega

theorem cross_foldl {c c' : C} (h : c' ∈ sp c) (hne : want c' ≠ want c) (k : ℕ) : ∀ {L : List (Mem C α)},
    (∀ m ∈ L, m.ans = want c' → c ∈ m.marked → c' ∈ m.marked) →
    L.length + k ≤ ((alt c c' (2 * k)).foldl (visit sp want) L).length := by
  induction k with
  | zero => intro L _; simp [alt]
  | succ k ih =>
    intro L hJ
    obtain ⟨h1, h2⟩ := cross_pair sp want h hne hJ
    have h3 := ih h1
    have e : 2 * (k + 1) = 2 * k + 1 + 1 := by ring
    rw [e, alt, alt, List.foldl_cons, List.foldl_cons]
    omega

/-- **ONE CROSSING IS ENOUGH.** If a failure at `c` marks one context `c'` that wants another answer, the `k` pairs of
visits `c, c', c, c', …` leave at least `k` memories: every visit to `c` marks every memory with `c'`'s answer at `c'`,
so every visit to `c'` finds its right siblings marked and a spare is born. -/
theorem cross_spread_grows {c c' : C} (h : c' ∈ sp c) (hne : want c' ≠ want c) (k : ℕ) :
    k ≤ (run sp want (alt c c' (2 * k))).length := by
  have h1 := cross_foldl sp want h hne k (L := []) (by simp)
  simpa [run] using h1

/-- **THE DICHOTOMY.** The family is bounded over all visit lists iff every spread stays inside the answer class; then
the bound is one memory per answer (`confined_fold`). One spread into a context wanting another answer, and the family
is unbounded (`cross_spread_grows`). -/
theorem bounded_iff_confined [Fintype α] :
    (∃ N, ∀ cs, (run sp want cs).length ≤ N) ↔ ∀ c c', c' ∈ sp c → want c' = want c := by
  constructor
  · rintro ⟨N, hN⟩ c c' h
    by_contra hne
    have h1 := cross_spread_grows sp want h hne (N + 1)
    have h2 := hN (alt c c' (2 * (N + 1)))
    omega
  · intro hsp
    exact ⟨Fintype.card α, confined_fold sp want hsp⟩

/-! ## Part C — every extra home is paid for by a harmful mark -/

/-- The harmful marks a memory carries: the contexts where it is marked that want its answer. -/
def harm (m : Mem C α) : ℕ := (m.marked.filter (fun x => want x = m.ans)).card

omit [DecidableEq C] in
theorem harm_pos_iff (m : Mem C α) : 0 < harm want m ↔ ∃ x ∈ m.marked, want x = m.ans := by
  rw [harm, Finset.card_pos, Finset.filter_nonempty_iff]

theorem harm_markAt_ge (c : C) (m : Mem C α) : harm want m ≤ harm want (markAt sp want c m) := by
  unfold markAt
  split_ifs
  · exact Finset.card_le_card (Finset.filter_subset_filter _ Finset.subset_union_left)
  · exact le_rfl

/-- Of two memories with the same answer, the older (later in the list) carries a harmful mark. -/
def Paid (L : List (Mem C α)) : Prop := L.Pairwise (fun m m' => m.ans = m'.ans → 0 < harm want m')

theorem paid_visit {L : List (Mem C α)} (hL : Paid want L) (c : C) : Paid want (visit sp want L c) := by
  have hmap : Paid want (L.map (markAt sp want c)) := by
    refine List.Pairwise.map _ (fun m m' hmm' he => ?_) hL
    rw [markAt_ans, markAt_ans] at he
    exact lt_of_lt_of_le (hmm' he) (harm_markAt_ge sp want c m')
  unfold visit
  split_ifs with hf
  · exact hmap
  · refine List.pairwise_cons.2 ⟨fun m' hm' he => ?_, hmap⟩
    obtain ⟨m₀, hm₀, rfl⟩ := List.mem_map.1 hm'
    rw [markAt_ans] at he
    have hc : c ∈ m₀.marked := by
      by_contra hc
      exact hf ⟨m₀, hm₀, hc, he.symm⟩
    rw [markAt_of_mem sp want hc, harm_pos_iff]
    exact ⟨c, hc, he⟩

theorem paid_foldl (cs : List C) {L : List (Mem C α)} (hL : Paid want L) :
    Paid want (cs.foldl (visit sp want) L) := by
  induction cs generalizing L with
  | nil => exact hL
  | cons c cs ih => exact ih (paid_visit sp want hL c)

/-- **THE OLDER TWIN IS HARMED.** Of two memories of a run with the same answer, the older carries a harmful mark: when
the younger was born at a context `c`, every memory with that answer was marked at `c`, which wants their answer. -/
theorem older_harmed (cs : List C) :
    (run sp want cs).Pairwise (fun m m' => m.ans = m'.ans → ∃ x ∈ m'.marked, want x = m'.ans) :=
  (paid_foldl sp want cs (L := []) List.Pairwise.nil).imp fun hmm' he => (harm_pos_iff want _).1 (hmm' he)

omit [DecidableEq C] in
theorem length_le_of_paid_rev (l : List (Mem C α))
    (hl : l.Pairwise (fun m m' => m'.ans = m.ans → 0 < harm want m)) :
    l.length ≤ (l.map Mem.ans).toFinset.card + (l.map (harm want)).sum := by
  induction l with
  | nil => simp
  | cons m l ih =>
    rw [List.pairwise_cons] at hl
    have ih' := ih hl.2
    simp only [List.length_cons, List.map_cons, List.toFinset_cons, List.sum_cons]
    by_cases hm : m.ans ∈ (l.map Mem.ans).toFinset
    · rw [Finset.card_insert_of_mem hm]
      obtain ⟨m', hm', he⟩ := List.mem_map.1 (List.mem_toFinset.1 hm)
      have := hl.1 m' hm' he
      omega
    · rw [Finset.card_insert_of_notMem hm]
      omega

/-- **EVERY EXTRA HOME IS PAID FOR BY A HARMFUL MARK.** In any run, whatever the spread, the memories in excess of the
distinct answers are at most the harmful (memory, context) marks at the end; marks are permanent in the model, so
these are every harmful mark ever made. -/
theorem extra_le_harmful (cs : List C) :
    (run sp want cs).length - ((run sp want cs).map Mem.ans).toFinset.card ≤
      ((run sp want cs).map (harm want)).sum := by
  have hP : Paid want (run sp want cs) := paid_foldl sp want cs (L := []) List.Pairwise.nil
  have hrev : (run sp want cs).reverse.Pairwise (fun m m' => m'.ans = m.ans → 0 < harm want m) :=
    List.pairwise_reverse.2 hP
  have h := length_le_of_paid_rev want _ hrev
  simp only [List.length_reverse, List.map_reverse, List.toFinset_reverse, List.sum_reverse] at h
  omega

/-- If two memories of a run share an answer, some memory carries a harmful mark. -/
theorem extra_imp_harmful (cs : List C) (h : ¬ ((run sp want cs).map Mem.ans).Nodup) :
    ∃ m ∈ run sp want cs, ∃ x ∈ m.marked, want x = m.ans := by
  by_contra hno
  apply h
  exact List.pairwise_map.2 ((older_harmed sp want cs).imp_of_mem fun _ hm' hR he => by
    obtain ⟨x, hx, hxe⟩ := hR he
    exact hno ⟨_, hm', x, hx, hxe⟩)

/-- **NO HARMFUL MARK, NO EXTRA HOME.** If no memory of a run carries a harmful mark, whatever the spread, the answers
are pairwise different and there are at most `Fintype.card α` memories. -/
theorem no_harm_fold [Fintype α] (cs : List C) (h : ∀ m ∈ run sp want cs, ∀ x ∈ m.marked, want x ≠ m.ans) :
    ((run sp want cs).map Mem.ans).Nodup ∧ (run sp want cs).length ≤ Fintype.card α := by
  have hnd : ((run sp want cs).map Mem.ans).Nodup := by
    by_contra hnd
    obtain ⟨m, hm, x, hx, hxe⟩ := extra_imp_harmful sp want cs hnd
    exact h m hm x hx hxe
  exact ⟨hnd, by simpa using hnd.length_le_card⟩

end Spread

/-! ## Part D — the geometry: when the bias line confines the spread -/

section Line

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

local notation "⟪" x ", " y "⟫" => @inner ℝ _ _ x y

open Foundation.Rung0.ProtectedShare (biasReading deltaStep bias_context_step)

/-- **ONE FAILURE MARKS `z'` ON THE CONTEXT PART.** From an empty row, a failure write (target `−1`, step `η`) on the
bias reading `√(1 − c) z + √c e` takes the match of the context part `√(1 − c) z'` to `−θ` or below iff
`θ ≤ η (1 − c) ⟪z, z'⟫` (`0 ≤ c ≤ 1`, `e` a unit orthogonal to `z` and `z'`). Without the line (MarkingSpread's
`marks_iff`): `θ ≤ η ⟪a, b⟫` on the raw readings. -/
theorem line_marks_iff (z z' e : E) {c η θ : ℝ} (hc0 : 0 ≤ c) (hc1 : c ≤ 1) (he : ⟪e, e⟫ = 1)
    (hez : ⟪e, z⟫ = 0) (hez' : ⟪e, z'⟫ = 0) :
    ⟪deltaStep 0 (biasReading c z e) η (-1), √(1 - c) • z'⟫ ≤ -θ ↔ θ ≤ η * (1 - c) * ⟪z, z'⟫ := by
  rw [bias_context_step 0 z z' e hc0 hc1 he hez hez', inner_zero_left, inner_zero_left]
  constructor <;> intro h <;> linarith

/-- **THE GENERAL STEP.** From a row `W` with match `m` on the failing bias reading and context-part match `p` on
`√(1 − c) z'`, one failure write marks `z'` on the context part iff `p − η (1 + m)(1 − c) ⟪z, z'⟫ ≤ −θ`. -/
theorem line_marks_general (W z z' e : E) {c η θ m p : ℝ} (hc0 : 0 ≤ c) (hc1 : c ≤ 1) (he : ⟪e, e⟫ = 1)
    (hez : ⟪e, z⟫ = 0) (hez' : ⟪e, z'⟫ = 0) (hm : ⟪W, biasReading c z e⟫ = m) (hp : ⟪W, √(1 - c) • z'⟫ = p) :
    ⟪deltaStep W (biasReading c z e) η (-1), √(1 - c) • z'⟫ ≤ -θ ↔ p - η * (1 + m) * (1 - c) * ⟪z, z'⟫ ≤ -θ := by
  rw [bias_context_step W z z' e hc0 hc1 he hez hez', hm, hp]
  constructor <;> intro h <;> linarith

/-- **NO MARK ACROSS A NON-POSITIVE OVERLAP** (ProtectedShare's `bias_separates` (i)). If the centered parts overlap by
`⟪z, z'⟫ ≤ 0` and `z'` is not marked before the write (`p > −θ`), one failure write (step `η ≥ 0`, match `m ≥ −1`) does
not mark it. -/
theorem line_no_mark (W z z' e : E) {c η θ m p : ℝ} (hc0 : 0 ≤ c) (hc1 : c ≤ 1) (he : ⟪e, e⟫ = 1)
    (hez : ⟪e, z⟫ = 0) (hez' : ⟪e, z'⟫ = 0) (hm : ⟪W, biasReading c z e⟫ = m) (hp : ⟪W, √(1 - c) • z'⟫ = p)
    (hη : 0 ≤ η) (hm1 : -1 ≤ m) (hzz : ⟪z, z'⟫ ≤ 0) (hpθ : -θ < p) :
    -θ < ⟪deltaStep W (biasReading c z e) η (-1), √(1 - c) • z'⟫ := by
  rw [bias_context_step W z z' e hc0 hc1 he hez hez', hm, hp]
  have : 0 ≤ η * (1 + m) * (1 - c) * -⟪z, z'⟫ :=
    mul_nonneg (mul_nonneg (mul_nonneg hη (by linarith)) (by linarith)) (by linarith)
  linarith

/-- **THE THRESHOLD FROM ANY ROW.** For `η > 0`, `m > −1` and `c < 1`, one failure write marks `z'` on the context part
iff the centered overlap is at least `(p + θ)/(η (1 + m)(1 − c))`. -/
theorem line_threshold_general (W z z' e : E) {c η θ m p : ℝ} (hc0 : 0 ≤ c) (hc1 : c < 1) (he : ⟪e, e⟫ = 1)
    (hez : ⟪e, z⟫ = 0) (hez' : ⟪e, z'⟫ = 0) (hm : ⟪W, biasReading c z e⟫ = m) (hp : ⟪W, √(1 - c) • z'⟫ = p)
    (hη : 0 < η) (hm1 : -1 < m) :
    ⟪deltaStep W (biasReading c z e) η (-1), √(1 - c) • z'⟫ ≤ -θ ↔
      (p + θ) / (η * (1 + m) * (1 - c)) ≤ ⟪z, z'⟫ := by
  have hk : 0 < η * (1 + m) * (1 - c) := mul_pos (mul_pos hη (by linarith)) (by linarith)
  rw [line_marks_general W z z' e hc0 hc1.le he hez hez' hm hp, div_le_iff₀ hk]
  constructor <;> intro h <;> linarith

/-- **AS BUILT.** With the row step `1/2`, the bar `3/20` and the line at power `3/5`, a failure write from an empty
row marks another context on its context part iff their centered parts overlap by at least `3/4`; without the line
(MarkingSpread's `marks_iff`, `organism_marks`) a raw overlap of `3/10` suffices. -/
theorem organism_line_threshold (z z' e a b : E) (he : ⟪e, e⟫ = 1) (hez : ⟪e, z⟫ = 0) (hez' : ⟪e, z'⟫ = 0) :
    (⟪deltaStep 0 (biasReading (3 / 5) z e) (1 / 2) (-1), √(1 - 3 / 5) • z'⟫ ≤ -(3 / 20) ↔ 3 / 4 ≤ ⟪z, z'⟫) ∧
      (⟪MarkingSpread.deltaStep 0 a (1 / 2) (-1), b⟫ ≤ -(3 / 20) ↔ 3 / 10 ≤ ⟪a, b⟫) := by
  constructor
  · rw [line_marks_iff z z' e (by norm_num) (by norm_num) he hez hez']
    constructor <;> intro h <;> linarith
  · rw [MarkingSpread.marks_iff]
    constructor <;> intro h <;> linarith

/-- **AS BUILT, FROM A LIFTED ROW.** With the row step `1/2`, the bar `3/20` and the line at `3/5`: from a row whose
match on the failing bias reading is `9/20` (the lift of MarkingSpread's `as_built_protects`) and whose context-part
match on `z'` is `0`, the mark spreads to `z'` iff the centered overlap is at least `15/29` (about 0.517); from any row
with `−1 ≤ m ≤ 9/20` and `p ≥ 0` it needs at least `15/29`. -/
theorem organism_lifted_threshold (W z z' e : E) {m p : ℝ} (he : ⟪e, e⟫ = 1) (hez : ⟪e, z⟫ = 0)
    (hez' : ⟪e, z'⟫ = 0) (hm : ⟪W, biasReading (3 / 5) z e⟫ = m) (hp : ⟪W, √(1 - 3 / 5) • z'⟫ = p) :
    (m = 9 / 20 → p = 0 →
        (⟪deltaStep W (biasReading (3 / 5) z e) (1 / 2) (-1), √(1 - 3 / 5) • z'⟫ ≤ -(3 / 20) ↔
          15 / 29 ≤ ⟪z, z'⟫)) ∧
      (-1 ≤ m → m ≤ 9 / 20 → 0 ≤ p →
        ⟪deltaStep W (biasReading (3 / 5) z e) (1 / 2) (-1), √(1 - 3 / 5) • z'⟫ ≤ -(3 / 20) →
          15 / 29 ≤ ⟪z, z'⟫) := by
  rw [line_marks_general W z z' e (by norm_num) (by norm_num) he hez hez' hm hp]
  constructor
  · rintro rfl rfl
    constructor <;> intro h <;> linarith
  · intro hm1 hm2 hp0 h
    by_contra hlt
    have hlt' := not_le.mp hlt
    rcases le_or_gt ⟪z, z'⟫ 0 with h0 | h0
    · nlinarith
    · nlinarith

/-- The bias line's spread map from an empty row: the contexts `c' ≠ c` whose context part one failure write on the bias
reading of `c` takes to `−θ` or below. -/
noncomputable def lineSpread [Fintype C] (η θ c₀ : ℝ) (z : C → E) (e : E) (c : C) : Finset C :=
  Finset.univ.filter fun c' => c' ≠ c ∧ ⟪deltaStep 0 (biasReading c₀ (z c) e) η (-1), √(1 - c₀) • z c'⟫ ≤ -θ

theorem mem_lineSpread [Fintype C] {η θ c₀ : ℝ} {z : C → E} {e : E} (hc0 : 0 ≤ c₀) (hc1 : c₀ ≤ 1)
    (he : ⟪e, e⟫ = 1) (hez : ∀ c, ⟪e, z c⟫ = 0) (c c' : C) :
    c' ∈ lineSpread η θ c₀ z e c ↔ c' ≠ c ∧ θ ≤ η * (1 - c₀) * ⟪z c, z c'⟫ := by
  rw [lineSpread, Finset.mem_filter, line_marks_iff (z c) (z c') e hc0 hc1 he (hez c) (hez c')]
  simp

/-- **THE COMPOSITION.** For centered parts `z : C → E`, a line `e` (a unit orthogonal to every `z c`) of power
`c₀ ∈ [0, 1)` and a step `η > 0`, the spread map from an empty row is `{c' | c' ≠ c ∧ θ ≤ η (1 − c₀) ⟪z c, z c'⟫}`. If
every pair of contexts wanting different answers has centered overlap below `θ/(η (1 − c₀))`, the spread is confined
(Part A's hypothesis), so a run leaves at most one memory per answer, for any visit order. -/
theorem line_confines [Fintype C] [Fintype α] (want : C → α) {η θ c₀ : ℝ} {z : C → E} {e : E} (hη : 0 < η)
    (hc0 : 0 ≤ c₀) (hc1 : c₀ < 1) (he : ⟪e, e⟫ = 1) (hez : ∀ c, ⟪e, z c⟫ = 0)
    (hsep : ∀ c c', want c ≠ want c' → ⟪z c, z c'⟫ < θ / (η * (1 - c₀))) :
    (∀ c c', c' ∈ lineSpread η θ c₀ z e c ↔ c' ≠ c ∧ θ ≤ η * (1 - c₀) * ⟪z c, z c'⟫) ∧
      (∀ c c', c' ∈ lineSpread η θ c₀ z e c → want c' = want c) ∧
      ∀ cs, (run (lineSpread η θ c₀ z e) want cs).length ≤ Fintype.card α := by
  have hmem := mem_lineSpread (θ := θ) (η := η) hc0 hc1.le he hez
  have hk : 0 < η * (1 - c₀) := mul_pos hη (by linarith)
  have hconf : ∀ c c', c' ∈ lineSpread η θ c₀ z e c → want c' = want c := by
    intro c c' h
    by_contra hne
    have h1 := hsep c c' (Ne.symm hne)
    rw [lt_div_iff₀ hk] at h1
    have h2 := ((hmem c c').1 h).2
    linarith
  exact ⟨hmem, hconf, confined_fold _ want hconf⟩

/-- **THE LINE'S DICHOTOMY.** Under the same geometry, the family is bounded over all visit lists iff every pair of
contexts wanting different answers has centered overlap below `θ/(η (1 − c₀))`: one pair at or above it, and the
family is unbounded. -/
theorem line_bounded_iff [Fintype C] [Fintype α] (want : C → α) {η θ c₀ : ℝ} {z : C → E} {e : E} (hη : 0 < η)
    (hc0 : 0 ≤ c₀) (hc1 : c₀ < 1) (he : ⟪e, e⟫ = 1) (hez : ∀ c, ⟪e, z c⟫ = 0) :
    (∃ N, ∀ cs, (run (lineSpread η θ c₀ z e) want cs).length ≤ N) ↔
      ∀ c c', want c ≠ want c' → ⟪z c, z c'⟫ < θ / (η * (1 - c₀)) := by
  have hk : 0 < η * (1 - c₀) := mul_pos hη (by linarith)
  rw [bounded_iff_confined]
  constructor
  · intro hconf c c' hne
    rw [lt_div_iff₀ hk]
    by_contra hge
    have hge' := not_lt.mp hge
    have hcc : c' ≠ c := fun hcc => hne (by rw [hcc])
    have hmem : c' ∈ lineSpread η θ c₀ z e c :=
      (mem_lineSpread hc0 hc1.le he hez c c').2 ⟨hcc, by linarith⟩
    exact hne (hconf c c' hmem).symm
  · intro hsep
    exact (line_confines want hη hc0 hc1 he hez hsep).2.1

/-- **AS BUILT, THE LINE KEEPS THE FOLD.** With the row step `1/2`, the bar `3/20`, the line at `3/5` and 4 answers:
if every pair of contexts wanting different answers has centered overlap below `3/4`, every run leaves at most 4
memories per target cue. -/
theorem organism_line_fold [Fintype C] (want : C → Fin 4) {z : C → E} {e : E} (he : ⟪e, e⟫ = 1)
    (hez : ∀ c, ⟪e, z c⟫ = 0) (hsep : ∀ c c', want c ≠ want c' → ⟪z c, z c'⟫ < 3 / 4) (cs : List C) :
    (run (lineSpread (1 / 2) (3 / 20) (3 / 5) z e) want cs).length ≤ 4 := by
  have h := (line_confines want (η := 1 / 2) (θ := 3 / 20) (c₀ := 3 / 5) (by norm_num) (by norm_num) (by norm_num)
    he hez (fun c c' hne => by have h1 := hsep c c' hne; norm_num; linarith)).2.2 cs
  simpa using h

end Line

/-! ## Bounded theorem-graph surface -/

def node_confined_answers : NodeMeta :=
  { decl := ``confined_answers, rung := 0, kind := .proven, root := .mathematics,
    title := "THE BRIDGE TO THE IDEAL: in the worst-case sibling race with marks that spread, if every failure's spread stays inside the answer class the answers of a run are exactly SiblingSearch's ideal search (no memory is ever marked where its answer is right)",
    paper := "FamilySpread.lean; SiblingSearch.lean; DESIGN 11.206" }

def node_confined_fold : NodeMeta :=
  { decl := ``confined_fold, rung := 0, kind := .proven, root := .mathematics,
    title := "Confined spread keeps the fold bound: at most one memory per answer for a target cue, for any visit order and any number of contexts",
    paper := "FamilySpread.lean; SiblingSearch.lean (fold_bound); DESIGN 11.206" }

def node_full_spread_count : NodeMeta :=
  { decl := ``full_spread_count, rung := 0, kind := .proven, root := .mathematics,
    title := "ONE HOME PER SWITCH: if every failure marks every context, a visit list leaves exactly 1 + (number of consecutive pairs of wanted answers that differ) memories",
    paper := "FamilySpread.lean; MarkingSpread.lean; DESIGN 11.206" }

def node_full_spread_alternating : NodeMeta :=
  { decl := ``full_spread_alternating, rung := 0, kind := .proven, root := .mathematics,
    title := "THE FAMILY GROWS WITHOUT BOUND: under full spread (or any two contexts whose failures mark each other, mutual_spread_alternating) two contexts wanting different answers, visited alternately k times, leave exactly k memories",
    paper := "FamilySpread.lean; MarkingSpread.lean; DESIGN 11.202, 11.206" }

def node_bounded_iff_confined : NodeMeta :=
  { decl := ``bounded_iff_confined, rung := 0, kind := .proven, root := .mathematics,
    title := "THE DICHOTOMY: in the worst-case sibling race with permanent marks, a target cue's family is bounded over all visit lists iff every failure's spread stays inside the answer class (then at most one memory per answer); one spread into a context wanting another answer makes it unbounded",
    paper := "FamilySpread.lean; SiblingSearch.lean; DESIGN 11.206" }

def node_extra_le_harmful : NodeMeta :=
  { decl := ``extra_le_harmful, rung := 0, kind := .proven, root := .mathematics,
    title := "EVERY EXTRA HOME IS PAID FOR BY A HARMFUL MARK: in any run, whatever the spread, (memories) - (distinct answers) <= (memory, context) marks at contexts wanting the memory's answer",
    paper := "FamilySpread.lean; DESIGN 11.206" }

def node_line_marks_iff : NodeMeta :=
  { decl := ``line_marks_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "From an empty row a failure write on the bias reading sqrt(1-c) z + sqrt(c) e marks z' on the context part iff theta <= eta (1-c) <z, z'> (without the line: theta <= eta <a, b>, MarkingSpread.marks_iff)",
    paper := "FamilySpread.lean; ProtectedShare.lean (bias_context_step); MarkingSpread.lean; DESIGN 11.203, 11.206",
    imports := ["the bias line as a constant unit input orthogonal to the centered reading, marks judged on the context part (design; built off by default, DESIGN 11.203)"] }

def node_line_marks_general : NodeMeta :=
  { decl := ``line_marks_general, rung := 0, kind := .proven, root := .mathematics,
    title := "From a row with match m on the failing bias reading and context-part match p on z', one failure write marks z' iff p - eta (1+m)(1-c) <z, z'> <= -theta (threshold (p + theta)/(eta (1+m)(1-c)), line_threshold_general)",
    paper := "FamilySpread.lean; ProtectedShare.lean (bias_context_step, bias_separates); DESIGN 11.206",
    imports := ["the bias line as a constant unit input orthogonal to the centered reading, marks judged on the context part (design; built off by default, DESIGN 11.203)"] }

def node_organism_line_threshold : NodeMeta :=
  { decl := ``organism_line_threshold, rung := 0, kind := .proven, root := .unrooted,
    title := "As built (step 1/2, bar 3/20, line 3/5) a failure from an empty row spreads its mark only to contexts whose centered parts overlap by at least 3/4; without the line, raw overlap 3/10 suffices",
    paper := "FamilySpread.lean; MarkingSpread.lean (organism_marks); ProtectedShare.lean; DESIGN 11.203, 11.206",
    imports := ["the row step eta = 1/2 and the bar theta = 3/20 (MarkingSpread's as-built values)",
      "the line's power c = 3/5 (DESIGN 11.203, bias_line 0.6)",
      "the bias line as a constant unit input orthogonal to the centered reading, marks judged on the context part (design; built off by default, DESIGN 11.203)"] }

def node_line_confines : NodeMeta :=
  { decl := ``line_confines, rung := 0, kind := .proven, root := .unrooted,
    title := "THE COMPOSITION: with the bias line the spread map from an empty row is {c' /= c | theta <= eta (1-c0) <z c, z c'>}; if every pair of contexts wanting different answers has centered overlap below theta/(eta (1-c0)) the spread is confined and the fold bound holds (line_bounded_iff: and only then)",
    paper := "FamilySpread.lean; ProtectedShare.lean; SiblingSearch.lean; DESIGN 11.203, 11.206",
    imports := ["the worst-case sibling race with permanent marks (model; the organism's race picks by key and noise and its marks fade)",
      "every failure write's spread taken from an empty row (model; the general step is line_marks_general)",
      "the bias line as a constant unit input orthogonal to the centered reading, marks judged on the context part (design; built off by default, DESIGN 11.203)"] }

def node_organism_line_fold : NodeMeta :=
  { decl := ``organism_line_fold, rung := 0, kind := .proven, root := .unrooted,
    title := "As built (step 1/2, bar 3/20, line 3/5, 4 answers) with every cross-answer centered overlap below 3/4, every run leaves at most 4 memories per target cue",
    paper := "FamilySpread.lean; SiblingSearch.lean; DESIGN 11.203 (a) (BL3), 11.206",
    imports := ["the worst-case sibling race with permanent marks (model; the organism's race picks by key and noise and its marks fade)",
      "every failure write's spread taken from an empty row (model; the general step is line_marks_general)",
      "the row step eta = 1/2, the bar theta = 3/20 and the line's power c = 3/5 (as built, DESIGN 11.203)",
      "the cross-answer centered overlap bound 3/4 as a hypothesis (receipt for it: DESIGN 11.206's spread screen of FCXP0KB's 64-back evaluation readings, centered cross-answer overlaps at most 0.58-0.72 per run, none at or above 3/4)"] }

end Foundation.Rung0.FamilySpread
