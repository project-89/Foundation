/-
Rung 0 (substrate) — INTAKE CANDIDATE #3: PLAQUETTE BILINEARITY vs PATH ADDITIVITY.

THE STATEMENT. The non-abelian plaquette computes a PRODUCT: the leading term of the group
commutator is the Lie bracket, and `(a,b) ↦ ⁅a•X, b•Y⁆ = (a*b)•⁅X,Y⁆` is BILINEAR in the two
operand magnitudes, with the product `a*b` the coefficient of the curvature generator. The su(2)≅so(3)
witness `⁅J_x,J_y⁆ = J_z ≠ 0` shows this product is a GENUINELY NEW operation — absent from the flat,
abelian sector, where the bracket is identically 0 and holonomy composes by an additive SUM
(`Hol(p++q) = Hol p + Hol q`). The sums-vs-products dichotomy, as stated Lie-algebra facts.

WHY / LOAD-BEARING STEP. Bilinearity of the bracket is, by itself, a repackaged Mathlib triviality
(`smul_lie`+`lie_smul`) — and exactly the EXTREVIEW trap: a ZERO bracket is also trivially bilinear and
would make the "product" identically 0, buying nothing. The content — and the formalized load-bearing
fact — is the NON-DEGENERACY `Jz_ne_zero` (`plaquette_so3`'s second conjunct): the bracket is nonzero,
so the plaquette computes a real variable×variable product the flat sector cannot.

SCOPE — what these nodes do NOT claim. This is the LEADING-ORDER (Lie-bracket) statement of the
plaquette multiplier, and the abelian/non-abelian dichotomy at the algebra level. It does NOT claim the
quantitative BCH order-4 remainder (`½ab²J_x − ½a²bJ_y + O(4)`; deferred — Mathlib has no quantitative
BCH), and `flatHolonomy` is the flat 1-form sum model, not a group-valued holonomy functor.

Source: LMH_PLAQUETTE_MULTIPLIER_2026-07-20.md §1.2, §6; LMH_BOND_ALGEBRA_2026-07-20.md §2.1.
HONEST STATUS: `proven` (all recorded nodes kernel-clean, no sorry).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta
open scoped Matrix  -- for `⨯₃`

/-! ### The PRODUCT side — bilinearity of the bracket in the two operand scalings. -/

/-- **Plaquette bilinearity.** In any ℝ-Lie algebra, `⁅a•X, b•Y⁆ = (a*b)•⁅X,Y⁆`: the group-commutator
plaquette's leading term is bilinear in the two operand magnitudes, with the product `a*b` the
coefficient of the bracket (curvature) generator. -/
theorem bracket_smul_smul {L : Type*} [LieRing L] [LieAlgebra ℝ L]
    (X Y : L) (a b : ℝ) : ⁅a • X, b • Y⁆ = (a * b) • ⁅X, Y⁆ := by
  rw [smul_lie, lie_smul, smul_smul]

/-! ### The so(3)≅su(2) WITNESS — the bracket is NON-degenerate (the load-bearing fact). -/

/-- Standard generators as ℝ³ basis vectors. -/
def Jx : Fin 3 → ℝ := ![1, 0, 0]
def Jy : Fin 3 → ℝ := ![0, 1, 0]
def Jz : Fin 3 → ℝ := ![0, 0, 1]

/-- **`J_x ⨯₃ J_y = J_z` (so(3) structure constant).** With the cross-product bracket, this reduces
to `![0,0,1]` by `cross_apply`. -/
theorem cross_Jx_Jy : Jx ⨯₃ Jy = Jz := by
  ext i; fin_cases i <;> simp [Jx, Jy, Jz, cross_apply]

/-- **`J_z ≠ 0` — the non-degeneracy witness (LOAD-BEARING).** The bracket of the two operand
generators is nonzero, so `bracket_smul_smul` computes a NON-trivial product `a*b`, not `0`. This is the
fact distinguishing the curvature (product) sector from the flat (abelian, bracket ≡ 0) sector; without
it the bilinearity theorem is vacuous. -/
theorem Jz_ne_zero : Jz ≠ 0 := by
  intro h
  have : Jz 2 = (0 : Fin 3 → ℝ) 2 := by rw [h]
  simp [Jz] at this

/-- **Product is non-trivial AND bilinear (so(3) instance).** For the su(2)≅so(3) generators,
`(a•J_x) ⨯₃ (b•J_y) = (a*b)•J_z` with `J_z ≠ 0`: a genuine variable×variable bilinear product, the
leading curvature 2-form, and NON-degenerate. The node's claim binds the non-degeneracy, not just the
bilinearity. Proved directly through `crossProduct`'s ℝ-bilinearity (`map_smul` in each slot),
sidestepping the local `Cross.lieRing` instance entirely. -/
theorem plaquette_so3 (a b : ℝ) :
    (a • Jx) ⨯₃ (b • Jy) = (a * b) • Jz ∧ Jz ≠ 0 := by
  refine ⟨?_, Jz_ne_zero⟩
  show (crossProduct (a • Jx)) (b • Jy) = (a * b) • Jz
  simp only [map_smul, LinearMap.smul_apply, cross_Jx_Jy, smul_smul]
  rw [mul_comm]

/-! ### The SUM side — path holonomy is additive (the flat/abelian contrast). -/

/-- Flat U(1) path holonomy = sum of the edge twists along the path. -/
def flatHolonomy (edgeTwists : List ℝ) : ℝ := edgeTwists.sum

/-- **Path-composition additivity.** `Hol(p ++ q) = Hol p + Hol q` — concatenation ADDS holonomies
(abelian). Contrast `bracket_smul_smul`/`plaquette_so3`: composition of flat paths is a SUM; the
curvature of a non-abelian loop is a non-degenerate PRODUCT. The dichotomy, as two Lie facts. -/
theorem flatHolonomy_append (p q : List ℝ) :
    flatHolonomy (p ++ q) = flatHolonomy p + flatHolonomy q := by
  simp [flatHolonomy, List.sum_append]

/-! ### Node records — Rung 0. -/

def node_bracket_smul_smul : NodeMeta :=
  { decl := ``bracket_smul_smul, rung := 0, kind := .proven, root := .mathematics,
    title := "Plaquette bilinearity: ⁅a•X,b•Y⁆=(a*b)•⁅X,Y⁆ — the product a·b is the coefficient of the curvature generator (leading commutator term)",
    paper := "LMH_PLAQUETTE_MULTIPLIER_2026-07-20.md §1.2" }

def node_plaquette_so3 : NodeMeta :=
  { decl := ``plaquette_so3, rung := 0, kind := .proven, root := .unrooted,
    title := "so(3) product is bilinear AND non-degenerate: (a•J_x)⨯₃(b•J_y)=(a*b)•J_z with J_z≠0 — a genuine variable×variable operation absent from the flat sector (load-bearing = the non-degeneracy)",
    paper := "LMH_PLAQUETTE_MULTIPLIER_2026-07-20.md §1, §6" }

def node_flatHolonomy_append : NodeMeta :=
  { decl := ``flatHolonomy_append, rung := 0, kind := .proven, root := .unrooted,
    title := "Flat path holonomy is additive: Hol(p++q)=Hol p+Hol q (abelian sum) — the sums-vs-products contrast to the curvature bracket",
    paper := "LMH_BOND_ALGEBRA_2026-07-20.md §2.1" }

end Foundation.Rung0
