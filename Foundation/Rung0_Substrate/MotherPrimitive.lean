/-
Rung 0 (substrate) — THE MOTHER PRIMITIVE: one oscillator law in FLAT coordinates from which BOTH the
abelian (Kuramoto/U(1)) and non-abelian (Lohe/SU(2)) sectors descend (2026-07-21).

CAPSTONE OF THE ROOTING ARC. The gauge/holonomy rooting (GaugeRooting.lean) rooted the ABELIAN sector
(`matrixBond_scalar_eq_cos`) but left the non-abelian sector NOT-ROOTABLE-YET, "blocked today only by
Mathlib lacking a Lie-group Riemannian gradient" (ROOTING_SWEEP "the one gate"). This file installs the
GENERAL oscillator primitive on a FLAT ambient space and shows the blocker is sidestepped:

  H_G(U) = − ∑_{i,j} K_{ij} · Re Tr(Uᵢᴴ Rᵢⱼ Uⱼ)      (`motherEnergy`)

is a real-polynomial (sesquilinear) function on the FLAT ambient space of matrix tuples — no manifold,
no chart. So:
  • Kuramoto is its U(1) restriction, not a sibling: at d = 1, Uₖ = e^{iθₖ}, R = 1, `motherEnergy`
    equals `kuramotoEnergy` EXACTLY (`motherEnergy_u1_eq_kuramoto`, the headline — load-bearing use of
    `kuramotoEnergy` and the frozen `matrixBond_scalar_eq_cos`).
  • The reciprocal-connection symmetry (`matrixBond_reciprocal`) makes each mother-energy bond i↔j
    symmetric for a fixed reciprocal non-abelian connection (`motherEnergy_bond_symm`). This is a
    RECIPROCAL BOND SYMMETRY — an INGREDIENT of EP-legality, not a proof of EP-legality.
  • The ambient DIFFERENTIAL is an ORDINARY Fréchet `fderiv` on the flat matrix space: the single bond
    `U ↦ Re Tr(Uᴴ R V)` is ℝ-linear, hence `HasFDerivAt` with its own explicit linear map as differential
    (`bondReTr_hasFDerivAt`) — the very object Mathlib provides and the Lie-group Riemannian gradient
    (which it does NOT) is never invoked. NOTE: this establishes the Fréchet DIFFERENTIAL (the derivative
    as a linear map), NOT the gradient VECTOR; identifying the differential's Riesz vector is bridge (1).
  • The GENERIC UNIT-SPHERE tangent projection orthogonally projects the ambient differential onto the
    unit-norm constraint tangent space — an explicit algebraic map on a flat inner-product space, proven
    tangent (`tangentProj_tangent`) and idempotent (`tangentProj_idem`). This is the generic projection
    onto the unit-sphere constraint tangent. Its identification with the intrinsic SU(2)/Lohe descent is
    NOT established here (that is bridges 2 & 3 below). CAUTION: a generic unit-norm (Frobenius-1) 2×2
    matrix is NOT unitary — general unit-norm matrices are NOT SU(2); the SU(2) identification is exactly
    what bridge (2) must supply.

