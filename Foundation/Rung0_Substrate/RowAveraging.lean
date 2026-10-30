/-
Rung 0 (a substrate design, stated over its own representation) — A ROW WRITTEN BY A FIXED STEP STOPS LEARNING A WEAK
DIRECTION; A ROW THAT AVERAGES LEARNS IT, AND ITS REACH IN DEPTH GROWS AS A POWER OF ITS EXPERIENCE.

A memory's row reads the bank at its cue's onset; it is written toward the readings where its answer works. In the
history world the deciding item holds a share `s²` of the reading's power that falls with its depth `D`
(BankReadingHorizon: `s² ≤ D^{-2a}` under a read exponent `a`); the rest is the other items and the bells' noise, of
power `σ²` per reading. THE MODEL: the readings are `x_n = s u + ξ_n` with the noise `ξ_n` independent, of mean zero
and power `σ²`. A row written by a FIXED step `η`, `w ↦ (1 - η) w + η x`, keeps a noise power `v` that follows
`v ↦ (1 - η)² v + η² σ²` (independence: the variance of a sum of independent terms adds), and its mean converges to
`s u`. A row that AVERAGES (step `1/(n+1)` at its `(n+1)`-th write) holds the mean of its readings, noise `σ²/n`.
(The organism's delta rule `W ↦ W + η (t - W·a) a` behaves the same way in its steady state: its weight noise is
proportional to `η`, Widrow's misadjustment; the organism's row step is `η = 0.5`, DESIGN 11.145.)

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `varStep_fixed`, `varStep_sub_fixed`, `varStep_iterate_tendsto`: the fixed-step row's noise has exactly one resting
  value `v* = η σ² / (2 - η)`, reached geometrically (ratio `(1 - η)²`) from any start, for `0 < η < 2`.
* `avgStep_eq`, `avg_var_eq`: the averaging row's noise after `n` writes is exactly `σ²/n` (from one reading on).
* `snr_fixed`: THE FIXED STEP'S CEILING. The resting signal-to-noise ratio `s² / v*` equals `s² (2 - η) / (η σ²)`,
  whatever the training: at `η = 1/2` it is `3 s² / σ²`, so a direction holding 2% of the reading (DEPTH 8) rests at an
  SNR of about 0.06.
* `snr_avg`, `snr_avg_unbounded`: the averaging row's SNR is `n s² / σ²`, beyond any level after enough writes.
* `reach_fixed_iff`, `reach_avg_iff`: WITH `s² = D^{-2a}`, the depths a row reads at SNR at least `ρ` are, for the
  fixed step, `D ≤ (ρ η σ² / (2 - η))^{-1/(2a)}`, a constant; for the averaging row after `n` writes,
  `D ≤ (n / (ρ σ²))^{1/(2a)}`: the reach grows as a POWER OF THE EXPERIENCE.
* `avgAfter_closer_old_iff`, `fixedAfter_half_closer_new`: THE PRICE. That reach needs a stationary target. After
  `n` readings of one target and `m` of a changed one, an averaging row stays at least as close to the old target
  exactly while `m ≤ n`; the fixed step `1/2` is closer to the new one after two writes (DESIGN 11.146: with
  averaging rows the sibling search, which reassigns homes, kept re-recruiting slots whose rows no longer moved).

SCOPE (what is NOT shown): the variance recursion is the model (it holds for independent noise; not derived from a
probability space here); one direction and one row; the readings' share is taken from BankReadingHorizon's bound as an
equality; nothing about the slots that would hold the answers (DESIGN 11.145: with ideal rows on the slots that exist,
the proxy reached 0.97 / 0.57 at DEPTH 6 and 0.56 / 0.37 at DEPTH 8), nor that the organism learns better with it.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.RowAveraging

open Foundation.Meta
open Filter
open scoped Topology

/-- One write of a fixed-step row: the noise power `v ↦ (1 - η)² v + η² σ²`. -/
def varStep (η σ2 v : ℝ) : ℝ := (1 - η) ^ 2 * v + η ^ 2 * σ2

