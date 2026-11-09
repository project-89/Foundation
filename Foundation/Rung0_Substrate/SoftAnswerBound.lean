/-
Rung 0 (the recall's read) — THE SOFT ANSWER BOUND. THE HARD RULE IS A PROJECTION; A WRITE THAT SHRINKS AS THE UNIT'S
ANSWER COLUMN FILLS ITS BUDGET KEEPS THE SAME BOUND WITHOUT ONE: IN CONTINUOUS TIME FOR ANY WRITE SIGNAL, AND IN
DISCRETE TIME FOR EVERY WRITE OF AT MOST κ / p PER COLUMN (SHARP).

DESIGN 11.215 raised a question with Michael: does answer homeostasis as built (organism.py `answer_bound`,
AnswerHomeostasis.lean: after every learning write, a column above κ is scaled down to κ) count as physics? The reserve
form is the bells' rule of 11.96, "a strike should shrink as a bell grows loud": unit k makes its learning write to its
answer column at its own gain

  g_p(a) = max 0 (1 - (‖a‖ / κ)^p),

so a unit with an empty column learns answers at the full rate, and a unit whose column has reached κ stops.

WHAT IS PROVEN (kernel-checked; Mathlib, AnswerHomeostasis, NormalizationFlowObstruction):
* THE HARD RULE IS A PROJECTION. `bound_scale`: a block whose columns are all above κ, scaled up by any s ≥ 1, is
  bounded to the same block. `bound_not_injective`, `boundStep_not_injective`: so the bound, and any learning write
  followed by it, merge distinct states. `bound_ne_flowTime`, `boundStep_ne_flowTime`: neither is a time slice of any
  two-sided flow on the answer couplings (NormalizationFlowObstruction). Formally it is a hybrid projection step, as
  body.py's ENTRY_CAP clip is.
* THE SOFT RULE IN CONTINUOUS TIME. `fence_of_flat_outside`: a function that starts at most c, and whose right
  derivative is at most 0 wherever it is above c, stays at most c. `soft_flow_keeps_bound`: so an answer column a(t)
  that learns as da/dt = g_p(a) v(t) stays within κ at every time if it starts there, for ANY write signal v (no bound
  on its size). The gain vanishes on the sphere ‖a‖ = κ, so the bound is a property of the learning flow, not a step
  after it.
* THE SOFT RULE IN DISCRETE TIME. `soft_core`, `soft_step_le`: one write of size at most κ / p, made at the gain, keeps a
  column within κ (Bernoulli: 1 - x^p ≤ p (1 - x)). `soft_step_sharp`: κ / p is sharp: for every c > 1 / p, some column
  within κ, written at the gain by a write of size c κ along itself, leaves the bound.
* THE ORGANISM'S STEPS. `softWrite`, `col_softWrite`, `keeps_bound_soft`: on the answer couplings, a soft write whose
  columns are each at most κ / p keeps the bound (AnswerHomeostasis.KeepsBound), so it composes with the cuts in
  `bounded_forever`. `soft_bounded_any_schedule`: whichever steps write. `organism_soft_held_out_every_step`: with κ = 2,
  p = 2 and writes of at most 1 per column, MouthCapture's read certificate holds at every step, as for the hard rule.
* THE COST. `softGain_eq`: below the bound the gain is exactly 1 - (‖a‖ / κ)^p, so the soft rule also slows units far
  below it. At a target home's column of 0.89 (κ = 2) the gain is 0.80 for p = 2, and 0.96 for p = 4 (whose writes
  must then be at most 0.5). The hard rule leaves such units exactly as they were (`bound_eq_of_le`).
  `softGain_eq_zero`: at or above the bound the gain is 0.

SCOPE: the answer couplings only. The soft gain is not built in organism.py (the reserve form of DESIGN 11.215). Whether
the organism's learning writes stay within κ / p per column is a measured input. The flow statement does not say how a
continuous-time substrate realizes the write signal v, only that a unit whose answer learning is gated by its own g_p
needs no projection. That the flow's time maps are injective (uniqueness of solutions, which holds for this field,
locally Lipschitz in the column, under a bounded write signal) is not proven here.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.AnswerHomeostasis
import Foundation.Rung0_Substrate.NormalizationFlowObstruction

