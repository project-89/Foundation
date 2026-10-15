/-
Rung 0 (substrate) — INTAKE CANDIDATE #5a: SU(2) FIXED-CONNECTION RECIPROCITY.

THE STATEMENT. The matrix-Lohe bond energy term `Re Tr(Uᵢᴴ Rᵢⱼ Uⱼ)` is symmetric under i↔j whenever
the connection is RECIPROCAL, `Rⱼᵢ = Rᵢⱼᴴ`:
    Re Tr(Uᵢᴴ Rᵢⱼ Uⱼ) = Re Tr(Uⱼᴴ Rⱼᵢ Uᵢ).
So a FIXED non-abelian (SU(2)/SO(3)) connection gives an EP-legal (reciprocal, Hessian-symmetric) bond
energy — extending the frozen scalar/abelian reciprocity theme (Cancellation, FiniteTempEP) to the
matrix/non-abelian sector, the substrate of the plaquette multiplier.

WHY / LOAD-BEARING STEP. The reciprocity ⇒ energy-symmetry implication, at the ENERGY level. Proof:
`Uⱼᴴ Rⱼᵢ Uᵢ = Uⱼᴴ Rᵢⱼᴴ Uᵢ = (Uᵢᴴ Rᵢⱼ Uⱼ)ᴴ`, so its trace is `star` of the first trace, and `star`
leaves the real part fixed.

SCOPE — what this node does NOT claim. It certifies the LEGALITY of a fixed multiplier at the
energy-symmetry level ONLY. It does NOT claim `⇒ gradient flow` (that needs a matrix-manifold
`HasGradientAt` on ∏SU(2), ABSENT from Mathlib — the same Riemannian-gradient blocker as the candidate-#4
sphere form; named frontier #5b, project-tier), nor does it claim anything about LEARNING the connection
(the named open frontier). The empirical "gradient-legality" evidence (Poincaré antisymmetry 8.5e-11) is
stronger than — and not replaced by — this algebraic node. Holds for ANY square complex matrices;
`Matrix.unitaryGroup` membership is not needed for the reciprocity itself.

Source: LMH_PLAQUETTE_MULTIPLIER_2026-07-20.md §5. HONEST STATUS: `proven` (kernel-clean, no sorry).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta
open scoped Matrix  -- for `ᴴ`

/-- **RECIPROCITY ⇒ SYMMETRIC MATRIX-LOHE BOND ENERGY (load-bearing).** For any square complex
matrices `U i, U j` and a connection with `R j i = (R i j)ᴴ`,
    `Re (trace (Uᵢᴴ Rᵢⱼ Uⱼ)) = Re (trace (Uⱼᴴ Rⱼᵢ Uᵢ))`.
A fixed reciprocal non-abelian connection yields a reciprocal (EP-legal) bond energy. -/
theorem matrixBond_reciprocal {d : ℕ} {ι : Type*}
    (U : ι → Matrix (Fin d) (Fin d) ℂ) (R : ι → ι → Matrix (Fin d) (Fin d) ℂ)
    (hR : ∀ i j, R j i = (R i j)ᴴ) (i j : ι) :
    (Matrix.trace ((U i)ᴴ * R i j * U j)).re
      = (Matrix.trace ((U j)ᴴ * R j i * U i)).re := by
  -- The (j,i) product is the conjugate-transpose of the (i,j) product.
  have hprod : (U j)ᴴ * R j i * U i = ((U i)ᴴ * R i j * U j)ᴴ := by
    rw [hR i j, Matrix.conjTranspose_mul, Matrix.conjTranspose_mul,
        Matrix.conjTranspose_conjTranspose, mul_assoc]
  rw [hprod, Matrix.trace_conjTranspose, Complex.star_def, Complex.conj_re]

/-! ### Node record — Rung 0. -/

def node_matrixBond_reciprocal : NodeMeta :=
  { decl := ``matrixBond_reciprocal, rung := 0, kind := .proven, root := .mathematics,
    title := "SU(2) FIXED-CONNECTION RECIPROCITY: Rⱼᵢ=Rᵢⱼᴴ ⇒ Re Tr(UᵢᴴRᵢⱼUⱼ)=Re Tr(UⱼᴴRⱼᵢUᵢ) — a fixed reciprocal non-abelian connection gives an EP-legal (reciprocal) bond energy (energy-symmetry level; NOT the gradient-flow claim)",
    paper := "LMH_PLAQUETTE_MULTIPLIER_2026-07-20.md §5" }

end Foundation.Rung0
