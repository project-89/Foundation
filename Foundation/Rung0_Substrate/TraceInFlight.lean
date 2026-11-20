/-
Rung 0 (a substrate design, stated over its own representation; DESIGN 11.333 step 3, 11.335) — THE TRACE AGAINST THE
ITEMS IN FLIGHT: WHEN A REWARD PULSE ARRIVES AFTER m FURTHER ITEMS HAVE BEEN LIT, A TRACE THAT ONLY DECAYS CANNOT
ADDRESS ITS ITEM ON ONE PULSE (A THRESHOLD CANNOT SKIP THE NEWER SLOTS; A GRADED SHARE IS AT MOST 1/(m + 1)). THE SHARE
OF THE SUMMED SQUARED WEIGHTS THAT LANDS ON THE ITEM, x^m (1 − x) WITH x = q², IS AT MOST m^m/(m + 1)^(m + 1), REACHED
ONLY AT q² = m/(m + 1), THAT IS AT THE LIFETIME τ = 2T / log((m + 1)/m), BETWEEN 2m AND 2(m + 1) CYCLES.

WHY. StreamAddress (11.205 step 5) treats a pulse that arrives while its own item is the newest: the slots lit
earlier are older and a threshold or a short trace keeps them out. DESIGN 11.333's step 3 lets the reward come a
later cycle. Then m items have been lit after the rewarded one, their slots are younger, and StreamAddress's exact
address no longer exists. This file states what a decaying trace can and cannot do in that case, before anything
is built: "how long a trace must last against how many items are in flight" (11.333).

THE MODEL. Items come at the pacemaker's onsets. The slot lit by an item carries a trace that falls by the factor
`q` (`0 < q < 1`) from one item to the next; with StreamAddress's exponential trace `q = ratio τ T = e^{−T/τ}`. The
pulse for an item arrives when `m` further items have been lit. At that moment the slot lit `j` items before the
newest one has weight `q^j` (a factor common to all slots is dropped) and the pulse's own item sits at `j = m`.
`m = 0` is StreamAddress's case.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `younger_addressed` (A THRESHOLD CANNOT SKIP): for `0 ≤ q ≤ 1` and `j ≤ m`, `θ ≤ q^m` implies `θ ≤ q^j`.
* `targetShare_le`: for `0 < q ≤ 1` and `m ≤ n`, `q^m / Σ_{j ≤ n} q^j ≤ 1/(m + 1)`.
* `power_hasSum`, `powerShare_eq`: for `0 ≤ q < 1`, `Σ_j (q^j)² = 1/(1 − q²)` and
  `(q^m)² / (1/(1 − q²)) = gain (q²) m`, where `gain x m = x^m (1 − x)`.
* `gain_le_best`, `gain_best`, `gain_lt_best` (THE BOUND): for `x ≥ 0`, `x^m (1 − x) ≤ m^m/(m + 1)^(m + 1)`, with
  equality at `x = m/(m + 1)` and strict inequality everywhere else (`poly_le`, `poly_lt`: `y^m ((m + 1) − m y) ≤ 1`
  for `y ≥ 0`, strict for `y ≠ 1` and `m ≥ 1`).
* `best_ratio_iff` (THE LIFETIME): for `τ > 0` and `m ≥ 1`, `(e^{−T/τ})² = m/(m + 1)` iff `τ = 2T / log((m + 1)/m)`.
* `best_lifetime_bounds`: for `T > 0` and `m ≥ 1`, `2mT ≤ 2T / log((m + 1)/m) ≤ 2(m + 1)T`.
* `best_bounds`: `e^{−1}/(m + 1) ≤ m^m/(m + 1)^(m + 1) ≤ 1/(m + 1)`. `best_one`, `best_two`: the values `1/4`, `4/27`.

THE STEP THAT IS NOT IN THE LEAN (a modelling step, standard, stated here so that the reading can be checked). One
pulse comes for every item and is written into every slot in proportion to the slot's weight at that moment. A slot
lit once then receives its own item's pulse with weight `q^m` and the pulses of all other items with the weights
`q^j`, `j ≠ m`. If the pulses, after their mean is subtracted, are uncorrelated from item to item and of one
variance, the variance of what the slot receives is in proportion to `Σ_j (q^j)² = 1/(1 − q²)`, and the squared
weight of its own pulse over that sum is `gain (q²) m`. That variances of uncorrelated terms add is not formalized
here; the theorems are about the sums.

