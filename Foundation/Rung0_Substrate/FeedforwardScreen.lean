/-
Rung 0 (a physical form for a controller decision) — FEEDFORWARD INHIBITION AS THE SCREEN. AN INHIBITION PROPORTIONAL
TO THE TOTAL DRIVE ADMITS FEWER THAN 1/γ CANDIDATES AT ANY SIZE; A CROWD'S BASELINE DRIVE SHUTS IT; DRIVEN BY THE DRIVE
ABOVE A FLOOR, IT ADMITS A LONE MATCH AT ANY SIZE.

DESIGN 11.52's screen lets only the screen_k registers the cue drives hardest race; the controller ranks them by the
familiarity read, the current a register's units receive from the senses (FamiliarityGate.lean). Its proposed physical
form is fast feedforward inhibition: one inhibitory signal, driven by the cue's input to every register, received by
every register. A register can light only if its own drive exceeds that inhibition plus a lighting threshold.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `card_admitted_mul_lt_one`, `card_admitted_le`: with nonnegative drives `d`, a positive total, gain `γ > 0` and a
  lighting threshold `θ ≥ 0`, fewer than `1/γ` candidates have `d i > γ ∑ d + θ`; with `γ = 1/(k+1)`, at most `k`.
  The bound depends on the gain alone, not on the number of candidates.
* `admitted_smul`: with `θ = 0` the admitted set depends only on each candidate's share of the total drive; scaling
  every drive by `c > 0` leaves it unchanged, so the screen does not depend on how strong the cue is.
* `admitted_eq_empty_of_crowd`: if every one of the `R` candidates receives at least a baseline `b` and none more than
  `M`, and `(1 - γ) M ≤ γ (R - 1) b`, no candidate is admitted. Inhibition by the TOTAL drive shuts the race once the
  crowd's baseline load is large enough: 11.51's mean-field failure of the body's inhibition, in this static form.
* `rect_admitted_eq_singleton_iff_window` (THE RIDGE): one match at `M` in a uniform crowd at `b`, floor `b₀ ≤ b`:
  exactly the match is admitted iff `b - b₀ ≤ γ S + θ < M - b₀`, with `S` the total drive above the floor. The
  window scales as `1/S`, and `S` falls as the floor rises: a higher gain needs a higher floor.
* `rect_admitted_iff_of_floor`, `rect_admitted_eq_singleton`: driven instead by the drive above a floor `b₀`
  (`max (d - b₀) 0`), when every other candidate's drive is at or below the floor, a candidate is admitted iff
  `θ < (1 - γ) max (d i - b₀) 0`, and then it is the only one admitted, whatever the number of candidates.

SCOPE: a static model of one fast inhibitory signal: the drives are held fixed while it acts; no dynamics and no noise.
The race among the admitted candidates is not modelled (11.52 section 2: with nothing lit early, the race still loses
the right register to close rivals as contestants multiply, which is what a small admitted set avoids). Receipts for
the motivation: 11.51 (mean field), 11.52 sections 2 and 7.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.FeedforwardScreen

open Foundation.Meta

variable {ι : Type*} [Fintype ι]

/-- The candidates the screen admits: a drive above `γ` times the total drive plus the lighting threshold `θ`. -/
noncomputable def admitted (d : ι → ℝ) (γ θ : ℝ) : Finset ι :=
  Finset.univ.filter fun i => γ * (∑ j, d j) + θ < d i

theorem mem_admitted {d : ι → ℝ} {γ θ : ℝ} {i : ι} :
    i ∈ admitted d γ θ ↔ γ * (∑ j, d j) + θ < d i := by
  simp [admitted]

/-- **FEWER THAN 1/γ WINNERS, AT ANY SIZE.** Nonnegative drives with a positive total: the admitted candidates number
fewer than `1/γ` (for `γ ≤ 0` the bound is trivial). -/
theorem card_admitted_mul_lt_one {d : ι → ℝ} {γ θ : ℝ} (hd : ∀ i, 0 ≤ d i) (hD : 0 < ∑ j, d j) (hθ : 0 ≤ θ) : ((admitted d γ θ).card : ℝ) * γ < 1 := by
  set S := admitted d γ θ
  set D := ∑ j, d j
  rcases S.eq_empty_or_nonempty with hS | hS
  · rw [hS, Finset.card_empty, Nat.cast_zero, zero_mul]
    exact one_pos
  · have hsub : ∑ i ∈ S, d i ≤ D :=
      Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ S) fun i _ _ => hd i
    have hlt : ∑ _i ∈ S, (γ * D + θ) < ∑ i ∈ S, d i :=
      Finset.sum_lt_sum_of_nonempty hS fun i hi => mem_admitted.mp hi
    rw [Finset.sum_const, nsmul_eq_mul] at hlt
    have hcard : (0 : ℝ) ≤ S.card := Nat.cast_nonneg _
    have hθS : (S.card : ℝ) * (γ * D) ≤ (S.card : ℝ) * (γ * D + θ) :=
      mul_le_mul_of_nonneg_left (by linarith) hcard
    have hmain : ((S.card : ℝ) * γ) * D < 1 * D := by nlinarith
    exact lt_of_mul_lt_mul_right hmain hD.le

