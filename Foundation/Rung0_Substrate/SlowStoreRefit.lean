/-
Rung 0 (a controller step's mathematics) — THE SLOW STORE'S SLEEP REFIT: THE CORRELATION (HEBBIAN) RULE IS THE
STRONG-RIDGE LIMIT OF THE LEARNER'S LEAST-SQUARES REFIT.

The nursery learner refits its triad organ T in sleep (learner_v015 `_ls_T__V014t`): ridge least squares of code phasors
Y on the masked cue pair products X (120 features per output row), T_λ = (XᴴX + λ)⁻¹ XᴴY with λ = 1, then scaled so its
largest entry is t_cap and capped. Since that scaling removes the overall scale, the refit depends on T_λ only up to a
positive factor, and λ T_λ = (1 + λ⁻¹ XᴴX)⁻¹ XᴴY. This file proves that, in any complete normed algebra,
(1 + t⁻¹ A)⁻¹ b → b as t → ∞: the strong-ridge refit tends to the correlation XᴴY, the outer-product (Hebbian) rule
that a correlation-based replay accumulates, with no matrix solve.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `ridge_inverse_tendsto_one`: `Ring.inverse (1 + t⁻¹ • a) → 1` as `t → ∞` (continuity of inversion at 1).
* `ridge_scaled_tendsto`: `Ring.inverse (1 + t⁻¹ • A) * b → b`.

RECEIPTS (d183, v15/DESIGN.md section 8.9). Offline, the λ = 1 refit has a double-descent peak at N ≈ 120 examples
(store accuracy for m = 8 / 12 / 24 cues 0.879 / 0.778 / 0.503 at N = 120, 0.992 / 0.978 / 0.858 at N = 480), and with 6
presentations per cue it reads 24 cues at 0.50–0.57 against 0.80–0.87 for the correlation rule (λ = 100: 0.83–0.88). The
live learner refits from 285–351 items (archive, protected and consolidated examples; about 13 per cue), past the peak,
where the two rules read alike (all 24 cues 0.783 vs 0.752; unowned cues 0.826 vs 0.849): the correlation rule's advantage
is at small samples. A cue's store accuracy follows its number of sleep items (0.35 below 5, 0.88 at 14 or more).

SCOPE: the limit is the algebra of the refit; that the correlation rule reads better at the organism's sample sizes is
the receipt, not a theorem. The refit itself (a matrix solve during sleep) is a controller step; the correlation rule is
the form a physical replay could implement.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.SlowStoreRefit

open Filter Topology Foundation.Meta

/-- In a complete normed algebra, `(1 + t⁻¹ • a)⁻¹ → 1` as `t → ∞`. -/
theorem ridge_inverse_tendsto_one {R : Type*} [NormedRing R] [NormedAlgebra ℝ R] [CompleteSpace R] (a : R) :
    Tendsto (fun t : ℝ => Ring.inverse (1 + t⁻¹ • a)) atTop (𝓝 1) := by
  have h1 : Tendsto (fun t : ℝ => (1 : R) + t⁻¹ • a) atTop (𝓝 1) := by
    have : Tendsto (fun t : ℝ => t⁻¹ • a) atTop (𝓝 ((0 : ℝ) • a)) :=
      (tendsto_inv_atTop_zero).smul_const a
    simpa using (tendsto_const_nhds (x := (1 : R))).add this
  have hc : ContinuousAt (Ring.inverse : R → R) ((1 : Rˣ) : R) := NormedRing.inverse_continuousAt (1 : Rˣ)
  have h2 := hc.tendsto.comp (by simpa using h1)
  simp only [Units.val_one, Ring.inverse_one] at h2
  exact h2

/-- **THE STRONG-RIDGE LIMIT IS THE CORRELATION RULE.** `(1 + t⁻¹ A)⁻¹ b → b` as `t → ∞`; with `A = XᴴX`, `b = XᴴY`
this is `λ T_λ → XᴴY` for the learner's ridge refit `T_λ`. -/
theorem ridge_scaled_tendsto {R : Type*} [NormedRing R] [NormedAlgebra ℝ R] [CompleteSpace R] (A b : R) :
    Tendsto (fun t : ℝ => Ring.inverse (1 + t⁻¹ • A) * b) atTop (𝓝 b) := by
  have := (ridge_inverse_tendsto_one A).mul_const b
  simpa using this

def node_ridge_inverse_tendsto_one : NodeMeta :=
  { decl := ``ridge_inverse_tendsto_one, rung := 0, kind := .proven, root := .mathematics,
    title := "In a complete normed algebra, the inverse of 1 + a/t tends to 1 as t tends to infinity",
    paper := "SlowStoreRefit.lean; v15/DESIGN.md section 8.9" }

def node_ridge_scaled_tendsto : NodeMeta :=
  { decl := ``ridge_scaled_tendsto, rung := 0, kind := .proven, root := .controller,
    imports := ["receipt: d183 - offline the learner's sleep refit (ridge LS, lambda 1, 120 masked cue-pair features) has a double-descent peak at N ~ 120 (m = 8 / 12 / 24 cues: 0.879 / 0.778 / 0.503; 0.992 / 0.978 / 0.858 at N = 480) and with 6 presentations per cue reads 24 cues at 0.50-0.57 vs 0.80-0.87 for the correlation rule (lambda 100: 0.83-0.88), three seeds; the live learner refits from 285-351 items (about 13 per cue) where the two read alike (24 cues 0.783 vs 0.752; unowned 0.826 vs 0.849)"],
    title := "The scaled strong-ridge solution (1 + A/t)^-1 b tends to b: the learner's ridge refit of the slow store tends, up to scale, to the correlation (Hebbian) rule X^H Y",
    paper := "SlowStoreRefit.lean; v15/DESIGN.md section 8.9" }

end Foundation.Rung0.SlowStoreRefit
