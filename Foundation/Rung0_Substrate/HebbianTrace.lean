/-
Rung 0 (the key learned by physics) — A KEY THAT IS THE DIRECTION OF AN ACCUMULATED HEBBIAN TRACE TURNS TOWARD EVERY
HEARING, IS THE RUNNING MEAN OF ITS HEARINGS WITH NO COUNTER, AND IS MOVED BY ONE WRONG HEARING AT MOST TWICE THAT
HEARING'S SIZE OVER THE TRACE'S: A MATURE KEY PROTECTS ITSELF.

In the organism (experiments/lm_core/organism, keys.py THE HEBBIAN TRACE, dynamics.py step 6), each key coupling of a
lit register accumulates a trace, d trace_kj/dt = rate * w_k conj(w_j), and the key is the trace's direction at a fixed
length, key_k = L trace_k / |trace_k| (the unit divides its key couplings by their total). A key row is a vector of
complex numbers; with the real part of the Hermitian inner product it is a vector in a real inner-product space, which is
the setting here. A "hearing" is what one tuning window adds to the trace.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `cos_nondecreasing`: adding eps >= 0 times a unit pattern v to a trace T never lowers the cosine between the trace and v.
  A hearing always turns the key toward what was heard, whatever the key was before.
* `trace_step_is_running_mean`: with equal-size hearings (and the birth key negligible), the trace after n + 1 hearings is
  a positive multiple of (n/(n+1)) (the mean of the first n) + (1/(n+1)) (the new hearing). The key, the trace's
  direction, is therefore the running mean of its hearings' directions with the 1/(n+1) schedule of the computed rule
  (keys.update_key), and it is exactly the n-observation centroid whose expected match L1Law.sLaw_eq_moment_ratio gives.
  No counter is needed: the schedule is the accumulation.
* `direction_shift_le` (CONTAMINATION BOUND): one hearing f added to a trace T moves the key's direction by at most
  2 |f| / |T|. A foreign hearing of size s moves a key whose trace holds n hearings of size s by at most 2/n: young keys
  are fragile, mature keys are protected by their own trace (design record 11.37: 118 of 127 foreign updates went into
  registers with fewer than 8 presentations).

SCOPE: vector identities and inequalities about one key row; not a theorem about the dynamics that produce a hearing,
about which register is lit, or about the noise. Hearings in the organism are not of equal size (each is weighted by its
amplitude, its duration and how steadily the register held its phase), and the birth key keeps a small weight.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.HebbianTrace

