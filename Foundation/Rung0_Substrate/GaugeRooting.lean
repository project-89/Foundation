/-
Rung 0 (substrate) — GAUGE ROOTING: connecting the gauge/holonomy nodes to the substrate's
ACTUAL bond-phase oscillator primitives (2026-07-21).

GOAL. The three "gauge" intake nodes were stated over ABSTRACT algebra (bare ℝ angles on `Circle`,
an abstract `LieRing`, an abstract complex `Matrix`). This file re-roots the parts that GENUINELY root
to the substrate's own bond-phase objects — the twisted bond phase `bondArg φ θi θj = θi−θj−φ`, its
energy `bondH = −K cos(bondArg)`, and its unit phasor `bondPhasor = exp(i·bondArg)` (BondQuadrature) —
the SAME bond-phase objects `BondTwistAlgebra`/`Cancellation` are rooted through. The gold standard is
`BondTwistAlgebra`, whose proof term load-bearingly USES `kuramotoEnergy_antisym_eq_zero`.

WHAT ROOTS (this file):
  • CHARACTER-LATTICE (CharacterLattice.lean). ROOTED. Two facts about the substrate's OWN bond phase:
    (1) `bondH_twist_periodic` — the actual coherence energy is 2π-periodic in the twist, so the settle
        reads a bond only through its U(1) phasor, never the ℝ-lift (this is the oscillator-level REASON
        the substrate is a U(1)/group calculator, not a ring calculator). Load-bearing use of `bondH`.
    (2) `no_substrate_bond_phasor_product` — the substrate bond phasors realize ALL of U(1) (bondArg is
        onto ℝ), so the sharp no-variable-product negative (`no_variable_angle_product`) BITES the
        substrate's own holonomy. Load-bearing use of `bondArg` + the CharacterLattice node.
  • MATRIX-BOND (MatrixBond.lean), ABELIAN SECTOR. ROOTED. `matrixBond_scalar_eq_cos` — the 1×1
    (scalar-connection) matrix-Lohe bond energy `Re Tr(Uᴴ R U)` IS the twisted Kuramoto bond cosine
    `cos(bondArg)`; i.e. `matrixBond_reciprocal`, restricted to the abelian sector, is exactly the
    frozen scalar bond reciprocity. Load-bearing use of `bondArg`.

WHAT DOES NOT ROOT (reported honestly in docs/ROOT_GAUGE_2026-07-21.md):
  • PLAQUETTE-CURVATURE (PlaquetteCurvature.lean). NOT-ROOTABLE-YET. The so(3) bracket bilinearity +
    non-degeneracy is a general Lie fact; NO in-kernel oscillator primitive is non-abelian. Missing
    primitive: the fixed-SU(2)-connection plaquette (Wilson) energy `H = −∑_p Re Tr(U_p)` whose leading
    curvature is the commutator — absent from the kernel.
  • MATRIX-BOND, NON-ABELIAN SECTOR. The full `matrixBond_reciprocal` over general d×d matrices is a
    trace identity NOT derived from an oscillator law; it awaits the SAME missing SU(2)-bond ENERGY
    primitive (an energy functional + gradient/descent law, cf. `kuramotoEnergy`/`kuramoto_hasGradientAt`).

HONEST STATUS: `proven` (kernel-clean, no sorry). Blessed-three axiom basis on every theorem.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.BondQuadrature
import Foundation.Rung0_Substrate.CharacterLattice
import Foundation.Rung0_Substrate.MatrixBond

namespace Foundation.Rung0
open Foundation.Meta
open scoped Matrix

/-! ### CHARACTER-LATTICE rooting — the substrate energy is a U(1) calculator. -/

/-- **ROOTED (oscillator primitive `bondH`).** The substrate coherence energy on a single bond is
2π-periodic in the twist: `bondH K (φ + 2π) θi θj = bondH K φ θi θj`. Shifting the twist by a full
turn — the SAME U(1) holonomy element — leaves the ACTUAL energy the settle feels unchanged. So every
operation the substrate realizes through the energy factors through the U(1) phasor; the settle never
sees the ℝ-lift of the bond phase. This is the oscillator-level reason the character lattice is an
abelian-GROUP calculator, not a RING one. -/
theorem bondH_twist_periodic (K φ θi θj : ℝ) :
    bondH K (φ + 2 * Real.pi) θi θj = bondH K φ θi θj := by
  unfold bondH
  rw [show θi - θj - (φ + 2 * Real.pi) = (θi - θj - φ) - 2 * Real.pi by ring,
      Real.cos_sub_two_pi]

