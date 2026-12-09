/-
Rung 0 (substrate) — THE UNIVERSAL GEOMETRIC CLIFFORD MOTHER PRIMITIVE:
one coordinate-free multivector coherence law on `CliffordAlgebra Q`, from which
the abelian (`Kuramoto` / `U(1)` = `Spin(2)` ⊂ `Cl⁺_{0,2}`) and non-abelian
(`MotherPrimitive` / `MotherSpineSU2SL` / `SU(2)` = `Spin(3)` ⊂ `Cl⁺_{0,3}`)
sectors, compact Euclidean bivector block-splitting (`𝔰𝔬(p) ⊕ 𝔰𝔬(q) ⊕ mixed`),
and the generalized group Coherence Learning Rule (`CliffordCLR` on `BesselFamily.In`)
all descend as exact kernel-certified theorems.

FOUR-PART ARCHITECTURE (6 registered Rung-0 `NodeMeta` nodes: 2 pure `spine_law_strict`
rooting equalities + 4 `standalone_mathematics` theorems; fully kernel-verified,
strictly `[propext, Classical.choice, Quot.sound]`, zero extra postulates):

1. **Universal Geometric Clifford Mother Primitive on `CliffordAlgebra Q`** (`root := .mathematics`):
   * Abstract reversion-invariant symmetric scalar trace `CliffordTrace Q`
     (`tr0 : CliffordAlgebra Q →ₗ[ℝ] ℝ`, `tr0 (reverse x) = tr0 x`, `tr0 (x * y) = tr0 (y * x)`;
     unit normalization `tr0 1 = 1` is proved on the concrete realizations `traceCl02`/`traceCl03`).
   * Left-reversion-unit predicate `IsSpinRotor g := CliffordAlgebra.reverse g * g = 1`
     (strictly broader than `Spin(n)` for `n ≥ 6` or non-even multivectors, making Part 1's
     gauge-invariance laws more general).
   * `cliffordBond T R u v := T.tr0 (CliffordAlgebra.reverse u * R * v)`,
     `cliffordMotherEnergy T K R Ψ := - ∑ i, ∑ j, K i j * cliffordBond T (R i j) (Ψ i) (Ψ j)`,
     `cliffordHolonomy` (ordered `List.foldl (· * ·) 1`), and `cliffordPlaquette T R_loop := T.tr0 R_loop`.
   * Exact reciprocal bond symmetry (`cliffordBond_symm`), exact local gauge invariance of
     `cliffordBond` and `cliffordMotherEnergy`, shared discrete gauge invariance of spin-connection
     and lattice-gauge closed-loop plaquette holonomies (`cliffordPlaquette_loop_spin_gauge_inv`),
     and flat-ambient Fréchet differential (`cliffordBond_comp_hasFDerivAt`) plus full-energy
     directional variation (`cliffordMotherEnergy_hasDerivAt_line`).

2. **Exact Specializations Encompassing `Kuramoto`, `MotherPrimitive`, & `MotherSpineSU2SL`**
   (`cliffordMotherEnergy_cl02_eq_kuramoto` registered `root := .spine`; broader algebraic/SU(2)
   bundle registered `root := .mathematics`; Bridge 2(a) Clifford-algebra lift `Spin(3) ≃* SU(2)`):
   * Negative-definite quadratic form `Q_neg n` (`Q_neg n v = - ∑ k, (v k)^2`).
   * **Specialization A (`Cl⁺_{0,2} ≅ ℂ`, `Spin(2) ≃* U(1)`):**
     explicit `complexToCl02 : ℂ →ₐ[ℝ] CliffordAlgebra (Q_neg 2)`, faithful quaternion
     realization `cl02ToQuat : CliffordAlgebra (Q_neg 2) →ₐ[ℝ] ℍ`, exact `traceCl02` (`tr0 1 = 1`),
     even-subalgebra isomorphism `evenCl02EquivComplex : CliffordAlgebra.even (Q_neg 2) ≃ₐ[ℝ] ℂ`,
     bundled group isomorphism `spin2MulEquivU1 : Spin2 ≃* unitary ℂ`, and EXACT equalities
     `cliffordMotherEnergy traceCl02 K 1 (complexToCl02 ∘ exp(iφ)) = motherEnergy ... = kuramotoEnergy K φ`.
   * **Specialization B (`Cl⁺_{0,3} ≅ ℍ`, `Spin(3) ≃* SU(2)`):**
     explicit `quatToCl03 : ℍ →ₐ[ℝ] CliffordAlgebra (Q_neg 3)` (`i ↦ e₁e₂`, `j ↦ e₂e₀`, `k ↦ e₀e₁`),
     faithful `ℍ × ℍ` trace `traceCl03` (`tr0 1 = 1`, reversion-invariant on ALL of `Cl_{0,3}`,
     including the pseudoscalar `e₀e₁e₂`), exact matrix representation `cl03ToMat2C` agreeing
     identically with `Quaternion.toMatrixℂ` on `quatToCl03`, even-subalgebra isomorphism
     `evenCl03EquivQuat : CliffordAlgebra.even (Q_neg 3) ≃ₐ[ℝ] ℍ`, bundled group isomorphism
     `spin3MulEquivSU2 : Spin3 ≃* Matrix.specialUnitaryGroup (Fin 2) ℂ` (Bridge 2(a)
     Clifford-algebra lift, riding `Foundation.Upstream.QuaternionSU2`, zero spurious non-unitary
     matrices), exact energy matching `cliffordMotherEnergy ... = quatCartesianEnergy Q q` and
     `2 * cliffordMotherEnergy ... = motherEnergy ...`, and explicit non-abelian witness
     `u_A * u_B ≠ u_B * u_A` in `Spin3` contrasted with commutativity of `Spin2`.

3. **Compact Euclidean `𝔰𝔬(p + q)` Block-Splitting (`Gravity ⊕ Gauge ⊕ Mixed`) & Arithmetic
   Spinor-Dimension Identities** (`root := .mathematics`):
   * On `SkewMat n := { A : Matrix (Fin n) (Fin n) ℝ // Aᵀ = -A }` (standalone matrix realization
     of compact Euclidean `𝔰𝔬(n)` — NOT Lorentzian `𝔰𝔬(1, 3)` / `𝔰𝔬(1, 13)`, and NOT formally
     mapped into degree-2 bivectors of `CliffordAlgebra (Q_neg n)` here) with commutator
     `lieBracket A B = A * B - B * A`:
     orthogonal skew-preserving block decomposition `A = projGravity p q A + projGauge p q A + projMixed p q A`,
     Coleman–Mandula-compatible block commutation `[projGravity A, projGauge B] = 0`, subalgebra
     closure of Gravity and Gauge, bifundamental action on Mixed, Cartan symmetric-space grading
     `[Mixed, Mixed] ⊂ Gravity ⊕ Gauge`, Lie skew-symmetry & Jacobi identity, exact dimension
     identity `p*(p-1)/2 + q*(q-1)/2 + p*q = (p+q)*(p+q-1)/2` matching the upper-triangular index-set
     cardinality `(upperPairs n).card`, and exact dimension counts `(4, 10)` (`6 + 45 + 40 = 91`,
     where `6` is compact Euclidean `𝔰𝔬(4)`, matching `𝔰𝔬(1, 3)` in real dimension and block-grading
     structure only) and `(1, 10)` (`0 + 45 + 10 = 55`).
   * The identities `2^(14/2 - 1) = 64 = 2*16 + 2*16` and `2^(11/2) = 32 = 16 + 16` are
     **arithmetic spinor-dimension identities only** (no explicit `Spin(14)` / `Spin(11)` spinor
     module construction or branching rule is formalized here).

4. **Generalized Group Clearing Law (`CliffordCLR` on `BesselFamily.In`)**
   (`cliffordCLR_U1_eq_spine_clr` registered `root := .spine`; full Bessel / `SU(2)` activation
   bundle registered `root := .mathematics`):
   * `R_U1 K := In 1 K / In 0 K` and `R_SU2 K := In 2 (2 * K) / In 1 (2 * K)`.
   * Exact `Spine.clr` specialization on the aligned `Δφ = 0` single-bond slice
     (`cliffordCLR_U1 η c K = Spine.clr η c 0 K`, where `c` is the coupling cost `λ = 1/r`,
     distinct from bond alignment `cos Δφ`), exact Bessel recurrence reduction
     (`R_SU2 K = 1 / R0 (2 * K) - 1 / K`), exact `SU(2)` character-potential gradient flow
     (`cliffordCLR_SU2_is_gradient`), Poisson integral `I₃(x) = (x³ / (15π)) ∫₀^π e^{x cos θ} sin⁶θ dθ`,
     order-2 modified Bessel Turán inequality `I₁(x) * I₃(x) < I₂(x)²` (via `D₂'(x) = (2/x) I₁(x) I₃(x) > 0`),
     strict antitonicity of `R_SU2 K / K`, and the EXACT universal critical threshold `r_c = 4`:
     `(∃! K, 0 < K ∧ cliffordCLR_SU2 η (1 / r) K = 0) ↔ 4 < r` (and identically for `U(1)`),
     with explicit bracket `1 - 4/r < K_SU2 < r/2`, simultaneous unique positive activation at the
     imported lattice parameters `(r_4D, r_5D) = (5, 7)`, and exact death at `r ≤ 4`.

HONEST SCOPE (explicit exclusions — do not round up):
- **Bridge 2(a) only (Part 2):** `spin3MulEquivSU2` and `bridge2_spin3_iff_su2` establish the
  Bridge 2(a) Clifford-algebra lift (`Spin(3) ≃* SU(2)` group/manifold bijection, riding
  `Foundation.Upstream.QuaternionSU2`). Bridge 2(b) (`tangentProj` equivariance, in
  `BridgeSU2.lean`) and Bridges 1 & 3 (Riesz gradient vector / induced-metric Lohe flow, in
  `BridgeRiesz.lean` and `BridgeLohe.lean`) live in separate files and are NOT proved here.
- **Compact Euclidean `𝔰𝔬(n)` & arithmetic spinor counts (Part 3):** `SkewMat n` models compact
  Euclidean `𝔰𝔬(n)` (`Aᵀ = -A`), not Lorentzian `𝔰𝔬(1, 3)` / `𝔰𝔬(1, 13)`, and is not formally
  mapped into `CliffordAlgebra (Q_neg n)` degree-2 bivectors here; `64 = 2*16 + 2*16` and
  `32 = 16 + 16` are arithmetic spinor-dimension identities only (no spinor module or branching
  rule is constructed here).
- **Single-bond aligned slice & carried/imported inputs (Part 4):** `cliffordCLR_U1` and
  `cliffordCLR_SU2` act on the aligned (`Δφ = 0`) single-bond slice with cost parameter `c = λ = 1/r`
  (distinct from bond alignment `cos Δφ`); the `SU(2)` Haar-measure / Weyl-integral origin of
  `R_SU2(K) = I₂(2K)/I₁(2K)` is carried context (defined here directly via `BesselFamily.In`); and
  `(r_4D, r_5D) = (5, 7)` are imported coordination parameters.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.MotherSpineSU2SL
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.BesselDeriv
import Foundation.Rung0_Substrate.BesselFamily
import Foundation.Rung0_Substrate.BesselTuran
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung0_Substrate.EntropySpectrum
import Foundation.Rung0_Substrate.ProjectedAscent
import Foundation.Rung0_Substrate.SettledLattice
import Foundation.Rung0_Substrate.Spine
import Foundation.Upstream.QuaternionSU2

namespace Foundation.Rung0.CliffordMotherPrimitive

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.Spine
open Foundation.Rung0.MotherSpineSU2SL
open Foundation.Bessel
open Real Set Filter Topology intervalIntegral MeasureTheory
open scoped Matrix Quaternion

/-! ##########################################################################################
    PART 1 — UNIVERSAL GEOMETRIC CLIFFORD MOTHER PRIMITIVE ON `CliffordAlgebra Q`
    ########################################################################################## -/

section UniversalClifford

variable {V : Type*} [AddCommGroup V] [Module ℝ V] {Q : QuadraticForm ℝ V}

/-- An abstract reversion-invariant symmetric scalar trace functional on `CliffordAlgebra Q`.
No matrix representation or dimension is hardcoded; concrete realizations for `Cl_{0,2}` and
`Cl_{0,3}` are constructed in Part 2. -/
structure CliffordTrace (Q : QuadraticForm ℝ V) where
  /-- Scalar-part / trace functional `CliffordAlgebra Q →ₗ[ℝ] ℝ` (unit normalization `tr0 1 = 1`
  is proved separately on the concrete realizations `traceCl02` and `traceCl03`). -/
  tr0 : CliffordAlgebra Q →ₗ[ℝ] ℝ
  /-- Invariance under Clifford reversion `x ↦ x̃`. -/
  tr0_reverse : ∀ x, tr0 (CliffordAlgebra.reverse x) = tr0 x
  /-- Cyclic trace symmetry `tr₀(xy) = tr₀(yx)`. -/
  tr0_mul_comm : ∀ x y, tr0 (x * y) = tr0 (y * x)

/-- Left-reversion-unit predicate in `CliffordAlgebra Q`: `g̃ g = 1`.
NOTE (exact scope): this predicate is strictly broader than the genuine `Spin(n)` group for
`n ≥ 6` or non-even multivectors, which makes Part 1's gauge-invariance theorems *more* general;
for `n = 2, 3`, intersecting with `CliffordAlgebra.even` recovers genuine `Spin(2)` and `Spin(3)`
exact in Part 2. -/
def IsSpinRotor (g : CliffordAlgebra Q) : Prop :=
  CliffordAlgebra.reverse g * g = 1

/-- The identity `1` is a Spin rotor. -/
theorem isSpinRotor_one : IsSpinRotor (1 : CliffordAlgebra Q) := by
  unfold IsSpinRotor
  rw [CliffordAlgebra.reverse.map_one, mul_one]

/-- Spin rotors are closed under multiplication. -/
theorem isSpinRotor_mul {g h : CliffordAlgebra Q}
    (hg : IsSpinRotor g) (hh : IsSpinRotor h) : IsSpinRotor (g * h) := by
  unfold IsSpinRotor at *
  rw [CliffordAlgebra.reverse.map_mul]
  calc CliffordAlgebra.reverse h * CliffordAlgebra.reverse g * (g * h)
      = CliffordAlgebra.reverse h * (CliffordAlgebra.reverse g * g) * h := by simp [mul_assoc]
    _ = CliffordAlgebra.reverse h * 1 * h := by rw [hg]
    _ = 1 := by rw [mul_one]; exact hh

/-- The universal Clifford bond pairing `⟨ũ R v⟩₀ = tr₀(reverse u * R * v)`. -/
def cliffordBond (T : CliffordTrace Q) (R u v : CliffordAlgebra Q) : ℝ :=
  T.tr0 (CliffordAlgebra.reverse u * R * v)

/-- The universal Clifford Mother Energy on any finite graph `ι`:
`H_Cl(Ψ; R) = - ∑_{i, j} K_{ij} ⟨Ψ̃_i R_{ij} Ψ_j⟩₀`. -/
def cliffordMotherEnergy {ι : Type*} [Fintype ι] (T : CliffordTrace Q)
    (K : ι → ι → ℝ) (R : ι → ι → CliffordAlgebra Q) (Ψ : ι → CliffordAlgebra Q) : ℝ :=
  - ∑ i, ∑ j, K i j * cliffordBond T (R i j) (Ψ i) (Ψ j)

/-- Ordered holonomy product along a list of link elements: `List.foldl (· * ·) 1`. -/
def cliffordHolonomy (links : List (CliffordAlgebra Q)) : CliffordAlgebra Q :=
  links.foldl (· * ·) 1

/-- The universal plaquette / Wilson-loop scalar observable `tr₀(R_loop)`. -/
def cliffordPlaquette (T : CliffordTrace Q) (R_loop : CliffordAlgebra Q) : ℝ :=
  T.tr0 R_loop

/-- Ordered link list along a path starting at `a` through vertices `bs`. -/
def pathLinks {ι : Type*} (R : ι → ι → CliffordAlgebra Q) :
    ι → List ι → List (CliffordAlgebra Q)
  | _, [] => []
  | a, b :: bs => R a b :: pathLinks R b bs

/-- Ordered link list around a closed vertex loop `(v₀, v₁, ..., v_{m-1})` returning to `v₀`
(`m = vs.length + 1 ≥ 1`). -/
def loopLinks {ι : Type*} (R : ι → ι → CliffordAlgebra Q) (v₀ : ι) (vs : List ι) :
    List (CliffordAlgebra Q) :=
  pathLinks R v₀ (vs ++ [v₀])

/-- Left-multiplication extraction for `List.foldl (· * ·)`. -/
private theorem foldl_mul_eq {M : Type*} [Monoid M] (acc : M) (l : List M) :
    l.foldl (· * ·) acc = acc * l.foldl (· * ·) 1 := by
  induction l generalizing acc with
  | nil => simp
  | cons x xs ih =>
    simp only [List.foldl_cons, one_mul]
    rw [ih (acc * x), ih x, mul_assoc]

/-- `cliffordHolonomy` on a cons list pulls the head link out on the left. -/
theorem cliffordHolonomy_cons (x : CliffordAlgebra Q) (xs : List (CliffordAlgebra Q)) :
    cliffordHolonomy (x :: xs) = x * cliffordHolonomy xs := by
  unfold cliffordHolonomy
  simp only [List.foldl_cons, one_mul]
  exact foldl_mul_eq x xs

/-- `cliffordHolonomy` of a single link is that link. -/
theorem cliffordHolonomy_singleton (x : CliffordAlgebra Q) :
    cliffordHolonomy [x] = x := by
  simp [cliffordHolonomy]

/-- **Reciprocal Bond Symmetry** (generalizing `MotherPrimitive.motherEnergy_bond_symm` to every
`CliffordAlgebra Q`): if `R j i = reverse (R i j)`, then the bond `(i, j)` equals `(j, i)`. -/
theorem cliffordBond_symm (T : CliffordTrace Q)
    {R_ij R_ji : CliffordAlgebra Q} (hR : R_ji = CliffordAlgebra.reverse R_ij)
    (u v : CliffordAlgebra Q) :
    cliffordBond T R_ij u v = cliffordBond T R_ji v u := by
  unfold cliffordBond
  rw [← T.tr0_reverse (CliffordAlgebra.reverse u * R_ij * v)]
  rw [CliffordAlgebra.reverse.map_mul, CliffordAlgebra.reverse.map_mul,
    CliffordAlgebra.reverse_reverse, ← hR, mul_assoc]

/-- Graph-indexed form of reciprocal bond symmetry. -/
theorem cliffordMotherEnergy_bond_symm {ι : Type*} (T : CliffordTrace Q)
    (R : ι → ι → CliffordAlgebra Q) (Ψ : ι → CliffordAlgebra Q)
    (hR : ∀ i j, R j i = CliffordAlgebra.reverse (R i j)) (i j : ι) :
    cliffordBond T (R i j) (Ψ i) (Ψ j) = cliffordBond T (R j i) (Ψ j) (Ψ i) :=
  cliffordBond_symm T (hR i j) (Ψ i) (Ψ j)

/-- **Exact Local `Spin(Q)` Gauge Invariance of a single Clifford bond:**
under `Ψ_i ↦ g_i Ψ_i`, `R_{ij} ↦ g_i R_{ij} g̃_j` with `g̃_i g_i = 1`, the multivector product
`Ψ̃_i R_{ij} Ψ_j` is identically invariant (before even taking the trace). -/
theorem cliffordBond_spin_gauge_inv (T : CliffordTrace Q)
    (R u v g_i g_j : CliffordAlgebra Q)
    (hgi : IsSpinRotor g_i) (hgj : IsSpinRotor g_j) :
    cliffordBond T (g_i * R * CliffordAlgebra.reverse g_j) (g_i * u) (g_j * v)
      = cliffordBond T R u v := by
  unfold cliffordBond
  congr 1
  rw [CliffordAlgebra.reverse.map_mul]
  calc CliffordAlgebra.reverse u * CliffordAlgebra.reverse g_i *
          (g_i * R * CliffordAlgebra.reverse g_j) * (g_j * v)
      = CliffordAlgebra.reverse u * (CliffordAlgebra.reverse g_i * g_i) * R *
          (CliffordAlgebra.reverse g_j * g_j) * v := by simp [mul_assoc]
    _ = CliffordAlgebra.reverse u * 1 * R * 1 * v := by rw [hgi, hgj]
    _ = CliffordAlgebra.reverse u * R * v := by simp

/-- **Exact Local `Spin(Q)` Gauge Invariance of `cliffordMotherEnergy`:**
for any local site rotors `g : ι → CliffordAlgebra Q` with `∀ i, reverse (g i) * g i = 1`,
transforming `Ψ' i = g i * Ψ i` and `R' i j = g i * R i j * reverse (g j)` leaves
`cliffordMotherEnergy` identically invariant. -/
theorem cliffordMotherEnergy_spin_gauge_inv {ι : Type*} [Fintype ι] (T : CliffordTrace Q)
    (K : ι → ι → ℝ) (R : ι → ι → CliffordAlgebra Q) (Ψ : ι → CliffordAlgebra Q)
    (g : ι → CliffordAlgebra Q) (hg : ∀ i, IsSpinRotor (g i)) :
    cliffordMotherEnergy T K
        (fun i j => g i * R i j * CliffordAlgebra.reverse (g j))
        (fun i => g i * Ψ i)
      = cliffordMotherEnergy T K R Ψ := by
  unfold cliffordMotherEnergy
  congr 1
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [cliffordBond_spin_gauge_inv T (R i j) (Ψ i) (Ψ j) (g i) (g j) (hg i) (hg j)]

/-- **Open-path holonomy gauge covariance:** transforming links by
`R' i j = g i * R i j * reverse (g j)` with `∀ i, reverse (g i) * g i = 1` transforms any
ordered path holonomy from `a` to `z` purely at its endpoints: `H' = g a * H * reverse (g z)`. -/
theorem cliffordHolonomy_path_gauge_cov {ι : Type*}
    (R : ι → ι → CliffordAlgebra Q) (g : ι → CliffordAlgebra Q)
    (hg : ∀ i, IsSpinRotor (g i)) (a z : ι) (bs : List ι) :
    cliffordHolonomy (pathLinks (fun i j => g i * R i j * CliffordAlgebra.reverse (g j)) a (bs ++ [z]))
      = g a * cliffordHolonomy (pathLinks R a (bs ++ [z])) * CliffordAlgebra.reverse (g z) := by
  induction bs generalizing a with
  | nil =>
    simp [pathLinks, cliffordHolonomy_singleton]
  | cons b bs ih =>
    simp only [List.cons_append, pathLinks, cliffordHolonomy_cons]
    rw [ih b]
    calc (g a * R a b * CliffordAlgebra.reverse (g b)) *
            (g b * cliffordHolonomy (pathLinks R b (bs ++ [z])) * CliffordAlgebra.reverse (g z))
        = g a * R a b * (CliffordAlgebra.reverse (g b) * g b) *
            cliffordHolonomy (pathLinks R b (bs ++ [z])) * CliffordAlgebra.reverse (g z) := by
          simp [mul_assoc]
      _ = g a * R a b * 1 *
            cliffordHolonomy (pathLinks R b (bs ++ [z])) * CliffordAlgebra.reverse (g z) := by
          rw [hg b]
      _ = g a * (R a b * cliffordHolonomy (pathLinks R b (bs ++ [z]))) *
            CliffordAlgebra.reverse (g z) := by
          simp [mul_assoc]