namespace Foundation.Rung0.SoftAnswerBound

open Foundation.Meta Finset Set Foundation.Rung0.AnswerHomeostasis Foundation.Rung0.MouthCapture

variable {W n : ℕ}

/-! ## The hard rule is a projection -/

/-- A block whose columns are all above `κ`, scaled up by any `s ≥ 1`, is bounded to the same block. -/
theorem bound_scale {κ : ℝ} (hκ : 0 < κ) (A : Fin W → Fin n → ℂ) (hA : ∀ k, κ < Real.sqrt (colSq A k))
    {s : ℝ} (hs : 1 ≤ s) : bound κ (fun j k => (s : ℂ) * A j k) = bound κ A := by
  funext j k
  have hs0 : 0 < s := lt_of_lt_of_le one_pos hs
  have hcol : colSq (fun j k => (s : ℂ) * A j k) k = s ^ 2 * colSq A k := colSq_smul (fun _ => s) A k
  have hsqrt : Real.sqrt (colSq (fun j k => (s : ℂ) * A j k) k) = s * Real.sqrt (colSq A k) := by
    rw [hcol, Real.sqrt_mul (by positivity), Real.sqrt_sq hs0.le]
  have hpos : 0 < Real.sqrt (colSq A k) := lt_trans hκ (hA k)
  have hgt : κ < Real.sqrt (colSq (fun j k => (s : ℂ) * A j k) k) := by
    rw [hsqrt]
    nlinarith [hA k]
  have hf1 : boundFactor κ (fun j k => (s : ℂ) * A j k) k = κ / (s * Real.sqrt (colSq A k)) := by
    unfold boundFactor
    rw [if_neg (not_le.mpr hgt), hsqrt]
  have hf2 : boundFactor κ A k = κ / Real.sqrt (colSq A k) := by
    unfold boundFactor
    rw [if_neg (not_le.mpr (hA k))]
  have hmul : κ / (s * Real.sqrt (colSq A k)) * s = κ / Real.sqrt (colSq A k) := by
    field_simp
  show (boundFactor κ (fun j k => (s : ℂ) * A j k) k : ℂ) * ((s : ℂ) * A j k) = (boundFactor κ A k : ℂ) * A j k
  rw [hf1, hf2, ← hmul]
  push_cast
  ring

/-- **THE BOUND MERGES STATES.** Two different blocks are bounded to the same block. -/
theorem bound_not_injective {κ : ℝ} (hκ : 0 < κ) [NeZero W] [NeZero n] :
    ¬ Function.Injective (bound (W := W) (n := n) κ) := by
  intro hinj
  set A : Fin W → Fin n → ℂ := fun _ _ => ((2 * κ : ℝ) : ℂ) with hAdef
  have hW : (1 : ℝ) ≤ W := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr (NeZero.ne W)
  have hcolA : ∀ k, colSq A k = W * (2 * κ) ^ 2 := by
    intro k
    simp [colSq, hAdef, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hκ]
  have hA : ∀ k, κ < Real.sqrt (colSq A k) := by
    intro k
    rw [hcolA k]
    have h1 : (2 * κ) ^ 2 ≤ W * (2 * κ) ^ 2 := by nlinarith [sq_nonneg (2 * κ)]
    have h2 : 2 * κ ≤ Real.sqrt (W * (2 * κ) ^ 2) := by
      have h3 := Real.sqrt_le_sqrt h1
      rwa [Real.sqrt_sq (by linarith)] at h3
    linarith
  have heq := bound_scale hκ A hA (s := 2) (by norm_num)
  have h2A := hinj heq
  have h00 := congrFun (congrFun h2A 0) 0
  simp only [hAdef] at h00
  have : ((2 : ℝ) : ℂ) * ((2 * κ : ℝ) : ℂ) = ((2 * κ : ℝ) : ℂ) := h00
  have hre : (2 : ℝ) * (2 * κ) = 2 * κ := by exact_mod_cast this
  linarith

