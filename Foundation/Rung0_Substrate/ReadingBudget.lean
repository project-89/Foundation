/-
Rung 0 (a substrate design, stated over its own representation) — THE AS-BUILT COST OF READING FAR BACK: A DELTA-RULE
ROW CLOSES ITS MEAN MATCH ON A CONTEXT AT RATE eta s^2 PER CONSISTENT WRITE, SO THE WRITES IT NEEDS SCALE AS
1/(eta s^2); IN BANKREADINGHORIZON'S KERNEL EACH DOUBLING OF THE DEPTH MULTIPLIES THEM BY AT LEAST max(2, 4^a): NEVER
LESS THAN THE PASSIVE STORAGE BOUND'S 2, AND MORE ABOVE a = 1/2; THE POOLED READING'S BAND WEIGHTS SET s^2 AS A WEIGHTED
MEAN OF THE BANDS' SHARES.

DESIGN 11.188, 11.191: 64 back the slow bands still name the context, but its share of the reading's power fell by a
factor 3-4.5 from 32 back (as 11.188 reports it; 0.061-0.080 to 0.010-0.026) and the rows did not learn (in runs also
short of registers); MemoryBudget's passive bound (linear in the depth) is not what binds. This file composes the
reading (BankReadingHorizon, PooledReading) with the row.

THE MODEL. At its context's target onset a row `W` meets the unit reading `x = s u + ξ` (`u` the context's unit
direction, `s²` its share of the reading's power, `ξ` the rest: mean zero, no component along `u`, independent of the
row); a consistent write is `W ↦ W + η (t − W·x) x` (`η = 1/2`, target `t = 1` as built). Under the usual independence
assumption the mean match `μ = E[W·x]` follows the least-mean-squares MEAN recursion along `u`, an eigendirection of
eigenvalue `s²`: `μ ↦ μ + x (t − μ)`, `x = η s²` (`matchStep`); from 0, `meanMatch x t k = t (1 − (1 − x)^k)`. To reach
the match `θ` (`0 < θ < t`) a row needs `writesNeeded t θ x = L/(−log(1 − x))`, `L = log(t/(t − θ))`. The drowning law
as an equality is `s²(D) = C D^(−2a)` (`drown`); MemoryBudget's bound is `2 e T D P/(S τ²)` (`storageBudget`). Band `b`
of the pooled reading carries power `w_b`, of which the context holds the share `β_b`; the bands are disjoint blocks of
the reading, so `s² = ∑ w β/∑ w` (`bandShare`). The as-built prior multiplies band `b`'s pooled voice by
`min(1, (lw_b/lw₂)^p)` (organism.py `_read_bells`: `lw` the loss-channel weights, `lw₂` the 1/9 band's, `p` =
read_pool_prior: 1/2 in the pooled arms of 11.152-11.191, 0 the class default), its power by `priorPower`.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `matchStep_iterate`, `meanMatch_zero`, `meanMatch_succ`: from `μ₀` the recursion gives `t − (t − μ₀)(1 − x)^k`; the
  closed form starts at 0 and takes the recursion's step: it IS the recursion's solution from 0.
* `meanMatch_rises`: for `0 < x ≤ 1`, `t ≥ 0` the match never falls, stays at most `t` and tends to `t`;
  `meanMatch_ge_iff`: for `t > 0` it reaches `θ` after `k` writes iff `(1 − x)^k ≤ 1 − θ/t`.
* `writesNeeded_iff` (THE EXACT THRESHOLD): for `0 < θ < t`, `0 < x < 1`, `k` writes reach `θ` iff `k ≥ writesNeeded`
  (so the least number of writes is `⌈writesNeeded⌉`).
* `writesNeeded_bounds` (THE SHARE SETS THE COST): `L (1 − x)/x ≤ writesNeeded ≤ L/x`, from `x ≤ −log(1 − x) ≤
  x/(1 − x)` (`neg_log_one_sub_bounds`): the writes scale as `1/(η s²)`. `writesNeeded_pos`, `writesNeeded_anti`:
  positive, and never more for a larger share.
* `writesNeeded_div`: for `c ≥ 1`, `c W(x) ≤ W(x/c) ≤ c/(1 − x) W(x)` (`neg_log_div_le`: `log` is concave);
  `writesNeeded_mul`: a share `c ≥ 1` times larger needs at most `1/c` of the writes.
* `depth_cost` (THE DEPTH LAW): under `s² = C D^(−2a)`, reading `r ≥ 1` times as far back costs between `r^(2a)` and
  `r^(2a)/(1 − η s²(D))` times the writes; `depth_double`: a doubling costs at least `4^a` times (4 at `a = 1`).
* `storageBudget_double`, `reading_vs_storage` (THE CRITICAL EXPONENT): the passive bound doubles with the depth;
  `4^a ≤ 2`, `= 2`, `> 2` iff `a ≤`, `=`, `> 1/2`. `reading_outgrows_storage`: for `a > 1/2` a doubling more than
  doubles the writes; when `4^a < 2 (1 − η s²)` it less than doubles them. So above `a = 1/2` (BankReadingHorizon's
  critical exponent) the reading outgrows storage, and in the equality model `a = 1/2` is the one exponent at which
  both cost the same per doubling (up to `1/(1 − η s²)`); below `1/2` the kernel's share is not `D^(−2a)` (SCOPE).
* Part C′, BankReadingHorizon's kernel restated (`powerKernel`, `kernelShare`). `share_double` (THE KERNEL'S DOUBLING):
  for `a ≥ 0`, `D ≥ 1` the oldest item's share at least halves when the depth doubles and falls at least by `4^a`
  (`kernel_sum_double`, pairing the sum's terms; helpers `powerKernel_double`, `powerKernel_nonneg`, `powerKernel_anti`,
  `kernel_sum_mono`, `kernelShare_pos`). `kernel_depth_cost`: so a doubling multiplies the writes by at least
  `max(2, 4^a)`, with no equality model. `kernel_reading_vs_storage`: IN THE KERNEL, READING NEVER COSTS LESS THAN
  STORAGE PER DOUBLING (at least twice the writes, where the passive bound exactly doubles), and more for `a > 1/2`.
* `share_two_mono`: scaling the slow group's pooled power up never lowers the share iff `β_fast ≤ β_slow`;
  `bandShare_reweight_ge` (CHEBYSHEV): factors `k_b > 0` ordered like the shares never lower it.
  `restored_share_iff` (THE EXACT CRITERION): taking a prior off never lowers the share iff the power it gives back
  carries the context at least at the share with the prior on.
* `priorPower_zero_half`: `p = 0` leaves each band's power, `p = 1/2` multiplies it by `min(1, lw_b/lw₂)`.
  `prior_lever`: if each band quieter than the 1/9 band carries at least the context share of every band read louder,
  taking the prior off never lowers `s²`, and `W(η s²₀) ≤ (s²_½/s²₀) W(η s²_½)`. (Slow shares above the fast
  ones alone do not suffice: the slowest band gets the largest factor; `restored_share_iff` is exact.)
* `as_built_cost`: with `η = 1/2` and `0 < s²₆₄ ≤ s²₃₂/3` (the least factor 11.188 reports), a row's mean match 64
  back needs at least three times the consistent writes it needs 32 back.
* Helpers: `log_gap_pos` (`L > 0` for `0 < θ < t`), `two_rpow_two_mul` (`2^(2a) = 4^a`).