/-- The substrate bond phasor IS the U(1) character of the bond phase:
`bondPhasor φ θi θj = ↑(Circle.exp (bondArg φ θi θj))`. This identifies the BondQuadrature phasor
with the `Circle` object CharacterLattice speaks about. -/
theorem bondPhasor_eq_circle_exp (φ θi θj : ℝ) :
    bondPhasor φ θi θj = (Circle.exp (bondArg φ θi θj) : ℂ) := by
  rw [bondPhasor, Circle.coe_exp]

/-- The substrate bond phase realizes ANY real angle: `bondArg (-ψ) 0 0 = ψ`. So the bond phasors
`{Circle.exp (bondArg φ θi θj)}` sweep out the whole circle — the general character-lattice negative
applies to the substrate's OWN holonomy, not merely to abstract angles. -/
theorem bondArg_realizes (ψ : ℝ) : bondArg (-ψ) 0 0 = ψ := by
  unfold bondArg; ring

/-- **ROOTED (oscillator primitive `bondArg` + CharacterLattice node).** No binary map on the circle
computes the product of two SUBSTRATE bond phases: there is no `f : Circle → Circle → Circle` with
`f (exp (bondArg φ θi θj)) (exp (bondArg φ' θi' θj')) = exp (bondArg φ θi θj · bondArg φ' θi' θj')`.
Because the substrate bond phase `bondArg` is onto ℝ (`bondArg_realizes`), this is the sharp
`no_variable_angle_product` negative bitten onto the substrate's own holonomy calculator: the settle
(which — by `bondH_twist_periodic` — sees a bond only through its U(1) phasor) can compose bond
holonomies by SUM but can never MULTIPLY two variable bond phases. -/
theorem no_substrate_bond_phasor_product :
    ¬ ∃ f : Circle → Circle → Circle,
        ∀ φ θi θj φ' θi' θj' : ℝ,
          f (Circle.exp (bondArg φ θi θj)) (Circle.exp (bondArg φ' θi' θj'))
            = Circle.exp (bondArg φ θi θj * bondArg φ' θi' θj') := by
  rintro ⟨f, hf⟩
  apply no_variable_angle_product
  refine ⟨f, fun ψ₁ ψ₂ => ?_⟩
  have e := hf (-ψ₁) 0 0 (-ψ₂) 0 0
  rwa [bondArg_realizes, bondArg_realizes] at e

/-! ### PURE-GAUGE rooting — exact U(1) twists are coordinate translations. -/

/-- **PURE-GAUGE REMOVABILITY.** If the bond twist is the exact real-lift coboundary
`Δᵢⱼ = χᵢ - χⱼ`, then the twisted substrate energy at `φ` is exactly the untwisted Kuramoto
energy at the translated phases `φ - χ`.

This termwise identity needs no symmetry, connectivity, or nonzero-coupling hypothesis. It says
that this exact twist does not define a distinct twisted-bond energy landscape up to the stated
sitewise translation; it does not say that the twist is pointwise inert at fixed coordinates, that
every antisymmetric twist is exact, or that the statement extends to non-abelian connections. -/
theorem twistedBondEnergy_exactTwist_eq_shifted_kuramoto {n : ℕ}
    (J : Fin n → Fin n → ℝ)
    (chi phi : EuclideanSpace ℝ (Fin n)) :
    twistedBondEnergy J (fun i j => chi i - chi j) phi =
      kuramotoEnergy J (phi - chi) := by
  rw [← twistedBondEnergy_untwisted_eq_kuramoto]
  unfold twistedBondEnergy
  congr 1
  refine Finset.sum_congr rfl (fun i _ => ?_)
  refine Finset.sum_congr rfl (fun j _ => ?_)
  congr 1
  congr 1
  simp only [PiLp.sub_apply]
  ring

/-! ### MATRIX-BOND rooting — the abelian sector IS the twisted Kuramoto bond. -/

/-- **ROOTED (oscillator primitive `bondArg`).** The 1×1 (scalar-connection) matrix-Lohe bond energy
`Re Tr(Uᵢᴴ R Uⱼ)` with `Uₖ = (e^{iθₖ})`, `R = (e^{iΔ})` equals the twisted Kuramoto bond cosine
`cos(bondArg Δ θi θj) = cos(θi − θj − Δ)`. So the matrix bond, restricted to the abelian sector, IS the
in-kernel scalar bond `−bondH 1 Δ θi θj` — and `matrixBond_reciprocal` there is exactly the frozen
scalar reciprocity (`cos` even). The non-abelian extension is a general trace fact (see docs). -/
theorem matrixBond_scalar_eq_cos (θi θj Δ : ℝ) :
    (Matrix.trace (( !![Complex.exp ((θi : ℂ) * Complex.I)] : Matrix (Fin 1) (Fin 1) ℂ)ᴴ
        * !![Complex.exp ((Δ : ℂ) * Complex.I)]
        * !![Complex.exp ((θj : ℂ) * Complex.I)])).re
      = Real.cos (bondArg Δ θi θj) := by
  have hstar : (starRingEnd ℂ) (Complex.exp ((θi : ℂ) * Complex.I))
      = Complex.exp (-(θi : ℂ) * Complex.I) := by
    rw [← Complex.exp_conj]; congr 1
    simp [Complex.conj_I, mul_comm]
  simp only [Matrix.trace_fin_one, Matrix.mul_apply, Fin.sum_univ_one,
    Matrix.conjTranspose_apply, Matrix.cons_val_zero, Matrix.of_apply,
    RCLike.star_def, hstar]
  rw [← Complex.exp_add, ← Complex.exp_add,
      show -(θi : ℂ) * Complex.I + (Δ : ℂ) * Complex.I + (θj : ℂ) * Complex.I
        = ((θj + Δ - θi : ℝ) : ℂ) * Complex.I by push_cast; ring,
      Complex.exp_ofReal_mul_I_re,
      show θj + Δ - θi = -(bondArg Δ θi θj) by unfold bondArg; ring,
      Real.cos_neg]

/-! ### Node records — Rung 0 (gauge rooting). -/

def node_bondH_twist_periodic : NodeMeta :=
  { decl := ``bondH_twist_periodic, rung := 0, kind := .proven,
    title := "CHARACTER-LATTICE ROOTING: the substrate coherence energy bondH is 2π-periodic in the twist — the settle reads a bond only through its U(1) phasor, never the ℝ-lift (the oscillator-level reason the substrate is a U(1) GROUP calculator, not a RING calculator)",
    paper := "LMH_BOND_ALGEBRA_2026-07-20.md §2.1–2.2; docs/ROOT_GAUGE_2026-07-21.md" }

def node_no_substrate_bond_phasor_product : NodeMeta :=
  { decl := ``no_substrate_bond_phasor_product, rung := 0, kind := .proven,
    title := "CHARACTER-LATTICE ROOTING: no map multiplies two SUBSTRATE bond phases (bondArg is onto ℝ ⇒ no_variable_angle_product bites the substrate's own holonomy) — the substrate composes bond holonomies by SUM, never PRODUCT",
    paper := "roots CharacterLattice.no_variable_angle_product onto bondArg; docs/ROOT_GAUGE_2026-07-21.md" }

def node_twistedBondEnergy_exactTwist_eq_shifted_kuramoto : NodeMeta :=
  { decl := ``twistedBondEnergy_exactTwist_eq_shifted_kuramoto,
    rung := 0, kind := .proven,
    title := "PURE-GAUGE REMOVABILITY: an exact U(1) real-lift twist Δᵢⱼ=χᵢ-χⱼ is the untwisted Kuramoto energy after the sitewise phase translation φ↦φ-χ — activity at fixed coordinates does not imply a distinct energy landscape up to that translation",
    paper := "docs/ROUTING_SCOUT_GAUGE_2026-07-06.md §1.2 pure-gauge guard; Foundation/Rung0_Substrate/BondTwistAlgebra.lean; LMFORMAL-0012" }

def node_matrixBond_scalar_eq_cos : NodeMeta :=
  { decl := ``matrixBond_scalar_eq_cos, rung := 0, kind := .proven,
    title := "MATRIX-BOND ROOTING (abelian sector): the 1×1 matrix-Lohe bond energy Re Tr(UᴴRU) IS the twisted Kuramoto bond cos(bondArg) — matrixBond_reciprocal in the abelian sector is the frozen scalar reciprocity; the non-abelian extension awaits the SU(2)-bond energy primitive",
    paper := "roots MatrixBond.matrixBond_reciprocal (abelian sector) onto bondArg; docs/ROOT_GAUGE_2026-07-21.md" }

end Foundation.Rung0
