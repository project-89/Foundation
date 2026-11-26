/-
Rung 0 (substrate) — ORDER-32 EXTRASPECIAL PAIR `2^{1+4}_+` VS. `2^{1+4}_-`: SHARED `SU(2)`
BLINDNESS, FAITHFUL `SO(4)` VS. `Sp(2)` EMBEDDINGS, SCHUR COMMUTANT `= ℂ · I₄`, FROBENIUS–SCHUR
INDICATORS `±1` OF `ρ₊` / `ρ₋`, BILINEAR-FORM & DIMENSION OBSTRUCTIONS, AND SHARP `SO(8)`
REALIFICATION (backing `d404`).

NOTATION CONVENTION:
- `Sp(4, ℂ)` denotes the complex symplectic group of `4 × 4` matrices `{M ∈ M₄(ℂ) | Mᵀ Ω₄ M = Ω₄}`.
- `Sp(2) = Sp(4, ℂ) ∩ SU(4)` denotes the compact symplectic group (`Sp2Subgroup`), realized as a
  `Subgroup` of `Matrix.specialUnitaryGroup (Fin 4) ℂ`.

WHAT THIS MODULE PROVES (kernel-checked, zero custom axioms; Mathlib + `DicyclicDihedralObstruction`):
1. SHARED `SU(2)` OBSTRUCTION FOR EXTRASPECIAL ORDER-32 GROUPS (`2^{1+4}_+` AND `2^{1+4}_-`):
   * `no_nonabelian_su2_of_d4_center`: ANY group `G` containing elements `r, s, z` satisfying
     `s^2 = 1`, `s * r * s⁻¹ = r⁻¹`, `r^2 = z`, and all commutators lying in `⟨z⟩` admits ZERO
     non-abelian `SU(2)` homomorphisms (`∀ ρ : G →* SU2, ρ z = 1 ∧ ∀ g h, ρ g * ρ h = ρ h * ρ g`).
   * `Extraspecial32Plus` (`2^{1+4}_+ = D₄ ∘ D₄`, order 32, 19 involutions, center `{1, zElem}`,
     squares in `{1, zElem}`) and `Extraspecial32Minus` (`2^{1+4}_- = Q₈ ∘ D₄`, order 32,
     11 involutions, center `{1, zElem}`, squares in `{1, zElem}`): BOTH have ZERO non-abelian
     (and ZERO injective) `SU(2)` homomorphisms (`extraspecial32Plus_no_nonabelian_su2`,
     `extraspecial32Minus_no_nonabelian_su2`).
   * `extraspecial32Plus_not_mulEquiv_minus`: the two groups are non-isomorphic (19 ≠ 11 involutions).
2. EXPLICIT FAITHFUL 4D MATRIX EMBEDDINGS (`SO(4)` VS. `Sp(2) ⊂ SU(4)`):
   * `rhoPlusSO4 : Extraspecial32Plus →* Matrix.specialOrthogonalGroup (Fin 4) ℝ` and
     `rhoPlusSO4_injective`: faithful real orthogonal (`det = +1`) embedding preserving `I₄`.
   * `rhoMinusSp2 : Extraspecial32Minus →* Sp2Subgroup` (where `Sp2Subgroup` is the `Subgroup` of
     `Matrix.specialUnitaryGroup (Fin 4) ℂ` preserving the canonical skew-symmetric form `Ω₄`) and
     `rhoMinusSp2_injective`: faithful symplectic unitary embedding preserving `Ω₄`.
3. SCHUR COMMUTANT (`= ℂ · I₄`) & EXACT FROBENIUS–SCHUR INDICATORS (`±1`) OF `ρ₊` / `ρ₋`:
   * `rhoPlus_centralizer_eq_scalar` & `rhoMinus_centralizer_eq_scalar`: every `M ∈ M₄(ℂ)` commuting
     with the image of `ρ₊` (resp. `ρ₋`) is a scalar matrix `c • 1`.
   * `rhoPlus_frobenius_schur_indicator`: `(1 / 32 : ℂ) * ∑ g, (rhoPlusℂ g ^ 2).trace = 1`.
   * `rhoMinus_frobenius_schur_indicator`: `(1 / 32 : ℂ) * ∑ g, (rhoMinusℂ g ^ 2).trace = -1`.
4. BILINEAR-FORM INCOMPATIBILITY, UNIVERSAL REPRESENTATION-INDEPENDENT OBSTRUCTIONS, & SHARP `SO(8)`:
   * `rhoPlus_invariant_form_eq_scalar_one` & `rhoPlus_no_nonzero_skew_invariant_form`: every
     `ρ₊`-invariant bilinear form is `c • I₄` (symmetric), so any `ρ₊`-invariant skew-symmetric
     bilinear form vanishes (`B = 0`; `ρ₊` cannot be conjugated into `Sp(4, ℂ)` or `Sp(2)`).
   * `rhoMinus_invariant_form_eq_scalar_omega` & `rhoMinus_no_nonzero_symm_invariant_form`: every
     `ρ₋`-invariant bilinear form is `c • Ω₄` (skew-symmetric), so any `ρ₋`-invariant symmetric
     bilinear form vanishes (`B = 0`; `ρ₋` cannot be conjugated into `O(4, ℂ)`, `O(4)`, `SO(4)`).
   * `extraspecial32Plus_no_nonabelian_sp4` & `extraspecial32Plus_no_nonabelian_sp2`: via
     Stone–von Neumann uniqueness on `ℂ⁴`, EVERY homomorphism `Extraspecial32Plus →* M₄(ℂ)`
     preserving `Ω₄` (and in particular EVERY homomorphism `Extraspecial32Plus →* Sp2Subgroup`)
     satisfies `σ zElem = 1`, hence has ABELIAN image and is non-injective.
   * `extraspecial32Minus_no_nonabelian_real_lt_eight` & `extraspecial32Minus_no_nonabelian_so4`:
     for EVERY `n < 8` (in particular `n = 4`), EVERY homomorphism
     `σ : Extraspecial32Minus →* Matrix (Fin n) (Fin n) ℝ` satisfies `σ zElem = 1`, hence has
     ABELIAN image and is non-injective.
   * `rhoMinusSO8 : Extraspecial32Minus →* Matrix.specialOrthogonalGroup (Fin 8) ℝ` &
     `rhoMinusSO8_injective`: explicit `8 × 8` realification of `ρ₋` showing the `n < 8` real
     dimension lower bound is sharp.

SCOPE (honest; do not round up):
- Pure algebraic and finite-dimensional matrix representation theory for the extraspecial groups
  `2^{1+4}_+` and `2^{1+4}_-` over `ℝ` and `ℂ`.
- Does NOT formalize dynamical EP experiments or empirical crossover rates from `d404`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.DicyclicDihedralObstruction

namespace Foundation.Rung0.FrobeniusSchurObstruction

open Foundation.Meta
open Foundation.Rung0.DicyclicDihedralObstruction (SU2 su2_sq_eq_one_mem_center)
open scoped Matrix

/-! ## Part 1: Shared `SU(2)` Obstruction for Any Group with a `D₄`-Type Central Commutator -/

/-- **GENERAL `D₄`-CENTER `SU(2)` ABELIANIZATION THEOREM.**
Any group `G` containing elements `r, s, z` with `s² = 1`, `s r s⁻¹ = r⁻¹`, `r² = z`, and
`[G, G] ⊆ ⟨z⟩` (i.e. `G / ⟨z⟩` abelian) admits ZERO non-abelian homomorphisms to `SU(2)`: every
`ρ : G →* SU(2)` kills `z` (`ρ z = 1`) and therefore has abelian image. -/
theorem no_nonabelian_su2_of_d4_center {G : Type*} [Group G]
    (r s z : G) (hs : s ^ 2 = 1) (hconj : s * r * s⁻¹ = r⁻¹) (hr2 : r ^ 2 = z)
    (hcomm : ∀ g h : G, g * h * g⁻¹ * h⁻¹ ∈ Subgroup.zpowers z)
    (ρ : G →* SU2) :
    ρ z = 1 ∧ ∀ g h : G, ρ g * ρ h = ρ h * ρ g := by
  have hρs_sq : ρ s ^ 2 = 1 := by
    rw [← map_pow, hs, map_one]
  have hρs_center : ρ s ∈ Subgroup.center SU2 := su2_sq_eq_one_mem_center hρs_sq
  have hρ_conj : ρ s * ρ r * (ρ s)⁻¹ = (ρ r)⁻¹ := by
    have h := congrArg ρ hconj
    simpa only [map_mul, map_inv] using h
  have hsr_comm : ρ s * ρ r = ρ r * ρ s :=
    (Subgroup.mem_center_iff.mp hρs_center (ρ r)).symm
  rw [hsr_comm, mul_inv_cancel_right] at hρ_conj
  have hρr_sq : ρ r ^ 2 = 1 := by
    rw [sq]
    calc
      ρ r * ρ r = ρ r * (ρ r)⁻¹ := by nth_rw 2 [hρ_conj]
      _ = 1 := mul_inv_cancel _
  have hρz : ρ z = 1 := by
    rw [← hr2, map_pow, hρr_sq]
  refine ⟨hρz, fun g h => ?_⟩
  obtain ⟨k, hk⟩ := hcomm g h
  have hρc : ρ (g * h * g⁻¹ * h⁻¹) = 1 := by
    rw [← hk, map_zpow, hρz, one_zpow]
  simp only [map_mul, map_inv] at hρc
  have h1 := congrArg (fun x => x * ρ h * ρ g) hρc
  simp only [one_mul, mul_assoc, inv_mul_cancel, mul_one] at h1
  exact h1

/-! ## Part 2: Order-32 Extraspecial Groups `2^{1+4}_+` (`D₄ ∘ D₄`) and `2^{1+4}_-` (`Q₈ ∘ D₄`) -/

private lemma zmod2_add_self (x : ZMod 2) : x + x = 0 := by
  fin_cases x <;> decide

private lemma zmod2_cases (u : ZMod 2) : u = 0 ∨ u = 1 := by
  fin_cases u
  · left; rfl
  · right; rfl

private lemma zmod2_one_ne_zero : (1 : ZMod 2) ≠ 0 := by decide

/-- The extraspecial 2-group `2^{1+4}_+ = D₄ ∘ D₄` of order 32, realized as the central extension
of `(ZMod 2)⁴` by `ZMod 2` with hyperbolic 2-cocycle `β₊(u, v) = a₁ b₂ + c₁ d₂`. -/
@[ext]
structure Extraspecial32Plus where
  z : ZMod 2
  a : ZMod 2
  b : ZMod 2
  c : ZMod 2
  d : ZMod 2
  deriving DecidableEq

namespace Extraspecial32Plus

private def mul (x y : Extraspecial32Plus) : Extraspecial32Plus :=
  ⟨x.z + y.z + x.a * y.b + x.c * y.d, x.a + y.a, x.b + y.b, x.c + y.c, x.d + y.d⟩

private def one : Extraspecial32Plus := ⟨0, 0, 0, 0, 0⟩

private def inv (x : Extraspecial32Plus) : Extraspecial32Plus :=
  ⟨x.z + x.a * x.b + x.c * x.d, x.a, x.b, x.c, x.d⟩

instance : Group Extraspecial32Plus where
  mul := mul
  one := one
  inv := inv
  mul_assoc x y w := by
    change mul (mul x y) w = mul x (mul y w)
    ext <;> dsimp [mul] <;> ring
  one_mul x := by
    change mul one x = x
    ext <;> dsimp [mul, one] <;> ring
  mul_one x := by
    change mul x one = x
    ext <;> dsimp [mul, one] <;> ring
  inv_mul_cancel x := by
    change mul (inv x) x = one
    ext
    · dsimp [mul, inv, one]
      calc
        x.z + x.a * x.b + x.c * x.d + x.z + x.a * x.b + x.c * x.d
            = (x.z + x.z) + (x.a * x.b + x.a * x.b) + (x.c * x.d + x.c * x.d) := by ring
        _ = 0 := by
          rw [zmod2_add_self x.z, zmod2_add_self (x.a * x.b), zmod2_add_self (x.c * x.d)]
          ring
    · exact zmod2_add_self x.a
    · exact zmod2_add_self x.b
    · exact zmod2_add_self x.c
    · exact zmod2_add_self x.d

@[simp] theorem mul_z (x y : Extraspecial32Plus) : (x * y).z = x.z + y.z + x.a * y.b + x.c * y.d := rfl
@[simp] theorem mul_a (x y : Extraspecial32Plus) : (x * y).a = x.a + y.a := rfl
@[simp] theorem mul_b (x y : Extraspecial32Plus) : (x * y).b = x.b + y.b := rfl
@[simp] theorem mul_c (x y : Extraspecial32Plus) : (x * y).c = x.c + y.c := rfl
@[simp] theorem mul_d (x y : Extraspecial32Plus) : (x * y).d = x.d + y.d := rfl

def equivTuple : Extraspecial32Plus ≃ ZMod 2 × ZMod 2 × ZMod 2 × ZMod 2 × ZMod 2 where
  toFun g := (g.z, g.a, g.b, g.c, g.d)
  invFun t := ⟨t.1, t.2.1, t.2.2.1, t.2.2.2.1, t.2.2.2.2⟩
  left_inv _ := rfl
  right_inv _ := rfl

instance : Fintype Extraspecial32Plus := Fintype.ofEquiv _ equivTuple.symm

theorem card : Fintype.card Extraspecial32Plus = 32 := by
  rw [Fintype.card_congr equivTuple]
  decide

/-- Canonical generators of `2^{1+4}_+ = D₄ ∘ D₄`. -/
def zElem : Extraspecial32Plus := ⟨1, 0, 0, 0, 0⟩
def s1 : Extraspecial32Plus := ⟨0, 1, 0, 0, 0⟩
def t1 : Extraspecial32Plus := ⟨0, 0, 1, 0, 0⟩
def s2 : Extraspecial32Plus := ⟨0, 0, 0, 1, 0⟩
def t2 : Extraspecial32Plus := ⟨0, 0, 0, 0, 1⟩
def r1 : Extraspecial32Plus := ⟨0, 1, 1, 0, 0⟩

theorem zElem_ne_one : zElem ≠ 1 := by decide
theorem zElem_sq : zElem ^ 2 = 1 := by decide
theorem s1_sq : s1 ^ 2 = 1 := by decide
theorem r1_sq : r1 ^ 2 = zElem := by decide
theorem s1_conj_r1 : s1 * r1 * s1⁻¹ = r1⁻¹ := by decide
theorem nonabelian : s1 * t1 ≠ t1 * s1 := by decide

theorem commutator_mem_zpowers (g h : Extraspecial32Plus) :
    g * h * g⁻¹ * h⁻¹ ∈ Subgroup.zpowers zElem := by
  have hval : g * h * g⁻¹ * h⁻¹ = 1 ∨ g * h * g⁻¹ * h⁻¹ = zElem := by
    revert g h
    decide
  rcases hval with h1 | h2
  · exact ⟨0, by simpa using h1.symm⟩
  · exact ⟨1, by simpa using h2.symm⟩

/-- `2^{1+4}_+` has exactly 19 non-identity involutions. -/
theorem card_involutions :
    (Finset.univ.filter (fun g : Extraspecial32Plus => g ≠ 1 ∧ g ^ 2 = 1)).card = 19 := by
  decide

/-- The center of `2^{1+4}_+` is `{1, zElem}` (extraspecial property: `Z(G) = ⟨z⟩ ≅ C₂`). -/
theorem center_eq :
    Finset.univ.filter (fun g : Extraspecial32Plus => ∀ h, g * h = h * g) = {1, zElem} := by
  decide

/-- Every element of `2^{1+4}_+` squares into `{1, zElem}` (extraspecial exponent / Frattini check). -/
theorem sq_cases (g : Extraspecial32Plus) : g ^ 2 = 1 ∨ g ^ 2 = zElem := by
  revert g
  decide

end Extraspecial32Plus

/-- The extraspecial 2-group `2^{1+4}_- = Q₈ ∘ D₄` of order 32, realized as the central extension
of `(ZMod 2)⁴` by `ZMod 2` with elliptic 2-cocycle `β₋(u, v) = a₁ a₂ + a₁ b₂ + b₁ b₂ + c₁ d₂`. -/
@[ext]
structure Extraspecial32Minus where
  z : ZMod 2
  a : ZMod 2
  b : ZMod 2
  c : ZMod 2
  d : ZMod 2
  deriving DecidableEq

namespace Extraspecial32Minus

private def mul (x y : Extraspecial32Minus) : Extraspecial32Minus :=
  ⟨x.z + y.z + x.a * y.a + x.a * y.b + x.b * y.b + x.c * y.d,
    x.a + y.a, x.b + y.b, x.c + y.c, x.d + y.d⟩

private def one : Extraspecial32Minus := ⟨0, 0, 0, 0, 0⟩

private def inv (x : Extraspecial32Minus) : Extraspecial32Minus :=
  ⟨x.z + x.a * x.a + x.a * x.b + x.b * x.b + x.c * x.d, x.a, x.b, x.c, x.d⟩

instance : Group Extraspecial32Minus where
  mul := mul
  one := one
  inv := inv
  mul_assoc x y w := by
    change mul (mul x y) w = mul x (mul y w)
    ext <;> dsimp [mul] <;> ring
  one_mul x := by
    change mul one x = x
    ext <;> dsimp [mul, one] <;> ring
  mul_one x := by
    change mul x one = x
    ext <;> dsimp [mul, one] <;> ring
  inv_mul_cancel x := by
    change mul (inv x) x = one
    ext
    · dsimp [mul, inv, one]
      calc
        x.z + x.a * x.a + x.a * x.b + x.b * x.b + x.c * x.d + x.z +
            x.a * x.a + x.a * x.b + x.b * x.b + x.c * x.d
            = (x.z + x.z) + (x.a * x.a + x.a * x.a) + (x.a * x.b + x.a * x.b) +
              (x.b * x.b + x.b * x.b) + (x.c * x.d + x.c * x.d) := by ring
        _ = 0 := by
          rw [zmod2_add_self x.z, zmod2_add_self (x.a * x.a), zmod2_add_self (x.a * x.b),
            zmod2_add_self (x.b * x.b), zmod2_add_self (x.c * x.d)]
          ring
    · exact zmod2_add_self x.a
    · exact zmod2_add_self x.b
    · exact zmod2_add_self x.c
    · exact zmod2_add_self x.d

@[simp] theorem mul_z (x y : Extraspecial32Minus) :
    (x * y).z = x.z + y.z + x.a * y.a + x.a * y.b + x.b * y.b + x.c * y.d := rfl
@[simp] theorem mul_a (x y : Extraspecial32Minus) : (x * y).a = x.a + y.a := rfl
@[simp] theorem mul_b (x y : Extraspecial32Minus) : (x * y).b = x.b + y.b := rfl
@[simp] theorem mul_c (x y : Extraspecial32Minus) : (x * y).c = x.c + y.c := rfl
@[simp] theorem mul_d (x y : Extraspecial32Minus) : (x * y).d = x.d + y.d := rfl

def equivTuple : Extraspecial32Minus ≃ ZMod 2 × ZMod 2 × ZMod 2 × ZMod 2 × ZMod 2 where
  toFun g := (g.z, g.a, g.b, g.c, g.d)
  invFun t := ⟨t.1, t.2.1, t.2.2.1, t.2.2.2.1, t.2.2.2.2⟩
  left_inv _ := rfl
  right_inv _ := rfl

instance : Fintype Extraspecial32Minus := Fintype.ofEquiv _ equivTuple.symm

theorem card : Fintype.card Extraspecial32Minus = 32 := by
  rw [Fintype.card_congr equivTuple]
  decide

/-- Canonical generators of `2^{1+4}_- = Q₈ ∘ D₄`. -/
def zElem : Extraspecial32Minus := ⟨1, 0, 0, 0, 0⟩
def qi : Extraspecial32Minus := ⟨0, 1, 0, 0, 0⟩
def qj : Extraspecial32Minus := ⟨0, 0, 1, 0, 0⟩
def qk : Extraspecial32Minus := ⟨0, 1, 1, 0, 0⟩
def s2 : Extraspecial32Minus := ⟨0, 0, 0, 1, 0⟩
def t2 : Extraspecial32Minus := ⟨0, 0, 0, 0, 1⟩
def r2 : Extraspecial32Minus := ⟨0, 0, 0, 1, 1⟩

theorem zElem_ne_one : zElem ≠ 1 := by decide
theorem zElem_sq : zElem ^ 2 = 1 := by decide
theorem qi_sq : qi ^ 2 = zElem := by decide
theorem qj_sq : qj ^ 2 = zElem := by decide
theorem qk_sq : qk ^ 2 = zElem := by decide
theorem s2_sq : s2 ^ 2 = 1 := by decide
theorem r2_sq : r2 ^ 2 = zElem := by decide
theorem s2_conj_r2 : s2 * r2 * s2⁻¹ = r2⁻¹ := by decide
theorem nonabelian : qi * qj ≠ qj * qi := by decide

theorem commutator_mem_zpowers (g h : Extraspecial32Minus) :
    g * h * g⁻¹ * h⁻¹ ∈ Subgroup.zpowers zElem := by
  have hval : g * h * g⁻¹ * h⁻¹ = 1 ∨ g * h * g⁻¹ * h⁻¹ = zElem := by
    revert g h
    decide
  rcases hval with h1 | h2
  · exact ⟨0, by simpa using h1.symm⟩
  · exact ⟨1, by simpa using h2.symm⟩

/-- `2^{1+4}_-` has exactly 11 non-identity involutions. -/
theorem card_involutions :
    (Finset.univ.filter (fun g : Extraspecial32Minus => g ≠ 1 ∧ g ^ 2 = 1)).card = 11 := by
  decide

/-- The center of `2^{1+4}_-` is `{1, zElem}` (extraspecial property: `Z(G) = ⟨z⟩ ≅ C₂`). -/
theorem center_eq :
    Finset.univ.filter (fun g : Extraspecial32Minus => ∀ h, g * h = h * g) = {1, zElem} := by
  decide

/-- Every element of `2^{1+4}_-` squares into `{1, zElem}` (extraspecial exponent / Frattini check). -/
theorem sq_cases (g : Extraspecial32Minus) : g ^ 2 = 1 ∨ g ^ 2 = zElem := by
  revert g
  decide

end Extraspecial32Minus

/-- `2^{1+4}_+` and `2^{1+4}_-` are non-isomorphic groups of order 32 (19 vs. 11 involutions). -/
theorem extraspecial32Plus_not_mulEquiv_minus :
    IsEmpty (Extraspecial32Plus ≃* Extraspecial32Minus) := by
  refine ⟨fun e => ?_⟩
  have hcard : (Finset.univ.filter (fun g : Extraspecial32Plus => g ≠ 1 ∧ g ^ 2 = 1)).card =
      (Finset.univ.filter (fun g : Extraspecial32Minus => g ≠ 1 ∧ g ^ 2 = 1)).card := by
    refine Finset.card_bij (fun g _ => e g) ?_ ?_ ?_
    · intro g hg
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hg ⊢
      refine ⟨fun h => hg.1 (e.injective (by simpa using h)), ?_⟩
      rw [← map_pow, hg.2, map_one]
    · intro g₁ _ g₂ _ h
      exact e.injective h
    · intro y hy
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hy
      refine ⟨e.symm y, ?_, e.apply_symm_apply y⟩
      simp only [Finset.mem_filter, Finset.mem_univ, true_and]
      refine ⟨fun h => hy.1 (by simpa using congrArg e h), ?_⟩
      rw [← map_pow, hy.2, map_one]
  rw [Extraspecial32Plus.card_involutions, Extraspecial32Minus.card_involutions] at hcard
  omega

