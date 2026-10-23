/-
Rung 0 (a substrate design for a controller decision) — A LEAKY SURPRISE VARIABLE IMPLEMENTS THE EVIDENCE GATE: IT
NEVER OPENS MORE EASILY THAN THE DIGITAL RESET-CUSUM, AND IT OPENS AFTER A RULE CHANGE IFF ITS SATURATION EXCEEDS THE
THRESHOLD.

EvidenceGatedRevision.lean proves the digital gate: a failure of the remembered action adds `inc`, a success resets
to 0, the memory reopens at `h`; the statistic is `inc × (the current failure run)` (`stat_eq_inc_mul_run`).
DESIGN 11.54 section 2c proposes its physical form: a slow SURPRISE variable per register that charges by `inc` on a
failed read while the register is lit, leaks by a factor `ρ` per trial, and is discharged by the reward broadcast on
a success. Its statistic after a run of `n` failures is `inc · G ρ n` with `G ρ n = 1 + ρ + … + ρⁿ⁻¹`.

WHAT IS PROVEN (kernel-checked; Mathlib + the canon EvidenceGatedRevision):
* `leakyStat_eq`: the leaky statistic is `inc · G ρ (run xs)`: the leak keeps the run structure. Only the current run
  of failures counts, and a success clears it.
* `leaky_open_imp_cusum_open` (SAFETY): for `0 ≤ ρ ≤ 1` and `inc ≥ 0`, if the leaky gate is open, so is the digital
  gate. A stable memory therefore opens a window no more often than the digital gate's α budget
  (`gate_window_le_alpha`).
* `leaky_liveness` (LIVENESS): for `0 ≤ ρ < 1` and `h < inc / (1 - ρ)`, there is an `n` such that after any history,
  `n` consecutive failures (a genuine rule change) open the gate.
* `leaky_never_opens` (A DEAD GATE): for `0 ≤ ρ < 1` and `inc / (1 - ρ) < h`, the gate never opens, whatever happens.
  The design rule is to set the saturation `inc / (1 - ρ)` above the threshold.

SCOPE: trial-indexed (one update per routed trial). The physical variable's continuous-time dynamics, its noise, and
the oscillator realization of charge, leak and discharge are not modelled. The leak per trial is `ρ`, a design
parameter.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.EvidenceGatedRevision

namespace Foundation.Rung0.LeakySurpriseGate

open Foundation.Meta Foundation.Rung0.EvidenceGatedRevision

/-- `G ρ n = 1 + ρ + … + ρⁿ⁻¹`: a run of `n` failures' charge, in units of `inc`. -/
def G (ρ : ℝ) (n : ℕ) : ℝ := ∑ i ∈ Finset.range n, ρ ^ i