/-- **A LEARNING WRITE FOLLOWED BY THE BOUND MERGES STATES**, whatever the write. -/
theorem boundStep_not_injective {κ : ℝ} (hκ : 0 < κ) [NeZero W] [NeZero n] (D : Fin W → Fin n → ℂ) :
    ¬ Function.Injective (fun A : Fin W → Fin n → ℂ => bound κ (A + D)) := by
  intro hinj
  apply bound_not_injective (W := W) (n := n) hκ
  intro X Y hXY
  have h := @hinj (X - D) (Y - D) (by simp only [sub_add_cancel]; exact hXY)
  exact sub_left_inj.mp h

/-- **THE HARD RULE IS NOT A FLOW.** The bound is not a time slice of any two-sided flow on the answer couplings. -/
theorem bound_ne_flowTime {κ : ℝ} (hκ : 0 < κ) [NeZero W] [NeZero n] (φ : Flow ℝ (Fin W → Fin n → ℂ)) (t : ℝ) :
    bound (W := W) (n := n) κ ≠ φ t :=
  Foundation.Rung0.noninjectiveBlock_ne_flowTime _ (bound_not_injective hκ) φ t

/-- Nor is any learning write followed by the bound. -/
theorem boundStep_ne_flowTime {κ : ℝ} (hκ : 0 < κ) [NeZero W] [NeZero n] (D : Fin W → Fin n → ℂ)
    (φ : Flow ℝ (Fin W → Fin n → ℂ)) (t : ℝ) : (fun A : Fin W → Fin n → ℂ => bound κ (A + D)) ≠ φ t :=
  Foundation.Rung0.noninjectiveBlock_ne_flowTime _ (boundStep_not_injective hκ D) φ t

/-! ## The soft gain -/

/-- THE SOFT GAIN with exponent `p`: a unit whose answer column has norm `r` makes its learning write at
`max 0 (1 - (r / κ)^p)` of the full rate. -/
noncomputable def softGain (p : ℕ) (κ r : ℝ) : ℝ := max 0 (1 - (r / κ) ^ p)

theorem softGain_nonneg (p : ℕ) (κ r : ℝ) : 0 ≤ softGain p κ r := le_max_left _ _

theorem softGain_le_one (p : ℕ) {κ r : ℝ} (hκ : 0 < κ) (hr : 0 ≤ r) : softGain p κ r ≤ 1 := by
  unfold softGain
  apply max_le zero_le_one
  have : 0 ≤ (r / κ) ^ p := pow_nonneg (div_nonneg hr hκ.le) p
  linarith

/-- Below the bound the gain is exactly `1 - (r / κ)^p`: the soft rule slows every unit, not only the full ones. -/
theorem softGain_eq (p : ℕ) {κ r : ℝ} (hκ : 0 < κ) (hr0 : 0 ≤ r) (hr : r ≤ κ) :
    softGain p κ r = 1 - (r / κ) ^ p := by
  unfold softGain
  apply max_eq_right
  have h1 : r / κ ≤ 1 := (div_le_one hκ).mpr hr
  have h0 : 0 ≤ r / κ := div_nonneg hr0 hκ.le
  have : (r / κ) ^ p ≤ 1 := pow_le_one₀ h0 h1
  linarith

/-- At or above the bound the gain is 0: the unit stops learning answers. -/
theorem softGain_eq_zero (p : ℕ) {κ r : ℝ} (hκ : 0 < κ) (hr : κ ≤ r) : softGain p κ r = 0 := by
  unfold softGain
  apply max_eq_left
  have h1 : 1 ≤ r / κ := (one_le_div hκ).mpr hr
  have : 1 ≤ (r / κ) ^ p := one_le_pow₀ h1
  linarith

/-! ## The soft rule in discrete time -/