/-- **NO NON-ABELIAN `SU(2)` HOMOMORPHISM FOR `2^{1+4}_+`.** -/
theorem extraspecial32Plus_no_nonabelian_su2 (ρ : Extraspecial32Plus →* SU2) :
    ρ Extraspecial32Plus.zElem = 1 ∧
    (∀ g h : Extraspecial32Plus, ρ g * ρ h = ρ h * ρ g) ∧
    ¬ Function.Injective ρ := by
  have h := no_nonabelian_su2_of_d4_center
    Extraspecial32Plus.r1 Extraspecial32Plus.s1 Extraspecial32Plus.zElem
    Extraspecial32Plus.s1_sq Extraspecial32Plus.s1_conj_r1 Extraspecial32Plus.r1_sq
    Extraspecial32Plus.commutator_mem_zpowers ρ
  refine ⟨h.1, h.2, fun hinj => ?_⟩
  exact Extraspecial32Plus.zElem_ne_one (hinj (by rw [h.1, map_one]))

/-- **NO NON-ABELIAN `SU(2)` HOMOMORPHISM FOR `2^{1+4}_-`.** -/
theorem extraspecial32Minus_no_nonabelian_su2 (ρ : Extraspecial32Minus →* SU2) :
    ρ Extraspecial32Minus.zElem = 1 ∧
    (∀ g h : Extraspecial32Minus, ρ g * ρ h = ρ h * ρ g) ∧
    ¬ Function.Injective ρ := by
  have h := no_nonabelian_su2_of_d4_center
    Extraspecial32Minus.r2 Extraspecial32Minus.s2 Extraspecial32Minus.zElem
    Extraspecial32Minus.s2_sq Extraspecial32Minus.s2_conj_r2 Extraspecial32Minus.r2_sq
    Extraspecial32Minus.commutator_mem_zpowers ρ
  refine ⟨h.1, h.2, fun hinj => ?_⟩
  exact Extraspecial32Minus.zElem_ne_one (hinj (by rw [h.1, map_one]))

/-! ## Part 3: Faithful 4D Matrix Representations (`SO(4)` for `2^{1+4}_+` vs. `Sp(2)` for `2^{1+4}_-`) -/

private def signCoeff {R : Type*} [Ring R] (u : ZMod 2) : R :=
  if u = 0 then 1 else -1

private def powZMod2 {M : Type*} [Monoid M] (A : M) (u : ZMod 2) : M :=
  if u = 0 then 1 else A

private lemma signCoeff_zero {R : Type*} [Ring R] : (signCoeff (0 : ZMod 2) : R) = 1 := by
  simp [signCoeff]

private lemma signCoeff_one {R : Type*} [Ring R] : (signCoeff (1 : ZMod 2) : R) = -1 := by
  simp [signCoeff]

private lemma powZMod2_zero {M : Type*} [Monoid M] (A : M) : powZMod2 A 0 = 1 := by
  simp [powZMod2]

private lemma powZMod2_one {M : Type*} [Monoid M] (A : M) : powZMod2 A 1 = A := by
  simp [powZMod2]

private lemma signCoeff_add {R : Type*} [Ring R] (u v : ZMod 2) :
    (signCoeff (u + v) : R) = signCoeff u * signCoeff v := by
  rcases zmod2_cases u with rfl | rfl <;> rcases zmod2_cases v with rfl | rfl
  · simp [signCoeff_zero]
  · simp [signCoeff_zero, signCoeff_one]
  · simp [signCoeff_zero, signCoeff_one]
  · rw [zmod2_add_self]; simp [signCoeff_zero, signCoeff_one]

private lemma signCoeff_comm {M : Type*} [Ring M] (u : ZMod 2) (A : M) :
    (signCoeff u : M) * A = A * (signCoeff u : M) := by
  rcases zmod2_cases u with rfl | rfl <;> simp [signCoeff_zero, signCoeff_one]

private lemma pow_commute {M : Type*} [Monoid M] {A B : M} (h : A * B = B * A)
    (u v : ZMod 2) : powZMod2 A u * powZMod2 B v = powZMod2 B v * powZMod2 A u := by
  rcases zmod2_cases u with rfl | rfl <;> rcases zmod2_cases v with rfl | rfl <;>
    simp [powZMod2_zero, powZMod2_one, h]

private lemma pow_d4_mul {M : Type*} [Ring M] (Z X : M)
    (hZ2 : Z * Z = 1) (hX2 : X * X = 1) (hZX : Z * X = -(X * Z))
    (a₁ b₁ a₂ b₂ : ZMod 2) :
    (powZMod2 X b₁ * powZMod2 Z a₁) * (powZMod2 X b₂ * powZMod2 Z a₂) =
      (signCoeff (a₁ * b₂) : M) * (powZMod2 X (b₁ + b₂) * powZMod2 Z (a₁ + a₂)) := by
  rcases zmod2_cases a₁ with rfl | rfl <;>
  rcases zmod2_cases b₁ with rfl | rfl <;>
  rcases zmod2_cases a₂ with rfl | rfl <;>
  rcases zmod2_cases b₂ with rfl | rfl <;>
    simp only [add_zero, zero_add, mul_zero, zmod2_add_self,
      powZMod2_zero, powZMod2_one, signCoeff_zero, signCoeff_one,
      mul_one, one_mul, hZ2, hX2]
  all_goals
    first
    | (rw [← mul_assoc, hX2, one_mul])
    | (rw [mul_assoc, hZ2, mul_one])
    | (rw [hZX]; simp)
    | (rw [← mul_assoc, hZX]; simp [mul_assoc, hZ2])
    | (rw [mul_assoc, hZX]; simp [← mul_assoc, hX2])
    | (calc
        (X * Z) * (X * Z) = X * (Z * X) * Z := by simp [mul_assoc]
        _ = X * (-(X * Z)) * Z := by rw [hZX]
        _ = -((X * X) * (Z * Z)) := by simp [mul_assoc]
        _ = -1 := by rw [hX2, hZ2, mul_one])

private lemma pow_q8_mul {M : Type*} [Ring M] (QI QJ : M)
    (hI2 : QI * QI = -1) (hJ2 : QJ * QJ = -1) (hIJ : QI * QJ = -(QJ * QI))
    (a₁ b₁ a₂ b₂ : ZMod 2) :
    (powZMod2 QJ b₁ * powZMod2 QI a₁) * (powZMod2 QJ b₂ * powZMod2 QI a₂) =
      (signCoeff (a₁ * a₂ + a₁ * b₂ + b₁ * b₂) : M) *
        (powZMod2 QJ (b₁ + b₂) * powZMod2 QI (a₁ + a₂)) := by
  rcases zmod2_cases a₁ with rfl | rfl <;>
  rcases zmod2_cases b₁ with rfl | rfl <;>
  rcases zmod2_cases a₂ with rfl | rfl <;>
  rcases zmod2_cases b₂ with rfl | rfl <;>
    simp only [add_zero, zero_add, mul_zero, zmod2_add_self,
      powZMod2_zero, powZMod2_one, signCoeff_zero, signCoeff_one,
      mul_one, one_mul, hI2, hJ2]
  all_goals
    first
    | (rw [← mul_assoc, hJ2])
    | (rw [mul_assoc, hJ2])
    | (rw [mul_assoc, hI2]; simp)
    | (rw [hIJ]; simp)
    | (rw [← mul_assoc, hIJ]; simp [mul_assoc, hI2])
    | (rw [mul_assoc, hIJ]; simp [← mul_assoc, hJ2])
    | (calc
        (QJ * QI) * (QJ * QI) = QJ * (QI * QJ) * QI := by simp [mul_assoc]
        _ = QJ * (-(QJ * QI)) * QI := by rw [hIJ]
        _ = -((QJ * QJ) * (QI * QI)) := by simp [mul_assoc]
        _ = -1 := by rw [hJ2, hI2]; simp)

private lemma powZMod2_mem_submonoid {M : Type*} [Monoid M] {S : Submonoid M} {A : M}
    (hA : A ∈ S) (u : ZMod 2) : powZMod2 A u ∈ S := by
  rcases zmod2_cases u with rfl | rfl
  · rw [powZMod2_zero]; exact S.one_mem
  · rw [powZMod2_one]; exact hA

/-! ### 3A. Explicit Faithful Real `SO(4)` Representation of `2^{1+4}_+` -/

/-- Real `4 × 4` generator matrices for `2^{1+4}_+ = D₄ ∘ D₄` inside `SO(4)`. -/
def Z1R : Matrix (Fin 4) (Fin 4) ℝ :=
  !![1, 0, 0, 0;
     0, 1, 0, 0;
     0, 0, -1, 0;
     0, 0, 0, -1]

def X1R : Matrix (Fin 4) (Fin 4) ℝ :=
  !![0, 0, 1, 0;
     0, 0, 0, 1;
     1, 0, 0, 0;
     0, 1, 0, 0]

def Z2R : Matrix (Fin 4) (Fin 4) ℝ :=
  !![1, 0, 0, 0;
     0, -1, 0, 0;
     0, 0, 1, 0;
     0, 0, 0, -1]

def X2R : Matrix (Fin 4) (Fin 4) ℝ :=
  !![0, 1, 0, 0;
     1, 0, 0, 0;
     0, 0, 0, 1;
     0, 0, 1, 0]

private lemma Z1R_sq : Z1R * Z1R = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Z1R, Matrix.mul_apply, Fin.sum_univ_four]
private lemma X1R_sq : X1R * X1R = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [X1R, Matrix.mul_apply, Fin.sum_univ_four]
private lemma Z2R_sq : Z2R * Z2R = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Z2R, Matrix.mul_apply, Fin.sum_univ_four]
private lemma X2R_sq : X2R * X2R = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [X2R, Matrix.mul_apply, Fin.sum_univ_four]
private lemma Z1R_X1R : Z1R * X1R = -(X1R * Z1R) := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Z1R, X1R, Matrix.mul_apply, Fin.sum_univ_four]
private lemma Z2R_X2R : Z2R * X2R = -(X2R * Z2R) := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Z2R, X2R, Matrix.mul_apply, Fin.sum_univ_four]
private lemma Z1R_Z2R : Z1R * Z2R = Z2R * Z1R := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Z1R, Z2R, Matrix.mul_apply, Fin.sum_univ_four]
private lemma Z1R_X2R : Z1R * X2R = X2R * Z1R := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Z1R, X2R, Matrix.mul_apply, Fin.sum_univ_four]
private lemma X1R_Z2R : X1R * Z2R = Z2R * X1R := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [X1R, Z2R, Matrix.mul_apply, Fin.sum_univ_four]
private lemma X1R_X2R : X1R * X2R = X2R * X1R := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [X1R, X2R, Matrix.mul_apply, Fin.sum_univ_four]

private lemma Z1R_transpose : Z1Rᵀ = Z1R := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Z1R]
private lemma X1R_transpose : X1Rᵀ = X1R := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [X1R]
private lemma Z2R_transpose : Z2Rᵀ = Z2R := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Z2R]
private lemma X2R_transpose : X2Rᵀ = X2R := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [X2R]

private lemma Z1R_det : Z1R.det = 1 := by
  have h : Z1R = Matrix.diagonal ![1, 1, -1, -1] := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [Z1R]
  rw [h, Matrix.det_diagonal, Fin.prod_univ_four]; simp

private lemma Z2R_det : Z2R.det = 1 := by
  have h : Z2R = Matrix.diagonal ![1, -1, 1, -1] := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [Z2R]
  rw [h, Matrix.det_diagonal, Fin.prod_univ_four]; simp

private lemma X1R_det : X1R.det = 1 := by
  rw [Matrix.det_succ_row_zero]
  simp [X1R, Fin.sum_univ_four, Matrix.det_fin_three, Fin.succAbove]

private lemma X2R_det : X2R.det = 1 := by
  rw [Matrix.det_succ_row_zero]
  simp [X2R, Fin.sum_univ_four, Matrix.det_fin_three, Fin.succAbove]

private lemma neg_one_mem_SO4 :
    (-(1 : Matrix (Fin 4) (Fin 4) ℝ)) ∈ Matrix.specialOrthogonalGroup (Fin 4) ℝ := by
  rw [Matrix.mem_specialOrthogonalGroup_iff, Matrix.mem_orthogonalGroup_iff]
  refine ⟨by simp, ?_⟩
  rw [Matrix.det_neg, Fintype.card_fin, Matrix.det_one]
  norm_num

private lemma Z1R_mem_SO4 : Z1R ∈ Matrix.specialOrthogonalGroup (Fin 4) ℝ := by
  rw [Matrix.mem_specialOrthogonalGroup_iff, Matrix.mem_orthogonalGroup_iff, Z1R_transpose]
  exact ⟨Z1R_sq, Z1R_det⟩

private lemma X1R_mem_SO4 : X1R ∈ Matrix.specialOrthogonalGroup (Fin 4) ℝ := by
  rw [Matrix.mem_specialOrthogonalGroup_iff, Matrix.mem_orthogonalGroup_iff, X1R_transpose]
  exact ⟨X1R_sq, X1R_det⟩

private lemma Z2R_mem_SO4 : Z2R ∈ Matrix.specialOrthogonalGroup (Fin 4) ℝ := by
  rw [Matrix.mem_specialOrthogonalGroup_iff, Matrix.mem_orthogonalGroup_iff, Z2R_transpose]
  exact ⟨Z2R_sq, Z2R_det⟩

private lemma X2R_mem_SO4 : X2R ∈ Matrix.specialOrthogonalGroup (Fin 4) ℝ := by
  rw [Matrix.mem_specialOrthogonalGroup_iff, Matrix.mem_orthogonalGroup_iff, X2R_transpose]
  exact ⟨X2R_sq, X2R_det⟩

/-- Explicit 4D real orthogonal matrix representation of `2^{1+4}_+ = D₄ ∘ D₄`. -/
def rhoPlusRealFun (g : Extraspecial32Plus) : Matrix (Fin 4) (Fin 4) ℝ :=
  (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℝ) *
    (powZMod2 X1R g.b * powZMod2 Z1R g.a) *
    (powZMod2 X2R g.d * powZMod2 Z2R g.c)

private lemma rhoPlusRealFun_mem_SO4 (g : Extraspecial32Plus) :
    rhoPlusRealFun g ∈ Matrix.specialOrthogonalGroup (Fin 4) ℝ := by
  unfold rhoPlusRealFun
  have hsign : (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℝ) ∈
      Matrix.specialOrthogonalGroup (Fin 4) ℝ := by
    rcases zmod2_cases g.z with h0 | h1
    · rw [h0, signCoeff_zero]; exact Submonoid.one_mem _
    · rw [h1, signCoeff_one]; exact neg_one_mem_SO4
  exact Submonoid.mul_mem _
    (Submonoid.mul_mem _ hsign
      (Submonoid.mul_mem _ (powZMod2_mem_submonoid X1R_mem_SO4 g.b)
        (powZMod2_mem_submonoid Z1R_mem_SO4 g.a)))
    (Submonoid.mul_mem _ (powZMod2_mem_submonoid X2R_mem_SO4 g.d)
      (powZMod2_mem_submonoid Z2R_mem_SO4 g.c))

private lemma rhoPlusRealFun_mul (g h : Extraspecial32Plus) :
    rhoPlusRealFun (g * h) = rhoPlusRealFun g * rhoPlusRealFun h := by
  unfold rhoPlusRealFun
  have hcomm_factors :
      (powZMod2 X2R g.d * powZMod2 Z2R g.c) * (powZMod2 X1R h.b * powZMod2 Z1R h.a) =
      (powZMod2 X1R h.b * powZMod2 Z1R h.a) * (powZMod2 X2R g.d * powZMod2 Z2R g.c) := by
    calc
      (powZMod2 X2R g.d * powZMod2 Z2R g.c) * (powZMod2 X1R h.b * powZMod2 Z1R h.a)
          = powZMod2 X2R g.d * (powZMod2 Z2R g.c * powZMod2 X1R h.b) * powZMod2 Z1R h.a := by
            simp [mul_assoc]
      _ = powZMod2 X2R g.d * (powZMod2 X1R h.b * powZMod2 Z2R g.c) * powZMod2 Z1R h.a := by
            rw [pow_commute X1R_Z2R.symm]
      _ = (powZMod2 X2R g.d * powZMod2 X1R h.b) * (powZMod2 Z2R g.c * powZMod2 Z1R h.a) := by
            simp [mul_assoc]
      _ = (powZMod2 X1R h.b * powZMod2 X2R g.d) * (powZMod2 Z1R h.a * powZMod2 Z2R g.c) := by
            rw [pow_commute X1R_X2R.symm, pow_commute Z1R_Z2R.symm]
      _ = powZMod2 X1R h.b * (powZMod2 X2R g.d * powZMod2 Z1R h.a) * powZMod2 Z2R g.c := by
            simp [mul_assoc]
      _ = powZMod2 X1R h.b * (powZMod2 Z1R h.a * powZMod2 X2R g.d) * powZMod2 Z2R g.c := by
            rw [pow_commute Z1R_X2R.symm]
      _ = (powZMod2 X1R h.b * powZMod2 Z1R h.a) * (powZMod2 X2R g.d * powZMod2 Z2R g.c) := by
            simp [mul_assoc]
  have hd1 := pow_d4_mul Z1R X1R Z1R_sq X1R_sq Z1R_X1R g.a g.b h.a h.b
  have hd2 := pow_d4_mul Z2R X2R Z2R_sq X2R_sq Z2R_X2R g.c g.d h.c h.d
  simp only [Extraspecial32Plus.mul_z, Extraspecial32Plus.mul_a, Extraspecial32Plus.mul_b,
    Extraspecial32Plus.mul_c, Extraspecial32Plus.mul_d]
  rw [signCoeff_add, signCoeff_add, signCoeff_add]
  have hsc_cd :
      (signCoeff (g.c * h.d) : Matrix (Fin 4) (Fin 4) ℝ) *
        (powZMod2 X1R (g.b + h.b) * powZMod2 Z1R (g.a + h.a)) =
      (powZMod2 X1R (g.b + h.b) * powZMod2 Z1R (g.a + h.a)) *
        (signCoeff (g.c * h.d) : Matrix (Fin 4) (Fin 4) ℝ) := signCoeff_comm _ _
  have hsc_hz :
      (powZMod2 X1R g.b * powZMod2 Z1R g.a) * (powZMod2 X2R g.d * powZMod2 Z2R g.c) *
        (signCoeff h.z : Matrix (Fin 4) (Fin 4) ℝ) =
      (signCoeff h.z : Matrix (Fin 4) (Fin 4) ℝ) *
        ((powZMod2 X1R g.b * powZMod2 Z1R g.a) * (powZMod2 X2R g.d * powZMod2 Z2R g.c)) :=
    (signCoeff_comm h.z _).symm
  calc
    (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℝ) * signCoeff h.z * signCoeff (g.a * h.b) *
        signCoeff (g.c * h.d) *
        (powZMod2 X1R (g.b + h.b) * powZMod2 Z1R (g.a + h.a)) *
        (powZMod2 X2R (g.d + h.d) * powZMod2 Z2R (g.c + h.c))
        = (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℝ) * signCoeff h.z * signCoeff (g.a * h.b) *
          ((signCoeff (g.c * h.d) : Matrix (Fin 4) (Fin 4) ℝ) *
            (powZMod2 X1R (g.b + h.b) * powZMod2 Z1R (g.a + h.a))) *
          (powZMod2 X2R (g.d + h.d) * powZMod2 Z2R (g.c + h.c)) := by simp [mul_assoc]
    _ = (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℝ) * signCoeff h.z *
          (signCoeff (g.a * h.b) * (powZMod2 X1R (g.b + h.b) * powZMod2 Z1R (g.a + h.a))) *
          (signCoeff (g.c * h.d) * (powZMod2 X2R (g.d + h.d) * powZMod2 Z2R (g.c + h.c))) := by
          rw [hsc_cd]; simp [mul_assoc]
    _ = (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℝ) * signCoeff h.z *
          ((powZMod2 X1R g.b * powZMod2 Z1R g.a) * (powZMod2 X1R h.b * powZMod2 Z1R h.a)) *
          ((powZMod2 X2R g.d * powZMod2 Z2R g.c) * (powZMod2 X2R h.d * powZMod2 Z2R h.c)) := by
          rw [← hd1, ← hd2]
    _ = (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℝ) * signCoeff h.z *
          (powZMod2 X1R g.b * powZMod2 Z1R g.a) *
          ((powZMod2 X1R h.b * powZMod2 Z1R h.a) * (powZMod2 X2R g.d * powZMod2 Z2R g.c)) *
          (powZMod2 X2R h.d * powZMod2 Z2R h.c) := by simp [mul_assoc]
    _ = (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℝ) * signCoeff h.z *
          (powZMod2 X1R g.b * powZMod2 Z1R g.a) *
          ((powZMod2 X2R g.d * powZMod2 Z2R g.c) * (powZMod2 X1R h.b * powZMod2 Z1R h.a)) *
          (powZMod2 X2R h.d * powZMod2 Z2R h.c) := by rw [← hcomm_factors]
    _ = (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℝ) *
          ((signCoeff h.z : Matrix (Fin 4) (Fin 4) ℝ) *
            ((powZMod2 X1R g.b * powZMod2 Z1R g.a) * (powZMod2 X2R g.d * powZMod2 Z2R g.c))) *
          (powZMod2 X1R h.b * powZMod2 Z1R h.a) *
          (powZMod2 X2R h.d * powZMod2 Z2R h.c) := by simp [mul_assoc]
    _ = _ := by rw [← hsc_hz]; simp [mul_assoc]

/-- **EXPLICIT FAITHFUL `SO(4)` EMBEDDING OF `2^{1+4}_+ = D₄ ∘ D₄`.** -/
def rhoPlusSO4 : Extraspecial32Plus →* Matrix.specialOrthogonalGroup (Fin 4) ℝ where
  toFun g := ⟨rhoPlusRealFun g, rhoPlusRealFun_mem_SO4 g⟩
  map_one' := by
    apply Subtype.ext
    change rhoPlusRealFun ⟨0, 0, 0, 0, 0⟩ = 1
    simp [rhoPlusRealFun, signCoeff_zero, powZMod2_zero]
  map_mul' g h := Subtype.ext (rhoPlusRealFun_mul g h)

