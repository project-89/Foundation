/-
Rung 0 (substrate) — DICYCLIC VS. DIHEDRAL `SU(2)` REPRESENTATION OBSTRUCTION & `Dic₃` ODD-PLEX
PARITY OBSTRUCTION (backing `d400`, DESIGN 11.370).

WHAT THIS MODULE PROVES (kernel-checked, zero custom axioms; Mathlib + `QuaternionSU2`):
1. UNIQUE CENTRAL INVOLUTION IN `SU(2)` (`Matrix.specialUnitaryGroup (Fin 2) ℂ`):
   * `su2_sq_eq_one_iff`: every `g ∈ SU(2)` with `g ^ 2 = 1` satisfies `g = 1 ∨ g = negOneSU2`.
   * `su2_sq_eq_one_mem_center`: every `g ∈ SU(2)` with `g ^ 2 = 1` lies in `Subgroup.center SU(2)`.
   * `su2_unique_involution`: `negOneSU2` is the unique non-identity involution in `SU(2)`.
2. DIHEDRAL `SU(2)` ABELIANIZATION / NO NON-ABELIAN IMAGE THEOREM:
   * `dihedral_hom_su2_image_subset_pm_one`: for EVERY `n : ℕ` and EVERY group homomorphism
     `ρ : DihedralGroup n →* Matrix.specialUnitaryGroup (Fin 2) ℂ`, every element maps into
     `{1, negOneSU2}`.
   * `dihedral_hom_su2_comm`: every homomorphism `DihedralGroup n →* SU(2)` has abelian image
     (`∀ g h, ρ g * ρ h = ρ h * ρ g`), so ZERO non-abelian `SU(2)` images exist for any dihedral
     group.
   * `dihedral_hom_su2_card_range_le_two` & `dihedral_no_injective_hom_su2`: `Nat.card ρ.range ≤ 2`,
     and no injective `SU(2)` homomorphism exists for any `n ≥ 2`.
   * Explicit instantiations for `D₄` (`DihedralGroup 4`, order 8), `D₆` (`DihedralGroup 6`,
     order 12), and `D₈` (`DihedralGroup 8`, order 16).
