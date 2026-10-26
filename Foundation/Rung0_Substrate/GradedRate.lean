/-
Rung 0 (a learning rate graded by confidence replaces a counter) — A REGISTER'S CONFIDENCE IS A LEAKY AVERAGE OF ITS
REWARDS; AFTER k REWARDS FROM c₀ IT IS 1 − (1 − ρ)^k (1 − c₀). A WRITE RATE 1 + (B − 1)(1 − c) THEREFORE GIVES THE i-TH
REWARDED WRITE AFTER THE GATE OPENS THE EXTRA (B − 1)(1 − ρ)^i, AND THE WHOLE EXTRA LEARNING OVER ANY NUMBER OF WRITES IS
AT MOST (B − 1)(1 − ρ)/ρ: ABOUT WHAT THE OLD COUNTER SPENT (n (B − 1)), BUT SPREAD BY THE REGISTER'S OWN EVIDENCE AND
WITH NO COUNT TO KEEP.

In the organism (organism.py; v15/DESIGN.md 11.84, 11.88) a register's confidence c is updated on every reward,
c ↦ (1 − ρ) c + ρ (ρ = CONF_RATE = 0.3), and reset to 0 when the evidence gate opens on it. The old rule ("count")
boosted the next n = 3 rewarded writes after an opening by B = 5 (surprise_boost) and then stopped: a counter, which is
bookkeeping with no substrate meaning. The graded rule multiplies every write by g(B, c) = 1 + (B − 1)(1 − c): fully
boosted while the register is unsure, back to the base rate as its confidence builds. The evidence update precedes the
learning write, so the first rewarded write after an opening already sees c = ρ. The receipt below (d310) found the
graded rule trains better than the counter on both seed sets.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `conf_after_rewards`: after k consecutive rewards from c₀ the confidence is 1 − (1 − ρ)^k (1 − c₀).
* `graded_antitone`, `graded_zero`, `graded_one`: for B ≥ 1 the factor falls as confidence builds, from B at c = 0 to
  1 at c = 1.
* `graded_first_write`: the first rewarded write after an opening gets 1 + (B − 1)(1 − ρ) (3.8 at B = 5, ρ = 0.3:
  `graded_first_write_value`).
* `extra_after_reward`: the write that follows the (i + 1)-th reward after an opening gets the extra (B − 1)(1 − ρ)^(i+1).
* `graded_total_extra`: over k rewarded writes the extras sum to (B − 1)(1 − ρ)(1 − (1 − ρ)^k)/ρ;
  `graded_total_extra_le`: at most (B − 1)(1 − ρ)/ρ, whatever k (for 0 < ρ ≤ 1).
* `graded_budget_value`: at B = 5, ρ = 0.3 the budget is 28/3 ≈ 9.33 base writes, against the counter's 3 (B − 1) = 12.
* `graded_settles`: for 0 < ρ ≤ 1 the factor tends to 1 as rewards accumulate: no boost outlives the evidence.

SCOPE: runs of consecutive rewards only. In the code a failure decays the confidence to (1 − ρ) c (the leaky average
with reward 0) and its write is graded too (at RATE_AFTER_FAILURE); interleaved failures are not modelled here, and they
only lower c, so they raise the extra. The extra learning is counted in units of a base write, not in its effect on the
couplings; that the graded rule trains better (the receipt) is an experimental finding, not a theorem.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.GradedRate

open Foundation.Meta Filter Topology

/-- One reward's update of the confidence: `c ↦ (1 − ρ) c + ρ`. -/
def confStep (ρ c : ℝ) : ℝ := (1 - ρ) * c + ρ

/-- The confidence after `k` consecutive rewards from `c₀`. -/
def confAfter (ρ c₀ : ℝ) : ℕ → ℝ
  | 0 => c₀
  | k + 1 => confStep ρ (confAfter ρ c₀ k)

/-- The graded learning-rate factor `g(B, c) = 1 + (B − 1)(1 − c)`. -/
def gradedFactor (B c : ℝ) : ℝ := 1 + (B - 1) * (1 - c)

