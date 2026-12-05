/-
Rung 2 (matter / 3D) — EXACT REGULAR-LATTICE GREEN'S IDENTITY, BKT VARIANCE RATIO & `d = 3`
SIMPLEX UNIQUENESS, STAR-GRAPH VON MISES FACTORIZATION & 3D DIAMOND GIRTH-6 CHAIR HEXAGON
COMBINATORICS / FUGACITY, PLM-FREEZING VS. STATIC TRAJECTORY INEQUALITY, AND SELF-CONSISTENT
BARE-BKT CONTRACTION FIXED POINT & KERNEL-CERTIFIED ENCLOSURE (Module 42).

Directly builds on:
- `Foundation.Bessel` (`Bessel.lean`, `R0Interval.lean`: `I0`, `I1`, `R0`, `I0_taylor_le`,
  `I1_taylor_le`, `R0_two_div_pi_bound`, `inv_R0_pow4_skeleton`);
- `Foundation.Rung1.K_BKT` (`Critical.lean`: imported `K_BKT = 2 / π`; conditional NK jump in
  `NelsonKosterlitz.lean`);
- `Foundation.Rung2.δ` (`Diamond.lean`: exact tetrahedral bond vectors, `diamond_dot_offdiag`,
  `diamond_normSq`).

HONEST EPISTEMIC SCOPE (100% explicit — no overclaiming):
- `K_BKT = 2 / π` stays **IMPORTED** (`Foundation.Rung1.K_BKT` / `NelsonKosterlitz.lean`), NOT
  derived from first principles in this module.
- `[H-STIFF]` (identifying bulk/lattice stiffness `K` with `K_BKT = 2 / π` or the BKT RG stiffness)
  stays an external **physics hypothesis**, NOT proven from microscopic dynamics.
- `l = 1` (the `s = 1/2` PLM freezing exponent `n_living (1/2) = exp (-1/2)`) and the Schwinger
  placement `α / (2π)` inside the exponent of `alphaMap` are **structural definitions** whose
  mathematical properties (strict contraction, Banach unique fixed point, geometric iteration
  convergence, strict PLM-vs-static separation, and kernel-certified numerical enclosures) are
  machine-checked here — we NEVER claim `l = 1`, the Schwinger placement, or `α` itself is derived
  from first principles.

WHAT IS PROVEN (5 parts, 5 registered Rung-2 `NodeMeta` records; `0 sorry`, `0 axiom`,
`0 native_decide`; strictly standard Lean axioms `[propext, Classical.choice, Quot.sound]`;
all `root := .mathematics`):

1. **Part 1 — Exact Regular-Lattice Green's Identity (`G_diff = 1 / z`, finite-`N` centered
   Green's matrix, thermodynamic limit `N → ∞`, and true `K₅` Moore–Penrose pseudoinverse):**
   - For ANY vertex type `V : Type*` (infinite lattices included — no `[Fintype V]` restriction),
     `z`-regular neighborhood map (`∀ i, (neighbors i).card = z`, `z > 0`), and Green's kernel
     `G : V → V → ℝ` satisfying the diagonal row equation
     `(z : ℝ) * G i i - ∑ j ∈ neighbors i, G i j = 1` (valid on infinite transient lattices `d ≥ 3`)
     and uniform nearest-neighbor value `∀ j ∈ neighbors i, G i j = g_nn`, proves
     `G i i - g_nn = 1 / (z : ℝ)` (specialized to `z = 4`: `1 / 4`).
   - For finite `N`-vertex connected regular graphs (where `L` has constant nullspace `span{1}`,
     so full `L G = I` is unsolvable and the centered Green's matrix obeys `L G = I − (1/N) J`),
     proves `G i i - g_nn = (1 - 1 / N) / z`, proves its exact thermodynamic limit
     `(1 - 1 / N) / z → 1 / z` as `N → ∞`, and certifies the true `K₅` centered Green's matrix
     `k5Green i j = if i = j then 4/25 else -1/25` (`L⁺` satisfying the full matrix equation
     `L · k5Green = I − (1/5) J`, zero row sums, and `G_{ii} − g_nn = (1 - 1/5)/4 = 1/5`).

2. **Part 2 — Exact Variance Ratios (Mixed Half/Full `π / z` vs. Matched Full/Full `2π / z`),
   `sigmaSq`, External Ansatz `z · η = 1 ↔ d = 3`, and `K_bulk = 16 / π²`, `K_cross = 8 / π²`:**
   - Explicitly separates the harmonic **half-variance** `halfVarLattice z K = 1 / (z K)`
     (`= G_diff / K = (1/2) ⟨(θ_i - θ_j)²⟩_harm`) from the **full** lattice variance
     `fullVarLattice z K = 2 / (z K)`, alongside the **full** 2D continuum RG phase-difference
     variance prefactor `varRG K = 1 / (π K)` and its half-variance `etaBKT K = 1 / (2 π K)`.
   - Transparently proves BOTH variance ratios (disclosing the factor-of-2 convention asymmetry):
     - `base_mixed_half_over_full`: `halfVarLattice z K / varRG K = π / z` (mixed half/full ratio
       matching `paper.tex` Eq. 720, `π / 4` at `z = 4`);
     - `base_matched_full_over_full` & `base_matched_half_over_half`:
       `fullVarLattice z K / varRG K = halfVarLattice z K / etaBKT K = 2π / z` (`π / 2` at `z = 4`).
   - Proves the algebraic rewrite `sigmaSq z K = halfVarLattice z K / (π / z) = varRG K = 2 · etaBKT K`
     (`= 1 / 2` at imported `K_BKT = 2 / π`, where `etaBKT K_BKT = 1 / 4`), proves the external
     algebraic selection condition `((d + 1 : ℕ) : ℝ) * etaBKT K_BKT = 1 ↔ d = 3` (contrasted
     against `((d + 1 : ℕ) : ℝ) * varRG K_BKT = 1 ↔ d = 1`), and proves `K_bulk 4 K_BKT = 16 / π²`
     and `K_cross 4 K_BKT = 8 / π²`.

3. **Part 3 — Genuine `z`-Dimensional `Measure.pi` Star-Graph Von Mises Factorization with `U(1)`
   Shift Invariance (`V = R₀(K)^z`) & 3D Diamond Girth-6 Chair Hexagon (`y₀ = R₀(K)^6`):**
   - On the `z`-torus `(0, 2π]^z` equipped with `starCircleMeasure z = Measure.pi (fun _ => volume.restrict (Ioc 0 (2π)))`,
     proves exact `U(1)` gauge shift invariance in the central-vertex angle `θ₀` and applies
     Mathlib's `MeasureTheory.integral_fintype_prod_eq_pow` (Fubini) to prove that the `z`-body
     Gibbs–Boltzmann star-graph partition function equals `(2π I₀(K))^z` and the normalized
     `z`-bond cosine-product expectation equals `R₀(K)^z` (explicitly linked at `z = 4, K = K_BKT`
     to `Foundation.Bessel.inv_R0_pow4_skeleton`: `118.1 < · < 118.6`).
   - Representing walks as alternating `A`-rooted bond coordinate sums on `Foundation.Rung2.δ`
     (and its `ℝ`-cast `diamondBondR`), proves the general dot-product multiplicity identity, rules
     out ALL odd closed walks (lengths 1, 3, 5) and ALL non-backtracking closed bipartite walks of
     lengths 2 and 4 (proving diamond has **girth ≥ 6**), completely classifies all non-backtracking
     closed 6-bond walks as alternating chair hexagons `+δ_a - δ_b + δ_c - δ_a + δ_b - δ_c = 0`,
     proves pairwise distinctness of all 6 visited sites and non-planar `{111}` chair puckering,
     proves exact combinatorics (`24` oriented 6-cycles per vertex, `12` distinct unoriented chair
     hexagons per vertex with pairwise distinct 6-vertex sets, `6` per bond), and proves
     kernel-certified enclosures for the 6-bond character weight `y₀ = R0 (2/π) ^ 6 ∈ (7.75e-4, 7.79e-4)`
     and ratio `V / y₀ = 1 / R0 (2/π) ^ 2 ∈ (10.86, 10.89)`.

4. **Part 4 — Strict PLM-Freezing vs. Static Trajectory Inequality (`n_living < n_static`):**
   - Certifies the exact FTC integral-average identity
     `n_static s = (1 / s) * ∫ t in 0..s, exp (-t)` for `s > 0`.
   - Proves `n_living s = exp (-s) < (1 - exp (-s)) / s = n_static s` for ALL `s > 0`, yielding
     `b ^ (n_static s) < b ^ (n_living s)` and
     `1 / (V * b ^ (n_living s)) < 1 / (V * b ^ (n_static s))` for all `V > 0`, `0 < b < 1`, `s > 0`
     (instantiated at `s = 1/2`, `b = π / 4`, `V = R0 (2/π) ^ 4`).

5. **Part 5 — Self-Consistent Bare-BKT Contraction Map, Unique Banach Fixed Point & Tight
   Kernel-Certified Numerical Enclosure (`137.031 < 1 / α_BKT_star < 137.033`):**
   - For the structural map
     `alphaMap α := R0 (2 / π) ^ 4 * (π / 4) ^ (exp (-1/2) + α / (2 π))`,
     proves `alphaMap` maps `[0, 1]` into `(0, 1/100) ⊆ (0, 1)`, is strictly decreasing, has exact
     derivative `alphaMap α * (log (π / 4) / (2 π))`, and is a strict contraction on `[0, 1]` (and
     `[0, ∞)`) with Lipschitz constant `L = 1 / 1000`.
   - Applies Mathlib's Banach contraction mapping theorem (`ContractingWith.exists_fixedPoint` /
     `ContractingWith.fixedPoint`) using `local instance`s for `[0, 1]` to establish existence,
     uniqueness on `[0, 1]` and `[0, ∞)`, iteration convergence on `[0, 1]`, and the explicit
     geometric rate `|alphaMap^[n] α₀ - α_BKT_star| ≤ (1/1000)^n * |α₀ - α_BKT_star|`.
   - Using `I0_taylor_le`, `I1_taylor_le`, `Real.pi_gt_d6`, `Real.pi_lt_d6`, and `Real.exp_bound`
     locally inside Module 42 (without modifying `R0Interval.lean`), proves the tight kernel-certified
     enclosures `R0 (2 / π) ∈ (0.3032023, 0.3032026)`,
     `1 / α_BKT_star ∈ (137.031, 137.033)` (hence `(137.02, 137.05)` and `(137.0, 137.1)`),
     `1 / alphaMap 0 ∈ (136.99, 137.00)`, and static trajectory `1 / alphaStatic ∈ (143.0, 143.2)`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.R0Interval
import Foundation.Rung1_EM_2D.Critical
import Foundation.Rung2_Matter_3D.Diamond

namespace Foundation.Rung2.AlphaSkeletonAndHexagonLoop

open Real Filter Topology Foundation.Meta Foundation.Bessel Foundation.Rung1 Foundation.Rung2

/-! ## Part 1 — Exact Regular-Lattice Green's Identity (`G_diff = 1 / z`) -/

section RegularLatticeGreen

/-- Graph-Laplacian diagonal row evaluation `z · G(i, i) − ∑_{j ∈ N(i)} G(i, j)` at vertex `i`. -/
def graphLaplacianDiagRow {V : Type*} (z : ℕ) (neighbors : V → Finset V)
    (G : V → V → ℝ) (i : V) : ℝ :=
  (z : ℝ) * G i i - ∑ j ∈ neighbors i, G i j

/-- **Exact regular-lattice Green's identity (`G_diff = 1 / z`).**
On ANY vertex type `V : Type*` (including infinite `d ≥ 3` transient lattices such as 3D diamond —
no `[Fintype V]` restriction) with `z`-regular neighborhood map (`z > 0`), if a Green's kernel
`G : V → V → ℝ` obeys the inverse-Laplacian diagonal row equation
`z · G(i, i) − ∑_{j ∈ N(i)} G(i, j) = 1` and takes a uniform nearest-neighbor value
`G(i, j) = g_nn` for all `j ∈ N(i)`, then the nearest-neighbor Green's difference is identically
`G(i, i) − g_nn = 1 / z`.

NOTE (finite vs. infinite lattices): on a finite connected `N`-vertex regular graph, the graph
Laplacian `L` has constant nullspace `span{1}`, so full `L G = I` has no solution; finite-volume
centered Green's matrices (Moore–Penrose pseudoinverse `L⁺`) instead satisfy `L G = I − (1/N) J`,
handled by `regular_lattice_green_diff_finite_N`, whose difference `(1 − 1/N)/z` converges to `1/z`
as `N → ∞` (`regular_lattice_green_diff_tendsto`). -/
theorem regular_lattice_green_diff {V : Type*}
    {z : ℕ} (hz : 0 < z)
    (neighbors : V → Finset V) (hreg : ∀ i, (neighbors i).card = z)
    (G : V → V → ℝ) (i : V) (g_nn : ℝ)
    (hrow : (z : ℝ) * G i i - ∑ j ∈ neighbors i, G i j = 1)
    (hnn : ∀ j ∈ neighbors i, G i j = g_nn) :
    G i i - g_nn = 1 / (z : ℝ) := by
  have hz_ne : (z : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.pos_iff_ne_zero.mp hz)
  have hsum : ∑ j ∈ neighbors i, G i j = (z : ℝ) * g_nn := by
    rw [Finset.sum_congr rfl hnn, Finset.sum_const, hreg i, nsmul_eq_mul]
  rw [hsum] at hrow
  have hmul : (z : ℝ) * (G i i - g_nn) = 1 := by linarith
  exact (eq_div_iff hz_ne).mpr (by linarith)

/-- Translation-symmetric global form of `regular_lattice_green_diff`: holds simultaneously at
every vertex `i : V` on any (finite or infinite) `z`-regular vertex type `V`. -/
theorem regular_lattice_green_diff_all {V : Type*}
    {z : ℕ} (hz : 0 < z)
    (neighbors : V → Finset V) (hreg : ∀ i, (neighbors i).card = z)
    (G : V → V → ℝ) (g_nn : ℝ)
    (hrow : ∀ i, (z : ℝ) * G i i - ∑ j ∈ neighbors i, G i j = 1)
    (hnn : ∀ i, ∀ j ∈ neighbors i, G i j = g_nn) :
    ∀ i, G i i - g_nn = 1 / (z : ℝ) :=
  fun i => regular_lattice_green_diff hz neighbors hreg G i g_nn (hrow i) (hnn i)

/-- **Finite-volume centered-Laplacian Green's identity:** on a finite `N`-vertex connected
`z`-regular graph, the centered Green's matrix (Moore–Penrose pseudoinverse `L⁺`) satisfies
`L G = I − (1/N) J`, whose diagonal row equation `z · G(i, i) − ∑_{j ∈ N(i)} G(i, j) = 1 − 1/N`
together with uniform nearest-neighbor value `g_nn` yields
`G(i, i) − g_nn = (1 − 1/N) / z`. -/
theorem regular_lattice_green_diff_finite_N {V : Type*}
    {z : ℕ} (hz : 0 < z) (N : ℕ)
    (neighbors : V → Finset V) (hreg : ∀ i, (neighbors i).card = z)
    (G : V → V → ℝ) (i : V) (g_nn : ℝ)
    (hrow : (z : ℝ) * G i i - ∑ j ∈ neighbors i, G i j = 1 - 1 / (N : ℝ))
    (hnn : ∀ j ∈ neighbors i, G i j = g_nn) :
    G i i - g_nn = (1 - 1 / (N : ℝ)) / (z : ℝ) := by
  have hz_ne : (z : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.pos_iff_ne_zero.mp hz)
  have hsum : ∑ j ∈ neighbors i, G i j = (z : ℝ) * g_nn := by
    rw [Finset.sum_congr rfl hnn, Finset.sum_const, hreg i, nsmul_eq_mul]
  rw [hsum] at hrow
  have hmul : (z : ℝ) * (G i i - g_nn) = 1 - 1 / (N : ℝ) := by linarith
  exact (eq_div_iff hz_ne).mpr (by linarith)

/-- **Thermodynamic limit of the finite-volume centered Green's difference:**
for every `z ≠ 0`, `(1 − 1 / N) / z → 1 / z` as `N → ∞`. -/
theorem regular_lattice_green_diff_tendsto {z : ℕ} (_hz : z ≠ 0) :
    Tendsto (fun N : ℕ => (1 - 1 / (N : ℝ)) / (z : ℝ)) atTop (𝓝 (1 / (z : ℝ))) := by
  have h1 : Tendsto (fun N : ℕ => (1 : ℝ) - 1 / (N : ℝ)) atTop (𝓝 (1 - 0)) :=
    tendsto_const_nhds.sub tendsto_one_div_atTop_nhds_zero_nat
  simpa only [sub_zero] using h1.div_const (z : ℝ)

/-- Specialization of `regular_lattice_green_diff` to tetrahedral / 3D diamond coordination
`z = 4`: `G(i, i) − g_nn = 1 / 4`. -/
theorem diamond_lattice_green_diff {V : Type*}
    (neighbors : V → Finset V) (hreg : ∀ i, (neighbors i).card = 4)
    (G : V → V → ℝ) (i : V) (g_nn : ℝ)
    (hrow : (4 : ℝ) * G i i - ∑ j ∈ neighbors i, G i j = 1)
    (hnn : ∀ j ∈ neighbors i, G i j = g_nn) :
    G i i - g_nn = 1 / 4 := by
  have h := regular_lattice_green_diff (z := 4) (by norm_num) neighbors hreg G i g_nn
    (by simpa using hrow) hnn
  norm_num at h
  exact h

/-- Explicit 4-regular finite witness (`K₅` on `Fin 5`): neighborhood `univ.erase i`. -/
def k5Neighbors (i : Fin 5) : Finset (Fin 5) := Finset.univ.erase i

/-- **True centered Green's matrix (Moore–Penrose pseudoinverse `L⁺`) on `K₅` (`z = 4, N = 5`):**
`G(i, i) = 4 / 25`, `G(i, j) = -1 / 25` (`i ≠ j`), satisfying the FULL matrix equation
`L · G = I − (1/5) J`, zero row/column sums, symmetry, and `G(i, i) − g_nn = (1 − 1/5)/4 = 1/5`. -/
noncomputable def k5Green (i j : Fin 5) : ℝ := if i = j then (4 : ℝ) / 25 else -(1 : ℝ) / 25

theorem k5_green_witness :
    (∀ i : Fin 5, (k5Neighbors i).card = 4) ∧
    (∀ i k : Fin 5, (4 : ℝ) * k5Green i k - ∑ j ∈ k5Neighbors i, k5Green j k =
      (if i = k then (1 : ℝ) else 0) - 1 / 5) ∧
    (∀ i : Fin 5, ∀ j ∈ k5Neighbors i, k5Green i j = -(1 / 25 : ℝ)) ∧
    (∀ i : Fin 5, ∑ j : Fin 5, k5Green i j = 0) ∧
    (∀ i : Fin 5, k5Green i i - (-(1 / 25 : ℝ)) = (1 - 1 / (5 : ℝ)) / 4 ∧
      k5Green i i - (-(1 / 25 : ℝ)) = 1 / 5) := by
  have hcard : ∀ i : Fin 5, (k5Neighbors i).card = 4 := by
    intro i; simp [k5Neighbors]
  have hsymm : ∀ i j : Fin 5, k5Green i j = k5Green j i := by
    intro i j; by_cases h : i = j <;> simp [k5Green, h, eq_comm]
  have hnn : ∀ i : Fin 5, ∀ j ∈ k5Neighbors i, k5Green i j = -(1 / 25 : ℝ) := by
    intro i j hj
    have hne : i ≠ j := (Finset.mem_erase.mp hj).1.symm
    simp only [k5Green, hne, ↓reduceIte]
    norm_num
  have hzero : ∀ i : Fin 5, ∑ j : Fin 5, k5Green i j = 0 := by
    intro i
    have hsplit : ∑ j : Fin 5, k5Green i j =
        k5Green i i + ∑ j ∈ k5Neighbors i, k5Green i j := by
      rw [← Finset.add_sum_erase Finset.univ (fun j => k5Green i j) (Finset.mem_univ i)]
      rfl
    rw [hsplit, Finset.sum_congr rfl (hnn i), Finset.sum_const, hcard i, nsmul_eq_mul]
    simp only [k5Green, ↓reduceIte]
    norm_num
  have hcol : ∀ k : Fin 5, ∑ j : Fin 5, k5Green j k = 0 := by
    intro k
    simpa only [hsymm] using hzero k
  have hmat : ∀ i k : Fin 5, (4 : ℝ) * k5Green i k - ∑ j ∈ k5Neighbors i, k5Green j k =
      (if i = k then (1 : ℝ) else 0) - 1 / 5 := by
    intro i k
    have herase : ∑ j ∈ k5Neighbors i, k5Green j k =
        (∑ j : Fin 5, k5Green j k) - k5Green i k := by
      unfold k5Neighbors
      exact Finset.sum_erase_eq_sub (Finset.mem_univ i)
    rw [herase, hcol k]
    by_cases hik : i = k <;> simp only [k5Green, hik, ↓reduceIte] <;> norm_num
  have hdiff : ∀ i : Fin 5, k5Green i i - (-(1 / 25 : ℝ)) = (1 - 1 / (5 : ℝ)) / 4 ∧
      k5Green i i - (-(1 / 25 : ℝ)) = 1 / 5 := by
    intro i
    have hrow_i : (4 : ℝ) * k5Green i i - ∑ j ∈ k5Neighbors i, k5Green i j = 1 - 1 / (5 : ℝ) := by
      have hmi := hmat i i
      simp only [↓reduceIte] at hmi
      simpa only [hsymm] using hmi
    have hd := regular_lattice_green_diff_finite_N (z := 4) (by norm_num) 5
      k5Neighbors hcard k5Green i (-(1 / 25 : ℝ)) (by simpa using hrow_i) (hnn i)
    have hd' : k5Green i i - (-(1 / 25 : ℝ)) = (1 - 1 / (5 : ℝ)) / 4 := by
      simpa using hd
    exact ⟨hd', by linarith⟩
  exact ⟨hcard, hmat, hnn, hzero, hdiff⟩

