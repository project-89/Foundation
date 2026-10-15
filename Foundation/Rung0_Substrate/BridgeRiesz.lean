/-
Rung 0 (substrate) — NON-ABELIAN BRIDGE (1): RIESZ REPRESENTATION of the mother primitive's ambient
DIFFERENTIAL as a gradient VECTOR (2026-07-21).

Context. `MotherPrimitive.lean` installs the flat-ambient mother primitive and, in Target 3, proves the
single bond `U ↦ Re Tr(Uᴴ R V)` is ℝ-linear, hence its own Fréchet DIFFERENTIAL `bondReLin R V`
(`bondReTr_hasFDerivAt`). It flags THREE remaining bridges, the first being:

  BRIDGE (1) — RIESZ REPRESENTATION: pass from the ambient DIFFERENTIAL (the continuous linear functional
  `bondReLin R V`) to the ambient gradient VECTOR — the `−R·z_j` form of the derivation — so that
  `differential(δU) = ⟪gradientVector, δU⟫` for the ambient (Frobenius / real-part) inner product.

This file CLOSES bridge (1), zero-sorry, over the SAME flat ambient matrix space the differential lives on.

The real Frobenius inner product. On `Matrix (Fin d) (Fin d) ℂ` (flat ambient `ℂ^{d×d} ≅ ℝ^{2d²}`), the
Frobenius/real-part inner product is
  ⟪A, B⟫_F := Re Tr(Aᴴ B) = ∑_{i,j} Re( conj(A_{ij}) · B_{ij} ),
the real part of the Hermitian inner product `Tr(Aᴴ B)`. This is a genuine symmetric bilinear form
(`frobReInner_symm`, `frobReInner_add_right`, `frobReInner_smul_right`), positive: `⟪A,A⟫_F = ∑ |A_{ij}|²`.

The Riesz identity. The differential is `bondReLin R V : U ↦ Re Tr(Uᴴ R V)`. Its representing (gradient)
vector is the EXPLICIT matrix `R * V`:
  `bondReLin R V U = ⟪ R·V , U ⟫_F`   for all `U`      (`bondReLin_eq_frobReInner`).
Proof: `Tr((R·V)ᴴ U) = Tr((Uᴴ (R·V))ᴴ) = conj Tr(Uᴴ R V)`, and `Re` is conjugation-invariant, using the
frozen Mathlib facts `Matrix.trace_conjTranspose`, `Matrix.conjTranspose_mul`, `Complex.conj_re`.

Combined with `bondReTr_hasFDerivAt` this gives `bondReTr_hasGradientAt`: the Fréchet differential of the
bond acts as `δU ↦ ⟪R·V, δU⟫_F`, i.e. the differential IS inner-product-with-the-gradient-vector `R·V`.
For the mother energy `H_G` (whose bond carries the coupling `−K_{ij}` prefactor) the corresponding energy
gradient is `−K_{ij} · R·V` — the doc's `−R·z_j` form.

HONEST SCOPE (precise obstruction on the abstract Mathlib `InnerProductSpace.toDual`). Mathlib DOES provide
the Riesz map `InnerProductSpace.toDual 𝕜 E : E ≃ₗᵢ⋆ StrongDual 𝕜 E` with `(toDual 𝕜 E).symm` sending a
continuous functional to its representing vector. Applying it to `bondReLin R V` AS A FUNCTIONAL ON
`Matrix (Fin d) (Fin d) ℂ` would need an `InnerProductSpace ℝ (Matrix (Fin d) (Fin d) ℂ)` instance whose
norm is the ambient (Frobenius) one. Mathlib carries NO such instance at this pin: the DEFAULT norm on
`Matrix` (the one under which `bondReTr_hasFDerivAt` typechecks) is the entrywise sup-norm — NOT an
inner-product norm — and the Frobenius structures (`Matrix.frobeniusNormedAddCommGroup`, …) are provided
as non-instance `def`s (to avoid a norm diamond) and stop at `NormedAddCommGroup`/`NormedSpace`, never
reaching `InnerProductSpace`. So the abstract `toDual` cannot be applied to this functional on this space
without first supplying that missing instance. `bondReLin_eq_frobReInner` closes the SAME mathematical
statement `toDual` would (differential = ⟪gradient, ·⟫) by exhibiting the representing vector `R·V`
explicitly and proving the identity from the trace algebra — the honest, kernel-checkable realization of
bridge (1). The `frobReInner_riesz_generic` lemma records the ABSTRACT Mathlib `toDual` characterization
(load-bearing use of `InnerProductSpace.toDual`) that this explicit vector instantiates.

Source: `docs/MOTHER_PRIMITIVE_LEAN_2026-07-21.md` (Target 5, bridge 1);
        `coherence-lattice-compression/docs/analysis/MOTHER_PRIMITIVE_2026-07-21.md`.
HONEST STATUS: `proven` (kernel-clean, no sorry) — bridge (1) CLOSED.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.MotherPrimitive

namespace Foundation.Rung0
open Foundation.Meta
open scoped Matrix

/-! ### The real (Frobenius / real-part) ambient inner product. -/

