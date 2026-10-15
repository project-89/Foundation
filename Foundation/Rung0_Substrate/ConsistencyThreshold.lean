/-
Rung 0 (substrate) — THE CONSISTENCY THRESHOLD: a zero-parameter sparsity rule for a site-resolved phase organ.

Empirical source: nursery v0.9.1 dev (`experiments/lm_core/nursery_gate_v0/v09/DERIVATION_MAP.md`, D1). On W1's
held-out-combination split every DENSE learner anti-generalizes; what generalizes is keeping only the organ entries
whose target-correlation phase AGREES across all training stimuli. The organism did this with a hand-set soft threshold
(`kappa_T`). This file proves the bound that replaces it: with Z4-valued votes (phases in {0, π/2, π, 3π/2}), class
weights `A` (the largest class), `B`, `C`, `D` and total `W = A + B + C + D`, the squared resultant of the votes is
`(A − C)² + (B − D)²`, and

* `z4_resultant_le`: `(A − C)² + (B − D)² ≤ A² + (W − A)²` — the resultant is bounded by the largest class alone.
* `split_le_of_dissent`: if at least weight `m` dissents (`A ≤ W − m`) and the largest class holds a majority
  (`W/2 ≤ A`), the squared resultant is `≤ (W − m)² + m²`.
* `dissent_bound_lt_full`: for `0 < m ≤ W/2` that bound is strictly below `W²` (full agreement), so the
  midpoint threshold `ρ* = (1 + √((W − m)² + m²)/W)/2` strictly separates unanimous entries from any entry with
  dissent ≥ m (`unanimous_resultant`: unanimous votes have resultant exactly `W`).
* `count_bound`: the unweighted case (`W = N` buckets, dissent of one bucket): `(N − 1)² + 1 < N²` for `N ≥ 2`.

In the experiments `W, m` are evidence weights (`N_eff = (Σ n_b)² / Σ n_b²`, `m = W / N_eff`); an unobserved entry
ABSTAINS (weight 0). Fair reward-only twin, dev seeds: G2 held-out 0.932 / G1 1.000 with no fitted parameter (the
hand-tuned optimum was 0.938 / 1.000).

SCOPE (do not round up). Exact Z4 votes; the bound says nothing about noisy phases (a noisy unanimous entry has
resultant below `W`, and whether it clears `ρ*` is an empirical matter), nor about which entries carry the rule.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.ConsistencyThreshold

/-- The squared resultant of Z4 votes with class weights `A, B, C, D` (directions 1, i, −1, −i) is
`(A − C)² + (B − D)²`; it is bounded by the largest class `A` against everything else. -/
theorem z4_resultant_le (A B C D : ℝ) (hB : 0 ≤ B) (hC : 0 ≤ C) (hD : 0 ≤ D) (hCA : C ≤ A) :
    (A - C) ^ 2 + (B - D) ^ 2 ≤ A ^ 2 + (B + C + D) ^ 2 := by
  nlinarith [mul_nonneg hB hD, mul_nonneg hC hB, mul_nonneg hC hD, mul_nonneg hC (sub_nonneg.mpr hCA)]

/-- With dissent of weight at least `m` and a majority class, the squared resultant is at most `(W − m)² + m²`. -/
theorem split_le_of_dissent (A W m : ℝ) (hmaj : W / 2 ≤ A) (hdis : A ≤ W - m) :
    A ^ 2 + (W - A) ^ 2 ≤ (W - m) ^ 2 + m ^ 2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hdis) (by linarith : (0 : ℝ) ≤ 2 * A - W + (W - m - A))]

/-- Unanimous votes have resultant exactly the total weight. -/
theorem unanimous_resultant (W : ℝ) : (W - 0) ^ 2 + (0 - 0) ^ 2 = W ^ 2 := by ring

/-- Any dissent `0 < m ≤ W/2` puts the squared resultant strictly below full agreement `W²`. -/
theorem dissent_bound_lt_full (W m : ℝ) (hm : 0 < m) (hmW : m ≤ W / 2) :
    (W - m) ^ 2 + m ^ 2 < W ^ 2 := by
  nlinarith

/-- Hence the midpoint threshold strictly separates the two cases (on the resultant/W scale). -/
theorem midpoint_separates (W m : ℝ) (hW : 0 < W) (hm : 0 < m) (hmW : m ≤ W / 2) :
    Real.sqrt ((W - m) ^ 2 + m ^ 2) / W < (1 + Real.sqrt ((W - m) ^ 2 + m ^ 2) / W) / 2 ∧
      (1 + Real.sqrt ((W - m) ^ 2 + m ^ 2) / W) / 2 < 1 := by
  have hlt : Real.sqrt ((W - m) ^ 2 + m ^ 2) < W := by
    rw [Real.sqrt_lt' hW]; exact dissent_bound_lt_full W m hm hmW
  have hq : Real.sqrt ((W - m) ^ 2 + m ^ 2) / W < 1 := by rwa [div_lt_one hW]
  constructor <;> linarith

/-- The unweighted case: `N ≥ 2` buckets, one dissenting. -/
theorem count_bound (N : ℝ) (hN : 2 ≤ N) : (N - 1) ^ 2 + 1 < N ^ 2 := by
  nlinarith


/-! ## Registered nodes (rooting program 2026-10-14) -/

open Foundation.Meta in
section RegisteredNodes

def node_dissent_bound_lt_full : Foundation.Meta.NodeMeta :=
  { decl := ``dissent_bound_lt_full, rung := 0, kind := .proven, root := .controller,
    imports := ["MODEL: exact Z4 votes (the organism's votes are noisy)"],
    title := "The midpoint threshold ρ* strictly separates unanimous organ entries from any entry with dissent ≥ m",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_z4_resultant_le : Foundation.Meta.NodeMeta :=
  { decl := ``z4_resultant_le, rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "Z4 votes: the squared resultant is bounded by the largest class against everything else",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

end RegisteredNodes

end Foundation.Rung0.ConsistencyThreshold
