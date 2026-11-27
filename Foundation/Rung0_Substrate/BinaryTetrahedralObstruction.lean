/-
Rung 0 (substrate) — MATCHED-ORDER-24 DOUBLE-GROUP UNIVERSAL-COVER OBSTRUCTION:
BINARY TETRAHEDRAL `2T` (HURWITZ UNIT QUATERNIONS) VS. OCTAHEDRAL `O ≅ S₄` IN `SU(2)` VS. `SO(3)`
(backing `LT-45`, `LT-116`, and `d406`).

COVERING-MAP CLARIFICATION:
- `2T` is the `SU(2)` double cover of the chiral tetrahedral group `T ≅ A₄` (order `12`), NOT of
  the octahedral group `O ≅ S₄` (whose `SU(2)` double cover is the binary octahedral group `2O` of
  order `48`). The `2T` vs. `S₄` pairing matches group order (`24`), not covering maps.

WHAT THIS MODULE PROVES (kernel-checked, zero custom axioms; Mathlib + `QuaternionSU2` +
`DicyclicDihedralObstruction`):
1. OCTAHEDRAL `O ≅ S₄` (`Equiv.Perm (Fin 4)`, order `24`) BLOCKED IN `SU(2)` & FAITHFUL IN `SO(3)`:
   * `s4_hom_su2_image_subset_pm_one` & `s4_hom_su2_comm`: every homomorphism
     `ρ : Equiv.Perm (Fin 4) →* SU(2)` maps every transposition into `{1, -I₂}` and hence maps ALL
     of `S₄` into `{1, -I₂}` (abelian image, cardinality `≤ 2`, non-injective).
   * `s4ToSO3` & `s4ToSO3_injective`: explicit faithful homomorphism
     `Equiv.Perm (Fin 4) →* Matrix.specialOrthogonalGroup (Fin 3) ℝ` via signed permutation action
     on the four regular-tetrahedron vertices `(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)`.
2. BINARY TETRAHEDRAL `2T` (order `24`, Hurwitz unit quaternions) FAITHFUL IN `SU(2)` & BLOCKED IN
   `SO(3)`:
   * `BinaryTetrahedral : Subgroup (unitary ℍ)`: the 24 Hurwitz unit quaternions
     `{±1, ±i, ±j, ±k, ½(±1 ± i ± j ± k)}`, proved to have `Fintype.card BinaryTetrahedral = 24`,
     non-abelian (`qI * qJ ≠ qJ * qI`), unique non-identity involution `zElem = -1`, and explicit
     double-commutator identity `zElem = [[ω, qJ], [ω, qI]]`.
   * `binaryTetrahedralToSU2` & `binaryTetrahedralToSU2_injective`: faithful inclusion of `2T` into
     `SU(2) = Matrix.specialUnitaryGroup (Fin 2) ℂ`.
   * `binaryTetrahedral_no_faithful_so3` (`LT-116` Center Symmetry Obstruction in `SO(3)`): EVERY
     homomorphism `ρ : BinaryTetrahedral →* Matrix.specialOrthogonalGroup (Fin 3) ℝ` MUST kill the
     unique central involution `zElem` (`ρ zElem = 1`), and hence is NOT injective! (Proved by
     pure elementary linear algebra: any nontrivial involution in `SO(3)` is orthogonally conjugate
     to `diag(1, -1, -1)`, forcing its centralizer commutators into the abelian group `SO(2)`, so
     every double commutator maps to `1`, contradicting `zElem = [[ω, qJ], [ω, qI]]`.)
3. EXPLICIT `2`-TO-`1` ADJOINT MAP `2T →* SO(3)` & MATCHED-ORDER-24 CONTRAST:
   * `binaryTetrahedralAdjointSO3 : BinaryTetrahedral →* Matrix.specialOrthogonalGroup (Fin 3) ℝ`:
     explicit adjoint rotation `v ↦ q v q̄` on pure imaginary quaternions `(i, j, k)`, proved to have
     exact kernel `{1, zElem}`, non-abelian image (`Ad(qI)` and `Ad(ω)` do not commute), and image
     cardinality `12 = |2T / {±1}|` (`binaryTetrahedral_universal_cover_so3`; identification of the
     image with `T ≅ A₄` is not formalized here).
   * `binaryTetrahedral_not_iso_s4`: `IsEmpty (BinaryTetrahedral ≃* Equiv.Perm (Fin 4))`.
   * `matched_order24_2T_vs_S4_su2_vs_so3`: `2T` and `S₄` both have order `24`; `2T` embeds
     faithfully in `SU(2)` and NEVER faithfully in `SO(3)`, whereas `S₄` embeds faithfully in
     `SO(3)` and has ONLY abelian image of cardinality `≤ 2` (never injective) in `SU(2)`.

SCOPE (honest; do not round up):
- Pure algebraic and linear-algebraic theorems on `Equiv.Perm (Fin 4)`, `BinaryTetrahedral`,
  `SU(2) = Matrix.specialUnitaryGroup (Fin 2) ℂ`, and `SO(3) = Matrix.specialOrthogonalGroup (Fin 3) ℝ`.
- Does NOT formalize 3-diamond spatial lattices or empirical `d406` training runs.
-/
import Mathlib
import Foundation.Meta
import Foundation.Upstream.QuaternionSU2
import Foundation.Rung0_Substrate.DicyclicDihedralObstruction

namespace Foundation.Rung0.BinaryTetrahedralObstruction

open Foundation.Meta
open Foundation.Rung0.DicyclicDihedralObstruction
  (SU2 negOneSU2 negOneSU2_ne_one negOneSU2_sq negOneSU2_mem_center su2_sq_eq_one_iff)
open scoped Matrix Quaternion

/-! ## Part 1: Octahedral `O ≅ S₄` (`Equiv.Perm (Fin 4)`) — Blocked in `SU(2)`, Faithful in `SO(3)` -/

/-- Every homomorphism `ρ : Equiv.Perm (Fin 4) →* SU(2)` maps ALL elements into `{1, -I₂}`:
every transposition has order `2` and therefore maps into the multiplicatively closed set
`{1, -I₂}`, and transpositions generate `S₄`. -/
theorem s4_hom_su2_image_subset_pm_one (ρ : Equiv.Perm (Fin 4) →* SU2) (g : Equiv.Perm (Fin 4)) :
    ρ g = 1 ∨ ρ g = negOneSU2 := by
  induction g using Equiv.Perm.swap_induction_on with
  | one => exact Or.inl (map_one ρ)
  | swap_mul f x y _ ih =>
    have hswap_sq : (Equiv.swap x y : Equiv.Perm (Fin 4)) ^ 2 = 1 := by
      rw [sq, Equiv.swap_mul_self]
    have hρswap : ρ (Equiv.swap x y) = 1 ∨ ρ (Equiv.swap x y) = negOneSU2 :=
      (su2_sq_eq_one_iff (ρ (Equiv.swap x y))).mp (by rw [← map_pow, hswap_sq, map_one])
    rw [map_mul]
    rcases hρswap with hs | hs <;> rcases ih with hf | hf
    · left; rw [hs, hf, mul_one]
    · right; rw [hs, hf, one_mul]
    · right; rw [hs, hf, mul_one]
    · left; rw [hs, hf, ← sq, negOneSU2_sq]

/-- Every homomorphism `Equiv.Perm (Fin 4) →* SU(2)` has abelian image. -/
theorem s4_hom_su2_comm (ρ : Equiv.Perm (Fin 4) →* SU2) (g h : Equiv.Perm (Fin 4)) :
    ρ g * ρ h = ρ h * ρ g := by
  rcases s4_hom_su2_image_subset_pm_one ρ g with hg | hg <;>
  rcases s4_hom_su2_image_subset_pm_one ρ h with hh | hh <;>
    simp [hg, hh]

/-- The image of any homomorphism `Equiv.Perm (Fin 4) →* SU(2)` has cardinality `≤ 2`. -/
theorem s4_hom_su2_card_range_le_two (ρ : Equiv.Perm (Fin 4) →* SU2) :
    Nat.card ρ.range ≤ 2 := by
  let f : ρ.range → Bool := fun x => @decide (x.1 = 1) (Classical.propDecidable _)
  have hf : Function.Injective f := by
    rintro ⟨x, g, hgx⟩ ⟨y, h, hhy⟩ hEq
    apply Subtype.ext
    dsimp only
    rcases s4_hom_su2_image_subset_pm_one ρ g with hg | hg <;>
    rcases s4_hom_su2_image_subset_pm_one ρ h with hh | hh
    · rw [← hgx, ← hhy, hg, hh]
    · exfalso
      have hx : x = 1 := hgx.symm.trans hg
      have hy : y = negOneSU2 := hhy.symm.trans hh
      subst hx; subst hy
      simp only [f, decide_true, decide_eq_false_iff_not.mpr negOneSU2_ne_one] at hEq
      exact Bool.noConfusion hEq
    · exfalso
      have hx : x = negOneSU2 := hgx.symm.trans hg
      have hy : y = 1 := hhy.symm.trans hh
      subst hx; subst hy
      simp only [f, decide_true, decide_eq_false_iff_not.mpr negOneSU2_ne_one] at hEq
      exact Bool.noConfusion hEq
    · rw [← hgx, ← hhy, hg, hh]
  calc
    Nat.card ρ.range ≤ Nat.card Bool := Nat.card_le_card_of_injective f hf
    _ = 2 := by simp

/-- No injective homomorphism `Equiv.Perm (Fin 4) →* SU(2)` exists (`24 > 2`). -/
theorem s4_no_injective_hom_su2 (ρ : Equiv.Perm (Fin 4) →* SU2) :
    ¬ Function.Injective ρ := by
  intro hinj
  have hcard : Nat.card (Equiv.Perm (Fin 4)) = Nat.card ρ.range :=
    Nat.card_congr (Equiv.ofBijective (fun g => (⟨ρ g, ⟨g, rfl⟩⟩ : ρ.range))
      ⟨fun a b h => hinj (congrArg Subtype.val h), fun ⟨_, g, hg⟩ => ⟨g, Subtype.ext hg⟩⟩)
  have h24 : Nat.card (Equiv.Perm (Fin 4)) = 24 := by
    rw [Nat.card_eq_fintype_card, Fintype.card_perm, Fintype.card_fin]
    decide
  have hle := s4_hom_su2_card_range_le_two ρ
  omega

/-! ### Explicit Faithful `SO(3)` Embedding of `S₄ = Equiv.Perm (Fin 4)` -/

noncomputable section S4ToSO3

/-- The four regular-tetrahedron vertices in `ℝ³` (opposite corners of the unit cube). -/
private def tetVert : Fin 4 → Fin 3 → ℝ
  | ⟨0, _⟩ => ![1, 1, 1]
  | ⟨1, _⟩ => ![1, -1, -1]
  | ⟨2, _⟩ => ![-1, 1, -1]
  | ⟨3, _⟩ => ![-1, -1, 1]

