/-
Rung 0 (substrate) — INTAKE CANDIDATE #1a: CHARACTER-LATTICE BOUNDARY (no variable products).

THE STATEMENT. There is NO well-defined "angle product" on the circle: no binary map
`f : Circle → Circle → Circle` can satisfy `f (exp ψ₁) (exp ψ₂) = exp (ψ₁·ψ₂)` for all real ψ₁,ψ₂.
So "multiply two variable phases" is not a function of the U(1) group elements at all — the frustrated-
bond / holonomy substrate is an abelian-GROUP calculator, not a RING calculator.

WHY / LOAD-BEARING STEP. The IMPOSSIBILITY (lift-dependence) direction. The putative product would
depend on the ℝ-LIFT of ψ₁, not on the U(1) element `exp ψ₁`: replacing ψ₁ = 0 by ψ₁ = 2π (the SAME
element, since `exp 0 = exp 2π = 1`) changes the target from `exp 0 = 1` to `exp(2π·ψ₂)`, and at
ψ₂ = 1/2 that is `exp π = -1 ≠ 1`. This is the honest, cheap load-bearing NEGATIVE — it defeats any
bilinear/angle-product WITHOUT the (Mathlib-absent) full Pontryagin classification. The trivial
COMPANION `exp(ψ₁+ψ₂) = exp ψ₁ · exp ψ₂` (addition IS well-defined) is the triviality trap and must NOT
stand in for this.

SCOPE — what this node does NOT claim. It proves the SHARP negative (no angle-product map exists). It
does NOT prove the full positive classification "every continuous hom U(1)^K → U(1) is ℤ-linear"
(`homs = ℤ^K`): that route needs a covering-space lift + Cauchy-linearity development ABSENT from
Mathlib's pinned tree (`PontryaginDual` is present as a definition only), and stays paper-level as a
named frontier problem (#1b, project-tier).

Source: LMH_BOND_ALGEBRA_2026-07-20.md §2.1–2.2 (N4d, welldefined=False); EXTREVIEW CE1.
HONEST STATUS: `proven` (kernel-clean, no sorry).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta

/-- **NO VARIABLE ANGLE PRODUCT (the character-lattice boundary, sharp form).**
No binary map on the circle computes the product of two variable angles: there is no
`f : Circle → Circle → Circle` with `f (exp ψ₁) (exp ψ₂) = exp (ψ₁·ψ₂)` for all real ψ₁,ψ₂.

Proof (lift-dependence, the load-bearing negative): `exp 0 = exp (2π) = 1`, so `f 1 (exp (1/2))`
equals BOTH `exp (0·(1/2)) = exp 0 = 1` AND `exp ((2π)·(1/2)) = exp π = -1`; but `-1 ≠ 1`. The value
would have to depend on the ℝ-lift of the first argument, not on the U(1) element — so no such function
exists. -/
theorem no_variable_angle_product :
    ¬ ∃ f : Circle → Circle → Circle,
        ∀ ψ₁ ψ₂ : ℝ, f (Circle.exp ψ₁) (Circle.exp ψ₂) = Circle.exp (ψ₁ * ψ₂) := by
  rintro ⟨f, hf⟩
  -- The two lifts 0 and 2π of the SAME element 1 ∈ Circle.
  have hlift : Circle.exp (0 : ℝ) = Circle.exp (2 * Real.pi) := by
    rw [Circle.exp_zero, Circle.exp_two_pi]
  -- Evaluate the hypothesis on both lifts, at ψ₂ = 1/2.
  have e1 : f (Circle.exp 0) (Circle.exp (1/2)) = Circle.exp (0 * (1/2)) := hf 0 (1/2)
  have e2 : f (Circle.exp (2 * Real.pi)) (Circle.exp (1/2)) = Circle.exp ((2 * Real.pi) * (1/2)) :=
    hf (2 * Real.pi) (1/2)
  rw [← hlift, e1] at e2
  -- e2 : Circle.exp (0 * (1/2)) = Circle.exp ((2π)·(1/2)); simplify the angles to 0 and π.
  rw [show (0 : ℝ) * (1/2) = 0 by ring, show (2 * Real.pi) * (1/2) = Real.pi by ring] at e2
  -- Coerce to ℂ: exp 0 = 1, exp π = -1, contradiction.
  have hc : (Circle.exp 0 : ℂ) = (Circle.exp Real.pi : ℂ) := by rw [e2]
  rw [Circle.coe_exp, Circle.coe_exp] at hc
  rw [Complex.ofReal_zero, zero_mul, Complex.exp_zero] at hc
  rw [Complex.exp_pi_mul_I] at hc
  -- hc : 1 = -1 in ℂ
  exact absurd hc (by norm_num)

/-! ### The trivial companion (the triviality trap, recorded for contrast — NOT the node's claim). -/

/-- The ADDITION of angles IS well-defined on the circle (`exp` is a group hom): `exp(ψ₁+ψ₂) =
exp ψ₁ · exp ψ₂`. This is the abelian, character-lattice operation the substrate DOES compute — the
trivial converse companion to the impossibility above, included only to mark the sums-vs-products
boundary. It is NOT what the intake node certifies. -/
theorem angle_sum_welldefined (ψ₁ ψ₂ : ℝ) :
    Circle.exp (ψ₁ + ψ₂) = Circle.exp ψ₁ * Circle.exp ψ₂ :=
  Circle.exp_add ψ₁ ψ₂

/-! ### Node record — Rung 0. -/

def node_no_variable_angle_product : NodeMeta :=
  { decl := ``no_variable_angle_product, rung := 0, kind := .proven, root := .mathematics,
    title := "NO VARIABLE ANGLE PRODUCT: no f : Circle→Circle→Circle satisfies f(exp ψ₁)(exp ψ₂)=exp(ψ₁ψ₂) — the substrate is an abelian-GROUP calculator, not a RING calculator (lift-dependence impossibility, NOT the trivial 'sum is a hom' converse)",
    paper := "LMH_BOND_ALGEBRA_2026-07-20.md §2.1–2.2; EXTREVIEW_GEOMETRIC_COMPUTER_2026-07-20.md CE1" }

end Foundation.Rung0