open Foundation.Meta

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- **A HEARING NEVER TURNS THE KEY AWAY FROM WHAT IT HEARD.** For a unit pattern `v` and `eps ≥ 0`, the cosine between
`T + eps v` and `v` is at least the cosine between `T` and `v`, written without division:
`⟪T, v⟫ ‖T + eps v‖ ≤ ⟪T + eps v, v⟫ ‖T‖`. -/
theorem cos_nondecreasing (T v : V) (hv : ‖v‖ = 1) {eps : ℝ} (heps : 0 ≤ eps) :
    inner ℝ T v * ‖T + eps • v‖ ≤ inner ℝ (T + eps • v) v * ‖T‖ := by
  have hvv : inner ℝ v v = 1 := by rw [real_inner_self_eq_norm_sq, hv]; norm_num
  have hinner : inner ℝ (T + eps • v) v = inner ℝ T v + eps := by
    rw [inner_add_left, real_inner_smul_left, hvv]; ring
  have hm2 : ‖T + eps • v‖ ^ 2 = ‖T‖ ^ 2 + 2 * eps * inner ℝ T v + eps ^ 2 := by
    rw [norm_add_sq_real, norm_smul, real_inner_smul_right, hv, Real.norm_eq_abs, abs_of_nonneg heps]; ring
  have hcs : |inner ℝ T v| ≤ ‖T‖ := by
    have h := abs_real_inner_le_norm T v
    rwa [hv, mul_one] at h
  rw [hinner]
  generalize inner ℝ T v = c at hm2 hcs ⊢
  generalize hm : ‖T + eps • v‖ = m at hm2 ⊢
  generalize hn : ‖T‖ = n at hm2 hcs ⊢
  have hm0 : 0 ≤ m := hm ▸ norm_nonneg _
  have hn0 : 0 ≤ n := hn ▸ norm_nonneg _
  have hc2 : c ^ 2 ≤ n ^ 2 := by
    have := abs_le.mp hcs
    nlinarith [this.1, this.2]
  -- the whole proof: (c + eps)^2 n^2 - c^2 m^2 = eps (n^2 - c^2) (2c + eps)
  have key : (c + eps) ^ 2 * n ^ 2 - c ^ 2 * m ^ 2 = eps * (n ^ 2 - c ^ 2) * (2 * c + eps) := by
    linear_combination (-c ^ 2) * hm2
  rcases le_or_gt 0 c with hc | hc
  · -- both sides nonnegative; compare squares
    have hA : 0 ≤ (c + eps) * n := mul_nonneg (by linarith) hn0
    have hB : 0 ≤ c * m := mul_nonneg hc hm0
    have hsq : (c * m) ^ 2 ≤ ((c + eps) * n) ^ 2 := by
      have : 0 ≤ eps * (n ^ 2 - c ^ 2) * (2 * c + eps) :=
        mul_nonneg (mul_nonneg heps (by linarith)) (by linarith)
      nlinarith [key, this]
    nlinarith [hsq, hA, hB]
  · rcases le_or_gt 0 (c + eps) with hce | hce
    · -- the left side is at most 0, the right side at least 0
      have h1 : c * m ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hc.le hm0
      have h2 : 0 ≤ (c + eps) * n := mul_nonneg hce hn0
      linarith
    · -- both sides nonpositive; compare squares the other way
      have hA : 0 ≤ -((c + eps) * n) := by nlinarith
      have hB : 0 ≤ -(c * m) := by nlinarith
      have hsq : (-((c + eps) * n)) ^ 2 ≤ (-(c * m)) ^ 2 := by
        have : eps * (n ^ 2 - c ^ 2) * (2 * c + eps) ≤ 0 :=
          mul_nonpos_of_nonneg_of_nonpos (mul_nonneg heps (by linarith)) (by linarith)
        nlinarith [key, this]
      nlinarith [hsq, hA, hB]

/-- **THE TRACE IS THE RUNNING MEAN.** With equal-size hearings `σ • u i` (birth key negligible), the trace after `n + 1`
hearings is `((n+1) σ)` times the running-mean step `(n/(n+1)) (mean of the first n) + (1/(n+1)) (hearing n)`. -/
theorem trace_step_is_running_mean (u : ℕ → V) (σ : ℝ) (n : ℕ) :
    σ • ∑ i ∈ Finset.range (n + 1), u i
      = (((n : ℝ) + 1) * σ) • (((n : ℝ) / ((n : ℝ) + 1)) • ((1 / (n : ℝ)) • ∑ i ∈ Finset.range n, u i)
          + (1 / ((n : ℝ) + 1)) • u n) := by
  have h1 : ((n : ℝ) + 1) ≠ 0 := by positivity
  rw [Finset.sum_range_succ, smul_add, smul_add, smul_smul, smul_smul, smul_smul]
  congr 1
  · rcases Nat.eq_zero_or_pos n with h0 | hpos
    · subst h0; simp
    · have hn : (n : ℝ) ≠ 0 := by positivity
      congr 1
      field_simp
  · congr 1
    field_simp