private lemma tetVert_sum_zero (i : Fin 3) : (∑ k : Fin 4, tetVert k i) = 0 := by
  fin_cases i <;> simp [tetVert, Fin.sum_univ_four]

private lemma tetVert_dot (k m : Fin 4) :
    (∑ j : Fin 3, tetVert k j * tetVert m j) = if k = m then 3 else -1 := by
  fin_cases k <;> fin_cases m <;> simp [tetVert, Fin.sum_univ_three] <;> norm_num

private lemma tetVert_prod_coords (k : Fin 4) :
    tetVert k 0 * tetVert k 1 * tetVert k 2 = 1 := by
  fin_cases k <;> simp [tetVert]

private lemma tetVert_injective : Function.Injective tetVert := by
  intro a b hab
  fin_cases a <;> fin_cases b
  all_goals first
    | rfl
    | (have h0 := congrFun hab 0; have h1 := congrFun hab 1; simp [tetVert] at h0 h1; linarith)

/-- Signed tetrahedral permutation matrix in `M₃(ℝ)` acting by `v_k ↦ sign(σ) · v_{σ k}`. -/
def s4Mat (σ : Equiv.Perm (Fin 4)) : Matrix (Fin 3) (Fin 3) ℝ :=
  Matrix.of fun i j =>
    (1 / 4 : ℝ) * ((Equiv.Perm.sign σ : ℤ) : ℝ) * ∑ k : Fin 4, tetVert (σ k) i * tetVert k j