/-- **AT MOST k WINNERS.** With the gain `1/(k+1)` the screen admits at most `k` candidates, whatever their number. -/
theorem card_admitted_le {d : ι → ℝ} {θ : ℝ} (k : ℕ) (hd : ∀ i, 0 ≤ d i) (hD : 0 < ∑ j, d j) (hθ : 0 ≤ θ) :
    (admitted d (1 / ((k : ℝ) + 1)) θ).card ≤ k := by
  have hk : (0 : ℝ) < (k : ℝ) + 1 := by positivity
  have h := card_admitted_mul_lt_one (γ := 1 / ((k : ℝ) + 1)) hd hD hθ
  rw [mul_one_div, div_lt_one hk] at h
  exact Nat.lt_succ_iff.mp (by exact_mod_cast h)

/-- **THE SCREEN READS SHARES, NOT STRENGTH.** Without a lighting threshold, scaling every drive by `c > 0` leaves the
admitted set unchanged. -/
theorem admitted_smul {d : ι → ℝ} {γ c : ℝ} (hc : 0 < c) :
    admitted (fun i => c * d i) γ 0 = admitted d γ 0 := by
  unfold admitted
  refine Finset.filter_congr fun i _ => ?_
  rw [← Finset.mul_sum, add_zero, add_zero]
  constructor
  · intro h
    have h' : c * (γ * ∑ j, d j) < c * d i := by linarith
    exact lt_of_mul_lt_mul_left h' hc.le
  · intro h
    have := mul_lt_mul_of_pos_left h hc
    linarith

/-- **A CROWD SHUTS INHIBITION BY THE TOTAL DRIVE.** If every one of the `Fintype.card ι` candidates receives at least
`b` and none more than `M`, and `(1 - γ) M ≤ γ (R - 1) b`, nothing is admitted. -/
theorem admitted_eq_empty_of_crowd [DecidableEq ι] {d : ι → ℝ} {γ θ b M : ℝ} (hγ0 : 0 ≤ γ) (hγ1 : γ ≤ 1) (hθ : 0 ≤ θ)
    (hb : ∀ i, b ≤ d i) (hM : ∀ i, d i ≤ M)
    (hcrowd : (1 - γ) * M ≤ γ * (((Fintype.card ι : ℕ) : ℝ) - 1) * b) :
    admitted d γ θ = ∅ := by
  refine Finset.filter_eq_empty_iff.mpr fun i _ => ?_
  rw [not_lt]
  have hsplit : d i + ∑ j ∈ Finset.univ.erase i, d j = ∑ j, d j :=
    Finset.add_sum_erase Finset.univ d (Finset.mem_univ i)
  have hrest : ((Finset.univ.erase i).card : ℝ) * b ≤ ∑ j ∈ Finset.univ.erase i, d j := by
    have := Finset.card_nsmul_le_sum (Finset.univ.erase i) d b fun j _ => hb j
    rwa [nsmul_eq_mul] at this
  have hcard : ((Finset.univ.erase i).card : ℝ) = ((Fintype.card ι : ℕ) : ℝ) - 1 := by
    have hpos : 1 ≤ Fintype.card ι := Fintype.card_pos_iff.mpr ⟨i⟩
    rw [Finset.card_erase_of_mem (Finset.mem_univ i), Finset.card_univ, Nat.cast_sub hpos, Nat.cast_one]
  rw [hcard] at hrest
  have hMi : (1 - γ) * d i ≤ (1 - γ) * M := mul_le_mul_of_nonneg_left (hM i) (by linarith)
  have htot : γ * d i + γ * ((((Fintype.card ι : ℕ) : ℝ) - 1) * b) ≤ γ * ∑ j, d j := by
    have := mul_le_mul_of_nonneg_left hrest hγ0
    rw [← hsplit, mul_add]
    linarith
  nlinarith