SCOPE (what is NOT shown): the LMS MEAN recursion is the model, not derived from a probability space: it needs the
independence assumption, the rest `ξ` of mean zero and `u` an eigendirection of the readings' correlation. As built the
pooled reading is non-negative (floored deviations), so the readings share a mean part, which 11.188's share (the
between-context power) leaves out and which a row also learns, matching every context: not modelled. The law is about
the match's mean, not its noise: at a fixed step a row's resting signal-to-noise stays bounded however many the writes
(RowAveraging.snr_fixed: `s² (2 − η)/(η σ²)` in its model), so a mean at `θ` need not make a reliable row. `meanMatch`
is a closed form, `writesNeeded` a definition, `θ` a parameter. One row with consistent writes on one context: filing
churn (a home's writes spanning several contexts, as the organism's do) and failures (written toward −1 as built) break
it, and the falling row match of 11.188's 64-back runs (confounded by register capacity) lies outside it
(`meanMatch_rises`). The shares and their ratios are measurements (11.188), entering only as hypotheses (11.188 reports
the factor as 3-4.5; its two ranges' extremes alone would allow 2.3). The drowning law is BankReadingHorizon's bound
`s² ≤ D^(−2a)` taken as an equality, the kernel `t^(−a)`'s scaling only above `a = 1/2`: below it the oldest of `D`
keeps between `(1 − 2a)/D` and `1/D` (share_powerKernel_ge, share_le_inv_of_antitoneOn), about `1/(D log D)` at `1/2`
(share_critical_ge/le), and the kernel's share at least halves with each doubling whatever `a` (`share_double`), so
the second half of `reading_outgrows_storage` is the equality model's, not the kernel's: in the kernel a doubling never
less than doubles the writes (`kernel_reading_vs_storage`). The kernel is BankReadingHorizon's idealization (one item
per slot, each struck once, no noise); the write gate, the floor and the pools change which items strike and how they
are read. Part D's share
is the pooled-power-weighted mean of the bands' shares; the pool constant `σ_p`, the pooled reading's floor and the slow
averages are not modelled, and whether `prior_lever`'s band ordering holds as built is a measurement (offline, prior 0
multiplied the share by 2-4; 11.191 tests the organism). Nothing here says the organism learns at this rate.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.ReadingBudget

open Foundation.Meta
open Filter
open scoped Topology

/-! ## Part A — the row's mean match (the LMS mean recursion along the context) -/

/-- One consistent write's step of the row's mean match along its context: `μ ↦ μ + x (t − μ)`, `x = η s²`. -/
def matchStep (x t μ : ℝ) : ℝ := μ + x * (t - μ)

/-- The closed form from `μ₀ = 0`: the mean match after `k` consistent writes, `t (1 − (1 − x)^k)`. -/
def meanMatch (x t : ℝ) (k : ℕ) : ℝ := t * (1 - (1 - x) ^ k)