/-- **THE CONFIDENCE AFTER k REWARDS.** -/
theorem conf_after_rewards (ρ c₀ : ℝ) (k : ℕ) : confAfter ρ c₀ k = 1 - (1 - ρ) ^ k * (1 - c₀) := by
  induction k with
  | zero => simp [confAfter]
  | succ k ih =>
    simp only [confAfter, confStep, ih]
    ring

/-- **THE BOOST BACKS OFF AS CONFIDENCE BUILDS.** -/
theorem graded_antitone {B : ℝ} (hB : 1 ≤ B) : Antitone (gradedFactor B) := by
  intro c₁ c₂ h
  unfold gradedFactor
  nlinarith

theorem graded_zero (B : ℝ) : gradedFactor B 0 = B := by
  unfold gradedFactor
  ring

theorem graded_one (B : ℝ) : gradedFactor B 1 = 1 := by
  unfold gradedFactor
  ring

/-- **THE FIRST WRITE AFTER AN OPENING.** The confidence is updated before the write, so the first rewarded write after
the reset gets `1 + (B − 1)(1 − ρ)`. -/
theorem graded_first_write (B ρ : ℝ) : gradedFactor B (confAfter ρ 0 1) = 1 + (B - 1) * (1 - ρ) := by
  simp only [confAfter, confStep, gradedFactor]
  ring

/-- At `B = 5`, `ρ = 0.3` the first write after an opening gets the factor 3.8. -/
theorem graded_first_write_value : gradedFactor 5 (confAfter (3 / 10) 0 1) = 19 / 5 := by
  rw [graded_first_write]
  norm_num

/-- **THE EXTRA AT EACH WRITE.** The write after the `(i + 1)`-th reward since an opening gets the extra factor
`(B − 1)(1 − ρ)^(i+1)`. -/
theorem extra_after_reward (B ρ : ℝ) (i : ℕ) :
    gradedFactor B (confAfter ρ 0 (i + 1)) - 1 = (B - 1) * (1 - ρ) ^ (i + 1) := by
  rw [conf_after_rewards]
  unfold gradedFactor
  ring

/-- **THE TOTAL EXTRA LEARNING.** Over `k` rewarded writes after an opening the extras sum to
`(B − 1)(1 − ρ)(1 − (1 − ρ)^k)/ρ`. -/
theorem graded_total_extra (B : ℝ) {ρ : ℝ} (hρ : ρ ≠ 0) (k : ℕ) :
    ∑ i ∈ Finset.range k, (gradedFactor B (confAfter ρ 0 (i + 1)) - 1)
      = (B - 1) * (1 - ρ) * (1 - (1 - ρ) ^ k) / ρ := by
  simp_rw [extra_after_reward]
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ih]
    field_simp
    ring

