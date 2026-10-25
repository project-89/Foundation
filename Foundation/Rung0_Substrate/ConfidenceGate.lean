/-
Rung 0 (the evidence gate as physics) — TWO SLOW VARIABLES PER REGISTER DO THE EVIDENCE GATE'S THREE JOBS. CONFIDENCE c,
A LEAKY AVERAGE OF THE REGISTER'S REWARDS, GRADES THE PROTECTION OF ITS ANSWER; SURPRISE s, CHARGED BY EACH FAILURE IN
PROPORTION TO c, LEAKED EACH TRIAL AND DISCHARGED BY REWARD, DETECTS A CHANGE OF THE WORLD. A PROVEN MEMORY OPENS AFTER
TWO FAILURES AND NEVER AFTER ONE; AN UNPROVEN ONE NEVER OPENS (IT LEARNS FREELY INSTEAD); NO OPENING EVER NEEDS FEWER
FAILURES IN A ROW THAN THE CANON'S COUNT.

The jobs (DESIGN 11.74): (1) protect a proven memory against noise; (2) detect that the world changed and let the
memory be relearned; (3) never block a register that has not yet learned its answer. In the organism (organism.py,
evidence="physical") a register's slow variables update once per trial it answers:

    confidence:  c' = a c + (1 - a) r          r = 1 on a reward, 0 on a failure; a = 1 - eta the leak (eta the rate)
    surprise:    s' = rho s + c   on a failure,      s' = 0   on a reward
    failure write: the answer is multiplied by 1 - beta (1 - c)      (protection graded by confidence)
    opening:     when s' >= theta the answer is cleared, and c, s are set to 0 (the register relearns as new)

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `conf_bounds`: c stays in [0, 1].
* `conf_after_failures`, `conf_after_rewards`: k failures in a row give c = a^k c0; k rewards give 1 - c = a^k (1 - c0).
* `surprise_run_eq`: a run of k failures from s = 0 and confidence c0 leaves s = c0 * sum_{j<k} rho^(k-1-j) a^j.
* `surprise_run_le`: that is at most c0 * (1 + rho + ... + rho^(k-1)) <= c0 / (1 - rho).
* `unproven_never_opens` (JOB 3): if c0 / (1 - rho) < theta, no run of failures opens the gate.
* `one_failure_never_opens` (JOB 1): if theta > 1, a single failure never opens it, whatever the confidence.
* `proven_opens_after_two` (JOB 2): if c0 (rho + a) >= theta, two failures in a row open it.
* `failure_keeps_fraction` (JOB 1): one failure keeps the fraction 1 - beta (1 - c) >= 1 - beta of the answer, and
  keeps all of it at c = 1.
* `opening_needs_run` (SAFETY): with c <= 1 at every step, the surprise after any history is at most
  1 + rho + ... + rho^(n-1) where n is the current run of failures, so an opening needs a run at least as long as the
  digital gate's (LeakySurpriseGate, EvidenceGatedRevision: a stable memory failing at rate eps meets such a run in a
  given window with probability at most eps^n).

SCOPE: one register's trial-indexed dynamics; the reward sequence is given (no claim about which register answers, or
how the answer and the reads evolve in the oscillators).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.ConfidenceGate

open Foundation.Meta

/-- One confidence update: a leaky average of rewards, `c' = a c + (1 - a) r`. -/
def confStep (a c r : ℝ) : ℝ := a * c + (1 - a) * r

/-- **CONFIDENCE STAYS IN [0, 1].** -/
theorem conf_bounds {a c r : ℝ} (ha0 : 0 ≤ a) (ha1 : a ≤ 1) (hc0 : 0 ≤ c) (hc1 : c ≤ 1) (hr0 : 0 ≤ r) (hr1 : r ≤ 1) :
    0 ≤ confStep a c r ∧ confStep a c r ≤ 1 := by
  unfold confStep
  constructor
  · have := mul_nonneg ha0 hc0
    have := mul_nonneg (sub_nonneg.mpr ha1) hr0
    linarith
  · nlinarith [mul_le_mul_of_nonneg_left hc1 ha0, mul_le_mul_of_nonneg_left hr1 (sub_nonneg.mpr ha1)]