/-- **THE SOFT STEP'S ARITHMETIC.** A column of norm `r ≤ κ`, written at its gain by a write of size at most `κ / p`,
reaches at most `κ` (Bernoulli: `1 - x^p ≤ p (1 - x)`). -/
theorem soft_core {p : ℕ} (hp : 1 ≤ p) {κ r d : ℝ} (hκ : 0 < κ) (hr0 : 0 ≤ r) (hr : r ≤ κ) (hd : d ≤ κ / p) :
    r + softGain p κ r * d ≤ κ := by
  rw [softGain_eq p hκ hr0 hr]
  have hx0 : 0 ≤ r / κ := div_nonneg hr0 hκ.le
  have hx1 : r / κ ≤ 1 := (div_le_one hκ).mpr hr
  have hbern : 1 + (p : ℝ) * (r / κ - 1) ≤ (r / κ) ^ p := one_add_mul_sub_le_pow (by linarith) p
  have hg0 : 0 ≤ 1 - (r / κ) ^ p := by
    have := pow_le_one₀ (n := p) hx0 hx1
    linarith
  have hp' : (0 : ℝ) < p := by exact_mod_cast hp
  have h3 : 0 ≤ κ / p := div_nonneg hκ.le hp'.le
  have hstep1 : (1 - (r / κ) ^ p) * d ≤ (1 - (r / κ) ^ p) * (κ / p) := mul_le_mul_of_nonneg_left hd hg0
  have h2 : 1 - (r / κ) ^ p ≤ p * (1 - r / κ) := by linarith
  have hstep2 : (1 - (r / κ) ^ p) * (κ / p) ≤ (p * (1 - r / κ)) * (κ / p) := mul_le_mul_of_nonneg_right h2 h3
  have hval : r + (p * (1 - r / κ)) * (κ / p) = κ := by
    field_simp
    ring
  linarith

/-- **ONE SOFT STEP KEEPS THE BOUND.** In any complex normed space, a column within `κ` plus a write of size at most
`κ / p` made at the column's gain is within `κ`. -/
theorem soft_step_le {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E] {p : ℕ} (hp : 1 ≤ p) {κ : ℝ}
    (hκ : 0 < κ) (a Δ : E) (ha : ‖a‖ ≤ κ) (hΔ : ‖Δ‖ ≤ κ / p) :
    ‖a + ((softGain p κ ‖a‖ : ℝ) : ℂ) • Δ‖ ≤ κ := by
  calc ‖a + ((softGain p κ ‖a‖ : ℝ) : ℂ) • Δ‖ ≤ ‖a‖ + ‖((softGain p κ ‖a‖ : ℝ) : ℂ) • Δ‖ := norm_add_le _ _
    _ = ‖a‖ + softGain p κ ‖a‖ * ‖Δ‖ := by
        rw [norm_smul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (softGain_nonneg p κ _)]
    _ ≤ κ := soft_core hp hκ (norm_nonneg a) ha hΔ

/-- `1 - x^p ≥ p x^(p-1) (1 - x)` on `[0, 1]`. -/
theorem one_sub_pow_ge {x : ℝ} (hx0 : 0 ≤ x) (hx1 : x ≤ 1) (p : ℕ) :
    p * x ^ (p - 1) * (1 - x) ≤ 1 - x ^ p := by
  have hgeom : (∑ i ∈ range p, x ^ i) * (1 - x) = 1 - x ^ p := by
    have h := geom_sum_mul x p
    calc (∑ i ∈ range p, x ^ i) * (1 - x) = -((∑ i ∈ range p, x ^ i) * (x - 1)) := by ring
      _ = 1 - x ^ p := by rw [h]; ring
  have hsum : (p : ℝ) * x ^ (p - 1) ≤ ∑ i ∈ range p, x ^ i := by
    have hle : ∀ i ∈ range p, x ^ (p - 1) ≤ x ^ i := fun i hi =>
      pow_le_pow_of_le_one hx0 hx1 (Nat.le_sub_one_of_lt (Finset.mem_range.mp hi))
    calc (p : ℝ) * x ^ (p - 1) = ∑ _i ∈ range p, x ^ (p - 1) := by simp
      _ ≤ ∑ i ∈ range p, x ^ i := Finset.sum_le_sum hle
  rw [← hgeom]
  exact mul_le_mul_of_nonneg_right hsum (by linarith)

