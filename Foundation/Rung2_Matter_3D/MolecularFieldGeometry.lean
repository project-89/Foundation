/-
Rung 2 (matter / 3D) — 3D MOLECULAR FIELD GEOMETRY, CHIRAL ORIENTATION EQUIVARIANCE,
ION DIPOLE TRANSLATION INVARIANCE, AND SCHUR-PRODUCT MULTI-KERNEL FUSION.

This module formalizes five self-contained geometric, analytic, and linear-algebraic theorem
families governing 3D Gaussian molecular field overlaps, radial incompleteness and chiral
obstructions, signed tetrahedral volume equivariance, charged-ion electrostatic dipole moments,
and positive-semidefinite 2D ⊙ 3D multi-kernel fusion (`R3D v2`).

Notation convention: in prose below, `‖v‖₂²` denotes the Euclidean squared norm `sqNorm3 v`
on `ℝ³ = Fin 3 → ℝ` (distinct from Mathlib's sup-norm `‖·‖` on `Pi`), and `‖x - y‖₂²` denotes
`sqDist3 x y`.

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta only; zero `sorry`; all 50 headline
`theorem` declarations listed below are registered 1-to-1 with `NodeMeta` entries in §6; the 9
`lemma` helpers — `sqNorm3_nonneg`, `sqDist3_nonneg`, `sqNorm3_eq_dotProduct`, `sqDist3_comm`,
`sqDist3_self`, `sqDist3_neg_neg`, `sqDist3_translate`, `sqNorm3_orth_invariant`, and the public
integrability helper `integrable_gaussianField_mul` — are unregistered):

1. **Theorem Family 1 — Exact 3D Gaussian Molecular Field Product Identity, Bochner Overlap
   Integral, `E(3)` Invariance, ROCS/EON Similarity Bounds, and PSD Gram Kernels:**
   - `sqDist3_orth_translate_invariant` (Theorem 1-0):
     For every `R ∈ Matrix.orthogonalGroup (Fin 3) ℝ` (full `O(3)`) and `t : Fin 3 → ℝ`,
     `sqDist3 (R *ᵥ x + t) (R *ᵥ y + t) = sqDist3 x y`.
   - `gaussian_product_factorization_R3`:
     For `0 < α`, `0 < β`, and `r, x, y : Fin 3 → ℝ`, exact Gaussian product completion-of-squares:
       `exp(-α ‖r - x‖₂²) * exp(-β ‖r - y‖₂²)
         = exp(-(α β / (α + β)) ‖x - y‖₂²) * exp(-(α + β) ‖r - (α x + β y) / (α + β)‖₂²)`.
   - `gaussianPairOverlap_eq_integral` & `gaussianFieldOverlap_eq_integral`:
     Exact 3D Lebesgue/Bochner integral evaluation over `Fin 3 → ℝ` (`MeasureTheory.volume`):
       `∫ r, exp(-α ‖r - x‖₂²) * exp(-β ‖r - y‖₂²) = √((π / (α + β))³) * exp(-(α β / (α + β)) ‖x - y‖₂²)`
     (for `0 < α, 0 < β`), and for finite multi-atom weighted Gaussian fields
     `gaussianField x w α r = ∑ i, w_i exp(-α_i ‖r - x_i‖₂²)` with `∀ i, 0 < α i`, `∀ j, 0 < β j`,
     and arbitrary signed real weights `w_i, v_j ∈ ℝ`:
       `∫ r, gaussianField x w α r * gaussianField y v β r = gaussianFieldOverlap x w α y v β`
     (backed by the unregistered public `lemma integrable_gaussianField_mul`).
   - `gaussianFieldOverlap_E3_invariant` & `gaussianFieldOverlap_symm`:
     Simultaneous rigid motion `(R *ᵥ x_i + t, R *ᵥ y_j + t)` for any `R ∈ O(3)`, `t ∈ ℝ³` leaves
     `gaussianFieldOverlap` identically invariant, and `gaussianFieldOverlap` is symmetric.
   - `gaussianFieldOverlap_self_nonneg`, `gaussianFieldOverlap_nonneg`,
     `gaussianFieldOverlap_self_pos_of_pos_weights`, `gaussianFieldOverlap_cauchy_schwarz`, and
     `gaussianFieldOverlap_gram_posSemidef`:
     Nonnegativity of self-overlap for arbitrary signed weights (`α_i > 0`), nonnegativity of
     cross-overlap for nonnegative weights (`w_i, v_j ≥ 0`), strict positivity of self-overlap when
     `w ≥ 0` has at least one strictly positive atom weight, exact Cauchy–Schwarz inequality
     `O(A, B)² ≤ O(A, A) * O(B, B)`, and `PosSemidef` of the fixed-frame multi-molecule overlap
     Gram matrix for arbitrary unequal positive Gaussian widths and arbitrary signed weights.
   - `tanimoto_signed_bounds`, `tanimoto_bounds`, `tanimoto_self`, `tanimoto_neg_self`,
     `carbo_bounds`, `carbo_self`, `hodgkin_bounds`, and `tanimoto_le_hodgkin_le_carbo`:
     For real numbers satisfying Cauchy–Schwarz `ab² ≤ aa * bb`:
     - Under `0 ≤ aa, 0 ≤ bb, 0 < aa + bb`, proves `0 < aa + bb - ab`, exact range
       `-1/3 ≤ tanimotoIndex aa bb ab ≤ 1`, with BOTH endpoints characterized iff:
       `tanimotoIndex aa bb ab = 1 ↔ aa = bb ∧ ab = aa` and
       `tanimotoIndex aa bb ab = -1/3 ↔ aa = bb ∧ ab = -aa` (attained at `tanimoto_self` and
       `tanimoto_neg_self` for `0 < aa`), and `[0, 1]` when `0 ≤ ab`;
     - Carbo range `[-1, 1]` (`0 < aa, 0 < bb`), Hodgkin range `[-1, 1]` (`0 < aa + bb`, and
       `[0, 1]` when `0 ≤ ab`), and ordering chain `0 ≤ Tanimoto ≤ Hodgkin ≤ Carbo ≤ 1` when
       `0 < aa, 0 < bb, 0 ≤ ab`.
   - `gaussianFieldOverlap_tanimoto_bounds`, `gaussianFieldOverlap_carbo_hodgkin_bounds`, and
     `gaussianFieldOverlap_eon_neg_third_witness`:
     Direct bridge theorems applying the Tanimoto, Carbo, and Hodgkin bounds (and ordering chain)
     directly to `gaussianFieldOverlap` via `gaussianFieldOverlap_cauchy_schwarz`, plus an explicit
     3D Gaussian-field witness attaining the lower bound `tanimotoIndex = -1/3` (opposite-charge
     identical-geometry fields) and upper bound `1`.
   - `gram_posSemidef`:
     For any finite empirical feature map `φ : Fin N → Fin M → ℝ`, the discrete fixed-frame
     empirical Gram matrix `G i j = ∑ m, φ i m * φ j m` is `PosSemidef`.

2. **Theorem Family 2 — 2-Point Radial Incompleteness (Central-Inversion Blindness) & Typed
   3-Point Pharmacophore Separation:**
   - `weighted_pairwise_sqDist3_reflection_invariant` &
     `pairwise_sqDist3_functional_reflection_invariant`:
     For any `N : ℕ`, `x : Fin N → (Fin 3 → ℝ)`, and any pair-dependent radial kernel
     `g : Fin N → Fin N → ℝ → ℝ` (and as a special case any pair-independent `f : ℝ → ℝ`),
     central spatial inversion `x ↦ -x` (`-I₃ ∈ O(3), det = -1`) leaves
     `∑ i, ∑ j, g i j (sqDist3 (x i) (x j))` identically unchanged.
   - `chiral_tetrahedron_debye_blind_witness`:
     Explicit **labeled (ordered-tuple)** chiral witness `tet0 = (0, e₀, e₁, e₂)` vs `-tet0`:
     identical pairwise `sqDist3`, identical value under EVERY pair-dependent 2-point radial
     functional `g : Fin 4 → Fin 4 → ℝ → ℝ` (and every `f : ℝ → ℝ`), opposite nonzero signed
     orientation determinants `signedTetVol tet0 = 1` vs `-1`, and NO label-preserving proper rigid
     motion `(R ∈ O(3), R.det = 1, t ∈ ℝ³)` maps `tet0` to `-tet0`.
     *(Note: as an unlabeled shape, `tet0` has `C₃ᵥ` symmetry (not formalized); the genuine
     unlabeled / permutation-invariant `SE(3)` chirality obstruction is
     `scalene_chiral_tetrahedron_unlabeled_SE3_obstruction` in Family 3.)*
   - `untyped_vs_typed_pharmacophore_triangle_witness`:
     Explicit 3-point scalene pharmacophore geometry `pharmTri = ((0,0,0), (1,0,0), (0,2,0))` with
     distinct chemical-type labelings `pharmLbl₁ = ![0, 1, 2]` vs `pharmLbl₂ = ![0, 2, 1]`:
     reindexing into canonical type order (`tri₂ := pharmTri ∘ swap 1 2 ≠ pharmTri`) preserves all
     untyped 2-point functionals `∑ i, ∑ j, f (sqDist3 ...)`, while the typed `(0, 1)` pair squared
     distance strictly separates the two labelings (`1` vs `4`) and no `E(3)` rigid motion
     `(R ∈ O(3), t ∈ ℝ³)` maps `(pharmTri, pharmLbl₁)` to `(pharmTri, pharmLbl₂)` preserving types.

3. **Theorem Family 3 — Exact `SE(3)` Signed-Volume Equivariance, Racemate Mirror Cancellation
   (`D5b`), and Unlabeled `SE(3)` Chirality Obstruction:**
   - `signedTetVol_translate`, `signedTetVol_mulVec`, and `signedTetVol_affine`:
     `signedTetVol (fun k => R *ᵥ x k + t) = R.det * signedTetVol x` for ALL
     `R : Matrix (Fin 3) (Fin 3) ℝ` (every `3 × 3` matrix, including singular and non-orthogonal
     matrices) and `t : Fin 3 → ℝ`.
   - `orth_det_eq_one_or_neg_one`, `signedTetVol_SO3_invariant`, `signedTetVol_SE3_invariant`,
     `signedTetVol_improper_O3_neg`, `signedTetVol_neg`, `racemate_signedTetVol_zero`, and
     `racemate_improper_O3_signedTetVol_zero`:
     Exact dichotomy `R ∈ O(3) → R.det = 1 ∨ R.det = -1`; invariance under `det = 1` (hence `SO(3)`
     and `SE(3)`); sign flip under `det = -1` (hence improper `O(3)`); exact inversion negation
     `signedTetVol (-x) = -signedTetVol x`; and exact 50/50 racemic cancellation
     `(signedTetVol x + signedTetVol (-x)) / 2 = 0` (and for any improper `O(3)` mirror image
     `R ∈ O(3), R.det = -1, t ∈ ℝ³`).
   - `scalene_chiral_tetrahedron_unlabeled_SE3_obstruction`:
     Explicit scalene tetrahedron `scaleneTet = (0, (1,0,0), (0,2,0), (0,0,3))` (computed vertex
     squared-distance sums `{14, 16, 22, 32}`) proving that `scaleneTet` and `-scaleneTet` have
     identical pairwise `sqDist3` (so all 2-point radial functionals coincide by Theorem 2a),
     opposite nonzero orientation determinants `6` and `-6`, and even allowing ARBITRARY vertex
     permutations `σ : Equiv.Perm (Fin 4)`, no proper rigid motion `(R ∈ O(3), R.det = 1, t ∈ ℝ³)`
     can superpose `scaleneTet` onto `-scaleneTet ∘ σ`.

4. **Theorem Family 4 — Exact Ion Electrostatic Dipole Origin-Shift Theorem & COM Translation
   Invariance (`D3/D4`):**
   - `dipole3_translate`: `dipole3 (fun i => x i + t) q = dipole3 x q + (∑ i, q i) • t`.
   - `dipole3_translation_invariant_iff_neutral`:
     `(∀ t : Fin 3 → ℝ, dipole3 (fun i => x i + t) q = dipole3 x q) ↔ ∑ i, q i = 0`.
   - `com3_translate`, `comDipole3_translate_invariant`, `comDipole3_O3_equivariant`,
     `comDipole3_affine_equivariant`, and `sqNorm3_comDipole3_E3_invariant`:
     For `∑ i, m i ≠ 0` and arbitrary (including net-charged) `q`, `comDipole3` is identically
     translation-invariant, linearly equivariant under every `3 × 3` matrix `R` (combined affine
     equivariance `comDipole3 (R x + t) m q = R *ᵥ comDipole3 x m q`), and its squared Euclidean
     norm `sqNorm3 (comDipole3 x m q)` is `E(3)`-invariant (`R ∈ O(3), t ∈ ℝ³`).
   - `charged_ion_dipole_noninvariant_witness`:
     Concrete 2-atom heteronuclear cation witness (`∑ q = 1 ≠ 0`, `∑ m = 4 ≠ 0`) with strict shift
     of raw `dipole3` under translation, nonzero `comDipole3 ≠ 0`, and exact translation invariance
     of `comDipole3`.

5. **Theorem Family 5 — Schur-Product & Conical Multi-Kernel PSD + Entrywise Neighborhood
   Sharpening (`R3D v2` 2D ⊙ 3D Fusion Law):**
   - `posSemidef_conical_comb`:
     Nonnegative conical combinations `w₁ • A + w₂ • B` (`w₁, w₂ ≥ 0`) of PSD matrices are PSD.
   - `posSemidef_hadamard_schur` (Schur Product Theorem):
     Entrywise Hadamard product `Matrix.of fun i j => A i j * B i j` (`A ⊙ B`) of two real PSD
     matrices is `PosSemidef` (proved via spectral decomposition `A = U D Uᵀ` with `D_k ≥ 0`).
   - `schur_neighborhood_sharpening`:
     Scalar entrywise sharpening law for normalized similarities `a, b ∈ [0, 1]`:
     `0 ≤ a * b ∧ a * b ≤ min a b ∧ min a b ≤ (a + b) / 2 ∧ a * b ≤ (a + b) / 2`,
     exact false-neighbor suppression when either `a = 0 < b` or `b = 0 < a` (`a * b = 0` while
     `(a + b) / 2 > 0` and `(1 - w) * a + w * b > 0` for every `0 < w < 1`), and unit diagonal
     preservation `a = 1 → b = 1 → a * b = 1`.
   - `r3d_v2_fusion_kernel_psd`:
     Conditional PSD closure law for `R3D v2` fusion: GIVEN `K₂.PosSemidef`, `K_shape.PosSemidef`,
     `K_elec.PosSemidef`, and `w_s, w_e ≥ 0`, the fused kernel
     `K₂ ⊙ (w_s • K_shape + w_e • K_elec)` is `PosSemidef`.

HARD BOUNDARY (honest scope; do not round up):
- All theorems here are pure deterministic finite-dimensional real analysis, linear algebra, and
  Euclidean geometry (`root := .mathematics`, `imports := []`); no empirical molecular benchmark,
  conformer generator, force field parameterization, or learned model is formalized.
- Physical/chemical modeling correspondences (Gaussian sums approximating ROCS steric volumes and
  EON Poisson–Boltzmann/Coulomb potentials; weighted 2-point radial sums modeling Debye scattering;
  `signedTetVol` sign modeling stereochemical handedness) are **documented, not formalized**.
- `signedTetVol` is the `3 × 3` orientation determinant `det [x₁ - x₀, x₂ - x₀, x₃ - x₀]`, which
  equals `6` times the geometric signed volume of the tetrahedron `(x₀, x₁, x₂, x₃)`.
- `gaussianFieldOverlap_eq_integral` evaluates a Bochner integral over Lebesgue `volume` on
  `Fin 3 → ℝ` (with explicit integrability); it does not construct Mathlib `Lp` / `MemLp` objects.
- `r3d_v2_fusion_kernel_psd` is a **conditional** PSD closure theorem: within this module, the
  input `PosSemidef` hypotheses can be discharged by raw fixed-frame Gaussian overlap Gram matrices
  (`gaussianFieldOverlap_gram_posSemidef`) and finite empirical Gram matrices (`gram_posSemidef`);
  Tanimoto-normalized kernels and pose-maximized `max_{(R,t) ∈ SE(3)} O(Rx + t, y)` overlaps are
  NOT proved `PosSemidef` here (pose-maximized overlaps are not PSD in general; not formalized).