/-- **Exact Local Left-Reversion-Unit (`Spin(Q)`) Gauge Invariance of Arbitrary Closed-Loop Plaquette Holonomy:**
for ANY closed vertex loop `(v₀, v₁, ..., v_{m-1})` (`m = vs.length + 1 ≥ 1`), transforming links
by `R' i j = g i * R i j * reverse (g j)` with `∀ i, reverse (g i) * g i = 1` leaves
`cliffordPlaquette T (cliffordHolonomy (loopLinks R v₀ vs))` identically invariant.
Captures the shared discrete gauge invariance of spin-connection and lattice-gauge plaquette
holonomies in a single pure-algebra theorem. -/
theorem cliffordPlaquette_loop_spin_gauge_inv {ι : Type*} (T : CliffordTrace Q)
    (R : ι → ι → CliffordAlgebra Q) (g : ι → CliffordAlgebra Q)
    (hg : ∀ i, IsSpinRotor (g i)) (v₀ : ι) (vs : List ι) :
    cliffordPlaquette T
        (cliffordHolonomy (loopLinks (fun i j => g i * R i j * CliffordAlgebra.reverse (g j)) v₀ vs))
      = cliffordPlaquette T (cliffordHolonomy (loopLinks R v₀ vs)) := by
  unfold cliffordPlaquette loopLinks
  rw [cliffordHolonomy_path_gauge_cov R g hg v₀ v₀ vs]
  rw [T.tr0_mul_comm (g v₀ * cliffordHolonomy (pathLinks R v₀ (vs ++ [v₀]))) (CliffordAlgebra.reverse (g v₀))]
  rw [← mul_assoc, hg v₀, one_mul]

/-- Explicit 4-vertex plaquette specialization `(v₀, v₁, v₂, v₃)` of
`cliffordPlaquette_loop_spin_gauge_inv`. -/
theorem cliffordPlaquette_quad_spin_gauge_inv {ι : Type*} (T : CliffordTrace Q)
    (R : ι → ι → CliffordAlgebra Q) (g : ι → CliffordAlgebra Q)
    (hg : ∀ i, IsSpinRotor (g i)) (v₀ v₁ v₂ v₃ : ι) :
    let R' := fun i j => g i * R i j * CliffordAlgebra.reverse (g j)
    cliffordPlaquette T (R' v₀ v₁ * R' v₁ v₂ * R' v₂ v₃ * R' v₃ v₀)
      = cliffordPlaquette T (R v₀ v₁ * R v₁ v₂ * R v₂ v₃ * R v₃ v₀) := by
  have h := cliffordPlaquette_loop_spin_gauge_inv T R g hg v₀ [v₁, v₂, v₃]
  simpa [loopLinks, pathLinks, cliffordHolonomy, mul_assoc] using h

/-- The single Clifford bond `u ↦ cliffordBond T R u v` as an explicit `ℝ`-linear functional
`CliffordAlgebra Q →ₗ[ℝ] ℝ`, lifting `MotherPrimitive.bondReLin` to arbitrary `CliffordAlgebra Q`. -/
def cliffordBondLin (T : CliffordTrace Q) (R v : CliffordAlgebra Q) :
    CliffordAlgebra Q →ₗ[ℝ] ℝ where
  toFun u := cliffordBond T R u v
  map_add' u₁ u₂ := by
    simp only [cliffordBond, map_add, add_mul]
  map_smul' r u := by
    simp only [cliffordBond, map_smul, smul_mul_assoc, RingHom.id_apply]

/-- Norm-free exact directional derivative of `cliffordBond` along any line `u + t • δ`. -/
theorem cliffordBond_hasDerivAt_line (T : CliffordTrace Q)
    (R u δ v : CliffordAlgebra Q) :
    HasDerivAt (fun t : ℝ => cliffordBond T R (u + t • δ) v) (cliffordBond T R δ v) 0 := by
  have hlin : (fun t : ℝ => cliffordBond T R (u + t • δ) v)
      = fun t : ℝ => cliffordBond T R u v + t * cliffordBond T R δ v := by
    funext t
    change cliffordBondLin T R v (u + t • δ) = _
    rw [map_add, map_smul, smul_eq_mul]
    rfl
  rw [hlin]
  simpa using ((hasDerivAt_id (0 : ℝ)).mul_const (cliffordBond T R δ v)).const_add
    (cliffordBond T R u v)

/-- **Flat-ambient Fréchet differential (`HasFDerivAt`) of `cliffordBond`:**
for any finite-dimensional real normed space `E` and any `ℝ`-linear chart/embedding
`φ : E →ₗ[ℝ] CliffordAlgebra Q` (covering both full multivector coordinate identifications
`E ≃ₗ[ℝ] CliffordAlgebra Q` and the even subalgebra embeddings `ℂ → Cl_{0,2}`, `ℍ → Cl_{0,3}`),
the bond functional `u ↦ cliffordBond T R (φ u) v` is everywhere Fréchet differentiable with
exact differential `((cliffordBondLin T R v).comp φ).toContinuousLinearMap`. -/
theorem cliffordBond_comp_hasFDerivAt
    {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E]
    (T : CliffordTrace Q) (R v : CliffordAlgebra Q)
    (φ : E →ₗ[ℝ] CliffordAlgebra Q) (x : E) :
    HasFDerivAt (fun u : E => cliffordBond T R (φ u) v)
      (((cliffordBondLin T R v).comp φ).toContinuousLinearMap) x :=
  ((cliffordBondLin T R v).comp φ).toContinuousLinearMap.hasFDerivAt

/-- Exact quadratic line expansion of `cliffordMotherEnergy` along `Ψ + t • δ`. -/
theorem cliffordMotherEnergy_line {ι : Type*} [Fintype ι] (T : CliffordTrace Q)
    (K : ι → ι → ℝ) (R : ι → ι → CliffordAlgebra Q)
    (Ψ δ : ι → CliffordAlgebra Q) (t : ℝ) :
    cliffordMotherEnergy T K R (fun i => Ψ i + t • δ i)
      = cliffordMotherEnergy T K R Ψ
        + t * (- ∑ i, ∑ j, K i j *
            (cliffordBond T (R i j) (δ i) (Ψ j) + cliffordBond T (R i j) (Ψ i) (δ j)))
        + t ^ 2 * cliffordMotherEnergy T K R δ := by
  unfold cliffordMotherEnergy
  have hterm : ∀ i j : ι,
      cliffordBond T (R i j) (Ψ i + t • δ i) (Ψ j + t • δ j)
        = cliffordBond T (R i j) (Ψ i) (Ψ j)
          + t * (cliffordBond T (R i j) (δ i) (Ψ j) + cliffordBond T (R i j) (Ψ i) (δ j))
          + t ^ 2 * cliffordBond T (R i j) (δ i) (δ j) := by
    intro i j
    unfold cliffordBond
    simp only [map_add, map_smul, add_mul, mul_add, smul_mul_assoc, mul_smul_comm, smul_eq_mul]
    ring
  have hsum : (∑ i, ∑ j, K i j * cliffordBond T (R i j) (Ψ i + t • δ i) (Ψ j + t • δ j))
      = (∑ i, ∑ j, K i j * cliffordBond T (R i j) (Ψ i) (Ψ j))
        + t * (∑ i, ∑ j, K i j *
            (cliffordBond T (R i j) (δ i) (Ψ j) + cliffordBond T (R i j) (Ψ i) (δ j)))
        + t ^ 2 * (∑ i, ∑ j, K i j * cliffordBond T (R i j) (δ i) (δ j)) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [hterm i j]
    ring
  rw [hsum]
  ring

/-- **Exact directional first variation of `cliffordMotherEnergy`** for symmetric couplings
`K j i = K i j` and reciprocal connections `R j i = reverse (R i j)`:
`d/dt|_{t=0} H_Cl(Ψ + t δ) = -2 ∑_{i, j} K_{ij} ⟨δ̃_i R_{ij} Ψ_j⟩₀`. -/
theorem cliffordMotherEnergy_hasDerivAt_line {ι : Type*} [Fintype ι] (T : CliffordTrace Q)
    (K : ι → ι → ℝ) (hK : ∀ i j, K j i = K i j)
    (R : ι → ι → CliffordAlgebra Q) (hR : ∀ i j, R j i = CliffordAlgebra.reverse (R i j))
    (Ψ δ : ι → CliffordAlgebra Q) :
    HasDerivAt (fun t : ℝ => cliffordMotherEnergy T K R (fun i => Ψ i + t • δ i))
      (-2 * ∑ i, ∑ j, K i j * cliffordBond T (R i j) (δ i) (Ψ j)) 0 := by
  set L : ℝ := - ∑ i, ∑ j, K i j *
      (cliffordBond T (R i j) (δ i) (Ψ j) + cliffordBond T (R i j) (Ψ i) (δ j)) with hL
  have hpoly : (fun t : ℝ => cliffordMotherEnergy T K R (fun i => Ψ i + t • δ i))
      = fun t : ℝ => cliffordMotherEnergy T K R Ψ + t * L + t ^ 2 * cliffordMotherEnergy T K R δ := by
    funext t; exact cliffordMotherEnergy_line T K R Ψ δ t
  have hd : HasDerivAt
      (fun t : ℝ => cliffordMotherEnergy T K R Ψ + t * L + t ^ 2 * cliffordMotherEnergy T K R δ) L 0 := by
    have h1 := (((hasDerivAt_id (0 : ℝ)).mul_const L).const_add (cliffordMotherEnergy T K R Ψ)).add
      ((hasDerivAt_pow 2 (0 : ℝ)).mul_const (cliffordMotherEnergy T K R δ))
    convert h1 using 1
    simp
  rw [hpoly]
  convert hd using 1
  have hswap : (∑ i, ∑ j, K i j * cliffordBond T (R i j) (Ψ i) (δ j))
      = ∑ i, ∑ j, K i j * cliffordBond T (R i j) (δ i) (Ψ j) := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [hK i j, cliffordBond_symm T (hR j i) (Ψ j) (δ i)]
  have hsplit : (∑ i, ∑ j, K i j *
        (cliffordBond T (R i j) (δ i) (Ψ j) + cliffordBond T (R i j) (Ψ i) (δ j)))
      = (∑ i, ∑ j, K i j * cliffordBond T (R i j) (δ i) (Ψ j))
        + (∑ i, ∑ j, K i j * cliffordBond T (R i j) (Ψ i) (δ j)) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => by ring
  rw [hL, hsplit, hswap]
  ring

/-- **PART 1 HEADLINE — Universal Clifford Mother Primitive Symmetry, Gauge & Holonomy Invariance,
and Flat-Ambient Fréchet Differential** on arbitrary `CliffordAlgebra Q`:
bundles reciprocal bond symmetry, local `Spin(Q)` gauge invariance of `cliffordMotherEnergy`,
local `Spin(Q)` gauge invariance of arbitrary closed-loop plaquette holonomy, and flat-ambient
Fréchet differentiability `HasFDerivAt` of `cliffordBond`. -/
theorem cliffordMotherPrimitive_gauge_and_holonomy_invariant
    {ι : Type*} [Fintype ι]
    {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E]
    (T : CliffordTrace Q) (K : ι → ι → ℝ)
    (R : ι → ι → CliffordAlgebra Q) (Ψ : ι → CliffordAlgebra Q)
    (g : ι → CliffordAlgebra Q) (hg : ∀ i, IsSpinRotor (g i))
    (v₀ : ι) (vs : List ι)
    (φ : E →ₗ[ℝ] CliffordAlgebra Q) (R₀ v : CliffordAlgebra Q) (x : E) :
    ((∀ i j, R j i = CliffordAlgebra.reverse (R i j)) →
        ∀ i j, cliffordBond T (R i j) (Ψ i) (Ψ j) = cliffordBond T (R j i) (Ψ j) (Ψ i)) ∧
    cliffordMotherEnergy T K
        (fun i j => g i * R i j * CliffordAlgebra.reverse (g j))
        (fun i => g i * Ψ i)
      = cliffordMotherEnergy T K R Ψ ∧
    cliffordPlaquette T
        (cliffordHolonomy (loopLinks (fun i j => g i * R i j * CliffordAlgebra.reverse (g j)) v₀ vs))
      = cliffordPlaquette T (cliffordHolonomy (loopLinks R v₀ vs)) ∧
    HasFDerivAt (fun u : E => cliffordBond T R₀ (φ u) v)
        (((cliffordBondLin T R₀ v).comp φ).toContinuousLinearMap) x :=
  ⟨fun hR i j => cliffordMotherEnergy_bond_symm T R Ψ hR i j,
   cliffordMotherEnergy_spin_gauge_inv T K R Ψ g hg,
   cliffordPlaquette_loop_spin_gauge_inv T R g hg v₀ vs,
   cliffordBond_comp_hasFDerivAt T R₀ v φ x⟩

end UniversalClifford

/-! ##########################################################################################
    PART 2 — EXACT SPECIALIZATIONS: `Cl⁺_{0,2} ≅ ℂ` (`Spin(2) = U(1)`) &
             `Cl⁺_{0,3} ≅ ℍ` (`Spin(3) = SU(2)`), ENCOMPASSING `Kuramoto`,
             `MotherPrimitive`, & `MotherSpineSU2SL`
    ########################################################################################## -/

section CliffordSpecializations

/-- The exact negative-definite quadratic form `Q_neg n v = - ∑ k, (v k)^2` on `Fin n → ℝ`,
generating the Euclidean Clifford algebra `Cl_{0, n}` (`e_k² = -1`, `e_j e_k = -e_k e_j`). -/
noncomputable def Q_neg (n : ℕ) : QuadraticForm ℝ (Fin n → ℝ) :=
  QuadraticMap.weightedSumSquares ℝ (fun _ : Fin n => (-1 : ℝ))

