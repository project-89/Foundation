/-
Rung 0 (substrate) — EVIDENCE-GATED REVISION: when may a consolidated memory be reopened?

Empirical source: nursery v0.10 dev D36–D44 (`experiments/lm_core/nursery_gate_v0/v10/DESIGN.md`).
The canon gate `ContinualAssociationControls.mismatch_opens` opens rewrite permission on ONE mismatch of the memory's own
answer. In a compositional world a misrouted sibling looks exactly like a rule change on any single trial, so the
one-mismatch gate (and every single-observation match threshold, D36–D38) churned: about 106 reopens per run in a world
whose rules never change, and held-out generalization fell from 0.90 to 0.83. The dev fix is a reset-CUSUM (Wald SPRT
of "the rule changed" against "a stable memory failing at its base rate ε"):
- a failure of the REMEMBERED action adds `inc = log(1/ε)`;
- a success resets the statistic to 0 (a success has likelihood 0 if the rule changed);
- the memory reopens when the statistic reaches `h = log(1/α)`.
Dev result (D44, 8 seeds): zero reopens, zero surprise grants and zero retirements in the stable world, G2 back to
0.898, revision 7/8.

WHAT IS PROVEN (kernel-checked; Mathlib + the canon `LangevinEstimatorRefinement`):
* `stat_eq_inc_mul_run`: the reset-CUSUM equals `inc` times the length of the current run of remembered-action failures.
* `opens_iff_run`: the gate is open iff that run is at least `k = ⌈h / inc⌉₊`.
* `liveness`: whatever the history, after a genuine rule change (every routed trial fails) the gate opens within `k`
  trials. This bounds the revision latency.
* `window_all_fail`: under independent Bernoulli(ε) trials, a fixed window of `k` trials all fail with probability
  exactly `ε ^ k` (product measure).
* `pow_le_alpha`, `gate_window_le_alpha`: with `inc = log(1/ε)` and `h = log(1/α)`, `ε ^ ⌈h/inc⌉₊ ≤ α`. A stable
  memory opens a given window with probability at most α. The one-mismatch canon gate is the case `k = 1`: per-trial
  false-open probability ε (`one_mismatch_window`), above the α budget whenever ε > α.
* `example_latency`: ε = 1/10, α = 1/100 gives k = 2 routed failures. Checked against dev data: in the D39b trace
  (seed 103), mature memories with ε̂ = 1/56 and 1/30 first reached statistics log 56 = 4.03 and log 30 = 3.40 < log 100,
  and reopened exactly on their 2nd routed failure.
* `barrier_gate_correspondence`: given the canon's EXTERNAL barrier-to-rate receipt and a constant-hazard law, a
  barrier `B ≥ T · log(A·H/α)` keeps the finite-horizon escape probability ≤ α. A protected memory whose reopening is a
  thermally activated escape implements the same α budget as the digital gate, with the barrier in units of T playing
  the role of the CUSUM threshold `log(1/α)`.
* `unanimous_pass`: B independent settles all decode the target with probability `p ^ B`; a rewrite "verified" by
  unanimity on a register of reliability `p ≤ 1 - δ` passes with probability ≤ `(1 - δ) ^ B`.

SCOPE (do not round up):
- Trials are modelled as independent with a KNOWN failure rate ε. The dev gate uses a Laplace estimate
  ε̂ = (fails+1)/(trials+2); no estimation-error or adaptivity theorem is given.
- Per-window bounds only: no union bound over a horizon of overlapping windows, no average-run-length or
  optimal-stopping (Lorden) statement.
- The barrier-to-rate law stays an external receipt (as in `LangevinEstimatorRefinement`). Nothing here shows that the
  oscillator substrate realizes the barrier.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.LangevinEstimatorRefinement

namespace Foundation.Rung0.EvidenceGatedRevision

open MeasureTheory

/-! ## 1. The reset-CUSUM is a run counter -/

/-- One routed trial: a failure of the remembered action adds `inc`; a success resets. -/
def step (inc : ℝ) (S : ℝ) (fail : Bool) : ℝ := if fail then S + inc else 0

/-- The gate statistic after a sequence of routed trials (oldest first). -/
def stat (inc : ℝ) (xs : List Bool) : ℝ := xs.foldl (step inc) 0

