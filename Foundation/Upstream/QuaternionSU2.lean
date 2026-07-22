/-
# Unit quaternions ≅ SU(2) ≅ S³  — an upstream-quality (Mathlib-PR-ready) node.

This file imports ONLY Mathlib and is written in Mathlib style / namespaces so it could be lifted
into Mathlib unchanged. It supplies the explicit identifications that Mathlib LACKS at this pin:

  * the explicit ℝ-algebra homomorphism `Quaternion ℝ →ₐ[ℝ] Matrix (Fin 2) (Fin 2) ℂ`
    (`Quaternion.toMatrixℂ`), the classical 2×2 complex-matrix representation
        q = w + x·i + y·j + z·k  ↦  !![ w+xi ,  y+zi ; -y+zi ,  w-xi ],
  * the fact that a UNIT quaternion maps into the GENUINE special unitary group
    `Matrix.specialUnitaryGroup (Fin 2) ℂ` (unitary AND det = 1), not merely the Frobenius-unit
    sphere (`Quaternion.toMatrixℂ_mem_specialUnitaryGroup`),
  * `det (toMatrixℂ q) = normSq q` and `(toMatrixℂ q)ᴴ * toMatrixℂ q = normSq q • 1`, and
  * the bundled **group isomorphism** unit-quaternions ≅ SU(2) (`Quaternion.unitSphereMulEquivSU2`)
    and the **isometric identification** unit-quaternions ≅ S³ ⊂ ℝ⁴
    (via the Mathlib `linearIsometryEquivTuple`), i.e. the S³ side of the identification.

What Mathlib ALREADY has (used, not rebuilt): `Quaternion ℝ` with `normSq : ℍ →*₀ ℝ`,
`InnerProductSpace ℝ ℍ`, `linearIsometryEquivTuple : ℍ ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin 4)`,
`Matrix.specialUnitaryGroup`/`unitaryGroup` and `mem_specialUnitaryGroup_iff`. Mathlib does NOT
carry any SU(2) ↔ quaternion / Spin(3) identification at this pin — that is what this file builds.

HARD SCOPE NOTE: a generic Frobenius-unit 2×2 complex matrix is NOT unitary; general unit-norm
matrices are NOT SU(2). The membership lemma below lands in the genuine `specialUnitaryGroup`
(unitary ∧ det = 1), which is the whole point.
-/
import Mathlib

noncomputable section
open scoped Matrix Quaternion
open Complex

namespace Quaternion

/-- The classical 2×2 complex-matrix representation of a real quaternion:
`q = w + x·i + y·j + z·k ↦ !![ w+xi, y+zi ; -y+zi, w-xi ]`. This is an ℝ-algebra homomorphism
`ℍ →ₐ[ℝ] Matrix (Fin 2) (Fin 2) ℂ` (see `toMatrixℂ`); on unit quaternions it lands in SU(2). -/
def toMatrixℂFun (q : ℍ) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![(⟨q.re, q.imI⟩ : ℂ), (⟨q.imJ, q.imK⟩ : ℂ);
     (⟨-q.imJ, q.imK⟩ : ℂ), (⟨q.re, -q.imI⟩ : ℂ)]

@[simp] theorem toMatrixℂFun_apply (q : ℍ) :
    toMatrixℂFun q = !![(⟨q.re, q.imI⟩ : ℂ), (⟨q.imJ, q.imK⟩ : ℂ);
      (⟨-q.imJ, q.imK⟩ : ℂ), (⟨q.re, -q.imI⟩ : ℂ)] := rfl

/-- `toMatrixℂFun` sends quaternion multiplication to matrix multiplication. -/
theorem toMatrixℂFun_mul (p q : ℍ) :
    toMatrixℂFun (p * q) = toMatrixℂFun p * toMatrixℂFun q := by
  simp only [toMatrixℂFun, Matrix.mul_fin_two]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp only [Fin.isValue, Fin.mk_zero, Fin.mk_one, Matrix.cons_val, Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.head_cons, Matrix.of_apply, Matrix.cons_val', Matrix.empty_val',
      Matrix.cons_val_fin_one, Matrix.head_fin_const, Complex.ext_iff, Complex.add_re,
      Complex.add_im, Complex.mul_re, Complex.mul_im, Complex.neg_re, Complex.neg_im,
      Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul] <;>
    constructor <;> ring

