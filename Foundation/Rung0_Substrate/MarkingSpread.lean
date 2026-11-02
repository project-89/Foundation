/-
Rung 0 (a substrate design, stated over its own representation) — ONE FAILURE MARKS EVERY CONTEXT WHEN THE READINGS
SHARE A PART; CENTERED, THE MARK STAYS WHERE IT WAS MADE.

DESIGN 11.180-11.181. The organism's rows read the bells at a cue's onset and learn by the delta rule (row_rule
"delta": `W ← W + η (y - ⟪W, a⟫) a`, `η` = row_rate = 1/2, `y = +1` on a reward and `-1` on a failure). A context is
MARKED for a memory when its row's match there is at most `-θ` (the bar rule's drop begins below `-gain_bar`, `θ` =
0.15), and the sibling search leaves a marked memory out of that context's recruitment race. SiblingSearch.lean's fold
bound (at most one memory per answer) assumes that a failure marks a memory only in the context where it failed. At 32
back the onset readings of different contexts overlap at cosine about 0.53 (the shared fillers' echo holds about 0.54 of
a reading's power; DESIGN 11.181), so one failure write marks the memory in every context, the next sibling search finds
every sibling marked, and a spare is born: the families grow far past the bound (6-9.5 homes per target where 4 would
do). This file states the geometry: how far one write spreads, when it marks, where the overlap comes from, and that
centering the readings on their mean over the contexts (`row_center`, DESIGN 11.143) keeps the mark local.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `deltaStep_inner` (THE SPREAD): one write on reading `a` moves the match on any reading `b` by `η (y - ⟪W, a⟫) ⟪a, b⟫`:
  the write's own error times the readings' overlap.
* `spread_from_zero`: from an empty row the match on `b` becomes `η y ⟪a, b⟫`.
* `marks_iff` (ONE FAILURE MARKS `b`): from an empty row, a failure write on `a` marks `b` iff `θ ≤ η ⟪a, b⟫`.
* `shared_overlap` (THE OVERLAP IS THE SHARED POWER): readings `s u + t e_c` with a shared unit part `u` and private
  unit parts orthogonal to it and to each other overlap by exactly `s²`, the shared part's power.
* `centered_inner_ne`, `centered_inner_self`: with `n` orthonormal private parts, each centered on their mean has
  squared length `1 - 1/n`, and two different ones overlap by `-1/n`.
* `centered_reading_inner`: the readings `s u + t e_c` centered on their mean over the `n` contexts are `t (e_c - ē)`:
  the shared part is gone, and two different contexts overlap by `-t²/n` against squared lengths `t² (1 - 1/n)`
  (cosine `-1/(n - 1)`).
* `centered_spread_pos` (CENTERED, THE MARK STAYS LOCAL): on unit readings whose overlap is `-1/(n - 1)`, a failure write
  from an empty row RAISES the match on every other context by `η/(n - 1) > 0`: it can never mark it.
* `organism_marks`: as built (`η = 1/2`, `θ = 3/20`) one failure marks every context whose reading overlaps the failing
  one by at least `3/10`; the measured 0.53 is well past it (the spread is 0.265).
The mark as the answer's protection (DESIGN 11.181: a failure counts against a sure answer only where the row reads at
least `θ`; two or three counted failures between rewards open the gate):
* `counted_failure_lowers`: a counted failure (its match at least `θ`) lowers the match on every reading overlapping it
  by `ρ ≥ 0` by at least `η (1 + θ) ρ`.
* `as_built_protects` (THE SPREAD MARK PROTECTS): as built, a memory lifted to at most `9/20` everywhere reads under the
  bar on every other context after one counted failure, so the next misrouted failure is a sibling failure and the gate
  cannot open before a reward. This is why the as-built answers settle although the routing is poor.
* `centered_failure_raises` (CENTERED, NO PROTECTION): on negatively overlapping (centered) readings a counted failure
  raises the other contexts' matches: misrouted failures go on counting, and the gate opens (11.181's FCGC and FCC).

