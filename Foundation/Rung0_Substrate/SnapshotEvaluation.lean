/-
Rung 0 (a substrate design, stated over its own representation) — THE FROZEN EVALUATION: AN EVALUATION THAT WRITES
NOTHING READS THE ORGANISM'S STATE AT ONE SNAPSHOT, SO EACH UNIT'S SHARE IS DECIDED BY THE STATE IT WAS CAUGHT IN. ITS
EXPECTATION IS THE MEAN OF THE UNITS' EXPECTED SHARES; WITH THE UNITS INDEPENDENT ITS VARIANCE IS AT MOST
(1/N²) Σ m_u (1 − m_u) ≤ 1/(4N); AND A RIGHT-STATE PROBABILITY OF AT LEAST q̄ PER UNIT GIVES AN EXPECTED ACCURACY OF AT
LEAST q̄ a_R.

DESIGN 11.214 (2026-11-08): the ladder's evaluations (history_world's, learn = False: no writes, no confidence or
avoidance updates) jump by whole units between checkpoints (L32 105 tag 0: 0.828 at P 160, 0.602 at P 256, while its
training ended near 0.78). A unit's 48 evaluation trials all meet the same frozen state: an owner caught unsure and
holding an avoidance of its own answer (a stolen failure just before the snapshot) answers wrong on all of them, while in
training its next reward would clear it within a few trials. The late training share q of AnswerChain predicts the late
evaluation's mean (0.843 → 0.810, 0.761 → 0.727, 0.855 → 0.885, 0.878 → 0.857 on four runs), with whole-unit noise.

THE MODEL. N units; on a probability space, unit u's evaluation share Y_u ∈ [0, 1] (its right answers over its trials),
the evaluation's accuracy A = (1/N) Σ_u Y_u (`evalAcc`). A unit caught in a right-answering state answers right with
probability at least a_R on each trial, so E[Y_u] ≥ a_R P(right state).

