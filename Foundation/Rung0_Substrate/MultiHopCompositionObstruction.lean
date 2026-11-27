/-
Rung 0 (substrate) — FRONTIER MULTI-HOP COMPOSITION, EXACT COUNTERFACTUAL STEERING,
DEPTH-INVARIANT KERNEL / CENTRAL-SIGN OBSTRUCTION, AND ASSOCIATIVITY NECESSITY FOR
COMPOSITIONALLY CLOSED TRANSPORT
(backing `N2-4`, `d408` `J3`, `d409` `M3`, and multi-hop extensions of `d400`/`d404`/`d406`).

WHAT THIS MODULE PROVES (kernel-checked, zero custom axioms; Mathlib + `DicyclicDihedralObstruction`
+ `BinaryTetrahedralObstruction` + `FrobeniusSchurObstruction`):
1. ARBITRARY-DEPTH HOMOMORPHIC TRANSPORT LAW:
   * `hom_foldr_leftMul`, `hom_foldl_rightMul`, `hom_foldl_leftMul`, `hom_map_prod`: for any
     monoid homomorphism `ρ : G →* H` and any finite word `w : List G` of arbitrary length `L`,
     iterated transport reproduces `ρ w.prod` (right-to-left / right-multiplication) and
     `ρ w.reverse.prod` (left-to-right left-multiplication) as an exact algebraic identity.
   * `hom_left_state_transport`, `hom_foldr_state_transport`: sequential left-action state
     evolution in the image tracks group left-multiplication at arbitrary depth `L = w.length`.
   * `matrix_vec_transport_foldl`, `matrix_vec_transport_foldr`, `gl_vec_transport_foldr`: exact
     multi-hop vector transport for `ρ : G →* Matrix (Fin n) (Fin n) ℝ` and
     `ρ : G →* GL (Fin n) ℝ` at arbitrary word length `L`, plus exact word-concatenation
     compositionality (`matrix_vec_transport_append`).
2. EXACT MULTI-HOP STEERING & INVERSE RECOVERY:
   * `counterfactual_multihop_steering` (for any `[Group G]` and `[Monoid H]`, hence directly
     applicable to `Matrix (Fin n) (Fin n) ℝ` as well as groups) &
     `counterfactual_multihop_steering_foldl`: given start `x`, target `y`, and steering word
     `w : List G` with `w.prod * x = y` (resp. `w.reverse.prod * x = y`), the transported sequence
     carries `ρ x` to `ρ y`, and `invWord w := w.reverse.map (·⁻¹)` recovers `ρ x` identically.
   * `invWord_prod`, `matrix_vec_inverse_steering`, `gl_vec_inverse_steering`: exact round-trip
     inverse steering in `Matrix (Fin n) (Fin n) ℝ` and `GL (Fin n) ℝ`.
   * `faithful_counterfactual_separation`: any injective homomorphism `ρ : G →* H` preserves
     strict separation between words steering `x` to distinct targets at arbitrary depth `L`.
3. DEPTH-INVARIANT KERNEL & CENTRAL-SIGN OBSTRUCTION THEOREM:
   * `map_perturbAt_of_ker`: if `φ z = 1`, perturbing any single hop `i` of `w` by `z`
     (`perturbAt z w i`) produces the EXACT same image list `(perturbAt z w i).map φ = w.map φ`,
     unifying `foldr`, `foldl`, `.prod`, `.reverse.prod`, and `matVecTransport` simultaneously!
   * `multihop_kernel_obstruction` & `multihop_central_sign_obstruction`: if `φ : G →* H` kills a
     nontrivial element `z ≠ 1` (`φ z = 1`), then for EVERY word `w : List G` and EVERY hop index
     `i < w.length`, `(perturbAt z w i).prod ≠ w.prod` yet `(perturbAt z w i).map φ = w.map φ`
     (hence identical image under `foldr`, `foldl`, and multi-hop state transport). When
     `z ∈ Subgroup.center G`, `(perturbAt z w i).prod = z * w.prod` universally across all `i`.
   * Direct instantiations on our Wave 4/5 manifold-obstruction spine:
     1. `binaryTetrahedral_multihop_so3_obstruction` (`BinaryTetrahedral →* SO(3)`, central
        involution `BinaryTetrahedral.zElem`).
     2. `dicyclic_no_faithful_so3`, `dicyclic_multihop_so3_obstruction`, and
        `dicyclic_even_multihop_central_so3_obstruction` (`DicyclicGroup n →* SO(3)`, `n ≥ 2`:
        kills `a n` or `a 2`, and unconditionally kills central `a n` when `Even n`), PLUS the
        sharpness witness `dic3_to_so3_z_ne_one` (`Dic₃ →* SO(3)` with `φ (a 3) ≠ 1`, proving the
        `Even n` hypothesis is strictly necessary!).
     3. `dihedral_multihop_su2_obstruction` & `dihedral_multihop_central_su2_obstruction`
        (`DihedralGroup n →* SU(2)` for `n ≥ 3`, plus central-sign instantiation for `D_{4m}` and
        order-reversal blindness `φ w.prod = φ w.reverse.prod`).
     4. `extraspecial32Minus_multihop_so4_obstruction` &
        `extraspecial32Minus_multihop_real_lt_eight_obstruction` (`Extraspecial32Minus →* SO(4)`
        and `M_n(ℝ)` for `n < 8`, central involution `Extraspecial32Minus.zElem`).
4. ASSOCIATIVITY NECESSITY FOR COMPOSITIONALLY CLOSED TRANSPORT (`quasigroup_24` LAW):
   * `associative_of_faithful_right_action` & `associative_of_faithful_left_action`: pure
     set-level compositional theorem (requiring NO vector space or linearity) showing that any
     injective state encoding `U : α → S` with step operators `M : α → S → S` that compose
     consistently with `op` forces `op` to be associative.
   * `associative_of_faithful_right_transport`, `associative_of_faithful_left_transport`, and
     `nonassociative_loop_no_faithful_transport`: real-linear specializations proving that any
     non-associative binary operation admits ZERO faithful transport realizations whose hop
     operators compose consistently with `op` (`M (op b c) = M c ∘ₗ M b` or
     `M (op a b) = M a ∘ₗ M b`).
   * `step_transport_always_realizable`: exact positive companion proving that WITHOUT
     compositional closure `hcomp`, single-step linear transport `M b (U a) = U (op a b)` ALWAYS
     exists on `α →₀ ℝ` for EVERY magma/loop — pinpointing compositional closure as the exact
     algebraic gate!
   * `loop5Op_is_loop`, `loop5Op_nonassociative`, `loop5_nonassociative_no_faithful_transport`:
     explicit finite order-5 non-associative loop witness certifying non-vacuity.

SCOPE (honest; do not round up):
- Pure group theory, representation theory, and linear algebra over `ℝ`.
- Exact algebraic identities over `ℝ`; makes no floating-point/numerical drift claims, no Lie
  algebra claims beyond `GL (Fin n) ℝ` group homomorphisms, and no empirical `d408`/`d409` claims.