theorem G_succ (ρ : ℝ) (n : ℕ) : G ρ (n + 1) = 1 + ρ * G ρ n := by
  unfold G
  rw [Finset.sum_range_succ', Finset.mul_sum]
  simp only [pow_zero, pow_succ]
  rw [add_comm]
  congr 1
  refine Finset.sum_congr rfl fun i _ => by ring

/-- One routed trial: a failure leaks the charge by `ρ` and adds `inc`; a success (the reward) discharges it. -/
def leakyStep (ρ inc : ℝ) (s : ℝ) (fail : Bool) : ℝ := if fail then ρ * s + inc else 0

/-- The surprise variable after a sequence of routed trials (oldest first). -/
def leakyStat (ρ inc : ℝ) (xs : List Bool) : ℝ := xs.foldl (leakyStep ρ inc) 0

theorem foldl_leakyStep (ρ inc : ℝ) : ∀ (xs : List Bool) (n : ℕ),
    xs.foldl (leakyStep ρ inc) (inc * G ρ n) = inc * G ρ (xs.foldl runStep n)
  | [], n => by simp
  | b :: xs, n => by
      cases b
      · have h := foldl_leakyStep ρ inc xs 0
        simp only [G, Finset.range_zero, Finset.sum_empty, mul_zero] at h
        simpa [List.foldl_cons, leakyStep, runStep, G] using h
      · have h := foldl_leakyStep ρ inc xs (n + 1)
        have e : ρ * (inc * G ρ n) + inc = inc * G ρ (n + 1) := by rw [G_succ]; ring
        simpa [List.foldl_cons, leakyStep, runStep, e] using h

/-- **THE LEAK KEEPS THE RUN STRUCTURE.** The surprise variable is `inc · G ρ (current failure run)`. -/
theorem leakyStat_eq (ρ inc : ℝ) (xs : List Bool) : leakyStat ρ inc xs = inc * G ρ (run xs) := by
  have h := foldl_leakyStep ρ inc xs 0
  simp only [G, Finset.range_zero, Finset.sum_empty, mul_zero] at h
  simpa [leakyStat, run, G] using h

theorem G_le_n {ρ : ℝ} (h0 : 0 ≤ ρ) (h1 : ρ ≤ 1) (n : ℕ) : G ρ n ≤ n := by
  unfold G
  calc ∑ i ∈ Finset.range n, ρ ^ i ≤ ∑ _i ∈ Finset.range n, (1 : ℝ) :=
        Finset.sum_le_sum fun i _ => pow_le_one₀ h0 h1
    _ = n := by simp

/-- **SAFETY.** A leaky surprise variable never opens when the digital reset-CUSUM would not. -/
theorem leaky_open_imp_cusum_open {ρ inc h : ℝ} (h0 : 0 ≤ ρ) (h1 : ρ ≤ 1) (hinc : 0 ≤ inc) (xs : List Bool)
    (hopen : h ≤ leakyStat ρ inc xs) : h ≤ stat inc xs := by
  rw [leakyStat_eq] at hopen
  rw [stat_eq_inc_mul_run]
  exact hopen.trans (mul_le_mul_of_nonneg_left (G_le_n h0 h1 _) hinc)

theorem G_eq_geom {ρ : ℝ} (h1 : ρ < 1) (n : ℕ) : G ρ n = (1 - ρ ^ n) / (1 - ρ) := by
  unfold G
  have hne : (1 : ℝ) - ρ ≠ 0 := by linarith
  rw [eq_div_iff hne]
  have := geom_sum_mul ρ n
  linarith

/-- **LIVENESS.** If the saturation `inc / (1 - ρ)` exceeds the threshold, some number of consecutive failures opens
the gate after any history. -/
theorem leaky_liveness {ρ inc h : ℝ} (h0 : 0 ≤ ρ) (h1 : ρ < 1) (hinc : 0 < inc) (hsat : h < inc / (1 - ρ)) :
    ∃ n : ℕ, ∀ history : List Bool, h ≤ leakyStat ρ inc (history ++ List.replicate n true) := by
  have hpos : (0 : ℝ) < 1 - ρ := by linarith
  -- inc · (1 - ρⁿ)/(1 - ρ) → inc/(1 - ρ) > h, so some n reaches h
  have hlim : Filter.Tendsto (fun n : ℕ => inc * ((1 - ρ ^ n) / (1 - ρ))) Filter.atTop
      (nhds (inc * ((1 - 0) / (1 - ρ)))) := by
    apply Filter.Tendsto.const_mul
    apply Filter.Tendsto.div_const
    exact tendsto_const_nhds.sub (tendsto_pow_atTop_nhds_zero_of_lt_one h0 h1)
  have hlt : h < inc * ((1 - 0) / (1 - ρ)) := by
    rw [sub_zero, mul_one_div]
    exact hsat
  obtain ⟨n, hn⟩ := (hlim.eventually (lt_mem_nhds hlt)).exists
  refine ⟨n, fun history => ?_⟩
  rw [leakyStat_eq, run_append_replicate]
  have hmono : G ρ n ≤ G ρ (run history + n) := by
    unfold G
    apply Finset.sum_le_sum_of_subset_of_nonneg
    · exact Finset.range_mono (by omega)
    · intro i _ _
      exact pow_nonneg h0 i
  have hGn : h < inc * G ρ n := by
    rw [G_eq_geom h1 n]
    exact hn
  exact (hGn.trans_le (mul_le_mul_of_nonneg_left hmono hinc.le)).le

/-- **A DEAD GATE.** If the saturation `inc / (1 - ρ)` is below the threshold, the gate never opens. -/
theorem leaky_never_opens {ρ inc h : ℝ} (h0 : 0 ≤ ρ) (h1 : ρ < 1) (hinc : 0 < inc) (hsat : inc / (1 - ρ) < h)
    (xs : List Bool) : leakyStat ρ inc xs < h := by
  have hpos : (0 : ℝ) < 1 - ρ := by linarith
  rw [leakyStat_eq, G_eq_geom h1, mul_div_assoc']
  have hpow : 0 ≤ ρ ^ run xs := pow_nonneg h0 _
  have hle : inc * (1 - ρ ^ run xs) / (1 - ρ) ≤ inc / (1 - ρ) :=
    div_le_div_of_nonneg_right (by nlinarith) hpos.le
  linarith

/-! ## Bounded theorem-graph surface -/

def node_leakyStat_eq : NodeMeta :=
  { decl := ``leakyStat_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "A surprise variable that charges inc per failure, leaks rho per trial and is discharged by a success equals inc (1 + rho + ... + rho^(n-1)) for the current failure run n",
    paper := "LeakySurpriseGate.lean" }

def node_leaky_open_imp_cusum_open : NodeMeta :=
  { decl := ``leaky_open_imp_cusum_open, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.54 section 2c, the surprise slow variable proposed to replace the evidence gate's digital counter"],
    title := "For 0 <= rho <= 1 the leaky surprise gate never opens when the digital reset-CUSUM would not, so it keeps the evidence gate's alpha budget",
    paper := "LeakySurpriseGate.lean; EvidenceGatedRevision.lean" }

def node_leaky_liveness : NodeMeta :=
  { decl := ``leaky_liveness, rung := 0, kind := .proven, root := .unrooted,
    title := "If the surprise variable's saturation inc / (1 - rho) exceeds the threshold, some number of consecutive failures opens the gate after any history",
    paper := "LeakySurpriseGate.lean" }

def node_leaky_never_opens : NodeMeta :=
  { decl := ``leaky_never_opens, rung := 0, kind := .proven, root := .mathematics,
    title := "If the saturation inc / (1 - rho) is below the threshold, the leaky gate never opens: the design rule for the physical variable",
    paper := "LeakySurpriseGate.lean" }

end Foundation.Rung0.LeakySurpriseGate