private lemma Z1R_mulVec (v0 v1 v2 v3 : ℝ) : Z1R *ᵥ ![v0, v1, v2, v3] = ![v0, v1, -v2, -v3] := by
  ext i; fin_cases i <;> simp [Z1R, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
private lemma X1R_mulVec (v0 v1 v2 v3 : ℝ) : X1R *ᵥ ![v0, v1, v2, v3] = ![v2, v3, v0, v1] := by
  ext i; fin_cases i <;> simp [X1R, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
private lemma Z2R_mulVec (v0 v1 v2 v3 : ℝ) : Z2R *ᵥ ![v0, v1, v2, v3] = ![v0, -v1, v2, -v3] := by
  ext i; fin_cases i <;> simp [Z2R, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
private lemma X2R_mulVec (v0 v1 v2 v3 : ℝ) : X2R *ᵥ ![v0, v1, v2, v3] = ![v1, v0, v3, v2] := by
  ext i; fin_cases i <;> simp [X2R, Matrix.mulVec, dotProduct, Fin.sum_univ_four]

theorem rhoPlusSO4_injective : Function.Injective rhoPlusSO4 := by
  rw [injective_iff_map_eq_one]
  intro g hg
  have hM : rhoPlusRealFun g = 1 := congrArg Subtype.val hg
  have hv0 : rhoPlusRealFun g *ᵥ ![1, 0, 0, 0] = ![1, 0, 0, 0] := by rw [hM, Matrix.one_mulVec]
  rcases g with ⟨z, a, b, c, d⟩
  have hbdz : b = 0 ∧ d = 0 ∧ z = 0 := by
    unfold rhoPlusRealFun at hv0
    rcases zmod2_cases z with rfl | rfl <;>
    rcases zmod2_cases a with rfl | rfl <;>
    rcases zmod2_cases b with rfl | rfl <;>
    rcases zmod2_cases c with rfl | rfl <;>
    rcases zmod2_cases d with rfl | rfl
    all_goals
      first
      | exact ⟨rfl, rfl, rfl⟩
      | (dsimp only at hv0
         simp only [signCoeff_zero, signCoeff_one, powZMod2_zero, powZMod2_one,
          Matrix.mul_one, Matrix.one_mul, ← Matrix.mulVec_mulVec,
          Matrix.one_mulVec, Matrix.neg_mulVec, Z1R_mulVec, X1R_mulVec, Z2R_mulVec, X2R_mulVec,
          neg_zero] at hv0
         have h0 := congrFun hv0 0
         norm_num at h0)
  rcases hbdz with ⟨rfl, rfl, rfl⟩
  have hv1 : rhoPlusRealFun ⟨0, a, 0, c, 0⟩ *ᵥ ![0, 1, 0, 0] = ![0, 1, 0, 0] := by
    rw [hM, Matrix.one_mulVec]
  have hv2 : rhoPlusRealFun ⟨0, a, 0, c, 0⟩ *ᵥ ![0, 0, 1, 0] = ![0, 0, 1, 0] := by
    rw [hM, Matrix.one_mulVec]
  unfold rhoPlusRealFun at hv1 hv2
  dsimp only at hv1 hv2
  rcases zmod2_cases a with rfl | rfl <;> rcases zmod2_cases c with rfl | rfl
  · rfl
  · simp only [signCoeff_zero, powZMod2_zero, powZMod2_one, Matrix.one_mul, Matrix.mul_one,
      Z2R_mulVec] at hv1
    have h1 := congrFun hv1 1; norm_num at h1
  · simp only [signCoeff_zero, powZMod2_zero, powZMod2_one, Matrix.one_mul, Matrix.mul_one,
      Z1R_mulVec] at hv2
    have h2 := congrFun hv2 2; simp at h2; norm_num at h2
  · simp only [signCoeff_zero, powZMod2_zero, powZMod2_one, Matrix.one_mul, ← Matrix.mulVec_mulVec,
      Z1R_mulVec, Z2R_mulVec] at hv1
    have h1 := congrFun hv1 1; norm_num at h1

/-- Complexification of `rhoPlusSO4`: `ρ₊ : 2^{1+4}_+ →* M₄(ℂ)` preserving the symmetric form `I₄`. -/
def rhoPlusℂ : Extraspecial32Plus →* Matrix (Fin 4) (Fin 4) ℂ where
  toFun g := (rhoPlusSO4 g).1.map Complex.ofReal
  map_one' := by
    rw [map_one]
    ext i j; fin_cases i <;> fin_cases j <;> simp
  map_mul' g h := by
    rw [map_mul]
    exact (Complex.ofRealHom.mapMatrix.map_mul (rhoPlusSO4 g).1 (rhoPlusSO4 h).1)

theorem rhoPlusℂ_injective : Function.Injective rhoPlusℂ := by
  intro g h hEq
  apply rhoPlusSO4_injective
  apply Subtype.ext
  ext i j
  have hij := congrFun (congrFun hEq i) j
  exact Complex.ofReal_injective hij

theorem rhoPlusℂ_preserves_one (g : Extraspecial32Plus) :
    (rhoPlusℂ g)ᵀ * 1 * rhoPlusℂ g = 1 := by
  have horth : (rhoPlusSO4 g).1ᵀ * (rhoPlusSO4 g).1 = 1 := by
    have hmem := (Matrix.mem_specialOrthogonalGroup_iff.mp (rhoPlusSO4 g).2).1
    have h1 := Matrix.mem_unitaryGroup_iff'.mp hmem
    simpa [Matrix.star_eq_conjTranspose] using h1
  rw [Matrix.mul_one]
  have hmap := congrArg (Complex.ofRealHom.mapMatrix) horth
  rw [map_mul, map_one] at hmap
  exact hmap

/-! ### 3B. Explicit Faithful Symplectic `Sp(2) ⊂ SU(4)` Representation of `2^{1+4}_-` -/

noncomputable section Sp2Rep

/-- Canonical `4 × 4` skew-symmetric symplectic form `Ω₄ = J₂ ⊗ I₂`. -/
def Ω₄ : Matrix (Fin 4) (Fin 4) ℂ :=
  !![0, 0, 1, 0;
     0, 0, 0, 1;
     -1, 0, 0, 0;
     0, -1, 0, 0]

theorem Ω₄_transpose : Ω₄ᵀ = -Ω₄ := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Ω₄]

theorem Ω₄_sq : Ω₄ * Ω₄ = -1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Ω₄, Matrix.mul_apply, Fin.sum_univ_four]

theorem Ω₄_ne_zero : Ω₄ ≠ 0 := by
  intro h
  have h02 := congrFun (congrFun h 0) 2
  simp [Ω₄] at h02

/-- Compact symplectic group `Sp(2) = {M ∈ SU(4) | Mᵀ Ω₄ M = Ω₄}` as a `Submonoid` of `M₄(ℂ)`. -/
def Sp2Submonoid : Submonoid (Matrix (Fin 4) (Fin 4) ℂ) where
  carrier := {M | M ∈ Matrix.specialUnitaryGroup (Fin 4) ℂ ∧ Mᵀ * Ω₄ * M = Ω₄}
  mul_mem' {A B} hA hB := by
    refine ⟨Submonoid.mul_mem _ hA.1 hB.1, ?_⟩
    rw [Matrix.transpose_mul]
    calc
      Bᵀ * Aᵀ * Ω₄ * (A * B) = Bᵀ * (Aᵀ * Ω₄ * A) * B := by simp [Matrix.mul_assoc]
      _ = Bᵀ * Ω₄ * B := by rw [hA.2]
      _ = Ω₄ := hB.2
  one_mem' := ⟨Submonoid.one_mem _, by simp⟩

/-- Compact symplectic group `Sp(2) = {U ∈ SU(4) | Uᵀ Ω₄ U = Ω₄}` as a genuine `Subgroup` of
`Matrix.specialUnitaryGroup (Fin 4) ℂ`. -/
def Sp2Subgroup : Subgroup (Matrix.specialUnitaryGroup (Fin 4) ℂ) where
  carrier := {U | U.1ᵀ * Ω₄ * U.1 = Ω₄}
  mul_mem' {A B} hA hB := by
    show (A.1 * B.1)ᵀ * Ω₄ * (A.1 * B.1) = Ω₄
    rw [Matrix.transpose_mul]
    calc
      B.1ᵀ * A.1ᵀ * Ω₄ * (A.1 * B.1) = B.1ᵀ * (A.1ᵀ * Ω₄ * A.1) * B.1 := by simp [Matrix.mul_assoc]
      _ = B.1ᵀ * Ω₄ * B.1 := by rw [hA]
      _ = Ω₄ := hB
  one_mem' := by
    show (1 : Matrix (Fin 4) (Fin 4) ℂ)ᵀ * Ω₄ * 1 = Ω₄
    simp
  inv_mem' {A} hA := by
    show (A⁻¹.1)ᵀ * Ω₄ * A⁻¹.1 = Ω₄
    have hmul : A.1 * A⁻¹.1 = 1 := congrArg Subtype.val (mul_inv_cancel A)
    have hmulT : (A⁻¹.1)ᵀ * A.1ᵀ = 1 := by
      rw [← Matrix.transpose_mul, hmul, Matrix.transpose_one]
    calc
      (A⁻¹.1)ᵀ * Ω₄ * A⁻¹.1 = (A⁻¹.1)ᵀ * (A.1ᵀ * Ω₄ * A.1) * A⁻¹.1 := by rw [hA]
      _ = ((A⁻¹.1)ᵀ * A.1ᵀ) * Ω₄ * (A.1 * A⁻¹.1) := by simp [Matrix.mul_assoc]
      _ = 1 * Ω₄ * 1 := by rw [hmulT, hmul]
      _ = Ω₄ := by simp

/-- Complex `4 × 4` generator matrices for `2^{1+4}_- = Q₈ ∘ D₄` inside `Sp(2) ⊂ SU(4)`. -/
def QIC : Matrix (Fin 4) (Fin 4) ℂ :=
  !![Complex.I, 0, 0, 0;
     0, Complex.I, 0, 0;
     0, 0, -Complex.I, 0;
     0, 0, 0, -Complex.I]

def QJC : Matrix (Fin 4) (Fin 4) ℂ := Ω₄

def Z2C : Matrix (Fin 4) (Fin 4) ℂ :=
  !![1, 0, 0, 0;
     0, -1, 0, 0;
     0, 0, 1, 0;
     0, 0, 0, -1]

def X2C : Matrix (Fin 4) (Fin 4) ℂ :=
  !![0, 1, 0, 0;
     1, 0, 0, 0;
     0, 0, 0, 1;
     0, 0, 1, 0]

private lemma QIC_sq : QIC * QIC = -1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [QIC, Matrix.mul_apply, Fin.sum_univ_four]
private lemma QJC_sq : QJC * QJC = -1 := Ω₄_sq
private lemma Z2C_sq : Z2C * Z2C = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Z2C, Matrix.mul_apply, Fin.sum_univ_four]
private lemma X2C_sq : X2C * X2C = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [X2C, Matrix.mul_apply, Fin.sum_univ_four]
private lemma QIC_QJC : QIC * QJC = -(QJC * QIC) := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [QIC, QJC, Ω₄, Matrix.mul_apply, Fin.sum_univ_four]
private lemma Z2C_X2C : Z2C * X2C = -(X2C * Z2C) := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Z2C, X2C, Matrix.mul_apply, Fin.sum_univ_four]
private lemma QIC_Z2C : QIC * Z2C = Z2C * QIC := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [QIC, Z2C, Matrix.mul_apply, Fin.sum_univ_four]
private lemma QIC_X2C : QIC * X2C = X2C * QIC := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [QIC, X2C, Matrix.mul_apply, Fin.sum_univ_four]
private lemma QJC_Z2C : QJC * Z2C = Z2C * QJC := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [QJC, Ω₄, Z2C, Matrix.mul_apply, Fin.sum_univ_four]
private lemma QJC_X2C : QJC * X2C = X2C * QJC := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [QJC, Ω₄, X2C, Matrix.mul_apply, Fin.sum_univ_four]