/-- The fixed-step row's resting noise power `η σ² / (2 - η)`. -/
noncomputable def varFixed (η σ2 : ℝ) : ℝ := η * σ2 / (2 - η)

/-- One write of the averaging row at its `(n+1)`-th reading: `v ↦ (n/(n+1))² v + (1/(n+1))² σ²`. -/
noncomputable def avgStep (σ2 : ℝ) (n : ℕ) (v : ℝ) : ℝ :=
  ((n : ℝ) / (n + 1)) ^ 2 * v + (1 / ((n : ℝ) + 1)) ^ 2 * σ2

/-- The averaging row's noise after `n ≥ 1` writes, from the first reading's `σ²`. -/
noncomputable def avgVar (σ2 : ℝ) : ℕ → ℝ
  | 0 => σ2
  | n + 1 => avgStep σ2 (n + 1) (avgVar σ2 n)

theorem varStep_fixed {η σ2 : ℝ} (h2 : η < 2) (h0 : 0 < η) : varStep η σ2 (varFixed η σ2) = varFixed η σ2 := by
  unfold varStep varFixed
  have hd : (2 - η) ≠ 0 := by linarith
  field_simp
  ring

theorem varStep_sub_fixed {η σ2 : ℝ} (h2 : η < 2) (h0 : 0 < η) (v : ℝ) :
    varStep η σ2 v - varFixed η σ2 = (1 - η) ^ 2 * (v - varFixed η σ2) := by
  have hfix := varStep_fixed (σ2 := σ2) h2 h0
  have : varStep η σ2 v - varStep η σ2 (varFixed η σ2) = (1 - η) ^ 2 * (v - varFixed η σ2) := by
    unfold varStep; ring
  rw [hfix] at this
  exact this

theorem varStep_iterate_sub {η σ2 : ℝ} (h2 : η < 2) (h0 : 0 < η) (v₀ : ℝ) (n : ℕ) :
    (varStep η σ2)^[n] v₀ - varFixed η σ2 = ((1 - η) ^ 2) ^ n * (v₀ - varFixed η σ2) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply', varStep_sub_fixed h2 h0, ih]
    ring

/-- From any start the fixed-step row's noise converges to `η σ² / (2 - η)`. -/
theorem varStep_iterate_tendsto {η σ2 : ℝ} (h2 : η < 2) (h0 : 0 < η) (v₀ : ℝ) :
    Tendsto (fun n => (varStep η σ2)^[n] v₀) atTop (𝓝 (varFixed η σ2)) := by
  have hq0 : 0 ≤ (1 - η) ^ 2 := sq_nonneg _
  have hq1 : (1 - η) ^ 2 < 1 := by nlinarith
  have hpow : Tendsto (fun n : ℕ => ((1 - η) ^ 2) ^ n) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one hq0 hq1
  have h : Tendsto (fun n : ℕ => varFixed η σ2 + ((1 - η) ^ 2) ^ n * (v₀ - varFixed η σ2)) atTop
      (𝓝 (varFixed η σ2 + 0 * (v₀ - varFixed η σ2))) := (hpow.mul_const _).const_add _
  rw [zero_mul, add_zero] at h
  refine h.congr (fun n => ?_)
  have := varStep_iterate_sub h2 h0 v₀ n (σ2 := σ2)
  linarith

/-- The averaging step keeps the noise at `σ²/n`: from `σ²/n` the `(n+1)`-th write gives `σ²/(n+1)`. -/
theorem avgStep_eq (σ2 : ℝ) {n : ℕ} (hn : 0 < n) : avgStep σ2 n (σ2 / n) = σ2 / ((n : ℝ) + 1) := by
  unfold avgStep
  have hn' : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
  have hn1 : (n : ℝ) + 1 ≠ 0 := by positivity
  field_simp