- `schur_neighborhood_sharpening` is an entrywise scalar inequality on `[0, 1]` similarities; raw
  signed EON Tanimoto overlaps can be negative down to `-1/3`, and arbitrary conical sums
  `w_s • K_shape + w_e • K_elec` need not remain in `[0, 1]` without rescaling.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung2

open Foundation.Meta Finset Matrix MeasureTheory
open scoped BigOperators Matrix

/-! ## 0. Core 3D Molecular Geometry Primitives -/

section Core3DPrimitives

/-- Squared Euclidean norm on `ℝ³ = Fin 3 → ℝ`. -/
def sqNorm3 (v : Fin 3 → ℝ) : ℝ :=
  ∑ k : Fin 3, (v k) ^ 2

/-- Squared Euclidean distance on `ℝ³ = Fin 3 → ℝ`. -/
def sqDist3 (x y : Fin 3 → ℝ) : ℝ :=
  sqNorm3 (x - y)

/-- Six times the signed volume of an ordered tetrahedron `(x₀, x₁, x₂, x₃)` in `ℝ³`,
given by the determinant of the `3 × 3` matrix whose columns are `x₁ - x₀`, `x₂ - x₀`, `x₃ - x₀`. -/
def signedTetVol (x : Fin 4 → (Fin 3 → ℝ)) : ℝ :=
  (Matrix.of fun r c : Fin 3 => x c.succ r - x 0 r).det

lemma sqNorm3_nonneg (v : Fin 3 → ℝ) : 0 ≤ sqNorm3 v :=
  Finset.sum_nonneg fun k _ => sq_nonneg (v k)

lemma sqDist3_nonneg (x y : Fin 3 → ℝ) : 0 ≤ sqDist3 x y :=
  sqNorm3_nonneg (x - y)

lemma sqNorm3_eq_dotProduct (v : Fin 3 → ℝ) : sqNorm3 v = v ⬝ᵥ v := by
  unfold sqNorm3 dotProduct
  refine Finset.sum_congr rfl fun k _ => sq (v k)

lemma sqDist3_comm (x y : Fin 3 → ℝ) : sqDist3 x y = sqDist3 y x := by
  unfold sqDist3 sqNorm3
  refine Finset.sum_congr rfl fun k _ => ?_
  simp only [Pi.sub_apply]
  ring

lemma sqDist3_self (x : Fin 3 → ℝ) : sqDist3 x x = 0 := by
  simp [sqDist3, sqNorm3]

lemma sqDist3_neg_neg (x y : Fin 3 → ℝ) : sqDist3 (-x) (-y) = sqDist3 x y := by
  unfold sqDist3 sqNorm3
  refine Finset.sum_congr rfl fun k _ => ?_
  simp only [Pi.sub_apply, Pi.neg_apply]
  ring

lemma sqDist3_translate (x y t : Fin 3 → ℝ) : sqDist3 (x + t) (y + t) = sqDist3 x y := by
  unfold sqDist3
  have hsub : (x + t) - (y + t) = x - y := by
    funext k
    simp only [Pi.sub_apply, Pi.add_apply]
    ring
  rw [hsub]