/-- One step of the run counter. -/
def runStep (n : ℕ) (fail : Bool) : ℕ := if fail then n + 1 else 0

/-- Length of the current (trailing) run of failures. -/
def run (xs : List Bool) : ℕ := xs.foldl runStep 0

theorem foldl_step (inc : ℝ) : ∀ (xs : List Bool) (n : ℕ),
    xs.foldl (step inc) (inc * n) = inc * ((xs.foldl runStep n : ℕ) : ℝ)
  | [], n => by simp
  | b :: xs, n => by
      cases b
      · have h := foldl_step inc xs 0
        simp only [Nat.cast_zero, mul_zero] at h
        simpa [List.foldl_cons, step, runStep] using h
      · have h := foldl_step inc xs (n + 1)
        have e : inc * (n : ℝ) + inc = inc * ((n + 1 : ℕ) : ℝ) := by push_cast; ring
        simpa [List.foldl_cons, step, runStep, e] using h

theorem stat_eq_inc_mul_run (inc : ℝ) (xs : List Bool) : stat inc xs = inc * (run xs : ℝ) := by
  have h := foldl_step inc xs 0
  simp only [Nat.cast_zero, mul_zero] at h
  simpa [stat, run] using h

/-- The gate (statistic ≥ h) is open iff the current failure run reaches `k = ⌈h / inc⌉₊`. -/
theorem opens_iff_run (inc h : ℝ) (hinc : 0 < inc) (xs : List Bool) :
    h ≤ stat inc xs ↔ ⌈h / inc⌉₊ ≤ run xs := by
  rw [stat_eq_inc_mul_run, Nat.ceil_le, div_le_iff₀ hinc]
  constructor <;> intro H <;> linarith [mul_comm inc (run xs : ℝ)]

theorem foldl_runStep_replicate (k : ℕ) : ∀ n : ℕ,
    (List.replicate k true).foldl runStep n = n + k := by
  induction k with
  | zero => intro n; simp
  | succ k ih =>
      intro n
      rw [List.replicate_succ, List.foldl_cons]
      simp only [runStep, if_true]
      rw [ih]; omega

theorem run_append_replicate (xs : List Bool) (k : ℕ) :
    run (xs ++ List.replicate k true) = run xs + k := by
  unfold run
  rw [List.foldl_append, foldl_runStep_replicate]

/-- LIVENESS: whatever the history, once the rule has changed (every routed trial fails) the gate opens within
`⌈h / inc⌉₊` trials. -/
theorem liveness (inc h : ℝ) (hinc : 0 < inc) (history : List Bool) :
    h ≤ stat inc (history ++ List.replicate ⌈h / inc⌉₊ true) := by
  rw [opens_iff_run inc h hinc, run_append_replicate]
  omega

/-! ## 2. Safety: a stable memory opens a window with probability ε^k -/

/-- One routed trial of a stable memory: fails (`true`) with probability ε. -/
noncomputable def trialLaw (ε : NNReal) (_hε : ε ≤ 1) : Measure Bool :=
  (ε : ENNReal) • Measure.dirac true + ((1 - ε : NNReal) : ENNReal) • Measure.dirac false

instance (ε : NNReal) (hε : ε ≤ 1) : IsProbabilityMeasure (trialLaw ε hε) := by
  constructor
  simp only [trialLaw, Measure.add_apply, Measure.smul_apply, measure_univ, smul_eq_mul, mul_one]
  rw [← ENNReal.coe_add, add_tsub_cancel_of_le hε, ENNReal.coe_one]

theorem trialLaw_fail (ε : NNReal) (hε : ε ≤ 1) : trialLaw ε hε {true} = (ε : ENNReal) := by
  simp [trialLaw]

/-- `k` independent routed trials. -/
noncomputable def windowLaw (ε : NNReal) (hε : ε ≤ 1) (k : ℕ) : Measure (Fin k → Bool) :=
  Measure.pi (fun _ : Fin k => trialLaw ε hε)

theorem window_all_fail (ε : NNReal) (hε : ε ≤ 1) (k : ℕ) :
    windowLaw ε hε k (Set.univ.pi fun _ => {true}) = (ε : ENNReal) ^ k := by
  rw [windowLaw, Measure.pi_pi]
  simp [trialLaw_fail]