/-- The drive above the floor `b₀`. -/
noncomputable def rect (b₀ : ℝ) (d : ι → ℝ) : ι → ℝ := fun i => max (d i - b₀) 0

omit [Fintype ι] in
theorem rect_nonneg (b₀ : ℝ) (d : ι → ℝ) (i : ι) : 0 ≤ rect b₀ d i := le_max_right _ _

/-- With every other candidate at or below the floor, the total drive above the floor is the candidate's own. -/
theorem sum_rect_of_floor {b₀ : ℝ} {d : ι → ℝ} {i : ι} (hfloor : ∀ j, j ≠ i → d j ≤ b₀) :
    ∑ j, rect b₀ d j = rect b₀ d i := by
  refine Finset.sum_eq_single i (fun j _ hj => ?_) (fun h => absurd (Finset.mem_univ i) h)
  unfold rect
  exact max_eq_right (by linarith [hfloor j hj])

/-- **A LONE MATCH IS ADMITTED AT ANY SIZE.** Driven by the drive above the floor, with every other candidate at or
below it, the candidate is admitted iff `θ < (1 - γ) max (d i - b₀) 0`: no dependence on the number of candidates. -/
theorem rect_admitted_iff_of_floor {b₀ γ θ : ℝ} {d : ι → ℝ} {i : ι} (hfloor : ∀ j, j ≠ i → d j ≤ b₀) :
    i ∈ admitted (rect b₀ d) γ θ ↔ θ < (1 - γ) * max (d i - b₀) 0 := by
  rw [mem_admitted, sum_rect_of_floor hfloor]
  unfold rect
  constructor <;> intro h <;> linarith

/-- **AND IT IS THE ONLY ONE.** Under the same floor condition, with `γ ≥ 0` and `θ ≥ 0`, an admitted candidate is the
whole admitted set. -/
theorem rect_admitted_eq_singleton {b₀ γ θ : ℝ} {d : ι → ℝ} {i : ι} (hγ : 0 ≤ γ) (hθ : 0 ≤ θ)
    (hfloor : ∀ j, j ≠ i → d j ≤ b₀) (hi : θ < (1 - γ) * max (d i - b₀) 0) :
    admitted (rect b₀ d) γ θ = {i} := by
  ext j
  rw [Finset.mem_singleton]
  constructor
  · intro hj
    by_contra hne
    rw [mem_admitted, sum_rect_of_floor hfloor] at hj
    have hzero : rect b₀ d j = 0 := max_eq_right (by linarith [hfloor j hne])
    have hpos : 0 ≤ γ * rect b₀ d i := mul_nonneg hγ (rect_nonneg b₀ d i)
    linarith
  · rintro rfl
    exact (rect_admitted_iff_of_floor hfloor).mpr hi