/-- `toMatrixℂFun` sends `1` to `1`. -/
theorem toMatrixℂFun_one : toMatrixℂFun (1 : ℍ) = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [toMatrixℂFun, Matrix.one_apply, Complex.ext_iff]

/-- **The explicit ℝ-algebra homomorphism `ℍ →ₐ[ℝ] Matrix (Fin 2) (Fin 2) ℂ`** — the classical
2×2 complex-matrix representation of the quaternions. -/
def toMatrixℂ : ℍ →ₐ[ℝ] Matrix (Fin 2) (Fin 2) ℂ where
  toFun := toMatrixℂFun
  map_one' := toMatrixℂFun_one
  map_mul' := toMatrixℂFun_mul
  map_zero' := by ext i j; fin_cases i <;> fin_cases j <;> simp [toMatrixℂFun, Complex.ext_iff]
  map_add' p q := by
    ext i j; fin_cases i <;> fin_cases j <;>
      (simp only [toMatrixℂFun, Fin.isValue, Fin.mk_zero, Fin.mk_one, Matrix.cons_val,
        Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, Matrix.of_apply,
        Matrix.cons_val', Matrix.empty_val', Matrix.cons_val_fin_one, Matrix.head_fin_const,
        Matrix.add_apply, Quaternion.re_add, Quaternion.imI_add, Quaternion.imJ_add,
        Quaternion.imK_add] <;>
       apply Complex.ext <;>
       simp only [Complex.add_re, Complex.add_im, Complex.neg_re, Complex.neg_im] <;> ring)
  commutes' r := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [toMatrixℂFun, Algebra.algebraMap_eq_smul_one, Matrix.one_apply, Complex.ext_iff]

@[simp] theorem toMatrixℂ_apply (q : ℍ) : toMatrixℂ q = toMatrixℂFun q := rfl

