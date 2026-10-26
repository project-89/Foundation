/-
Rung 0 (why a weak right answer gets trapped, and how protection frees it) — UNDER A CYCLE OF REWARDED WRITES (EACH
ADDING D IN ALL) AND FAILURE CUTS (EACH CYCLE KEEPING THE FRACTION q < 1), AN ANSWER CONVERGES TO THE CEILING
q D / (1 - q) AND NEVER RISES ABOVE max(start, ceiling); WITH NO CUT (q = 1, A PROTECTED REGISTER) IT GROWS BY D EVERY
CYCLE. A STRONGER CUT LOWERS THE CEILING.

In the organism (organism.py) a rewarded trial writes the answer up by a small learning write (equilibrium
propagation); a failure multiplies it by 1 - kappa (kappa = 0.5 for an unprotected register; with evidence="physical",
kappa = 0.5 (1 - c)). Over one cycle of s rewards and f failures the answer goes from a to about q (a + D) with
q = (1 - kappa)^f and D = s * (one write). A register whose answer is right but weak succeeds only part of the time, so
it keeps being cut: d296 (DESIGN 11.74) found such registers stalled at 40-60% success. The ceiling below is that
stall; protection (no cut while the register does better than chance) removes it.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `cycle_deviation`: with F(a) = q (a + D) and a* = q D / (1 - q) (q ≠ 1), F(a) - a* = q (a - a*).
* `iterate_deviation`: after n cycles, F^n(a) - a* = q^n (a - a*): geometric convergence to the ceiling for 0 <= q < 1.
* `iterate_le_max`: for 0 <= q < 1 and D >= 0, F^n(a) <= max(a, a*): an answer that keeps being cut never rises above
  its start or the ceiling, however long it trains: THE TRAP.
* `protected_grows`: with q = 1 (no cut), F^n(a) = a + n D: a protected answer grows without bound (until the coupling
  cap stops it).
* `ceiling_antitone`: for D >= 0, the ceiling q D / (1 - q) increases with q: a stronger cut (smaller q) means a lower
  ceiling.

* `dirCut_aligned`, `dirCut_spares_orthogonal` (THE DIRECTIONAL FAILURE WRITE, DESIGN 11.77): cutting only the part
  of an answer along the produced action's unit pattern c, x - κ⟪c, x⟫ c, scales that part by 1 - κ and leaves every
  direction orthogonal to c unchanged. So a failure caused by another memory's leak (the mouth produced an action the
  register does not point at) does not cut a weak right answer: on its own direction the cycle has q = 1 and the
  answer grows (`protected_grows`) instead of meeting the ceiling.

SCOPE: a deterministic cycle of fixed composition (in the organism the outcomes are random and the success rate itself
grows with the answer: that feedback makes the trap self-sustaining, and is not modelled here).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.AnswerBalance

open Foundation.Meta

/-- One cycle: the rewarded writes add `D`, then the failure cuts keep the fraction `q`. -/
def cycle (q D a : ℝ) : ℝ := q * (a + D)

/-- The ceiling (fixed point) of the cycle, `q D / (1 - q)`. -/
noncomputable def ceiling (q D : ℝ) : ℝ := q * D / (1 - q)

/-- **ONE CYCLE SHRINKS THE DEVIATION FROM THE CEILING BY q.** -/
theorem cycle_deviation {q D : ℝ} (hq : q ≠ 1) (a : ℝ) : cycle q D a - ceiling q D = q * (a - ceiling q D) := by
  unfold cycle ceiling
  have h : (1 - q) ≠ 0 := sub_ne_zero.mpr (Ne.symm hq)
  field_simp
  ring