/-- **THE RIDGE: THE GAIN WINDOW FOR A LONE MATCH IN A UNIFORM CROWD.** One candidate `i` driven at `M`, every other
at `b`, the floor `b₀ ≤ b` (so the crowd is not cut by the floor alone), and at least one other candidate. With
`S = (M - b₀) + (R - 1)(b - b₀)` the total drive above the floor, the screen admits exactly `{i}` iff
`b - b₀ ≤ γ S + θ < M - b₀`. Both ends of the window scale as `1/S`, and `S` falls as the floor rises: a higher gain
needs a higher floor (11.58's grid). -/
theorem rect_admitted_eq_singleton_iff_window [DecidableEq ι] {b₀ γ θ M b : ℝ} {d : ι → ℝ} {i : ι}
    (hi : d i = M) (hcrowd : ∀ j, j ≠ i → d j = b) (hfl : b₀ ≤ b) (hbM : b ≤ M) (hother : ∃ j, j ≠ i) :
    admitted (rect b₀ d) γ θ = {i} ↔
      (b - b₀ ≤ γ * ((M - b₀) + (((Fintype.card ι : ℕ) : ℝ) - 1) * (b - b₀)) + θ ∧
        γ * ((M - b₀) + (((Fintype.card ι : ℕ) : ℝ) - 1) * (b - b₀)) + θ < M - b₀) := by
  have hri : rect b₀ d i = M - b₀ := by
    unfold rect; rw [hi]; exact max_eq_left (by linarith)
  have hrj : ∀ j, j ≠ i → rect b₀ d j = b - b₀ := by
    intro j hj; unfold rect; rw [hcrowd j hj]; exact max_eq_left (by linarith)
  have hsum : ∑ j, rect b₀ d j = (M - b₀) + (((Fintype.card ι : ℕ) : ℝ) - 1) * (b - b₀) := by
    rw [← Finset.add_sum_erase Finset.univ (rect b₀ d) (Finset.mem_univ i), hri]
    congr 1
    rw [Finset.sum_congr rfl fun j hj => hrj j (Finset.ne_of_mem_erase hj), Finset.sum_const,
      Finset.card_erase_of_mem (Finset.mem_univ i), Finset.card_univ, nsmul_eq_mul]
    have hpos : 1 ≤ Fintype.card ι := Fintype.card_pos_iff.mpr ⟨i⟩
    rw [Nat.cast_sub hpos, Nat.cast_one]
  set S := (M - b₀) + (((Fintype.card ι : ℕ) : ℝ) - 1) * (b - b₀)
  constructor
  · intro h
    obtain ⟨j, hj⟩ := hother
    have hin : i ∈ admitted (rect b₀ d) γ θ := by rw [h]; exact Finset.mem_singleton_self i
    have hout : j ∉ admitted (rect b₀ d) γ θ := by rw [h, Finset.mem_singleton]; exact hj
    rw [mem_admitted, hsum, hri] at hin
    rw [mem_admitted, hsum, hrj j hj, not_lt] at hout
    exact ⟨hout, hin⟩
  · rintro ⟨hlo, hhi⟩
    ext j
    rw [Finset.mem_singleton, mem_admitted, hsum]
    constructor
    · intro hj
      by_contra hne
      rw [hrj j hne] at hj
      linarith
    · rintro rfl
      rw [hri]
      exact hhi

/-! ## Bounded theorem-graph surface -/

def node_card_admitted_mul_lt_one : NodeMeta :=
  { decl := ``card_admitted_mul_lt_one, rung := 0, kind := .proven, root := .mathematics,
    title := "Nonnegative drives with a positive total: fewer than 1/gamma candidates have a drive above gamma times the total plus a nonnegative threshold, at any number of candidates",
    paper := "FeedforwardScreen.lean" }

def node_card_admitted_le : NodeMeta :=
  { decl := ``card_admitted_le, rung := 0, kind := .proven, root := .mathematics,
    title := "With the gain 1/(k+1), inhibition proportional to the total drive admits at most k candidates",
    paper := "FeedforwardScreen.lean" }

def node_admitted_smul : NodeMeta :=
  { decl := ``admitted_smul, rung := 0, kind := .proven, root := .mathematics,
    title := "Without a lighting threshold the admitted set depends only on each candidate's share of the total drive (scale invariant)",
    paper := "FeedforwardScreen.lean" }

def node_admitted_eq_empty_of_crowd : NodeMeta :=
  { decl := ``admitted_eq_empty_of_crowd, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: 11.51 mean field, the body's inhibition (every register's power) lights no register at 64 or more registers",
                "receipt: 11.52 section 2, the race among the k best-driven registers loses the right one as k grows"],
    title := "If every candidate receives at least a baseline b and at most M, and (1 - gamma) M <= gamma (R - 1) b, inhibition by the total drive admits no candidate: a crowd shuts it",
    paper := "FeedforwardScreen.lean; v15/DESIGN.md 11.51-11.52" }

def node_rect_admitted_iff_of_floor : NodeMeta :=
  { decl := ``rect_admitted_iff_of_floor, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: 11.51 mean field, lit-only inhibition (power above the lit threshold) lights the right register at 64-496 registers"],
    title := "Inhibition driven by the drive above a floor: with every other candidate at or below the floor, a candidate is admitted iff theta < (1 - gamma) max(d - b0, 0), at any number of candidates",
    paper := "FeedforwardScreen.lean; v15/DESIGN.md 11.51-11.52" }

def node_rect_admitted_eq_singleton_iff_window : NodeMeta :=
  { decl := ``rect_admitted_eq_singleton_iff_window, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: d277b (DESIGN 11.58), feedforward inhibition's best settings lie on a gain-floor ridge"],
    title := "One match at M in a uniform crowd at b, floor b0 <= b: the screen admits exactly the match iff b - b0 <= gamma S + theta < M - b0, S the total drive above the floor; the window scales as 1/S and S falls as the floor rises",
    paper := "FeedforwardScreen.lean; v15/DESIGN.md 11.58" }

def node_rect_admitted_eq_singleton : NodeMeta :=
  { decl := ``rect_admitted_eq_singleton, rung := 0, kind := .proven, root := .unrooted,
    title := "Under the floor condition an admitted candidate is the only one admitted: the physical screen with k = 1",
    paper := "FeedforwardScreen.lean" }

end Foundation.Rung0.FeedforwardScreen