/-- Pointwise evaluation of `Q_neg`: `Q_neg n v = - ∑ k, (v k)^2`. -/
theorem Q_neg_apply (n : ℕ) (v : Fin n → ℝ) :
    Q_neg n v = - ∑ k : Fin n, (v k) ^ 2 := by
  unfold Q_neg
  rw [QuadraticMap.weightedSumSquares_apply, ← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl fun k _ => ?_
  simp [pow_two]

/-- Standard basis vector `e_k` of `Fin n → ℝ`. -/
def basisVec (n : ℕ) (k : Fin n) : Fin n → ℝ := Pi.single k (1 : ℝ)

/-- Clifford generator `e_k = ι(basisVec n k) ∈ CliffordAlgebra (Q_neg n)`. -/
noncomputable def cliffGen (n : ℕ) (k : Fin n) : CliffordAlgebra (Q_neg n) :=
  CliffordAlgebra.ι (Q_neg n) (basisVec n k)

/-- `Q_neg n (basisVec n k) = -1`. -/
theorem Q_neg_basisVec (n : ℕ) (k : Fin n) : Q_neg n (basisVec n k) = -1 := by
  rw [Q_neg_apply]
  have hsum : ∑ i : Fin n, (basisVec n k i) ^ 2 = 1 := by
    rw [Finset.sum_eq_single k]
    · simp [basisVec]
    · intro i _ hik
      simp [basisVec, Pi.single_eq_of_ne hik]
    · intro h; exact absurd (Finset.mem_univ k) h
  rw [hsum]

/-- Polar bilinear form of `Q_neg` on distinct standard basis vectors vanishes. -/
theorem Q_neg_polar_basisVec {n : ℕ} {j k : Fin n} (hjk : j ≠ k) :
    QuadraticMap.polar (⇑(Q_neg n)) (basisVec n j) (basisVec n k) = 0 := by
  rw [QuadraticMap.polar, Q_neg_basisVec, Q_neg_basisVec, Q_neg_apply]
  have hsum : ∑ i : Fin n, ((basisVec n j + basisVec n k) i) ^ 2 = 2 := by
    have hsplit : ∀ i : Fin n, ((basisVec n j + basisVec n k) i) ^ 2
        = (if i = j then (1 : ℝ) else 0) + (if i = k then (1 : ℝ) else 0) := by
      intro i
      simp only [Pi.add_apply, basisVec]
      by_cases hij : i = j
      · subst hij
        simp [hjk]
      · by_cases hik : i = k
        · subst hik
          simp [hij]
        · simp [hij, hik]
    simp_rw [hsplit, Finset.sum_add_distrib]
    simp
    norm_num
  rw [hsum]
  ring

/-- Fundamental generator square in `Cl_{0, n}`: `e_k * e_k = -1`. -/
theorem cliffGen_sq (n : ℕ) (k : Fin n) :
    cliffGen n k * cliffGen n k = -1 := by
  unfold cliffGen
  rw [CliffordAlgebra.ι_sq_scalar, Q_neg_basisVec, map_neg, map_one]

/-- Fundamental anticommutation in `Cl_{0, n}`: `e_j * e_k = -(e_k * e_j)` for `j ≠ k`. -/
theorem cliffGen_anticomm {n : ℕ} {j k : Fin n} (hjk : j ≠ k) :
    cliffGen n j * cliffGen n k = -(cliffGen n k * cliffGen n j) := by
  have h := CliffordAlgebra.ι_mul_ι_add_swap (Q := Q_neg n) (basisVec n j) (basisVec n k)
  rw [Q_neg_polar_basisVec hjk, map_zero] at h
  exact eq_neg_of_add_eq_zero_left h

/-- Reversion fixes every degree-1 generator `e_k`. -/
theorem reverse_cliffGen (n : ℕ) (k : Fin n) :
    CliffordAlgebra.reverse (cliffGen n k) = cliffGen n k :=
  CliffordAlgebra.reverse_ι (basisVec n k)

/-- Vector expansion `v = ∑ k, v k • basisVec n k`. -/
theorem vec_eq_sum_basisVec {n : ℕ} (v : Fin n → ℝ) :
    v = ∑ k : Fin n, v k • basisVec n k := by
  ext i
  simp [basisVec, Finset.sum_apply, Pi.single_apply]

/-- Expansion of `ι v` in the generators `cliffGen n k`. -/
theorem iota_eq_sum_cliffGen {n : ℕ} (v : Fin n → ℝ) :
    CliffordAlgebra.ι (Q_neg n) v = ∑ k : Fin n, v k • cliffGen n k := by
  conv_lhs => rw [vec_eq_sum_basisVec v]
  simp [map_sum, map_smul, cliffGen]

/-! ### Specialization A — `Cl⁺_{0,2} ≅ ℂ`, `Spin(2) ≃* U(1)`, & Exact `Kuramoto` / `MotherPrimitive` Match -/

/-- The bivector pseudoscalar `I_{0,2} = e₀ e₁ ∈ Cl⁺_{0,2}` satisfying `I_{0,2}² = -1`. -/
noncomputable def I_cl02 : CliffordAlgebra (Q_neg 2) :=
  cliffGen 2 0 * cliffGen 2 1

theorem I_cl02_sq : I_cl02 * I_cl02 = -1 := by
  unfold I_cl02
  have h10 : cliffGen 2 1 * cliffGen 2 0 = -(cliffGen 2 0 * cliffGen 2 1) :=
    cliffGen_anticomm (by decide : (1 : Fin 2) ≠ 0)
  calc (cliffGen 2 0 * cliffGen 2 1) * (cliffGen 2 0 * cliffGen 2 1)
      = cliffGen 2 0 * (cliffGen 2 1 * cliffGen 2 0) * cliffGen 2 1 := by simp [mul_assoc]
    _ = cliffGen 2 0 * (-(cliffGen 2 0 * cliffGen 2 1)) * cliffGen 2 1 := by rw [h10]
    _ = -((cliffGen 2 0 * cliffGen 2 0) * (cliffGen 2 1 * cliffGen 2 1)) := by
        simp [mul_assoc]
    _ = -((-1) * (-1)) := by rw [cliffGen_sq 2 0, cliffGen_sq 2 1]
    _ = -1 := by simp

theorem reverse_I_cl02 : CliffordAlgebra.reverse I_cl02 = -I_cl02 := by
  unfold I_cl02
  rw [CliffordAlgebra.reverse.map_mul, reverse_cliffGen, reverse_cliffGen]
  exact cliffGen_anticomm (by decide : (1 : Fin 2) ≠ 0)

theorem I_cl02_mem_even : I_cl02 ∈ CliffordAlgebra.even (Q_neg 2) := by
  change I_cl02 ∈ (CliffordAlgebra.even (Q_neg 2)).toSubmodule
  rw [CliffordAlgebra.even_toSubmodule]
  exact CliffordAlgebra.ι_mul_ι_mem_evenOdd_zero (Q_neg 2) (basisVec 2 0) (basisVec 2 1)

/-- Explicit `ℝ`-algebra embedding `ℂ →ₐ[ℝ] CliffordAlgebra (Q_neg 2)` sending `a + bi ↦ a + b (e₀ e₁)`. -/
noncomputable def complexToCl02 : ℂ →ₐ[ℝ] CliffordAlgebra (Q_neg 2) where
  toFun z := algebraMap ℝ (CliffordAlgebra (Q_neg 2)) z.re + z.im • I_cl02
  map_one' := by simp
  map_mul' z w := by
    simp only [Complex.mul_re, Complex.mul_im, Algebra.algebraMap_eq_smul_one,
      add_mul, mul_add, smul_mul_assoc, mul_smul_comm, one_mul, mul_one,
      I_cl02_sq, smul_neg]
    module
  map_zero' := by simp
  map_add' z w := by
    simp only [Complex.add_re, Complex.add_im, map_add, add_smul]
    abel
  commutes' r := by simp

/-- Clifford reversion on `Cl⁺_{0,2}` is complex conjugation `star`. -/
theorem reverse_complexToCl02 (z : ℂ) :
    CliffordAlgebra.reverse (complexToCl02 z) = complexToCl02 (star z) := by
  simp only [complexToCl02, AlgHom.coe_mk, RingHom.coe_mk, MonoidHom.coe_mk, OneHom.coe_mk,
    map_add, map_smul, CliffordAlgebra.reverse.commutes, reverse_I_cl02,
    Complex.star_def, Complex.conj_re, Complex.conj_im, smul_neg, neg_smul]

/-- `complexToCl02` lands in the Mathlib even subalgebra `CliffordAlgebra.even (Q_neg 2)`. -/
theorem complexToCl02_mem_even (z : ℂ) :
    complexToCl02 z ∈ CliffordAlgebra.even (Q_neg 2) :=
  add_mem (algebraMap_mem _ z.re) (Subalgebra.smul_mem _ I_cl02_mem_even z.im)

/-- Unit complex numbers embed into `Spin(2)` (`reverse u * u = 1`). -/
theorem complexToCl02_isSpinRotor {z : ℂ} (hz : Complex.normSq z = 1) :
    IsSpinRotor (complexToCl02 z) := by
  unfold IsSpinRotor
  rw [reverse_complexToCl02, ← map_mul]
  have hmul : star z * z = 1 := by
    apply Complex.ext
    · simp only [Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im,
        Complex.one_re, neg_mul, sub_neg_eq_add]
      simpa [Complex.normSq_apply] using hz
    · simp only [Complex.mul_im, Complex.star_def, Complex.conj_re, Complex.conj_im,
        Complex.one_im]
      ring
  rw [hmul, map_one]

/-- Commutativity of `Cl⁺_{0,2}` (`U(1)` is abelian). -/
theorem complexToCl02_comm (z₁ z₂ : ℂ) :
    complexToCl02 z₁ * complexToCl02 z₂ = complexToCl02 z₂ * complexToCl02 z₁ := by
  rw [← map_mul, mul_comm, map_mul]

/-- Faithful `ℝ`-algebra realization `Cl_{0,2} →ₐ[ℝ] ℍ` sending `e₀ ↦ i`, `e₁ ↦ j`, `e₀e₁ ↦ k`. -/
noncomputable def cl02ToQuat : CliffordAlgebra (Q_neg 2) →ₐ[ℝ] ℍ :=
  CliffordAlgebra.lift (Q_neg 2)
    ⟨{ toFun := fun v => ⟨0, v 0, v 1, 0⟩
       map_add' := fun v w => by ext <;> simp
       map_smul' := fun r v => by ext <;> simp },
     fun v => by
       ext <;>
         simp [Q_neg_apply, Fin.sum_univ_two, Quaternion.re_mul, Quaternion.imI_mul,
           Quaternion.imJ_mul, Quaternion.imK_mul, Algebra.algebraMap_eq_smul_one] <;> ring⟩

/-- The anti-automorphism `q ↦ ⟨q.re, q.imI, q.imJ, -q.imK⟩` on `ℍ` intertwining Clifford
reversion on `Cl_{0,2}` (`e₀ ↦ e₀`, `e₁ ↦ e₁`, `e₀e₁ ↦ -e₀e₁`). -/
private def quatFlipK (q : ℍ) : ℍ := ⟨q.re, q.imI, q.imJ, -q.imK⟩

private theorem quatFlipK_mul (p q : ℍ) :
    quatFlipK (p * q) = quatFlipK q * quatFlipK p := by
  ext <;>
    simp [quatFlipK, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul,
      Quaternion.imK_mul] <;> ring

private theorem quatFlipK_add (p q : ℍ) :
    quatFlipK (p + q) = quatFlipK p + quatFlipK q := by
  ext <;> (simp [quatFlipK]; try ring)

/-- `cl02ToQuat` intertwines Clifford reversion with `quatFlipK` on ALL of `Cl_{0,2}`. -/
private theorem cl02ToQuat_reverse (x : CliffordAlgebra (Q_neg 2)) :
    cl02ToQuat (CliffordAlgebra.reverse x) = quatFlipK (cl02ToQuat x) := by
  induction x using CliffordAlgebra.induction with
  | algebraMap r =>
    rw [CliffordAlgebra.reverse.commutes, AlgHom.commutes]
    ext <;> simp [quatFlipK, Algebra.algebraMap_eq_smul_one]
  | ι v =>
    rw [CliffordAlgebra.reverse_ι]
    simp only [cl02ToQuat, CliffordAlgebra.lift_ι_apply, LinearMap.coe_mk, AddHom.coe_mk]
    ext <;> simp [quatFlipK]
  | mul a b iha ihb =>
    rw [CliffordAlgebra.reverse.map_mul, map_mul, map_mul, iha, ihb, quatFlipK_mul]
  | add a b iha ihb =>
    rw [map_add, map_add, map_add, iha, ihb, quatFlipK_add]

theorem cl02ToQuat_I_cl02 : cl02ToQuat I_cl02 = ⟨0, 0, 0, 1⟩ := by
  unfold I_cl02 cliffGen
  rw [map_mul]
  simp only [cl02ToQuat, CliffordAlgebra.lift_ι_apply, LinearMap.coe_mk, AddHom.coe_mk, basisVec]
  ext <;>
    simp [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]

theorem cl02ToQuat_complexToCl02 (z : ℂ) :
    cl02ToQuat (complexToCl02 z) = ⟨z.re, 0, 0, z.im⟩ := by
  simp only [complexToCl02, AlgHom.coe_mk, RingHom.coe_mk, MonoidHom.coe_mk, OneHom.coe_mk,
    map_add, map_smul, AlgHom.commutes, cl02ToQuat_I_cl02]
  ext <;> simp [Algebra.algebraMap_eq_smul_one]

/-- Exact left-inverse projection `Cl_{0,2} →ₗ[ℝ] ℂ` recovering `z` from `complexToCl02 z`. -/
noncomputable def cl02ToComplex : CliffordAlgebra (Q_neg 2) →ₗ[ℝ] ℂ where
  toFun x := ⟨(cl02ToQuat x).re, (cl02ToQuat x).imK⟩
  map_add' x y := by apply Complex.ext <;> simp
  map_smul' r x := by apply Complex.ext <;> simp

theorem cl02ToComplex_complexToCl02 (z : ℂ) :
    cl02ToComplex (complexToCl02 z) = z := by
  apply Complex.ext <;> simp [cl02ToComplex, cl02ToQuat_complexToCl02]

theorem complexToCl02_injective : Function.Injective complexToCl02 :=
  Function.LeftInverse.injective cl02ToComplex_complexToCl02

/-- Canonical reversion-invariant symmetric scalar trace on `Cl_{0,2}` (`tr₀(1) = 1`, `tr₀(e₀e₁) = 0`). -/
noncomputable def traceCl02 : CliffordTrace (Q_neg 2) where
  tr0 :=
    { toFun := fun x => (cl02ToQuat x).re
      map_add' := fun x y => by simp
      map_smul' := fun r x => by simp }
  tr0_reverse := fun x => by
    simp only [LinearMap.coe_mk, AddHom.coe_mk, cl02ToQuat_reverse, quatFlipK]
  tr0_mul_comm := fun x y => by
    simp only [LinearMap.coe_mk, AddHom.coe_mk, map_mul, Quaternion.re_mul]
    ring

theorem traceCl02_one : traceCl02.tr0 1 = 1 := by
  simp [traceCl02]

theorem traceCl02_I_cl02 : traceCl02.tr0 I_cl02 = 0 := by
  simp [traceCl02, cl02ToQuat_I_cl02]

theorem traceCl02_complexToCl02 (z : ℂ) :
    traceCl02.tr0 (complexToCl02 z) = z.re := by
  simp [traceCl02, cl02ToQuat_complexToCl02]

/-- Every product `ι(v) * ι(w)` in `Cl_{0,2}` lies in the image of `complexToCl02`
(dot product + 2D wedge product). -/
private theorem iota_mul_iota_cl02 (v w : Fin 2 → ℝ) :
    CliffordAlgebra.ι (Q_neg 2) v * CliffordAlgebra.ι (Q_neg 2) w
      = complexToCl02 ⟨-(v 0 * w 0 + v 1 * w 1), v 0 * w 1 - v 1 * w 0⟩ := by
  rw [iota_eq_sum_cliffGen v, iota_eq_sum_cliffGen w, Fin.sum_univ_two, Fin.sum_univ_two]
  have h10 : cliffGen 2 1 * cliffGen 2 0 = -I_cl02 := by
    unfold I_cl02; exact cliffGen_anticomm (by decide : (1 : Fin 2) ≠ 0)
  have h01 : cliffGen 2 0 * cliffGen 2 1 = I_cl02 := rfl
  simp only [complexToCl02, AlgHom.coe_mk, RingHom.coe_mk, MonoidHom.coe_mk, OneHom.coe_mk,
    add_mul, mul_add, smul_mul_assoc, mul_smul_comm, cliffGen_sq 2 0, cliffGen_sq 2 1,
    h01, h10, Algebra.algebraMap_eq_smul_one, smul_neg]
  module

/-- Exact characterization of the even subalgebra `Cl⁺_{0,2}`: every even element is `complexToCl02 z`. -/
theorem mem_even_cl02_iff (x : CliffordAlgebra (Q_neg 2)) :
    x ∈ CliffordAlgebra.even (Q_neg 2) ↔ ∃ z : ℂ, x = complexToCl02 z := by
  constructor
  · intro hx
    have hx' : x ∈ CliffordAlgebra.evenOdd (Q_neg 2) 0 := by
      rwa [← CliffordAlgebra.even_toSubmodule]
    refine CliffordAlgebra.evenOdd_induction (Q_neg 2) 0
      (motive := fun y _ => ∃ z : ℂ, y = complexToCl02 z) ?_ ?_ ?_ x hx'
    · intro v hv
      simp only [ZMod.val_zero, pow_zero, Submodule.mem_one] at hv
      obtain ⟨r, rfl⟩ := hv
      exact ⟨(r : ℂ), by simp [complexToCl02]⟩
    · intro a b _ _ ⟨z₁, hz₁⟩ ⟨z₂, hz₂⟩
      exact ⟨z₁ + z₂, by rw [map_add, hz₁, hz₂]⟩
    · intro m₁ m₂ y _ ⟨z, hz⟩
      refine ⟨⟨-(m₁ 0 * m₂ 0 + m₁ 1 * m₂ 1), m₁ 0 * m₂ 1 - m₁ 1 * m₂ 0⟩ * z, ?_⟩
      rw [map_mul, ← iota_mul_iota_cl02, ← hz]
  · rintro ⟨z, rfl⟩
    exact complexToCl02_mem_even z

/-- **Exact `ℝ`-algebra isomorphism `Cl⁺_{0,2} ≃ₐ[ℝ] ℂ`.** -/
noncomputable def evenCl02EquivComplex : CliffordAlgebra.even (Q_neg 2) ≃ₐ[ℝ] ℂ :=
  (AlgEquiv.ofBijective
    (complexToCl02.codRestrict (CliffordAlgebra.even (Q_neg 2)) complexToCl02_mem_even)
    ⟨fun z₁ z₂ h => complexToCl02_injective (congrArg Subtype.val h),
     fun ⟨x, hx⟩ => by
       obtain ⟨z, rfl⟩ := (mem_even_cl02_iff x).mp hx
       exact ⟨z, Subtype.ext rfl⟩⟩).symm

/-- The genuine `Spin(2)` group inside `Cl⁺_{0,2}`: `{ u ∈ Cl⁺_{0,2} | reverse u * u = 1 }`. -/
def Spin2 : Submonoid (CliffordAlgebra.even (Q_neg 2)) where
  carrier := { u | IsSpinRotor (u : CliffordAlgebra (Q_neg 2)) }
  one_mem' := isSpinRotor_one
  mul_mem' := fun ha hb => isSpinRotor_mul ha hb

/-- **Exact group isomorphism `Spin(2) ≃* U(1)`** (unit complex numbers `unitary ℂ`). -/
noncomputable def spin2MulEquivU1 : Spin2 ≃* unitary ℂ where
  toFun u :=
    ⟨evenCl02EquivComplex u.1, by
      rw [Unitary.mem_iff]
      have hu : CliffordAlgebra.reverse (u.1 : CliffordAlgebra (Q_neg 2)) * u.1 = 1 := u.2
      have hback : (u.1 : CliffordAlgebra (Q_neg 2)) = complexToCl02 (evenCl02EquivComplex u.1) := by
        have h := evenCl02EquivComplex.symm_apply_apply u.1
        exact congrArg Subtype.val h.symm
      rw [hback, reverse_complexToCl02, ← map_mul] at hu
      have h1 : star (evenCl02EquivComplex u.1) * evenCl02EquivComplex u.1 = 1 :=
        complexToCl02_injective (by simpa using hu)
      exact ⟨h1, by rw [mul_comm]; exact h1⟩⟩
  invFun z :=
    ⟨⟨complexToCl02 z.1, complexToCl02_mem_even z.1⟩, by
      show IsSpinRotor (complexToCl02 z.1)
      have hz : Complex.normSq z.1 = 1 := by
        have h := congrArg Complex.re z.2.1
        simp only [Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im,
          Complex.one_re, neg_mul, sub_neg_eq_add] at h
        simpa [Complex.normSq_apply] using h
      exact complexToCl02_isSpinRotor hz⟩
  left_inv u := by
    apply Subtype.ext
    apply Subtype.ext
    have h := evenCl02EquivComplex.symm_apply_apply u.1
    exact congrArg Subtype.val h
  right_inv z := by
    apply Subtype.ext
    change evenCl02EquivComplex (evenCl02EquivComplex.symm z.1) = z.1
    exact evenCl02EquivComplex.apply_symm_apply z.1
  map_mul' u v := by
    apply Subtype.ext
    exact map_mul evenCl02EquivComplex u.1 v.1

/-- `Spin(2)` is abelian: every pair of rotors in `Spin2` commutes. -/
theorem spin2_abelian (u v : Spin2) : u * v = v * u := by
  apply spin2MulEquivU1.injective
  rw [map_mul, map_mul, mul_comm]

/-- Single-bond exact equality between `cliffordBond traceCl02` and the `1×1` complex matrix bond. -/
theorem cliffordBond_cl02_eq_matrixBond (r u v : ℂ) :
    cliffordBond traceCl02 (complexToCl02 r) (complexToCl02 u) (complexToCl02 v)
      = (Matrix.trace ((!![u])ᴴ * !![r] * !![v])).re := by
  unfold cliffordBond
  rw [reverse_complexToCl02, ← map_mul, ← map_mul, traceCl02_complexToCl02]
  simp [Matrix.trace, Matrix.mul_apply, Matrix.conjTranspose_apply, mul_assoc]

/-- **EXACT ABELIAN SPECIALIZATION:** on `U(1) = Spin(2) ⊂ Cl⁺_{0,2}`, `cliffordMotherEnergy`
equals BOTH `MotherPrimitive.motherEnergy` (at `d = 1`) AND `kuramotoEnergy K φ` IDENTICALLY. -/
theorem cliffordMotherEnergy_cl02_eq_motherEnergy_and_kuramoto {n : ℕ}
    (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n)) :
    cliffordMotherEnergy traceCl02 K (fun _ _ => 1)
        (fun i => complexToCl02 (Complex.exp (((φ i : ℝ) : ℂ) * Complex.I)))
      = motherEnergy K (fun _ _ => !![Complex.exp (((0 : ℝ) : ℂ) * Complex.I)])
          (fun i => !![Complex.exp (((φ i : ℝ) : ℂ) * Complex.I)]) ∧
    cliffordMotherEnergy traceCl02 K (fun _ _ => 1)
        (fun i => complexToCl02 (Complex.exp (((φ i : ℝ) : ℂ) * Complex.I)))
      = kuramotoEnergy K φ := by
  have hm : cliffordMotherEnergy traceCl02 K (fun _ _ => 1)
        (fun i => complexToCl02 (Complex.exp (((φ i : ℝ) : ℂ) * Complex.I)))
      = motherEnergy K (fun _ _ => !![Complex.exp (((0 : ℝ) : ℂ) * Complex.I)])
          (fun i => !![Complex.exp (((φ i : ℝ) : ℂ) * Complex.I)]) := by
    unfold cliffordMotherEnergy motherEnergy
    congr 1
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    congr 1
    have h1 : (1 : CliffordAlgebra (Q_neg 2)) = complexToCl02 (Complex.exp (((0 : ℝ) : ℂ) * Complex.I)) := by
      simp [map_one]
    rw [h1]
    exact cliffordBond_cl02_eq_matrixBond _ _ _
  exact ⟨hm, hm.trans (motherEnergy_u1_eq_kuramoto K φ)⟩

/-- **PURE SPINE-ROOTING EQUALITY (Abelian `U(1) = Spin(2) ⊂ Cl⁺_{0,2}` → `kuramotoEnergy`):**
single-equality specialization of `cliffordMotherEnergy traceCl02` directly to `kuramotoEnergy K φ`
(zero conjunction bundling; registered `root := .spine` for `spine_law_strict`). -/
theorem cliffordMotherEnergy_cl02_eq_kuramoto {n : ℕ}
    (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n)) :
    cliffordMotherEnergy traceCl02 K (fun _ _ => 1)
        (fun i => complexToCl02 (Complex.exp (((φ i : ℝ) : ℂ) * Complex.I)))
      = kuramotoEnergy K φ :=
  (cliffordMotherEnergy_cl02_eq_motherEnergy_and_kuramoto K φ).2

/-! ### Specialization B — `Cl⁺_{0,3} ≅ ℍ`, `Spin(3) ≃* SU(2)`, & Exact `MotherSpineSU2SL` Match
    (BRIDGE 2(a) CLIFFORD-ALGEBRA LIFT: `Spin(3) ≃* SU(2)` GROUP/MANIFOLD BIJECTION,
     RIDING `Foundation.Upstream.QuaternionSU2`; Bridge 2(b) `tangentProj` equivariance lives
     in `BridgeSU2.lean`, and Bridges 1 & 3 live in `BridgeRiesz.lean` and `BridgeLohe.lean`) -/

/-- The three bivector generators of `Cl⁺_{0,3}`: `bi = e₁e₂`, `bj = e₂e₀`, `bk = e₀e₁`. -/
noncomputable def bi : CliffordAlgebra (Q_neg 3) := cliffGen 3 1 * cliffGen 3 2
noncomputable def bj : CliffordAlgebra (Q_neg 3) := cliffGen 3 2 * cliffGen 3 0
noncomputable def bk : CliffordAlgebra (Q_neg 3) := cliffGen 3 0 * cliffGen 3 1

theorem bi_sq : bi * bi = -1 := by
  unfold bi
  have h21 : cliffGen 3 2 * cliffGen 3 1 = -(cliffGen 3 1 * cliffGen 3 2) :=
    cliffGen_anticomm (by decide : (2 : Fin 3) ≠ 1)
  calc (cliffGen 3 1 * cliffGen 3 2) * (cliffGen 3 1 * cliffGen 3 2)
      = cliffGen 3 1 * (cliffGen 3 2 * cliffGen 3 1) * cliffGen 3 2 := by simp [mul_assoc]
    _ = -((cliffGen 3 1 * cliffGen 3 1) * (cliffGen 3 2 * cliffGen 3 2)) := by
        rw [h21]; simp [mul_assoc]
    _ = -((-1) * (-1)) := by rw [cliffGen_sq 3 1, cliffGen_sq 3 2]
    _ = -1 := by simp

theorem bj_sq : bj * bj = -1 := by
  unfold bj
  have h02 : cliffGen 3 0 * cliffGen 3 2 = -(cliffGen 3 2 * cliffGen 3 0) :=
    cliffGen_anticomm (by decide : (0 : Fin 3) ≠ 2)
  calc (cliffGen 3 2 * cliffGen 3 0) * (cliffGen 3 2 * cliffGen 3 0)
      = cliffGen 3 2 * (cliffGen 3 0 * cliffGen 3 2) * cliffGen 3 0 := by simp [mul_assoc]
    _ = -((cliffGen 3 2 * cliffGen 3 2) * (cliffGen 3 0 * cliffGen 3 0)) := by
        rw [h02]; simp [mul_assoc]
    _ = -((-1) * (-1)) := by rw [cliffGen_sq 3 2, cliffGen_sq 3 0]
    _ = -1 := by simp

theorem bk_sq : bk * bk = -1 := by
  unfold bk
  have h10 : cliffGen 3 1 * cliffGen 3 0 = -(cliffGen 3 0 * cliffGen 3 1) :=
    cliffGen_anticomm (by decide : (1 : Fin 3) ≠ 0)
  calc (cliffGen 3 0 * cliffGen 3 1) * (cliffGen 3 0 * cliffGen 3 1)
      = cliffGen 3 0 * (cliffGen 3 1 * cliffGen 3 0) * cliffGen 3 1 := by simp [mul_assoc]
    _ = -((cliffGen 3 0 * cliffGen 3 0) * (cliffGen 3 1 * cliffGen 3 1)) := by
        rw [h10]; simp [mul_assoc]
    _ = -((-1) * (-1)) := by rw [cliffGen_sq 3 0, cliffGen_sq 3 1]
    _ = -1 := by simp

theorem bi_mul_bj : bi * bj = bk := by
  unfold bi bj bk
  have h10 : cliffGen 3 1 * cliffGen 3 0 = -(cliffGen 3 0 * cliffGen 3 1) :=
    cliffGen_anticomm (by decide : (1 : Fin 3) ≠ 0)
  calc (cliffGen 3 1 * cliffGen 3 2) * (cliffGen 3 2 * cliffGen 3 0)
      = cliffGen 3 1 * (cliffGen 3 2 * cliffGen 3 2) * cliffGen 3 0 := by simp [mul_assoc]
    _ = -(cliffGen 3 1 * cliffGen 3 0) := by rw [cliffGen_sq 3 2]; simp
    _ = cliffGen 3 0 * cliffGen 3 1 := by rw [h10, neg_neg]

theorem bj_mul_bk : bj * bk = bi := by
  unfold bi bj bk
  have h21 : cliffGen 3 2 * cliffGen 3 1 = -(cliffGen 3 1 * cliffGen 3 2) :=
    cliffGen_anticomm (by decide : (2 : Fin 3) ≠ 1)
  calc (cliffGen 3 2 * cliffGen 3 0) * (cliffGen 3 0 * cliffGen 3 1)
      = cliffGen 3 2 * (cliffGen 3 0 * cliffGen 3 0) * cliffGen 3 1 := by simp [mul_assoc]
    _ = -(cliffGen 3 2 * cliffGen 3 1) := by rw [cliffGen_sq 3 0]; simp
    _ = cliffGen 3 1 * cliffGen 3 2 := by rw [h21, neg_neg]

theorem bk_mul_bi : bk * bi = bj := by
  unfold bi bj bk
  have h02 : cliffGen 3 0 * cliffGen 3 2 = -(cliffGen 3 2 * cliffGen 3 0) :=
    cliffGen_anticomm (by decide : (0 : Fin 3) ≠ 2)
  calc (cliffGen 3 0 * cliffGen 3 1) * (cliffGen 3 1 * cliffGen 3 2)
      = cliffGen 3 0 * (cliffGen 3 1 * cliffGen 3 1) * cliffGen 3 2 := by simp [mul_assoc]
    _ = -(cliffGen 3 0 * cliffGen 3 2) := by rw [cliffGen_sq 3 1]; simp
    _ = cliffGen 3 2 * cliffGen 3 0 := by rw [h02, neg_neg]

theorem bj_mul_bi : bj * bi = -bk := by
  calc bj * bi = bj * (bj * bk) := by rw [bj_mul_bk]
    _ = (bj * bj) * bk := by rw [mul_assoc]
    _ = -bk := by rw [bj_sq, neg_one_mul]

theorem bk_mul_bj : bk * bj = -bi := by
  calc bk * bj = bk * (bk * bi) := by rw [bk_mul_bi]
    _ = (bk * bk) * bi := by rw [mul_assoc]
    _ = -bi := by rw [bk_sq, neg_one_mul]

theorem bi_mul_bk : bi * bk = -bj := by
  calc bi * bk = bi * (bi * bj) := by rw [bi_mul_bj]
    _ = (bi * bi) * bj := by rw [mul_assoc]
    _ = -bj := by rw [bi_sq, neg_one_mul]

theorem bi_mul_bj_mul_bk : bi * bj * bk = -1 := by
  rw [bi_mul_bj, bk_sq]

theorem reverse_bi : CliffordAlgebra.reverse bi = -bi := by
  unfold bi
  rw [CliffordAlgebra.reverse.map_mul, reverse_cliffGen, reverse_cliffGen]
  exact cliffGen_anticomm (by decide : (2 : Fin 3) ≠ 1)

theorem reverse_bj : CliffordAlgebra.reverse bj = -bj := by
  unfold bj
  rw [CliffordAlgebra.reverse.map_mul, reverse_cliffGen, reverse_cliffGen]
  exact cliffGen_anticomm (by decide : (0 : Fin 3) ≠ 2)

theorem reverse_bk : CliffordAlgebra.reverse bk = -bk := by
  unfold bk
  rw [CliffordAlgebra.reverse.map_mul, reverse_cliffGen, reverse_cliffGen]
  exact cliffGen_anticomm (by decide : (1 : Fin 3) ≠ 0)

theorem bi_mem_even : bi ∈ CliffordAlgebra.even (Q_neg 3) := by
  change bi ∈ (CliffordAlgebra.even (Q_neg 3)).toSubmodule
  rw [CliffordAlgebra.even_toSubmodule]
  exact CliffordAlgebra.ι_mul_ι_mem_evenOdd_zero (Q_neg 3) (basisVec 3 1) (basisVec 3 2)

theorem bj_mem_even : bj ∈ CliffordAlgebra.even (Q_neg 3) := by
  change bj ∈ (CliffordAlgebra.even (Q_neg 3)).toSubmodule
  rw [CliffordAlgebra.even_toSubmodule]
  exact CliffordAlgebra.ι_mul_ι_mem_evenOdd_zero (Q_neg 3) (basisVec 3 2) (basisVec 3 0)

theorem bk_mem_even : bk ∈ CliffordAlgebra.even (Q_neg 3) := by
  change bk ∈ (CliffordAlgebra.even (Q_neg 3)).toSubmodule
  rw [CliffordAlgebra.even_toSubmodule]
  exact CliffordAlgebra.ι_mul_ι_mem_evenOdd_zero (Q_neg 3) (basisVec 3 0) (basisVec 3 1)

/-- Explicit `ℝ`-algebra embedding `ℍ →ₐ[ℝ] CliffordAlgebra (Q_neg 3)` sending
`i ↦ e₁e₂`, `j ↦ e₂e₀`, `k ↦ e₀e₁`. -/
noncomputable def quatToCl03 : ℍ →ₐ[ℝ] CliffordAlgebra (Q_neg 3) where
  toFun q := algebraMap ℝ _ q.re + q.imI • bi + q.imJ • bj + q.imK • bk
  map_one' := by simp
  map_mul' p q := by
    simp only [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul,
      Algebra.algebraMap_eq_smul_one, add_mul, mul_add, smul_mul_assoc, mul_smul_comm,
      one_mul, mul_one, bi_sq, bj_sq, bk_sq, bi_mul_bj, bj_mul_bk, bk_mul_bi,
      bj_mul_bi, bk_mul_bj, bi_mul_bk, smul_neg]
    module
  map_zero' := by simp
  map_add' p q := by
    simp only [Quaternion.re_add, Quaternion.imI_add, Quaternion.imJ_add, Quaternion.imK_add,
      map_add, add_smul]
    abel
  commutes' r := by simp

/-- Clifford reversion on `Cl⁺_{0,3}` is quaternion conjugation `star`. -/
theorem reverse_quatToCl03 (q : ℍ) :
    CliffordAlgebra.reverse (quatToCl03 q) = quatToCl03 (star q) := by
  simp only [quatToCl03, AlgHom.coe_mk, RingHom.coe_mk, MonoidHom.coe_mk, OneHom.coe_mk,
    map_add, map_smul, CliffordAlgebra.reverse.commutes, reverse_bi, reverse_bj, reverse_bk,
    Quaternion.re_star, Quaternion.imI_star, Quaternion.imJ_star, Quaternion.imK_star,
    smul_neg, neg_smul]

/-- `quatToCl03` lands in the Mathlib even subalgebra `CliffordAlgebra.even (Q_neg 3)`. -/
theorem quatToCl03_mem_even (q : ℍ) :
    quatToCl03 q ∈ CliffordAlgebra.even (Q_neg 3) :=
  add_mem (add_mem (add_mem (algebraMap_mem _ q.re)
    (Subalgebra.smul_mem _ bi_mem_even q.imI))
    (Subalgebra.smul_mem _ bj_mem_even q.imJ))
    (Subalgebra.smul_mem _ bk_mem_even q.imK)

/-- Every unit quaternion embeds into `Spin(3)` (`reverse u * u = 1`). -/
theorem quatToCl03_isSpinRotor {q : ℍ} (hq : Quaternion.normSq q = 1) :
    IsSpinRotor (quatToCl03 q) := by
  unfold IsSpinRotor
  rw [reverse_quatToCl03, ← map_mul, Quaternion.star_mul_self, hq, Quaternion.coe_one, map_one]

/-- Positive-chirality projection `Cl_{0,3} →ₐ[ℝ] ℍ` (`e₀ ↦ -i`, `e₁ ↦ -j`, `e₂ ↦ -k`,
sending the central pseudoscalar `e₀e₁e₂ ↦ +1` and `quatToCl03 q ↦ q`). -/
noncomputable def cl03ToQuatPos : CliffordAlgebra (Q_neg 3) →ₐ[ℝ] ℍ :=
  CliffordAlgebra.lift (Q_neg 3)
    ⟨{ toFun := fun v => ⟨0, -(v 0), -(v 1), -(v 2)⟩
       map_add' := fun v w => by ext <;> simp <;> ring
       map_smul' := fun r v => by ext <;> simp },
     fun v => by
       ext <;>
         simp [Q_neg_apply, Fin.sum_univ_three, Quaternion.re_mul, Quaternion.imI_mul,
           Quaternion.imJ_mul, Quaternion.imK_mul, Algebra.algebraMap_eq_smul_one] <;> ring⟩

/-- Negative-chirality projection `Cl_{0,3} →ₐ[ℝ] ℍ` (`e₀ ↦ +i`, `e₁ ↦ +j`, `e₂ ↦ +k`,
sending the central pseudoscalar `e₀e₁e₂ ↦ -1` and `quatToCl03 q ↦ q`). Together,
`(cl03ToQuatPos, cl03ToQuatNeg)` realizes the faithful Wedderburn splitting `Cl_{0,3} ≅ ℍ × ℍ`. -/
noncomputable def cl03ToQuatNeg : CliffordAlgebra (Q_neg 3) →ₐ[ℝ] ℍ :=
  CliffordAlgebra.lift (Q_neg 3)
    ⟨{ toFun := fun v => ⟨0, v 0, v 1, v 2⟩
       map_add' := fun v w => by ext <;> simp
       map_smul' := fun r v => by ext <;> simp },
     fun v => by
       ext <;>
         simp [Q_neg_apply, Fin.sum_univ_three, Quaternion.re_mul, Quaternion.imI_mul,
           Quaternion.imJ_mul, Quaternion.imK_mul, Algebra.algebraMap_eq_smul_one] <;> ring⟩

/-- Clifford reversion on `Cl_{0,3}` swaps the two `ℍ` Wedderburn factors while applying `star`. -/
private theorem cl03ToQuat_reverse (x : CliffordAlgebra (Q_neg 3)) :
    cl03ToQuatPos (CliffordAlgebra.reverse x) = star (cl03ToQuatNeg x) ∧
    cl03ToQuatNeg (CliffordAlgebra.reverse x) = star (cl03ToQuatPos x) := by
  induction x using CliffordAlgebra.induction with
  | algebraMap r =>
    rw [CliffordAlgebra.reverse.commutes, AlgHom.commutes, AlgHom.commutes]
    constructor <;> (ext <;> simp [Algebra.algebraMap_eq_smul_one])
  | ι v =>
    rw [CliffordAlgebra.reverse_ι]
    simp only [cl03ToQuatPos, cl03ToQuatNeg, CliffordAlgebra.lift_ι_apply,
      LinearMap.coe_mk, AddHom.coe_mk]
    constructor <;> (ext <;> simp)
  | mul a b iha ihb =>
    rw [CliffordAlgebra.reverse.map_mul, map_mul, map_mul, map_mul, map_mul,
      iha.1, iha.2, ihb.1, ihb.2, star_mul, star_mul]
    exact ⟨rfl, rfl⟩
  | add a b iha ihb =>
    rw [map_add, map_add, map_add, map_add, map_add, iha.1, iha.2, ihb.1, ihb.2,
      star_add, star_add]
    exact ⟨rfl, rfl⟩

theorem cl03ToQuatPos_quatToCl03 (q : ℍ) : cl03ToQuatPos (quatToCl03 q) = q := by
  have hbi : cl03ToQuatPos bi = ⟨0, 1, 0, 0⟩ := by
    unfold bi cliffGen
    rw [map_mul]
    simp only [cl03ToQuatPos, CliffordAlgebra.lift_ι_apply, LinearMap.coe_mk, AddHom.coe_mk, basisVec]
    ext <;> simp [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
  have hbj : cl03ToQuatPos bj = ⟨0, 0, 1, 0⟩ := by
    unfold bj cliffGen
    rw [map_mul]
    simp only [cl03ToQuatPos, CliffordAlgebra.lift_ι_apply, LinearMap.coe_mk, AddHom.coe_mk, basisVec]
    ext <;> simp [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
  have hbk : cl03ToQuatPos bk = ⟨0, 0, 0, 1⟩ := by
    unfold bk cliffGen
    rw [map_mul]
    simp only [cl03ToQuatPos, CliffordAlgebra.lift_ι_apply, LinearMap.coe_mk, AddHom.coe_mk, basisVec]
    ext <;> simp [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
  simp only [quatToCl03, AlgHom.coe_mk, RingHom.coe_mk, MonoidHom.coe_mk, OneHom.coe_mk,
    map_add, map_smul, AlgHom.commutes, hbi, hbj, hbk]
  ext <;> simp [Algebra.algebraMap_eq_smul_one]

theorem cl03ToQuatNeg_quatToCl03 (q : ℍ) : cl03ToQuatNeg (quatToCl03 q) = q := by
  have hbi : cl03ToQuatNeg bi = ⟨0, 1, 0, 0⟩ := by
    unfold bi cliffGen
    rw [map_mul]
    simp only [cl03ToQuatNeg, CliffordAlgebra.lift_ι_apply, LinearMap.coe_mk, AddHom.coe_mk, basisVec]
    ext <;> simp [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
  have hbj : cl03ToQuatNeg bj = ⟨0, 0, 1, 0⟩ := by
    unfold bj cliffGen
    rw [map_mul]
    simp only [cl03ToQuatNeg, CliffordAlgebra.lift_ι_apply, LinearMap.coe_mk, AddHom.coe_mk, basisVec]
    ext <;> simp [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
  have hbk : cl03ToQuatNeg bk = ⟨0, 0, 0, 1⟩ := by
    unfold bk cliffGen
    rw [map_mul]
    simp only [cl03ToQuatNeg, CliffordAlgebra.lift_ι_apply, LinearMap.coe_mk, AddHom.coe_mk, basisVec]
    ext <;> simp [Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]
  simp only [quatToCl03, AlgHom.coe_mk, RingHom.coe_mk, MonoidHom.coe_mk, OneHom.coe_mk,
    map_add, map_smul, AlgHom.commutes, hbi, hbj, hbk]
  ext <;> simp [Algebra.algebraMap_eq_smul_one]

theorem quatToCl03_injective : Function.Injective quatToCl03 :=
  Function.LeftInverse.injective cl03ToQuatPos_quatToCl03

/-- Explicit `2×2` complex matrix representation `Cl_{0,3} →ₐ[ℝ] Matrix (Fin 2) (Fin 2) ℂ`
matching `Quaternion.toMatrixℂ` identically on `quatToCl03 q`. -/
noncomputable def cl03ToMat2C : CliffordAlgebra (Q_neg 3) →ₐ[ℝ] Matrix (Fin 2) (Fin 2) ℂ :=
  Quaternion.toMatrixℂ.comp cl03ToQuatPos

theorem cl03ToMat2C_quatToCl03 (q : ℍ) :
    cl03ToMat2C (quatToCl03 q) = Quaternion.toMatrixℂ q := by
  simp [cl03ToMat2C, cl03ToQuatPos_quatToCl03]

/-- Canonical reversion-invariant symmetric scalar trace on `Cl_{0,3}`, averaging both
`ℍ` Wedderburn factors (`tr₀(x) = ½ Re(π₊(x) + π₋(x))`), so `tr₀(1) = 1`, `tr₀(e₀e₁e₂) = 0`,
and `tr₀(reverse x) = tr₀(x)` holds unconditionally on ALL of `Cl_{0,3}`. -/
noncomputable def traceCl03 : CliffordTrace (Q_neg 3) where
  tr0 :=
    { toFun := fun x => (1 / 2 : ℝ) * ((cl03ToQuatPos x).re + (cl03ToQuatNeg x).re)
      map_add' := fun x y => by simp; ring
      map_smul' := fun r x => by simp; ring }
  tr0_reverse := fun x => by
    simp only [LinearMap.coe_mk, AddHom.coe_mk, (cl03ToQuat_reverse x).1, (cl03ToQuat_reverse x).2,
      Quaternion.re_star]
    ring
  tr0_mul_comm := fun x y => by
    simp only [LinearMap.coe_mk, AddHom.coe_mk, map_mul, Quaternion.re_mul]
    ring

theorem traceCl03_one : traceCl03.tr0 1 = 1 := by
  simp [traceCl03]; norm_num

theorem traceCl03_quatToCl03 (q : ℍ) :
    traceCl03.tr0 (quatToCl03 q) = q.re := by
  simp only [traceCl03, LinearMap.coe_mk, AddHom.coe_mk,
    cl03ToQuatPos_quatToCl03, cl03ToQuatNeg_quatToCl03]
  ring

/-- Every product `ι(v) * ι(w)` in `Cl_{0,3}` equals `quatToCl03 ⟨-(v·w), (v×w)₀, (v×w)₁, (v×w)₂⟩`
(the geometric product decomposes into dot product + 3D cross product). -/
private theorem iota_mul_iota_cl03 (v w : Fin 3 → ℝ) :
    CliffordAlgebra.ι (Q_neg 3) v * CliffordAlgebra.ι (Q_neg 3) w
      = quatToCl03
          ⟨-(v 0 * w 0 + v 1 * w 1 + v 2 * w 2),
           v 1 * w 2 - v 2 * w 1,
           v 2 * w 0 - v 0 * w 2,
           v 0 * w 1 - v 1 * w 0⟩ := by
  rw [iota_eq_sum_cliffGen v, iota_eq_sum_cliffGen w, Fin.sum_univ_three, Fin.sum_univ_three]
  have h10 : cliffGen 3 1 * cliffGen 3 0 = -bk := by
    unfold bk; exact cliffGen_anticomm (by decide : (1 : Fin 3) ≠ 0)
  have h21 : cliffGen 3 2 * cliffGen 3 1 = -bi := by
    unfold bi; exact cliffGen_anticomm (by decide : (2 : Fin 3) ≠ 1)
  have h02 : cliffGen 3 0 * cliffGen 3 2 = -bj := by
    unfold bj; exact cliffGen_anticomm (by decide : (0 : Fin 3) ≠ 2)
  have h01 : cliffGen 3 0 * cliffGen 3 1 = bk := rfl
  have h12 : cliffGen 3 1 * cliffGen 3 2 = bi := rfl
  have h20 : cliffGen 3 2 * cliffGen 3 0 = bj := rfl
  simp only [quatToCl03, AlgHom.coe_mk, RingHom.coe_mk, MonoidHom.coe_mk, OneHom.coe_mk]
  simp only [add_mul, mul_add, smul_mul_smul_comm, cliffGen_sq 3 0, cliffGen_sq 3 1, cliffGen_sq 3 2,
    h01, h12, h20, h10, h21, h02, Algebra.algebraMap_eq_smul_one, smul_neg, neg_smul, add_smul,
    sub_smul]
  module

/-- Exact characterization of the even subalgebra `Cl⁺_{0,3}`: every even element is `quatToCl03 q`. -/
theorem mem_even_cl03_iff (x : CliffordAlgebra (Q_neg 3)) :
    x ∈ CliffordAlgebra.even (Q_neg 3) ↔ ∃ q : ℍ, x = quatToCl03 q := by
  constructor
  · intro hx
    have hx' : x ∈ CliffordAlgebra.evenOdd (Q_neg 3) 0 := by
      rwa [← CliffordAlgebra.even_toSubmodule]
    refine CliffordAlgebra.evenOdd_induction (Q_neg 3) 0
      (motive := fun y _ => ∃ q : ℍ, y = quatToCl03 q) ?_ ?_ ?_ x hx'
    · intro v hv
      simp only [ZMod.val_zero, pow_zero, Submodule.mem_one] at hv
      obtain ⟨r, rfl⟩ := hv
      exact ⟨(r : ℍ), by simp [quatToCl03, Algebra.algebraMap_eq_smul_one]⟩
    · intro a b _ _ ⟨q₁, hq₁⟩ ⟨q₂, hq₂⟩
      exact ⟨q₁ + q₂, by rw [map_add, hq₁, hq₂]⟩
    · intro m₁ m₂ y _ ⟨q, hq⟩
      refine ⟨⟨-(m₁ 0 * m₂ 0 + m₁ 1 * m₂ 1 + m₁ 2 * m₂ 2),
          m₁ 1 * m₂ 2 - m₁ 2 * m₂ 1, m₁ 2 * m₂ 0 - m₁ 0 * m₂ 2,
          m₁ 0 * m₂ 1 - m₁ 1 * m₂ 0⟩ * q, ?_⟩
      rw [map_mul, ← iota_mul_iota_cl03, ← hq]
  · rintro ⟨q, rfl⟩
    exact quatToCl03_mem_even q

/-- **Exact `ℝ`-algebra isomorphism `Cl⁺_{0,3} ≃ₐ[ℝ] ℍ`.** -/
noncomputable def evenCl03EquivQuat : CliffordAlgebra.even (Q_neg 3) ≃ₐ[ℝ] ℍ :=
  (AlgEquiv.ofBijective
    (quatToCl03.codRestrict (CliffordAlgebra.even (Q_neg 3)) quatToCl03_mem_even)
    ⟨fun q₁ q₂ h => quatToCl03_injective (congrArg Subtype.val h),
     fun ⟨x, hx⟩ => by
       obtain ⟨q, rfl⟩ := (mem_even_cl03_iff x).mp hx
       exact ⟨q, Subtype.ext rfl⟩⟩).symm

/-- The genuine `Spin(3)` group inside `Cl⁺_{0,3}`: `{ u ∈ Cl⁺_{0,3} | reverse u * u = 1 }`. -/
def Spin3 : Submonoid (CliffordAlgebra.even (Q_neg 3)) where
  carrier := { u | IsSpinRotor (u : CliffordAlgebra (Q_neg 3)) }
  one_mem' := isSpinRotor_one
  mul_mem' := fun ha hb => isSpinRotor_mul ha hb

/-- Bundled group isomorphism `Spin(3) ≃* unitary ℍ` (unit even multivectors ≅ unit quaternions). -/
noncomputable def spin3MulEquivUnitaryQuat : Spin3 ≃* unitary ℍ where
  toFun u :=
    ⟨evenCl03EquivQuat u.1, by
      rw [Unitary.mem_iff]
      have hu : CliffordAlgebra.reverse (u.1 : CliffordAlgebra (Q_neg 3)) * u.1 = 1 := u.2
      have hback : (u.1 : CliffordAlgebra (Q_neg 3)) = quatToCl03 (evenCl03EquivQuat u.1) := by
        have h := evenCl03EquivQuat.symm_apply_apply u.1
        exact congrArg Subtype.val h.symm
      rw [hback, reverse_quatToCl03, ← map_mul] at hu
      have h1 : star (evenCl03EquivQuat u.1) * evenCl03EquivQuat u.1 = 1 :=
        quatToCl03_injective (by simpa using hu)
      have hnorm : Quaternion.normSq (evenCl03EquivQuat u.1) = 1 := by
        rw [Quaternion.star_mul_self] at h1
        apply Quaternion.coe_injective
        rw [h1, Quaternion.coe_one]
      exact ⟨h1, by rw [Quaternion.self_mul_star, hnorm, Quaternion.coe_one]⟩⟩
  invFun q :=
    ⟨⟨quatToCl03 q.1, quatToCl03_mem_even q.1⟩,
      quatToCl03_isSpinRotor (Quaternion.normSq_eq_one_of_mem_unitary q.2)⟩
  left_inv u := by
    apply Subtype.ext
    apply Subtype.ext
    have h := evenCl03EquivQuat.symm_apply_apply u.1
    exact congrArg Subtype.val h
  right_inv q := by
    apply Subtype.ext
    change evenCl03EquivQuat (evenCl03EquivQuat.symm q.1) = q.1
    exact evenCl03EquivQuat.apply_symm_apply q.1
  map_mul' u v := by
    apply Subtype.ext
    exact map_mul evenCl03EquivQuat u.1 v.1

/-- **BRIDGE 2(a) CLIFFORD-ALGEBRA LIFT (`Spin(3) ≃* SU(2)` group/manifold bijection, riding
`Foundation.Upstream.QuaternionSU2`):**
bundled group isomorphism between `Spin3 = { u ∈ Cl⁺_{0,3} | ũ u = 1 }` and the genuine special
unitary group `Matrix.specialUnitaryGroup (Fin 2) ℂ`, factoring through `cl03ToMat2C` with ZERO
spurious non-unitary matrices. (Bridge 2(b) `tangentProj` equivariance is in `BridgeSU2.lean`;
Bridges 1 & 3 are in `BridgeRiesz.lean` and `BridgeLohe.lean` — not proved here.) -/
noncomputable def spin3MulEquivSU2 : Spin3 ≃* Matrix.specialUnitaryGroup (Fin 2) ℂ :=
  spin3MulEquivUnitaryQuat.trans Quaternion.unitaryMulEquivSpecialUnitaryGroup

/-- `spin3MulEquivSU2` acts identically to `cl03ToMat2C` on underlying multivectors. -/
theorem spin3MulEquivSU2_coe (u : Spin3) :
    ((spin3MulEquivSU2 u : Matrix.specialUnitaryGroup (Fin 2) ℂ) : Matrix (Fin 2) (Fin 2) ℂ)
      = cl03ToMat2C (u.1 : CliffordAlgebra (Q_neg 3)) := by
  have hback : (u.1 : CliffordAlgebra (Q_neg 3)) = quatToCl03 (evenCl03EquivQuat u.1) := by
    have h := evenCl03EquivQuat.symm_apply_apply u.1
    exact congrArg Subtype.val h.symm
  show Quaternion.toMatrixℂ (evenCl03EquivQuat u.1) = cl03ToMat2C (u.1 : CliffordAlgebra (Q_neg 3))
  rw [hback, cl03ToMat2C_quatToCl03]

/-- Explicit matrix characterization of the Bridge 2(a) Clifford-algebra lift (`Spin(3) ≃* SU(2)`
group/manifold bijection, riding `Foundation.Upstream.QuaternionSU2`):
every unit quaternion embeds into `Spin(3)` and maps via `cl03ToMat2C` into `SU(2)`
(`Mᴴ * M = 1 ∧ M.det = 1`), and conversely every `M ∈ SU(2)` is `cl03ToMat2C (quatToCl03 q)`
for a UNIQUE unit quaternion `q`. (Bridge 2(b) `tangentProj` equivariance lives in `BridgeSU2.lean`,
and Bridges 1 & 3 live in `BridgeRiesz.lean` and `BridgeLohe.lean`.) -/
theorem bridge2_spin3_iff_su2 :
    (∀ q : ℍ, Quaternion.normSq q = 1 →
        IsSpinRotor (quatToCl03 q) ∧
        (cl03ToMat2C (quatToCl03 q))ᴴ * cl03ToMat2C (quatToCl03 q) = 1 ∧
        (cl03ToMat2C (quatToCl03 q)).det = 1) ∧
    (∀ M : Matrix (Fin 2) (Fin 2) ℂ, Mᴴ * M = 1 → M.det = 1 →
        ∃! q : ℍ, Quaternion.normSq q = 1 ∧ cl03ToMat2C (quatToCl03 q) = M) := by
  constructor
  · intro q hq
    refine ⟨quatToCl03_isSpinRotor hq, ?_, ?_⟩
    · rw [cl03ToMat2C_quatToCl03, Quaternion.toMatrixℂ_conjTranspose_mul, hq]
      simp
    · rw [cl03ToMat2C_quatToCl03, Quaternion.toMatrixℂ_det, hq]
      simp
  · intro M hU hdet
    have hmem : M ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ := by
      rw [Matrix.mem_specialUnitaryGroup_iff]
      refine ⟨?_, hdet⟩
      rw [Matrix.mem_unitaryGroup_iff', Matrix.star_eq_conjTranspose]
      exact hU
    obtain ⟨q, hq, hqM⟩ := Quaternion.exists_quaternion_toMatrixℂ_eq hmem
    refine ⟨q, ⟨hq, by rw [cl03ToMat2C_quatToCl03, hqM]⟩, ?_⟩
    rintro q' ⟨_, hq'M⟩
    rw [cl03ToMat2C_quatToCl03] at hq'M
    exact Quaternion.toMatrixℂ_injective (hq'M.trans hqM.symm)

/-- Single-bond exact equality between `cliffordBond traceCl03` and `(star u * r * v).re`. -/
theorem cliffordBond_cl03_eq_quatRe (r u v : ℍ) :
    cliffordBond traceCl03 (quatToCl03 r) (quatToCl03 u) (quatToCl03 v)
      = (star u * r * v).re := by
  unfold cliffordBond
  rw [reverse_quatToCl03, ← map_mul, ← map_mul, traceCl03_quatToCl03]

/-- **EXACT NON-ABELIAN SPECIALIZATION (`MotherSpineSU2SL` & `MotherPrimitive` at `d = 2`):**
on `Cl⁺_{0,3} ≅ ℍ` with `K = Kr (quatCoupling Q)` (`‖Q_ij‖/2`) and `R = quatToCl03 ∘ quatConn Q`,
`cliffordMotherEnergy traceCl03` equals `quatCartesianEnergy Q q` IDENTICALLY, and
`2 * cliffordMotherEnergy ...` equals `MotherPrimitive.motherEnergy` at `d = 2` (the exact
`tr I₂ = 2` trace factor matching `MotherSpineSU2SL.motherEnergy_su2_eq_twice_quatCartesianEnergy`). -/
theorem cliffordMotherEnergy_cl03_eq_quatCartesianEnergy {n : ℕ}
    (Q : Fin n → Fin n → ℍ) (q : Fin n → ℍ) :
    cliffordMotherEnergy traceCl03 (Kr (quatCoupling Q))
        (fun i j => quatToCl03 (quatConn Q i j))
        (fun i => quatToCl03 (q i))
      = quatCartesianEnergy Q q ∧
    2 * cliffordMotherEnergy traceCl03 (Kr (quatCoupling Q))
        (fun i j => quatToCl03 (quatConn Q i j))
        (fun i => quatToCl03 (q i))
      = motherEnergy (Kr (quatCoupling Q))
          (fun i j => Quaternion.toMatrixℂ (quatConn Q i j))
          (fun i => Quaternion.toMatrixℂ (q i)) := by
  have hq : cliffordMotherEnergy traceCl03 (Kr (quatCoupling Q))
        (fun i j => quatToCl03 (quatConn Q i j))
        (fun i => quatToCl03 (q i))
      = quatCartesianEnergy Q q := by
    unfold cliffordMotherEnergy quatCartesianEnergy
    rw [neg_mul, neg_inj, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [cliffordBond_cl03_eq_quatRe]
    have hrec := quatCoupling_smul_quatConn Q i j
    conv_rhs => rw [← hrec, mul_smul_comm, smul_mul_assoc, Quaternion.re_smul]
    ring
  refine ⟨hq, ?_⟩
  rw [hq, motherEnergy_su2_eq_twice_quatCartesianEnergy]

/-- **Non-Abelian Compositional Non-Commutativity Witness (`G2` Mind Bridge):**
explicit rotors `u_A = bi` and `u_B = bj` in `Spin(3) ⊂ Cl⁺_{0,3}` satisfy `u_A * u_B ≠ u_B * u_A`,
strictly separating `Spin(3)` from abelian `Spin(2)`. -/
theorem spin3_nonabelian_witness :
    ∃ u_A u_B : Spin3, u_A * u_B ≠ u_B * u_A := by
  let uA : Spin3 := ⟨⟨bi, bi_mem_even⟩, by
    show IsSpinRotor bi
    unfold IsSpinRotor
    rw [reverse_bi, neg_mul, bi_sq, neg_neg]⟩
  let uB : Spin3 := ⟨⟨bj, bj_mem_even⟩, by
    show IsSpinRotor bj
    unfold IsSpinRotor
    rw [reverse_bj, neg_mul, bj_sq, neg_neg]⟩
  refine ⟨uA, uB, ?_⟩
  intro h
  have hval : bi * bj = bj * bi := congrArg (fun x : Spin3 => (x.1 : CliffordAlgebra (Q_neg 3))) h
  rw [bi_mul_bj, bj_mul_bi] at hval
  have hq : cl03ToQuatPos bk = cl03ToQuatPos (-bk) := congrArg cl03ToQuatPos hval
  have hbk : cl03ToQuatPos bk = ⟨0, 0, 0, 1⟩ := by
    have := cl03ToQuatPos_quatToCl03 ⟨0, 0, 0, 1⟩
    simpa [quatToCl03] using this
  rw [map_neg, hbk] at hq
  have himK := congrArg (fun r : ℍ => r.imK) hq
  norm_num at himK

/-- **PART 2 HEADLINE — Exact Specializations of `cliffordMotherEnergy` Encompassing `Kuramoto`,
`MotherPrimitive`, & `MotherSpineSU2SL` + Bridge 2(a) Clifford-Algebra Lift (`Spin(3) ≃* SU(2)`,
riding `Foundation.Upstream.QuaternionSU2`) + Non-Abelian Witness.**
Companion explicit bundled equivalences: `evenCl02EquivComplex`, `spin2MulEquivU1`,
`evenCl03EquivQuat`, and `spin3MulEquivSU2` (witnessed here via `Nonempty`).
HONEST SCOPE: Bridge 2(b) (`tangentProj` equivariance, in `BridgeSU2.lean`) and Bridges 1 & 3
(Riesz gradient vector / induced-metric Lohe flow, in `BridgeRiesz.lean` and `BridgeLohe.lean`)
are separate files and not proved here. -/
theorem cliffordMotherPrimitive_specializes_u1_and_su2 {n : ℕ}
    (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n))
    (Q : Fin n → Fin n → ℍ) (q : Fin n → ℍ) :
    (cliffordMotherEnergy traceCl02 K (fun _ _ => 1)
        (fun i => complexToCl02 (Complex.exp (((φ i : ℝ) : ℂ) * Complex.I)))
      = motherEnergy K (fun _ _ => !![Complex.exp (((0 : ℝ) : ℂ) * Complex.I)])
          (fun i => !![Complex.exp (((φ i : ℝ) : ℂ) * Complex.I)]) ∧
     cliffordMotherEnergy traceCl02 K (fun _ _ => 1)
        (fun i => complexToCl02 (Complex.exp (((φ i : ℝ) : ℂ) * Complex.I)))
      = kuramotoEnergy K φ) ∧
    (cliffordMotherEnergy traceCl03 (Kr (quatCoupling Q))
        (fun i j => quatToCl03 (quatConn Q i j))
        (fun i => quatToCl03 (q i))
      = quatCartesianEnergy Q q ∧
     2 * cliffordMotherEnergy traceCl03 (Kr (quatCoupling Q))
        (fun i j => quatToCl03 (quatConn Q i j))
        (fun i => quatToCl03 (q i))
      = motherEnergy (Kr (quatCoupling Q))
          (fun i j => Quaternion.toMatrixℂ (quatConn Q i j))
          (fun i => Quaternion.toMatrixℂ (q i))) ∧
    ((∀ u v : Spin2, u * v = v * u) ∧ (∃ u_A u_B : Spin3, u_A * u_B ≠ u_B * u_A)) ∧
    ((∀ r : ℍ, Quaternion.normSq r = 1 →
        IsSpinRotor (quatToCl03 r) ∧
        (cl03ToMat2C (quatToCl03 r))ᴴ * cl03ToMat2C (quatToCl03 r) = 1 ∧
        (cl03ToMat2C (quatToCl03 r)).det = 1) ∧
     (∀ M : Matrix (Fin 2) (Fin 2) ℂ, Mᴴ * M = 1 → M.det = 1 →
        ∃! r : ℍ, Quaternion.normSq r = 1 ∧ cl03ToMat2C (quatToCl03 r) = M)) ∧
    (Nonempty (CliffordAlgebra.even (Q_neg 2) ≃ₐ[ℝ] ℂ) ∧
     Nonempty (Spin2 ≃* unitary ℂ) ∧
     Nonempty (CliffordAlgebra.even (Q_neg 3) ≃ₐ[ℝ] ℍ) ∧
     Nonempty (Spin3 ≃* Matrix.specialUnitaryGroup (Fin 2) ℂ)) :=
  ⟨cliffordMotherEnergy_cl02_eq_motherEnergy_and_kuramoto K φ,
   cliffordMotherEnergy_cl03_eq_quatCartesianEnergy Q q,
   ⟨spin2_abelian, spin3_nonabelian_witness⟩,
   bridge2_spin3_iff_su2,
   ⟨⟨evenCl02EquivComplex⟩, ⟨spin2MulEquivU1⟩, ⟨evenCl03EquivQuat⟩, ⟨spin3MulEquivSU2⟩⟩⟩

end CliffordSpecializations

/-! ##########################################################################################
    PART 3 — COMPACT EUCLIDEAN `𝔰𝔬(p + q)` BLOCK-SPLITTING (`Gravity ⊕ Gauge ⊕ Mixed`)
             AND ARITHMETIC SPINOR-DIMENSION IDENTITIES

    HONEST SCOPE:
    * `SkewMat n` models compact Euclidean `𝔰𝔬(n)` (`Aᵀ = -A`) as a standalone matrix Lie algebra —
      NOT Lorentzian `𝔰𝔬(1, 3)` / `𝔰𝔬(1, 13)`, and NOT formally mapped into degree-2 bivectors of
      `CliffordAlgebra (Q_neg n)` here.
    * The spinor counts `2^(14/2 - 1) = 64 = 2*16 + 2*16` and `2^(11/2) = 32 = 16 + 16` are
      ARITHMETIC SPINOR-DIMENSION IDENTITIES ONLY (no explicit `Spin(14)` / `Spin(11)` spinor
      module construction or branching rule is formalized here).
    ########################################################################################## -/

section BivectorUnification

/-- Antisymmetric real `n × n` matrices `SkewMat n`, modeling compact Euclidean `𝔰𝔬(n)` (`Aᵀ = -A`)
as a standalone matrix Lie algebra (not Lorentzian `𝔰𝔬(1, n-1)`, and not formally mapped into
degree-2 bivectors of `CliffordAlgebra (Q_neg n)` in this module). -/
abbrev SkewMat (n : ℕ) : Type := { A : Matrix (Fin n) (Fin n) ℝ // Aᵀ = -A }

/-- Matrix Lie commutator `[A, B] = A B - B A`. -/
def lieBracket {n : ℕ} (A B : Matrix (Fin n) (Fin n) ℝ) : Matrix (Fin n) (Fin n) ℝ :=
  A * B - B * A

/-- The commutator of two skew-symmetric matrices is skew-symmetric. -/
theorem lieBracket_skew {n : ℕ} {A B : Matrix (Fin n) (Fin n) ℝ}
    (hA : Aᵀ = -A) (hB : Bᵀ = -B) : (lieBracket A B)ᵀ = -lieBracket A B := by
  unfold lieBracket
  rw [Matrix.transpose_sub, Matrix.transpose_mul, Matrix.transpose_mul, hA, hB]
  simp only [neg_mul, mul_neg, neg_neg, neg_sub]

/-- Antisymmetry `[A, B] = -[B, A]`. -/
theorem lieBracket_antisymm {n : ℕ} (A B : Matrix (Fin n) (Fin n) ℝ) :
    lieBracket A B = -lieBracket B A := by
  unfold lieBracket
  rw [neg_sub]

/-- Jacobi identity `[[A, B], C] + [[B, C], A] + [[C, A], B] = 0`. -/
theorem lieBracket_jacobi {n : ℕ} (A B C : Matrix (Fin n) (Fin n) ℝ) :
    lieBracket (lieBracket A B) C + lieBracket (lieBracket B C) A + lieBracket (lieBracket C A) B = 0 := by
  unfold lieBracket
  simp only [sub_mul, mul_sub, mul_assoc]
  abel

/-- Induced Lie bracket on `SkewMat n`. -/
def lieBracketSkew {n : ℕ} (A B : SkewMat n) : SkewMat n :=
  ⟨lieBracket A.1 B.1, lieBracket_skew A.2 B.2⟩

/-- Upper-left `p × p` Gravity (`𝔰𝔬(p)`) projection on `(p + q) × (p + q)` matrices. -/
def projGravity (p q : ℕ) (A : Matrix (Fin (p + q)) (Fin (p + q)) ℝ) :
    Matrix (Fin (p + q)) (Fin (p + q)) ℝ :=
  Matrix.of fun i j => if i.val < p ∧ j.val < p then A i j else 0

/-- Lower-right `q × q` Gauge (`𝔰𝔬(q)`) projection on `(p + q) × (p + q)` matrices. -/
def projGauge (p q : ℕ) (A : Matrix (Fin (p + q)) (Fin (p + q)) ℝ) :
    Matrix (Fin (p + q)) (Fin (p + q)) ℝ :=
  Matrix.of fun i j => if p ≤ i.val ∧ p ≤ j.val then A i j else 0

/-- Off-diagonal `p × q ⊕ q × p` Mixed Vierbein / Higgs projection on `(p + q) × (p + q)` matrices. -/
def projMixed (p q : ℕ) (A : Matrix (Fin (p + q)) (Fin (p + q)) ℝ) :
    Matrix (Fin (p + q)) (Fin (p + q)) ℝ :=
  Matrix.of fun i j =>
    if (i.val < p ∧ p ≤ j.val) ∨ (p ≤ i.val ∧ j.val < p) then A i j else 0

/-- Exact orthogonal block decomposition `A = projGravity A + projGauge A + projMixed A`. -/
theorem bivector_decomp (p q : ℕ) (A : Matrix (Fin (p + q)) (Fin (p + q)) ℝ) :
    A = projGravity p q A + projGauge p q A + projMixed p q A := by
  ext i j
  simp only [Matrix.add_apply, projGravity, projGauge, projMixed, Matrix.of_apply]
  by_cases hi : i.val < p <;> by_cases hj : j.val < p
  · have hni : ¬(p ≤ i.val) := by omega
    have hnj : ¬(p ≤ j.val) := by omega
    simp [hi, hj, hni, hnj]
  · have hni : ¬(p ≤ i.val) := by omega
    have hgj : p ≤ j.val := by omega
    simp [hi, hj, hni, hgj]
  · have hgi : p ≤ i.val := by omega
    have hnj : ¬(p ≤ j.val) := by omega
    simp [hi, hj, hgi, hnj]
  · have hgi : p ≤ i.val := by omega
    have hgj : p ≤ j.val := by omega
    simp [hi, hj, hgi, hgj]

/-- `projGravity` preserves skew-symmetry. -/
theorem projGravity_skew (p q : ℕ) {A : Matrix (Fin (p + q)) (Fin (p + q)) ℝ}
    (hA : Aᵀ = -A) : (projGravity p q A)ᵀ = -projGravity p q A := by
  ext i j
  have hij : A j i = -A i j := by
    have := congrFun (congrFun hA i) j
    simpa [Matrix.transpose_apply] using this
  simp only [Matrix.transpose_apply, Matrix.neg_apply, projGravity, Matrix.of_apply]
  by_cases h : i.val < p ∧ j.val < p
  · simp [h, hij]
  · have h' : ¬(j.val < p ∧ i.val < p) := fun hc => h ⟨hc.2, hc.1⟩
    simp [h, h']

/-- `projGauge` preserves skew-symmetry. -/
theorem projGauge_skew (p q : ℕ) {A : Matrix (Fin (p + q)) (Fin (p + q)) ℝ}
    (hA : Aᵀ = -A) : (projGauge p q A)ᵀ = -projGauge p q A := by
  ext i j
  have hij : A j i = -A i j := by
    have := congrFun (congrFun hA i) j
    simpa [Matrix.transpose_apply] using this
  simp only [Matrix.transpose_apply, Matrix.neg_apply, projGauge, Matrix.of_apply]
  by_cases h : p ≤ i.val ∧ p ≤ j.val
  · simp [h, hij]
  · have h' : ¬(p ≤ j.val ∧ p ≤ i.val) := fun hc => h ⟨hc.2, hc.1⟩
    simp [h, h']

/-- `projMixed` preserves skew-symmetry. -/
theorem projMixed_skew (p q : ℕ) {A : Matrix (Fin (p + q)) (Fin (p + q)) ℝ}
    (hA : Aᵀ = -A) : (projMixed p q A)ᵀ = -projMixed p q A := by
  ext i j
  have hij : A j i = -A i j := by
    have := congrFun (congrFun hA i) j
    simpa [Matrix.transpose_apply] using this
  simp only [Matrix.transpose_apply, Matrix.neg_apply, projMixed, Matrix.of_apply]
  by_cases h : (i.val < p ∧ p ≤ j.val) ∨ (p ≤ i.val ∧ j.val < p)
  · have h' : (j.val < p ∧ p ≤ i.val) ∨ (p ≤ j.val ∧ i.val < p) := by
      rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩
      · exact Or.inr ⟨h2, h1⟩
      · exact Or.inl ⟨h2, h1⟩
    simp [h, h', hij]
  · have h' : ¬((j.val < p ∧ p ≤ i.val) ∨ (p ≤ j.val ∧ i.val < p)) := by
      rintro (⟨h1, h2⟩ | ⟨h1, h2⟩)
      · exact h (Or.inr ⟨h2, h1⟩)
      · exact h (Or.inl ⟨h2, h1⟩)
    simp [h, h']

/-- Skew-matrix bundled projections. -/
def projGravitySkew (p q : ℕ) (A : SkewMat (p + q)) : SkewMat (p + q) :=
  ⟨projGravity p q A.1, projGravity_skew p q A.2⟩

def projGaugeSkew (p q : ℕ) (A : SkewMat (p + q)) : SkewMat (p + q) :=
  ⟨projGauge p q A.1, projGauge_skew p q A.2⟩

def projMixedSkew (p q : ℕ) (A : SkewMat (p + q)) : SkewMat (p + q) :=
  ⟨projMixed p q A.1, projMixed_skew p q A.2⟩

/-- Product of a Gravity block and a Gauge block vanishes identically. -/
theorem projGravity_mul_projGauge (p q : ℕ) (A B : Matrix (Fin (p + q)) (Fin (p + q)) ℝ) :
    projGravity p q A * projGauge p q B = 0 := by
  ext i j
  simp only [Matrix.mul_apply, Matrix.zero_apply, projGravity, projGauge, Matrix.of_apply]
  refine Finset.sum_eq_zero fun k _ => ?_
  by_cases hk : k.val < p
  · have hnk : ¬(p ≤ k.val) := by omega
    simp [hk, hnk]
  · simp [hk]

/-- Product of a Gauge block and a Gravity block vanishes identically. -/
theorem projGauge_mul_projGravity (p q : ℕ) (A B : Matrix (Fin (p + q)) (Fin (p + q)) ℝ) :
    projGauge p q B * projGravity p q A = 0 := by
  ext i j
  simp only [Matrix.mul_apply, Matrix.zero_apply, projGravity, projGauge, Matrix.of_apply]
  refine Finset.sum_eq_zero fun k _ => ?_
  by_cases hk : k.val < p
  · have hnk : ¬(p ≤ k.val) := by omega
    simp [hk, hnk]
  · simp [hk]

/-- **Exact Coleman–Mandula-compatible block commutation of Gravity & Gauge Subalgebras:**
`[projGravity A, projGauge B] = 0`. -/
theorem lieBracket_gravity_gauge_zero (p q : ℕ) (A B : Matrix (Fin (p + q)) (Fin (p + q)) ℝ) :
    lieBracket (projGravity p q A) (projGauge p q B) = 0 := by
  unfold lieBracket
  rw [projGravity_mul_projGauge, projGauge_mul_projGravity, sub_self]

/-- **Exact Closure of the Gravity Subalgebra:** `[Gravity, Gravity] ⊂ Gravity`. -/
theorem lieBracket_gravity_closed (p q : ℕ) (A B : Matrix (Fin (p + q)) (Fin (p + q)) ℝ) :
    projGravity p q (lieBracket (projGravity p q A) (projGravity p q B))
      = lieBracket (projGravity p q A) (projGravity p q B) := by
  ext i j
  simp only [projGravity, lieBracket, Matrix.of_apply, Matrix.sub_apply, Matrix.mul_apply]
  by_cases h : i.val < p ∧ j.val < p
  · simp [h]
  · simp only [if_neg h]
    have hmul : ∀ X Y : Matrix (Fin (p + q)) (Fin (p + q)) ℝ,
        ∑ k : Fin (p + q),
          (if i.val < p ∧ k.val < p then X i k else 0) *
          (if k.val < p ∧ j.val < p then Y k j else 0) = 0 := by
      intro X Y
      refine Finset.sum_eq_zero fun k _ => ?_
      by_cases hi : i.val < p
      · have hnj : ¬(j.val < p) := fun hj => h ⟨hi, hj⟩
        simp [hnj]
      · simp [hi]
    rw [hmul A B, hmul B A, sub_self]

/-- **Exact Closure of the Gauge Subalgebra:** `[Gauge, Gauge] ⊂ Gauge`. -/
theorem lieBracket_gauge_closed (p q : ℕ) (A B : Matrix (Fin (p + q)) (Fin (p + q)) ℝ) :
    projGauge p q (lieBracket (projGauge p q A) (projGauge p q B))
      = lieBracket (projGauge p q A) (projGauge p q B) := by
  ext i j
  simp only [projGauge, lieBracket, Matrix.of_apply, Matrix.sub_apply, Matrix.mul_apply]
  by_cases h : p ≤ i.val ∧ p ≤ j.val
  · simp [h]
  · simp only [if_neg h]
    have hmul : ∀ X Y : Matrix (Fin (p + q)) (Fin (p + q)) ℝ,
        ∑ k : Fin (p + q),
          (if p ≤ i.val ∧ p ≤ k.val then X i k else 0) *
          (if p ≤ k.val ∧ p ≤ j.val then Y k j else 0) = 0 := by
      intro X Y
      refine Finset.sum_eq_zero fun k _ => ?_
      by_cases hi : p ≤ i.val
      · have hnj : ¬(p ≤ j.val) := fun hj => h ⟨hi, hj⟩
        simp [hnj]
      · simp [hi]
    rw [hmul A B, hmul B A, sub_self]

/-- **Exact Bifundamental Action of Gravity on Mixed Vierbein/Higgs:**
`[projGravity A, projMixed C]` lies strictly in the mixed `p × q` sector. -/
theorem lieBracket_gravity_mixed (p q : ℕ) (A C : Matrix (Fin (p + q)) (Fin (p + q)) ℝ) :
    projMixed p q (lieBracket (projGravity p q A) (projMixed p q C))
      = lieBracket (projGravity p q A) (projMixed p q C) := by
  ext i j
  simp only [projMixed, projGravity, lieBracket, Matrix.of_apply, Matrix.sub_apply, Matrix.mul_apply]
  by_cases h : (i.val < p ∧ p ≤ j.val) ∨ (p ≤ i.val ∧ j.val < p)
  · simp [h]
  · simp only [if_neg h]
    have h1 : ∑ k : Fin (p + q),
        (if i.val < p ∧ k.val < p then A i k else 0) *
        (if k.val < p ∧ p ≤ j.val ∨ p ≤ k.val ∧ j.val < p then C k j else 0) = 0 := by
      refine Finset.sum_eq_zero fun k _ => ?_
      by_cases hi : i.val < p
      · by_cases hk : k.val < p
        · have hnj : ¬(p ≤ j.val) := fun hj => h (Or.inl ⟨hi, hj⟩)
          have hnk : ¬(p ≤ k.val) := by omega
          simp [hi, hk, hnj, hnk]
        · simp [hk]
      · simp [hi]
    have h2 : ∑ k : Fin (p + q),
        (if i.val < p ∧ p ≤ k.val ∨ p ≤ i.val ∧ k.val < p then C i k else 0) *
        (if k.val < p ∧ j.val < p then A k j else 0) = 0 := by
      refine Finset.sum_eq_zero fun k _ => ?_
      by_cases hj : j.val < p
      · by_cases hk : k.val < p
        · have hni : ¬(p ≤ i.val) := fun hi => h (Or.inr ⟨hi, hj⟩)
          have hnk : ¬(p ≤ k.val) := by omega
          simp [hj, hk, hni, hnk]
        · simp [hk]
      · simp [hj]
    rw [h1, h2, sub_self]

/-- **Exact Bifundamental Action of Gauge on Mixed Vierbein/Higgs:**
`[projGauge B, projMixed C]` lies strictly in the mixed `p × q` sector. -/
theorem lieBracket_gauge_mixed (p q : ℕ) (B C : Matrix (Fin (p + q)) (Fin (p + q)) ℝ) :
    projMixed p q (lieBracket (projGauge p q B) (projMixed p q C))
      = lieBracket (projGauge p q B) (projMixed p q C) := by
  ext i j
  simp only [projMixed, projGauge, lieBracket, Matrix.of_apply, Matrix.sub_apply, Matrix.mul_apply]
  by_cases h : (i.val < p ∧ p ≤ j.val) ∨ (p ≤ i.val ∧ j.val < p)
  · simp [h]
  · simp only [if_neg h]
    have h1 : ∑ k : Fin (p + q),
        (if p ≤ i.val ∧ p ≤ k.val then B i k else 0) *
        (if k.val < p ∧ p ≤ j.val ∨ p ≤ k.val ∧ j.val < p then C k j else 0) = 0 := by
      refine Finset.sum_eq_zero fun k _ => ?_
      by_cases hi : p ≤ i.val
      · by_cases hk : p ≤ k.val
        · have hnj : ¬(j.val < p) := fun hj => h (Or.inr ⟨hi, hj⟩)
          have hnk : ¬(k.val < p) := by omega
          simp [hi, hk, hnj, hnk]
        · simp [hk]
      · simp [hi]
    have h2 : ∑ k : Fin (p + q),
        (if i.val < p ∧ p ≤ k.val ∨ p ≤ i.val ∧ k.val < p then C i k else 0) *
        (if p ≤ k.val ∧ p ≤ j.val then B k j else 0) = 0 := by
      refine Finset.sum_eq_zero fun k _ => ?_
      by_cases hj : p ≤ j.val
      · by_cases hk : p ≤ k.val
        · have hni : ¬(i.val < p) := fun hi => h (Or.inl ⟨hi, hj⟩)
          have hnk : ¬(k.val < p) := by omega
          simp [hj, hk, hni, hnk]
        · simp [hk]
      · simp [hj]
    rw [h1, h2, sub_self]

/-- **Cartan Symmetric-Space `ℤ₂`-Grading:** `[projMixed C, projMixed D]` has zero mixed component
(it lands strictly in `Gravity ⊕ Gauge`). -/
theorem lieBracket_mixed_mixed_no_mixed (p q : ℕ) (C D : Matrix (Fin (p + q)) (Fin (p + q)) ℝ) :
    projMixed p q (lieBracket (projMixed p q C) (projMixed p q D)) = 0 := by
  ext i j
  simp only [projMixed, lieBracket, Matrix.of_apply, Matrix.sub_apply, Matrix.mul_apply,
    Matrix.zero_apply]
  by_cases h : (i.val < p ∧ p ≤ j.val) ∨ (p ≤ i.val ∧ j.val < p)
  · simp only [if_pos h]
    have hmul : ∀ X Y : Matrix (Fin (p + q)) (Fin (p + q)) ℝ,
        ∑ k : Fin (p + q),
          (if i.val < p ∧ p ≤ k.val ∨ p ≤ i.val ∧ k.val < p then X i k else 0) *
          (if k.val < p ∧ p ≤ j.val ∨ p ≤ k.val ∧ j.val < p then Y k j else 0) = 0 := by
      intro X Y
      refine Finset.sum_eq_zero fun k _ => ?_
      rcases h with ⟨hi, hj⟩ | ⟨hi, hj⟩
      · by_cases hk : k.val < p
        · have hni : ¬(p ≤ i.val) := by omega
          have hnk : ¬(p ≤ k.val) := by omega
          simp [hi, hj, hk, hni, hnk]
        · have hgk : p ≤ k.val := by omega
          have hnj : ¬(j.val < p) := by omega
          simp [hi, hj, hk, hgk, hnj]
      · by_cases hk : k.val < p
        · have hnj : ¬(p ≤ j.val) := by omega
          have hnk : ¬(p ≤ k.val) := by omega
          simp [hi, hj, hk, hnj, hnk]
        · have hgk : p ≤ k.val := by omega
          have hni : ¬(i.val < p) := by omega
          simp [hi, hj, hk, hgk, hni]
    rw [hmul C D, hmul D C, sub_self]
  · simp [h]

/-- Bivector dimension `dim Λ² ℝⁿ = n (n - 1) / 2`. -/
def bivectorDim (n : ℕ) : ℕ := n * (n - 1) / 2

private theorem two_mul_bivectorDim (n : ℕ) : 2 * bivectorDim n = n * (n - 1) := by
  unfold bivectorDim
  cases n with
  | zero => rfl
  | succ m =>
    simp only [Nat.add_sub_cancel]
    have heven : 2 ∣ (m + 1) * m := by
      rcases Nat.even_or_odd m with ⟨k, hk⟩ | ⟨k, hk⟩
      · exact ⟨(m + 1) * k, by rw [hk]; ring⟩
      · exact ⟨(k + 1) * m, by rw [hk]; ring⟩
    exact Nat.mul_div_cancel' heven

/-- Exact bivector dimension splitting identity for all `p, q : ℕ`:
`p(p-1)/2 + q(q-1)/2 + p·q = (p+q)(p+q-1)/2`. -/
theorem bivectorDim_split (p q : ℕ) :
    bivectorDim p + bivectorDim q + p * q = bivectorDim (p + q) := by
  have hp := two_mul_bivectorDim p
  have hq := two_mul_bivectorDim q
  have hpq := two_mul_bivectorDim (p + q)
  have h2 : 2 * (bivectorDim p + bivectorDim q + p * q) = 2 * bivectorDim (p + q) := by
    rw [mul_add, mul_add, hp, hq, hpq]
    cases p with
    | zero => simp
    | succ a =>
      cases q with
      | zero => simp
      | succ b =>
        simp only [Nat.add_sub_cancel]
        have : a + 1 + (b + 1) - 1 = a + b + 1 := by omega
        rw [this]
        ring
  omega

/-- Upper-triangular index set `{ (i, j) ∈ Fin n × Fin n | i < j }` indexing the strictly
above-diagonal entries of an antisymmetric `n × n` matrix in `SkewMat n`. -/
def upperPairs (n : ℕ) : Finset (Fin n × Fin n) :=
  Finset.univ.filter fun p => p.1 < p.2

/-- The cardinality of the upper-triangular index set `upperPairs n` equals `bivectorDim n`. -/
theorem card_upperPairs_eq_bivectorDim (n : ℕ) :
    (upperPairs n).card = bivectorDim n := by
  unfold upperPairs bivectorDim
  induction n with
  | zero => decide
  | succ m ih =>
    have hsplit : (Finset.univ.filter fun p : Fin (m + 1) × Fin (m + 1) => p.1 < p.2).card
        = (Finset.univ.filter fun p : Fin m × Fin m => p.1 < p.2).card + m := by
      let f : Fin m × Fin m ↪ Fin (m + 1) × Fin (m + 1) :=
        ⟨fun p => (p.1.castSucc, p.2.castSucc), fun a b hab => by
          simp only [Prod.mk.injEq, Fin.castSucc_inj] at hab
          exact Prod.ext hab.1 hab.2⟩
      let g : Fin m ↪ Fin (m + 1) × Fin (m + 1) :=
        ⟨fun i => (i.castSucc, Fin.last m), fun a b hab => by
          simp only [Prod.mk.injEq, Fin.castSucc_inj] at hab
          exact hab.1⟩
      have hdisj : Disjoint ((Finset.univ.filter fun p : Fin m × Fin m => p.1 < p.2).map f)
          (Finset.univ.map g) := by
        rw [Finset.disjoint_left]
        intro x hx1 hx2
        rcases Finset.mem_map.mp hx1 with ⟨p, _, rfl⟩
        rcases Finset.mem_map.mp hx2 with ⟨i, _, hi⟩
        have h2 : p.2.castSucc = Fin.last m := (Prod.mk.inj hi).2.symm
        exact Fin.castSucc_ne_last p.2 h2
      have hunion : (Finset.univ.filter fun p : Fin (m + 1) × Fin (m + 1) => p.1 < p.2)
          = (Finset.univ.filter fun p : Fin m × Fin m => p.1 < p.2).map f ∪ Finset.univ.map g := by
        ext ⟨i, j⟩
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_union, Finset.mem_map]
        constructor
        · revert i
          refine Fin.lastCases ?_ (fun j' => ?_) j
          · intro i hij
            right
            have hi : i.val < m := hij
            refine ⟨⟨i.val, hi⟩, ?_⟩
            apply Prod.ext <;> simp [g]
          · intro i hij
            left
            have hi : i.val < m := lt_trans hij j'.isLt
            refine ⟨(⟨i.val, hi⟩, j'), hij, ?_⟩
            apply Prod.ext <;> simp [f]
        · rintro (⟨p, hp, hpeq⟩ | ⟨k, hkeq⟩)
          · obtain ⟨rfl, rfl⟩ := Prod.mk.inj hpeq
            exact hp
          · obtain ⟨rfl, rfl⟩ := Prod.mk.inj hkeq
            exact Fin.castSucc_lt_last k
      rw [hunion, Finset.card_union_of_disjoint hdisj, Finset.card_map, Finset.card_map,
        Finset.card_univ, Fintype.card_fin]
    rw [hsplit, ih]
    have hm := two_mul_bivectorDim m
    have hm1 := two_mul_bivectorDim (m + 1)
    unfold bivectorDim at hm hm1
    have hlin : 2 * (m * (m - 1) / 2 + m) = 2 * ((m + 1) * (m + 1 - 1) / 2) := by
      rw [mul_add, hm, hm1]
      cases m with
      | zero => simp
      | succ k => simp only [Nat.add_sub_cancel]; ring
    omega

/-- Exact dimension instantiation `(p, q) = (4, 10)` (`𝔰𝔬(14)`):
`6 (compact Euclidean 𝔰𝔬(4); matching 𝔰𝔬(1,3) in real dimension and block-grading structure only)
+ 45 (𝔰𝔬(10)) + 40 (mixed) = 91`, plus the **arithmetic spinor-dimension identity only**
`2^(14/2 - 1) = 64 = 2*16 + 2*16` (no explicit `Spin(14)` spinor module or branching rule is
constructed here). -/
theorem spin14_splitting :
    bivectorDim 4 = 6 ∧ bivectorDim 10 = 45 ∧ 4 * 10 = 40 ∧ bivectorDim 14 = 91 ∧
    bivectorDim 4 + bivectorDim 10 + 4 * 10 = bivectorDim (4 + 10) ∧
    2 ^ (14 / 2 - 1) = 64 ∧ (64 : ℕ) = 2 * 16 + 2 * 16 := by
  refine ⟨?_, ?_, ?_, ?_, bivectorDim_split 4 10, ?_, ?_⟩ <;> decide

/-- Exact dimension instantiation `(p, q) = (1, 10)` (5D Bulk `𝔰𝔬(11)`):
`0 + 45 (𝔰𝔬(10)) + 10 (mixed) = 55`, plus the **arithmetic spinor-dimension identity only**
`2^(11/2) = 32 = 16 + 16` (no explicit `Spin(11)` spinor module or branching rule is
constructed here). -/
theorem spin11_bulk_splitting :
    bivectorDim 1 = 0 ∧ bivectorDim 10 = 45 ∧ 1 * 10 = 10 ∧ bivectorDim 11 = 55 ∧
    bivectorDim 1 + bivectorDim 10 + 1 * 10 = bivectorDim (1 + 10) ∧
    2 ^ (11 / 2) = 32 ∧ (32 : ℕ) = 16 + 16 := by
  refine ⟨?_, ?_, ?_, ?_, bivectorDim_split 1 10, ?_, ?_⟩ <;> decide

/-- **PART 3 HEADLINE — Compact Euclidean `𝔰𝔬(p + q)` Block-Splitting (`Gravity ⊕ Gauge ⊕ Mixed`)
and Arithmetic Spinor-Dimension Identities:**
bundles orthogonal skew-matrix decomposition, skew-preservation of `projGravity`/`projGauge`/`projMixed`,
Lie closure (`lieBracket_skew`) & Jacobi identity (`lieBracket_jacobi`), Coleman–Mandula-compatible
block commutation `[Gravity, Gauge] = 0`, subalgebra closure, bifundamental action on mixed sector,
Cartan symmetric-space grading, general dimension identity matching the upper-triangular index-set
cardinality `(upperPairs (p + q)).card`, and `(4, 10)` / `(1, 10)` dimension + arithmetic
spinor-dimension identities.
HONEST SCOPE: `SkewMat n` is a standalone matrix realization of compact Euclidean `𝔰𝔬(n)` (NOT
Lorentzian `𝔰𝔬(1,3)`/`𝔰𝔬(1,13)` and NOT formally mapped into `CliffordAlgebra (Q_neg n)` degree-2
bivectors here); `64 = 2*16 + 2*16` and `32 = 16 + 16` are arithmetic spinor-dimension identities
only (no spinor module construction or branching rule is formalized here). -/
theorem bivector_unification_splitting (p q : ℕ)
    (A B C D : Matrix (Fin (p + q)) (Fin (p + q)) ℝ) :
    A = projGravity p q A + projGauge p q A + projMixed p q A ∧
    (Aᵀ = -A →
      (projGravity p q A)ᵀ = -projGravity p q A ∧
      (projGauge p q A)ᵀ = -projGauge p q A ∧
      (projMixed p q A)ᵀ = -projMixed p q A) ∧
    (Aᵀ = -A → Bᵀ = -B → (lieBracket A B)ᵀ = -lieBracket A B) ∧
    lieBracket (lieBracket A B) C + lieBracket (lieBracket B C) A + lieBracket (lieBracket C A) B = 0 ∧
    lieBracket (projGravity p q A) (projGauge p q B) = 0 ∧
    projGravity p q (lieBracket (projGravity p q A) (projGravity p q B))
      = lieBracket (projGravity p q A) (projGravity p q B) ∧
    projGauge p q (lieBracket (projGauge p q A) (projGauge p q B))
      = lieBracket (projGauge p q A) (projGauge p q B) ∧
    projMixed p q (lieBracket (projGravity p q A) (projMixed p q C))
      = lieBracket (projGravity p q A) (projMixed p q C) ∧
    projMixed p q (lieBracket (projGauge p q B) (projMixed p q C))
      = lieBracket (projGauge p q B) (projMixed p q C) ∧
    projMixed p q (lieBracket (projMixed p q C) (projMixed p q D)) = 0 ∧
    bivectorDim p + bivectorDim q + p * q = bivectorDim (p + q) ∧
    (upperPairs (p + q)).card = bivectorDim (p + q) ∧
    (bivectorDim 4 = 6 ∧ bivectorDim 10 = 45 ∧ 4 * 10 = 40 ∧ bivectorDim 14 = 91 ∧
      2 ^ (14 / 2 - 1) = 64 ∧ (64 : ℕ) = 2 * 16 + 2 * 16) ∧
    (bivectorDim 1 = 0 ∧ bivectorDim 10 = 45 ∧ 1 * 10 = 10 ∧ bivectorDim 11 = 55 ∧
      2 ^ (11 / 2) = 32 ∧ (32 : ℕ) = 16 + 16) :=
  ⟨bivector_decomp p q A,
   fun hA => ⟨projGravity_skew p q hA, projGauge_skew p q hA, projMixed_skew p q hA⟩,
   fun hA hB => lieBracket_skew hA hB,
   lieBracket_jacobi A B C,
   lieBracket_gravity_gauge_zero p q A B,
   lieBracket_gravity_closed p q A B,
   lieBracket_gauge_closed p q A B,
   lieBracket_gravity_mixed p q A C,
   lieBracket_gauge_mixed p q B C,
   lieBracket_mixed_mixed_no_mixed p q C D,
   bivectorDim_split p q,
   card_upperPairs_eq_bivectorDim (p + q),
   ⟨spin14_splitting.1, spin14_splitting.2.1, spin14_splitting.2.2.1, spin14_splitting.2.2.2.1,
    spin14_splitting.2.2.2.2.2.1, spin14_splitting.2.2.2.2.2.2⟩,
   ⟨spin11_bulk_splitting.1, spin11_bulk_splitting.2.1, spin11_bulk_splitting.2.2.1,
    spin11_bulk_splitting.2.2.2.1, spin11_bulk_splitting.2.2.2.2.2.1,
    spin11_bulk_splitting.2.2.2.2.2.2⟩⟩

end BivectorUnification

/-! ##########################################################################################
    PART 4 — GENERALIZED GROUP CLEARING LAW (`CliffordCLR` ON `BesselFamily.In`)

    HONEST SCOPE:
    * Aligned (`Δφ = 0`) single-bond slice: parameter `c` below is the coupling cost `λ = 1/r`
      (distinct from the bond alignment `cos Δφ` in `CLR.clrDrift`).
    * Carried context: the `SU(2)` Haar-measure / Weyl-integral origin of `R_SU2(K) = I₂(2K)/I₁(2K)`
      under `exp(K Re Tr U) = exp(2K cos ψ)` is carried context; here `R_SU2` is defined directly
      in its Bessel ratio form on `BesselFamily.In`.
    * Imported parameters: `(r_4D, r_5D) = (5, 7)` are imported lattice coordination values; the
      universal threshold `r_c = 4` (`∃! K > 0 ↔ 4 < r`) is proved unconditionally for all `r > 0`.
    ########################################################################################## -/

section CliffordCLR

/-- The `U(1)` bond-expectation order parameter `R_{U(1)}(K) = I₁(K) / I₀(K)`. -/
noncomputable def R_U1 (K : ℝ) : ℝ := In 1 K / In 0 K

/-- The trace-normalized `SU(2) ≅ S³` bond-expectation order parameter
`R_{SU(2)}(K) = I₂(2K) / I₁(2K)` (Bessel-ratio definition; Haar-measure / Weyl-integral origin
under `exp(K Re Tr U) = exp(2K cos ψ)` is carried context). -/
noncomputable def R_SU2 (K : ℝ) : ℝ := In 2 (2 * K) / In 1 (2 * K)

/-- Generalized `U(1)` Coherence Learning Rule drift on the aligned (`Δφ = 0`) single-bond slice:
`η · (R_{U(1)}(K) - 2 c K)`, where `c` is the coupling cost `λ = 1/r` (distinct from bond alignment). -/
noncomputable def cliffordCLR_U1 (η c K : ℝ) : ℝ := η * (R_U1 K - 2 * c * K)

/-- Generalized `SU(2)` Coherence Learning Rule drift on the aligned (`Δφ = 0`) single-bond slice:
`η · (R_{SU(2)}(K) - 2 c K)`, where `c` is the coupling cost `λ = 1/r` (distinct from bond alignment). -/
noncomputable def cliffordCLR_SU2 (η c K : ℝ) : ℝ := η * (R_SU2 K - 2 * c * K)

/-- Exact identification `R_U1 K = Foundation.Bessel.R0 K`. -/
theorem R_U1_eq_R0 (K : ℝ) : R_U1 K = R0 K := by
  unfold R_U1 R0
  rw [In_one, In_zero]

/-- **Exact `Spine.clr` Specialization:** `cliffordCLR_U1 η c K` IS `Spine.clr η c 0 K`. -/
theorem cliffordCLR_U1_eq_spine_clr (η c K : ℝ) :
    cliffordCLR_U1 η c K = Spine.clr η c 0 K := by
  unfold cliffordCLR_U1 Spine.clr
  rw [R_U1_eq_R0, Real.cos_zero, mul_one]

/-- **Exact Bessel Recurrence Reduction for `SU(2)`:**
for all `K > 0`, `R_SU2 K = 1 / R0 (2 * K) - 1 / K` (via `Bessel.In_recurrence 0 (2 * K)`). -/
theorem R_SU2_eq_inv_R0_sub_inv {K : ℝ} (hK : 0 < K) :
    R_SU2 K = 1 / R0 (2 * K) - 1 / K := by
  have h2K : 0 < 2 * K := by positivity
  have hI0 : I0 (2 * K) ≠ 0 := (I0_pos (2 * K)).ne'
  have hI1 : I1 (2 * K) ≠ 0 := (I1_pos (2 * K) h2K).ne'
  have hrec := In_recurrence 0 (2 * K)
  simp only [Nat.cast_zero, zero_add, one_mul] at hrec
  rw [In_zero, In_one] at hrec
  have hIn2 : In 2 (2 * K) = I0 (2 * K) - I1 (2 * K) / K := by
    have hK0 : K ≠ 0 := hK.ne'
    have hsimp : (2 * K) / 2 = K := by ring
    rw [hsimp] at hrec
    field_simp [hK0] at hrec ⊢
    linarith
  unfold R_SU2 R0
  rw [In_one, hIn2]
  field_simp [hI0, hI1, hK.ne']

/-- The `SU(2)` character free-energy potential `V_{SU(2)}(K) = η [ -½ log(I₁(2K)/K) + K² / r ]`
whose negative gradient IS `cliffordCLR_SU2 η (1 / r) K`. -/
noncomputable def su2CharacterPotential (η r K : ℝ) : ℝ :=
  η * (-(1 / 2 : ℝ) * Real.log (In 1 (2 * K) / K) + K ^ 2 / r)

/-- **Exact `SU(2)` Gradient-Flow Law:** for `K > 0`, `cliffordCLR_SU2 η (1 / r) K` is the exact
negative gradient of the `SU(2)` character potential `su2CharacterPotential η r`. -/
theorem cliffordCLR_SU2_is_gradient (η r : ℝ) {K : ℝ} (hK : 0 < K) :
    HasDerivAt (su2CharacterPotential η r) (-(cliffordCLR_SU2 η (1 / r) K)) K := by
  have h2K : 0 < 2 * K := by positivity
  have hI1pos : 0 < I1 (2 * K) := I1_pos (2 * K) h2K
  have hI0pos : 0 < I0 (2 * K) := I0_pos (2 * K)
  have hI1_2k : HasDerivAt (fun k => In 1 (2 * k)) (2 * (I0 (2 * K) - I1 (2 * K) / (2 * K))) K := by
    have hfn : (fun k => In 1 (2 * k)) = fun k => I1 (2 * k) := by
      funext k; exact In_one (2 * k)
    rw [hfn]
    have hc := (hasDerivAt_I1 (2 * K) h2K.ne').comp K ((hasDerivAt_id K).const_mul 2)
    convert hc using 1
    ring
  have hq : HasDerivAt (fun k => In 1 (2 * k) / k)
      (((2 * (I0 (2 * K) - I1 (2 * K) / (2 * K))) * K - In 1 (2 * K) * 1) / K ^ 2) K :=
    hI1_2k.div (hasDerivAt_id K) hK.ne'
  have hpos : In 1 (2 * K) / K ≠ 0 := by
    rw [In_one]
    exact (div_pos hI1pos hK).ne'
  have hlog : HasDerivAt (fun k => Real.log (In 1 (2 * k) / k))
      ((((2 * (I0 (2 * K) - I1 (2 * K) / (2 * K))) * K - In 1 (2 * K) * 1) / K ^ 2)
        / (In 1 (2 * K) / K)) K :=
    hq.log hpos
  have hlog' : HasDerivAt (fun k => -(1 / 2 : ℝ) * Real.log (In 1 (2 * k) / k)) (-R_SU2 K) K := by
    have h1 := hlog.const_mul (-(1 / 2 : ℝ))
    convert h1 using 1
    rw [R_SU2_eq_inv_R0_sub_inv hK, In_one]
    unfold R0
    field_simp [hK.ne', hI1pos.ne', hI0pos.ne']
    ring
  have hquad : HasDerivAt (fun k : ℝ => k ^ 2 / r) (2 * K / r) K := by
    have hp : HasDerivAt (fun k : ℝ => k ^ 2) (2 * K) K := by simpa using hasDerivAt_pow 2 K
    exact hp.div_const r
  have htot := (hlog'.add hquad).const_mul η
  convert htot using 1
  unfold cliffordCLR_SU2
  ring

/-! ### Exact Bounds on `R_SU2`, Poisson Integrals for `I₁` & `I₃`, and Order-2 Turán Inequality -/

/-- `0 < R_SU2 K` for all `K > 0` (immediate from `R_SU2 = 1 / R0 (2K) - 1 / K` and
`SettledLattice.R0_lt_half`). -/
theorem R_SU2_pos {K : ℝ} (hK : 0 < K) : 0 < R_SU2 K := by
  rw [R_SU2_eq_inv_R0_sub_inv hK]
  have h2K : 0 < 2 * K := by positivity
  have hR0pos : 0 < R0 (2 * K) := div_pos (I1_pos (2 * K) h2K) (I0_pos (2 * K))
  have hlt : R0 (2 * K) < K := by
    have h := SettledLattice.R0_lt_half h2K
    linarith
  have hinv : 1 / K < 1 / R0 (2 * K) := one_div_lt_one_div_of_lt hR0pos hlt
  linarith

/-- `R_SU2 K < R0 (2 * K)` for all `K > 0` (two-line corollary of `Bessel.turan`). -/
theorem R_SU2_lt_R0_two_mul {K : ℝ} (hK : 0 < K) : R_SU2 K < R0 (2 * K) := by
  have h2K : 0 < 2 * K := by positivity
  have hI0 : 0 < I0 (2 * K) := I0_pos (2 * K)
  have hI1 : 0 < I1 (2 * K) := I1_pos (2 * K) h2K
  have ht := turan (2 * K) h2K
  unfold R_SU2 R0
  rw [In_one, div_lt_div_iff₀ hI1 hI0]
  linarith [sq (I1 (2 * K))]

/-- `R_SU2 K < 1` for all `K > 0`. -/
theorem R_SU2_lt_one {K : ℝ} (hK : 0 < K) : R_SU2 K < 1 :=
  lt_trans (R_SU2_lt_R0_two_mul hK) (R0_lt_one (2 * K))

/-- Poisson integral for `I₁`: `I₁(x) = (x / π) ∫₀^π e^{x cos θ} sin²θ dθ` for all `x : ℝ`. -/
theorem In_one_poisson (x : ℝ) :
    In 1 x = (x / π) * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 := by
  have hIntA : IntervalIntegrable
      (fun θ => Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin θ) volume 0 π :=
    (by fun_prop : Continuous fun θ =>
      Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin θ).intervalIntegrable _ _
  have hIntB : IntervalIntegrable
      (fun θ => Real.exp (x * Real.cos θ) * Real.cos θ) volume 0 π :=
    (by fun_prop : Continuous fun θ =>
      Real.exp (x * Real.cos θ) * Real.cos θ).intervalIntegrable _ _
  have hderiv : ∀ θ ∈ Set.uIcc (0 : ℝ) π,
      HasDerivAt (fun y => Real.exp (x * Real.cos y) * Real.sin y)
        (Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin θ
          + Real.exp (x * Real.cos θ) * Real.cos θ) θ := by
    intro θ _
    exact (((Real.hasDerivAt_cos θ).const_mul x).exp).mul (Real.hasDerivAt_sin θ)
  have hftc : (∫ θ in (0 : ℝ)..π,
      (Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin θ
        + Real.exp (x * Real.cos θ) * Real.cos θ)) = 0 := by
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv (hIntA.add hIntB)]
    simp
  rw [intervalIntegral.integral_add hIntA hIntB] at hftc
  have hA : (∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin θ)
      = -x * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 := by
    rw [← intervalIntegral.integral_const_mul]
    exact intervalIntegral.integral_congr fun θ _ => by ring
  rw [hA] at hftc
  rw [In_one]
  unfold I1
  have hEq : ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.cos θ
      = x * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 := by linarith
  rw [hEq]
  ring

/-- Poisson integral for `I₃`: `I₃(x) = (x³ / (15 π)) ∫₀^π e^{x cos θ} sin⁶θ dθ` for all `x : ℝ`.
Proven by three elementary FTC-2 steps whose boundary functions vanish identically at `0` and `π`. -/
theorem In_three_poisson (x : ℝ) :
    In 3 x = (x ^ 3 / (15 * π)) * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 6 := by
  -- Step 1: g₁(θ) = e^{x cos θ} sin⁵θ  ⇒  x ∫ e^{x cos θ} sin⁶θ = 5 ∫ e^{x cos θ} sin⁴θ cos θ.
  have h1 : x * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 6
      = 5 * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 4 * Real.cos θ := by
    have hIA : IntervalIntegrable
        (fun θ => Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin θ ^ 5) volume 0 π :=
      (by fun_prop : Continuous fun θ =>
        Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin θ ^ 5).intervalIntegrable _ _
    have hIB : IntervalIntegrable
        (fun θ => Real.exp (x * Real.cos θ) * (5 * Real.sin θ ^ 4 * Real.cos θ)) volume 0 π :=
      (by fun_prop : Continuous fun θ =>
        Real.exp (x * Real.cos θ) * (5 * Real.sin θ ^ 4 * Real.cos θ)).intervalIntegrable _ _
    have hd : ∀ θ ∈ Set.uIcc (0 : ℝ) π,
        HasDerivAt (fun y => Real.exp (x * Real.cos y) * Real.sin y ^ 5)
          (Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin θ ^ 5
            + Real.exp (x * Real.cos θ) * (5 * Real.sin θ ^ 4 * Real.cos θ)) θ := by
      intro θ _
      have hs5 : HasDerivAt (fun y => Real.sin y ^ 5) (5 * Real.sin θ ^ 4 * Real.cos θ) θ := by
        simpa using (Real.hasDerivAt_sin θ).fun_pow 5
      exact (((Real.hasDerivAt_cos θ).const_mul x).exp).mul hs5
    have hftc := intervalIntegral.integral_eq_sub_of_hasDerivAt hd (hIA.add hIB)
    simp only [Real.sin_pi, Real.sin_zero, zero_pow (by norm_num : (5 : ℕ) ≠ 0), mul_zero, sub_zero] at hftc
    rw [intervalIntegral.integral_add hIA hIB] at hftc
    have hA : (∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin θ ^ 5)
        = -x * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 6 := by
      rw [← intervalIntegral.integral_const_mul]
      exact intervalIntegral.integral_congr fun θ _ => by ring
    have hB : (∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (5 * Real.sin θ ^ 4 * Real.cos θ))
        = 5 * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 4 * Real.cos θ := by
      rw [← intervalIntegral.integral_const_mul]
      exact intervalIntegral.integral_congr fun θ _ => by ring
    rw [hA, hB] at hftc
    linarith
  -- Step 2: g₂(θ) = e^{x cos θ} sin³θ cos θ  ⇒  x ∫ e^{x cos θ} sin⁴θ cos θ = ∫ e^{x cos θ} sin θ sin(3θ).
  have h2 : x * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 4 * Real.cos θ
      = ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ * Real.sin (3 * θ) := by
    have hIA : IntervalIntegrable
        (fun θ => Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * (Real.sin θ ^ 3 * Real.cos θ))
        volume 0 π :=
      (by fun_prop : Continuous fun θ =>
        Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * (Real.sin θ ^ 3 * Real.cos θ)).intervalIntegrable _ _
    have hIB : IntervalIntegrable
        (fun θ => Real.exp (x * Real.cos θ) *
          (3 * Real.sin θ ^ 2 * Real.cos θ * Real.cos θ + Real.sin θ ^ 3 * (-Real.sin θ)))
        volume 0 π :=
      (by fun_prop : Continuous fun θ =>
        Real.exp (x * Real.cos θ) *
          (3 * Real.sin θ ^ 2 * Real.cos θ * Real.cos θ + Real.sin θ ^ 3 * (-Real.sin θ))).intervalIntegrable _ _
    have hd : ∀ θ ∈ Set.uIcc (0 : ℝ) π,
        HasDerivAt (fun y => Real.exp (x * Real.cos y) * (Real.sin y ^ 3 * Real.cos y))
          (Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * (Real.sin θ ^ 3 * Real.cos θ)
            + Real.exp (x * Real.cos θ) *
              (3 * Real.sin θ ^ 2 * Real.cos θ * Real.cos θ + Real.sin θ ^ 3 * (-Real.sin θ))) θ := by
      intro θ _
      have hs3 : HasDerivAt (fun y => Real.sin y ^ 3) (3 * Real.sin θ ^ 2 * Real.cos θ) θ := by
        simpa using (Real.hasDerivAt_sin θ).fun_pow 3
      have hsc := hs3.mul (Real.hasDerivAt_cos θ)
      exact (((Real.hasDerivAt_cos θ).const_mul x).exp).mul hsc
    have hftc := intervalIntegral.integral_eq_sub_of_hasDerivAt hd (hIA.add hIB)
    simp only [Real.sin_pi, Real.sin_zero, zero_pow (by norm_num : (3 : ℕ) ≠ 0),
      zero_mul, mul_zero, sub_zero] at hftc
    rw [intervalIntegral.integral_add hIA hIB] at hftc
    have hA : (∫ θ in (0 : ℝ)..π,
          Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * (Real.sin θ ^ 3 * Real.cos θ))
        = -x * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 4 * Real.cos θ := by
      rw [← intervalIntegral.integral_const_mul]
      exact intervalIntegral.integral_congr fun θ _ => by ring
    have hB : (∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) *
          (3 * Real.sin θ ^ 2 * Real.cos θ * Real.cos θ + Real.sin θ ^ 3 * (-Real.sin θ)))
        = ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ * Real.sin (3 * θ) := by
      refine intervalIntegral.integral_congr fun θ _ => ?_
      rw [Real.sin_three_mul]
      have hcs := Real.sin_sq_add_cos_sq θ
      linear_combination (3 * Real.exp (x * Real.cos θ) * Real.sin θ ^ 2) * hcs
    rw [hA, hB] at hftc
    linarith
  -- Step 3: g₃(θ) = e^{x cos θ} sin(3θ)  ⇒  3 ∫ e^{x cos θ} cos(3θ) = x ∫ e^{x cos θ} sin θ sin(3θ).
  have h3 : 3 * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.cos (3 * θ)
      = x * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ * Real.sin (3 * θ) := by
    have hIA : IntervalIntegrable
        (fun θ => Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin (3 * θ)) volume 0 π :=
      (by fun_prop : Continuous fun θ =>
        Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin (3 * θ)).intervalIntegrable _ _
    have hIB : IntervalIntegrable
        (fun θ => Real.exp (x * Real.cos θ) * (Real.cos (3 * θ) * 3)) volume 0 π :=
      (by fun_prop : Continuous fun θ =>
        Real.exp (x * Real.cos θ) * (Real.cos (3 * θ) * 3)).intervalIntegrable _ _
    have hd : ∀ θ ∈ Set.uIcc (0 : ℝ) π,
        HasDerivAt (fun y => Real.exp (x * Real.cos y) * Real.sin (3 * y))
          (Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin (3 * θ)
            + Real.exp (x * Real.cos θ) * (Real.cos (3 * θ) * 3)) θ := by
      intro θ _
      have hs : HasDerivAt (fun y => Real.sin (3 * y)) (Real.cos (3 * θ) * 3) θ := by
        simpa only [mul_one, id_eq] using (((hasDerivAt_id θ).const_mul (3 : ℝ)).sin)
      exact (((Real.hasDerivAt_cos θ).const_mul x).exp).mul hs
    have hftc := intervalIntegral.integral_eq_sub_of_hasDerivAt hd (hIA.add hIB)
    have hsin3π : Real.sin (3 * π) = 0 := by
      simpa using Real.sin_nat_mul_pi 3
    simp only [hsin3π, mul_zero, Real.sin_zero, sub_zero] at hftc
    rw [intervalIntegral.integral_add hIA hIB] at hftc
    have hA : (∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin (3 * θ))
        = -x * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ * Real.sin (3 * θ) := by
      rw [← intervalIntegral.integral_const_mul]
      exact intervalIntegral.integral_congr fun θ _ => by ring
    have hB : (∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (Real.cos (3 * θ) * 3))
        = 3 * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.cos (3 * θ) := by
      rw [← intervalIntegral.integral_const_mul]
      exact intervalIntegral.integral_congr fun θ _ => by ring
    rw [hA, hB] at hftc
    linarith
  -- Combine Steps 1–3.
  unfold In
  push_cast
  have hcomb : 15 * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.cos (3 * θ)
      = x ^ 3 * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 6 := by
    calc 15 * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.cos (3 * θ)
        = 5 * (3 * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.cos (3 * θ)) := by ring
      _ = 5 * (x * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ * Real.sin (3 * θ)) := by
          rw [h3]
      _ = x * (5 * (x * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 4 * Real.cos θ)) := by
          rw [← h2]; ring
      _ = x ^ 2 * (5 * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 4 * Real.cos θ) := by
          ring
      _ = x ^ 2 * (x * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 6) := by
          rw [← h1]
      _ = x ^ 3 * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 6 := by ring
  have hπ : (π : ℝ) ≠ 0 := Real.pi_ne_zero
  field_simp [hπ]
  linarith

/-- `I₃(x) > 0` for every `x > 0` (immediate from `In_three_poisson`). -/
theorem In_three_pos {x : ℝ} (hx : 0 < x) : 0 < In 3 x := by
  rw [In_three_poisson]
  apply mul_pos (by positivity)
  refine intervalIntegral.intervalIntegral_pos_of_pos_on
    ((by fun_prop : Continuous fun θ => Real.exp (x * Real.cos θ) * Real.sin θ ^ 6).intervalIntegrable _ _)
    (fun θ hθ => ?_) Real.pi_pos
  exact mul_pos (Real.exp_pos _) (pow_pos (Real.sin_pos_of_pos_of_lt_pi hθ.1 hθ.2) 6)

/-- `I₃(0) = 0`. -/
theorem In_three_zero : In 3 0 = 0 := by
  rw [In_three_poisson]; simp

/-- Elementary uniform upper bound `I₃(x) ≤ (x² / 15) I₁(x)` for all `x > 0` (from `sin⁶θ ≤ sin²θ`). -/
theorem In_three_le_sq_div_fifteen_mul_In_one {x : ℝ} (hx : 0 < x) :
    In 3 x ≤ (x ^ 2 / 15) * In 1 x := by
  rw [In_three_poisson, In_one_poisson]
  have hle : (∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 6)
      ≤ ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 := by
    refine intervalIntegral.integral_mono_on Real.pi_pos.le
      ((by fun_prop : Continuous fun θ => Real.exp (x * Real.cos θ) * Real.sin θ ^ 6).intervalIntegrable _ _)
      ((by fun_prop : Continuous fun θ => Real.exp (x * Real.cos θ) * Real.sin θ ^ 2).intervalIntegrable _ _)
      fun θ _ => ?_
    apply mul_le_mul_of_nonneg_left _ (Real.exp_pos _).le
    have hs : Real.sin θ ^ 2 ≤ 1 := by nlinarith [Real.sin_sq_add_cos_sq θ, sq_nonneg (Real.cos θ)]
    have hs4 : Real.sin θ ^ 4 ≤ 1 := by nlinarith [sq_nonneg (Real.sin θ)]
    nlinarith [sq_nonneg (Real.sin θ)]
  have hpref : (x ^ 2 / 15) * (x / π) = x ^ 3 / (15 * π) := by ring
  rw [← mul_assoc, hpref]
  exact mul_le_mul_of_nonneg_left hle (by positivity)

/-- Exact identity `R_SU2 K = (K / 2) * (1 - I₃(2K) / I₁(2K))` from `In_recurrence 1 (2 * K)`. -/
theorem R_SU2_eq_half_mul_one_sub_ratio {K : ℝ} (hK : 0 < K) :
    R_SU2 K = (K / 2) * (1 - In 3 (2 * K) / In 1 (2 * K)) := by
  have h2K : 0 < 2 * K := by positivity
  have hI1 : In 1 (2 * K) ≠ 0 := by rw [In_one]; exact (I1_pos (2 * K) h2K).ne'
  have hrec := In_recurrence 1 (2 * K)
  norm_num at hrec
  unfold R_SU2
  field_simp [hI1]
  linarith

/-- **Sharp upper bound `R_SU2 K < K / 2` for every `K > 0`** (universal `r_c = 4` death line). -/
theorem R_SU2_lt_half {K : ℝ} (hK : 0 < K) : R_SU2 K < K / 2 := by
  rw [R_SU2_eq_half_mul_one_sub_ratio hK]
  have h2K : 0 < 2 * K := by positivity
  have hI1 : 0 < In 1 (2 * K) := by rw [In_one]; exact I1_pos (2 * K) h2K
  have hrat : 0 < In 3 (2 * K) / In 1 (2 * K) := div_pos (In_three_pos h2K) hI1
  nlinarith

/-- **Explicit lower bound `(K / 2) * (1 - 4 K² / 15) ≤ R_SU2 K` for every `K > 0`**
(gives immediate non-asymptotic positivity of the `SU(2)` CLR drift for EVERY `r > 4`). -/
theorem R_SU2_ge_lower_bound {K : ℝ} (hK : 0 < K) :
    (K / 2) * (1 - 4 * K ^ 2 / 15) ≤ R_SU2 K := by
  rw [R_SU2_eq_half_mul_one_sub_ratio hK]
  have h2K : 0 < 2 * K := by positivity
  have hI1 : 0 < In 1 (2 * K) := by rw [In_one]; exact I1_pos (2 * K) h2K
  have hle := In_three_le_sq_div_fifteen_mul_In_one h2K
  have hrat : In 3 (2 * K) / In 1 (2 * K) ≤ 4 * K ^ 2 / 15 := by
    rw [div_le_iff₀ hI1]
    linarith
  nlinarith

/-- Derivative of `I₃(x)`: `I₃'(x) = (I₂(x) + I₄(x)) / 2 = I₂(x) - 3 I₃(x) / x` for `x ≠ 0`. -/
private theorem hasDerivAt_In3_rec {x : ℝ} (hx : x ≠ 0) :
    HasDerivAt (In 3) (In 2 x - 3 * In 3 x / x) x := by
  have h := hasDerivAt_In 3 x
  have hce2 : Continuous fun θ => Real.exp (x * Real.cos θ) * Real.cos (2 * θ) := by fun_prop
  have hce4 : Continuous fun θ => Real.exp (x * Real.cos θ) * Real.cos (4 * θ) := by fun_prop
  have hpt : ∀ θ : ℝ, Real.exp (x * Real.cos θ) * Real.cos θ * Real.cos ((3 : ℕ) * θ)
      = (1 / 2) * (Real.exp (x * Real.cos θ) * Real.cos (2 * θ))
        + (1 / 2) * (Real.exp (x * Real.cos θ) * Real.cos (4 * θ)) := by
    intro θ
    push_cast
    have hca := Real.cos_add (3 * θ) θ
    have hcs := Real.cos_sub (3 * θ) θ
    rw [show (3 : ℝ) * θ + θ = 4 * θ by ring] at hca
    rw [show (3 : ℝ) * θ - θ = 2 * θ by ring] at hcs
    have hc : Real.cos θ * Real.cos (3 * θ) = (Real.cos (2 * θ) + Real.cos (4 * θ)) / 2 := by
      linear_combination (-(hca + hcs)) / 2
    rw [mul_assoc, hc]; ring
  have hI : (1 / π) * ∫ θ in (0 : ℝ)..π,
      Real.exp (x * Real.cos θ) * Real.cos θ * Real.cos ((3 : ℕ) * θ)
      = (In 2 x + In 4 x) / 2 := by
    rw [intervalIntegral.integral_congr (fun θ _ => hpt θ),
      intervalIntegral.integral_add ((hce2.const_mul _).intervalIntegrable _ _)
        ((hce4.const_mul _).intervalIntegrable _ _),
      intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul]
    unfold In
    push_cast
    ring
  rw [hI] at h
  have hrec := In_recurrence 2 x
  norm_num at hrec
  have hval : (In 2 x + In 4 x) / 2 = In 2 x - 3 * In 3 x / x := by
    field_simp [hx]
    linarith
  rwa [hval] at h

/-- Derivative of `I₁(x)` in upper-order form: `I₁'(x) = I₂(x) + I₁(x) / x` for `x ≠ 0`. -/
private theorem hasDerivAt_In1_rec {x : ℝ} (hx : x ≠ 0) :
    HasDerivAt (In 1) (In 2 x + In 1 x / x) x := by
  have hfn : In 1 = I1 := funext In_one
  rw [hfn]
  have h := hasDerivAt_I1 x hx
  have hrec := In_recurrence 0 x
  simp only [Nat.cast_zero, zero_add, one_mul] at hrec
  rw [In_zero, In_one] at hrec
  have hval : I0 x - I1 x / x = In 2 x + I1 x / x := by
    field_simp [hx] at hrec ⊢
    linarith
  rwa [hval] at h

/-- **Order-2 Modified-Bessel Turán Inequality:** `I₁(x) · I₃(x) < I₂(x)²` for all `x > 0`.
Proof: `D₂(x) := I₂(x)² - I₁(x) I₃(x)` is continuous on `[0, ∞)`, `D₂(0) = 0`, and on `(0, ∞)`
all `I₁ I₂` and `I₂ I₃` cross terms cancel identically leaving `D₂'(x) = (2 / x) I₁(x) I₃(x) > 0`. -/
theorem turan_order2 {x : ℝ} (hx : 0 < x) : In 1 x * In 3 x < In 2 x ^ 2 := by
  let D2 : ℝ → ℝ := fun t => In 2 t ^ 2 - In 1 t * In 3 t
  have hcont : Continuous D2 := ((continuous_In 2).pow 2).sub ((continuous_In 1).mul (continuous_In 3))
  have hderiv : ∀ t : ℝ, 0 < t → HasDerivAt D2 ((2 / t) * In 1 t * In 3 t) t := by
    intro t ht
    have hsq : HasDerivAt (fun y => In 2 y ^ 2) (2 * In 2 t * ((In 1 t + In 3 t) / 2)) t := by
      have h2 := hasDerivAt_In2 t
      rw [← In_one] at h2
      have := h2.pow 2
      convert this using 1
      ring
    have hprod : HasDerivAt (fun y => In 1 y * In 3 y)
        ((In 2 t + In 1 t / t) * In 3 t + In 1 t * (In 2 t - 3 * In 3 t / t)) t :=
      (hasDerivAt_In1_rec ht.ne').mul (hasDerivAt_In3_rec ht.ne')
    have hD := hsq.sub hprod
    convert hD using 1
    field_simp [ht.ne']
    ring
  have hmono : StrictMonoOn D2 (Set.Ici 0) := by
    refine strictMonoOn_of_deriv_pos (convex_Ici 0) hcont.continuousOn fun t ht => ?_
    rw [interior_Ici] at ht
    have ht' : 0 < t := ht
    rw [(hderiv t ht').deriv]
    have hI1 : 0 < In 1 t := by rw [In_one]; exact I1_pos t ht'
    exact mul_pos (mul_pos (by positivity) hI1) (In_three_pos ht')
  have hD0 : D2 0 = 0 := by
    show In 2 0 ^ 2 - In 1 0 * In 3 0 = 0
    rw [In2_zero, In_one, I1_zero, In_three_zero]
    ring
  have hlt : D2 0 < D2 x := hmono Set.self_mem_Ici (Set.mem_Ici.mpr hx.le) hx
  rw [hD0] at hlt
  change 0 < In 2 x ^ 2 - In 1 x * In 3 x at hlt
  linarith

/-- **`R_SU2 K / K` is strictly decreasing on `(0, ∞)`** (ensuring uniqueness of any positive
`SU(2)` CLR equilibrium, mirroring `SettledLattice.ratio_strictMonoOn` for `U(1)`). -/
theorem R_SU2_div_id_strictAntiOn :
    StrictAntiOn (fun K => R_SU2 K / K) (Set.Ioi (0 : ℝ)) := by
  have hcont : ContinuousOn (fun K => R_SU2 K / K) (Set.Ioi (0 : ℝ)) := by
    intro K hK
    have hK' : 0 < K := hK
    have hI1ne : In 1 (2 * K) ≠ 0 := by rw [In_one]; exact (I1_pos (2 * K) (by positivity)).ne'
    have hR : ContinuousAt R_SU2 K :=
      ((continuous_In 2).comp (continuous_const.mul continuous_id)).continuousAt.div
        ((continuous_In 1).comp (continuous_const.mul continuous_id)).continuousAt hI1ne
    exact (hR.div continuousAt_id hK'.ne').continuousWithinAt
  refine strictAntiOn_of_deriv_neg (convex_Ioi 0) hcont fun K hK => ?_
  rw [interior_Ioi] at hK
  have hK' : 0 < K := hK
  have h2K : 0 < 2 * K := by positivity
  have hI1pos : 0 < In 1 (2 * K) := by rw [In_one]; exact I1_pos (2 * K) h2K
  have hnum : HasDerivAt (fun t => In 2 (2 * t)) (In 1 (2 * K) + In 3 (2 * K)) K := by
    have h2 := (hasDerivAt_In2 (2 * K)).comp K ((hasDerivAt_id K).const_mul 2)
    rw [← In_one] at h2
    convert h2 using 1
    ring
  have hden : HasDerivAt (fun t => t * In 1 (2 * t))
      (In 1 (2 * K) + K * (2 * (In 2 (2 * K) + In 1 (2 * K) / (2 * K)))) K := by
    have h1 := (hasDerivAt_In1_rec h2K.ne').comp K ((hasDerivAt_id K).const_mul 2)
    have h1' : HasDerivAt (fun t => In 1 (2 * t))
        (2 * (In 2 (2 * K) + In 1 (2 * K) / (2 * K))) K := by
      convert h1 using 1; ring
    have hp := (hasDerivAt_id K).mul h1'
    convert hp using 1
    simp
  have hfun : (fun t => R_SU2 t / t) = fun t => In 2 (2 * t) / (t * In 1 (2 * t)) := by
    funext t; unfold R_SU2; ring
  have hq : HasDerivAt (fun t => R_SU2 t / t)
      (((In 1 (2 * K) + In 3 (2 * K)) * (K * In 1 (2 * K))
        - In 2 (2 * K) * (In 1 (2 * K) + K * (2 * (In 2 (2 * K) + In 1 (2 * K) / (2 * K)))))
        / (K * In 1 (2 * K)) ^ 2) K := by
    rw [hfun]
    exact hnum.div hden (mul_pos hK' hI1pos).ne'
  rw [hq.deriv]
  have hrec := In_recurrence 1 (2 * K)
  norm_num at hrec
  have hnum_eq :
      (In 1 (2 * K) + In 3 (2 * K)) * (K * In 1 (2 * K))
        - In 2 (2 * K) * (In 1 (2 * K) + K * (2 * (In 2 (2 * K) + In 1 (2 * K) / (2 * K))))
      = 2 * K * (In 1 (2 * K) * In 3 (2 * K) - In 2 (2 * K) ^ 2) := by
    have hK0 : K ≠ 0 := hK'.ne'
    have h4 : 2 * In 2 (2 * K) = K * In 1 (2 * K) - K * In 3 (2 * K) := by linarith
    field_simp [hK0]
    linear_combination (-In 1 (2 * K)) * h4
  rw [hnum_eq]
  have ht2 := turan_order2 h2K
  exact div_neg_of_neg_of_pos (mul_neg_of_pos_of_neg (by positivity) (by linarith))
    (pow_pos (mul_pos hK' hI1pos) 2)

/-- **Universal `r_c = 4` Death Line for `SU(2)`:**
for `η > 0`, `0 < r ≤ 4`, and every `K > 0`, `cliffordCLR_SU2 η (1 / r) K < 0`
(no positive `SU(2)` equilibrium exists at or below `r_c = 4`). -/
theorem cliffordCLR_SU2_neg_of_le_four {η r K : ℝ}
    (hη : 0 < η) (hr : 0 < r) (hr4 : r ≤ 4) (hK : 0 < K) :
    cliffordCLR_SU2 η (1 / r) K < 0 := by
  unfold cliffordCLR_SU2
  have hlt := R_SU2_lt_half hK
  have hcost : K / 2 ≤ 2 * (1 / r) * K := by
    have h1 : (1 / 2 : ℝ) ≤ 2 * (1 / r) := by
      rw [one_div, mul_one_div, le_div_iff₀ hr]
      linarith
    nlinarith
  exact mul_neg_of_pos_of_neg hη (by linarith)

/-- **Exact Existence, Bracket, and Uniqueness of `SU(2)` CLR Equilibrium for EVERY `r > 4`:**
for `η > 0` and `4 < r`, there exists a UNIQUE `K_SU2 > 0` solving `cliffordCLR_SU2 η (1 / r) K_SU2 = 0`,
and it satisfies `1 - 4 / r < K_SU2 < r / 2`. -/
theorem cliffordCLR_SU2_existsUnique_bracket {η r : ℝ} (hη : 0 < η) (hr : 4 < r) :
    ∃! K, 0 < K ∧ cliffordCLR_SU2 η (1 / r) K = 0 ∧ (1 - 4 / r < K ∧ K < r / 2) := by
  have hrpos : 0 < r := by linarith
  set a : ℝ := 1 - 4 / r with ha_def
  set b : ℝ := r / 2 with hb_def
  have ha_pos : 0 < a := by
    rw [ha_def, sub_pos, div_lt_one hrpos]
    exact hr
  have ha_lt_one : a < 1 := by
    rw [ha_def]
    have : 0 < 4 / r := by positivity
    linarith
  have hab : a < b := by
    rw [hb_def]; linarith
  let f : ℝ → ℝ := fun K => R_SU2 K - 2 * (1 / r) * K
  have hf_a : 0 < f a := by
    change 0 < R_SU2 a - 2 * (1 / r) * a
    have hlb := R_SU2_ge_lower_bound ha_pos
    have hgap : 4 * a ^ 2 / 15 < a := by nlinarith
    have h4r : 1 - a = 4 / r := by rw [ha_def]; ring
    have h1 : (a / 2) * (1 - a) = 2 * (1 / r) * a := by
      rw [h4r]; ring
    nlinarith
  have hf_b : f b < 0 := by
    change R_SU2 b - 2 * (1 / r) * b < 0
    have hlt := R_SU2_lt_one (by linarith : 0 < b)
    have hb2 : 2 * (1 / r) * b = 1 := by
      rw [hb_def]; field_simp [hrpos.ne']
    linarith
  have hf_cont : ContinuousOn f (Set.Icc a b) := by
    intro K hK
    have hKpos : 0 < K := lt_of_lt_of_le ha_pos hK.1
    have hI1ne : In 1 (2 * K) ≠ 0 := by rw [In_one]; exact (I1_pos (2 * K) (by positivity)).ne'
    have hR : ContinuousAt R_SU2 K :=
      ((continuous_In 2).comp (continuous_const.mul continuous_id)).continuousAt.div
        ((continuous_In 1).comp (continuous_const.mul continuous_id)).continuousAt hI1ne
    exact (hR.sub (continuousAt_const.mul continuousAt_id)).continuousWithinAt
  have hmem : (0 : ℝ) ∈ Set.Icc (f b) (f a) := ⟨hf_b.le, hf_a.le⟩
  obtain ⟨K₀, hK₀Icc, hK₀f⟩ := intermediate_value_Icc' hab.le hf_cont hmem
  change R_SU2 K₀ - 2 * (1 / r) * K₀ = 0 at hK₀f
  have hK₀pos : 0 < K₀ := lt_of_lt_of_le ha_pos hK₀Icc.1
  have hK₀a : a < K₀ := by
    rcases eq_or_lt_of_le hK₀Icc.1 with rfl | hlt
    · linarith
    · exact hlt
  have hK₀b : K₀ < b := by
    rcases eq_or_lt_of_le hK₀Icc.2 with hEq | hlt
    · rw [hEq] at hK₀f; linarith
    · exact hlt
  refine ⟨K₀, ⟨hK₀pos, by unfold cliffordCLR_SU2; rw [hK₀f, mul_zero], hK₀a, hK₀b⟩, ?_⟩
  rintro K₁ ⟨hK₁pos, hK₁clr, _⟩
  have hK₁f : R_SU2 K₁ - 2 * (1 / r) * K₁ = 0 := by
    unfold cliffordCLR_SU2 at hK₁clr
    exact (mul_eq_zero.mp hK₁clr).resolve_left hη.ne'
  have hrat0 : R_SU2 K₀ / K₀ = 2 * (1 / r) := by
    have : R_SU2 K₀ = 2 * (1 / r) * K₀ := by linarith
    rw [this]; field_simp [hK₀pos.ne']
  have hrat1 : R_SU2 K₁ / K₁ = 2 * (1 / r) := by
    have : R_SU2 K₁ = 2 * (1 / r) * K₁ := by linarith
    rw [this]; field_simp [hK₁pos.ne']
  exact R_SU2_div_id_strictAntiOn.injOn hK₁pos hK₀pos (hrat1.trans hrat0.symm)

/-- **Universal Critical Threshold `r_c = 4` for `SU(2)`:**
`(∃! K, 0 < K ∧ cliffordCLR_SU2 η (1 / r) K = 0) ↔ 4 < r`. -/
theorem cliffordCLR_SU2_existsUnique_iff {η r : ℝ} (hη : 0 < η) (hr : 0 < r) :
    (∃! K, 0 < K ∧ cliffordCLR_SU2 η (1 / r) K = 0) ↔ 4 < r := by
  constructor
  · rintro ⟨K, ⟨hKpos, hKclr⟩, _⟩
    by_contra hle
    have hneg := cliffordCLR_SU2_neg_of_le_four hη hr (not_lt.mp hle) hKpos
    linarith
  · intro hr4
    obtain ⟨K₀, ⟨hK₀pos, hK₀clr, _⟩, _⟩ := cliffordCLR_SU2_existsUnique_bracket hη hr4
    refine ⟨K₀, ⟨hK₀pos, hK₀clr⟩, ?_⟩
    rintro K₁ ⟨hK₁pos, hK₁clr⟩
    have hK₀f : R_SU2 K₀ - 2 * (1 / r) * K₀ = 0 :=
      (mul_eq_zero.mp hK₀clr).resolve_left hη.ne'
    have hK₁f : R_SU2 K₁ - 2 * (1 / r) * K₁ = 0 :=
      (mul_eq_zero.mp hK₁clr).resolve_left hη.ne'
    have hrat0 : R_SU2 K₀ / K₀ = 2 * (1 / r) := by
      have : R_SU2 K₀ = 2 * (1 / r) * K₀ := by linarith
      rw [this]; field_simp [hK₀pos.ne']
    have hrat1 : R_SU2 K₁ / K₁ = 2 * (1 / r) := by
      have : R_SU2 K₁ = 2 * (1 / r) * K₁ := by linarith
      rw [this]; field_simp [hK₁pos.ne']
    exact R_SU2_div_id_strictAntiOn.injOn hK₁pos hK₀pos (hrat1.trans hrat0.symm)

/-- **Universal Critical Threshold `r_c = 4` for `U(1)`:**
`(∃! K, 0 < K ∧ cliffordCLR_U1 η (1 / r) K = 0) ↔ 4 < r` (riding `SettledLattice.clr_resting_existsUnique_iff`). -/
theorem cliffordCLR_U1_existsUnique_iff {η r : ℝ} (hη : 0 < η) (hr : 0 < r) :
    (∃! K, 0 < K ∧ cliffordCLR_U1 η (1 / r) K = 0) ↔ 4 < r := by
  have heq : ∀ K, cliffordCLR_U1 η (1 / r) K = clrDrift η r 1 K := by
    intro K
    unfold cliffordCLR_U1 clrDrift
    rw [R_U1_eq_R0]
    ring
  simp_rw [heq]
  rw [SettledLattice.clr_resting_existsUnique_iff hη hr, div_lt_one hr]

/-- **PART 4 HEADLINE — Generalized Group Clearing Law (`CliffordCLR`) & Universal `r_c = 4`
Simultaneous `U(1)` + `SU(2)` Activation on `(r_4D, r_5D) = (5, 7)` (Aligned `Δφ = 0` Slice):**
bundles exact `Spine.clr` specialization, exact `SU(2)` Bessel recurrence reduction,
`0 < R_SU2 K < 1`, exact `SU(2)` character-potential gradient flow (`cliffordCLR_SU2_is_gradient`),
order-2 modified Bessel Turán inequality (`turan_order2`), universal critical threshold `r_c = 4`
for BOTH `U(1)` and `SU(2)`, explicit equilibrium bracket `1 - 4/r < K_SU2 < r/2`, and simultaneous
unique positive equilibria on BOTH `r = 5` (`r_4D`) and `r = 7` (`r_5D`). -/
theorem cliffordCLR_universal_activation_u1_su2 {η : ℝ} (hη : 0 < η) :
    (∀ c K : ℝ, cliffordCLR_U1 η c K = Spine.clr η c 0 K) ∧
    (∀ K : ℝ, 0 < K → R_SU2 K = 1 / R0 (2 * K) - 1 / K ∧ 0 < R_SU2 K ∧ R_SU2 K < 1) ∧
    (∀ r K : ℝ, 0 < K →
      HasDerivAt (su2CharacterPotential η r) (-(cliffordCLR_SU2 η (1 / r) K)) K) ∧
    (∀ x : ℝ, 0 < x → In 1 x * In 3 x < In 2 x ^ 2) ∧
    (∀ r : ℝ, 0 < r →
      ((∃! K, 0 < K ∧ cliffordCLR_U1 η (1 / r) K = 0) ↔ 4 < r) ∧
      ((∃! K, 0 < K ∧ cliffordCLR_SU2 η (1 / r) K = 0) ↔ 4 < r)) ∧
    (∀ r : ℝ, 4 < r →
      ∃! K : ℝ, 0 < K ∧ cliffordCLR_SU2 η (1 / r) K = 0 ∧ (1 - 4 / r < K ∧ K < r / 2)) ∧
    ((∃! K, 0 < K ∧ cliffordCLR_U1 η (1 / 5) K = 0) ∧
     (∃! K, 0 < K ∧ cliffordCLR_SU2 η (1 / 5) K = 0)) ∧
    ((∃! K, 0 < K ∧ cliffordCLR_U1 η (1 / 7) K = 0) ∧
     (∃! K, 0 < K ∧ cliffordCLR_SU2 η (1 / 7) K = 0)) :=
  ⟨fun c K => cliffordCLR_U1_eq_spine_clr η c K,
   fun _ hK => ⟨R_SU2_eq_inv_R0_sub_inv hK, R_SU2_pos hK, R_SU2_lt_one hK⟩,
   fun r _ hK => cliffordCLR_SU2_is_gradient η r hK,
   fun _ hx => turan_order2 hx,
   fun _ hr => ⟨cliffordCLR_U1_existsUnique_iff hη hr, cliffordCLR_SU2_existsUnique_iff hη hr⟩,
   fun _ hr => cliffordCLR_SU2_existsUnique_bracket hη hr,
   ⟨(cliffordCLR_U1_existsUnique_iff hη (by norm_num)).mpr (by norm_num),
    (cliffordCLR_SU2_existsUnique_iff hη (by norm_num)).mpr (by norm_num)⟩,
   ⟨(cliffordCLR_U1_existsUnique_iff hη (by norm_num)).mpr (by norm_num),
    (cliffordCLR_SU2_existsUnique_iff hη (by norm_num)).mpr (by norm_num)⟩⟩

end CliffordCLR

/-! ##########################################################################################
    REGISTERED RUNG-0 `NodeMeta` RECORDS (6 NODES: 2 PURE `.spine` + 4 `.mathematics`)
    ########################################################################################## -/

/-- Node 1 (Part 1, `standalone_mathematics`): Universal Clifford Mother Primitive gauge invariance,
plaquette holonomy invariance, reciprocal bond symmetry, and flat-ambient Fréchet differential. -/
def node_cliffordMotherPrimitive_gauge_and_holonomy_invariant : NodeMeta :=
  { decl := ``cliffordMotherPrimitive_gauge_and_holonomy_invariant, rung := 0, kind := .proven,
    root := .mathematics,
    title := "UNIVERSAL CLIFFORD MOTHER PRIMITIVE — on arbitrary CliffordAlgebra Q with abstract CliffordTrace (unit normalization proved on concrete traces) and left-reversion-unit rotors (IsSpinRotor: reverse g * g = 1): reciprocal bond symmetry, exact local gauge invariance of cliffordMotherEnergy AND arbitrary closed-loop plaquette holonomies (shared discrete gauge invariance of spin-connection and lattice-gauge plaquettes), plus flat-ambient HasFDerivAt",
    paper := "CliffordMotherPrimitive.lean Part 1; generalizes MotherPrimitive.lean to coordinate-free CliffordAlgebra Q" }

/-- Node 2 (Part 2, `spine_law_strict`): Pure single-equality rooting of `cliffordMotherEnergy`
on `Cl⁺_{0,2}` directly to `kuramotoEnergy` (zero conjunction bundling). -/
def node_cliffordMotherEnergy_cl02_eq_kuramoto : NodeMeta :=
  { decl := ``cliffordMotherEnergy_cl02_eq_kuramoto, rung := 0, kind := .proven,
    root := .spine,
    title := "ROOTING CLIFFORD MOTHER ENERGY (U(1) = Spin(2) ⊂ Cl⁺_{0,2}): on unit complex rotors complexToCl02(exp(iφ)) with untwisted connection R = 1, cliffordMotherEnergy traceCl02 equals kuramotoEnergy K φ IDENTICALLY (pure spine-rooting equality)",
    paper := "CliffordMotherPrimitive.lean Part 2; roots cliffordMotherEnergy on Cl⁺_{0,2} directly to kuramotoEnergy" }

/-- Node 3 (Part 2, `standalone_mathematics`): Exact specializations to `Kuramoto`, `MotherPrimitive`,
and `MotherSpineSU2SL`, Bridge 2(a) Clifford-algebra lift (`Spin(3) ≃* SU(2)`), companion bundled
equivalences (`evenCl02EquivComplex`, `spin2MulEquivU1`, `evenCl03EquivQuat`, `spin3MulEquivSU2`),
and non-abelian `Spin(3)` witness. -/
def node_cliffordMotherPrimitive_specializes_u1_and_su2 : NodeMeta :=
  { decl := ``cliffordMotherPrimitive_specializes_u1_and_su2, rung := 0, kind := .proven,
    root := .mathematics,
    title := "CLIFFORD MOTHER PRIMITIVE SPECIALIZATIONS & BRIDGE 2(a) CLIFFORD-ALGEBRA LIFT — Cl⁺_{0,2} ≅ ℂ (Spin(2) ≃* U(1)) reproduces motherEnergy & kuramotoEnergy EXACTLY; Cl⁺_{0,3} ≅ ℍ (Spin(3) ≃* SU(2) group/manifold bijection, riding Foundation.Upstream.QuaternionSU2; companion bundled equivalences evenCl02EquivComplex, spin2MulEquivU1, evenCl03EquivQuat, spin3MulEquivSU2) reproduces quatCartesianEnergy & ½·motherEnergy EXACTLY with zero spurious non-unitary matrices, plus explicit non-abelian Spin(3) witness. HONEST SCOPE: Bridge 2(b) (tangentProj equivariance, BridgeSU2.lean) and Bridges 1 & 3 (BridgeRiesz.lean, BridgeLohe.lean) are separate files and not proved here",
    paper := "CliffordMotherPrimitive.lean Part 2; Bridge 2(a) Clifford-algebra lift (Spin(3) ≃* SU(2)) riding Foundation.Upstream.QuaternionSU2" }

/-- Node 4 (Part 3, `standalone_mathematics`): Compact Euclidean `𝔰𝔬(p + q)` block-splitting
(`Gravity ⊕ Gauge ⊕ Mixed`) and arithmetic spinor-dimension identities. -/
def node_bivector_unification_splitting : NodeMeta :=
  { decl := ``bivector_unification_splitting, rung := 0, kind := .proven,
    root := .mathematics,
    title := "COMPACT EUCLIDEAN 𝔰𝔬(p+q) BLOCK-SPLITTING & ARITHMETIC SPINOR COUNTS — standalone SkewMat(p+q) (compact Euclidean 𝔰𝔬(n), Aᵀ=-A; NOT Lorentzian 𝔰𝔬(1,3)/𝔰𝔬(1,13) and NOT formally mapped into CliffordAlgebra degree-2 bivectors here) = Gravity ⊕ Gauge ⊕ Mixed: skew-preserving projections, Lie closure & Jacobi identity, Coleman–Mandula-compatible block commutation [Gravity, Gauge] = 0, subalgebra closure, bifundamental action on Mixed, Cartan symmetric-space grading, dimension split matching upper-triangular index-set cardinality (upperPairs (p+q)).card, and (4,10) (6+45+40=91; 6 = compact Euclidean 𝔰𝔬(4), matching 𝔰𝔬(1,3) in real dimension and block-grading structure only) & (1,10) (0+45+10=55) counts plus arithmetic spinor-dimension identities only (64 = 2·16+2·16, 32 = 16+16; no spinor module or branching rule formalized)",
    paper := "CliffordMotherPrimitive.lean Part 3; compact Euclidean 𝔰𝔬(14) & 𝔰𝔬(11) block-splitting and arithmetic spinor-dimension identities" }

/-- Node 5 (Part 4, `spine_law_strict`): Pure single-equality rooting of `cliffordCLR_U1` on the
aligned `Δφ = 0` slice directly to `Foundation.Rung0.Spine.clr` (zero conjunction bundling). -/
def node_cliffordCLR_U1_eq_spine_clr : NodeMeta :=
  { decl := ``cliffordCLR_U1_eq_spine_clr, rung := 0, kind := .proven,
    root := .spine,
    title := "ROOTING CLIFFORD CLR (U(1) aligned Δφ = 0 single-bond slice): cliffordCLR_U1 η c K = Spine.clr η c 0 K identically, where c is the coupling cost λ = 1/r (pure spine-rooting equality)",
    paper := "CliffordMotherPrimitive.lean Part 4; roots cliffordCLR_U1 directly to Foundation.Rung0.Spine.clr" }

/-- Node 6 (Part 4, `standalone_mathematics`): Generalized group Clearing Law (`CliffordCLR` on
`BesselFamily.In`) with `SU(2)` character gradient flow, order-2 Bessel Turán inequality, universal
critical threshold `r_c = 4`, explicit bracket `1 - 4/r < K_SU2 < r/2`, and simultaneous unique
positive `U(1)` + `SU(2)` activation at `(r_4D, r_5D) = (5, 7)`. -/
def node_cliffordCLR_universal_activation_u1_su2 : NodeMeta :=
  { decl := ``cliffordCLR_universal_activation_u1_su2, rung := 0, kind := .proven,
    root := .mathematics,
    title := "GENERALIZED CLIFFORD CLR (aligned Δφ = 0 single-bond slice; cost parameter c = λ = 1/r distinct from alignment cos Δφ) — cliffordCLR_U1 = Spine.clr; R_SU2(K) = 1/R₀(2K) - 1/K ∈ (0,1); exact SU(2) character gradient flow; order-2 Bessel Turán inequality I₁I₃ < I₂²; universal critical threshold r_c = 4 (∃! K > 0 ↔ 4 < r) for BOTH U(1) and SU(2) with explicit bracket 1 - 4/r < K_SU2 < r/2, proving simultaneous unique positive activation at imported (r_4D, r_5D) = (5, 7)",
    paper := "CliffordMotherPrimitive.lean Part 4; generalizes Spine.clr & SettledLattice via BesselFamily.In (aligned Δφ = 0 single-bond slice)",
    imports := [
      "SU(2) Haar-measure / Weyl-integral origin of R_SU2(K) = I₂(2K)/I₁(2K) (carried context; defined directly in Bessel form here)",
      "4-Diamond / 5D lattice coordination parameters (r_4D, r_5D) = (5, 7) (imported)"
    ] }

end Foundation.Rung0.CliffordMotherPrimitive
