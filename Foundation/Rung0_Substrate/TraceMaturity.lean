/-
Rung 0 (maturity as a physical variable) — THE SIZE OF A HEBBIAN TRACE COUNTS ITS HEARINGS: n hearings of size at most
s_max, each with a component at least a along one common direction, leave a trace whose size lies between n a - L and
n s_max + L (L the birth key's size). So the number of hearings is pinned between (|T| - L)/s_max and (|T| + L)/a,
and a threshold on the trace's size is a threshold on the count, with an error band set only by how much hearings
vary in size and how coherent they are.

In the organism (keys.py THE HEBBIAN TRACE) a register's trace grows by one hearing per tuning window, and the filing
rules call a register MATURE after 8 accepted presentations (filing.MATURE_AFTER: the information floor of 11.38).
Measured on the four d283 development bodies (DESIGN 11.64): trace size and presentation count correlate at 1.000;
a hearing adds a median 146; the largest young trace (7 presentations) is 1,093-1,142 and the smallest mature trace
(8) is 1,233-1,278. A threshold of 8 median hearings (about 1,170) separates them on every body.

WHAT IS PROVEN (kernel-checked; Mathlib only), in a real inner-product space (a key row with the real part of the
Hermitian inner product):
* `trace_size_le`: |T0 + sum h_i| <= |T0| + n s_max when every |h_i| <= s_max.
* `trace_size_ge`: |T0 + sum h_i| >= n a - |T0| when every hearing has <h_i, u> >= a along a unit direction u.
* `count_between`: hence (|T| - |T0|)/s_max <= n and n <= (|T| + |T0|)/a.

SCOPE: vector inequalities; the coherence (a common direction u with a positive component in every hearing) is the
assumption that hearings of one cue are phase-locked to it, which the dynamics provide and this file does not prove.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.TraceMaturity

open Foundation.Meta

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

omit [InnerProductSpace ℝ V] in
/-- **A TRACE GROWS AT MOST BY THE SIZE OF ITS HEARINGS.** -/
theorem trace_size_le (T0 : V) (h : ℕ → V) (n : ℕ) {smax : ℝ} (hs : ∀ i, ‖h i‖ ≤ smax) :
    ‖T0 + ∑ i ∈ Finset.range n, h i‖ ≤ ‖T0‖ + n * smax := by
  calc ‖T0 + ∑ i ∈ Finset.range n, h i‖ ≤ ‖T0‖ + ‖∑ i ∈ Finset.range n, h i‖ := norm_add_le _ _
    _ ≤ ‖T0‖ + ∑ i ∈ Finset.range n, ‖h i‖ := by gcongr; exact norm_sum_le _ _
    _ ≤ ‖T0‖ + ∑ _i ∈ Finset.range n, smax := by gcongr with i; exact hs i
    _ = ‖T0‖ + n * smax := by rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]

/-- **COHERENT HEARINGS MAKE THE TRACE GROW AT LEAST LINEARLY.** If every hearing has a component at least `a` along a
unit direction `u`, the trace after `n` hearings has size at least `n a - ‖T0‖`. -/
theorem trace_size_ge (T0 u : V) (h : ℕ → V) (n : ℕ) {a : ℝ} (hu : ‖u‖ = 1)
    (ha : ∀ i, a ≤ inner ℝ (h i) u) :
    n * a - ‖T0‖ ≤ ‖T0 + ∑ i ∈ Finset.range n, h i‖ := by
  have hsum : (n : ℝ) * a ≤ inner ℝ (∑ i ∈ Finset.range n, h i) u := by
    rw [sum_inner]
    calc (n : ℝ) * a = ∑ _i ∈ Finset.range n, a := by rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
      _ ≤ ∑ i ∈ Finset.range n, inner ℝ (h i) u := Finset.sum_le_sum fun i _ => ha i
  have hT0 : -‖T0‖ ≤ inner ℝ T0 u := by
    have := abs_real_inner_le_norm T0 u
    rw [hu, mul_one] at this
    linarith [abs_le.mp this]
  have hle : inner ℝ (T0 + ∑ i ∈ Finset.range n, h i) u ≤ ‖T0 + ∑ i ∈ Finset.range n, h i‖ := by
    have := real_inner_le_norm (T0 + ∑ i ∈ Finset.range n, h i) u
    rwa [hu, mul_one] at this
  rw [inner_add_left] at hle
  linarith

/-- **THE TRACE'S SIZE PINS THE COUNT.** With hearings of size at most `smax > 0` and coherent component at least
`a > 0`, the number of hearings satisfies `(|T| - |T0|)/smax ≤ n ≤ (|T| + |T0|)/a`. -/
theorem count_between (T0 u : V) (h : ℕ → V) (n : ℕ) {a smax : ℝ} (hu : ‖u‖ = 1) (hapos : 0 < a)
    (hspos : 0 < smax) (hs : ∀ i, ‖h i‖ ≤ smax) (ha : ∀ i, a ≤ inner ℝ (h i) u) :
    (‖T0 + ∑ i ∈ Finset.range n, h i‖ - ‖T0‖) / smax ≤ n ∧
      (n : ℝ) ≤ (‖T0 + ∑ i ∈ Finset.range n, h i‖ + ‖T0‖) / a := by
  have h1 := trace_size_le T0 h n hs
  have h2 := trace_size_ge T0 u h n hu ha
  constructor
  · rw [div_le_iff₀ hspos]; linarith
  · rw [le_div_iff₀ hapos]; linarith

/-! ## Bounded theorem-graph surface -/

def node_count_between : NodeMeta :=
  { decl := ``count_between, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.64, on the four d283 development bodies the trace size and the presentation count correlate at 1.000 and a threshold of 8 median hearings separates young from mature registers",
                "receipt: organism keys.py THE HEBBIAN TRACE and filing.MATURE_AFTER (8 presentations)"],
    title := "n coherent hearings of size at most s_max with component at least a along one direction leave a trace of size between n a - L and n s_max + L: the trace's size pins the count, so maturity can be read from it",
    paper := "TraceMaturity.lean; v15/DESIGN.md 11.64" }

def node_trace_size_ge : NodeMeta :=
  { decl := ``trace_size_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "Hearings each with a component at least a along one unit direction leave a trace of size at least n a - |T0|",
    paper := "TraceMaturity.lean" }

end Foundation.Rung0.TraceMaturity