end RegularLatticeGreen

/-! ## Part 2 — Exact Variance Ratios (Mixed Half/Full `π / z` vs. Matched Full/Full `2π / z`),
`sigmaSq`, and External Dimensional Selection (`z · η = 1 ↔ d = 3`) -/

section VarianceRatioAndDimensionalUniqueness

/-- Discrete lattice harmonic **half-variance** / Debye–Waller exponent
`halfVarLattice z K = G_diff / K = 1 / (z · K) = (1/2) ⟨(θ_i − θ_j)²⟩_harm`
for the harmonic Hamiltonian `H = (K / 2) ∑_{⟨i,j⟩} (θ_i − θ_j)²` (using `G_diff = 1 / z` from
Part 1; identifying `K` with `K_BKT` is the external physics hypothesis `[H-STIFF]`). -/
noncomputable def halfVarLattice (z : ℕ) (K : ℝ) : ℝ := 1 / ((z : ℝ) * K)

/-- Discrete lattice **full** harmonic nearest-neighbor phase-difference variance
`fullVarLattice z K = 2 G_diff / K = 2 / (z · K) = ⟨(θ_i − θ_j)²⟩_harm`. -/
noncomputable def fullVarLattice (z : ℕ) (K : ℝ) : ℝ := 2 / ((z : ℝ) * K)

/-- 2D continuum / BKT RG **full** phase-difference variance prefactor `varRG K = 1 / (π · K)`
(coefficient of `ln(r / a)` in `⟨(θ(r) − θ(0))²⟩_2D`). -/
noncomputable def varRG (K : ℝ) : ℝ := 1 / (Real.pi * K)

/-- Spin-wave BKT anomalous-dimension exponent / continuum **half**-variance prefactor
`etaBKT K = (1/2) · varRG K = 1 / (2 π K)`. -/
noncomputable def etaBKT (K : ℝ) : ℝ := 1 / (2 * Real.pi * K)

/-- Rescaled variance `sigmaSq z K := halfVarLattice z K / (π / z)`.
HONEST NOTE: because `π / z = halfVarLattice z K / varRG K`, dividing `halfVarLattice z K` by
`π / z` is an elementary algebraic rewrite (`A / (A / B) = B`) that recovers `varRG K = 1 / (π K)`
directly; it is not an independent dynamical cancellation. -/
noncomputable def sigmaSq (z : ℕ) (K : ℝ) : ℝ := halfVarLattice z K / (Real.pi / (z : ℝ))

/-- Bulk coordination-weighted quadratic stiffness `K_bulk z K = z · K²`. -/
noncomputable def K_bulk (z : ℕ) (K : ℝ) : ℝ := (z : ℝ) * K ^ 2

/-- Half-coordination / cross stiffness `K_cross z K = (z / 2) · K²`. -/
noncomputable def K_cross (z : ℕ) (K : ℝ) : ℝ := ((z : ℝ) / 2) * K ^ 2

/-- Exact factor-of-2 links between full and half variances on both the lattice and the continuum. -/
theorem full_vs_half_variance_links (z : ℕ) (K : ℝ) :
    fullVarLattice z K = 2 * halfVarLattice z K ∧ varRG K = 2 * etaBKT K := by
  unfold fullVarLattice halfVarLattice varRG etaBKT
  constructor
  · ring
  · by_cases hK : K = 0
    · simp [hK]
    · have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
      field_simp