SCOPE: one write from an empty row, and an idealized split of the readings into one shared part and orthonormal private
parts (the measured readings also carry trial-to-trial noise and the earlier trials' contexts). Later writes add to
the spread by the same law (`deltaStep_inner`). Whether the organism's families settle with centered rows is DESIGN
11.181's screen, not a theorem here.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.MarkingSpread

open Foundation.Meta

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

local notation "⟪" x ", " y "⟫" => @inner ℝ _ _ x y

/-- One write of the delta row on reading `a` toward target `y` at step `η`. -/
def deltaStep (W a : E) (η y : ℝ) : E := W + (η * (y - ⟪W, a⟫)) • a

/-- **THE SPREAD.** One write on `a` moves the match on any reading `b` by the write's error times the overlap. -/
theorem deltaStep_inner (W a b : E) (η y : ℝ) :
    ⟪deltaStep W a η y, b⟫ = ⟪W, b⟫ + η * (y - ⟪W, a⟫) * ⟪a, b⟫ := by
  unfold deltaStep
  rw [inner_add_left, real_inner_smul_left]

/-- From an empty row, one write on `a` toward `y` leaves the match `η y ⟪a, b⟫` on `b`. -/
theorem spread_from_zero (a b : E) (η y : ℝ) : ⟪deltaStep 0 a η y, b⟫ = η * y * ⟪a, b⟫ := by
  rw [deltaStep_inner]
  simp

/-- **ONE FAILURE MARKS `b`.** From an empty row, a failure write on `a` takes the match on `b` to `-θ` or below iff
`θ ≤ η ⟪a, b⟫`. -/
theorem marks_iff (a b : E) (η θ : ℝ) : ⟪deltaStep 0 a η (-1), b⟫ ≤ -θ ↔ θ ≤ η * ⟪a, b⟫ := by
  rw [spread_from_zero]
  constructor <;> intro h <;> linarith

/-- **THE OVERLAP IS THE SHARED POWER.** Readings made of a shared unit part `u` (weight `s`) and private unit parts
orthogonal to it and to each other (weight `t`) overlap by `s²`. -/
theorem shared_overlap (u e₁ e₂ : E) (s t : ℝ) (hu : ⟪u, u⟫ = 1) (h1 : ⟪u, e₁⟫ = 0) (h2 : ⟪u, e₂⟫ = 0)
    (h12 : ⟪e₁, e₂⟫ = 0) : ⟪s • u + t • e₁, s • u + t • e₂⟫ = s ^ 2 := by
  have h1' : ⟪e₁, u⟫ = 0 := by rw [real_inner_comm]; exact h1
  simp only [inner_add_left, inner_add_right, real_inner_smul_left, real_inner_smul_right, hu, h2, h1', h12]
  ring

section Centered

variable {n : ℕ} (e : Fin n → E)

/-- The mean of the private parts over the `n` contexts. -/
noncomputable def meanPart : E := (1 / (n : ℝ)) • ∑ j, e j

theorem inner_meanPart (he : Orthonormal ℝ e) (i : Fin n) : ⟪e i, meanPart e⟫ = 1 / (n : ℝ) := by
  unfold meanPart
  rw [real_inner_smul_right, inner_sum]
  have : ∑ j, ⟪e i, e j⟫ = 1 := by
    rw [Finset.sum_eq_single i]
    · exact real_inner_self_eq_norm_sq (e i) ▸ by rw [he.1 i]; norm_num
    · intro j _ hj
      exact he.2 (Ne.symm hj)
    · intro h
      exact absurd (Finset.mem_univ i) h
  rw [this, mul_one]

theorem meanPart_inner_self (he : Orthonormal ℝ e) (hn : 0 < n) :
    ⟪meanPart e, meanPart e⟫ = 1 / (n : ℝ) := by
  have h : ⟪meanPart e, meanPart e⟫ = (1 / (n : ℝ)) * ∑ j, ⟪e j, meanPart e⟫ :=
    calc ⟪meanPart e, meanPart e⟫ = ⟪(1 / (n : ℝ)) • ∑ j, e j, meanPart e⟫ := rfl
      _ = (1 / (n : ℝ)) * ∑ j, ⟪e j, meanPart e⟫ := by rw [real_inner_smul_left, sum_inner]
  rw [h]
  simp only [inner_meanPart e he, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  have : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
  field_simp

/-- Two different private parts, centered on their mean, overlap by `-1/n`. -/
theorem centered_inner_ne (he : Orthonormal ℝ e) (hn : 0 < n) {i j : Fin n} (hij : i ≠ j) :
    ⟪e i - meanPart e, e j - meanPart e⟫ = -(1 / (n : ℝ)) := by
  have hm : ⟪meanPart e, e j⟫ = 1 / (n : ℝ) := by rw [real_inner_comm]; exact inner_meanPart e he j
  simp only [inner_sub_left, inner_sub_right, he.2 hij, inner_meanPart e he i, hm, meanPart_inner_self e he hn]
  ring

/-- A private part, centered on the mean, has squared length `1 - 1/n`. -/
theorem centered_inner_self (he : Orthonormal ℝ e) (hn : 0 < n) (i : Fin n) :
    ⟪e i - meanPart e, e i - meanPart e⟫ = 1 - 1 / (n : ℝ) := by
  have hii : ⟪e i, e i⟫ = 1 := by rw [real_inner_self_eq_norm_sq, he.1 i]; norm_num
  have hm : ⟪meanPart e, e i⟫ = 1 / (n : ℝ) := by rw [real_inner_comm]; exact inner_meanPart e he i
  simp only [inner_sub_left, inner_sub_right, hii, inner_meanPart e he i, hm, meanPart_inner_self e he hn]
  ring

/-- **CENTERING REMOVES THE SHARED PART.** The readings `s u + t e_c`, centered on their mean over the contexts, are
`t (e_c - ē)`; two different contexts then overlap by `-t²/n`. -/
theorem centered_reading_inner (he : Orthonormal ℝ e) (hn : 0 < n) (u : E) (s t : ℝ) {i j : Fin n} (hij : i ≠ j) :
    let a : Fin n → E := fun c => s • u + t • e c
    let abar : E := s • u + t • meanPart e
    ⟪a i - abar, a j - abar⟫ = -(t ^ 2 / (n : ℝ)) := by
  intro a abar
  have hi : a i - abar = t • (e i - meanPart e) := by
    simp only [a, abar, smul_sub]; abel
  have hj : a j - abar = t • (e j - meanPart e) := by
    simp only [a, abar, smul_sub]; abel
  rw [hi, hj, real_inner_smul_left, real_inner_smul_right, centered_inner_ne e he hn hij]
  ring

end Centered

/-- **CENTERED, THE MARK STAYS LOCAL.** On unit readings overlapping by `-1/(n - 1)` (centered contexts), a failure write
from an empty row raises the match on the other context by `η/(n - 1)`, which is positive: no other context is marked. -/
theorem centered_spread_pos (a b : E) {η : ℝ} (hη : 0 < η) {n : ℕ} (hn : 2 ≤ n)
    (hab : ⟪a, b⟫ = -(1 / ((n : ℝ) - 1))) :
    ⟪deltaStep 0 a η (-1), b⟫ = η / ((n : ℝ) - 1) ∧ 0 < ⟪deltaStep 0 a η (-1), b⟫ := by
  have hn' : (1 : ℝ) < n := by exact_mod_cast hn
  have hpos : 0 < (n : ℝ) - 1 := by linarith
  have h : ⟪deltaStep 0 a η (-1), b⟫ = η / ((n : ℝ) - 1) := by
    rw [spread_from_zero, hab]
    field_simp
  exact ⟨h, h ▸ div_pos hη hpos⟩

/-- **AS BUILT.** With the row step `1/2` and the marking bar `3/20`, one failure from an empty row marks every context
whose reading overlaps the failing one by at least `3/10` (the measured overlap at 32 back is about 0.53). -/
theorem organism_marks (a b : E) (h : 3 / 10 ≤ ⟪a, b⟫) : ⟪deltaStep 0 a (1 / 2) (-1), b⟫ ≤ -(3 / 20) := by
  rw [marks_iff]
  linarith

/-! ## The mark as the answer's protection (DESIGN 11.181)

A sure memory's failure counts against its answer only where its row reads at least the bar `θ`; elsewhere it is a
sibling failure and the answer is untouched; two or three counted failures without a reward between them open the
memory's gate and clear its answer. As built, a counted failure's write lowers the row's match on every overlapping
context, so the next misrouted failure is a sibling failure: the spread mark protects the answer. Centered, the write
raises the other contexts' matches instead. -/

/-- **THE COUNTED FAILURE LOWERS EVERY OVERLAPPING CONTEXT.** If the failure counted (its match was at least `θ`) and
the readings overlap by `ρ ≥ 0`, the match on `b` falls by at least `η (1 + θ) ρ` from wherever it was. -/
theorem counted_failure_lowers (W a b : E) {η θ M : ℝ} (hη : 0 ≤ η) (hρ : 0 ≤ ⟪a, b⟫) (ha : θ ≤ ⟪W, a⟫)
    (hb : ⟪W, b⟫ ≤ M) : ⟪deltaStep W a η (-1), b⟫ ≤ M - η * (1 + θ) * ⟪a, b⟫ := by
  rw [deltaStep_inner]
  have h1 : η * (-1 - ⟪W, a⟫) * ⟪a, b⟫ ≤ η * (-1 - θ) * ⟪a, b⟫ := by
    have : η * ⟪a, b⟫ * (-1 - ⟪W, a⟫) ≤ η * ⟪a, b⟫ * (-1 - θ) :=
      mul_le_mul_of_nonneg_left (by linarith) (mul_nonneg hη hρ)
    nlinarith
  nlinarith

/-- **AS BUILT, ONE COUNTED FAILURE PROTECTS THE ANSWER.** With the row step `1/2`, the bar `3/20` and the measured
overlap at least `53/100`, a memory lifted to at most `9/20` everywhere reads under the bar on every other context after
one counted failure: the next misrouted failure is a sibling failure, and the gate cannot open before a reward. -/
theorem as_built_protects (W a b : E) (hρ : 53 / 100 ≤ ⟪a, b⟫) (ha : 3 / 20 ≤ ⟪W, a⟫) (hb : ⟪W, b⟫ ≤ 9 / 20) :
    ⟪deltaStep W a (1 / 2) (-1), b⟫ < 3 / 20 := by
  have h := counted_failure_lowers W a b (η := 1 / 2) (θ := 3 / 20) (M := 9 / 20) (by norm_num) (by linarith) ha hb
  nlinarith

/-- **CENTERED, NO PROTECTION.** On readings that overlap negatively (centered contexts), a counted failure (match above
`-1`) RAISES the match on the other context: the next misrouted failure can count, and the gate can open. -/
theorem centered_failure_raises (W a b : E) {η : ℝ} (hη : 0 < η) (hρ : ⟪a, b⟫ < 0) (ha : -1 < ⟪W, a⟫) :
    ⟪W, b⟫ < ⟪deltaStep W a η (-1), b⟫ := by
  rw [deltaStep_inner]
  have : 0 < η * (-1 - ⟪W, a⟫) * ⟪a, b⟫ := by
    have h1 : η * (-1 - ⟪W, a⟫) < 0 := mul_neg_of_pos_of_neg hη (by linarith)
    exact mul_pos_of_neg_of_neg h1 hρ
  linarith

/-! ## Bounded theorem-graph surface -/

def node_marks_iff : NodeMeta :=
  { decl := ``marks_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "One delta-rule failure write from an empty row marks another context iff the step times the readings' overlap reaches the marking bar",
    paper := "MarkingSpread.lean; DESIGN 11.180-11.181; SiblingSearch.lean" }

def node_as_built_protects : NodeMeta :=
  { decl := ``as_built_protects, rung := 0, kind := .proven, root := .mathematics,
    title := "As built (step 1/2, bar 3/20, overlap >= 0.53) one counted failure puts every other context under the bar: the spread mark protects a sure answer until the next reward",
    paper := "MarkingSpread.lean; DESIGN 11.181" }

def node_centered_spread_pos : NodeMeta :=
  { decl := ``centered_spread_pos, rung := 0, kind := .proven, root := .mathematics,
    title := "On readings centered over n contexts (overlap -1/(n-1)) a failure write raises every other context's match: the mark stays local",
    paper := "MarkingSpread.lean; DESIGN 11.143, 11.181" }

end Foundation.Rung0.MarkingSpread