/-- The canon one-mismatch gate is the window `k = 1`: per-trial false-open probability ε. -/
theorem one_mismatch_window (ε : NNReal) (hε : ε ≤ 1) :
    windowLaw ε hε 1 (Set.univ.pi fun _ => {true}) = (ε : ENNReal) := by
  rw [window_all_fail, pow_one]

/-- Threshold arithmetic: `k ≥ log(1/α) / log(1/ε)` forces `ε ^ k ≤ α`. -/
theorem pow_le_alpha {ε α : ℝ} (hε0 : 0 < ε) (hε1 : ε < 1) (hα : 0 < α) (k : ℕ)
    (hk : Real.log (1 / α) / Real.log (1 / ε) ≤ k) : ε ^ k ≤ α := by
  have hlogε : Real.log ε < 0 := Real.log_neg hε0 hε1
  have hL : 0 < Real.log (1 / ε) := by rw [one_div, Real.log_inv]; linarith
  have h1 : Real.log (1 / α) ≤ k * Real.log (1 / ε) := by rwa [div_le_iff₀ hL] at hk
  rw [one_div, Real.log_inv, one_div, Real.log_inv] at h1
  have h2 : Real.log (ε ^ k) ≤ Real.log α := by rw [Real.log_pow]; linarith
  exact (Real.log_le_log_iff (pow_pos hε0 k) hα).mp h2

/-- SAFETY of the dev gate: with `inc = log(1/ε)` and `h = log(1/α)`, a stable memory opens a given window of
`⌈h/inc⌉₊` routed trials with probability at most α. -/
theorem gate_window_le_alpha (ε : NNReal) (hε : ε ≤ 1) (hε0 : 0 < (ε : ℝ)) (hε1 : (ε : ℝ) < 1) {α : ℝ}
    (hα : 0 < α) :
    windowLaw ε hε ⌈Real.log (1 / α) / Real.log (1 / (ε : ℝ))⌉₊
        (Set.univ.pi fun _ => {true}) ≤ ENNReal.ofReal α := by
  rw [window_all_fail, ← ENNReal.coe_pow, ← ENNReal.ofReal_coe_nnreal]
  apply ENNReal.ofReal_le_ofReal
  rw [NNReal.coe_pow]
  exact pow_le_alpha hε0 hε1 hα _ (Nat.le_ceil _)

/-- Dev constants: ε = 1/10, α = 1/100 give a revision latency of 2 routed failures. -/
theorem example_latency :
    ⌈Real.log (1 / (1 / 100 : ℝ)) / Real.log (1 / (1 / 10 : ℝ))⌉₊ = 2 := by
  have h10 : (0 : ℝ) < Real.log 10 := Real.log_pos (by norm_num)
  have e : Real.log (1 / (1 / 100 : ℝ)) / Real.log (1 / (1 / 10 : ℝ)) = 2 := by
    rw [show (1 / (1 / 100 : ℝ)) = 10 ^ 2 by norm_num, show (1 / (1 / 10 : ℝ)) = 10 by norm_num, Real.log_pow]
    push_cast
    field_simp
  rw [e]; norm_num

/-! ## 3. The same budget as a barrier (conditional on the canon's external Kramers receipt) -/

open Foundation.Rung0.LangevinEstimatorRefinement in
/-- If a consolidated memory's reopening is a thermally activated escape with the canon's external barrier-to-rate
receipt, a barrier `B ≥ T · log(A·H/α)` keeps the finite-horizon escape probability ≤ α. The barrier in units of T
plays the role of the CUSUM threshold `log(1/α)`. -/
theorem barrier_gate_correspondence {S B T A : ℝ} (rateReceipt : ConstantHazardRateReceipt S)
    (bridge : BarrierToRateBridgeReceipt B T A rateReceipt.rate) {α : ℝ} (hα : 0 < α)
    (hAH : 0 < A * rateReceipt.horizon)
    (hB : T * Real.log (A * rateReceipt.horizon / α) ≤ B) :
    1 - S ≤ α := by
  have h := escapeProbability_le_arrheniusBudget rateReceipt bridge
  have hT := bridge.temperature_positive
  set H := rateReceipt.horizon
  have hlog : Real.log (A * H / α) ≤ B / T := by
    rw [le_div_iff₀ hT]; linarith [mul_comm T (Real.log (A * H / α))]
  have hpos : 0 < A * H / α := div_pos hAH hα
  have hexp : Real.exp (-B / T) ≤ α / (A * H) := by
    calc Real.exp (-B / T) ≤ Real.exp (-Real.log (A * H / α)) := by
            apply Real.exp_le_exp.mpr; rw [neg_div]; linarith
      _ = (A * H / α)⁻¹ := by rw [Real.exp_neg, Real.exp_log hpos]
      _ = α / (A * H) := by rw [inv_div]
  calc 1 - S ≤ A * Real.exp (-B / T) * H := h
    _ = (A * H) * Real.exp (-B / T) := by ring
    _ ≤ (A * H) * (α / (A * H)) := mul_le_mul_of_nonneg_left hexp hAH.le
    _ = α := by rw [mul_comm]; exact div_mul_cancel₀ α hAH.ne'