/-- **THE BUDGET IS BOUNDED.** Whatever the number of writes, the total extra learning is at most
`(B − 1)(1 − ρ)/ρ`. -/
theorem graded_total_extra_le {B ρ : ℝ} (hB : 1 ≤ B) (hρ0 : 0 < ρ) (hρ1 : ρ ≤ 1) (k : ℕ) :
    ∑ i ∈ Finset.range k, (gradedFactor B (confAfter ρ 0 (i + 1)) - 1) ≤ (B - 1) * (1 - ρ) / ρ := by
  rw [graded_total_extra B hρ0.ne' k]
  have h1 : 0 ≤ 1 - ρ := by linarith
  have hpow : 0 ≤ (1 - ρ) ^ k := pow_nonneg h1 k
  have hc : 0 ≤ (B - 1) * (1 - ρ) := mul_nonneg (by linarith) h1
  apply div_le_div_of_nonneg_right _ hρ0.le
  have : (B - 1) * (1 - ρ) * (1 - (1 - ρ) ^ k) ≤ (B - 1) * (1 - ρ) * 1 :=
    mul_le_mul_of_nonneg_left (by linarith) hc
  linarith

/-- At `B = 5`, `ρ = 0.3` the graded budget is `28/3 ≈ 9.33` base writes, against the counter's `3 (B − 1) = 12`. -/
theorem graded_budget_value : ((5 : ℝ) - 1) * (1 - 3 / 10) / (3 / 10) = 28 / 3 ∧ (28 / 3 : ℝ) < 3 * (5 - 1) := by
  norm_num

/-- **NO BOOST OUTLIVES THE EVIDENCE.** For `0 < ρ ≤ 1` the factor tends to the base rate 1 as rewards accumulate. -/
theorem graded_settles (B c₀ : ℝ) {ρ : ℝ} (hρ0 : 0 < ρ) (hρ1 : ρ ≤ 1) :
    Tendsto (fun k => gradedFactor B (confAfter ρ c₀ k)) atTop (𝓝 1) := by
  have hlim : Tendsto (fun k : ℕ => (1 - ρ) ^ k) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (by linarith) (by linarith)
  have e : (fun k => gradedFactor B (confAfter ρ c₀ k)) = fun k => 1 + (B - 1) * ((1 - ρ) ^ k * (1 - c₀)) := by
    funext k
    rw [conf_after_rewards]
    unfold gradedFactor
    ring
  rw [e]
  have h2 : Tendsto (fun k : ℕ => 1 + (B - 1) * ((1 - ρ) ^ k * (1 - c₀))) atTop
      (𝓝 (1 + (B - 1) * (0 * (1 - c₀)))) :=
    tendsto_const_nhds.add (tendsto_const_nhds.mul (hlim.mul tendsto_const_nhds))
  simpa using h2

/-! ## Bounded theorem-graph surface -/

def node_conf_after_rewards : NodeMeta :=
  { decl := ``conf_after_rewards, rung := 0, kind := .proven, root := .mathematics,
    title := "After k consecutive rewards from c0 a leaky reward average c -> (1 - rho) c + rho is 1 - (1 - rho)^k (1 - c0)",
    paper := "GradedRate.lean; v15/DESIGN.md 11.84" }

def node_graded_antitone : NodeMeta :=
  { decl := ``graded_antitone, rung := 0, kind := .proven, root := .mathematics,
    title := "The graded learning-rate factor 1 + (B - 1)(1 - c) falls as confidence builds, from B at c = 0 to 1 at c = 1",
    paper := "GradedRate.lean; v15/DESIGN.md 11.84" }

def node_graded_first_write : NodeMeta :=
  { decl := ``graded_first_write, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: organism.py: the evidence (confidence) update precedes the learning write, and the gate's opening resets the confidence to 0"],
    title := "The first rewarded write after the gate opens gets the factor 1 + (B - 1)(1 - rho) (3.8 at B = 5, rho = 0.3)",
    paper := "GradedRate.lean; v15/DESIGN.md 11.84" }

def node_extra_after_reward : NodeMeta :=
  { decl := ``extra_after_reward, rung := 0, kind := .proven, root := .mathematics,
    title := "The write after the (i + 1)-th reward since an opening gets the extra factor (B - 1)(1 - rho)^(i+1)",
    paper := "GradedRate.lean; v15/DESIGN.md 11.84" }

def node_graded_total_extra : NodeMeta :=
  { decl := ``graded_total_extra, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.88, d310 (dev seeds 105-120): graded rate (n4_gr_av) training success 0.968 / 0.967 on sets A / B against 0.905 / 0.882 with the counted boost (d305 n4_cb); R5 15/16"],
    title := "Over k rewarded writes after an opening the graded rule's extra learning is (B - 1)(1 - rho)(1 - (1 - rho)^k)/rho",
    paper := "GradedRate.lean; v15/DESIGN.md 11.88" }

def node_graded_total_extra_le : NodeMeta :=
  { decl := ``graded_total_extra_le, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.88, d310 (dev seeds 105-120): graded rate (n4_gr_av) training success 0.968 / 0.967 on sets A / B against 0.905 / 0.882 with the counted boost (d305 n4_cb); R5 15/16"],
    title := "The graded rule's total extra learning is at most (B - 1)(1 - rho)/rho whatever the number of writes (28/3 at B = 5, rho = 0.3, against the counter's 12), with no count to keep",
    paper := "GradedRate.lean; v15/DESIGN.md 11.88" }

def node_graded_settles : NodeMeta :=
  { decl := ``graded_settles, rung := 0, kind := .proven, root := .mathematics,
    title := "The graded factor tends to the base rate 1 as rewards accumulate: no boost outlives the evidence",
    paper := "GradedRate.lean; v15/DESIGN.md 11.88" }

end Foundation.Rung0.GradedRate