/-- **Mixed half-over-full variance ratio (`base = π / z`, `paper.tex` Eq. 720 convention):**
dividing the lattice **half**-variance `halfVarLattice z K = 1 / (z K)` by the continuum **full**
variance prefactor `varRG K = 1 / (π K)` cancels `K` identically and yields `π / z` (`= π / 4` at
`z = 4`).
FACTOR-OF-2 DISCLOSURE: this mixes a half-variance in the numerator with a full variance in the
denominator; matching like-with-like (`fullVarLattice / varRG` or `halfVarLattice / etaBKT`)
instead yields `2π / z` (`= π / 2` at `z = 4`), proved immediately below. -/
theorem base_mixed_half_over_full {z : ℕ} {K : ℝ} (hz : z ≠ 0) (hK : K ≠ 0) :
    halfVarLattice z K / varRG K = Real.pi / (z : ℝ) := by
  have hzR : (z : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hz
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  unfold halfVarLattice varRG
  field_simp

/-- **Matched full-over-full variance ratio (`2π / z`, `= π / 2` at `z = 4`):**
comparing like-with-like (`fullVarLattice z K = ⟨(θ_i − θ_j)²⟩_harm` divided by
`varRG K = 1 / (π K)`) cancels `K` identically and yields `2π / z` (twice `π / z`). -/
theorem base_matched_full_over_full {z : ℕ} {K : ℝ} (hz : z ≠ 0) (hK : K ≠ 0) :
    fullVarLattice z K / varRG K = 2 * Real.pi / (z : ℝ) := by
  have hzR : (z : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hz
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  unfold fullVarLattice varRG
  field_simp

/-- **Matched half-over-half variance ratio (`2π / z`, `= π / 2` at `z = 4`):**
comparing `halfVarLattice z K = (1/2) ⟨(θ_i − θ_j)²⟩_harm` against `etaBKT K = (1/2) varRG K`
likewise yields `2π / z`. -/
theorem base_matched_half_over_half {z : ℕ} {K : ℝ} (hz : z ≠ 0) (hK : K ≠ 0) :
    halfVarLattice z K / etaBKT K = 2 * Real.pi / (z : ℝ) := by
  have hzR : (z : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hz
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  unfold halfVarLattice etaBKT
  field_simp

/-- Algebraic rewrite: for every `z ≠ 0` and every `K : ℝ`,
`sigmaSq z K = halfVarLattice z K / (π / z) = varRG K = 1 / (π · K)`. -/
theorem sigmaSq_eq_inv_pi_mul_K {z : ℕ} (hz : z ≠ 0) (K : ℝ) :
    sigmaSq z K = 1 / (Real.pi * K) := by
  have hzR : (z : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hz
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  unfold sigmaSq halfVarLattice
  by_cases hK : K = 0
  · simp [hK]
  · field_simp

/-- Direct algebraic link `sigmaSq z K = 2 · etaBKT K` (`= varRG K`) for `z ≠ 0`. -/
theorem sigmaSq_eq_two_mul_eta {z : ℕ} (hz : z ≠ 0) (K : ℝ) :
    sigmaSq z K = 2 * etaBKT K := by
  rw [sigmaSq_eq_inv_pi_mul_K hz K]
  exact (full_vs_half_variance_links z K).2

/-- At the imported BKT critical coupling `K_BKT = 2 / π`, `etaBKT K_BKT = 1 / 4`. -/
theorem etaBKT_at_K_BKT : etaBKT Foundation.Rung1.K_BKT = 1 / 4 := by
  unfold etaBKT Foundation.Rung1.K_BKT
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  field_simp
  norm_num

/-- At the imported BKT critical coupling `K_BKT = 2 / π`, `sigmaSq z K_BKT = 1 / 2` for every
`z ≠ 0` (reflecting `varRG K_BKT = 2 · etaBKT K_BKT = 1 / 2`). -/
theorem sigmaSq_at_K_BKT {z : ℕ} (hz : z ≠ 0) :
    sigmaSq z Foundation.Rung1.K_BKT = 1 / 2 := by
  rw [sigmaSq_eq_two_mul_eta hz, etaBKT_at_K_BKT]
  norm_num

/-- At `z = 4` and imported `K = K_BKT = 2 / π`: `halfVarLattice 4 K_BKT = π / 8`,
`fullVarLattice 4 K_BKT = π / 4`, and `varRG K_BKT = 1 / 2`. -/
theorem variance_values_at_diamond_K_BKT :
    halfVarLattice 4 Foundation.Rung1.K_BKT = Real.pi / 8 ∧
    fullVarLattice 4 Foundation.Rung1.K_BKT = Real.pi / 4 ∧
    varRG Foundation.Rung1.K_BKT = 1 / 2 := by
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  unfold halfVarLattice fullVarLattice varRG Foundation.Rung1.K_BKT
  refine ⟨?_, ?_, ?_⟩
  · field_simp; norm_num
  · field_simp; norm_num
  · field_simp

/-- External algebraic selection condition at imported `K_BKT`: `z · etaBKT K_BKT = 1 ↔ z = 4`. -/
theorem z_mul_eta_eq_one_iff_z4 (z : ℕ) :
    (z : ℝ) * etaBKT Foundation.Rung1.K_BKT = 1 ↔ z = 4 := by
  rw [etaBKT_at_K_BKT]
  constructor
  · intro h
    have hR : (z : ℝ) = (4 : ℕ) := by push_cast; linarith
    exact Nat.cast_injective hR
  · rintro rfl
    norm_num

/-- **External algebraic simplex selection condition (`z · η = 1 ↔ d = 3`):**
given the external unit-product ansatz `z · η = 1` for `d`-simplex coordination `z = d + 1` at
the imported BKT coupling `K_BKT = 2 / π` (`etaBKT K_BKT = 1 / 4`), the unique solution is
`d = 3` (`z = 4`). HONEST SCOPE: `z · η = 1` is an external algebraic condition, not derived from
microscopic statistical mechanics here (see `z_mul_varRG_eq_one_iff_d1` below for contrast). -/
theorem z_mul_eta_eq_one_iff_d3 (d : ℕ) :
    ((d + 1 : ℕ) : ℝ) * etaBKT Foundation.Rung1.K_BKT = 1 ↔ d = 3 := by
  rw [z_mul_eta_eq_one_iff_z4 (d + 1)]
  omega

/-- Contrast for full transparency: imposing the analogous unit-product condition on `varRG = 2 η`
instead of `η` selects `d = 1` (`z = 2`), not `d = 3`. -/
theorem z_mul_varRG_eq_one_iff_d1 (d : ℕ) :
    ((d + 1 : ℕ) : ℝ) * varRG Foundation.Rung1.K_BKT = 1 ↔ d = 1 := by
  rw [variance_values_at_diamond_K_BKT.2.2]
  constructor
  · intro h
    have hR : ((d + 1 : ℕ) : ℝ) = (2 : ℕ) := by push_cast at h ⊢; linarith
    have hN : d + 1 = 2 := Nat.cast_injective hR
    omega
  · rintro rfl
    norm_num

/-- Algebraic bridge `K_bulk z K = K / halfVarLattice z K`. -/
theorem K_bulk_eq_div_halfVarLattice (z : ℕ) (K : ℝ) :
    K_bulk z K = K / halfVarLattice z K := by
  unfold K_bulk halfVarLattice
  rw [one_div, div_inv_eq_mul]
  ring

/-- At `z = 4` and imported `K_BKT = 2 / π`: `K_bulk 4 K_BKT = 16 / π²`. -/
theorem K_bulk_eq_sixteen_div_pi_sq :
    K_bulk 4 Foundation.Rung1.K_BKT = 16 / Real.pi ^ 2 := by
  unfold K_bulk Foundation.Rung1.K_BKT
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  field_simp
  norm_num

/-- At `z = 4` and imported `K_BKT = 2 / π`: `K_cross 4 K_BKT = 8 / π²` (`= K_bulk / 2`). -/
theorem K_cross_eq_eight_div_pi_sq :
    K_cross 4 Foundation.Rung1.K_BKT = 8 / Real.pi ^ 2 ∧
    K_cross 4 Foundation.Rung1.K_BKT = K_bulk 4 Foundation.Rung1.K_BKT / 2 := by
  unfold K_cross K_bulk Foundation.Rung1.K_BKT
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  constructor
  · field_simp; norm_num
  · field_simp

end VarianceRatioAndDimensionalUniqueness

/-! ## Part 3 — Genuine `z`-Dimensional `Measure.pi` Star-Graph Von Mises Factorization
(`V = R₀(K)^z`) & 3D Diamond Girth-6 Chair Hexagon (`y₀ = R₀(K)^6`) -/

section StarGraphAndDiamondHexagon

/-- Lebesgue measure restricted to the full phase circle `(0, 2π]`. -/
noncomputable def circleMeasure : MeasureTheory.Measure ℝ :=
  MeasureTheory.volume.restrict (Set.Ioc (0 : ℝ) (2 * Real.pi))

local instance : MeasureTheory.SigmaFinite circleMeasure := by
  unfold circleMeasure
  infer_instance

/-- Product measure on the `z`-dimensional phase torus `(0, 2π]^z` for the `z` leaves of a
coordination-`z` star graph. -/
noncomputable def starCircleMeasure (z : ℕ) : MeasureTheory.Measure (Fin z → ℝ) :=
  MeasureTheory.Measure.pi (fun _ : Fin z => circleMeasure)

/-- **`U(1)` gauge shift invariance & half-period symmetry of circular cosine integrals:**
for ANY continuous function `g : ℝ → ℝ` and ANY central-vertex phase `θ₀ : ℝ`,
`∫₀^{2π} g(cos(θ − θ₀)) dθ = 2 ∫₀^π g(cos θ) dθ`. -/
theorem integral_cos_shift_eq_two_mul_half {g : ℝ → ℝ} (hg : Continuous g) (θ₀ : ℝ) :
    (∫ θ in (0 : ℝ)..(2 * Real.pi), g (Real.cos (θ - θ₀))) =
      2 * ∫ θ in (0 : ℝ)..Real.pi, g (Real.cos θ) := by
  have hper : Function.Periodic (fun θ : ℝ => g (Real.cos θ)) (2 * Real.pi) := by
    intro θ
    simp only [Real.cos_add_two_pi]
  have hshift : (∫ θ in (0 : ℝ)..(2 * Real.pi), g (Real.cos (θ - θ₀))) =
      ∫ θ in (0 : ℝ)..(2 * Real.pi), g (Real.cos θ) := by
    rw [intervalIntegral.integral_comp_sub_right (fun θ => g (Real.cos θ)) θ₀]
    have h1 : (0 : ℝ) - θ₀ = -θ₀ := by ring
    have h2 : 2 * Real.pi - θ₀ = -θ₀ + 2 * Real.pi := by ring
    rw [h1, h2, hper.intervalIntegral_add_eq (-θ₀) 0, zero_add]
  rw [hshift]
  have hc : Continuous (fun θ : ℝ => g (Real.cos θ)) := hg.comp Real.continuous_cos
  have hsplit : (∫ θ in (0 : ℝ)..(2 * Real.pi), g (Real.cos θ)) =
      (∫ θ in (0 : ℝ)..Real.pi, g (Real.cos θ)) +
      (∫ θ in Real.pi..(2 * Real.pi), g (Real.cos θ)) :=
    (intervalIntegral.integral_add_adjacent_intervals
      (hc.intervalIntegrable 0 Real.pi) (hc.intervalIntegrable Real.pi (2 * Real.pi))).symm
  have hsecond : (∫ θ in Real.pi..(2 * Real.pi), g (Real.cos θ)) =
      ∫ θ in (0 : ℝ)..Real.pi, g (Real.cos θ) := by
    have hcomp := intervalIntegral.integral_comp_sub_left (fun θ => g (Real.cos θ))
      (2 * Real.pi) (a := (0 : ℝ)) (b := Real.pi)
    have harg : (fun θ : ℝ => g (Real.cos (2 * Real.pi - θ))) = fun θ => g (Real.cos θ) := by
      funext θ; rw [Real.cos_two_pi_sub]
    rw [harg] at hcomp
    have ha : 2 * Real.pi - Real.pi = Real.pi := by ring
    have hb : 2 * Real.pi - 0 = 2 * Real.pi := by ring
    rw [ha, hb] at hcomp
    exact hcomp.symm
  rw [hsplit, hsecond]
  ring

/-- Full-circle shifted von Mises normalizer equals `2π · I₀(K)` for ANY central phase `θ₀`. -/
theorem circle_von_mises_normalizer (K θ₀ : ℝ) :
    (∫ θ : ℝ, Real.exp (K * Real.cos (θ - θ₀)) ∂circleMeasure) =
      2 * Real.pi * Foundation.Bessel.I0 K := by
  have hle : (0 : ℝ) ≤ 2 * Real.pi := by positivity
  rw [circleMeasure, ← intervalIntegral.integral_of_le hle]
  have h := integral_cos_shift_eq_two_mul_half
    (g := fun u => Real.exp (K * u)) (by fun_prop) θ₀
  rw [h]
  unfold Foundation.Bessel.I0
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  field_simp

/-- Full-circle shifted von Mises cosine integral equals `2π · I₁(K)` for ANY central phase `θ₀`. -/
theorem circle_von_mises_cosine (K θ₀ : ℝ) :
    (∫ θ : ℝ, Real.exp (K * Real.cos (θ - θ₀)) * Real.cos (θ - θ₀) ∂circleMeasure) =
      2 * Real.pi * Foundation.Bessel.I1 K := by
  have hle : (0 : ℝ) ≤ 2 * Real.pi := by positivity
  rw [circleMeasure, ← intervalIntegral.integral_of_le hle]
  have h := integral_cos_shift_eq_two_mul_half
    (g := fun u => Real.exp (K * u) * u) (by fun_prop) θ₀
  rw [h]
  unfold Foundation.Bessel.I1
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  field_simp

/-- **Genuine `z`-dimensional Fubini star-graph partition function:**
integrating the `z`-body Gibbs–Boltzmann weight `exp(K ∑_i cos(φ_i − θ₀))` over the `z`-torus
`(0, 2π]^z` (`starCircleMeasure z`) yields `(2π · I₀(K))^z`, independent of `θ₀`. -/
theorem star_graph_partition_function (z : ℕ) (K θ₀ : ℝ) :
    (∫ φ : Fin z → ℝ, Real.exp (K * ∑ i : Fin z, Real.cos (φ i - θ₀)) ∂(starCircleMeasure z)) =
      (2 * Real.pi * Foundation.Bessel.I0 K) ^ z := by
  have hfun : (fun φ : Fin z → ℝ => Real.exp (K * ∑ i : Fin z, Real.cos (φ i - θ₀))) =
      fun φ : Fin z → ℝ => ∏ i : Fin z, Real.exp (K * Real.cos (φ i - θ₀)) := by
    funext φ; rw [Finset.mul_sum, Real.exp_sum]
  rw [hfun, starCircleMeasure,
    MeasureTheory.integral_fintype_prod_eq_pow (f := fun θ : ℝ => Real.exp (K * Real.cos (θ - θ₀))),
    Fintype.card_fin, circle_von_mises_normalizer]

/-- **Genuine `z`-dimensional Fubini star-graph cosine-product numerator:**
integrating `exp(K ∑_i cos(φ_i − θ₀)) · ∏_i cos(φ_i − θ₀)` over `(0, 2π]^z` yields
`(2π · I₁(K))^z`, independent of `θ₀`. -/
theorem star_graph_numerator_integral (z : ℕ) (K θ₀ : ℝ) :
    (∫ φ : Fin z → ℝ,
        (Real.exp (K * ∑ i : Fin z, Real.cos (φ i - θ₀)) * ∏ i : Fin z, Real.cos (φ i - θ₀))
        ∂(starCircleMeasure z)) =
      (2 * Real.pi * Foundation.Bessel.I1 K) ^ z := by
  have hfun : (fun φ : Fin z → ℝ =>
        Real.exp (K * ∑ i : Fin z, Real.cos (φ i - θ₀)) * ∏ i : Fin z, Real.cos (φ i - θ₀)) =
      fun φ : Fin z → ℝ =>
        ∏ i : Fin z, (Real.exp (K * Real.cos (φ i - θ₀)) * Real.cos (φ i - θ₀)) := by
    funext φ; rw [Finset.mul_sum, Real.exp_sum, ← Finset.prod_mul_distrib]
  rw [hfun, starCircleMeasure,
    MeasureTheory.integral_fintype_prod_eq_pow
      (f := fun θ : ℝ => Real.exp (K * Real.cos (θ - θ₀)) * Real.cos (θ - θ₀)),
    Fintype.card_fin, circle_von_mises_cosine]

/-- **Genuine `z`-dimensional star-graph von Mises expectation (`V = R₀(K)^z`) via Fubini
(`Measure.pi`) and `U(1)` gauge shift invariance:** for ANY coordination `z : ℕ`, coupling
`K : ℝ`, and arbitrary central-vertex phase `θ₀ : ℝ`, the normalized `z`-body Gibbs–Boltzmann
expectation of `∏_i cos(φ_i − θ₀)` on `(0, 2π]^z` equals `R₀(K)^z`. -/
theorem star_graph_von_mises_expectation_pi (z : ℕ) (K θ₀ : ℝ) :
    (∫ φ : Fin z → ℝ,
        (Real.exp (K * ∑ i : Fin z, Real.cos (φ i - θ₀)) * ∏ i : Fin z, Real.cos (φ i - θ₀))
        ∂(starCircleMeasure z)) /
      (∫ φ : Fin z → ℝ, Real.exp (K * ∑ i : Fin z, Real.cos (φ i - θ₀)) ∂(starCircleMeasure z)) =
      (Foundation.Bessel.R0 K) ^ z := by
  rw [star_graph_numerator_integral, star_graph_partition_function, ← div_pow]
  have h2pi : (2 * Real.pi : ℝ) ≠ 0 := by positivity
  rw [mul_div_mul_left _ _ h2pi]
  rfl

/-- Single-bond von Mises cosine expectation `⟨cos θ⟩_K` on `[0, π]`. -/
noncomputable def vonMisesBondExpectation (K : ℝ) : ℝ :=
  (∫ θ in (0 : ℝ)..Real.pi, Real.exp (K * Real.cos θ) * Real.cos θ) /
    (∫ θ in (0 : ℝ)..Real.pi, Real.exp (K * Real.cos θ))

/-- The single-bond von Mises cosine expectation equals `Foundation.Bessel.R0 K = I₁(K) / I₀(K)`. -/
theorem vonMisesBondExpectation_eq_R0 (K : ℝ) :
    vonMisesBondExpectation K = Foundation.Bessel.R0 K := by
  unfold vonMisesBondExpectation Foundation.Bessel.R0 Foundation.Bessel.I1 Foundation.Bessel.I0
  have hc : (1 / Real.pi : ℝ) ≠ 0 := one_div_ne_zero Real.pi_ne_zero
  rw [mul_div_mul_left _ _ hc]

/-- Product-of-expectations form (`∏ _i : Fin z, ⟨cos θ⟩_K = R₀(K)^z`), matching the genuine
`z`-dimensional `Measure.pi` expectation `star_graph_von_mises_expectation_pi`. -/
theorem star_graph_von_mises_expectation (z : ℕ) (K : ℝ) :
    (∏ _i : Fin z,
      (∫ θ in (0 : ℝ)..Real.pi, Real.exp (K * Real.cos θ) * Real.cos θ) /
        (∫ θ in (0 : ℝ)..Real.pi, Real.exp (K * Real.cos θ))) =
      (Foundation.Bessel.R0 K) ^ z := by
  have hsingle :
      (∫ θ in (0 : ℝ)..Real.pi, Real.exp (K * Real.cos θ) * Real.cos θ) /
        (∫ θ in (0 : ℝ)..Real.pi, Real.exp (K * Real.cos θ)) =
      Foundation.Bessel.R0 K := vonMisesBondExpectation_eq_R0 K
  simp only [hsingle, Finset.prod_const, Finset.card_univ, Fintype.card_fin]

/-- Explicit `z = 4` link from the genuine 4-dimensional `Measure.pi` star-graph expectation at
imported `K_BKT = 2 / π` (for any central phase `θ₀ : ℝ`) to
`Foundation.Bessel.inv_R0_pow4_skeleton` (`118.1 < 1 / R₀(2/π)⁴ < 118.6`). -/
theorem star_graph_diamond_skeleton_bound (θ₀ : ℝ) :
    (118.1 : ℝ) <
      1 / ((∫ φ : Fin 4 → ℝ,
          (Real.exp (Foundation.Rung1.K_BKT * ∑ i : Fin 4, Real.cos (φ i - θ₀)) *
            ∏ i : Fin 4, Real.cos (φ i - θ₀)) ∂(starCircleMeasure 4)) /
        (∫ φ : Fin 4 → ℝ,
          Real.exp (Foundation.Rung1.K_BKT * ∑ i : Fin 4, Real.cos (φ i - θ₀))
          ∂(starCircleMeasure 4))) ∧
    1 / ((∫ φ : Fin 4 → ℝ,
          (Real.exp (Foundation.Rung1.K_BKT * ∑ i : Fin 4, Real.cos (φ i - θ₀)) *
            ∏ i : Fin 4, Real.cos (φ i - θ₀)) ∂(starCircleMeasure 4)) /
        (∫ φ : Fin 4 → ℝ,
          Real.exp (Foundation.Rung1.K_BKT * ∑ i : Fin 4, Real.cos (φ i - θ₀))
          ∂(starCircleMeasure 4))) < 118.6 := by
  rw [star_graph_von_mises_expectation_pi 4 Foundation.Rung1.K_BKT θ₀]
  exact Foundation.Bessel.inv_R0_pow4_skeleton

/-! ### Exact 3D Diamond Girth-6 Chair Hexagon Geometry & Combinatorics (`Foundation.Rung2.δ`)

SCOPE PRECISION: walks on the bipartite 3D diamond crystal are represented here as alternating
`A`-rooted bond coordinate sums (`+δ_{a₀} − δ_{b₀} + δ_{a₁} − …`), and `y₀ = R₀(2/π)⁶` below is
the 6-bond single-hexagon character weight (this module certifies the exact girth-6 geometry,
combinatorics, and character-weight interval bounds without deriving the full interacting high-`T`
loop expansion). -/

/-- Real-valued tetrahedral diamond bond vectors `δ_a ∈ ℝ³`, casting `Foundation.Rung2.δ`. -/
def diamondBondR (a : Fin 4) (μ : Fin 3) : ℝ := (Foundation.Rung2.δ a μ : ℝ)

theorem diamondBondR_eq_cast (a : Fin 4) (μ : Fin 3) :
    diamondBondR a μ = (Foundation.Rung2.δ a μ : ℝ) := rfl

/-- Exact tetrahedral dot-product indicator identity: `δ_u · δ_x = 4 · 1_{u = x} − 1`. -/
theorem diamond_dot_indicator (u x : Fin 4) :
    (∑ μ : Fin 3, Foundation.Rung2.δ u μ * Foundation.Rung2.δ x μ) =
      (if u = x then (4 : ℤ) else 0) - 1 := by
  by_cases h : u = x
  · subst h
    simpa using Foundation.Rung2.diamond_normSq u
  · simp only [h, ↓reduceIte, zero_sub]
    exact Foundation.Rung2.diamond_dot_offdiag u x h

/-- **Exact bond-sum multiplicity identity on 3D diamond:** for ANY `k : ℕ`, ANY `k`-tuple of bond
indices `a : Fin k → Fin 4`, and ANY `x : Fin 4`,
`(∑_{i : Fin k} δ_{a_i}) · δ_x = 4 · #{i | a_i = x} − k`. -/
theorem diamond_sum_dot_eq_count {k : ℕ} (a : Fin k → Fin 4) (x : Fin 4) :
    (∑ μ : Fin 3, (∑ i : Fin k, Foundation.Rung2.δ (a i) μ) * Foundation.Rung2.δ x μ) =
      4 * ((Finset.univ.filter (fun i : Fin k => a i = x)).card : ℤ) - (k : ℤ) := by
  have hswap :
      (∑ μ : Fin 3, (∑ i : Fin k, Foundation.Rung2.δ (a i) μ) * Foundation.Rung2.δ x μ) =
        ∑ i : Fin k, ∑ μ : Fin 3, Foundation.Rung2.δ (a i) μ * Foundation.Rung2.δ x μ := by
    simp_rw [Finset.sum_mul]
    exact Finset.sum_comm
  rw [hswap]
  simp_rw [diamond_dot_indicator]
  rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
    mul_one, Finset.sum_ite, Finset.sum_const, Finset.sum_const_zero, add_zero, nsmul_eq_mul,
    mul_comm _ (4 : ℤ)]

/-- **Equal-length diamond bond sums determine the bond multiset uniquely:**
`∑_{i : Fin k} δ_{a_i} = ∑_{i : Fin k} δ_{b_i}` implies every bond type `x : Fin 4` appears with
the exact same multiplicity in `a` and in `b`. -/
theorem diamond_sum_eq_implies_count_eq {k : ℕ} (a b : Fin k → Fin 4)
    (h : ∀ μ : Fin 3, ∑ i : Fin k, Foundation.Rung2.δ (a i) μ =
      ∑ i : Fin k, Foundation.Rung2.δ (b i) μ) :
    ∀ x : Fin 4,
      (Finset.univ.filter (fun i : Fin k => a i = x)).card =
      (Finset.univ.filter (fun i : Fin k => b i = x)).card := by
  intro x
  have hdot :
      (∑ μ : Fin 3, (∑ i : Fin k, Foundation.Rung2.δ (a i) μ) * Foundation.Rung2.δ x μ) =
      (∑ μ : Fin 3, (∑ i : Fin k, Foundation.Rung2.δ (b i) μ) * Foundation.Rung2.δ x μ) := by
    refine Finset.sum_congr rfl fun μ _ => ?_
    rw [h μ]
  rw [diamond_sum_dot_eq_count a x, diamond_sum_dot_eq_count b x] at hdot
  omega

/-- Every coordinate of every diamond bond vector `δ_a` is odd (`∈ {-1, +1}`). -/
theorem diamond_bond_odd (a : Fin 4) (μ : Fin 3) : Odd (Foundation.Rung2.δ a μ) := by
  fin_cases a <;> fin_cases μ <;> decide

/-- **No odd-length closed walks in 3D diamond (bipartiteness):** an alternating sum of `2m + 1`
bond vectors is never zero (every coordinate is odd). Specialized here to lengths 1, 3, 5. -/
theorem diamond_no_closed_walk_odd (a : Fin 4) :
    ¬ (∀ μ : Fin 3, diamondBondR a μ = 0) := by
  intro h
  have h0 : (Foundation.Rung2.δ a 0 : ℝ) = 0 := h 0
  have hZ : Foundation.Rung2.δ a 0 = 0 := Int.cast_eq_zero.mp h0
  have hodd := diamond_bond_odd a 0
  rw [hZ] at hodd
  exact (by decide : ¬ Odd (0 : ℤ)) hodd

theorem diamond_no_closed_walk_3 (a b c : Fin 4) :
    ¬ (∀ μ : Fin 3, diamondBondR a μ - diamondBondR b μ + diamondBondR c μ = 0) := by
  intro h
  have h0 : ((Foundation.Rung2.δ a 0 - Foundation.Rung2.δ b 0 + Foundation.Rung2.δ c 0 : ℤ) : ℝ) = 0 := by
    push_cast; exact h 0
  have hZ : Foundation.Rung2.δ a 0 - Foundation.Rung2.δ b 0 + Foundation.Rung2.δ c 0 = 0 :=
    Int.cast_eq_zero.mp h0
  obtain ⟨ka, hka⟩ := diamond_bond_odd a 0
  obtain ⟨kb, hkb⟩ := diamond_bond_odd b 0
  obtain ⟨kc, hkc⟩ := diamond_bond_odd c 0
  omega

theorem diamond_no_closed_walk_5 (a b c d e : Fin 4) :
    ¬ (∀ μ : Fin 3,
      diamondBondR a μ - diamondBondR b μ + diamondBondR c μ -
        diamondBondR d μ + diamondBondR e μ = 0) := by
  intro h
  have h0 : ((Foundation.Rung2.δ a 0 - Foundation.Rung2.δ b 0 + Foundation.Rung2.δ c 0 -
      Foundation.Rung2.δ d 0 + Foundation.Rung2.δ e 0 : ℤ) : ℝ) = 0 := by
    push_cast; exact h 0
  have hZ : Foundation.Rung2.δ a 0 - Foundation.Rung2.δ b 0 + Foundation.Rung2.δ c 0 -
      Foundation.Rung2.δ d 0 + Foundation.Rung2.δ e 0 = 0 :=
    Int.cast_eq_zero.mp h0
  obtain ⟨ka, hka⟩ := diamond_bond_odd a 0
  obtain ⟨kb, hkb⟩ := diamond_bond_odd b 0
  obtain ⟨kc, hkc⟩ := diamond_bond_odd c 0
  obtain ⟨kd, hkd⟩ := diamond_bond_odd d 0
  obtain ⟨ke, hke⟩ := diamond_bond_odd e 0
  omega

/-- **No non-backtracking closed walk of length 2:** `δ_a − δ_b = 0 → a = b`. -/
theorem diamond_no_closed_walk_2 {a b : Fin 4}
    (h : ∀ μ : Fin 3, diamondBondR a μ - diamondBondR b μ = 0) : a = b := by
  have hZ : ∀ μ : Fin 3, Foundation.Rung2.δ a μ = Foundation.Rung2.δ b μ := by
    intro μ
    have hR : (Foundation.Rung2.δ a μ : ℝ) = (Foundation.Rung2.δ b μ : ℝ) :=
      sub_eq_zero.mp (h μ)
    exact Int.cast_injective hR
  have hcnt := diamond_sum_eq_implies_count_eq (k := 1) (fun _ => a) (fun _ => b)
    (fun μ => by simpa using hZ μ) a
  have hpos : 0 < (Finset.univ.filter (fun _ : Fin 1 => b = a)).card := by
    rw [← hcnt]
    simp
  obtain ⟨_, hi⟩ := Finset.card_pos.mp hpos
  exact (Finset.mem_filter.mp hi).2.symm

/-- **No non-backtracking closed walk of length 4 (3D diamond has girth ≥ 6):**
`δ_a − δ_b + δ_c − δ_d = 0` with `a ≠ b`, `b ≠ c`, `c ≠ d`, `d ≠ a` is impossible. -/
theorem diamond_no_closed_walk_4 {a b c d : Fin 4}
    (h : ∀ μ : Fin 3,
      diamondBondR a μ - diamondBondR b μ + diamondBondR c μ - diamondBondR d μ = 0)
    (hab : a ≠ b) (_hbc : b ≠ c) (_hcd : c ≠ d) (hda : d ≠ a) : False := by
  have hZ : ∀ μ : Fin 3,
      Foundation.Rung2.δ a μ + Foundation.Rung2.δ c μ =
      Foundation.Rung2.δ b μ + Foundation.Rung2.δ d μ := by
    intro μ
    have hR : (Foundation.Rung2.δ a μ : ℝ) + (Foundation.Rung2.δ c μ : ℝ) =
        (Foundation.Rung2.δ b μ : ℝ) + (Foundation.Rung2.δ d μ : ℝ) := by
      have hμ := h μ
      unfold diamondBondR at hμ
      linarith
    exact Int.cast_injective (by push_cast; exact hR)
  have hcnt := diamond_sum_eq_implies_count_eq (k := 2) ![a, c] ![b, d]
    (fun μ => by simpa [Fin.sum_univ_two] using hZ μ) a
  have hpos : 0 < (Finset.univ.filter (fun i : Fin 2 => (![b, d] : Fin 2 → Fin 4) i = a)).card := by
    rw [← hcnt]
    exact Finset.card_pos.mpr ⟨(0 : Fin 2), by simp⟩
  obtain ⟨i, hi⟩ := Finset.card_pos.mp hpos
  have heq : (![b, d] : Fin 2 → Fin 4) i = a := (Finset.mem_filter.mp hi).2
  fin_cases i
  · exact hab heq.symm
  · exact hda heq

/-- **Complete classification of ALL non-backtracking closed 6-bond walks in 3D diamond:**
every closed alternating 6-bond walk `+δ_{a₀} − δ_{b₀} + δ_{a₁} − δ_{b₁} + δ_{a₂} − δ_{b₂} = 0`
without backtracking MUST be a chair hexagon `b₁ = a₀, a₂ = b₀, b₂ = a₁` generated by three
pairwise distinct bond directions `(a₀, b₀, a₁)`. -/
theorem diamond_closed_walk_6_classification {a₀ b₀ a₁ b₁ a₂ b₂ : Fin 4}
    (h : ∀ μ : Fin 3,
      diamondBondR a₀ μ - diamondBondR b₀ μ + diamondBondR a₁ μ -
        diamondBondR b₁ μ + diamondBondR a₂ μ - diamondBondR b₂ μ = 0)
    (h0 : a₀ ≠ b₀) (h1 : b₀ ≠ a₁) (h2 : a₁ ≠ b₁)
    (h3 : b₁ ≠ a₂) (h4 : a₂ ≠ b₂) (h5 : b₂ ≠ a₀) :
    a₀ ≠ b₀ ∧ b₀ ≠ a₁ ∧ a₁ ≠ a₀ ∧ b₁ = a₀ ∧ a₂ = b₀ ∧ b₂ = a₁ := by
  have hZ : ∀ μ : Fin 3,
      Foundation.Rung2.δ a₀ μ + Foundation.Rung2.δ a₁ μ + Foundation.Rung2.δ a₂ μ =
      Foundation.Rung2.δ b₀ μ + Foundation.Rung2.δ b₁ μ + Foundation.Rung2.δ b₂ μ := by
    intro μ
    have hR : (Foundation.Rung2.δ a₀ μ : ℝ) + (Foundation.Rung2.δ a₁ μ : ℝ) +
          (Foundation.Rung2.δ a₂ μ : ℝ) =
        (Foundation.Rung2.δ b₀ μ : ℝ) + (Foundation.Rung2.δ b₁ μ : ℝ) +
          (Foundation.Rung2.δ b₂ μ : ℝ) := by
      have hμ := h μ
      unfold diamondBondR at hμ
      linarith
    exact Int.cast_injective (by push_cast; exact hR)
  have hcnt := diamond_sum_eq_implies_count_eq (k := 3) ![a₀, a₁, a₂] ![b₀, b₁, b₂]
    (fun μ => by simpa [Fin.sum_univ_three] using hZ μ)
  -- Helper: any bond type x appearing in `a` must appear in `b` (and vice versa)
  have hmem_b : ∀ x : Fin 4, (x = a₀ ∨ x = a₁ ∨ x = a₂) → (x = b₀ ∨ x = b₁ ∨ x = b₂) := by
    intro x hx
    have hpos : 0 < (Finset.univ.filter (fun i : Fin 3 => (![b₀, b₁, b₂] : Fin 3 → Fin 4) i = x)).card := by
      rw [← hcnt x]
      rcases hx with rfl | rfl | rfl
      · exact Finset.card_pos.mpr ⟨(0 : Fin 3), by simp⟩
      · exact Finset.card_pos.mpr ⟨(1 : Fin 3), by simp⟩
      · exact Finset.card_pos.mpr ⟨(2 : Fin 3), by simp⟩
    obtain ⟨i, hi⟩ := Finset.card_pos.mp hpos
    have heq : (![b₀, b₁, b₂] : Fin 3 → Fin 4) i = x := (Finset.mem_filter.mp hi).2
    fin_cases i
    · exact Or.inl heq.symm
    · exact Or.inr (Or.inl heq.symm)
    · exact Or.inr (Or.inr heq.symm)
  have hmem_a : ∀ x : Fin 4, (x = b₀ ∨ x = b₁ ∨ x = b₂) → (x = a₀ ∨ x = a₁ ∨ x = a₂) := by
    intro x hx
    have hpos : 0 < (Finset.univ.filter (fun i : Fin 3 => (![a₀, a₁, a₂] : Fin 3 → Fin 4) i = x)).card := by
      rw [hcnt x]
      rcases hx with rfl | rfl | rfl
      · exact Finset.card_pos.mpr ⟨(0 : Fin 3), by simp⟩
      · exact Finset.card_pos.mpr ⟨(1 : Fin 3), by simp⟩
      · exact Finset.card_pos.mpr ⟨(2 : Fin 3), by simp⟩
    obtain ⟨i, hi⟩ := Finset.card_pos.mp hpos
    have heq : (![a₀, a₁, a₂] : Fin 3 → Fin 4) i = x := (Finset.mem_filter.mp hi).2
    fin_cases i
    · exact Or.inl heq.symm
    · exact Or.inr (Or.inl heq.symm)
    · exact Or.inr (Or.inr heq.symm)
  -- `a₀ ∈ {b₀, b₁, b₂}` with `a₀ ≠ b₀` and `a₀ ≠ b₂` forces `b₁ = a₀`
  have hb1 : b₁ = a₀ := by
    rcases hmem_b a₀ (Or.inl rfl) with heq | heq | heq
    · exact absurd heq h0
    · exact heq.symm
    · exact absurd heq.symm h5
  -- `b₀ ∈ {a₀, a₁, a₂}` with `b₀ ≠ a₀` and `b₀ ≠ a₁` forces `a₂ = b₀`
  have ha2 : a₂ = b₀ := by
    rcases hmem_a b₀ (Or.inl rfl) with heq | heq | heq
    · exact absurd heq.symm h0
    · exact absurd heq h1
    · exact heq.symm
  -- `a₁ ∈ {b₀, b₁, b₂}` with `a₁ ≠ b₀` and `a₁ ≠ b₁` forces `b₂ = a₁`
  have hb2 : b₂ = a₁ := by
    rcases hmem_b a₁ (Or.inr (Or.inl rfl)) with heq | heq | heq
    · exact absurd heq.symm h1
    · exact absurd heq h2
    · exact heq.symm
  have ha1a0 : a₁ ≠ a₀ := by
    rw [← hb1]; exact h2
  exact ⟨h0, h1, ha1a0, hb1, ha2, hb2⟩

/-- The 6 visited integer lattice sites of the chair hexagon `+δ_a − δ_b + δ_c − δ_a + δ_b − δ_c`
starting at the origin `0` (even indices = sublattice `A`, odd indices = sublattice `B`). -/
def chairHexVertexZ (a b c : Fin 4) : Fin 6 → Fin 3 → ℤ
  | 0 => fun _ => 0
  | 1 => fun μ => Foundation.Rung2.δ a μ
  | 2 => fun μ => Foundation.Rung2.δ a μ - Foundation.Rung2.δ b μ
  | 3 => fun μ => Foundation.Rung2.δ a μ - Foundation.Rung2.δ b μ + Foundation.Rung2.δ c μ
  | 4 => fun μ => Foundation.Rung2.δ c μ - Foundation.Rung2.δ b μ
  | 5 => fun μ => Foundation.Rung2.δ c μ

/-- Real-coordinate version of the 6 visited lattice sites of the chair hexagon. -/
def chairHexVertexR (a b c : Fin 4) (k : Fin 6) (μ : Fin 3) : ℝ :=
  (chairHexVertexZ a b c k μ : ℝ)

/-- Every chair hexagon closes exactly (`+δ_a − δ_b + δ_c − δ_a + δ_b − δ_c = 0`) and each
consecutive step along `k = 0, 1, 2, 3, 4, 5` is a genuine nearest-neighbor tetrahedral bond
`±δ_a, ±δ_b, ±δ_c`. -/
theorem chairHex_closure_and_steps (a b c : Fin 4) :
    (∀ μ : Fin 3,
      diamondBondR a μ - diamondBondR b μ + diamondBondR c μ -
        diamondBondR a μ + diamondBondR b μ - diamondBondR c μ = 0) ∧
    (∀ μ : Fin 3, chairHexVertexR a b c 1 μ - chairHexVertexR a b c 0 μ = diamondBondR a μ) ∧
    (∀ μ : Fin 3, chairHexVertexR a b c 2 μ - chairHexVertexR a b c 1 μ = -diamondBondR b μ) ∧
    (∀ μ : Fin 3, chairHexVertexR a b c 3 μ - chairHexVertexR a b c 2 μ = diamondBondR c μ) ∧
    (∀ μ : Fin 3, chairHexVertexR a b c 4 μ - chairHexVertexR a b c 3 μ = -diamondBondR a μ) ∧
    (∀ μ : Fin 3, chairHexVertexR a b c 5 μ - chairHexVertexR a b c 4 μ = diamondBondR b μ) ∧
    (∀ μ : Fin 3, chairHexVertexR a b c 0 μ - chairHexVertexR a b c 5 μ = -diamondBondR c μ) := by
  refine ⟨fun μ => by ring, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    (intro μ; simp [chairHexVertexR, chairHexVertexZ, diamondBondR]; try ring)

/-- **Pairwise distinctness of all 6 chair-hexagon vertices:** for EVERY triple of pairwise
distinct bond directions `(a, b, c : Fin 4)`, all 6 visited lattice sites `(v₀, v₁, v₂, v₃, v₄, v₅)`
are pairwise distinct (a genuine simple 6-cycle in 3D diamond). -/
theorem chairHexVertexZ_injective {a b c : Fin 4}
    (hab : a ≠ b) (hbc : b ≠ c) (hca : c ≠ a) :
    Function.Injective (chairHexVertexZ a b c) := by
  have hδinj : Function.Injective Foundation.Rung2.δ := by
    intro u v huv
    exact diamond_no_closed_walk_2 (fun μ => by
      simp [diamondBondR, congrFun huv μ])
  have hAB : ∀ x y : Fin 3 → ℤ,
      Even (x 0) → Odd (y 0) → x ≠ y := by
    intro x y hx hy hxy
    rw [hxy] at hx
    exact (Int.not_even_iff_odd.mpr hy) hx
  have hEven0 : Even (chairHexVertexZ a b c 0 0) := ⟨0, by simp [chairHexVertexZ]⟩
  have hOdd1 : Odd (chairHexVertexZ a b c 1 0) := diamond_bond_odd a 0
  have hEven2 : Even (chairHexVertexZ a b c 2 0) := by
    obtain ⟨ka, hka⟩ := diamond_bond_odd a 0
    obtain ⟨kb, hkb⟩ := diamond_bond_odd b 0
    exact ⟨ka - kb, by simp [chairHexVertexZ, hka, hkb]; ring⟩
  have hOdd3 : Odd (chairHexVertexZ a b c 3 0) := by
    obtain ⟨ka, hka⟩ := diamond_bond_odd a 0
    obtain ⟨kb, hkb⟩ := diamond_bond_odd b 0
    obtain ⟨kc, hkc⟩ := diamond_bond_odd c 0
    exact ⟨ka - kb + kc, by simp [chairHexVertexZ, hka, hkb, hkc]; ring⟩
  have hEven4 : Even (chairHexVertexZ a b c 4 0) := by
    obtain ⟨kc, hkc⟩ := diamond_bond_odd c 0
    obtain ⟨kb, hkb⟩ := diamond_bond_odd b 0
    exact ⟨kc - kb, by simp [chairHexVertexZ, hkc, hkb]; ring⟩
  have hOdd5 : Odd (chairHexVertexZ a b c 5 0) := diamond_bond_odd c 0
  intro i j hij
  fin_cases i <;> fin_cases j <;> try rfl
  -- A vs B pairs (18 cases eliminated immediately by parity)
  · exact absurd hij (hAB _ _ hEven0 hOdd1)
  · -- 0 vs 2: 0 = δ_a - δ_b ⇒ a = b
    exfalso; apply hab; apply hδinj; funext μ
    have hμ := congrFun hij μ; simp [chairHexVertexZ] at hμ; linarith
  · exact absurd hij (hAB _ _ hEven0 hOdd3)
  · -- 0 vs 4: 0 = δ_c - δ_b ⇒ b = c
    exfalso; apply hbc; apply hδinj; funext μ
    have hμ := congrFun hij μ; simp [chairHexVertexZ] at hμ; linarith
  · exact absurd hij (hAB _ _ hEven0 hOdd5)
  · exact absurd hij.symm (hAB _ _ hEven0 hOdd1)
  · exact absurd hij.symm (hAB _ _ hEven2 hOdd1)
  · -- 1 vs 3: δ_a = δ_a - δ_b + δ_c ⇒ b = c
    exfalso; apply hbc; apply hδinj; funext μ
    have hμ := congrFun hij μ; simp [chairHexVertexZ] at hμ; linarith
  · exact absurd hij.symm (hAB _ _ hEven4 hOdd1)
  · -- 1 vs 5: δ_a = δ_c ⇒ c = a
    exfalso; apply hca; exact (hδinj hij).symm
  · -- 2 vs 0
    exfalso; apply hab; apply hδinj; funext μ
    have hμ := congrFun hij μ; simp [chairHexVertexZ] at hμ; linarith
  · exact absurd hij (hAB _ _ hEven2 hOdd1)
  · exact absurd hij (hAB _ _ hEven2 hOdd3)
  · -- 2 vs 4: δ_a - δ_b = δ_c - δ_b ⇒ c = a
    exfalso; apply hca; apply hδinj; funext μ
    have hμ := congrFun hij μ; simp [chairHexVertexZ] at hμ; linarith
  · exact absurd hij (hAB _ _ hEven2 hOdd5)
  · exact absurd hij.symm (hAB _ _ hEven0 hOdd3)
  · -- 3 vs 1
    exfalso; apply hbc; apply hδinj; funext μ
    have hμ := congrFun hij μ; simp [chairHexVertexZ] at hμ; linarith
  · exact absurd hij.symm (hAB _ _ hEven2 hOdd3)
  · exact absurd hij.symm (hAB _ _ hEven4 hOdd3)
  · -- 3 vs 5: δ_a - δ_b + δ_c = δ_c ⇒ a = b
    exfalso; apply hab; apply hδinj; funext μ
    have hμ := congrFun hij μ; simp [chairHexVertexZ] at hμ; linarith
  · -- 4 vs 0
    exfalso; apply hbc; apply hδinj; funext μ
    have hμ := congrFun hij μ; simp [chairHexVertexZ] at hμ; linarith
  · exact absurd hij (hAB _ _ hEven4 hOdd1)
  · -- 4 vs 2
    exfalso; apply hca; apply hδinj; funext μ
    have hμ := congrFun hij μ; simp [chairHexVertexZ] at hμ; linarith
  · exact absurd hij (hAB _ _ hEven4 hOdd3)
  · exact absurd hij (hAB _ _ hEven4 hOdd5)
  · exact absurd hij.symm (hAB _ _ hEven0 hOdd5)
  · -- 5 vs 1
    exfalso; apply hca; exact hδinj hij
  · exact absurd hij.symm (hAB _ _ hEven2 hOdd5)
  · -- 5 vs 3
    exfalso; apply hab; apply hδinj; funext μ
    have hμ := congrFun hij μ; simp [chairHexVertexZ] at hμ; linarith
  · exact absurd hij.symm (hAB _ _ hEven4 hOdd5)

/-- Real-coordinate pairwise distinctness of all 6 chair-hexagon vertices (and explicit
specialization to `(0, 1, 2)`). -/
theorem chairHexVertexR_injective {a b c : Fin 4}
    (hab : a ≠ b) (hbc : b ≠ c) (hca : c ≠ a) :
    Function.Injective (chairHexVertexR a b c) := by
  intro i j hij
  apply chairHexVertexZ_injective hab hbc hca
  funext μ
  exact Int.cast_injective (congrFun hij μ)

/-- Explicit witness: the canonical `(0, 1, 2)` chair hexagon `+δ_0 − δ_1 + δ_2 − δ_0 + δ_1 − δ_2 = 0`
has 6 pairwise distinct vertices in `ℝ³` and sits puckered between two parallel `{111}` planes
(`v · δ_3 = 0` on A-sites `0, 2, 4` and `v · δ_3 = -1` on B-sites `1, 3, 5`). -/
theorem chairHex_012_witness :
    (∀ μ : Fin 3,
      diamondBondR 0 μ - diamondBondR 1 μ + diamondBondR 2 μ -
        diamondBondR 0 μ + diamondBondR 1 μ - diamondBondR 2 μ = 0) ∧
    Function.Injective (chairHexVertexR 0 1 2) ∧
    (∀ k : Fin 6,
      (∑ μ : Fin 3, chairHexVertexZ 0 1 2 k μ * Foundation.Rung2.δ 3 μ) =
        if k.1 % 2 = 0 then 0 else -1) := by
  refine ⟨fun μ => by ring,
    chairHexVertexR_injective (by decide) (by decide) (by decide), ?_⟩
  intro k
  fin_cases k <;> decide

/-- All `24` oriented chair-hexagon triples `(a, b, c) ∈ (Fin 4)³` (pairwise distinct). -/
def orientedChairHexagons : Finset (Fin 4 × Fin 4 × Fin 4) :=
  Finset.univ.filter fun t => t.1 ≠ t.2.1 ∧ t.2.1 ≠ t.2.2 ∧ t.2.2 ≠ t.1

/-- Canonical `12` unoriented chair-hexagon triples `(a, b, c)` incident to the origin, with
canonical orientation `a < c` (so `{a, c}` is the unordered pair of the 2 incident bonds at `0`,
`C(4, 2) = 6` choices, and `b ∉ {a, c}` is the 3rd bond, `2` choices: `6 × 2 = 12`). -/
def unorientedChairHexagons : Finset (Fin 4 × Fin 4 × Fin 4) :=
  Finset.univ.filter fun t => t.1 < t.2.2 ∧ t.2.1 ≠ t.1 ∧ t.2.1 ≠ t.2.2

/-- Canonical unoriented chair hexagons containing a fixed incident bond `a : Fin 4` at `0`. -/
def chairHexagonsThroughBond (a : Fin 4) : Finset (Fin 4 × Fin 4 × Fin 4) :=
  unorientedChairHexagons.filter fun t => t.1 = a ∨ t.2.2 = a

/-- The 6-vertex set (in `ℤ³`) visited by the chair hexagon `(a, b, c)`. -/
def chairHexVertexSet (t : Fin 4 × Fin 4 × Fin 4) : Finset (Fin 3 → ℤ) :=
  Finset.univ.image (chairHexVertexZ t.1 t.2.1 t.2.2)

/-- Reversing the traversal orientation `(a, b, c) ↦ (c, b, a)` visits the exact same 6-vertex set. -/
theorem chairHex_reversal_same_vertex_set (a b c : Fin 4) :
    chairHexVertexSet (a, b, c) = chairHexVertexSet (c, b, a) := by
  ext v
  simp only [chairHexVertexSet, Finset.mem_image, Finset.mem_univ, true_and]
  constructor
  · rintro ⟨k, rfl⟩
    fin_cases k
    · exact ⟨0, rfl⟩
    · exact ⟨5, rfl⟩
    · exact ⟨4, rfl⟩
    · exact ⟨3, by funext μ; simp [chairHexVertexZ]; ring⟩
    · exact ⟨2, rfl⟩
    · exact ⟨1, rfl⟩
  · rintro ⟨k, rfl⟩
    fin_cases k
    · exact ⟨0, rfl⟩
    · exact ⟨5, rfl⟩
    · exact ⟨4, rfl⟩
    · exact ⟨3, by funext μ; simp [chairHexVertexZ]; ring⟩
    · exact ⟨2, rfl⟩
    · exact ⟨1, rfl⟩

/-- **Exact chair-hexagon combinatorics on 3D diamond:**
- `24` oriented chair hexagons incident to any vertex;
- `12` distinct unoriented chair hexagons incident to any vertex (`6 × 2 = 12`), with ALL `12`
  yielding pairwise distinct 6-vertex sets in `ℤ³`;
- `6` distinct unoriented chair hexagons containing any fixed bond `a : Fin 4` (`3 × 2 = 6`). -/
theorem diamond_chair_hexagon_combinatorics :
    orientedChairHexagons.card = 24 ∧
    unorientedChairHexagons.card = 12 ∧
    (∀ a : Fin 4, (chairHexagonsThroughBond a).card = 6) ∧
    (∀ t₁ ∈ unorientedChairHexagons, ∀ t₂ ∈ unorientedChairHexagons,
      chairHexVertexSet t₁ = chairHexVertexSet t₂ → t₁ = t₂) := by
  refine ⟨by decide, by decide, by decide, ?_⟩
  -- Each of the 12 canonical triples has a unique 6-vertex set in ℤ³:
  -- v₁ = δ_a and v₅ = δ_c are the only two vertices of squared norm 3 in the 6-vertex set
  -- (v₀ has norm² = 0, v₂,v₄ have norm² = 8, v₃ has norm² = 11), which uniquely recovers {a, c},
  -- hence (a, c) since a < c, and v₃ = δ_a - δ_b + δ_c then uniquely recovers b!
  intro t₁ ht₁ t₂ ht₂ hset
  rcases t₁ with ⟨a₁, b₁, c₁⟩
  rcases t₂ with ⟨a₂, b₂, c₂⟩
  have h1 := (Finset.mem_filter.mp ht₁).2
  have h2 := (Finset.mem_filter.mp ht₂).2
  -- Helper: check squared norm of each vertex
  have hnorm : ∀ (a b c : Fin 4), a ≠ b → b ≠ c → c ≠ a → ∀ k : Fin 6,
      (∑ μ : Fin 3, chairHexVertexZ a b c k μ ^ 2) = 3 ↔ (k = 1 ∨ k = 5) := by
    intro a b c hab hbc hca k
    fin_cases a <;> fin_cases b <;> fin_cases c <;>
      first | contradiction | (fin_cases k <;> decide)
  have hδinj : Function.Injective Foundation.Rung2.δ := fun u v huv =>
    diamond_no_closed_walk_2 fun μ => by simp [diamondBondR, congrFun huv μ]
  -- Extract `{a₁, c₁} = {a₂, c₂}` from norm² = 3 vertices
  have hmem_ac : ∀ x : Fin 4, (x = a₁ ∨ x = c₁) → (x = a₂ ∨ x = c₂) := by
    intro x hx
    have hv_mem : Foundation.Rung2.δ x ∈ chairHexVertexSet (a₁, b₁, c₁) := by
      rw [chairHexVertexSet, Finset.mem_image]
      rcases hx with rfl | rfl
      · exact ⟨1, Finset.mem_univ _, rfl⟩
      · exact ⟨5, Finset.mem_univ _, rfl⟩
    rw [hset, chairHexVertexSet, Finset.mem_image] at hv_mem
    obtain ⟨k, _, hk⟩ := hv_mem
    have hns : (∑ μ : Fin 3, chairHexVertexZ a₂ b₂ c₂ k μ ^ 2) = 3 := by
      have : ∀ μ, chairHexVertexZ a₂ b₂ c₂ k μ ^ 2 =
          Foundation.Rung2.δ x μ * Foundation.Rung2.δ x μ := by
        intro μ; rw [congrFun hk μ, sq]
      simp_rw [this]
      exact Foundation.Rung2.diamond_normSq x
    have hk15 := (hnorm a₂ b₂ c₂ h2.2.1.symm h2.2.2 (ne_of_gt h2.1) k).mp hns
    rcases hk15 with rfl | rfl
    · exact Or.inl (hδinj hk.symm)
    · exact Or.inr (hδinj hk.symm)
  have ha1 : a₁ = a₂ ∨ a₁ = c₂ := hmem_ac a₁ (Or.inl rfl)
  have hc1 : c₁ = a₂ ∨ c₁ = c₂ := hmem_ac c₁ (Or.inr rfl)
  have hac : a₁ = a₂ ∧ c₁ = c₂ := by
    rcases ha1 with rfl | rfl <;> rcases hc1 with hca | hcc
    · exact absurd hca (ne_of_gt h1.1)
    · exact ⟨rfl, hcc⟩
    · exact absurd (lt_trans h1.1 (by simpa [hca] using h2.1)) (lt_irrefl _)
    · exact absurd hcc (ne_of_gt h1.1)
  rcases hac with ⟨rfl, rfl⟩
  -- Now recover `b₁ = b₂` from the unique vertex of squared norm 11 (`k = 3`: `δ_a - δ_b + δ_c`)
  have hnorm11 : ∀ (a b c : Fin 4), a ≠ b → b ≠ c → c ≠ a → ∀ k : Fin 6,
      (∑ μ : Fin 3, chairHexVertexZ a b c k μ ^ 2) = 11 ↔ k = 3 := by
    intro a b c hab hbc hca k
    fin_cases a <;> fin_cases b <;> fin_cases c <;>
      first | contradiction | (fin_cases k <;> decide)
  have hv3_mem : chairHexVertexZ a₁ b₁ c₁ 3 ∈ chairHexVertexSet (a₁, b₂, c₁) := by
    rw [← hset, chairHexVertexSet, Finset.mem_image]
    exact ⟨3, Finset.mem_univ _, rfl⟩
  rw [chairHexVertexSet, Finset.mem_image] at hv3_mem
  obtain ⟨k, _, hk⟩ := hv3_mem
  have hns11 : (∑ μ : Fin 3, chairHexVertexZ a₁ b₂ c₁ k μ ^ 2) = 11 := by
    rw [hk]
    exact (hnorm11 a₁ b₁ c₁ h1.2.1.symm h1.2.2 (ne_of_gt h1.1) 3).mpr rfl
  have hk3 : k = 3 := (hnorm11 a₁ b₂ c₁ h2.2.1.symm h2.2.2 (ne_of_gt h2.1) k).mp hns11
  subst hk3
  have hb : b₁ = b₂ := by
    apply hδinj
    funext μ
    have hμ := congrFun hk μ
    simp only [chairHexVertexZ] at hμ
    linarith
  subst hb
  rfl

/-! ### Kernel-Certified Girth-6 Hexagon Fugacity `y₀ = R₀(2/π)⁶` & Ratio `V / y₀ = 1 / R₀(2/π)²` -/

/-- **Girth-6 chair-hexagon fugacity enclosure (kernel-certified):**
`y₀ = R₀(2/π)⁶ ∈ (7.75 × 10⁻⁴, 7.79 × 10⁻⁴)` directly from `R0_two_div_pi_bound`. -/
theorem hexagon_fugacity_bound :
    (7.75e-4 : ℝ) < Foundation.Bessel.R0 (2 / Real.pi) ^ 6 ∧
    Foundation.Bessel.R0 (2 / Real.pi) ^ 6 < 7.79e-4 := by
  obtain ⟨hlo, hhi⟩ := Foundation.Bessel.R0_two_div_pi_bound
  have hpos : 0 < Foundation.Bessel.R0 (2 / Real.pi) := by linarith
  have h6lo : (0.3031 : ℝ) ^ 6 < Foundation.Bessel.R0 (2 / Real.pi) ^ 6 := by gcongr
  have h6hi : Foundation.Bessel.R0 (2 / Real.pi) ^ 6 < (0.3033 : ℝ) ^ 6 := by gcongr
  constructor <;> linarith [h6lo, h6hi,
    (by norm_num : (7.75e-4 : ℝ) < (0.3031 : ℝ) ^ 6),
    (by norm_num : (0.3033 : ℝ) ^ 6 < 7.79e-4)]

/-- Star-to-hexagon fugacity ratio identity: `V / y₀ = R₀(K)⁴ / R₀(K)⁶ = 1 / R₀(K)²`. -/
theorem star_to_hexagon_ratio_eq (K : ℝ) (hR : Foundation.Bessel.R0 K ≠ 0) :
    Foundation.Bessel.R0 K ^ 4 / Foundation.Bessel.R0 K ^ 6 =
      1 / Foundation.Bessel.R0 K ^ 2 := by
  field_simp

/-- **Star-to-hexagon fugacity ratio enclosure (kernel-certified):**
`V / y₀ = 1 / R₀(2/π)² ∈ (10.86, 10.89)` directly from `R0_two_div_pi_bound`. -/
theorem star_to_hexagon_ratio_bound :
    (10.86 : ℝ) < 1 / Foundation.Bessel.R0 (2 / Real.pi) ^ 2 ∧
    1 / Foundation.Bessel.R0 (2 / Real.pi) ^ 2 < 10.89 := by
  obtain ⟨hlo, hhi⟩ := Foundation.Bessel.R0_two_div_pi_bound
  have hpos : 0 < Foundation.Bessel.R0 (2 / Real.pi) := by linarith
  have hsq_pos : 0 < Foundation.Bessel.R0 (2 / Real.pi) ^ 2 := pow_pos hpos 2
  have h2lo : (0.3031 : ℝ) ^ 2 < Foundation.Bessel.R0 (2 / Real.pi) ^ 2 := by gcongr
  have h2hi : Foundation.Bessel.R0 (2 / Real.pi) ^ 2 < (0.3033 : ℝ) ^ 2 := by gcongr
  refine ⟨?_, ?_⟩
  · rw [lt_div_iff₀ hsq_pos]; nlinarith [h2hi]
  · rw [div_lt_iff₀ hsq_pos]; nlinarith [h2lo]

end StarGraphAndDiamondHexagon

/-! ## Part 4 — Strict PLM-Freezing vs. Static Trajectory Inequality (`n_living < n_static`) -/

section PlmFreezingVsStatic

/-- Structural PLM-freezing endpoint exponent `n_living(s) = exp(-s)` (at `s = 1/2`, `l = 1`:
`exp(-1/2) ≈ 0.60653`). -/
noncomputable def n_living (s : ℝ) : ℝ := Real.exp (-s)

/-- Static trajectory-averaged exponent `n_static(s) = (1 − exp(-s)) / s = (1/s) ∫₀ˢ exp(-t) dt`
(at `s = 1/2`: `2 (1 − exp(-1/2)) ≈ 0.78694`). -/
noncomputable def n_static (s : ℝ) : ℝ := (1 - Real.exp (-s)) / s

/-- **Exact FTC integral-average identity for `n_static`:**
for every `s > 0`, `n_static s = (1 / s) * ∫ t in (0 : ℝ)..s, Real.exp (-t)`. -/
theorem n_static_eq_avg_integral {s : ℝ} (_hs : 0 < s) :
    n_static s = (1 / s) * ∫ t in (0 : ℝ)..s, Real.exp (-t) := by
  have hint : ∫ t in (0 : ℝ)..s, Real.exp (-t) = 1 - Real.exp (-s) := by
    have hderiv : ∀ t ∈ Set.uIcc (0 : ℝ) s,
        HasDerivAt (fun x : ℝ => -Real.exp (-x)) (Real.exp (-t)) t := by
      intro t _
      have h1 : HasDerivAt (fun x : ℝ => Real.exp (-x)) (Real.exp (-t) * (-1)) t :=
        (hasDerivAt_id t).neg.exp
      have h2 : HasDerivAt (fun x : ℝ => -(Real.exp (-x))) (-(Real.exp (-t) * (-1))) t :=
        h1.neg
      convert h2 using 1
      ring
    have hcont : IntervalIntegrable (fun t : ℝ => Real.exp (-t)) MeasureTheory.volume 0 s :=
      (by fun_prop : Continuous fun t : ℝ => Real.exp (-t)).intervalIntegrable _ _
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hcont]
    simp only [neg_zero, Real.exp_zero]
    ring
  rw [hint]
  unfold n_static
  ring

/-- **Strict PLM-freezing vs. static trajectory exponent inequality:** for EVERY `s > 0`,
`n_living s < n_static s`, i.e., `exp(-s) < (1 − exp(-s)) / s`. -/
theorem n_living_lt_n_static {s : ℝ} (hs : 0 < s) :
    n_living s < n_static s := by
  unfold n_living n_static
  have h1 : s + 1 < Real.exp s := Real.add_one_lt_exp (ne_of_gt hs)
  have hexp_pos : 0 < Real.exp (-s) := Real.exp_pos (-s)
  have hmul : (s + 1) * Real.exp (-s) < Real.exp s * Real.exp (-s) :=
    mul_lt_mul_of_pos_right h1 hexp_pos
  have hprod : Real.exp s * Real.exp (-s) = 1 := by
    rw [← Real.exp_add, add_neg_cancel, Real.exp_zero]
  rw [hprod] at hmul
  rw [lt_div_iff₀ hs]
  linarith

/-- For any base `0 < b < 1` and `s > 0`, `b ^ (n_static s) < b ^ (n_living s)`. -/
theorem rpow_n_static_lt_rpow_n_living {b s : ℝ} (hb0 : 0 < b) (hb1 : b < 1) (hs : 0 < s) :
    b ^ (n_static s) < b ^ (n_living s) :=
  Real.rpow_lt_rpow_of_exponent_gt hb0 hb1 (n_living_lt_n_static hs)

/-- **Strict `1 / α` separation between PLM-frozen and static trajectory readouts:**
for any `V > 0`, `0 < b < 1`, and `s > 0`,
`1 / (V * b ^ (n_living s)) < 1 / (V * b ^ (n_static s))`.
At `s = 1/2`, `b = π / 4`, `V = R₀(2/π)⁴`, this strictly lowers the PLM-frozen endpoint (`~137`)
below the static trajectory average (`~143`). -/
theorem inv_alpha_living_lt_static {V b s : ℝ}
    (hV : 0 < V) (hb0 : 0 < b) (hb1 : b < 1) (hs : 0 < s) :
    1 / (V * b ^ (n_living s)) < 1 / (V * b ^ (n_static s)) := by
  have hpow : b ^ (n_static s) < b ^ (n_living s) :=
    rpow_n_static_lt_rpow_n_living hb0 hb1 hs
  have hden_pos : 0 < V * b ^ (n_static s) := mul_pos hV (Real.rpow_pos_of_pos hb0 _)
  have hden_lt : V * b ^ (n_static s) < V * b ^ (n_living s) :=
    mul_lt_mul_of_pos_left hpow hV
  exact one_div_lt_one_div_of_lt hden_pos hden_lt

/-- Instantiation at the diamond bare-BKT skeleton `V = R₀(2/π)⁴`, `b = π / 4`, `s = 1/2`. -/
theorem inv_alpha_diamond_living_lt_static :
    1 / (Foundation.Bessel.R0 (2 / Real.pi) ^ 4 * (Real.pi / 4) ^ (n_living (1 / 2))) <
    1 / (Foundation.Bessel.R0 (2 / Real.pi) ^ 4 * (Real.pi / 4) ^ (n_static (1 / 2))) := by
  have hR0_pos : 0 < Foundation.Bessel.R0 (2 / Real.pi) := by
    linarith [Foundation.Bessel.R0_two_div_pi_bound.1]
  have hb0 : (0 : ℝ) < Real.pi / 4 := by positivity
  have hb1 : Real.pi / 4 < 1 := by linarith [Real.pi_lt_four]
  exact inv_alpha_living_lt_static (pow_pos hR0_pos 4) hb0 hb1 (by norm_num)

end PlmFreezingVsStatic

/-! ## Part 5 — Self-Consistent Bare-BKT Contraction Map, Unique Fixed Point & Kernel Enclosure -/

section AlphaContractionAndEnclosure

/-- **Structural self-consistent bare-BKT readout map:**
`alphaMap α := R₀(2/π)⁴ · (π / 4)^(exp(-1/2) + α / (2π))`.
HONEST SCOPE: `K_BKT = 2/π` is imported, `[H-STIFF]` is a physics hypothesis, and both the
`l = 1` (`s = 1/2`) PLM exponent and the Schwinger placement `α / (2π)` are structural definitions
whose contraction, unique fixed point, and kernel enclosure properties are certified below. -/
noncomputable def alphaMap (α : ℝ) : ℝ :=
  Foundation.Bessel.R0 (2 / Real.pi) ^ 4 *
    (Real.pi / 4) ^ (Real.exp (-(1 / 2 : ℝ)) + α / (2 * Real.pi))

/-- Static-trajectory companion readout (without Schwinger term) for quantitative comparison. -/
noncomputable def alphaStatic : ℝ :=
  Foundation.Bessel.R0 (2 / Real.pi) ^ 4 * (Real.pi / 4) ^ (n_static (1 / 2))

/-! ### Local tightened rational enclosures (no edits to `R0Interval.lean`) -/

/-- Local tightened kernel enclosure of `R₀(2/π)` via `I0_taylor_le`, `I1_taylor_le`, and
`Real.pi_gt_d6`/`Real.pi_lt_d6`: `R₀(2/π) ∈ (0.3032023, 0.3032026)`. -/
theorem R0_two_div_pi_tight_bound :
    (0.3032023 : ℝ) < Foundation.Bessel.R0 (2 / Real.pi) ∧
    Foundation.Bessel.R0 (2 / Real.pi) < 0.3032026 := by
  have hπpos := Real.pi_pos
  have hpi_lo : (3.141592 : ℝ) < Real.pi := Real.pi_gt_d6
  have hpi_hi : Real.pi < 3.141593 := Real.pi_lt_d6
  have hKabs : |2 / Real.pi| ≤ 1 := by
    rw [abs_of_pos (by positivity), div_le_one hπpos]; linarith [Real.pi_gt_three]
  -- Bounds on y = (2 / π) / 2 = 1 / π
  have hyhi : 2 / Real.pi / 2 ≤ (0.3183100 : ℝ) := by
    rw [div_div, div_le_iff₀ (by positivity : (0 : ℝ) < Real.pi * 2)]; nlinarith [hpi_lo]
  have hylo : (0.3183098 : ℝ) ≤ 2 / Real.pi / 2 := by
    rw [div_div, le_div_iff₀ (by positivity : (0 : ℝ) < Real.pi * 2)]; nlinarith [hpi_hi]
  have hy0 : (0 : ℝ) ≤ 2 / Real.pi / 2 := le_trans (by norm_num) hylo
  -- Per-power bounds
  have u2 : (2 / Real.pi / 2) ^ 2 ≤ (0.3183100 : ℝ) ^ 2 := by gcongr
  have u3 : (2 / Real.pi / 2) ^ 3 ≤ (0.3183100 : ℝ) ^ 3 := by gcongr
  have u4 : (2 / Real.pi / 2) ^ 4 ≤ (0.3183100 : ℝ) ^ 4 := by gcongr
  have u5 : (2 / Real.pi / 2) ^ 5 ≤ (0.3183100 : ℝ) ^ 5 := by gcongr
  have u6 : (2 / Real.pi / 2) ^ 6 ≤ (0.3183100 : ℝ) ^ 6 := by gcongr
  have u7 : (2 / Real.pi / 2) ^ 7 ≤ (0.3183100 : ℝ) ^ 7 := by gcongr
  have u8 : (2 / Real.pi / 2) ^ 8 ≤ (0.3183100 : ℝ) ^ 8 := by gcongr
  have u9 : (2 / Real.pi / 2) ^ 9 ≤ (0.3183100 : ℝ) ^ 9 := by gcongr
  have u10 : (2 / Real.pi / 2) ^ 10 ≤ (0.3183100 : ℝ) ^ 10 := by gcongr
  have u11 : (2 / Real.pi / 2) ^ 11 ≤ (0.3183100 : ℝ) ^ 11 := by gcongr
  have l2 : (0.3183098 : ℝ) ^ 2 ≤ (2 / Real.pi / 2) ^ 2 := by gcongr
  have l3 : (0.3183098 : ℝ) ^ 3 ≤ (2 / Real.pi / 2) ^ 3 := by gcongr
  have l4 : (0.3183098 : ℝ) ^ 4 ≤ (2 / Real.pi / 2) ^ 4 := by gcongr
  have l5 : (0.3183098 : ℝ) ^ 5 ≤ (2 / Real.pi / 2) ^ 5 := by gcongr
  have l6 : (0.3183098 : ℝ) ^ 6 ≤ (2 / Real.pi / 2) ^ 6 := by gcongr
  have l7 : (0.3183098 : ℝ) ^ 7 ≤ (2 / Real.pi / 2) ^ 7 := by gcongr
  have l8 : (0.3183098 : ℝ) ^ 8 ≤ (2 / Real.pi / 2) ^ 8 := by gcongr
  have l9 : (0.3183098 : ℝ) ^ 9 ≤ (2 / Real.pi / 2) ^ 9 := by gcongr
  have l10 : (0.3183098 : ℝ) ^ 10 ≤ (2 / Real.pi / 2) ^ 10 := by gcongr
  have l11 : (0.3183098 : ℝ) ^ 11 ≤ (2 / Real.pi / 2) ^ 11 := by gcongr
  -- Lagrange remainder bound: C ≤ 1e-10
  have hClt : |2 / Real.pi| ^ 12 * (13 / 5748019200) ≤ (1e-10 : ℝ) := by
    have hC64 : |2 / Real.pi| ≤ (0.64 : ℝ) := by
      rw [abs_of_pos (by positivity), div_le_iff₀ hπpos]; nlinarith [hpi_lo]
    have h12 : |2 / Real.pi| ^ 12 ≤ (0.64 : ℝ) ^ 12 := by gcongr
    calc |2 / Real.pi| ^ 12 * (13 / 5748019200)
        ≤ (0.64 : ℝ) ^ 12 * (13 / 5748019200) := by gcongr
      _ ≤ 1e-10 := by norm_num
  have hS0 : (∑ j ∈ Finset.range 6, (2 / Real.pi / 2) ^ (2 * j) / (Nat.factorial j : ℝ) ^ 2)
      = 1 + (2 / Real.pi / 2) ^ 2 + (2 / Real.pi / 2) ^ 4 / 4 + (2 / Real.pi / 2) ^ 6 / 36
          + (2 / Real.pi / 2) ^ 8 / 576 + (2 / Real.pi / 2) ^ 10 / 14400 := by
    simp only [Finset.sum_range_succ, Finset.sum_range_zero]; norm_num [Nat.factorial]
  have hS1 : (∑ j ∈ Finset.range 6,
        (2 / Real.pi / 2) ^ (2 * j + 1) / ((Nat.factorial j : ℝ) * Nat.factorial (j + 1)))
      = (2 / Real.pi / 2) + (2 / Real.pi / 2) ^ 3 / 2 + (2 / Real.pi / 2) ^ 5 / 12
          + (2 / Real.pi / 2) ^ 7 / 144 + (2 / Real.pi / 2) ^ 9 / 2880
          + (2 / Real.pi / 2) ^ 11 / 86400 := by
    simp only [Finset.sum_range_succ, Finset.sum_range_zero]; norm_num [Nat.factorial]
  have h0 := Foundation.Bessel.I0_taylor_le hKabs
  have h1 := Foundation.Bessel.I1_taylor_le hKabs
  rw [hS0, abs_le] at h0
  rw [hS1, abs_le] at h1
  have hI0pos : 0 < Foundation.Bessel.I0 (2 / Real.pi) := Foundation.Bessel.I0_pos _
  have hI0hi : Foundation.Bessel.I0 (2 / Real.pi) ≤ 1.10391684 := by
    linarith [h0.2, hClt, u2, u4, u6, u8, u10]
  have hI0lo : (1.10391669 : ℝ) ≤ Foundation.Bessel.I0 (2 / Real.pi) := by
    linarith [h0.1, hClt, l2, l4, l6, l8, l10]
  have hI1hi : Foundation.Bessel.I1 (2 / Real.pi) ≤ 0.33471041 := by
    linarith [h1.2, hClt, hyhi, u3, u5, u7, u9, u11]
  have hI1lo : (0.33471017 : ℝ) ≤ Foundation.Bessel.I1 (2 / Real.pi) := by
    linarith [h1.1, hClt, hylo, l3, l5, l7, l9, l11]
  unfold Foundation.Bessel.R0
  refine ⟨?_, ?_⟩
  · rw [lt_div_iff₀ hI0pos]; linarith only [hI0hi, hI1lo]
  · rw [div_lt_iff₀ hI0pos]; linarith only [hI1hi, hI0lo]

/-- Kernel enclosure of `exp(-1/2)` via degree-7 Taylor remainder (`Real.exp_bound`):
`0.6065304 < exp(-1/2) < 0.6065307`. -/
theorem exp_neg_half_bound :
    (0.6065304 : ℝ) < Real.exp (-(1 / 2 : ℝ)) ∧
    Real.exp (-(1 / 2 : ℝ)) < 0.6065307 := by
  have hb := Real.exp_bound (x := -(1 / 2 : ℝ)) (by norm_num) (n := 8) (by norm_num)
  rw [abs_le] at hb
  have hsum : (∑ m ∈ Finset.range 8, (-(1 / 2 : ℝ)) ^ m / (Nat.factorial m : ℝ)) =
      1 - 1 / 2 + 1 / 8 - 1 / 48 + 1 / 384 - 1 / 3840 + 1 / 46080 - 1 / 645120 := by
    simp only [Finset.sum_range_succ, Finset.sum_range_zero]
    norm_num [Nat.factorial]
  have hrem : |-(1 / 2 : ℝ)| ^ 8 * ((8 + 1 : ℕ) / ((Nat.factorial 8 : ℝ) * 8)) < 1.1e-7 := by
    norm_num [Nat.factorial]
  rw [hsum] at hb
  constructor <;> linarith [hb.1, hb.2, hrem]

/-- Kernel enclosure of `log (π / 4)` obtained directly by bracketing `π / 4` between
`exp (-0.241565)` and `exp (-0.241564)` via `Real.exp_bound` + `Real.pi_gt_d6`/`pi_lt_d6`:
`-0.241565 < log (π / 4) < -0.241564`. -/
theorem log_pi_div_four_bound :
    (-0.241565 : ℝ) < Real.log (Real.pi / 4) ∧
    Real.log (Real.pi / 4) < -0.241564 := by
  have hpi_lo : (3.141592 : ℝ) < Real.pi := Real.pi_gt_d6
  have hpi_hi : Real.pi < 3.141593 := Real.pi_lt_d6
  have hlo_exp : Real.exp (-0.241565 : ℝ) < Real.pi / 4 := by
    have hb := Real.exp_bound (x := (-0.241565 : ℝ)) (by norm_num) (n := 7) (by norm_num)
    rw [abs_le] at hb
    have hnum : (∑ m ∈ Finset.range 7, (-0.241565 : ℝ) ^ m / (Nat.factorial m : ℝ)) +
        |(-0.241565 : ℝ)| ^ 7 * ((7 + 1 : ℕ) / ((Nat.factorial 7 : ℝ) * 7)) < 3.141592 / 4 := by
      simp only [Finset.sum_range_succ, Finset.sum_range_zero]
      norm_num [Nat.factorial]
    linarith [hb.2, hnum, hpi_lo]
  have hhi_exp : Real.pi / 4 < Real.exp (-0.241564 : ℝ) := by
    have hb := Real.exp_bound (x := (-0.241564 : ℝ)) (by norm_num) (n := 7) (by norm_num)
    rw [abs_le] at hb
    have hnum : (3.141593 : ℝ) / 4 <
        (∑ m ∈ Finset.range 7, (-0.241564 : ℝ) ^ m / (Nat.factorial m : ℝ)) -
        |(-0.241564 : ℝ)| ^ 7 * ((7 + 1 : ℕ) / ((Nat.factorial 7 : ℝ) * 7)) := by
      simp only [Finset.sum_range_succ, Finset.sum_range_zero]
      norm_num [Nat.factorial]
    linarith [hb.1, hnum, hpi_hi]
  refine ⟨?_, ?_⟩
  · rw [← Real.log_exp (-0.241565 : ℝ)]
    exact Real.log_lt_log (Real.exp_pos _) hlo_exp
  · rw [← Real.log_exp (-0.241564 : ℝ)]
    exact Real.log_lt_log (by positivity) hhi_exp

/-! ### Self-mapping, monotonicity, derivative & strict Banach contraction on `[0, 1]` -/

theorem alphaMap_eq_exp (α : ℝ) :
    alphaMap α = Foundation.Bessel.R0 (2 / Real.pi) ^ 4 *
      Real.exp ((Real.exp (-(1 / 2 : ℝ)) + α / (2 * Real.pi)) * Real.log (Real.pi / 4)) := by
  unfold alphaMap
  rw [Real.rpow_def_of_pos (by positivity : (0 : ℝ) < Real.pi / 4)]
  ring_nf

theorem alphaMap_pos (α : ℝ) : 0 < alphaMap α := by
  rw [alphaMap_eq_exp]
  have hR0 : 0 < Foundation.Bessel.R0 (2 / Real.pi) := by
    linarith [Foundation.Bessel.R0_two_div_pi_bound.1]
  exact mul_pos (pow_pos hR0 4) (Real.exp_pos _)

theorem alphaMap_lt_one_hundredth_of_nonneg {α : ℝ} (hα : 0 ≤ α) :
    alphaMap α < 1 / 100 := by
  rw [alphaMap_eq_exp]
  have hR0_pos : 0 < Foundation.Bessel.R0 (2 / Real.pi) := by
    linarith [Foundation.Bessel.R0_two_div_pi_bound.1]
  have hR0_hi : Foundation.Bessel.R0 (2 / Real.pi) < 0.3033 :=
    Foundation.Bessel.R0_two_div_pi_bound.2
  have hpow4 : Foundation.Bessel.R0 (2 / Real.pi) ^ 4 < (0.3033 : ℝ) ^ 4 := by gcongr
  have hlog_neg : Real.log (Real.pi / 4) < 0 := by
    linarith [log_pi_div_four_bound.2]
  have hexp_arg_nonpos :
      (Real.exp (-(1 / 2 : ℝ)) + α / (2 * Real.pi)) * Real.log (Real.pi / 4) ≤ 0 := by
    have hp : 0 ≤ Real.exp (-(1 / 2 : ℝ)) + α / (2 * Real.pi) := by positivity
    exact mul_nonpos_of_nonneg_of_nonpos hp hlog_neg.le
  have hexp_le1 :
      Real.exp ((Real.exp (-(1 / 2 : ℝ)) + α / (2 * Real.pi)) * Real.log (Real.pi / 4)) ≤ 1 :=
    Real.exp_le_one_iff.mpr hexp_arg_nonpos
  calc Foundation.Bessel.R0 (2 / Real.pi) ^ 4 *
        Real.exp ((Real.exp (-(1 / 2 : ℝ)) + α / (2 * Real.pi)) * Real.log (Real.pi / 4))
      ≤ Foundation.Bessel.R0 (2 / Real.pi) ^ 4 * 1 :=
        mul_le_mul_of_nonneg_left hexp_le1 (pow_nonneg hR0_pos.le 4)
    _ = Foundation.Bessel.R0 (2 / Real.pi) ^ 4 := mul_one _
    _ < (0.3033 : ℝ) ^ 4 := hpow4
    _ < 1 / 100 := by norm_num

/-- `alphaMap` maps `[0, 1]` into `(0, 1)` (in fact into `(0, 1/100) ⊆ [0, 1]`). -/
theorem alphaMap_mapsTo_Ioo :
    Set.MapsTo alphaMap (Set.Icc (0 : ℝ) 1) (Set.Ioo (0 : ℝ) 1) := fun α hα =>
  ⟨alphaMap_pos α, lt_trans (alphaMap_lt_one_hundredth_of_nonneg hα.1) (by norm_num)⟩

theorem alphaMap_mapsTo_Icc :
    Set.MapsTo alphaMap (Set.Icc (0 : ℝ) 1) (Set.Icc (0 : ℝ) 1) := fun α hα =>
  ⟨(alphaMap_pos α).le, (alphaMap_mapsTo_Ioo hα).2.le⟩

/-- `alphaMap` is strictly decreasing on `ℝ` (since `log (π / 4) < 0`). -/
theorem alphaMap_strictAnti : StrictAnti alphaMap := by
  intro x y hxy
  rw [alphaMap_eq_exp x, alphaMap_eq_exp y]
  have hR0 : 0 < Foundation.Bessel.R0 (2 / Real.pi) := by
    linarith [Foundation.Bessel.R0_two_div_pi_bound.1]
  have hlog_neg : Real.log (Real.pi / 4) < 0 := by linarith [log_pi_div_four_bound.2]
  have h2pi : (0 : ℝ) < 2 * Real.pi := by positivity
  have hlt_p : Real.exp (-(1 / 2 : ℝ)) + x / (2 * Real.pi) <
      Real.exp (-(1 / 2 : ℝ)) + y / (2 * Real.pi) := by
    linarith [div_lt_div_of_pos_right hxy h2pi]
  have hgt_arg :
      (Real.exp (-(1 / 2 : ℝ)) + y / (2 * Real.pi)) * Real.log (Real.pi / 4) <
      (Real.exp (-(1 / 2 : ℝ)) + x / (2 * Real.pi)) * Real.log (Real.pi / 4) :=
    mul_lt_mul_of_neg_right hlt_p hlog_neg
  exact mul_lt_mul_of_pos_left (Real.exp_lt_exp.mpr hgt_arg) (pow_pos hR0 4)

/-- Exact everywhere derivative of `alphaMap`:
`alphaMap'(α) = alphaMap(α) · (log(π / 4) / (2π))`. -/
theorem hasDerivAt_alphaMap (α : ℝ) :
    HasDerivAt alphaMap (alphaMap α * (Real.log (Real.pi / 4) / (2 * Real.pi))) α := by
  have hlin : HasDerivAt (fun t : ℝ => Real.exp (-(1 / 2 : ℝ)) + t / (2 * Real.pi))
      (1 / (2 * Real.pi)) α :=
    ((hasDerivAt_id α).div_const (2 * Real.pi)).const_add (Real.exp (-(1 / 2 : ℝ)))
  have harg : HasDerivAt
      (fun t : ℝ => (Real.exp (-(1 / 2 : ℝ)) + t / (2 * Real.pi)) * Real.log (Real.pi / 4))
      (1 / (2 * Real.pi) * Real.log (Real.pi / 4)) α :=
    hlin.mul_const (Real.log (Real.pi / 4))
  have hexp := harg.exp
  have hmul := hexp.const_mul (Foundation.Bessel.R0 (2 / Real.pi) ^ 4)
  have hfun : (fun t : ℝ => Foundation.Bessel.R0 (2 / Real.pi) ^ 4 *
      Real.exp ((Real.exp (-(1 / 2 : ℝ)) + t / (2 * Real.pi)) * Real.log (Real.pi / 4))) =
      alphaMap := funext fun t => (alphaMap_eq_exp t).symm
  rw [hfun] at hmul
  convert hmul using 1
  rw [alphaMap_eq_exp α]
  ring

/-- Uniform derivative bound on `[0, ∞)`: `|alphaMap'(α)| ≤ 1 / 1000` (in fact `< 0.00039`). -/
theorem abs_deriv_alphaMap_le {α : ℝ} (hα : 0 ≤ α) :
    |alphaMap α * (Real.log (Real.pi / 4) / (2 * Real.pi))| ≤ (1 / 1000 : ℝ) := by
  have hpos : 0 < alphaMap α := alphaMap_pos α
  have hlt : alphaMap α < 1 / 100 := alphaMap_lt_one_hundredth_of_nonneg hα
  have h2pi : (6.28 : ℝ) < 2 * Real.pi := by linarith [Real.pi_gt_d4]
  have hlog_abs : |Real.log (Real.pi / 4)| ≤ (0.242 : ℝ) := by
    rw [abs_le]
    constructor <;> linarith [log_pi_div_four_bound.1, log_pi_div_four_bound.2]
  rw [abs_mul, abs_of_pos hpos, abs_div, abs_of_pos (by positivity : (0 : ℝ) < 2 * Real.pi)]
  have hfrac : |Real.log (Real.pi / 4)| / (2 * Real.pi) ≤ 0.242 / 6.28 := by
    rw [div_le_div_iff₀ (by positivity) (by norm_num)]
    nlinarith [hlog_abs, h2pi, abs_nonneg (Real.log (Real.pi / 4))]
  calc alphaMap α * (|Real.log (Real.pi / 4)| / (2 * Real.pi))
      ≤ (1 / 100 : ℝ) * (0.242 / 6.28) := by
        exact mul_le_mul hlt.le hfrac (div_nonneg (abs_nonneg _) (by positivity)) (by norm_num)
    _ ≤ 1 / 1000 := by norm_num

/-- **Strict Lipschitz contraction of `alphaMap` on `[0, ∞)` (hence `[0, 1]`):**
`|alphaMap x − alphaMap y| ≤ (1 / 1000) · |x − y|` via the Mean Value Theorem. -/
theorem alphaMap_lipschitz_nonneg {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) :
    |alphaMap x - alphaMap y| ≤ (1 / 1000 : ℝ) * |x - y| := by
  wlog hxy : x ≤ y generalizing x y
  · rw [abs_sub_comm (alphaMap x), abs_sub_comm x]
    exact this hy hx (le_of_not_ge hxy)
  rcases eq_or_lt_of_le hxy with rfl | hlt
  · simp
  · have hcont : ContinuousOn alphaMap (Set.Icc x y) :=
      fun t _ => (hasDerivAt_alphaMap t).continuousAt.continuousWithinAt
    have hderiv : ∀ t ∈ Set.Ioo x y,
        HasDerivAt alphaMap (alphaMap t * (Real.log (Real.pi / 4) / (2 * Real.pi))) t :=
      fun t _ => hasDerivAt_alphaMap t
    obtain ⟨c, hc_mem, hc_eq⟩ := exists_hasDerivAt_eq_slope alphaMap
      (fun t => alphaMap t * (Real.log (Real.pi / 4) / (2 * Real.pi))) hlt hcont hderiv
    have hsub_pos : 0 < y - x := sub_pos.mpr hlt
    have hdiff : alphaMap y - alphaMap x =
        (alphaMap c * (Real.log (Real.pi / 4) / (2 * Real.pi))) * (y - x) := by
      have := (eq_div_iff hsub_pos.ne').mp hc_eq
      linarith
    have hc_nonneg : 0 ≤ c := le_trans hx hc_mem.1.le
    rw [abs_sub_comm (alphaMap x), abs_sub_comm x, hdiff, abs_mul, abs_of_pos hsub_pos]
    exact mul_le_mul_of_nonneg_right (abs_deriv_alphaMap_le hc_nonneg) hsub_pos.le

/-- Lipschitz constant `K = 1 / 1000 < 1` as an `NNReal`. -/
noncomputable def alphaLipConst : NNReal := ⟨(1 / 1000 : ℝ), by norm_num⟩

/-- Restricted self-map `alphaMap` on the complete metric space `Set.Icc (0 : ℝ) 1`. -/
noncomputable def alphaMapIcc : Set.Icc (0 : ℝ) 1 → Set.Icc (0 : ℝ) 1 :=
  alphaMap_mapsTo_Icc.restrict alphaMap (Set.Icc (0 : ℝ) 1) (Set.Icc (0 : ℝ) 1)

/-- **`alphaMap` is a Mathlib `ContractingWith (1/1000)` on `[0, 1]`.** -/
theorem alphaMapIcc_contractingWith : ContractingWith alphaLipConst alphaMapIcc := by
  refine ⟨?_, ?_⟩
  · exact_mod_cast (by norm_num : (1 / 1000 : ℝ) < 1)
  · refine LipschitzWith.of_dist_le_mul fun a b => ?_
    change dist (alphaMap a.1) (alphaMap b.1) ≤ (1 / 1000 : ℝ) * dist a.1 b.1
    rw [Real.dist_eq, Real.dist_eq]
    exact alphaMap_lipschitz_nonneg a.2.1 b.2.1

/-- Local complete-space and nonemptiness instances for `[0, 1]` used by Banach's fixed-point
theorem (scoped `local` to avoid global typeclass pollution). -/
local instance : CompleteSpace (Set.Icc (0 : ℝ) 1) := isClosed_Icc.completeSpace_coe
local instance : Nonempty (Set.Icc (0 : ℝ) 1) := ⟨⟨0, le_rfl, zero_le_one⟩⟩

/-- **The unique bare-BKT self-consistent fixed point `α_BKT_star ∈ [0, 1]`**, constructed directly
via Mathlib's Banach contraction mapping theorem (`ContractingWith.fixedPoint`). -/
noncomputable def α_BKT_star : ℝ :=
  (alphaMapIcc_contractingWith.fixedPoint alphaMapIcc).1

theorem α_BKT_star_mem_Icc : α_BKT_star ∈ Set.Icc (0 : ℝ) 1 :=
  (alphaMapIcc_contractingWith.fixedPoint alphaMapIcc).2

theorem α_BKT_star_fixedPt : alphaMap α_BKT_star = α_BKT_star := by
  have h := alphaMapIcc_contractingWith.fixedPoint_isFixedPt
  exact congrArg Subtype.val h

theorem α_BKT_star_pos : 0 < α_BKT_star := by
  rw [← α_BKT_star_fixedPt]
  exact alphaMap_pos α_BKT_star

/-- Uniqueness of `α_BKT_star` on `[0, 1]`. -/
theorem α_BKT_star_unique_Icc {α : ℝ} (hmem : α ∈ Set.Icc (0 : ℝ) 1) (hfp : alphaMap α = α) :
    α = α_BKT_star := by
  have hsub : (⟨α, hmem⟩ : Set.Icc (0 : ℝ) 1) =
      alphaMapIcc_contractingWith.fixedPoint alphaMapIcc :=
    alphaMapIcc_contractingWith.fixedPoint_unique (Subtype.ext hfp)
  exact congrArg Subtype.val hsub

/-- Uniqueness of `α_BKT_star` on ALL of `[0, ∞)` (any nonnegative fixed point automatically lies
in `(0, 1/100) ⊆ [0, 1]`). -/
theorem α_BKT_star_unique_nonneg {α : ℝ} (h0 : 0 ≤ α) (hfp : alphaMap α = α) :
    α = α_BKT_star := by
  have hlt1 : α < 1 := by
    rw [← hfp]
    exact lt_trans (alphaMap_lt_one_hundredth_of_nonneg h0) (by norm_num)
  exact α_BKT_star_unique_Icc ⟨h0, hlt1.le⟩ hfp

/-- Explicit geometric convergence rate on `[0, 1]`:
`|alphaMap^[n] α₀ − α_BKT_star| ≤ (1 / 1000)^n · |α₀ − α_BKT_star|`. -/
theorem alphaMap_iterate_geometric_rate {α₀ : ℝ} (hα₀ : α₀ ∈ Set.Icc (0 : ℝ) 1) (n : ℕ) :
    |alphaMap^[n] α₀ - α_BKT_star| ≤ (1 / 1000 : ℝ) ^ n * |α₀ - α_BKT_star| := by
  induction n with
  | zero => simp
  | succ k ih =>
    have hmem_k : alphaMap^[k] α₀ ∈ Set.Icc (0 : ℝ) 1 := alphaMap_mapsTo_Icc.iterate k hα₀
    calc |alphaMap^[k + 1] α₀ - α_BKT_star|
        = |alphaMap (alphaMap^[k] α₀) - alphaMap α_BKT_star| := by
          rw [Function.iterate_succ_apply', α_BKT_star_fixedPt]
      _ ≤ (1 / 1000 : ℝ) * |alphaMap^[k] α₀ - α_BKT_star| :=
          alphaMap_lipschitz_nonneg hmem_k.1 α_BKT_star_mem_Icc.1
      _ ≤ (1 / 1000 : ℝ) * ((1 / 1000 : ℝ) ^ k * |α₀ - α_BKT_star|) :=
          mul_le_mul_of_nonneg_left ih (by norm_num)
      _ = (1 / 1000 : ℝ) ^ (k + 1) * |α₀ - α_BKT_star| := by rw [pow_succ']; ring

/-- **Banach existence, uniqueness, iteration convergence on `[0, 1]`, and explicit geometric
rate** (invoking `ContractingWith.exists_fixedPoint` directly): `α_BKT_star` is the unique fixed
point of `alphaMap` on `[0, 1]` (and on `[0, ∞)` by `α_BKT_star_unique_nonneg`), and every orbit
starting in `[0, 1]` converges to `α_BKT_star` at geometric rate `(1/1000)^n`. -/
theorem alphaMap_banach_fixedPoint_and_convergence :
    (∃! α, α ∈ Set.Icc (0 : ℝ) 1 ∧ alphaMap α = α) ∧
    (∀ α₀ ∈ Set.Icc (0 : ℝ) 1,
      Tendsto (fun n => alphaMap^[n] α₀) atTop (𝓝 α_BKT_star)) ∧
    (∀ α₀ ∈ Set.Icc (0 : ℝ) 1, ∀ n : ℕ,
      |alphaMap^[n] α₀ - α_BKT_star| ≤ (1 / 1000 : ℝ) ^ n * |α₀ - α_BKT_star|) := by
  refine ⟨⟨α_BKT_star, ⟨α_BKT_star_mem_Icc, α_BKT_star_fixedPt⟩,
      fun y hy => α_BKT_star_unique_Icc hy.1 hy.2⟩, ?_,
      fun α₀ hα₀ n => alphaMap_iterate_geometric_rate hα₀ n⟩
  intro α₀ hα₀
  obtain ⟨y, hy_fp, hy_tendsto, _⟩ :=
    alphaMapIcc_contractingWith.exists_fixedPoint ⟨α₀, hα₀⟩ (edist_ne_top _ _)
  have hy_eq : y.1 = α_BKT_star := α_BKT_star_unique_Icc y.2 (congrArg Subtype.val hy_fp)
  have hval : Tendsto (fun n => (alphaMapIcc^[n] ⟨α₀, hα₀⟩).1) atTop (𝓝 y.1) :=
    (continuous_subtype_val.tendsto y).comp hy_tendsto
  have hiter : ∀ n : ℕ, (alphaMapIcc^[n] ⟨α₀, hα₀⟩).1 = alphaMap^[n] α₀ := by
    intro n
    rw [alphaMapIcc, Set.MapsTo.iterate_restrict]
    rfl
  simpa only [hiter, hy_eq] using hval

/-! ### Kernel-Certified Numerical Enclosures (`1 / α_BKT_star`, `1 / alphaMap 0`, `1 / alphaStatic`) -/

/-- Helper: two-sided degree-5 Taylor enclosure of `exp x` for `|x| ≤ 1` (`Real.exp_bound`, `n = 6`). -/
private theorem exp_taylor6_enclosure {x : ℝ} (hx : |x| ≤ 1) :
    (∑ m ∈ Finset.range 6, x ^ m / (Nat.factorial m : ℝ)) -
      |x| ^ 6 * ((6 + 1 : ℕ) / ((Nat.factorial 6 : ℝ) * 6)) ≤ Real.exp x ∧
    Real.exp x ≤
    (∑ m ∈ Finset.range 6, x ^ m / (Nat.factorial m : ℝ)) +
      |x| ^ 6 * ((6 + 1 : ℕ) / ((Nat.factorial 6 : ℝ) * 6)) := by
  have hb := Real.exp_bound (x := x) hx (n := 6) (by norm_num)
  rw [abs_le] at hb
  exact ⟨by linarith [hb.1], by linarith [hb.2]⟩

/-- First-pass enclosure: `α_BKT_star ∈ (0.00729, 0.00731)`, booted in one step from
`0 ≤ α_BKT_star < 1/100`. -/
theorem α_BKT_star_coarse_bound :
    (0.00729 : ℝ) < α_BKT_star ∧ α_BKT_star < 0.00731 := by
  have h0 : 0 ≤ α_BKT_star := α_BKT_star_mem_Icc.1
  have hlt01 : α_BKT_star < 1 / 100 := by
    rw [← α_BKT_star_fixedPt]; exact alphaMap_lt_one_hundredth_of_nonneg h0
  obtain ⟨hRlo, hRhi⟩ := R0_two_div_pi_tight_bound
  obtain ⟨helo, hehi⟩ := exp_neg_half_bound
  obtain ⟨hllo, hlhi⟩ := log_pi_div_four_bound
  have hpi_lo : (3.141592 : ℝ) < Real.pi := Real.pi_gt_d6
  have hdiv_hi : α_BKT_star / (2 * Real.pi) < 0.01 / (2 * 3.141592) := by
    rw [div_lt_div_iff₀ (by positivity) (by norm_num)]
    nlinarith [hlt01, hpi_lo]
  have hdiv_lo : (0 : ℝ) ≤ α_BKT_star / (2 * Real.pi) := by positivity
  have hp_lo : (0.6065304 : ℝ) < Real.exp (-(1 / 2 : ℝ)) + α_BKT_star / (2 * Real.pi) := by
    linarith
  have hp_hi : Real.exp (-(1 / 2 : ℝ)) + α_BKT_star / (2 * Real.pi) < 0.608123 := by
    linarith
  have harg_lo : (-0.147 : ℝ) <
      (Real.exp (-(1 / 2 : ℝ)) + α_BKT_star / (2 * Real.pi)) * Real.log (Real.pi / 4) := by
    nlinarith
  have harg_hi :
      (Real.exp (-(1 / 2 : ℝ)) + α_BKT_star / (2 * Real.pi)) * Real.log (Real.pi / 4) < -0.1465 := by
    nlinarith
  have hf_lo : (0.8632 : ℝ) < Real.exp (-0.147 : ℝ) := by
    have h := (exp_taylor6_enclosure (x := (-0.147 : ℝ)) (by norm_num)).1
    have hnum : (0.8632 : ℝ) <
        (∑ m ∈ Finset.range 6, (-0.147 : ℝ) ^ m / (Nat.factorial m : ℝ)) -
        |(-0.147 : ℝ)| ^ 6 * ((6 + 1 : ℕ) / ((Nat.factorial 6 : ℝ) * 6)) := by
      simp only [Finset.sum_range_succ, Finset.sum_range_zero]; norm_num [Nat.factorial]
    linarith
  have hf_hi : Real.exp (-0.1465 : ℝ) < 0.8638 := by
    have h := (exp_taylor6_enclosure (x := (-0.1465 : ℝ)) (by norm_num)).2
    have hnum : (∑ m ∈ Finset.range 6, (-0.1465 : ℝ) ^ m / (Nat.factorial m : ℝ)) +
        |(-0.1465 : ℝ)| ^ 6 * ((6 + 1 : ℕ) / ((Nat.factorial 6 : ℝ) * 6)) < 0.8638 := by
      simp only [Finset.sum_range_succ, Finset.sum_range_zero]; norm_num [Nat.factorial]
    linarith
  have hexp_lo : (0.8632 : ℝ) <
      Real.exp ((Real.exp (-(1 / 2 : ℝ)) + α_BKT_star / (2 * Real.pi)) * Real.log (Real.pi / 4)) :=
    lt_trans hf_lo (Real.exp_lt_exp.mpr harg_lo)
  have hexp_hi :
      Real.exp ((Real.exp (-(1 / 2 : ℝ)) + α_BKT_star / (2 * Real.pi)) * Real.log (Real.pi / 4)) <
      0.8638 :=
    lt_trans (Real.exp_lt_exp.mpr harg_hi) hf_hi
  have hR4_lo : (0.3032023 : ℝ) ^ 4 < Foundation.Bessel.R0 (2 / Real.pi) ^ 4 := by gcongr
  have hR4_hi : Foundation.Bessel.R0 (2 / Real.pi) ^ 4 < (0.3032026 : ℝ) ^ 4 := by gcongr
  rw [← α_BKT_star_fixedPt, alphaMap_eq_exp]
  refine ⟨?_, ?_⟩
  · calc (0.00729 : ℝ) < (0.3032023 : ℝ) ^ 4 * 0.8632 := by norm_num
      _ < Foundation.Bessel.R0 (2 / Real.pi) ^ 4 *
          Real.exp ((Real.exp (-(1 / 2 : ℝ)) + α_BKT_star / (2 * Real.pi)) *
            Real.log (Real.pi / 4)) :=
        mul_lt_mul'' hR4_lo hexp_lo (by norm_num) (by norm_num)
  · calc Foundation.Bessel.R0 (2 / Real.pi) ^ 4 *
          Real.exp ((Real.exp (-(1 / 2 : ℝ)) + α_BKT_star / (2 * Real.pi)) *
            Real.log (Real.pi / 4))
        < (0.3032026 : ℝ) ^ 4 * 0.8638 :=
        mul_lt_mul'' hR4_hi hexp_hi (by positivity) (Real.exp_pos _).le
      _ < 0.00731 := by norm_num

/-- **Tight kernel-certified enclosure of `1 / α_BKT_star`:**
`137.031 < 1 / α_BKT_star ∧ 1 / α_BKT_star < 137.033` (capturing `137.03205...` to 5+ digits!). -/
theorem inv_alpha_BKT_star_tight_bound :
    (137.031 : ℝ) < 1 / α_BKT_star ∧ 1 / α_BKT_star < 137.033 := by
  obtain ⟨halo, hahi⟩ := α_BKT_star_coarse_bound
  obtain ⟨hRlo, hRhi⟩ := R0_two_div_pi_tight_bound
  obtain ⟨helo, hehi⟩ := exp_neg_half_bound
  obtain ⟨hllo, hlhi⟩ := log_pi_div_four_bound
  have hpi_lo : (3.141592 : ℝ) < Real.pi := Real.pi_gt_d6
  have hpi_hi : Real.pi < 3.141593 := Real.pi_lt_d6
  have hdiv_lo : (0.00729 : ℝ) / (2 * 3.141593) < α_BKT_star / (2 * Real.pi) := by
    rw [div_lt_div_iff₀ (by norm_num) (by positivity)]
    nlinarith [halo, hpi_hi]
  have hdiv_hi : α_BKT_star / (2 * Real.pi) < (0.00731 : ℝ) / (2 * 3.141592) := by
    rw [div_lt_div_iff₀ (by positivity) (by norm_num)]
    nlinarith [hahi, hpi_lo]
  have hp_lo : (0.6076906 : ℝ) < Real.exp (-(1 / 2 : ℝ)) + α_BKT_star / (2 * Real.pi) := by
    linarith [helo, hdiv_lo, (by norm_num : (0.0011602 : ℝ) < 0.00729 / (2 * 3.141593))]
  have hp_hi : Real.exp (-(1 / 2 : ℝ)) + α_BKT_star / (2 * Real.pi) < 0.6076942 := by
    linarith [hehi, hdiv_hi, (by norm_num : (0.00731 : ℝ) / (2 * 3.141592) < 0.0011635)]
  have harg_lo : (-0.146798 : ℝ) <
      (Real.exp (-(1 / 2 : ℝ)) + α_BKT_star / (2 * Real.pi)) * Real.log (Real.pi / 4) := by
    nlinarith
  have harg_hi :
      (Real.exp (-(1 / 2 : ℝ)) + α_BKT_star / (2 * Real.pi)) * Real.log (Real.pi / 4) < -0.146796 := by
    nlinarith
  have hf_lo : (0.8634683 : ℝ) < Real.exp (-0.146798 : ℝ) := by
    have h := (exp_taylor6_enclosure (x := (-0.146798 : ℝ)) (by norm_num)).1
    have hnum : (0.8634683 : ℝ) <
        (∑ m ∈ Finset.range 6, (-0.146798 : ℝ) ^ m / (Nat.factorial m : ℝ)) -
        |(-0.146798 : ℝ)| ^ 6 * ((6 + 1 : ℕ) / ((Nat.factorial 6 : ℝ) * 6)) := by
      simp only [Finset.sum_range_succ, Finset.sum_range_zero]; norm_num [Nat.factorial]
    linarith
  have hf_hi : Real.exp (-0.146796 : ℝ) < 0.8634702 := by
    have h := (exp_taylor6_enclosure (x := (-0.146796 : ℝ)) (by norm_num)).2
    have hnum : (∑ m ∈ Finset.range 6, (-0.146796 : ℝ) ^ m / (Nat.factorial m : ℝ)) +
        |(-0.146796 : ℝ)| ^ 6 * ((6 + 1 : ℕ) / ((Nat.factorial 6 : ℝ) * 6)) < 0.8634702 := by
      simp only [Finset.sum_range_succ, Finset.sum_range_zero]; norm_num [Nat.factorial]
    linarith
  have hexp_lo : (0.8634683 : ℝ) <
      Real.exp ((Real.exp (-(1 / 2 : ℝ)) + α_BKT_star / (2 * Real.pi)) * Real.log (Real.pi / 4)) :=
    lt_trans hf_lo (Real.exp_lt_exp.mpr harg_lo)
  have hexp_hi :
      Real.exp ((Real.exp (-(1 / 2 : ℝ)) + α_BKT_star / (2 * Real.pi)) * Real.log (Real.pi / 4)) <
      0.8634702 :=
    lt_trans (Real.exp_lt_exp.mpr harg_hi) hf_hi
  have hR4_lo : (0.3032023 : ℝ) ^ 4 < Foundation.Bessel.R0 (2 / Real.pi) ^ 4 := by gcongr
  have hR4_hi : Foundation.Bessel.R0 (2 / Real.pi) ^ 4 < (0.3032026 : ℝ) ^ 4 := by gcongr
  have hα_lo : (0.3032023 : ℝ) ^ 4 * 0.8634683 < α_BKT_star := by
    rw [← α_BKT_star_fixedPt, alphaMap_eq_exp]
    exact mul_lt_mul'' hR4_lo hexp_lo (by norm_num) (by norm_num)
  have hα_hi : α_BKT_star < (0.3032026 : ℝ) ^ 4 * 0.8634702 := by
    rw [← α_BKT_star_fixedPt, alphaMap_eq_exp]
    exact mul_lt_mul'' hR4_hi hexp_hi (by positivity) (Real.exp_pos _).le
  have hα_pos : 0 < α_BKT_star := α_BKT_star_pos
  refine ⟨?_, ?_⟩
  · rw [lt_div_iff₀ hα_pos]; nlinarith [hα_hi]
  · rw [div_lt_iff₀ hα_pos]; nlinarith [hα_lo]

/-- Corollary: `137.02 < 1 / α_BKT_star < 137.05` and `137.0 < 1 / α_BKT_star < 137.1`. -/
theorem inv_alpha_BKT_star_enclosures :
    ((137.02 : ℝ) < 1 / α_BKT_star ∧ 1 / α_BKT_star < 137.05) ∧
    ((137.0 : ℝ) < 1 / α_BKT_star ∧ 1 / α_BKT_star < 137.1) := by
  obtain ⟨hlo, hhi⟩ := inv_alpha_BKT_star_tight_bound
  exact ⟨⟨by linarith, by linarith⟩, ⟨by linarith, by linarith⟩⟩

/-- Kernel-certified enclosure of the Schwinger-less PLM-frozen readout `1 / alphaMap 0`:
`136.99 < 1 / alphaMap 0 < 137.00` (certifying the positive Schwinger shift `136.994 → 137.032`). -/
theorem inv_alphaMap_zero_bound :
    (136.99 : ℝ) < 1 / alphaMap 0 ∧ 1 / alphaMap 0 < 137.00 := by
  obtain ⟨hRlo, hRhi⟩ := R0_two_div_pi_tight_bound
  obtain ⟨helo, hehi⟩ := exp_neg_half_bound
  obtain ⟨hllo, hlhi⟩ := log_pi_div_four_bound
  have harg_lo : (-0.146517 : ℝ) < Real.exp (-(1 / 2 : ℝ)) * Real.log (Real.pi / 4) := by
    nlinarith
  have harg_hi : Real.exp (-(1 / 2 : ℝ)) * Real.log (Real.pi / 4) < -0.146515 := by
    nlinarith
  have hf_lo : (0.863711 : ℝ) < Real.exp (-0.146517 : ℝ) := by
    have h := (exp_taylor6_enclosure (x := (-0.146517 : ℝ)) (by norm_num)).1
    have hnum : (0.863711 : ℝ) <
        (∑ m ∈ Finset.range 6, (-0.146517 : ℝ) ^ m / (Nat.factorial m : ℝ)) -
        |(-0.146517 : ℝ)| ^ 6 * ((6 + 1 : ℕ) / ((Nat.factorial 6 : ℝ) * 6)) := by
      simp only [Finset.sum_range_succ, Finset.sum_range_zero]; norm_num [Nat.factorial]
    linarith
  have hf_hi : Real.exp (-0.146515 : ℝ) < 0.863714 := by
    have h := (exp_taylor6_enclosure (x := (-0.146515 : ℝ)) (by norm_num)).2
    have hnum : (∑ m ∈ Finset.range 6, (-0.146515 : ℝ) ^ m / (Nat.factorial m : ℝ)) +
        |(-0.146515 : ℝ)| ^ 6 * ((6 + 1 : ℕ) / ((Nat.factorial 6 : ℝ) * 6)) < 0.863714 := by
      simp only [Finset.sum_range_succ, Finset.sum_range_zero]; norm_num [Nat.factorial]
    linarith
  have hexp_lo : (0.863711 : ℝ) < Real.exp (Real.exp (-(1 / 2 : ℝ)) * Real.log (Real.pi / 4)) :=
    lt_trans hf_lo (Real.exp_lt_exp.mpr harg_lo)
  have hexp_hi : Real.exp (Real.exp (-(1 / 2 : ℝ)) * Real.log (Real.pi / 4)) < 0.863714 :=
    lt_trans (Real.exp_lt_exp.mpr harg_hi) hf_hi
  have hR4_lo : (0.3032023 : ℝ) ^ 4 < Foundation.Bessel.R0 (2 / Real.pi) ^ 4 := by gcongr
  have hR4_hi : Foundation.Bessel.R0 (2 / Real.pi) ^ 4 < (0.3032026 : ℝ) ^ 4 := by gcongr
  have h0_eq : alphaMap 0 = Foundation.Bessel.R0 (2 / Real.pi) ^ 4 *
      Real.exp (Real.exp (-(1 / 2 : ℝ)) * Real.log (Real.pi / 4)) := by
    rw [alphaMap_eq_exp]; simp
  have h0_lo : (0.3032023 : ℝ) ^ 4 * 0.863711 < alphaMap 0 := by
    rw [h0_eq]; exact mul_lt_mul'' hR4_lo hexp_lo (by norm_num) (by norm_num)
  have h0_hi : alphaMap 0 < (0.3032026 : ℝ) ^ 4 * 0.863714 := by
    rw [h0_eq]; exact mul_lt_mul'' hR4_hi hexp_hi (by positivity) (Real.exp_pos _).le
  have h0_pos : 0 < alphaMap 0 := alphaMap_pos 0
  refine ⟨?_, ?_⟩
  · rw [lt_div_iff₀ h0_pos]; nlinarith [h0_hi]
  · rw [div_lt_iff₀ h0_pos]; nlinarith [h0_lo]

/-- Kernel-certified enclosure of the static trajectory readout `1 / alphaStatic`:
`143.0 < 1 / alphaStatic < 143.2` (quantitatively certifying the `~137` vs `~143` separation!). -/
theorem inv_alpha_static_bound :
    (143.0 : ℝ) < 1 / alphaStatic ∧ 1 / alphaStatic < 143.2 := by
  obtain ⟨hRlo, hRhi⟩ := R0_two_div_pi_tight_bound
  obtain ⟨helo, hehi⟩ := exp_neg_half_bound
  obtain ⟨hllo, hlhi⟩ := log_pi_div_four_bound
  have hns_eq : n_static (1 / 2) = 2 * (1 - Real.exp (-(1 / 2 : ℝ))) := by
    unfold n_static; ring
  have hns_lo : (0.7869386 : ℝ) < n_static (1 / 2) := by rw [hns_eq]; linarith
  have hns_hi : n_static (1 / 2) < 0.7869392 := by rw [hns_eq]; linarith
  have harg_lo : (-0.1901 : ℝ) < n_static (1 / 2) * Real.log (Real.pi / 4) := by nlinarith
  have harg_hi : n_static (1 / 2) * Real.log (Real.pi / 4) < -0.1900 := by nlinarith
  have hf_lo : (0.82687 : ℝ) < Real.exp (-0.1901 : ℝ) := by
    have h := (exp_taylor6_enclosure (x := (-0.1901 : ℝ)) (by norm_num)).1
    have hnum : (0.82687 : ℝ) <
        (∑ m ∈ Finset.range 6, (-0.1901 : ℝ) ^ m / (Nat.factorial m : ℝ)) -
        |(-0.1901 : ℝ)| ^ 6 * ((6 + 1 : ℕ) / ((Nat.factorial 6 : ℝ) * 6)) := by
      simp only [Finset.sum_range_succ, Finset.sum_range_zero]; norm_num [Nat.factorial]
    linarith
  have hf_hi : Real.exp (-0.1900 : ℝ) < 0.82696 := by
    have h := (exp_taylor6_enclosure (x := (-0.1900 : ℝ)) (by norm_num)).2
    have hnum : (∑ m ∈ Finset.range 6, (-0.1900 : ℝ) ^ m / (Nat.factorial m : ℝ)) +
        |(-0.1900 : ℝ)| ^ 6 * ((6 + 1 : ℕ) / ((Nat.factorial 6 : ℝ) * 6)) < 0.82696 := by
      simp only [Finset.sum_range_succ, Finset.sum_range_zero]; norm_num [Nat.factorial]
    linarith
  have hexp_lo : (0.82687 : ℝ) < Real.exp (n_static (1 / 2) * Real.log (Real.pi / 4)) :=
    lt_trans hf_lo (Real.exp_lt_exp.mpr harg_lo)
  have hexp_hi : Real.exp (n_static (1 / 2) * Real.log (Real.pi / 4)) < 0.82696 :=
    lt_trans (Real.exp_lt_exp.mpr harg_hi) hf_hi
  have hR4_lo : (0.3032023 : ℝ) ^ 4 < Foundation.Bessel.R0 (2 / Real.pi) ^ 4 := by gcongr
  have hR4_hi : Foundation.Bessel.R0 (2 / Real.pi) ^ 4 < (0.3032026 : ℝ) ^ 4 := by gcongr
  have hs_eq : alphaStatic = Foundation.Bessel.R0 (2 / Real.pi) ^ 4 *
      Real.exp (n_static (1 / 2) * Real.log (Real.pi / 4)) := by
    unfold alphaStatic
    rw [Real.rpow_def_of_pos (by positivity : (0 : ℝ) < Real.pi / 4)]
    ring_nf
  have hs_lo : (0.3032023 : ℝ) ^ 4 * 0.82687 < alphaStatic := by
    rw [hs_eq]; exact mul_lt_mul'' hR4_lo hexp_lo (by norm_num) (by norm_num)
  have hs_hi : alphaStatic < (0.3032026 : ℝ) ^ 4 * 0.82696 := by
    rw [hs_eq]; exact mul_lt_mul'' hR4_hi hexp_hi (by positivity) (Real.exp_pos _).le
  have hs_pos : 0 < alphaStatic := by
    rw [hs_eq]; exact mul_pos (by positivity) (Real.exp_pos _)
  refine ⟨?_, ?_⟩
  · rw [lt_div_iff₀ hs_pos]; nlinarith [hs_hi]
  · rw [div_lt_iff₀ hs_pos]; nlinarith [hs_lo]

/-- Complete certified numerical ordering separating the three readouts:
`1 / alphaMap 0 ∈ (136.99, 137.00) < 1 / α_BKT_star ∈ (137.031, 137.033) < 1 / alphaStatic ∈ (143.0, 143.2)`. -/
theorem inv_alpha_three_regime_ordering :
    1 / alphaMap 0 < 1 / α_BKT_star ∧ 1 / α_BKT_star < 1 / alphaStatic := by
  obtain ⟨_, h0hi⟩ := inv_alphaMap_zero_bound
  obtain ⟨hslo, hshi⟩ := inv_alpha_BKT_star_tight_bound
  obtain ⟨hstatlo, _⟩ := inv_alpha_static_bound
  exact ⟨by linarith, by linarith⟩

end AlphaContractionAndEnclosure

/-! ## Assembled Headline Theorems & Registered Rung-2 `NodeMeta` Entries -/

section RegisteredNodes

/-- Headline Theorem 1 (Part 1): Exact regular-lattice Green's identity `G_diff = 1 / z` on any
(finite or infinite) `z`-regular vertex type `V`, finite-`N` centered-Laplacian identity
`(1 - 1/N)/z`, thermodynamic limit `(1 - 1/N)/z → 1/z`, and true `K₅` Moore–Penrose pseudoinverse
`L⁺` witness (`L · k5Green = I - (1/5) J`, zero row sums, `G_{ii} - g_nn = (1 - 1/5)/4 = 1/5`). -/
theorem regular_lattice_green_identity_and_diamond_witness :
    (∀ {V : Type} {z : ℕ}, 0 < z →
      ∀ (neighbors : V → Finset V), (∀ i, (neighbors i).card = z) →
      ∀ (G : V → V → ℝ) (i : V) (g_nn : ℝ),
        (z : ℝ) * G i i - ∑ j ∈ neighbors i, G i j = 1 →
        (∀ j ∈ neighbors i, G i j = g_nn) →
        G i i - g_nn = 1 / (z : ℝ)) ∧
    (∀ {V : Type} {z : ℕ}, 0 < z → ∀ (N : ℕ)
      (neighbors : V → Finset V), (∀ i, (neighbors i).card = z) →
      ∀ (G : V → V → ℝ) (i : V) (g_nn : ℝ),
        (z : ℝ) * G i i - ∑ j ∈ neighbors i, G i j = 1 - 1 / (N : ℝ) →
        (∀ j ∈ neighbors i, G i j = g_nn) →
        G i i - g_nn = (1 - 1 / (N : ℝ)) / (z : ℝ)) ∧
    (∀ {z : ℕ}, z ≠ 0 →
      Tendsto (fun N : ℕ => (1 - 1 / (N : ℝ)) / (z : ℝ)) atTop (𝓝 (1 / (z : ℝ)))) ∧
    ((∀ i : Fin 5, (k5Neighbors i).card = 4) ∧
      (∀ i k : Fin 5, (4 : ℝ) * k5Green i k - ∑ j ∈ k5Neighbors i, k5Green j k =
        (if i = k then (1 : ℝ) else 0) - 1 / 5) ∧
      (∀ i : Fin 5, ∑ j : Fin 5, k5Green i j = 0) ∧
      (∀ i : Fin 5, k5Green i i - (-(1 / 25 : ℝ)) = (1 - 1 / (5 : ℝ)) / 4 ∧
        k5Green i i - (-(1 / 25 : ℝ)) = 1 / 5)) := by
  obtain ⟨h1, h2, _, h4, h5⟩ := k5_green_witness
  exact ⟨fun hz neighbors hreg G i g_nn hrow hnn =>
      regular_lattice_green_diff hz neighbors hreg G i g_nn hrow hnn,
    fun hz N neighbors hreg G i g_nn hrow hnn =>
      regular_lattice_green_diff_finite_N hz N neighbors hreg G i g_nn hrow hnn,
    fun hz => regular_lattice_green_diff_tendsto hz,
    ⟨h1, h2, h4, h5⟩⟩

/-- Headline Theorem 2 (Part 2): Both mixed half/full (`π / z`) and matched full/full & half/half
(`2π / z`) BKT variance ratios (transparently disclosing the factor-of-2 convention asymmetry),
`sigmaSq = 1 / 2` and `etaBKT = 1 / 4` at imported `K_BKT`, external algebraic selection
`(d + 1) · η(K_BKT) = 1 ↔ d = 3` (contrasted against `(d + 1) · varRG(K_BKT) = 1 ↔ d = 1`),
and `K_bulk 4 K_BKT = 16 / π²`, `K_cross 4 K_BKT = 8 / π²`. -/
theorem bkt_variance_ratio_and_d3_uniqueness :
    (∀ {z : ℕ} {K : ℝ}, z ≠ 0 → K ≠ 0 → halfVarLattice z K / varRG K = Real.pi / (z : ℝ)) ∧
    (∀ {z : ℕ} {K : ℝ}, z ≠ 0 → K ≠ 0 → fullVarLattice z K / varRG K = 2 * Real.pi / (z : ℝ)) ∧
    (∀ {z : ℕ} {K : ℝ}, z ≠ 0 → K ≠ 0 → halfVarLattice z K / etaBKT K = 2 * Real.pi / (z : ℝ)) ∧
    (∀ {z : ℕ}, z ≠ 0 → sigmaSq z Foundation.Rung1.K_BKT = 1 / 2) ∧
    etaBKT Foundation.Rung1.K_BKT = 1 / 4 ∧
    (∀ d : ℕ, ((d + 1 : ℕ) : ℝ) * etaBKT Foundation.Rung1.K_BKT = 1 ↔ d = 3) ∧
    (∀ d : ℕ, ((d + 1 : ℕ) : ℝ) * varRG Foundation.Rung1.K_BKT = 1 ↔ d = 1) ∧
    K_bulk 4 Foundation.Rung1.K_BKT = 16 / Real.pi ^ 2 ∧
    K_cross 4 Foundation.Rung1.K_BKT = 8 / Real.pi ^ 2 :=
  ⟨fun hz hK => base_mixed_half_over_full hz hK,
   fun hz hK => base_matched_full_over_full hz hK,
   fun hz hK => base_matched_half_over_half hz hK,
   fun hz => sigmaSq_at_K_BKT hz,
   etaBKT_at_K_BKT,
   z_mul_eta_eq_one_iff_d3,
   z_mul_varRG_eq_one_iff_d1,
   K_bulk_eq_sixteen_div_pi_sq,
   K_cross_eq_eight_div_pi_sq.1⟩

/-- Headline Theorem 3 (Part 3): Genuine `z`-dimensional `Measure.pi` star-graph von Mises
factorization with `U(1)` gauge shift invariance (`V = R₀(K)^z`, linked at `z = 4` to
`inv_R0_pow4_skeleton`), complete 3D diamond girth-6 chair-hexagon geometry & combinatorics
(no odd closed walks of length 1, 3, 5; no non-backtracking even walks of length 2, 4; complete
6-walk classification; simple `(0,1,2)` chair with `{111}` puckering; `24` oriented / `12`
unoriented with pairwise distinct 6-vertex sets / `6` per bond), and kernel-certified character
weight enclosures `R₀(2/π)⁶ ∈ (7.75e-4, 7.79e-4)` and `1 / R₀(2/π)² ∈ (10.86, 10.89)`. -/
theorem star_von_mises_and_diamond_girth6_chair_hexagon :
    (∀ (z : ℕ) (K θ₀ : ℝ),
      (∫ φ : Fin z → ℝ,
          (Real.exp (K * ∑ i : Fin z, Real.cos (φ i - θ₀)) * ∏ i : Fin z, Real.cos (φ i - θ₀))
          ∂(starCircleMeasure z)) /
        (∫ φ : Fin z → ℝ,
          Real.exp (K * ∑ i : Fin z, Real.cos (φ i - θ₀)) ∂(starCircleMeasure z)) =
        Foundation.Bessel.R0 K ^ z) ∧
    (∀ θ₀ : ℝ,
      (118.1 : ℝ) <
        1 / ((∫ φ : Fin 4 → ℝ,
            (Real.exp (Foundation.Rung1.K_BKT * ∑ i : Fin 4, Real.cos (φ i - θ₀)) *
              ∏ i : Fin 4, Real.cos (φ i - θ₀)) ∂(starCircleMeasure 4)) /
          (∫ φ : Fin 4 → ℝ,
            Real.exp (Foundation.Rung1.K_BKT * ∑ i : Fin 4, Real.cos (φ i - θ₀))
            ∂(starCircleMeasure 4))) ∧
      1 / ((∫ φ : Fin 4 → ℝ,
            (Real.exp (Foundation.Rung1.K_BKT * ∑ i : Fin 4, Real.cos (φ i - θ₀)) *
              ∏ i : Fin 4, Real.cos (φ i - θ₀)) ∂(starCircleMeasure 4)) /
          (∫ φ : Fin 4 → ℝ,
            Real.exp (Foundation.Rung1.K_BKT * ∑ i : Fin 4, Real.cos (φ i - θ₀))
            ∂(starCircleMeasure 4))) < 118.6) ∧
    ((∀ a : Fin 4, ¬ (∀ μ : Fin 3, diamondBondR a μ = 0)) ∧
      (∀ a b c : Fin 4, ¬ (∀ μ : Fin 3, diamondBondR a μ - diamondBondR b μ + diamondBondR c μ = 0)) ∧
      (∀ a b c d e : Fin 4, ¬ (∀ μ : Fin 3,
        diamondBondR a μ - diamondBondR b μ + diamondBondR c μ -
          diamondBondR d μ + diamondBondR e μ = 0))) ∧
    (∀ {a b : Fin 4}, (∀ μ, diamondBondR a μ - diamondBondR b μ = 0) → a = b) ∧
    (∀ {a b c d : Fin 4},
      (∀ μ, diamondBondR a μ - diamondBondR b μ + diamondBondR c μ - diamondBondR d μ = 0) →
      a ≠ b → b ≠ c → c ≠ d → d ≠ a → False) ∧
    (∀ {a₀ b₀ a₁ b₁ a₂ b₂ : Fin 4},
      (∀ μ : Fin 3,
        diamondBondR a₀ μ - diamondBondR b₀ μ + diamondBondR a₁ μ -
          diamondBondR b₁ μ + diamondBondR a₂ μ - diamondBondR b₂ μ = 0) →
      a₀ ≠ b₀ → b₀ ≠ a₁ → a₁ ≠ b₁ → b₁ ≠ a₂ → a₂ ≠ b₂ → b₂ ≠ a₀ →
      a₀ ≠ b₀ ∧ b₀ ≠ a₁ ∧ a₁ ≠ a₀ ∧ b₁ = a₀ ∧ a₂ = b₀ ∧ b₂ = a₁) ∧
    (Function.Injective (chairHexVertexR 0 1 2) ∧
      ∀ k : Fin 6, (∑ μ : Fin 3, chairHexVertexZ 0 1 2 k μ * Foundation.Rung2.δ 3 μ) =
        if k.1 % 2 = 0 then 0 else -1) ∧
    (orientedChairHexagons.card = 24 ∧
      unorientedChairHexagons.card = 12 ∧
      (∀ a : Fin 4, (chairHexagonsThroughBond a).card = 6) ∧
      (∀ t₁ ∈ unorientedChairHexagons, ∀ t₂ ∈ unorientedChairHexagons,
        chairHexVertexSet t₁ = chairHexVertexSet t₂ → t₁ = t₂)) ∧
    ((7.75e-4 : ℝ) < Foundation.Bessel.R0 (2 / Real.pi) ^ 6 ∧
      Foundation.Bessel.R0 (2 / Real.pi) ^ 6 < 7.79e-4) ∧
    ((10.86 : ℝ) < 1 / Foundation.Bessel.R0 (2 / Real.pi) ^ 2 ∧
      1 / Foundation.Bessel.R0 (2 / Real.pi) ^ 2 < 10.89) :=
  ⟨fun z K θ₀ => star_graph_von_mises_expectation_pi z K θ₀,
   fun θ₀ => star_graph_diamond_skeleton_bound θ₀,
   ⟨diamond_no_closed_walk_odd, diamond_no_closed_walk_3, diamond_no_closed_walk_5⟩,
   fun h => diamond_no_closed_walk_2 h,
   fun h hab hbc hcd hda => diamond_no_closed_walk_4 h hab hbc hcd hda,
   fun h h0 h1 h2 h3 h4 h5 => diamond_closed_walk_6_classification h h0 h1 h2 h3 h4 h5,
   ⟨chairHex_012_witness.2.1, chairHex_012_witness.2.2⟩,
   diamond_chair_hexagon_combinatorics,
   hexagon_fugacity_bound,
   star_to_hexagon_ratio_bound⟩

/-- Headline Theorem 4 (Part 4): FTC integral-average identity for `n_static` plus strict
PLM-freezing vs. static trajectory exponent and `1 / α` separation inequalities. -/
theorem plm_freezing_vs_static_trajectory_separation :
    (∀ {s : ℝ}, 0 < s → n_static s = (1 / s) * ∫ t in (0 : ℝ)..s, Real.exp (-t)) ∧
    (∀ {s : ℝ}, 0 < s → n_living s < n_static s) ∧
    (∀ {V b s : ℝ}, 0 < V → 0 < b → b < 1 → 0 < s →
      1 / (V * b ^ (n_living s)) < 1 / (V * b ^ (n_static s))) ∧
    1 / (Foundation.Bessel.R0 (2 / Real.pi) ^ 4 * (Real.pi / 4) ^ (n_living (1 / 2))) <
      1 / (Foundation.Bessel.R0 (2 / Real.pi) ^ 4 * (Real.pi / 4) ^ (n_static (1 / 2))) :=
  ⟨fun hs => n_static_eq_avg_integral hs,
   fun hs => n_living_lt_n_static hs,
   fun hV hb0 hb1 hs => inv_alpha_living_lt_static hV hb0 hb1 hs,
   inv_alpha_diamond_living_lt_static⟩

/-- Headline Theorem 5 (Part 5): Self-consistent bare-BKT contraction map (`L = 1 / 1000`),
unique Banach fixed point `α_BKT_star` on `[0, 1]` (and `[0, ∞)`), iteration convergence on `[0, 1]`
with explicit geometric rate `(1 / 1000)^n`, and tight kernel-certified enclosures
`137.031 < 1 / α_BKT_star < 137.033` vs `136.99 < 1 / alphaMap 0 < 137.00` vs
`143.0 < 1 / alphaStatic < 143.2`. -/
theorem alpha_bkt_contraction_fixed_point_and_enclosure :
    Set.MapsTo alphaMap (Set.Icc (0 : ℝ) 1) (Set.Ioo (0 : ℝ) 1) ∧
    StrictAnti alphaMap ∧
    (∀ {x y : ℝ}, 0 ≤ x → 0 ≤ y → |alphaMap x - alphaMap y| ≤ (1 / 1000 : ℝ) * |x - y|) ∧
    (∃! α, α ∈ Set.Icc (0 : ℝ) 1 ∧ alphaMap α = α) ∧
    (∀ {α : ℝ}, 0 ≤ α → alphaMap α = α → α = α_BKT_star) ∧
    (∀ α₀ ∈ Set.Icc (0 : ℝ) 1, Tendsto (fun n => alphaMap^[n] α₀) atTop (𝓝 α_BKT_star)) ∧
    (∀ α₀ ∈ Set.Icc (0 : ℝ) 1, ∀ n : ℕ,
      |alphaMap^[n] α₀ - α_BKT_star| ≤ (1 / 1000 : ℝ) ^ n * |α₀ - α_BKT_star|) ∧
    ((0.3032023 : ℝ) < Foundation.Bessel.R0 (2 / Real.pi) ∧
      Foundation.Bessel.R0 (2 / Real.pi) < 0.3032026) ∧
    ((137.031 : ℝ) < 1 / α_BKT_star ∧ 1 / α_BKT_star < 137.033) ∧
    ((136.99 : ℝ) < 1 / alphaMap 0 ∧ 1 / alphaMap 0 < 137.00) ∧
    ((143.0 : ℝ) < 1 / alphaStatic ∧ 1 / alphaStatic < 143.2) :=
  ⟨alphaMap_mapsTo_Ioo,
   alphaMap_strictAnti,
   fun hx hy => alphaMap_lipschitz_nonneg hx hy,
   alphaMap_banach_fixedPoint_and_convergence.1,
   fun h0 hfp => α_BKT_star_unique_nonneg h0 hfp,
   alphaMap_banach_fixedPoint_and_convergence.2.1,
   alphaMap_banach_fixedPoint_and_convergence.2.2,
   R0_two_div_pi_tight_bound,
   inv_alpha_BKT_star_tight_bound,
   inv_alphaMap_zero_bound,
   inv_alpha_static_bound⟩

def node_regular_lattice_green_identity : NodeMeta :=
  { decl := ``regular_lattice_green_identity_and_diamond_witness,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: arbitrary (finite or infinite) z-regular vertex type V with neighborhood map neighbors : V → Finset V; infinite-lattice diagonal row equation z · G(i,i) − ∑_{j ∈ N(i)} G(i,j) = 1; finite-N centered-Laplacian row equation = 1 − 1/N; true K₅ Moore–Penrose pseudoinverse k5Green i j = if i = j then 4/25 else -1/25",
      "SCOPE: proves G(i,i) − g_nn = 1 / z without [Fintype V], proves finite-N centered identity (1 − 1/N) / z and its thermodynamic limit (1 − 1/N)/z → 1/z as N → ∞, and proves the full K₅ matrix equation L · k5Green = I − (1/5) J with zero row sums and G(i,i) − g_nn = (1 − 1/5)/4 = 1/5; does NOT construct an explicit infinite-volume 3D diamond Green's kernel"
    ],
    title := "EXACT REGULAR-LATTICE GREEN'S IDENTITY (G_diff = 1 / z ON ARBITRARY V, FINITE-N CENTERED IDENTITY, N → ∞ LIMIT & TRUE K₅ MOORE–PENROSE PSEUDOINVERSE WITNESS)",
    paper := "Foundation/Rung2_Matter_3D/AlphaSkeletonAndHexagonLoop.lean (Module 42, Part 1)" }

def node_bkt_variance_ratio_and_d3_uniqueness : NodeMeta :=
  { decl := ``bkt_variance_ratio_and_d3_uniqueness,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung1.K_BKT = 2 / π (Nelson–Kosterlitz 2D-XY marginality value, Critical.lean / NelsonKosterlitz.lean — NOT derived from first principles)",
      "HYPOTHESIS [H-STIFF] & FACTOR-OF-2 DISCLOSURE: identifying lattice stiffness K with K_BKT stays an external physics hypothesis; halfVarLattice z K = 1 / (z K) = (1/2) ⟨Δθ²⟩_harm is a HALF-variance whereas varRG K = 1 / (π K) is a FULL continuum variance prefactor (half-variance etaBKT K = 1 / (2 π K)) — thus the mixed half/full ratio is π / z (paper.tex Eq. 720) while matched full/full and half/half ratios are BOTH 2π / z (= π / 2 at z = 4)",
      "EXTERNAL ANSATZ: z · η = 1 is an external algebraic selection condition (selecting d = 3, z = 4 at η = 1/4, contrasted against z · varRG = 1 selecting d = 1, z = 2); sigmaSq z K = halfVarLattice z K / (π / z) = varRG K is an elementary algebraic rewrite",
      "SCOPE: certifies both mixed (π / z) and matched (2π / z) variance ratios, sigmaSq z K_BKT = 1 / 2, etaBKT K_BKT = 1 / 4, both selection equivalences ((d+1)·η = 1 ↔ d = 3 and (d+1)·varRG = 1 ↔ d = 1), and K_bulk 4 K_BKT = 16 / π², K_cross 4 K_BKT = 8 / π²"
    ],
    title := "BKT VARIANCE RATIOS (MIXED HALF/FULL π/z VS. MATCHED FULL/FULL 2π/z), EXTERNAL SELECTION CONDITION (z·η = 1 ↔ d = 3) & K_bulk / K_cross IDENTITIES (K_BKT imported; [H-STIFF] hypothesized)",
    paper := "Foundation/Rung2_Matter_3D/AlphaSkeletonAndHexagonLoop.lean (Module 42, Part 2)" }

def node_star_von_mises_and_diamond_girth6_chair_hexagon : NodeMeta :=
  { decl := ``star_von_mises_and_diamond_girth6_chair_hexagon,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung1.K_BKT = 2 / π (Critical.lean); rides Foundation.Bessel.R0, R0_two_div_pi_bound, inv_R0_pow4_skeleton (Bessel.lean, R0Interval.lean) and Foundation.Rung2.δ (Diamond.lean)",
      "SCOPE: proves genuine z-dimensional Measure.pi Fubini star-graph factorization with U(1) shift invariance in central phase θ₀ (V = R₀(K)^z, linked at z = 4 to inv_R0_pow4_skeleton); on A-rooted alternating bond sums over Foundation.Rung2.δ proves girth ≥ 6 (no odd walks of length 1, 3, 5; no non-backtracking even walks of length 2, 4), complete 6-walk chair classification, simple (0,1,2) chair with {111} puckering, exact combinatorics (24 oriented / 12 unoriented with pairwise distinct 6-vertex sets / 6 per bond), and kernel-certified 6-bond character-weight enclosures R₀(2/π)⁶ ∈ (7.75e-4, 7.79e-4) and 1 / R₀(2/π)² ∈ (10.86, 10.89); does NOT derive the full interacting high-T loop expansion"
    ],
    title := "GENUINE z-DIMENSIONAL Measure.pi STAR-GRAPH VON MISES FACTORIZATION (U(1)-INVARIANT V = R₀(K)^z), EXACT 3D DIAMOND GIRTH-6 CHAIR HEXAGON GEOMETRY & COMBINATORICS (24 / 12 / 6), AND 6-BOND CHARACTER WEIGHT ENCLOSURES",
    paper := "Foundation/Rung2_Matter_3D/AlphaSkeletonAndHexagonLoop.lean (Module 42, Part 3)" }

def node_plm_freezing_vs_static_trajectory_separation : NodeMeta :=
  { decl := ``plm_freezing_vs_static_trajectory_separation,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: structural exponent definitions n_living s = exp(-s) (PLM freezing endpoint) and n_static s = (1 − exp(-s)) / s (certified via FTC to equal (1/s) ∫₀ˢ exp(-t) dt); the l = 1 (s = 1/2) placement is a structural definition, NOT derived from first principles",
      "SCOPE: proves n_static s = (1/s) ∫₀ˢ exp(-t) dt, universal strict inequality n_living s < n_static s for all s > 0, and corollary 1 / (V · b^(n_living s)) < 1 / (V · b^(n_static s)) for all V > 0, 0 < b < 1, s > 0, instantiated at V = R₀(2/π)⁴, b = π / 4, s = 1/2"
    ],
    title := "STRICT PLM-FREEZING VS. STATIC TRAJECTORY INTEGRAL INEQUALITY (n_static = (1/s) ∫₀ˢ e⁻ᵗ dt, n_living < n_static & 1 / α_living < 1 / α_static)",
    paper := "Foundation/Rung2_Matter_3D/AlphaSkeletonAndHexagonLoop.lean (Module 42, Part 4)" }

def node_alpha_bkt_contraction_fixed_point_and_enclosure : NodeMeta :=
  { decl := ``alpha_bkt_contraction_fixed_point_and_enclosure,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung1.K_BKT = 2 / π (Critical.lean / NelsonKosterlitz.lean); rides Foundation.Bessel.I0_taylor_le & I1_taylor_le (R0Interval.lean) without modifying R0Interval.lean",
      "HYPOTHESIS [H-STIFF] & STRUCTURAL DEFINITIONS: [H-STIFF] stays a physics hypothesis; the l = 1 (s = 1/2) PLM freezing exponent exp(-1/2) and the Schwinger placement α / (2π) inside alphaMap are STRUCTURAL DEFINITIONS (never claimed to be derived from first principles)",
      "SCOPE: proves alphaMap maps [0,1] into (0,1), is strictly decreasing, is a strict contraction (L = 1/1000) on [0,1] (and [0,∞)), has a unique Banach fixed point α_BKT_star on [0,1] (and on [0,∞)) with iteration convergence on [0,1] at explicit geometric rate (1/1000)^n via ContractingWith.exists_fixedPoint / fixedPoint, and proves local kernel-certified enclosures R₀(2/π) ∈ (0.3032023, 0.3032026), 1 / α_BKT_star ∈ (137.031, 137.033) (hence (137.02, 137.05) and (137.0, 137.1)), 1 / alphaMap 0 ∈ (136.99, 137.00), and 1 / alphaStatic ∈ (143.0, 143.2)"
    ],
    title := "SELF-CONSISTENT BARE-BKT CONTRACTION MAP (L ≤ 1/1000), UNIQUE BANACH FIXED POINT α_BKT_star WITH EXPLICIT GEOMETRIC RATE & TIGHT KERNEL ENCLOSURE 1 / α_BKT_star ∈ (137.031, 137.033) (structural definition; K_BKT imported, [H-STIFF] hypothesized)",
    paper := "Foundation/Rung2_Matter_3D/AlphaSkeletonAndHexagonLoop.lean (Module 42, Part 5)" }

end RegisteredNodes

end Foundation.Rung2.AlphaSkeletonAndHexagonLoop