/-- Confidence after `k` updates with the same outcome `r`. -/
def confIter (a r : ℝ) : ℕ → ℝ → ℝ
  | 0, c => c
  | k + 1, c => confIter a r k (confStep a c r)

/-- **k FAILURES IN A ROW: CONFIDENCE DECAYS GEOMETRICALLY,** `c = a^k c0`. -/
theorem conf_after_failures (a : ℝ) : ∀ (k : ℕ) (c0 : ℝ), confIter a 0 k c0 = a ^ k * c0
  | 0, c0 => by simp [confIter]
  | k + 1, c0 => by
      rw [confIter, conf_after_failures a k, confStep]
      ring

/-- **k REWARDS IN A ROW: THE DOUBT DECAYS GEOMETRICALLY,** `1 - c = a^k (1 - c0)`. -/
theorem conf_after_rewards (a : ℝ) : ∀ (k : ℕ) (c0 : ℝ), 1 - confIter a 1 k c0 = a ^ k * (1 - c0)
  | 0, c0 => by simp [confIter]
  | k + 1, c0 => by
      rw [confIter, conf_after_rewards a k, confStep]
      ring

/-- The surprise left by a run of `k` failures starting from `s = 0` and confidence `c0` (confidence decaying by `a`
per failure; each failure charges the surprise by the confidence it found). -/
noncomputable def surpriseRun (rho a c0 : ℝ) (k : ℕ) : ℝ := c0 * ∑ j ∈ Finset.range k, rho ^ (k - 1 - j) * a ^ j

/-- The step-by-step surprise during a run of failures: `s_{k+1} = rho s_k + a^k c0`. -/
def surpriseStepRun (rho a c0 : ℝ) : ℕ → ℝ
  | 0 => 0
  | k + 1 => rho * surpriseStepRun rho a c0 k + a ^ k * c0

/-- **THE SURPRISE OF A RUN, IN CLOSED FORM:** the step-by-step dynamics give `c0 * sum_{j<k} rho^(k-1-j) a^j`. -/
theorem surprise_run_eq (rho a c0 : ℝ) : ∀ k : ℕ, surpriseStepRun rho a c0 k = surpriseRun rho a c0 k
  | 0 => by simp [surpriseStepRun, surpriseRun]
  | k + 1 => by
      rw [surpriseStepRun, surprise_run_eq rho a c0 k]
      unfold surpriseRun
      rw [Finset.sum_range_succ]
      have hlast : k + 1 - 1 - k = 0 := by omega
      rw [hlast, pow_zero, one_mul]
      have hterm : ∀ j ∈ Finset.range k, rho ^ (k + 1 - 1 - j) * a ^ j = rho * (rho ^ (k - 1 - j) * a ^ j) := by
        intro j hj
        have hjk : j < k := Finset.mem_range.mp hj
        have : k + 1 - 1 - j = (k - 1 - j) + 1 := by omega
        rw [this, pow_succ]
        ring
      rw [Finset.sum_congr rfl hterm, ← Finset.mul_sum]
      ring