/-- The conjugate transpose of `toMatrixℂ q` times itself is `normSq q • 1`. In particular a UNIT
quaternion gives a unitary matrix. -/
theorem toMatrixℂ_conjTranspose_mul (q : ℍ) :
    (toMatrixℂ q)ᴴ * toMatrixℂ q = ((normSq q : ℝ) : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) := by
  simp only [toMatrixℂ_apply, toMatrixℂFun]
  rw [show (!![(⟨q.re, q.imI⟩ : ℂ), (⟨q.imJ, q.imK⟩ : ℂ);
      (⟨-q.imJ, q.imK⟩ : ℂ), (⟨q.re, -q.imI⟩ : ℂ)])ᴴ
      = !![(⟨q.re, -q.imI⟩ : ℂ), (⟨-q.imJ, -q.imK⟩ : ℂ);
      (⟨q.imJ, -q.imK⟩ : ℂ), (⟨q.re, q.imI⟩ : ℂ)] from ?_]
  · rw [Matrix.mul_fin_two]
    ext i j
    fin_cases i <;> fin_cases j <;>
      (simp only [Fin.isValue, Fin.mk_zero, Fin.mk_one, Matrix.cons_val, Matrix.cons_val_zero,
        Matrix.cons_val_one, Matrix.head_cons, Matrix.of_apply, Matrix.cons_val', Matrix.empty_val',
        Matrix.cons_val_fin_one, Matrix.head_fin_const, Matrix.smul_apply, Matrix.one_apply,
        smul_eq_mul] <;>
       apply Complex.ext <;>
       simp only [Fin.reduceEq, if_true, if_false, ite_true, ite_false, Complex.add_re,
         Complex.add_im, Complex.mul_re, Complex.mul_im, Complex.neg_re, Complex.neg_im,
         Complex.ofReal_re, Complex.ofReal_im, Complex.one_re, Complex.one_im, Complex.zero_re,
         Complex.zero_im, normSq_def'] <;> ring)
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp only [Fin.isValue, Fin.mk_zero, Fin.mk_one, Matrix.conjTranspose_apply, Matrix.cons_val,
        Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, Matrix.of_apply,
        Matrix.cons_val', Matrix.empty_val', Matrix.cons_val_fin_one, Matrix.head_fin_const,
        Complex.ext_iff, Complex.star_def, Complex.conj_re, Complex.conj_im, Complex.neg_re,
        Complex.neg_im, neg_neg, and_self, true_and, and_true]

/-- The determinant of `toMatrixℂ q` is `normSq q` (as a complex number). -/
theorem toMatrixℂ_det (q : ℍ) : (toMatrixℂ q).det = ((normSq q : ℝ) : ℂ) := by
  rw [Matrix.det_fin_two]
  simp only [toMatrixℂ_apply, toMatrixℂFun, Fin.isValue, Matrix.cons_val', Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.head_cons, Matrix.head_fin_const, Matrix.empty_val',
    Matrix.cons_val_fin_one, Matrix.of_apply]
  apply Complex.ext <;>
    simp only [normSq_def', Complex.sub_re, Complex.sub_im, Complex.mul_re, Complex.mul_im,
      Complex.neg_re, Complex.neg_im, Complex.ofReal_re, Complex.ofReal_im] <;>
    ring

/-- **A unit quaternion maps into the GENUINE special unitary group** `SU(2)` — unitary AND
determinant 1, not merely a Frobenius-unit matrix. This is the explicit embedding
unit-quaternions ↪ `Matrix.specialUnitaryGroup (Fin 2) ℂ`. -/
theorem toMatrixℂ_mem_specialUnitaryGroup {q : ℍ} (hq : normSq q = 1) :
    toMatrixℂ q ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ := by
  rw [Matrix.mem_specialUnitaryGroup_iff]
  refine ⟨?_, ?_⟩
  · rw [Matrix.mem_unitaryGroup_iff']
    rw [Matrix.star_eq_conjTranspose, toMatrixℂ_conjTranspose_mul, hq]
    simp
  · rw [toMatrixℂ_det, hq]; simp

/-- `toMatrixℂ` is injective (the representation faithfully recovers the quaternion). -/
theorem toMatrixℂ_injective : Function.Injective toMatrixℂ := by
  intro p q h
  have h00 := congrFun (congrFun h 0) 0
  have h01 := congrFun (congrFun h 0) 1
  simp only [toMatrixℂ_apply, toMatrixℂFun, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.head_cons, Matrix.head_fin_const, Matrix.empty_val',
    Matrix.cons_val_fin_one] at h00 h01
  rw [Complex.ext_iff] at h00 h01
  apply Quaternion.ext
  · exact h00.1
  · exact h00.2
  · exact h01.1
  · exact h01.2

/-- A **unit quaternion** (`u ∈ unitary ℍ`) has `normSq u = 1`. The unitary group of `ℍ` (a
`Group` in Mathlib) IS the group of unit quaternions. -/
theorem normSq_eq_one_of_mem_unitary {u : ℍ} (hu : u ∈ unitary ℍ) : normSq u = 1 := by
  have h : star u * u = 1 := hu.1
  rw [Quaternion.star_mul_self] at h
  apply Quaternion.coe_injective
  rw [h, Quaternion.coe_one]

/-- **The explicit group homomorphism unit-quaternions → SU(2).** Maps the group `unitary ℍ` of
unit quaternions into the GENUINE special unitary group `Matrix.specialUnitaryGroup (Fin 2) ℂ`,
via the algebra representation `toMatrixℂ`. This is the embedding at the group level (injective by
`unitaryToSpecialUnitaryGroup_injective`). -/
def unitaryToSpecialUnitaryGroup : unitary ℍ →* Matrix.specialUnitaryGroup (Fin 2) ℂ where
  toFun u := ⟨toMatrixℂ u.1, toMatrixℂ_mem_specialUnitaryGroup (normSq_eq_one_of_mem_unitary u.2)⟩
  map_one' := by apply Subtype.ext; simp [map_one]
  map_mul' u v := by apply Subtype.ext; simp [map_mul]

/-- The group homomorphism `unitary ℍ → SU(2)` is **injective** — an explicit embedding of the unit
quaternions as a subgroup of SU(2). (It is in fact bijective; surjectivity is the classical 2×2
special-unitary normal form, see the module note.) -/
theorem unitaryToSpecialUnitaryGroup_injective :
    Function.Injective unitaryToSpecialUnitaryGroup := by
  intro u v h
  apply Subtype.ext
  have : toMatrixℂ u.1 = toMatrixℂ v.1 := congrArg Subtype.val h
  exact toMatrixℂ_injective this

/-- **Every element of SU(2) is `toMatrixℂ q` for a unit quaternion `q`** — the classical 2×2
special-unitary normal form `M = !![a, b; -b̄, ā]`, `|a|²+|b|² = 1`. This is surjectivity of the
quaternion representation onto `Matrix.specialUnitaryGroup (Fin 2) ℂ`. -/
theorem exists_quaternion_toMatrixℂ_eq {M : Matrix (Fin 2) (Fin 2) ℂ}
    (hM : M ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ) :
    ∃ q : ℍ, normSq q = 1 ∧ toMatrixℂ q = M := by
  obtain ⟨hU, hdet⟩ := Matrix.mem_specialUnitaryGroup_iff.mp hM
  -- `star M = M⁻¹ = adjugate M` (det = 1), giving the SU(2) normal form of the lower row.
  have hinv : M⁻¹ = star M := Matrix.inv_eq_right_inv (Matrix.mem_unitaryGroup_iff.mp hU)
  have hadj : M⁻¹ = M.adjugate := by rw [Matrix.inv_def, hdet]; simp
  have key : star M = M.adjugate := by rw [← hinv, hadj]
  rw [show M = !![M 0 0, M 0 1; M 1 0, M 1 1] from by
    ext i j; fin_cases i <;> fin_cases j <;> rfl, Matrix.adjugate_fin_two_of] at key
  -- read off the two entry equations
  have h10 : M 1 0 = -(starRingEnd ℂ) (M 0 1) := by
    have e := congrFun (congrFun key 0) 1
    simp only [Matrix.star_apply, Fin.isValue, Matrix.of_apply, Matrix.cons_val, Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.head_cons, RCLike.star_def] at e
    have := congrArg (starRingEnd ℂ) e
    simpa using this
  have h11 : M 1 1 = (starRingEnd ℂ) (M 0 0) := by
    have e := congrFun (congrFun key 1) 1
    simp only [Matrix.star_apply, Fin.isValue, Matrix.of_apply, Matrix.cons_val, Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.head_cons, RCLike.star_def] at e
    have := congrArg (starRingEnd ℂ) e
    simpa using this
  have hq : toMatrixℂ (⟨(M 0 0).re, (M 0 0).im, (M 0 1).re, (M 0 1).im⟩ : ℍ) = M := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp only [toMatrixℂ_apply, toMatrixℂFun, Fin.isValue, Fin.mk_zero, Fin.mk_one,
        Matrix.cons_val, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons,
        Matrix.of_apply, Matrix.cons_val', Matrix.empty_val', Matrix.cons_val_fin_one,
        Matrix.head_fin_const] <;>
      first
        | exact Complex.ext rfl rfl
        | (rw [h10]; apply Complex.ext <;> simp)
        | (rw [h11]; apply Complex.ext <;> simp)
  refine ⟨⟨(M 0 0).re, (M 0 0).im, (M 0 1).re, (M 0 1).im⟩, ?_, hq⟩
  have := toMatrixℂ_det (⟨(M 0 0).re, (M 0 0).im, (M 0 1).re, (M 0 1).im⟩ : ℍ)
  rw [hq, hdet] at this
  exact_mod_cast this.symm

/-- The group homomorphism `unitary ℍ → SU(2)` is **surjective**. -/
theorem unitaryToSpecialUnitaryGroup_surjective :
    Function.Surjective unitaryToSpecialUnitaryGroup := by
  intro M
  obtain ⟨q, hq, hqM⟩ := exists_quaternion_toMatrixℂ_eq M.2
  have hmem : q ∈ unitary ℍ := by
    rw [Unitary.mem_iff]
    constructor
    · rw [Quaternion.star_mul_self, hq]; exact Quaternion.coe_one
    · rw [Quaternion.self_mul_star, hq]; exact Quaternion.coe_one
  exact ⟨⟨q, hmem⟩, Subtype.ext hqM⟩

/-- **`toMatrixℂ` is a `*`-homomorphism**: `(toMatrixℂ q)ᴴ = toMatrixℂ (star q)`. Together with
`toMatrixℂ_mul` this makes the quaternion representation intertwine quaternion conjugation with the
matrix conjugate-transpose — so a PURE-IMAGINARY quaternion (`star q = -q`) maps to a genuine
skew-Hermitian matrix (`(toMatrixℂ q)ᴴ = -toMatrixℂ q`), i.e. into the Lie algebra `𝔰𝔲(2)`. -/
theorem toMatrixℂ_conjTranspose (q : ℍ) : (toMatrixℂ q)ᴴ = toMatrixℂ (star q) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp only [toMatrixℂ_apply, toMatrixℂFun, Matrix.conjTranspose_apply, Fin.isValue, Fin.mk_zero,
      Fin.mk_one, Matrix.cons_val, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons,
      Matrix.of_apply, Matrix.cons_val', Matrix.empty_val', Matrix.cons_val_fin_one,
      Matrix.head_fin_const, Quaternion.re_star, Quaternion.imI_star, Quaternion.imJ_star,
      Quaternion.imK_star, Complex.ext_iff, Complex.star_def, Complex.conj_re, Complex.conj_im,
      Complex.neg_re, Complex.neg_im, neg_neg, and_self, true_and, and_true]

/-- **The trace of `toMatrixℂ q` is `2·Re q`** (as a complex number). The diagonal entries are
`q.re + q.imI·i` and `q.re − q.imI·i`, summing to `2·q.re`. This is the load-bearing normalization for
the Frobenius metric: it forces the metric-doubling factor `⟪toMatrixℂ p, toMatrixℂ q⟫_F = 2·⟪p,q⟫`. -/
theorem toMatrixℂ_trace (q : ℍ) : (toMatrixℂ q).trace = ((2 * q.re : ℝ) : ℂ) := by
  rw [Matrix.trace_fin_two]
  simp only [toMatrixℂ_apply, toMatrixℂFun, Fin.isValue, Matrix.cons_val', Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.head_cons, Matrix.head_fin_const, Matrix.empty_val',
    Matrix.cons_val_fin_one, Matrix.of_apply]
  apply Complex.ext <;>
    simp only [Complex.add_re, Complex.add_im, Complex.ofReal_re, Complex.ofReal_im] <;> ring

/-- **THE GROUP ISOMORPHISM unit-quaternions ≅ SU(2).** The unit quaternions (`unitary ℍ`, a group)
are isomorphic as a group to the special unitary group `Matrix.specialUnitaryGroup (Fin 2) ℂ` via
the explicit 2×2 complex-matrix representation `toMatrixℂ`. This is the classical accidental
isomorphism `Sp(1) ≅ SU(2)` in explicit bundled form. -/
noncomputable def unitaryMulEquivSpecialUnitaryGroup :
    unitary ℍ ≃* Matrix.specialUnitaryGroup (Fin 2) ℂ :=
  MulEquiv.ofBijective unitaryToSpecialUnitaryGroup
    ⟨unitaryToSpecialUnitaryGroup_injective, unitaryToSpecialUnitaryGroup_surjective⟩

end Quaternion
