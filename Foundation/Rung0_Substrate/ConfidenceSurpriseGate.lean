/-
Rung 0 (a substrate design, stated over its own representation) — THE CROSSING LAW OF THE CONFIDENCE-CHARGED SURPRISE
GATE: AFTER k STRAIGHT FAILURES FROM CONFIDENCE c₀ THE SURPRISE IS c₀ (ρᵏ - aᵏ) / (ρ - a), SO ONLY A CONFIDENT MEMORY
CAN CROSS, A SPLIT THAT KEEPS ITS CONFIDENCE HAS NO REFRACTORY PERIOD, AND A FAILURE THAT DEPRESSES THE CONTEXT IT
FAILED IN NEVER NARROWS THE GAP BETWEEN ITS CONTEXTS.

ConfidenceGate.lean proves the organism's physical evidence gate (v15/DESIGN.md 11.74; organism.py, evidence
"physical"): on a failure `c ← a c`, `s ← ρ s + c` (the confidence before the failure); on a success
`c ← a c + (1 - a)`, `s ← 0`; its `surpriseRun ρ a c₀ k = c₀ Σ_{j<k} ρ^(k-1-j) a^j`, two failures open a memory with
`c₀ (ρ + a) ≥ θ`, and a memory with `c₀ / (1 - ρ) < θ` never opens (with the organism's constants: c₀ < 0.24). The
organism uses `a = 1 - CONF_RATE = 7/10`, `ρ = SURPRISE_LEAK = 4/5`, `θ = SURPRISE_THRESHOLD = 6/5`, and its comments
and d319's trace 2 (DESIGN 11.99) use the EXACT line, about 0.708, which needs the run's peak. This module adds it, the
closed form, and two facts about splitting by context (DESIGN 11.98-11.100).

WHAT IS PROVEN (kernel-checked; Mathlib and the canon ConfidenceGate):
* `failRun_surprise_eq` (THE STATEFUL GATE IS THE CANON'S): from `(c₀, 0)`, `k` straight failures of the stateful gate
  leave the surprise `surpriseRun ρ a c₀ k`, and `run_conf` the confidence `aᵏ c₀`.
* `surpriseRun_closed` (THE CLOSED FORM): `surpriseRun ρ a c₀ k = c₀ (ρᵏ - aᵏ) / (ρ - a)` when `ρ ≠ a`.
* `F_organism_le` (THE PEAK): for `a = 7/10`, `ρ = 4/5` the factor `(ρᵏ - aᵏ) / (ρ - a)` never exceeds its value at
  `k = 4`, `1695/1000`.
* `org_never_opens_tight` (THE EXACT LINE): with `θ = 6/5`, a run of failures from `0 ≤ c₀ < (6/5) / (1695/1000)`
  (about 0.708) never opens the gate; `org_opens_at_four`: from any `c₀` with `c₀ · 1695/1000 ≥ 6/5`, four failures
  do, so the line is exact.
* `split_no_refractory` (NO REFRACTORY PERIOD): a split that keeps the confidence and zeroes the surprise leaves the
  memory in the state from which the same failure run crosses again, after the same number of failures.
* `depression_widens_gap` (FAILURE DEPRESSION): for two contexts of equal size, subtracting a multiple `d ≥ 0` of the
  failure context from a context trace never decreases its gap `⟪r, x_S⟫ - ⟪r, x_F⟫` (real inner product space).
Two failures from `c₀ ≥ 4/5` opening the gate is ConfidenceGate's `proven_opens_after_two`.

SCOPE: trial-indexed; one memory; failures and successes given, not drawn; the gap lemma is for the trace before it is
rescaled to the context length (a positive rescaling keeps the gap's sign). The race that decides who answers, the
noise and the bells' dynamics are left to the experiments (d319, d320; DESIGN 11.99-11.100).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.ConfidenceGate

namespace Foundation.Rung0.ConfidenceSurpriseGate

open Foundation.Meta Foundation.Rung0.ConfidenceGate

/-- The gate's state: confidence and surprise. -/
structure GateState where
  conf : ℝ
  surprise : ℝ

/-- One failure: the surprise leaks by `ρ` and charges by the confidence before the failure; the confidence decays by
`a`. -/
def fail (a ρ : ℝ) (g : GateState) : GateState := ⟨a * g.conf, ρ * g.surprise + g.conf⟩

/-- `k` straight failures. -/
def failRun (a ρ : ℝ) : ℕ → GateState → GateState
  | 0, g => g
  | k + 1, g => fail a ρ (failRun a ρ k g)

/-- The surprise factor: `F a ρ k = Σ_{j<k} ρ^(k-1-j) a^j`, by its recursion `F (k+1) = ρ F k + a^k`. -/
def F (a ρ : ℝ) : ℕ → ℝ
  | 0 => 0
  | k + 1 => ρ * F a ρ k + a ^ k

/-- **THE CONFIDENCE AFTER A FAILURE RUN.** -/
theorem run_conf (a ρ c₀ s₀ : ℝ) (k : ℕ) : (failRun a ρ k ⟨c₀, s₀⟩).conf = a ^ k * c₀ := by
  induction k with
  | zero => simp [failRun]
  | succ k ih => simp [failRun, fail, ih, pow_succ]; ring

/-- From surprise zero, the stateful gate's surprise after `k` failures is the confidence going in times `F k`. -/
theorem run_surprise_eq (a ρ c₀ : ℝ) (k : ℕ) : (failRun a ρ k ⟨c₀, 0⟩).surprise = c₀ * F a ρ k := by
  induction k with
  | zero => simp [failRun, F]
  | succ k ih => simp [failRun, fail, ih, run_conf, F]; ring

/-- The canon's step-by-step run is the confidence going in times `F k`. -/
theorem stepRun_eq_F (a ρ c₀ : ℝ) (k : ℕ) : surpriseStepRun ρ a c₀ k = c₀ * F a ρ k := by
  induction k with
  | zero => simp [surpriseStepRun, F]
  | succ k ih => simp [surpriseStepRun, F, ih]; ring

/-- **THE STATEFUL GATE IS THE CANON'S.** -/
theorem failRun_surprise_eq (a ρ c₀ : ℝ) (k : ℕ) : (failRun a ρ k ⟨c₀, 0⟩).surprise = surpriseRun ρ a c₀ k := by
  rw [run_surprise_eq, ← surprise_run_eq, stepRun_eq_F]

/-- `F` in closed form when the two rates differ. -/
theorem F_eq {a ρ : ℝ} (hne : ρ ≠ a) (k : ℕ) : F a ρ k = (ρ ^ k - a ^ k) / (ρ - a) := by
  have hd : ρ - a ≠ 0 := sub_ne_zero.mpr hne
  induction k with
  | zero => simp [F]
  | succ k ih => rw [F, ih]; field_simp; ring

/-- **THE CLOSED FORM** of the canon's run. -/
theorem surpriseRun_closed {a ρ : ℝ} (hne : ρ ≠ a) (c₀ : ℝ) (k : ℕ) :
    surpriseRun ρ a c₀ k = c₀ * ((ρ ^ k - a ^ k) / (ρ - a)) := by
  rw [← surprise_run_eq, stepRun_eq_F, F_eq hne]

/-- The organism's surprise factor, `a = 7/10`, `ρ = 4/5`. -/
theorem F_org_eq (k : ℕ) : F (7 / 10) (4 / 5) k = ((4 / 5 : ℝ) ^ k - (7 / 10) ^ k) * 10 := by
  rw [F_eq (by norm_num)]; ring

/-- `(7/8)^k ≤ 2/3` from `k = 4` on. -/
theorem ratio_small (k : ℕ) (hk : 4 ≤ k) : ((7 : ℝ) / 8) ^ k ≤ 2 / 3 := by
  have h4 : ((7 : ℝ) / 8) ^ 4 ≤ 2 / 3 := by norm_num
  calc ((7 : ℝ) / 8) ^ k ≤ ((7 : ℝ) / 8) ^ 4 := pow_le_pow_of_le_one (by norm_num) (by norm_num) hk
    _ ≤ 2 / 3 := h4

/-- From `k = 4` on the organism's surprise factor falls. -/
theorem F_org_antitone_from_four (k : ℕ) (hk : 4 ≤ k) :
    F (7 / 10) (4 / 5) (k + 1) ≤ F (7 / 10) (4 / 5) k := by
  rw [F_org_eq, F_org_eq]
  have hr := ratio_small k hk
  have h8 : (0 : ℝ) < (4 / 5) ^ k := by positivity
  have h7 : ((7 : ℝ) / 10) ^ k = ((7 : ℝ) / 8) ^ k * (4 / 5) ^ k := by
    rw [← mul_pow]; norm_num
  rw [pow_succ, pow_succ, h7]
  nlinarith [mul_le_mul_of_nonneg_right hr h8.le]

/-- **THE PEAK.** For the organism's rates the surprise factor never exceeds `F 4 = 1695/1000`. -/
theorem F_organism_le (k : ℕ) : F (7 / 10) (4 / 5) k ≤ 1695 / 1000 := by
  have hpeak : F (7 / 10) (4 / 5) 4 = 1695 / 1000 := by rw [F_org_eq]; norm_num
  rcases Nat.lt_or_ge k 4 with hk | hk
  · interval_cases k <;> rw [F_org_eq] <;> norm_num
  · induction k, hk using Nat.le_induction with
    | base => rw [hpeak]
    | succ n hn ih => exact le_trans (F_org_antitone_from_four n hn) ih

/-- **THE EXACT LINE.** With the organism's rates and threshold `6/5`, a failure run from a nonnegative confidence
below `(6/5) / (1695/1000)` (about 0.708) never opens the gate. -/
theorem org_never_opens_tight {c₀ : ℝ} (h0 : 0 ≤ c₀) (hc : c₀ < (6 / 5) / (1695 / 1000)) (k : ℕ) :
    surpriseRun (4 / 5) (7 / 10) c₀ k < 6 / 5 := by
  rw [← surprise_run_eq, stepRun_eq_F]
  have hF := F_organism_le k
  have : c₀ * (1695 / 1000) < 6 / 5 := by
    have := (lt_div_iff₀ (by norm_num : (0 : ℝ) < 1695 / 1000)).mp hc; linarith
  nlinarith

/-- **THE LINE IS EXACT.** From any confidence with `c₀ · 1695/1000 ≥ 6/5`, four straight failures open the gate. -/
theorem org_opens_at_four {c₀ : ℝ} (hc : 6 / 5 ≤ c₀ * (1695 / 1000)) :
    6 / 5 ≤ surpriseRun (4 / 5) (7 / 10) c₀ 4 := by
  rw [← surprise_run_eq, stepRun_eq_F, F_org_eq]; nlinarith

/-- A split at a crossing (11.98): the memory keeps its confidence and its surprise is set to zero. -/
def split (g : GateState) : GateState := ⟨g.conf, 0⟩

/-- **NO REFRACTORY PERIOD.** After a split the next failure run gives exactly the canon's run from the confidence the
split kept: the crossing law applies again at once (with `c ≥ 4/5`, after two more failures). -/
theorem split_no_refractory (a ρ : ℝ) (g : GateState) (k : ℕ) :
    (failRun a ρ k (split g)).surprise = surpriseRun ρ a g.conf k := by
  simpa [split] using failRun_surprise_eq a ρ g.conf k

/-- **FAILURE DEPRESSION WIDENS THE GAP.** In a real inner product space, for two contexts of equal size, subtracting
`d ≥ 0` times the failure context from a trace never decreases the trace's gap between the success and failure
contexts. -/
theorem depression_widens_gap {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (r xS xF : E) {d : ℝ} (hd : 0 ≤ d) (heq : ‖xS‖ = ‖xF‖) :
    inner ℝ r xS - inner ℝ r xF ≤ inner ℝ (r - d • xF) xS - inner ℝ (r - d • xF) xF := by
  have hcs : inner ℝ xF xS ≤ ‖xF‖ * ‖xS‖ := real_inner_le_norm xF xS
  have hself : inner ℝ xF xF = ‖xF‖ ^ 2 := real_inner_self_eq_norm_sq xF
  simp only [inner_sub_left, inner_smul_left, RCLike.conj_to_real]
  rw [heq] at hcs
  nlinarith [mul_le_mul_of_nonneg_left hcs hd]

/-! ## Bounded theorem-graph surface -/

def node_surpriseRun_closed : NodeMeta :=
  { decl := ``surpriseRun_closed, rung := 0, kind := .proven, root := .mathematics,
    title := "The confidence-charged surprise after k straight failures is c0 (rho^k - a^k) / (rho - a)",
    paper := "ConfidenceSurpriseGate.lean; ConfidenceGate.lean" }

def node_F_organism_le : NodeMeta :=
  { decl := ``F_organism_le, rung := 0, kind := .proven, root := .mathematics,
    title := "For a = 7/10 and rho = 4/5 the surprise factor peaks at k = 4 with 1695/1000",
    paper := "ConfidenceSurpriseGate.lean" }

def node_org_never_opens_tight : NodeMeta :=
  { decl := ``org_never_opens_tight, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.99 trace 2, the crossing law used to read d319's split cascades"],
    title := "With the organism's gate a failure run from confidence below about 0.708 never reaches the surprise threshold 6/5, and four failures from above it do",
    paper := "ConfidenceSurpriseGate.lean" }

def node_split_no_refractory : NodeMeta :=
  { decl := ``split_no_refractory, rung := 0, kind := .proven, root := .unrooted,
    title := "A split that keeps the confidence and zeroes the surprise leaves the crossing law unchanged: no refractory period",
    paper := "ConfidenceSurpriseGate.lean" }

def node_depression_widens_gap : NodeMeta :=
  { decl := ``depression_widens_gap, rung := 0, kind := .proven, root := .mathematics,
    title := "Subtracting a multiple of the failure context from a context trace never narrows its gap between two contexts of equal size",
    paper := "ConfidenceSurpriseGate.lean" }

end Foundation.Rung0.ConfidenceSurpriseGate
