/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.Bias`
- Milestone: `CB-002` (Phase-biased living coupling stability classification)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `post-lock` (`wayfaring` `experiments/physics/coherence_bridge/Bias.lean`, sha256 `828ef8170e769d183b05c8c172eaa01f05f080c65c5863c980d97f43829e8fb9`)
- Declarations: `5` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
Exploratory calculation after the CB-002 run, outside the study bundle.
One relative phase, an inertial degree of freedom, and one living coupling.
A nonzero static phase offset requires a supporting torque in this reduction.
No spatial continuum, new field or laboratory force is inferred.
-/
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FunProp
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.Bias
noncomputable section

/-- Partial derivatives of K' in the phase direction and of x'' in the K
direction. R is the value of R₀ at the chosen background, cost = 2K/r. -/
theorem cross_derivatives (x K R cost η L T : ℝ) :
    HasDerivAt (fun y => η * (R * Real.cos y - cost)) (-(η*R*Real.sin x)) x ∧
    HasDerivAt (fun k => T - L*k*Real.sin x) (-(L*Real.sin x)) K := by
  constructor
  · convert (((Real.hasDerivAt_cos x).const_mul R).sub_const cost).const_mul η using 1
    ring
  · convert ((((hasDerivAt_id' K).const_mul L).mul_const (Real.sin x)).const_sub T) using 1
    ring

/-- The aligned drive is even and has zero linear phase response. -/
theorem aligned_selection (R cost η : ℝ) :
    HasDerivAt (fun y => η * (R * Real.cos y - cost)) 0 0 ∧
    ∀ x : ℝ, η * (R * Real.cos (-x) - cost) = η * (R * Real.cos x - cost) := by
  exact ⟨by simpa using (cross_derivatives 0 0 R cost η 1 0).1,
    fun x => by rw [Real.cos_neg]⟩

/-- g is the local CLR decay rate, B the uncoupled squared angular frequency,
and D the product of the two cross derivatives. -/
def poly (g B D z : ℝ) := (z+g)*(z^2+B)-D

/-- Exact root test, using real and imaginary parts of (z+g)(z²+B)−D. -/
def root (g B D x y : ℝ) : Prop :=
  (x+g)*(x^2+B-y^2) - 2*x*y^2 - D = 0 ∧
  y*(3*x^2+2*g*x+B-y^2) = 0

theorem subcritical {g B D : ℝ} (hg : 0 < g) (hB : 0 < B)
    (hd : 0 < D) (h : D < g*B) {x y : ℝ} (hr : root g B D x y) : x < 0 := by
  obtain ⟨hre,him⟩ := hr
  by_contra! hx
  rcases mul_eq_zero.mp him with hy|hi
  · subst y
    have a : 0 ≤ (x+g)*x^2 := by positivity
    nlinarith [mul_nonneg hx hB.le]
  · have neg : -D - 2*x*(x+g)^2 - 2*x*y^2 = 0 := by
      linear_combination hre - (x+g)*hi
    have a : 0 ≤ 2*x*(x+g)^2 := by positivity
    have b : 0 ≤ 2*x*y^2 := by positivity
    linarith

theorem marginal (g B : ℝ) : root g B (g*B) 0 0 := by
  simp [root]

theorem supercritical {g B D : ℝ} (hg : 0 < g) (hB : 0 < B)
    (h : g*B < D) : ∃ x : ℝ, 0 < x ∧ root g B D x 0 := by
  let b := (D+1)/B
  have hd := lt_trans (mul_pos hg hB) h
  have hb : 0 < b := by unfold b; positivity
  have hz : poly g B D 0 < 0 := by simpa [poly] using sub_neg.mpr h
  have he : b*B = D+1 := div_mul_cancel₀ _ hB.ne'
  have hp : 0 < poly g B D b := by
    have a : 0 < (b+g)*b^2 := by positivity
    unfold poly
    nlinarith [mul_pos hg hB]
  have hc : Continuous (poly g B D) := by unfold poly; fun_prop
  obtain ⟨x,hx,heq⟩ := intermediate_value_Icc hb.le hc.continuousOn
    (show (0 : ℝ) ∈ Set.Icc (poly g B D 0) (poly g B D b) from ⟨hz.le,hp.le⟩)
  refine ⟨x, lt_of_le_of_ne hx.1 ?_, ?_⟩
  · intro eq
    subst x
    exact hz.ne heq
  · simpa [root,poly] using heq

#print axioms cross_derivatives
#print axioms aligned_selection
#print axioms subcritical
#print axioms marginal
#print axioms supercritical
end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_aligned_selection : NodeMeta :=
  { decl := ``aligned_selection,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: 1-phase inertial + living K; SCOPE: post-lock CB-002 bias requirement", "PROVENANCE: post-lock (CB-002, sha256=828ef8170e769d18)"],
    title := "CB-002 [post-lock] — Zero first-order phase-to-K transfer at full alignment c = 1",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Bias.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.Bias