private lemma s4Mat_mulVec_tetVert (σ : Equiv.Perm (Fin 4)) (m : Fin 4) :
    s4Mat σ *ᵥ tetVert m = ((Equiv.Perm.sign σ : ℤ) : ℝ) • tetVert (σ m) := by
  ext i
  simp only [s4Mat, Matrix.mulVec, dotProduct, Matrix.of_apply, Pi.smul_apply, smul_eq_mul]
  have hrearr :
      ∑ j : Fin 3,
        (1 / 4 : ℝ) * ((Equiv.Perm.sign σ : ℤ) : ℝ) *
          (∑ k : Fin 4, tetVert (σ k) i * tetVert k j) * tetVert m j =
      (1 / 4 : ℝ) * ((Equiv.Perm.sign σ : ℤ) : ℝ) *
        ∑ k : Fin 4, tetVert (σ k) i * (∑ j : Fin 3, tetVert k j * tetVert m j) := by
    simp_rw [Finset.mul_sum, Finset.sum_mul]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun j _ => ?_
    ring
  rw [hrearr]
  have hinner :
      ∑ k : Fin 4, tetVert (σ k) i * (∑ j : Fin 3, tetVert k j * tetVert m j) =
      4 * tetVert (σ m) i := by
    have hsum :
        ∑ k : Fin 4, tetVert (σ k) i * (if k = m then (3 : ℝ) else -1) =
        ∑ k : Fin 4, (if k = m then 4 * tetVert (σ k) i else 0) -
        ∑ k : Fin 4, tetVert (σ k) i := by
      rw [← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun k _ => ?_
      split_ifs <;> ring
    simp_rw [tetVert_dot]
    rw [hsum, Finset.sum_ite_eq' Finset.univ m (fun k => 4 * tetVert (σ k) i),
      if_pos (Finset.mem_univ m)]
    have hperm_zero : ∑ k : Fin 4, tetVert (σ k) i = 0 := by
      rw [Equiv.sum_comp σ (fun k => tetVert k i)]
      exact tetVert_sum_zero i
    rw [hperm_zero, sub_zero]
  rw [hinner]
  ring

private lemma basis_from_tetVert (i : Fin 3) :
    (Pi.single i (1 : ℝ) : Fin 3 → ℝ) =
      (1 / 4 : ℝ) • ∑ k : Fin 4, tetVert k i • tetVert k := by
  ext j
  fin_cases i <;> fin_cases j <;>
    simp [tetVert, Fin.sum_univ_four] <;> norm_num

private lemma eq_of_mulVec_tetVert {A B : Matrix (Fin 3) (Fin 3) ℝ}
    (h : ∀ m : Fin 4, A *ᵥ tetVert m = B *ᵥ tetVert m) : A = B := by
  ext i j
  have he : A *ᵥ Pi.single j 1 = B *ᵥ Pi.single j 1 := by
    rw [basis_from_tetVert j, Matrix.mulVec_smul, Matrix.mulVec_smul]
    congr 1
    simp only [Matrix.mulVec_sum, Matrix.mulVec_smul]
    exact Finset.sum_congr rfl fun k _ => by rw [h k]
  have hij := congrFun he i
  simpa [Matrix.mulVec_single] using hij

private lemma s4Mat_one : s4Mat 1 = 1 := by
  apply eq_of_mulVec_tetVert
  intro m
  rw [s4Mat_mulVec_tetVert, map_one, Units.val_one, Int.cast_one, one_smul,
    Equiv.Perm.coe_one, id_eq, Matrix.one_mulVec]

private lemma s4Mat_mul (σ τ : Equiv.Perm (Fin 4)) : s4Mat (σ * τ) = s4Mat σ * s4Mat τ := by
  apply eq_of_mulVec_tetVert
  intro m
  rw [s4Mat_mulVec_tetVert, ← Matrix.mulVec_mulVec, s4Mat_mulVec_tetVert, Matrix.mulVec_smul,
    s4Mat_mulVec_tetVert, smul_smul, map_mul, Units.val_mul, Int.cast_mul, mul_comm,
    Equiv.Perm.coe_mul, Function.comp_apply]

private lemma s4Mat_transpose (σ : Equiv.Perm (Fin 4)) : (s4Mat σ)ᵀ = s4Mat σ⁻¹ := by
  ext i j
  simp only [Matrix.transpose_apply, s4Mat, Matrix.of_apply, map_inv]
  have hsign : ((Equiv.Perm.sign σ)⁻¹ : ℤˣ) = Equiv.Perm.sign σ := by
    rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h <;> rw [h] <;> decide
  rw [hsign]
  congr 1
  have hsum : ∑ k : Fin 4, tetVert (σ⁻¹ k) i * tetVert k j =
      ∑ k : Fin 4, tetVert k i * tetVert (σ k) j := by
    refine Fintype.sum_equiv σ⁻¹ _ _ (fun k => ?_)
    simp
  rw [hsum]
  refine Finset.sum_congr rfl fun k _ => mul_comm _ _

private lemma s4Mat_det_swap (a b : Fin 4) : (s4Mat (Equiv.swap a b)).det = 1 := by
  by_cases hab : a = b
  · subst hab
    have hs : Equiv.swap a a = 1 := Equiv.swap_self a
    rw [hs, s4Mat_one, Matrix.det_one]
  · fin_cases a <;> fin_cases b
    all_goals first
      | exact absurd rfl hab
      | (simp [s4Mat, Matrix.det_fin_three, Fin.sum_univ_four,
          Equiv.swap_apply_def, tetVert]; norm_num)

private lemma s4Mat_det (σ : Equiv.Perm (Fin 4)) : (s4Mat σ).det = 1 := by
  induction σ using Equiv.Perm.swap_induction_on with
  | one => rw [s4Mat_one, Matrix.det_one]
  | swap_mul f x y _ ih =>
    rw [s4Mat_mul, Matrix.det_mul, s4Mat_det_swap, ih, mul_one]

private lemma s4Mat_mem_SO3 (σ : Equiv.Perm (Fin 4)) :
    s4Mat σ ∈ Matrix.specialOrthogonalGroup (Fin 3) ℝ := by
  rw [Matrix.mem_specialOrthogonalGroup_iff]
  refine ⟨?_, s4Mat_det σ⟩
  rw [Matrix.mem_orthogonalGroup_iff', s4Mat_transpose, ← s4Mat_mul, inv_mul_cancel, s4Mat_one]

/-- **EXPLICIT FAITHFUL `SO(3)` EMBEDDING OF `O ≅ S₄ = Equiv.Perm (Fin 4)`.** -/
def s4ToSO3 : Equiv.Perm (Fin 4) →* Matrix.specialOrthogonalGroup (Fin 3) ℝ where
  toFun σ := ⟨s4Mat σ, s4Mat_mem_SO3 σ⟩
  map_one' := Subtype.ext s4Mat_one
  map_mul' σ τ := Subtype.ext (s4Mat_mul σ τ)

theorem s4ToSO3_injective : Function.Injective s4ToSO3 := by
  intro σ τ hEq
  have h1 : s4Mat (σ * τ⁻¹) = 1 := by
    have hmul : s4ToSO3 (σ * τ⁻¹) = 1 := by
      rw [map_mul, hEq, ← map_mul, mul_inv_cancel, map_one]
    exact congrArg Subtype.val hmul
  have hone : σ * τ⁻¹ = 1 := by
    set ρ := σ * τ⁻¹
    have hact : ∀ m : Fin 4, ((Equiv.Perm.sign ρ : ℤ) : ℝ) • tetVert (ρ m) = tetVert m := by
      intro m
      rw [← s4Mat_mulVec_tetVert, h1, Matrix.one_mulVec]
    have hsign : ((Equiv.Perm.sign ρ : ℤ) : ℝ) = 1 := by
      have h0 := hact 0
      have hp : ((((Equiv.Perm.sign ρ : ℤ) : ℝ) • tetVert (ρ 0)) 0) *
          ((((Equiv.Perm.sign ρ : ℤ) : ℝ) • tetVert (ρ 0)) 1) *
          ((((Equiv.Perm.sign ρ : ℤ) : ℝ) • tetVert (ρ 0)) 2) = 1 := by
        rw [h0]; exact tetVert_prod_coords 0
      have hp' : ((Equiv.Perm.sign ρ : ℤ) : ℝ) ^ 3 *
          (tetVert (ρ 0) 0 * tetVert (ρ 0) 1 * tetVert (ρ 0) 2) = 1 := by
        simpa [Pi.smul_apply, smul_eq_mul, pow_three, mul_assoc, mul_left_comm, mul_comm] using hp
      rw [tetVert_prod_coords, mul_one] at hp'
      rcases Int.units_eq_one_or (Equiv.Perm.sign ρ) with hs | hs
      · rw [hs]; norm_num
      · rw [hs] at hp'; norm_num at hp'
    apply Equiv.ext
    intro m
    have hm := hact m
    rw [hsign, one_smul] at hm
    exact tetVert_injective hm
  exact mul_inv_eq_one.mp hone

end S4ToSO3

/-! ## Part 2: Binary Tetrahedral Group `2T` (Order 24, Hurwitz Unit Quaternions) in `SU(2)` -/

noncomputable section BinaryTetrahedralDef

/-- Construct a quaternion `(a/2) + (b/2)i + (c/2)j + (d/2)k` from integer coordinates `(a,b,c,d)`. -/
def hurwitzQuat (a b c d : ℤ) : ℍ :=
  ⟨(a : ℝ) / 2, (b : ℝ) / 2, (c : ℝ) / 2, (d : ℝ) / 2⟩

private lemma hurwitzQuat_normSq {a b c d : ℤ} (h : a ^ 2 + b ^ 2 + c ^ 2 + d ^ 2 = 4) :
    Quaternion.normSq (hurwitzQuat a b c d) = 1 := by
  rw [Quaternion.normSq_def']
  simp only [hurwitzQuat]
  have hR : (a : ℝ) ^ 2 + (b : ℝ) ^ 2 + (c : ℝ) ^ 2 + (d : ℝ) ^ 2 = 4 := by exact_mod_cast h
  nlinarith

private lemma hurwitzQuat_mem_unitary {a b c d : ℤ} (h : a ^ 2 + b ^ 2 + c ^ 2 + d ^ 2 = 4) :
    hurwitzQuat a b c d ∈ unitary ℍ := by
  rw [Unitary.mem_iff]
  have hn := hurwitzQuat_normSq h
  constructor
  · rw [Quaternion.star_mul_self, hn]; exact Quaternion.coe_one
  · rw [Quaternion.self_mul_star, hn]; exact Quaternion.coe_one

private lemma int_sq_mod4 (x : ℤ) : x ^ 2 % 4 = if x % 2 = 0 then 0 else 1 := by
  rcases Int.emod_two_eq_zero_or_one x with h0 | h1
  · rw [h0, if_pos rfl]
    have hx : x = 2 * (x / 2) := by omega
    rw [hx]; ring_nf; omega
  · rw [h1, if_neg (by decide)]
    have hx : x = 2 * (x / 2) + 1 := by omega
    rw [hx]; ring_nf; omega

private lemma int_sq_sum_four_parity {a b c d : ℤ}
    (h : a ^ 2 + b ^ 2 + c ^ 2 + d ^ 2 = 4) :
    (a % 2 = 0 ∧ b % 2 = 0 ∧ c % 2 = 0 ∧ d % 2 = 0) ∨
    (a % 2 = 1 ∧ b % 2 = 1 ∧ c % 2 = 1 ∧ d % 2 = 1) := by
  have hmod : (a ^ 2 + b ^ 2 + c ^ 2 + d ^ 2) % 4 = 0 := by rw [h]; decide
  have ha := int_sq_mod4 a
  have hb := int_sq_mod4 b
  have hc := int_sq_mod4 c
  have hd := int_sq_mod4 d
  rcases Int.emod_two_eq_zero_or_one a with ha' | ha' <;>
  rcases Int.emod_two_eq_zero_or_one b with hb' | hb' <;>
  rcases Int.emod_two_eq_zero_or_one c with hc' | hc' <;>
  rcases Int.emod_two_eq_zero_or_one d with hd' | hd' <;>
    (simp only [ha', hb', hc', hd', ↓reduceIte, show (1 : ℤ) ≠ 0 by decide] at ha hb hc hd; omega)

private lemma hurwitz_mul_even_sums {a₁ b₁ c₁ d₁ a₂ b₂ c₂ d₂ : ℤ}
    (h₁ : a₁ ^ 2 + b₁ ^ 2 + c₁ ^ 2 + d₁ ^ 2 = 4)
    (h₂ : a₂ ^ 2 + b₂ ^ 2 + c₂ ^ 2 + d₂ ^ 2 = 4) :
    2 ∣ (a₁ * a₂ - b₁ * b₂ - c₁ * c₂ - d₁ * d₂) ∧
    2 ∣ (a₁ * b₂ + b₁ * a₂ + c₁ * d₂ - d₁ * c₂) ∧
    2 ∣ (a₁ * c₂ - b₁ * d₂ + c₁ * a₂ + d₁ * b₂) ∧
    2 ∣ (a₁ * d₂ + b₁ * c₂ - c₁ * b₂ + d₁ * a₂) := by
  rcases int_sq_sum_four_parity h₁ with ⟨ha₁, hb₁, hc₁, hd₁⟩ | ⟨ha₁, hb₁, hc₁, hd₁⟩
  · have ha : a₁ = 2 * (a₁ / 2) := by omega
    have hb : b₁ = 2 * (b₁ / 2) := by omega
    have hc : c₁ = 2 * (c₁ / 2) := by omega
    have hd : d₁ = 2 * (d₁ / 2) := by omega
    rw [ha, hb, hc, hd]
    refine ⟨⟨(a₁ / 2) * a₂ - (b₁ / 2) * b₂ - (c₁ / 2) * c₂ - (d₁ / 2) * d₂, by ring⟩,
      ⟨(a₁ / 2) * b₂ + (b₁ / 2) * a₂ + (c₁ / 2) * d₂ - (d₁ / 2) * c₂, by ring⟩,
      ⟨(a₁ / 2) * c₂ - (b₁ / 2) * d₂ + (c₁ / 2) * a₂ + (d₁ / 2) * b₂, by ring⟩,
      ⟨(a₁ / 2) * d₂ + (b₁ / 2) * c₂ - (c₁ / 2) * b₂ + (d₁ / 2) * a₂, by ring⟩⟩
  · rcases int_sq_sum_four_parity h₂ with ⟨ha₂, hb₂, hc₂, hd₂⟩ | ⟨ha₂, hb₂, hc₂, hd₂⟩
    · have ha : a₂ = 2 * (a₂ / 2) := by omega
      have hb : b₂ = 2 * (b₂ / 2) := by omega
      have hc : c₂ = 2 * (c₂ / 2) := by omega
      have hd : d₂ = 2 * (d₂ / 2) := by omega
      rw [ha, hb, hc, hd]
      refine ⟨⟨a₁ * (a₂ / 2) - b₁ * (b₂ / 2) - c₁ * (c₂ / 2) - d₁ * (d₂ / 2), by ring⟩,
        ⟨a₁ * (b₂ / 2) + b₁ * (a₂ / 2) + c₁ * (d₂ / 2) - d₁ * (c₂ / 2), by ring⟩,
        ⟨a₁ * (c₂ / 2) - b₁ * (d₂ / 2) + c₁ * (a₂ / 2) + d₁ * (b₂ / 2), by ring⟩,
        ⟨a₁ * (d₂ / 2) + b₁ * (c₂ / 2) - c₁ * (b₂ / 2) + d₁ * (a₂ / 2), by ring⟩⟩
    · set a₁' := a₁ / 2; set b₁' := b₁ / 2; set c₁' := c₁ / 2; set d₁' := d₁ / 2
      set a₂' := a₂ / 2; set b₂' := b₂ / 2; set c₂' := c₂ / 2; set d₂' := d₂ / 2
      have ha : a₁ = 2 * a₁' + 1 := by omega
      have hb : b₁ = 2 * b₁' + 1 := by omega
      have hc : c₁ = 2 * c₁' + 1 := by omega
      have hd : d₁ = 2 * d₁' + 1 := by omega
      have ha' : a₂ = 2 * a₂' + 1 := by omega
      have hb' : b₂ = 2 * b₂' + 1 := by omega
      have hc' : c₂ = 2 * c₂' + 1 := by omega
      have hd' : d₂ = 2 * d₂' + 1 := by omega
      rw [ha, hb, hc, hd, ha', hb', hc', hd']
      refine ⟨⟨2 * a₁' * a₂' + a₁' + a₂' - (2 * b₁' * b₂' + b₁' + b₂') -
                (2 * c₁' * c₂' + c₁' + c₂') - (2 * d₁' * d₂' + d₁' + d₂') - 1, by ring⟩,
        ⟨2 * a₁' * b₂' + a₁' + b₂' + (2 * b₁' * a₂' + b₁' + a₂') +
          (2 * c₁' * d₂' + c₁' + d₂') - (2 * d₁' * c₂' + d₁' + c₂') + 1, by ring⟩,
        ⟨2 * a₁' * c₂' + a₁' + c₂' - (2 * b₁' * d₂' + b₁' + d₂') +
          (2 * c₁' * a₂' + c₁' + a₂') + (2 * d₁' * b₂' + d₁' + b₂') + 1, by ring⟩,
        ⟨2 * a₁' * d₂' + a₁' + d₂' + (2 * b₁' * c₂' + b₁' + c₂') -
          (2 * c₁' * b₂' + c₁' + b₂') + (2 * d₁' * a₂' + d₁' + a₂') + 1, by ring⟩⟩

/-- **THE BINARY TETRAHEDRAL GROUP `2T` (24 HURWITZ UNIT QUATERNIONS)** as a genuine `Subgroup`
of `unitary ℍ`. Every element has the form `(a + b i + c j + d k) / 2` with integers
`a² + b² + c² + d² = 4` (equivalently `{±1, ±i, ±j, ±k, ½(±1 ± i ± j ± k)}`). -/
def BinaryTetrahedral : Subgroup (unitary ℍ) where
  carrier := {u | ∃ a b c d : ℤ, u.1 = hurwitzQuat a b c d ∧ a ^ 2 + b ^ 2 + c ^ 2 + d ^ 2 = 4}
  one_mem' := ⟨2, 0, 0, 0, by
    apply Quaternion.ext <;> simp [hurwitzQuat], by norm_num⟩
  mul_mem' := by
    rintro u v ⟨a₁, b₁, c₁, d₁, hu, h₁⟩ ⟨a₂, b₂, c₂, d₂, hv, h₂⟩
    obtain ⟨⟨A, hA⟩, ⟨B, hB⟩, ⟨C, hC⟩, ⟨D, hD⟩⟩ := hurwitz_mul_even_sums h₁ h₂
    refine ⟨A, B, C, D, ?_, ?_⟩
    · change u.1 * v.1 = hurwitzQuat A B C D
      rw [hu, hv]
      have hAR : (a₁ : ℝ) * a₂ - b₁ * b₂ - c₁ * c₂ - d₁ * d₂ = 2 * A := by exact_mod_cast hA
      have hBR : (a₁ : ℝ) * b₂ + b₁ * a₂ + c₁ * d₂ - d₁ * c₂ = 2 * B := by exact_mod_cast hB
      have hCR : (a₁ : ℝ) * c₂ - b₁ * d₂ + c₁ * a₂ + d₁ * b₂ = 2 * C := by exact_mod_cast hC
      have hDR : (a₁ : ℝ) * d₂ + b₁ * c₂ - c₁ * b₂ + d₁ * a₂ = 2 * D := by exact_mod_cast hD
      apply Quaternion.ext <;>
        simp only [hurwitzQuat, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul,
          Quaternion.imK_mul] <;>
        linarith
    · have heuler :
          (2 * A) ^ 2 + (2 * B) ^ 2 + (2 * C) ^ 2 + (2 * D) ^ 2 =
          (a₁ ^ 2 + b₁ ^ 2 + c₁ ^ 2 + d₁ ^ 2) * (a₂ ^ 2 + b₂ ^ 2 + c₂ ^ 2 + d₂ ^ 2) := by
        rw [← hA, ← hB, ← hC, ← hD]; ring
      rw [h₁, h₂] at heuler
      nlinarith
  inv_mem' := by
    rintro u ⟨a, b, c, d, hu, h⟩
    refine ⟨a, -b, -c, -d, ?_, by linarith⟩
    change star u.1 = hurwitzQuat a (-b) (-c) (-d)
    rw [hu]
    apply Quaternion.ext <;>
      simp [hurwitzQuat, neg_div]

/-- Explicit 24-element `Finset` of integer quadruples `(a,b,c,d)` with `a² + b² + c² + d² = 4`. -/
def hurwitzTupleFinset : Finset (ℤ × ℤ × ℤ × ℤ) :=
  (Finset.Icc (-2 : ℤ) 2 ×ˢ Finset.Icc (-2 : ℤ) 2 ×ˢ
    Finset.Icc (-2 : ℤ) 2 ×ˢ Finset.Icc (-2 : ℤ) 2).filter
    (fun t => t.1 ^ 2 + t.2.1 ^ 2 + t.2.2.1 ^ 2 + t.2.2.2 ^ 2 = 4)

theorem hurwitzTupleFinset_card : hurwitzTupleFinset.card = 24 := by
  decide

private def hurwitzTupleToBT (t : hurwitzTupleFinset) : BinaryTetrahedral :=
  have hsq : t.1.1 ^ 2 + t.1.2.1 ^ 2 + t.1.2.2.1 ^ 2 + t.1.2.2.2 ^ 2 = 4 :=
    (Finset.mem_filter.mp t.2).2
  ⟨⟨hurwitzQuat t.1.1 t.1.2.1 t.1.2.2.1 t.1.2.2.2, hurwitzQuat_mem_unitary hsq⟩,
    ⟨t.1.1, t.1.2.1, t.1.2.2.1, t.1.2.2.2, rfl, hsq⟩⟩

private lemma hurwitzTupleToBT_bijective : Function.Bijective hurwitzTupleToBT := by
  constructor
  · intro s t hst
    have hq : hurwitzQuat s.1.1 s.1.2.1 s.1.2.2.1 s.1.2.2.2 =
        hurwitzQuat t.1.1 t.1.2.1 t.1.2.2.1 t.1.2.2.2 :=
      congrArg (fun x : BinaryTetrahedral => x.1.1) hst
    have hre : (s.1.1 : ℝ) / 2 = (t.1.1 : ℝ) / 2 := congrArg (fun q : ℍ => q.re) hq
    have hi : (s.1.2.1 : ℝ) / 2 = (t.1.2.1 : ℝ) / 2 := congrArg (fun q : ℍ => q.imI) hq
    have hj : (s.1.2.2.1 : ℝ) / 2 = (t.1.2.2.1 : ℝ) / 2 := congrArg (fun q : ℍ => q.imJ) hq
    have hk : (s.1.2.2.2 : ℝ) / 2 = (t.1.2.2.2 : ℝ) / 2 := congrArg (fun q : ℍ => q.imK) hq
    have h1 : s.1.1 = t.1.1 := by exact_mod_cast (show (s.1.1 : ℝ) = t.1.1 by linarith)
    have h2 : s.1.2.1 = t.1.2.1 := by exact_mod_cast (show (s.1.2.1 : ℝ) = t.1.2.1 by linarith)
    have h3 : s.1.2.2.1 = t.1.2.2.1 := by exact_mod_cast (show (s.1.2.2.1 : ℝ) = t.1.2.2.1 by linarith)
    have h4 : s.1.2.2.2 = t.1.2.2.2 := by exact_mod_cast (show (s.1.2.2.2 : ℝ) = t.1.2.2.2 by linarith)
    exact Subtype.ext (Prod.ext h1 (Prod.ext h2 (Prod.ext h3 h4)))
  · intro u
    rcases u.2 with ⟨a, b, c, d, hu, hsq⟩
    have hmem : (a, b, c, d) ∈ hurwitzTupleFinset := by
      simp only [hurwitzTupleFinset, Finset.mem_filter, Finset.mem_product, Finset.mem_Icc]
      refine ⟨⟨⟨by nlinarith, by nlinarith⟩, ⟨by nlinarith, by nlinarith⟩,
        ⟨by nlinarith, by nlinarith⟩, ⟨by nlinarith, by nlinarith⟩⟩, hsq⟩
    refine ⟨⟨(a, b, c, d), hmem⟩, Subtype.ext (Subtype.ext hu.symm)⟩

noncomputable instance : Fintype BinaryTetrahedral :=
  Fintype.ofBijective hurwitzTupleToBT hurwitzTupleToBT_bijective

/-- The binary tetrahedral group `2T` has exact order `24`. -/
theorem binaryTetrahedral_card : Fintype.card BinaryTetrahedral = 24 := by
  have heq : Fintype.card BinaryTetrahedral = Fintype.card hurwitzTupleFinset :=
    (Fintype.card_of_bijective hurwitzTupleToBT_bijective).symm
  rw [heq, Fintype.card_coe, hurwitzTupleFinset_card]

/-- **FAITHFUL `SU(2)` EMBEDDING OF `2T` (`BinaryTetrahedral`).** -/
def binaryTetrahedralToSU2 : BinaryTetrahedral →* SU2 :=
  Quaternion.unitaryToSpecialUnitaryGroup.comp BinaryTetrahedral.subtype

theorem binaryTetrahedralToSU2_injective : Function.Injective binaryTetrahedralToSU2 :=
  Quaternion.unitaryToSpecialUnitaryGroup_injective.comp Subtype.val_injective

namespace BinaryTetrahedral

/-- Canonical elements of `2T`: central involution `z = -1`, `Q₈` units `i, j, k`, and `ω = ½(1+i+j+k)`. -/
def zElem : BinaryTetrahedral :=
  ⟨⟨hurwitzQuat (-2) 0 0 0, hurwitzQuat_mem_unitary (by norm_num)⟩, ⟨-2, 0, 0, 0, rfl, by norm_num⟩⟩

def qI : BinaryTetrahedral :=
  ⟨⟨hurwitzQuat 0 2 0 0, hurwitzQuat_mem_unitary (by norm_num)⟩, ⟨0, 2, 0, 0, rfl, by norm_num⟩⟩

def qJ : BinaryTetrahedral :=
  ⟨⟨hurwitzQuat 0 0 2 0, hurwitzQuat_mem_unitary (by norm_num)⟩, ⟨0, 0, 2, 0, rfl, by norm_num⟩⟩

def qK : BinaryTetrahedral :=
  ⟨⟨hurwitzQuat 0 0 0 2, hurwitzQuat_mem_unitary (by norm_num)⟩, ⟨0, 0, 0, 2, rfl, by norm_num⟩⟩

def ω : BinaryTetrahedral :=
  ⟨⟨hurwitzQuat 1 1 1 1, hurwitzQuat_mem_unitary (by norm_num)⟩, ⟨1, 1, 1, 1, rfl, by norm_num⟩⟩

theorem zElem_ne_one : zElem ≠ 1 := by
  intro h
  have hre : (zElem.1.1).re = ((1 : BinaryTetrahedral).1.1).re :=
    congrArg (fun x : BinaryTetrahedral => x.1.1.re) h
  simp [zElem, hurwitzQuat] at hre
  norm_num at hre

theorem zElem_sq : zElem ^ 2 = 1 := by
  apply Subtype.ext; apply Subtype.ext
  rw [sq]
  apply Quaternion.ext <;> simp [zElem, hurwitzQuat]

theorem zElem_comm (g : BinaryTetrahedral) : zElem * g = g * zElem := by
  apply Subtype.ext; apply Subtype.ext
  apply Quaternion.ext <;>
    simp [zElem, hurwitzQuat, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul,
      Quaternion.imK_mul]

theorem zElem_mem_center : zElem ∈ Subgroup.center BinaryTetrahedral :=
  Subgroup.mem_center_iff.mpr fun g => (zElem_comm g).symm

theorem nonabelian : qI * qJ ≠ qJ * qI := by
  intro h
  have hk : (qI * qJ).1.1.imK = (qJ * qI).1.1.imK :=
    congrArg (fun x : BinaryTetrahedral => x.1.1.imK) h
  simp [qI, qJ, hurwitzQuat, Quaternion.imK_mul] at hk
  norm_num at hk

/-- `zElem = -1` is the UNIQUE non-identity involution in `2T` (inherited from `SU(2)`). -/
theorem unique_involution : ∃! g : BinaryTetrahedral, g ≠ 1 ∧ g ^ 2 = 1 := by
  refine ⟨zElem, ⟨zElem_ne_one, zElem_sq⟩, ?_⟩
  rintro g ⟨hne, hsq⟩
  have hsu2 : binaryTetrahedralToSU2 g = 1 ∨ binaryTetrahedralToSU2 g = negOneSU2 :=
    (su2_sq_eq_one_iff (binaryTetrahedralToSU2 g)).mp (by rw [← map_pow, hsq, map_one])
  have hz_su2 : binaryTetrahedralToSU2 zElem = negOneSU2 := by
    apply Subtype.ext
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [binaryTetrahedralToSU2, Quaternion.unitaryToSpecialUnitaryGroup,
        Quaternion.toMatrixℂ, Quaternion.toMatrixℂFun, zElem, hurwitzQuat, negOneSU2, Complex.ext_iff]
  rcases hsu2 with h1 | hm
  · exact absurd (binaryTetrahedralToSU2_injective (h1.trans (map_one _).symm)) hne
  · exact binaryTetrahedralToSU2_injective (hm.trans hz_su2.symm)

/-- Explicit commutator identity 1: `[ω, qJ] = ω * qJ * ω⁻¹ * qJ⁻¹ = qI`. -/
theorem comm_ω_qJ : ω * qJ * ω⁻¹ * qJ⁻¹ = qI := by
  apply Subtype.ext; apply Subtype.ext
  change (ω.1.1 * qJ.1.1 * star ω.1.1 * star qJ.1.1) = qI.1.1
  apply Quaternion.ext <;>
    (simp [ω, qJ, qI, hurwitzQuat, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul,
      Quaternion.imK_mul]; try ring)

/-- Explicit commutator identity 2: `[ω, qI] = ω * qI * ω⁻¹ * qI⁻¹ = qK`. -/
theorem comm_ω_qI : ω * qI * ω⁻¹ * qI⁻¹ = qK := by
  apply Subtype.ext; apply Subtype.ext
  change (ω.1.1 * qI.1.1 * star ω.1.1 * star qI.1.1) = qK.1.1
  apply Quaternion.ext <;>
    (simp [ω, qI, qK, hurwitzQuat, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul,
      Quaternion.imK_mul]; try ring)

/-- Explicit commutator identity 3: `[qI, qK] = qI * qK * qI⁻¹ * qK⁻¹ = zElem`. -/
theorem comm_qI_qK : qI * qK * qI⁻¹ * qK⁻¹ = zElem := by
  apply Subtype.ext; apply Subtype.ext
  change (qI.1.1 * qK.1.1 * star qI.1.1 * star qK.1.1) = zElem.1.1
  apply Quaternion.ext <;>
    simp [qI, qK, zElem, hurwitzQuat, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul,
      Quaternion.imK_mul]

/-- **`zElem` IS A DOUBLE COMMUTATOR IN `2T`**: `[[ω, qJ], [ω, qI]] = zElem`. -/
theorem zElem_eq_double_commutator :
    (ω * qJ * ω⁻¹ * qJ⁻¹) * (ω * qI * ω⁻¹ * qI⁻¹) *
      (ω * qJ * ω⁻¹ * qJ⁻¹)⁻¹ * (ω * qI * ω⁻¹ * qI⁻¹)⁻¹ = zElem := by
  rw [comm_ω_qJ, comm_ω_qI, comm_qI_qK]

end BinaryTetrahedral

end BinaryTetrahedralDef

/-! ## Part 3: `LT-116` Center Symmetry Obstruction — ZERO Faithful `SO(3)` Homomorphisms of `2T` -/

noncomputable section SO3Obstruction

/-- Complete any unit vector `e₀ ∈ ℝ³` to an orthogonal matrix `Q ∈ O(3)` with column 0 equal to `e₀`. -/
private lemma exists_orth_col0 (e₀ : Fin 3 → ℝ) (he₀ : e₀ 0 ^ 2 + e₀ 1 ^ 2 + e₀ 2 ^ 2 = 1) :
    ∃ Q : Matrix (Fin 3) (Fin 3) ℝ,
      Qᵀ * Q = 1 ∧ Q * Qᵀ = 1 ∧ (∀ i : Fin 3, Q i 0 = e₀ i) := by
  set x := e₀ 0
  set y := e₀ 1
  set z := e₀ 2
  have hxyz : x ^ 2 + y ^ 2 + z ^ 2 = 1 := he₀
  by_cases hxy : x ^ 2 + y ^ 2 = 0
  · have hx0 : x = 0 := by nlinarith
    have hy0 : y = 0 := by nlinarith
    have hz2 : z ^ 2 = 1 := by nlinarith
    let Q : Matrix (Fin 3) (Fin 3) ℝ := !![x, 1, 0; y, 0, 1; z, 0, 0]
    refine ⟨Q, ?_, ?_, ?_⟩
    · ext i j; fin_cases i <;> fin_cases j <;>
        (simp [Q, Matrix.mul_apply, Fin.sum_univ_three, hx0, hy0]; try nlinarith)
    · ext i j; fin_cases i <;> fin_cases j <;>
        (simp [Q, Matrix.mul_apply, Fin.sum_univ_three, hx0, hy0]; try nlinarith)
    · intro i; fin_cases i <;> simp [Q, x, y, z]
  · have hxy_pos : 0 < x ^ 2 + y ^ 2 := lt_of_le_of_ne (by positivity) (Ne.symm hxy)
    set r := Real.sqrt (x ^ 2 + y ^ 2)
    have hr_pos : 0 < r := Real.sqrt_pos.mpr hxy_pos
    have hr_ne : r ≠ 0 := ne_of_gt hr_pos
    have hr2 : r ^ 2 = x ^ 2 + y ^ 2 := Real.sq_sqrt (le_of_lt hxy_pos)
    have hr4 : r ^ 4 = (x ^ 2 + y ^ 2) ^ 2 := by
      linear_combination (r ^ 2 + x ^ 2 + y ^ 2) * hr2
    have hz2 : z ^ 2 = 1 - (x ^ 2 + y ^ 2) := by linarith
    let Q : Matrix (Fin 3) (Fin 3) ℝ :=
      !![x, -y / r, -(x * z) / r;
         y, x / r, -(y * z) / r;
         z, 0, r]
    have hQtQ : Qᵀ * Q = 1 := by
      ext i j; fin_cases i <;> fin_cases j
      all_goals
        simp [Q, Matrix.mul_apply, Fin.sum_univ_three]
        try field_simp [hr_ne]
        ring_nf
        try simp only [hr4, hr2, hz2]
        try ring
    refine ⟨Q, hQtQ, mul_eq_one_comm.mp hQtQ, ?_⟩
    · intro i; fin_cases i <;> simp [Q, x, y, z]

/-- Canonical diagonal involution `diag(1, -1, -1)` in `SO(3)`. -/
private def diagInv3 : Matrix (Fin 3) (Fin 3) ℝ :=
  !![1, 0, 0; 0, -1, 0; 0, 0, -1]

private lemma mat3_eq_diagInv3 {D : Matrix (Fin 3) (Fin 3) ℝ}
    (h00 : D 0 0 = 1) (h01 : D 0 1 = 0) (h02 : D 0 2 = 0)
    (h10 : D 1 0 = 0) (h11 : D 1 1 = -1) (h12 : D 1 2 = 0)
    (h20 : D 2 0 = 0) (h21 : D 2 1 = 0) (h22 : D 2 2 = -1) :
    D = diagInv3 := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [diagInv3, h00, h01, h02, h10, h11, h12, h20, h21, h22]

private lemma block_so2_comm {A B : Matrix (Fin 3) (Fin 3) ℝ}
    (hA : A 0 1 = 0 ∧ A 0 2 = 0 ∧ A 1 0 = 0 ∧ A 2 0 = 0 ∧ A 2 2 = A 1 1 ∧ A 2 1 = -A 1 2)
    (hB : B 0 1 = 0 ∧ B 0 2 = 0 ∧ B 1 0 = 0 ∧ B 2 0 = 0 ∧ B 2 2 = B 1 1 ∧ B 2 1 = -B 1 2) :
    A * B = B * A := by
  ext i j; fin_cases i <;> fin_cases j <;>
    (simp [Matrix.mul_apply, Fin.sum_univ_three, hA.1, hA.2.1, hA.2.2.1, hA.2.2.2.1,
      hA.2.2.2.2.1, hA.2.2.2.2.2, hB.1, hB.2.1, hB.2.2.1, hB.2.2.2.1,
      hB.2.2.2.2.1, hB.2.2.2.2.2]; try ring)

/-- Any non-identity involution `Z ∈ SO(3)` is orthogonally conjugate to `diag(1, -1, -1)`. -/
private lemma so3_involution_conj_diag {Z : Matrix (Fin 3) (Fin 3) ℝ}
    (hZ : Z ∈ Matrix.specialOrthogonalGroup (Fin 3) ℝ) (hsq : Z * Z = 1) (hne : Z ≠ 1) :
    ∃ Q : Matrix (Fin 3) (Fin 3) ℝ,
      Qᵀ * Q = 1 ∧ Q * Qᵀ = 1 ∧ Qᵀ * Z * Q = diagInv3 := by
  have hZorth : Zᵀ * Z = 1 := (Matrix.mem_orthogonalGroup_iff' (Fin 3) ℝ).mp
    (Matrix.mem_specialOrthogonalGroup_iff.mp hZ).1
  have hZdet : Z.det = 1 := (Matrix.mem_specialOrthogonalGroup_iff.mp hZ).2
  have hZsymm : Zᵀ = Z := by
    calc Zᵀ = Zᵀ * (Z * Z) := by rw [hsq, Matrix.mul_one]
      _ = (Zᵀ * Z) * Z := by rw [Matrix.mul_assoc]
      _ = Z := by rw [hZorth, Matrix.one_mul]
  -- Step 1: `det (Z - 1) = 0`, giving a nonzero `+1`-eigenvector `u`.
  have hdet0 : (Z - 1).det = 0 := by
    have hmul : (Z - 1) * Z = -(Z - 1) := by
      rw [Matrix.sub_mul, Matrix.one_mul, hsq, neg_sub]
    have hd := congrArg Matrix.det hmul
    rw [Matrix.det_mul, hZdet, mul_one, Matrix.det_neg, Fintype.card_fin] at hd
    norm_num at hd
    linarith
  obtain ⟨u, hu_ne, hu_ker⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr hdet0
  have hZu : Z *ᵥ u = u := by
    have hsub : Z *ᵥ u - u = 0 := by
      simpa [Matrix.sub_mulVec, Matrix.one_mulVec] using hu_ker
    exact sub_eq_zero.mp hsub
  -- Step 2: normalize `u` to unit vector `e₀`.
  have hnorm_pos : 0 < u 0 ^ 2 + u 1 ^ 2 + u 2 ^ 2 := by
    by_contra hle
    have hle' : u 0 ^ 2 + u 1 ^ 2 + u 2 ^ 2 ≤ 0 := not_lt.mp hle
    have hu0 : u 0 = 0 := by nlinarith
    have hu1 : u 1 = 0 := by nlinarith
    have hu2 : u 2 = 0 := by nlinarith
    apply hu_ne
    ext i; fin_cases i <;> assumption
  set s := Real.sqrt (u 0 ^ 2 + u 1 ^ 2 + u 2 ^ 2)
  have hs_pos : 0 < s := Real.sqrt_pos.mpr hnorm_pos
  have hs_ne : s ≠ 0 := ne_of_gt hs_pos
  have hs2 : s ^ 2 = u 0 ^ 2 + u 1 ^ 2 + u 2 ^ 2 := Real.sq_sqrt (le_of_lt hnorm_pos)
  let e₀ : Fin 3 → ℝ := s⁻¹ • u
  have he₀_norm : e₀ 0 ^ 2 + e₀ 1 ^ 2 + e₀ 2 ^ 2 = 1 := by
    simp only [e₀, Pi.smul_apply, smul_eq_mul]
    field_simp [hs_ne]
    linarith
  have hZe₀ : Z *ᵥ e₀ = e₀ := by
    simp only [e₀, Matrix.mulVec_smul, hZu]
  -- Step 3: complete `e₀` to `Q ∈ O(3)` and analyze `D = Qᵀ * Z * Q`.
  obtain ⟨Q, hQtQ, hQQt, hQcol0⟩ := exists_orth_col0 e₀ he₀_norm
  refine ⟨Q, hQtQ, hQQt, ?_⟩
  let D : Matrix (Fin 3) (Fin 3) ℝ := Qᵀ * Z * Q
  have hD_symm : Dᵀ = D := by
    simp only [D, Matrix.transpose_mul, Matrix.transpose_transpose, hZsymm, Matrix.mul_assoc]
  have hD_sq : D * D = 1 := by
    calc D * D = Qᵀ * Z * (Q * Qᵀ) * Z * Q := by simp [D, Matrix.mul_assoc]
      _ = Qᵀ * (Z * Z) * Q := by rw [hQQt]; simp [Matrix.mul_assoc]
      _ = 1 := by rw [hsq, Matrix.mul_one, hQtQ]
  have hD_det : D.det = 1 := by
    have hQdet2 : Q.det * Q.det = 1 := by
      have h := congrArg Matrix.det hQtQ
      rw [Matrix.det_mul, Matrix.det_transpose, Matrix.det_one] at h
      exact h
    have hD : D.det = (Q.det * Q.det) * Z.det := by
      simp only [D, Matrix.det_mul, Matrix.det_transpose]; ring
    rw [hD, hQdet2, hZdet, mul_one]
  have hD_ne : D ≠ 1 := by
    intro h1
    apply hne
    calc Z = (Q * Qᵀ) * Z * (Q * Qᵀ) := by rw [hQQt, Matrix.one_mul, Matrix.mul_one]
      _ = Q * D * Qᵀ := by simp [D, Matrix.mul_assoc]
      _ = Q * Qᵀ := by rw [h1, Matrix.mul_one]
      _ = 1 := hQQt
  have hD_col0 : ∀ i : Fin 3, D i 0 = if i = 0 then 1 else 0 := by
    intro i
    have hQ0 : Q *ᵥ Pi.single 0 1 = e₀ := by
      ext k; simpa [Matrix.mulVec_single] using hQcol0 k
    have hD0 : D *ᵥ Pi.single 0 1 = Pi.single 0 1 := by
      calc D *ᵥ Pi.single 0 1
          = (Qᵀ * Z) *ᵥ (Q *ᵥ Pi.single 0 1) := by
            rw [Matrix.mulVec_mulVec]
        _ = Qᵀ *ᵥ (Z *ᵥ e₀) := by rw [hQ0, Matrix.mulVec_mulVec]
        _ = Qᵀ *ᵥ (Q *ᵥ Pi.single 0 1) := by rw [hZe₀, hQ0]
        _ = (Qᵀ * Q) *ᵥ Pi.single 0 1 := by rw [Matrix.mulVec_mulVec]
        _ = Pi.single 0 1 := by rw [hQtQ, Matrix.one_mulVec]
    have hi := congrFun hD0 i
    simpa [Matrix.mulVec_single, Pi.single_apply] using hi
  have hD00 : D 0 0 = 1 := by simpa using hD_col0 0
  have hD10 : D 1 0 = 0 := by simpa using hD_col0 1
  have hD20 : D 2 0 = 0 := by simpa using hD_col0 2
  have hD01 : D 0 1 = 0 := by
    have := congrFun (congrFun hD_symm 1) 0; simpa [hD10] using this
  have hD02 : D 0 2 = 0 := by
    have := congrFun (congrFun hD_symm 2) 0; simpa [hD20] using this
  have hD21 : D 2 1 = D 1 2 := by
    have := congrFun (congrFun hD_symm 1) 2; simpa using this
  have hdet_eq : D 1 1 * D 2 2 - D 1 2 * D 1 2 = 1 := by
    rw [Matrix.det_fin_three] at hD_det
    simp only [hD00, hD01, hD02, hD10, hD20, hD21] at hD_det
    linarith
  have hsq11 : D 1 1 ^ 2 + D 1 2 ^ 2 = 1 := by
    have h := congrFun (congrFun hD_sq 1) 1
    simp only [Matrix.mul_apply, Fin.sum_univ_three, Matrix.one_apply, ↓reduceIte,
      hD10, hD01, hD21] at h
    linear_combination h
  have hsq12 : D 1 2 * (D 1 1 + D 2 2) = 0 := by
    have h := congrFun (congrFun hD_sq 1) 2
    simp only [Matrix.mul_apply, Fin.sum_univ_three, Matrix.one_apply,
      show (1 : Fin 3) ≠ 2 by decide, ↓reduceIte, hD10, hD02] at h
    linear_combination h
  have hD12 : D 1 2 = 0 := by
    by_contra hne12
    have hsum0 : D 1 1 + D 2 2 = 0 := (mul_eq_zero.mp hsq12).resolve_left hne12
    have hneg : D 1 1 * D 2 2 - D 1 2 * D 1 2 = -(D 1 1 ^ 2 + D 1 2 ^ 2) := by
      linear_combination D 1 1 * hsum0
    linarith [hdet_eq, hsq11, hneg]
  have hsq1 : D 1 1 ^ 2 = 1 := by rw [hD12] at hsq11; linarith
  have hprod : D 1 1 * D 2 2 = 1 := by rw [hD12] at hdet_eq; linarith
  have hD11 : D 1 1 = -1 := by
    rcases sq_eq_one_iff.mp hsq1 with hp | hm
    · have hD22p : D 2 2 = 1 := by rw [hp, one_mul] at hprod; exact hprod
      exfalso
      apply hD_ne
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [hD00, hD01, hD02, hD10, hD20, hD12, hD21, hp, hD22p]
    · exact hm
  have hD22 : D 2 2 = -1 := by rw [hD11] at hprod; linarith
  exact mat3_eq_diagInv3 hD00 hD01 hD02 hD10 hD11 hD12 hD20 (hD21.trans hD12) hD22

/-- **`LT-116` CENTER SYMMETRY OBSTRUCTION FOR `2T` IN `SO(3)`.**
EVERY homomorphism `ρ : BinaryTetrahedral →* Matrix.specialOrthogonalGroup (Fin 3) ℝ` MUST kill the
unique central involution `zElem = -1` (`ρ zElem = 1`), and hence is NOT injective! -/
theorem binaryTetrahedral_no_faithful_so3
    (ρ : BinaryTetrahedral →* Matrix.specialOrthogonalGroup (Fin 3) ℝ) :
    ρ BinaryTetrahedral.zElem = 1 ∧ ¬ Function.Injective ρ := by
  have hz : ρ BinaryTetrahedral.zElem = 1 := by
    by_contra hne_sub
    have hne : (ρ BinaryTetrahedral.zElem).1 ≠ 1 := fun h => hne_sub (Subtype.ext h)
    have hsq : (ρ BinaryTetrahedral.zElem).1 * (ρ BinaryTetrahedral.zElem).1 = 1 := by
      have h2 : ρ BinaryTetrahedral.zElem ^ 2 = 1 := by
        rw [← map_pow, BinaryTetrahedral.zElem_sq, map_one]
      simpa [sq] using congrArg Subtype.val h2
    obtain ⟨Q, hQtQ, hQQt, hQZQ⟩ :=
      so3_involution_conj_diag (ρ BinaryTetrahedral.zElem).2 hsq hne
    -- Conjugated representation `ψ g = Qᵀ * (ρ g).1 * Q` in `SO(3)` commuting with `diagInv3`.
    let ψ : BinaryTetrahedral →* Matrix (Fin 3) (Fin 3) ℝ :=
      { toFun := fun g => Qᵀ * (ρ g).1 * Q
        map_one' := by simp [hQtQ]
        map_mul' := fun g h => by
          rw [map_mul]
          show Qᵀ * ((ρ g).1 * (ρ h).1) * Q = (Qᵀ * (ρ g).1 * Q) * (Qᵀ * (ρ h).1 * Q)
          calc Qᵀ * ((ρ g).1 * (ρ h).1) * Q
              = Qᵀ * (ρ g).1 * (Q * Qᵀ) * (ρ h).1 * Q := by rw [hQQt]; simp [Matrix.mul_assoc]
            _ = (Qᵀ * (ρ g).1 * Q) * (Qᵀ * (ρ h).1 * Q) := by simp [Matrix.mul_assoc] }
    have hψ_orth : ∀ g, (ψ g)ᵀ * ψ g = 1 := by
      intro g
      have hg : (ρ g).1ᵀ * (ρ g).1 = 1 :=
        (Matrix.mem_orthogonalGroup_iff' (Fin 3) ℝ).mp
          (Matrix.mem_specialOrthogonalGroup_iff.mp (ρ g).2).1
      calc (Qᵀ * (ρ g).1 * Q)ᵀ * (Qᵀ * (ρ g).1 * Q)
          = Qᵀ * (ρ g).1ᵀ * (Q * Qᵀ) * (ρ g).1 * Q := by simp [Matrix.mul_assoc]
        _ = Qᵀ * ((ρ g).1ᵀ * (ρ g).1) * Q := by rw [hQQt]; simp [Matrix.mul_assoc]
        _ = 1 := by rw [hg, Matrix.mul_one, hQtQ]
    have hψ_det : ∀ g, (ψ g).det = 1 := by
      intro g
      have hQdet2 : Q.det * Q.det = 1 := by
        have h := congrArg Matrix.det hQtQ
        rw [Matrix.det_mul, Matrix.det_transpose, Matrix.det_one] at h
        exact h
      have hgd : (ρ g).1.det = 1 := (Matrix.mem_specialOrthogonalGroup_iff.mp (ρ g).2).2
      have h := show (ψ g).det = (Q.det * Q.det) * (ρ g).1.det by
        simp only [ψ, MonoidHom.coe_mk, OneHom.coe_mk, Matrix.det_mul, Matrix.det_transpose]; ring
      rw [h, hQdet2, hgd, mul_one]
    have hψ_block : ∀ g : BinaryTetrahedral,
        ψ g 0 1 = 0 ∧ ψ g 0 2 = 0 ∧ ψ g 1 0 = 0 ∧ ψ g 2 0 = 0 := by
      intro g
      have hcomm : ψ g * diagInv3 = diagInv3 * ψ g := by
        rw [← hQZQ]
        change ψ g * ψ BinaryTetrahedral.zElem = ψ BinaryTetrahedral.zElem * ψ g
        rw [← map_mul, ← map_mul, BinaryTetrahedral.zElem_comm]
      have h01 := congrFun (congrFun hcomm 0) 1
      have h02 := congrFun (congrFun hcomm 0) 2
      have h10 := congrFun (congrFun hcomm 1) 0
      have h20 := congrFun (congrFun hcomm 2) 0
      simp [diagInv3, Matrix.mul_apply, Fin.sum_univ_three] at h01 h02 h10 h20
      exact ⟨by linarith, by linarith, by linarith, by linarith⟩
    -- The `(0,0)` entry is multiplicative on block-diagonal matrices in `SO(3)`.
    have hψ00_mul : ∀ g h : BinaryTetrahedral, ψ (g * h) 0 0 = ψ g 0 0 * ψ h 0 0 := by
      intro g h
      rw [map_mul, Matrix.mul_apply, Fin.sum_univ_three, (hψ_block g).1, (hψ_block g).2.1]
      ring
    have hψ00_sq : ∀ g : BinaryTetrahedral, (ψ g 0 0) ^ 2 = 1 := by
      intro g
      have h00 := congrFun (congrFun (hψ_orth g) 0) 0
      simp only [Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three,
        Matrix.one_apply, ↓reduceIte, (hψ_block g).2.2.1, (hψ_block g).2.2.2] at h00
      linear_combination h00
    -- Every commutator `c = g * h * g⁻¹ * h⁻¹` has `ψ c 0 0 = 1` and its 2×2 block in `SO(2)`.
    have hcomm_so2 : ∀ g h : BinaryTetrahedral,
        ψ (g * h * g⁻¹ * h⁻¹) 0 0 = 1 ∧
        ψ (g * h * g⁻¹ * h⁻¹) 2 2 = ψ (g * h * g⁻¹ * h⁻¹) 1 1 ∧
        ψ (g * h * g⁻¹ * h⁻¹) 2 1 = -ψ (g * h * g⁻¹ * h⁻¹) 1 2 := by
      intro g h
      set c := g * h * g⁻¹ * h⁻¹
      have h00_inv : ∀ x : BinaryTetrahedral, ψ x⁻¹ 0 0 = ψ x 0 0 := by
        intro x
        have h1 : ψ x 0 0 * ψ x⁻¹ 0 0 = 1 := by
          rw [← hψ00_mul, mul_inv_cancel, map_one]; simp
        have hsqx := hψ00_sq x
        linear_combination ψ x 0 0 * h1 - ψ x⁻¹ 0 0 * hsqx
      have hc00 : ψ c 0 0 = 1 := by
        simp only [c, hψ00_mul, h00_inv]
        have hsg := hψ00_sq g
        have hsh := hψ00_sq h
        calc ψ g 0 0 * ψ h 0 0 * ψ g 0 0 * ψ h 0 0
            = (ψ g 0 0) ^ 2 * (ψ h 0 0) ^ 2 := by ring
          _ = 1 := by rw [hsg, hsh]; ring
      have hb := hψ_block c
      have hdet := hψ_det c
      rw [Matrix.det_fin_three] at hdet
      simp [hc00, hb.1, hb.2.1, hb.2.2.1, hb.2.2.2] at hdet
      have hdet2 : ψ c 1 1 * ψ c 2 2 - ψ c 1 2 * ψ c 2 1 = 1 := by linarith
      have ho11 := congrFun (congrFun (hψ_orth c) 1) 1
      have ho22 := congrFun (congrFun (hψ_orth c) 2) 2
      simp only [Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three,
        Matrix.one_apply, ↓reduceIte, hb.1, hb.2.1] at ho11 ho22
      have hsumsq : (ψ c 1 1 - ψ c 2 2) ^ 2 + (ψ c 1 2 + ψ c 2 1) ^ 2 = 0 := by
        linear_combination ho11 + ho22 - 2 * hdet2
      exact ⟨hc00, by nlinarith [hsumsq], by nlinarith [hsumsq]⟩
    -- Any two commutators commute under `ψ` (because `SO(2)` is abelian!).
    have hcomm_comm : ∀ g₁ h₁ g₂ h₂ : BinaryTetrahedral,
        ψ (g₁ * h₁ * g₁⁻¹ * h₁⁻¹) * ψ (g₂ * h₂ * g₂⁻¹ * h₂⁻¹) =
        ψ (g₂ * h₂ * g₂⁻¹ * h₂⁻¹) * ψ (g₁ * h₁ * g₁⁻¹ * h₁⁻¹) := by
      intro g₁ h₁ g₂ h₂
      obtain ⟨_, h1_22, h1_21⟩ := hcomm_so2 g₁ h₁
      obtain ⟨_, h2_22, h2_21⟩ := hcomm_so2 g₂ h₂
      have hb1 := hψ_block (g₁ * h₁ * g₁⁻¹ * h₁⁻¹)
      have hb2 := hψ_block (g₂ * h₂ * g₂⁻¹ * h₂⁻¹)
      exact block_so2_comm
        ⟨hb1.1, hb1.2.1, hb1.2.2.1, hb1.2.2.2, h1_22, h1_21⟩
        ⟨hb2.1, hb2.2.1, hb2.2.2.1, hb2.2.2.2, h2_22, h2_21⟩
    -- Apply to the explicit double commutator `zElem = [[ω, qJ], [ω, qI]]`!
    set c₁ := BinaryTetrahedral.ω * BinaryTetrahedral.qJ *
      BinaryTetrahedral.ω⁻¹ * BinaryTetrahedral.qJ⁻¹
    set c₂ := BinaryTetrahedral.ω * BinaryTetrahedral.qI *
      BinaryTetrahedral.ω⁻¹ * BinaryTetrahedral.qI⁻¹
    have hψz_one : ψ BinaryTetrahedral.zElem = 1 := by
      rw [← BinaryTetrahedral.zElem_eq_double_commutator]
      have hcomm12 : ψ c₁ * ψ c₂ = ψ c₂ * ψ c₁ :=
        hcomm_comm BinaryTetrahedral.ω BinaryTetrahedral.qJ BinaryTetrahedral.ω BinaryTetrahedral.qI
      have hinv1 : ψ c₁ * ψ c₁⁻¹ = 1 := by rw [← map_mul, mul_inv_cancel, map_one]
      have hinv2 : ψ c₂ * ψ c₂⁻¹ = 1 := by rw [← map_mul, mul_inv_cancel, map_one]
      calc ψ (c₁ * c₂ * c₁⁻¹ * c₂⁻¹)
          = (ψ c₁ * ψ c₂) * ψ c₁⁻¹ * ψ c₂⁻¹ := by simp [map_mul]
        _ = (ψ c₂ * ψ c₁) * ψ c₁⁻¹ * ψ c₂⁻¹ := by rw [hcomm12]
        _ = ψ c₂ * (ψ c₁ * ψ c₁⁻¹) * ψ c₂⁻¹ := by simp [Matrix.mul_assoc]
        _ = ψ c₂ * ψ c₂⁻¹ := by rw [hinv1, Matrix.mul_one]
        _ = 1 := hinv2
    -- Contradiction with `ψ zElem = diagInv3` (`-1 ≠ 1` at entry `(1,1)`).
    have hdiag : diagInv3 = 1 := by
      rw [← hQZQ]
      exact hψz_one
    have h11 := congrFun (congrFun hdiag 1) 1
    simp [diagInv3] at h11
    norm_num at h11
  exact ⟨hz, fun hinj => BinaryTetrahedral.zElem_ne_one (hinj (by rw [hz, map_one]))⟩

/-- **MATCHED-ORDER-24 `2T` VS. `S₄` UNIVERSAL-COVER CONTRAST (`d406`).**
Both `BinaryTetrahedral` (`2T`) and `Equiv.Perm (Fin 4)` (`O ≅ S₄`) have order `24`:
- `2T` embeds faithfully in `SU(2)`, while EVERY homomorphism `2T →* SO(3)` kills `zElem` and is
  non-injective;
- `S₄` embeds faithfully in `SO(3)`, while EVERY homomorphism `S₄ →* SU(2)` has abelian image of
  cardinality `≤ 2` and is non-injective. -/
theorem matched_order24_2T_vs_S4_su2_vs_so3 :
    Fintype.card BinaryTetrahedral = 24 ∧
    Fintype.card (Equiv.Perm (Fin 4)) = 24 ∧
    (∃ ρ : BinaryTetrahedral →* SU2, Function.Injective ρ) ∧
    (∀ ρ : BinaryTetrahedral →* Matrix.specialOrthogonalGroup (Fin 3) ℝ,
      ρ BinaryTetrahedral.zElem = 1 ∧ ¬ Function.Injective ρ) ∧
    (∃ ρ : Equiv.Perm (Fin 4) →* Matrix.specialOrthogonalGroup (Fin 3) ℝ, Function.Injective ρ) ∧
    (∀ ρ : Equiv.Perm (Fin 4) →* SU2,
      (∀ g h, ρ g * ρ h = ρ h * ρ g) ∧ Nat.card ρ.range ≤ 2 ∧ ¬ Function.Injective ρ) :=
  ⟨binaryTetrahedral_card,
   by rw [Fintype.card_perm, Fintype.card_fin]; decide,
   ⟨binaryTetrahedralToSU2, binaryTetrahedralToSU2_injective⟩,
   binaryTetrahedral_no_faithful_so3,
   ⟨s4ToSO3, s4ToSO3_injective⟩,
   fun ρ => ⟨s4_hom_su2_comm ρ, s4_hom_su2_card_range_le_two ρ, s4_no_injective_hom_su2 ρ⟩⟩

/-- `2T` (`BinaryTetrahedral`) and `S₄` (`Equiv.Perm (Fin 4)`) are non-isomorphic groups of order
`24` (immediate from `s4ToSO3_injective` and `binaryTetrahedral_no_faithful_so3`). -/
theorem binaryTetrahedral_not_iso_s4 :
    IsEmpty (BinaryTetrahedral ≃* Equiv.Perm (Fin 4)) :=
  ⟨fun e => (binaryTetrahedral_no_faithful_so3 (s4ToSO3.comp e.toMonoidHom)).2
    (s4ToSO3_injective.comp e.injective)⟩

/-! ## Part 4: Explicit Adjoint Universal Cover `2T →* SO(3)` (`ker = {1, zElem}`, `|im| = 12`) -/

/-- Pure imaginary basis quaternions `(i, j, k)`. -/
private def pureBasis : Fin 3 → ℍ
  | ⟨0, _⟩ => ⟨0, 1, 0, 0⟩
  | ⟨1, _⟩ => ⟨0, 0, 1, 0⟩
  | ⟨2, _⟩ => ⟨0, 0, 0, 1⟩

/-- Extract the `(i, j, k)` coordinates of a quaternion. -/
private def pureCoord : Fin 3 → ℍ → ℝ
  | ⟨0, _⟩, q => q.imI
  | ⟨1, _⟩, q => q.imJ
  | ⟨2, _⟩, q => q.imK

/-- The `3 × 3` real adjoint action matrix of `q ∈ ℍ` on pure imaginary quaternions
`v ↦ q * v * star q` in the `(i, j, k)` basis. -/
def quatAdMat (q : ℍ) : Matrix (Fin 3) (Fin 3) ℝ :=
  Matrix.of fun i j => pureCoord i (q * pureBasis j * star q)

theorem quatAdMat_one : quatAdMat (1 : ℍ) = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [quatAdMat, pureCoord, pureBasis]

theorem quatAdMat_mul (p q : ℍ) : quatAdMat (p * q) = quatAdMat p * quatAdMat q := by
  ext i j; fin_cases i <;> fin_cases j <;>
    (simp [quatAdMat, pureCoord, pureBasis, Matrix.mul_apply, Fin.sum_univ_three,
      Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]; ring)

theorem quatAdMat_transpose (q : ℍ) : (quatAdMat q)ᵀ = quatAdMat (star q) := by
  ext i j; fin_cases i <;> fin_cases j <;>
    (simp [quatAdMat, pureCoord, pureBasis,
      Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]; try ring)

theorem quatAdMat_det (q : ℍ) : (quatAdMat q).det = (Quaternion.normSq q) ^ 3 := by
  rw [Matrix.det_fin_three, Quaternion.normSq_def']
  simp [quatAdMat, pureCoord, pureBasis,
    Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
  ring

theorem quatAdMat_mem_SO3 {u : ℍ} (hu : u ∈ unitary ℍ) :
    quatAdMat u ∈ Matrix.specialOrthogonalGroup (Fin 3) ℝ := by
  rw [Matrix.mem_specialOrthogonalGroup_iff]
  refine ⟨?_, ?_⟩
  · rw [Matrix.mem_orthogonalGroup_iff', quatAdMat_transpose, ← quatAdMat_mul, hu.1, quatAdMat_one]
  · rw [quatAdMat_det, Quaternion.normSq_eq_one_of_mem_unitary hu, one_pow]

/-- **EXPLICIT ADJOINT UNIVERSAL COVER `2T →* SO(3)` (`q ↦ (v ↦ q v q̄)`).** -/
def binaryTetrahedralAdjointSO3 :
    BinaryTetrahedral →* Matrix.specialOrthogonalGroup (Fin 3) ℝ where
  toFun g := ⟨quatAdMat g.1.1, quatAdMat_mem_SO3 g.1.2⟩
  map_one' := Subtype.ext quatAdMat_one
  map_mul' g h := Subtype.ext (quatAdMat_mul g.1.1 h.1.1)

/-- The exact kernel of the adjoint cover `2T →* SO(3)` is the central subgroup `{1, zElem}`. -/
theorem binaryTetrahedralAdjointSO3_ker_iff (g : BinaryTetrahedral) :
    binaryTetrahedralAdjointSO3 g = 1 ↔ g = 1 ∨ g = BinaryTetrahedral.zElem := by
  constructor
  · intro hg
    have hmat : quatAdMat g.1.1 = 1 := congrArg Subtype.val hg
    have h00 := congrFun (congrFun hmat 0) 0
    have h11 := congrFun (congrFun hmat 1) 1
    have h22 := congrFun (congrFun hmat 2) 2
    simp only [quatAdMat, Matrix.of_apply, pureCoord, pureBasis, Matrix.one_apply, ↓reduceIte,
      Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul,
      Quaternion.re_star, Quaternion.imI_star, Quaternion.imJ_star, Quaternion.imK_star] at h00 h11 h22
    have hnorm := Quaternion.normSq_eq_one_of_mem_unitary g.1.2
    rw [Quaternion.normSq_def'] at hnorm
    have hre2 : g.1.1.re ^ 2 = 1 := by linarith
    have himI : g.1.1.imI = 0 := by nlinarith
    have himJ : g.1.1.imJ = 0 := by nlinarith
    have himK : g.1.1.imK = 0 := by nlinarith
    rcases sq_eq_one_iff.mp hre2 with hpos | hneg
    · left
      apply Subtype.ext; apply Subtype.ext
      apply Quaternion.ext <;> simp [hpos, himI, himJ, himK]
    · right
      apply Subtype.ext; apply Subtype.ext
      apply Quaternion.ext <;> simp [BinaryTetrahedral.zElem, hurwitzQuat, hneg, himI, himJ, himK]
  · rintro (rfl | rfl)
    · exact map_one _
    · apply Subtype.ext
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [binaryTetrahedralAdjointSO3, quatAdMat, pureCoord, pureBasis,
          BinaryTetrahedral.zElem, hurwitzQuat,
          Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]

/-- The image of `binaryTetrahedralAdjointSO3` in `SO(3)` is non-abelian: `Ad(qI)` and `Ad(ω)` do
not commute. -/
theorem binaryTetrahedralAdjointSO3_nonabelian :
    binaryTetrahedralAdjointSO3 BinaryTetrahedral.qI *
        binaryTetrahedralAdjointSO3 BinaryTetrahedral.ω ≠
    binaryTetrahedralAdjointSO3 BinaryTetrahedral.ω *
        binaryTetrahedralAdjointSO3 BinaryTetrahedral.qI := by
  intro h
  have hm : quatAdMat BinaryTetrahedral.qI.1.1 * quatAdMat BinaryTetrahedral.ω.1.1 =
      quatAdMat BinaryTetrahedral.ω.1.1 * quatAdMat BinaryTetrahedral.qI.1.1 :=
    congrArg Subtype.val h
  have h02 := congrFun (congrFun hm 0) 2
  simp [quatAdMat, pureCoord, pureBasis, Matrix.mul_apply, Fin.sum_univ_three,
    BinaryTetrahedral.qI, BinaryTetrahedral.ω, hurwitzQuat,
    Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul] at h02
  norm_num at h02

/-- The image of `binaryTetrahedralAdjointSO3` in `SO(3)` has exact cardinality `12 = |2T / {±1}|`
(the identification with `T ≅ A₄` is not formalized here). -/
theorem binaryTetrahedralAdjointSO3_card_range :
    Nat.card binaryTetrahedralAdjointSO3.range = 12 := by
  have hker_card : Nat.card binaryTetrahedralAdjointSO3.ker = 2 := by
    let e : Bool → binaryTetrahedralAdjointSO3.ker := fun b =>
      if b then
        ⟨BinaryTetrahedral.zElem,
          (binaryTetrahedralAdjointSO3_ker_iff _).mpr (Or.inr rfl)⟩
      else
        ⟨1, (binaryTetrahedralAdjointSO3_ker_iff _).mpr (Or.inl rfl)⟩
    have he : Function.Bijective e := by
      constructor
      · intro a b hab
        cases a <;> cases b
        · rfl
        · exfalso
          exact BinaryTetrahedral.zElem_ne_one (congrArg Subtype.val hab).symm
        · exfalso
          exact BinaryTetrahedral.zElem_ne_one (congrArg Subtype.val hab)
        · rfl
      · rintro ⟨g, hg⟩
        rcases (binaryTetrahedralAdjointSO3_ker_iff g).mp hg with rfl | rfl
        · exact ⟨false, rfl⟩
        · exact ⟨true, rfl⟩
    rw [← Nat.card_congr (Equiv.ofBijective e he)]
    simp
  have hindex_eq : binaryTetrahedralAdjointSO3.ker.index =
      Nat.card binaryTetrahedralAdjointSO3.range := by
    rw [Subgroup.index_eq_card]
    exact Nat.card_congr (QuotientGroup.quotientKerEquivRange binaryTetrahedralAdjointSO3).toEquiv
  have hlag := Subgroup.card_mul_index binaryTetrahedralAdjointSO3.ker
  have h24 : Nat.card BinaryTetrahedral = 24 := by
    rw [Nat.card_eq_fintype_card, binaryTetrahedral_card]
  rw [hker_card, hindex_eq, h24] at hlag
  omega

/-- **EXPLICIT `2`-TO-`1` ADJOINT MAP `2T →* SO(3)` (`v ↦ q v q̄`, IMAGE ORDER `12`).**
Bundles the exact kernel `{1, zElem}`, non-abelian image (`Ad(qI)` and `Ad(ω)` do not commute),
and exact image cardinality `12 = |2T / {±1}|`; the identification with `T ≅ A₄` is not formalized
here. -/
theorem binaryTetrahedral_universal_cover_so3 :
    (∀ g : BinaryTetrahedral,
      binaryTetrahedralAdjointSO3 g = 1 ↔ g = 1 ∨ g = BinaryTetrahedral.zElem) ∧
    (binaryTetrahedralAdjointSO3 BinaryTetrahedral.qI *
        binaryTetrahedralAdjointSO3 BinaryTetrahedral.ω ≠
      binaryTetrahedralAdjointSO3 BinaryTetrahedral.ω *
        binaryTetrahedralAdjointSO3 BinaryTetrahedral.qI) ∧
    Nat.card binaryTetrahedralAdjointSO3.range = 12 :=
  ⟨binaryTetrahedralAdjointSO3_ker_iff,
    binaryTetrahedralAdjointSO3_nonabelian,
    binaryTetrahedralAdjointSO3_card_range⟩

end SO3Obstruction

/-! ## Registered Rung-0 nodes -/

def node_s4_hom_su2_image_subset_pm_one : NodeMeta :=
  { decl := ``s4_hom_su2_image_subset_pm_one, rung := 0, kind := .proven, root := .mathematics,
    title := "OCTAHEDRAL S₄ SU(2) IMAGE OBSTRUCTION: every homomorphism ρ : Equiv.Perm (Fin 4) →* SU(2) maps all elements into the 2-element central subgroup {1, -I₂}",
    paper := "BinaryTetrahedralObstruction.lean; LT-45; d406" }

def node_s4ToSO3_injective : NodeMeta :=
  { decl := ``s4ToSO3_injective, rung := 0, kind := .proven, root := .mathematics,
    title := "FAITHFUL SO(3) EMBEDDING OF S₄: the explicit signed tetrahedral homomorphism s4ToSO3 : Equiv.Perm (Fin 4) →* SO(3) is injective",
    paper := "BinaryTetrahedralObstruction.lean; LT-45; d406" }

def node_binaryTetrahedralToSU2_injective : NodeMeta :=
  { decl := ``binaryTetrahedralToSU2_injective, rung := 0, kind := .proven, root := .mathematics,
    title := "FAITHFUL SU(2) EMBEDDING OF 2T: the explicit inclusion binaryTetrahedralToSU2 : BinaryTetrahedral →* SU(2) of the 24 Hurwitz unit quaternions is injective",
    paper := "BinaryTetrahedralObstruction.lean; LT-45; LT-116; d406" }

def node_binaryTetrahedral_no_faithful_so3 : NodeMeta :=
  { decl := ``binaryTetrahedral_no_faithful_so3, rung := 0, kind := .proven, root := .mathematics,
    title := "LT-116 CENTER SYMMETRY OBSTRUCTION FOR 2T IN SO(3): every homomorphism BinaryTetrahedral →* SO(3) kills the central involution z = -1 and is non-injective",
    paper := "BinaryTetrahedralObstruction.lean; LT-116; d406" }

def node_binaryTetrahedral_not_iso_s4 : NodeMeta :=
  { decl := ``binaryTetrahedral_not_iso_s4, rung := 0, kind := .proven, root := .mathematics,
    title := "2T ≇ S₄: BinaryTetrahedral and Equiv.Perm (Fin 4) are non-isomorphic groups of order 24",
    paper := "BinaryTetrahedralObstruction.lean; LT-45; LT-116; d406" }

def node_binaryTetrahedral_universal_cover_so3 : NodeMeta :=
  { decl := ``binaryTetrahedral_universal_cover_so3, rung := 0, kind := .proven, root := .mathematics,
    title := "EXPLICIT 2-TO-1 ADJOINT MAP 2T →* SO(3) (v ↦ q v q̄): kernel exactly {1, −1}, non-abelian image of order 12 = |2T/{±1}|; the identification with T ≅ A₄ is not formalized here",
    paper := "BinaryTetrahedralObstruction.lean; LT-45; LT-116; d406" }

def node_matched_order24_2T_vs_S4_su2_vs_so3 : NodeMeta :=
  { decl := ``matched_order24_2T_vs_S4_su2_vs_so3, rung := 0, kind := .proven, root := .mathematics,
    title := "MATCHED-ORDER-24 2T VS. S₄ CONTRAST: both have order 24; 2T embeds faithfully in SU(2) and never faithfully in SO(3), while S₄ embeds faithfully in SO(3) and has only abelian image of cardinality ≤ 2 in SU(2)",
    paper := "BinaryTetrahedralObstruction.lean; LT-45; LT-116; d406" }

end Foundation.Rung0.BinaryTetrahedralObstruction