/-- **CONTAMINATION BOUND: ONE HEARING MOVES THE KEY BY AT MOST 2 |f| / |T|.** For a nonzero trace `T` and any hearing
`f`, the distance between the directions of `T + f` and `T` is at most `2 ‖f‖ / ‖T‖`. -/
theorem direction_shift_le (T f : V) (hT : T ≠ 0) :
    ‖‖T + f‖⁻¹ • (T + f) - ‖T‖⁻¹ • T‖ ≤ 2 * ‖f‖ / ‖T‖ := by
  have hnT : 0 < ‖T‖ := norm_pos_iff.mpr hT
  by_cases hx : T + f = 0
  · have hf : f = -T := eq_neg_of_add_eq_zero_right hx
    rw [hx, hf, norm_neg, norm_zero, inv_zero, zero_smul, zero_sub, norm_neg, norm_smul, Real.norm_eq_abs,
      abs_inv, abs_of_pos hnT, inv_mul_cancel₀ hnT.ne']
    rw [le_div_iff₀ hnT]; linarith
  · have hnx : 0 < ‖T + f‖ := norm_pos_iff.mpr hx
    have split : ‖T + f‖⁻¹ • (T + f) - ‖T‖⁻¹ • T
        = ‖T‖⁻¹ • f + (‖T + f‖⁻¹ - ‖T‖⁻¹) • (T + f) := by
      rw [sub_smul, smul_add, smul_add]; abel
    have hsecond : ‖(‖T + f‖⁻¹ - ‖T‖⁻¹) • (T + f)‖ ≤ ‖f‖ / ‖T‖ := by
      rw [norm_smul, Real.norm_eq_abs]
      have e : (‖T + f‖⁻¹ - ‖T‖⁻¹) * ‖T + f‖ = (‖T‖ - ‖T + f‖) / ‖T‖ := by
        field_simp
      have hdiff : |‖T‖ - ‖T + f‖| ≤ ‖f‖ := by
        have := abs_norm_sub_norm_le T (T + f)
        rwa [sub_add_cancel_left, norm_neg] at this
      calc |‖T + f‖⁻¹ - ‖T‖⁻¹| * ‖T + f‖ = |(‖T + f‖⁻¹ - ‖T‖⁻¹) * ‖T + f‖| := by
            rw [abs_mul, abs_of_pos hnx]
        _ = |‖T‖ - ‖T + f‖| / ‖T‖ := by rw [e, abs_div, abs_of_pos hnT]
        _ ≤ ‖f‖ / ‖T‖ := by gcongr
    calc ‖‖T + f‖⁻¹ • (T + f) - ‖T‖⁻¹ • T‖
        = ‖‖T‖⁻¹ • f + (‖T + f‖⁻¹ - ‖T‖⁻¹) • (T + f)‖ := by rw [split]
      _ ≤ ‖‖T‖⁻¹ • f‖ + ‖(‖T + f‖⁻¹ - ‖T‖⁻¹) • (T + f)‖ := norm_add_le _ _
      _ ≤ ‖f‖ / ‖T‖ + ‖f‖ / ‖T‖ := by
          gcongr
          rw [norm_smul, Real.norm_eq_abs, abs_inv, abs_of_pos hnT, inv_mul_eq_div]
      _ = 2 * ‖f‖ / ‖T‖ := by ring

/-! ## Bounded theorem-graph surface -/

def node_cos_nondecreasing : NodeMeta :=
  { decl := ``cos_nondecreasing, rung := 0, kind := .proven, root := .mathematics,
    title := "Adding eps >= 0 times a unit pattern v to a trace never lowers the trace's cosine with v: a Hebbian hearing always turns a key toward what was heard",
    paper := "HebbianTrace.lean" }

def node_trace_step_is_running_mean : NodeMeta :=
  { decl := ``trace_step_is_running_mean, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: organism keys.py THE HEBBIAN TRACE, the key is the trace's direction at fixed length; the computed rule keys.update_key is the 1/(n+1) running mean",
                "receipt: v14 MECHANISMS_V014q3k.md L03, the canon's stated physical counterpart: Hebbian P-H plasticity at rate 1/(n+1) with norm homeostasis"],
    title := "With equal-size hearings the accumulated trace is a positive multiple of the running-mean step (n/(n+1)) mean + (1/(n+1)) new hearing: a key that is a trace's direction follows the 1/(n+1) schedule with no counter",
    paper := "HebbianTrace.lean; organism/keys.py" }

def node_direction_shift_le : NodeMeta :=
  { decl := ``direction_shift_le, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.37, 127 of 2145 kept key updates were foreign, 118 of them into registers with fewer than 8 presentations",
                "receipt: organism keys.py THE HEBBIAN TRACE, the key is the direction of the accumulated trace"],
    title := "One hearing f moves the direction of a trace T by at most 2|f|/|T|: a foreign hearing moves a key holding n equal hearings by at most 2/n, so young keys are fragile and mature keys protect themselves",
    paper := "HebbianTrace.lean; v15/DESIGN.md 11.37" }

end Foundation.Rung0.HebbianTrace