private lemma neg_one_mem_Sp2 : (-(1 : Matrix (Fin 4) (Fin 4) ℂ)) ∈ Sp2Submonoid := by
  refine ⟨?_, by simp⟩
  rw [Matrix.mem_specialUnitaryGroup_iff]
  refine ⟨by rw [Matrix.mem_unitaryGroup_iff']; simp, ?_⟩
  rw [Matrix.det_neg, Fintype.card_fin, Matrix.det_one]
  norm_num

private lemma QIC_mem_Sp2 : QIC ∈ Sp2Submonoid := by
  refine ⟨?_, ?_⟩
  · rw [Matrix.mem_specialUnitaryGroup_iff]
    refine ⟨?_, ?_⟩
    · rw [Matrix.mem_unitaryGroup_iff']
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [QIC, Matrix.star_apply, Matrix.mul_apply, Fin.sum_univ_four]
    · have h : QIC = Matrix.diagonal ![Complex.I, Complex.I, -Complex.I, -Complex.I] := by
        ext i j; fin_cases i <;> fin_cases j <;> simp [QIC]
      rw [h, Matrix.det_diagonal, Fin.prod_univ_four]
      simp [Complex.I_mul_I]
  · ext i j; fin_cases i <;> fin_cases j <;>
      simp [QIC, Ω₄, Matrix.mul_apply, Fin.sum_univ_four]

private lemma QJC_mem_Sp2 : QJC ∈ Sp2Submonoid := by
  refine ⟨?_, ?_⟩
  · rw [Matrix.mem_specialUnitaryGroup_iff]
    refine ⟨?_, ?_⟩
    · rw [Matrix.mem_unitaryGroup_iff']
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [QJC, Ω₄, Matrix.star_apply, Matrix.mul_apply, Fin.sum_univ_four]
    · rw [Matrix.det_succ_row_zero]
      simp [QJC, Ω₄, Fin.sum_univ_four, Matrix.det_fin_three, Fin.succAbove]
  · ext i j; fin_cases i <;> fin_cases j <;>
      simp [QJC, Ω₄, Matrix.mul_apply, Fin.sum_univ_four]

private lemma Z2C_mem_Sp2 : Z2C ∈ Sp2Submonoid := by
  refine ⟨?_, ?_⟩
  · rw [Matrix.mem_specialUnitaryGroup_iff]
    refine ⟨?_, ?_⟩
    · rw [Matrix.mem_unitaryGroup_iff']
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [Z2C, Matrix.star_apply, Matrix.mul_apply, Fin.sum_univ_four]
    · have h : Z2C = Matrix.diagonal ![1, -1, 1, -1] := by
        ext i j; fin_cases i <;> fin_cases j <;> simp [Z2C]
      rw [h, Matrix.det_diagonal, Fin.prod_univ_four]; simp
  · ext i j; fin_cases i <;> fin_cases j <;>
      simp [Z2C, Ω₄, Matrix.mul_apply, Fin.sum_univ_four]

private lemma X2C_mem_Sp2 : X2C ∈ Sp2Submonoid := by
  refine ⟨?_, ?_⟩
  · rw [Matrix.mem_specialUnitaryGroup_iff]
    refine ⟨?_, ?_⟩
    · rw [Matrix.mem_unitaryGroup_iff']
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [X2C, Matrix.star_apply, Matrix.mul_apply, Fin.sum_univ_four]
    · rw [Matrix.det_succ_row_zero]
      simp [X2C, Fin.sum_univ_four, Matrix.det_fin_three, Fin.succAbove]
  · ext i j; fin_cases i <;> fin_cases j <;>
      simp [X2C, Ω₄, Matrix.mul_apply, Fin.sum_univ_four]

/-- Explicit 4D complex symplectic matrix representation of `2^{1+4}_- = Q₈ ∘ D₄`. -/
def rhoMinusFun (g : Extraspecial32Minus) : Matrix (Fin 4) (Fin 4) ℂ :=
  (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℂ) *
    (powZMod2 QJC g.b * powZMod2 QIC g.a) *
    (powZMod2 X2C g.d * powZMod2 Z2C g.c)

theorem rhoMinusFun_mem_Sp2 (g : Extraspecial32Minus) : rhoMinusFun g ∈ Sp2Submonoid := by
  unfold rhoMinusFun
  have hsign : (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℂ) ∈ Sp2Submonoid := by
    rcases zmod2_cases g.z with h0 | h1
    · rw [h0, signCoeff_zero]; exact Submonoid.one_mem _
    · rw [h1, signCoeff_one]; exact neg_one_mem_Sp2
  exact Submonoid.mul_mem _
    (Submonoid.mul_mem _ hsign
      (Submonoid.mul_mem _ (powZMod2_mem_submonoid QJC_mem_Sp2 g.b)
        (powZMod2_mem_submonoid QIC_mem_Sp2 g.a)))
    (Submonoid.mul_mem _ (powZMod2_mem_submonoid X2C_mem_Sp2 g.d)
      (powZMod2_mem_submonoid Z2C_mem_Sp2 g.c))

private lemma rhoMinusFun_mul (g h : Extraspecial32Minus) :
    rhoMinusFun (g * h) = rhoMinusFun g * rhoMinusFun h := by
  unfold rhoMinusFun
  have hcomm_factors :
      (powZMod2 X2C g.d * powZMod2 Z2C g.c) * (powZMod2 QJC h.b * powZMod2 QIC h.a) =
      (powZMod2 QJC h.b * powZMod2 QIC h.a) * (powZMod2 X2C g.d * powZMod2 Z2C g.c) := by
    calc
      (powZMod2 X2C g.d * powZMod2 Z2C g.c) * (powZMod2 QJC h.b * powZMod2 QIC h.a)
          = powZMod2 X2C g.d * (powZMod2 Z2C g.c * powZMod2 QJC h.b) * powZMod2 QIC h.a := by
            simp [mul_assoc]
      _ = powZMod2 X2C g.d * (powZMod2 QJC h.b * powZMod2 Z2C g.c) * powZMod2 QIC h.a := by
            rw [pow_commute QJC_Z2C.symm]
      _ = (powZMod2 X2C g.d * powZMod2 QJC h.b) * (powZMod2 Z2C g.c * powZMod2 QIC h.a) := by
            simp [mul_assoc]
      _ = (powZMod2 QJC h.b * powZMod2 X2C g.d) * (powZMod2 QIC h.a * powZMod2 Z2C g.c) := by
            rw [pow_commute QJC_X2C.symm, pow_commute QIC_Z2C.symm]
      _ = powZMod2 QJC h.b * (powZMod2 X2C g.d * powZMod2 QIC h.a) * powZMod2 Z2C g.c := by
            simp [mul_assoc]
      _ = powZMod2 QJC h.b * (powZMod2 QIC h.a * powZMod2 X2C g.d) * powZMod2 Z2C g.c := by
            rw [pow_commute QIC_X2C.symm]
      _ = (powZMod2 QJC h.b * powZMod2 QIC h.a) * (powZMod2 X2C g.d * powZMod2 Z2C g.c) := by
            simp [mul_assoc]
  have hq := pow_q8_mul QIC QJC QIC_sq QJC_sq QIC_QJC g.a g.b h.a h.b
  have hd := pow_d4_mul Z2C X2C Z2C_sq X2C_sq Z2C_X2C g.c g.d h.c h.d
  simp only [Extraspecial32Minus.mul_z, Extraspecial32Minus.mul_a, Extraspecial32Minus.mul_b,
    Extraspecial32Minus.mul_c, Extraspecial32Minus.mul_d]
  have hsum : g.z + h.z + g.a * h.a + g.a * h.b + g.b * h.b + g.c * h.d =
      g.z + h.z + (g.a * h.a + g.a * h.b + g.b * h.b) + g.c * h.d := by ring
  rw [hsum, signCoeff_add, signCoeff_add, signCoeff_add]
  have hsc_cd :
      (signCoeff (g.c * h.d) : Matrix (Fin 4) (Fin 4) ℂ) *
        (powZMod2 QJC (g.b + h.b) * powZMod2 QIC (g.a + h.a)) =
      (powZMod2 QJC (g.b + h.b) * powZMod2 QIC (g.a + h.a)) *
        (signCoeff (g.c * h.d) : Matrix (Fin 4) (Fin 4) ℂ) := signCoeff_comm _ _
  have hsc_hz :
      (powZMod2 QJC g.b * powZMod2 QIC g.a) * (powZMod2 X2C g.d * powZMod2 Z2C g.c) *
        (signCoeff h.z : Matrix (Fin 4) (Fin 4) ℂ) =
      (signCoeff h.z : Matrix (Fin 4) (Fin 4) ℂ) *
        ((powZMod2 QJC g.b * powZMod2 QIC g.a) * (powZMod2 X2C g.d * powZMod2 Z2C g.c)) :=
    (signCoeff_comm h.z _).symm
  calc
    (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℂ) * signCoeff h.z *
        signCoeff (g.a * h.a + g.a * h.b + g.b * h.b) * signCoeff (g.c * h.d) *
        (powZMod2 QJC (g.b + h.b) * powZMod2 QIC (g.a + h.a)) *
        (powZMod2 X2C (g.d + h.d) * powZMod2 Z2C (g.c + h.c))
        = (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℂ) * signCoeff h.z *
          signCoeff (g.a * h.a + g.a * h.b + g.b * h.b) *
          ((signCoeff (g.c * h.d) : Matrix (Fin 4) (Fin 4) ℂ) *
            (powZMod2 QJC (g.b + h.b) * powZMod2 QIC (g.a + h.a))) *
          (powZMod2 X2C (g.d + h.d) * powZMod2 Z2C (g.c + h.c)) := by simp [mul_assoc]
    _ = (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℂ) * signCoeff h.z *
          (signCoeff (g.a * h.a + g.a * h.b + g.b * h.b) *
            (powZMod2 QJC (g.b + h.b) * powZMod2 QIC (g.a + h.a))) *
          (signCoeff (g.c * h.d) * (powZMod2 X2C (g.d + h.d) * powZMod2 Z2C (g.c + h.c))) := by
          rw [hsc_cd]; simp [mul_assoc]
    _ = (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℂ) * signCoeff h.z *
          ((powZMod2 QJC g.b * powZMod2 QIC g.a) * (powZMod2 QJC h.b * powZMod2 QIC h.a)) *
          ((powZMod2 X2C g.d * powZMod2 Z2C g.c) * (powZMod2 X2C h.d * powZMod2 Z2C h.c)) := by
          rw [← hq, ← hd]
    _ = (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℂ) * signCoeff h.z *
          (powZMod2 QJC g.b * powZMod2 QIC g.a) *
          ((powZMod2 QJC h.b * powZMod2 QIC h.a) * (powZMod2 X2C g.d * powZMod2 Z2C g.c)) *
          (powZMod2 X2C h.d * powZMod2 Z2C h.c) := by simp [mul_assoc]
    _ = (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℂ) * signCoeff h.z *
          (powZMod2 QJC g.b * powZMod2 QIC g.a) *
          ((powZMod2 X2C g.d * powZMod2 Z2C g.c) * (powZMod2 QJC h.b * powZMod2 QIC h.a)) *
          (powZMod2 X2C h.d * powZMod2 Z2C h.c) := by rw [← hcomm_factors]
    _ = (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℂ) *
          ((signCoeff h.z : Matrix (Fin 4) (Fin 4) ℂ) *
            ((powZMod2 QJC g.b * powZMod2 QIC g.a) * (powZMod2 X2C g.d * powZMod2 Z2C g.c))) *
          (powZMod2 QJC h.b * powZMod2 QIC h.a) *
          (powZMod2 X2C h.d * powZMod2 Z2C h.c) := by simp [mul_assoc]
    _ = _ := by rw [← hsc_hz]; simp [mul_assoc]

/-- **EXPLICIT FAITHFUL `Sp(2) ⊂ SU(4)` EMBEDDING OF `2^{1+4}_- = Q₈ ∘ D₄`.** -/
def rhoMinusℂ : Extraspecial32Minus →* Matrix (Fin 4) (Fin 4) ℂ where
  toFun := rhoMinusFun
  map_one' := by
    change rhoMinusFun ⟨0, 0, 0, 0, 0⟩ = 1
    simp [rhoMinusFun, signCoeff_zero, powZMod2_zero]
  map_mul' := rhoMinusFun_mul

/-- Bundled homomorphism `Extraspecial32Minus →* Sp2Subgroup` (elements of `SU(4)` preserving `Ω₄`). -/
def rhoMinusSp2 : Extraspecial32Minus →* Sp2Subgroup where
  toFun g := ⟨⟨rhoMinusℂ g, (rhoMinusFun_mem_Sp2 g).1⟩, (rhoMinusFun_mem_Sp2 g).2⟩
  map_one' := Subtype.ext (Subtype.ext (map_one rhoMinusℂ))
  map_mul' g h := Subtype.ext (Subtype.ext (map_mul rhoMinusℂ g h))

theorem rhoMinusℂ_mem_SU4 (g : Extraspecial32Minus) :
    rhoMinusℂ g ∈ Matrix.specialUnitaryGroup (Fin 4) ℂ :=
  (rhoMinusFun_mem_Sp2 g).1

theorem rhoMinusℂ_preserves_Ω₄ (g : Extraspecial32Minus) :
    (rhoMinusℂ g)ᵀ * Ω₄ * rhoMinusℂ g = Ω₄ :=
  (rhoMinusFun_mem_Sp2 g).2

private lemma QIC_mulVec (v0 v1 v2 v3 : ℂ) :
    QIC *ᵥ ![v0, v1, v2, v3] = ![Complex.I * v0, Complex.I * v1, -(Complex.I * v2), -(Complex.I * v3)] := by
  ext i; fin_cases i <;> simp [QIC, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
private lemma QJC_mulVec (v0 v1 v2 v3 : ℂ) :
    QJC *ᵥ ![v0, v1, v2, v3] = ![v2, v3, -v0, -v1] := by
  ext i; fin_cases i <;> simp [QJC, Ω₄, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
private lemma Z2C_mulVec (v0 v1 v2 v3 : ℂ) :
    Z2C *ᵥ ![v0, v1, v2, v3] = ![v0, -v1, v2, -v3] := by
  ext i; fin_cases i <;> simp [Z2C, Matrix.mulVec, dotProduct, Fin.sum_univ_four]
private lemma X2C_mulVec (v0 v1 v2 v3 : ℂ) :
    X2C *ᵥ ![v0, v1, v2, v3] = ![v1, v0, v3, v2] := by
  ext i; fin_cases i <;> simp [X2C, Matrix.mulVec, dotProduct, Fin.sum_univ_four]

theorem rhoMinusℂ_injective : Function.Injective rhoMinusℂ := by
  intro g h hEq
  have hk : rhoMinusℂ (g * h⁻¹) = 1 := by
    rw [map_mul, hEq, ← map_mul, mul_inv_cancel, map_one]
  have hone : g * h⁻¹ = 1 := by
    set u := g * h⁻¹
    have hv0 : rhoMinusFun u *ᵥ ![1, 0, 0, 0] = ![1, 0, 0, 0] := by
      change rhoMinusℂ u *ᵥ ![1, 0, 0, 0] = ![1, 0, 0, 0]
      rw [hk, Matrix.one_mulVec]
    rcases u with ⟨z, a, b, c, d⟩
    have hzab : z = 0 ∧ a = 0 ∧ b = 0 ∧ d = 0 := by
      unfold rhoMinusFun at hv0
      rcases zmod2_cases z with rfl | rfl <;>
      rcases zmod2_cases a with rfl | rfl <;>
      rcases zmod2_cases b with rfl | rfl <;>
      rcases zmod2_cases c with rfl | rfl <;>
      rcases zmod2_cases d with rfl | rfl
      all_goals
        first
        | exact ⟨rfl, rfl, rfl, rfl⟩
        | (dsimp only at hv0
           simp only [signCoeff_zero, signCoeff_one, powZMod2_zero, powZMod2_one,
            Matrix.one_mul, ← Matrix.mulVec_mulVec,
            Matrix.one_mulVec, Matrix.neg_mulVec, QIC_mulVec, QJC_mulVec, Z2C_mulVec, X2C_mulVec,
            mul_zero, mul_one, neg_zero] at hv0
           have h0 := congrFun hv0 0
           simp [Complex.ext_iff] at h0 <;> norm_num at h0)
    rcases hzab with ⟨rfl, rfl, rfl, rfl⟩
    have hv1 : rhoMinusFun ⟨0, 0, 0, c, 0⟩ *ᵥ ![0, 1, 0, 0] = ![0, 1, 0, 0] := by
      change rhoMinusℂ ⟨0, 0, 0, c, 0⟩ *ᵥ ![0, 1, 0, 0] = ![0, 1, 0, 0]
      rw [hk, Matrix.one_mulVec]
    unfold rhoMinusFun at hv1
    dsimp only at hv1
    rcases zmod2_cases c with rfl | rfl
    · rfl
    · simp only [signCoeff_zero, powZMod2_zero, powZMod2_one, Matrix.one_mul, Matrix.mul_one,
        Z2C_mulVec] at hv1
      have h1 := congrFun hv1 1
      simp [Complex.ext_iff] at h1
      norm_num at h1
  exact mul_inv_eq_one.mp hone

theorem rhoMinusSp2_injective : Function.Injective rhoMinusSp2 := fun _ _ h =>
  rhoMinusℂ_injective (congrArg (fun u => u.1.1) h)

end Sp2Rep

/-! ## Part 4: Schur Commutant (`= ℂ · I₄`) & Frobenius–Schur Indicators (`±1`) of `ρ₊` / `ρ₋` -/

private lemma rhoPlusℂ_s1 : rhoPlusℂ Extraspecial32Plus.s1 = Z1R.map Complex.ofReal := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [rhoPlusℂ, rhoPlusSO4, rhoPlusRealFun, Extraspecial32Plus.s1, signCoeff_zero,
      powZMod2_zero, powZMod2_one]

private lemma rhoPlusℂ_t1 : rhoPlusℂ Extraspecial32Plus.t1 = X1R.map Complex.ofReal := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [rhoPlusℂ, rhoPlusSO4, rhoPlusRealFun, Extraspecial32Plus.t1, signCoeff_zero,
      powZMod2_zero, powZMod2_one]

private lemma rhoPlusℂ_s2 : rhoPlusℂ Extraspecial32Plus.s2 = Z2R.map Complex.ofReal := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [rhoPlusℂ, rhoPlusSO4, rhoPlusRealFun, Extraspecial32Plus.s2, signCoeff_zero,
      powZMod2_zero, powZMod2_one]

private lemma rhoPlusℂ_t2 : rhoPlusℂ Extraspecial32Plus.t2 = X2R.map Complex.ofReal := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [rhoPlusℂ, rhoPlusSO4, rhoPlusRealFun, Extraspecial32Plus.t2, signCoeff_zero,
      powZMod2_zero, powZMod2_one]

private lemma rhoMinusℂ_qi : rhoMinusℂ Extraspecial32Minus.qi = QIC := by
  simp [rhoMinusℂ, rhoMinusFun, Extraspecial32Minus.qi, signCoeff_zero, powZMod2_zero, powZMod2_one]

private lemma rhoMinusℂ_qj : rhoMinusℂ Extraspecial32Minus.qj = QJC := by
  simp [rhoMinusℂ, rhoMinusFun, Extraspecial32Minus.qj, signCoeff_zero, powZMod2_zero, powZMod2_one]

private lemma rhoMinusℂ_s2 : rhoMinusℂ Extraspecial32Minus.s2 = Z2C := by
  simp [rhoMinusℂ, rhoMinusFun, Extraspecial32Minus.s2, signCoeff_zero, powZMod2_zero, powZMod2_one]

private lemma rhoMinusℂ_t2 : rhoMinusℂ Extraspecial32Minus.t2 = X2C := by
  simp [rhoMinusℂ, rhoMinusFun, Extraspecial32Minus.t2, signCoeff_zero, powZMod2_zero, powZMod2_one]

private lemma eq_zero_of_eq_neg {z : ℂ} (h : z = -z) : z = 0 := by
  linear_combination (1 / 2 : ℂ) * h

private lemma eq_zero_of_neg_eq {z : ℂ} (h : -z = z) : z = 0 := by
  linear_combination -(1 / 2 : ℂ) * h

/-- **SCHUR COMMUTANT = `ℂ · I₄` FOR `ρ₊`.**
Every complex `4 × 4` matrix commuting with `rhoPlusℂ (2^{1+4}_+)` is a scalar multiple of `I₄`. -/
theorem rhoPlus_centralizer_eq_scalar (M : Matrix (Fin 4) (Fin 4) ℂ)
    (hcomm : ∀ g : Extraspecial32Plus, rhoPlusℂ g * M = M * rhoPlusℂ g) :
    M = M 0 0 • (1 : Matrix (Fin 4) (Fin 4) ℂ) := by
  have hs1 := hcomm Extraspecial32Plus.s1
  have ht1 := hcomm Extraspecial32Plus.t1
  have hs2 := hcomm Extraspecial32Plus.s2
  have ht2 := hcomm Extraspecial32Plus.t2
  rw [rhoPlusℂ_s1] at hs1
  rw [rhoPlusℂ_t1] at ht1
  rw [rhoPlusℂ_s2] at hs2
  rw [rhoPlusℂ_t2] at ht2
  have heq : ∀ i j : Fin 4,
      (Z1R.map Complex.ofReal * M) i j = (M * Z1R.map Complex.ofReal) i j ∧
      (X1R.map Complex.ofReal * M) i j = (M * X1R.map Complex.ofReal) i j ∧
      (Z2R.map Complex.ofReal * M) i j = (M * Z2R.map Complex.ofReal) i j ∧
      (X2R.map Complex.ofReal * M) i j = (M * X2R.map Complex.ofReal) i j := fun i j =>
    ⟨congrFun (congrFun hs1 i) j, congrFun (congrFun ht1 i) j,
      congrFun (congrFun hs2 i) j, congrFun (congrFun ht2 i) j⟩
  have h01 : M 0 1 = 0 := eq_zero_of_eq_neg (by simpa [Z2R, Matrix.mul_apply, Fin.sum_univ_four] using (heq 0 1).2.2.1)
  have h02 : M 0 2 = 0 := eq_zero_of_eq_neg (by simpa [Z1R, Matrix.mul_apply, Fin.sum_univ_four] using (heq 0 2).1)
  have h03 : M 0 3 = 0 := eq_zero_of_eq_neg (by simpa [Z1R, Matrix.mul_apply, Fin.sum_univ_four] using (heq 0 3).1)
  have h10 : M 1 0 = 0 := eq_zero_of_neg_eq (by simpa [Z2R, Matrix.mul_apply, Fin.sum_univ_four] using (heq 1 0).2.2.1)
  have h12 : M 1 2 = 0 := eq_zero_of_eq_neg (by simpa [Z1R, Matrix.mul_apply, Fin.sum_univ_four] using (heq 1 2).1)
  have h13 : M 1 3 = 0 := eq_zero_of_eq_neg (by simpa [Z1R, Matrix.mul_apply, Fin.sum_univ_four] using (heq 1 3).1)
  have h20 : M 2 0 = 0 := eq_zero_of_neg_eq (by simpa [Z1R, Matrix.mul_apply, Fin.sum_univ_four] using (heq 2 0).1)
  have h21 : M 2 1 = 0 := eq_zero_of_neg_eq (by simpa [Z1R, Matrix.mul_apply, Fin.sum_univ_four] using (heq 2 1).1)
  have h23 : M 2 3 = 0 := eq_zero_of_eq_neg (by simpa [Z2R, Matrix.mul_apply, Fin.sum_univ_four] using (heq 2 3).2.2.1)
  have h30 : M 3 0 = 0 := eq_zero_of_neg_eq (by simpa [Z1R, Matrix.mul_apply, Fin.sum_univ_four] using (heq 3 0).1)
  have h31 : M 3 1 = 0 := eq_zero_of_neg_eq (by simpa [Z1R, Matrix.mul_apply, Fin.sum_univ_four] using (heq 3 1).1)
  have h32 : M 3 2 = 0 := eq_zero_of_neg_eq (by simpa [Z2R, Matrix.mul_apply, Fin.sum_univ_four] using (heq 3 2).2.2.1)
  have hd01 : M 1 1 = M 0 0 := by simpa [X2R, Matrix.mul_apply, Fin.sum_univ_four] using (heq 0 1).2.2.2
  have hd02 : M 2 2 = M 0 0 := by simpa [X1R, Matrix.mul_apply, Fin.sum_univ_four] using (heq 0 2).2.1
  have hd13 : M 3 3 = M 1 1 := by simpa [X1R, Matrix.mul_apply, Fin.sum_univ_four] using (heq 1 3).2.1
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [h01, h02, h03, h10, h12, h13, h20, h21, h23, h30, h31, h32, hd01, hd02, hd13]

/-- **SCHUR COMMUTANT = `ℂ · I₄` FOR `ρ₋`.**
Every complex `4 × 4` matrix commuting with `rhoMinusℂ (2^{1+4}_-)` is a scalar multiple of `I₄`. -/
theorem rhoMinus_centralizer_eq_scalar (M : Matrix (Fin 4) (Fin 4) ℂ)
    (hcomm : ∀ g : Extraspecial32Minus, rhoMinusℂ g * M = M * rhoMinusℂ g) :
    M = M 0 0 • (1 : Matrix (Fin 4) (Fin 4) ℂ) := by
  have hqi := hcomm Extraspecial32Minus.qi
  have hqj := hcomm Extraspecial32Minus.qj
  have hs2 := hcomm Extraspecial32Minus.s2
  have ht2 := hcomm Extraspecial32Minus.t2
  rw [rhoMinusℂ_qi] at hqi
  rw [rhoMinusℂ_qj] at hqj
  rw [rhoMinusℂ_s2] at hs2
  rw [rhoMinusℂ_t2] at ht2
  have heq : ∀ i j : Fin 4,
      (QIC * M) i j = (M * QIC) i j ∧
      (QJC * M) i j = (M * QJC) i j ∧
      (Z2C * M) i j = (M * Z2C) i j ∧
      (X2C * M) i j = (M * X2C) i j := fun i j =>
    ⟨congrFun (congrFun hqi i) j, congrFun (congrFun hqj i) j,
      congrFun (congrFun hs2 i) j, congrFun (congrFun ht2 i) j⟩
  have hI_cancel : ∀ z : ℂ, Complex.I * z = -(z * Complex.I) → z = 0 := by
    intro z hz
    have h2 : (2 * Complex.I) * z = 0 := by linear_combination hz
    have h2I : (2 * Complex.I : ℂ) ≠ 0 := mul_ne_zero (by norm_num) Complex.I_ne_zero
    exact (mul_eq_zero.mp h2).resolve_left h2I
  have hI_cancel' : ∀ z : ℂ, -(Complex.I * z) = z * Complex.I → z = 0 := fun z hz =>
    hI_cancel z (by linear_combination -hz)
  have h01 : M 0 1 = 0 := eq_zero_of_eq_neg (by simpa [Z2C, Matrix.mul_apply, Fin.sum_univ_four] using (heq 0 1).2.2.1)
  have h02 : M 0 2 = 0 := hI_cancel _ (by simpa [QIC, Matrix.mul_apply, Fin.sum_univ_four] using (heq 0 2).1)
  have h03 : M 0 3 = 0 := hI_cancel _ (by simpa [QIC, Matrix.mul_apply, Fin.sum_univ_four] using (heq 0 3).1)
  have h10 : M 1 0 = 0 := eq_zero_of_neg_eq (by simpa [Z2C, Matrix.mul_apply, Fin.sum_univ_four] using (heq 1 0).2.2.1)
  have h12 : M 1 2 = 0 := hI_cancel _ (by simpa [QIC, Matrix.mul_apply, Fin.sum_univ_four] using (heq 1 2).1)
  have h13 : M 1 3 = 0 := hI_cancel _ (by simpa [QIC, Matrix.mul_apply, Fin.sum_univ_four] using (heq 1 3).1)
  have h20 : M 2 0 = 0 := hI_cancel' _ (by simpa [QIC, Matrix.mul_apply, Fin.sum_univ_four] using (heq 2 0).1)
  have h21 : M 2 1 = 0 := hI_cancel' _ (by simpa [QIC, Matrix.mul_apply, Fin.sum_univ_four] using (heq 2 1).1)
  have h23 : M 2 3 = 0 := eq_zero_of_eq_neg (by simpa [Z2C, Matrix.mul_apply, Fin.sum_univ_four] using (heq 2 3).2.2.1)
  have h30 : M 3 0 = 0 := hI_cancel' _ (by simpa [QIC, Matrix.mul_apply, Fin.sum_univ_four] using (heq 3 0).1)
  have h31 : M 3 1 = 0 := hI_cancel' _ (by simpa [QIC, Matrix.mul_apply, Fin.sum_univ_four] using (heq 3 1).1)
  have h32 : M 3 2 = 0 := eq_zero_of_neg_eq (by simpa [Z2C, Matrix.mul_apply, Fin.sum_univ_four] using (heq 3 2).2.2.1)
  have hd01 : M 1 1 = M 0 0 := by simpa [X2C, Matrix.mul_apply, Fin.sum_univ_four] using (heq 0 1).2.2.2
  have hd02 : M 2 2 = M 0 0 := by simpa [QJC, Ω₄, Matrix.mul_apply, Fin.sum_univ_four] using (heq 0 2).2.1
  have hd13 : M 3 3 = M 1 1 := by simpa [QJC, Ω₄, Matrix.mul_apply, Fin.sum_univ_four] using (heq 1 3).2.1
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [h01, h02, h03, h10, h12, h13, h20, h21, h23, h30, h31, h32, hd01, hd02, hd13]

/-- Exact squared-element trace for `rhoPlusℂ`: `tr(ρ₊(g)²) = 4 · (-1)^(ab + cd)`. -/
private lemma rhoPlusℂ_sq_trace (g : Extraspecial32Plus) :
    (rhoPlusℂ g ^ 2).trace = ((if g.a * g.b + g.c * g.d = 0 then (4 : ℤ) else -4) : ℂ) := by
  rw [sq, ← map_mul]
  have hgg : g * g = ⟨g.a * g.b + g.c * g.d, 0, 0, 0, 0⟩ := by
    ext
    · simp only [Extraspecial32Plus.mul_z]
      calc
        g.z + g.z + g.a * g.b + g.c * g.d = (g.z + g.z) + g.a * g.b + g.c * g.d := by ring
        _ = g.a * g.b + g.c * g.d := by rw [zmod2_add_self, zero_add]
    · exact zmod2_add_self g.a
    · exact zmod2_add_self g.b
    · exact zmod2_add_self g.c
    · exact zmod2_add_self g.d
  rw [hgg]
  rcases zmod2_cases (g.a * g.b + g.c * g.d) with hq | hq
  · rw [hq]
    simp [rhoPlusℂ, rhoPlusSO4, rhoPlusRealFun, signCoeff_zero, powZMod2_zero, Matrix.trace]
  · rw [hq]
    simp [rhoPlusℂ, rhoPlusSO4, rhoPlusRealFun, signCoeff_one, powZMod2_zero, Matrix.trace]

/-- **FROBENIUS–SCHUR INDICATOR OF `2^{1+4}_+` IS `+1`:**
`(1 / 32) ∑_{g ∈ 2^{1+4}_+} tr(ρ₊(g)²) = +1`. -/
theorem rhoPlus_frobenius_schur_indicator :
    (1 / 32 : ℂ) * (∑ g : Extraspecial32Plus, (rhoPlusℂ g ^ 2).trace) = 1 := by
  have hsum_int :
      (∑ g : Extraspecial32Plus, (if g.a * g.b + g.c * g.d = 0 then (4 : ℤ) else -4)) = 32 := by
    decide
  have hsum : (∑ g : Extraspecial32Plus, (rhoPlusℂ g ^ 2).trace) = (32 : ℂ) := by
    calc
      (∑ g : Extraspecial32Plus, (rhoPlusℂ g ^ 2).trace)
          = ∑ g : Extraspecial32Plus, ((if g.a * g.b + g.c * g.d = 0 then (4 : ℤ) else -4) : ℂ) :=
            Finset.sum_congr rfl fun g _ => rhoPlusℂ_sq_trace g
      _ = ((∑ g : Extraspecial32Plus, (if g.a * g.b + g.c * g.d = 0 then (4 : ℤ) else -4) : ℤ) : ℂ) := by
            push_cast; rfl
      _ = (32 : ℂ) := by rw [hsum_int]; norm_num
  rw [hsum]
  norm_num

/-- Exact squared-element trace for `rhoMinusℂ`: `tr(ρ₋(g)²) = 4 · (-1)^(a² + ab + b² + cd)`. -/
private lemma rhoMinusℂ_sq_trace (g : Extraspecial32Minus) :
    (rhoMinusℂ g ^ 2).trace =
      ((if g.a * g.a + g.a * g.b + g.b * g.b + g.c * g.d = 0 then (4 : ℤ) else -4) : ℂ) := by
  rw [sq, ← map_mul]
  have hgg : g * g = ⟨g.a * g.a + g.a * g.b + g.b * g.b + g.c * g.d, 0, 0, 0, 0⟩ := by
    ext
    · simp only [Extraspecial32Minus.mul_z]
      calc
        g.z + g.z + g.a * g.a + g.a * g.b + g.b * g.b + g.c * g.d
            = (g.z + g.z) + g.a * g.a + g.a * g.b + g.b * g.b + g.c * g.d := by ring
        _ = g.a * g.a + g.a * g.b + g.b * g.b + g.c * g.d := by rw [zmod2_add_self, zero_add]
    · exact zmod2_add_self g.a
    · exact zmod2_add_self g.b
    · exact zmod2_add_self g.c
    · exact zmod2_add_self g.d
  rw [hgg]
  rcases zmod2_cases (g.a * g.a + g.a * g.b + g.b * g.b + g.c * g.d) with hq | hq
  · rw [hq]
    simp [rhoMinusℂ, rhoMinusFun, signCoeff_zero, powZMod2_zero, Matrix.trace]
  · rw [hq]
    simp [rhoMinusℂ, rhoMinusFun, signCoeff_one, powZMod2_zero, Matrix.trace]

/-- **FROBENIUS–SCHUR INDICATOR OF `2^{1+4}_-` IS `-1`:**
`(1 / 32) ∑_{g ∈ 2^{1+4}_-} tr(ρ₋(g)²) = -1`. -/
theorem rhoMinus_frobenius_schur_indicator :
    (1 / 32 : ℂ) * (∑ g : Extraspecial32Minus, (rhoMinusℂ g ^ 2).trace) = -1 := by
  have hsum_int :
      (∑ g : Extraspecial32Minus,
        (if g.a * g.a + g.a * g.b + g.b * g.b + g.c * g.d = 0 then (4 : ℤ) else -4)) = -32 := by
    decide
  have hsum : (∑ g : Extraspecial32Minus, (rhoMinusℂ g ^ 2).trace) = (-32 : ℂ) := by
    calc
      (∑ g : Extraspecial32Minus, (rhoMinusℂ g ^ 2).trace)
          = ∑ g : Extraspecial32Minus,
              ((if g.a * g.a + g.a * g.b + g.b * g.b + g.c * g.d = 0 then (4 : ℤ) else -4) : ℂ) :=
            Finset.sum_congr rfl fun g _ => rhoMinusℂ_sq_trace g
      _ = ((∑ g : Extraspecial32Minus,
              (if g.a * g.a + g.a * g.b + g.b * g.b + g.c * g.d = 0 then (4 : ℤ) else -4) : ℤ) : ℂ) := by
            push_cast; rfl
      _ = (-32 : ℂ) := by rw [hsum_int]; norm_num
  rw [hsum]
  norm_num

/-! ## Part 5: Bilinear-Form Incompatibility & Universal Dimension/Symplectic Obstructions -/

/-- Every `ρ₊`-invariant bilinear form `B` (`ρ₊(g)ᵀ B ρ₊(g) = B`) is a scalar multiple of `I₄`
(and hence symmetric: `Bᵀ = B`). -/
theorem rhoPlus_invariant_form_eq_scalar_one (B : Matrix (Fin 4) (Fin 4) ℂ)
    (hinv : ∀ g : Extraspecial32Plus, (rhoPlusℂ g)ᵀ * B * rhoPlusℂ g = B) :
    B = B 0 0 • (1 : Matrix (Fin 4) (Fin 4) ℂ) := by
  apply rhoPlus_centralizer_eq_scalar
  intro g
  have horth : rhoPlusℂ g * (rhoPlusℂ g)ᵀ = 1 := by
    have h1 : (rhoPlusℂ g)ᵀ * rhoPlusℂ g = 1 := by simpa using rhoPlusℂ_preserves_one g
    exact mul_eq_one_comm.mp h1
  calc
    rhoPlusℂ g * B = rhoPlusℂ g * ((rhoPlusℂ g)ᵀ * B * rhoPlusℂ g) := by rw [hinv g]
    _ = (rhoPlusℂ g * (rhoPlusℂ g)ᵀ) * B * rhoPlusℂ g := by simp [Matrix.mul_assoc]
    _ = B * rhoPlusℂ g := by rw [horth, Matrix.one_mul]

/-- **ZERO NON-ZERO SKEW-SYMMETRIC INVARIANT FORM FOR `ρ₊` (`2^{1+4}_+`).** -/
theorem rhoPlus_no_nonzero_skew_invariant_form (B : Matrix (Fin 4) (Fin 4) ℂ)
    (hinv : ∀ g : Extraspecial32Plus, (rhoPlusℂ g)ᵀ * B * rhoPlusℂ g = B)
    (hskew : Bᵀ = -B) :
    B = 0 := by
  have hsc := rhoPlus_invariant_form_eq_scalar_one B hinv
  have hsym : Bᵀ = B := by
    rw [hsc, Matrix.transpose_smul, Matrix.transpose_one]
  have hneg : B = -B := hsym.symm.trans hskew
  ext i j
  have hij := congrFun (congrFun hneg i) j
  simp only [Matrix.neg_apply, Matrix.zero_apply] at hij ⊢
  linear_combination (1 / 2 : ℂ) * hij

/-- Every `ρ₋`-invariant bilinear form `B` (`ρ₋(g)ᵀ B ρ₋(g) = B`) is a scalar multiple of `Ω₄`
(and hence skew-symmetric: `Bᵀ = -B`). -/
theorem rhoMinus_invariant_form_eq_scalar_omega (B : Matrix (Fin 4) (Fin 4) ℂ)
    (hinv : ∀ g : Extraspecial32Minus, (rhoMinusℂ g)ᵀ * B * rhoMinusℂ g = B) :
    ∃ c : ℂ, B = c • Ω₄ := by
  let M : Matrix (Fin 4) (Fin 4) ℂ := -(Ω₄ * B)
  have hBM : B = Ω₄ * M := by
    dsimp only [M]
    rw [Matrix.mul_neg, ← Matrix.mul_assoc, Ω₄_sq]
    simp
  have hcomm : ∀ g : Extraspecial32Minus, rhoMinusℂ g * M = M * rhoMinusℂ g := by
    intro g
    have hω_inv : (rhoMinusℂ g)ᵀ * Ω₄ = Ω₄ * rhoMinusℂ g⁻¹ := by
      have h := congrArg (fun X => X * rhoMinusℂ g⁻¹) (rhoMinusℂ_preserves_Ω₄ g)
      simpa only [Matrix.mul_assoc, ← map_mul, mul_inv_cancel, map_one, Matrix.mul_one] using h
    have hstep : Ω₄ * (rhoMinusℂ g⁻¹ * M * rhoMinusℂ g) = Ω₄ * M := by
      calc
        Ω₄ * (rhoMinusℂ g⁻¹ * M * rhoMinusℂ g)
            = (Ω₄ * rhoMinusℂ g⁻¹) * M * rhoMinusℂ g := by simp [Matrix.mul_assoc]
        _ = ((rhoMinusℂ g)ᵀ * Ω₄) * M * rhoMinusℂ g := by rw [← hω_inv]
        _ = (rhoMinusℂ g)ᵀ * (Ω₄ * M) * rhoMinusℂ g := by simp [Matrix.mul_assoc]
        _ = (rhoMinusℂ g)ᵀ * B * rhoMinusℂ g := by rw [← hBM]
        _ = B := hinv g
        _ = Ω₄ * M := hBM
    have hstep2 : rhoMinusℂ g⁻¹ * M * rhoMinusℂ g = M := by
      have h := congrArg (fun X => -(Ω₄ * X)) hstep
      simpa only [← Matrix.mul_assoc, Ω₄_sq, Matrix.neg_mul, Matrix.one_mul, neg_neg] using h
    have hstep3 := congrArg (fun X => rhoMinusℂ g * X) hstep2
    simpa only [← Matrix.mul_assoc, ← map_mul, mul_inv_cancel, map_one, Matrix.one_mul] using
      hstep3.symm
  have hM := rhoMinus_centralizer_eq_scalar M hcomm
  refine ⟨M 0 0, ?_⟩
  calc
    B = Ω₄ * M := hBM
    _ = Ω₄ * (M 0 0 • (1 : Matrix (Fin 4) (Fin 4) ℂ)) := by nth_rw 1 [hM]
    _ = M 0 0 • Ω₄ := by rw [Matrix.mul_smul, Matrix.mul_one]

/-- **ZERO NON-ZERO SYMMETRIC INVARIANT FORM FOR `ρ₋` (`2^{1+4}_-`).** -/
theorem rhoMinus_no_nonzero_symm_invariant_form (B : Matrix (Fin 4) (Fin 4) ℂ)
    (hinv : ∀ g : Extraspecial32Minus, (rhoMinusℂ g)ᵀ * B * rhoMinusℂ g = B)
    (hsym : Bᵀ = B) :
    B = 0 := by
  obtain ⟨c, hc⟩ := rhoMinus_invariant_form_eq_scalar_omega B hinv
  have hskew : Bᵀ = -B := by
    rw [hc, Matrix.transpose_smul, Ω₄_transpose, smul_neg]
  have hneg : B = -B := hsym.symm.trans hskew
  ext i j
  have hij := congrFun (congrFun hneg i) j
  simp only [Matrix.neg_apply, Matrix.zero_apply] at hij ⊢
  linear_combination (1 / 2 : ℂ) * hij

/-- `ρ₊` cannot be conjugated into `Sp(4, ℂ)` (or `Sp(2)`) by any invertible `P ∈ GL₄(ℂ)`. -/
theorem rhoPlus_no_conjugation_into_sp4 (P : (Matrix (Fin 4) (Fin 4) ℂ)ˣ) :
    ¬ ∀ g : Extraspecial32Plus,
      (P.1 * rhoPlusℂ g * P⁻¹.1)ᵀ * Ω₄ * (P.1 * rhoPlusℂ g * P⁻¹.1) = Ω₄ := by
  intro hsp
  let B : Matrix (Fin 4) (Fin 4) ℂ := P.1ᵀ * Ω₄ * P.1
  have hinv : ∀ g : Extraspecial32Plus, (rhoPlusℂ g)ᵀ * B * rhoPlusℂ g = B := by
    intro g
    have hg := hsp g
    have hmul := congrArg (fun X => P.1ᵀ * X * P.1) hg
    have hPinv : P⁻¹.1 * P.1 = 1 := by simp
    have hPinvT : P.1ᵀ * (P⁻¹.1)ᵀ = 1 := by
      rw [← Matrix.transpose_mul, hPinv, Matrix.transpose_one]
    have hL : P.1ᵀ * ((P.1 * rhoPlusℂ g * P⁻¹.1)ᵀ * Ω₄ * (P.1 * rhoPlusℂ g * P⁻¹.1)) * P.1 =
        (rhoPlusℂ g)ᵀ * B * rhoPlusℂ g := by
      simp only [B, Matrix.transpose_mul, Matrix.mul_assoc]
      calc
        P.1ᵀ * ((P⁻¹.1)ᵀ * ((rhoPlusℂ g)ᵀ * (P.1ᵀ * (Ω₄ * (P.1 * (rhoPlusℂ g * (P⁻¹.1 * P.1)))))))
            = (P.1ᵀ * (P⁻¹.1)ᵀ) * (rhoPlusℂ g)ᵀ * (P.1ᵀ * Ω₄ * P.1) * rhoPlusℂ g * (P⁻¹.1 * P.1) := by
              simp [Matrix.mul_assoc]
        _ = (rhoPlusℂ g)ᵀ * (P.1ᵀ * Ω₄ * P.1) * rhoPlusℂ g := by
              rw [hPinvT, hPinv, Matrix.one_mul, Matrix.mul_one]
        _ = (rhoPlusℂ g)ᵀ * (P.1ᵀ * (Ω₄ * (P.1 * rhoPlusℂ g))) := by simp [Matrix.mul_assoc]
    rw [hL] at hmul
    exact hmul
  have hskew : Bᵀ = -B := by
    simp only [B, Matrix.transpose_mul, Matrix.transpose_transpose, Ω₄_transpose, Matrix.mul_neg,
      Matrix.neg_mul, Matrix.mul_assoc]
  have hB0 : B = 0 := rhoPlus_no_nonzero_skew_invariant_form B hinv hskew
  have hPmul : P.1 * P⁻¹.1 = 1 := by simp
  have hPmulT : (P⁻¹.1)ᵀ * P.1ᵀ = 1 := by
    rw [← Matrix.transpose_mul, hPmul, Matrix.transpose_one]
  have hΩ0 : Ω₄ = 0 := by
    calc
      Ω₄ = ((P⁻¹.1)ᵀ * P.1ᵀ) * Ω₄ * (P.1 * P⁻¹.1) := by
            rw [hPmulT, hPmul, Matrix.one_mul, Matrix.mul_one]
      _ = (P⁻¹.1)ᵀ * B * P⁻¹.1 := by simp [B, Matrix.mul_assoc]
      _ = 0 := by rw [hB0]; simp
  exact Ω₄_ne_zero hΩ0

/-- `ρ₋` cannot be conjugated into `O(4, ℂ)` (and in particular `O(4)` or `SO(4)`) by any
invertible `P ∈ GL₄(ℂ)`. -/
theorem rhoMinus_no_conjugation_into_o4 (P : (Matrix (Fin 4) (Fin 4) ℂ)ˣ) :
    ¬ ∀ g : Extraspecial32Minus,
      (P.1 * rhoMinusℂ g * P⁻¹.1)ᵀ * (P.1 * rhoMinusℂ g * P⁻¹.1) = 1 := by
  intro ho
  let B : Matrix (Fin 4) (Fin 4) ℂ := P.1ᵀ * P.1
  have hinv : ∀ g : Extraspecial32Minus, (rhoMinusℂ g)ᵀ * B * rhoMinusℂ g = B := by
    intro g
    have hg := ho g
    have hmul := congrArg (fun X => P.1ᵀ * X * P.1) hg
    have hPinv : P⁻¹.1 * P.1 = 1 := by simp
    have hPinvT : P.1ᵀ * (P⁻¹.1)ᵀ = 1 := by
      rw [← Matrix.transpose_mul, hPinv, Matrix.transpose_one]
    have hL : P.1ᵀ * ((P.1 * rhoMinusℂ g * P⁻¹.1)ᵀ * (P.1 * rhoMinusℂ g * P⁻¹.1)) * P.1 =
        (rhoMinusℂ g)ᵀ * B * rhoMinusℂ g := by
      simp only [B, Matrix.transpose_mul, Matrix.mul_assoc]
      calc
        P.1ᵀ * ((P⁻¹.1)ᵀ * ((rhoMinusℂ g)ᵀ * (P.1ᵀ * (P.1 * (rhoMinusℂ g * (P⁻¹.1 * P.1))))))
            = (P.1ᵀ * (P⁻¹.1)ᵀ) * (rhoMinusℂ g)ᵀ * (P.1ᵀ * P.1) * rhoMinusℂ g * (P⁻¹.1 * P.1) := by
              simp [Matrix.mul_assoc]
        _ = (rhoMinusℂ g)ᵀ * (P.1ᵀ * P.1) * rhoMinusℂ g := by
              rw [hPinvT, hPinv, Matrix.one_mul, Matrix.mul_one]
        _ = (rhoMinusℂ g)ᵀ * (P.1ᵀ * (P.1 * rhoMinusℂ g)) := by simp [Matrix.mul_assoc]
    rw [hL, Matrix.mul_one] at hmul
    exact hmul
  have hsym : Bᵀ = B := by simp [B, Matrix.transpose_mul]
  have hB0 : B = 0 := rhoMinus_no_nonzero_symm_invariant_form B hinv hsym
  have hPmul : P.1 * P⁻¹.1 = 1 := by simp
  have hPmulT : (P⁻¹.1)ᵀ * P.1ᵀ = 1 := by
    rw [← Matrix.transpose_mul, hPmul, Matrix.transpose_one]
  have h10 : (1 : Matrix (Fin 4) (Fin 4) ℂ) = 0 := by
    calc
      (1 : Matrix (Fin 4) (Fin 4) ℂ) = ((P⁻¹.1)ᵀ * P.1ᵀ) * (P.1 * P⁻¹.1) := by
            rw [hPmulT, hPmul, Matrix.one_mul]
      _ = (P⁻¹.1)ᵀ * B * P⁻¹.1 := by simp [B, Matrix.mul_assoc]
      _ = 0 := by rw [hB0]; simp
  have h00 := congrFun (congrFun h10 0) 0
  simp at h00

/-! ### 5A. Stone–von Neumann Uniqueness & Universal `Sp(4, ℂ)` / `Sp(2)` Obstruction for `2^{1+4}_+` -/

/-- Every non-abelian complex 4D representation `σ : 2^{1+4}_+ →* M₄(ℂ)` (i.e. with `σ z ≠ I₄`) is
conjugate via an invertible matrix `P ∈ GL₄(ℂ)` to `rhoPlusℂ`. -/
theorem extraspecial32Plus_stone_von_neumann (σ : Extraspecial32Plus →* Matrix (Fin 4) (Fin 4) ℂ)
    (hz : σ Extraspecial32Plus.zElem ≠ 1) :
    ∃ P : (Matrix (Fin 4) (Fin 4) ℂ)ˣ, ∀ g : Extraspecial32Plus,
      σ g = P.1 * rhoPlusℂ g * P⁻¹.1 := by
  let Z := σ Extraspecial32Plus.zElem
  let Z1 := σ Extraspecial32Plus.s1
  let X1 := σ Extraspecial32Plus.t1
  let Z2 := σ Extraspecial32Plus.s2
  let X2 := σ Extraspecial32Plus.t2
  have hZ2 : Z * Z = 1 := by
    rw [← map_mul]; change σ (Extraspecial32Plus.zElem ^ 2) = 1
    rw [Extraspecial32Plus.zElem_sq, map_one]
  have hZ1_sq : Z1 * Z1 = 1 := by rw [← map_mul]; exact map_one σ
  have hX1_sq : X1 * X1 = 1 := by rw [← map_mul]; exact map_one σ
  have hZ2_sq : Z2 * Z2 = 1 := by rw [← map_mul]; exact map_one σ
  have hX2_sq : X2 * X2 = 1 := by rw [← map_mul]; exact map_one σ
  have hZ_comm : ∀ g : Extraspecial32Plus, Z * σ g = σ g * Z := by
    intro g; rw [← map_mul, ← map_mul]
    congr 1; ext <;> simp [Extraspecial32Plus.zElem, add_comm]
  have hZ_Z1 : Z * Z1 = Z1 * Z := hZ_comm _
  have hZ_X1 : Z * X1 = X1 * Z := hZ_comm _
  have hZ_Z2 : Z * Z2 = Z2 * Z := hZ_comm _
  have hZ_X2 : Z * X2 = X2 * Z := hZ_comm _
  have hZ1X1 : Z1 * X1 = Z * (X1 * Z1) := by rw [← map_mul, ← map_mul, ← map_mul]; congr 1
  have hZ2X2 : Z2 * X2 = Z * (X2 * Z2) := by rw [← map_mul, ← map_mul, ← map_mul]; congr 1
  have hZ1Z2 : Z1 * Z2 = Z2 * Z1 := by rw [← map_mul, ← map_mul]; congr 1
  have hZ1X2 : Z1 * X2 = X2 * Z1 := by rw [← map_mul, ← map_mul]; congr 1
  have hX1Z2 : X1 * Z2 = Z2 * X1 := by rw [← map_mul, ← map_mul]; congr 1
  have hX1X2 : X1 * X2 = X2 * X1 := by rw [← map_mul, ← map_mul]; congr 1
  -- Step 1: find nonzero `v0` with `Z *ᵥ v0 = -v0`
  have hv0_ex : ∃ v0 : Fin 4 → ℂ, v0 ≠ 0 ∧ Z *ᵥ v0 = -v0 := by
    have hcol : ∃ j : Fin 4, Z *ᵥ Pi.single j 1 ≠ Pi.single j 1 := by
      by_contra hall
      push Not at hall
      apply hz
      ext i j
      have hj := congrFun (hall j) i
      simpa [Matrix.mulVec_single, Matrix.one_apply, Pi.single_apply, eq_comm] using hj
    obtain ⟨j, hj⟩ := hcol
    refine ⟨Pi.single j 1 - Z *ᵥ Pi.single j 1, sub_ne_zero.mpr hj.symm, ?_⟩
    rw [Matrix.mulVec_sub, Matrix.mulVec_mulVec, hZ2, Matrix.one_mulVec]
    abel
  obtain ⟨v0, hv0_ne, hv0_Z⟩ := hv0_ex
  -- Step 2: refine to joint `+1` eigenvector `v1` of `Z1` with `Z *ᵥ v1 = -v1`
  have hv1_ex : ∃ v1 : Fin 4 → ℂ, v1 ≠ 0 ∧ Z *ᵥ v1 = -v1 ∧ Z1 *ᵥ v1 = v1 := by
    by_cases hpos : v0 + Z1 *ᵥ v0 ≠ 0
    · refine ⟨v0 + Z1 *ᵥ v0, hpos, ?_, ?_⟩
      · rw [Matrix.mulVec_add, Matrix.mulVec_mulVec, hZ_Z1, ← Matrix.mulVec_mulVec, hv0_Z,
          Matrix.mulVec_neg, neg_add]
      · rw [Matrix.mulVec_add, Matrix.mulVec_mulVec, hZ1_sq, Matrix.one_mulVec, add_comm]
    · push Not at hpos
      have hneg : v0 - Z1 *ᵥ v0 ≠ 0 := by
        intro h0
        have h2 : (2 : ℂ) • v0 = 0 := by
          have : (v0 + Z1 *ᵥ v0) + (v0 - Z1 *ᵥ v0) = 0 := by rw [hpos, h0, add_zero]
          simpa [two_smul, add_sub_cancel] using this
        exact hv0_ne ((smul_eq_zero.mp h2).resolve_left (by norm_num))
      have hZv_sub : Z *ᵥ (v0 - Z1 *ᵥ v0) = -(v0 - Z1 *ᵥ v0) := by
        rw [Matrix.mulVec_sub, Matrix.mulVec_mulVec, hZ_Z1, ← Matrix.mulVec_mulVec, hv0_Z,
          Matrix.mulVec_neg, neg_sub, sub_neg_eq_add, neg_add_eq_sub]
      refine ⟨X1 *ᵥ (v0 - Z1 *ᵥ v0), ?_, ?_, ?_⟩
      · intro h0
        apply hneg
        calc
          v0 - Z1 *ᵥ v0 = (X1 * X1) *ᵥ (v0 - Z1 *ᵥ v0) := by rw [hX1_sq, Matrix.one_mulVec]
          _ = X1 *ᵥ (X1 *ᵥ (v0 - Z1 *ᵥ v0)) := by rw [Matrix.mulVec_mulVec]
          _ = 0 := by rw [h0, Matrix.mulVec_zero]
      · rw [Matrix.mulVec_mulVec, hZ_X1, ← Matrix.mulVec_mulVec, hZv_sub, Matrix.mulVec_neg]
      · have hZ1_sub : Z1 *ᵥ (v0 - Z1 *ᵥ v0) = -(v0 - Z1 *ᵥ v0) := by
          rw [Matrix.mulVec_sub, Matrix.mulVec_mulVec, hZ1_sq, Matrix.one_mulVec, neg_sub]
        rw [Matrix.mulVec_mulVec, hZ1X1, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, hZ1_sub,
          Matrix.mulVec_neg, Matrix.mulVec_neg, Matrix.mulVec_mulVec, hZ_X1,
          ← Matrix.mulVec_mulVec, hZv_sub, Matrix.mulVec_neg, neg_neg]
  obtain ⟨v1, hv1_ne, hv1_Z, hv1_Z1⟩ := hv1_ex
  -- Step 3: refine to joint `+1` eigenvector `u` of BOTH `Z1` and `Z2` with `Z *ᵥ u = -u`
  have hu_ex : ∃ u : Fin 4 → ℂ, u ≠ 0 ∧ Z *ᵥ u = -u ∧ Z1 *ᵥ u = u ∧ Z2 *ᵥ u = u := by
    by_cases hpos : v1 + Z2 *ᵥ v1 ≠ 0
    · refine ⟨v1 + Z2 *ᵥ v1, hpos, ?_, ?_, ?_⟩
      · rw [Matrix.mulVec_add, Matrix.mulVec_mulVec, hZ_Z2, ← Matrix.mulVec_mulVec, hv1_Z,
          Matrix.mulVec_neg, neg_add]
      · rw [Matrix.mulVec_add, Matrix.mulVec_mulVec, hZ1Z2, ← Matrix.mulVec_mulVec, hv1_Z1]
      · rw [Matrix.mulVec_add, Matrix.mulVec_mulVec, hZ2_sq, Matrix.one_mulVec, add_comm]
    · push Not at hpos
      have hneg : v1 - Z2 *ᵥ v1 ≠ 0 := by
        intro h0
        have h2 : (2 : ℂ) • v1 = 0 := by
          have : (v1 + Z2 *ᵥ v1) + (v1 - Z2 *ᵥ v1) = 0 := by rw [hpos, h0, add_zero]
          simpa [two_smul, add_sub_cancel] using this
        exact hv1_ne ((smul_eq_zero.mp h2).resolve_left (by norm_num))
      have hZv_sub : Z *ᵥ (v1 - Z2 *ᵥ v1) = -(v1 - Z2 *ᵥ v1) := by
        rw [Matrix.mulVec_sub, Matrix.mulVec_mulVec, hZ_Z2, ← Matrix.mulVec_mulVec, hv1_Z,
          Matrix.mulVec_neg, neg_sub, sub_neg_eq_add, neg_add_eq_sub]
      refine ⟨X2 *ᵥ (v1 - Z2 *ᵥ v1), ?_, ?_, ?_, ?_⟩
      · intro h0
        apply hneg
        calc
          v1 - Z2 *ᵥ v1 = (X2 * X2) *ᵥ (v1 - Z2 *ᵥ v1) := by rw [hX2_sq, Matrix.one_mulVec]
          _ = X2 *ᵥ (X2 *ᵥ (v1 - Z2 *ᵥ v1)) := by rw [Matrix.mulVec_mulVec]
          _ = 0 := by rw [h0, Matrix.mulVec_zero]
      · rw [Matrix.mulVec_mulVec, hZ_X2, ← Matrix.mulVec_mulVec, hZv_sub, Matrix.mulVec_neg]
      · rw [Matrix.mulVec_mulVec, hZ1X2, ← Matrix.mulVec_mulVec, Matrix.mulVec_sub,
          Matrix.mulVec_mulVec, hZ1Z2, ← Matrix.mulVec_mulVec, hv1_Z1]
      · have hZ2_sub : Z2 *ᵥ (v1 - Z2 *ᵥ v1) = -(v1 - Z2 *ᵥ v1) := by
          rw [Matrix.mulVec_sub, Matrix.mulVec_mulVec, hZ2_sq, Matrix.one_mulVec, neg_sub]
        rw [Matrix.mulVec_mulVec, hZ2X2, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, hZ2_sub,
          Matrix.mulVec_neg, Matrix.mulVec_neg, Matrix.mulVec_mulVec, hZ_X2,
          ← Matrix.mulVec_mulVec, hZv_sub, Matrix.mulVec_neg, neg_neg]
  obtain ⟨u, hu_ne, hu_Z, hu_Z1, hu_Z2⟩ := hu_ex
  -- Step 4: construct the Stone–von Neumann basis `e 0..3`
  let e : Fin 4 → (Fin 4 → ℂ) := fun k =>
    match k with
    | ⟨0, _⟩ => u
    | ⟨1, _⟩ => X2 *ᵥ u
    | ⟨2, _⟩ => X1 *ᵥ u
    | ⟨3, _⟩ => (X1 * X2) *ᵥ u
  have he_ne : ∀ k : Fin 4, e k ≠ 0 := by
    intro k hk
    match k with
    | ⟨0, _⟩ => exact hu_ne hk
    | ⟨1, _⟩ =>
      change X2 *ᵥ u = 0 at hk
      apply hu_ne
      calc u = (X2 * X2) *ᵥ u := by rw [hX2_sq, Matrix.one_mulVec]
        _ = X2 *ᵥ (X2 *ᵥ u) := by rw [Matrix.mulVec_mulVec]
        _ = 0 := by rw [hk, Matrix.mulVec_zero]
    | ⟨2, _⟩ =>
      change X1 *ᵥ u = 0 at hk
      apply hu_ne
      calc u = (X1 * X1) *ᵥ u := by rw [hX1_sq, Matrix.one_mulVec]
        _ = X1 *ᵥ (X1 *ᵥ u) := by rw [Matrix.mulVec_mulVec]
        _ = 0 := by rw [hk, Matrix.mulVec_zero]
    | ⟨3, _⟩ =>
      change (X1 * X2) *ᵥ u = 0 at hk
      apply hu_ne
      calc u = ((X2 * X1) * (X1 * X2)) *ᵥ u := by
            have : (X2 * X1) * (X1 * X2) = 1 := by
              calc (X2 * X1) * (X1 * X2) = X2 * (X1 * X1) * X2 := by simp [Matrix.mul_assoc]
                _ = 1 := by rw [hX1_sq, Matrix.mul_one, hX2_sq]
            rw [this, Matrix.one_mulVec]
        _ = (X2 * X1) *ᵥ ((X1 * X2) *ᵥ u) := by rw [Matrix.mulVec_mulVec]
        _ = 0 := by rw [hk, Matrix.mulVec_zero]
  have he_Z : ∀ k : Fin 4, Z *ᵥ e k = -e k := by
    intro k
    match k with
    | ⟨0, _⟩ => exact hu_Z
    | ⟨1, _⟩ => rw [Matrix.mulVec_mulVec, hZ_X2, ← Matrix.mulVec_mulVec, hu_Z, Matrix.mulVec_neg]
    | ⟨2, _⟩ => rw [Matrix.mulVec_mulVec, hZ_X1, ← Matrix.mulVec_mulVec, hu_Z, Matrix.mulVec_neg]
    | ⟨3, _⟩ =>
      rw [Matrix.mulVec_mulVec, ← Matrix.mul_assoc, hZ_X1, Matrix.mul_assoc, hZ_X2,
        ← Matrix.mul_assoc, ← Matrix.mulVec_mulVec, hu_Z, Matrix.mulVec_neg]
  have he_Z1_0 : Z1 *ᵥ e 0 = e 0 := hu_Z1
  have he_Z1_1 : Z1 *ᵥ e 1 = e 1 := by
    change Z1 *ᵥ (X2 *ᵥ u) = X2 *ᵥ u
    rw [Matrix.mulVec_mulVec, hZ1X2, ← Matrix.mulVec_mulVec, hu_Z1]
  have he_Z1_2 : Z1 *ᵥ e 2 = -e 2 := by
    change Z1 *ᵥ (X1 *ᵥ u) = -(X1 *ᵥ u)
    rw [Matrix.mulVec_mulVec, hZ1X1, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, hu_Z1,
      Matrix.mulVec_mulVec, hZ_X1, ← Matrix.mulVec_mulVec, hu_Z, Matrix.mulVec_neg]
  have he_Z1_3 : Z1 *ᵥ e 3 = -e 3 := by
    change Z1 *ᵥ ((X1 * X2) *ᵥ u) = -((X1 * X2) *ᵥ u)
    have hZ1_X1X2 : Z1 * (X1 * X2) = Z * (X1 * X2) * Z1 := by
      calc Z1 * (X1 * X2) = (Z1 * X1) * X2 := by simp [Matrix.mul_assoc]
        _ = (Z * (X1 * Z1)) * X2 := by rw [hZ1X1]
        _ = Z * (X1 * (Z1 * X2)) := by simp [Matrix.mul_assoc]
        _ = Z * (X1 * (X2 * Z1)) := by rw [hZ1X2]
        _ = Z * (X1 * X2) * Z1 := by simp [Matrix.mul_assoc]
    rw [Matrix.mulVec_mulVec, hZ1_X1X2, ← Matrix.mulVec_mulVec, hu_Z1, ← Matrix.mulVec_mulVec,
      Matrix.mulVec_mulVec, ← Matrix.mul_assoc, hZ_X1, Matrix.mul_assoc, hZ_X2,
      ← Matrix.mul_assoc, ← Matrix.mulVec_mulVec, hu_Z, Matrix.mulVec_neg]
  have he_Z2_0 : Z2 *ᵥ e 0 = e 0 := hu_Z2
  have he_Z2_1 : Z2 *ᵥ e 1 = -e 1 := by
    change Z2 *ᵥ (X2 *ᵥ u) = -(X2 *ᵥ u)
    rw [Matrix.mulVec_mulVec, hZ2X2, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, hu_Z2,
      Matrix.mulVec_mulVec, hZ_X2, ← Matrix.mulVec_mulVec, hu_Z, Matrix.mulVec_neg]
  have he_Z2_2 : Z2 *ᵥ e 2 = e 2 := by
    change Z2 *ᵥ (X1 *ᵥ u) = X1 *ᵥ u
    rw [Matrix.mulVec_mulVec, ← hX1Z2, ← Matrix.mulVec_mulVec, hu_Z2]
  have he_Z2_3 : Z2 *ᵥ e 3 = -e 3 := by
    change Z2 *ᵥ ((X1 * X2) *ᵥ u) = -((X1 * X2) *ᵥ u)
    have hZ2_X1X2 : Z2 * (X1 * X2) = Z * (X1 * X2) * Z2 := by
      calc Z2 * (X1 * X2) = (Z2 * X1) * X2 := by simp [Matrix.mul_assoc]
        _ = (X1 * Z2) * X2 := by rw [← hX1Z2]
        _ = X1 * (Z2 * X2) := by simp [Matrix.mul_assoc]
        _ = X1 * (Z * (X2 * Z2)) := by rw [hZ2X2]
        _ = (X1 * Z) * (X2 * Z2) := by simp [Matrix.mul_assoc]
        _ = (Z * X1) * (X2 * Z2) := by rw [← hZ_X1]
        _ = Z * (X1 * X2) * Z2 := by simp [Matrix.mul_assoc]
    rw [Matrix.mulVec_mulVec, hZ2_X1X2, ← Matrix.mulVec_mulVec, hu_Z2, ← Matrix.mulVec_mulVec,
      Matrix.mulVec_mulVec, ← Matrix.mul_assoc, hZ_X1, Matrix.mul_assoc, hZ_X2,
      ← Matrix.mul_assoc, ← Matrix.mulVec_mulVec, hu_Z, Matrix.mulVec_neg]
  -- Step 5: linear independence of `e` → matrix `P` with columns `e` is invertible
  let Pmat : Matrix (Fin 4) (Fin 4) ℂ := Matrix.of fun i j => e j i
  have hP_mulVec : ∀ v : Fin 4 → ℂ, Pmat *ᵥ v = ∑ k : Fin 4, v k • e k := by
    intro v; ext i
    simp [Pmat, Matrix.mulVec, dotProduct, Fin.sum_univ_four, mul_comm]
  have hP_inj : Function.Injective Pmat.mulVec := by
    intro v w hvw
    have hsub : Pmat *ᵥ (v - w) = 0 := by rw [Matrix.mulVec_sub, hvw, sub_self]
    rw [hP_mulVec] at hsub
    set c := v - w
    have h0 : c 0 • e 0 + c 1 • e 1 + c 2 • e 2 + c 3 • e 3 = 0 := by
      simpa [Fin.sum_univ_four, add_assoc] using hsub
    have h1 : c 0 • e 0 + c 1 • e 1 - c 2 • e 2 - c 3 • e 3 = 0 := by
      have h := congrArg (Z1.mulVec) h0
      simp only [Matrix.mulVec_add, Matrix.mulVec_smul, Matrix.mulVec_zero,
        he_Z1_0, he_Z1_1, he_Z1_2, he_Z1_3, smul_neg] at h
      simpa [sub_eq_add_neg, add_assoc] using h
    have h2 : c 0 • e 0 - c 1 • e 1 + c 2 • e 2 - c 3 • e 3 = 0 := by
      have h := congrArg (Z2.mulVec) h0
      simp only [Matrix.mulVec_add, Matrix.mulVec_smul, Matrix.mulVec_zero,
        he_Z2_0, he_Z2_1, he_Z2_2, he_Z2_3, smul_neg] at h
      simpa [sub_eq_add_neg, add_assoc] using h
    have h3 : c 0 • e 0 - c 1 • e 1 - c 2 • e 2 + c 3 • e 3 = 0 := by
      have h := congrArg (Z1.mulVec) h2
      simp only [Matrix.mulVec_add, Matrix.mulVec_sub, Matrix.mulVec_smul, Matrix.mulVec_zero,
        he_Z1_0, he_Z1_1, he_Z1_2, he_Z1_3, smul_neg] at h
      simpa [sub_eq_add_neg, add_assoc] using h
    have hc0 : c 0 = 0 := by
      have h4 : (4 : ℂ) • (c 0 • e 0) = 0 := by
        ext i
        have hi0 := congrFun h0 i
        have hi1 := congrFun h1 i
        have hi2 := congrFun h2 i
        have hi3 := congrFun h3 i
        simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at hi0 hi1 hi2 hi3 ⊢
        linear_combination hi0 + hi1 + hi2 + hi3
      have h0e : c 0 • e 0 = 0 := (smul_eq_zero.mp h4).resolve_left (by norm_num)
      exact (smul_eq_zero.mp h0e).resolve_right (he_ne 0)
    have hc1 : c 1 = 0 := by
      have h4 : (4 : ℂ) • (c 1 • e 1) = 0 := by
        ext i
        have hi0 := congrFun h0 i
        have hi1 := congrFun h1 i
        have hi2 := congrFun h2 i
        have hi3 := congrFun h3 i
        simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at hi0 hi1 hi2 hi3 ⊢
        linear_combination hi0 + hi1 - hi2 - hi3
      have h1e : c 1 • e 1 = 0 := (smul_eq_zero.mp h4).resolve_left (by norm_num)
      exact (smul_eq_zero.mp h1e).resolve_right (he_ne 1)
    have hc2 : c 2 = 0 := by
      have h4 : (4 : ℂ) • (c 2 • e 2) = 0 := by
        ext i
        have hi0 := congrFun h0 i
        have hi1 := congrFun h1 i
        have hi2 := congrFun h2 i
        have hi3 := congrFun h3 i
        simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at hi0 hi1 hi2 hi3 ⊢
        linear_combination hi0 - hi1 + hi2 - hi3
      have h2e : c 2 • e 2 = 0 := (smul_eq_zero.mp h4).resolve_left (by norm_num)
      exact (smul_eq_zero.mp h2e).resolve_right (he_ne 2)
    have hc3 : c 3 = 0 := by
      have h4 : (4 : ℂ) • (c 3 • e 3) = 0 := by
        ext i
        have hi0 := congrFun h0 i
        have hi1 := congrFun h1 i
        have hi2 := congrFun h2 i
        have hi3 := congrFun h3 i
        simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at hi0 hi1 hi2 hi3 ⊢
        linear_combination hi0 - hi1 - hi2 + hi3
      have h3e : c 3 • e 3 = 0 := (smul_eq_zero.mp h4).resolve_left (by norm_num)
      exact (smul_eq_zero.mp h3e).resolve_right (he_ne 3)
    ext k; fin_cases k
    · exact sub_eq_zero.mp hc0
    · exact sub_eq_zero.mp hc1
    · exact sub_eq_zero.mp hc2
    · exact sub_eq_zero.mp hc3
  have hP_unit : IsUnit Pmat := by
    have hker : LinearMap.ker Pmat.mulVecLin = ⊥ := by
      rw [LinearMap.ker_eq_bot]
      exact hP_inj
    have hbi : Function.Bijective Pmat.mulVecLin :=
      (LinearMap.injective_iff_surjective.mp (LinearMap.ker_eq_bot.mp hker)) |>
        fun hsurj => ⟨LinearMap.ker_eq_bot.mp hker, hsurj⟩
    let eLin : (Fin 4 → ℂ) ≃ₗ[ℂ] (Fin 4 → ℂ) := LinearEquiv.ofBijective Pmat.mulVecLin hbi
    let Qmat : Matrix (Fin 4) (Fin 4) ℂ := LinearMap.toMatrix' eLin.symm.toLinearMap
    refine ⟨⟨Pmat, Qmat, ?_, ?_⟩, rfl⟩
    · apply Matrix.mulVec_injective
      funext v
      have hQ : Qmat *ᵥ v = eLin.symm v := LinearMap.toMatrix'_mulVec eLin.symm.toLinearMap v
      rw [← Matrix.mulVec_mulVec, hQ, Matrix.one_mulVec]
      exact eLin.apply_symm_apply v
    · apply Matrix.mulVec_injective
      funext v
      have hQ : Qmat *ᵥ (Pmat *ᵥ v) = eLin.symm (Pmat *ᵥ v) :=
        LinearMap.toMatrix'_mulVec eLin.symm.toLinearMap (Pmat *ᵥ v)
      rw [← Matrix.mulVec_mulVec, hQ, Matrix.one_mulVec]
      exact eLin.symm_apply_apply v
  obtain ⟨P, hP⟩ := hP_unit
  -- Step 6: verify intertwining `σ g * Pmat = Pmat * rhoPlusℂ g` on the 5 generators
  have hint_gen : ∀ (A B : Matrix (Fin 4) (Fin 4) ℂ),
      (∀ k : Fin 4, A *ᵥ e k = ∑ j : Fin 4, B j k • e j) → A * Pmat = Pmat * B := by
    intro A B hcol
    ext i k
    have hk := congrFun (hcol k) i
    simp only [Matrix.mul_apply, Pmat, Matrix.of_apply, Matrix.mulVec, dotProduct,
      Finset.sum_apply, Pi.smul_apply, smul_eq_mul] at hk ⊢
    rw [hk]
    refine Finset.sum_congr rfl fun j _ => mul_comm _ _
  have hint_Z : σ Extraspecial32Plus.zElem * Pmat = Pmat * rhoPlusℂ Extraspecial32Plus.zElem := by
    have hzR : rhoPlusℂ Extraspecial32Plus.zElem = -(1 : Matrix (Fin 4) (Fin 4) ℂ) := by
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [rhoPlusℂ, rhoPlusSO4, rhoPlusRealFun, Extraspecial32Plus.zElem, signCoeff_one,
          powZMod2_zero]
    rw [hzR]
    apply hint_gen
    intro k
    match k with
    | ⟨0, _⟩ => simpa [Fin.sum_univ_four] using he_Z 0
    | ⟨1, _⟩ => simpa [Fin.sum_univ_four] using he_Z 1
    | ⟨2, _⟩ => simpa [Fin.sum_univ_four] using he_Z 2
    | ⟨3, _⟩ => simpa [Fin.sum_univ_four] using he_Z 3
  have hint_s1 : σ Extraspecial32Plus.s1 * Pmat = Pmat * rhoPlusℂ Extraspecial32Plus.s1 := by
    rw [rhoPlusℂ_s1]
    apply hint_gen
    intro k
    match k with
    | ⟨0, _⟩ => simpa [Z1R, Fin.sum_univ_four] using he_Z1_0
    | ⟨1, _⟩ => simpa [Z1R, Fin.sum_univ_four] using he_Z1_1
    | ⟨2, _⟩ => simpa [Z1R, Fin.sum_univ_four] using he_Z1_2
    | ⟨3, _⟩ => simpa [Z1R, Fin.sum_univ_four] using he_Z1_3
  have hint_s2 : σ Extraspecial32Plus.s2 * Pmat = Pmat * rhoPlusℂ Extraspecial32Plus.s2 := by
    rw [rhoPlusℂ_s2]
    apply hint_gen
    intro k
    match k with
    | ⟨0, _⟩ => simpa [Z2R, Fin.sum_univ_four] using he_Z2_0
    | ⟨1, _⟩ => simpa [Z2R, Fin.sum_univ_four] using he_Z2_1
    | ⟨2, _⟩ => simpa [Z2R, Fin.sum_univ_four] using he_Z2_2
    | ⟨3, _⟩ => simpa [Z2R, Fin.sum_univ_four] using he_Z2_3
  have hint_t1 : σ Extraspecial32Plus.t1 * Pmat = Pmat * rhoPlusℂ Extraspecial32Plus.t1 := by
    rw [rhoPlusℂ_t1]
    apply hint_gen
    intro k
    match k with
    | ⟨0, _⟩ => simp [X1R, Fin.sum_univ_four, e, X1]
    | ⟨1, _⟩ =>
      simp [X1R, Fin.sum_univ_four, e, X1, Matrix.mulVec_mulVec]
    | ⟨2, _⟩ =>
      simp [X1R, Fin.sum_univ_four, e, X1, Matrix.mulVec_mulVec, hX1_sq]
    | ⟨3, _⟩ =>
      simp [X1R, Fin.sum_univ_four, e, X1, Matrix.mulVec_mulVec, ← Matrix.mul_assoc, hX1_sq]
  have hint_t2 : σ Extraspecial32Plus.t2 * Pmat = Pmat * rhoPlusℂ Extraspecial32Plus.t2 := by
    rw [rhoPlusℂ_t2]
    apply hint_gen
    intro k
    match k with
    | ⟨0, _⟩ => simp [X2R, Fin.sum_univ_four, e, X2]
    | ⟨1, _⟩ =>
      simp [X2R, Fin.sum_univ_four, e, X2, Matrix.mulVec_mulVec, hX2_sq]
    | ⟨2, _⟩ =>
      simp [X2R, Fin.sum_univ_four, e, X2, Matrix.mulVec_mulVec, ← hX1X2]
    | ⟨3, _⟩ =>
      simp [X2R, Fin.sum_univ_four, e]
      change (X2 * (X1 * X2)) *ᵥ u = X1 *ᵥ u
      rw [← Matrix.mul_assoc, ← hX1X2, Matrix.mul_assoc, hX2_sq, Matrix.mul_one]
  -- Step 7: extend intertwining to EVERY `g : Extraspecial32Plus`
  have hint_pow : ∀ (x : Extraspecial32Plus) (u : ZMod 2),
      σ x * Pmat = Pmat * rhoPlusℂ x →
      σ (powZMod2 x u) * Pmat = Pmat * rhoPlusℂ (powZMod2 x u) := by
    intro x u hx
    rcases zmod2_cases u with rfl | rfl
    · simp [powZMod2_zero]
    · rw [powZMod2_one]; exact hx
  have hint_mul : ∀ x y : Extraspecial32Plus,
      σ x * Pmat = Pmat * rhoPlusℂ x →
      σ y * Pmat = Pmat * rhoPlusℂ y →
      σ (x * y) * Pmat = Pmat * rhoPlusℂ (x * y) := by
    intro x y hx hy
    rw [map_mul, map_mul, Matrix.mul_assoc, hy, ← Matrix.mul_assoc, hx, Matrix.mul_assoc]
  have hgen_decomp : ∀ g : Extraspecial32Plus,
      g = powZMod2 Extraspecial32Plus.zElem g.z *
          powZMod2 Extraspecial32Plus.t1 g.b *
          powZMod2 Extraspecial32Plus.s1 g.a *
          powZMod2 Extraspecial32Plus.t2 g.d *
          powZMod2 Extraspecial32Plus.s2 g.c := by
    decide
  refine ⟨P, fun g => ?_⟩
  have hint_g : σ g * P.1 = P.1 * rhoPlusℂ g := by
    rw [hP, hgen_decomp g]
    exact hint_mul _ _
      (hint_mul _ _
        (hint_mul _ _
          (hint_mul _ _ (hint_pow _ g.z hint_Z) (hint_pow _ g.b hint_t1))
          (hint_pow _ g.a hint_s1))
        (hint_pow _ g.d hint_t2))
      (hint_pow _ g.c hint_s2)
  have hmul := congrArg (fun X => X * P⁻¹.1) hint_g
  have hPinv : P.1 * P⁻¹.1 = 1 := by simp
  simpa only [Matrix.mul_assoc, hPinv, Matrix.mul_one] using hmul

/-- **UNIVERSAL `Sp(4, ℂ)` / `Sp(2)` OBSTRUCTION FOR `2^{1+4}_+` (REPRESENTATION-INDEPENDENT).**
EVERY homomorphism `σ : 2^{1+4}_+ →* M₄(ℂ)` preserving the symplectic form `Ω₄` (in particular
EVERY homomorphism `2^{1+4}_+ →* Sp(2)`) kills `zElem` and has ABELIAN image — ZERO faithful or
non-abelian `Sp(2)` representations of `2^{1+4}_+` exist! -/
theorem extraspecial32Plus_no_nonabelian_sp4
    (σ : Extraspecial32Plus →* Matrix (Fin 4) (Fin 4) ℂ)
    (hsp : ∀ g : Extraspecial32Plus, (σ g)ᵀ * Ω₄ * σ g = Ω₄) :
    σ Extraspecial32Plus.zElem = 1 ∧
    (∀ g h : Extraspecial32Plus, σ g * σ h = σ h * σ g) ∧
    ¬ Function.Injective σ := by
  have hz : σ Extraspecial32Plus.zElem = 1 := by
    by_contra hne
    obtain ⟨P, hP⟩ := extraspecial32Plus_stone_von_neumann σ hne
    apply rhoPlus_no_conjugation_into_sp4 P
    intro g
    rw [← hP g]
    exact hsp g
  refine ⟨hz, fun g h => ?_, fun hinj => Extraspecial32Plus.zElem_ne_one (hinj (by rw [hz, map_one]))⟩
  obtain ⟨k, hk⟩ := Extraspecial32Plus.commutator_mem_zpowers g h
  have hσc : σ (g * h * g⁻¹ * h⁻¹) = 1 := by
    have hpow : ∀ m : ℤ, σ (Extraspecial32Plus.zElem ^ m) = 1 := by
      intro m
      have hzm : Extraspecial32Plus.zElem ^ m = 1 ∨ Extraspecial32Plus.zElem ^ m = Extraspecial32Plus.zElem := by
        rcases Int.even_or_odd m with ⟨r, rfl⟩ | ⟨r, rfl⟩
        · left
          rw [show r + r = 2 * r by ring, zpow_mul, zpow_ofNat, Extraspecial32Plus.zElem_sq, one_zpow]
        · right
          rw [zpow_add, zpow_mul, zpow_ofNat, Extraspecial32Plus.zElem_sq, one_zpow, one_mul, zpow_one]
      rcases hzm with h1 | h2
      · rw [h1, map_one]
      · rw [h2, hz]
    rw [← hk]
    exact hpow k
  have h1 := congrArg (fun X => X * σ h * σ g) hσc
  simp only [map_mul, Matrix.one_mul, Matrix.mul_assoc] at h1
  have hinv_h : σ h⁻¹ * σ h = 1 := by rw [← map_mul, inv_mul_cancel, map_one]
  have hinv_g : σ g⁻¹ * σ g = 1 := by rw [← map_mul, inv_mul_cancel, map_one]
  rw [← Matrix.mul_assoc (σ h⁻¹), hinv_h, Matrix.one_mul, hinv_g, Matrix.mul_one] at h1
  exact h1

/-- Direct `Sp(2)` subgroup specialization of `extraspecial32Plus_no_nonabelian_sp4`:
EVERY homomorphism `2^{1+4}_+ →* Sp2Subgroup` kills `zElem`, has abelian image, and is NOT injective. -/
theorem extraspecial32Plus_no_nonabelian_sp2 (σ : Extraspecial32Plus →* Sp2Subgroup) :
    σ Extraspecial32Plus.zElem = 1 ∧
    (∀ g h : Extraspecial32Plus, σ g * σ h = σ h * σ g) ∧
    ¬ Function.Injective σ := by
  let σM : Extraspecial32Plus →* Matrix (Fin 4) (Fin 4) ℂ :=
    ((Matrix.specialUnitaryGroup (Fin 4) ℂ).subtype.comp Sp2Subgroup.subtype).comp σ
  have hsp : ∀ g : Extraspecial32Plus, (σM g)ᵀ * Ω₄ * σM g = Ω₄ := fun g => (σ g).2
  have h := extraspecial32Plus_no_nonabelian_sp4 σM hsp
  refine ⟨Subtype.ext (Subtype.ext h.1),
    fun g h' => Subtype.ext (Subtype.ext (h.2.1 g h')),
    fun hinj => ?_⟩
  exact h.2.2 (fun a b hab => hinj (Subtype.ext (Subtype.ext hab)))

/-! ### 5B. Universal Real Representation Obstruction for `2^{1+4}_-` in Every Dimension `n < 8` -/

/-- **UNIVERSAL REAL OBSTRUCTION FOR `2^{1+4}_-` IN EVERY DIMENSION `n < 8` (`GLₙ(ℝ)`, `O(n)`, `SO(n)`).**
For EVERY `n < 8` (in particular `n = 4`) and EVERY homomorphism `σ : 2^{1+4}_- →* Mₙ(ℝ)`,
`σ zElem = 1` and the image of `σ` is ABELIAN — ZERO faithful or non-abelian real representations
of `2^{1+4}_-` exist in dimension `< 8` (and in particular ZERO in `SO(4)` or `O(4)`)! -/
theorem extraspecial32Minus_no_nonabelian_real_lt_eight {n : ℕ} (hn : n < 8)
    (σ : Extraspecial32Minus →* Matrix (Fin n) (Fin n) ℝ) :
    σ Extraspecial32Minus.zElem = 1 ∧
    (∀ g h : Extraspecial32Minus, σ g * σ h = σ h * σ g) ∧
    ¬ Function.Injective σ := by
  have hz : σ Extraspecial32Minus.zElem = 1 := by
    by_contra hne
    let Z := σ Extraspecial32Minus.zElem
    let A := σ Extraspecial32Minus.qi
    let B := σ Extraspecial32Minus.qj
    let C := σ Extraspecial32Minus.s2
    let D := σ Extraspecial32Minus.t2
    have hZ2 : Z * Z = 1 := by
      rw [← map_mul]; change σ (Extraspecial32Minus.zElem ^ 2) = 1
      rw [Extraspecial32Minus.zElem_sq, map_one]
    have hA2 : A * A = Z := by
      rw [← map_mul]; change σ (Extraspecial32Minus.qi ^ 2) = Z; rw [Extraspecial32Minus.qi_sq]
    have hB2 : B * B = Z := by
      rw [← map_mul]; change σ (Extraspecial32Minus.qj ^ 2) = Z; rw [Extraspecial32Minus.qj_sq]
    have hC2 : C * C = 1 := by rw [← map_mul]; exact map_one σ
    have hD2 : D * D = 1 := by rw [← map_mul]; exact map_one σ
    have hZ_comm : ∀ g : Extraspecial32Minus, Z * σ g = σ g * Z := by
      intro g; rw [← map_mul, ← map_mul]; congr 1
      ext <;> simp [Extraspecial32Minus.zElem, add_comm]
    have hZ_A : Z * A = A * Z := hZ_comm _
    have hZ_B : Z * B = B * Z := hZ_comm _
    have hZ_C : Z * C = C * Z := hZ_comm _
    have hZ_D : Z * D = D * Z := hZ_comm _
    have hAB : A * B = Z * (B * A) := by rw [← map_mul, ← map_mul, ← map_mul]; congr 1
    have hCD : C * D = Z * (D * C) := by rw [← map_mul, ← map_mul, ← map_mul]; congr 1
    have hAC : A * C = C * A := by rw [← map_mul, ← map_mul]; congr 1
    have hBC : B * C = C * B := by rw [← map_mul, ← map_mul]; congr 1
    have hAD : A * D = D * A := by rw [← map_mul, ← map_mul]; congr 1
    have hBD : B * D = D * B := by rw [← map_mul, ← map_mul]; congr 1
    -- Step 1: find nonzero `v0` with `Z *ᵥ v0 = -v0`
    have hv0_ex : ∃ v0 : Fin n → ℝ, v0 ≠ 0 ∧ Z *ᵥ v0 = -v0 := by
      have hcol : ∃ j : Fin n, Z *ᵥ Pi.single j 1 ≠ Pi.single j 1 := by
        by_contra hall
        push Not at hall
        apply hne
        ext i j
        have hj := congrFun (hall j) i
        simpa [Matrix.mulVec_single, Matrix.one_apply, Pi.single_apply, eq_comm] using hj
      obtain ⟨j, hj⟩ := hcol
      refine ⟨Pi.single j 1 - Z *ᵥ Pi.single j 1, sub_ne_zero.mpr hj.symm, ?_⟩
      rw [Matrix.mulVec_sub, Matrix.mulVec_mulVec, hZ2, Matrix.one_mulVec]
      abel
    obtain ⟨v0, hv0_ne, hv0_Z⟩ := hv0_ex
    -- Step 2: refine to nonzero `u` with `Z *ᵥ u = -u` and `C *ᵥ u = u`
    have hu_ex : ∃ u : Fin n → ℝ, u ≠ 0 ∧ Z *ᵥ u = -u ∧ C *ᵥ u = u := by
      by_cases hpos : v0 + C *ᵥ v0 ≠ 0
      · refine ⟨v0 + C *ᵥ v0, hpos, ?_, ?_⟩
        · rw [Matrix.mulVec_add, Matrix.mulVec_mulVec, hZ_C, ← Matrix.mulVec_mulVec, hv0_Z,
            Matrix.mulVec_neg, neg_add]
        · rw [Matrix.mulVec_add, Matrix.mulVec_mulVec, hC2, Matrix.one_mulVec, add_comm]
      · push Not at hpos
        have hneg : v0 - C *ᵥ v0 ≠ 0 := by
          intro h0
          have h2 : (2 : ℝ) • v0 = 0 := by
            have : (v0 + C *ᵥ v0) + (v0 - C *ᵥ v0) = 0 := by rw [hpos, h0, add_zero]
            simpa [two_smul, add_sub_cancel] using this
          exact hv0_ne ((smul_eq_zero.mp h2).resolve_left (by norm_num))
        have hZv_sub : Z *ᵥ (v0 - C *ᵥ v0) = -(v0 - C *ᵥ v0) := by
          rw [Matrix.mulVec_sub, Matrix.mulVec_mulVec, hZ_C, ← Matrix.mulVec_mulVec, hv0_Z,
            Matrix.mulVec_neg, neg_sub, sub_neg_eq_add, neg_add_eq_sub]
        refine ⟨D *ᵥ (v0 - C *ᵥ v0), ?_, ?_, ?_⟩
        · intro h0
          apply hneg
          calc v0 - C *ᵥ v0 = (D * D) *ᵥ (v0 - C *ᵥ v0) := by rw [hD2, Matrix.one_mulVec]
            _ = D *ᵥ (D *ᵥ (v0 - C *ᵥ v0)) := by rw [Matrix.mulVec_mulVec]
            _ = 0 := by rw [h0, Matrix.mulVec_zero]
        · rw [Matrix.mulVec_mulVec, hZ_D, ← Matrix.mulVec_mulVec, hZv_sub, Matrix.mulVec_neg]
        · have hC_sub : C *ᵥ (v0 - C *ᵥ v0) = -(v0 - C *ᵥ v0) := by
            rw [Matrix.mulVec_sub, Matrix.mulVec_mulVec, hC2, Matrix.one_mulVec, neg_sub]
          rw [Matrix.mulVec_mulVec, hCD, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, hC_sub,
            Matrix.mulVec_neg, Matrix.mulVec_neg, Matrix.mulVec_mulVec, hZ_D,
            ← Matrix.mulVec_mulVec, hZv_sub, Matrix.mulVec_neg, neg_neg]
    obtain ⟨u, hu_ne, hu_Z, hu_C⟩ := hu_ex
    -- Step 3: prove the quaternion linear-independence lemma on `{u, A u, B u, AB u}`
    have hquat_indep : ∀ (p0 p1 p2 p3 : ℝ),
        p0 • u + p1 • (A *ᵥ u) + p2 • (B *ᵥ u) + p3 • ((A * B) *ᵥ u) = 0 →
        p0 = 0 ∧ p1 = 0 ∧ p2 = 0 ∧ p3 = 0 := by
      intro p0 p1 p2 p3 hlin
      have hAu : A *ᵥ (A *ᵥ u) = -u := by rw [Matrix.mulVec_mulVec, hA2, hu_Z]
      have hBu : B *ᵥ (B *ᵥ u) = -u := by rw [Matrix.mulVec_mulVec, hB2, hu_Z]
      have hBA_eq : B * A = Z * (A * B) := by
        calc B * A = (Z * Z) * (B * A) := by rw [hZ2, Matrix.one_mul]
          _ = Z * (Z * (B * A)) := by simp [Matrix.mul_assoc]
          _ = Z * (A * B) := by rw [← hAB]
      have hBAu : B *ᵥ (A *ᵥ u) = -((A * B) *ᵥ u) := by
        rw [Matrix.mulVec_mulVec, hBA_eq, ← Matrix.mul_assoc, hZ_A, Matrix.mul_assoc, hZ_B,
          ← Matrix.mul_assoc, ← Matrix.mulVec_mulVec, hu_Z, Matrix.mulVec_neg]
      have hAABu : A *ᵥ ((A * B) *ᵥ u) = -(B *ᵥ u) := by
        rw [Matrix.mulVec_mulVec, ← Matrix.mul_assoc, hA2, hZ_B, ← Matrix.mulVec_mulVec, hu_Z,
          Matrix.mulVec_neg]
      have hBABu : B *ᵥ ((A * B) *ᵥ u) = A *ᵥ u := by
        rw [Matrix.mulVec_mulVec, ← Matrix.mul_assoc]
        have h1 : B * A * B = A := by
          calc B * A * B = (Z * (A * B)) * B := by rw [hBA_eq]
            _ = Z * (A * (B * B)) := by simp [Matrix.mul_assoc]
            _ = Z * (A * Z) := by rw [hB2]
            _ = (Z * Z) * A := by rw [← hZ_A, ← Matrix.mul_assoc]
            _ = A := by rw [hZ2, Matrix.one_mul]
        rw [h1]
      have hABAu : (A * B) *ᵥ (A *ᵥ u) = B *ᵥ u := by
        rw [Matrix.mulVec_mulVec]
        have h1 : A * B * A = B := by
          calc A * B * A = (Z * (B * A)) * A := by rw [hAB]
            _ = Z * (B * (A * A)) := by simp [Matrix.mul_assoc]
            _ = Z * (B * Z) := by rw [hA2]
            _ = (Z * Z) * B := by rw [← hZ_B, ← Matrix.mul_assoc]
            _ = B := by rw [hZ2, Matrix.one_mul]
        rw [h1]
      have hABBu : (A * B) *ᵥ (B *ᵥ u) = -(A *ᵥ u) := by
        rw [Matrix.mulVec_mulVec, Matrix.mul_assoc, hB2, ← Matrix.mulVec_mulVec, hu_Z,
          Matrix.mulVec_neg]
      have hABABu : (A * B) *ᵥ ((A * B) *ᵥ u) = -u := by
        rw [Matrix.mulVec_mulVec]
        have h1 : (A * B) * (A * B) = Z := by
          calc (A * B) * (A * B) = A * (B * A) * B := by simp [Matrix.mul_assoc]
            _ = A * (Z * (A * B)) * B := by rw [hBA_eq]
            _ = (A * Z) * (A * (B * B)) := by simp [Matrix.mul_assoc]
            _ = (Z * A) * (A * (B * B)) := by rw [← hZ_A]
            _ = Z * ((A * A) * (B * B)) := by simp [Matrix.mul_assoc]
            _ = Z * (Z * Z) := by rw [hA2, hB2]
            _ = Z := by rw [hZ2, Matrix.mul_one]
        rw [h1, hu_Z]
      -- Apply conjugate quaternion operator `v ↦ p0 v - p1 A v - p2 B v - p3 AB v` to `hlin`
      let conjOp : (Fin n → ℝ) → (Fin n → ℝ) :=
        fun v => p0 • v - p1 • (A *ᵥ v) - p2 • (B *ᵥ v) - p3 • ((A * B) *ᵥ v)
      have hconj0 : conjOp (p0 • u + p1 • (A *ᵥ u) + p2 • (B *ᵥ u) + p3 • ((A * B) *ᵥ u)) = 0 := by
        rw [hlin]
        simp [conjOp]
      have hnorm : (p0 ^ 2 + p1 ^ 2 + p2 ^ 2 + p3 ^ 2) • u = 0 := by
        ext i
        have hi := congrFun hconj0 i
        have hAui := congrFun hAu i
        have hBui := congrFun hBu i
        have hBAui := congrFun hBAu i
        have hAABui := congrFun hAABu i
        have hBABui := congrFun hBABu i
        have hABAui := congrFun hABAu i
        have hABBui := congrFun hABBu i
        have hABABui := congrFun hABABu i
        have hAB_eq : ((A * B) *ᵥ u) i = (A *ᵥ (B *ᵥ u)) i := by rw [Matrix.mulVec_mulVec]
        simp only [conjOp, Matrix.mulVec_add, Matrix.mulVec_smul, Pi.sub_apply, Pi.add_apply,
          Pi.smul_apply, smul_eq_mul, Pi.zero_apply, Pi.neg_apply] at hi hAui hBui hBAui hAABui hBABui hABAui hABBui hABABui ⊢
        rw [hAui, hBui, hBAui, hAABui, hBABui, hABAui, hABBui, hABABui, ← hAB_eq] at hi
        linarith
      have hsq0 : p0 ^ 2 + p1 ^ 2 + p2 ^ 2 + p3 ^ 2 = 0 :=
        (smul_eq_zero.mp hnorm).resolve_right hu_ne
      exact ⟨by nlinarith, by nlinarith, by nlinarith, by nlinarith⟩
    -- Step 4: the 8 vectors `{u, Au, Bu, ABu, Du, ADu, BDu, ABDu}` are `ℝ`-linearly independent
    let vec : Fin 8 → (Fin n → ℝ) := fun k =>
      match k with
      | ⟨0, _⟩ => u
      | ⟨1, _⟩ => A *ᵥ u
      | ⟨2, _⟩ => B *ᵥ u
      | ⟨3, _⟩ => (A * B) *ᵥ u
      | ⟨4, _⟩ => D *ᵥ u
      | ⟨5, _⟩ => (A * D) *ᵥ u
      | ⟨6, _⟩ => (B * D) *ᵥ u
      | ⟨7, _⟩ => (A * B * D) *ᵥ u
    have hli : LinearIndependent ℝ vec := by
      rw [Fintype.linearIndependent_iff]
      intro c hc
      let x : Fin n → ℝ := c 0 • u + c 1 • (A *ᵥ u) + c 2 • (B *ᵥ u) + c 3 • ((A * B) *ᵥ u)
      let y : Fin n → ℝ := c 4 • u + c 5 • (A *ᵥ u) + c 6 • (B *ᵥ u) + c 7 • ((A * B) *ᵥ u)
      have hxy : x + D *ᵥ y = 0 := by
        have hsum : ∑ k : Fin 8, c k • vec k = x + D *ᵥ y := by
          simp only [Fin.sum_univ_eight, vec, x, y, Matrix.mulVec_add, Matrix.mulVec_smul]
          have hADu : (A * D) *ᵥ u = D *ᵥ (A *ᵥ u) := by rw [hAD, Matrix.mulVec_mulVec]
          have hBDu : (B * D) *ᵥ u = D *ᵥ (B *ᵥ u) := by rw [hBD, Matrix.mulVec_mulVec]
          have hABDu : (A * B * D) *ᵥ u = D *ᵥ ((A * B) *ᵥ u) := by
            have h1 : A * B * D = D * (A * B) := by
              calc A * B * D = A * (B * D) := by simp [Matrix.mul_assoc]
                _ = A * (D * B) := by rw [hBD]
                _ = (A * D) * B := by simp [Matrix.mul_assoc]
                _ = (D * A) * B := by rw [hAD]
                _ = D * (A * B) := by simp [Matrix.mul_assoc]
            rw [h1, Matrix.mulVec_mulVec]
          rw [hADu, hBDu, hABDu]
          abel
        rw [← hsum]; exact hc
      have hCx : C *ᵥ x = x := by
        dsimp only [x]
        rw [Matrix.mulVec_add, Matrix.mulVec_add, Matrix.mulVec_add,
          Matrix.mulVec_smul, Matrix.mulVec_smul, Matrix.mulVec_smul, Matrix.mulVec_smul,
          hu_C, Matrix.mulVec_mulVec, ← hAC, ← Matrix.mulVec_mulVec, hu_C,
          Matrix.mulVec_mulVec, ← hBC, ← Matrix.mulVec_mulVec, hu_C,
          Matrix.mulVec_mulVec, ← Matrix.mul_assoc, ← hAC, Matrix.mul_assoc, ← hBC,
          ← Matrix.mul_assoc, ← Matrix.mulVec_mulVec, hu_C]
      have hCy : C *ᵥ y = y := by
        dsimp only [y]
        rw [Matrix.mulVec_add, Matrix.mulVec_add, Matrix.mulVec_add,
          Matrix.mulVec_smul, Matrix.mulVec_smul, Matrix.mulVec_smul, Matrix.mulVec_smul,
          hu_C, Matrix.mulVec_mulVec, ← hAC, ← Matrix.mulVec_mulVec, hu_C,
          Matrix.mulVec_mulVec, ← hBC, ← Matrix.mulVec_mulVec, hu_C,
          Matrix.mulVec_mulVec, ← Matrix.mul_assoc, ← hAC, Matrix.mul_assoc, ← hBC,
          ← Matrix.mul_assoc, ← Matrix.mulVec_mulVec, hu_C]
      have hZy : Z *ᵥ y = -y := by
        dsimp only [y]
        rw [Matrix.mulVec_add, Matrix.mulVec_add, Matrix.mulVec_add,
          Matrix.mulVec_smul, Matrix.mulVec_smul, Matrix.mulVec_smul, Matrix.mulVec_smul,
          hu_Z, Matrix.mulVec_mulVec, hZ_A, ← Matrix.mulVec_mulVec, hu_Z,
          Matrix.mulVec_mulVec, hZ_B, ← Matrix.mulVec_mulVec, hu_Z,
          Matrix.mulVec_mulVec, ← Matrix.mul_assoc, hZ_A, Matrix.mul_assoc, hZ_B,
          ← Matrix.mul_assoc, ← Matrix.mulVec_mulVec, hu_Z,
          Matrix.mulVec_neg, Matrix.mulVec_neg, Matrix.mulVec_neg]
        simp only [smul_neg]
        abel
      have hCDy : C *ᵥ (D *ᵥ y) = -(D *ᵥ y) := by
        rw [Matrix.mulVec_mulVec, hCD, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, hCy,
          Matrix.mulVec_mulVec, hZ_D, ← Matrix.mulVec_mulVec, hZy, Matrix.mulVec_neg]
      have hxy' : x - D *ᵥ y = 0 := by
        have h := congrArg C.mulVec hxy
        rw [Matrix.mulVec_add, hCx, hCDy, Matrix.mulVec_zero] at h
        simpa [sub_eq_add_neg] using h
      have hx0 : x = 0 := by
        have h2 : (2 : ℝ) • x = 0 := by
          have : (x + D *ᵥ y) + (x - D *ᵥ y) = 0 := by rw [hxy, hxy', add_zero]
          simpa [two_smul, add_sub_cancel] using this
        exact (smul_eq_zero.mp h2).resolve_left (by norm_num)
      have hy0 : y = 0 := by
        have hDy : D *ᵥ y = 0 := by
          rw [hx0, zero_add] at hxy; exact hxy
        calc y = (D * D) *ᵥ y := by rw [hD2, Matrix.one_mulVec]
          _ = D *ᵥ (D *ᵥ y) := by rw [Matrix.mulVec_mulVec]
          _ = 0 := by rw [hDy, Matrix.mulVec_zero]
      obtain ⟨hc0, hc1, hc2, hc3⟩ := hquat_indep (c 0) (c 1) (c 2) (c 3) hx0
      obtain ⟨hc4, hc5, hc6, hc7⟩ := hquat_indep (c 4) (c 5) (c 6) (c 7) hy0
      intro k
      fin_cases k <;> assumption
    have hcard : Fintype.card (Fin 8) ≤ Module.finrank ℝ (Fin n → ℝ) :=
      hli.fintype_card_le_finrank
    simp only [Fintype.card_fin, Module.finrank_pi] at hcard
    omega
  refine ⟨hz, fun g h => ?_, fun hinj => Extraspecial32Minus.zElem_ne_one (hinj (by rw [hz, map_one]))⟩
  obtain ⟨k, hk⟩ := Extraspecial32Minus.commutator_mem_zpowers g h
  have hσc : σ (g * h * g⁻¹ * h⁻¹) = 1 := by
    have hpow : ∀ m : ℤ, σ (Extraspecial32Minus.zElem ^ m) = 1 := by
      intro m
      have hzm : Extraspecial32Minus.zElem ^ m = 1 ∨
          Extraspecial32Minus.zElem ^ m = Extraspecial32Minus.zElem := by
        rcases Int.even_or_odd m with ⟨r, rfl⟩ | ⟨r, rfl⟩
        · left
          rw [show r + r = 2 * r by ring, zpow_mul, zpow_ofNat, Extraspecial32Minus.zElem_sq, one_zpow]
        · right
          rw [zpow_add, zpow_mul, zpow_ofNat, Extraspecial32Minus.zElem_sq, one_zpow, one_mul, zpow_one]
      rcases hzm with h1 | h2
      · rw [h1, map_one]
      · rw [h2, hz]
    rw [← hk]
    exact hpow k
  have h1 := congrArg (fun X => X * σ h * σ g) hσc
  simp only [map_mul, Matrix.one_mul, Matrix.mul_assoc] at h1
  have hinv_h : σ h⁻¹ * σ h = 1 := by rw [← map_mul, inv_mul_cancel, map_one]
  have hinv_g : σ g⁻¹ * σ g = 1 := by rw [← map_mul, inv_mul_cancel, map_one]
  rw [← Matrix.mul_assoc (σ h⁻¹), hinv_h, Matrix.one_mul, hinv_g, Matrix.mul_one] at h1
  exact h1

/-- Direct `SO(4)` specialization of `extraspecial32Minus_no_nonabelian_real_lt_eight`:
EVERY homomorphism `2^{1+4}_- →* SO(4)` has abelian image and is NOT injective. -/
theorem extraspecial32Minus_no_nonabelian_so4
    (σ : Extraspecial32Minus →* Matrix.specialOrthogonalGroup (Fin 4) ℝ) :
    σ Extraspecial32Minus.zElem = 1 ∧
    (∀ g h : Extraspecial32Minus, σ g * σ h = σ h * σ g) ∧
    ¬ Function.Injective σ := by
  let σM : Extraspecial32Minus →* Matrix (Fin 4) (Fin 4) ℝ :=
    (Matrix.specialOrthogonalGroup (Fin 4) ℝ).subtype.comp σ
  have h := extraspecial32Minus_no_nonabelian_real_lt_eight (by norm_num : 4 < 8) σM
  refine ⟨Subtype.ext h.1, fun g h' => Subtype.ext (h.2.1 g h'), fun hinj => ?_⟩
  exact h.2.2 (fun a b hab => hinj (Subtype.ext hab))

/-! ### 5C. Sharpness of the `n < 8` Bound: Explicit Faithful `SO(8)` Realification of `2^{1+4}_-` -/

noncomputable section RealifySO8

/-- Realification `M₄(ℂ) → M₈(ℝ)` sending `A + i B ↦ [[A, -B], [B, A]]` on `Fin 8 = {0..3} ⊔ {4..7}`. -/
def realifyℂ4 (M : Matrix (Fin 4) (Fin 4) ℂ) : Matrix (Fin 8) (Fin 8) ℝ :=
  Matrix.of fun i j =>
    if hi : i.val < 4 then
      if hj : j.val < 4 then (M ⟨i.val, hi⟩ ⟨j.val, hj⟩).re
      else -(M ⟨i.val, hi⟩ ⟨j.val - 4, by omega⟩).im
    else
      if hj : j.val < 4 then (M ⟨i.val - 4, by omega⟩ ⟨j.val, hj⟩).im
      else (M ⟨i.val - 4, by omega⟩ ⟨j.val - 4, by omega⟩).re

private lemma sum_fin8_split (f : Fin 8 → ℝ) :
    ∑ k : Fin 8, f k =
      (∑ k : Fin 4, f ⟨k.val, by omega⟩) + (∑ k : Fin 4, f ⟨k.val + 4, by omega⟩) := by
  simp [Fin.sum_univ_eight, Fin.sum_univ_four]
  ring

theorem realifyℂ4_one : realifyℂ4 1 = 1 := by
  ext i j
  by_cases hi : i.val < 4 <;> by_cases hj : j.val < 4
  · simp only [realifyℂ4, Matrix.of_apply, hi, hj, ↓reduceDIte, Matrix.one_apply]
    by_cases hij : i = j
    · subst hij; simp
    · have hne : (⟨i.val, hi⟩ : Fin 4) ≠ ⟨j.val, hj⟩ := fun h =>
        hij (Fin.ext (Fin.mk.inj h))
      simp [hij, hne]
  · have hij : i ≠ j := fun h => hj (h ▸ hi)
    simp only [realifyℂ4, Matrix.of_apply, hi, hj, ↓reduceDIte, Matrix.one_apply, hij, ↓reduceIte]
    split_ifs <;> simp
  · have hij : i ≠ j := fun h => hi (h ▸ hj)
    simp only [realifyℂ4, Matrix.of_apply, hi, hj, ↓reduceDIte, Matrix.one_apply, hij, ↓reduceIte]
    split_ifs <;> simp
  · simp only [realifyℂ4, Matrix.of_apply, hi, hj, ↓reduceDIte, Matrix.one_apply]
    by_cases hij : i = j
    · subst hij; simp
    · have hne : (⟨i.val - 4, by omega⟩ : Fin 4) ≠ ⟨j.val - 4, by omega⟩ := fun h =>
        hij (Fin.ext (by have hv : i.val - 4 = j.val - 4 := Fin.mk.inj h; omega))
      simp [hij, hne]

theorem realifyℂ4_neg (M : Matrix (Fin 4) (Fin 4) ℂ) :
    realifyℂ4 (-M) = -realifyℂ4 M := by
  ext i j
  by_cases hi : i.val < 4 <;> by_cases hj : j.val < 4 <;>
    simp [realifyℂ4, hi, hj]

theorem realifyℂ4_mul (M N : Matrix (Fin 4) (Fin 4) ℂ) :
    realifyℂ4 (M * N) = realifyℂ4 M * realifyℂ4 N := by
  ext i j
  rw [Matrix.mul_apply, sum_fin8_split]
  have hge : ∀ k : Fin 4, ¬ (k.val + 4 < 4) := fun k => by omega
  by_cases hi : i.val < 4 <;> by_cases hj : j.val < 4
  · simp only [realifyℂ4, Matrix.of_apply, hi, hj, ↓reduceDIte, Fin.is_lt, hge,
      add_tsub_cancel_right, Fin.eta, Matrix.mul_apply, Fin.sum_univ_four,
      Complex.add_re, Complex.mul_re]
    ring
  · simp only [realifyℂ4, Matrix.of_apply, hi, hj, ↓reduceDIte, Fin.is_lt, hge,
      add_tsub_cancel_right, Fin.eta, Matrix.mul_apply, Fin.sum_univ_four,
      Complex.add_im, Complex.mul_im]
    ring
  · simp only [realifyℂ4, Matrix.of_apply, hi, hj, ↓reduceDIte, Fin.is_lt, hge,
      add_tsub_cancel_right, Fin.eta, Matrix.mul_apply, Fin.sum_univ_four,
      Complex.add_im, Complex.mul_im]
    ring
  · simp only [realifyℂ4, Matrix.of_apply, hi, hj, ↓reduceDIte, Fin.is_lt, hge,
      add_tsub_cancel_right, Fin.eta, Matrix.mul_apply, Fin.sum_univ_four,
      Complex.add_re, Complex.mul_re]
    ring

theorem realifyℂ4_transpose (M : Matrix (Fin 4) (Fin 4) ℂ) :
    (realifyℂ4 M)ᵀ = realifyℂ4 Mᴴ := by
  ext i j
  by_cases hi : i.val < 4 <;> by_cases hj : j.val < 4 <;>
    simp [realifyℂ4, hi, hj, Matrix.conjTranspose_apply]

theorem realifyℂ4_injective : Function.Injective realifyℂ4 := by
  intro M N hMN
  ext a b
  refine Complex.ext ?_ ?_
  · have hre := congrFun (congrFun hMN ⟨a.val, by omega⟩) ⟨b.val, by omega⟩
    simpa [realifyℂ4, a.isLt, b.isLt] using hre
  · have him := congrFun (congrFun hMN ⟨a.val + 4, by omega⟩) ⟨b.val, by omega⟩
    have ha4 : ¬ (a.val + 4 < 4) := by omega
    simpa [realifyℂ4, ha4, b.isLt] using him

private lemma realifyℂ4_mem_orthogonal {M : Matrix (Fin 4) (Fin 4) ℂ}
    (hM : M ∈ Matrix.unitaryGroup (Fin 4) ℂ) :
    realifyℂ4 M ∈ Matrix.orthogonalGroup (Fin 8) ℝ := by
  rw [Matrix.mem_orthogonalGroup_iff']
  have hU : Mᴴ * M = 1 := (Matrix.mem_unitaryGroup_iff').mp hM
  rw [realifyℂ4_transpose, ← realifyℂ4_mul, hU, realifyℂ4_one]

private lemma det_four_swaps (a b c d e f g h : Fin 8)
    (hab : a ≠ b) (hcd : c ≠ d) (hef : e ≠ f) (hgh : g ≠ h) :
    ((1 : Matrix (Fin 8) (Fin 8) ℝ).submatrix
      (Equiv.swap a b * Equiv.swap c d * Equiv.swap e f * Equiv.swap g h) id).det = 1 := by
  rw [Matrix.det_permute, Matrix.det_one, mul_one, map_mul, map_mul, map_mul,
    Equiv.Perm.sign_swap hab, Equiv.Perm.sign_swap hcd,
    Equiv.Perm.sign_swap hef, Equiv.Perm.sign_swap hgh]
  norm_num

private lemma realifyℂ4_neg_one_mem_SO8 :
    realifyℂ4 (-(1 : Matrix (Fin 4) (Fin 4) ℂ)) ∈ Matrix.specialOrthogonalGroup (Fin 8) ℝ := by
  rw [realifyℂ4_neg, realifyℂ4_one, Matrix.mem_specialOrthogonalGroup_iff]
  refine ⟨by rw [Matrix.mem_orthogonalGroup_iff']; simp, ?_⟩
  rw [Matrix.det_neg, Fintype.card_fin, Matrix.det_one]
  norm_num

private lemma realifyℂ4_QIC_mem_SO8 :
    realifyℂ4 QIC ∈ Matrix.specialOrthogonalGroup (Fin 8) ℝ := by
  rw [Matrix.mem_specialOrthogonalGroup_iff]
  refine ⟨realifyℂ4_mem_orthogonal ((Matrix.mem_specialUnitaryGroup_iff.mp QIC_mem_Sp2.1).1), ?_⟩
  let σ : Equiv.Perm (Fin 8) :=
    Equiv.swap 0 4 * Equiv.swap 1 5 * Equiv.swap 2 6 * Equiv.swap 3 7
  let d : Fin 8 → ℝ := ![-1, -1, 1, 1, 1, 1, -1, -1]
  have hEq : realifyℂ4 QIC = Matrix.diagonal d * (1 : Matrix (Fin 8) (Fin 8) ℝ).submatrix σ id := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [realifyℂ4, QIC, d, σ, Matrix.diagonal_mul, Matrix.submatrix_apply, Matrix.one_apply,
        Equiv.Perm.coe_mul, Function.comp_apply, Equiv.swap_apply_def]
  rw [hEq, Matrix.det_mul, Matrix.det_diagonal,
    det_four_swaps 0 4 1 5 2 6 3 7 (by decide) (by decide) (by decide) (by decide), mul_one]
  simp [d, Fin.prod_univ_eight]

private lemma realifyℂ4_QJC_mem_SO8 :
    realifyℂ4 QJC ∈ Matrix.specialOrthogonalGroup (Fin 8) ℝ := by
  rw [Matrix.mem_specialOrthogonalGroup_iff]
  refine ⟨realifyℂ4_mem_orthogonal ((Matrix.mem_specialUnitaryGroup_iff.mp QJC_mem_Sp2.1).1), ?_⟩
  let σ : Equiv.Perm (Fin 8) :=
    Equiv.swap 0 2 * Equiv.swap 1 3 * Equiv.swap 4 6 * Equiv.swap 5 7
  let d : Fin 8 → ℝ := ![1, 1, -1, -1, 1, 1, -1, -1]
  have hEq : realifyℂ4 QJC = Matrix.diagonal d * (1 : Matrix (Fin 8) (Fin 8) ℝ).submatrix σ id := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [realifyℂ4, QJC, Ω₄, d, σ, Matrix.diagonal_mul, Matrix.submatrix_apply, Matrix.one_apply,
        Equiv.Perm.coe_mul, Function.comp_apply, Equiv.swap_apply_def]
  rw [hEq, Matrix.det_mul, Matrix.det_diagonal,
    det_four_swaps 0 2 1 3 4 6 5 7 (by decide) (by decide) (by decide) (by decide), mul_one]
  simp [d, Fin.prod_univ_eight]

private lemma realifyℂ4_Z2C_mem_SO8 :
    realifyℂ4 Z2C ∈ Matrix.specialOrthogonalGroup (Fin 8) ℝ := by
  rw [Matrix.mem_specialOrthogonalGroup_iff]
  refine ⟨realifyℂ4_mem_orthogonal ((Matrix.mem_specialUnitaryGroup_iff.mp Z2C_mem_Sp2.1).1), ?_⟩
  let d : Fin 8 → ℝ := ![1, -1, 1, -1, 1, -1, 1, -1]
  have hEq : realifyℂ4 Z2C = Matrix.diagonal d := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [realifyℂ4, Z2C, d]
  rw [hEq, Matrix.det_diagonal]
  simp [d, Fin.prod_univ_eight]

private lemma realifyℂ4_X2C_mem_SO8 :
    realifyℂ4 X2C ∈ Matrix.specialOrthogonalGroup (Fin 8) ℝ := by
  rw [Matrix.mem_specialOrthogonalGroup_iff]
  refine ⟨realifyℂ4_mem_orthogonal ((Matrix.mem_specialUnitaryGroup_iff.mp X2C_mem_Sp2.1).1), ?_⟩
  let σ : Equiv.Perm (Fin 8) :=
    Equiv.swap 0 1 * Equiv.swap 2 3 * Equiv.swap 4 5 * Equiv.swap 6 7
  have hEq : realifyℂ4 X2C = (1 : Matrix (Fin 8) (Fin 8) ℝ).submatrix σ id := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [realifyℂ4, X2C, σ, Matrix.submatrix_apply, Matrix.one_apply,
        Equiv.Perm.coe_mul, Function.comp_apply, Equiv.swap_apply_def]
  rw [hEq]
  exact det_four_swaps 0 1 2 3 4 5 6 7 (by decide) (by decide) (by decide) (by decide)

theorem realifyℂ4_rhoMinusℂ_mem_SO8 (g : Extraspecial32Minus) :
    realifyℂ4 (rhoMinusℂ g) ∈ Matrix.specialOrthogonalGroup (Fin 8) ℝ := by
  change realifyℂ4 (rhoMinusFun g) ∈ Matrix.specialOrthogonalGroup (Fin 8) ℝ
  unfold rhoMinusFun
  rw [realifyℂ4_mul, realifyℂ4_mul, realifyℂ4_mul, realifyℂ4_mul]
  have hsign :
      realifyℂ4 (signCoeff g.z : Matrix (Fin 4) (Fin 4) ℂ) ∈ Matrix.specialOrthogonalGroup (Fin 8) ℝ := by
    rcases zmod2_cases g.z with h0 | h1
    · rw [h0, signCoeff_zero, realifyℂ4_one]; exact Submonoid.one_mem _
    · rw [h1, signCoeff_one]; exact realifyℂ4_neg_one_mem_SO8
  have hpow : ∀ {M : Matrix (Fin 4) (Fin 4) ℂ} (u : ZMod 2),
      realifyℂ4 M ∈ Matrix.specialOrthogonalGroup (Fin 8) ℝ →
      realifyℂ4 (powZMod2 M u) ∈ Matrix.specialOrthogonalGroup (Fin 8) ℝ := by
    intro M u hM
    rcases zmod2_cases u with rfl | rfl
    · rw [powZMod2_zero, realifyℂ4_one]; exact Submonoid.one_mem _
    · rw [powZMod2_one]; exact hM
  exact Submonoid.mul_mem _
    (Submonoid.mul_mem _ hsign
      (Submonoid.mul_mem _ (hpow g.b realifyℂ4_QJC_mem_SO8) (hpow g.a realifyℂ4_QIC_mem_SO8)))
    (Submonoid.mul_mem _ (hpow g.d realifyℂ4_X2C_mem_SO8) (hpow g.c realifyℂ4_Z2C_mem_SO8))

/-- **SHARP `SO(8)` REALIFICATION OF `2^{1+4}_- = Q₈ ∘ D₄`.**
Explicit faithful 8D real orthogonal (`det = +1`) embedding proving that the `n < 8` dimension
lower bound in `extraspecial32Minus_no_nonabelian_real_lt_eight` is sharp. -/
def rhoMinusSO8 : Extraspecial32Minus →* Matrix.specialOrthogonalGroup (Fin 8) ℝ where
  toFun g := ⟨realifyℂ4 (rhoMinusℂ g), realifyℂ4_rhoMinusℂ_mem_SO8 g⟩
  map_one' := Subtype.ext (show realifyℂ4 (rhoMinusℂ 1) = 1 by rw [map_one, realifyℂ4_one])
  map_mul' g h := Subtype.ext (show realifyℂ4 (rhoMinusℂ (g * h)) =
    realifyℂ4 (rhoMinusℂ g) * realifyℂ4 (rhoMinusℂ h) by rw [map_mul, realifyℂ4_mul])

theorem rhoMinusSO8_injective : Function.Injective rhoMinusSO8 := fun _ _ h =>
  rhoMinusℂ_injective (realifyℂ4_injective (congrArg Subtype.val h))

end RealifySO8

/-! ## Registered nodes -/

def node_no_nonabelian_su2_of_d4_center : NodeMeta :=
  { decl := ``no_nonabelian_su2_of_d4_center, rung := 0, kind := .proven, root := .mathematics,
    title := "D₄-CENTER SU(2) ABELIANIZATION: any group G with elements r, s, z satisfying s² = 1, s r s⁻¹ = r⁻¹, r² = z, and all commutators lying in ⟨z⟩ admits zero non-abelian homomorphisms to SU(2) (forcing ρ(z) = 1 and abelian image)",
    paper := "FrobeniusSchurObstruction.lean; d404 order-32 extraspecial pair" }

def node_extraspecial32Plus_no_nonabelian_su2 : NodeMeta :=
  { decl := ``extraspecial32Plus_no_nonabelian_su2, rung := 0, kind := .proven, root := .mathematics,
    title := "NO NON-ABELIAN SU(2) IMAGE FOR 2^{1+4}_+ = D₄ ∘ D₄: every homomorphism 2^{1+4}_+ →* SU(2) kills the central involution, has abelian image, and is non-injective",
    paper := "FrobeniusSchurObstruction.lean; d404 order-32 extraspecial pair" }

def node_extraspecial32Minus_no_nonabelian_su2 : NodeMeta :=
  { decl := ``extraspecial32Minus_no_nonabelian_su2, rung := 0, kind := .proven, root := .mathematics,
    title := "NO NON-ABELIAN SU(2) IMAGE FOR 2^{1+4}_- = Q₈ ∘ D₄: every homomorphism 2^{1+4}_- →* SU(2) kills the central involution, has abelian image, and is non-injective",
    paper := "FrobeniusSchurObstruction.lean; d404 order-32 extraspecial pair" }

def node_rhoPlusSO4_injective : NodeMeta :=
  { decl := ``rhoPlusSO4_injective, rung := 0, kind := .proven, root := .mathematics,
    title := "FAITHFUL SO(4) EMBEDDING OF 2^{1+4}_+: the explicit 4D real orthogonal (det = +1) homomorphism rhoPlusSO4 : 2^{1+4}_+ →* SO(4) is injective",
    paper := "FrobeniusSchurObstruction.lean; d404 order-32 extraspecial pair" }

def node_rhoMinusSp2_injective : NodeMeta :=
  { decl := ``rhoMinusSp2_injective, rung := 0, kind := .proven, root := .mathematics,
    title := "FAITHFUL Sp(2) ⊂ SU(4) EMBEDDING OF 2^{1+4}_-: the explicit 4D unitary symplectic homomorphism rhoMinusSp2 : 2^{1+4}_- →* Sp2Subgroup preserving Ω₄ is injective",
    paper := "FrobeniusSchurObstruction.lean; d404 order-32 extraspecial pair" }

def node_rhoPlus_centralizer_eq_scalar : NodeMeta :=
  { decl := ``rhoPlus_centralizer_eq_scalar, rung := 0, kind := .proven, root := .mathematics,
    title := "SCHUR COMMUTANT = ℂ·I₄ FOR ρ₊: every matrix M ∈ M₄(ℂ) commuting with rhoPlusℂ (2^{1+4}_+) is a scalar multiple of I₄",
    paper := "FrobeniusSchurObstruction.lean; d404 order-32 extraspecial pair" }

def node_rhoMinus_centralizer_eq_scalar : NodeMeta :=
  { decl := ``rhoMinus_centralizer_eq_scalar, rung := 0, kind := .proven, root := .mathematics,
    title := "SCHUR COMMUTANT = ℂ·I₄ FOR ρ₋: every matrix M ∈ M₄(ℂ) commuting with rhoMinusℂ (2^{1+4}_-) is a scalar multiple of I₄",
    paper := "FrobeniusSchurObstruction.lean; d404 order-32 extraspecial pair" }

def node_rhoPlus_frobenius_schur_indicator : NodeMeta :=
  { decl := ``rhoPlus_frobenius_schur_indicator, rung := 0, kind := .proven, root := .mathematics,
    title := "FROBENIUS–SCHUR INDICATOR +1 OF ρ₊: (1/32) ∑_{g ∈ 2^{1+4}_+} tr(ρ₊(g)²) = +1",
    paper := "FrobeniusSchurObstruction.lean; d404 order-32 extraspecial pair" }

def node_rhoMinus_frobenius_schur_indicator : NodeMeta :=
  { decl := ``rhoMinus_frobenius_schur_indicator, rung := 0, kind := .proven, root := .mathematics,
    title := "FROBENIUS–SCHUR INDICATOR -1 OF ρ₋: (1/32) ∑_{g ∈ 2^{1+4}_-} tr(ρ₋(g)²) = -1",
    paper := "FrobeniusSchurObstruction.lean; d404 order-32 extraspecial pair" }

def node_rhoPlus_no_nonzero_skew_invariant_form : NodeMeta :=
  { decl := ``rhoPlus_no_nonzero_skew_invariant_form, rung := 0, kind := .proven, root := .mathematics,
    title := "NO SKEW-SYMMETRIC INVARIANT FORM FOR ρ₊: any ρ₊-invariant skew-symmetric bilinear form B ∈ M₄(ℂ) vanishes (B = 0)",
    paper := "FrobeniusSchurObstruction.lean; d404 order-32 extraspecial pair" }

def node_rhoMinus_no_nonzero_symm_invariant_form : NodeMeta :=
  { decl := ``rhoMinus_no_nonzero_symm_invariant_form, rung := 0, kind := .proven, root := .mathematics,
    title := "NO SYMMETRIC INVARIANT FORM FOR ρ₋: any ρ₋-invariant symmetric bilinear form B ∈ M₄(ℂ) vanishes (B = 0)",
    paper := "FrobeniusSchurObstruction.lean; d404 order-32 extraspecial pair" }

def node_extraspecial32Plus_no_nonabelian_sp4 : NodeMeta :=
  { decl := ``extraspecial32Plus_no_nonabelian_sp4, rung := 0, kind := .proven, root := .mathematics,
    title := "UNIVERSAL Sp(4, ℂ)/Sp(2) OBSTRUCTION FOR 2^{1+4}_+: every homomorphism 2^{1+4}_+ →* M₄(ℂ) preserving Ω₄ kills the central involution, has abelian image, and is non-injective",
    paper := "FrobeniusSchurObstruction.lean; d404 order-32 extraspecial pair" }

def node_extraspecial32Minus_no_nonabelian_real_lt_eight : NodeMeta :=
  { decl := ``extraspecial32Minus_no_nonabelian_real_lt_eight, rung := 0, kind := .proven, root := .mathematics,
    title := "UNIVERSAL REAL DIMENSION-<8 OBSTRUCTION FOR 2^{1+4}_-: for every n < 8 (including SO(4)), every homomorphism 2^{1+4}_- →* Mₙ(ℝ) kills the central involution, has abelian image, and is non-injective",
    paper := "FrobeniusSchurObstruction.lean; d404 order-32 extraspecial pair" }

def node_rhoMinusSO8_injective : NodeMeta :=
  { decl := ``rhoMinusSO8_injective, rung := 0, kind := .proven, root := .mathematics,
    title := "FAITHFUL SO(8) REALIFICATION OF 2^{1+4}_-: the explicit 8D real orthogonal (det = +1) homomorphism rhoMinusSO8 : 2^{1+4}_- →* SO(8) is injective",
    paper := "FrobeniusSchurObstruction.lean; d404 order-32 extraspecial pair" }

end Foundation.Rung0.FrobeniusSchurObstruction