/-- **κ / p IS SHARP.** For every `c > 1 / p` there is a column norm `r < κ` that a write of size `c κ` along the
column, made at the gain, takes above `κ`. -/
theorem soft_step_sharp {p : ℕ} (hp : 1 ≤ p) {κ c : ℝ} (hκ : 0 < κ) (hc : 1 / p < c) :
    ∃ r : ℝ, 0 ≤ r ∧ r < κ ∧ κ < r + softGain p κ r * (c * κ) := by
  have hp' : (0 : ℝ) < p := by exact_mod_cast hp
  have hp1 : (1 : ℝ) ≤ p := by exact_mod_cast hp
  have hcp : 1 < c * p := by rwa [div_lt_iff₀ hp'] at hc
  have hc0 : 0 < c := by
    have : (0 : ℝ) < 1 / p := by positivity
    linarith
  have hcp0 : 0 < c * p := by positivity
  set ε : ℝ := (1 - 1 / (c * p)) / (2 * p) with hε
  have hinv : 1 / (c * p) < 1 := by rw [div_lt_one hcp0]; exact hcp
  have hinv0 : 0 < 1 / (c * p) := by positivity
  have hε0 : 0 < ε := by rw [hε]; apply div_pos <;> linarith
  have h2pε : 2 * p * ε = 1 - 1 / (c * p) := by rw [hε]; field_simp
  have hpε : p * ε < 1 / 2 := by nlinarith
  have hε1 : ε < 1 / 2 := by nlinarith
  set x : ℝ := 1 - ε with hx
  have hx0 : 0 ≤ x := by rw [hx]; linarith
  have hx1 : x ≤ 1 := by rw [hx]; linarith
  refine ⟨x * κ, by positivity, by nlinarith, ?_⟩
  have hxk : x * κ / κ = x := by field_simp
  rw [softGain_eq p hκ (by positivity) (by nlinarith), hxk]
  -- κ < x κ + (1 - x^p) c κ  ⟸  ε < c (1 - x^p)
  have hge := one_sub_pow_ge hx0 hx1 p
  have hbern : 1 + ((p - 1 : ℕ) : ℝ) * (x - 1) ≤ x ^ (p - 1) := one_add_mul_sub_le_pow (by linarith) (p - 1)
  have hcast : ((p - 1 : ℕ) : ℝ) = p - 1 := by rw [Nat.cast_sub hp]; simp
  rw [hcast] at hbern
  have hy : 1 - (p - 1) * ε ≤ x ^ (p - 1) := by rw [hx] at hbern; nlinarith
  have hy0 : 0 ≤ 1 - (p - 1) * ε := by nlinarith
  -- c (1 - x^p) ≥ c p x^(p-1) ε ≥ c p (1 - (p - 1) ε) ε ≥ c p (1 - p ε) ε = ((c p + 1) / 2) ε > ε
  have h1 : c * (p * (1 - (p - 1) * ε) * ε) ≤ c * (1 - x ^ p) := by
    apply mul_le_mul_of_nonneg_left _ hc0.le
    have h1x : 1 - x = ε := by rw [hx]; ring
    calc (p : ℝ) * (1 - (p - 1) * ε) * ε ≤ p * x ^ (p - 1) * ε := by
          apply mul_le_mul_of_nonneg_right _ hε0.le
          exact mul_le_mul_of_nonneg_left hy hp'.le
      _ = p * x ^ (p - 1) * (1 - x) := by rw [h1x]
      _ ≤ 1 - x ^ p := hge
  have h2 : c * p * (1 - p * ε) = (c * p + 1) / 2 := by
    have : c * p * (2 * p * ε) = c * p - 1 := by
      rw [h2pε]; field_simp
    nlinarith
  have h3 : ε < c * (p * (1 - (p - 1) * ε) * ε) := by
    have : c * p * (1 - p * ε) ≤ c * p * (1 - (p - 1) * ε) := by
      apply mul_le_mul_of_nonneg_left _ hcp0.le
      nlinarith
    have h4 : 1 < c * p * (1 - (p - 1) * ε) := by nlinarith
    nlinarith
  nlinarith

/-! ## The soft rule in continuous time -/

/-- **THE FENCE.** A function that starts at most `c`, and whose right derivative is at most 0 wherever it is above
`c`, stays at most `c`. -/
theorem fence_of_flat_outside {f f' : ℝ → ℝ} {T c : ℝ} (hf : ContinuousOn f (Icc 0 T))
    (hf' : ∀ x ∈ Ico 0 T, HasDerivWithinAt f (f' x) (Ici x) x) (h0 : f 0 ≤ c)
    (hflat : ∀ x ∈ Ico 0 T, c < f x → f' x ≤ 0) : ∀ x ∈ Icc 0 T, f x ≤ c := by
  intro x hx
  have hx0 : 0 ≤ x := hx.1
  have key : ∀ ε > 0, f x ≤ c + ε * (1 + x) := by
    intro ε hε
    have hB : ∀ y, HasDerivAt (fun y => c + ε * (1 + y)) ε y := by
      intro y
      have h := (((hasDerivAt_id y).const_add 1).const_mul ε).const_add c
      simpa using h
    refine image_le_of_deriv_right_lt_deriv_boundary (B' := fun _ => ε) hf hf' ?_ hB ?_ hx
    · show f 0 ≤ c + ε * (1 + 0)
      linarith
    · intro y hy hfy
      have hy0 : 0 ≤ y := hy.1
      have hgt : c < f y := by rw [hfy]; nlinarith
      have := hflat y hy hgt
      show f' y < ε
      linarith
  rcases le_or_gt (f x) c with h | h
  · exact h
  · exfalso
    have h1x : 0 < 1 + x := by linarith
    have hpos : 0 < (f x - c) / (2 * (1 + x)) := div_pos (by linarith) (by linarith)
    have := key _ hpos
    have hval : (f x - c) / (2 * (1 + x)) * (1 + x) = (f x - c) / 2 := by
      field_simp
    linarith

/-- **THE SOFT FLOW KEEPS THE BOUND, FOR ANY WRITE.** An answer column that learns as `da/dt = g_p(a) v(t)` (the soft
gain times any write signal `v`) stays within `κ` at every time if it starts within it. -/
theorem soft_flow_keeps_bound {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F] (p : ℕ) {κ T : ℝ}
    (hκ : 0 < κ) {a v : ℝ → F} (hcont : ContinuousOn a (Icc 0 T))
    (hflow : ∀ t ∈ Ico 0 T, HasDerivWithinAt a (softGain p κ ‖a t‖ • v t) (Ici t) t)
    (h0 : ‖a 0‖ ≤ κ) : ∀ t ∈ Icc 0 T, ‖a t‖ ≤ κ := by
  have hfence := fence_of_flat_outside (f := fun t => ‖a t‖ ^ 2)
    (f' := fun t => 2 * inner ℝ (a t) (softGain p κ ‖a t‖ • v t)) (T := T) (c := κ ^ 2)
    (hcont.norm.pow 2) (fun t ht => (hflow t ht).norm_sq)
    (by
      have := norm_nonneg (a 0)
      show ‖a 0‖ ^ 2 ≤ κ ^ 2
      nlinarith)
    (fun t _ hgt => by
      have hnorm : κ < ‖a t‖ := by
        by_contra h
        have h' : ‖a t‖ ≤ κ := not_lt.mp h
        have : ‖a t‖ ^ 2 ≤ κ ^ 2 := by nlinarith [norm_nonneg (a t)]
        exact absurd hgt (not_lt.mpr this)
      show 2 * inner ℝ (a t) (softGain p κ ‖a t‖ • v t) ≤ 0
      rw [softGain_eq_zero p hκ hnorm.le]
      simp)
  intro t ht
  have h := hfence t ht
  have h' : ‖a t‖ ^ 2 ≤ κ ^ 2 := h
  nlinarith [norm_nonneg (a t)]

/-! ## The organism's steps -/

/-- Unit `k`'s answer column as a vector of `ℂ^W`. -/
noncomputable def col (A : Fin W → Fin n → ℂ) (k : Fin n) : EuclideanSpace ℂ (Fin W) :=
  WithLp.toLp 2 (fun j => A j k)

theorem norm_col (A : Fin W → Fin n → ℂ) (k : Fin n) : ‖col A k‖ = Real.sqrt (colSq A k) := by
  rw [EuclideanSpace.norm_eq]
  rfl

/-- THE SOFT WRITE (the reserve form of DESIGN 11.215): unit `k` adds the learning write `D`'s column to its answer
column at its own gain. -/
noncomputable def softWrite (p : ℕ) (κ : ℝ) (D : Fin W → Fin n → ℂ) (A : Fin W → Fin n → ℂ) :
    Fin W → Fin n → ℂ :=
  fun j k => A j k + ((softGain p κ (Real.sqrt (colSq A k)) : ℝ) : ℂ) * D j k

theorem col_softWrite (p : ℕ) (κ : ℝ) (D A : Fin W → Fin n → ℂ) (k : Fin n) :
    col (softWrite p κ D A) k = col A k + ((softGain p κ (Real.sqrt (colSq A k)) : ℝ) : ℂ) • col D k := by
  have h : (fun j => softWrite p κ D A j k)
      = (fun j => A j k) + ((softGain p κ (Real.sqrt (colSq A k)) : ℝ) : ℂ) • (fun j => D j k) := by
    funext j
    simp [softWrite]
  unfold col
  rw [h, WithLp.toLp_add, WithLp.toLp_smul]

/-- **A SOFT WRITE KEEPS THE BOUND** when each of its columns is at most `κ / p`. -/
theorem keeps_bound_soft {p : ℕ} (hp : 1 ≤ p) {κ : ℝ} (hκ : 0 < κ) (D : Fin W → Fin n → ℂ)
    (hD : ∀ k, Real.sqrt (colSq D k) ≤ κ / p) : KeepsBound κ (softWrite p κ D) := by
  intro A hA k
  rw [← norm_col, col_softWrite]
  have h := soft_step_le hp hκ (col A k) (col D k) (by rw [norm_col]; exact hA k) (by rw [norm_col]; exact hD k)
  rw [norm_col] at h
  exact h

/-- **ANY SCHEDULE OF SOFT WRITES.** Whichever steps write softly (each write's columns at most `κ / p`) and whichever
leave the block alone, every column stays within `κ`. -/
theorem soft_bounded_any_schedule {p : ℕ} (hp : 1 ≤ p) {κ : ℝ} (hκ : 0 < κ) (σ : ℕ → Bool)
    (D : ℕ → Fin W → Fin n → ℂ) (hD : ∀ i k, Real.sqrt (colSq (D i) k) ≤ κ / p) (A0 : Fin W → Fin n → ℂ)
    (h0 : ∀ k, Real.sqrt (colSq A0 k) ≤ κ) :
    ∀ N k, Real.sqrt (colSq (traj (fun i A => if σ i then softWrite p κ (D i) A else A) A0 N) k) ≤ κ := by
  refine bounded_forever _ (fun i A hA k => ?_) A0 h0
  by_cases h : σ i
  · simp only [h, if_true]
    exact keeps_bound_soft hp hκ (D i) (hD i) A hA k
  · simp only [h]
    exact hA k

/-- **THE ORGANISM'S READ, CERTIFIED AT EVERY TRAINING LENGTH UNDER THE SOFT RULE.** With κ = 2, p = 2 and learning
writes of at most 1 per answer column, at the organism's measured inputs (MouthCapture.organism_held_out: winner power
at least 7.35, mouth norm at most 12, key currents at most 4), every unit is held out of every such recall, at every
step. -/
theorem organism_soft_held_out_every_step {P r rt : ℝ} (σ : ℕ → Bool) (D : ℕ → Fin W → Fin n → ℂ)
    (hD : ∀ i k, Real.sqrt (colSq (D i) k) ≤ 1) (A0 : Fin W → Fin n → ℂ) (h0 : ∀ k, Real.sqrt (colSq A0 k) ≤ 2)
    (N : ℕ) (k : Fin n) (m : Fin W → ℂ) (key : ℂ)
    (hP : 735 / 100 ≤ P) (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hr : 0 ≤ r)
    (hss : ‖key + mouthDrive (traj (fun i A => if σ i then softWrite 2 2 (D i) A else A) A0 N) m k‖
      = DrivenLighting.phi (winnerInhibition P (2 * (526 / 1000) ^ 2)) r)
    (hM : Real.sqrt (powerSq m) ≤ 12) (hkey : ‖key‖ ≤ 4) : r ≤ rt := by
  have hsteps : ∀ i, KeepsBound 2 ((fun i A => if σ i then softWrite 2 2 (D i) A else A) i) := by
    intro i A hA k
    by_cases h : σ i
    · simp only [h, if_true]
      have hD' : ∀ k, Real.sqrt (colSq (D i) k) ≤ (2 : ℝ) / ((2 : ℕ) : ℝ) := by
        intro k
        rw [show (2 : ℝ) / ((2 : ℕ) : ℝ) = 1 by norm_num]
        exact hD i k
      exact keeps_bound_soft (by norm_num) (by norm_num) (D i) hD' A hA k
    · simp only [h]
      exact hA k
  exact organism_held_out_every_step _ hsteps A0 h0 N k m key hP hrt0 hrt hr hss hM hkey

/-! ## Bounded theorem-graph surface -/

def node_bound_ne_flowTime : NodeMeta :=
  { decl := ``bound_ne_flowTime, rung := 0, kind := .proven, root := .mathematics,
    title := "The hard answer bound merges distinct blocks, so it is not a time slice of any two-sided flow on the answer couplings: a hybrid projection step",
    paper := "SoftAnswerBound.lean; NormalizationFlowObstruction.lean" }

def node_boundStep_ne_flowTime : NodeMeta :=
  { decl := ``boundStep_ne_flowTime, rung := 0, kind := .proven, root := .mathematics,
    title := "Any learning write followed by the hard answer bound is not a time slice of any two-sided flow",
    paper := "SoftAnswerBound.lean; NormalizationFlowObstruction.lean" }

def node_soft_core : NodeMeta :=
  { decl := ``soft_core, rung := 0, kind := .proven, root := .mathematics,
    title := "A column of norm r <= kappa written at the soft gain 1 - (r/kappa)^p by a write of size at most kappa/p reaches at most kappa (Bernoulli)",
    paper := "SoftAnswerBound.lean" }

def node_soft_step_sharp : NodeMeta :=
  { decl := ``soft_step_sharp, rung := 0, kind := .proven, root := .mathematics,
    title := "kappa/p is sharp: for every c > 1/p some column within kappa, written at the soft gain by a write of size c kappa along itself, leaves the bound",
    paper := "SoftAnswerBound.lean" }

def node_fence_of_flat_outside : NodeMeta :=
  { decl := ``fence_of_flat_outside, rung := 0, kind := .proven, root := .mathematics,
    title := "A function that starts at most c, with right derivative at most 0 wherever it is above c, stays at most c",
    paper := "SoftAnswerBound.lean" }

def node_soft_flow_keeps_bound : NodeMeta :=
  { decl := ``soft_flow_keeps_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "An answer column learning as da/dt = (1 - (|a|/kappa)^p)_+ v(t) stays within kappa for any write signal v: the bound is a property of the flow, with no projection",
    paper := "SoftAnswerBound.lean" }

def node_keeps_bound_soft : NodeMeta :=
  { decl := ``keeps_bound_soft, rung := 0, kind := .proven, root := .mathematics,
    title := "On the answer couplings, a soft write whose columns are each at most kappa/p keeps every column within kappa",
    paper := "SoftAnswerBound.lean; AnswerHomeostasis.lean" }

def node_soft_bounded_any_schedule : NodeMeta :=
  { decl := ``soft_bounded_any_schedule, rung := 0, kind := .proven, root := .mathematics,
    title := "Whichever steps write softly (each write at most kappa/p per column), every answer column stays within kappa at every step",
    paper := "SoftAnswerBound.lean; AnswerHomeostasis.lean" }

def node_organism_soft_held_out_every_step : NodeMeta :=
  { decl := ``organism_soft_held_out_every_step, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.215 reserve form (the soft write gain, p = 2, kappa = 2): NOT built in organism.py; writes of at most 1 per answer column are an unmeasured input",
                "receipt: DESIGN 11.214 recall trace of C1's trained organism: winner power at least 7.35 through 95% of recalls, mouth norm at most 11.92; key_currents.py: filler key currents at most 4"],
    title := "Under the soft answer gain (kappa = 2, p = 2) with learning writes of at most 1 per column, no slot unit can be lit by the mouth at any training length, at the organism's measured inputs",
    paper := "SoftAnswerBound.lean; AnswerHomeostasis.lean; MouthCapture.lean; v15/DESIGN.md 11.215" }

end Foundation.Rung0.SoftAnswerBound
