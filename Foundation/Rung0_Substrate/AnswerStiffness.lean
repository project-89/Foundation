/-
Rung 0 (the answer couplings) — AN ANSWER HELD AT A FIXED LENGTH HAS NO AGE: EVERY CONTRARY WRITE TURNS IT BY THE SAME
AMOUNT, SO IT FORGETS ON THE HORIZON kappa / s WRITES WHATEVER ITS HISTORY. A KEY, WHICH IS THE DIRECTION OF A GROWING
TRACE, KEEPS ITS AGE; AN ANSWER UNDER THE SOFT CAP FREEZES AS IT REACHES THE CAP.
In the organism (experiments/lm_core/organism, organism.py `_bound_answers`) three ways of holding a hidden unit's
answer column (its couplings to the mouth) exist or are on test:
  the soft cap (the standing arm, DESIGN 11.215): a write enters at the gain 1 - (r / kappa)^p, r the column's length;
  the fixed length (DESIGN 11.305, on test): write, then rescale the column to the length kappa, up as well as down;
  and, for the keys only (keys.py THE HEBBIAN TRACE), a trace that grows with every hearing and whose direction, at a
  fixed length, is the key.
The fixed length and the keys' rule share the fixed total. They differ in the trace: the fixed length has none. This
file states what that difference does to an old answer. A column is a vector in a real inner-product space (complex
couplings with the real part of the Hermitian inner product, as in HebbianTrace). `u` is the column's old direction,
`b` a unit direction across it, and the RATIO of a column is its part along `b` over its part along `u` (the tangent
of its angle from the old direction in that plane).
WHAT IS PROVEN (kernel-checked; Mathlib only):
* `norm_lengthStep`: write-then-rescale holds the length exactly at every write (the vector form of
  BudgetRule.write_then_rescale_sq). Length no longer says how often an answer was rewarded.
* `lengthStep_ratio`: a write of size s along b raises the ratio by exactly s over the part along u; the rescale does
  not change the ratio.
* `lengthStep_ratio_ge`: for a column at length kappa that is at least s / kappa, whatever the column's history.
* `lengthIter_ratio_ge`, `length_forgets`: after n such writes a column that stood along u overlaps u by at most
  kappa / sqrt(1 + (n s / kappa)^2). The horizon is kappa / s writes and does not grow with the answer's age.
* `trace_ratio` (the contrast): a trace of N hearings along u and n contrary ones has ratio exactly n / N. The horizon
  is the answer's own age. In these terms a fixed-length column forgets at least as fast as a trace that never holds
  more than kappa / s hearings.
* `gainStep_ratio`, `softGain_le_mul`: under the soft cap a write raises the ratio by gain * s over the part along,
  and the gain is at most p (1 - r / kappa): a column at the cap is not turned by writes at all.
* `soft_looser_iff`: with p = 2, a soft-capped column of length r is turned more by a write than a fixed-length one
  exactly while r / kappa < (sqrt 5 - 1) / 2 = 0.618. Shorter columns are made stiffer by the fixed length, longer
  ones looser.