DEFERRED (honest, per ROOTING STANDARD — NOT sorry'd): THREE explicit remaining bridges close the gap
from the flat-ambient targets to the intrinsic Lohe/SU(2) flow:
  (1) RIESZ REPRESENTATION: from the ambient DIFFERENTIAL (`bondReTr_hasFDerivAt`) to the ambient
      gradient VECTOR — identify the differential's Riesz vector (the −R·z_j form).
  (2) EXPLICIT SU(2) ≅ S³ / QUATERNIONIC EMBEDDING + VECTOR-FIELD INVARIANCE: the explicit
      identification of SU(2) with S³ (quaternionic), and invariance of the relevant vector field under
      it. WITHOUT this, general 2×2 unit-norm matrices are NOT SU(2).
  (3) INDUCED-METRIC EQUIVALENCE TO INTRINSIC LOHE FLOW: that the projected flow under the induced
      (submanifold) metric equals the intrinsic Lohe flow.
These are standard differential geometry / functional analysis, but a zero-sorry Lean proof needs the
Riesz + Riemannian-submanifold gradient API absent from Mathlib at this pin — the same gap the flat-
ambient route exists to avoid. Targets 1–4 establish the flat-ambient rooting PATH; the three bridges are
the rigor upgrade, stated precisely below, deferred rather than faked.

Source: `coherence-lattice-compression/docs/analysis/MOTHER_PRIMITIVE_2026-07-21.md`.
HONEST STATUS: `proven` (kernel-clean, no sorry) for targets 1–4; target 5 DEFERRED (no declaration).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Kuramoto
import Foundation.Rung0_Substrate.BondQuadrature
import Foundation.Rung0_Substrate.MatrixBond
import Foundation.Rung0_Substrate.GaugeRooting

namespace Foundation.Rung0
open Foundation.Meta
open scoped Matrix

/-! ### TARGET 1 — THE MOTHER ENERGY (flat ambient).

The general matrix-oscillator (Lohe) bond energy on the FLAT ambient space of matrix tuples
`ι → Matrix (Fin d) (Fin d) ℂ`. Real-valued, sesquilinear in each pair of sites, defined WITHOUT any
manifold/unitarity constraint (the constraint enters only as the descent-time tangent projection,
Target 4). `V = ℂ¹` (d = 1) is the abelian sector; `V = ℂ²` (d = 2) opens the SU(2) sector. -/

/-- **The mother primitive** `H_G(U) = − ∑_{i,j} K_{ij} · Re Tr(Uᵢᴴ Rᵢⱼ Uⱼ)` on the flat ambient space
of matrix tuples. `K` are the (real) couplings, `R` the fixed reciprocal connection. This single
sesquilinear form specializes to Kuramoto at `d = 1` (Target 2) and carries the SU(2) sector at `d = 2`. -/
noncomputable def motherEnergy {d : ℕ} {ι : Type*} [Fintype ι] (K : ι → ι → ℝ)
    (R : ι → ι → Matrix (Fin d) (Fin d) ℂ) (U : ι → Matrix (Fin d) (Fin d) ℂ) : ℝ :=
  - ∑ i, ∑ j, K i j * (Matrix.trace ((U i)ᴴ * R i j * U j)).re

/-! ### TARGET 2 — KURAMOTO SPECIALIZATION (the headline).

At `d = 1` with `Uₖ = (e^{iθₖ})` and the untwisted connection `R = (1) = (e^{i·0})`, the mother energy
IS `kuramotoEnergy` — EXACTLY, not asymptotically. This is what makes Kuramoto a SPECIALIZATION of the
mother primitive rather than a sibling law. Load-bearing use of `kuramotoEnergy` and the frozen
`matrixBond_scalar_eq_cos`. -/

/-- **HEADLINE — Kuramoto IS the U(1) restriction of the mother primitive.** For 1×1 sites
`Uᵢ = (e^{iφᵢ})` and the untwisted scalar connection `R = (e^{i·0}) = (1)`, the mother energy equals the
frozen-amplitude Kuramoto/XY coherence energy `kuramotoEnergy K φ = −∑ K_{ij} cos(φᵢ−φⱼ)` EXACTLY. So
the abelian oscillator sector is a specialization of the single flat-ambient sesquilinear bond form, not
a separate law. (Proof reduces each bond via the kernel-certified `matrixBond_scalar_eq_cos` at twist 0.) -/
theorem motherEnergy_u1_eq_kuramoto {n : ℕ} (K : Fin n → Fin n → ℝ)
    (φ : EuclideanSpace ℝ (Fin n)) :
    motherEnergy K (fun _ _ => !![Complex.exp (((0 : ℝ) : ℂ) * Complex.I)])
        (fun i => !![Complex.exp (((φ i : ℝ) : ℂ) * Complex.I)])
      = kuramotoEnergy K φ := by
  unfold motherEnergy kuramotoEnergy
  rw [neg_inj]
  refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
  have harg : bondArg 0 (φ i) (φ j) = φ i - φ j := by unfold bondArg; ring
  rw [matrixBond_scalar_eq_cos (φ i) (φ j) 0, harg]

/-! ### The reciprocal-connection symmetry lifts to the mother energy (reciprocal bond symmetry / EP ingredient).

The frozen `matrixBond_reciprocal` (Rⱼᵢ = Rᵢⱼᴴ ⇒ bond symmetric) makes each bond of the mother energy
i↔j symmetric, hence a fixed reciprocal non-abelian connection gives a reciprocal bond symmetry for the
mother energy — the matrix/non-abelian analogue of the frozen scalar reciprocity. This reciprocal-
connection symmetry is an INGREDIENT of EP-legality (Hessian symmetry), not a proof of EP-legality. -/

/-- **Mother energy under a reciprocal connection is bond-symmetric.** If `R j i = (R i j)ᴴ` for all
`i, j`, the mother energy's summand is symmetric under `i ↔ j`. Load-bearing use of the frozen
`matrixBond_reciprocal`. -/
theorem motherEnergy_bond_symm {d : ℕ} {ι : Type*}
    (U : ι → Matrix (Fin d) (Fin d) ℂ) (R : ι → ι → Matrix (Fin d) (Fin d) ℂ)
    (hR : ∀ i j, R j i = (R i j)ᴴ) (i j : ι) :
    (Matrix.trace ((U i)ᴴ * R i j * U j)).re
      = (Matrix.trace ((U j)ᴴ * R j i * U i)).re :=
  matrixBond_reciprocal U R hR i j

/-! ### TARGET 3 — AMBIENT DIFFERENTIAL (ordinary Fréchet `fderiv`, no manifold).

The bond `U ↦ Re Tr(Uᴴ R V)` is ℝ-LINEAR on the flat matrix space (conjugate-transpose is ℝ-linear,
trace and `Re` are ℝ-linear, `R`, `V` are constants). A continuous ℝ-linear map is its own Fréchet
derivative everywhere. So the mother energy's DIFFERENTIAL is an ORDINARY `fderiv` on flat ambient space —
exactly the Mathlib-available object, and the intrinsic Lie-group Riemannian gradient (which Mathlib
lacks) is never invoked. This is the concrete realization of the "Mathlib dodge". NOTE: this is the
Fréchet DIFFERENTIAL (the derivative as a linear map), NOT the gradient VECTOR — passing to the gradient
vector (the −R·z_j Riesz form) is deferred bridge (1). -/

/-- The single-bond ambient map as an **ℝ-linear map** on the flat matrix space:
`U ↦ Re Tr(Uᴴ R V)`. Its ℝ-linearity is the substance of the Mathlib dodge — the ambient differential is
a plain (continuous) linear functional, no manifold anywhere. -/
noncomputable def bondReLin {d : ℕ} (R V : Matrix (Fin d) (Fin d) ℂ) :
    Matrix (Fin d) (Fin d) ℂ →ₗ[ℝ] ℝ where
  toFun U := (Matrix.trace (Uᴴ * R * V)).re
  map_add' U U' := by
    simp only [Matrix.conjTranspose_add, Matrix.add_mul, Matrix.trace_add, Complex.add_re]
  map_smul' r U := by
    simp only [Matrix.conjTranspose_smul, star_trivial, Matrix.smul_mul, Matrix.trace_smul,
      Complex.real_smul, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul,
      sub_zero, RingHom.id_apply, smul_eq_mul]

/-- **The ambient differential is an ordinary Fréchet derivative (no manifold).** The single bond
`U ↦ Re Tr(Uᴴ R V)` has Fréchet derivative equal to its own linear map `bondReLin R V` at every point.
This is the flat-ambient `fderiv` (the differential, a linear map — NOT the gradient vector) that replaces
the missing Lie-group Riemannian gradient: the mother energy, a finite sum of such bonds, is
differentiable by the same elementary machinery. Passing to the gradient vector is deferred bridge (1). -/
theorem bondReTr_hasFDerivAt {d : ℕ} (R V : Matrix (Fin d) (Fin d) ℂ)
    (U : Matrix (Fin d) (Fin d) ℂ) :
    HasFDerivAt (fun U => (Matrix.trace (Uᴴ * R * V)).re)
      ((bondReLin R V).toContinuousLinearMap) U :=
  (bondReLin R V).toContinuousLinearMap.hasFDerivAt

/-! ### TARGET 4 — GENERIC UNIT-SPHERE TANGENT PROJECTION.

On any real inner-product space `E` (the flat ambient `ℂ² ≅ ℝ⁴`, or `ℂ^{d×d} ≅ ℝ^{2d²}`, with the real
part of the Hermitian inner product), the unit-norm constraint `⟪z,z⟫ = 1` has tangent space
`{g : ⟪g,z⟫ = 0}`. The orthogonal projection onto it is `P_z g = g − ⟪g,z⟫·z`. This is the GENERIC
projection onto the unit-sphere constraint tangent — an explicit algebraic map on a flat inner-product
space. Proven (a) tangent and (b) idempotent. Its identification with the intrinsic SU(2)/Lohe descent is
NOT established here (deferred bridges 2 & 3); a generic unit-norm 2×2 matrix is not unitary, so the
unit sphere is NOT SU(2) without bridge (2). -/

section TangentProjection
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **The generic unit-sphere tangent projection** `P_z g = g − ⟪g,z⟫·z` on a real inner-product space.
This is the projection onto the unit-norm constraint tangent, generically: applied to the ambient
differential it yields the tangential direction on the unit sphere, using only flat-space inner products
— no manifold gradient. Its identification with the intrinsic SU(2)/Lohe descent is deferred (bridges
2 & 3); a generic unit-norm matrix is not SU(2). -/
noncomputable def tangentProj (z g : E) : E := g - (inner ℝ g z) • z

/-- **(a) `tangentProj` lands in the constraint tangent space.** For a unit vector `z` (`⟪z,z⟫ = 1`),
`⟪P_z g, z⟫ = 0`: the projected vector is tangent to the unit sphere at `z`. -/
theorem tangentProj_tangent (z g : E) (hz : (inner ℝ z z) = 1) :
    (inner ℝ (tangentProj z g) z) = 0 := by
  unfold tangentProj
  rw [inner_sub_left, real_inner_smul_left, hz, mul_one, sub_self]

/-- **(b) `tangentProj` is idempotent** for a unit vector `z`: `P_z (P_z g) = P_z g`. Together with (a)
this certifies `P_z` as the orthogonal projection onto the generic unit-sphere constraint tangent space
(its identification with the intrinsic SU(2)/Lohe descent operator is deferred, bridges 2 & 3). -/
theorem tangentProj_idem (z g : E) (hz : (inner ℝ z z) = 1) :
    tangentProj z (tangentProj z g) = tangentProj z g := by
  have h := tangentProj_tangent z g hz
  calc tangentProj z (tangentProj z g)
      = tangentProj z g - (inner ℝ (tangentProj z g) z) • z := rfl
    _ = tangentProj z g - (0 : ℝ) • z := by rw [h]
    _ = tangentProj z g := by rw [zero_smul, sub_zero]

end TangentProjection

/-! ### TARGET 5 — THREE REMAINING BRIDGES — **DEFERRED (honest, not sorry'd).**

The remaining rigor upgrade — from the flat-ambient targets (1–4) to the intrinsic Lohe/SU(2) flow — is
THREE explicit bridges, each an open node, none sorry'd:

  (1) **RIESZ REPRESENTATION** — from the ambient DIFFERENTIAL to the ambient gradient VECTOR. Target 3
      proves the Fréchet DIFFERENTIAL `bondReTr_hasFDerivAt` (the derivative as a linear functional).
      Identifying its Riesz-representation vector (the `−R·z_j` form) upgrades the differential to the
      gradient VECTOR. Needs the Riesz map / `InnerProductSpace.toDual` identification made explicit for
      this functional — not yet assembled in kernel-checkable form here.

  (2) **EXPLICIT SU(2) ≅ S³ / QUATERNIONIC EMBEDDING + VECTOR-FIELD INVARIANCE** — the explicit
      identification of SU(2) with S³ (quaternionic), and invariance of the relevant vector field under
      it. WITHOUT this, general 2×2 unit-norm (Frobenius-1) matrices are NOT SU(2): a Frobenius-unit 2×2
      matrix need not be unitary. Targets 4's projection is onto the GENERIC unit sphere; identifying that
      sphere with SU(2) (as S³, quaternionic) and checking the vector field is invariant is this bridge.

  (3) **INDUCED-METRIC EQUIVALENCE TO INTRINSIC LOHE FLOW** — that the projected flow under the induced
      (submanifold) metric equals the intrinsic Lohe flow. For the isometric embedding `S³ ↪ ℂ²` (round
      metric) [resp. `SU(2) ↪ ℂ^{2×2}`, bi-invariant / Frobenius], the induced-metric (Riemannian)
      gradient of `H_G|_{S³}` equals the tangential ambient gradient `tangentProj z (∇_amb H_G)`, and the
      resulting flow equals the intrinsic Lohe flow.

All three are standard differential geometry / functional analysis, but a zero-sorry Lean proof needs the
Riesz + Riemannian-submanifold gradient API (`gradient` w.r.t. an induced metric, `Submanifold`/`Manifold`
differential-geometry stack) that Mathlib does NOT carry at this pin — the very Lie-group/Riemannian-
gradient gap the flat-ambient route is built to avoid. Precise obstruction: there is no
`HasGradientAt`/`gradient` for a function restricted to an embedded Riemannian submanifold, so the
intrinsic side of bridge (3) is not expressible in kernel-checkable form yet. Targets 1–4 stand
independently: they root the abelian sector EXACTLY (Target 2) and provide the flat-ambient generic
unit-sphere descent operator (Targets 3+4); the three bridges upgrade "generic constrained descent" to
"IS the intrinsic Lohe flow on SU(2)", and are the named open nodes of this capstone. -/

/-! ### Node records — Rung 0 (mother primitive). -/

def node_motherEnergy_u1_eq_kuramoto : NodeMeta :=
  { decl := ``motherEnergy_u1_eq_kuramoto, rung := 0, kind := .proven, root := .rooted,
    title := "MOTHER PRIMITIVE — HEADLINE: Kuramoto IS the U(1) restriction of the mother energy H_G = −∑ K_ij Re Tr(UᵢᴴRᵢⱼUⱼ). At d=1, Uₖ=e^{iθₖ}, R=1, motherEnergy = kuramotoEnergy EXACTLY (via frozen matrixBond_scalar_eq_cos) — a specialization, not a sibling",
    paper := "MOTHER_PRIMITIVE_2026-07-21.md §1 (C1); load-bearing kuramotoEnergy + matrixBond_scalar_eq_cos" }

def node_motherEnergy_bond_symm : NodeMeta :=
  { decl := ``motherEnergy_bond_symm, rung := 0, kind := .proven, root := .mathematics,
    title := "MOTHER PRIMITIVE — reciprocal bond symmetry / EP ingredient: a reciprocal connection Rⱼᵢ=Rᵢⱼᴴ makes the mother-energy bond i↔j symmetric (lifts frozen matrixBond_reciprocal to the flat-ambient mother primitive) — an ingredient of EP-legality, not a proof of it",
    paper := "MOTHER_PRIMITIVE_2026-07-21.md §4; roots on matrixBond_reciprocal" }

def node_bondReTr_hasFDerivAt : NodeMeta :=
  { decl := ``bondReTr_hasFDerivAt, rung := 0, kind := .proven, root := .mathematics,
    title := "MOTHER PRIMITIVE — THE MATHLIB DODGE: the ambient bond U↦Re Tr(UᴴRV) is ℝ-linear on the FLAT matrix space, so its DIFFERENTIAL is an ordinary Fréchet fderiv (= its own linear map bondReLin), NO Lie-group Riemannian gradient invoked (this is the differential, NOT the gradient vector — Riesz step is deferred bridge 1)",
    paper := "MOTHER_PRIMITIVE_2026-07-21.md §4 (C3)" }

def node_tangentProj_tangent : NodeMeta :=
  { decl := ``tangentProj_tangent, rung := 0, kind := .proven, root := .mathematics,
    title := "MOTHER PRIMITIVE — generic unit-sphere tangent projection (a): P_z g = g − ⟪g,z⟫z lands in the unit-norm constraint tangent space (⟪P_z g,z⟫=0) — the generic flat-space projection; identification with intrinsic SU(2)/Lohe descent is deferred (bridges 2 & 3)",
    paper := "MOTHER_PRIMITIVE_2026-07-21.md §4 (C3), tangent projection" }

def node_tangentProj_idem : NodeMeta :=
  { decl := ``tangentProj_idem, rung := 0, kind := .proven, root := .mathematics,
    title := "MOTHER PRIMITIVE — generic unit-sphere tangent projection (b): P_z is idempotent (P_z∘P_z = P_z) — with (a) certifies it as the orthogonal projection onto the generic unit-sphere constraint tangent space (SU(2)/Lohe identification deferred, bridges 2 & 3)",
    paper := "MOTHER_PRIMITIVE_2026-07-21.md §4 (C3), tangent projection" }

end Foundation.Rung0