WHAT IS PROVEN (kernel-checked; Mathlib's probability theory; no new axiom, no sorry):
* `evalAcc_mean`: E[A] = (1/N) Σ_u E[Y_u].
* `unit_variance_le`: a share in [0, 1] has variance at most m (1 − m) (Mathlib's `variance_le_sub_mul_sub`).
* `evalAcc_variance_le` (THE SNAPSHOT NOISE): pairwise independent units give Var A ≤ (1/N²) Σ_u m_u (1 − m_u).
* `evalAcc_variance_le_quarter`: so Var A ≤ 1/(4N); at N = 8 the evaluation's standard deviation is at most 0.177.
* `evalAcc_mean_ge`: if every unit's expected share is at least q̄ a_R, the expected accuracy is at least q̄ a_R (the
  link from AnswerChain's share at the snapshot to the evaluation, in expectation).
* `organism_sd_bound`: at m = 4/5 on all 8 units the variance bound is 1/50 (standard deviation √0.02 ≈ 0.14); one unit
  is 1/8 of the accuracy.

SCOPE (what is NOT shown). Independence of the units at the snapshot is a hypothesis (their homes are distinct, but the
lit address and stolen trials couple them). The right-state probability at the snapshot is AnswerChain's share only if
the snapshot falls at a random point of the chain; that, and a_R, are hypotheses. The chance floor (an unlearned unit
still answers right a quarter of the time) is inside Y_u's range and not modelled separately. Nothing here is a lower
bound on the variance: anti-concentration (how often a run falls a unit or more below its mean) is not proven.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.AnswerChain

namespace Foundation.Rung0.SnapshotEvaluation

open Foundation.Meta
open MeasureTheory ProbabilityTheory

variable {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]

/-- The frozen evaluation's accuracy: the mean of the `N` units' shares. -/
noncomputable def evalAcc {N : ℕ} (Y : Fin N → Ω → ℝ) : Ω → ℝ := fun ω => (1 / (N : ℝ)) * ∑ u, Y u ω

omit [IsProbabilityMeasure μ] in
theorem evalAcc_mean {N : ℕ} (Y : Fin N → Ω → ℝ) (hY : ∀ u, Integrable (Y u) μ) :
    ∫ ω, evalAcc Y ω ∂μ = (1 / (N : ℝ)) * ∑ u, ∫ ω, Y u ω ∂μ := by
  unfold evalAcc
  rw [integral_const_mul, integral_finsetSum _ fun u _ => hY u]

/-- A share in `[0, 1]` has variance at most `m (1 − m)`. -/
theorem unit_variance_le {X : Ω → ℝ} (hX : AEMeasurable X μ) (hb : ∀ᵐ ω ∂μ, X ω ∈ Set.Icc (0 : ℝ) 1) :
    variance X μ ≤ (1 - μ[X]) * (μ[X] - 0) :=
  variance_le_sub_mul_sub hb hX

theorem memLp_two_of_unit {X : Ω → ℝ} (hX : AEMeasurable X μ) (hb : ∀ᵐ ω ∂μ, X ω ∈ Set.Icc (0 : ℝ) 1) :
    MemLp X 2 μ := by
  refine MemLp.of_bound hX.aestronglyMeasurable 1 ?_
  filter_upwards [hb] with ω hω
  rw [Real.norm_eq_abs, abs_le]
  exact ⟨by linarith [hω.1], hω.2⟩

/-- **THE SNAPSHOT NOISE.** With the units pairwise independent, the frozen evaluation's variance is at most
`(1/N²) Σ_u m_u (1 − m_u)`. -/
theorem evalAcc_variance_le {N : ℕ} (Y : Fin N → Ω → ℝ) (hm : ∀ u, AEMeasurable (Y u) μ)
    (hb : ∀ u, ∀ᵐ ω ∂μ, Y u ω ∈ Set.Icc (0 : ℝ) 1) (hind : Pairwise fun u v => IndepFun (Y u) (Y v) μ) :
    variance (evalAcc Y) μ ≤ (1 / (N : ℝ)) ^ 2 * ∑ u, (1 - μ[Y u]) * μ[Y u] := by
  have hL : ∀ u, MemLp (Y u) 2 μ := fun u => memLp_two_of_unit (hm u) (hb u)
  have hfun : evalAcc Y = fun ω => (1 / (N : ℝ)) * (∑ u, Y u) ω := by
    funext ω; simp [evalAcc, Finset.sum_apply]
  rw [hfun, variance_const_mul]
  have hsum : variance (∑ u, Y u) μ = ∑ u, variance (Y u) μ :=
    IndepFun.variance_sum (fun u _ => hL u) (fun u _ v _ huv => hind huv)
  rw [hsum]
  apply mul_le_mul_of_nonneg_left _ (sq_nonneg _)
  apply Finset.sum_le_sum
  intro u _
  have := unit_variance_le (hm u) (hb u)
  simpa using this

/-- The variance bound is at most `1/(4N)`: at `N = 8`, a standard deviation of at most `√(1/32) ≈ 0.177`. -/
theorem evalAcc_variance_le_quarter {N : ℕ} (hN : 0 < N) (Y : Fin N → Ω → ℝ) (hm : ∀ u, AEMeasurable (Y u) μ)
    (hb : ∀ u, ∀ᵐ ω ∂μ, Y u ω ∈ Set.Icc (0 : ℝ) 1) (hind : Pairwise fun u v => IndepFun (Y u) (Y v) μ) :
    variance (evalAcc Y) μ ≤ 1 / (4 * N) := by
  refine (evalAcc_variance_le Y hm hb hind).trans ?_
  have hq : ∀ u, (1 - μ[Y u]) * μ[Y u] ≤ 1 / 4 := fun u => by nlinarith [sq_nonneg (μ[Y u] - 1 / 2)]
  have hs : ∑ u, (1 - μ[Y u]) * μ[Y u] ≤ (N : ℝ) * (1 / 4) := by
    calc ∑ u, (1 - μ[Y u]) * μ[Y u] ≤ ∑ _u : Fin N, (1 / 4 : ℝ) := Finset.sum_le_sum fun u _ => hq u
      _ = (N : ℝ) * (1 / 4) := by simp
  have hNpos : (0 : ℝ) < N := by exact_mod_cast hN
  calc (1 / (N : ℝ)) ^ 2 * ∑ u, (1 - μ[Y u]) * μ[Y u] ≤ (1 / (N : ℝ)) ^ 2 * (N * (1 / 4)) :=
        mul_le_mul_of_nonneg_left hs (sq_nonneg _)
    _ = 1 / (4 * N) := by field_simp

omit [IsProbabilityMeasure μ] in
/-- If every unit's expected share is at least `q̄ a_R`, so is the evaluation's expected accuracy. -/
theorem evalAcc_mean_ge {N : ℕ} (hN : 0 < N) (Y : Fin N → Ω → ℝ) (hY : ∀ u, Integrable (Y u) μ) {qbar aR : ℝ}
    (hu : ∀ u, qbar * aR ≤ ∫ ω, Y u ω ∂μ) : qbar * aR ≤ ∫ ω, evalAcc Y ω ∂μ := by
  rw [evalAcc_mean Y hY]
  have hNpos : (0 : ℝ) < N := by exact_mod_cast hN
  have hs : (N : ℝ) * (qbar * aR) ≤ ∑ u, ∫ ω, Y u ω ∂μ := by
    calc (N : ℝ) * (qbar * aR) = ∑ _u : Fin N, qbar * aR := by simp
      _ ≤ ∑ u, ∫ ω, Y u ω ∂μ := Finset.sum_le_sum fun u _ => hu u
  rw [one_div, inv_mul_eq_div, le_div_iff₀ hNpos]
  linarith

/-- At `m = 4/5` on all eight units the variance bound is `1/50` (a standard deviation of about 0.14). -/
theorem organism_sd_bound : (1 / (8 : ℝ)) ^ 2 * (8 * ((1 - 4 / 5) * (4 / 5))) = 1 / 50 := by norm_num

/-! ## Bounded theorem-graph surface -/

def node_evalAcc_variance_le : NodeMeta :=
  { decl := ``evalAcc_variance_le, rung := 0, kind := .proven, root := .mathematics,
    title := "THE SNAPSHOT NOISE: a frozen evaluation averaging N pairwise independent unit shares in [0, 1] has variance at most (1/N^2) sum m_u (1 - m_u)",
    paper := "SnapshotEvaluation.lean; DESIGN 11.214 (the evaluation freezes a transient)",
    imports := ["the units' independence at the snapshot (hypothesis)"] }

def node_evalAcc_variance_le_quarter : NodeMeta :=
  { decl := ``evalAcc_variance_le_quarter, rung := 0, kind := .proven, root := .mathematics,
    title := "A frozen evaluation of N independent units has variance at most 1/(4N): at 8 units a standard deviation of at most 0.177",
    paper := "SnapshotEvaluation.lean; DESIGN 11.214" }

def node_evalAcc_mean_ge : NodeMeta :=
  { decl := ``evalAcc_mean_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "Every unit's expected share at least q_bar a_R puts the frozen evaluation's expected accuracy at least q_bar a_R (AnswerChain's share at the snapshot, in expectation)",
    paper := "SnapshotEvaluation.lean; AnswerChain.lean; DESIGN 11.214",
    imports := ["the snapshot falls at a random point of the answer chain; a_R (hypotheses)"] }

def node_organism_sd_bound : NodeMeta :=
  { decl := ``organism_sd_bound, rung := 0, kind := .proven, root := .unrooted,
    title := "At a right-state share of 4/5 on the ladder's 8 units the frozen evaluation's variance bound is 1/50 (standard deviation about 0.14)",
    paper := "SnapshotEvaluation.lean; DESIGN 11.214",
    imports := ["receipt: 8 units (contexts c and c + 4 share a class and the answer); late shares 0.76-0.88 (answer_chain.py)"] }

end Foundation.Rung0.SnapshotEvaluation