/-! ## 4. Unanimous verification of a rewrite -/

/-- B independent settles of a register with per-settle reliability p all decode the target with probability `p ^ B`
(the same product law, with "success" as the marked outcome). -/
theorem unanimous_pass (p : NNReal) (hp : p ≤ 1) (B : ℕ) :
    windowLaw p hp B (Set.univ.pi fun _ => {true}) = (p : ENNReal) ^ B :=
  window_all_fail p hp B

/-- An unreliable register (p ≤ 1 - δ) passes a unanimous check of B settles with probability ≤ (1 - δ)^B. -/
theorem unreliable_pass_le (p q : NNReal) (hp : p ≤ 1) (hpq : p ≤ q) (B : ℕ) :
    windowLaw p hp B (Set.univ.pi fun _ => {true}) ≤ (q : ENNReal) ^ B := by
  rw [unanimous_pass]
  exact pow_le_pow_left₀ (by positivity) (by exact_mod_cast hpq) B


/-! ## Registered nodes (rooting program 2026-10-14) -/

open Foundation.Meta in
section RegisteredNodes

def node_stat_eq_inc_mul_run : Foundation.Meta.NodeMeta :=
  { decl := ``stat_eq_inc_mul_run, rung := 0, kind := .proven, root := .controller,
    imports := [],
    title := "The reset-CUSUM statistic equals inc × (trailing failure run)",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_liveness : Foundation.Meta.NodeMeta :=
  { decl := ``liveness, rung := 0, kind := .proven, root := .controller,
    imports := [],
    title := "LIVENESS: after a genuine rule change the gate opens within ⌈h/inc⌉ routed trials, whatever the history",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_gate_window_le_alpha : Foundation.Meta.NodeMeta :=
  { decl := ``gate_window_le_alpha, rung := 0, kind := .proven, root := .controller,
    imports := ["MODEL: routed presentations of a STABLE memory fail independently at a KNOWN rate ε (iid Bernoulli)", "SCOPE: misroutes of a different stimulus are outside the model (nursery D63/D74)"],
    title := "SAFETY: with inc = log(1/ε), h = log(1/α), a stable memory opens a given window with probability ≤ α",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_one_mismatch_window : Foundation.Meta.NodeMeta :=
  { decl := ``one_mismatch_window, rung := 0, kind := .proven, root := .controller,
    imports := ["MODEL: routed presentations of a STABLE memory fail independently at a KNOWN rate ε (iid Bernoulli)"],
    title := "The canon one-mismatch gate is the k = 1 window: per-trial false-open probability ε",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_barrier_gate_correspondence : Foundation.Meta.NodeMeta :=
  { decl := ``barrier_gate_correspondence, rung := 0, kind := .proven, root := .controller,
    imports := ["RECEIPT: external Arrhenius/Kramers barrier-to-rate law (LangevinEstimatorRefinement.ConstantHazardRateReceipt); never derived"],
    title := "A barrier B ≥ T log(A·H/α) keeps the finite-horizon escape probability ≤ α (CONDITIONAL on the external rate receipt)",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_unanimous_pass : Foundation.Meta.NodeMeta :=
  { decl := ``unanimous_pass, rung := 0, kind := .proven, root := .controller,
    imports := ["MODEL: B independent settles"],
    title := "B independent settles all decode the target with probability p^B",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

end RegisteredNodes

end Foundation.Rung0.EvidenceGatedRevision