SCOPE: vector identities and inequalities for one column and writes along one fixed direction across it. Not a
theorem about which writes the organism makes, about the failure cut or the evidence gate (which shorten or clear a
column and are the organism's own way of revising an answer), or about the Gate. The write's size s is whatever the
learning rule gives; it is not derived here.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.SoftAnswerBound

namespace Foundation.Rung0.AnswerStiffness

open Foundation.Meta Foundation.Rung0.SoftAnswerBound

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-! ## The fixed length: write, then rescale -/

/-- THE LENGTH FORM'S STEP: add the write `w` to the column `a`, then rescale the column to the length `κ`. -/
noncomputable def lengthStep (κ : ℝ) (w a : V) : V := (κ / ‖a + w‖) • (a + w)

/-- The step holds the length exactly, at every write. -/
theorem norm_lengthStep {κ : ℝ} (hκ : 0 ≤ κ) (w a : V) (h : a + w ≠ 0) : ‖lengthStep κ w a‖ = κ := by
  have hn : 0 < ‖a + w‖ := norm_pos_iff.mpr h
  rw [lengthStep, norm_smul, Real.norm_eq_abs, abs_of_nonneg (div_nonneg hκ hn.le), div_mul_cancel₀ _ hn.ne']

theorem lengthStep_inner (κ : ℝ) (w a v : V) :
    inner ℝ (lengthStep κ w a) v = κ / ‖a + w‖ * (inner ℝ a v + inner ℝ w v) := by
  rw [lengthStep, real_inner_smul_left, inner_add_left]

theorem add_smul_ne_zero {s : ℝ} (u b a : V) (hub : inner ℝ b u = 0) (hau : 0 < inner ℝ a u) : a + s • b ≠ 0 := by
  intro h
  have h0 : inner ℝ (a + s • b) u = 0 := by rw [h, inner_zero_left]
  rw [inner_add_left, real_inner_smul_left, hub, mul_zero, add_zero] at h0
  exact hau.ne' h0

/-- After a contrary write the column still has a positive part along its old direction. -/
theorem lengthStep_along_pos {κ s : ℝ} (hκ : 0 < κ) (u b a : V) (hub : inner ℝ b u = 0) (hau : 0 < inner ℝ a u) :
    0 < inner ℝ (lengthStep κ (s • b) a) u := by
  have hn : 0 < ‖a + s • b‖ := norm_pos_iff.mpr (add_smul_ne_zero u b a hub hau)
  rw [lengthStep_inner, real_inner_smul_left, hub, mul_zero, add_zero]
  exact mul_pos (div_pos hκ hn) hau

/-- **ONE CONTRARY WRITE, EXACTLY.** `u` is the column's old direction and `b` a unit direction across it. A write of
size `s` along `b`, followed by the rescale, raises the column's ratio (part across over part along) by `s` over the
part along. The rescale leaves the ratio alone. -/
theorem lengthStep_ratio {κ s : ℝ} (hκ : 0 < κ) (u b a : V) (hb : ‖b‖ = 1) (hub : inner ℝ b u = 0)
    (hau : 0 < inner ℝ a u) :
    inner ℝ (lengthStep κ (s • b) a) b / inner ℝ (lengthStep κ (s • b) a) u
      = inner ℝ a b / inner ℝ a u + s / inner ℝ a u := by
  have hn : 0 < ‖a + s • b‖ := norm_pos_iff.mpr (add_smul_ne_zero u b a hub hau)
  have hbb : inner ℝ b b = (1 : ℝ) := by rw [real_inner_self_eq_norm_sq, hb]; norm_num
  rw [lengthStep_inner, lengthStep_inner, real_inner_smul_left, real_inner_smul_left, hub, hbb]
  have hc : κ / ‖a + s • b‖ ≠ 0 := (div_pos hκ hn).ne'
  rw [mul_one, mul_zero, add_zero, mul_div_mul_left _ _ hc, add_div]

/-- **A COLUMN AT THE FIXED LENGTH HAS NO AGE.** Whatever its history, a column of length `κ` gains at least `s / κ`
of ratio from one contrary write of size `s`. -/
theorem lengthStep_ratio_ge {κ s : ℝ} (hκ : 0 < κ) (hs : 0 ≤ s) (u b a : V) (hu : ‖u‖ = 1) (hb : ‖b‖ = 1)
    (hub : inner ℝ b u = 0) (ha : ‖a‖ = κ) (hau : 0 < inner ℝ a u) :
    inner ℝ a b / inner ℝ a u + s / κ
      ≤ inner ℝ (lengthStep κ (s • b) a) b / inner ℝ (lengthStep κ (s • b) a) u := by
  rw [lengthStep_ratio hκ u b a hb hub hau]
  have hle : inner ℝ a u ≤ κ := by
    have h := real_inner_le_norm a u
    rwa [hu, mul_one, ha] at h
  have : s / κ ≤ s / inner ℝ a u := div_le_div_of_nonneg_left hs hau hle
  linarith

/-- The same contrary write repeated `n` times: the length stays `κ`, the part along the old direction stays
positive, and the ratio has risen by at least `n s / κ`. -/
theorem lengthIter_ratio_ge {κ s : ℝ} (hκ : 0 < κ) (hs : 0 ≤ s) (u b a : V) (hu : ‖u‖ = 1) (hb : ‖b‖ = 1)
    (hub : inner ℝ b u = 0) (ha : ‖a‖ = κ) (hau : 0 < inner ℝ a u) (n : ℕ) :
    ‖(lengthStep κ (s • b))^[n] a‖ = κ ∧ 0 < inner ℝ ((lengthStep κ (s • b))^[n] a) u ∧
      inner ℝ a b / inner ℝ a u + n * s / κ
        ≤ inner ℝ ((lengthStep κ (s • b))^[n] a) b / inner ℝ ((lengthStep κ (s • b))^[n] a) u := by
  induction n with
  | zero => simp [ha, hau]
  | succ k ih =>
    obtain ⟨hk1, hk2, hk3⟩ := ih
    rw [Function.iterate_succ_apply']
    refine ⟨norm_lengthStep hκ.le _ _ (add_smul_ne_zero u b _ hub hk2), lengthStep_along_pos hκ u b _ hub hk2, ?_⟩
    have h := lengthStep_ratio_ge hκ hs u b _ hu hb hub hk1 hk2
    have e : ((k + 1 : ℕ) : ℝ) * s / κ = (k : ℝ) * s / κ + s / κ := by push_cast; ring
    rw [e]
    linarith

/-- Bessel's inequality for two orthonormal directions. -/
theorem two_bessel (a u b : V) (hu : ‖u‖ = 1) (hb : ‖b‖ = 1) (hub : inner ℝ b u = 0) :
    inner ℝ a u ^ 2 + inner ℝ a b ^ 2 ≤ ‖a‖ ^ 2 := by
  have h0 : 0 ≤ ‖a - (inner ℝ a u • u + inner ℝ a b • b)‖ ^ 2 := sq_nonneg _
  have huu : inner ℝ u u = (1 : ℝ) := by rw [real_inner_self_eq_norm_sq, hu]; norm_num
  have hbb : inner ℝ b b = (1 : ℝ) := by rw [real_inner_self_eq_norm_sq, hb]; norm_num
  have hbu : inner ℝ u b = (0 : ℝ) := by rw [real_inner_comm]; exact hub
  have h1 : inner ℝ a (inner ℝ a u • u + inner ℝ a b • b) = inner ℝ a u ^ 2 + inner ℝ a b ^ 2 := by
    rw [inner_add_right, real_inner_smul_right, real_inner_smul_right]; ring
  have h2 : ‖inner ℝ a u • u + inner ℝ a b • b‖ ^ 2 = inner ℝ a u ^ 2 + inner ℝ a b ^ 2 := by
    rw [← real_inner_self_eq_norm_sq, inner_add_left, inner_add_right, inner_add_right, real_inner_smul_left,
      real_inner_smul_left, real_inner_smul_left, real_inner_smul_left, real_inner_smul_right, real_inner_smul_right,
      real_inner_smul_right, real_inner_smul_right, huu, hbb, hub, hbu]
    ring
  rw [norm_sub_sq_real, h1, h2] at h0
  linarith

/-- A column of length `κ` whose ratio is at least `ρ ≥ 0` overlaps its old direction by at most `κ / √(1 + ρ²)`. -/
theorem along_le_of_ratio {κ ρ : ℝ} (hκ : 0 < κ) (hρ : 0 ≤ ρ) (a u b : V) (hu : ‖u‖ = 1) (hb : ‖b‖ = 1)
    (hub : inner ℝ b u = 0) (ha : ‖a‖ = κ) (hau : 0 < inner ℝ a u) (hr : ρ ≤ inner ℝ a b / inner ℝ a u) :
    inner ℝ a u ≤ κ / Real.sqrt (1 + ρ ^ 2) := by
  have hB := two_bessel a u b hu hb hub
  rw [ha] at hB
  have hβ : ρ * inner ℝ a u ≤ inner ℝ a b := (le_div_iff₀ hau).mp hr
  have hβ0 : 0 ≤ ρ * inner ℝ a u := mul_nonneg hρ hau.le
  have hsq : (ρ * inner ℝ a u) ^ 2 ≤ inner ℝ a b ^ 2 := pow_le_pow_left₀ hβ0 hβ 2
  have hmain : inner ℝ a u ^ 2 * (1 + ρ ^ 2) ≤ κ ^ 2 := by nlinarith
  have hpos : 0 < 1 + ρ ^ 2 := by positivity
  have hs : 0 < Real.sqrt (1 + ρ ^ 2) := Real.sqrt_pos.mpr hpos
  rw [le_div_iff₀ hs]
  have hx : 0 ≤ inner ℝ a u * Real.sqrt (1 + ρ ^ 2) := mul_nonneg hau.le hs.le
  have hx2 : (inner ℝ a u * Real.sqrt (1 + ρ ^ 2)) ^ 2 ≤ κ ^ 2 := by
    rw [mul_pow, Real.sq_sqrt hpos.le]; exact hmain
  by_contra hc'
  have hc := not_le.mp hc'
  nlinarith [mul_pos (sub_pos.mpr hc) (by linarith : (0 : ℝ) < inner ℝ a u * Real.sqrt (1 + ρ ^ 2) + κ)]

/-- **A FIXED-LENGTH ANSWER FORGETS ON THE HORIZON `κ / s`, WHATEVER ITS AGE.** A column that stands at length `κ`
along `u` and receives `n` contrary writes of size `s`, each followed by the rescale, overlaps its old direction by at
most `κ / √(1 + (n s / κ)²)`. -/
theorem length_forgets {κ s : ℝ} (hκ : 0 < κ) (hs : 0 ≤ s) (u b : V) (hu : ‖u‖ = 1) (hb : ‖b‖ = 1)
    (hub : inner ℝ b u = 0) (n : ℕ) :
    inner ℝ ((lengthStep κ (s • b))^[n] (κ • u)) u ≤ κ / Real.sqrt (1 + (n * s / κ) ^ 2) := by
  have huu : inner ℝ u u = (1 : ℝ) := by rw [real_inner_self_eq_norm_sq, hu]; norm_num
  have hbu : inner ℝ u b = (0 : ℝ) := by rw [real_inner_comm]; exact hub
  have ha : ‖κ • u‖ = κ := by rw [norm_smul, hu, mul_one, Real.norm_eq_abs, abs_of_pos hκ]
  have hau : 0 < inner ℝ (κ • u) u := by rw [real_inner_smul_left, huu, mul_one]; exact hκ
  obtain ⟨h1, h2, h3⟩ := lengthIter_ratio_ge hκ hs u b (κ • u) hu hb hub ha hau n
  have h0 : inner ℝ (κ • u) b / inner ℝ (κ • u) u = 0 := by
    rw [real_inner_smul_left, hbu, mul_zero, zero_div]
  rw [h0, zero_add] at h3
  exact along_le_of_ratio hκ (by positivity) _ u b hu hb hub h1 h2 h3

/-! ## The contrast: a trace, and the soft cap -/

/-- **THE KEYS' RULE KEEPS ITS AGE.** A trace holding `N` hearings of size `s` along `u` and `n` contrary hearings
of the same size along `b` has ratio exactly `n / N`: the old direction is lost only when the contrary hearings match
the old ones in number. (The key is the trace's direction, so its ratio is the trace's.) -/
theorem trace_ratio {s : ℝ} (hs : s ≠ 0) (u b : V) (hu : ‖u‖ = 1) (hb : ‖b‖ = 1) (hub : inner ℝ b u = 0)
    (N n : ℕ) (hN : N ≠ 0) :
    inner ℝ (((N : ℝ) * s) • u + ((n : ℝ) * s) • b) b / inner ℝ (((N : ℝ) * s) • u + ((n : ℝ) * s) • b) u
      = (n : ℝ) / N := by
  have huu : inner ℝ u u = (1 : ℝ) := by rw [real_inner_self_eq_norm_sq, hu]; norm_num
  have hbb : inner ℝ b b = (1 : ℝ) := by rw [real_inner_self_eq_norm_sq, hb]; norm_num
  have hbu : inner ℝ u b = (0 : ℝ) := by rw [real_inner_comm]; exact hub
  have hN' : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hN
  rw [inner_add_left, inner_add_left, real_inner_smul_left, real_inner_smul_left, real_inner_smul_left,
    real_inner_smul_left, huu, hbb, hub, hbu]
  field_simp
  ring

/-- A plain write at gain `g` (the soft cap's step): the ratio rises by `g s` over the part along. -/
theorem gainStep_ratio (g s : ℝ) (u b a : V) (hb : ‖b‖ = 1) (hub : inner ℝ b u = 0) :
    inner ℝ (a + (g * s) • b) b / inner ℝ (a + (g * s) • b) u = inner ℝ a b / inner ℝ a u + g * s / inner ℝ a u := by
  have hbb : inner ℝ b b = (1 : ℝ) := by rw [real_inner_self_eq_norm_sq, hb]; norm_num
  rw [inner_add_left, inner_add_left, real_inner_smul_left, real_inner_smul_left, hub, hbb, mul_zero, add_zero,
    mul_one, add_div]

/-- **THE SOFT CAP FREEZES A MATURE ANSWER.** The gain of a column of length `r ≤ κ` is at most `p (1 − r / κ)`: it
falls to zero as the column reaches the cap. -/
theorem softGain_le_mul (p : ℕ) {κ r : ℝ} (hκ : 0 < κ) (hr0 : 0 ≤ r) (hr : r ≤ κ) :
    softGain p κ r ≤ p * (1 - r / κ) := by
  rw [softGain_eq p hκ hr0 hr]
  have h0 : 0 ≤ r / κ := div_nonneg hr0 hκ.le
  have hB := one_add_mul_le_pow (show (-2 : ℝ) ≤ r / κ - 1 by linarith) p
  have e : 1 + (r / κ - 1) = r / κ := by ring
  rw [e] at hB
  linarith

/-- **WHICH ANSWER IS THE STIFFER ONE.** With the exponent 2 of the standing arm, a column of length `r` under the
soft cap gains more ratio from a write (`softGain 2 κ r / r` per unit of write) than a column held at the length `κ`
(`1 / κ`) exactly while `r / κ` is below `(√5 − 1) / 2 = 0.618…`. Below that length the fixed length makes an answer
stiffer, above it looser. -/
theorem soft_looser_iff {κ r : ℝ} (hκ : 0 < κ) (hr0 : 0 < r) (hr : r ≤ κ) :
    1 / κ < softGain 2 κ r / r ↔ r / κ < (Real.sqrt 5 - 1) / 2 := by
  rw [softGain_eq 2 hκ hr0.le hr]
  have h5 : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have h5pos : 0 < Real.sqrt 5 := Real.sqrt_pos.mpr (by norm_num)
  have hx : 0 < r / κ := div_pos hr0 hκ
  have key : (1 / κ < (1 - (r / κ) ^ 2) / r) ↔ r / κ < 1 - (r / κ) ^ 2 := by
    rw [lt_div_iff₀ hr0, one_div, inv_mul_eq_div]
  rw [key]
  constructor
  · intro h
    by_contra hc'
    have hc := not_lt.mp hc'
    nlinarith [mul_nonneg (sub_nonneg.mpr hc) (by linarith : (0 : ℝ) ≤ r / κ + (Real.sqrt 5 - 1) / 2 + 1)]
  · intro h
    nlinarith [mul_pos (sub_pos.mpr h) (by linarith : (0 : ℝ) < r / κ + (Real.sqrt 5 - 1) / 2 + 1)]

/-! ## Bounded theorem-graph surface -/

def node_lengthStep_ratio_ge : NodeMeta :=
  { decl := ``lengthStep_ratio_ge, rung := 0, kind := .proven, root := .unrooted,
    title := "A COLUMN AT A FIXED LENGTH HAS NO AGE: one contrary write of size s, followed by the rescale to length κ, raises the column's ratio (part across over part along its old direction) by at least s / κ, whatever the column's history",
    paper := "this file (AnswerStiffness.lean); DESIGN 11.305 (the reviewer's warning that a mature answer is no longer nearly frozen)" }

def node_length_forgets : NodeMeta :=
  { decl := ``length_forgets, rung := 0, kind := .proven, root := .unrooted,
    title := "A FIXED-LENGTH ANSWER FORGETS ON THE HORIZON κ / s: after n contrary writes of size s its overlap with the old direction is at most κ / √(1 + (n s / κ)²), whatever its age",
    paper := "this file (AnswerStiffness.lean); DESIGN 11.305" }

def node_trace_ratio : NodeMeta :=
  { decl := ``trace_ratio, rung := 0, kind := .proven, root := .unrooted,
    title := "THE KEYS' RULE KEEPS ITS AGE: a trace of N hearings and n contrary ones has ratio exactly n / N (the contrast to the fixed length, which has no trace)",
    paper := "this file (AnswerStiffness.lean); HebbianTrace.lean; keys.py THE HEBBIAN TRACE" }

def node_softGain_le_mul : NodeMeta :=
  { decl := ``softGain_le_mul, rung := 0, kind := .proven, root := .mathematics,
    title := "THE SOFT CAP FREEZES A MATURE ANSWER: the gain 1 − (r / κ)^p is at most p (1 − r / κ)",
    paper := "this file (AnswerStiffness.lean); SoftAnswerBound.lean; DESIGN 11.215" }

def node_soft_looser_iff : NodeMeta :=
  { decl := ``soft_looser_iff, rung := 0, kind := .proven, root := .unrooted,
    title := "WHICH ANSWER IS THE STIFFER ONE: with exponent 2 a soft-capped column of length r is turned more by a write than a fixed-length one exactly while r / κ < (√5 − 1) / 2",
    paper := "this file (AnswerStiffness.lean); DESIGN 11.305" }

end Foundation.Rung0.AnswerStiffness