/-- **THE RECURSION'S SOLUTION.** From any start `μ₀`, `k` steps give `t − (t − μ₀)(1 − x)^k`. -/
theorem matchStep_iterate (x t μ₀ : ℝ) (k : ℕ) : (matchStep x t)^[k] μ₀ = t - (t - μ₀) * (1 - x) ^ k := by
  induction k with
  | zero => simp
  | succ k ih => rw [Function.iterate_succ_apply', ih]; unfold matchStep; ring

/-- The closed form starts at 0 (and is `matchStep_iterate` at `μ₀ = 0`). -/
theorem meanMatch_zero (x t : ℝ) : meanMatch x t 0 = 0 := by simp [meanMatch]

/-- The closed form takes the recursion's step. -/
theorem meanMatch_succ (x t : ℝ) (k : ℕ) : meanMatch x t (k + 1) = matchStep x t (meanMatch x t k) := by
  unfold meanMatch matchStep; ring

/-- **THE MATCH RISES TO ITS TARGET.** For `0 < x ≤ 1`, `t ≥ 0` the mean match never falls, stays at most `t`, and
tends to `t`. -/
theorem meanMatch_rises {x t : ℝ} (hx0 : 0 < x) (hx1 : x ≤ 1) (ht : 0 ≤ t) :
    Monotone (meanMatch x t) ∧ (∀ k, meanMatch x t k ≤ t) ∧ Tendsto (meanMatch x t) atTop (𝓝 t) := by
  have hq0 : 0 ≤ 1 - x := by linarith
  have hq1 : 1 - x < 1 := by linarith
  refine ⟨fun m n hmn => ?_, fun k => ?_, ?_⟩
  · unfold meanMatch; exact mul_le_mul_of_nonneg_left (by linarith [pow_le_pow_of_le_one hq0 hq1.le hmn]) ht
  · unfold meanMatch; nlinarith [mul_nonneg ht (pow_nonneg hq0 k)]
  · have h := ((tendsto_pow_atTop_nhds_zero_of_lt_one hq0 hq1).const_sub 1).const_mul t
    rw [sub_zero, mul_one] at h
    exact h

/-- **WHEN THE MATCH REACHES θ.** For `t > 0`, `k` writes bring it to `θ` exactly when `(1 − x)^k ≤ 1 − θ/t`. -/
theorem meanMatch_ge_iff {x t θ : ℝ} (ht : 0 < t) (k : ℕ) : θ ≤ meanMatch x t k ↔ (1 - x) ^ k ≤ 1 - θ / t := by
  unfold meanMatch
  rw [show 1 - θ / t = (t - θ) / t by rw [sub_div, div_self ht.ne'], le_div_iff₀ ht]
  constructor <;> intro h <;> linarith

/-! ## Part B — the writes a row needs: the share sets the cost -/

/-- The consistent writes a row needs to bring its mean match to `θ` at rate `x`: `log(t/(t − θ))/(−log(1 − x))`
(real; `writesNeeded_iff` makes it the exact threshold for the whole number of writes). -/
noncomputable def writesNeeded (t θ x : ℝ) : ℝ := Real.log (t / (t - θ)) / -Real.log (1 - x)

/-- `L = log(t/(t − θ)) > 0` for `0 < θ < t`. -/
theorem log_gap_pos {t θ : ℝ} (hθ : 0 < θ) (hθt : θ < t) : 0 < Real.log (t / (t - θ)) :=
  Real.log_pos ((one_lt_div (by linarith)).2 (by linarith))

/-- `x ≤ −log(1 − x) ≤ x/(1 − x)` for `x < 1` (`log y ≤ y − 1` at `y = 1 − x` and at `y = 1/(1 − x)`). -/
theorem neg_log_one_sub_bounds {x : ℝ} (hx1 : x < 1) : x ≤ -Real.log (1 - x) ∧ -Real.log (1 - x) ≤ x / (1 - x) := by
  have h1 : 0 < 1 - x := by linarith
  have h := Real.log_le_sub_one_of_pos (inv_pos.2 h1)
  rw [Real.log_inv] at h
  have e : (1 - x)⁻¹ - 1 = x / (1 - x) := by rw [eq_div_iff h1.ne', sub_mul, inv_mul_cancel₀ h1.ne']; ring
  exact ⟨by linarith [Real.log_le_sub_one_of_pos h1], by linarith⟩

/-- The writes are positive. -/
theorem writesNeeded_pos {t θ x : ℝ} (hθ : 0 < θ) (hθt : θ < t) (hx0 : 0 < x) (hx1 : x < 1) :
    0 < writesNeeded t θ x :=
  div_pos (log_gap_pos hθ hθt) (neg_pos.2 (Real.log_neg (by linarith) (by linarith)))

/-- A larger share never needs more writes: for `0 < y ≤ x < 1`, `writesNeeded t θ x ≤ writesNeeded t θ y`. -/
theorem writesNeeded_anti {t θ x y : ℝ} (hθ : 0 < θ) (hθt : θ < t) (hy0 : 0 < y) (hyx : y ≤ x) (hx1 : x < 1) :
    writesNeeded t θ x ≤ writesNeeded t θ y := by
  unfold writesNeeded
  refine div_le_div_of_nonneg_left (log_gap_pos hθ hθt).le (neg_pos.2 (Real.log_neg (by linarith) (by linarith))) ?_
  rw [neg_le_neg_iff]; exact Real.log_le_log (by linarith) (by linarith)

/-- **THE EXACT THRESHOLD.** For `0 < θ < t` and `0 < x < 1`, `k` consistent writes bring the mean match to `θ` exactly
when `k ≥ writesNeeded t θ x`: the least number of writes is `⌈writesNeeded t θ x⌉`. -/
theorem writesNeeded_iff {t θ x : ℝ} (hθ : 0 < θ) (hθt : θ < t) (hx0 : 0 < x) (hx1 : x < 1) (k : ℕ) :
    θ ≤ meanMatch x t k ↔ writesNeeded t θ x ≤ k := by
  have ht : 0 < t := hθ.trans hθt
  have h1 : 0 < 1 - x := by linarith
  have hlog : 0 < -Real.log (1 - x) := neg_pos.2 (Real.log_neg h1 (by linarith))
  rw [meanMatch_ge_iff ht, show 1 - θ / t = (t - θ) / t by rw [sub_div, div_self ht.ne'],
    ← Real.log_le_log_iff (pow_pos h1 k) (div_pos (by linarith) ht), Real.log_pow, writesNeeded,
    div_le_iff₀ hlog, show t / (t - θ) = ((t - θ) / t)⁻¹ by rw [inv_div], Real.log_inv]
  constructor <;> intro h <;> linarith

/-- **THE SHARE SETS THE COST.** For `0 < θ < t` and `0 < x < 1`, `L (1 − x)/x ≤ writesNeeded t θ x ≤ L/x`
(`L = log(t/(t − θ))`): at `x = η s²` the writes scale as `1/(η s²)`, within the factor `1 − x`. -/
theorem writesNeeded_bounds {t θ x : ℝ} (hθ : 0 < θ) (hθt : θ < t) (hx0 : 0 < x) (hx1 : x < 1) :
    Real.log (t / (t - θ)) * (1 - x) / x ≤ writesNeeded t θ x ∧ writesNeeded t θ x ≤ Real.log (t / (t - θ)) / x := by
  have hL := log_gap_pos hθ hθt
  obtain ⟨hlo, hhi⟩ := neg_log_one_sub_bounds hx1
  refine ⟨?_, div_le_div_of_nonneg_left hL.le hx0 hlo⟩
  rw [← div_div_eq_mul_div]; exact div_le_div_of_nonneg_left hL.le (by linarith) hhi

/-! ## Part C — depth, and the critical exponent -/

/-- `−log(1 − x/c) ≤ −log(1 − x)/c` for `x < 1` and `c ≥ 1`: `log` is concave and `log 1 = 0`. -/
theorem neg_log_div_le {x c : ℝ} (hx1 : x < 1) (hc : 1 ≤ c) : -Real.log (1 - x / c) ≤ -Real.log (1 - x) / c := by
  have hc0 : 0 < c := by linarith
  have h := strictConcaveOn_log_Ioi.concaveOn.2 (Set.mem_Ioi.2 (by linarith : (0 : ℝ) < 1 - x))
    (Set.mem_Ioi.2 (one_pos : (0 : ℝ) < 1)) (inv_nonneg.2 hc0.le) (sub_nonneg.2 (inv_le_one_of_one_le₀ hc)) (by ring)
  simp only [smul_eq_mul, Real.log_one, mul_zero, add_zero, mul_one] at h
  rw [show c⁻¹ * (1 - x) + (1 - c⁻¹) = 1 - x / c by ring] at h
  rw [show -Real.log (1 - x) / c = c⁻¹ * -Real.log (1 - x) from div_eq_inv_mul _ _]
  linarith

/-- **A c-FOLD SMALLER SHARE COSTS c TO c/(1 − x) TIMES THE WRITES** (`c ≥ 1`, `0 < x < 1`). -/
theorem writesNeeded_div {t θ x c : ℝ} (hθ : 0 < θ) (hθt : θ < t) (hx0 : 0 < x) (hx1 : x < 1) (hc : 1 ≤ c) :
    c * writesNeeded t θ x ≤ writesNeeded t θ (x / c) ∧
      writesNeeded t θ (x / c) ≤ c / (1 - x) * writesNeeded t θ x := by
  have hc0 : 0 < c := by linarith
  have hxc0 : 0 < x / c := div_pos hx0 hc0
  have hxc1 : x / c < 1 := (div_le_self hx0.le hc).trans_lt hx1
  have hlogc : 0 < -Real.log (1 - x / c) := neg_pos.2 (Real.log_neg (by linarith) (by linarith))
  constructor
  · unfold writesNeeded
    rw [show c * (Real.log (t / (t - θ)) / -Real.log (1 - x)) =
      Real.log (t / (t - θ)) / (-Real.log (1 - x) / c) by rw [div_div_eq_mul_div]; ring]
    exact div_le_div_of_nonneg_left (log_gap_pos hθ hθt).le hlogc (neg_log_div_le hx1 hc)
  · rw [div_mul_eq_mul_div, le_div_iff₀ (by linarith : (0 : ℝ) < 1 - x)]
    calc writesNeeded t θ (x / c) * (1 - x) ≤ Real.log (t / (t - θ)) / (x / c) * (1 - x) :=
          mul_le_mul_of_nonneg_right (writesNeeded_bounds hθ hθt hxc0 hxc1).2 (by linarith)
      _ = c * (Real.log (t / (t - θ)) * (1 - x) / x) := by rw [div_div_eq_mul_div]; ring
      _ ≤ c * writesNeeded t θ x := mul_le_mul_of_nonneg_left (writesNeeded_bounds hθ hθt hx0 hx1).1 hc0.le

/-- **A c-FOLD LARGER SHARE NEEDS AT MOST 1/c OF THE WRITES** (`c ≥ 1`, `0 < x`, `c x < 1`). -/
theorem writesNeeded_mul {t θ x c : ℝ} (hθ : 0 < θ) (hθt : θ < t) (hx0 : 0 < x) (hcx : c * x < 1) (hc : 1 ≤ c) :
    writesNeeded t θ (c * x) ≤ writesNeeded t θ x / c := by
  have hc0 : 0 < c := by linarith
  have h := (writesNeeded_div hθ hθt (mul_pos hc0 hx0) hcx hc).1
  rw [mul_div_cancel_left₀ x hc0.ne'] at h
  rw [le_div_iff₀ hc0]; linarith

/-- The drowning law as an equality: the context's share `C D^(−2a)` at depth `D` (BankReadingHorizon's bound). -/
noncomputable def drown (C a D : ℝ) : ℝ := C * D ^ (-(2 * a))

/-- `2^(2a) = 4^a`. -/
theorem two_rpow_two_mul (a : ℝ) : (2 : ℝ) ^ (2 * a) = (4 : ℝ) ^ a := by
  rw [Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 2), Real.rpow_two]; norm_num

/-- **THE DEPTH LAW.** Under the drowning law as an equality (`C > 0`, `a ≥ 0`), reading `r ≥ 1` times as far back
multiplies a row's writes by at least `r^(2a)` and at most `r^(2a)/(1 − η s²(D))` (for `0 < η s²(D) < 1`): they grow as
`D^(2a)`. -/
theorem depth_cost {t θ η C a D r : ℝ} (hθ : 0 < θ) (hθt : θ < t) (hη : 0 < η) (hC : 0 < C) (ha : 0 ≤ a)
    (hD : 0 < D) (hr : 1 ≤ r) (h1 : η * drown C a D < 1) :
    r ^ (2 * a) * writesNeeded t θ (η * drown C a D) ≤ writesNeeded t θ (η * drown C a (r * D)) ∧
      writesNeeded t θ (η * drown C a (r * D)) ≤
        r ^ (2 * a) / (1 - η * drown C a D) * writesNeeded t θ (η * drown C a D) := by
  have hr0 : 0 < r := by linarith
  have he : η * drown C a (r * D) = η * drown C a D / r ^ (2 * a) := by
    unfold drown; rw [Real.mul_rpow hr0.le hD.le, Real.rpow_neg hr0.le]; ring
  rw [he]
  exact writesNeeded_div hθ hθt (mul_pos hη (mul_pos hC (Real.rpow_pos_of_pos hD _))) h1
    (Real.one_le_rpow hr (by linarith))

/-- **A DOUBLING COSTS AT LEAST 4^a TIMES THE WRITES** (4 as built, `a = 1`). -/
theorem depth_double {t θ η C a D : ℝ} (hθ : 0 < θ) (hθt : θ < t) (hη : 0 < η) (hC : 0 < C) (ha : 0 ≤ a)
    (hD : 0 < D) (h1 : η * drown C a D < 1) :
    (4 : ℝ) ^ a * writesNeeded t θ (η * drown C a D) ≤ writesNeeded t θ (η * drown C a (2 * D)) := by
  have h := (depth_cost hθ hθt hη hC ha hD one_le_two h1).1
  rwa [two_rpow_two_mul] at h

/-- MemoryBudget's passive bound, restated: `B = 2 e T D P/(S τ²)` (`MemoryBudget.budget`). -/
noncomputable def storageBudget (T D S P τ : ℝ) : ℝ := 2 * Real.exp 1 * T * D * P / (S * τ ^ 2)

/-- The passive bound is linear in the depth: twice the depth, twice the bound. -/
theorem storageBudget_double (T D S P τ : ℝ) : storageBudget T (2 * D) S P τ = 2 * storageBudget T D S P τ := by
  unfold storageBudget; ring

/-- **THE CRITICAL EXPONENT.** `4^a ≤ 2` iff `a ≤ 1/2`, `4^a = 2` iff `a = 1/2`, `4^a > 2` iff `a > 1/2`: in the
equality model the reading's least factor per doubling meets the passive bound's 2 at exactly one exponent. -/
theorem reading_vs_storage (a : ℝ) :
    ((4 : ℝ) ^ a ≤ 2 ↔ a ≤ 1 / 2) ∧ ((4 : ℝ) ^ a = 2 ↔ a = 1 / 2) ∧ (2 < (4 : ℝ) ^ a ↔ 1 / 2 < a) := by
  have key : ∀ y z : ℝ, (2 : ℝ) ^ y ≤ 2 ^ z ↔ y ≤ z := fun y z => Real.rpow_le_rpow_left_iff (by norm_num)
  have hle : (4 : ℝ) ^ a ≤ 2 ↔ a ≤ 1 / 2 := by
    have h := key (2 * a) 1
    rw [Real.rpow_one, two_rpow_two_mul] at h; rw [h]; constructor <;> intro h <;> linarith
  have hge : 2 ≤ (4 : ℝ) ^ a ↔ 1 / 2 ≤ a := by
    have h := key 1 (2 * a)
    rw [Real.rpow_one, two_rpow_two_mul] at h; rw [h]; constructor <;> intro h <;> linarith
  refine ⟨hle, ?_, ?_⟩
  · rw [le_antisymm_iff, hle, hge, ← le_antisymm_iff]
  · rw [← not_le, hle, not_le]

/-- **READING OUTGROWS STORAGE ABOVE THE CRITICAL EXPONENT.** Under the drowning law as an equality, for `a > 1/2`
doubling the depth more than doubles the writes a row needs, where the passive bound exactly doubles
(`storageBudget_double`); when `4^a < 2 (1 − η s²(D))` (an exponent below 1/2 and a small enough share) a doubling less
than doubles them: that branch is the equality model's (below 1/2 BankReadingHorizon's kernel is not `D^(−2a)`:
SCOPE). -/
theorem reading_outgrows_storage {t θ η C a D : ℝ} (hθ : 0 < θ) (hθt : θ < t) (hη : 0 < η) (hC : 0 < C)
    (ha : 0 ≤ a) (hD : 0 < D) (h1 : η * drown C a D < 1) :
    (1 / 2 < a → 2 * writesNeeded t θ (η * drown C a D) < writesNeeded t θ (η * drown C a (2 * D))) ∧
      ((4 : ℝ) ^ a < 2 * (1 - η * drown C a D) →
        writesNeeded t θ (η * drown C a (2 * D)) < 2 * writesNeeded t θ (η * drown C a D)) := by
  have hW : 0 < writesNeeded t θ (η * drown C a D) :=
    writesNeeded_pos hθ hθt (mul_pos hη (mul_pos hC (Real.rpow_pos_of_pos hD _))) h1
  have hcost := depth_cost hθ hθt hη hC ha hD one_le_two h1
  rw [two_rpow_two_mul] at hcost
  refine ⟨fun ha2 => ?_, fun h4 => ?_⟩
  · linarith [mul_lt_mul_of_pos_right ((reading_vs_storage a).2.2.2 ha2) hW, hcost.1]
  · have hlt : (4 : ℝ) ^ a / (1 - η * drown C a D) < 2 := by rw [div_lt_iff₀ (by linarith)]; linarith
    linarith [mul_lt_mul_of_pos_right hlt hW, hcost.2]

/-! ## Part C′ — BankReadingHorizon's own kernel: the share at least halves with every doubling -/

section KernelDoubling

open Finset

/-- BankReadingHorizon's power-law kernel, restated: the item `t` back is read at amplitude `t^(−a)`. -/
noncomputable def powerKernel (a : ℝ) (t : ℕ) : ℝ := (t : ℝ) ^ (-a)

/-- BankReadingHorizon's share, restated: the oldest of `D` items holds `k(D)² / ∑_{t=1}^{D} k(t)²` of the normalized
reading's power. -/
noncomputable def kernelShare (k : ℕ → ℝ) (D : ℕ) : ℝ := k D ^ 2 / ∑ t ∈ Icc 1 D, k t ^ 2

/-- `(2m)^(−a) = 2^(−a) m^(−a)`. -/
theorem powerKernel_double (a : ℝ) (m : ℕ) : powerKernel a (2 * m) = (2 : ℝ) ^ (-a) * powerKernel a m := by
  unfold powerKernel; push_cast; exact Real.mul_rpow (by norm_num) (Nat.cast_nonneg m)

/-- The kernel is non-negative. -/
theorem powerKernel_nonneg (a : ℝ) (m : ℕ) : 0 ≤ powerKernel a m := Real.rpow_nonneg (Nat.cast_nonneg m) _

/-- For `a ≥ 0` the kernel never rises with the lag (from lag 1 on). -/
theorem powerKernel_anti {a : ℝ} (ha : 0 ≤ a) {m n : ℕ} (hm : 1 ≤ m) (hmn : m ≤ n) :
    powerKernel a n ≤ powerKernel a m := by
  unfold powerKernel
  exact Real.rpow_le_rpow_of_nonpos (by exact_mod_cast hm) (by exact_mod_cast hmn) (by linarith)

/-- Pairing the terms `2j − 1, 2j`: the sum to `2D` is at least `2 (2^(−a))²` times the sum to `D`. -/
theorem kernel_sum_double {a : ℝ} (ha : 0 ≤ a) (D : ℕ) :
    2 * ((2 : ℝ) ^ (-a)) ^ 2 * ∑ t ∈ Icc 1 D, powerKernel a t ^ 2 ≤ ∑ t ∈ Icc 1 (2 * D), powerKernel a t ^ 2 := by
  induction D with
  | zero => simp
  | succ n ih =>
    rw [show 2 * (n + 1) = 2 * n + 1 + 1 by ring,
      sum_Icc_succ_top (show 1 ≤ 2 * n + 1 + 1 by omega),
      sum_Icc_succ_top (show 1 ≤ 2 * n + 1 by omega),
      sum_Icc_succ_top (show 1 ≤ n + 1 by omega)]
    have e : powerKernel a (2 * n + 1 + 1) = (2 : ℝ) ^ (-a) * powerKernel a (n + 1) := by
      rw [show 2 * n + 1 + 1 = 2 * (n + 1) by ring, powerKernel_double]
    have h1 : powerKernel a (2 * n + 1 + 1) ≤ powerKernel a (2 * n + 1) := powerKernel_anti ha (by omega) (by omega)
    have h0 : 0 ≤ powerKernel a (2 * n + 1 + 1) := powerKernel_nonneg a _
    have hsq : powerKernel a (2 * n + 1 + 1) ^ 2 ≤ powerKernel a (2 * n + 1) ^ 2 := pow_le_pow_left₀ h0 h1 2
    rw [e] at hsq
    rw [e]
    nlinarith [hsq, ih]

/-- The sum to `2D` is at least the sum to `D` (its terms are squares). -/
theorem kernel_sum_mono (a : ℝ) (D : ℕ) :
    ∑ t ∈ Icc 1 D, powerKernel a t ^ 2 ≤ ∑ t ∈ Icc 1 (2 * D), powerKernel a t ^ 2 :=
  sum_le_sum_of_subset_of_nonneg (Icc_subset_Icc le_rfl (by omega)) fun _ _ _ => sq_nonneg _

/-- The kernel's share is positive (`D ≥ 1`). -/
theorem kernelShare_pos (a : ℝ) {D : ℕ} (hD : 1 ≤ D) : 0 < kernelShare (powerKernel a) D := by
  have hk : 0 < powerKernel a D := Real.rpow_pos_of_pos (by exact_mod_cast hD) _
  unfold kernelShare
  exact div_pos (pow_pos hk 2) (lt_of_lt_of_le (pow_pos hk 2)
    (single_le_sum (fun t _ => sq_nonneg (powerKernel a t)) (mem_Icc.2 ⟨hD, le_rfl⟩)))

/-- **THE KERNEL'S DOUBLING.** In the kernel `t^(−a)` with `a ≥ 0` and `D ≥ 1`, the oldest item's share at least halves
when the depth doubles (`2 s²(2D) ≤ s²(D)`) and falls at least by `4^a` (`4^a s²(2D) ≤ s²(D)`): no equality model. -/
theorem share_double {a : ℝ} (ha : 0 ≤ a) {D : ℕ} (hD : 1 ≤ D) :
    2 * kernelShare (powerKernel a) (2 * D) ≤ kernelShare (powerKernel a) D ∧
      (4 : ℝ) ^ a * kernelShare (powerKernel a) (2 * D) ≤ kernelShare (powerKernel a) D := by
  have hS : 0 < ∑ t ∈ Icc 1 D, powerKernel a t ^ 2 := by
    refine lt_of_lt_of_le ?_ (single_le_sum (fun t _ => sq_nonneg (powerKernel a t))
      (mem_Icc.2 ⟨le_rfl, hD⟩))
    unfold powerKernel; simp
  have hS2 := kernel_sum_mono a D
  have hSd := kernel_sum_double ha D
  have hc : 0 < (2 : ℝ) ^ (-a) := Real.rpow_pos_of_pos (by norm_num) _
  have h4 : (4 : ℝ) ^ a * ((2 : ℝ) ^ (-a)) ^ 2 = 1 := by
    rw [show (4 : ℝ) = 2 ^ (2 : ℝ) by norm_num, ← Real.rpow_mul (by norm_num), Real.rpow_neg (by norm_num),
      inv_pow, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    push_cast; rw [mul_comm a 2]; exact mul_inv_cancel₀ (Real.rpow_pos_of_pos (by norm_num) _).ne'
  unfold kernelShare
  rw [powerKernel_double, mul_pow]
  set S := ∑ t ∈ Icc 1 D, powerKernel a t ^ 2
  set S2 := ∑ t ∈ Icc 1 (2 * D), powerKernel a t ^ 2
  set c := ((2 : ℝ) ^ (-a)) ^ 2
  set k := powerKernel a D ^ 2
  have hk : 0 ≤ k := sq_nonneg _
  have hc0 : 0 < c := pow_pos hc 2
  have hS2pos : 0 < S2 := lt_of_lt_of_le hS hS2
  constructor
  · rw [← mul_div_assoc, div_le_div_iff₀ hS2pos hS]
    nlinarith [mul_le_mul_of_nonneg_left hSd hk]
  · rw [← mul_div_assoc, ← mul_assoc, h4, one_mul, div_le_div_iff₀ hS2pos hS]
    nlinarith [mul_le_mul_of_nonneg_left hS2 hk]

/-- **THE DEPTH LAW IN THE KERNEL ITSELF.** In BankReadingHorizon's kernel (`a ≥ 0`, `D ≥ 1`; no equality model),
doubling the depth multiplies the consistent writes a delta-rule row's mean match needs by at least `max(2, 4^a)`. -/
theorem kernel_depth_cost {t θ η a : ℝ} {D : ℕ} (hθ : 0 < θ) (hθt : θ < t) (hη : 0 < η) (ha : 0 ≤ a) (hD : 1 ≤ D)
    (h1 : η * kernelShare (powerKernel a) D < 1) :
    max 2 ((4 : ℝ) ^ a) * writesNeeded t θ (η * kernelShare (powerKernel a) D) ≤
      writesNeeded t θ (η * kernelShare (powerKernel a) (2 * D)) := by
  have hs₁ : 0 < kernelShare (powerKernel a) D := kernelShare_pos a hD
  have hs₂ : 0 < kernelShare (powerKernel a) (2 * D) := kernelShare_pos a (by omega)
  obtain ⟨h2, h4⟩ := share_double ha hD
  have hc : 1 ≤ max 2 ((4 : ℝ) ^ a) := le_trans (by norm_num) (le_max_left _ _)
  have hc0 : 0 < max 2 ((4 : ℝ) ^ a) := by linarith
  have hcs : max 2 ((4 : ℝ) ^ a) * kernelShare (powerKernel a) (2 * D) ≤ kernelShare (powerKernel a) D := by
    rw [max_mul_of_nonneg _ _ hs₂.le]; exact max_le h2 h4
  have hx0 : 0 < η * kernelShare (powerKernel a) D := mul_pos hη hs₁
  have hle : η * kernelShare (powerKernel a) (2 * D) ≤ η * kernelShare (powerKernel a) D / max 2 ((4 : ℝ) ^ a) := by
    rw [le_div_iff₀ hc0]; nlinarith
  have hdiv := (writesNeeded_div hθ hθt hx0 h1 hc).1
  have hanti := writesNeeded_anti hθ hθt (mul_pos hη hs₂) hle ((div_le_self hx0.le hc).trans_lt h1)
  linarith

/-- **IN THE KERNEL, READING NEVER COSTS LESS THAN STORAGE PER DOUBLING.** For every `a ≥ 0` a doubling of the depth at
least doubles the writes (the passive bound exactly doubles: `storageBudget_double`), and for `a > 1/2` it more than
doubles them. -/
theorem kernel_reading_vs_storage {t θ η a : ℝ} {D : ℕ} (hθ : 0 < θ) (hθt : θ < t) (hη : 0 < η) (ha : 0 ≤ a)
    (hD : 1 ≤ D) (h1 : η * kernelShare (powerKernel a) D < 1) :
    2 * writesNeeded t θ (η * kernelShare (powerKernel a) D) ≤
        writesNeeded t θ (η * kernelShare (powerKernel a) (2 * D)) ∧
      (1 / 2 < a → 2 * writesNeeded t θ (η * kernelShare (powerKernel a) D) <
        writesNeeded t θ (η * kernelShare (powerKernel a) (2 * D))) := by
  have hW := writesNeeded_pos hθ hθt (mul_pos hη (kernelShare_pos a hD)) h1
  have hk := kernel_depth_cost hθ hθt hη ha hD h1
  refine ⟨le_trans (mul_le_mul_of_nonneg_right (le_max_left _ _) hW.le) hk, fun ha2 => ?_⟩
  have h4 : 2 < (4 : ℝ) ^ a := (reading_vs_storage a).2.2.2 ha2
  have hm : (4 : ℝ) ^ a ≤ max 2 ((4 : ℝ) ^ a) := le_max_right _ _
  nlinarith [mul_lt_mul_of_pos_right h4 hW, mul_le_mul_of_nonneg_right hm hW.le]

end KernelDoubling

/-! ## Part D — the prior lever: the pooled reading's band weights set the share -/

/-- The reading's context share when band `b` carries pooled power `w b`, of which the context holds the share `β b`:
`∑ w β / ∑ w` (the bands are disjoint blocks of the reading, so their powers add). -/
noncomputable def bandShare {ι : Type*} (s : Finset ι) (w β : ι → ℝ) : ℝ := (∑ b ∈ s, w b * β b) / ∑ b ∈ s, w b

/-- Two groups: fast bands of pooled power `A_f`, context share `β_f`; slow bands of `A_s`, `β_s`, scaled by `κ`. -/
noncomputable def twoShare (Af As βf βs κ : ℝ) : ℝ := (Af * βf + κ * As * βs) / (Af + κ * As)

/-- **LOUDER SLOW BANDS NEVER LOWER THE SHARE EXACTLY WHEN THEIR CONTEXT SHARE IS AT LEAST THE FAST BANDS'.** For
`A_f, A_s > 0` and `0 < κ₁ < κ₂`, the share at `κ₁` is at most the share at `κ₂` iff `β_f ≤ β_s`. -/
theorem share_two_mono {Af As βf βs κ₁ κ₂ : ℝ} (hAf : 0 < Af) (hAs : 0 < As) (hκ₁ : 0 < κ₁) (hκ : κ₁ < κ₂) :
    twoShare Af As βf βs κ₁ ≤ twoShare Af As βf βs κ₂ ↔ βf ≤ βs := by
  have hκ₂ : 0 < κ₂ := hκ₁.trans hκ
  have hpos : 0 < Af * As * (κ₂ - κ₁) := mul_pos (mul_pos hAf hAs) (sub_pos.2 hκ)
  have key : (Af * βf + κ₂ * As * βs) * (Af + κ₁ * As) - (Af * βf + κ₁ * As * βs) * (Af + κ₂ * As) =
      Af * As * (κ₂ - κ₁) * (βs - βf) := by ring
  unfold twoShare
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  exact ⟨fun h => by by_contra hc; linarith [mul_neg_of_pos_of_neg hpos (sub_neg.2 (not_le.1 hc))],
    fun h => by linarith [mul_nonneg hpos.le (sub_nonneg.2 h)]⟩

/-- **CHEBYSHEV: REWEIGHTING TOWARD THE BANDS THAT CARRY THE CONTEXT NEVER LOWERS THE SHARE.** For powers `w b > 0`,
factors `k b > 0` ordered like the shares (`(k b − k c)(β b − β c) ≥ 0`): the double sum of `w b w c (k b − k c)
(β b − β c) ≥ 0` is twice the gap between the reweighted share and the share, cleared of denominators. -/
theorem bandShare_reweight_ge {ι : Type*} (s : Finset ι) (w k β : ι → ℝ) (hw : ∀ b ∈ s, 0 < w b)
    (hk : ∀ b ∈ s, 0 < k b) (hord : ∀ b ∈ s, ∀ c ∈ s, 0 ≤ (k b - k c) * (β b - β c)) :
    bandShare s w β ≤ bandShare s (fun b => k b * w b) β := by
  rcases s.eq_empty_or_nonempty with rfl | hne
  · simp [bandShare]
  have hsum : 0 ≤ ∑ b ∈ s, ∑ c ∈ s, w b * w c * ((k b - k c) * (β b - β c)) :=
    Finset.sum_nonneg fun b hb => Finset.sum_nonneg fun c hc =>
      mul_nonneg (mul_nonneg (hw b hb).le (hw c hc).le) (hord b hb c hc)
  have hexp : ∑ b ∈ s, ∑ c ∈ s, w b * w c * ((k b - k c) * (β b - β c)) =
      2 * ((∑ b ∈ s, k b * w b * β b) * ∑ b ∈ s, w b - (∑ b ∈ s, k b * w b) * ∑ b ∈ s, w b * β b) := by
    have e : ∀ b c, w b * w c * ((k b - k c) * (β b - β c)) = k b * w b * β b * w c + k c * w c * β c * w b -
        k b * w b * (w c * β c) - k c * w c * (w b * β b) := fun b c => by ring
    simp_rw [e, Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.sum_mul, ← Finset.mul_sum]
    ring
  simp only [bandShare]
  rw [div_le_div_iff₀ (Finset.sum_pos hw hne) (Finset.sum_pos (fun b hb => mul_pos (hk b hb) (hw b hb)) hne)]
  linarith

/-- **THE EXACT CRITERION.** A prior keeps `q b P b` of band `b`'s power `P b`; with the kept and given-back powers of
positive totals, taking it off never lowers the share iff the power given back carries the context at least at the
share with the prior on. -/
theorem restored_share_iff {ι : Type*} (s : Finset ι) (P q β : ι → ℝ) (hA : 0 < ∑ b ∈ s, q b * P b)
    (hA' : 0 < ∑ b ∈ s, (1 - q b) * P b) :
    bandShare s (fun b => q b * P b) β ≤ bandShare s P β ↔
      bandShare s (fun b => q b * P b) β ≤ bandShare s (fun b => (1 - q b) * P b) β := by
  have hP : ∑ b ∈ s, P b = ∑ b ∈ s, q b * P b + ∑ b ∈ s, (1 - q b) * P b := by
    rw [← Finset.sum_add_distrib]; exact Finset.sum_congr rfl fun b _ => by ring
  have hPβ : ∑ b ∈ s, P b * β b = ∑ b ∈ s, q b * P b * β b + ∑ b ∈ s, (1 - q b) * P b * β b := by
    rw [← Finset.sum_add_distrib]; exact Finset.sum_congr rfl fun b _ => by ring
  simp only [bandShare]
  rw [hP, hPβ, div_le_div_iff₀ hA (by linarith), div_le_div_iff₀ hA hA']
  constructor <;> intro h <;> linarith

/-- The as-built prior's factor on a band's pooled power: its voice is multiplied by `min(1, (lw_b/lw₂)^p)`
(organism.py `_read_bells`; `lw₂` the 1/9 band's loss-channel weight, `p` = read_pool_prior), the power by the square.
-/
noncomputable def priorPower (lw₂ lwb p : ℝ) : ℝ := min 1 ((lwb / lw₂) ^ p) ^ 2

/-- At `p = 0` the prior leaves a band's power; at `p = 1/2` it multiplies it by `min(1, lw_b/lw₂)` (`1` if loud). -/
theorem priorPower_zero_half {lw₂ lwb : ℝ} (h₂ : 0 < lw₂) (hb : 0 ≤ lwb) :
    priorPower lw₂ lwb 0 = 1 ∧ priorPower lw₂ lwb (1 / 2) = min 1 (lwb / lw₂) := by
  refine ⟨by simp [priorPower], ?_⟩
  have hx : 0 ≤ lwb / lw₂ := div_nonneg hb h₂.le
  unfold priorPower
  rw [← Real.sqrt_eq_rpow]
  rcases le_total (lwb / lw₂) 1 with h | h
  · rw [min_eq_right (Real.sqrt_le_one.2 h), min_eq_right h, Real.sq_sqrt hx]
  · rw [min_eq_left (Real.one_le_sqrt.2 h), min_eq_left h, one_pow]

/-- The pooled reading's context share with the prior at exponent `p` (pooled powers `P` before the prior). -/
noncomputable def priorShare {ι : Type*} (s : Finset ι) (P lw β : ι → ℝ) (lw₂ p : ℝ) : ℝ :=
  bandShare s (fun b => priorPower lw₂ (lw b) p * P b) β

/-- **THE PRIOR LEVER.** Bands of pooled power `P b > 0` and loss-channel weight `lw b > 0` (reference `lw₂ > 0`), the
context holding the share `β b` of band `b`. If each band read quieter than the reference carries at least the context
share of every band read louder (`lw b < lw c`, `lw b < lw₂` ⟹ `β c ≤ β b`), taking the prior off
(`p = 1/2 → 0`) never lowers the share, and the writes fall at least in proportion: `W(η s²₀) ≤ (s²_½/s²₀) W(η s²_½)`
(given `s²_½ > 0`, `η s²₀ < 1`). -/
theorem prior_lever {ι : Type*} (s : Finset ι) (P lw β : ι → ℝ) {lw₂ t θ η : ℝ} (hP : ∀ b ∈ s, 0 < P b)
    (hlw : ∀ b ∈ s, 0 < lw b) (h₂ : 0 < lw₂) (hβ : ∀ b ∈ s, ∀ c ∈ s, lw b < lw c → lw b < lw₂ → β c ≤ β b)
    (hθ : 0 < θ) (hθt : θ < t) (hη : 0 < η) (hs : 0 < priorShare s P lw β lw₂ (1 / 2))
    (h1 : η * priorShare s P lw β lw₂ 0 < 1) :
    priorShare s P lw β lw₂ (1 / 2) ≤ priorShare s P lw β lw₂ 0 ∧
      writesNeeded t θ (η * priorShare s P lw β lw₂ 0) ≤ priorShare s P lw β lw₂ (1 / 2) /
        priorShare s P lw β lw₂ 0 * writesNeeded t θ (η * priorShare s P lw β lw₂ (1 / 2)) := by
  have hq : ∀ b ∈ s, priorPower lw₂ (lw b) (1 / 2) = min 1 (lw b / lw₂) :=
    fun b hb => (priorPower_zero_half h₂ (hlw b hb).le).2
  have hq0 : ∀ b ∈ s, 0 < priorPower lw₂ (lw b) (1 / 2) := fun b hb => by
    rw [hq b hb]; exact lt_min one_pos (div_pos (hlw b hb) h₂)
  have hzero : priorShare s P lw β lw₂ 0 = bandShare s (fun b => (priorPower lw₂ (lw b) (1 / 2))⁻¹ *
      (priorPower lw₂ (lw b) (1 / 2) * P b)) β := by
    simp only [priorShare, bandShare]
    congr 1 <;> exact Finset.sum_congr rfl fun b hb => by
      rw [(priorPower_zero_half h₂ (hlw b hb).le).1, inv_mul_cancel_left₀ (hq0 b hb).ne', one_mul]
  have hord : ∀ b ∈ s, ∀ c ∈ s, lw b ≤ lw c →
      0 ≤ ((priorPower lw₂ (lw b) (1 / 2))⁻¹ - (priorPower lw₂ (lw c) (1 / 2))⁻¹) * (β b - β c) := by
    intro b hb c hc hbc
    rw [hq b hb, hq c hc]
    have hinv : (min 1 (lw c / lw₂))⁻¹ ≤ (min 1 (lw b / lw₂))⁻¹ := inv_anti₀ (lt_min one_pos (div_pos (hlw b hb) h₂))
      (min_le_min le_rfl (div_le_div_of_nonneg_right hbc h₂.le))
    by_cases hb2 : lw b < lw₂
    · rcases hbc.lt_or_eq with hlt | heq
      · exact mul_nonneg (sub_nonneg.2 hinv) (sub_nonneg.2 (hβ b hb c hc hlt hb2))
      · simp only [heq, sub_self, zero_mul, le_refl]
    · have e1 : ∀ y, lw₂ ≤ y → min 1 (y / lw₂) = 1 := fun y hy => min_eq_left (by rw [le_div_iff₀ h₂]; linarith)
      simp only [e1 _ (not_lt.1 hb2), e1 _ ((not_lt.1 hb2).trans hbc), sub_self, zero_mul, le_refl]
  have hle : priorShare s P lw β lw₂ (1 / 2) ≤ priorShare s P lw β lw₂ 0 := by
    rw [hzero]
    refine bandShare_reweight_ge s (fun b => priorPower lw₂ (lw b) (1 / 2) * P b)
      (fun b => (priorPower lw₂ (lw b) (1 / 2))⁻¹) β (fun b hb => mul_pos (hq0 b hb) (hP b hb))
      (fun b hb => inv_pos.2 (hq0 b hb)) fun b hb c hc => ?_
    rcases le_total (lw b) (lw c) with h | h
    · exact hord b hb c hc h
    · linarith [hord c hc b hb h]
  refine ⟨hle, ?_⟩
  have hc : 1 ≤ priorShare s P lw β lw₂ 0 / priorShare s P lw β lw₂ (1 / 2) := by rw [le_div_iff₀ hs]; linarith
  have hcx : priorShare s P lw β lw₂ 0 / priorShare s P lw β lw₂ (1 / 2) * (η * priorShare s P lw β lw₂ (1 / 2)) =
      η * priorShare s P lw β lw₂ 0 := by
    rw [show ∀ u v : ℝ, u / v * (η * v) = η * (u / v * v) from fun u v => by ring, div_mul_cancel₀ _ hs.ne']
  have hW := writesNeeded_mul hθ hθt (mul_pos hη hs) (by rw [hcx]; exact h1) hc
  rw [hcx] at hW
  exact hW.trans_eq (by rw [div_div_eq_mul_div]; ring)

/-! ## Part E — as built -/

/-- **AS BUILT.** With the row step `η = 1/2` and the context's share 64 back at most a third of its share 32 back
(DESIGN 11.188: 0.010-0.026 against 0.061-0.080, reported as a factor 3-4.5; `0 < s²₆₄`, `s²₃₂ ≤ 1`), a row's mean
match 64 back needs at least three times the consistent writes it needs 32 back to reach the same level. -/
theorem as_built_cost {t θ s64 s32 : ℝ} (hθ : 0 < θ) (hθt : θ < t) (h64 : 0 < s64) (hratio : s64 ≤ s32 / 3)
    (h32 : s32 ≤ 1) : 3 * writesNeeded t θ (1 / 2 * s32) ≤ writesNeeded t θ (1 / 2 * s64) := by
  have hx0 : 0 < 1 / 2 * s32 := by linarith
  have h3 := (writesNeeded_div hθ hθt hx0 (by linarith) (by norm_num : (1 : ℝ) ≤ 3)).1
  have hanti := writesNeeded_anti hθ hθt (by linarith : 0 < 1 / 2 * s64)
    (by linarith : 1 / 2 * s64 ≤ 1 / 2 * s32 / 3) (by linarith)
  linarith

/-! ## Bounded theorem-graph surface -/

def node_writesNeeded_iff : NodeMeta :=
  { decl := ``writesNeeded_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "THE SHARE SETS THE COST: in the least-mean-squares mean model a delta-rule row's mean match on a context of share s^2 reaches theta after k consistent writes exactly when k >= log(t/(t - theta))/(-log(1 - eta s^2))",
    paper := "ReadingBudget.lean; BankReadingHorizon, RowAveraging, MemoryBudget, PooledReading; DESIGN 11.188, 11.191",
    imports := ["the least-mean-squares mean recursion mu <- mu + eta s^2 (t - mu) along the context, under the independence assumption (model)"] }

def node_depth_cost : NodeMeta :=
  { decl := ``depth_cost, rung := 0, kind := .proven, root := .mathematics,
    title := "THE DEPTH LAW: with the drowning law as the equality s^2 = C D^(-2a), reading r >= 1 times as far back multiplies the consistent writes a delta-rule row's mean match needs by between r^(2a) and r^(2a)/(1 - eta s^2(D)): at least 4^a per doubling",
    paper := "ReadingBudget.lean; BankReadingHorizon, RowAveraging, MemoryBudget, PooledReading; DESIGN 11.188, 11.191",
    imports := ["BankReadingHorizon's drowning bound s^2 <= D^(-2a), taken as the equality s^2 = C D^(-2a) (model)",
      "the least-mean-squares mean recursion (model)"] }

def node_reading_outgrows_storage : NodeMeta :=
  { decl := ``reading_outgrows_storage, rung := 0, kind := .proven, root := .mathematics,
    title := "READING OUTGROWS STORAGE ABOVE a = 1/2: with the drowning law as an equality, for a > 1/2 a doubling of the depth more than doubles the writes a delta-rule row's mean match needs, where MemoryBudget's passive bound doubles; for 4^a < 2(1 - eta s^2) it less than doubles them (the equality model's branch)",
    paper := "ReadingBudget.lean; BankReadingHorizon, RowAveraging, MemoryBudget, PooledReading; DESIGN 11.188, 11.191",
    imports := ["MemoryBudget's passive bound 2 e T D P/(S tau^2), restated as a definition",
      "the drowning law as an equality and the least-mean-squares mean recursion (model)"] }

def node_kernel_reading_vs_storage : NodeMeta :=
  { decl := ``kernel_reading_vs_storage, rung := 0, kind := .proven, root := .mathematics,
    title := "IN BANKREADINGHORIZON'S KERNEL READING NEVER COSTS LESS THAN STORAGE PER DOUBLING: the oldest item's share at least halves (and falls by 4^a) when the depth doubles, so a delta-rule row's mean match needs at least max(2, 4^a) times the consistent writes, where MemoryBudget's passive bound exactly doubles; more for a > 1/2",
    paper := "ReadingBudget.lean; BankReadingHorizon, RowAveraging, MemoryBudget, PooledReading; DESIGN 11.188, 11.191",
    imports := ["BankReadingHorizon's kernel t^(-a) and normalized share, restated (one item per slot, each struck once, no noise)",
      "MemoryBudget's passive bound 2 e T D P/(S tau^2), restated as a definition",
      "the least-mean-squares mean recursion (model)"] }

def node_prior_lever : NodeMeta :=
  { decl := ``prior_lever, rung := 0, kind := .proven, root := .mathematics,
    title := "THE PRIOR LEVER: if each band quieter than the 1/9 band carries at least the context share of every louder band, taking the read prior off (p = 1/2 to 0) never lowers the share s^2, and the writes a row's mean match needs fall at least in proportion",
    paper := "ReadingBudget.lean; BankReadingHorizon, RowAveraging, MemoryBudget, PooledReading; DESIGN 11.188, 11.191",
    imports := ["the reading's share as the pooled-power-weighted mean of the bands' context shares (model)",
      "the least-mean-squares mean recursion (model)",
      "the as-built prior min(1, (w_r/w_2)^p) on each band's pooled voice (organism.py _read_bells)",
      "the band ordering of the context shares (hypothesis; a measurement as built)"] }

def node_as_built_cost : NodeMeta :=
  { decl := ``as_built_cost, rung := 0, kind := .proven, root := .mathematics,
    title := "As built (eta = 1/2), with the context's share 64 back at most a third of 32 back's, a delta-rule row's mean match needs at least 3 times the consistent writes 64 back (the least-mean-squares mean model's prediction; DESIGN 11.188 reports the share factor as 3-4.5; whether the organism's rows follow is the experiment)",
    paper := "ReadingBudget.lean; BankReadingHorizon, RowAveraging, MemoryBudget, PooledReading; DESIGN 11.188, 11.191",
    imports := ["receipt: DESIGN 11.188, the context's share 0.010-0.026 at 64 back against 0.061-0.080 at 32 back (reported as a factor 3-4.5)",
      "the row step eta = 0.5 (DESIGN 11.145)", "the least-mean-squares mean recursion (model)"] }

end Foundation.Rung0.ReadingBudget