- In Part 4, the obstruction rules out compositionally closed transport (`hcomp`), NOT arbitrary
  step-by-step linear action without operator composition (which always exists by
  `step_transport_always_realizable`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.DicyclicDihedralObstruction
import Foundation.Rung0_Substrate.BinaryTetrahedralObstruction
import Foundation.Rung0_Substrate.FrobeniusSchurObstruction

namespace Foundation.Rung0.MultiHopCompositionObstruction

open Foundation.Meta
open Foundation.Rung0.DicyclicDihedralObstruction
open Foundation.Rung0.BinaryTetrahedralObstruction
open Foundation.Rung0.FrobeniusSchurObstruction
open scoped Matrix

/-! ## Part 1: Arbitrary-Depth Homomorphic Transport Law -/

/-- Exact homomorphic transport for right-fold left-multiplication along any word `w : List G`:
`w.foldr (fun g acc => ρ g * acc) 1 = ρ w.prod`. -/
theorem hom_foldr_leftMul {G H : Type*} [Monoid G] [Monoid H]
    (ρ : G →* H) (w : List G) :
    w.foldr (fun g acc => ρ g * acc) 1 = ρ w.prod := by
  induction w with
  | nil => simp
  | cons g rest ih => simp [ih, map_mul]

/-- Exact homomorphic transport for left-fold right-multiplication along any word `w : List G`:
`w.foldl (fun acc g => acc * ρ g) 1 = ρ w.prod`. -/
theorem hom_foldl_rightMul {G H : Type*} [Monoid G] [Monoid H]
    (ρ : G →* H) (w : List G) :
    w.foldl (fun acc g => acc * ρ g) 1 = ρ w.prod := by
  have haux : ∀ (u : List G) (acc : H),
      u.foldl (fun a g => a * ρ g) acc = acc * ρ u.prod := by
    intro u
    induction u with
    | nil => intro acc; simp
    | cons g rest ih =>
      intro acc
      simp only [List.foldl_cons, List.prod_cons, map_mul, ih, mul_assoc]
  simpa using haux w 1

/-- Exact homomorphic transport for sequential left-multiplication along `w : List G`:
applying `ρ g₁`, then `ρ g₂`, …, then `ρ g_L` on the left equals `ρ w.reverse.prod`. -/
theorem hom_foldl_leftMul {G H : Type*} [Monoid G] [Monoid H]
    (ρ : G →* H) (w : List G) :
    w.foldl (fun acc g => ρ g * acc) 1 = ρ w.reverse.prod := by
  have haux : ∀ (u : List G) (acc : H),
      u.foldl (fun a g => ρ g * a) acc = ρ u.reverse.prod * acc := by
    intro u
    induction u with
    | nil => intro acc; simp
    | cons g rest ih =>
      intro acc
      simp only [List.foldl_cons, List.reverse_cons, List.prod_append, List.prod_cons,
        List.prod_nil, mul_one, map_mul, ih, mul_assoc]
  simpa using haux w 1

/-- Exact list-map product identity for arbitrary word length `L`: `(w.map ρ).prod = ρ w.prod`. -/
theorem hom_map_prod {G H : Type*} [Monoid G] [Monoid H]
    (ρ : G →* H) (w : List G) :
    (w.map ρ).prod = ρ w.prod :=
  (map_list_prod ρ w).symm

/-- Sequential left-regular state evolution in the representation tracks group left-multiplication
identically at arbitrary depth `L = w.length`. -/
theorem hom_left_state_transport {G H : Type*} [Monoid G] [Monoid H]
    (ρ : G →* H) (x₀ : G) (w : List G) :
    w.foldl (fun acc g => ρ g * acc) (ρ x₀) =
      ρ (w.foldl (fun acc g => g * acc) x₀) := by
  induction w generalizing x₀ with
  | nil => rfl
  | cons g rest ih =>
    simp only [List.foldl_cons, ← map_mul]
    exact ih (g * x₀)

/-- Right-fold left-regular state evolution: `w.foldr (fun g acc => ρ g * acc) (ρ x₀) = ρ (w.prod * x₀)`. -/
theorem hom_foldr_state_transport {G H : Type*} [Monoid G] [Monoid H]
    (ρ : G →* H) (x₀ : G) (w : List G) :
    w.foldr (fun g acc => ρ g * acc) (ρ x₀) = ρ (w.prod * x₀) := by
  induction w with
  | nil => simp
  | cons g rest ih =>
    simp only [List.foldr_cons, List.prod_cons, ih, ← map_mul, mul_assoc]

/-- Sequential matrix-vector transport along a word `w : List G`: applies `ρ g₁`, then `ρ g₂`, …,
then `ρ g_L` to an initial state vector `v : Fin n → ℝ`. -/
def matVecTransport {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ) (v : Fin n → ℝ) (w : List G) : Fin n → ℝ :=
  w.foldl (fun acc g => ρ g *ᵥ acc) v

/-- Compositional closure of sequential matrix-vector transport under word concatenation. -/
theorem matrix_vec_transport_append {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ) (v : Fin n → ℝ) (w₁ w₂ : List G) :
    matVecTransport ρ v (w₁ ++ w₂) = matVecTransport ρ (matVecTransport ρ v w₁) w₂ := by
  simp [matVecTransport, List.foldl_append]

/-- **ARBITRARY-DEPTH MATRIX VECTOR TRANSPORT (LEFT-FOLD):**
iterated sequential transport along any finite word `w : List G` equals single-shot application of
`ρ w.reverse.prod` as an exact algebraic identity over `ℝ`. -/
theorem matrix_vec_transport_foldl {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ) (v : Fin n → ℝ) (w : List G) :
    matVecTransport ρ v w = ρ w.reverse.prod *ᵥ v := by
  unfold matVecTransport
  induction w generalizing v with
  | nil => simp
  | cons g rest ih =>
    simp only [List.foldl_cons, List.reverse_cons, List.prod_append, List.prod_cons,
      List.prod_nil, mul_one, map_mul, ih, Matrix.mulVec_mulVec]

/-- **ARBITRARY-DEPTH MATRIX VECTOR TRANSPORT (RIGHT-FOLD):**
`w.foldr (fun g acc => ρ g *ᵥ acc) v = ρ w.prod *ᵥ v`. -/
theorem matrix_vec_transport_foldr {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ) (v : Fin n → ℝ) (w : List G) :
    w.foldr (fun g acc => ρ g *ᵥ acc) v = ρ w.prod *ᵥ v := by
  induction w with
  | nil => simp
  | cons g rest ih =>
    simp only [List.foldr_cons, List.prod_cons, map_mul, ih, Matrix.mulVec_mulVec]

/-- **ARBITRARY-DEPTH `GL(n, ℝ)` MATRIX TRANSPORT LAW:**
for any homomorphism `ρ : G →* GL (Fin n) ℝ`, iterated vector transport equals
`(ρ w.prod).val *ᵥ v` at arbitrary depth `L`. -/
theorem gl_vec_transport_foldr {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix.GeneralLinearGroup (Fin n) ℝ) (v : Fin n → ℝ) (w : List G) :
    w.foldr (fun g acc => (ρ g).1 *ᵥ acc) v = (ρ w.prod).1 *ᵥ v := by
  let ρM : G →* Matrix (Fin n) (Fin n) ℝ := (Units.coeHom (Matrix (Fin n) (Fin n) ℝ)).comp ρ
  exact matrix_vec_transport_foldr ρM v w

/-! ## Part 2: Exact Multi-Hop Steering & Inverse Recovery -/

/-- The exact inverse steering word `w⁻¹ := w.reverse.map (·⁻¹)` for a finite path `w : List G`. -/
def invWord {G : Type*} [Inv G] (w : List G) : List G :=
  w.reverse.map (·⁻¹)

@[simp] theorem invWord_length {G : Type*} [Inv G] (w : List G) :
    (invWord w).length = w.length := by
  simp [invWord]

/-- The product of the reversed-inverse word equals the exact group inverse `(w.prod)⁻¹`. -/
theorem invWord_prod {G : Type*} [Group G] (w : List G) :
    (invWord w).prod = (w.prod)⁻¹ := by
  unfold invWord
  induction w with
  | nil => simp
  | cons g rest ih =>
    simp only [List.reverse_cons, List.map_append, List.map_cons, List.map_nil,
      List.prod_append, List.prod_cons, List.prod_nil, mul_one, mul_inv_rev, ih]

/-- **EXACT MULTI-HOP STEERING & INVERSE RECOVERY:**
for any group `G`, monoid `H` (including `Matrix (Fin n) (Fin n) ℝ`, `GL (Fin n) ℝ`, `SU(2)`,
`SO(n)`), homomorphism `ρ : G →* H`, start element `x`, target `y`, and steering word `w : List G`
with `w.prod * x = y`:
1. Forward transport carries `ρ x` to `ρ y`: `(w.map ρ).prod * ρ x = ρ y` (and equivalently
   `w.foldr (fun g acc => ρ g * acc) (ρ x) = ρ y`);
2. Inverse steering along `invWord w = w.reverse.map (·⁻¹)` recovers `ρ x` identically:
   `((invWord w).map ρ).prod * ρ y = ρ x`. -/
theorem counterfactual_multihop_steering {G H : Type*} [Group G] [Monoid H]
    (ρ : G →* H) (x y : G) (w : List G) (hpath : w.prod * x = y) :
    (w.map ρ).prod * ρ x = ρ y ∧
    w.foldr (fun g acc => ρ g * acc) (ρ x) = ρ y ∧
    ((invWord w).map ρ).prod * ρ y = ρ x := by
  have hfwd : (w.map ρ).prod * ρ x = ρ y := by
    rw [hom_map_prod, ← map_mul, hpath]
  have hfold : w.foldr (fun g acc => ρ g * acc) (ρ x) = ρ y := by
    rw [hom_foldr_state_transport, hpath]
  have hinv : ((invWord w).map ρ).prod * ρ y = ρ x := by
    rw [hom_map_prod, invWord_prod, ← map_mul, ← hpath, inv_mul_cancel_left]
  exact ⟨hfwd, hfold, hinv⟩

/-- Sequential left-fold multi-hop steering and exact round-trip inverse recovery:
applying `w` followed by `invWord w` returns identically to `ρ x` for every `w : List G`. -/
theorem counterfactual_multihop_steering_foldl {G H : Type*} [Group G] [Monoid H]
    (ρ : G →* H) (x y : G) (w : List G) (hpath : w.reverse.prod * x = y) :
    w.foldl (fun acc g => ρ g * acc) (ρ x) = ρ y ∧
    (invWord w).foldl (fun acc g => ρ g * acc) (ρ y) = ρ x := by
  have hleft : ∀ u : List G, ∀ s : G,
      u.foldl (fun acc g => ρ g * acc) (ρ s) = ρ (u.reverse.prod * s) := by
    intro u s
    induction u generalizing s with
    | nil => simp
    | cons g rest ih =>
      simp only [List.foldl_cons, ← map_mul, ih, List.reverse_cons, List.prod_append,
        List.prod_cons, List.prod_nil, mul_one, mul_assoc]
  have hfwd : w.foldl (fun acc g => ρ g * acc) (ρ x) = ρ y := by
    rw [hleft w x, hpath]
  have hrev : (invWord w).reverse.prod = (w.reverse.prod)⁻¹ := by
    unfold invWord
    rw [← List.map_reverse, List.reverse_reverse]
    simpa [invWord] using invWord_prod w.reverse
  have hinv : (invWord w).foldl (fun acc g => ρ g * acc) (ρ y) = ρ x := by
    rw [hleft (invWord w) y, hrev, ← hpath, inv_mul_cancel_left]
  exact ⟨hfwd, hinv⟩

/-- Exact round-trip inverse steering in real matrix transport `G →* Matrix (Fin n) (Fin n) ℝ`. -/
theorem matrix_vec_inverse_steering {G : Type*} [Group G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ) (v : Fin n → ℝ) (w : List G) :
    matVecTransport ρ (matVecTransport ρ v w) (invWord w) = v := by
  rw [matrix_vec_transport_foldl, matrix_vec_transport_foldl, Matrix.mulVec_mulVec, ← map_mul]
  have hrev : (invWord w).reverse.prod = (w.reverse.prod)⁻¹ := by
    unfold invWord
    rw [← List.map_reverse, List.reverse_reverse]
    simpa [invWord] using invWord_prod w.reverse
  rw [hrev, inv_mul_cancel, map_one, Matrix.one_mulVec]

/-- Exact round-trip inverse steering in `GL (Fin n) ℝ` transport. -/
theorem gl_vec_inverse_steering {G : Type*} [Group G] {n : ℕ}
    (ρ : G →* Matrix.GeneralLinearGroup (Fin n) ℝ) (v : Fin n → ℝ) (w : List G) :
    let ρM : G →* Matrix (Fin n) (Fin n) ℝ := (Units.coeHom (Matrix (Fin n) (Fin n) ℝ)).comp ρ
    matVecTransport ρM (matVecTransport ρM v w) (invWord w) = v :=
  matrix_vec_inverse_steering ((Units.coeHom (Matrix (Fin n) (Fin n) ℝ)).comp ρ) v w

/-- **PATH-ENDPOINT SEPARABILITY UNDER FAITHFUL REPRESENTATIONS:**
if `ρ : G →* H` is injective, any two steering words `w₁, w₂ : List G` carrying `x` to distinct
targets remain strictly separated in `H` at arbitrary depth `L`. -/
theorem faithful_counterfactual_separation {G H : Type*} [Group G] [Monoid H]
    (ρ : G →* H) (hfaith : Function.Injective ρ) (x : G) (w₁ w₂ : List G)
    (hne : w₁.prod * x ≠ w₂.prod * x) :
    (w₁.map ρ).prod * ρ x ≠ (w₂.map ρ).prod * ρ x := by
  intro hEq
  rw [hom_map_prod, hom_map_prod, ← map_mul, ← map_mul] at hEq
  exact hne (hfaith hEq)

/-! ## Part 3: Depth-Invariant Kernel & Central-Sign Obstruction Theorem -/

/-- Perturb the `i`-th letter `g_i` of a word `w : List G` by left-multiplying with `z`:
`[g₀, ..., g_i, ...] ↦ [g₀, ..., z * g_i, ...]`. Preserves word length `L = w.length`. -/
def perturbAt {G : Type*} [Mul G] (z : G) : List G → ℕ → List G
  | [], _ => []
  | g :: rest, 0 => (z * g) :: rest
  | g :: rest, i + 1 => g :: perturbAt z rest i

@[simp] theorem perturbAt_length {G : Type*} [Mul G] (z : G) (w : List G) (i : ℕ) :
    (perturbAt z w i).length = w.length := by
  induction w generalizing i with
  | nil => rfl
  | cons g rest ih =>
    cases i with
    | zero => rfl
    | succ j => simp [perturbAt, ih]

/-- **HOP-BY-HOP IMAGE INVARIANCE UNDER KERNEL PERTURBATION:**
if `φ z = 1`, perturbing ANY hop `i` of `w` by `z` leaves the ENTIRE image list `(w.map φ)`
identically unchanged — simultaneously forcing `foldr`, `foldl`, `.prod`, `.reverse.prod`, and
`matVecTransport` to be identical under every fold convention. -/
theorem map_perturbAt_of_ker {G H : Type*} [Monoid G] [Monoid H]
    (φ : G →* H) {z : G} (hker : φ z = 1) (w : List G) (i : ℕ) :
    (perturbAt z w i).map φ = w.map φ := by
  induction w generalizing i with
  | nil => rfl
  | cons g rest ih =>
    cases i with
    | zero => simp [perturbAt, map_mul, hker]
    | succ j => simp [perturbAt, ih]

/-- Perturbing any single letter `i < w.length` by a non-identity group element `z ≠ 1` ALWAYS
changes the total group product `(perturbAt z w i).prod ≠ w.prod`. -/
theorem perturbAt_prod_ne {G : Type*} [Group G] {z : G} (hz : z ≠ 1)
    (w : List G) {i : ℕ} (hi : i < w.length) :
    (perturbAt z w i).prod ≠ w.prod := by
  induction w generalizing i with
  | nil => exact absurd hi (Nat.not_lt_zero _)
  | cons g rest ih =>
    cases i with
    | zero =>
      simp only [perturbAt, List.prod_cons]
      intro hEq
      have hzg : z * g = g := mul_right_cancel hEq
      exact hz (mul_right_cancel (b := g) (by simpa using hzg))
    | succ j =>
      simp only [perturbAt, List.prod_cons]
      intro hEq
      have hrest : (perturbAt z rest j).prod = rest.prod := mul_left_cancel hEq
      exact ih (Nat.lt_of_succ_lt_succ hi) hrest

/-- When `z ∈ Subgroup.center G`, perturbing ANY single hop `i < w.length` by `z` multiplies the
entire word product by `z`: `(perturbAt z w i).prod = z * w.prod`. -/
theorem perturbAt_prod_of_mem_center {G : Type*} [Group G] {z : G}
    (hzc : z ∈ Subgroup.center G) (w : List G) {i : ℕ} (hi : i < w.length) :
    (perturbAt z w i).prod = z * w.prod := by
  induction w generalizing i with
  | nil => exact absurd hi (Nat.not_lt_zero _)
  | cons g rest ih =>
    cases i with
    | zero =>
      simp only [perturbAt, List.prod_cons, mul_assoc]
    | succ j =>
      simp only [perturbAt, List.prod_cons, ih (Nat.lt_of_succ_lt_succ hi)]
      have hcomm : g * z = z * g := Subgroup.mem_center_iff.mp hzc g
      rw [← mul_assoc, hcomm, mul_assoc]

/-- Perturbing any hop `i` by an element `z` in the kernel of `φ` (`φ z = 1`) leaves the
homomorphic image of the entire word product identically unchanged. -/
theorem map_perturbAt_prod_of_ker {G H : Type*} [Monoid G] [Monoid H]
    (φ : G →* H) {z : G} (hker : φ z = 1) (w : List G) (i : ℕ) :
    φ (perturbAt z w i).prod = φ w.prod := by
  rw [← hom_map_prod, map_perturbAt_of_ker φ hker w i, hom_map_prod]

/-- Sequential left-fold transport (`foldl`) is likewise identically unchanged under any single-hop
kernel perturbation. -/
theorem foldl_perturbAt_of_ker {G H : Type*} [Monoid G] [Monoid H]
    (φ : G →* H) {z : G} (hker : φ z = 1) (w : List G) (i : ℕ) (s : H) :
    (perturbAt z w i).foldl (fun acc g => φ g * acc) s =
      w.foldl (fun acc g => φ g * acc) s := by
  have h1 : ∀ u : List G, u.foldl (fun acc g => φ g * acc) s =
      (u.map φ).foldl (fun acc h => h * acc) s := by
    intro u; rw [List.foldl_map]
  rw [h1, h1, map_perturbAt_of_ker φ hker w i]

/-- **DEPTH-INVARIANT KERNEL OBSTRUCTION THEOREM:**
if `φ : G →* H` kills a nontrivial element `z ≠ 1` (`φ z = 1`), then at EVERY hop depth `L` and
EVERY word `w : List G`:
1. `z * w.prod ≠ w.prod` while `φ (z * w.prod) = φ w.prod`;
2. For EVERY hop index `i < w.length`, replacing `g_i` by `z * g_i` yields a same-length word
   `perturbAt z w i` with strictly distinct group product `(perturbAt z w i).prod ≠ w.prod` yet
   EXACTLY identical image list `(perturbAt z w i).map φ = w.map φ`, identical product image, and
   identical multi-hop state transport from every `x : G` (under both `foldr`/`.prod` and `foldl`). -/
theorem multihop_kernel_obstruction {G H : Type*} [Group G] [Monoid H]
    (φ : G →* H) {z : G} (hz_ne : z ≠ 1) (hker : φ z = 1) (w : List G) :
    z * w.prod ≠ w.prod ∧
    φ (z * w.prod) = φ w.prod ∧
    ∀ (i : ℕ), i < w.length →
      (perturbAt z w i).length = w.length ∧
      (perturbAt z w i).prod ≠ w.prod ∧
      (perturbAt z w i).map φ = w.map φ ∧
      φ (perturbAt z w i).prod = φ w.prod ∧
      ∀ x : G,
        (perturbAt z w i).prod * x ≠ w.prod * x ∧
        ((perturbAt z w i).map φ).prod * φ x = (w.map φ).prod * φ x := by
  refine ⟨fun h => hz_ne (mul_right_cancel (b := w.prod) (by simpa using h)),
    by rw [map_mul, hker, one_mul], fun i hi => ?_⟩
  have hne := perturbAt_prod_ne hz_ne w hi
  have hlist := map_perturbAt_of_ker φ hker w i
  have hmap := map_perturbAt_prod_of_ker φ hker w i
  refine ⟨perturbAt_length z w i, hne, hlist, hmap,
    fun x => ⟨fun h => hne (mul_right_cancel h), ?_⟩⟩
  rw [hlist]

/-- **DEPTH-INVARIANT CENTRAL-SIGN OBSTRUCTION THEOREM:**
if `φ : G →* H` kills a nontrivial central element `z ∈ Subgroup.center G` (`z ≠ 1`, `φ z = 1`),
then at EVERY depth `L`, EVERY word `w : List G`, and EVERY hop index `i < w.length`, perturbing
hop `i` by `z` produces the exact central-sign-flipped product `z * w.prod ≠ w.prod` while
producing the EXACT same image list `(perturbAt z w i).map φ = w.map φ` and identical multi-hop
transport from every `x : G`. Quotient collapse on mismatched manifolds can never be healed by
chaining more hops. -/
theorem multihop_central_sign_obstruction {G H : Type*} [Group G] [Monoid H]
    (φ : G →* H) {z : G} (hz_ne : z ≠ 1) (hzc : z ∈ Subgroup.center G)
    (hker : φ z = 1) (w : List G) :
    z * w.prod ≠ w.prod ∧
    φ (z * w.prod) = φ w.prod ∧
    ∀ (i : ℕ), i < w.length →
      (perturbAt z w i).length = w.length ∧
      (perturbAt z w i).prod = z * w.prod ∧
      (perturbAt z w i).prod ≠ w.prod ∧
      (perturbAt z w i).map φ = w.map φ ∧
      φ (perturbAt z w i).prod = φ w.prod ∧
      ∀ x : G,
        (perturbAt z w i).prod * x ≠ w.prod * x ∧
        ((perturbAt z w i).map φ).prod * φ x = (w.map φ).prod * φ x := by
  obtain ⟨hzprod, hφz, hrest⟩ := multihop_kernel_obstruction φ hz_ne hker w
  refine ⟨hzprod, hφz, fun i hi => ?_⟩
  obtain ⟨hlen, hne, hlist, hmap, hx⟩ := hrest i hi
  exact ⟨hlen, perturbAt_prod_of_mem_center hzc w hi, hne, hlist, hmap, hx⟩

/-! ### Direct Instantiation 1: Binary Tetrahedral `BinaryTetrahedral →* SO(3)` -/

/-- **MULTI-HOP `BinaryTetrahedral →* SO(3)` OBSTRUCTION:**
for EVERY homomorphism `φ : BinaryTetrahedral →* SO(3)` and EVERY word `w : List BinaryTetrahedral`
of arbitrary length `L`, perturbing ANY hop `i < L` by the central involution
`BinaryTetrahedral.zElem` changes the group product to `zElem * w.prod ≠ w.prod` yet leaves the
entire `SO(3)` image list and multi-hop transport identically unchanged. -/
theorem binaryTetrahedral_multihop_so3_obstruction
    (φ : BinaryTetrahedral →* Matrix.specialOrthogonalGroup (Fin 3) ℝ)
    (w : List BinaryTetrahedral) :
    BinaryTetrahedral.zElem * w.prod ≠ w.prod ∧
    φ (BinaryTetrahedral.zElem * w.prod) = φ w.prod ∧
    ∀ (i : ℕ), i < w.length →
      (perturbAt BinaryTetrahedral.zElem w i).length = w.length ∧
      (perturbAt BinaryTetrahedral.zElem w i).prod = BinaryTetrahedral.zElem * w.prod ∧
      (perturbAt BinaryTetrahedral.zElem w i).prod ≠ w.prod ∧
      (perturbAt BinaryTetrahedral.zElem w i).map φ = w.map φ ∧
      φ (perturbAt BinaryTetrahedral.zElem w i).prod = φ w.prod ∧
      ∀ x : BinaryTetrahedral,
        (perturbAt BinaryTetrahedral.zElem w i).prod * x ≠ w.prod * x ∧
        ((perturbAt BinaryTetrahedral.zElem w i).map φ).prod * φ x = (w.map φ).prod * φ x :=
  multihop_central_sign_obstruction φ
    BinaryTetrahedral.zElem_ne_one
    BinaryTetrahedral.zElem_mem_center
    (binaryTetrahedral_no_faithful_so3 φ).1
    w

/-! ### Direct Instantiation 2: Dicyclic `DicyclicGroup n →* SO(3)` (`n ≥ 2`) & Dihedral `D_n →* SU(2)` -/

noncomputable section DicyclicSO3

/-- Complete any unit vector `e₀ ∈ ℝ³` to an orthogonal matrix `Q ∈ O(3)` with column `0` equal to `e₀`. -/
private lemma exists_orth_col0_mh (e₀ : Fin 3 → ℝ) (he₀ : e₀ 0 ^ 2 + e₀ 1 ^ 2 + e₀ 2 ^ 2 = 1) :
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

private def diagInv3MH : Matrix (Fin 3) (Fin 3) ℝ :=
  !![1, 0, 0; 0, -1, 0; 0, 0, -1]

private lemma so3_involution_conj_diag_mh {Z : Matrix (Fin 3) (Fin 3) ℝ}
    (hZ : Z ∈ Matrix.specialOrthogonalGroup (Fin 3) ℝ) (hsq : Z * Z = 1) (hne : Z ≠ 1) :
    ∃ Q : Matrix (Fin 3) (Fin 3) ℝ,
      Qᵀ * Q = 1 ∧ Q * Qᵀ = 1 ∧ Qᵀ * Z * Q = diagInv3MH := by
  have hZorth : Zᵀ * Z = 1 := (Matrix.mem_orthogonalGroup_iff' (Fin 3) ℝ).mp
    (Matrix.mem_specialOrthogonalGroup_iff.mp hZ).1
  have hZdet : Z.det = 1 := (Matrix.mem_specialOrthogonalGroup_iff.mp hZ).2
  have hZsymm : Zᵀ = Z := by
    calc Zᵀ = Zᵀ * (Z * Z) := by rw [hsq, Matrix.mul_one]
      _ = (Zᵀ * Z) * Z := by rw [Matrix.mul_assoc]
      _ = Z := by rw [hZorth, Matrix.one_mul]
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
  obtain ⟨Q, hQtQ, hQQt, hQcol0⟩ := exists_orth_col0_mh e₀ he₀_norm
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
          = (Qᵀ * Z) *ᵥ (Q *ᵥ Pi.single 0 1) := by rw [Matrix.mulVec_mulVec]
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
  change D = diagInv3MH
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [diagInv3MH, hD00, hD01, hD02, hD10, hD11, hD12, hD20, hD21.trans hD12, hD22]

private lemma block_neg1_involution {A : Matrix (Fin 3) (Fin 3) ℝ}
    (h00 : A 0 0 = -1)
    (hb : A 0 1 = 0 ∧ A 0 2 = 0 ∧ A 1 0 = 0 ∧ A 2 0 = 0)
    (horth : Aᵀ * A = 1) (hdet : A.det = 1) :
    A * A = 1 := by
  rw [Matrix.det_fin_three] at hdet
  simp [h00, hb.1, hb.2.1, hb.2.2.1, hb.2.2.2] at hdet
  have hdet2 : A 1 1 * A 2 2 - A 1 2 * A 2 1 = -1 := by linarith
  have ho11 := congrFun (congrFun horth 1) 1
  have ho22 := congrFun (congrFun horth 2) 2
  simp only [Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three,
    Matrix.one_apply, ↓reduceIte, hb.1, hb.2.1] at ho11 ho22
  have hsumsq : (A 1 1 + A 2 2) ^ 2 + (A 1 2 - A 2 1) ^ 2 = 0 := by
    linear_combination ho11 + ho22 + 2 * hdet2
  have h22 : A 2 2 = -A 1 1 := by nlinarith [hsumsq]
  have h21 : A 2 1 = A 1 2 := by nlinarith [hsumsq]
  have hnorm : A 1 1 * A 1 1 + A 1 2 * A 1 2 = 1 := by
    rw [h21] at ho11; linarith
  ext i j; fin_cases i <;> fin_cases j <;>
    (simp [Matrix.mul_apply, Fin.sum_univ_three, h00, hb.1, hb.2.1, hb.2.2.1, hb.2.2.2,
      h22, h21]; try linarith)

private lemma block_pos1_so2 {A : Matrix (Fin 3) (Fin 3) ℝ}
    (h00 : A 0 0 = 1)
    (hb : A 0 1 = 0 ∧ A 0 2 = 0 ∧ A 1 0 = 0 ∧ A 2 0 = 0)
    (horth : Aᵀ * A = 1) (hdet : A.det = 1) :
    A 2 2 = A 1 1 ∧ A 2 1 = -A 1 2 := by
  rw [Matrix.det_fin_three] at hdet
  simp [h00, hb.1, hb.2.1, hb.2.2.1, hb.2.2.2] at hdet
  have hdet2 : A 1 1 * A 2 2 - A 1 2 * A 2 1 = 1 := by linarith
  have ho11 := congrFun (congrFun horth 1) 1
  have ho22 := congrFun (congrFun horth 2) 2
  simp only [Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three,
    Matrix.one_apply, ↓reduceIte, hb.1, hb.2.1] at ho11 ho22
  have hsumsq : (A 1 1 - A 2 2) ^ 2 + (A 1 2 + A 2 1) ^ 2 = 0 := by
    linear_combination ho11 + ho22 - 2 * hdet2
  exact ⟨by nlinarith [hsumsq], by nlinarith [hsumsq]⟩

private lemma block_so2_comm_mh {A B : Matrix (Fin 3) (Fin 3) ℝ}
    (hA : A 0 1 = 0 ∧ A 0 2 = 0 ∧ A 1 0 = 0 ∧ A 2 0 = 0 ∧ A 2 2 = A 1 1 ∧ A 2 1 = -A 1 2)
    (hB : B 0 1 = 0 ∧ B 0 2 = 0 ∧ B 1 0 = 0 ∧ B 2 0 = 0 ∧ B 2 2 = B 1 1 ∧ B 2 1 = -B 1 2) :
    A * B = B * A := by
  ext i j; fin_cases i <;> fin_cases j <;>
    (simp [Matrix.mul_apply, Fin.sum_univ_three, hA.1, hA.2.1, hA.2.2.1, hA.2.2.2.1,
      hA.2.2.2.2.1, hA.2.2.2.2.2, hB.1, hB.2.1, hB.2.2.1, hB.2.2.2.1,
      hB.2.2.2.2.1, hB.2.2.2.2.2]; try ring)

private lemma dicyclic_a_half_ne_one {n : ℕ} (hn : 0 < n) :
    DicyclicGroup.a (n : ZMod (2 * n)) ≠ 1 := by
  haveI : NeZero (2 * n) := ⟨by omega⟩
  intro h
  have hn0 : (n : ZMod (2 * n)) = 0 := by
    simpa [DicyclicGroup.one_def] using DicyclicGroup.a.inj h
  have hle : 2 * n ≤ n := Nat.le_of_dvd hn ((ZMod.natCast_eq_zero_iff n (2 * n)).mp hn0)
  omega

private lemma dicyclic_a_two_ne_one {n : ℕ} (hn : 2 ≤ n) :
    DicyclicGroup.a (2 : ZMod (2 * n)) ≠ 1 := by
  haveI : NeZero (2 * n) := ⟨by omega⟩
  intro h
  have h20 : ((2 : ℕ) : ZMod (2 * n)) = 0 := by
    simpa [DicyclicGroup.one_def] using DicyclicGroup.a.inj h
  have hle : 2 * n ≤ 2 := Nat.le_of_dvd (by norm_num) ((ZMod.natCast_eq_zero_iff 2 (2 * n)).mp h20)
  omega

/-- **NO FAITHFUL `SO(3)` EMBEDDING FOR ANY DICYCLIC GROUP `Dic_n` (`n ≥ 2`).**
Every homomorphism `φ : DicyclicGroup n →* SO(3)` (`n ≥ 2`) either kills the unique central
involution `a n` (cf. `DicyclicGroup.unique_involution`) OR kills `a 2`, and hence is NEVER
injective. Moreover, whenever `Even n` (including `Q₈ = Dic₂` and `Q₁₆ = Dic₄`), EVERY
`φ : Dic_n →* SO(3)` unconditionally kills `a n`. -/
theorem dicyclic_no_faithful_so3 {n : ℕ} (hn : 2 ≤ n)
    (φ : DicyclicGroup n →* Matrix.specialOrthogonalGroup (Fin 3) ℝ) :
    (φ (DicyclicGroup.a (n : ZMod (2 * n))) = 1 ∨
      φ (DicyclicGroup.a (2 : ZMod (2 * n))) = 1) ∧
    (Even n → φ (DicyclicGroup.a (n : ZMod (2 * n))) = 1) ∧
    ¬ Function.Injective φ := by
  haveI : NeZero (2 * n) := ⟨by omega⟩
  have ha2_ne := dicyclic_a_two_ne_one hn
  have han_ne := dicyclic_a_half_ne_one (by omega : 0 < n)
  have hor : φ (DicyclicGroup.a (n : ZMod (2 * n))) = 1 ∨
      φ (DicyclicGroup.a (2 : ZMod (2 * n))) = 1 := by
    by_cases hzn : φ (DicyclicGroup.a (n : ZMod (2 * n))) = 1
    · exact Or.inl hzn
    · right
      set z := DicyclicGroup.a (n : ZMod (2 * n))
      have hz_sq_g : z ^ 2 = 1 := by
        rw [sq, DicyclicGroup.a_mul_a, DicyclicGroup.one_def]
        congr 1
        have h : (n : ZMod (2 * n)) + (n : ZMod (2 * n)) = ((2 * n : ℕ) : ZMod (2 * n)) := by
          push_cast; ring
        rw [h, ZMod.natCast_self]
      have hz_ne_mat : (φ z).1 ≠ 1 := fun h => hzn (Subtype.ext h)
      have hz_sq_mat : (φ z).1 * (φ z).1 = 1 := by
        have h2 : φ z ^ 2 = 1 := by rw [← map_pow, hz_sq_g, map_one]
        simpa [sq] using congrArg Subtype.val h2
      obtain ⟨Q, hQtQ, hQQt, hQZQ⟩ := so3_involution_conj_diag_mh (φ z).2 hz_sq_mat hz_ne_mat
      let ψ : DicyclicGroup n →* Matrix (Fin 3) (Fin 3) ℝ :=
        { toFun := fun g => Qᵀ * (φ g).1 * Q
          map_one' := by
            rw [map_one]
            change Qᵀ * 1 * Q = 1
            rw [Matrix.mul_one, hQtQ]
          map_mul' := fun g h => by
            rw [map_mul]
            show Qᵀ * ((φ g).1 * (φ h).1) * Q = (Qᵀ * (φ g).1 * Q) * (Qᵀ * (φ h).1 * Q)
            calc Qᵀ * ((φ g).1 * (φ h).1) * Q
                = Qᵀ * (φ g).1 * (Q * Qᵀ) * (φ h).1 * Q := by rw [hQQt]; simp [Matrix.mul_assoc]
              _ = (Qᵀ * (φ g).1 * Q) * (Qᵀ * (φ h).1 * Q) := by simp [Matrix.mul_assoc] }
      have hψ_orth : ∀ g, (ψ g)ᵀ * ψ g = 1 := by
        intro g
        have hg : (φ g).1ᵀ * (φ g).1 = 1 :=
          (Matrix.mem_orthogonalGroup_iff' (Fin 3) ℝ).mp
            (Matrix.mem_specialOrthogonalGroup_iff.mp (φ g).2).1
        calc (Qᵀ * (φ g).1 * Q)ᵀ * (Qᵀ * (φ g).1 * Q)
            = Qᵀ * (φ g).1ᵀ * (Q * Qᵀ) * (φ g).1 * Q := by simp [Matrix.mul_assoc]
          _ = Qᵀ * ((φ g).1ᵀ * (φ g).1) * Q := by rw [hQQt]; simp [Matrix.mul_assoc]
          _ = 1 := by rw [hg, Matrix.mul_one, hQtQ]
      have hψ_det : ∀ g, (ψ g).det = 1 := by
        intro g
        have hQdet2 : Q.det * Q.det = 1 := by
          have h := congrArg Matrix.det hQtQ
          rw [Matrix.det_mul, Matrix.det_transpose, Matrix.det_one] at h
          exact h
        have hgd : (φ g).1.det = 1 := (Matrix.mem_specialOrthogonalGroup_iff.mp (φ g).2).2
        have h := show (ψ g).det = (Q.det * Q.det) * (φ g).1.det by
          simp only [ψ, MonoidHom.coe_mk, OneHom.coe_mk, Matrix.det_mul, Matrix.det_transpose]
          ring
        rw [h, hQdet2, hgd, mul_one]
      have hψ_block : ∀ g : DicyclicGroup n,
          ψ g 0 1 = 0 ∧ ψ g 0 2 = 0 ∧ ψ g 1 0 = 0 ∧ ψ g 2 0 = 0 := by
        intro g
        have hcomm : ψ g * diagInv3MH = diagInv3MH * ψ g := by
          rw [← hQZQ]
          change ψ g * ψ z = ψ z * ψ g
          rw [← map_mul, ← map_mul]
          congr 1
          exact Subgroup.mem_center_iff.mp (DicyclicGroup.a_half_mem_center n) g
        have h01 := congrFun (congrFun hcomm 0) 1
        have h02 := congrFun (congrFun hcomm 0) 2
        have h10 := congrFun (congrFun hcomm 1) 0
        have h20 := congrFun (congrFun hcomm 2) 0
        simp [diagInv3MH, Matrix.mul_apply, Fin.sum_univ_three] at h01 h02 h10 h20
        exact ⟨by linarith, by linarith, by linarith, by linarith⟩
      have hψ00_sq : ∀ g : DicyclicGroup n, (ψ g 0 0) ^ 2 = 1 := by
        intro g
        have h00 := congrFun (congrFun (hψ_orth g) 0) 0
        simp only [Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three,
          Matrix.one_apply, ↓reduceIte, (hψ_block g).2.2.1, (hψ_block g).2.2.2] at h00
        linear_combination h00
      have hx_sq_z : DicyclicGroup.genX n ^ 2 = z := by
        rw [DicyclicGroup.genX_sq_eq_genA_pow, DicyclicGroup.genA, DicyclicGroup.a_pow, mul_one]
      have hx00 : ψ (DicyclicGroup.genX n) 0 0 = 1 := by
        rcases sq_eq_one_iff.mp (hψ00_sq (DicyclicGroup.genX n)) with hp | hm
        · exact hp
        · exfalso
          have h1 : ψ (DicyclicGroup.genX n) * ψ (DicyclicGroup.genX n) = 1 :=
            block_neg1_involution hm (hψ_block _) (hψ_orth _) (hψ_det _)
          have hz1 : diagInv3MH = 1 := by
            rw [← hQZQ]
            change ψ z = 1
            rw [← hx_sq_z, sq, map_mul, h1]
          have h11 := congrFun (congrFun hz1 1) 1
          simp [diagInv3MH] at h11
          norm_num at h11
      have hψa2 : ψ (DicyclicGroup.a (2 : ZMod (2 * n))) = 1 := by
        have ha2_eq : DicyclicGroup.a (2 : ZMod (2 * n)) =
            DicyclicGroup.genA n * DicyclicGroup.genA n := by
          rw [DicyclicGroup.genA, DicyclicGroup.a_mul_a]; congr 1; norm_num
        rw [ha2_eq, map_mul]
        rcases sq_eq_one_iff.mp (hψ00_sq (DicyclicGroup.genA n)) with hap | ham
        · have hx_so2 := block_pos1_so2 hx00 (hψ_block _) (hψ_orth _) (hψ_det _)
          have ha_so2 := block_pos1_so2 hap (hψ_block _) (hψ_orth _) (hψ_det _)
          have hbx := hψ_block (DicyclicGroup.genX n)
          have hba := hψ_block (DicyclicGroup.genA n)
          have hcomm_xa : ψ (DicyclicGroup.genX n) * ψ (DicyclicGroup.genA n) =
              ψ (DicyclicGroup.genA n) * ψ (DicyclicGroup.genX n) :=
            block_so2_comm_mh
              ⟨hbx.1, hbx.2.1, hbx.2.2.1, hbx.2.2.2, hx_so2.1, hx_so2.2⟩
              ⟨hba.1, hba.2.1, hba.2.2.1, hba.2.2.2, ha_so2.1, ha_so2.2⟩
          have hconj := congrArg ψ (DicyclicGroup.genX_conj_genA n)
          simp only [map_mul] at hconj
          have hxinv : ψ (DicyclicGroup.genX n) * ψ (DicyclicGroup.genX n)⁻¹ = 1 := by
            rw [← map_mul, mul_inv_cancel, map_one]
          have hainv : ψ (DicyclicGroup.genA n) = ψ (DicyclicGroup.genA n)⁻¹ := by
            calc ψ (DicyclicGroup.genA n)
                = ψ (DicyclicGroup.genA n) * (ψ (DicyclicGroup.genX n) * ψ (DicyclicGroup.genX n)⁻¹) := by
                  rw [hxinv, Matrix.mul_one]
              _ = (ψ (DicyclicGroup.genA n) * ψ (DicyclicGroup.genX n)) * ψ (DicyclicGroup.genX n)⁻¹ := by
                  simp [Matrix.mul_assoc]
              _ = (ψ (DicyclicGroup.genX n) * ψ (DicyclicGroup.genA n)) * ψ (DicyclicGroup.genX n)⁻¹ := by
                  rw [hcomm_xa]
              _ = ψ (DicyclicGroup.genA n)⁻¹ := hconj
          calc ψ (DicyclicGroup.genA n) * ψ (DicyclicGroup.genA n)
              = ψ (DicyclicGroup.genA n) * ψ (DicyclicGroup.genA n)⁻¹ := by nth_rw 2 [hainv]
            _ = 1 := by rw [← map_mul, mul_inv_cancel, map_one]
        · exact block_neg1_involution ham (hψ_block _) (hψ_orth _) (hψ_det _)
      apply Subtype.ext
      calc (φ (DicyclicGroup.a (2 : ZMod (2 * n)))).1
          = (Q * Qᵀ) * (φ (DicyclicGroup.a (2 : ZMod (2 * n)))).1 * (Q * Qᵀ) := by
            rw [hQQt, Matrix.one_mul, Matrix.mul_one]
        _ = Q * ψ (DicyclicGroup.a (2 : ZMod (2 * n))) * Qᵀ := by
            simp [ψ, Matrix.mul_assoc]
        _ = Q * Qᵀ := by rw [hψa2, Matrix.mul_one]
        _ = 1 := hQQt
  have heven : Even n → φ (DicyclicGroup.a (n : ZMod (2 * n))) = 1 := by
    rintro ⟨m, rfl⟩
    rcases hor with h1 | h2
    · exact h1
    · have han_pow : DicyclicGroup.a ((m + m : ℕ) : ZMod (2 * (m + m))) =
          (DicyclicGroup.a (2 : ZMod (2 * (m + m)))) ^ m := by
        rw [DicyclicGroup.a_pow]
        congr 1
        push_cast
        ring
      rw [han_pow, map_pow, h2, one_pow]
  have hnotinj : ¬ Function.Injective φ := by
    intro hinj
    rcases hor with h1 | h2
    · exact han_ne (hinj (by rw [h1, map_one]))
    · exact ha2_ne (hinj (by rw [h2, map_one]))
  exact ⟨hor, heven, hnotinj⟩

/-- **MULTI-HOP `DicyclicGroup n →* SO(3)` OBSTRUCTION (`n ≥ 2`):**
for every `n ≥ 2` and every `φ : DicyclicGroup n →* SO(3)`, there is a nontrivial kernel element
`k ∈ {a n, a 2}` (`k ≠ 1`, `φ k = 1`) causing depth-invariant single-hop collision (with identical
image list `(perturbAt k w i).map φ = w.map φ`) at every word `w` and every hop `i < w.length`.
(For even `n`, see `dicyclic_even_multihop_central_so3_obstruction` where `k = a n` is central.) -/
theorem dicyclic_multihop_so3_obstruction {n : ℕ} (hn : 2 ≤ n)
    (φ : DicyclicGroup n →* Matrix.specialOrthogonalGroup (Fin 3) ℝ) :
    ∃ k : DicyclicGroup n,
      (k = DicyclicGroup.a (n : ZMod (2 * n)) ∨ k = DicyclicGroup.a (2 : ZMod (2 * n))) ∧
      k ≠ 1 ∧ φ k = 1 ∧
      ∀ w : List (DicyclicGroup n),
        k * w.prod ≠ w.prod ∧
        φ (k * w.prod) = φ w.prod ∧
        ∀ (i : ℕ), i < w.length →
          (perturbAt k w i).length = w.length ∧
          (perturbAt k w i).prod ≠ w.prod ∧
          (perturbAt k w i).map φ = w.map φ ∧
          φ (perturbAt k w i).prod = φ w.prod ∧
          ∀ x : DicyclicGroup n,
            (perturbAt k w i).prod * x ≠ w.prod * x ∧
            ((perturbAt k w i).map φ).prod * φ x = (w.map φ).prod * φ x := by
  have han_ne := dicyclic_a_half_ne_one (by omega : 0 < n)
  have ha2_ne := dicyclic_a_two_ne_one hn
  obtain ⟨hor, _, _⟩ := dicyclic_no_faithful_so3 hn φ
  rcases hor with h1 | h2
  · exact ⟨DicyclicGroup.a (n : ZMod (2 * n)), Or.inl rfl, han_ne, h1,
      fun w => multihop_kernel_obstruction φ han_ne h1 w⟩
  · exact ⟨DicyclicGroup.a (2 : ZMod (2 * n)), Or.inr rfl, ha2_ne, h2,
      fun w => multihop_kernel_obstruction φ ha2_ne h2 w⟩

/-- Central-sign specialization for even-order dicyclic groups (`Q₈ = Dic₂`, `Q₁₆ = Dic₄`, `Dic_{2m}`):
EVERY `φ : DicyclicGroup (2 * m) →* SO(3)` (`m ≥ 1`) kills the unique central involution `a (2 * m)`
and suffers depth-invariant central-sign multi-hop collapse at every hop `i < w.length`. -/
theorem dicyclic_even_multihop_central_so3_obstruction {m : ℕ} (hm : 1 ≤ m)
    (φ : DicyclicGroup (2 * m) →* Matrix.specialOrthogonalGroup (Fin 3) ℝ)
    (w : List (DicyclicGroup (2 * m))) :
    let z := DicyclicGroup.a ((2 * m : ℕ) : ZMod (2 * (2 * m)))
    z * w.prod ≠ w.prod ∧
    φ (z * w.prod) = φ w.prod ∧
    ∀ (i : ℕ), i < w.length →
      (perturbAt z w i).length = w.length ∧
      (perturbAt z w i).prod = z * w.prod ∧
      (perturbAt z w i).prod ≠ w.prod ∧
      (perturbAt z w i).map φ = w.map φ ∧
      φ (perturbAt z w i).prod = φ w.prod ∧
      ∀ x : DicyclicGroup (2 * m),
        (perturbAt z w i).prod * x ≠ w.prod * x ∧
        ((perturbAt z w i).map φ).prod * φ x = (w.map φ).prod * φ x := by
  have hker : φ (DicyclicGroup.a ((2 * m : ℕ) : ZMod (2 * (2 * m)))) = 1 :=
    (dicyclic_no_faithful_so3 (n := 2 * m) (by omega) φ).2.1 ⟨m, by omega⟩
  have hzne := dicyclic_a_half_ne_one (n := 2 * m) (by omega)
  exact multihop_central_sign_obstruction φ hzne (DicyclicGroup.a_half_mem_center (2 * m)) hker w

/-- Quarter-turn `90°` rotation matrix around axis `0` in `SO(3)` (order 4, squares to `diagInv3MH`). -/
private def rot90X : Matrix (Fin 3) (Fin 3) ℝ :=
  !![1, 0, 0; 0, 0, -1; 0, 1, 0]

private lemma rot90X_mem_SO3 : rot90X ∈ Matrix.specialOrthogonalGroup (Fin 3) ℝ := by
  rw [Matrix.mem_specialOrthogonalGroup_iff, Matrix.mem_orthogonalGroup_iff']
  refine ⟨?_, ?_⟩
  · ext i j; fin_cases i <;> fin_cases j <;> simp [rot90X, Matrix.mul_apply, Fin.sum_univ_three]
  · rw [Matrix.det_fin_three]; simp [rot90X]

private lemma rot90X_pow_four : (⟨rot90X, rot90X_mem_SO3⟩ : Matrix.specialOrthogonalGroup (Fin 3) ℝ) ^ 4 = 1 := by
  apply Subtype.ext
  change rot90X ^ 4 = 1
  rw [show (4 : ℕ) = 2 + 2 by rfl, pow_add, sq]
  ext i j; fin_cases i <;> fin_cases j <;> simp [rot90X, Matrix.mul_apply, Fin.sum_univ_three]

/-- **SHARPNESS WITNESS FOR `Even n` IN `dicyclic_no_faithful_so3`:**
for odd `n = 3` (`Dic₃`), there exists a homomorphism `φ : DicyclicGroup 3 →* SO(3)` (via
`dic3ToZMod4 : Dic₃ → ZMod 4` into the order-4 cyclic subgroup `⟨rot90X⟩ ⊂ SO(3)`) that does NOT
kill the central involution `a 3` (`φ (a 3) ≠ 1`), proving the `Even n` restriction is necessary. -/
theorem dic3_to_so3_z_ne_one :
    ∃ φ : DicyclicGroup 3 →* Matrix.specialOrthogonalGroup (Fin 3) ℝ,
      φ (DicyclicGroup.a (3 : ZMod 6)) ≠ 1 := by
  let r : Matrix.specialOrthogonalGroup (Fin 3) ℝ := ⟨rot90X, rot90X_mem_SO3⟩
  let φ : DicyclicGroup 3 →* Matrix.specialOrthogonalGroup (Fin 3) ℝ :=
    { toFun := fun g => r ^ (dic3ToZMod4 g).val
      map_one' := by
        have h0 : (dic3ToZMod4 (1 : DicyclicGroup 3)).val = 0 := by decide
        rw [h0, pow_zero]
      map_mul' := fun g h => by
        rw [dic3ToZMod4_mul, ← pow_add]
        have hmod : ((dic3ToZMod4 g + dic3ToZMod4 h).val : ℕ) =
            ((dic3ToZMod4 g).val + (dic3ToZMod4 h).val) % 4 := by
          exact ZMod.val_add (dic3ToZMod4 g) (dic3ToZMod4 h)
        rw [hmod]
        set s := (dic3ToZMod4 g).val + (dic3ToZMod4 h).val
        have hdiv : s = 4 * (s / 4) + s % 4 := (Nat.div_add_mod s 4).symm
        conv_rhs => rw [hdiv, pow_add, pow_mul, rot90X_pow_four, one_pow, one_mul] }
  refine ⟨φ, ?_⟩
  intro h1
  have hval : (dic3ToZMod4 (DicyclicGroup.a (3 : ZMod 6))).val = 2 := by decide
  have hsq : r ^ 2 = 1 := by
    have := h1
    change r ^ (dic3ToZMod4 (DicyclicGroup.a (3 : ZMod 6))).val = 1 at this
    rwa [hval] at this
  have hmat : rot90X * rot90X = 1 := by
    simpa [r, sq] using congrArg Subtype.val hsq
  have h11 := congrFun (congrFun hmat 1) 1
  simp [rot90X, Matrix.mul_apply, Fin.sum_univ_three] at h11
  norm_num at h11

end DicyclicSO3

/-- **MULTI-HOP `DihedralGroup n →* SU(2)` OBSTRUCTION (`n ≥ 3`):**
for EVERY `n ≥ 3`, EVERY `φ : DihedralGroup n →* SU(2)`, and EVERY word `w : List (DihedralGroup n)`:
1. The nontrivial rotation `r 2 ≠ 1` lies in `ker φ`, so perturbing any hop `i < w.length` by
   `r 2` changes the word product while leaving the image list and multi-hop transport unchanged;
2. Because `φ` has abelian image, `φ` is blind to word reversal (`φ w.prod = φ w.reverse.prod`). -/
theorem dihedral_multihop_su2_obstruction {n : ℕ} (hn : 3 ≤ n)
    (φ : DihedralGroup n →* SU2) (w : List (DihedralGroup n)) :
    let k : DihedralGroup n := DihedralGroup.r (2 : ZMod n)
    k ≠ 1 ∧
    φ k = 1 ∧
    k * w.prod ≠ w.prod ∧
    φ (k * w.prod) = φ w.prod ∧
    φ w.prod = φ w.reverse.prod ∧
    ∀ (i : ℕ), i < w.length →
      (perturbAt k w i).length = w.length ∧
      (perturbAt k w i).prod ≠ w.prod ∧
      (perturbAt k w i).map φ = w.map φ ∧
      φ (perturbAt k w i).prod = φ w.prod ∧
      ∀ x : DihedralGroup n,
        (perturbAt k w i).prod * x ≠ w.prod * x ∧
        ((perturbAt k w i).map φ).prod * φ x = (w.map φ).prod * φ x := by
  haveI : NeZero n := ⟨by omega⟩
  have hk_ne : (DihedralGroup.r (2 : ZMod n) : DihedralGroup n) ≠ 1 := by
    intro h
    have h20 : ((2 : ℕ) : ZMod n) = 0 := by
      have hinj := DihedralGroup.r.inj h
      simpa using hinj
    have hle : n ≤ 2 := Nat.le_of_dvd (by norm_num) ((ZMod.natCast_eq_zero_iff 2 n).mp h20)
    omega
  have hk_ker : φ (DihedralGroup.r (2 : ZMod n)) = 1 := by
    have h2 : (DihedralGroup.r (2 : ZMod n) : DihedralGroup n) =
        DihedralGroup.r (1 : ZMod n) * DihedralGroup.r (1 : ZMod n) := by
      rw [DihedralGroup.r_mul_r]; congr 1; norm_num
    rw [h2, map_mul, ← sq]
    exact (su2_sq_eq_one_iff _).mpr (dihedral_hom_su2_r φ 1)
  have hrev : φ w.prod = φ w.reverse.prod := by
    induction w with
    | nil => simp
    | cons g rest ih =>
      simp only [List.prod_cons, List.reverse_cons, List.prod_append, List.prod_nil, mul_one,
        map_mul, ih]
      exact dihedral_hom_su2_comm φ g rest.reverse.prod
  obtain ⟨hkp, hφk, hrest⟩ := multihop_kernel_obstruction φ hk_ne hk_ker w
  exact ⟨hk_ne, hk_ker, hkp, hφk, hrev, hrest⟩

/-- Central-sign specialization for `DihedralGroup (4 * m) →* SU(2)` (`m ≥ 1`, e.g. `D₄`, `D₈`):
`r (2 * m)` is a nontrivial central involution killed by every `φ : D_{4m} →* SU(2)`. -/
theorem dihedral_multihop_central_su2_obstruction {m : ℕ} (hm : 1 ≤ m)
    (φ : DihedralGroup (4 * m) →* SU2) (w : List (DihedralGroup (4 * m))) :
    let z : DihedralGroup (4 * m) := DihedralGroup.r ((2 * m : ℕ) : ZMod (4 * m))
    z * w.prod ≠ w.prod ∧
    φ (z * w.prod) = φ w.prod ∧
    ∀ (i : ℕ), i < w.length →
      (perturbAt z w i).length = w.length ∧
      (perturbAt z w i).prod = z * w.prod ∧
      (perturbAt z w i).prod ≠ w.prod ∧
      (perturbAt z w i).map φ = w.map φ ∧
      φ (perturbAt z w i).prod = φ w.prod ∧
      ∀ x : DihedralGroup (4 * m),
        (perturbAt z w i).prod * x ≠ w.prod * x ∧
        ((perturbAt z w i).map φ).prod * φ x = (w.map φ).prod * φ x := by
  haveI : NeZero (4 * m) := ⟨by omega⟩
  have hzne : (DihedralGroup.r ((2 * m : ℕ) : ZMod (4 * m)) : DihedralGroup (4 * m)) ≠ 1 := by
    intro h
    have h0 : ((2 * m : ℕ) : ZMod (4 * m)) = 0 := by simpa using DihedralGroup.r.inj h
    have hle : 4 * m ≤ 2 * m := Nat.le_of_dvd (by omega) ((ZMod.natCast_eq_zero_iff (2 * m) (4 * m)).mp h0)
    omega
  have hneg : -((2 * m : ℕ) : ZMod (4 * m)) = ((2 * m : ℕ) : ZMod (4 * m)) := by
    apply neg_eq_iff_add_eq_zero.mpr
    have h : ((2 * m : ℕ) : ZMod (4 * m)) + ((2 * m : ℕ) : ZMod (4 * m)) =
        ((4 * m : ℕ) : ZMod (4 * m)) := by push_cast; ring
    rw [h, ZMod.natCast_self]
  have hzc : (DihedralGroup.r ((2 * m : ℕ) : ZMod (4 * m)) : DihedralGroup (4 * m)) ∈
      Subgroup.center (DihedralGroup (4 * m)) := by
    rw [Subgroup.mem_center_iff]
    intro g
    cases g with
    | r i => rw [DihedralGroup.r_mul_r, DihedralGroup.r_mul_r, add_comm]
    | sr i =>
      rw [DihedralGroup.sr_mul_r, DihedralGroup.r_mul_sr]
      congr 1
      rw [sub_eq_add_neg, hneg]
  have hzker : φ (DihedralGroup.r ((2 * m : ℕ) : ZMod (4 * m))) = 1 := by
    have hpow : (DihedralGroup.r ((2 * m : ℕ) : ZMod (4 * m)) : DihedralGroup (4 * m)) =
        (DihedralGroup.r (m : ZMod (4 * m))) ^ 2 := by
      rw [sq, DihedralGroup.r_mul_r]; congr 1; push_cast; ring
    rw [hpow, map_pow]
    exact (su2_sq_eq_one_iff _).mpr (dihedral_hom_su2_r φ m)
  exact multihop_central_sign_obstruction φ hzne hzc hzker w

/-! ### Direct Instantiation 3: `Extraspecial32Minus →* SO(4)` (and `M_n(ℝ)` for `n < 8`) -/

private theorem extraspecial32Minus_zElem_mem_center :
    Extraspecial32Minus.zElem ∈ Subgroup.center Extraspecial32Minus := by
  rw [Subgroup.mem_center_iff]
  intro g
  revert g
  decide

/-- **MULTI-HOP `Extraspecial32Minus →* SO(4)` OBSTRUCTION:**
for EVERY homomorphism `φ : Extraspecial32Minus →* SO(4)` and EVERY word `w` of arbitrary depth `L`,
perturbing ANY hop `i < L` by the central involution `Extraspecial32Minus.zElem` (unique nontrivial
central element by `Extraspecial32Minus.center_eq`) changes the group product to
`zElem * w.prod ≠ w.prod` yet leaves the entire `SO(4)` image list and transport unchanged. -/
theorem extraspecial32Minus_multihop_so4_obstruction
    (φ : Extraspecial32Minus →* Matrix.specialOrthogonalGroup (Fin 4) ℝ)
    (w : List Extraspecial32Minus) :
    Extraspecial32Minus.zElem * w.prod ≠ w.prod ∧
    φ (Extraspecial32Minus.zElem * w.prod) = φ w.prod ∧
    ∀ (i : ℕ), i < w.length →
      (perturbAt Extraspecial32Minus.zElem w i).length = w.length ∧
      (perturbAt Extraspecial32Minus.zElem w i).prod = Extraspecial32Minus.zElem * w.prod ∧
      (perturbAt Extraspecial32Minus.zElem w i).prod ≠ w.prod ∧
      (perturbAt Extraspecial32Minus.zElem w i).map φ = w.map φ ∧
      φ (perturbAt Extraspecial32Minus.zElem w i).prod = φ w.prod ∧
      ∀ x : Extraspecial32Minus,
        (perturbAt Extraspecial32Minus.zElem w i).prod * x ≠ w.prod * x ∧
        ((perturbAt Extraspecial32Minus.zElem w i).map φ).prod * φ x = (w.map φ).prod * φ x :=
  multihop_central_sign_obstruction φ
    Extraspecial32Minus.zElem_ne_one
    extraspecial32Minus_zElem_mem_center
    (extraspecial32Minus_no_nonabelian_so4 φ).1
    w

/-- General real-matrix `n < 8` multi-hop obstruction for `Extraspecial32Minus`:
no `n < 8` real matrix homomorphism can distinguish central perturbation by `zElem` at any hop
`i < w.length`. -/
theorem extraspecial32Minus_multihop_real_lt_eight_obstruction {n : ℕ} (hn : n < 8)
    (σ : Extraspecial32Minus →* Matrix (Fin n) (Fin n) ℝ)
    (w : List Extraspecial32Minus) (i : ℕ) (hi : i < w.length) :
    (perturbAt Extraspecial32Minus.zElem w i).prod = Extraspecial32Minus.zElem * w.prod ∧
    (perturbAt Extraspecial32Minus.zElem w i).prod ≠ w.prod ∧
    (perturbAt Extraspecial32Minus.zElem w i).map σ = w.map σ ∧
    σ (perturbAt Extraspecial32Minus.zElem w i).prod = σ w.prod := by
  have hker := (extraspecial32Minus_no_nonabelian_real_lt_eight hn σ).1
  exact ⟨perturbAt_prod_of_mem_center extraspecial32Minus_zElem_mem_center w hi,
    perturbAt_prod_ne Extraspecial32Minus.zElem_ne_one w hi,
    map_perturbAt_of_ker σ hker w i,
    map_perturbAt_prod_of_ker σ hker w i⟩

/-! ## Part 4: Associativity Necessity for Compositionally Closed Transport (`quasigroup_24` Law) -/

/-- **PURE COMPOSITIONAL RIGHT-ACTION ASSOCIATIVITY NECESSITY (SET-LEVEL):**
requiring NO vector space or linearity, if `op : α → α → α` admits an injective encoding `U : α → S`
into any type `S` and step maps `M : α → S → S` satisfying `M b (U a) = U (op a b)` and
compositional consistency on `U` (`M (op b c) (U a) = M c (M b (U a))`), then `op` is associative. -/
theorem associative_of_faithful_right_action {α S : Type*} (op : α → α → α)
    (U : α → S) (hU : Function.Injective U)
    (M : α → S → S)
    (hstep : ∀ a b : α, M b (U a) = U (op a b))
    (hcomp : ∀ a b c : α, M (op b c) (U a) = M c (M b (U a))) :
    ∀ a b c : α, op (op a b) c = op a (op b c) := by
  intro a b c
  apply hU
  calc U (op (op a b) c)
      = M c (U (op a b)) := (hstep (op a b) c).symm
    _ = M c (M b (U a)) := by rw [hstep a b]
    _ = M (op b c) (U a) := (hcomp a b c).symm
    _ = U (op a (op b c)) := hstep a (op b c)

/-- **PURE COMPOSITIONAL LEFT-ACTION ASSOCIATIVITY NECESSITY (SET-LEVEL):**
dual left-action form on an arbitrary type `S` (no linearity required). -/
theorem associative_of_faithful_left_action {α S : Type*} (op : α → α → α)
    (U : α → S) (hU : Function.Injective U)
    (M : α → S → S)
    (hstep : ∀ a b : α, M a (U b) = U (op a b))
    (hcomp : ∀ a b c : α, M (op a b) (U c) = M a (M b (U c))) :
    ∀ a b c : α, op (op a b) c = op a (op b c) := by
  intro a b c
  apply hU
  calc U (op (op a b) c)
      = M (op a b) (U c) := (hstep (op a b) c).symm
    _ = M a (M b (U c)) := hcomp a b c
    _ = M a (U (op b c)) := by rw [hstep b c]
    _ = U (op a (op b c)) := hstep a (op b c)

/-- **LINEAR RIGHT-ACTION ASSOCIATIVITY NECESSITY THEOREM:**
specialization to `V →ₗ[ℝ] V`: if `U : α → V` is injective and `M : α → (V →ₗ[ℝ] V)` satisfies
step transport `M b (U a) = U (op a b)` and compositional closure `M (op b c) = M c ∘ₗ M b`, then
`op` is necessarily associative. -/
theorem associative_of_faithful_right_transport {α : Type*} (op : α → α → α)
    {V : Type*} [AddCommGroup V] [Module ℝ V]
    (U : α → V) (hU : Function.Injective U)
    (M : α → (V →ₗ[ℝ] V))
    (hstep : ∀ a b : α, M b (U a) = U (op a b))
    (hcomp : ∀ b c : α, M (op b c) = M c ∘ₗ M b) :
    ∀ a b c : α, op (op a b) c = op a (op b c) :=
  associative_of_faithful_right_action op U hU (fun b v => M b v) hstep
    (fun a b c => by rw [hcomp b c]; rfl)

/-- **LINEAR LEFT-ACTION ASSOCIATIVITY NECESSITY THEOREM:**
specialization to `V →ₗ[ℝ] V` with `M a (U b) = U (op a b)` and `M (op a b) = M a ∘ₗ M b`. -/
theorem associative_of_faithful_left_transport {α : Type*} (op : α → α → α)
    {V : Type*} [AddCommGroup V] [Module ℝ V]
    (U : α → V) (hU : Function.Injective U)
    (M : α → (V →ₗ[ℝ] V))
    (hstep : ∀ a b : α, M a (U b) = U (op a b))
    (hcomp : ∀ a b : α, M (op a b) = M a ∘ₗ M b) :
    ∀ a b c : α, op (op a b) c = op a (op b c) :=
  associative_of_faithful_left_action op U hU (fun a v => M a v) hstep
    (fun a b c => by rw [hcomp a b]; rfl)

/-- **POSITIVE COMPANION (STEP TRANSPORT WITHOUT COMPOSITIONAL CLOSURE ALWAYS EXISTS):**
for EVERY binary operation `op : α → α → α` (associative or NOT!), there exists an injective
linear encoding `U : α → (α →₀ ℝ)` and linear step operators `M : α → ((α →₀ ℝ) →ₗ[ℝ] (α →₀ ℝ))`
satisfying `M b (U a) = U (op a b)`. Hence the obstruction in
`nonassociative_loop_no_faithful_transport` comes strictly from requiring hop operators to compose
consistently with `op` (`hcomp`), NOT from linear capacity or step-by-step evaluation. -/
theorem step_transport_always_realizable {α : Type*} (op : α → α → α) :
    ∃ (U : α → (α →₀ ℝ)) (M : α → ((α →₀ ℝ) →ₗ[ℝ] (α →₀ ℝ))),
      Function.Injective U ∧ ∀ a b : α, M b (U a) = U (op a b) :=
  ⟨fun a => Finsupp.single a (1 : ℝ),
   fun b => Finsupp.lmapDomain ℝ ℝ (fun a => op a b),
   Finsupp.single_left_injective one_ne_zero,
   fun a b => by simp⟩

/-- **ASSOCIATIVITY NECESSITY FOR COMPOSITIONALLY CLOSED TRANSPORT (`quasigroup_24` / `d408` `J3` /
`d409` `M3`):**
ANY non-associative binary operation (`∃ a b c, op (op a b) c ≠ op a (op b c)`) admits ZERO
faithful transport realizations whose hop operators compose consistently with `op` (right-acting
`M (op b c) = M c ∘ₗ M b`, left-acting `M (op a b) = M a ∘ₗ M b`, or injective multiplicative
embedding into `V →ₗ[ℝ] V`) on any real vector space `V`. -/
theorem nonassociative_loop_no_faithful_transport {α : Type*} (op : α → α → α)
    (hnonassoc : ∃ a b c : α, op (op a b) c ≠ op a (op b c))
    (V : Type*) [AddCommGroup V] [Module ℝ V] :
    (¬ ∃ (U : α → V) (M : α → (V →ₗ[ℝ] V)),
      Function.Injective U ∧
      (∀ a b : α, M b (U a) = U (op a b)) ∧
      (∀ b c : α, M (op b c) = M c ∘ₗ M b)) ∧
    (¬ ∃ (U : α → V) (M : α → (V →ₗ[ℝ] V)),
      Function.Injective U ∧
      (∀ a b : α, M a (U b) = U (op a b)) ∧
      (∀ a b : α, M (op a b) = M a ∘ₗ M b)) ∧
    (¬ ∃ (M : α → (V →ₗ[ℝ] V)),
      Function.Injective M ∧
      (∀ a b : α, M (op a b) = M a ∘ₗ M b)) := by
  rcases hnonassoc with ⟨a, b, c, hne⟩
  refine ⟨?_, ?_, ?_⟩
  · rintro ⟨U, M, hU, hstep, hcomp⟩
    exact hne (associative_of_faithful_right_transport op U hU M hstep hcomp a b c)
  · rintro ⟨U, M, hU, hstep, hcomp⟩
    exact hne (associative_of_faithful_left_transport op U hU M hstep hcomp a b c)
  · rintro ⟨M, hM, hcomp⟩
    apply hne
    apply hM
    calc M (op (op a b) c)
        = M (op a b) ∘ₗ M c := hcomp (op a b) c
      _ = (M a ∘ₗ M b) ∘ₗ M c := by rw [hcomp a b]
      _ = M a ∘ₗ (M b ∘ₗ M c) := LinearMap.comp_assoc _ _ _
      _ = M a ∘ₗ M (op b c) := by rw [← hcomp b c]
      _ = M (op a (op b c)) := (hcomp a (op b c)).symm

/-- Explicit order-5 non-associative loop Cayley table on `Fin 5` (two-sided identity `0`, Latin
square property, non-associative triple `(1, 2, 4)`), serving as a finite non-vacuity witness. -/
def loop5Op : Fin 5 → Fin 5 → Fin 5
  | ⟨0, _⟩, y => y
  | ⟨1, _⟩, ⟨0, _⟩ => 1
  | ⟨1, _⟩, ⟨1, _⟩ => 0
  | ⟨1, _⟩, ⟨2, _⟩ => 3
  | ⟨1, _⟩, ⟨3, _⟩ => 4
  | ⟨1, _⟩, ⟨4, _⟩ => 2
  | ⟨2, _⟩, ⟨0, _⟩ => 2
  | ⟨2, _⟩, ⟨1, _⟩ => 4
  | ⟨2, _⟩, ⟨2, _⟩ => 0
  | ⟨2, _⟩, ⟨3, _⟩ => 1
  | ⟨2, _⟩, ⟨4, _⟩ => 3
  | ⟨3, _⟩, ⟨0, _⟩ => 3
  | ⟨3, _⟩, ⟨1, _⟩ => 2
  | ⟨3, _⟩, ⟨2, _⟩ => 4
  | ⟨3, _⟩, ⟨3, _⟩ => 0
  | ⟨3, _⟩, ⟨4, _⟩ => 1
  | ⟨4, _⟩, ⟨0, _⟩ => 4
  | ⟨4, _⟩, ⟨1, _⟩ => 3
  | ⟨4, _⟩, ⟨2, _⟩ => 1
  | ⟨4, _⟩, ⟨3, _⟩ => 2
  | ⟨4, _⟩, ⟨4, _⟩ => 0

theorem loop5Op_is_loop :
    (∀ x : Fin 5, loop5Op 0 x = x ∧ loop5Op x 0 = x) ∧
    (∀ a y : Fin 5, ∃! x : Fin 5, loop5Op a x = y) ∧
    (∀ b y : Fin 5, ∃! x : Fin 5, loop5Op x b = y) := by
  refine ⟨by decide, fun a y => ?_, fun b y => ?_⟩
  · have h : ∃ x : Fin 5, loop5Op a x = y ∧ ∀ x' : Fin 5, loop5Op a x' = y → x' = x := by
      revert a y; decide
    rcases h with ⟨x, hx, huniq⟩
    exact ⟨x, hx, huniq⟩
  · have h : ∃ x : Fin 5, loop5Op x b = y ∧ ∀ x' : Fin 5, loop5Op x' b = y → x' = x := by
      revert b y; decide
    rcases h with ⟨x, hx, huniq⟩
    exact ⟨x, hx, huniq⟩

theorem loop5Op_nonassociative :
    ∃ a b c : Fin 5, loop5Op (loop5Op a b) c ≠ loop5Op a (loop5Op b c) :=
  ⟨1, 2, 4, by decide⟩

/-- Non-vacuity certification: the explicit order-5 loop `loop5Op` admits ZERO faithful
compositionally closed linear transport realizations on any real vector space `V`. -/
theorem loop5_nonassociative_no_faithful_transport
    (V : Type*) [AddCommGroup V] [Module ℝ V] :
    (¬ ∃ (U : Fin 5 → V) (M : Fin 5 → (V →ₗ[ℝ] V)),
      Function.Injective U ∧
      (∀ a b : Fin 5, M b (U a) = U (loop5Op a b)) ∧
      (∀ b c : Fin 5, M (loop5Op b c) = M c ∘ₗ M b)) ∧
    (¬ ∃ (U : Fin 5 → V) (M : Fin 5 → (V →ₗ[ℝ] V)),
      Function.Injective U ∧
      (∀ a b : Fin 5, M a (U b) = U (loop5Op a b)) ∧
      (∀ a b : Fin 5, M (loop5Op a b) = M a ∘ₗ M b)) ∧
    (¬ ∃ (M : Fin 5 → (V →ₗ[ℝ] V)),
      Function.Injective M ∧
      (∀ a b : Fin 5, M (loop5Op a b) = M a ∘ₗ M b)) :=
  nonassociative_loop_no_faithful_transport loop5Op loop5Op_nonassociative V

/-! ## Registered Rung-0 nodes -/

def node_matrix_vec_transport_foldl : NodeMeta :=
  { decl := ``matrix_vec_transport_foldl, rung := 0, kind := .proven, root := .mathematics,
    title := "ARBITRARY-DEPTH HOMOMORPHIC MATRIX TRANSPORT: sequential multi-hop transport w.foldl (fun acc g => ρ g *ᵥ acc) v along any finite word w equals ρ w.reverse.prod *ᵥ v as an exact algebraic identity over ℝ",
    paper := "MultiHopCompositionObstruction.lean; N2-4; d409" }

def node_counterfactual_multihop_steering : NodeMeta :=
  { decl := ``counterfactual_multihop_steering, rung := 0, kind := .proven, root := .mathematics,
    title := "EXACT MULTI-HOP STEERING & INVERSE RECOVERY: for any group homomorphism ρ : G →* H into a monoid H, if w.prod * x = y then (w.map ρ).prod * ρ x = ρ y, w.foldr (fun g acc => ρ g * acc) (ρ x) = ρ y, and reversed-inverse word invWord w = w.reverse.map (·⁻¹) recovers ρ x identically",
    paper := "MultiHopCompositionObstruction.lean; N2-4; d409" }

def node_multihop_kernel_obstruction : NodeMeta :=
  { decl := ``multihop_kernel_obstruction, rung := 0, kind := .proven, root := .mathematics,
    title := "DEPTH-INVARIANT KERNEL OBSTRUCTION: if φ : G →* H kills a nontrivial element z ≠ 1, perturbing any single hop i < w.length by z changes the word product while leaving the entire image list (perturbAt z w i).map φ = w.map φ and multi-hop transport identically unchanged",
    paper := "MultiHopCompositionObstruction.lean; N2-4; d409" }

def node_multihop_central_sign_obstruction : NodeMeta :=
  { decl := ``multihop_central_sign_obstruction, rung := 0, kind := .proven, root := .mathematics,
    title := "DEPTH-INVARIANT CENTRAL-SIGN OBSTRUCTION: if φ : G →* H kills a nontrivial central element z ∈ center G, perturbing any single hop i < w.length by z yields (perturbAt z w i).prod = z * w.prod ≠ w.prod with identical image list (perturbAt z w i).map φ = w.map φ at every depth",
    paper := "MultiHopCompositionObstruction.lean; N2-4; d409" }

def node_binaryTetrahedral_multihop_so3_obstruction : NodeMeta :=
  { decl := ``binaryTetrahedral_multihop_so3_obstruction, rung := 0, kind := .proven, root := .mathematics,
    title := "MULTI-HOP BinaryTetrahedral →* SO(3) OBSTRUCTION: every homomorphism φ : BinaryTetrahedral →* SO(3) suffers depth-invariant central-sign collapse on BinaryTetrahedral.zElem at every hop i < w.length (identical image list w.map φ)",
    paper := "MultiHopCompositionObstruction.lean; N2-4; d406; d409" }

def node_dicyclic_no_faithful_so3 : NodeMeta :=
  { decl := ``dicyclic_no_faithful_so3, rung := 0, kind := .proven, root := .mathematics,
    title := "NO FAITHFUL SO(3) EMBEDDING FOR ANY DICYCLIC GROUP DicyclicGroup n (n ≥ 2): every φ : DicyclicGroup n →* SO(3) kills a n or a 2 (unconditionally a n when Even n) and is non-injective",
    paper := "MultiHopCompositionObstruction.lean; d400; d409" }

def node_dicyclic_multihop_so3_obstruction : NodeMeta :=
  { decl := ``dicyclic_multihop_so3_obstruction, rung := 0, kind := .proven, root := .mathematics,
    title := "MULTI-HOP DicyclicGroup n →* SO(3) OBSTRUCTION (n ≥ 2): every homomorphism φ : DicyclicGroup n →* SO(3) admits a nontrivial kernel element k ∈ {a n, a 2} causing depth-invariant single-hop collision with identical image list w.map φ at every depth",
    paper := "MultiHopCompositionObstruction.lean; d400; d409" }

def node_dihedral_multihop_su2_obstruction : NodeMeta :=
  { decl := ``dihedral_multihop_su2_obstruction, rung := 0, kind := .proven, root := .mathematics,
    title := "MULTI-HOP DihedralGroup n →* SU(2) OBSTRUCTION (n ≥ 3): every homomorphism φ : DihedralGroup n →* SU(2) kills r 2 ≠ 1 (causing single-hop collision with identical image list w.map φ at every i < w.length) and is blind to word reversal (φ w.prod = φ w.reverse.prod)",
    paper := "MultiHopCompositionObstruction.lean; d400; d409" }

def node_extraspecial32Minus_multihop_so4_obstruction : NodeMeta :=
  { decl := ``extraspecial32Minus_multihop_so4_obstruction, rung := 0, kind := .proven, root := .mathematics,
    title := "MULTI-HOP Extraspecial32Minus →* SO(4) OBSTRUCTION: every homomorphism φ : Extraspecial32Minus →* SO(4) suffers depth-invariant central-sign collapse on Extraspecial32Minus.zElem at every hop i < w.length (identical image list w.map φ)",
    paper := "MultiHopCompositionObstruction.lean; d404; d409" }

def node_nonassociative_loop_no_faithful_transport : NodeMeta :=
  { decl := ``nonassociative_loop_no_faithful_transport, rung := 0, kind := .proven, root := .mathematics,
    title := "ASSOCIATIVITY NECESSITY FOR COMPOSITIONALLY CLOSED TRANSPORT (quasigroup_24 LAW): any non-associative binary operation admits ZERO faithful transport realizations whose hop operators compose consistently with op (M(op b c) = M c ∘ₗ M b or M(op a b) = M a ∘ₗ M b) on any real vector space V",
    paper := "MultiHopCompositionObstruction.lean; d408 J3; d409 M3" }

def node_step_transport_always_realizable : NodeMeta :=
  { decl := ``step_transport_always_realizable, rung := 0, kind := .proven, root := .mathematics,
    title := "POSITIVE COMPANION (STEP TRANSPORT WITHOUT COMPOSITIONAL CLOSURE): every binary operation op : α → α → α (including non-associative loops) admits an injective linear encoding U : α → (α →₀ ℝ) and linear step operators M b (U a) = U (op a b), isolating operator compositionality as the exact associativity gate",
    paper := "MultiHopCompositionObstruction.lean; d408 J3; d409 M3" }

end Foundation.Rung0.MultiHopCompositionObstruction