/-- **n CYCLES: THE DEVIATION SHRINKS BY q^n.** -/
theorem iterate_deviation {q D : ℝ} (hq : q ≠ 1) : ∀ (n : ℕ) (a : ℝ),
    (cycle q D)^[n] a - ceiling q D = q ^ n * (a - ceiling q D)
  | 0, a => by simp
  | n + 1, a => by
      rw [Function.iterate_succ_apply', cycle_deviation hq, iterate_deviation hq n a, pow_succ]
      ring

/-- **THE TRAP: AN ANSWER THAT KEEPS BEING CUT NEVER RISES ABOVE max(start, ceiling).** -/
theorem iterate_le_max {q D : ℝ} (hq0 : 0 ≤ q) (hq1 : q < 1) (n : ℕ) (a : ℝ) :
    (cycle q D)^[n] a ≤ max a (ceiling q D) := by
  have hq : q ≠ 1 := ne_of_lt hq1
  have hdev := iterate_deviation (D := D) hq n a
  have hpow0 : 0 ≤ q ^ n := pow_nonneg hq0 n
  have hpow1 : q ^ n ≤ 1 := pow_le_one₀ hq0 hq1.le
  rcases le_total a (ceiling q D) with hle | hge
  · -- below the ceiling: the iterate stays below it
    have : q ^ n * (a - ceiling q D) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hpow0 (by linarith)
    have hc : (cycle q D)^[n] a ≤ ceiling q D := by linarith
    exact le_trans hc (le_max_right _ _)
  · -- above the ceiling: the iterate decreases toward it, never above the start
    have : q ^ n * (a - ceiling q D) ≤ a - ceiling q D := by nlinarith
    have hc : (cycle q D)^[n] a ≤ a := by linarith
    exact le_trans hc (le_max_left _ _)

/-- **PROTECTED: WITH NO CUT THE ANSWER GROWS BY D EVERY CYCLE.** -/
theorem protected_grows (D : ℝ) : ∀ (n : ℕ) (a : ℝ), (cycle 1 D)^[n] a = a + n * D
  | 0, a => by simp
  | n + 1, a => by
      rw [Function.iterate_succ_apply', protected_grows D n a, cycle]
      push_cast
      ring

/-- **A STRONGER CUT MEANS A LOWER CEILING.** For `D ≥ 0` and `q₁ ≤ q₂ < 1`, `ceiling q₁ D ≤ ceiling q₂ D`. -/
theorem ceiling_antitone {q₁ q₂ D : ℝ} (hD : 0 ≤ D) (h12 : q₁ ≤ q₂) (h2 : q₂ < 1) :
    ceiling q₁ D ≤ ceiling q₂ D := by
  unfold ceiling
  have h1' : 0 < 1 - q₁ := by linarith
  have h2' : 0 < 1 - q₂ := by linarith
  rw [div_le_div_iff₀ h1' h2']
  nlinarith [mul_nonneg hD (sub_nonneg.mpr h12)]

section Directional

open scoped InnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

/-- The directional cut: remove the fraction κ of `x`'s component along the unit pattern `c`. -/
noncomputable def dirCut (κ : ℝ) (c x : E) : E := x - ((κ : ℂ) * ⟪c, x⟫_ℂ) • c

/-- **THE ALIGNED PART IS SCALED BY 1 - κ.** -/
theorem dirCut_aligned {c : E} (hc : ‖c‖ = 1) (κ : ℝ) (x : E) :
    ⟪c, dirCut κ c x⟫_ℂ = (1 - (κ : ℂ)) * ⟪c, x⟫_ℂ := by
  unfold dirCut
  rw [inner_sub_right, inner_smul_right, inner_self_eq_norm_sq_to_K, hc]
  push_cast
  ring

/-- **EVERY DIRECTION ORTHOGONAL TO THE PRODUCED PATTERN IS SPARED.** -/
theorem dirCut_spares_orthogonal {c y : E} (hy : ⟪y, c⟫_ℂ = 0) (κ : ℝ) (x : E) :
    ⟪y, dirCut κ c x⟫_ℂ = ⟪y, x⟫_ℂ := by
  unfold dirCut
  rw [inner_sub_right, inner_smul_right, hy, mul_zero, sub_zero]

end Directional

/-! ## Bounded theorem-graph surface -/

def node_iterate_le_max : NodeMeta :=
  { decl := ``iterate_le_max, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.74, d296: under the confidence gate, registers with right but weak answers stalled at 40-60% training success (seed 105, B training)",
                "receipt: organism.py failure rule, the answer multiplied by 1 - kappa on a failure"],
    title := "An answer that gains D per cycle from rewarded writes but keeps a fraction q < 1 through failure cuts never rises above max(start, q D / (1 - q)): a weak right answer that keeps being cut is trapped",
    paper := "AnswerBalance.lean; v15/DESIGN.md 11.74" }

def node_protected_grows : NodeMeta :=
  { decl := ``protected_grows, rung := 0, kind := .proven, root := .mathematics,
    title := "With no failure cut an answer grows by D per cycle: protection removes the ceiling",
    paper := "AnswerBalance.lean" }

def node_iterate_deviation : NodeMeta :=
  { decl := ``iterate_deviation, rung := 0, kind := .proven, root := .mathematics,
    title := "Under the cycle a -> q (a + D) the deviation from the ceiling q D / (1 - q) shrinks by q^n after n cycles",
    paper := "AnswerBalance.lean" }

def node_ceiling_antitone : NodeMeta :=
  { decl := ``ceiling_antitone, rung := 0, kind := .proven, root := .mathematics,
    title := "The answer's ceiling q D / (1 - q) increases with the kept fraction q: a stronger failure cut lowers it",
    paper := "AnswerBalance.lean" }

def node_dirCut_spares_orthogonal : NodeMeta :=
  { decl := ``dirCut_spares_orthogonal, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.77, d298 trace: stuck cues' wrong actions were other learned cues' answers (seed 112: action 1, B24/B26's rule, on 43 and 59 of the failures of B25 and B27)",
                "receipt: organism.py failure_write=\"directional\": A <- A - cut c (c^H A)"],
    title := "Cutting an answer only along the produced action's pattern leaves every orthogonal direction unchanged: a failure caused by another memory's leak spares a weak right answer",
    paper := "AnswerBalance.lean; v15/DESIGN.md 11.77" }

def node_dirCut_aligned : NodeMeta :=
  { decl := ``dirCut_aligned, rung := 0, kind := .proven, root := .mathematics,
    title := "The directional cut scales the answer's component along the produced pattern by 1 - κ",
    paper := "AnswerBalance.lean" }

end Foundation.Rung0.AnswerBalance