/-- The averaging row's noise after `n + 1` readings is exactly `σ²/(n + 1)`. -/
theorem avg_var_eq (σ2 : ℝ) (n : ℕ) : avgVar σ2 n = σ2 / ((n : ℝ) + 1) := by
  induction n with
  | zero => simp [avgVar]
  | succ n ih =>
    simp only [avgVar]
    rw [ih]
    have h := avgStep_eq σ2 (n := n + 1) (Nat.succ_pos n)
    push_cast at h ⊢
    rw [h]

/-- THE FIXED STEP'S CEILING: the resting signal-to-noise ratio does not depend on the training. -/
theorem snr_fixed {η σ2 s2 : ℝ} (h2 : η < 2) (h0 : 0 < η) (hσ : 0 < σ2) :
    s2 / varFixed η σ2 = s2 * (2 - η) / (η * σ2) := by
  unfold varFixed
  have hd : (2 - η) ≠ 0 := by linarith
  have hη : η ≠ 0 := h0.ne'
  have hσ' : σ2 ≠ 0 := hσ.ne'
  field_simp

/-- The averaging row's SNR after `n + 1` readings: `(n + 1) s² / σ²`. -/
theorem snr_avg {σ2 s2 : ℝ} (hσ : 0 < σ2) (n : ℕ) : s2 / avgVar σ2 n = ((n : ℝ) + 1) * s2 / σ2 := by
  rw [avg_var_eq]
  have hσ' : σ2 ≠ 0 := hσ.ne'
  have hn1 : (n : ℝ) + 1 ≠ 0 := by positivity
  field_simp

/-- ... which passes any level `ρ` once `n + 1 ≥ ρ σ² / s²`. -/
theorem snr_avg_unbounded {σ2 s2 ρ : ℝ} (hσ : 0 < σ2) (hs : 0 < s2) :
    ∃ N : ℕ, ∀ n ≥ N, ρ ≤ s2 / avgVar σ2 n := by
  obtain ⟨N, hN⟩ := exists_nat_ge (ρ * σ2 / s2)
  refine ⟨N, fun n hn => ?_⟩
  rw [snr_avg hσ, le_div_iff₀ hσ]
  have hnN : (N : ℝ) ≤ n := by exact_mod_cast hn
  have h1 : ρ * σ2 / s2 ≤ (n : ℝ) + 1 := by linarith
  rw [div_le_iff₀ hs] at h1
  linarith

