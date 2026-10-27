/-
Rung 0 (a substrate design, stated over its own representation) — THE CROSSING LAW OF THE CONFIDENCE-CHARGED SURPRISE
GATE: AFTER k STRAIGHT FAILURES FROM CONFIDENCE c₀ THE SURPRISE IS c₀ (ρᵏ - aᵏ) / (ρ - a), SO ONLY A CONFIDENT MEMORY
CAN CROSS, A SPLIT THAT KEEPS ITS CONFIDENCE HAS NO REFRACTORY PERIOD, AND A FAILURE THAT DEPRESSES THE CONTEXT IT
FAILED IN NEVER NARROWS THE GAP BETWEEN ITS CONTEXTS.

LeakySurpriseGate.lean proves the gate whose surprise charges a constant `inc` per failure. The organism's physical
evidence gate (v15/DESIGN.md 11.74; organism.py, evidence "physical") charges by the register's CONFIDENCE instead, and
the confidence itself decays on every failure: on a failure `c ← a c`, `s ← ρ s + c` (the confidence before the
failure); on a success `c ← a c + (1 - a)`, `s ← 0`. The organism uses `a = 1 - CONF_RATE = 7/10`, `ρ = SURPRISE_LEAK =
4/5`, threshold `h = SURPRISE_THRESHOLD = 6/5`. d319's trace 2 (DESIGN 11.99) used this law to read split cascades:
every crossing means a confident memory just failed two or three times in a row.

WHAT IS PROVEN (kernel-checked; Mathlib only; self-contained):
* `run_conf`, `run_surprise_eq` (THE CLOSED FORM): from `(c₀, 0)`, `k` straight failures leave the confidence at `aᵏ c₀`
  and the surprise at `c₀ · F a ρ k` with `F a ρ k = Σ_{j<k} ρ^(k-1-j) a^j`; `F_eq` gives `(ρᵏ - aᵏ) / (ρ - a)` when
  `ρ ≠ a`. The surprise is linear in the confidence going in.
* `F_organism_le` (THE PEAK): for the organism's `a = 7/10`, `ρ = 4/5`, `F k ≤ F 4 = 1695/1000` for every `k`.
* `no_crossing_below` (ONLY CONFIDENT MEMORIES CROSS): with `h = 6/5`, a run of failures from confidence
  `c₀ < 6/5 / (1695/1000)` (about 0.708) never brings the surprise to the threshold.
* `crossing_at_two` (TWO FAILURES SUFFICE): from `c₀ ≥ 4/5`, two straight failures reach the threshold.
* `split_no_refractory` (NO REFRACTORY PERIOD): a split that keeps the confidence and zeroes the surprise leaves the
  memory in the state from which the same failure run crosses again, after the same number of failures.
* `depression_widens_gap` (FAILURE DEPRESSION): for two contexts of equal size, subtracting a multiple `d ≥ 0` of the
  failure context from a context trace never decreases its gap `⟪r, x_S⟫ - ⟪r, x_F⟫` (real inner product space).

SCOPE: trial-indexed; one memory; failures and successes given, not drawn; the gap lemma is for the trace before it is
rescaled to the context length (a positive rescaling keeps the gap's sign). The race that decides who answers, the
noise and the bells' dynamics are left to the experiments (d319, d320; DESIGN 11.99-11.100).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.ConfidenceSurpriseGate

open Foundation.Meta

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

/-- **THE CLOSED FORM.** From surprise zero, the surprise after `k` failures is the confidence going in times `F k`. -/
theorem run_surprise_eq (a ρ c₀ : ℝ) (k : ℕ) : (failRun a ρ k ⟨c₀, 0⟩).surprise = c₀ * F a ρ k := by
  induction k with
  | zero => simp [failRun, F]
  | succ k ih => simp [failRun, fail, ih, run_conf, F]; ring

/-- `F` in closed form when the two rates differ. -/
theorem F_eq {a ρ : ℝ} (hne : ρ ≠ a) (k : ℕ) : F a ρ k = (ρ ^ k - a ^ k) / (ρ - a) := by
  have hd : ρ - a ≠ 0 := sub_ne_zero.mpr hne
  induction k with
  | zero => simp [F]
  | succ k ih => rw [F, ih]; field_simp; ring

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

/-- **ONLY CONFIDENT MEMORIES CROSS.** With the organism's rates and threshold `6/5`, a failure run from a nonnegative
confidence below `(6/5) / (1695/1000)` (about 0.708) never brings the surprise to the threshold. -/
theorem no_crossing_below {c₀ : ℝ} (h0 : 0 ≤ c₀) (hc : c₀ < (6 / 5) / (1695 / 1000)) (k : ℕ) :
    (failRun (7 / 10) (4 / 5) k ⟨c₀, 0⟩).surprise < 6 / 5 := by
  rw [run_surprise_eq]
  have hF := F_organism_le k
  have : c₀ * (1695 / 1000) < 6 / 5 := by
    have := (lt_div_iff₀ (by norm_num : (0 : ℝ) < 1695 / 1000)).mp hc; linarith
  nlinarith

/-- **TWO FAILURES SUFFICE.** From confidence at least `4/5`, two straight failures reach the threshold `6/5`. -/
theorem crossing_at_two {c₀ : ℝ} (hc : 4 / 5 ≤ c₀) :
    6 / 5 ≤ (failRun (7 / 10) (4 / 5) 2 ⟨c₀, 0⟩).surprise := by
  rw [run_surprise_eq, F_org_eq]; nlinarith

/-- A split at a crossing (11.98): the memory keeps its confidence and its surprise is set to zero. -/
def split (g : GateState) : GateState := ⟨g.conf, 0⟩

/-- **NO REFRACTORY PERIOD.** After a split the same failure run gives the same surprise as from any state with that
confidence and zero surprise: the crossing law applies again at once, with the confidence the split kept. -/
theorem split_no_refractory (a ρ : ℝ) (g : GateState) (k : ℕ) :
    (failRun a ρ k (split g)).surprise = g.conf * F a ρ k := by
  simpa [split] using run_surprise_eq a ρ g.conf k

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

def node_run_surprise_eq : NodeMeta :=
  { decl := ``run_surprise_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "A surprise that charges by a confidence decaying a per failure equals the confidence going in times F k = sum rho^(k-1-j) a^j after k straight failures",
    paper := "ConfidenceSurpriseGate.lean" }

def node_F_organism_le : NodeMeta :=
  { decl := ``F_organism_le, rung := 0, kind := .proven, root := .mathematics,
    title := "For a = 7/10 and rho = 4/5 the surprise factor peaks at k = 4 with 1695/1000",
    paper := "ConfidenceSurpriseGate.lean" }

def node_no_crossing_below : NodeMeta :=
  { decl := ``no_crossing_below, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.99 trace 2, the crossing law used to read d319's split cascades"],
    title := "With the organism's gate a failure run from confidence below about 0.708 never reaches the surprise threshold 6/5",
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