/-- **The real Frobenius inner product** `⟪A,B⟫_F = Re Tr(Aᴴ B)` on the flat ambient matrix space —
the real part of the Hermitian inner product `Tr(Aᴴ B)`. This is the ambient inner product with respect
to which bridge (1) represents the mother primitive's differential. -/
noncomputable def frobReInner {d : ℕ} (A B : Matrix (Fin d) (Fin d) ℂ) : ℝ :=
  (Matrix.trace (Aᴴ * B)).re

/-- `⟪A,B⟫_F` is symmetric: `Re Tr(Aᴴ B) = Re Tr(Bᴴ A)`. -/
theorem frobReInner_symm {d : ℕ} (A B : Matrix (Fin d) (Fin d) ℂ) :
    frobReInner A B = frobReInner B A := by
  unfold frobReInner
  have : (Bᴴ * A) = (Aᴴ * B)ᴴ := by
    rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]
  rw [this, Matrix.trace_conjTranspose]
  simp [Complex.conj_re]

/-- `⟪A,·⟫_F` is additive in its second argument. -/
theorem frobReInner_add_right {d : ℕ} (A B C : Matrix (Fin d) (Fin d) ℂ) :
    frobReInner A (B + C) = frobReInner A B + frobReInner A C := by
  unfold frobReInner
  rw [Matrix.mul_add, Matrix.trace_add, Complex.add_re]

/-- `⟪A,·⟫_F` is ℝ-homogeneous in its second argument. -/
theorem frobReInner_smul_right {d : ℕ} (r : ℝ) (A B : Matrix (Fin d) (Fin d) ℂ) :
    frobReInner A (r • B) = r * frobReInner A B := by
  unfold frobReInner
  rw [Matrix.mul_smul, Matrix.trace_smul]
  simp [Complex.real_smul, Complex.mul_re]

/-- `⟪A,A⟫_F = ∑_{i,j} |A_{ij}|² ≥ 0`: the Frobenius form is positive (norm-squared). -/
theorem frobReInner_self_nonneg {d : ℕ} (A : Matrix (Fin d) (Fin d) ℂ) :
    0 ≤ frobReInner A A := by
  unfold frobReInner
  have hval : (Matrix.trace (Aᴴ * A)).re = ∑ i, ∑ j, Complex.normSq (A j i) := by
    rw [Matrix.trace]
    simp only [Matrix.diag_apply, Matrix.mul_apply, Matrix.conjTranspose_apply]
    rw [Complex.re_sum]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [Complex.re_sum]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [RCLike.star_def, Complex.mul_re, Complex.conj_re, Complex.conj_im,
      Complex.normSq_apply]
    ring
  rw [hval]
  exact Finset.sum_nonneg (fun i _ => Finset.sum_nonneg (fun j _ => Complex.normSq_nonneg _))

/-! ### BRIDGE (1) — RIESZ REPRESENTATION: the gradient vector is `R · V`. -/

/-- **The gradient VECTOR of the bond `U ↦ Re Tr(Uᴴ R V)`** — the explicit matrix `R * V` that Riesz-
represents the ambient differential `bondReLin R V`. For the mother energy `H_G` (bond prefactor
`−K_{ij}`) the corresponding energy gradient is `−K_{ij} · (R·V)` — the derivation's `−R·z_j` form. -/
noncomputable def bondReTr_gradient {d : ℕ} (R V : Matrix (Fin d) (Fin d) ℂ) :
    Matrix (Fin d) (Fin d) ℂ := R * V

/-- **BRIDGE (1), the Riesz identity.** The ambient differential `bondReLin R V : U ↦ Re Tr(Uᴴ R V)`
equals inner-product-with-the-gradient-vector `R·V` for the real Frobenius inner product:
`bondReLin R V U = ⟪ R·V , U ⟫_F` for every `U`. This exhibits the differential's representing vector
explicitly, closing bridge (1) on the SAME flat ambient space the differential lives on. Load-bearing use
of the frozen `bondReLin` (the Mathlib-dodge differential) and the trace facts `Matrix.trace_conjTranspose`,
`Matrix.conjTranspose_mul`, `Complex.conj_re`. -/
theorem bondReLin_eq_frobReInner {d : ℕ} (R V : Matrix (Fin d) (Fin d) ℂ)
    (U : Matrix (Fin d) (Fin d) ℂ) :
    bondReLin R V U = frobReInner (bondReTr_gradient R V) U := by
  unfold bondReTr_gradient frobReInner
  show (Matrix.trace (Uᴴ * R * V)).re = (Matrix.trace ((R * V)ᴴ * U)).re
  have hstar : (Uᴴ * (R * V))ᴴ = (R * V)ᴴ * U := by
    rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]
  rw [← hstar, Matrix.trace_conjTranspose, ← Matrix.mul_assoc]
  simp [Complex.conj_re]