/-- **A RUN'S SURPRISE IS AT MOST c0 / (1 - rho).** For `0 ≤ rho < 1`, `0 ≤ a ≤ 1`, `c0 ≥ 0`. -/
theorem surprise_run_le {rho a c0 : ℝ} (hr0 : 0 ≤ rho) (hr1 : rho < 1) (ha0 : 0 ≤ a) (ha1 : a ≤ 1) (hc : 0 ≤ c0)
    (k : ℕ) : surpriseRun rho a c0 k ≤ c0 / (1 - rho) := by
  unfold surpriseRun
  have hsum : ∑ j ∈ Finset.range k, rho ^ (k - 1 - j) * a ^ j ≤ ∑ j ∈ Finset.range k, rho ^ (k - 1 - j) := by
    apply Finset.sum_le_sum
    intro j _
    have : a ^ j ≤ 1 := pow_le_one₀ ha0 ha1
    have hp : 0 ≤ rho ^ (k - 1 - j) := pow_nonneg hr0 _
    nlinarith
  have hrefl : ∑ j ∈ Finset.range k, rho ^ (k - 1 - j) = ∑ i ∈ Finset.range k, rho ^ i := by
    rw [← Finset.sum_range_reflect]
    refine Finset.sum_congr rfl fun j hj => ?_
    have : j < k := Finset.mem_range.mp hj
    congr 1
    omega
  have hgeom : ∑ i ∈ Finset.range k, rho ^ i ≤ 1 / (1 - rho) := by
    have h1 : 0 < 1 - rho := by linarith
    have hpow : 0 ≤ rho ^ k := pow_nonneg hr0 k
    rw [le_div_iff₀ h1]
    have hg := geom_sum_mul rho k
    nlinarith [hg, hpow]
  calc c0 * ∑ j ∈ Finset.range k, rho ^ (k - 1 - j) * a ^ j
      ≤ c0 * (1 / (1 - rho)) := by
        apply mul_le_mul_of_nonneg_left _ hc
        exact le_trans hsum (by rw [hrefl]; exact hgeom)
    _ = c0 / (1 - rho) := by ring

/-- **JOB 3: AN UNPROVEN MEMORY NEVER OPENS.** If `c0 / (1 - rho) < theta`, no run of failures opens the gate. -/
theorem unproven_never_opens {rho a c0 theta : ℝ} (hr0 : 0 ≤ rho) (hr1 : rho < 1) (ha0 : 0 ≤ a) (ha1 : a ≤ 1)
    (hc : 0 ≤ c0) (hlow : c0 / (1 - rho) < theta) (k : ℕ) : surpriseRun rho a c0 k < theta :=
  lt_of_le_of_lt (surprise_run_le hr0 hr1 ha0 ha1 hc k) hlow

/-- **JOB 1: ONE FAILURE NEVER OPENS.** A single failure charges the surprise by `c0 ≤ 1`; with `theta > 1` it stays
below the threshold. -/
theorem one_failure_never_opens {rho a c0 theta : ℝ} (hc1 : c0 ≤ 1) (hth : 1 < theta) :
    surpriseRun rho a c0 1 < theta := by
  unfold surpriseRun
  simp
  linarith

/-- **JOB 2: A PROVEN MEMORY OPENS AFTER TWO FAILURES.** If `c0 (rho + a) ≥ theta`, two failures in a row open it. -/
theorem proven_opens_after_two {rho a c0 theta : ℝ} (hprov : theta ≤ c0 * (rho + a)) :
    theta ≤ surpriseRun rho a c0 2 := by
  unfold surpriseRun
  simp [Finset.sum_range_succ]
  linarith

/-- **JOB 1: A FAILURE KEEPS 1 - beta (1 - c) OF THE ANSWER.** For `0 ≤ beta` and `0 ≤ c ≤ 1`, the kept fraction
is at least `1 - beta` and equals 1 at full confidence. -/
theorem failure_keeps_fraction {beta c : ℝ} (hb0 : 0 ≤ beta) (hc0 : 0 ≤ c) (hc1 : c ≤ 1) :
    1 - beta ≤ 1 - beta * (1 - c) ∧ 1 - beta * (1 - c) ≤ 1 ∧ (c = 1 → 1 - beta * (1 - c) = 1) := by
  refine ⟨?_, ?_, ?_⟩
  · nlinarith
  · nlinarith
  · intro h; rw [h]; ring

/-- One surprise update with a general confidence `c ∈ [0, 1]`: a failure leaks and charges by `c`, a reward clears. -/
def surpriseStep (rho : ℝ) (s : ℝ) (fail : Bool) (c : ℝ) : ℝ := if fail then rho * s + c else 0

/-- The surprise after a history of outcomes `xs` (oldest first) with confidences `cs` (each in [0, 1]). -/
def surpriseHist (rho : ℝ) : List (Bool × ℝ) → ℝ
  | [] => 0
  | (b, c) :: rest => surpriseStep rho (surpriseHist rho rest) b c

