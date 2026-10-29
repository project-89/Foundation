/-
Rung 0 (a substrate design, stated over its own representation) — THE DILUTED HOME: A CAPPED ROW THAT SERVES MANY
CONTEXTS IS SHORT, SO THE DISTANCE HOME CALLS A FOREIGN FAILURE HOME. SPREAD EVENLY OVER SEVEN OR MORE CONTEXTS, IT
CALLS EVERY FOREIGN FAILURE FULLY HOME, AND THE MEMORY REVISES ITS ANSWER WHERE IT SHOULD SPLIT.

DESIGN 11.117 (d345c). FG's home-gated failure (failure_home "gate", gain_rule "distance") scales a failure's cut and
confidence loss by the home h = 1 - min(max(d - d0, 0) / (1 - d0), 1), where d = |W| - W.a is the row's distance from
this trial's context reading a and d0 = gain_dead = 2/5. In a context foreign to every context the row was written in
(W.a = 0), d = |W|. The row is a leaky average of the readings where the memory was rewarded, capped at length 1; group
those readings by context and the row is a weighted sum of the context directions, the weights nonnegative and summing to
at most 1 (the leaky average's weights (1 - λ) λ^k sum to 1 - λ^n). With different contexts' readings nearly orthogonal
(d345a: p99 overlap 0.035-0.067) and each context's direction of length at most 1 (measured 0.67-0.71), the row's
squared length is at most the largest share any one context holds.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `ov_row_orth`, `row_length_sq_le`: a row Σ w_j c_j over pairwise orthogonal directions of length at most 1, with
  nonnegative weights summing to at most 1 and each at most p, has squared length at most p.
* `home_antitone`, `home_le_one`, `home_eq_one`: the home falls as the distance grows, never exceeds 1, and is exactly 1
  at or below the dead zone.
* `foreign_home_ge`: in a foreign context the home is at least home d0 (√p).
* `wide_row_calls_home`: if p <= d0^2 every foreign failure counts fully as home (h = 1).
* `organism_dilution`: with d0 = 2/5: a share of at most 49/100 per context gives h >= 1/2 abroad; an even spread over
  7 or more contexts (p = 1/m <= 4/25) gives h = 1; a row of length 1 (one context, every reading alike) gives h = 0.
  In the K-context world a class holds K/4 contexts: 2 at K = 8, 4 at K = 16, 8 at K = 32. A class specialist at K = 32
  whose row is spread evenly over its class calls every foreign failure fully home; the leaky row weights its latest
  contexts more (the latest at least 1 - λ = 0.3), which this bound does not use.

SCOPE: one row at one moment; contexts exactly orthogonal (the measured overlaps are small, not zero); the shares
are given (how a leaky row's shares fall depends on the order of the trials: the d345a winners' lengths 0.77, 0.62,
0.46 at K = 8, 16, 32 fit one, two, and eight or more contexts per memory with the measured same-context overlap 0.5).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.HomeDilution

open Foundation.Meta

variable {m D : ℕ}

/-- Overlap of two readings (as ContextCapacity.ov). -/
def ov (x y : Fin D → ℝ) : ℝ := ∑ a, x a * y a

/-- A row made of context directions `c j` with weights `w j`. -/
def row (w : Fin m → ℝ) (c : Fin m → Fin D → ℝ) : Fin D → ℝ := fun a => ∑ j, w j * c j a

theorem ov_self_nonneg (x : Fin D → ℝ) : 0 ≤ ov x x := by
  unfold ov
  exact Finset.sum_nonneg fun a _ => mul_self_nonneg _

theorem ov_row_row (w : Fin m → ℝ) (c : Fin m → Fin D → ℝ) :
    ov (row w c) (row w c) = ∑ i, ∑ j, w i * w j * ov (c i) (c j) := by
  unfold ov row
  simp_rw [Finset.sum_mul_sum, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => ?_
  refine Finset.sum_congr rfl fun a _ => ?_
  ring

/-- Over pairwise orthogonal directions the row's squared length is Σ w_j² |c_j|². -/
theorem ov_row_orth (w : Fin m → ℝ) (c : Fin m → Fin D → ℝ)
    (horth : ∀ i j, i ≠ j → ov (c i) (c j) = 0) :
    ov (row w c) (row w c) = ∑ j, w j ^ 2 * ov (c j) (c j) := by
  rw [ov_row_row]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.sum_eq_single i]
  · ring
  · intro j _ hji
    rw [horth i j (Ne.symm hji)]
    ring
  · intro h
    exact absurd (Finset.mem_univ i) h

/-- **A SPREAD ROW IS SHORT.** Nonnegative weights summing to at most 1, each at most `p`, over pairwise orthogonal
directions of length at most 1: the row's squared length is at most `p`. -/
theorem row_length_sq_le (w : Fin m → ℝ) (c : Fin m → Fin D → ℝ) {p : ℝ} (hp0 : 0 ≤ p)
    (horth : ∀ i j, i ≠ j → ov (c i) (c j) = 0) (hlen : ∀ j, ov (c j) (c j) ≤ 1)
    (hw : ∀ j, 0 ≤ w j) (hsum : ∑ j, w j ≤ 1) (hp : ∀ j, w j ≤ p) :
    ov (row w c) (row w c) ≤ p := by
  rw [ov_row_orth w c horth]
  calc ∑ j, w j ^ 2 * ov (c j) (c j) ≤ ∑ j, p * w j := by
        refine Finset.sum_le_sum fun j _ => ?_
        have h0 := ov_self_nonneg (c j)
        have h1 : w j ^ 2 * ov (c j) (c j) ≤ w j ^ 2 := by nlinarith [hlen j, sq_nonneg (w j)]
        nlinarith [hw j, hp j]
    _ = p * ∑ j, w j := by rw [Finset.mul_sum]
    _ ≤ p * 1 := mul_le_mul_of_nonneg_left hsum hp0
    _ = p := mul_one p

/-! ## The distance home -/

/-- FG's home: `1 - min(max(d - d0, 0) / (1 - d0), 1)` at distance `d` (organism.py, _home). -/
noncomputable def home (d0 d : ℝ) : ℝ := 1 - min (max (d - d0) 0 / (1 - d0)) 1

theorem home_antitone {d0 x y : ℝ} (hd0 : d0 < 1) (hxy : x ≤ y) : home d0 y ≤ home d0 x := by
  unfold home
  have hpos : 0 < 1 - d0 := by linarith
  have h1 : max (x - d0) 0 / (1 - d0) ≤ max (y - d0) 0 / (1 - d0) := by
    apply div_le_div_of_nonneg_right _ hpos.le
    exact max_le_max (by linarith) le_rfl
  have h2 := min_le_min h1 (le_refl (1 : ℝ))
  linarith

theorem home_le_one {d0 : ℝ} (hd0 : d0 < 1) (d : ℝ) : home d0 d ≤ 1 := by
  unfold home
  have hpos : 0 < 1 - d0 := by linarith
  have : 0 ≤ min (max (d - d0) 0 / (1 - d0)) 1 :=
    le_min (div_nonneg (le_max_right _ _) hpos.le) zero_le_one
  linarith

/-- At or below the dead zone the home is exactly 1: the failure counts fully as home. -/
theorem home_eq_one {d0 d : ℝ} (hd : d ≤ d0) : home d0 d = 1 := by
  unfold home
  rw [max_eq_right (by linarith)]
  simp

/-- **THE DILUTED HOME.** In a context foreign to the row (`W.a = 0`), the distance is `|W|`, and the home is at least
`home d0 (√p)`. -/
theorem foreign_home_ge (w : Fin m → ℝ) (c : Fin m → Fin D → ℝ) {p d0 : ℝ} (hp0 : 0 ≤ p) (hd0 : d0 < 1)
    (horth : ∀ i j, i ≠ j → ov (c i) (c j) = 0) (hlen : ∀ j, ov (c j) (c j) ≤ 1)
    (hw : ∀ j, 0 ≤ w j) (hsum : ∑ j, w j ≤ 1) (hp : ∀ j, w j ≤ p)
    (a : Fin D → ℝ) (hfor : ov (row w c) a = 0) :
    home d0 (√p) ≤ home d0 (√(ov (row w c) (row w c)) - ov (row w c) a) := by
  rw [hfor, sub_zero]
  exact home_antitone hd0 (Real.sqrt_le_sqrt (row_length_sq_le w c hp0 horth hlen hw hsum hp))

/-- **A WIDE ROW CALLS EVERY FOREIGN FAILURE HOME.** If no context holds more than `d0²` of the row, the home in a
foreign context is exactly 1. -/
theorem wide_row_calls_home (w : Fin m → ℝ) (c : Fin m → Fin D → ℝ) {p d0 : ℝ} (hp0 : 0 ≤ p) (hd00 : 0 ≤ d0)
    (hd0 : d0 < 1) (hpd : p ≤ d0 ^ 2)
    (horth : ∀ i j, i ≠ j → ov (c i) (c j) = 0) (hlen : ∀ j, ov (c j) (c j) ≤ 1)
    (hw : ∀ j, 0 ≤ w j) (hsum : ∑ j, w j ≤ 1) (hp : ∀ j, w j ≤ p)
    (a : Fin D → ℝ) (hfor : ov (row w c) a = 0) :
    home d0 (√(ov (row w c) (row w c)) - ov (row w c) a) = 1 := by
  have hsq : √p ≤ d0 := by
    calc √p ≤ √(d0 ^ 2) := Real.sqrt_le_sqrt hpd
      _ = d0 := Real.sqrt_sq hd00
  have hge := foreign_home_ge w c hp0 hd0 horth hlen hw hsum hp a hfor
  rw [home_eq_one hsq] at hge
  exact le_antisymm (home_le_one hd0 _) hge

/-- **THE ORGANISM'S NUMBERS** (d0 = gain_dead = 2/5). A share of at most 49/100 per context gives a foreign failure a
home of at least 1/2; an even spread over 7 or more contexts (share 1/m <= 4/25 = d0²) gives home 1; a row of length 1
(one context, every reading alike) gives home 0. -/
theorem organism_dilution :
    (1 / 2 : ℝ) ≤ home (2 / 5) (√(49 / 100)) ∧ (∀ m : ℝ, 7 ≤ m → 1 / m ≤ (2 / 5 : ℝ) ^ 2) ∧
      home (2 / 5) 1 = 0 := by
  have h : √(49 / 100 : ℝ) = 7 / 10 := by
    rw [show (49 / 100 : ℝ) = (7 / 10) ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
  refine ⟨?_, ?_, ?_⟩
  · rw [h]
    unfold home
    rw [max_eq_left (by norm_num)]
    norm_num
  · intro m hm
    rw [div_le_iff₀ (by linarith)]
    nlinarith
  · unfold home
    rw [max_eq_left (by norm_num)]
    norm_num

/-! ## Bounded theorem-graph surface -/

def node_row_length_sq_le : NodeMeta :=
  { decl := ``row_length_sq_le, rung := 0, kind := .proven, root := .mathematics,
    title := "A capped row spread over orthogonal contexts, no context holding more than share p, has squared length at most p",
    paper := "HomeDilution.lean" }

def node_wide_row_calls_home : NodeMeta :=
  { decl := ``wide_row_calls_home, rung := 0, kind := .proven, root := .mathematics,
    title := "If no context holds more than d0 squared of a row, the distance home counts every foreign failure fully as home",
    paper := "HomeDilution.lean" }

def node_organism_dilution : NodeMeta :=
  { decl := ``organism_dilution, rung := 0, kind := .proven, root := .mathematics,
    title := "With gain_dead 2/5 an even row over seven or more contexts calls foreign failures home; one focused context calls them foreign",
    paper := "HomeDilution.lean" }

end Foundation.Rung0.HomeDilution