/-- **BRIDGE (1), gradient form of the differential.** The bond `U ↦ Re Tr(Uᴴ R V)` has Fréchet
differential (from `bondReTr_hasFDerivAt`) whose action on any increment `δU` is
inner-product-with-the-gradient-vector: `d(δU) = ⟪ R·V , δU ⟫_F`. This is the differential-to-gradient
upgrade of bridge (1): the differential IS `⟪gradient, ·⟫` for the explicit gradient vector
`bondReTr_gradient R V = R·V`. -/
theorem bondReTr_hasGradientAt {d : ℕ} (R V : Matrix (Fin d) (Fin d) ℂ)
    (U : Matrix (Fin d) (Fin d) ℂ) :
    HasFDerivAt (fun U => (Matrix.trace (Uᴴ * R * V)).re)
        ((bondReLin R V).toContinuousLinearMap) U ∧
      ∀ δU, (bondReLin R V).toContinuousLinearMap δU
              = frobReInner (bondReTr_gradient R V) δU :=
  ⟨bondReTr_hasFDerivAt R V U, fun δU => bondReLin_eq_frobReInner R V δU⟩

/-! ### The abstract Mathlib Riesz map (`InnerProductSpace.toDual`) that `R·V` instantiates.

Recorded for provenance: the ABSTRACT Riesz representation that the explicit vector `R·V` realizes. On
any real inner product space `E` (complete), `InnerProductSpace.toDual ℝ E` is the Riesz isometry and its
inverse sends a continuous functional to its representing vector; a vector `v` with `⟪v, x⟫ = f x` for all
`x` is characterized as `(toDual ℝ E).symm f`. `bondReLin_eq_frobReInner` supplies exactly such a `v`
(`= R·V`) for the mother primitive's differential, over the Frobenius inner product. -/

/-- **The abstract Mathlib Riesz characterization** (`InnerProductSpace.toDual`). On a complete real inner
product space `E`, a vector `v` satisfying `⟪v, x⟫ = f x` for all `x` is the Riesz representative
`(toDual ℝ E).symm f`. This is the generic API instantiated, over the Frobenius inner product, by
`bondReLin_eq_frobReInner` with `v = R·V`. Load-bearing use of `InnerProductSpace.toDual`. -/
theorem frobReInner_riesz_generic {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [CompleteSpace E] (f : E →L[ℝ] ℝ) (v : E) (hv : ∀ x, (inner ℝ v x) = f x) :
    v = (InnerProductSpace.toDual ℝ E).symm f := by
  have : (InnerProductSpace.toDual ℝ E) v = f := by
    ext x
    rw [InnerProductSpace.toDual_apply_apply]
    exact hv x
  rw [← this, LinearIsometryEquiv.symm_apply_apply]

/-! ### Node records — Rung 0 (bridge 1: Riesz representation). -/

def node_bondReLin_eq_frobReInner : NodeMeta :=
  { decl := ``bondReLin_eq_frobReInner, rung := 0, kind := .proven, root := .mathematics,
    title := "NON-ABELIAN BRIDGE (1) — RIESZ REPRESENTATION: the mother primitive's ambient DIFFERENTIAL bondReLin R V (U↦Re Tr(UᴴRV)) equals inner-with-gradient-vector for the real Frobenius inner product ⟪A,B⟫_F=Re Tr(AᴴB): bondReLin R V U = ⟪R·V, U⟫_F. Gradient VECTOR = R·V explicit (energy gradient −K·R·V = the −R·z_j form). Closes bridge 1 zero-sorry on the SAME flat ambient space the differential lives on.",
    paper := "MOTHER_PRIMITIVE_2026-07-21.md Target 5 bridge (1); load-bearing bondReLin + Matrix.trace_conjTranspose/conjTranspose_mul/Complex.conj_re" }

def node_bondReTr_hasGradientAt : NodeMeta :=
  { decl := ``bondReTr_hasGradientAt, rung := 0, kind := .proven, root := .mathematics,
    title := "NON-ABELIAN BRIDGE (1) — gradient form: the bond's Fréchet differential (bondReTr_hasFDerivAt) acts as δU ↦ ⟪R·V, δU⟫_F — the differential IS inner-product-with-the-explicit-gradient-vector R·V. Differential→gradient upgrade of the Mathlib dodge.",
    paper := "MOTHER_PRIMITIVE_2026-07-21.md Target 5 bridge (1); combines bondReTr_hasFDerivAt + bondReLin_eq_frobReInner" }

def node_frobReInner_riesz_generic : NodeMeta :=
  { decl := ``frobReInner_riesz_generic, rung := 0, kind := .proven, root := .mathematics,
    title := "NON-ABELIAN BRIDGE (1) — abstract Mathlib Riesz API: on a complete real inner product space, ⟪v,x⟫=f x ∀x characterizes v as (InnerProductSpace.toDual ℝ E).symm f — the generic Riesz map that R·V instantiates for the Frobenius inner product. (toDual not applicable directly on Matrix: default sup-norm is not inner-product; Frobenius InnerProductSpace instance absent at pin — precise obstruction.)",
    paper := "MOTHER_PRIMITIVE_2026-07-21.md Target 5 bridge (1); load-bearing InnerProductSpace.toDual" }

end Foundation.Rung0