/-- The current run of failures (newest first) of a history written newest first. -/
def runNewest : List (Bool × ℝ) → ℕ
  | [] => 0
  | (b, _) :: rest => if b then runNewest rest + 1 else 0

/-- **SAFETY: AN OPENING NEEDS A LONG ENOUGH RUN.** With every confidence in [0, 1] and `0 ≤ rho`, the surprise after a
history (written newest first) is at most `1 + rho + ... + rho^(n-1)` where `n` is its current run of failures. -/
theorem opening_needs_run {rho : ℝ} (hr0 : 0 ≤ rho) :
    ∀ (h : List (Bool × ℝ)), (∀ p ∈ h, 0 ≤ p.2 ∧ p.2 ≤ 1) →
      surpriseHist rho h ≤ ∑ i ∈ Finset.range (runNewest h), rho ^ i
  | [], _ => by simp [surpriseHist, runNewest]
  | (b, c) :: rest, hc => by
      have hrest := opening_needs_run hr0 rest (fun p hp => hc p (List.mem_cons_of_mem _ hp))
      have hcc := hc (b, c) List.mem_cons_self
      cases b
      · simp [surpriseHist, surpriseStep, runNewest]
      · simp only [surpriseHist, surpriseStep, runNewest, if_true]
        rw [Finset.sum_range_succ', pow_zero]
        have : rho * surpriseHist rho rest ≤ rho * ∑ i ∈ Finset.range (runNewest rest), rho ^ i :=
          mul_le_mul_of_nonneg_left hrest hr0
        rw [Finset.mul_sum] at this
        have hsh : ∑ i ∈ Finset.range (runNewest rest), rho * rho ^ i =
            ∑ i ∈ Finset.range (runNewest rest), rho ^ (i + 1) := by
          refine Finset.sum_congr rfl fun i _ => by ring
        rw [hsh] at this
        linarith [hcc.2]

/-! ## Bounded theorem-graph surface -/

def node_conf_after_failures : NodeMeta :=
  { decl := ``conf_after_failures, rung := 0, kind := .proven, root := .mathematics,
    title := "A leaky average of rewards decays geometrically under consecutive failures: c = a^k c0",
    paper := "ConfidenceGate.lean" }

def node_unproven_never_opens : NodeMeta :=
  { decl := ``unproven_never_opens, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.72-11.73, registers that matured without learning their answer were frozen by the CUSUM gate (d294 R4 6/8; seed 302: 77-86 holds of 96)",
                "receipt: organism.py evidence='physical', surprise charged in proportion to confidence"],
    title := "A register whose confidence c0 satisfies c0/(1 - rho) < theta never opens the gate, whatever run of failures: an unproven register learns freely instead of being held",
    paper := "ConfidenceGate.lean; v15/DESIGN.md 11.74" }

def node_proven_opens_after_two : NodeMeta :=
  { decl := ``proven_opens_after_two, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.70-11.71, revision within R5's 10 trials needs the gate to open early",
                "receipt: organism.py evidence='physical'"],
    title := "A proven register (c0 (rho + a) >= theta) opens the gate after two consecutive failures, and (theta > 1) never after one",
    paper := "ConfidenceGate.lean; v15/DESIGN.md 11.74" }

def node_opening_needs_run : NodeMeta :=
  { decl := ``opening_needs_run, rung := 0, kind := .proven, root := .mathematics,
    title := "With confidences in [0, 1], the surprise is bounded by the geometric sum over the current failure run: an opening needs a run at least as long as the digital gate's",
    paper := "ConfidenceGate.lean; LeakySurpriseGate.lean; EvidenceGatedRevision.lean" }

def node_failure_keeps_fraction : NodeMeta :=
  { decl := ``failure_keeps_fraction, rung := 0, kind := .proven, root := .mathematics,
    title := "A failure write that multiplies the answer by 1 - beta (1 - c) keeps at least 1 - beta of it and all of it at full confidence",
    paper := "ConfidenceGate.lean" }

end Foundation.Rung0.ConfidenceGate