/-- The share of the deciding item at depth `D` under a read exponent `a` (BankReadingHorizon's bound, as the model). -/
noncomputable def share (a D : ℝ) : ℝ := D ^ (-(2 * a))

/-- A level `c > 0` is reached by `D^{-2a}` exactly up to the depth `c^{-1/(2a)}`. -/
theorem share_ge_iff {a D c : ℝ} (ha : 0 < a) (hD : 0 < D) (hc : 0 < c) :
    c ≤ share a D ↔ D ≤ c ^ (-(1 / (2 * a))) := by
  unfold share
  have h2a : 0 < 2 * a := by linarith
  constructor
  · intro h
    have h' : c ^ (-(1 / (2 * a))) ≥ (D ^ (-(2 * a))) ^ (-(1 / (2 * a))) := by
      apply Real.rpow_le_rpow_of_nonpos hc h
      have : 0 < 1 / (2 * a) := by positivity
      linarith
    rw [← Real.rpow_mul hD.le] at h'
    have hexp : -(2 * a) * -(1 / (2 * a)) = 1 := by field_simp
    rw [hexp, Real.rpow_one] at h'
    exact h'
  · intro h
    have hneg : -(2 * a) ≤ 0 := by linarith
    have h' : (c ^ (-(1 / (2 * a)))) ^ (-(2 * a)) ≤ D ^ (-(2 * a)) :=
      Real.rpow_le_rpow_of_nonpos hD h hneg
    rw [← Real.rpow_mul hc.le] at h'
    have hexp : -(1 / (2 * a)) * -(2 * a) = 1 := by field_simp
    rw [hexp, Real.rpow_one] at h'
    exact h'

/-- THE FIXED STEP'S REACH: the depths read at resting SNR at least `ρ` are those up to a constant. -/
theorem reach_fixed_iff {η σ2 ρ a D : ℝ} (h2 : η < 2) (h0 : 0 < η) (hσ : 0 < σ2) (hρ : 0 < ρ) (ha : 0 < a)
    (hD : 0 < D) :
    ρ ≤ share a D / varFixed η σ2 ↔ D ≤ (ρ * η * σ2 / (2 - η)) ^ (-(1 / (2 * a))) := by
  have hv : 0 < varFixed η σ2 := by unfold varFixed; apply div_pos (mul_pos h0 hσ); linarith
  rw [le_div_iff₀ hv]
  have hc : 0 < ρ * η * σ2 / (2 - η) := by apply div_pos (by positivity); linarith
  have hrw : ρ * varFixed η σ2 = ρ * η * σ2 / (2 - η) := by unfold varFixed; ring
  rw [hrw]
  exact share_ge_iff ha hD hc

/-- THE AVERAGING ROW'S REACH after `n + 1` readings: up to `((n + 1) / (ρ σ²))^{1/(2a)}`, a power of the experience. -/
theorem reach_avg_iff {σ2 ρ a D : ℝ} (hσ : 0 < σ2) (hρ : 0 < ρ) (ha : 0 < a) (hD : 0 < D) (n : ℕ) :
    ρ ≤ share a D / avgVar σ2 n ↔ D ≤ (ρ * σ2 / ((n : ℝ) + 1)) ^ (-(1 / (2 * a))) := by
  have hv : 0 < avgVar σ2 n := by rw [avg_var_eq]; positivity
  rw [le_div_iff₀ hv, avg_var_eq]
  have hc : 0 < ρ * σ2 / ((n : ℝ) + 1) := by positivity
  have hrw : ρ * (σ2 / ((n : ℝ) + 1)) = ρ * σ2 / ((n : ℝ) + 1) := by ring
  rw [hrw]
  exact share_ge_iff ha hD hc

/-! ## The price: an averaging row follows a changed target only as fast as it has learned

DESIGN 11.146 (d376 probes): with the averaging rows the organism's sibling search kept re-recruiting slots whose rows
no longer moved, and DEPTH 8 fell to chance. The premise of the reach above is a STATIONARY target; when the target
moves (a home reassigned to another context), the averaging row's experience is what holds it back. -/

/-- The averaging row's mean after `n` readings of an old target `a` and then `m` of a changed one `b`. -/
noncomputable def avgAfter (a b : ℝ) (n m : ℕ) : ℝ := (n * a + m * b) / (n + m)

/-- **AN AVERAGING ROW FOLLOWS A CHANGE ONLY AS FAST AS IT HAS LEARNED.** After `n` readings of `a` and `m` of a changed
target `b ≠ a`, it is at least as close to the old target as to the new one exactly while `m ≤ n`. -/
theorem avgAfter_closer_old_iff {a b : ℝ} (hab : a ≠ b) {n m : ℕ} (hnm : 0 < n + m) :
    |avgAfter a b n m - a| ≤ |avgAfter a b n m - b| ↔ m ≤ n := by
  unfold avgAfter
  have hpos : (0 : ℝ) < n + m := by exact_mod_cast hnm
  have hne : (n : ℝ) + m ≠ 0 := hpos.ne'
  have e1 : (n * a + m * b) / (n + m) - a = m * (b - a) / (n + m) := by
    rw [eq_div_iff hne, sub_mul, div_mul_cancel₀ _ hne]; ring
  have e2 : (n * a + m * b) / (n + m) - b = n * (a - b) / (n + m) := by
    rw [eq_div_iff hne, sub_mul, div_mul_cancel₀ _ hne]; ring
  have hd : 0 < |a - b| := abs_pos.2 (sub_ne_zero.2 hab)
  rw [e1, e2, abs_div, abs_div, abs_of_pos hpos, abs_mul, abs_mul, abs_sub_comm b a,
    Nat.abs_cast m, Nat.abs_cast n]
  constructor
  · intro h
    have h' : (m : ℝ) * |a - b| ≤ n * |a - b| := (div_le_div_iff_of_pos_right hpos).1 h
    exact_mod_cast le_of_mul_le_mul_right h' hd
  · intro h
    apply (div_le_div_iff_of_pos_right hpos).2
    exact mul_le_mul_of_nonneg_right (by exact_mod_cast h) hd.le

/-- The fixed-step row's mean `m` writes after its target changed from `a` to `b` (from rest at `a`). -/
noncomputable def fixedAfter (η a b : ℝ) (m : ℕ) : ℝ := b + (a - b) * (1 - η) ^ m

/-- **A FIXED-STEP ROW FOLLOWS AT ONCE.** At the organism's step `η = 1/2` the row is strictly closer to the new target
after two writes, however long it had learned the old one. -/
theorem fixedAfter_half_closer_new {a b : ℝ} (hab : a ≠ b) {m : ℕ} (hm : 2 ≤ m) :
    |fixedAfter (1 / 2) a b m - b| < |fixedAfter (1 / 2) a b m - a| := by
  unfold fixedAfter
  have e1 : b + (a - b) * (1 - 1 / 2) ^ m - b = (a - b) * (1 / 2) ^ m := by ring
  have e2 : b + (a - b) * (1 - 1 / 2) ^ m - a = (a - b) * ((1 / 2) ^ m - 1) := by ring
  have hd : 0 < |a - b| := abs_pos.2 (sub_ne_zero.2 hab)
  have hp : (1 / 2 : ℝ) ^ m ≤ 1 / 4 := by
    calc (1 / 2 : ℝ) ^ m ≤ (1 / 2) ^ 2 := pow_le_pow_of_le_one (by norm_num) (by norm_num) hm
      _ = 1 / 4 := by norm_num
  have hp0 : 0 < (1 / 2 : ℝ) ^ m := by positivity
  have hneg : (1 / 2 : ℝ) ^ m - 1 < 0 := by linarith
  rw [e1, e2, abs_mul, abs_mul, abs_of_pos hp0, abs_of_neg hneg]
  apply mul_lt_mul_of_pos_left _ hd
  linarith

/-! ## Bounded theorem-graph surface -/

def node_snr_fixed : NodeMeta :=
  { decl := ``snr_fixed, rung := 0, kind := .proven, root := .mathematics,
    title := "A ROW WRITTEN BY A FIXED STEP eta RESTS AT SNR s^2 (2 - eta)/(eta sigma^2), WHATEVER THE TRAINING: a direction holding 2% of the reading stays below noise at eta = 1/2",
    paper := "RowAveraging.lean; DESIGN 11.145-11.146 (d371-d376)" }

def node_avg_var_eq : NodeMeta :=
  { decl := ``avg_var_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "A row that averages its readings (step 1/n) holds noise sigma^2/n: its SNR grows without bound with experience",
    paper := "RowAveraging.lean; DESIGN 11.146" }

def node_reach_avg_iff : NodeMeta :=
  { decl := ``reach_avg_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "THE REACH GROWS AS A POWER OF EXPERIENCE: with the deciding item's share D^(-2a), an averaging row reads every depth up to ((n+1)/(rho sigma^2))^(1/(2a)); a fixed step's reach is a constant",
    paper := "RowAveraging.lean; DESIGN 11.146" }

def node_avgAfter_closer_old_iff : NodeMeta :=
  { decl := ``avgAfter_closer_old_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "THE PRICE OF AVERAGING: after n readings of one target and m of a changed one, an averaging row stays at least as close to the old target exactly while m <= n (a fixed step of 1/2 follows in two writes)",
    paper := "RowAveraging.lean; DESIGN 11.146 (the averaging rows fail at DEPTH 8)" }

end Foundation.Rung0.RowAveraging