3. FAITHFUL DICYCLIC `SU(2)` EMBEDDING THEOREM:
   * `DicyclicGroup n` (`n ≥ 1`): finite group of order `4 * n` (explicitly isomorphic to
     Mathlib's `QuaternionGroup n` via `dicyclicEquivQuaternionGroup`), with canonical elements
     `genA = a 1` and `genX = xa 0` satisfying `genA ^ (2 * n) = 1`, `genX ^ 2 = genA ^ n`, and
     `genX * genA * genX⁻¹ = genA⁻¹`, non-abelian for all `n ≥ 2`, with unique central involution
     `a n` (`a_half_mem_center`, `unique_involution`).
   * `dicyclicToSU2` & `dicyclicToSU2_injective`: explicit injective group homomorphism
     `DicyclicGroup n →* Matrix.specialUnitaryGroup (Fin 2) ℂ` via unit quaternions
     `cos(kπ/n) + i sin(kπ/n)` and `j` (composed with `Quaternion.unitaryToSpecialUnitaryGroup`).
   * Explicit non-abelian faithful instantiations for `Q₈ = DicyclicGroup 2`,
     `Dic₃ = DicyclicGroup 3`, and `Q₁₆ = DicyclicGroup 4`, plus the matched-order contrast theorem
     for `(DicyclicGroup n, DihedralGroup (2 * n))` (both order `4 * n`).
4. `Dic₃` ODD-PLEX PARITY OBSTRUCTION (Wanless 2002 / abelianization proof from `d400`):
   * `kPlex_even_of_hom_zmod4_sum_two`: for ANY finite group `G` admitting an additive homomorphism
     `φ : G → ZMod 4` with `∑ g : G, φ g = 2`, every `k`-plex `S` in the Cayley table of `G`
     satisfies `(2 : ZMod 4) * k = 0`, forcing `Even k`.
   * `dic3ToZMod4`: explicit homomorphism `DicyclicGroup 3 → ZMod 4` with element sum `2`.
   * `dic3_kPlex_even` & `dic3_no_odd_kPlex`: every `k`-plex in the Cayley table of `Dic₃` has even
     `k` (zero odd `k`-plexes exist for `Dic₃`); non-vacuity is witnessed by `zmod3_diag_is_onePlex`
     (an explicit odd 1-plex on `Multiplicative (ZMod 3)`) and `dic3_twoPlex_isKPlex` /
     `dic3_univ_is_twelvePlex` (explicit 2-plex and 12-plex on `Dic₃`).

SCOPE (honest; do not round up):
- Pure algebraic and combinatorial theorems on `Matrix.specialUnitaryGroup (Fin 2) ℂ`,
  `DihedralGroup n`, `DicyclicGroup n`, and `k`-plexes of finite group Cayley tables.
- Does NOT formalize dynamical EP adaptation, learning trajectories, or empirical arm crossover
  statistics from `d400`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Upstream.QuaternionSU2

namespace Foundation.Rung0.DicyclicDihedralObstruction

open Foundation.Meta
open scoped Matrix Quaternion

/-! ## Part 1: Unique Central Involution in `SU(2)` -/

/-- Convenience abbreviation for the genuine Mathlib special unitary group `SU(2)`. -/
abbrev SU2 : Type := Matrix.specialUnitaryGroup (Fin 2) ℂ

/-- The central involution `-I₂` inside `SU(2) = Matrix.specialUnitaryGroup (Fin 2) ℂ`. -/
def negOneSU2 : SU2 :=
  ⟨-(1 : Matrix (Fin 2) (Fin 2) ℂ), by
    rw [Matrix.mem_specialUnitaryGroup_iff]
    refine ⟨?_, ?_⟩
    · rw [Matrix.mem_unitaryGroup_iff']
      simp
    · rw [Matrix.det_neg, Fintype.card_fin, Matrix.det_one]
      norm_num⟩

@[simp] theorem negOneSU2_val : negOneSU2.1 = -(1 : Matrix (Fin 2) (Fin 2) ℂ) := rfl

theorem negOneSU2_ne_one : negOneSU2 ≠ 1 := by
  intro h
  have h00 := congrFun (congrFun (congrArg Subtype.val h) 0) 0
  simp [negOneSU2] at h00
  norm_num at h00

theorem negOneSU2_sq : negOneSU2 ^ 2 = 1 := by
  apply Subtype.ext
  change (negOneSU2.1) ^ 2 = (1 : Matrix (Fin 2) (Fin 2) ℂ)
  rw [sq, negOneSU2_val]
  simp

theorem negOneSU2_mem_center : negOneSU2 ∈ Subgroup.center SU2 := by
  rw [Subgroup.mem_center_iff]
  intro g
  apply Subtype.ext
  change g.1 * negOneSU2.1 = negOneSU2.1 * g.1
  rw [negOneSU2_val]
  simp

/-- A unit quaternion whose square is `1` must be `+1` or `-1`. -/
private theorem quaternion_sq_eq_one_of_normSq_eq_one {q : ℍ}
    (hnorm : Quaternion.normSq q = 1) (hsq : q * q = 1) :
    q = 1 ∨ q = -1 := by
  have hre : q.re * q.re - q.imI * q.imI - q.imJ * q.imJ - q.imK * q.imK = 1 := by
    have h := congrArg QuaternionAlgebra.re hsq
    simpa [Quaternion.re_mul] using h
  have hn : q.re ^ 2 + q.imI ^ 2 + q.imJ ^ 2 + q.imK ^ 2 = 1 := by
    simpa [Quaternion.normSq_def'] using hnorm
  have himI : q.imI = 0 := by nlinarith
  have himJ : q.imJ = 0 := by nlinarith
  have himK : q.imK = 0 := by nlinarith
  have hre2 : q.re * q.re = 1 := by nlinarith
  have hre_pm : q.re = 1 ∨ q.re = -1 := by
    have hfac : (q.re - 1) * (q.re + 1) = 0 := by linarith
    rcases mul_eq_zero.mp hfac with h1 | h2
    · left; linarith
    · right; linarith
  rcases hre_pm with h1 | h2
  · left
    apply Quaternion.ext <;> simp [h1, himI, himJ, himK]
  · right
    apply Quaternion.ext <;> simp [h2, himI, himJ, himK]

/-- **UNIQUE CENTRAL INVOLUTION CHARACTERIZATION IN `SU(2)`.**
Every element `g ∈ SU(2)` with `g ^ 2 = 1` equals `1` or `-1` (`negOneSU2`). -/
theorem su2_sq_eq_one_iff (g : SU2) : g ^ 2 = 1 ↔ g = 1 ∨ g = negOneSU2 := by
  constructor
  · intro hsq
    obtain ⟨q, hnorm, hqM⟩ := Quaternion.exists_quaternion_toMatrixℂ_eq g.2
    have hq_sq : q * q = 1 := by
      apply Quaternion.toMatrixℂ_injective
      rw [map_mul, map_one, hqM]
      have hg2 : g.1 * g.1 = 1 := by
        simpa [sq] using congrArg Subtype.val hsq
      exact hg2
    rcases quaternion_sq_eq_one_of_normSq_eq_one hnorm hq_sq with rfl | rfl
    · left
      apply Subtype.ext
      rw [← hqM, map_one]
      rfl
    · right
      apply Subtype.ext
      rw [← hqM, map_neg, map_one]
      rfl
  · rintro (rfl | rfl)
    · simp
    · exact negOneSU2_sq

/-- Every element `g ∈ SU(2)` with `g ^ 2 = 1` lies in the center of `SU(2)`. -/
theorem su2_sq_eq_one_mem_center {g : SU2} (hsq : g ^ 2 = 1) : g ∈ Subgroup.center SU2 := by
  rcases (su2_sq_eq_one_iff g).mp hsq with rfl | rfl
  · exact Subgroup.one_mem _
  · exact negOneSU2_mem_center

/-- `SU(2)` contains a **unique** involution (element of order 2), namely `-I₂`. -/
theorem su2_unique_involution : ∃! g : SU2, g ≠ 1 ∧ g ^ 2 = 1 := by
  refine ⟨negOneSU2, ⟨negOneSU2_ne_one, negOneSU2_sq⟩, ?_⟩
  rintro g ⟨hne, hsq⟩
  rcases (su2_sq_eq_one_iff g).mp hsq with rfl | rfl
  · exact absurd rfl hne
  · rfl

/-! ## Part 2: Dihedral `SU(2)` Abelianization / No Non-Abelian Image Theorem -/

/-- Every reflection `sr i` in `DihedralGroup n` maps to `1` or `-I₂` under any `SU(2)`
homomorphism (and hence lies in `center SU(2)`). -/
theorem dihedral_hom_su2_sr {n : ℕ} (ρ : DihedralGroup n →* SU2) (i : ZMod n) :
    ρ (DihedralGroup.sr i) = 1 ∨ ρ (DihedralGroup.sr i) = negOneSU2 := by
  rw [← su2_sq_eq_one_iff, sq, ← map_mul, DihedralGroup.sr_mul_self, map_one]

/-- Every rotation `r i` in `DihedralGroup n` maps to `1` or `-I₂` under any `SU(2)`
homomorphism: conjugation by the central image `ρ (sr 0)` forces `ρ (r i) = (ρ (r i))⁻¹`, hence
`ρ (r i) ^ 2 = 1`. -/
theorem dihedral_hom_su2_r {n : ℕ} (ρ : DihedralGroup n →* SU2) (i : ZMod n) :
    ρ (DihedralGroup.r i) = 1 ∨ ρ (DihedralGroup.r i) = negOneSU2 := by
  have hsr_sq : ρ (DihedralGroup.sr 0) ^ 2 = 1 :=
    (su2_sq_eq_one_iff _).mpr (dihedral_hom_su2_sr ρ 0)
  have hsr_center : ρ (DihedralGroup.sr 0) ∈ Subgroup.center SU2 :=
    su2_sq_eq_one_mem_center hsr_sq
  have hconj : DihedralGroup.sr 0 * DihedralGroup.r i * (DihedralGroup.sr 0)⁻¹ =
      (DihedralGroup.r i)⁻¹ := by
    rw [DihedralGroup.inv_sr, DihedralGroup.sr_mul_r, DihedralGroup.sr_mul_sr,
      DihedralGroup.inv_r]
    simp
  have hρ_conj : ρ (DihedralGroup.sr 0) * ρ (DihedralGroup.r i) * (ρ (DihedralGroup.sr 0))⁻¹ =
      (ρ (DihedralGroup.r i))⁻¹ := by
    have h := congrArg ρ hconj
    simpa only [map_mul, map_inv] using h
  have hcomm : ρ (DihedralGroup.sr 0) * ρ (DihedralGroup.r i) =
      ρ (DihedralGroup.r i) * ρ (DihedralGroup.sr 0) :=
    (Subgroup.mem_center_iff.mp hsr_center (ρ (DihedralGroup.r i))).symm
  rw [hcomm, mul_inv_cancel_right] at hρ_conj
  have hr_sq : ρ (DihedralGroup.r i) ^ 2 = 1 := by
    rw [sq]
    calc
      ρ (DihedralGroup.r i) * ρ (DihedralGroup.r i)
          = ρ (DihedralGroup.r i) * (ρ (DihedralGroup.r i))⁻¹ := by nth_rw 2 [hρ_conj]
      _ = 1 := mul_inv_cancel _
  exact (su2_sq_eq_one_iff _).mp hr_sq

/-- **DIHEDRAL `SU(2)` IMAGE OBSTRUCTION.**
For EVERY `n : ℕ` and EVERY group homomorphism `ρ : DihedralGroup n →* SU(2)`, EVERY group element
maps into the 2-element central subgroup `{1, -I₂}`. -/
theorem dihedral_hom_su2_image_subset_pm_one {n : ℕ} (ρ : DihedralGroup n →* SU2)
    (g : DihedralGroup n) :
    ρ g = 1 ∨ ρ g = negOneSU2 := by
  cases g with
  | r i => exact dihedral_hom_su2_r ρ i
  | sr i => exact dihedral_hom_su2_sr ρ i

/-- **NO NON-ABELIAN `SU(2)` IMAGE FOR ANY DIHEDRAL GROUP.**
For EVERY `n : ℕ` and EVERY group homomorphism `ρ : DihedralGroup n →* SU(2)`, the image of `ρ`
is abelian (`∀ g h, ρ g * ρ h = ρ h * ρ g`). -/
theorem dihedral_hom_su2_comm {n : ℕ} (ρ : DihedralGroup n →* SU2) (g h : DihedralGroup n) :
    ρ g * ρ h = ρ h * ρ g := by
  have hg : ρ g ∈ Subgroup.center SU2 :=
    su2_sq_eq_one_mem_center ((su2_sq_eq_one_iff _).mpr (dihedral_hom_su2_image_subset_pm_one ρ g))
  exact (Subgroup.mem_center_iff.mp hg (ρ h)).symm

/-- Every homomorphism `DihedralGroup n →* SU(2)` has image of cardinality at most `2`. -/
theorem dihedral_hom_su2_card_range_le_two {n : ℕ} (ρ : DihedralGroup n →* SU2) :
    Nat.card ρ.range ≤ 2 := by
  let f : ρ.range → Bool := fun x => @decide (x.1 = 1) (Classical.propDecidable _)
  have hf : Function.Injective f := by
    rintro ⟨x, g, hgx⟩ ⟨y, h, hhy⟩ hEq
    apply Subtype.ext
    dsimp only
    rcases dihedral_hom_su2_image_subset_pm_one ρ g with hg | hg <;>
    rcases dihedral_hom_su2_image_subset_pm_one ρ h with hh | hh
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

/-- For every `n ≥ 2`, NO injective homomorphism `DihedralGroup n →* SU(2)` exists. -/
theorem dihedral_no_injective_hom_su2 {n : ℕ} (hn : 2 ≤ n) (ρ : DihedralGroup n →* SU2) :
    ¬ Function.Injective ρ := by
  intro hinj
  haveI : NeZero n := ⟨by omega⟩
  have hcard : Nat.card (DihedralGroup n) ≤ Nat.card ρ.range :=
    Nat.card_le_card_of_injective (fun g => ⟨ρ g, g, rfl⟩) (fun _ _ h => hinj (congrArg Subtype.val h))
  have hdi : Nat.card (DihedralGroup n) = 2 * n := DihedralGroup.nat_card
  have hle2 : Nat.card ρ.range ≤ 2 := dihedral_hom_su2_card_range_le_two ρ
  omega

/-- Explicit instantiation for `D₄` (`DihedralGroup 4`, order 8): abelian image `⊆ {±I₂}`,
`|Im ρ| ≤ 2`, and not injective. -/
theorem d4_su2_obstruction (ρ : DihedralGroup 4 →* SU2) :
    (∀ g, ρ g = 1 ∨ ρ g = negOneSU2) ∧
    (∀ g h, ρ g * ρ h = ρ h * ρ g) ∧
    Nat.card ρ.range ≤ 2 ∧
    ¬ Function.Injective ρ :=
  ⟨dihedral_hom_su2_image_subset_pm_one ρ, dihedral_hom_su2_comm ρ,
    dihedral_hom_su2_card_range_le_two ρ, dihedral_no_injective_hom_su2 (by norm_num) ρ⟩

/-- Explicit instantiation for `D₆` (`DihedralGroup 6`, order 12): abelian image `⊆ {±I₂}`,
`|Im ρ| ≤ 2`, and not injective. -/
theorem d6_su2_obstruction (ρ : DihedralGroup 6 →* SU2) :
    (∀ g, ρ g = 1 ∨ ρ g = negOneSU2) ∧
    (∀ g h, ρ g * ρ h = ρ h * ρ g) ∧
    Nat.card ρ.range ≤ 2 ∧
    ¬ Function.Injective ρ :=
  ⟨dihedral_hom_su2_image_subset_pm_one ρ, dihedral_hom_su2_comm ρ,
    dihedral_hom_su2_card_range_le_two ρ, dihedral_no_injective_hom_su2 (by norm_num) ρ⟩

/-- Explicit instantiation for `D₈` (`DihedralGroup 8`, order 16): abelian image `⊆ {±I₂}`,
`|Im ρ| ≤ 2`, and not injective. -/
theorem d8_su2_obstruction (ρ : DihedralGroup 8 →* SU2) :
    (∀ g, ρ g = 1 ∨ ρ g = negOneSU2) ∧
    (∀ g h, ρ g * ρ h = ρ h * ρ g) ∧
    Nat.card ρ.range ≤ 2 ∧
    ¬ Function.Injective ρ :=
  ⟨dihedral_hom_su2_image_subset_pm_one ρ, dihedral_hom_su2_comm ρ,
    dihedral_hom_su2_card_range_le_two ρ, dihedral_no_injective_hom_su2 (by norm_num) ρ⟩

/-! ## Part 3: Faithful Dicyclic `SU(2)` Embedding Theorem -/

/-- The dicyclic group `Dic_n` of order `4n`, presented as
`⟨a, x | a^(2n) = 1, x^2 = a^n, x a x⁻¹ = a⁻¹⟩`.
Elements are represented uniquely in normal form as `a k` (`a^k`) and `xa k` (`x a^k`) for
`k : ZMod (2 * n)`. -/
inductive DicyclicGroup (n : ℕ) : Type
  | a : ZMod (2 * n) → DicyclicGroup n
  | xa : ZMod (2 * n) → DicyclicGroup n
  deriving DecidableEq

namespace DicyclicGroup

private lemma half_add_half (n : ℕ) : ((n : ZMod (2 * n)) + (n : ZMod (2 * n))) = 0 := by
  have h : (n : ZMod (2 * n)) + (n : ZMod (2 * n)) = ((2 * n : ℕ) : ZMod (2 * n)) := by
    push_cast; ring
  rw [h, ZMod.natCast_self]

private lemma neg_half (n : ℕ) : -(n : ZMod (2 * n)) = (n : ZMod (2 * n)) :=
  neg_eq_iff_add_eq_zero.mpr (half_add_half n)

private def mul {n : ℕ} : DicyclicGroup n → DicyclicGroup n → DicyclicGroup n
  | a i, a j => a (i + j)
  | a i, xa j => xa (j - i)
  | xa i, a j => xa (i + j)
  | xa i, xa j => a ((n : ZMod (2 * n)) + j - i)

private def one {n : ℕ} : DicyclicGroup n := a 0

private def inv {n : ℕ} : DicyclicGroup n → DicyclicGroup n
  | a i => a (-i)
  | xa i => xa (i + (n : ZMod (2 * n)))

instance (n : ℕ) : Group (DicyclicGroup n) where
  mul := mul
  one := one
  inv := inv
  mul_assoc x y z := by
    cases x with
    | a i =>
      cases y with
      | a j => cases z with
        | a k => change a (i + j + k) = a (i + (j + k)); congr 1; ring
        | xa k => change xa (k - (i + j)) = xa (k - j - i); congr 1; ring
      | xa j => cases z with
        | a k => change xa (j - i + k) = xa (j + k - i); congr 1; ring
        | xa k => change a ((n : ZMod (2 * n)) + k - (j - i)) = a (i + ((n : ZMod (2 * n)) + k - j)); congr 1; ring
    | xa i =>
      cases y with
      | a j => cases z with
        | a k => change xa (i + j + k) = xa (i + (j + k)); congr 1; ring
        | xa k => change a ((n : ZMod (2 * n)) + k - (i + j)) = a ((n : ZMod (2 * n)) + (k - j) - i); congr 1; ring
      | xa j => cases z with
        | a k => change a ((n : ZMod (2 * n)) + j - i + k) = a ((n : ZMod (2 * n)) + (j + k) - i); congr 1; ring
        | xa k =>
          change xa (k - ((n : ZMod (2 * n)) + j - i)) = xa (i + ((n : ZMod (2 * n)) + k - j))
          congr 1
          have h := neg_half n
          calc
            k - ((n : ZMod (2 * n)) + j - i) = -(n : ZMod (2 * n)) + (i + k - j) := by ring
            _ = (n : ZMod (2 * n)) + (i + k - j) := by rw [h]
            _ = i + ((n : ZMod (2 * n)) + k - j) := by ring
  one_mul x := by
    cases x <;> change mul one _ = _ <;> simp [one, mul]
  mul_one x := by
    cases x <;> change mul _ one = _ <;> simp [one, mul]
  inv_mul_cancel x := by
    cases x with
    | a i =>
      change mul (inv (a i)) (a i) = one
      simp [inv, mul, one]
    | xa i =>
      change mul (inv (xa i)) (xa i) = one
      dsimp only [inv, mul, one]
      congr 1
      ring

@[simp] theorem a_mul_a {n : ℕ} (i j : ZMod (2 * n)) :
    a i * a j = a (i + j) := rfl

@[simp] theorem a_mul_xa {n : ℕ} (i j : ZMod (2 * n)) :
    a i * xa j = xa (j - i) := rfl

@[simp] theorem xa_mul_a {n : ℕ} (i j : ZMod (2 * n)) :
    xa i * a j = xa (i + j) := rfl

@[simp] theorem xa_mul_xa {n : ℕ} (i j : ZMod (2 * n)) :
    xa i * xa j = a ((n : ZMod (2 * n)) + j - i) := rfl

@[simp] theorem one_def {n : ℕ} : (1 : DicyclicGroup n) = a 0 := rfl

@[simp] theorem inv_a {n : ℕ} (i : ZMod (2 * n)) : (a i)⁻¹ = a (-i) := rfl

@[simp] theorem inv_xa {n : ℕ} (i : ZMod (2 * n)) :
    (xa i)⁻¹ = xa (i + (n : ZMod (2 * n))) := rfl

theorem a_pow {n : ℕ} (i : ZMod (2 * n)) : ∀ k : ℕ, (a i) ^ k = a ((k : ZMod (2 * n)) * i)
  | 0 => by simp [one_def]
  | k + 1 => by
    rw [pow_succ, a_pow i k, a_mul_a]
    congr 1
    push_cast
    ring

/-- Canonical elements of `DicyclicGroup n` satisfying the dicyclic presentation relations. -/
def genA (n : ℕ) : DicyclicGroup n := a 1
def genX (n : ℕ) : DicyclicGroup n := xa 0

/-- Presentation relation 1: `a ^ (2 * n) = 1`. -/
theorem genA_pow_two_mul (n : ℕ) : (genA n) ^ (2 * n) = 1 := by
  rw [genA, a_pow, mul_one, ZMod.natCast_self, one_def]

/-- Presentation relation 2: `x ^ 2 = a ^ n`. -/
theorem genX_sq_eq_genA_pow (n : ℕ) : (genX n) ^ 2 = (genA n) ^ n := by
  rw [genX, genA, sq, xa_mul_xa, a_pow, mul_one]
  simp

/-- Presentation relation 3: `x a x⁻¹ = a⁻¹`. -/
theorem genX_conj_genA (n : ℕ) : genX n * genA n * (genX n)⁻¹ = (genA n)⁻¹ := by
  rw [genX, genA, xa_mul_a, inv_xa, xa_mul_xa, inv_a]
  congr 1
  have h := half_add_half n
  calc
    (n : ZMod (2 * n)) + (0 + (n : ZMod (2 * n))) - (0 + 1)
        = ((n : ZMod (2 * n)) + (n : ZMod (2 * n))) - 1 := by ring
    _ = 0 - 1 := by rw [h]
    _ = -1 := by ring

/-- Equivalence `DicyclicGroup n ≃ ZMod (2 * n) ⊕ ZMod (2 * n)`. -/
def equivSum (n : ℕ) : DicyclicGroup n ≃ ZMod (2 * n) ⊕ ZMod (2 * n) where
  toFun
    | a i => Sum.inl i
    | xa i => Sum.inr i
  invFun
    | Sum.inl i => a i
    | Sum.inr i => xa i
  left_inv x := by cases x <;> rfl
  right_inv x := by cases x <;> rfl

instance (n : ℕ) [NeZero n] : Fintype (DicyclicGroup n) :=
  haveI : NeZero (2 * n) := ⟨by have := NeZero.ne n; omega⟩
  Fintype.ofEquiv _ (equivSum n).symm

/-- Order of `DicyclicGroup n` is `4 * n` for every `n ≥ 1`. -/
theorem card (n : ℕ) [NeZero n] : Fintype.card (DicyclicGroup n) = 4 * n := by
  haveI : NeZero (2 * n) := ⟨by have := NeZero.ne n; omega⟩
  rw [Fintype.card_congr (equivSum n), Fintype.card_sum, ZMod.card]
  omega

/-- `DicyclicGroup n` is non-abelian for every `n ≥ 2`: `x * a ≠ a * x`. -/
theorem nonabelian {n : ℕ} (hn : 2 ≤ n) :
    genX n * genA n ≠ genA n * genX n := by
  intro h
  simp only [genX, genA, xa_mul_a, a_mul_xa, zero_add, zero_sub] at h
  have h1 : (1 : ZMod (2 * n)) = (-1 : ZMod (2 * n)) := DicyclicGroup.xa.inj h
  have h2 : ((2 : ℕ) : ZMod (2 * n)) = 0 := by
    calc
      ((2 : ℕ) : ZMod (2 * n)) = (1 : ZMod (2 * n)) + 1 := by norm_num
      _ = (1 : ZMod (2 * n)) + (-1 : ZMod (2 * n)) := by nth_rw 2 [h1]
      _ = 0 := add_neg_cancel _
  have hdvd : (2 * n) ∣ 2 := (ZMod.natCast_eq_zero_iff 2 (2 * n)).mp h2
  have hle : 2 * n ≤ 2 := Nat.le_of_dvd (by norm_num) hdvd
  omega

/-- The element `a n` lies in the center of `DicyclicGroup n`. -/
theorem a_half_mem_center (n : ℕ) :
    a (n : ZMod (2 * n)) ∈ Subgroup.center (DicyclicGroup n) := by
  rw [Subgroup.mem_center_iff]
  intro g
  cases g with
  | a i => rw [a_mul_a, a_mul_a, add_comm]
  | xa i =>
    rw [xa_mul_a, a_mul_xa]
    congr 1
    rw [sub_eq_add_neg, neg_half n]

/-- The central element `a n` is the unique non-identity involution of `DicyclicGroup n` (`n ≥ 1`). -/
theorem unique_involution {n : ℕ} (hn : 0 < n) :
    ∃! g : DicyclicGroup n, g ≠ 1 ∧ g ^ 2 = 1 := by
  haveI : NeZero (2 * n) := ⟨by omega⟩
  have hzn : (n : ZMod (2 * n)) ≠ 0 := by
    intro hz
    have hdvd : 2 * n ∣ n := (ZMod.natCast_eq_zero_iff n (2 * n)).mp hz
    have hle : 2 * n ≤ n := Nat.le_of_dvd hn hdvd
    omega
  refine ⟨a (n : ZMod (2 * n)), ⟨?_, ?_⟩, ?_⟩
  · intro h
    exact hzn (DicyclicGroup.a.inj h)
  · rw [sq, a_mul_a, half_add_half, one_def]
  · rintro g ⟨hne, hsq⟩
    cases g with
    | xa i =>
      rw [sq, xa_mul_xa] at hsq
      have h0 : (n : ZMod (2 * n)) + i - i = 0 := DicyclicGroup.a.inj hsq
      simp at h0
      exact absurd h0 hzn
    | a i =>
      rw [sq, a_mul_a, one_def] at hsq
      have hi : i + i = 0 := DicyclicGroup.a.inj hsq
      have hival_ne : i.val ≠ 0 := by
        intro hz
        apply hne
        have hi0 : i = 0 := by
          rw [← ZMod.natCast_zmod_val i, hz, Nat.cast_zero]
        rw [hi0, one_def]
      have h2val : ((2 * i.val : ℕ) : ZMod (2 * n)) = 0 := by
        push_cast
        rw [ZMod.natCast_zmod_val]
        calc
          2 * i = i + i := by ring
          _ = 0 := hi
      have hdvd : 2 * n ∣ 2 * i.val := (ZMod.natCast_eq_zero_iff (2 * i.val) (2 * n)).mp h2val
      have hdvd' : n ∣ i.val := Nat.dvd_of_mul_dvd_mul_left (by norm_num : 0 < 2) hdvd
      have hlt : i.val < 2 * n := i.val_lt
      rcases hdvd' with ⟨k, hk⟩
      have hk1 : k = 1 := by
        have hkpos : 0 < k := by
          by_contra h0
          have : k = 0 := by omega
          rw [this, mul_zero] at hk
          exact hival_ne hk
        have hklt : k < 2 := by
          by_contra hge
          have : 2 * n ≤ n * k := by nlinarith
          omega
        omega
      have hival : i.val = n := by rw [hk, hk1, mul_one]
      have hi_eq : i = (n : ZMod (2 * n)) := by
        rw [← ZMod.natCast_zmod_val i, hival]
      rw [hi_eq]

/-- Explicit group isomorphism `DicyclicGroup n ≃* QuaternionGroup n` identifying our dicyclic
group with Mathlib's `QuaternionGroup n`. -/
def dicyclicEquivQuaternionGroup (n : ℕ) : DicyclicGroup n ≃* QuaternionGroup n where
  toFun
    | a i => QuaternionGroup.a i
    | xa i => QuaternionGroup.xa i
  invFun
    | QuaternionGroup.a i => a i
    | QuaternionGroup.xa i => xa i
  left_inv x := by cases x <;> rfl
  right_inv x := by cases x <;> rfl
  map_mul' x y := by cases x <;> cases y <;> rfl

end DicyclicGroup

/-! ### Explicit Faithful `SU(2)` Embedding of `DicyclicGroup n` -/

private lemma cos_sin_zmod_congr {n : ℕ} (hn : 0 < n) {k : ZMod (2 * n)} {m : ℤ}
    (hm : (m : ZMod (2 * n)) = k) :
    Real.cos ((k.val : ℝ) * Real.pi / (n : ℝ)) = Real.cos ((m : ℝ) * Real.pi / (n : ℝ)) ∧
    Real.sin ((k.val : ℝ) * Real.pi / (n : ℝ)) = Real.sin ((m : ℝ) * Real.pi / (n : ℝ)) := by
  haveI : NeZero (2 * n) := ⟨by omega⟩
  have hnR : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (by omega)
  have hcast : ((k.val : ℤ) : ZMod (2 * n)) = (m : ZMod (2 * n)) := by
    rw [Int.cast_natCast, ZMod.natCast_zmod_val, hm]
  have hdvd : ((2 * n : ℕ) : ℤ) ∣ (k.val : ℤ) - m :=
    (ZMod.intCast_eq_intCast_iff_dvd_sub m (k.val : ℤ) (2 * n)).mp hcast.symm
  rcases hdvd with ⟨q, hq⟩
  have hangle : (k.val : ℝ) * Real.pi / (n : ℝ) =
      (m : ℝ) * Real.pi / (n : ℝ) + (q : ℝ) * (2 * Real.pi) := by
    have hqR : (k.val : ℝ) - (m : ℝ) = (2 * (n : ℝ)) * (q : ℝ) := by
      have hq' : ((k.val : ℤ) - m : ℤ) = (2 * n : ℤ) * q := by
        simpa [Nat.cast_mul, Nat.cast_ofNat] using hq
      exact_mod_cast hq'
    field_simp [hnR]
    nlinarith [hqR]
  rw [hangle]
  exact ⟨Real.cos_add_int_mul_two_pi _ q, Real.sin_add_int_mul_two_pi _ q⟩

/-- Raw quaternion map sending `DicyclicGroup n` into `ℍ`:
`a k ↦ cos(kπ/n) + sin(kπ/n)·i`, `xa k ↦ cos(kπ/n)·j − sin(kπ/n)·k`. -/
noncomputable def dicyclicToQuatFun {n : ℕ} : DicyclicGroup n → ℍ
  | DicyclicGroup.a k =>
    ⟨Real.cos ((k.val : ℝ) * Real.pi / (n : ℝ)), Real.sin ((k.val : ℝ) * Real.pi / (n : ℝ)), 0, 0⟩
  | DicyclicGroup.xa k =>
    ⟨0, 0, Real.cos ((k.val : ℝ) * Real.pi / (n : ℝ)), -Real.sin ((k.val : ℝ) * Real.pi / (n : ℝ))⟩

private lemma dicyclicToQuatFun_normSq {n : ℕ} (g : DicyclicGroup n) :
    Quaternion.normSq (dicyclicToQuatFun g) = 1 := by
  cases g with
  | a k =>
    simp only [dicyclicToQuatFun, Quaternion.normSq_def']
    have h := Real.cos_sq_add_sin_sq ((k.val : ℝ) * Real.pi / (n : ℝ))
    linarith
  | xa k =>
    simp only [dicyclicToQuatFun, Quaternion.normSq_def']
    have h := Real.cos_sq_add_sin_sq ((k.val : ℝ) * Real.pi / (n : ℝ))
    linarith

private lemma dicyclicToQuatFun_one {n : ℕ} :
    dicyclicToQuatFun (1 : DicyclicGroup n) = 1 := by
  apply Quaternion.ext <;>
    simp [DicyclicGroup.one_def, dicyclicToQuatFun]

private lemma dicyclicToQuatFun_mul {n : ℕ} (hn : 0 < n) (x y : DicyclicGroup n) :
    dicyclicToQuatFun (x * y) = dicyclicToQuatFun x * dicyclicToQuatFun y := by
  haveI : NeZero (2 * n) := ⟨by omega⟩
  have hnR : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (by omega)
  cases x with
  | a i =>
    cases y with
    | a j =>
      simp only [DicyclicGroup.a_mul_a, dicyclicToQuatFun]
      have hcs := cos_sin_zmod_congr hn (k := i + j) (m := (i.val : ℤ) + (j.val : ℤ))
        (by push_cast; simp)
      have harg : (((i.val : ℤ) + (j.val : ℤ) : ℤ) : ℝ) * Real.pi / (n : ℝ) =
          (i.val : ℝ) * Real.pi / (n : ℝ) + (j.val : ℝ) * Real.pi / (n : ℝ) := by
        push_cast; ring
      apply Quaternion.ext
      · simp only [Quaternion.re_mul, hcs.1, harg, Real.cos_add, mul_zero, sub_zero]
      · simp only [Quaternion.imI_mul, hcs.2, harg, Real.sin_add, mul_zero, add_zero, sub_zero]
        ring
      · simp only [Quaternion.imJ_mul, mul_zero, zero_mul, add_zero, sub_zero]
      · simp only [Quaternion.imK_mul, mul_zero, zero_mul, add_zero, sub_zero]
    | xa j =>
      simp only [DicyclicGroup.a_mul_xa, dicyclicToQuatFun]
      have hcs := cos_sin_zmod_congr hn (k := j - i) (m := (j.val : ℤ) - (i.val : ℤ))
        (by push_cast; simp)
      have harg : (((j.val : ℤ) - (i.val : ℤ) : ℤ) : ℝ) * Real.pi / (n : ℝ) =
          (j.val : ℝ) * Real.pi / (n : ℝ) - (i.val : ℝ) * Real.pi / (n : ℝ) := by
        push_cast; ring
      apply Quaternion.ext
      · simp only [Quaternion.re_mul, mul_zero, zero_mul, sub_zero]
      · simp only [Quaternion.imI_mul, mul_zero, zero_mul, add_zero, sub_zero]
      · simp only [Quaternion.imJ_mul, hcs.1, harg, Real.cos_sub, mul_zero, add_zero,
          mul_neg, sub_neg_eq_add]
        ring
      · simp only [Quaternion.imK_mul, hcs.2, harg, Real.sin_sub, mul_zero, add_zero,
          mul_neg]
        ring
  | xa i =>
    cases y with
    | a j =>
      simp only [DicyclicGroup.xa_mul_a, dicyclicToQuatFun]
      have hcs := cos_sin_zmod_congr hn (k := i + j) (m := (i.val : ℤ) + (j.val : ℤ))
        (by push_cast; simp)
      have harg : (((i.val : ℤ) + (j.val : ℤ) : ℤ) : ℝ) * Real.pi / (n : ℝ) =
          (i.val : ℝ) * Real.pi / (n : ℝ) + (j.val : ℝ) * Real.pi / (n : ℝ) := by
        push_cast; ring
      apply Quaternion.ext
      · simp only [Quaternion.re_mul, mul_zero, zero_mul, sub_zero]
      · simp only [Quaternion.imI_mul, mul_zero, zero_mul, add_zero, sub_zero]
      · simp only [Quaternion.imJ_mul, hcs.1, harg, Real.cos_add, mul_zero, neg_mul]
        ring
      · simp only [Quaternion.imK_mul, hcs.2, harg, Real.sin_add, mul_zero, zero_add,
          neg_mul]
        ring
    | xa j =>
      simp only [DicyclicGroup.xa_mul_xa, dicyclicToQuatFun]
      have hcs := cos_sin_zmod_congr hn (k := (n : ZMod (2 * n)) + j - i)
        (m := (n : ℤ) + (j.val : ℤ) - (i.val : ℤ)) (by push_cast; simp)
      have harg : (((n : ℤ) + (j.val : ℤ) - (i.val : ℤ) : ℤ) : ℝ) * Real.pi / (n : ℝ) =
          ((j.val : ℝ) * Real.pi / (n : ℝ) - (i.val : ℝ) * Real.pi / (n : ℝ)) + Real.pi := by
        push_cast
        field_simp [hnR]
        ring
      apply Quaternion.ext
      · simp only [Quaternion.re_mul, hcs.1, harg, Real.cos_add_pi, Real.cos_sub, mul_zero,
          zero_sub, neg_mul_neg]
        ring
      · simp only [Quaternion.imI_mul, hcs.2, harg, Real.sin_add_pi, Real.sin_sub, mul_zero,
          zero_add, mul_neg, neg_mul, sub_neg_eq_add]
        ring
      · simp only [Quaternion.imJ_mul, mul_zero, zero_mul, add_zero, sub_zero]
      · simp only [Quaternion.imK_mul, mul_zero, zero_mul, add_zero, sub_zero]

private lemma dicyclicToQuatFun_injective {n : ℕ} (hn : 0 < n) :
    Function.Injective (dicyclicToQuatFun (n := n)) := by
  haveI : NeZero (2 * n) := ⟨by omega⟩
  have hnR : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (by omega)
  have hangle_eq : ∀ i j : ZMod (2 * n),
      Real.cos ((i.val : ℝ) * Real.pi / (n : ℝ)) = Real.cos ((j.val : ℝ) * Real.pi / (n : ℝ)) →
      Real.sin ((i.val : ℝ) * Real.pi / (n : ℝ)) = Real.sin ((j.val : ℝ) * Real.pi / (n : ℝ)) →
      i = j := by
    intro i j hcos hsin
    have hexp : Complex.exp ((((i.val : ℝ) * Real.pi / (n : ℝ) : ℝ) : ℂ) * Complex.I) =
        Complex.exp ((((j.val : ℝ) * Real.pi / (n : ℝ) : ℝ) : ℂ) * Complex.I) := by
      rw [Complex.exp_mul_I, Complex.exp_mul_I]
      simp only [← Complex.ofReal_cos, ← Complex.ofReal_sin, hcos, hsin]
    obtain ⟨m, hm⟩ := Complex.exp_eq_exp_iff_exists_int.mp hexp
    have hre : (i.val : ℝ) * Real.pi / (n : ℝ) =
        (j.val : ℝ) * Real.pi / (n : ℝ) + (m : ℝ) * (2 * Real.pi) := by
      have him := congrArg Complex.im hm
      simp only [Complex.mul_im, Complex.mul_re, Complex.add_im, Complex.ofReal_re,
        Complex.ofReal_im, Complex.I_re, Complex.I_im, Complex.intCast_re, Complex.intCast_im,
        Complex.re_ofNat, Complex.im_ofNat, mul_one, zero_mul, mul_zero, add_zero, sub_zero] at him
      linarith
    have hdiff : ((i.val : ℤ) : ℝ) - ((j.val : ℤ) : ℝ) = ((2 * n : ℤ) : ℝ) * (m : ℝ) := by
      have h2 : ((i.val : ℝ) - (j.val : ℝ)) * Real.pi / (n : ℝ) = (m : ℝ) * (2 * Real.pi) := by
        have hsub : (i.val : ℝ) * Real.pi / (n : ℝ) - (j.val : ℝ) * Real.pi / (n : ℝ) =
            (m : ℝ) * (2 * Real.pi) := by linarith
        simpa [sub_mul, sub_div] using hsub
      have h3 : ((i.val : ℝ) - (j.val : ℝ)) * Real.pi = (2 * (n : ℝ) * (m : ℝ)) * Real.pi := by
        have hmul := congrArg (fun t => t * (n : ℝ)) h2
        rw [div_mul_cancel₀ _ hnR] at hmul
        linarith
      have h4 := mul_right_cancel₀ Real.pi_ne_zero h3
      push_cast
      linarith
    have hdiffZ : (i.val : ℤ) - (j.val : ℤ) = (2 * n : ℤ) * m := by
      exact_mod_cast hdiff
    have hi_lt : (i.val : ℤ) < 2 * n := by exact_mod_cast i.val_lt
    have hj_lt : (j.val : ℤ) < 2 * n := by exact_mod_cast j.val_lt
    have hi_nn : 0 ≤ (i.val : ℤ) := Nat.cast_nonneg _
    have hj_nn : 0 ≤ (j.val : ℤ) := Nat.cast_nonneg _
    have hm0 : m = 0 := by nlinarith
    rw [hm0, mul_zero] at hdiffZ
    have hval : i.val = j.val := by omega
    rw [← ZMod.natCast_zmod_val i, ← ZMod.natCast_zmod_val j, hval]
  intro x y hxy
  cases x with
  | a i =>
    cases y with
    | a j =>
      have hcos : Real.cos ((i.val : ℝ) * Real.pi / (n : ℝ)) =
          Real.cos ((j.val : ℝ) * Real.pi / (n : ℝ)) := congrArg QuaternionAlgebra.re hxy
      have hsin : Real.sin ((i.val : ℝ) * Real.pi / (n : ℝ)) =
          Real.sin ((j.val : ℝ) * Real.pi / (n : ℝ)) := congrArg QuaternionAlgebra.imI hxy
      rw [hangle_eq i j hcos hsin]
    | xa j =>
      have h1 : Real.cos ((i.val : ℝ) * Real.pi / (n : ℝ)) = 0 :=
        congrArg QuaternionAlgebra.re hxy
      have h2 : Real.sin ((i.val : ℝ) * Real.pi / (n : ℝ)) = 0 :=
        congrArg QuaternionAlgebra.imI hxy
      have hsq := Real.cos_sq_add_sin_sq ((i.val : ℝ) * Real.pi / (n : ℝ))
      rw [h1, h2] at hsq
      norm_num at hsq
  | xa i =>
    cases y with
    | a j =>
      have h1 : (0 : ℝ) = Real.cos ((j.val : ℝ) * Real.pi / (n : ℝ)) :=
        congrArg QuaternionAlgebra.re hxy
      have h2 : (0 : ℝ) = Real.sin ((j.val : ℝ) * Real.pi / (n : ℝ)) :=
        congrArg QuaternionAlgebra.imI hxy
      have hsq := Real.cos_sq_add_sin_sq ((j.val : ℝ) * Real.pi / (n : ℝ))
      rw [← h1, ← h2] at hsq
      norm_num at hsq
    | xa j =>
      have hcos : Real.cos ((i.val : ℝ) * Real.pi / (n : ℝ)) =
          Real.cos ((j.val : ℝ) * Real.pi / (n : ℝ)) := congrArg QuaternionAlgebra.imJ hxy
      have hnsin : -Real.sin ((i.val : ℝ) * Real.pi / (n : ℝ)) =
          -Real.sin ((j.val : ℝ) * Real.pi / (n : ℝ)) := congrArg QuaternionAlgebra.imK hxy
      rw [hangle_eq i j hcos (neg_inj.mp hnsin)]

/-- Explicit group homomorphism from `DicyclicGroup n` into the unit quaternions `unitary ℍ`. -/
noncomputable def dicyclicToUnitQuat (n : ℕ) (hn : 0 < n) : DicyclicGroup n →* unitary ℍ where
  toFun g := ⟨dicyclicToQuatFun g, by
    rw [Unitary.mem_iff]
    constructor
    · rw [Quaternion.star_mul_self, dicyclicToQuatFun_normSq]; exact Quaternion.coe_one
    · rw [Quaternion.self_mul_star, dicyclicToQuatFun_normSq]; exact Quaternion.coe_one⟩
  map_one' := Subtype.ext dicyclicToQuatFun_one
  map_mul' x y := Subtype.ext (dicyclicToQuatFun_mul hn x y)

/-- **EXPLICIT FAITHFUL `SU(2)` EMBEDDING OF `DicyclicGroup n`.**
For every `n ≥ 1`, `dicyclicToSU2 n hn : DicyclicGroup n →* SU(2)` embeds `Dic_n` into the genuine
Mathlib special unitary group `Matrix.specialUnitaryGroup (Fin 2) ℂ`. -/
noncomputable def dicyclicToSU2 (n : ℕ) (hn : 0 < n) : DicyclicGroup n →* SU2 :=
  Quaternion.unitaryToSpecialUnitaryGroup.comp (dicyclicToUnitQuat n hn)

/-- **FAITHFUL DICYCLIC `SU(2)` EMBEDDING THEOREM.**
For every `n ≥ 1`, `dicyclicToSU2 n hn : DicyclicGroup n →* SU(2)` is injective. -/
theorem dicyclicToSU2_injective (n : ℕ) (hn : 0 < n) :
    Function.Injective (dicyclicToSU2 n hn) := by
  intro x y hxy
  have hu : dicyclicToUnitQuat n hn x = dicyclicToUnitQuat n hn y :=
    Quaternion.unitaryToSpecialUnitaryGroup_injective hxy
  exact dicyclicToQuatFun_injective hn (congrArg Subtype.val hu)

/-- For every `n ≥ 2`, `DicyclicGroup n` embeds faithfully in `SU(2)` with non-abelian image. -/
theorem dicyclic_faithful_nonabelian_su2 (n : ℕ) (hn : 2 ≤ n) :
    ∃ ρ : DicyclicGroup n →* SU2,
      Function.Injective ρ ∧
      ρ (DicyclicGroup.genX n) * ρ (DicyclicGroup.genA n) ≠
        ρ (DicyclicGroup.genA n) * ρ (DicyclicGroup.genX n) := by
  have hpos : 0 < n := by omega
  refine ⟨dicyclicToSU2 n hpos, dicyclicToSU2_injective n hpos, ?_⟩
  intro hcomm
  have hmul : dicyclicToSU2 n hpos (DicyclicGroup.genX n * DicyclicGroup.genA n) =
      dicyclicToSU2 n hpos (DicyclicGroup.genA n * DicyclicGroup.genX n) := by
    simpa only [map_mul] using hcomm
  exact DicyclicGroup.nonabelian hn (dicyclicToSU2_injective n hpos hmul)

/-- Explicit instantiation for `Q₈ = DicyclicGroup 2` (order 8): faithful non-abelian `SU(2)`
embedding. -/
theorem q8_faithful_nonabelian_su2 :
    Fintype.card (DicyclicGroup 2) = 8 ∧
    ∃ ρ : DicyclicGroup 2 →* SU2,
      Function.Injective ρ ∧
      ρ (DicyclicGroup.genX 2) * ρ (DicyclicGroup.genA 2) ≠
        ρ (DicyclicGroup.genA 2) * ρ (DicyclicGroup.genX 2) :=
  ⟨DicyclicGroup.card 2, dicyclic_faithful_nonabelian_su2 2 (by norm_num)⟩

/-- Explicit instantiation for `Dic₃ = DicyclicGroup 3` (order 12): faithful non-abelian `SU(2)`
embedding. -/
theorem dic3_faithful_nonabelian_su2 :
    Fintype.card (DicyclicGroup 3) = 12 ∧
    ∃ ρ : DicyclicGroup 3 →* SU2,
      Function.Injective ρ ∧
      ρ (DicyclicGroup.genX 3) * ρ (DicyclicGroup.genA 3) ≠
        ρ (DicyclicGroup.genA 3) * ρ (DicyclicGroup.genX 3) :=
  ⟨DicyclicGroup.card 3, dicyclic_faithful_nonabelian_su2 3 (by norm_num)⟩

/-- Explicit instantiation for `Q₁₆ = DicyclicGroup 4` (order 16): faithful non-abelian `SU(2)`
embedding. -/
theorem q16_faithful_nonabelian_su2 :
    Fintype.card (DicyclicGroup 4) = 16 ∧
    ∃ ρ : DicyclicGroup 4 →* SU2,
      Function.Injective ρ ∧
      ρ (DicyclicGroup.genX 4) * ρ (DicyclicGroup.genA 4) ≠
        ρ (DicyclicGroup.genA 4) * ρ (DicyclicGroup.genX 4) :=
  ⟨DicyclicGroup.card 4, dicyclic_faithful_nonabelian_su2 4 (by norm_num)⟩

/-- **MATCHED-ORDER `Dic_n` VS. `D_{2n}` `SU(2)` CONTRAST THEOREM.**
For every `n ≥ 2`, `Dic_n = DicyclicGroup n` and `D_{2n} = DihedralGroup (2 * n)` have the EXACT
same order `4 * n`, yet `Dic_n` embeds faithfully (and non-abelianly) in `SU(2)` while EVERY
homomorphism `D_{2n} →* SU(2)` has abelian central image of order at most `2`. -/
theorem matched_order_dicyclic_vs_dihedral_su2 (n : ℕ) (hn : 2 ≤ n) :
    haveI : NeZero n := ⟨by omega⟩
    haveI : NeZero (2 * n) := ⟨by omega⟩
    Fintype.card (DicyclicGroup n) = 4 * n ∧
    Fintype.card (DihedralGroup (2 * n)) = 4 * n ∧
    (∃ ρ : DicyclicGroup n →* SU2,
      Function.Injective ρ ∧
      ρ (DicyclicGroup.genX n) * ρ (DicyclicGroup.genA n) ≠
        ρ (DicyclicGroup.genA n) * ρ (DicyclicGroup.genX n)) ∧
    (∀ σ : DihedralGroup (2 * n) →* SU2,
      (∀ g h, σ g * σ h = σ h * σ g) ∧ Nat.card σ.range ≤ 2 ∧ ¬ Function.Injective σ) := by
  haveI : NeZero n := ⟨by omega⟩
  haveI : NeZero (2 * n) := ⟨by omega⟩
  refine ⟨DicyclicGroup.card n, ?_, dicyclic_faithful_nonabelian_su2 n hn, fun σ =>
    ⟨dihedral_hom_su2_comm σ, dihedral_hom_su2_card_range_le_two σ,
      dihedral_no_injective_hom_su2 (by omega) σ⟩⟩
  rw [DihedralGroup.card]
  omega

/-! ## Part 4: `Dic₃` Odd-Plex Parity Obstruction (Wanless 2002 / Abelianization Proof) -/

/-- A `k`-plex in the Cayley table of a finite group `G` is a subset `S ⊆ G × G` in which every
group element occurs exactly `k` times as a row coordinate `p.1`, `k` times as a column coordinate
`p.2`, and `k` times as a Cayley-table product `p.1 * p.2`. -/
def IsKPlex {G : Type*} [Fintype G] [DecidableEq G] [Group G]
    (k : ℕ) (S : Finset (G × G)) : Prop :=
  (∀ r : G, (S.filter (fun p => p.1 = r)).card = k) ∧
  (∀ c : G, (S.filter (fun p => p.2 = c)).card = k) ∧
  (∀ y : G, (S.filter (fun p => p.1 * p.2 = y)).card = k)

/-- **ABELIANIZATION `ZMod 4` ODD-PLEX PARITY OBSTRUCTION (Wanless 2002).**
For ANY finite group `G` admitting a homomorphism `φ : G → ZMod 4` (`∀ g h, φ (g * h) = φ g + φ h`)
whose element sum is `∑ g : G, φ g = 2`, every `k`-plex `S` in the Cayley table of `G` satisfies
`(k : ZMod 4) * 2 = 0`, forcing `Even k`. -/
theorem kPlex_even_of_hom_zmod4_sum_two {G : Type*} [Fintype G] [DecidableEq G] [Group G]
    (φ : G → ZMod 4) (hφ : ∀ g h : G, φ (g * h) = φ g + φ h)
    (hsum : (∑ g : G, φ g) = (2 : ZMod 4))
    {k : ℕ} {S : Finset (G × G)} (hS : IsKPlex k S) :
    Even k := by
  have hfiber : ∀ (f : G × G → G),
      (∀ x : G, (S.filter (fun p => f p = x)).card = k) →
      (∑ p ∈ S, φ (f p)) = (k : ZMod 4) * (∑ g : G, φ g) := by
    intro f hcard
    calc
      (∑ p ∈ S, φ (f p))
          = ∑ x ∈ (Finset.univ : Finset G), ∑ p ∈ S.filter (fun p => f p = x), φ (f p) :=
            (Finset.sum_fiberwise_of_maps_to (fun _ _ => Finset.mem_univ _) _).symm
      _ = ∑ x : G, ∑ _p ∈ S.filter (fun p => f p = x), φ x := by
            refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun p hp => ?_
            rw [(Finset.mem_filter.mp hp).2]
      _ = ∑ x : G, ((S.filter (fun p => f p = x)).card : ZMod 4) * φ x := by
            refine Finset.sum_congr rfl fun x _ => ?_
            rw [Finset.sum_const, nsmul_eq_mul]
      _ = ∑ x : G, (k : ZMod 4) * φ x := by
            refine Finset.sum_congr rfl fun x _ => by rw [hcard x]
      _ = (k : ZMod 4) * (∑ g : G, φ g) := (Finset.mul_sum _ _ _).symm
  have hrow : (∑ p ∈ S, φ p.1) = (k : ZMod 4) * (∑ g : G, φ g) := hfiber Prod.fst hS.1
  have hcol : (∑ p ∈ S, φ p.2) = (k : ZMod 4) * (∑ g : G, φ g) := hfiber Prod.snd hS.2.1
  have hprod : (∑ p ∈ S, φ (p.1 * p.2)) = (k : ZMod 4) * (∑ g : G, φ g) :=
    hfiber (fun p => p.1 * p.2) hS.2.2
  have hadd : (∑ p ∈ S, φ (p.1 * p.2)) = (∑ p ∈ S, φ p.1) + (∑ p ∈ S, φ p.2) := by
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun p _ => hφ p.1 p.2
  rw [hprod, hrow, hcol, hsum] at hadd
  have hzero : (k : ZMod 4) * (2 : ZMod 4) = 0 := by
    have hsub := congrArg (fun t : ZMod 4 => t - (k : ZMod 4) * (2 : ZMod 4)) hadd
    simpa using hsub.symm
  have h2k : ((2 * k : ℕ) : ZMod 4) = 0 := by
    push_cast
    simpa [mul_comm] using hzero
  have hdvd : 4 ∣ 2 * k := (ZMod.natCast_eq_zero_iff (2 * k) 4).mp h2k
  rcases hdvd with ⟨m, hm⟩
  exact ⟨m, by omega⟩

/-- Explicit abelianization homomorphism `Dic₃ → ZMod 4`: `a k ↦ 2k (mod 4)`, `xa k ↦ 1 + 2k (mod 4)`. -/
def dic3ToZMod4 : DicyclicGroup 3 → ZMod 4
  | DicyclicGroup.a k => ((2 * k.val : ℕ) : ZMod 4)
  | DicyclicGroup.xa k => ((1 + 2 * k.val : ℕ) : ZMod 4)

theorem dic3ToZMod4_mul : ∀ g h : DicyclicGroup 3,
    dic3ToZMod4 (g * h) = dic3ToZMod4 g + dic3ToZMod4 h := by
  decide

theorem dic3ToZMod4_sum : (∑ g : DicyclicGroup 3, dic3ToZMod4 g) = (2 : ZMod 4) := by
  decide

/-- **NO ODD `k`-PLEX FOR `Dic₃` (Wanless 2002 / `d400`).**
Every `k`-plex in the Cayley table of `Dic₃ = DicyclicGroup 3` must have even `k`. -/
theorem dic3_kPlex_even {k : ℕ} {S : Finset (DicyclicGroup 3 × DicyclicGroup 3)}
    (hS : IsKPlex k S) : Even k :=
  kPlex_even_of_hom_zmod4_sum_two dic3ToZMod4 dic3ToZMod4_mul dic3ToZMod4_sum hS

/-- Equivalent negative formulation: no odd-`k` `k`-plex exists in the Cayley table of `Dic₃`. -/
theorem dic3_no_odd_kPlex {k : ℕ} (hodd : Odd k) :
    ¬ ∃ S : Finset (DicyclicGroup 3 × DicyclicGroup 3), IsKPlex k S := by
  rintro ⟨S, hS⟩
  exact Nat.not_even_iff_odd.mpr hodd (dic3_kPlex_even hS)

/-- Non-vacuity witness 1: the diagonal of `Multiplicative (ZMod 3)` is an explicit odd `1`-plex,
confirming that odd `k`-plexes genuinely exist under `IsKPlex`. -/
theorem zmod3_diag_is_onePlex :
    IsKPlex 1 (Finset.univ.image (fun g : Multiplicative (ZMod 3) => (g, g))) := by
  unfold IsKPlex
  decide

/-- Explicit `24`-element subset of `Dic₃ × Dic₃` forming a `2`-plex in the Cayley table of `Dic₃`. -/
def dic3TwoPlex : Finset (DicyclicGroup 3 × DicyclicGroup 3) :=
  Finset.univ.image (fun k : ZMod 6 => (DicyclicGroup.a k, DicyclicGroup.a k)) ∪
  Finset.univ.image (fun k : ZMod 6 => (DicyclicGroup.xa k, DicyclicGroup.xa (-k))) ∪
  Finset.univ.image (fun k : ZMod 6 => (DicyclicGroup.a k, DicyclicGroup.xa (-k))) ∪
  Finset.univ.image (fun k : ZMod 6 => (DicyclicGroup.xa k, DicyclicGroup.a (k + 1)))

/-- Non-vacuity witness 2 (sharpest even parity): `dic3TwoPlex` is an explicit `2`-plex in the
Cayley table of `Dic₃`, confirming that `dic3_no_odd_kPlex` is a genuine parity obstruction. -/
theorem dic3_twoPlex_isKPlex : IsKPlex 2 dic3TwoPlex := by
  unfold IsKPlex dic3TwoPlex
  decide

/-- Non-vacuity witness 3: the full Cayley table `Finset.univ` of `Dic₃` is a `12`-plex. -/
theorem dic3_univ_is_twelvePlex :
    IsKPlex 12 (Finset.univ : Finset (DicyclicGroup 3 × DicyclicGroup 3)) := by
  unfold IsKPlex
  decide

/-! ## Registered nodes -/

def node_su2_unique_involution : NodeMeta :=
  { decl := ``su2_unique_involution, rung := 0, kind := .proven, root := .mathematics,
    title := "UNIQUE INVOLUTION IN SU(2): -I₂ is the unique element g ∈ SU(2) satisfying g ≠ 1 and g² = 1",
    paper := "DicyclicDihedralObstruction.lean; d400 DESIGN 11.370" }

def node_dihedral_hom_su2_image_subset_pm_one : NodeMeta :=
  { decl := ``dihedral_hom_su2_image_subset_pm_one, rung := 0, kind := .proven, root := .mathematics,
    title := "DIHEDRAL SU(2) IMAGE OBSTRUCTION: for every n and every homomorphism ρ : DihedralGroup n →* SU(2), every element maps into the 2-element central subgroup {1, -I₂}",
    paper := "DicyclicDihedralObstruction.lean; d400 DESIGN 11.370" }

def node_dihedral_hom_su2_comm : NodeMeta :=
  { decl := ``dihedral_hom_su2_comm, rung := 0, kind := .proven, root := .mathematics,
    title := "NO NON-ABELIAN SU(2) IMAGE FOR ANY DIHEDRAL GROUP: every homomorphism ρ : DihedralGroup n →* SU(2) has abelian image (ρ g * ρ h = ρ h * ρ g)",
    paper := "DicyclicDihedralObstruction.lean; d400 DESIGN 11.370" }

def node_dicyclicToSU2_injective : NodeMeta :=
  { decl := ``dicyclicToSU2_injective, rung := 0, kind := .proven, root := .mathematics,
    title := "FAITHFUL DICYCLIC SU(2) EMBEDDING: for every n ≥ 1, the explicit homomorphism dicyclicToSU2 : DicyclicGroup n →* SU(2) is injective",
    paper := "DicyclicDihedralObstruction.lean; d400 DESIGN 11.370" }

def node_matched_order_dicyclic_vs_dihedral_su2 : NodeMeta :=
  { decl := ``matched_order_dicyclic_vs_dihedral_su2, rung := 0, kind := .proven, root := .mathematics,
    title := "MATCHED-ORDER Dic_n VS. D_{2n} SU(2) CONTRAST: for every n ≥ 2, Dic_n and D_{2n} both have order 4n, Dic_n embeds faithfully and non-abelianly in SU(2), while every D_{2n} →* SU(2) has abelian image of cardinality ≤ 2 and is non-injective",
    paper := "DicyclicDihedralObstruction.lean; d400 DESIGN 11.370" }

def node_kPlex_even_of_hom_zmod4_sum_two : NodeMeta :=
  { decl := ``kPlex_even_of_hom_zmod4_sum_two, rung := 0, kind := .proven, root := .mathematics,
    title := "ABELIANIZATION Z₄ ODD-PLEX PARITY OBSTRUCTION (Wanless 2002): for any finite group G admitting a homomorphism φ : G → ZMod 4 with ∑_{g∈G} φ(g) = 2, every k-plex in the Cayley table of G has even k",
    paper := "DicyclicDihedralObstruction.lean; d400 DESIGN 11.370" }

def node_dic3_kPlex_even : NodeMeta :=
  { decl := ``dic3_kPlex_even, rung := 0, kind := .proven, root := .mathematics,
    title := "Dic₃ ODD-PLEX PARITY OBSTRUCTION: every k-plex in the Cayley table of Dic₃ = DicyclicGroup 3 must have even k (zero odd k-plexes exist for Dic₃)",
    paper := "DicyclicDihedralObstruction.lean; d400 DESIGN 11.370" }

end Foundation.Rung0.DicyclicDihedralObstruction