lemma sqNorm3_orth_invariant {R : Matrix (Fin 3) (Fin 3) ℝ}
    (hR : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (v : Fin 3 → ℝ) :
    sqNorm3 (R *ᵥ v) = sqNorm3 v := by
  have hRtR : Rᵀ * R = 1 := (Matrix.mem_orthogonalGroup_iff' (Fin 3) ℝ).mp hR
  rw [sqNorm3_eq_dotProduct, sqNorm3_eq_dotProduct, Matrix.dotProduct_mulVec,
    ← Matrix.vecMul_transpose, Matrix.vecMul_vecMul, hRtR, Matrix.vecMul_one]

/-- **Theorem 1-0 — Exact `E(3)` Invariance of 3D Squared Euclidean Distance.**
For every orthogonal transformation `R ∈ O(3)` (rotations and reflections) and translation
`t ∈ ℝ³`, `sqDist3 (R *ᵥ x + t) (R *ᵥ y + t) = sqDist3 x y`. -/
theorem sqDist3_orth_translate_invariant
    {R : Matrix (Fin 3) (Fin 3) ℝ} (hR : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ)
    (t x y : Fin 3 → ℝ) :
    sqDist3 (R *ᵥ x + t) (R *ᵥ y + t) = sqDist3 x y := by
  rw [sqDist3_translate]
  unfold sqDist3
  rw [← Matrix.mulVec_sub]
  exact sqNorm3_orth_invariant hR (x - y)

private lemma signedTetVol_affine_aux (R : Matrix (Fin 3) (Fin 3) ℝ) (t : Fin 3 → ℝ)
    (x : Fin 4 → (Fin 3 → ℝ)) :
    signedTetVol (fun k => R *ᵥ x k + t) = R.det * signedTetVol x := by
  unfold signedTetVol
  have hmat :
      (Matrix.of fun r c : Fin 3 => (R *ᵥ x c.succ + t) r - (R *ᵥ x 0 + t) r) =
        R * (Matrix.of fun r c : Fin 3 => x c.succ r - x 0 r) := by
    ext r c
    simp only [Matrix.of_apply, Pi.add_apply, Matrix.mul_apply, Matrix.mulVec, dotProduct]
    have hcancel :
        (∑ k : Fin 3, R r k * x c.succ k) + t r - ((∑ k : Fin 3, R r k * x 0 k) + t r) =
          (∑ k : Fin 3, R r k * x c.succ k) - (∑ k : Fin 3, R r k * x 0 k) := by ring
    rw [hcancel, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun k _ => by ring
  rw [hmat, Matrix.det_mul]

end Core3DPrimitives

/-! ## 1. Theorem Family 1 — Exact 3D Gaussian Molecular Field Product Identity,
Bochner Overlap Integral, `E(3)` Invariance, ROCS/EON Similarity Bounds & PSD Gram Kernels -/

section TheoremFamily1

/-- **Theorem 1a — Exact 3D Gaussian Product Factorization (`ℝ³`).**
For positive exponents `α > 0`, `β > 0` and any `r, x, y ∈ ℝ³`, the product of two isotropic 3D
Gaussians centered at `x` and `y` factorizes identically into a reduced-exponent pairwise overlap
factor `exp(-(α β / (α + β)) ‖x - y‖₂²)` times a single 3D Gaussian centered at the weighted
midpoint `m = (α x + β y) / (α + β)` with exponent `α + β`. -/
theorem gaussian_product_factorization_R3
    {α β : ℝ} (hα : 0 < α) (hβ : 0 < β) (r x y : Fin 3 → ℝ) :
    Real.exp (-α * sqDist3 r x) * Real.exp (-β * sqDist3 r y) =
      Real.exp (-(α * β / (α + β)) * sqDist3 x y) *
        Real.exp (-(α + β) * sqDist3 r (fun k => (α * x k + β * y k) / (α + β))) := by
  have hsum : α + β ≠ 0 := (add_pos hα hβ).ne'
  rw [← Real.exp_add, ← Real.exp_add]
  congr 1
  simp only [sqDist3, sqNorm3, Pi.sub_apply, Fin.sum_univ_three]
  field_simp [hsum]
  ring

/-- Closed-form pairwise 3D Gaussian overlap integral
`√((π / (α + β))³) * exp(-(α β / (α + β)) ‖x - y‖₂²)`. -/
noncomputable def gaussianPairOverlap (x y : Fin 3 → ℝ) (α β : ℝ) : ℝ :=
  Real.sqrt ((Real.pi / (α + β)) ^ 3) * Real.exp (-(α * β / (α + β)) * sqDist3 x y)

/-- Closed-form 3D Gaussian molecular field overlap between two finite weighted Gaussian clouds
`(x, w, α)` and `(y, v, β)`. -/
noncomputable def gaussianFieldOverlap {M N : ℕ}
    (x : Fin M → (Fin 3 → ℝ)) (w α : Fin M → ℝ)
    (y : Fin N → (Fin 3 → ℝ)) (v β : Fin N → ℝ) : ℝ :=
  ∑ i : Fin M, ∑ j : Fin N, w i * v j * gaussianPairOverlap (x i) (y j) (α i) (β j)

/-- Continuous 3D molecular Gaussian scalar field `r ↦ ∑ i, w_i exp(-α_i ‖r - x_i‖₂²)` on `ℝ³`. -/
noncomputable def gaussianField {M : ℕ}
    (x : Fin M → (Fin 3 → ℝ)) (w α : Fin M → ℝ) (r : Fin 3 → ℝ) : ℝ :=
  ∑ i : Fin M, w i * Real.exp (-α i * sqDist3 r (x i))

private lemma exp_neg_mul_sqDist3_eq_prod (c : ℝ) (r m : Fin 3 → ℝ) :
    Real.exp (-c * sqDist3 r m) = ∏ k : Fin 3, Real.exp (-c * (r k - m k) ^ 2) := by
  rw [← Real.exp_sum]
  congr 1
  simp only [sqDist3, sqNorm3, Pi.sub_apply, Finset.mul_sum]

private lemma integrable_exp_neg_mul_sq_sub {c : ℝ} (hc : 0 < c) (a : ℝ) :
    Integrable (fun u : ℝ => Real.exp (-c * (u - a) ^ 2)) volume :=
  (integrable_exp_neg_mul_sq hc).comp_sub_right a

private lemma integrable_exp_neg_mul_sqDist3 {c : ℝ} (hc : 0 < c) (m : Fin 3 → ℝ) :
    Integrable (fun r : Fin 3 → ℝ => Real.exp (-c * sqDist3 r m)) volume := by
  have hfun : (fun r : Fin 3 → ℝ => Real.exp (-c * sqDist3 r m)) =
      (fun r : Fin 3 → ℝ => ∏ k : Fin 3, Real.exp (-c * (r k - m k) ^ 2)) := by
    funext r
    exact exp_neg_mul_sqDist3_eq_prod c r m
  rw [hfun]
  exact Integrable.fintype_prod (μ := fun _ : Fin 3 => (volume : Measure ℝ))
    (fun k => integrable_exp_neg_mul_sq_sub hc (m k))

private lemma integral_exp_neg_mul_sqDist3 {c : ℝ} (hc : 0 < c) (m : Fin 3 → ℝ) :
    ∫ r : Fin 3 → ℝ, Real.exp (-c * sqDist3 r m) = Real.sqrt ((Real.pi / c) ^ 3) := by
  have hfun : (fun r : Fin 3 → ℝ => Real.exp (-c * sqDist3 r m)) =
      (fun r : Fin 3 → ℝ => ∏ k : Fin 3, Real.exp (-c * (r k - m k) ^ 2)) := by
    funext r
    exact exp_neg_mul_sqDist3_eq_prod c r m
  rw [hfun, MeasureTheory.integral_fintype_prod_volume_eq_prod
    (f := fun (k : Fin 3) (u : ℝ) => Real.exp (-c * (u - m k) ^ 2))]
  have h1d : ∀ k : Fin 3,
      ∫ u : ℝ, Real.exp (-c * (u - m k) ^ 2) = Real.sqrt (Real.pi / c) := by
    intro k
    rw [MeasureTheory.integral_sub_right_eq_self (fun u : ℝ => Real.exp (-c * u ^ 2)) (m k)]
    exact integral_gaussian c
  simp_rw [h1d]
  rw [Finset.prod_const, Finset.card_univ, Fintype.card_fin]
  have hnonneg : 0 ≤ Real.pi / c := div_nonneg Real.pi_pos.le hc.le
  refine (sq_eq_sq₀ (by positivity) (by positivity)).mp ?_
  rw [Real.sq_sqrt (by positivity), ← pow_mul, mul_comm 3 2, pow_mul, Real.sq_sqrt hnonneg]

private lemma integrable_gaussian_pair_prod {α β : ℝ} (hα : 0 < α) (hβ : 0 < β)
    (x y : Fin 3 → ℝ) :
    Integrable (fun r : Fin 3 → ℝ =>
      Real.exp (-α * sqDist3 r x) * Real.exp (-β * sqDist3 r y)) volume := by
  have hfun : (fun r : Fin 3 → ℝ => Real.exp (-α * sqDist3 r x) * Real.exp (-β * sqDist3 r y)) =
      (fun r : Fin 3 → ℝ =>
        Real.exp (-(α * β / (α + β)) * sqDist3 x y) *
          Real.exp (-(α + β) * sqDist3 r (fun k => (α * x k + β * y k) / (α + β)))) := by
    funext r
    exact gaussian_product_factorization_R3 hα hβ r x y
  rw [hfun]
  exact (integrable_exp_neg_mul_sqDist3 (add_pos hα hβ) _).const_mul _

/-- **Theorem 1b — Exact 3D Gaussian Pair Overlap Bochner Integral.**
For `0 < α`, `0 < β`, and any centers `x, y ∈ ℝ³`, the 3D Lebesgue integral of the Gaussian
product equals `gaussianPairOverlap x y α β` identically. -/
theorem gaussianPairOverlap_eq_integral
    {α β : ℝ} (hα : 0 < α) (hβ : 0 < β) (x y : Fin 3 → ℝ) :
    ∫ r : Fin 3 → ℝ, Real.exp (-α * sqDist3 r x) * Real.exp (-β * sqDist3 r y) =
      gaussianPairOverlap x y α β := by
  have hfun : (fun r : Fin 3 → ℝ => Real.exp (-α * sqDist3 r x) * Real.exp (-β * sqDist3 r y)) =
      (fun r : Fin 3 → ℝ =>
        Real.exp (-(α * β / (α + β)) * sqDist3 x y) *
          Real.exp (-(α + β) * sqDist3 r (fun k => (α * x k + β * y k) / (α + β)))) := by
    funext r
    exact gaussian_product_factorization_R3 hα hβ r x y
  rw [hfun, MeasureTheory.integral_const_mul, integral_exp_neg_mul_sqDist3 (add_pos hα hβ)]
  unfold gaussianPairOverlap
  ring

/-- Public Lebesgue integrability of the pointwise product of two positive-width 3D molecular
Gaussian fields (ensuring `gaussianFieldOverlap_eq_integral` is a genuine convergent Bochner
integral rather than Lean's junk value `0`). -/
lemma integrable_gaussianField_mul {M N : ℕ}
    (x : Fin M → (Fin 3 → ℝ)) (w α : Fin M → ℝ)
    (y : Fin N → (Fin 3 → ℝ)) (v β : Fin N → ℝ)
    (hα : ∀ i, 0 < α i) (hβ : ∀ j, 0 < β j) :
    Integrable (fun r : Fin 3 → ℝ => gaussianField x w α r * gaussianField y v β r) volume := by
  have hexp : (fun r : Fin 3 → ℝ => gaussianField x w α r * gaussianField y v β r) =
      fun r => ∑ i : Fin M, ∑ j : Fin N,
        (w i * v j) * (Real.exp (-α i * sqDist3 r (x i)) * Real.exp (-β j * sqDist3 r (y j))) := by
    funext r
    unfold gaussianField
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => by ring
  rw [hexp]
  exact integrable_finsetSum _ fun i _ => integrable_finsetSum _ fun j _ =>
    (integrable_gaussian_pair_prod (hα i) (hβ j) (x i) (y j)).const_mul _

/-- **Theorem 1c — Exact 3D Molecular Field Overlap = Bochner Spatial Overlap Integral.**
For any two finite weighted Gaussian clouds with strictly positive exponents `∀ i, 0 < α i`,
`∀ j, 0 < β j`, and arbitrary real weights `w_i, v_j ∈ ℝ`, the exact 3D Bochner integral of the
product of their continuous fields equals `gaussianFieldOverlap x w α y v β`. -/
theorem gaussianFieldOverlap_eq_integral {M N : ℕ}
    (x : Fin M → (Fin 3 → ℝ)) (w α : Fin M → ℝ)
    (y : Fin N → (Fin 3 → ℝ)) (v β : Fin N → ℝ)
    (hα : ∀ i, 0 < α i) (hβ : ∀ j, 0 < β j) :
    ∫ r : Fin 3 → ℝ, gaussianField x w α r * gaussianField y v β r =
      gaussianFieldOverlap x w α y v β := by
  have hexp : (fun r : Fin 3 → ℝ => gaussianField x w α r * gaussianField y v β r) =
      fun r => ∑ i : Fin M, ∑ j : Fin N,
        (w i * v j) * (Real.exp (-α i * sqDist3 r (x i)) * Real.exp (-β j * sqDist3 r (y j))) := by
    funext r
    unfold gaussianField
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => by ring
  rw [hexp, MeasureTheory.integral_finsetSum _ (fun i _ =>
    integrable_finsetSum _ fun j _ =>
      (integrable_gaussian_pair_prod (hα i) (hβ j) (x i) (y j)).const_mul _)]
  unfold gaussianFieldOverlap
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [MeasureTheory.integral_finsetSum _ (fun j _ =>
    (integrable_gaussian_pair_prod (hα i) (hβ j) (x i) (y j)).const_mul _)]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [MeasureTheory.integral_const_mul, gaussianPairOverlap_eq_integral (hα i) (hβ j) (x i) (y j)]

/-- **Theorem 1d — Exact `E(3)` Rigid-Motion Invariance of `gaussianFieldOverlap`.**
Simultaneous orthogonal transformation `R ∈ O(3)` and translation `t ∈ ℝ³` applied to both
molecular Gaussian clouds leaves `gaussianFieldOverlap` identically invariant. -/
theorem gaussianFieldOverlap_E3_invariant {M N : ℕ}
    {R : Matrix (Fin 3) (Fin 3) ℝ} (hR : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ)
    (t : Fin 3 → ℝ)
    (x : Fin M → (Fin 3 → ℝ)) (w α : Fin M → ℝ)
    (y : Fin N → (Fin 3 → ℝ)) (v β : Fin N → ℝ) :
    gaussianFieldOverlap (fun i => R *ᵥ x i + t) w α (fun j => R *ᵥ y j + t) v β =
      gaussianFieldOverlap x w α y v β := by
  unfold gaussianFieldOverlap gaussianPairOverlap
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [sqDist3_orth_translate_invariant hR t (x i) (y j)]

/-- **Theorem 1e — Exact Symmetry of `gaussianFieldOverlap`.** -/
theorem gaussianFieldOverlap_symm {M N : ℕ}
    (x : Fin M → (Fin 3 → ℝ)) (w α : Fin M → ℝ)
    (y : Fin N → (Fin 3 → ℝ)) (v β : Fin N → ℝ) :
    gaussianFieldOverlap x w α y v β = gaussianFieldOverlap y v β x w α := by
  unfold gaussianFieldOverlap gaussianPairOverlap
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => ?_
  rw [sqDist3_comm (x i) (y j), add_comm (α i) (β j), mul_comm (α i) (β j)]
  ring

private lemma gaussianPairOverlap_pos {x y : Fin 3 → ℝ} {α β : ℝ}
    (hα : 0 < α) (hβ : 0 < β) :
    0 < gaussianPairOverlap x y α β := by
  unfold gaussianPairOverlap
  have hpi : 0 < (Real.pi / (α + β)) ^ 3 := pow_pos (div_pos Real.pi_pos (add_pos hα hβ)) 3
  exact mul_pos (Real.sqrt_pos.mpr hpi) (Real.exp_pos _)

/-- **Theorem 1f-1 — Nonnegativity of Continuous 3D Field Self-Overlap.**
For any positive Gaussian exponents `∀ i, 0 < α i` and arbitrary signed weights `w : Fin M → ℝ`,
`0 ≤ gaussianFieldOverlap x w α x w α`. -/
theorem gaussianFieldOverlap_self_nonneg {M : ℕ}
    (x : Fin M → (Fin 3 → ℝ)) (w α : Fin M → ℝ) (hα : ∀ i, 0 < α i) :
    0 ≤ gaussianFieldOverlap x w α x w α := by
  rw [← gaussianFieldOverlap_eq_integral x w α x w α hα hα]
  exact MeasureTheory.integral_nonneg fun r => mul_self_nonneg (gaussianField x w α r)

/-- **Theorem 1f-2 — Nonnegativity of Cross-Overlap Under Nonnegative Weights (ROCS Steric Case).**
For positive Gaussian exponents `∀ i, 0 < α i`, `∀ j, 0 < β j`, and nonnegative weights
`∀ i, 0 ≤ w i`, `∀ j, 0 ≤ v j`, `0 ≤ gaussianFieldOverlap x w α y v β`. -/
theorem gaussianFieldOverlap_nonneg {M N : ℕ}
    (x : Fin M → (Fin 3 → ℝ)) (w α : Fin M → ℝ)
    (y : Fin N → (Fin 3 → ℝ)) (v β : Fin N → ℝ)
    (hα : ∀ i, 0 < α i) (hβ : ∀ j, 0 < β j)
    (hw : ∀ i, 0 ≤ w i) (hv : ∀ j, 0 ≤ v j) :
    0 ≤ gaussianFieldOverlap x w α y v β := by
  unfold gaussianFieldOverlap
  refine Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => ?_
  exact mul_nonneg (mul_nonneg (hw i) (hv j)) (gaussianPairOverlap_pos (hα i) (hβ j)).le

/-- **Theorem 1f-3 — Strict Positivity of Self-Overlap for Nontrivial Nonnegative-Weight Clouds.**
Whenever `∀ i, 0 < α i`, `∀ i, 0 ≤ w i`, and at least one atom carries strictly positive weight
`0 < w i₀`, the self-overlap is strictly positive: `0 < gaussianFieldOverlap x w α x w α`. -/
theorem gaussianFieldOverlap_self_pos_of_pos_weights {M : ℕ}
    (x : Fin M → (Fin 3 → ℝ)) (w α : Fin M → ℝ)
    (hα : ∀ i, 0 < α i) (hw : ∀ i, 0 ≤ w i) (i₀ : Fin M) (hpos : 0 < w i₀) :
    0 < gaussianFieldOverlap x w α x w α := by
  unfold gaussianFieldOverlap
  have hterm_nonneg : ∀ i j : Fin M,
      0 ≤ w i * w j * gaussianPairOverlap (x i) (x j) (α i) (α j) :=
    fun i j => mul_nonneg (mul_nonneg (hw i) (hw j)) (gaussianPairOverlap_pos (hα i) (hα j)).le
  have hdiag_pos : 0 < w i₀ * w i₀ * gaussianPairOverlap (x i₀) (x i₀) (α i₀) (α i₀) :=
    mul_pos (mul_pos hpos hpos) (gaussianPairOverlap_pos (hα i₀) (hα i₀))
  have hinner_le :
      w i₀ * w i₀ * gaussianPairOverlap (x i₀) (x i₀) (α i₀) (α i₀) ≤
        ∑ j : Fin M, w i₀ * w j * gaussianPairOverlap (x i₀) (x j) (α i₀) (α j) :=
    Finset.single_le_sum (fun j _ => hterm_nonneg i₀ j) (Finset.mem_univ i₀)
  have houter_le :
      (∑ j : Fin M, w i₀ * w j * gaussianPairOverlap (x i₀) (x j) (α i₀) (α j)) ≤
        ∑ i : Fin M, ∑ j : Fin M, w i * w j * gaussianPairOverlap (x i) (x j) (α i) (α j) :=
    Finset.single_le_sum (fun i _ => Finset.sum_nonneg fun j _ => hterm_nonneg i j)
      (Finset.mem_univ i₀)
  linarith

/-- **Theorem 1f-4 — Exact Cauchy–Schwarz Inequality for Continuous 3D Gaussian Fields.**
For arbitrary strictly positive widths `∀ i, 0 < α i`, `∀ j, 0 < β j`, and arbitrary signed weights
`w_i, v_j ∈ ℝ`, `(gaussianFieldOverlap x w α y v β)² ≤ O(x,x) * O(y,y)`. -/
theorem gaussianFieldOverlap_cauchy_schwarz {M N : ℕ}
    (x : Fin M → (Fin 3 → ℝ)) (w α : Fin M → ℝ)
    (y : Fin N → (Fin 3 → ℝ)) (v β : Fin N → ℝ)
    (hα : ∀ i, 0 < α i) (hβ : ∀ j, 0 < β j) :
    (gaussianFieldOverlap x w α y v β) ^ 2 ≤
      gaussianFieldOverlap x w α x w α * gaussianFieldOverlap y v β y v β := by
  set f := gaussianField x w α
  set g := gaussianField y v β
  set aa := gaussianFieldOverlap x w α x w α
  set bb := gaussianFieldOverlap y v β y v β
  set ab := gaussianFieldOverlap x w α y v β
  have hff : Integrable (fun r => f r * f r) volume :=
    integrable_gaussianField_mul x w α x w α hα hα
  have hfg : Integrable (fun r => f r * g r) volume :=
    integrable_gaussianField_mul x w α y v β hα hβ
  have hgg : Integrable (fun r => g r * g r) volume :=
    integrable_gaussianField_mul y v β y v β hβ hβ
  have hquad : ∀ t : ℝ, 0 ≤ aa + 2 * t * ab + t ^ 2 * bb := by
    intro t
    have hnonneg : 0 ≤ ∫ r : Fin 3 → ℝ, (f r + t * g r) ^ 2 :=
      MeasureTheory.integral_nonneg fun r => sq_nonneg _
    have hexp : (fun r : Fin 3 → ℝ => (f r + t * g r) ^ 2) =
        fun r => (f r * f r) + (2 * t) * (f r * g r) + (t ^ 2) * (g r * g r) := by
      funext r; ring
    have h1 : Integrable (fun r => (2 * t) * (f r * g r)) volume := hfg.const_mul (2 * t)
    have h12 : Integrable (fun r => f r * f r + (2 * t) * (f r * g r)) volume := hff.add h1
    have h3 : Integrable (fun r => (t ^ 2) * (g r * g r)) volume := hgg.const_mul (t ^ 2)
    rw [hexp,
      MeasureTheory.integral_add h12 h3,
      MeasureTheory.integral_add hff h1,
      MeasureTheory.integral_const_mul, MeasureTheory.integral_const_mul,
      gaussianFieldOverlap_eq_integral x w α x w α hα hα,
      gaussianFieldOverlap_eq_integral x w α y v β hα hβ,
      gaussianFieldOverlap_eq_integral y v β y v β hβ hβ] at hnonneg
    exact hnonneg
  have hbb_nonneg : 0 ≤ bb := gaussianFieldOverlap_self_nonneg y v β hβ
  rcases eq_or_lt_of_le hbb_nonneg with hbb0 | hbb_pos
  · have hab0 : ab = 0 := by
      by_contra hne
      have hspec := hquad (-(aa + 1) / (2 * ab))
      rw [← hbb0] at hspec
      have h2ne : 2 * ab ≠ 0 := mul_ne_zero two_ne_zero hne
      have hval : aa + 2 * (-(aa + 1) / (2 * ab)) * ab + (-(aa + 1) / (2 * ab)) ^ 2 * 0 = -1 := by
        field_simp [h2ne]; ring
      linarith
    rw [hab0, ← hbb0]
    norm_num
  · have hspec := hquad (-ab / bb)
    have hbb_ne : bb ≠ 0 := hbb_pos.ne'
    have hval : aa + 2 * (-ab / bb) * ab + (-ab / bb) ^ 2 * bb = (aa * bb - ab ^ 2) / bb := by
      field_simp [hbb_ne]; ring
    rw [hval] at hspec
    have hnum : 0 ≤ aa * bb - ab ^ 2 := by
      have := mul_nonneg hspec hbb_pos.le
      rwa [div_mul_cancel₀ _ hbb_ne] at this
    linarith

/-- **Theorem 1g — Fixed-Frame Continuous 3D Gaussian Field Overlap Gram Matrix is `PosSemidef`.**
For ANY finite ensemble of `K` multi-atom molecules (arbitrary atom counts `M a`, coordinates
`x a`, arbitrary signed weights `w a`, and strictly positive widths `α a`), the fixed-frame
overlap matrix `G a b = gaussianFieldOverlap (x a) (w a) (α a) (x b) (w b) (α b)` is `PosSemidef`. -/
theorem gaussianFieldOverlap_gram_posSemidef {K : ℕ}
    (M : Fin K → ℕ)
    (x : ∀ a : Fin K, Fin (M a) → (Fin 3 → ℝ))
    (w : ∀ a : Fin K, Fin (M a) → ℝ)
    (α : ∀ a : Fin K, Fin (M a) → ℝ)
    (hα : ∀ a i, 0 < α a i) :
    (Matrix.of fun a b : Fin K =>
      gaussianFieldOverlap (x a) (w a) (α a) (x b) (w b) (α b)).PosSemidef := by
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg ?_ ?_
  · ext a b
    simp only [Matrix.conjTranspose_apply, Matrix.of_apply, star_trivial]
    exact gaussianFieldOverlap_symm (x b) (w b) (α b) (x a) (w a) (α a)
  · intro c
    set F : Fin K → (Fin 3 → ℝ) → ℝ := fun a r => gaussianField (x a) (w a) (α a) r
    have hquad : star c ⬝ᵥ
        ((Matrix.of fun a b : Fin K =>
          gaussianFieldOverlap (x a) (w a) (α a) (x b) (w b) (α b)) *ᵥ c) =
        ∫ r : Fin 3 → ℝ, (∑ a : Fin K, c a * F a r) ^ 2 := by
      have hsq : (fun r : Fin 3 → ℝ => (∑ a : Fin K, c a * F a r) ^ 2) =
          fun r => ∑ a : Fin K, ∑ b : Fin K, (c a * c b) * (F a r * F b r) := by
        funext r
        rw [sq, Finset.sum_mul]
        refine Finset.sum_congr rfl fun a _ => ?_
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun b _ => by ring
      rw [hsq, MeasureTheory.integral_finsetSum _ (fun a _ =>
        integrable_finsetSum _ fun b _ =>
          (integrable_gaussianField_mul (x a) (w a) (α a) (x b) (w b) (α b) (hα a) (hα b)).const_mul _)]
      simp only [dotProduct, mulVec, Matrix.of_apply, star_trivial, Finset.mul_sum]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [MeasureTheory.integral_finsetSum _ (fun b _ =>
        (integrable_gaussianField_mul (x a) (w a) (α a) (x b) (w b) (α b) (hα a) (hα b)).const_mul _)]
      refine Finset.sum_congr rfl fun b _ => ?_
      rw [MeasureTheory.integral_const_mul,
        gaussianFieldOverlap_eq_integral (x a) (w a) (α a) (x b) (w b) (α b) (hα a) (hα b)]
      ring
    rw [hquad]
    exact MeasureTheory.integral_nonneg fun r => sq_nonneg _

/-- Continuous Tanimoto similarity index `ab / (aa + bb - ab)`. -/
noncomputable def tanimotoIndex (aa bb ab : ℝ) : ℝ :=
  ab / (aa + bb - ab)

/-- Carbo (cosine) similarity index `ab / √(aa * bb)`. -/
noncomputable def carboIndex (aa bb ab : ℝ) : ℝ :=
  ab / Real.sqrt (aa * bb)

/-- Hodgkin–Richards similarity index `2 ab / (aa + bb)`. -/
noncomputable def hodgkinIndex (aa bb ab : ℝ) : ℝ :=
  2 * ab / (aa + bb)

private lemma two_mul_abs_le_add_of_sq_le {aa bb ab : ℝ}
    (haa : 0 ≤ aa) (hbb : 0 ≤ bb) (hcs : ab ^ 2 ≤ aa * bb) :
    2 * |ab| ≤ aa + bb := by
  have hsq : (2 * |ab|) ^ 2 ≤ (aa + bb) ^ 2 := by
    have h1 : (2 * |ab|) ^ 2 = 4 * ab ^ 2 := by rw [mul_pow, sq_abs]; ring
    rw [h1]
    nlinarith [sq_nonneg (aa - bb)]
  have h1 : 0 ≤ 2 * |ab| := by positivity
  have h2 : 0 ≤ aa + bb := add_nonneg haa hbb
  nlinarith [sq_nonneg (aa + bb - 2 * |ab|)]

/-- **Theorem 1h — Exact Signed Tanimoto Range `[-1/3, 1]` & Both-Endpoint Equality Iffs.**
Under `0 ≤ aa`, `0 ≤ bb`, `0 < aa + bb`, and Cauchy–Schwarz `ab² ≤ aa * bb`:
1. The denominator is strictly positive (`0 < aa + bb - ab`);
2. `-(1 / 3) ≤ tanimotoIndex aa bb ab ≤ 1`;
3. `tanimotoIndex aa bb ab = 1 ↔ aa = bb ∧ ab = aa`;
4. `tanimotoIndex aa bb ab = -(1 / 3) ↔ aa = bb ∧ ab = -aa`. -/
theorem tanimoto_signed_bounds {aa bb ab : ℝ}
    (haa : 0 ≤ aa) (hbb : 0 ≤ bb) (hsum : 0 < aa + bb) (hcs : ab ^ 2 ≤ aa * bb) :
    0 < aa + bb - ab ∧
    -(1 / 3 : ℝ) ≤ tanimotoIndex aa bb ab ∧
    tanimotoIndex aa bb ab ≤ 1 ∧
    (tanimotoIndex aa bb ab = 1 ↔ aa = bb ∧ ab = aa) ∧
    (tanimotoIndex aa bb ab = -(1 / 3 : ℝ) ↔ aa = bb ∧ ab = -aa) := by
  have habs : 2 * |ab| ≤ aa + bb := two_mul_abs_le_add_of_sq_le haa hbb hcs
  have hub : 2 * ab ≤ aa + bb := by linarith [le_abs_self ab]
  have hlb : -(aa + bb) ≤ 2 * ab := by linarith [neg_le_abs ab]
  have hden : 0 < aa + bb - ab := by linarith
  refine ⟨hden, ?_, ?_, ?_, ?_⟩
  · unfold tanimotoIndex
    rw [le_div_iff₀ hden]
    linarith
  · unfold tanimotoIndex
    rw [div_le_one hden]
    linarith
  · unfold tanimotoIndex
    rw [div_eq_one_iff_eq hden.ne']
    constructor
    · intro heq
      have h2 : 2 * ab = aa + bb := by linarith
      have haeqb : aa = bb := by nlinarith [sq_nonneg (aa - bb)]
      exact ⟨haeqb, by linarith⟩
    · rintro ⟨rfl, rfl⟩
      ring
  · unfold tanimotoIndex
    rw [div_eq_iff hden.ne']
    constructor
    · intro heq
      have h2 : 2 * ab = -(aa + bb) := by linarith
      have haeqb : aa = bb := by nlinarith [sq_nonneg (aa - bb)]
      exact ⟨haeqb, by linarith⟩
    · rintro ⟨rfl, rfl⟩
      ring

/-- **Theorem 1i-1 — Nonnegative Tanimoto Bounds `[0, 1]`.**
Under `0 ≤ aa`, `0 ≤ bb`, `0 < aa + bb`, `0 ≤ ab`, and `ab² ≤ aa * bb`,
`0 ≤ tanimotoIndex aa bb ab ≤ 1`. -/
theorem tanimoto_bounds {aa bb ab : ℝ}
    (haa : 0 ≤ aa) (hbb : 0 ≤ bb) (hsum : 0 < aa + bb)
    (hab : 0 ≤ ab) (hcs : ab ^ 2 ≤ aa * bb) :
    0 ≤ tanimotoIndex aa bb ab ∧ tanimotoIndex aa bb ab ≤ 1 := by
  have ⟨hden, _, hle1, _, _⟩ := tanimoto_signed_bounds haa hbb hsum hcs
  exact ⟨div_nonneg hab hden.le, hle1⟩

/-- **Theorem 1i-2 — Tanimoto Upper Endpoint Attainment (`aa > 0 → tanimotoIndex aa aa aa = 1`).** -/
theorem tanimoto_self {aa : ℝ} (haa : 0 < aa) :
    tanimotoIndex aa aa aa = 1 := by
  unfold tanimotoIndex
  have h : aa + aa - aa = aa := by ring
  rw [h, div_self haa.ne']

/-- **Theorem 1i-3 — Tanimoto Lower Endpoint Attainment (`aa > 0 → tanimotoIndex aa aa (-aa) = -1/3`).** -/
theorem tanimoto_neg_self {aa : ℝ} (haa : 0 < aa) :
    tanimotoIndex aa aa (-aa) = -(1 / 3 : ℝ) := by
  unfold tanimotoIndex
  have hne : aa ≠ 0 := haa.ne'
  have hden : aa + aa - -aa = 3 * aa := by ring
  rw [hden]
  field_simp [hne]

/-- **Theorem 1j-1 — Carbo Bounds `[-1, 1]` and Nonnegative Hodgkin Bounds `[0, 1]`.**
Under `0 < aa`, `0 < bb`, and `ab² ≤ aa * bb`, proves `-1 ≤ carboIndex aa bb ab ≤ 1`,
and when `0 ≤ ab`, `0 ≤ hodgkinIndex aa bb ab ≤ 1`. -/
theorem carbo_bounds {aa bb ab : ℝ}
    (haa : 0 < aa) (hbb : 0 < bb) (hcs : ab ^ 2 ≤ aa * bb) :
    -1 ≤ carboIndex aa bb ab ∧
    carboIndex aa bb ab ≤ 1 ∧
    (0 ≤ ab → 0 ≤ hodgkinIndex aa bb ab ∧ hodgkinIndex aa bb ab ≤ 1) := by
  have hprod_pos : 0 < aa * bb := mul_pos haa hbb
  have hsqrt_pos : 0 < Real.sqrt (aa * bb) := Real.sqrt_pos.mpr hprod_pos
  have habs_le : |ab| ≤ Real.sqrt (aa * bb) := by
    rw [← Real.sqrt_sq_eq_abs]
    exact Real.sqrt_le_sqrt hcs
  have hsum_pos : 0 < aa + bb := add_pos haa hbb
  have h2ab : 2 * ab ≤ aa + bb := by
    linarith [two_mul_abs_le_add_of_sq_le haa.le hbb.le hcs, le_abs_self ab]
  refine ⟨?_, ?_, ?_⟩
  · unfold carboIndex
    rw [le_div_iff₀ hsqrt_pos]
    linarith [neg_le_abs ab]
  · unfold carboIndex
    rw [div_le_one hsqrt_pos]
    exact le_trans (le_abs_self ab) habs_le
  · intro hab
    unfold hodgkinIndex
    exact ⟨div_nonneg (by linarith) hsum_pos.le, (div_le_one hsum_pos).mpr h2ab⟩

/-- **Theorem 1j-2 — Carbo Self-Similarity (`aa > 0 → carboIndex aa aa aa = 1`).** -/
theorem carbo_self {aa : ℝ} (haa : 0 < aa) :
    carboIndex aa aa aa = 1 := by
  unfold carboIndex
  rw [← sq, Real.sqrt_sq haa.le, div_self haa.ne']

/-- **Theorem 1j-3 — Signed and Nonnegative Hodgkin–Richards Bounds (`[-1, 1]` and `[0, 1]`).**
Under `0 ≤ aa`, `0 ≤ bb`, `0 < aa + bb`, and `ab² ≤ aa * bb`,
`-1 ≤ hodgkinIndex aa bb ab ≤ 1`, and `0 ≤ hodgkinIndex aa bb ab` when `0 ≤ ab`. -/
theorem hodgkin_bounds {aa bb ab : ℝ}
    (haa : 0 ≤ aa) (hbb : 0 ≤ bb) (hsum : 0 < aa + bb) (hcs : ab ^ 2 ≤ aa * bb) :
    -1 ≤ hodgkinIndex aa bb ab ∧
    hodgkinIndex aa bb ab ≤ 1 ∧
    (0 ≤ ab → 0 ≤ hodgkinIndex aa bb ab) := by
  have habs := two_mul_abs_le_add_of_sq_le haa hbb hcs
  unfold hodgkinIndex
  refine ⟨?_, ?_, ?_⟩
  · rw [le_div_iff₀ hsum]; linarith [neg_le_abs ab]
  · rw [div_le_one hsum]; linarith [le_abs_self ab]
  · intro hab; exact div_nonneg (by linarith) hsum.le

/-- **Theorem 1k — Exact Ordering Chain (`0 ≤ Tanimoto ≤ Hodgkin ≤ Carbo ≤ 1`).**
For `0 < aa`, `0 < bb`, `0 ≤ ab`, and `ab² ≤ aa * bb`, proves
`0 ≤ tanimotoIndex aa bb ab ≤ hodgkinIndex aa bb ab ≤ carboIndex aa bb ab ≤ 1`. -/
theorem tanimoto_le_hodgkin_le_carbo {aa bb ab : ℝ}
    (haa : 0 < aa) (hbb : 0 < bb) (hab : 0 ≤ ab) (hcs : ab ^ 2 ≤ aa * bb) :
    0 ≤ tanimotoIndex aa bb ab ∧
    tanimotoIndex aa bb ab ≤ hodgkinIndex aa bb ab ∧
    hodgkinIndex aa bb ab ≤ carboIndex aa bb ab ∧
    carboIndex aa bb ab ≤ 1 := by
  have hsum : 0 < aa + bb := add_pos haa hbb
  have ⟨hden, _, _, _, _⟩ := tanimoto_signed_bounds haa.le hbb.le hsum hcs
  have ⟨_, hcarbo_le, _⟩ := carbo_bounds haa hbb hcs
  have hsqrt_pos : 0 < Real.sqrt (aa * bb) := Real.sqrt_pos.mpr (mul_pos haa hbb)
  have h2ab : 2 * ab ≤ aa + bb := by
    linarith [two_mul_abs_le_add_of_sq_le haa.le hbb.le hcs, le_abs_self ab]
  have hamgm : 2 * Real.sqrt (aa * bb) ≤ aa + bb := by
    have hsq : (2 * Real.sqrt (aa * bb)) ^ 2 ≤ (aa + bb) ^ 2 := by
      rw [mul_pow, Real.sq_sqrt (mul_pos haa hbb).le]
      nlinarith [sq_nonneg (aa - bb)]
    nlinarith [sq_nonneg (aa + bb - 2 * Real.sqrt (aa * bb))]
  refine ⟨div_nonneg hab hden.le, ?_, ?_, hcarbo_le⟩
  · unfold tanimotoIndex hodgkinIndex
    rw [div_le_div_iff₀ hden hsum]
    nlinarith
  · unfold hodgkinIndex carboIndex
    rw [div_le_div_iff₀ hsum hsqrt_pos]
    nlinarith

/-- **Theorem 1l-1 — Bridge: 3D Gaussian Molecular Field Tanimoto Bounds (Signed EON & Nonnegative
ROCS).**
Applies `gaussianFieldOverlap_cauchy_schwarz` directly to `tanimotoIndex` on two positive-width
3D Gaussian molecular fields `(x, w, α)` and `(y, v, β)` whose total self-overlap is positive
(`0 < aa + bb`):
1. `0 < aa + bb - ab` and `-(1 / 3) ≤ tanimotoIndex aa bb ab ≤ 1` (with exact iff characterizations
   for both endpoints `1` and `-1/3`);
2. Whenever weights are nonnegative (`∀ i, 0 ≤ w i`, `∀ j, 0 ≤ v j`),
   `0 ≤ tanimotoIndex aa bb ab ≤ 1`. -/
theorem gaussianFieldOverlap_tanimoto_bounds {M N : ℕ}
    (x : Fin M → (Fin 3 → ℝ)) (w α : Fin M → ℝ)
    (y : Fin N → (Fin 3 → ℝ)) (v β : Fin N → ℝ)
    (hα : ∀ i, 0 < α i) (hβ : ∀ j, 0 < β j)
    (hsum : 0 < gaussianFieldOverlap x w α x w α + gaussianFieldOverlap y v β y v β) :
    let aa := gaussianFieldOverlap x w α x w α
    let bb := gaussianFieldOverlap y v β y v β
    let ab := gaussianFieldOverlap x w α y v β
    0 < aa + bb - ab ∧
    -(1 / 3 : ℝ) ≤ tanimotoIndex aa bb ab ∧
    tanimotoIndex aa bb ab ≤ 1 ∧
    (tanimotoIndex aa bb ab = 1 ↔ aa = bb ∧ ab = aa) ∧
    (tanimotoIndex aa bb ab = -(1 / 3 : ℝ) ↔ aa = bb ∧ ab = -aa) ∧
    ((∀ i, 0 ≤ w i) → (∀ j, 0 ≤ v j) →
      0 ≤ tanimotoIndex aa bb ab ∧ tanimotoIndex aa bb ab ≤ 1) := by
  intro aa bb ab
  have haa : 0 ≤ aa := gaussianFieldOverlap_self_nonneg x w α hα
  have hbb : 0 ≤ bb := gaussianFieldOverlap_self_nonneg y v β hβ
  have hcs : ab ^ 2 ≤ aa * bb := gaussianFieldOverlap_cauchy_schwarz x w α y v β hα hβ
  have ⟨hden, hlb, hub, h1, hneg3⟩ := tanimoto_signed_bounds haa hbb hsum hcs
  refine ⟨hden, hlb, hub, h1, hneg3, ?_⟩
  intro hw hv
  have hab : 0 ≤ ab := gaussianFieldOverlap_nonneg x w α y v β hα hβ hw hv
  exact tanimoto_bounds haa hbb hsum hab hcs

/-- **Theorem 1l-2 — Bridge: 3D Gaussian Molecular Field Carbo, Hodgkin & Ordering Chain.**
Applies `gaussianFieldOverlap_cauchy_schwarz` directly to `carboIndex`, `hodgkinIndex`, and
`tanimotoIndex` on two positive-width 3D Gaussian molecular fields with strictly positive
self-overlaps (`0 < aa`, `0 < bb`, e.g., certified by `gaussianFieldOverlap_self_pos_of_pos_weights`
for nontrivial nonnegative-weight clouds). -/
theorem gaussianFieldOverlap_carbo_hodgkin_bounds {M N : ℕ}
    (x : Fin M → (Fin 3 → ℝ)) (w α : Fin M → ℝ)
    (y : Fin N → (Fin 3 → ℝ)) (v β : Fin N → ℝ)
    (hα : ∀ i, 0 < α i) (hβ : ∀ j, 0 < β j)
    (haa : 0 < gaussianFieldOverlap x w α x w α)
    (hbb : 0 < gaussianFieldOverlap y v β y v β) :
    let aa := gaussianFieldOverlap x w α x w α
    let bb := gaussianFieldOverlap y v β y v β
    let ab := gaussianFieldOverlap x w α y v β
    ((-1 : ℝ) ≤ carboIndex aa bb ab) ∧
    carboIndex aa bb ab ≤ 1 ∧
    ((-1 : ℝ) ≤ hodgkinIndex aa bb ab) ∧
    hodgkinIndex aa bb ab ≤ 1 ∧
    ((∀ i, 0 ≤ w i) → (∀ j, 0 ≤ v j) →
      0 ≤ tanimotoIndex aa bb ab ∧
      tanimotoIndex aa bb ab ≤ hodgkinIndex aa bb ab ∧
      hodgkinIndex aa bb ab ≤ carboIndex aa bb ab ∧
      carboIndex aa bb ab ≤ 1) := by
  intro aa bb ab
  have hcs : ab ^ 2 ≤ aa * bb := gaussianFieldOverlap_cauchy_schwarz x w α y v β hα hβ
  have ⟨hc1, hc2, _⟩ := carbo_bounds haa hbb hcs
  have ⟨hh1, hh2, _⟩ := hodgkin_bounds haa.le hbb.le (add_pos haa hbb) hcs
  refine ⟨hc1, hc2, hh1, hh2, ?_⟩
  intro hw hv
  have hab : 0 ≤ ab := gaussianFieldOverlap_nonneg x w α y v β hα hβ hw hv
  exact tanimoto_le_hodgkin_le_carbo haa hbb hab hcs

/-- **Theorem 1l-3 — Concrete 3D Gaussian Field Attainment of Both Tanimoto Endpoints (`-1/3` and `1`).**
Exhibits explicit 1-atom positive-width 3D Gaussian fields with identical geometry (`x = (0,0,0)`,
`α = 1`) and opposite vs. identical signed charges (`w = +1` vs `v = -1` / `w = +1`) having
strictly positive self-overlap `0 < O(pos, pos)` (and equal `O(neg, neg)`) and attaining BOTH exact
endpoints `tanimotoIndex = -(1 / 3)` and `tanimotoIndex = 1`. -/
theorem gaussianFieldOverlap_eon_neg_third_witness :
    let x : Fin 1 → (Fin 3 → ℝ) := ![![0, 0, 0]]
    let α : Fin 1 → ℝ := ![1]
    let wPos : Fin 1 → ℝ := ![1]
    let wNeg : Fin 1 → ℝ := ![-1]
    0 < gaussianFieldOverlap x wPos α x wPos α ∧
    tanimotoIndex
      (gaussianFieldOverlap x wPos α x wPos α)
      (gaussianFieldOverlap x wNeg α x wNeg α)
      (gaussianFieldOverlap x wPos α x wNeg α) = -(1 / 3 : ℝ) ∧
    tanimotoIndex
      (gaussianFieldOverlap x wPos α x wPos α)
      (gaussianFieldOverlap x wPos α x wPos α)
      (gaussianFieldOverlap x wPos α x wPos α) = 1 := by
  intro x α wPos wNeg
  have hα : ∀ i : Fin 1, 0 < α i := by
    intro i; fin_cases i; simp [α]
  have hwPos : ∀ i : Fin 1, 0 ≤ wPos i := by
    intro i; fin_cases i; simp [wPos]
  have haa_pos : 0 < gaussianFieldOverlap x wPos α x wPos α :=
    gaussianFieldOverlap_self_pos_of_pos_weights x wPos α hα hwPos 0 (by simp [wPos])
  have hbb_eq :
      gaussianFieldOverlap x wNeg α x wNeg α = gaussianFieldOverlap x wPos α x wPos α := by
    unfold gaussianFieldOverlap
    simp [wNeg, wPos]
  have hab_eq :
      gaussianFieldOverlap x wPos α x wNeg α = -gaussianFieldOverlap x wPos α x wPos α := by
    unfold gaussianFieldOverlap
    simp [wNeg, wPos]
  refine ⟨haa_pos, ?_, tanimoto_self haa_pos⟩
  rw [hbb_eq, hab_eq]
  exact tanimoto_neg_self haa_pos

/-- Finite empirical Gram matrix `G i j = ∑ m, φ i m * φ j m` induced by a finite feature map
(such as discrete fixed-frame Gaussian-grid overlap inner products). -/
def empiricalGram {N M : ℕ} (φ : Fin N → Fin M → ℝ) : Matrix (Fin N) (Fin N) ℝ :=
  Matrix.of fun i j => ∑ m : Fin M, φ i m * φ j m

/-- **Theorem 1m — Finite Empirical Feature Gram Matrix is `PosSemidef`.** -/
theorem gram_posSemidef {N M : ℕ} (φ : Fin N → Fin M → ℝ) :
    (empiricalGram φ).PosSemidef := by
  have hEq : empiricalGram φ = (Matrix.of φ) * (Matrix.of φ)ᴴ := by
    ext i j
    simp [empiricalGram, Matrix.mul_apply]
  rw [hEq]
  exact Matrix.posSemidef_self_mul_conjTranspose (Matrix.of φ)

end TheoremFamily1

/-! ## 2. Theorem Family 2 — 2-Point Radial Incompleteness (Central-Inversion Blindness)
& Typed 3-Point Pharmacophore Separation -/

section TheoremFamily2

/-- **Theorem 2a — Central-Inversion Invariance of ALL Pair-Dependent 2-Point Radial Functionals
(Debye Scattering Blindness).**
Even allowing arbitrary atom-pair-dependent weights or element-typed radial kernels
`g i j (‖x_i - x_j‖₂²)` (covering the Debye scattering sum `∑_i ∑_j f_i f_j sinc(q r_ij)`),
central spatial inversion `x ↦ -x` (`-I₃ ∈ O(3)`, `det = -1`) leaves every 2-point squared-distance
functional identically invariant. -/
theorem weighted_pairwise_sqDist3_reflection_invariant {N : ℕ}
    (g : Fin N → Fin N → ℝ → ℝ) (x : Fin N → (Fin 3 → ℝ)) :
    ∑ i : Fin N, ∑ j : Fin N, g i j (sqDist3 (-x i) (-x j)) =
      ∑ i : Fin N, ∑ j : Fin N, g i j (sqDist3 (x i) (x j)) := by
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [sqDist3_neg_neg]

/-- **Theorem 2a' — Pair-Independent 2-Point Radial Functional Central-Inversion Invariance.**
Specialization of `weighted_pairwise_sqDist3_reflection_invariant` to a single radial function
`f : ℝ → ℝ`: `∑ i, ∑ j, f (sqDist3 (-x i) (-x j)) = ∑ i, ∑ j, f (sqDist3 (x i) (x j))`. -/
theorem pairwise_sqDist3_functional_reflection_invariant {N : ℕ}
    (f : ℝ → ℝ) (x : Fin N → (Fin 3 → ℝ)) :
    ∑ i : Fin N, ∑ j : Fin N, f (sqDist3 (-x i) (-x j)) =
      ∑ i : Fin N, ∑ j : Fin N, f (sqDist3 (x i) (x j)) :=
  weighted_pairwise_sqDist3_reflection_invariant (fun _ _ => f) x

/-- Standard right-corner **labeled** (ordered-tuple) tetrahedron `(0, e₀, e₁, e₂)` in `ℝ³`.
*(As an unlabeled point cloud, `tet0` has `C₃ᵥ` symmetry (not formalized); as an ordered/labeled
4-atom chiral center with 4 distinct substituents, `tet0` and `-tet0` are non-superposable under
`SE(3)`. See `scaleneTet` / `scalene_chiral_tetrahedron_unlabeled_SE3_obstruction` for the
unlabeled permutation-invariant obstruction.)* -/
def tet0 : Fin 4 → (Fin 3 → ℝ) :=
  ![![0, 0, 0], ![1, 0, 0], ![0, 1, 0], ![0, 0, 1]]

/-- **Theorem 2b — Concrete Labeled Chiral Tetrahedron Witness to 2-Point Radial Blindness.**
For the ordered/labeled tetrahedron `tet0 = (0, e₀, e₁, e₂)` and its central inversion `-tet0`:
1. All pairwise squared distances `sqDist3` coincide identically;
2. Every pair-dependent 2-point radial functional `g : Fin 4 → Fin 4 → ℝ → ℝ` (and hence every
   `f : ℝ → ℝ`) takes the exact same value on `-tet0` and `tet0`;
3. Their signed orientation determinants are strictly opposite and nonzero:
   `signedTetVol tet0 = 1` and `signedTetVol (fun k => -tet0 k) = -1`;
4. No label-preserving proper rigid motion `(R ∈ O(3), R.det = 1, t ∈ ℝ³)` superposes `tet0`
   onto `-tet0`. -/
theorem chiral_tetrahedron_debye_blind_witness :
    (∀ i j : Fin 4, sqDist3 (-tet0 i) (-tet0 j) = sqDist3 (tet0 i) (tet0 j)) ∧
    (∀ g : Fin 4 → Fin 4 → ℝ → ℝ,
      ∑ i : Fin 4, ∑ j : Fin 4, g i j (sqDist3 (-tet0 i) (-tet0 j)) =
        ∑ i : Fin 4, ∑ j : Fin 4, g i j (sqDist3 (tet0 i) (tet0 j))) ∧
    (∀ f : ℝ → ℝ,
      ∑ i : Fin 4, ∑ j : Fin 4, f (sqDist3 (-tet0 i) (-tet0 j)) =
        ∑ i : Fin 4, ∑ j : Fin 4, f (sqDist3 (tet0 i) (tet0 j))) ∧
    signedTetVol tet0 = 1 ∧
    signedTetVol (fun k => -tet0 k) = -1 ∧
    ¬ ∃ (R : Matrix (Fin 3) (Fin 3) ℝ) (t : Fin 3 → ℝ),
      R ∈ Matrix.orthogonalGroup (Fin 3) ℝ ∧ R.det = 1 ∧
      ∀ k : Fin 4, R *ᵥ tet0 k + t = -tet0 k := by
  have hv1 : signedTetVol tet0 = 1 := by
    unfold signedTetVol
    rw [Matrix.det_fin_three]
    simp [tet0]
  have hv2 : signedTetVol (fun k => -tet0 k) = -1 := by
    unfold signedTetVol
    rw [Matrix.det_fin_three]
    simp [tet0]
  refine ⟨fun i j => sqDist3_neg_neg (tet0 i) (tet0 j),
    fun g => weighted_pairwise_sqDist3_reflection_invariant g tet0,
    fun f => pairwise_sqDist3_functional_reflection_invariant f tet0,
    hv1, hv2, ?_⟩
  rintro ⟨R, t, _, hdet, hmap⟩
  have hfun : (fun k : Fin 4 => R *ᵥ tet0 k + t) = (fun k : Fin 4 => -tet0 k) := funext hmap
  have hcontra := congrArg signedTetVol hfun
  rw [signedTetVol_affine_aux R t tet0, hdet, one_mul, hv1, hv2] at hcontra
  norm_num at hcontra

/-- Explicit 3-point scalene pharmacophore triangle `((0,0,0), (1,0,0), (0,2,0))`. -/
def pharmTri : Fin 3 → (Fin 3 → ℝ) :=
  ![![0, 0, 0], ![1, 0, 0], ![0, 2, 0]]

/-- First chemical-type assignment `![0, 1, 2]` on `pharmTri`. -/
def pharmLbl₁ : Fin 3 → Fin 3 := ![0, 1, 2]

/-- Second chemical-type assignment `![0, 2, 1]` on `pharmTri` (swapping types `1` and `2`). -/
def pharmLbl₂ : Fin 3 → Fin 3 := ![0, 2, 1]

/-- Sum of squared distances between all ordered atom pairs carrying chemical types `(a, b)`. -/
def typedPairSqDistSum {N : ℕ} {τ : Type*} [DecidableEq τ]
    (x : Fin N → (Fin 3 → ℝ)) (lbl : Fin N → τ) (a b : τ) : ℝ :=
  ∑ i : Fin N, ∑ j : Fin N, if lbl i = a ∧ lbl j = b then sqDist3 (x i) (x j) else 0

/-- **Theorem 2c — Untyped vs. Typed 3-Point Pharmacophore Separation Witness.**
On the 3-point scalene pharmacophore `pharmTri = ((0,0,0), (1,0,0), (0,2,0))` with chemical-type
assignments `pharmLbl₁ = ![0, 1, 2]` and `pharmLbl₂ = ![0, 2, 1]`:
1. Reindexing into canonical type order via `π = Equiv.swap 1 2` produces a distinct coordinate
   tuple `tri₂ := pharmTri ∘ π ≠ pharmTri` whose untyped 2-point radial functional
   `∑ i, ∑ j, f (sqDist3 ...)` equals that of `pharmTri` for EVERY `f : ℝ → ℝ`;
2. The typed `(0, 1)` pair squared distance strictly separates the two pharmacophores:
   `typedPairSqDistSum pharmTri pharmLbl₁ 0 1 = 1` vs
   `typedPairSqDistSum pharmTri pharmLbl₂ 0 1 = 4` (`1 ≠ 4`);
3. No `E(3)` rigid motion `(R ∈ O(3), t ∈ ℝ³)` maps `(pharmTri, pharmLbl₁)` to `(pharmTri, pharmLbl₂)`
   while preserving chemical types. -/
theorem untyped_vs_typed_pharmacophore_triangle_witness :
    let tri₂ : Fin 3 → (Fin 3 → ℝ) := fun i => pharmTri (Equiv.swap (1 : Fin 3) 2 i)
    tri₂ ≠ pharmTri ∧
    (∀ f : ℝ → ℝ,
      ∑ i : Fin 3, ∑ j : Fin 3, f (sqDist3 (tri₂ i) (tri₂ j)) =
        ∑ i : Fin 3, ∑ j : Fin 3, f (sqDist3 (pharmTri i) (pharmTri j))) ∧
    typedPairSqDistSum pharmTri pharmLbl₁ 0 1 = 1 ∧
    typedPairSqDistSum pharmTri pharmLbl₂ 0 1 = 4 ∧
    typedPairSqDistSum pharmTri pharmLbl₁ 0 1 ≠ typedPairSqDistSum pharmTri pharmLbl₂ 0 1 ∧
    ¬ ∃ (R : Matrix (Fin 3) (Fin 3) ℝ) (t : Fin 3 → ℝ),
      R ∈ Matrix.orthogonalGroup (Fin 3) ℝ ∧
      ∀ i j : Fin 3, pharmLbl₁ i = pharmLbl₂ j → R *ᵥ pharmTri i + t = pharmTri j := by
  intro tri₂
  have hne : tri₂ ≠ pharmTri := by
    intro heq
    have h1 : tri₂ 1 0 = pharmTri 1 0 := congrFun (congrFun heq 1) 0
    simp [tri₂, pharmTri] at h1
  have hunt : ∀ f : ℝ → ℝ,
      ∑ i : Fin 3, ∑ j : Fin 3, f (sqDist3 (tri₂ i) (tri₂ j)) =
        ∑ i : Fin 3, ∑ j : Fin 3, f (sqDist3 (pharmTri i) (pharmTri j)) := by
    intro f
    let π := Equiv.swap (1 : Fin 3) 2
    calc
      ∑ i : Fin 3, ∑ j : Fin 3, f (sqDist3 (pharmTri (π i)) (pharmTri (π j)))
          = ∑ i : Fin 3, ∑ j : Fin 3, f (sqDist3 (pharmTri (π i)) (pharmTri j)) := by
              refine Finset.sum_congr rfl fun i _ =>
                Equiv.sum_comp π (fun j => f (sqDist3 (pharmTri (π i)) (pharmTri j)))
      _ = ∑ i : Fin 3, ∑ j : Fin 3, f (sqDist3 (pharmTri i) (pharmTri j)) :=
            Equiv.sum_comp π (fun i => ∑ j : Fin 3, f (sqDist3 (pharmTri i) (pharmTri j)))
  have ht1 : typedPairSqDistSum pharmTri pharmLbl₁ 0 1 = 1 := by
    unfold typedPairSqDistSum
    simp [Fin.sum_univ_three, pharmLbl₁, pharmTri, sqDist3, sqNorm3]
  have ht2 : typedPairSqDistSum pharmTri pharmLbl₂ 0 1 = 4 := by
    unfold typedPairSqDistSum
    simp [Fin.sum_univ_three, pharmLbl₂, pharmTri, sqDist3, sqNorm3]
    norm_num
  have hno_iso : ¬ ∃ (R : Matrix (Fin 3) (Fin 3) ℝ) (t : Fin 3 → ℝ),
      R ∈ Matrix.orthogonalGroup (Fin 3) ℝ ∧
      ∀ i j : Fin 3, pharmLbl₁ i = pharmLbl₂ j → R *ᵥ pharmTri i + t = pharmTri j := by
    rintro ⟨R, t, hR, hmap⟩
    have h0 : R *ᵥ pharmTri 0 + t = pharmTri 0 := hmap 0 0 (by decide)
    have h1 : R *ᵥ pharmTri 1 + t = pharmTri 2 := hmap 1 2 (by decide)
    have hdist := sqDist3_orth_translate_invariant hR t (pharmTri 0) (pharmTri 1)
    rw [h0, h1] at hdist
    have hd02 : sqDist3 (pharmTri 0) (pharmTri 2) = 4 := by
      simp [sqDist3, sqNorm3, pharmTri, Fin.sum_univ_three]; norm_num
    have hd01 : sqDist3 (pharmTri 0) (pharmTri 1) = 1 := by
      simp [sqDist3, sqNorm3, pharmTri, Fin.sum_univ_three]
    linarith
  exact ⟨hne, hunt, ht1, ht2, by rw [ht1, ht2]; norm_num, hno_iso⟩

end TheoremFamily2

/-! ## 3. Theorem Family 3 — Exact `SE(3)` Signed-Volume Equivariance,
Racemate Mirror Cancellation (`D5b`), and Unlabeled `SE(3)` Chirality Obstruction -/

section TheoremFamily3

/-- **Theorem 3a — Exact Translation Invariance of `signedTetVol`.** -/
theorem signedTetVol_translate (x : Fin 4 → (Fin 3 → ℝ)) (t : Fin 3 → ℝ) :
    signedTetVol (fun k => x k + t) = signedTetVol x := by
  unfold signedTetVol
  congr 1
  ext r c
  simp only [Matrix.of_apply, Pi.add_apply]
  ring

/-- **Theorem 3b — Exact Linear Equivariance of `signedTetVol` (All `3 × 3` Real Matrices).**
For EVERY `R : Matrix (Fin 3) (Fin 3) ℝ` (including singular and non-orthogonal matrices),
`signedTetVol (fun k => R *ᵥ x k) = R.det * signedTetVol x`. -/
theorem signedTetVol_mulVec (R : Matrix (Fin 3) (Fin 3) ℝ) (x : Fin 4 → (Fin 3 → ℝ)) :
    signedTetVol (fun k => R *ᵥ x k) = R.det * signedTetVol x := by
  simpa using signedTetVol_affine_aux R 0 x

/-- **Theorem 3b' — Combined Affine Equivariance of `signedTetVol`.**
For every `R : Matrix (Fin 3) (Fin 3) ℝ` and `t : Fin 3 → ℝ`,
`signedTetVol (fun k => R *ᵥ x k + t) = R.det * signedTetVol x`. -/
theorem signedTetVol_affine (R : Matrix (Fin 3) (Fin 3) ℝ) (t : Fin 3 → ℝ)
    (x : Fin 4 → (Fin 3 → ℝ)) :
    signedTetVol (fun k => R *ᵥ x k + t) = R.det * signedTetVol x :=
  signedTetVol_affine_aux R t x

/-- **Theorem 3c-0 — Determinant Dichotomy on `O(3)`.**
Every orthogonal matrix `R ∈ O(3)` satisfies `R.det = 1` (proper rotation, `SO(3)`) or
`R.det = -1` (improper reflection / rotoreflection). -/
theorem orth_det_eq_one_or_neg_one {R : Matrix (Fin 3) (Fin 3) ℝ}
    (hR : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ) :
    R.det = 1 ∨ R.det = -1 := by
  have hsq : R.det ^ 2 = 1 := by
    have hmul : Rᵀ * R = 1 := (Matrix.mem_orthogonalGroup_iff' (Fin 3) ℝ).mp hR
    have hdet := congrArg Matrix.det hmul
    rw [Matrix.det_mul, Matrix.det_transpose, Matrix.det_one] at hdet
    nlinarith
  exact sq_eq_one_iff.mp hsq

/-- **Theorem 3c — Exact `det = 1` (`SL(3)` / `SO(3)`) Invariance of `signedTetVol`.** -/
theorem signedTetVol_SO3_invariant {R : Matrix (Fin 3) (Fin 3) ℝ} (hdet : R.det = 1)
    (x : Fin 4 → (Fin 3 → ℝ)) :
    signedTetVol (fun k => R *ᵥ x k) = signedTetVol x := by
  rw [signedTetVol_mulVec, hdet, one_mul]

/-- **Theorem 3d — Exact Equiaffine / `SE(3)` Invariance of `signedTetVol`.**
Holds for every matrix with `R.det = 1` (in particular every proper rotation `R ∈ SO(3)`) and
every translation `t ∈ ℝ³`. -/
theorem signedTetVol_SE3_invariant {R : Matrix (Fin 3) (Fin 3) ℝ} (hdet : R.det = 1)
    (t : Fin 3 → ℝ) (x : Fin 4 → (Fin 3 → ℝ)) :
    signedTetVol (fun k => R *ᵥ x k + t) = signedTetVol x := by
  rw [signedTetVol_affine, hdet, one_mul]

/-- **Theorem 3e — Exact Sign Reversal Under `det = -1` (Improper `O(3)`) Transformations.** -/
theorem signedTetVol_improper_O3_neg {R : Matrix (Fin 3) (Fin 3) ℝ} (hdet : R.det = -1)
    (x : Fin 4 → (Fin 3 → ℝ)) :
    signedTetVol (fun k => R *ᵥ x k) = -signedTetVol x := by
  rw [signedTetVol_mulVec, hdet, neg_one_mul]

/-- **Theorem 3f — Exact Central-Inversion Negation (`signedTetVol (-x) = -signedTetVol x`).** -/
theorem signedTetVol_neg (x : Fin 4 → (Fin 3 → ℝ)) :
    signedTetVol (fun k => -x k) = -signedTetVol x := by
  have hneg : (fun k : Fin 4 => -x k) = (fun k : Fin 4 => (-1 : Matrix (Fin 3) (Fin 3) ℝ) *ᵥ x k) := by
    funext k
    simp [Matrix.neg_mulVec, Matrix.one_mulVec]
  rw [hneg, signedTetVol_mulVec]
  have hdet : (-1 : Matrix (Fin 3) (Fin 3) ℝ).det = -1 := by
    rw [Matrix.det_neg, Fintype.card_fin, Matrix.det_one]
    norm_num
  rw [hdet, neg_one_mul]

/-- **Theorem 3g-1 — Exact Racemate Mirror Cancellation (`D5b`, Central Inversion).**
An equimolar 50/50 racemic average of any ordered tetrahedron `x` and its central-inversion
enantiomer `-x` has identically zero mean signed volume. -/
theorem racemate_signedTetVol_zero (x : Fin 4 → (Fin 3 → ℝ)) :
    (signedTetVol x + signedTetVol (fun k => -x k)) / 2 = 0 := by
  rw [signedTetVol_neg]
  ring

/-- **Theorem 3g-2 — General Improper-`O(3)` Racemate Mirror Cancellation.**
For ANY improper rigid motion (`R ∈ O(3)` with `R.det = -1`, and any translation `t ∈ ℝ³`),
the 50/50 average of `signedTetVol` on `x` and its mirror enantiomer `R *ᵥ x + t` vanishes
identically. -/
theorem racemate_improper_O3_signedTetVol_zero
    {R : Matrix (Fin 3) (Fin 3) ℝ} (_hR : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ)
    (hdet : R.det = -1) (t : Fin 3 → ℝ)
    (x : Fin 4 → (Fin 3 → ℝ)) :
    (signedTetVol x + signedTetVol (fun k => R *ᵥ x k + t)) / 2 = 0 := by
  rw [signedTetVol_affine, hdet]
  ring

/-- Asymmetric scalene tetrahedron `(0, (1,0,0), (0,2,0), (0,0,3))` whose 4 vertices have strictly
distinct computed pairwise **squared**-distance sums `{14, 16, 22, 32}`. -/
def scaleneTet : Fin 4 → (Fin 3 → ℝ) :=
  ![![0, 0, 0], ![1, 0, 0], ![0, 2, 0], ![0, 0, 3]]

/-- **Theorem 3h — Unlabeled (Permutation-Invariant) `SE(3)` Chirality Obstruction Witness.**
For `scaleneTet = (0, (1,0,0), (0,2,0), (0,0,3))`, its central inversion `-scaleneTet` has
identical pairwise `sqDist3` (so every 2-point radial functional coincides by Theorem 2a), nonzero
opposite signed orientation determinants `6` and `-6`, AND even allowing ARBITRARY vertex
relabelings `σ : Equiv.Perm (Fin 4)`, there exists NO proper rigid motion
`(R ∈ O(3), R.det = 1, t ∈ ℝ³)` satisfying `∀ k, R *ᵥ scaleneTet k + t = -scaleneTet (σ k)`. -/
theorem scalene_chiral_tetrahedron_unlabeled_SE3_obstruction :
    (∀ i j : Fin 4, sqDist3 (-scaleneTet i) (-scaleneTet j) = sqDist3 (scaleneTet i) (scaleneTet j)) ∧
    signedTetVol scaleneTet = 6 ∧
    signedTetVol (fun k => -scaleneTet k) = -6 ∧
    ¬ ∃ (R : Matrix (Fin 3) (Fin 3) ℝ) (t : Fin 3 → ℝ) (σ : Equiv.Perm (Fin 4)),
      R ∈ Matrix.orthogonalGroup (Fin 3) ℝ ∧ R.det = 1 ∧
      ∀ k : Fin 4, R *ᵥ scaleneTet k + t = -scaleneTet (σ k) := by
  have hvol : signedTetVol scaleneTet = 6 := by
    unfold signedTetVol
    rw [Matrix.det_fin_three]
    simp [scaleneTet]
    norm_num
  have hnegvol : signedTetVol (fun k => -scaleneTet k) = -6 := by
    rw [signedTetVol_neg, hvol]
  refine ⟨fun i j => sqDist3_neg_neg (scaleneTet i) (scaleneTet j), hvol, hnegvol, ?_⟩
  rintro ⟨R, t, σ, hR, hdet, hmap⟩
  -- Every vertex squared-distance sum `S(i) = ∑ j, sqDist3 (scaleneTet i) (scaleneTet j)` is preserved by σ.
  have hdist_eq : ∀ i j : Fin 4,
      sqDist3 (scaleneTet (σ i)) (scaleneTet (σ j)) = sqDist3 (scaleneTet i) (scaleneTet j) := by
    intro i j
    calc
      sqDist3 (scaleneTet (σ i)) (scaleneTet (σ j))
          = sqDist3 (-scaleneTet (σ i)) (-scaleneTet (σ j)) := (sqDist3_neg_neg _ _).symm
      _ = sqDist3 (R *ᵥ scaleneTet i + t) (R *ᵥ scaleneTet j + t) := by rw [hmap i, hmap j]
      _ = sqDist3 (scaleneTet i) (scaleneTet j) := sqDist3_orth_translate_invariant hR t _ _
  have hrow_eq : ∀ i : Fin 4,
      (∑ j : Fin 4, sqDist3 (scaleneTet (σ i)) (scaleneTet j)) =
        ∑ j : Fin 4, sqDist3 (scaleneTet i) (scaleneTet j) := by
    intro i
    rw [← Equiv.sum_comp σ (fun j => sqDist3 (scaleneTet (σ i)) (scaleneTet j))]
    refine Finset.sum_congr rfl fun j _ => hdist_eq i j
  have hS0 : (∑ j : Fin 4, sqDist3 (scaleneTet 0) (scaleneTet j)) = 14 := by
    simp [Fin.sum_univ_four, scaleneTet, sqDist3, sqNorm3, Fin.sum_univ_three]; norm_num
  have hS1 : (∑ j : Fin 4, sqDist3 (scaleneTet 1) (scaleneTet j)) = 16 := by
    simp [Fin.sum_univ_four, scaleneTet, sqDist3, sqNorm3, Fin.sum_univ_three]; norm_num
  have hS2 : (∑ j : Fin 4, sqDist3 (scaleneTet 2) (scaleneTet j)) = 22 := by
    simp [Fin.sum_univ_four, scaleneTet, sqDist3, sqNorm3, Fin.sum_univ_three]; norm_num
  have hS3 : (∑ j : Fin 4, sqDist3 (scaleneTet 3) (scaleneTet j)) = 32 := by
    simp [Fin.sum_univ_four, scaleneTet, sqDist3, sqNorm3, Fin.sum_univ_three]; norm_num
  have hσ0 : σ 0 = 0 := by
    have hi := hrow_eq 0
    generalize h : σ 0 = y
    rw [h] at hi
    fin_cases y <;> simp_all
  have hσ1 : σ 1 = 1 := by
    have hi := hrow_eq 1
    generalize h : σ 1 = y
    rw [h] at hi
    fin_cases y <;> simp_all
  have hσ2 : σ 2 = 2 := by
    have hi := hrow_eq 2
    generalize h : σ 2 = y
    rw [h] at hi
    fin_cases y <;> simp_all
  have hσ3 : σ 3 = 3 := by
    have hi := hrow_eq 3
    generalize h : σ 3 = y
    rw [h] at hi
    fin_cases y <;> simp_all
  have hσ_id : ∀ i : Fin 4, σ i = i := by
    intro i
    fin_cases i
    · exact hσ0
    · exact hσ1
    · exact hσ2
    · exact hσ3
  have hfun : (fun k : Fin 4 => R *ᵥ scaleneTet k + t) = (fun k : Fin 4 => -scaleneTet k) := by
    funext k
    rw [hmap k, hσ_id k]
  have hcontra := congrArg signedTetVol hfun
  rw [signedTetVol_SE3_invariant hdet t scaleneTet, hvol, hnegvol] at hcontra
  norm_num at hcontra

end TheoremFamily3

/-! ## 4. Theorem Family 4 — Exact Ion Electrostatic Dipole Origin-Shift Theorem &
COM Translation Invariance (`D3/D4`) -/

section TheoremFamily4

/-- Raw electrostatic dipole moment vector `μ(x, q) = ∑_i q_i x_i ∈ ℝ³`. -/
def dipole3 {N : ℕ} (x : Fin N → (Fin 3 → ℝ)) (q : Fin N → ℝ) : Fin 3 → ℝ :=
  fun k => ∑ i : Fin N, q i * x i k

/-- **Theorem 4a — Exact Ion Electrostatic Dipole Origin-Shift Formula.**
Translating all atomic coordinates by `t ∈ ℝ³` shifts the raw dipole moment by `(∑_i q_i) • t`. -/
theorem dipole3_translate {N : ℕ}
    (x : Fin N → (Fin 3 → ℝ)) (q : Fin N → ℝ) (t : Fin 3 → ℝ) :
    dipole3 (fun i => x i + t) q = dipole3 x q + (∑ i : Fin N, q i) • t := by
  funext k
  simp only [dipole3, Pi.add_apply, Pi.smul_apply, smul_eq_mul, mul_add,
    Finset.sum_add_distrib, ← Finset.sum_mul]

/-- **Theorem 4b — Neutrality Characterization of Raw Dipole Translation Invariance.**
The raw electrostatic dipole `dipole3 x q` is translation-invariant if and only if the total net
charge vanishes (`∑_i q_i = 0`). -/
theorem dipole3_translation_invariant_iff_neutral {N : ℕ}
    (x : Fin N → (Fin 3 → ℝ)) (q : Fin N → ℝ) :
    (∀ t : Fin 3 → ℝ, dipole3 (fun i => x i + t) q = dipole3 x q) ↔ ∑ i : Fin N, q i = 0 := by
  constructor
  · intro hinv
    have h1 := congrFun (hinv (fun _ => 1)) 0
    rw [dipole3_translate] at h1
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, mul_one] at h1
    linarith
  · intro hneutral t
    rw [dipole3_translate, hneutral, zero_smul, add_zero]

/-- Center of mass `x_COM = (∑_i m_i x_i) / (∑_i m_i) ∈ ℝ³`. -/
noncomputable def com3 {N : ℕ} (x : Fin N → (Fin 3 → ℝ)) (m : Fin N → ℝ) : Fin 3 → ℝ :=
  fun k => (∑ i : Fin N, m i * x i k) / (∑ i : Fin N, m i)

/-- Center-of-mass-referenced electrostatic dipole moment `μ_COM = ∑_i q_i (x_i - x_COM) ∈ ℝ³`. -/
noncomputable def comDipole3 {N : ℕ}
    (x : Fin N → (Fin 3 → ℝ)) (m q : Fin N → ℝ) : Fin 3 → ℝ :=
  dipole3 (fun i => x i - com3 x m) q

/-- **Theorem 4c-0 — Exact Translation Equivariance of the Center of Mass.**
Whenever total mass is nonzero (`∑_i m_i ≠ 0`), `com3 (fun i => x i + t) m = com3 x m + t`. -/
theorem com3_translate {N : ℕ}
    (x : Fin N → (Fin 3 → ℝ)) (m : Fin N → ℝ) (hm : ∑ i : Fin N, m i ≠ 0)
    (t : Fin 3 → ℝ) :
    com3 (fun i => x i + t) m = com3 x m + t := by
  funext k
  simp only [com3, Pi.add_apply, mul_add, Finset.sum_add_distrib, ← Finset.sum_mul]
  rw [add_div, mul_div_cancel_left₀ _ hm]

/-- **Theorem 4c — Exact Translation Invariance of `comDipole3` for Arbitrary (Including Charged)
Ions (`D3/D4`).**
Whenever total mass `∑_i m_i ≠ 0`, `comDipole3` is identically translation-invariant for EVERY
charge vector `q` — including net-charged ions `∑_i q_i ≠ 0`. -/
theorem comDipole3_translate_invariant {N : ℕ}
    (x : Fin N → (Fin 3 → ℝ)) (m q : Fin N → ℝ) (hm : ∑ i : Fin N, m i ≠ 0)
    (t : Fin 3 → ℝ) :
    comDipole3 (fun i => x i + t) m q = comDipole3 x m q := by
  unfold comDipole3
  rw [com3_translate x m hm t]
  have hsub : (fun i : Fin N => (x i + t) - (com3 x m + t)) = (fun i => x i - com3 x m) := by
    funext i k
    simp only [Pi.sub_apply, Pi.add_apply]
    ring
  rw [hsub]

/-- **Theorem 4d-1 — Exact Linear Equivariance of `comDipole3` Under Any `3 × 3` Matrix `R`.**
Holds for every `R : Matrix (Fin 3) (Fin 3) ℝ` (in particular every `R ∈ O(3)`). -/
theorem comDipole3_O3_equivariant {N : ℕ}
    (R : Matrix (Fin 3) (Fin 3) ℝ) (x : Fin N → (Fin 3 → ℝ)) (m q : Fin N → ℝ) :
    comDipole3 (fun i => R *ᵥ x i) m q = R *ᵥ comDipole3 x m q := by
  have hcom : com3 (fun i => R *ᵥ x i) m = R *ᵥ com3 x m := by
    funext k
    simp only [com3, Matrix.mulVec, dotProduct, Finset.mul_sum, Finset.sum_div]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun j _ => ?_
    refine Finset.sum_congr rfl fun i _ => by ring
  funext k
  simp only [comDipole3, dipole3, hcom, Pi.sub_apply, Matrix.mulVec, dotProduct,
    Finset.mul_sum, ← Finset.sum_sub_distrib]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => ?_
  refine Finset.sum_congr rfl fun i _ => by ring

/-- **Theorem 4d-2 — Full Affine Equivariance of `comDipole3`.**
For any nonzero total mass `∑_i m_i ≠ 0`, any `R : Matrix (Fin 3) (Fin 3) ℝ`, and any `t ∈ ℝ³`,
`comDipole3 (fun i => R *ᵥ x i + t) m q = R *ᵥ comDipole3 x m q`. -/
theorem comDipole3_affine_equivariant {N : ℕ}
    (R : Matrix (Fin 3) (Fin 3) ℝ) (t : Fin 3 → ℝ)
    (x : Fin N → (Fin 3 → ℝ)) (m q : Fin N → ℝ) (hm : ∑ i : Fin N, m i ≠ 0) :
    comDipole3 (fun i => R *ᵥ x i + t) m q = R *ᵥ comDipole3 x m q := by
  rw [comDipole3_translate_invariant _ m q hm t, comDipole3_O3_equivariant R x m q]

/-- **Theorem 4d-3 — Exact `E(3)` Invariance of `sqNorm3 (comDipole3 x m q)`.**
For any `R ∈ O(3)`, any `t ∈ ℝ³`, any `∑_i m_i ≠ 0`, and arbitrary (including charged) `q`,
the squared Euclidean norm of the COM-referenced dipole moment is identically `E(3)`-invariant. -/
theorem sqNorm3_comDipole3_E3_invariant {N : ℕ}
    {R : Matrix (Fin 3) (Fin 3) ℝ} (hR : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ)
    (t : Fin 3 → ℝ) (x : Fin N → (Fin 3 → ℝ)) (m q : Fin N → ℝ)
    (hm : ∑ i : Fin N, m i ≠ 0) :
    sqNorm3 (comDipole3 (fun i => R *ᵥ x i + t) m q) = sqNorm3 (comDipole3 x m q) := by
  rw [comDipole3_affine_equivariant R t x m q hm]
  exact sqNorm3_orth_invariant hR _

/-- **Theorem 4e — Concrete Charged Heteronuclear Ion Non-Vacuity Witness.**
A 2-atom heteronuclear cation (`x = ((0,0,0), (1,0,0))`, `m = (1, 3)`, `q = (1, 0)`) has net charge
`∑ q = 1 ≠ 0` and total mass `∑ m = 4 ≠ 0`: its raw `dipole3` fails translation invariance under
`t = (1, 0, 0)`, whereas its COM dipole is strictly nonzero (`comDipole3 x m q ≠ 0`, computed
`(-3/4, 0, 0)`) and identically invariant under every translation `t ∈ ℝ³`. -/
theorem charged_ion_dipole_noninvariant_witness :
    let x : Fin 2 → (Fin 3 → ℝ) := ![![0, 0, 0], ![1, 0, 0]]
    let m : Fin 2 → ℝ := ![1, 3]
    let q : Fin 2 → ℝ := ![1, 0]
    (∑ i : Fin 2, q i = 1) ∧
    (∑ i : Fin 2, m i = 4) ∧
    dipole3 (fun i => x i + ![1, 0, 0]) q ≠ dipole3 x q ∧
    comDipole3 x m q ≠ 0 ∧
    (∀ t : Fin 3 → ℝ, comDipole3 (fun i => x i + t) m q = comDipole3 x m q) := by
  intro x m q
  have hq : ∑ i : Fin 2, q i = 1 := by simp [q, Fin.sum_univ_two]
  have hm : ∑ i : Fin 2, m i = 4 := by simp [m, Fin.sum_univ_two]; norm_num
  have hraw_ne : dipole3 (fun i => x i + ![1, 0, 0]) q ≠ dipole3 x q := by
    intro heq
    have h0 := congrFun heq 0
    rw [dipole3_translate, hq] at h0
    simp at h0
  have hcom_ne : comDipole3 x m q ≠ 0 := by
    intro hzero
    have h0 := congrFun hzero 0
    simp [comDipole3, dipole3, com3, x, m, q, Fin.sum_univ_two] at h0
    norm_num at h0
  exact ⟨hq, hm, hraw_ne, hcom_ne, comDipole3_translate_invariant x m q (by rw [hm]; norm_num)⟩

end TheoremFamily4

/-! ## 5. Theorem Family 5 — Schur-Product & Conical Multi-Kernel PSD +
Entrywise Neighborhood Sharpening (`R3D v2` 2D ⊙ 3D Fusion Law) -/

section TheoremFamily5

/-- **Theorem 5a — Conical Closure of Real Positive Semidefinite Matrices.**
For any `A, B : Matrix (Fin N) (Fin N) ℝ` and nonnegative weights `w₁, w₂ ≥ 0`,
`A.PosSemidef → B.PosSemidef → (w₁ • A + w₂ • B).PosSemidef`. -/
theorem posSemidef_conical_comb {N : ℕ}
    {A B : Matrix (Fin N) (Fin N) ℝ} (hA : A.PosSemidef) (hB : B.PosSemidef)
    {w₁ w₂ : ℝ} (hw₁ : 0 ≤ w₁) (hw₂ : 0 ≤ w₂) :
    (w₁ • A + w₂ • B).PosSemidef :=
  (hA.smul hw₁).add (hB.smul hw₂)

/-- **Theorem 5b — Schur Product Theorem (Hadamard Product of PSD Matrices is PSD).**
For any real positive semidefinite matrices `A, B : Matrix (Fin N) (Fin N) ℝ`, their entrywise
Hadamard / Schur product `Matrix.of fun i j => A i j * B i j` (`A ⊙ B`) is positive semidefinite.
Proved directly via the spectral decomposition `A = U D Uᵀ` (`D_k ≥ 0`) of `A`. -/
theorem posSemidef_hadamard_schur {N : ℕ}
    {A B : Matrix (Fin N) (Fin N) ℝ} (hA : A.PosSemidef) (hB : B.PosSemidef) :
    (Matrix.of fun i j : Fin N => A i j * B i j).PosSemidef := by
  have hHerm : (Matrix.of fun i j : Fin N => A i j * B i j).IsHermitian := by
    ext i j
    have hAsym : A j i = A i j := by
      have := congrFun (congrFun hA.isHermitian.eq i) j
      simpa [Matrix.conjTranspose_apply] using this
    have hBsym : B j i = B i j := by
      have := congrFun (congrFun hB.isHermitian.eq i) j
      simpa [Matrix.conjTranspose_apply] using this
    simp [Matrix.conjTranspose_apply, hAsym, hBsym]
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hHerm ?_
  intro x
  let U : Matrix (Fin N) (Fin N) ℝ := (hA.isHermitian.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)
  let d : Fin N → ℝ := hA.isHermitian.eigenvalues
  have hA_spec : ∀ i j : Fin N, A i j = ∑ k : Fin N, d k * (U i k * U j k) := by
    intro i j
    have hspec := congrFun (congrFun hA.isHermitian.spectral_theorem i) j
    simp only [Unitary.conjStarAlgAut_apply, RCLike.ofReal_real_eq_id,
      Matrix.mul_apply, Matrix.diagonal_apply, Matrix.star_eq_conjTranspose,
      Matrix.conjTranspose_apply, star_trivial, Function.comp_apply, id_eq] at hspec
    rw [hspec]
    refine Finset.sum_congr rfl fun l _ => ?_
    simp only [mul_ite, mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte, U, d]
    ring
  have hquad :
      star x ⬝ᵥ ((Matrix.of fun i j : Fin N => A i j * B i j) *ᵥ x) =
        ∑ k : Fin N, d k * (star (fun i => U i k * x i) ⬝ᵥ (B *ᵥ fun i => U i k * x i)) := by
    simp only [dotProduct, mulVec, Matrix.of_apply, star_trivial, Finset.mul_sum]
    have h1 :
        (∑ i : Fin N, ∑ j : Fin N, x i * (A i j * B i j * x j)) =
          ∑ i : Fin N, ∑ j : Fin N, ∑ k : Fin N, d k * ((U i k * x i) * (B i j * (U j k * x j))) := by
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      rw [hA_spec i j, Finset.sum_mul, Finset.sum_mul, Finset.mul_sum]
      refine Finset.sum_congr rfl fun k _ => by ring
    rw [h1]
    calc
      ∑ i : Fin N, ∑ j : Fin N, ∑ k : Fin N, d k * ((U i k * x i) * (B i j * (U j k * x j)))
          = ∑ i : Fin N, ∑ k : Fin N, ∑ j : Fin N,
              d k * ((U i k * x i) * (B i j * (U j k * x j))) :=
            Finset.sum_congr rfl fun i _ => Finset.sum_comm
      _ = ∑ k : Fin N, ∑ i : Fin N, ∑ j : Fin N,
            d k * ((U i k * x i) * (B i j * (U j k * x j))) := Finset.sum_comm
      _ = ∑ k : Fin N, ∑ i : Fin N, ∑ j : Fin N,
            d k * (U i k * x i * (B i j * (U j k * x j))) := rfl
  rw [hquad]
  exact Finset.sum_nonneg fun k _ =>
    mul_nonneg (hA.eigenvalues_nonneg k) (hB.dotProduct_mulVec_nonneg (fun i => U i k * x i))

/-- **Theorem 5c — Entrywise Schur Sharpening & False-Neighbor Suppression on `[0, 1]`.**
Scalar entrywise inequality for normalized similarities `a, b ∈ [0, 1]`:
1. Full chain `0 ≤ a * b ∧ a * b ≤ min a b ∧ min a b ≤ (a + b) / 2 ∧ a * b ≤ (a + b) / 2`;
2. Exact false-neighbor suppression when `a = 0 < b`: `a * b = 0`, `0 < (a + b) / 2`, and
   `0 < (1 - w) * a + w * b` for every strictly interior weight `0 < w < 1`;
3. Symmetrically when `b = 0 < a`: `a * b = 0`, `0 < (a + b) / 2`, and
   `0 < (1 - w) * a + w * b` for every `0 < w < 1`;
4. Unit self-similarity preservation: `a = 1 → b = 1 → a * b = 1`. -/
theorem schur_neighborhood_sharpening {a b : ℝ}
    (ha0 : 0 ≤ a) (ha1 : a ≤ 1) (hb0 : 0 ≤ b) (hb1 : b ≤ 1) :
    (0 ≤ a * b ∧ a * b ≤ min a b ∧ min a b ≤ (a + b) / 2 ∧ a * b ≤ (a + b) / 2) ∧
    (a = 0 → 0 < b → a * b = 0 ∧ 0 < (a + b) / 2 ∧
      ∀ w : ℝ, 0 < w → w < 1 → 0 < (1 - w) * a + w * b) ∧
    (b = 0 → 0 < a → a * b = 0 ∧ 0 < (a + b) / 2 ∧
      ∀ w : ℝ, 0 < w → w < 1 → 0 < (1 - w) * a + w * b) ∧
    (a = 1 → b = 1 → a * b = 1) := by
  have hle_a : a * b ≤ a := by nlinarith
  have hle_b : a * b ≤ b := by nlinarith
  have hle_min : a * b ≤ min a b := le_min hle_a hle_b
  have hmin_avg : min a b ≤ (a + b) / 2 := by
    have h1 : min a b ≤ a := min_le_left a b
    have h2 : min a b ≤ b := min_le_right a b
    linarith
  have hle_avg : a * b ≤ (a + b) / 2 := le_trans hle_min hmin_avg
  refine ⟨⟨mul_nonneg ha0 hb0, hle_min, hmin_avg, hle_avg⟩, ?_, ?_, ?_⟩
  · intro ha hb
    refine ⟨by rw [ha, zero_mul], by linarith, fun w hw0 _ => ?_⟩
    rw [ha]
    nlinarith
  · intro hb ha
    refine ⟨by rw [hb, mul_zero], by linarith, fun w _ hw1 => ?_⟩
    rw [hb]
    nlinarith
  · intro ha hb
    rw [ha, hb, mul_one]

/-- **Theorem 5d — Conditional `R3D v2` 2D ⊙ 3D Multi-Kernel Fusion PSD Closure Law.**
Conditional PSD preservation theorem: GIVEN `K₂.PosSemidef`, `K_shape.PosSemidef`,
`K_elec.PosSemidef`, and nonnegative weights `0 ≤ w_s`, `0 ≤ w_e`, the multiplicative-conical
fused matrix `K₂ ⊙ (w_s • K_shape + w_e • K_elec)` is `PosSemidef`.
*(Within this module, input PSD matrices are certified for raw fixed-frame Gaussian overlaps
via `gaussianFieldOverlap_gram_posSemidef` and finite empirical feature Gram matrices via
`gram_posSemidef`; pose-maximized or Tanimoto-normalized kernels are not proved PSD here.)* -/
theorem r3d_v2_fusion_kernel_psd {N : ℕ}
    {K₂ K_shape K_elec : Matrix (Fin N) (Fin N) ℝ}
    (hK₂ : K₂.PosSemidef) (hKs : K_shape.PosSemidef) (hKe : K_elec.PosSemidef)
    {w_s w_e : ℝ} (hws : 0 ≤ w_s) (hwe : 0 ≤ w_e) :
    (Matrix.of fun i j : Fin N =>
      K₂ i j * (w_s • K_shape + w_e • K_elec) i j).PosSemidef :=
  posSemidef_hadamard_schur hK₂ (posSemidef_conical_comb hKs hKe hws hwe)

end TheoremFamily5

/-! ## 6. Registered `NodeMeta` DAG Records (1-to-1 with All 50 Headline Theorems) -/

section RegisteredNodes

def node_sqDist3_orth_translate_invariant : NodeMeta :=
  { decl := ``sqDist3_orth_translate_invariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1-0 (E(3) SQUARED DISTANCE INVARIANCE): R ∈ O(3), t ∈ ℝ³ → sqDist3 (R *ᵥ x + t) (R *ᵥ y + t) = sqDist3 x y",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1-0)" }

def node_gaussian_product_factorization_R3 : NodeMeta :=
  { decl := ``gaussian_product_factorization_R3, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1A (3D GAUSSIAN PRODUCT FACTORIZATION): for α, β > 0, exp(-α‖r-x‖₂²)exp(-β‖r-y‖₂²) = exp(-(αβ/(α+β))‖x-y‖₂²)exp(-(α+β)‖r-(αx+βy)/(α+β)‖₂²)",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1a)" }

def node_gaussianPairOverlap_eq_integral : NodeMeta :=
  { decl := ``gaussianPairOverlap_eq_integral, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1B (EXACT 3D GAUSSIAN PAIR OVERLAP BOCHNER INTEGRAL): for α, β > 0, ∫_{ℝ³} exp(-α‖r-x‖₂²)exp(-β‖r-y‖₂²) = √((π/(α+β))³) exp(-(αβ/(α+β))‖x-y‖₂²)",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1b)" }

def node_gaussianFieldOverlap_eq_integral : NodeMeta :=
  { decl := ``gaussianFieldOverlap_eq_integral, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1C (3D FIELD OVERLAP BOCHNER INTEGRAL): for α_i, β_j > 0, ∫_{ℝ³} gaussianField(x,w,α) * gaussianField(y,v,β) = gaussianFieldOverlap",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1c)" }

def node_gaussianFieldOverlap_E3_invariant : NodeMeta :=
  { decl := ``gaussianFieldOverlap_E3_invariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1D (E(3) RIGID-MOTION INVARIANCE OF GAUSSIAN FIELD OVERLAP): simultaneous R ∈ O(3), t ∈ ℝ³ leaves gaussianFieldOverlap identically invariant",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1d)" }

def node_gaussianFieldOverlap_symm : NodeMeta :=
  { decl := ``gaussianFieldOverlap_symm, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1E (SYMMETRY OF GAUSSIAN FIELD OVERLAP): gaussianFieldOverlap x w α y v β = gaussianFieldOverlap y v β x w α",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1e)" }

def node_gaussianFieldOverlap_self_nonneg : NodeMeta :=
  { decl := ``gaussianFieldOverlap_self_nonneg, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1F-1 (SELF-OVERLAP NONNEGATIVITY): for α_i > 0 and arbitrary signed weights w, 0 ≤ gaussianFieldOverlap x w α x w α",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1f-1)" }

def node_gaussianFieldOverlap_nonneg : NodeMeta :=
  { decl := ``gaussianFieldOverlap_nonneg, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1F-2 (NONNEGATIVE-WEIGHT CROSS-OVERLAP NONNEGATIVITY): for α_i, β_j > 0 and w_i, v_j ≥ 0, 0 ≤ gaussianFieldOverlap x w α y v β",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1f-2)" }

def node_gaussianFieldOverlap_self_pos_of_pos_weights : NodeMeta :=
  { decl := ``gaussianFieldOverlap_self_pos_of_pos_weights, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1F-3 (STRICT POSITIVITY OF NONTRIVIAL NONNEGATIVE SELF-OVERLAP): α_i > 0, w ≥ 0, ∃ i₀ with w i₀ > 0 → 0 < gaussianFieldOverlap x w α x w α",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1f-3)" }

def node_gaussianFieldOverlap_cauchy_schwarz : NodeMeta :=
  { decl := ``gaussianFieldOverlap_cauchy_schwarz, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1F-4 (CONTINUOUS 3D FIELD CAUCHY-SCHWARZ): for α_i, β_j > 0 and signed w, v, O(A,B)² ≤ O(A,A) O(B,B)",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1f-4)" }

def node_gaussianFieldOverlap_gram_posSemidef : NodeMeta :=
  { decl := ``gaussianFieldOverlap_gram_posSemidef, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1G (FIXED-FRAME 3D GAUSSIAN FIELD GRAM PSD): for α_{a,i} > 0 and arbitrary signed w, fixed-frame overlap matrix G_{ab} = gaussianFieldOverlap(a,b) is PosSemidef",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1g)" }

def node_tanimoto_signed_bounds : NodeMeta :=
  { decl := ``tanimoto_signed_bounds, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1H (EXACT SIGNED TANIMOTO RANGE [-1/3, 1] & BOTH-ENDPOINT IFFS): for 0 ≤ aa, bb, 0 < aa+bb, ab² ≤ aa*bb, 0 < aa+bb-ab, -1/3 ≤ tanimoto ≤ 1, = 1 ↔ aa=bb∧ab=aa, = -1/3 ↔ aa=bb∧ab=-aa",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1h)" }

def node_tanimoto_bounds : NodeMeta :=
  { decl := ``tanimoto_bounds, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1I-1 (NONNEGATIVE TANIMOTO BOUNDS): for 0 ≤ aa, bb, ab, 0 < aa+bb, ab² ≤ aa*bb, 0 ≤ tanimoto ≤ 1",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1i-1)" }

def node_tanimoto_self : NodeMeta :=
  { decl := ``tanimoto_self, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1I-2 (TANIMOTO UPPER ENDPOINT ATTAINMENT): 0 < aa → tanimotoIndex aa aa aa = 1",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1i-2)" }

def node_tanimoto_neg_self : NodeMeta :=
  { decl := ``tanimoto_neg_self, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1I-3 (TANIMOTO LOWER ENDPOINT ATTAINMENT): 0 < aa → tanimotoIndex aa aa (-aa) = -1/3",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1i-3)" }

def node_carbo_bounds : NodeMeta :=
  { decl := ``carbo_bounds, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1J-1 (CARBO [-1, 1] & NONNEGATIVE HODGKIN [0, 1] BOUNDS): for 0 < aa, bb and ab² ≤ aa*bb, -1 ≤ carbo ≤ 1 and 0 ≤ ab → 0 ≤ hodgkin ≤ 1",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1j-1)" }

def node_carbo_self : NodeMeta :=
  { decl := ``carbo_self, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1J-2 (CARBO SELF-SIMILARITY): 0 < aa → carboIndex aa aa aa = 1",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1j-2)" }

def node_hodgkin_bounds : NodeMeta :=
  { decl := ``hodgkin_bounds, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1J-3 (SIGNED & NONNEGATIVE HODGKIN BOUNDS): for 0 ≤ aa, bb, 0 < aa+bb, ab² ≤ aa*bb, -1 ≤ hodgkin ≤ 1 and 0 ≤ ab → 0 ≤ hodgkin",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1j-3)" }

def node_tanimoto_le_hodgkin_le_carbo : NodeMeta :=
  { decl := ``tanimoto_le_hodgkin_le_carbo, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1K (TANIMOTO ≤ HODGKIN ≤ CARBO ORDERING CHAIN): for 0 < aa, bb, 0 ≤ ab, ab² ≤ aa*bb, 0 ≤ Tanimoto ≤ Hodgkin ≤ Carbo ≤ 1",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1k)" }

def node_gaussianFieldOverlap_tanimoto_bounds : NodeMeta :=
  { decl := ``gaussianFieldOverlap_tanimoto_bounds, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1L-1 (3D GAUSSIAN FIELD TANIMOTO BRIDGE): for α_i, β_j > 0 and 0 < O(A,A)+O(B,B), exact [-1/3, 1] range + both endpoint iffs on gaussianFieldOverlap (and [0,1] for w,v ≥ 0)",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1l-1)" }

def node_gaussianFieldOverlap_carbo_hodgkin_bounds : NodeMeta :=
  { decl := ``gaussianFieldOverlap_carbo_hodgkin_bounds, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1L-2 (3D GAUSSIAN FIELD CARBO/HODGKIN BRIDGE): for α_i, β_j > 0 and 0 < O(A,A), O(B,B), Carbo & Hodgkin ∈ [-1,1] and Tanimoto ≤ Hodgkin ≤ Carbo for w,v ≥ 0",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1l-2)" }

def node_gaussianFieldOverlap_eon_neg_third_witness : NodeMeta :=
  { decl := ``gaussianFieldOverlap_eon_neg_third_witness, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1L-3 (3D GAUSSIAN FIELD TANIMOTO ENDPOINT ATTAINMENT WITNESS): explicit positive-width 3D Gaussian clouds attain both -1/3 (opposite charges) and 1 (identical charges)",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1l-3)" }

def node_gram_posSemidef : NodeMeta :=
  { decl := ``gram_posSemidef, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1M (FINITE EMPIRICAL GRAM MATRIX PSD): empiricalGram φ (discrete fixed-frame feature inner products) is PosSemidef",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 1m)" }

def node_weighted_pairwise_sqDist3_reflection_invariant : NodeMeta :=
  { decl := ``weighted_pairwise_sqDist3_reflection_invariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 2A (PAIR-DEPENDENT 2-POINT CENTRAL-INVERSION BLINDNESS / DEBYE FORM): every weighted/typed 2-point functional ∑_i ∑_j g i j (‖x_i - x_j‖₂²) is invariant under x ↦ -x",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 2a)" }

def node_pairwise_sqDist3_functional_reflection_invariant : NodeMeta :=
  { decl := ``pairwise_sqDist3_functional_reflection_invariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 2A' (PAIR-INDEPENDENT 2-POINT CENTRAL-INVERSION BLINDNESS): ∑_i ∑_j f(‖x_i - x_j‖₂²) is invariant under x ↦ -x",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 2a')" }

def node_chiral_tetrahedron_debye_blind_witness : NodeMeta :=
  { decl := ``chiral_tetrahedron_debye_blind_witness, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 2B (LABELED CHIRAL TETRAHEDRON 2-POINT BLINDNESS WITNESS): ordered tet0=(0,e₀,e₁,e₂) and -tet0 match on all pair-dependent 2-point functionals yet signedTetVol = ±1 and no label-preserving SE(3) map aligns them",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 2b)" }

def node_untyped_vs_typed_pharmacophore_triangle_witness : NodeMeta :=
  { decl := ``untyped_vs_typed_pharmacophore_triangle_witness, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 2C (UNTYPED VS TYPED 3-POINT PHARMACOPHORE SEPARATION): scalene triangle with swapped types shares all untyped 2-point functionals yet typed (0,1) sqDist = 1 vs 4 and admits no type-preserving E(3) congruence",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 2c)" }

def node_signedTetVol_translate : NodeMeta :=
  { decl := ``signedTetVol_translate, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 3A (SIGNED TETRAHEDRAL VOLUME TRANSLATION INVARIANCE): signedTetVol (x + t) = signedTetVol x",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 3a)" }

def node_signedTetVol_mulVec : NodeMeta :=
  { decl := ``signedTetVol_mulVec, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 3B (SIGNED TETRAHEDRAL VOLUME LINEAR EQUIVARIANCE): for every 3×3 matrix R, signedTetVol (R *ᵥ x) = R.det * signedTetVol x",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 3b)" }

def node_signedTetVol_affine : NodeMeta :=
  { decl := ``signedTetVol_affine, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 3B' (SIGNED TETRAHEDRAL VOLUME AFFINE EQUIVARIANCE): for every 3×3 matrix R and t ∈ ℝ³, signedTetVol (R *ᵥ x + t) = R.det * signedTetVol x",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 3b')" }

def node_orth_det_eq_one_or_neg_one : NodeMeta :=
  { decl := ``orth_det_eq_one_or_neg_one, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 3C-0 (O(3) DETERMINANT DICHOTOMY): R ∈ O(3) → R.det = 1 ∨ R.det = -1",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 3c-0)" }

def node_signedTetVol_SO3_invariant : NodeMeta :=
  { decl := ``signedTetVol_SO3_invariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 3C (DET = 1 / SO(3) INVARIANCE OF SIGNED VOLUME): R.det = 1 → signedTetVol (R *ᵥ x) = signedTetVol x",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 3c)" }

def node_signedTetVol_SE3_invariant : NodeMeta :=
  { decl := ``signedTetVol_SE3_invariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 3D (DET = 1 / SE(3) INVARIANCE OF SIGNED VOLUME): R.det = 1 → signedTetVol (R *ᵥ x + t) = signedTetVol x",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 3d)" }

def node_signedTetVol_improper_O3_neg : NodeMeta :=
  { decl := ``signedTetVol_improper_O3_neg, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 3E (DET = -1 / IMPROPER O(3) SIGN FLIP): R.det = -1 → signedTetVol (R *ᵥ x) = -signedTetVol x",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 3e)" }

def node_signedTetVol_neg : NodeMeta :=
  { decl := ``signedTetVol_neg, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 3F (CENTRAL-INVERSION NEGATION): signedTetVol (-x) = -signedTetVol x",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 3f)" }

def node_racemate_signedTetVol_zero : NodeMeta :=
  { decl := ``racemate_signedTetVol_zero, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 3G-1 (RACEMATE MIRROR CANCELLATION D5b): (signedTetVol x + signedTetVol (-x)) / 2 = 0",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 3g-1)" }

def node_racemate_improper_O3_signedTetVol_zero : NodeMeta :=
  { decl := ``racemate_improper_O3_signedTetVol_zero, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 3G-2 (GENERAL IMPROPER-O(3) RACEMATE CANCELLATION): for R ∈ O(3) with R.det = -1 and t ∈ ℝ³, (signedTetVol x + signedTetVol (R *ᵥ x + t)) / 2 = 0",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 3g-2)" }

def node_scalene_chiral_tetrahedron_unlabeled_SE3_obstruction : NodeMeta :=
  { decl := ``scalene_chiral_tetrahedron_unlabeled_SE3_obstruction, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 3H (UNLABELED SE(3) CHIRALITY OBSTRUCTION WITNESS): scaleneTet and -scaleneTet share all pairwise squared distances yet no (R ∈ O(3) with det = 1, t, σ ∈ S₄) maps one to the other",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 3h)" }

def node_dipole3_translate : NodeMeta :=
  { decl := ``dipole3_translate, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 4A (ION DIPOLE ORIGIN-SHIFT FORMULA): dipole3 (x + t) q = dipole3 x q + (∑ q) • t",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 4a)" }

def node_dipole3_translation_invariant_iff_neutral : NodeMeta :=
  { decl := ``dipole3_translation_invariant_iff_neutral, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 4B (DIPOLE TRANSLATION INVARIANCE IFF NEUTRAL): (∀ t, dipole3 (x + t) q = dipole3 x q) ↔ ∑ q = 0",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 4b)" }

def node_com3_translate : NodeMeta :=
  { decl := ``com3_translate, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 4C-0 (CENTER-OF-MASS TRANSLATION EQUIVARIANCE): ∑ m ≠ 0 → com3 (x + t) m = com3 x m + t",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 4c-0)" }

def node_comDipole3_translate_invariant : NodeMeta :=
  { decl := ``comDipole3_translate_invariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 4C (COM-REFERENCED ION DIPOLE TRANSLATION INVARIANCE D3/D4): ∑ m ≠ 0 → comDipole3 (x + t) m q = comDipole3 x m q for arbitrary signed/net-charged q",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 4c)" }

def node_comDipole3_O3_equivariant : NodeMeta :=
  { decl := ``comDipole3_O3_equivariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 4D-1 (COM DIPOLE LINEAR EQUIVARIANCE): for every 3×3 matrix R, comDipole3 (R *ᵥ x) m q = R *ᵥ comDipole3 x m q",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 4d-1)" }

def node_comDipole3_affine_equivariant : NodeMeta :=
  { decl := ``comDipole3_affine_equivariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 4D-2 (COM DIPOLE AFFINE EQUIVARIANCE): ∑ m ≠ 0 → comDipole3 (R *ᵥ x + t) m q = R *ᵥ comDipole3 x m q",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 4d-2)" }

def node_sqNorm3_comDipole3_E3_invariant : NodeMeta :=
  { decl := ``sqNorm3_comDipole3_E3_invariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 4D-3 (E(3) INVARIANCE OF COM DIPOLE SQUARED NORM): ∑ m ≠ 0, R ∈ O(3) → sqNorm3 (comDipole3 (R *ᵥ x + t)) = sqNorm3 (comDipole3 x)",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 4d-3)" }

def node_charged_ion_dipole_noninvariant_witness : NodeMeta :=
  { decl := ``charged_ion_dipole_noninvariant_witness, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 4E (CHARGED HETERONUCLEAR ION WITNESS): net-charged 2-atom ion shifts raw dipole3 under translation while maintaining nonzero translation-invariant comDipole3",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 4e)" }

def node_posSemidef_conical_comb : NodeMeta :=
  { decl := ``posSemidef_conical_comb, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 5A (CONICAL MULTI-KERNEL PSD CLOSURE): A, B PosSemidef, w₁, w₂ ≥ 0 → (w₁ • A + w₂ • B).PosSemidef",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 5a)" }

def node_posSemidef_hadamard_schur : NodeMeta :=
  { decl := ``posSemidef_hadamard_schur, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 5B (SCHUR PRODUCT THEOREM): entrywise Hadamard product A ⊙ B of two real PosSemidef matrices is PosSemidef",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 5b)" }

def node_schur_neighborhood_sharpening : NodeMeta :=
  { decl := ``schur_neighborhood_sharpening, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 5C (ENTRYWISE SCHUR SHARPENING ON [0,1]): 0 ≤ a*b ≤ min a b ≤ (a+b)/2, a=0<b or b=0<a gives a*b=0 while every interior convex blend > 0, and 1*1=1",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 5c)" }

def node_r3d_v2_fusion_kernel_psd : NodeMeta :=
  { decl := ``r3d_v2_fusion_kernel_psd, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 5D (CONDITIONAL R3D v2 2D ⊙ 3D KERNEL FUSION PSD CLOSURE): given K₂, K_shape, K_elec PosSemidef and w_s, w_e ≥ 0, K₂ ⊙ (w_s • K_shape + w_e • K_elec) is PosSemidef",
    paper := "R3D v2 Molecular Field Geometry (Theorem Family 5d)" }

end RegisteredNodes

end Foundation.Rung2
