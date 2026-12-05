/-
Rung 0 (substrate) — LINEAR-RESPONSE CAPITAL: the infinitesimal-nudge free-energy readout IS behaviour for every
coupling state, while point (clamped / pinned) readouts at the answer states can rise as behaviour worsens.

Empirical source: meter dev series M, G, K (`experiments/lm_core/ssc/dev/M_SERIES.md`). Clamped-energy SSC/SSC_int and
the finite-nudge free-energy gap SSC_F track behaviour under EP but rise for non-EP learners whose behaviour does not
improve; RewardHebb collapses onto a cue-independent attractor while its answer-point gaps grow.

Conventions are canon's (`HellmannFeynman.lean`, `FiniteTempEP.lean`): `u` is the per-state coherence (NEGATIVE
energy), `F = −(1/β)·log ∑ᵢ e^{β uᵢ}`, the nudge toward the task tilts `u ↦ u − λ·L` with `L` the per-state loss, and
`⟨L⟩_free = gibbsMeanOf β u L` is the settled (free-ensemble) expected loss — behaviour.

WHAT IS PROVEN (finite ensemble, kernel-checked):
* `linearResponse_eq_behaviour`: `d/dλ F(u − λL) |_{λ=0} = ⟨L⟩_free` for EVERY `u` — the infinitesimal-nudge readout
  is the behavioural loss, whatever learning rule produced `u`. (Corollary of `gibbsFree_hasDerivAt`.) With
  `finiteTempEP` (EP's update is exact descent on `⟨L⟩_free`), EP is precisely the rule that climbs this readout.
* `point_capital_gameable`: an explicit three-state organism (correct answer state, wrong answer state, off-code
  attractor that decodes wrong) in which the point gap `u(correct) − u(wrong answer)` — the clamped-energy SSC
  analogue — RISES (1 → 2) while the free expected loss also RISES (below 1/2 → above 1/2). A capital read only at
  the answer states cannot be monotone in behaviour for all learners.

SCOPE (do not round up). Finite ensembles at fixed β; the organism is continuous-state and its settles are finite-time
(meter dev K found no kinetic rescue for non-EP learners, so the finite-ensemble picture is the relevant one there,
but no continuum or kinetic theorem is claimed). The counterexample shows a readout CAN be gamed; it does not
quantify how often learners do so.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.HellmannFeynman
import Foundation.Rung0_Substrate.FiniteTempEP

namespace Foundation.Rung0.LinearResponseCapital

open Foundation.Meta Foundation.Rung0
open scoped BigOperators

section General

variable {ι : Type*} [Fintype ι] [Nonempty ι]

/-- **The infinitesimal-nudge free-energy readout equals behaviour** (free-ensemble expected loss), for every
coupling state `u`. -/
theorem linearResponse_eq_behaviour (β : ℝ) (hβ : β ≠ 0) (u L : ι → ℝ) :
    HasDerivAt (fun lam => -(1/β) * Real.log (∑ i, Real.exp (β * (u i - lam * L i))))
      (gibbsMeanOf β u L) 0 := by
  have hu : ∀ i, HasDerivAt (fun lam => u i - lam * L i) (-L i) 0 := by
    intro i
    simpa using ((hasDerivAt_id (0 : ℝ)).mul_const (L i)).const_sub (u i)
  have h := gibbsFree_hasDerivAt β hβ (fun lam i => u i - lam * L i) (fun i => -L i) 0 hu
  convert h using 1
  simp only [gibbsMeanOf, zero_mul, sub_zero, neg_mul, Finset.sum_neg_distrib, neg_neg]

end General

/-! ### A point readout that rises while behaviour worsens -/

/-- Loss per state: state 0 = correct answer, 1 = wrong answer, 2 = off-code attractor that decodes wrong. -/
noncomputable def lossEx : Fin 3 → ℝ := ![0, 1, 1]
/-- Coherence before learning: the correct answer state is the deepest. -/
noncomputable def uBefore : Fin 3 → ℝ := ![1, 0, 0]
/-- After a learning rule that deepens the correct answer point AND a cue-independent off-code attractor. -/
noncomputable def uAfter : Fin 3 → ℝ := ![2, 0, 3]
/-- The point (clamped-SSC-like) gap: correct answer state versus wrong answer state. -/
def pointGap (u : Fin 3 → ℝ) : ℝ := u 0 - u 1

theorem point_capital_gameable :
    pointGap uBefore < pointGap uAfter ∧ gibbsMeanOf 1 uBefore lossEx < gibbsMeanOf 1 uAfter lossEx := by
  refine ⟨by simp [pointGap, uBefore, uAfter], ?_⟩
  have he1 : (2 : ℝ) < Real.exp 1 := by
    have := Real.add_one_lt_exp (x := (1 : ℝ)) one_ne_zero; linarith
  have he23 : Real.exp 2 < Real.exp 3 := Real.exp_lt_exp.mpr (by norm_num)
  have hp2 := Real.exp_pos 2
  have hp3 := Real.exp_pos 3
  simp only [gibbsMeanOf, Fin.sum_univ_three, lossEx, uBefore, uAfter, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, one_mul, mul_one, zero_mul, Real.exp_zero]
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  nlinarith


/-! ## Registered nodes -/

def node_linearResponse_eq_behaviour : NodeMeta :=
  { decl := ``linearResponse_eq_behaviour, rung := 0, kind := .proven, root := .mathematics,
    title := "LINEAR-RESPONSE CAPITAL: the infinitesimal-nudge free-energy derivative d/dλ F(u - λL)|_{λ=0} equals the free-ensemble expected loss ⟨L⟩_free for every coupling state u (Hellmann-Feynman corollary)",
    paper := "LinearResponseCapital.lean; HellmannFeynman.lean; FiniteTempEP.lean; experiments/lm_core/ssc/dev/M_SERIES.md" }

def node_point_capital_gameable : NodeMeta :=
  { decl := ``point_capital_gameable, rung := 0, kind := .proven, root := .mathematics,
    title := "POINT CAPITAL IS GAMEABLE: explicit 3-state counterexample where the clamped answer-point gap u(0)-u(1) rises (1 -> 2) while free expected loss strictly worsens",
    paper := "LinearResponseCapital.lean; experiments/lm_core/ssc/dev/M_SERIES.md" }

end Foundation.Rung0.LinearResponseCapital