SCOPE (what is NOT shown): that the organism's write is trace times pulse (it is not: its learning windows, its
once-used tags and its family credit are outside the model); a slot relit before its pulse (a cue that recurs
receives several pulses of its own); pulses that are correlated from item to item (in a context task neighbouring
items share context); a tag consumed by its pulse and a trace that first rises and then falls: neither is a trace
that only decays, and either may do better than this bound; noise in the traces. Nothing here has been run. No
novelty is claimed: credit for a late reward by a decaying trace is textbook reinforcement learning, and the
maximum of `x^m (1 − x)` is elementary; what is fixed here is the closed form in this stream's own units.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.StreamAddress

namespace Foundation.Rung0.TraceInFlight

open Foundation.Meta Finset
open Foundation.Rung0.StreamAddress

/-- The share of a pulse's summed squared weights that lands on the slot `m` items back, as a function of
`x = q²` (`q` the trace's decay from one item to the next): `x^m (1 − x)`. -/
def gain (x : ℝ) (m : ℕ) : ℝ := x ^ m * (1 - x)

/-- The largest value of `gain · m` on `x ≥ 0`: `m^m / (m + 1)^(m + 1)` (with `0^0 = 1`). -/
noncomputable def best (m : ℕ) : ℝ := (m : ℝ) ^ m / ((m : ℝ) + 1) ^ (m + 1)

/-- The target's share of a graded address over the `n + 1` newest slots, the target `m` items back. -/
noncomputable def targetShare (q : ℝ) (m n : ℕ) : ℝ := q ^ m / ∑ j ∈ range (n + 1), q ^ j

/-- A threshold cannot skip: if the slot `m` items back is above threshold, so is every newer slot. -/
theorem younger_addressed {q θ : ℝ} (hq0 : 0 ≤ q) (hq1 : q ≤ 1) {m j : ℕ} (hj : j ≤ m) (h : θ ≤ q ^ m) :
    θ ≤ q ^ j :=
  h.trans (pow_le_pow_of_le_one hq0 hq1 hj)

/-- With `m` items in flight the target gets at most `1/(m + 1)` of a graded address, whatever the decay. -/
theorem targetShare_le {q : ℝ} (hq0 : 0 < q) (hq1 : q ≤ 1) {m n : ℕ} (hmn : m ≤ n) :
    targetShare q m n ≤ 1 / ((m : ℝ) + 1) := by
  unfold targetShare
  have hsum : ((m : ℝ) + 1) * q ^ m ≤ ∑ j ∈ range (n + 1), q ^ j := by
    calc ((m : ℝ) + 1) * q ^ m = ∑ _j ∈ range (m + 1), q ^ m := by
          rw [sum_const, card_range, nsmul_eq_mul]; push_cast; ring
      _ ≤ ∑ j ∈ range (m + 1), q ^ j := by
          apply sum_le_sum
          intro j hj
          exact pow_le_pow_of_le_one hq0.le hq1 (Nat.lt_succ_iff.mp (mem_range.mp hj))
      _ ≤ ∑ j ∈ range (n + 1), q ^ j := by
          apply sum_le_sum_of_subset_of_nonneg
          · exact range_mono (by omega)
          · intro j _ _; positivity
  have hqm : 0 < q ^ m := pow_pos hq0 m
  have hpos : 0 < ∑ j ∈ range (n + 1), q ^ j := lt_of_lt_of_le (by positivity) hsum
  rw [div_le_iff₀ hpos]
  have hm1 : (0 : ℝ) < (m : ℝ) + 1 := by positivity
  calc q ^ m = 1 / ((m : ℝ) + 1) * (((m : ℝ) + 1) * q ^ m) := by field_simp
    _ ≤ 1 / ((m : ℝ) + 1) * ∑ j ∈ range (n + 1), q ^ j := by
        apply mul_le_mul_of_nonneg_left hsum; positivity

/-- For `y ≥ 0`: `y^m ((m + 1) − m y) ≤ 1`. -/
theorem poly_le (m : ℕ) {y : ℝ} (hy : 0 ≤ y) : y ^ m * ((m : ℝ) + 1 - m * y) ≤ 1 := by
  induction m with
  | zero => simp
  | succ k ih =>
    have h1 : y ^ (k + 1) * (((k + 1 : ℕ) : ℝ) + 1 - ((k + 1 : ℕ) : ℝ) * y)
        = y * (y ^ k * ((k : ℝ) + 1 - k * y)) + y ^ (k + 1) * (1 - y) := by push_cast; ring
    have h2 : y ^ (k + 1) * (1 - y) ≤ 1 - y := by
      rcases le_total y 1 with h | h
      · have : y ^ (k + 1) ≤ 1 := pow_le_one₀ hy h
        nlinarith
      · have : 1 ≤ y ^ (k + 1) := one_le_pow₀ h
        nlinarith
    rw [h1]
    nlinarith [mul_le_mul_of_nonneg_left ih hy]

/-- For `y ≥ 0`, `y ≠ 1` and at least one item in flight the inequality is strict. -/
theorem poly_lt (k : ℕ) {y : ℝ} (hy : 0 ≤ y) (hy1 : y ≠ 1) :
    y ^ (k + 1) * ((k : ℝ) + 1 + 1 - ((k : ℝ) + 1) * y) < 1 := by
  have ih := poly_le k hy
  have h1 : y ^ (k + 1) * ((k : ℝ) + 1 + 1 - ((k : ℝ) + 1) * y)
      = y * (y ^ k * ((k : ℝ) + 1 - k * y)) + y ^ (k + 1) * (1 - y) := by ring
  have h2 : y ^ (k + 1) * (1 - y) < 1 - y := by
    rcases lt_or_gt_of_ne hy1 with h | h
    · have : y ^ (k + 1) < 1 := pow_lt_one₀ hy h (Nat.succ_ne_zero k)
      nlinarith
    · have : 1 < y ^ (k + 1) := one_lt_pow₀ h (Nat.succ_ne_zero k)
      nlinarith
  rw [h1]
  nlinarith [mul_le_mul_of_nonneg_left ih hy]

/-- The gain at `k + 1` items in flight, in the scaled variable `y = (k + 2) x / (k + 1)`. -/
theorem gain_scaled (k : ℕ) (x : ℝ) :
    gain x (k + 1) = best (k + 1) *
      ((((k : ℝ) + 1 + 1) * x / ((k : ℝ) + 1)) ^ (k + 1) *
        ((k : ℝ) + 1 + 1 - ((k : ℝ) + 1) * ((((k : ℝ) + 1 + 1) * x / ((k : ℝ) + 1))))) := by
  have ha : ((k : ℝ) + 1) ≠ 0 := by positivity
  have hb : ((k : ℝ) + 1 + 1) ≠ 0 := by positivity
  unfold gain best
  push_cast
  rw [div_pow, mul_pow]
  field_simp
  ring

theorem best_pos (m : ℕ) : 0 < best m := by
  unfold best
  rcases Nat.eq_zero_or_pos m with h | h
  · subst h; simp
  · have : (0 : ℝ) < (m : ℝ) := by exact_mod_cast h
    positivity

/-- THE BOUND: for `x ≥ 0` the gain is at most `m^m / (m + 1)^(m + 1)`. -/
theorem gain_le_best (m : ℕ) {x : ℝ} (hx : 0 ≤ x) : gain x m ≤ best m := by
  rcases m with _ | k
  · simp [gain, best]; linarith
  · rw [gain_scaled k x]
    have hy : 0 ≤ ((k : ℝ) + 1 + 1) * x / ((k : ℝ) + 1) := by positivity
    have h := poly_le (k + 1) hy
    push_cast at h
    calc best (k + 1) * _ ≤ best (k + 1) * 1 := mul_le_mul_of_nonneg_left h (best_pos _).le
      _ = best (k + 1) := mul_one _

/-- The bound is reached at `x = m / (m + 1)`. -/
theorem gain_best (m : ℕ) : gain ((m : ℝ) / ((m : ℝ) + 1)) m = best m := by
  have hb : ((m : ℝ) + 1) ≠ 0 := by positivity
  unfold gain best
  rw [div_pow, pow_succ]
  field_simp
  ring

/-- It is reached nowhere else on `x ≥ 0`. -/
theorem gain_lt_best (m : ℕ) {x : ℝ} (hx : 0 ≤ x) (hne : x ≠ (m : ℝ) / ((m : ℝ) + 1)) : gain x m < best m := by
  rcases m with _ | k
  · have hx0 : x ≠ 0 := by simpa using hne
    have : 0 < x := lt_of_le_of_ne hx (Ne.symm hx0)
    simp [gain, best]; linarith
  · rw [gain_scaled k x]
    have ha : (0 : ℝ) < (k : ℝ) + 1 := by positivity
    have hy : 0 ≤ ((k : ℝ) + 1 + 1) * x / ((k : ℝ) + 1) := by positivity
    have hy1 : ((k : ℝ) + 1 + 1) * x / ((k : ℝ) + 1) ≠ 1 := by
      intro h
      apply hne
      push_cast
      rw [div_eq_one_iff_eq ha.ne'] at h
      rw [eq_div_iff (by positivity)]
      linarith
    have h := poly_lt k hy hy1
    calc best (k + 1) * _ < best (k + 1) * 1 := mul_lt_mul_of_pos_left h (best_pos _)
      _ = best (k + 1) := mul_one _

/-- The summed squared weights of all slots: `Σ_j (q^j)² = 1 / (1 − q²)`. -/
theorem power_hasSum {q : ℝ} (hq0 : 0 ≤ q) (hq1 : q < 1) : HasSum (fun j : ℕ => (q ^ j) ^ 2) (1 / (1 - q ^ 2)) := by
  have h2 : q ^ 2 < 1 := by nlinarith
  have h := hasSum_geometric_of_lt_one (sq_nonneg q) h2
  have e : (fun j : ℕ => (q ^ j) ^ 2) = fun j : ℕ => (q ^ 2) ^ j := by
    funext j; rw [← pow_mul, ← pow_mul, mul_comm]
  rw [e, one_div]
  exact h

/-- The target's squared weight over the summed squared weights is the gain at `x = q²`. -/
theorem powerShare_eq {q : ℝ} (hq0 : 0 ≤ q) (hq1 : q < 1) (m : ℕ) :
    (q ^ m) ^ 2 / (1 / (1 - q ^ 2)) = gain (q ^ 2) m := by
  have h2 : (1 - q ^ 2) ≠ 0 := by nlinarith
  unfold gain
  rw [← pow_mul, ← pow_mul, mul_comm m 2]
  field_simp

/-- THE LIFETIME: with `q = e^{−T/τ}` and at least one item in flight, `q² = m/(m + 1)` iff
`τ = 2T / log((m + 1)/m)`. -/
theorem best_ratio_iff {τ T : ℝ} (hτ : 0 < τ) {m : ℕ} (hm : 1 ≤ m) :
    ratio τ T ^ 2 = (m : ℝ) / ((m : ℝ) + 1) ↔ τ = 2 * T / Real.log (((m : ℝ) + 1) / m) := by
  have hm0 : (0 : ℝ) < (m : ℝ) := by exact_mod_cast hm
  have hL : 0 < Real.log (((m : ℝ) + 1) / m) := by
    apply Real.log_pos
    rw [lt_div_iff₀ hm0]; linarith
  have hrhs : (m : ℝ) / ((m : ℝ) + 1) = Real.exp (-Real.log (((m : ℝ) + 1) / m)) := by
    rw [Real.exp_neg, Real.exp_log (by positivity), inv_div]
  have hlhs : ratio τ T ^ 2 = Real.exp (2 * (-T / τ)) := by
    unfold ratio
    rw [← Real.exp_nat_mul]; norm_num
  rw [hrhs, hlhs, Real.exp_eq_exp]
  constructor
  · intro h
    rw [eq_div_iff hL.ne']
    field_simp at h
    linarith
  · intro h
    have hT : T ≠ 0 := by
      intro h0
      rw [h0] at h
      simp at h
      exact hτ.ne' h
    rw [h]
    field_simp

/-- The lifetime lies between `2m` and `2(m + 1)` cycles. -/
theorem best_lifetime_bounds {T : ℝ} (hT : 0 < T) {m : ℕ} (hm : 1 ≤ m) :
    2 * m * T ≤ 2 * T / Real.log (((m : ℝ) + 1) / m) ∧
      2 * T / Real.log (((m : ℝ) + 1) / m) ≤ 2 * ((m : ℝ) + 1) * T := by
  have hm0 : (0 : ℝ) < (m : ℝ) := by exact_mod_cast hm
  have hx : (0 : ℝ) < ((m : ℝ) + 1) / m := by positivity
  have hL : 0 < Real.log (((m : ℝ) + 1) / m) := by
    apply Real.log_pos
    rw [lt_div_iff₀ hm0]; linarith
  have hup : Real.log (((m : ℝ) + 1) / m) ≤ 1 / m := by
    have h := Real.log_le_sub_one_of_pos hx
    have e : ((m : ℝ) + 1) / m - 1 = 1 / m := by field_simp; ring
    linarith
  have hlo : 1 / ((m : ℝ) + 1) ≤ Real.log (((m : ℝ) + 1) / m) := by
    have h := Real.one_sub_inv_le_log_of_pos hx
    have e : 1 - (((m : ℝ) + 1) / m)⁻¹ = 1 / ((m : ℝ) + 1) := by rw [inv_div]; field_simp; ring
    linarith
  constructor
  · rw [le_div_iff₀ hL]
    have : (m : ℝ) * Real.log (((m : ℝ) + 1) / m) ≤ 1 := by
      calc (m : ℝ) * Real.log (((m : ℝ) + 1) / m) ≤ (m : ℝ) * (1 / m) := mul_le_mul_of_nonneg_left hup hm0.le
        _ = 1 := by field_simp
    nlinarith
  · rw [div_le_iff₀ hL]
    have : 1 ≤ ((m : ℝ) + 1) * Real.log (((m : ℝ) + 1) / m) := by
      calc (1 : ℝ) = ((m : ℝ) + 1) * (1 / ((m : ℝ) + 1)) := by field_simp
        _ ≤ ((m : ℝ) + 1) * Real.log (((m : ℝ) + 1) / m) := mul_le_mul_of_nonneg_left hlo (by positivity)
    nlinarith

/-- THE PRICE OF DELAY: the best gain lies between `1/(e (m + 1))` and `1/(m + 1)`. -/
theorem best_bounds (m : ℕ) : Real.exp (-1) / ((m : ℝ) + 1) ≤ best m ∧ best m ≤ 1 / ((m : ℝ) + 1) := by
  have hb : (0 : ℝ) < (m : ℝ) + 1 := by positivity
  have hbest : best m = ((m : ℝ) / ((m : ℝ) + 1)) ^ m * (1 / ((m : ℝ) + 1)) := by
    unfold best
    rw [div_pow, pow_succ]
    field_simp
  have h01 : (m : ℝ) / ((m : ℝ) + 1) ≤ 1 := by rw [div_le_one hb]; linarith
  have hlow : Real.exp (-1) ≤ ((m : ℝ) / ((m : ℝ) + 1)) ^ m := by
    rcases Nat.eq_zero_or_pos m with h | h
    · subst h
      simp
    · have hm0 : (0 : ℝ) < (m : ℝ) := by exact_mod_cast h
      have h1 : ((m : ℝ) + 1) / m ≤ Real.exp (1 / m) := by
        have := Real.add_one_le_exp (1 / (m : ℝ))
        have e : ((m : ℝ) + 1) / m = 1 / m + 1 := by field_simp; ring
        linarith
      have h2 : (((m : ℝ) + 1) / m) ^ m ≤ Real.exp 1 := by
        calc (((m : ℝ) + 1) / m) ^ m ≤ Real.exp (1 / m) ^ m := pow_le_pow_left₀ (by positivity) h1 m
          _ = Real.exp 1 := by rw [← Real.exp_nat_mul]; congr 1; field_simp
      have h3 : ((m : ℝ) / ((m : ℝ) + 1)) ^ m = ((((m : ℝ) + 1) / m) ^ m)⁻¹ := by
        rw [← inv_pow, inv_div]
      rw [h3, Real.exp_neg]
      exact inv_anti₀ (by positivity) h2
  rw [hbest]
  constructor
  · calc Real.exp (-1) / ((m : ℝ) + 1) = Real.exp (-1) * (1 / ((m : ℝ) + 1)) := by ring
      _ ≤ ((m : ℝ) / ((m : ℝ) + 1)) ^ m * (1 / ((m : ℝ) + 1)) :=
          mul_le_mul_of_nonneg_right hlow (by positivity)
  · calc ((m : ℝ) / ((m : ℝ) + 1)) ^ m * (1 / ((m : ℝ) + 1)) ≤ 1 * (1 / ((m : ℝ) + 1)) :=
          mul_le_mul_of_nonneg_right (pow_le_one₀ (by positivity) h01) (by positivity)
      _ = 1 / ((m : ℝ) + 1) := one_mul _

/-- One item in flight: the best gain is `1/4`, at `q² = 1/2`. -/
theorem best_one : best 1 = 1 / 4 := by unfold best; norm_num

/-- Two items in flight: the best gain is `4/27`, at `q² = 2/3`. -/
theorem best_two : best 2 = 4 / 27 := by unfold best; norm_num

def node_younger_addressed : NodeMeta :=
  { decl := ``younger_addressed, rung := 0, kind := .proven, root := .mathematics,
    title := "A THRESHOLD CANNOT SKIP: for 0 <= q <= 1 and j <= m, theta <= q^m implies theta <= q^j",
    paper := "TraceInFlight.lean; v15/DESIGN.md 11.335" }

def node_targetShare_le : NodeMeta :=
  { decl := ``targetShare_le, rung := 0, kind := .proven, root := .mathematics,
    title := "for 0 < q <= 1 and m <= n: q^m / sum_{j<=n} q^j <= 1/(m+1)",
    paper := "TraceInFlight.lean; v15/DESIGN.md 11.335" }

def node_powerShare_eq : NodeMeta :=
  { decl := ``powerShare_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "for 0 <= q < 1: (q^m)^2 / (1/(1-q^2)) = (q^2)^m (1 - q^2), where 1/(1-q^2) = sum_j (q^j)^2 (power_hasSum)",
    paper := "TraceInFlight.lean; v15/DESIGN.md 11.335" }

def node_gain_le_best : NodeMeta :=
  { decl := ``gain_le_best, rung := 0, kind := .proven, root := .mathematics,
    title := "THE BOUND: for x >= 0, x^m (1 - x) <= m^m/(m+1)^(m+1)",
    paper := "TraceInFlight.lean; v15/DESIGN.md 11.335" }

def node_gain_best : NodeMeta :=
  { decl := ``gain_best, rung := 0, kind := .proven, root := .mathematics,
    title := "x^m (1 - x) = m^m/(m+1)^(m+1) at x = m/(m+1)",
    paper := "TraceInFlight.lean; v15/DESIGN.md 11.335" }

def node_gain_lt_best : NodeMeta :=
  { decl := ``gain_lt_best, rung := 0, kind := .proven, root := .mathematics,
    title := "for x >= 0 and x != m/(m+1): x^m (1 - x) < m^m/(m+1)^(m+1)",
    paper := "TraceInFlight.lean; v15/DESIGN.md 11.335" }

def node_best_ratio_iff : NodeMeta :=
  { decl := ``best_ratio_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "THE LIFETIME: for tau > 0 and m >= 1, (e^(-T/tau))^2 = m/(m+1) iff tau = 2T/log((m+1)/m)",
    paper := "TraceInFlight.lean; v15/DESIGN.md 11.335" }

def node_best_lifetime_bounds : NodeMeta :=
  { decl := ``best_lifetime_bounds, rung := 0, kind := .proven, root := .mathematics,
    title := "for T > 0 and m >= 1: 2mT <= 2T/log((m+1)/m) <= 2(m+1)T",
    paper := "TraceInFlight.lean; v15/DESIGN.md 11.335" }

def node_best_bounds : NodeMeta :=
  { decl := ``best_bounds, rung := 0, kind := .proven, root := .mathematics,
    title := "e^(-1)/(m+1) <= m^m/(m+1)^(m+1) <= 1/(m+1)",
    paper := "TraceInFlight.lean; v15/DESIGN.md 11.335" }

end Foundation.Rung0.TraceInFlight
