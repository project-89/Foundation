/-
Rung 2 (matter / 3D) — WEYL–DIAMOND LIE-THEORY BRIDGE (`A_d ↔ SU(d+1)` CARTAN MATRIX, ROOT
SYSTEM, FUNDAMENTAL CHARACTER & WEYL DENOMINATOR), PURE-GAUGE / CHIRAL / SIMPLEX-ISOTROPY
OBSTRUCTIONS (`LT-36`, `LT-173`, `LT-215`), BESSEL RÉNYI-2 SPECTRAL PURITY & CALABRESE–CARDY
ENTANGLEMENT MONOTONICITY (`LT-68`), AND KOIDE / BKT ESSENTIAL-SINGULARITY MASS ALGEBRA (Module 35).

Formalizes three major analytical pillars and three exact legacy obstruction/no-go theorems from the
Coherence Lattice canon directly atop `Foundation.Rung2.δ` (`Diamond.lean`),
`Foundation.Rung2.Simplex`, Module 29B's `diamondStructFactor` & `diamondFccPair`, and
`Foundation.Bessel` (`Bessel`, `BesselDeriv`, `EntropySpectrum`, `ChannelCapacity`, `R0Monotone`):

1. **Weyl–Diamond Lie-Theory Bridge (`LT-87`) & Gauge / Chiral Obstructions (`LT-36`, `LT-173`)
   (`weyl_diamond_a_d_cartan_roots_character_and_denominator`, `rung := 2, root := .mathematics`):**
   - **(1a) General-`d` Equiangular `d`-Simplex ⇒ Exact `A_d` Cartan Matrix & Root System:**
     For ANY dimension `d : ℕ` and ANY equiangular family `δ : Fin (d + 1) → V` in a real
     inner-product space with `⟪δ i, δ i⟫ = s`, `⟪δ i, δ j⟫ = c` (`i ≠ j`), and normalized
     difference scale `s - c = 1`:
     1. Zero-sum specialization via `Foundation.Rung2.Simplex.equiangular_zero_sum_inner`:
        `∑ i, δ i = 0 → s = d / (d + 1) ∧ c = -1 / (d + 1)`;
     2. Exact index-coincidence inner product formula:
        `⟪δ a - δ b, δ p - δ q⟫ = δ_{ap} - δ_{aq} - δ_{bp} + δ_{bq}`;
     3. Simple roots `β i := δ i.succ - δ i.castSucc` (`i : Fin d`) have exact `A_d` Cartan
        Gram matrix `⟪β i, β j⟫ = 2` (`i = j`), `-1` (`|i - j| = 1`), `0` (`|i - j| ≥ 2`);
     4. Every root `δ a - δ b` (`a ≠ b`) has exact squared length `2`, pairwise root inner products
        lie in `{-2, -1, 0, 1, 2}`, and distinct index pairs `(a, b) ≠ (p, q)` (`a ≠ b, p ≠ q`)
        yield distinct root vectors `δ a - δ b ≠ δ p - δ q`;
     5. Exact positive root count: `Finset.card { p : Fin (d+1) × Fin (d+1) | p.1 < p.2 } = d * (d + 1) / 2`.
   - **(1b) Concrete 3D Diamond (`d = 3`, `A_3 ↔ SU(4)`) Bridge to `Foundation.Rung2.δ` & `Simplex`:**
     With normalized diamond vectors `normDiamondBond a μ := (1 / 2) * (δ a μ : ℝ)` (`‖δ̃_a‖² = 3/4`,
     `δ̃_a · δ̃_b = -1/4`, `s - c = 1`, `∑ δ̃_a = 0`):
     1. Exact `3 × 3` `A_3` Cartan matrix `!![2, -1, 0; -1, 2, -1; 0, -1, 2]` with `det = 4`;
     2. Exact unimodular integer-entry `ℝ`-matrix `T = !![-1, 0, 0; -1, -1, 0; -1, -1, -1]`
        (`det T = -1`) mapping `A_3` simple roots `β` onto the 3D diamond FCC Bravais basis
        `a_j = δ̃_0 - δ̃_{j+1}` (`a_j = ∑_i T_{ji} • β_i`), satisfying BOTH `T * C * Tᵀ = I_3 + J_3`
        (`det = 4`) AND the direct Gram identity `⟪a_j, a_k⟫ = diamondBravaisGramA3 j k`.
   - **(1c) Direct Bridge to Module 29B: `SU(4)` Fundamental Character & Weyl Denominator Factorization:**
     1. For `cartanAngle a_lat k a := a_lat * ∑ μ, diamondBondVec a μ * k μ`, proves exact Cartan
        hyperplane tracelessness `∑ a : Fin 4, cartanAngle a_lat k a = 0`, exact difference identity
        `cartanAngle a_lat k a - cartanAngle a_lat k b = a_lat * ∑ μ, (δ_a - δ_b)_μ k_μ`, and
        `diamondStructFactor a_lat k = su4FundChar (cartanAngle a_lat k)`;
     2. Exact bijection between Module 29B's `diamondFccPair : Fin 6 → Fin 4 × Fin 4` and the
        `6 = 3 * 4 / 2` positive `A_3` root pairs `{ p : Fin 4 × Fin 4 | p.1 < p.2 }`;
     3. **Exact `SU(4)` Weyl Denominator Factorization & Chamber-Wall Characterization:**
        Defining `su4WeylDenom θ := ∏ p : Fin 6, (exp(i θ_{p.1}) - exp(i θ_{p.2}))`, proves
        `Complex.normSq (su4WeylDenom (cartanAngle a_lat k)) = diamondWeylDenomSq a_lat k`,
        `0 ≤ diamondWeylDenomSq a_lat k`, exact chamber-wall zero equivalence
        `diamondWeylDenomSq a_lat k = 0 ↔ ∃ p n, cartanAngle a_lat k p.1 - cartanAngle a_lat k p.2 = 2π n`,
        vanishing at Module 29B's X-point `![π/2, 0, 0]` (`a_lat = 1`), and strict positivity (`> 0`)
        at the interior witness `![π/4, π/8, 0]`.
   - **(1d) Exact Legacy Gauge & Chiral Obstructions (`LT-36` & `LT-173`):**
     1. **`LT-36` Pure-Gauge Loop Flatness (4-Cycle Plaquettes & 6-Cycle Diamond Hexagons):** For ANY
        group `G` and vertex frames `g_k : G`, vertex-induced links `U_{ij} = g_i⁻¹ g_j` give
        identically trivial holonomy `= 1` on both 4-cycles and 6-cycles; instantiated on orthogonal
        matrices `R_k : Matrix (Fin n) (Fin n) ℝ` (`R_kᵀ * R_k = 1`), `U_{ij} = R_iᵀ * R_j` yields
        `P = 1` (`F_{μν} ≡ 0`), proving independent edge link variables are required for nonzero
        Yang–Mills curvature;
     2. **`LT-173` Chiral Symmetry Expectation No-Go & Pauli Witness:** For ANY Hermitian
        `H : Matrix (Fin n) (Fin n) ℂ` (`Hᴴ = H`) anticommuting with `τ` (`τ * H + H * τ = 0`) and
        ANY eigenstate `H *ᵥ ψ = E • ψ` with real `E ≠ 0`, proves `dotProduct (star ψ) (τ *ᵥ ψ) = 0`,
        packaged with the non-vacuous `2 × 2` Pauli witness `H = σ_x`, `τ = σ_z`, `ψ = ![1, 1]`,
        `E = 1` (`‖ψ‖² = 2`).

2. **Bessel Rényi-2 Spectral Purity, Calabrese–Cardy Entanglement Growth (`LT-68`), Koide / Brannen
   Algebra, `LT-215` Quadratic Simplex-Isotropy Equal-Mass No-Go, & BKT Mass Functional
   (`bessel_renyi2_spectral_purity_and_koide_bkt_mass_algebra`, `rung := 2, root := .mathematics`):**
   - **(2a) Exact `LT-68` Bessel Rényi-2 Squared-Kernel Integral, Spectral Purity, Monotonicity & Strict Concavity:**
     Directly on `ChannelCapacity.lean`'s `renyi2 K = 2K - log I₀(2K)` and
     `besselSpectralPurity K := Real.exp (-(2 * K)) * I0 (2 * K)` (reusing `Foundation.Bessel.I0_zero`):
     1. Exact squared-kernel integral representations (continuum `L²` norm of the von Mises transfer
        kernel): `I0 (2 * K) = (1 / π) * ∫ θ in 0..π, (Real.exp (K * Real.cos θ)) ^ 2` and
        `besselSpectralPurity K = (1 / π) * ∫ θ in 0..π, (Real.exp (K * (Real.cos θ - 1))) ^ 2`,
        plus `besselSpectralPurity K = Real.exp (-renyi2 K)` and `renyi2 K = channelCapacity (2 * K) + 2 * K * (1 - R0 (2 * K))`;
     2. Normalization at `K = 0`: `besselSpectralPurity 0 = 1`, `renyi2 0 = 0`;
     3. Exact bounds: `0 < besselSpectralPurity K` everywhere, and strictly `besselSpectralPurity K < 1`
        and `0 < renyi2 K` for every `K > 0`;
     4. Exact derivatives for EVERY `K : ℝ`:
        `HasDerivAt renyi2 (2 * (1 - R0 (2 * K))) K` and
        `HasDerivAt besselSpectralPurity (-(2 * besselSpectralPurity K * (1 - R0 (2 * K)))) K`;
     5. Strict coupling monotonicity on `[0, ∞)`: `StrictMonoOn renyi2 (Set.Ici 0)` and
        `StrictAntiOn besselSpectralPurity (Set.Ici 0)`;
     6. Exact negative second derivative on `(0, ∞)` AND Mathlib **`StrictConcaveOn ℝ (Set.Ici 0) renyi2`**.
   - **(2b) Exact `LT-57` / `LT-68` Mass-Gap & Calabrese–Cardy Entanglement Growth Sign Law:**
     Directly on `EntropySpectrum.lean`'s `massGap K = log (I0 K / I1 K)` (`= -log (R0 K)` for `K > 0`)
     with `calabreseCardySat K := -(1 / 6) * Real.log (massGap K)`:
     For every `K > 0`, proves `0 < massGap K`, exact derivative
     `HasDerivAt calabreseCardySat ((1 - R0 K ^ 2 - R0 K / K) / (6 * massGap K * R0 K)) K`,
     strict positivity `> 0`, and `StrictMonoOn calabreseCardySat (Set.Ioi 0)` (`LT-68` Thm 6.1).
   - **(2c) Exact Koide Bounds, Brannen `Q = 2/3` Cone Identity, `LT-215` Quadratic Isotropy No-Go, & BKT Mass Functional:**
     1. For `koideQ m₁ m₂ m₃ := (m₁ + m₂ + m₃) / (√m₁ + √m₂ + √m₃)²` on `m₁, m₂, m₃ ≥ 0` with
        `0 < m₁ + m₂ + m₃`: universal bracket `1 / 3 ≤ koideQ m₁ m₂ m₃ ≤ 1`, with sharp witnesses
        `koideQ m m m = 1 / 3` and `koideQ m 0 0 = 1` (`m > 0`);
     2. **Exact Brannen–Koide `Q = 2/3` Cone Identity:** For any `M > 0` and `δ : ℝ`, `∑ r_k = 3 √M`,
        `∑ r_k² = 6 M`, and whenever `r_k ≥ 0`, **`koideQ (r₀²) (r₁²) (r₂²) = 2 / 3` identically**
        (with concrete strictly positive witness at `M = 1, δ = 0`, where `r₀ = 1 + √2 > r₁ = r₂ = 1 - √2 / 2 > 0`);
     3. **`LT-215` 3D Diamond Quadratic (Rank-2) Simplex-Isotropy Equal-Mass No-Go & Rank-4 Contrast:**
        For unit tetrahedral bonds `unitDiamondBond a μ := diamondBondVec a μ / √3`, proves unit norm
        (`∑_μ ê_{a,μ}² = 1`), exact rank-2 isotropy tensor (`∑_a ê_{a,μ} ê_{a,ν} = (4/3) δ_{μν}`),
        exact normal & in-plane quadratic invariants for EVERY unit plane normal `n ∈ S²`
        (`∑_a (ê_a · n)² = 4 / 3`, `∑_a (1 - (ê_a · n)²) = 8 / 3`, per-bond mean `(1/4) ∑_a (1 - (ê_a · n)²) = 2 / 3`),
        equal-mass `Q = 1/3` collapse for ANY positive mass functional `f` of that quadratic rank-2
        projection invariant on three planes, AND the explicit `{100}` vs `{111}` rank-4 quartic
        anisotropy contrast (`∑_a (ê_a · n_{100})^4 = 4/9 ≠ 28/27 = ∑_a (ê_a · n_{111})^4`);
     4. **BKT Essential-Singularity Mass Functional (`koide_frame_dressing` / `mass_spectrum_diamond`):**
        For `bktMassFunc α_sub t := Real.exp (-π / √t) * t ^ α_sub`: positivity for `t > 0`, exact
        positive derivative & `StrictMonoOn (bktMassFunc α_sub) (Set.Ioi 0)` for `α_sub ≥ 0`,
        **full essential-singularity collapse `Tendsto (bktMassFunc α_sub) (𝓝[>] 0) (𝓝 0)` for EVERY
        real `α_sub : ℝ`** (dominating arbitrary powers `t^α_sub`, including `α_sub = 0` and
        `α_sub < 0`), and strict ordering of both the postulated Casimir arguments
        `0 < 3/4 < 15/4 < 15 < 30(1 - ε/10) < 30` and their `bktMassFunc α_sub` values (`α_sub ≥ 0, 0 < ε < 5`).

HARD BOUNDARY (do not round up):
- **Lie-Theory & Gauge Scope (Part 1):** Proves exact algebraic Cartan-matrix, root-system,
  unimodular Bravais-to-root, Cartan-character, `SU(4)` Weyl-denominator factorization &
  chamber-wall (`LT-87`), pure-gauge loop flatness (`LT-36`), and chiral-anticommutator no-go
  (`LT-173`) identities. Does NOT formalize Mathlib `LieAlgebra` representation theory, Standard
  Model chiral `SU(3)_c × SU(2)_L × U(1)_Y` gauge anomaly cancellation, Weinberg angle `θ_W`, or
  W/Z boson masses. Note also that the 3D diamond crystal (`Fd-3m`) is globally centrosymmetric
  (inversion centers at bond midpoints swap sublattices `A ↔ B`).
- **Bessel Spectral Entropy & Calabrese–Cardy Scope (Part 2a–2b):** Proves exact squared-kernel
  integral representations (`I₀(2K) = (1/π) ∫₀^π (e^{K cos θ})² dθ`), derivatives, strict coupling
  monotonicity, and Mathlib `StrictConcaveOn ℝ (Set.Ici 0)` directly on `ChannelCapacity.renyi2`
  and `EntropySpectrum.massGap` (no CLR ODE dynamics are invoked here). The discrete Bessel
  Fourier-series Parseval sum `∑_{n ∈ ℤ} I_n(K)² = I₀(2K)` (identifying `renyi2 K` with
  `-log ∑ p_n²`) remains unformalized (carried from `ChannelCapacity.lean`). The identification of
  `-(1/6) log(massGap K)` with 1D quantum spin-chain entanglement entropy invokes the external
  continuum Calabrese–Cardy CFT formula (labeled `HYPOTHESIS` in `LT-68` Thm 5.2); NO quantum
  Hilbert-space tensor-product entanglement or Bell/CHSH inequality violation (`2√2`) is formalized.
- **Koide / `LT-215` / BKT / 3-Generation Postulate Boundary (Part 2c):** Proves pure algebraic,
  geometric, and calculus theorems for `koideQ`, Brannen's `Q = 2/3` cone, and `bktMassFunc`.
  On `LT-215`, the equal-mass `Q = 1/3` no-go theorem rules out any positive mass functional of
  the **quadratic (rank-2) tetrahedral bond-projection invariant** `∑_a (1 - (ê_a · n)²)`
  (equivalently `∑_a (ê_a · n)²`); higher-rank (`∑_a (ê_a · n)^4`, explicitly witnessed as
  `4/9 ≠ 28/27` on `{100}` vs `{111}`) and non-quadratic (`∑_a |ê_a · n|`) tetrahedral plane
  invariants are NOT isotropic because `T_d ⊊ SO(3)`. This module does **NOT** derive from first
  principles why physical leptons/protons correspond to path classes `j = (1/2, 3/2, 5)` or
  hedgehog `15.036`, nor prove from Kosterlitz RG that `z R₀⁴` replaces continuum `η = 1/4`
  (postulated physical identifications per `NUMEROLOGY_AUDIT.md`). Furthermore, legacy `LT-216`
  (`koide_frame_dressing/paper.tex`) contains unresolved structural gaps not endorsed here: two
  hexagons sharing 1 bond have `6 + 6 - 1 = 11` distinct bonds (not `10`, while an outer `10`-cycle
  has `0` shared bonds), and `j = 5` is integer spin rather than half-integer fermion spin.
- **Rooting classification:** Both master theorems are honestly marked `root := .mathematics`
  (building on `Foundation.Rung2.δ`, `Foundation.Rung2.Simplex`, Module 29B, and `Foundation.Bessel`).

HONEST STATUS: `proven` (kernel-certified, no axioms beyond `[propext, Classical.choice, Quot.sound]`,
zero `sorry`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.BesselDeriv
import Foundation.Rung0_Substrate.EntropySpectrum
import Foundation.Rung0_Substrate.ChannelCapacity
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung2_Matter_3D.Diamond
import Foundation.Rung2_Matter_3D.Simplex
import Foundation.Rung2_Matter_3D.DiamondEmergentMetricAndSpin2

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung2.WeylDiamondLieAndBesselRenyiKoide

open Real intervalIntegral MeasureTheory Filter Topology BigOperators
open scoped RealInnerProductSpace Matrix
open Foundation.Meta Foundation.Bessel Foundation.Rung2 Foundation.Rung2.DiamondEmergentMetric

noncomputable section

/-! ## Part 1: Weyl–Diamond Lie-Theory Bridge (`LT-87`) & Gauge / Chiral Obstructions (`LT-36`, `LT-173`) -/

section WeylDiamondBridge

/-- General-`d` `A_d` Cartan matrix entry `C_{ij} = 2 δ_{ij} - δ_{|i-j|, 1}`. -/
def cartanEntryAd (i j : ℕ) : ℝ :=
  if i = j then 2
  else if i + 1 = j ∨ j + 1 = i then -1
  else 0

/-- General-`d` simple root difference `β_i = δ_{i+1} - δ_i` for an equiangular simplex `δ`. -/
def simplexSimpleRoot {d : ℕ} {V : Type*} [AddCommGroup V]
    (δ : Fin (d + 1) → V) (i : Fin d) : V :=
  δ i.succ - δ i.castSucc

/-- **Bridge to `Foundation.Rung2.Simplex.equiangular_zero_sum_inner`:**
For any zero-sum equiangular `(d + 1)`-vector simplex with normalized difference scale `s - c = 1`,
the squared norm and off-diagonal inner product are pinned to `s = d / (d + 1)` and
`c = -1 / (d + 1)`. -/
theorem simplex_zero_sum_normalized_inner {d : ℕ} {V : Type*}
    [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (δ : Fin (d + 1) → V) (s c : ℝ) (hsum : ∑ i, δ i = 0) (hsc : s - c = 1)
    (hnorm : ∀ i, inner ℝ (δ i) (δ i) = s)
    (hangle : ∀ i j, i ≠ j → inner ℝ (δ i) (δ j) = c) :
    s = (d : ℝ) / ((d : ℝ) + 1) ∧ c = -(1 : ℝ) / ((d : ℝ) + 1) := by
  have h0 : s + (d : ℝ) * c = 0 :=
    Foundation.Rung2.Simplex.equiangular_zero_sum_inner (Fintype.card_fin (d + 1))
      δ s c hsum hnorm hangle
  have hd1 : ((d : ℝ) + 1) ≠ 0 := by positivity
  constructor
  · field_simp [hd1]; linear_combination h0 + (d : ℝ) * hsc
  · field_simp [hd1]; linear_combination h0 - hsc

/-- Pairwise root inner product for any equiangular family with `⟪δ a, δ a⟫ = s`,
`⟪δ a, δ b⟫ = c` (`a ≠ b`), and normalized scale `s - c = 1`:
`⟪δ a - δ b, δ p - δ q⟫ = δ_{ap} - δ_{aq} - δ_{bp} + δ_{bq}`. -/
theorem equiangular_root_inner {ι : Type*} [DecidableEq ι] {V : Type*}
    [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (δ : ι → V) (s c : ℝ) (hsc : s - c = 1)
    (hnorm : ∀ i, inner ℝ (δ i) (δ i) = s)
    (hangle : ∀ i j, i ≠ j → inner ℝ (δ i) (δ j) = c)
    (a b p q : ι) :
    inner ℝ (δ a - δ b) (δ p - δ q) =
      (if a = p then (1 : ℝ) else 0) - (if a = q then (1 : ℝ) else 0) -
      (if b = p then (1 : ℝ) else 0) + (if b = q then (1 : ℝ) else 0) := by
  have hij : ∀ x y : ι, inner ℝ (δ x) (δ y) = c + (if x = y then (1 : ℝ) else 0) := by
    intro x y
    by_cases hxy : x = y
    · subst hxy; rw [if_pos rfl, hnorm]; linarith
    · rw [if_neg hxy, hangle x y hxy, add_zero]
  rw [inner_sub_left, inner_sub_right, inner_sub_right, hij a p, hij a q, hij b p, hij b q]
  ring

/-- **General-`d` `A_d` Cartan Matrix Identification (`LT-87` Thm 2.1):**
For ANY equiangular `(d+1)`-vector simplex with `s - c = 1`, the Gram matrix of simple roots
`β_i = δ_{i+1} - δ_i` equals identically the `A_d` Cartan matrix of `SU(d + 1)`. -/
theorem simplex_simple_roots_cartan_matrix {d : ℕ} {V : Type*}
    [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (δ : Fin (d + 1) → V) (s c : ℝ) (hsc : s - c = 1)
    (hnorm : ∀ i, inner ℝ (δ i) (δ i) = s)
    (hangle : ∀ i j, i ≠ j → inner ℝ (δ i) (δ j) = c)
    (i j : Fin d) :
    inner ℝ (simplexSimpleRoot δ i) (simplexSimpleRoot δ j) = cartanEntryAd i.val j.val := by
  unfold simplexSimpleRoot cartanEntryAd
  rw [equiangular_root_inner δ s c hsc hnorm hangle i.succ i.castSucc j.succ j.castSucc]
  have h1 : (i.succ = j.succ) ↔ i.val = j.val := by simp [Fin.ext_iff]
  have h2 : (i.castSucc = j.castSucc) ↔ i.val = j.val := by simp [Fin.ext_iff]
  have h3 : (i.succ = j.castSucc) ↔ i.val + 1 = j.val := by simp [Fin.ext_iff]
  have h4 : (i.castSucc = j.succ) ↔ j.val + 1 = i.val := by simp [Fin.ext_iff, eq_comm]
  simp only [h1, h2, h3, h4]
  by_cases hij : i.val = j.val
  · simp [hij]
    norm_num
  · by_cases hadj1 : i.val + 1 = j.val
    · have hne2 : ¬(j.val + 1 = i.val) := by omega
      simp [hij, hadj1, hne2]
    · by_cases hadj2 : j.val + 1 = i.val
      · simp [hij, hadj1, hadj2]
      · simp [hij, hadj1, hadj2]

/-- **General-`d` `A_d` Root Length, Inner Products & Root-Vector Distinctness (`LT-87` Thm 2.2):**
Every root `δ a - δ b` (`a ≠ b`) has exact squared length `2`, every pairwise inner product of two
roots lies in `{-2, -1, 0, 1, 2}`, and distinct index pairs `(a, b) ≠ (p, q)` (`a ≠ b, p ≠ q`)
yield distinct root vectors in `V`. -/
theorem simplex_root_system_properties {d : ℕ} {V : Type*}
    [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (δ : Fin (d + 1) → V) (s c : ℝ) (hsc : s - c = 1)
    (hnorm : ∀ i, inner ℝ (δ i) (δ i) = s)
    (hangle : ∀ i j, i ≠ j → inner ℝ (δ i) (δ j) = c) :
    (∀ a b : Fin (d + 1), a ≠ b → inner ℝ (δ a - δ b) (δ a - δ b) = 2) ∧
    (∀ a b p q : Fin (d + 1), a ≠ b → p ≠ q →
      inner ℝ (δ a - δ b) (δ p - δ q) ∈ ({-2, -1, 0, 1, 2} : Set ℝ)) ∧
    (∀ a b p q : Fin (d + 1), a ≠ b → p ≠ q →
      δ a - δ b = δ p - δ q → a = p ∧ b = q) := by
  have hlen : ∀ a b : Fin (d + 1), a ≠ b → inner ℝ (δ a - δ b) (δ a - δ b) = 2 := by
    intro a b hab
    rw [equiangular_root_inner δ s c hsc hnorm hangle a b a b,
      if_pos rfl, if_neg hab, if_neg hab.symm, if_pos rfl]
    norm_num
  have hvals : ∀ a b p q : Fin (d + 1), a ≠ b → p ≠ q →
      inner ℝ (δ a - δ b) (δ p - δ q) ∈ ({-2, -1, 0, 1, 2} : Set ℝ) := by
    intro a b p q hab hpq
    rw [equiangular_root_inner δ s c hsc hnorm hangle a b p q]
    by_cases hap : a = p <;> by_cases haq : a = q <;>
      by_cases hbp : b = p <;> by_cases hbq : b = q <;>
      simp_all <;> norm_num
  have hinj : ∀ a b p q : Fin (d + 1), a ≠ b → p ≠ q →
      δ a - δ b = δ p - δ q → a = p ∧ b = q := by
    intro a b p q hab hpq heq
    have h2 : inner ℝ (δ a - δ b) (δ p - δ q) = 2 := by
      rw [← heq]; exact hlen a b hab
    rw [equiangular_root_inner δ s c hsc hnorm hangle a b p q] at h2
    by_cases hap : a = p <;> by_cases hbq : b = q
    · exact ⟨hap, hbq⟩
    · exfalso; by_cases hbp : b = p <;> simp_all
    · exfalso; have hqp : q ≠ p := hpq.symm; by_cases haq : a = q <;> simp_all
    · exfalso; by_cases haq : a = q <;> by_cases hbp : b = p <;> simp_all <;> linarith
  exact ⟨hlen, hvals, hinj⟩

/-- Exact count of positive roots `{(a, b) : Fin (d+1) × Fin (d+1) | a < b}` equals
`d * (d + 1) / 2` for every `d : ℕ`. -/
theorem positive_root_count (d : ℕ) :
    (Finset.univ.filter (fun p : Fin (d + 1) × Fin (d + 1) => p.1 < p.2)).card =
      d * (d + 1) / 2 := by
  have hbij : (Finset.univ.filter (fun p : Fin (d + 1) × Fin (d + 1) => p.1 < p.2)).card
      = ∑ b : Fin (d + 1), (Finset.univ.filter (fun a : Fin (d + 1) => a < b)).card := by
    rw [← Finset.card_sigma]
    refine Finset.card_bij (fun p _ => ⟨p.2, p.1⟩) ?_ ?_ ?_
    · intro p hp
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hp
      simp [hp]
    · intro p₁ _ p₂ _ h
      cases p₁; cases p₂
      simp only [Sigma.mk.inj_iff, heq_eq_eq] at h
      exact Prod.ext h.2 h.1
    · intro x hx
      simp only [Finset.mem_sigma, Finset.mem_univ, Finset.mem_filter, true_and] at hx
      exact ⟨(x.2, x.1), by simp [hx], rfl⟩
  have hrow : ∀ b : Fin (d + 1),
      (Finset.univ.filter (fun a : Fin (d + 1) => a < b)).card = b.val := by
    intro b
    rw [← Finset.card_range b.val]
    refine Finset.card_bij (fun (a : Fin (d + 1)) _ => a.val) ?_ ?_ ?_
    · intro a ha
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at ha
      exact Finset.mem_range.mpr ha
    · intro a₁ _ a₂ _ h
      exact Fin.ext h
    · intro m hm
      have hmb : m < b.val := Finset.mem_range.mp hm
      exact ⟨⟨m, lt_trans hmb b.isLt⟩, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hmb⟩, rfl⟩
  rw [hbij]
  simp_rw [hrow]
  rw [Fin.sum_univ_eq_sum_range (fun k : ℕ => k) (d + 1), Finset.sum_range_id]
  simp [Nat.mul_comm]

/-- Normalized 3D diamond bond vectors `δ̃_a = (1/2) δ_a` on `Foundation.Rung2.δ`,
having `‖δ̃_a‖² = 3/4` and `δ̃_a · δ̃_b = -1/4` (`s - c = 1`). -/
def normDiamondBond (a : Fin 4) : EuclideanSpace ℝ (Fin 3) :=
  WithLp.equiv 2 (Fin 3 → ℝ) |>.symm (fun μ => ((1 : ℝ) / 2) * diamondBondVec a μ)

lemma normDiamondBond_inner_eq (a b : Fin 4) :
    inner ℝ (normDiamondBond a) (normDiamondBond b) =
      if a = b then (3 : ℝ) / 4 else -(1 : ℝ) / 4 := by
  rw [EuclideanSpace.inner_eq_star_dotProduct]
  simp only [star_trivial, dotProduct, normDiamondBond, WithLp.equiv_symm_apply,
    Fin.sum_univ_three, diamondBondVec]
  fin_cases a <;> fin_cases b <;>
    simp [Foundation.Rung2.δ, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two] <;>
    norm_num

lemma normDiamondBond_sum_zero : ∑ a : Fin 4, normDiamondBond a = 0 := by
  rw [Fin.sum_univ_four]
  ext μ
  fin_cases μ <;>
    simp [normDiamondBond, diamondBondVec, Foundation.Rung2.δ]

/-- Concrete `3 × 3` `A_3` Cartan matrix of `SU(4)` and unimodular integer-entry `ℝ`-matrix `T`. -/
def cartanMatrixA3 : Matrix (Fin 3) (Fin 3) ℝ :=
  !![2, -1, 0; -1, 2, -1; 0, -1, 2]

def bravaisToRootA3 : Matrix (Fin 3) (Fin 3) ℝ :=
  !![-1, 0, 0; -1, -1, 0; -1, -1, -1]

def diamondBravaisGramA3 : Matrix (Fin 3) (Fin 3) ℝ :=
  !![2, 1, 1; 1, 2, 1; 1, 1, 2]

/-- **Concrete `d = 3` Diamond `A_3` Cartan & Unimodular Bravais Bridge (`LT-87` Thms 2.1 & 3.2):**
1. Zero-sum `∑ a, normDiamondBond a = 0` and Gram matrix of `simplexSimpleRoot normDiamondBond`
   equals `cartanMatrixA3` (`det = 4`);
2. The unimodular integer-entry `ℝ`-matrix `bravaisToRootA3` (`det = -1`) maps `A_3` simple roots
   `β` onto the 3D diamond FCC Bravais basis `a_j = δ̃_0 - δ̃_{j+1}` (`a_j = ∑_i T_{ji} • β_i`),
   satisfying BOTH `T * C * Tᵀ = diamondBravaisGramA3` (`det = 4`) AND the direct Gram identity
   `⟪a_j, a_k⟫ = diamondBravaisGramA3 j k`. -/
theorem diamond3_a3_cartan_and_unimodular_bravais :
    ∑ a : Fin 4, normDiamondBond a = 0 ∧
    (∀ i j : Fin 3,
      inner ℝ (simplexSimpleRoot normDiamondBond i) (simplexSimpleRoot normDiamondBond j)
        = cartanMatrixA3 i j) ∧
    Matrix.det cartanMatrixA3 = 4 ∧
    Matrix.det bravaisToRootA3 = -1 ∧
    bravaisToRootA3 * cartanMatrixA3 * bravaisToRootA3ᵀ = diamondBravaisGramA3 ∧
    Matrix.det diamondBravaisGramA3 = 4 ∧
    (∀ j : Fin 3,
      normDiamondBond 0 - normDiamondBond j.succ
        = ∑ i : Fin 3, bravaisToRootA3 j i • simplexSimpleRoot normDiamondBond i) ∧
    (∀ j k : Fin 3,
      inner ℝ (normDiamondBond 0 - normDiamondBond j.succ)
        (normDiamondBond 0 - normDiamondBond k.succ) = diamondBravaisGramA3 j k) := by
  have hnorm : ∀ a : Fin 4, inner ℝ (normDiamondBond a) (normDiamondBond a) = 3 / 4 :=
    fun a => by rw [normDiamondBond_inner_eq, if_pos rfl]
  have hang : ∀ a b : Fin 4, a ≠ b → inner ℝ (normDiamondBond a) (normDiamondBond b) = -(1 / 4) :=
    fun a b hab => by rw [normDiamondBond_inner_eq, if_neg hab]; norm_num
  have hgram : ∀ i j : Fin 3,
      inner ℝ (simplexSimpleRoot normDiamondBond i) (simplexSimpleRoot normDiamondBond j)
        = cartanMatrixA3 i j := by
    intro i j
    rw [simplex_simple_roots_cartan_matrix normDiamondBond (3 / 4) (-(1 / 4)) (by norm_num) hnorm hang]
    fin_cases i <;> fin_cases j <;> simp [cartanEntryAd, cartanMatrixA3]
  have hdetC : Matrix.det cartanMatrixA3 = 4 := by
    simp [cartanMatrixA3, Matrix.det_fin_three]; norm_num
  have hdetT : Matrix.det bravaisToRootA3 = -1 := by
    simp [bravaisToRootA3, Matrix.det_fin_three]
  have hconj : bravaisToRootA3 * cartanMatrixA3 * bravaisToRootA3ᵀ = diamondBravaisGramA3 := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [bravaisToRootA3, cartanMatrixA3, diamondBravaisGramA3,
        Matrix.mul_apply, Fin.sum_univ_three] <;> norm_num
  have hdetG : Matrix.det diamondBravaisGramA3 = 4 := by
    simp [diamondBravaisGramA3, Matrix.det_fin_three]; norm_num
  have hbasis : ∀ j : Fin 3,
      normDiamondBond 0 - normDiamondBond j.succ
        = ∑ i : Fin 3, bravaisToRootA3 j i • simplexSimpleRoot normDiamondBond i := by
    intro j
    fin_cases j <;>
      simp [Fin.sum_univ_three, bravaisToRootA3, simplexSimpleRoot]
  have hbravais_gram : ∀ j k : Fin 3,
      inner ℝ (normDiamondBond 0 - normDiamondBond j.succ)
        (normDiamondBond 0 - normDiamondBond k.succ) = diamondBravaisGramA3 j k := by
    intro j k
    rw [equiangular_root_inner normDiamondBond (3 / 4) (-(1 / 4)) (by norm_num) hnorm hang
      0 j.succ 0 k.succ]
    fin_cases j <;> fin_cases k <;> simp [diamondBravaisGramA3] <;> norm_num
  exact ⟨normDiamondBond_sum_zero, hgram, hdetC, hdetT, hconj, hdetG, hbasis, hbravais_gram⟩

/-- Cartan torus angle map `θ(k)_a = a_lat * (δ_a · k)` for `a : Fin 4` (`LT-87` Thm 3.1). -/
def cartanAngle (a_lat : ℝ) (k : Fin 3 → ℝ) (a : Fin 4) : ℝ :=
  a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ

/-- Fundamental character of `SU(4)` on the Cartan torus `θ : Fin 4 → ℝ`:
`χ_fund(θ) = ∑_{a=0}^3 exp(i θ_a)`. -/
def su4FundChar (θ : Fin 4 → ℝ) : ℂ :=
  ∑ a : Fin 4, Complex.exp (Complex.I * (θ a : ℂ))

/-- Exact Cartan-angle difference identity linking `cartanAngle` to bond differences `δ_a - δ_b`. -/
theorem cartanAngle_sub (a_lat : ℝ) (k : Fin 3 → ℝ) (a b : Fin 4) :
    cartanAngle a_lat k a - cartanAngle a_lat k b =
      a_lat * ∑ μ : Fin 3, (diamondBondVec a μ - diamondBondVec b μ) * k μ := by
  unfold cartanAngle
  rw [← mul_sub, ← Finset.sum_sub_distrib]
  congr 1
  refine Finset.sum_congr rfl fun μ _ => ?_
  ring

/-- **Exact 3D Diamond Structure Factor = `SU(4)` Fundamental Character Bridge (`LT-87` Thm 3.1):**
For EVERY `a_lat : ℝ` and `k : Fin 3 → ℝ`:
1. `∑ a : Fin 4, cartanAngle a_lat k a = 0` (exact Cartan hyperplane tracelessness);
2. `diamondStructFactor a_lat k = su4FundChar (cartanAngle a_lat k)`. -/
theorem diamond_structFactor_eq_su4_fundChar (a_lat : ℝ) (k : Fin 3 → ℝ) :
    (∑ a : Fin 4, cartanAngle a_lat k a = 0) ∧
    diamondStructFactor a_lat k = su4FundChar (cartanAngle a_lat k) := by
  refine ⟨?_, ?_⟩
  · unfold cartanAngle
    rw [← Finset.mul_sum, Finset.sum_comm]
    have hinner : ∀ μ : Fin 3, ∑ a : Fin 4, diamondBondVec a μ * k μ = 0 := by
      intro μ
      rw [← Finset.sum_mul]
      have hz : ∑ a : Fin 4, diamondBondVec a μ = 0 := by
        unfold diamondBondVec
        have h0 := Foundation.Rung2.diamond_sum_zero μ
        have hcast : ((∑ a : Fin 4, Foundation.Rung2.δ a μ : ℤ) : ℝ) = 0 := by exact_mod_cast h0
        simpa [Int.cast_sum] using hcast
      rw [hz, zero_mul]
    simp [hinner]
  · have h29 := (diamond_bipartite_bloch_dispersion_relaxed_metric_limit_and_minkowski_instantiation.1.2.2.1 a_lat k).1
    rw [h29]
    rfl

/-- Exact complex Weyl denominator of `SU(4)` on the Cartan torus `θ : Fin 4 → ℝ`:
`Δ(θ) = ∏_{p : Fin 6} (exp(i θ_{p.1}) - exp(i θ_{p.2}))`. -/
def su4WeylDenom (θ : Fin 4 → ℝ) : ℂ :=
  ∏ p : Fin 6,
    (Complex.exp (Complex.I * (θ (diamondFccPair p).1 : ℂ)) -
      Complex.exp (Complex.I * (θ (diamondFccPair p).2 : ℂ)))

/-- 3D Diamond Weyl denominator squared on the Brillouin zone (`LT-87` Thm 4.1):
`|Δ(k)|² = ∏_{p : Fin 6} 4 sin²(a_lat ((δ_{p.1} - δ_{p.2}) · k) / 2)`. -/
def diamondWeylDenomSq (a_lat : ℝ) (k : Fin 3 → ℝ) : ℝ :=
  ∏ p : Fin 6,
    4 * Real.sin (a_lat * (∑ μ : Fin 3,
      (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2) ^ 2

/-- Elementary chord-length identity `|e^{i θ₁} - e^{i θ₂}|² = 4 sin²((θ₁ - θ₂) / 2)`. -/
lemma normSq_exp_sub_exp (θ₁ θ₂ : ℝ) :
    Complex.normSq (Complex.exp (Complex.I * (θ₁ : ℂ)) - Complex.exp (Complex.I * (θ₂ : ℂ))) =
      4 * Real.sin ((θ₁ - θ₂) / 2) ^ 2 := by
  have he : ∀ θ : ℝ, Complex.exp (Complex.I * (θ : ℂ)) =
      (Real.cos θ : ℂ) + (Real.sin θ : ℂ) * Complex.I := by
    intro θ
    rw [mul_comm, Complex.exp_mul_I]
    simp [Complex.ofReal_cos, Complex.ofReal_sin]
  rw [he θ₁, he θ₂]
  have hre : ((Real.cos θ₁ : ℂ) + (Real.sin θ₁ : ℂ) * Complex.I -
      ((Real.cos θ₂ : ℂ) + (Real.sin θ₂ : ℂ) * Complex.I)).re =
      Real.cos θ₁ - Real.cos θ₂ := by
    simp only [Complex.sub_re, Complex.add_re, Complex.mul_re, Complex.ofReal_re,
      Complex.ofReal_im, Complex.I_re, Complex.I_im]
    ring
  have him : ((Real.cos θ₁ : ℂ) + (Real.sin θ₁ : ℂ) * Complex.I -
      ((Real.cos θ₂ : ℂ) + (Real.sin θ₂ : ℂ) * Complex.I)).im =
      Real.sin θ₁ - Real.sin θ₂ := by
    simp only [Complex.sub_im, Complex.add_im, Complex.mul_im, Complex.ofReal_re,
      Complex.ofReal_im, Complex.I_re, Complex.I_im]
    ring
  rw [Complex.normSq_apply, hre, him]
  have h1 : Real.cos θ₁ ^ 2 + Real.sin θ₁ ^ 2 = 1 := Real.cos_sq_add_sin_sq θ₁
  have h2 : Real.cos θ₂ ^ 2 + Real.sin θ₂ ^ 2 = 1 := Real.cos_sq_add_sin_sq θ₂
  have hsub : Real.cos (θ₁ - θ₂) = Real.cos θ₁ * Real.cos θ₂ + Real.sin θ₁ * Real.sin θ₂ :=
    Real.cos_sub θ₁ θ₂
  have hhalf : Real.cos (θ₁ - θ₂) = 1 - 2 * Real.sin ((θ₁ - θ₂) / 2) ^ 2 := by
    have h2x : θ₁ - θ₂ = 2 * ((θ₁ - θ₂) / 2) := by ring
    conv_lhs => rw [h2x]
    exact Real.cos_two_mul' _ |>.trans (by linarith [Real.sin_sq_add_cos_sq ((θ₁ - θ₂) / 2)])
  nlinarith

/-- Module 29B's `diamondFccPair : Fin 6 → Fin 4 × Fin 4` is an exact bijection onto the
`6 = 3 * 4 / 2` positive `A_3` root pairs `{ p : Fin 4 × Fin 4 | p.1 < p.2 }`. -/
theorem diamondFccPair_bijects_positive_roots_A3 :
    Function.Injective diamondFccPair ∧
    (∀ p : Fin 6, (diamondFccPair p).1 < (diamondFccPair p).2) ∧
    Finset.image diamondFccPair Finset.univ =
      Finset.univ.filter (fun p : Fin 4 × Fin 4 => p.1 < p.2) := by
  refine ⟨?_, ?_, ?_⟩
  · intro p q hpq
    fin_cases p <;> fin_cases q <;> simp [diamondFccPair] at hpq ⊢
  · intro p
    fin_cases p <;> decide
  · decide

/-- **3D Diamond `SU(4)` Weyl Denominator Factorization, Nonnegativity, Chamber-Wall Zero
Characterization & Witnesses (`LT-87` Thm 4.1):**
1. Exact complex factorization: `Complex.normSq (su4WeylDenom (cartanAngle a_lat k)) = diamondWeylDenomSq a_lat k`;
2. `0 ≤ diamondWeylDenomSq a_lat k` everywhere;
3. `diamondWeylDenomSq a_lat k = 0` iff some root pair `p : Fin 6` lies on a Weyl chamber wall
   `cartanAngle a_lat k (p.1) - cartanAngle a_lat k (p.2) = 2 π n` (`n : ℤ`);
4. Vanishes at Module 29B's X-point `![π / 2, 0, 0]` (`a_lat = 1`), and is strictly positive at
   the interior point `![π / 4, π / 8, 0]`. -/
theorem diamond_weyl_denom_chamber_walls :
    (∀ a_lat : ℝ, ∀ k : Fin 3 → ℝ,
      Complex.normSq (su4WeylDenom (cartanAngle a_lat k)) = diamondWeylDenomSq a_lat k) ∧
    (∀ a_lat : ℝ, ∀ k : Fin 3 → ℝ, 0 ≤ diamondWeylDenomSq a_lat k) ∧
    (∀ a_lat : ℝ, ∀ k : Fin 3 → ℝ,
      diamondWeylDenomSq a_lat k = 0 ↔
        ∃ p : Fin 6, ∃ n : ℤ,
          cartanAngle a_lat k (diamondFccPair p).1 - cartanAngle a_lat k (diamondFccPair p).2
            = 2 * Real.pi * n) ∧
    diamondWeylDenomSq 1 ![Real.pi / 2, 0, 0] = 0 ∧
    0 < diamondWeylDenomSq 1 ![Real.pi / 4, Real.pi / 8, 0] := by
  have hfact : ∀ a_lat : ℝ, ∀ k : Fin 3 → ℝ,
      Complex.normSq (su4WeylDenom (cartanAngle a_lat k)) = diamondWeylDenomSq a_lat k := by
    intro a_lat k
    unfold su4WeylDenom diamondWeylDenomSq
    rw [map_prod]
    refine Finset.prod_congr rfl fun p _ => ?_
    rw [normSq_exp_sub_exp, cartanAngle_sub]
  have hnn : ∀ a_lat k, 0 ≤ diamondWeylDenomSq a_lat k := by
    intro a_lat k
    unfold diamondWeylDenomSq
    exact Finset.prod_nonneg (fun p _ => by positivity)
  have hiff : ∀ a_lat k, diamondWeylDenomSq a_lat k = 0 ↔
      ∃ p : Fin 6, ∃ n : ℤ,
        cartanAngle a_lat k (diamondFccPair p).1 - cartanAngle a_lat k (diamondFccPair p).2
          = 2 * Real.pi * n := by
    intro a_lat k
    unfold diamondWeylDenomSq
    rw [Finset.prod_eq_zero_iff]
    constructor
    · rintro ⟨p, _, hp⟩
      have hsin : Real.sin (a_lat * (∑ μ : Fin 3,
          (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2) = 0 := by
        have hsq : Real.sin (a_lat * (∑ μ : Fin 3,
            (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2) ^ 2 = 0 := by
          linarith
        exact sq_eq_zero_iff.mp hsq
      rcases Real.sin_eq_zero_iff.mp hsin with ⟨n, hn⟩
      refine ⟨p, n, ?_⟩
      rw [cartanAngle_sub]
      linarith
    · rintro ⟨p, n, hn⟩
      refine ⟨p, Finset.mem_univ p, ?_⟩
      rw [cartanAngle_sub] at hn
      have harg : a_lat * (∑ μ : Fin 3,
          (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2 = n * Real.pi := by
        linarith
      rw [harg, Real.sin_int_mul_pi]
      norm_num
  have hX : diamondWeylDenomSq 1 ![Real.pi / 2, 0, 0] = 0 := by
    rw [hiff]
    refine ⟨0, 0, ?_⟩
    rw [cartanAngle_sub]
    simp [diamondFccPair, diamondBondVec, Foundation.Rung2.δ, Fin.sum_univ_three]
  have hint : 0 < diamondWeylDenomSq 1 ![Real.pi / 4, Real.pi / 8, 0] := by
    unfold diamondWeylDenomSq
    refine Finset.prod_pos fun p _ => ?_
    have hpi : 0 < Real.pi := Real.pi_pos
    have hs1 : Real.sin (Real.pi / 8) > 0 := Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith)
    have hs2 : Real.sin (Real.pi / 4) > 0 := Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith)
    have hs3 : Real.sin (3 * Real.pi / 8) > 0 := Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith)
    fin_cases p
    · have ha : (1 : ℝ) * (∑ μ : Fin 3,
          (diamondBondVec (diamondFccPair 0).1 μ - diamondBondVec (diamondFccPair 0).2 μ) *
            ![Real.pi / 4, Real.pi / 8, 0] μ) / 2 = Real.pi / 8 := by
        simp [diamondFccPair, diamondBondVec, Foundation.Rung2.δ, Fin.sum_univ_three]; ring
      change 0 < 4 * Real.sin ((1 : ℝ) * (∑ μ : Fin 3,
          (diamondBondVec (diamondFccPair 0).1 μ - diamondBondVec (diamondFccPair 0).2 μ) *
            ![Real.pi / 4, Real.pi / 8, 0] μ) / 2) ^ 2
      rw [ha]; positivity
    · have ha : (1 : ℝ) * (∑ μ : Fin 3,
          (diamondBondVec (diamondFccPair 1).1 μ - diamondBondVec (diamondFccPair 1).2 μ) *
            ![Real.pi / 4, Real.pi / 8, 0] μ) / 2 = Real.pi / 4 := by
        simp [diamondFccPair, diamondBondVec, Foundation.Rung2.δ, Fin.sum_univ_three]; ring
      change 0 < 4 * Real.sin ((1 : ℝ) * (∑ μ : Fin 3,
          (diamondBondVec (diamondFccPair 1).1 μ - diamondBondVec (diamondFccPair 1).2 μ) *
            ![Real.pi / 4, Real.pi / 8, 0] μ) / 2) ^ 2
      rw [ha]; positivity
    · have ha : (1 : ℝ) * (∑ μ : Fin 3,
          (diamondBondVec (diamondFccPair 2).1 μ - diamondBondVec (diamondFccPair 2).2 μ) *
            ![Real.pi / 4, Real.pi / 8, 0] μ) / 2 = 3 * Real.pi / 8 := by
        simp [diamondFccPair, diamondBondVec, Foundation.Rung2.δ, Fin.sum_univ_three]; ring
      change 0 < 4 * Real.sin ((1 : ℝ) * (∑ μ : Fin 3,
          (diamondBondVec (diamondFccPair 2).1 μ - diamondBondVec (diamondFccPair 2).2 μ) *
            ![Real.pi / 4, Real.pi / 8, 0] μ) / 2) ^ 2
      rw [ha]; positivity
    · have ha : (1 : ℝ) * (∑ μ : Fin 3,
          (diamondBondVec (diamondFccPair 3).1 μ - diamondBondVec (diamondFccPair 3).2 μ) *
            ![Real.pi / 4, Real.pi / 8, 0] μ) / 2 = Real.pi / 8 := by
        simp [diamondFccPair, diamondBondVec, Foundation.Rung2.δ, Fin.sum_univ_three]; ring
      change 0 < 4 * Real.sin ((1 : ℝ) * (∑ μ : Fin 3,
          (diamondBondVec (diamondFccPair 3).1 μ - diamondBondVec (diamondFccPair 3).2 μ) *
            ![Real.pi / 4, Real.pi / 8, 0] μ) / 2) ^ 2
      rw [ha]; positivity
    · have ha : (1 : ℝ) * (∑ μ : Fin 3,
          (diamondBondVec (diamondFccPair 4).1 μ - diamondBondVec (diamondFccPair 4).2 μ) *
            ![Real.pi / 4, Real.pi / 8, 0] μ) / 2 = Real.pi / 4 := by
        simp [diamondFccPair, diamondBondVec, Foundation.Rung2.δ, Fin.sum_univ_three]; ring
      change 0 < 4 * Real.sin ((1 : ℝ) * (∑ μ : Fin 3,
          (diamondBondVec (diamondFccPair 4).1 μ - diamondBondVec (diamondFccPair 4).2 μ) *
            ![Real.pi / 4, Real.pi / 8, 0] μ) / 2) ^ 2
      rw [ha]; positivity
    · have ha : (1 : ℝ) * (∑ μ : Fin 3,
          (diamondBondVec (diamondFccPair 5).1 μ - diamondBondVec (diamondFccPair 5).2 μ) *
            ![Real.pi / 4, Real.pi / 8, 0] μ) / 2 = Real.pi / 8 := by
        simp [diamondFccPair, diamondBondVec, Foundation.Rung2.δ, Fin.sum_univ_three]; ring
      change 0 < 4 * Real.sin ((1 : ℝ) * (∑ μ : Fin 3,
          (diamondBondVec (diamondFccPair 5).1 μ - diamondBondVec (diamondFccPair 5).2 μ) *
            ![Real.pi / 4, Real.pi / 8, 0] μ) / 2) ^ 2
      rw [ha]; positivity
  exact ⟨hfact, hnn, hiff, hX, hint⟩

/-- **`LT-36` Pure-Gauge Loop Flatness Obstruction (4-Cycle Plaquettes & 6-Cycle Diamond Hexagons):**
Vertex-induced connection links `U_{ij} = g_i⁻¹ g_j` (in any group `G`) or `U_{ij} = R_iᵀ R_j`
(for orthogonal frames `R_kᵀ R_k = I` in `O(n)`) have identically trivial holonomy `= 1` around
both 4-cycles (square plaquettes) and 6-cycles (minimal 3D diamond hexagonal loops). Dynamical
Yang–Mills curvature therefore requires independent edge link variables rather than vertex-frame
differences. -/
theorem pure_gauge_plaquette_flatness :
    (∀ (G : Type) [Group G] (g₀ g₁ g₂ g₃ : G),
      (g₀⁻¹ * g₁) * (g₁⁻¹ * g₂) * (g₂⁻¹ * g₃) * (g₃⁻¹ * g₀) = 1) ∧
    (∀ (G : Type) [Group G] (g₀ g₁ g₂ g₃ g₄ g₅ : G),
      (g₀⁻¹ * g₁) * (g₁⁻¹ * g₂) * (g₂⁻¹ * g₃) * (g₃⁻¹ * g₄) * (g₄⁻¹ * g₅) * (g₅⁻¹ * g₀) = 1) ∧
    (∀ (n : ℕ) (R₀ R₁ R₂ R₃ : Matrix (Fin n) (Fin n) ℝ),
      R₀ᵀ * R₀ = 1 → R₁ᵀ * R₁ = 1 → R₂ᵀ * R₂ = 1 → R₃ᵀ * R₃ = 1 →
      (R₀ᵀ * R₁) * (R₁ᵀ * R₂) * (R₂ᵀ * R₃) * (R₃ᵀ * R₀) = 1) ∧
    (∀ (n : ℕ) (R₀ R₁ R₂ R₃ R₄ R₅ : Matrix (Fin n) (Fin n) ℝ),
      R₀ᵀ * R₀ = 1 → R₁ᵀ * R₁ = 1 → R₂ᵀ * R₂ = 1 →
      R₃ᵀ * R₃ = 1 → R₄ᵀ * R₄ = 1 → R₅ᵀ * R₅ = 1 →
      (R₀ᵀ * R₁) * (R₁ᵀ * R₂) * (R₂ᵀ * R₃) * (R₃ᵀ * R₄) * (R₄ᵀ * R₅) * (R₅ᵀ * R₀) = 1) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro G _ g₀ g₁ g₂ g₃; group
  · intro G _ g₀ g₁ g₂ g₃ g₄ g₅; group
  · intro n R₀ R₁ R₂ R₃ h0 h1 h2 h3
    have h1' : R₁ * R₁ᵀ = 1 := mul_eq_one_comm.mp h1
    have h2' : R₂ * R₂ᵀ = 1 := mul_eq_one_comm.mp h2
    have h3' : R₃ * R₃ᵀ = 1 := mul_eq_one_comm.mp h3
    calc (R₀ᵀ * R₁) * (R₁ᵀ * R₂) * (R₂ᵀ * R₃) * (R₃ᵀ * R₀)
        = R₀ᵀ * (R₁ * R₁ᵀ) * (R₂ * R₂ᵀ) * (R₃ * R₃ᵀ) * R₀ := by simp [Matrix.mul_assoc]
      _ = R₀ᵀ * R₀ := by rw [h1', h2', h3']; simp
      _ = 1 := h0
  · intro n R₀ R₁ R₂ R₃ R₄ R₅ h0 h1 h2 h3 h4 h5
    have h1' : R₁ * R₁ᵀ = 1 := mul_eq_one_comm.mp h1
    have h2' : R₂ * R₂ᵀ = 1 := mul_eq_one_comm.mp h2
    have h3' : R₃ * R₃ᵀ = 1 := mul_eq_one_comm.mp h3
    have h4' : R₄ * R₄ᵀ = 1 := mul_eq_one_comm.mp h4
    have h5' : R₅ * R₅ᵀ = 1 := mul_eq_one_comm.mp h5
    calc (R₀ᵀ * R₁) * (R₁ᵀ * R₂) * (R₂ᵀ * R₃) * (R₃ᵀ * R₄) * (R₄ᵀ * R₅) * (R₅ᵀ * R₀)
        = R₀ᵀ * (R₁ * R₁ᵀ) * (R₂ * R₂ᵀ) * (R₃ * R₃ᵀ) * (R₄ * R₄ᵀ) * (R₅ * R₅ᵀ) * R₀ := by
            simp [Matrix.mul_assoc]
      _ = R₀ᵀ * R₀ := by rw [h1', h2', h3', h4', h5']; simp
      _ = 1 := h0

/-- **`LT-173` Chiral Symmetry Expectation No-Go & Pauli Non-Vacuity Witness:**
For any Hermitian matrix `H` (`Hᴴ = H`) anticommuting with a chiral operator `τ` (`τ H + H τ = 0`),
every eigenstate `H ψ = E ψ` with nonzero real energy `E ≠ 0` has identically zero chiral
expectation `⟨ψ, τ ψ⟩ = 0` (`dotProduct (star ψ) (τ *ᵥ ψ) = 0`). Includes a concrete non-vacuous
`2 × 2` witness (`H = σ_x`, `τ = σ_z`, `ψ = ![1, 1]`, `E = 1`, `‖ψ‖² = 2 ≠ 0`). -/
theorem chiral_anticommutator_expectation_zero :
    (∀ (n : ℕ) (H τ : Matrix (Fin n) (Fin n) ℂ) (ψ : Fin n → ℂ) (E : ℝ),
      Hᴴ = H → τ * H + H * τ = 0 → H *ᵥ ψ = (E : ℂ) • ψ → E ≠ 0 →
      dotProduct (star ψ) (τ *ᵥ ψ) = 0) ∧
    (let H : Matrix (Fin 2) (Fin 2) ℂ := !![0, 1; 1, 0]
     let τ : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, -1]
     let ψ : Fin 2 → ℂ := ![1, 1]
     Hᴴ = H ∧ τ * H + H * τ = 0 ∧ H *ᵥ ψ = ((1 : ℝ) : ℂ) • ψ ∧
     dotProduct (star ψ) ψ = 2 ∧ dotProduct (star ψ) (τ *ᵥ ψ) = 0) := by
  refine ⟨?_, ?_⟩
  · intro n H τ ψ E hH hanti heig hE
    have hHτ : H * τ = -(τ * H) := eq_neg_of_add_eq_zero_right hanti
    have hleft : dotProduct (star ψ) (H *ᵥ (τ *ᵥ ψ)) = -((E : ℂ) * dotProduct (star ψ) (τ *ᵥ ψ)) := by
      rw [Matrix.mulVec_mulVec, hHτ, Matrix.neg_mulVec, ← Matrix.mulVec_mulVec, heig,
        Matrix.mulVec_smul, dotProduct_neg, dotProduct_smul, smul_eq_mul]
    have hvec : star ψ ᵥ* H = (E : ℂ) • star ψ := by
      ext j
      simp only [Matrix.vecMul, dotProduct, Pi.smul_apply, smul_eq_mul, Pi.star_apply]
      have hstep : ∀ i : Fin n, star (ψ i) * H i j = star (H j i * ψ i) := by
        intro i
        have hij : H i j = star (H j i) := by
          have := congr_fun (congr_fun hH i) j
          simpa [Matrix.conjTranspose_apply] using this.symm
        rw [hij, star_mul, mul_comm]
      simp_rw [hstep, ← star_sum]
      have hej : (∑ i : Fin n, H j i * ψ i) = (E : ℂ) * ψ j := by
        have := congr_fun heig j
        simpa [Matrix.mulVec, dotProduct, Pi.smul_apply, smul_eq_mul] using this
      rw [hej, star_mul', Complex.star_def, Complex.conj_ofReal]
    have hright : dotProduct (star ψ) (H *ᵥ (τ *ᵥ ψ)) = (E : ℂ) * dotProduct (star ψ) (τ *ᵥ ψ) := by
      rw [Matrix.dotProduct_mulVec, hvec, smul_dotProduct, smul_eq_mul]
    have h2 : ((2 : ℂ) * (E : ℂ)) * dotProduct (star ψ) (τ *ᵥ ψ) = 0 := by
      linear_combination hright.symm.trans hleft
    have h2E : (2 : ℂ) * (E : ℂ) ≠ 0 :=
      mul_ne_zero (by norm_num) (Complex.ofReal_ne_zero.mpr hE)
    exact (mul_eq_zero.mp h2).resolve_left h2E
  · refine ⟨?_, ?_, ?_, ?_, ?_⟩
    · ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.conjTranspose_apply]
    · ext i j; fin_cases i <;> fin_cases j <;> simp
    · ext i; fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two]
    · simp [dotProduct, Fin.sum_univ_two]; norm_num
    · simp [dotProduct, Matrix.mulVec, Fin.sum_univ_two]

/-- **Master Packaged Theorem 1 (Module 35, `LT-87` + `LT-36` + `LT-173`):** Unifies the general-`d`
`Simplex.equiangular_zero_sum_inner` normalization, exact index-coincidence inner product formula,
`A_d` Cartan matrix, root-system lengths/inner products/distinctness, positive-root count
`d(d+1)/2`, concrete 3D diamond `A_3` Cartan & unimodular Bravais bridge (including direct Bravais
Gram matrix `⟪a_j, a_k⟫ = I_3 + J_3`), exact `diamondStructFactor = SU(4)` fundamental character
identity, `diamondFccPair` positive-root bijection, exact `Complex.normSq` `SU(4)` Weyl denominator
factorization & chamber-wall characterization, `LT-36` 4-cycle/6-cycle pure-gauge loop flatness,
and `LT-173` chiral anticommutator expectation no-go with concrete `2 × 2` Pauli witness. -/
theorem weyl_diamond_a_d_cartan_roots_character_and_denominator :
    -- (1a) General-d A_d Cartan matrix, Simplex zero-sum bridge, root system, & positive root count
    ((∀ (d : ℕ) (V : Type) [NormedAddCommGroup V] [InnerProductSpace ℝ V]
        (δ : Fin (d + 1) → V) (s c : ℝ),
        s - c = 1 → (∀ i, inner ℝ (δ i) (δ i) = s) → (∀ i j, i ≠ j → inner ℝ (δ i) (δ j) = c) →
        ((∑ i, δ i = 0) → s = (d : ℝ) / ((d : ℝ) + 1) ∧ c = -(1 : ℝ) / ((d : ℝ) + 1)) ∧
        (∀ a b p q : Fin (d + 1),
          inner ℝ (δ a - δ b) (δ p - δ q) =
            (if a = p then (1 : ℝ) else 0) - (if a = q then (1 : ℝ) else 0) -
            (if b = p then (1 : ℝ) else 0) + (if b = q then (1 : ℝ) else 0)) ∧
        (∀ i j : Fin d, inner ℝ (simplexSimpleRoot δ i) (simplexSimpleRoot δ j) = cartanEntryAd i.val j.val) ∧
        (∀ a b : Fin (d + 1), a ≠ b → inner ℝ (δ a - δ b) (δ a - δ b) = 2) ∧
        (∀ a b p q : Fin (d + 1), a ≠ b → p ≠ q →
          inner ℝ (δ a - δ b) (δ p - δ q) ∈ ({-2, -1, 0, 1, 2} : Set ℝ)) ∧
        (∀ a b p q : Fin (d + 1), a ≠ b → p ≠ q → δ a - δ b = δ p - δ q → a = p ∧ b = q)) ∧
     (∀ d : ℕ, (Finset.univ.filter (fun p : Fin (d + 1) × Fin (d + 1) => p.1 < p.2)).card = d * (d + 1) / 2)) ∧
    -- (1b) Concrete 3D diamond A_3 Cartan & unimodular Bravais bridge
    (∑ a : Fin 4, normDiamondBond a = 0 ∧
     (∀ i j : Fin 3,
       inner ℝ (simplexSimpleRoot normDiamondBond i) (simplexSimpleRoot normDiamondBond j)
         = cartanMatrixA3 i j) ∧
     Matrix.det cartanMatrixA3 = 4 ∧
     Matrix.det bravaisToRootA3 = -1 ∧
     bravaisToRootA3 * cartanMatrixA3 * bravaisToRootA3ᵀ = diamondBravaisGramA3 ∧
     Matrix.det diamondBravaisGramA3 = 4 ∧
     (∀ j : Fin 3,
       normDiamondBond 0 - normDiamondBond j.succ
         = ∑ i : Fin 3, bravaisToRootA3 j i • simplexSimpleRoot normDiamondBond i) ∧
     (∀ j k : Fin 3,
       inner ℝ (normDiamondBond 0 - normDiamondBond j.succ)
         (normDiamondBond 0 - normDiamondBond k.succ) = diamondBravaisGramA3 j k)) ∧
    -- (1c) Direct bridge to Module 29B: SU(4) fundamental character & Weyl denominator factorization
    ((∀ a_lat : ℝ, ∀ k : Fin 3 → ℝ,
      (∑ a : Fin 4, cartanAngle a_lat k a = 0) ∧
      diamondStructFactor a_lat k = su4FundChar (cartanAngle a_lat k)) ∧
     (∀ a_lat : ℝ, ∀ k : Fin 3 → ℝ, ∀ a b : Fin 4,
       cartanAngle a_lat k a - cartanAngle a_lat k b =
         a_lat * ∑ μ : Fin 3, (diamondBondVec a μ - diamondBondVec b μ) * k μ) ∧
     (Function.Injective diamondFccPair ∧
      (∀ p : Fin 6, (diamondFccPair p).1 < (diamondFccPair p).2) ∧
      Finset.image diamondFccPair Finset.univ =
        Finset.univ.filter (fun p : Fin 4 × Fin 4 => p.1 < p.2)) ∧
     (∀ a_lat : ℝ, ∀ k : Fin 3 → ℝ,
       Complex.normSq (su4WeylDenom (cartanAngle a_lat k)) = diamondWeylDenomSq a_lat k) ∧
     (∀ a_lat : ℝ, ∀ k : Fin 3 → ℝ, 0 ≤ diamondWeylDenomSq a_lat k) ∧
     (∀ a_lat : ℝ, ∀ k : Fin 3 → ℝ,
       diamondWeylDenomSq a_lat k = 0 ↔
         ∃ p : Fin 6, ∃ n : ℤ,
           cartanAngle a_lat k (diamondFccPair p).1 - cartanAngle a_lat k (diamondFccPair p).2
             = 2 * Real.pi * n) ∧
     diamondWeylDenomSq 1 ![Real.pi / 2, 0, 0] = 0 ∧
     0 < diamondWeylDenomSq 1 ![Real.pi / 4, Real.pi / 8, 0]) ∧
    -- (1d) Legacy obstructions: LT-36 4/6-cycle pure-gauge flatness & LT-173 chiral no-go + Pauli witness
    ((∀ (G : Type) [Group G] (g₀ g₁ g₂ g₃ : G),
       (g₀⁻¹ * g₁) * (g₁⁻¹ * g₂) * (g₂⁻¹ * g₃) * (g₃⁻¹ * g₀) = 1) ∧
     (∀ (G : Type) [Group G] (g₀ g₁ g₂ g₃ g₄ g₅ : G),
       (g₀⁻¹ * g₁) * (g₁⁻¹ * g₂) * (g₂⁻¹ * g₃) * (g₃⁻¹ * g₄) * (g₄⁻¹ * g₅) * (g₅⁻¹ * g₀) = 1) ∧
     (∀ (n : ℕ) (R₀ R₁ R₂ R₃ : Matrix (Fin n) (Fin n) ℝ),
       R₀ᵀ * R₀ = 1 → R₁ᵀ * R₁ = 1 → R₂ᵀ * R₂ = 1 → R₃ᵀ * R₃ = 1 →
       (R₀ᵀ * R₁) * (R₁ᵀ * R₂) * (R₂ᵀ * R₃) * (R₃ᵀ * R₀) = 1) ∧
     (∀ (n : ℕ) (R₀ R₁ R₂ R₃ R₄ R₅ : Matrix (Fin n) (Fin n) ℝ),
       R₀ᵀ * R₀ = 1 → R₁ᵀ * R₁ = 1 → R₂ᵀ * R₂ = 1 →
       R₃ᵀ * R₃ = 1 → R₄ᵀ * R₄ = 1 → R₅ᵀ * R₅ = 1 →
       (R₀ᵀ * R₁) * (R₁ᵀ * R₂) * (R₂ᵀ * R₃) * (R₃ᵀ * R₄) * (R₄ᵀ * R₅) * (R₅ᵀ * R₀) = 1) ∧
     (∀ (n : ℕ) (H τ : Matrix (Fin n) (Fin n) ℂ) (ψ : Fin n → ℂ) (E : ℝ),
       Hᴴ = H → τ * H + H * τ = 0 → H *ᵥ ψ = (E : ℂ) • ψ → E ≠ 0 →
       dotProduct (star ψ) (τ *ᵥ ψ) = 0) ∧
     (let H : Matrix (Fin 2) (Fin 2) ℂ := !![0, 1; 1, 0]
      let τ : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, -1]
      let ψ : Fin 2 → ℂ := ![1, 1]
      Hᴴ = H ∧ τ * H + H * τ = 0 ∧ H *ᵥ ψ = ((1 : ℝ) : ℂ) • ψ ∧
      dotProduct (star ψ) ψ = 2 ∧ dotProduct (star ψ) (τ *ᵥ ψ) = 0)) := by
  refine ⟨⟨?_, positive_root_count⟩, diamond3_a3_cartan_and_unimodular_bravais,
    ⟨diamond_structFactor_eq_su4_fundChar, cartanAngle_sub,
     diamondFccPair_bijects_positive_roots_A3,
     diamond_weyl_denom_chamber_walls.1, diamond_weyl_denom_chamber_walls.2.1,
     diamond_weyl_denom_chamber_walls.2.2.1, diamond_weyl_denom_chamber_walls.2.2.2.1,
     diamond_weyl_denom_chamber_walls.2.2.2.2⟩,
    ⟨pure_gauge_plaquette_flatness.1, pure_gauge_plaquette_flatness.2.1,
     pure_gauge_plaquette_flatness.2.2.1, pure_gauge_plaquette_flatness.2.2.2,
     chiral_anticommutator_expectation_zero.1, chiral_anticommutator_expectation_zero.2⟩⟩
  intro d V _ _ δ s c hsc hnorm hangle
  exact ⟨fun hsum => simplex_zero_sum_normalized_inner δ s c hsum hsc hnorm hangle,
    equiangular_root_inner δ s c hsc hnorm hangle,
    simplex_simple_roots_cartan_matrix δ s c hsc hnorm hangle,
    (simplex_root_system_properties δ s c hsc hnorm hangle).1,
    (simplex_root_system_properties δ s c hsc hnorm hangle).2.1,
    (simplex_root_system_properties δ s c hsc hnorm hangle).2.2⟩

end WeylDiamondBridge

/-! ## Part 2: Bessel Rényi-2 Spectral Purity (`LT-68`), Koide / `LT-215` No-Go, & BKT Mass Algebra -/

section BesselRenyiAndKoideBKT

/-- `0 < R₀(K)` and `R₀(K) < 1` for every `K > 0` (immediate from `I1_pos`, `I0_pos`,
and `R0_deriv_pos`). -/
lemma R0_lt_one_of_pos (K : ℝ) (hK : 0 < K) : 0 < R0 K ∧ R0 K < 1 := by
  have hpos : 0 < R0 K := div_pos (I1_pos K hK) (I0_pos K)
  have hd : 0 < 1 - R0 K ^ 2 - R0 K / K := R0_deriv_pos K hK
  have hdiv : 0 < R0 K / K := div_pos hpos hK
  exact ⟨hpos, by nlinarith⟩

/-- Bessel spectral purity `P(K) = e^{-2K} I₀(2K)` (`LT-68` Cor 4.2), paired directly with
`ChannelCapacity.lean`'s `Foundation.Bessel.renyi2 K = 2K - log I₀(2K)`. -/
def besselSpectralPurity (K : ℝ) : ℝ := Real.exp (-(2 * K)) * I0 (2 * K)

/-- **Exact Squared-Kernel Integral Representation & `P(K) = exp(-renyi2 K)` (`LT-68` Thm 4.1):**
`I₀(2K) = (1/π) ∫₀^π (e^{K cos θ})² dθ`, `P(K) = (1/π) ∫₀^π (e^{K(cos θ - 1)})² dθ`,
`P(K) = exp(-renyi2 K)`, and `renyi2 K = channelCapacity (2K) + 2K (1 - R₀(2K))`. -/
theorem bessel_renyi2_squared_kernel_integral (K : ℝ) :
    I0 (2 * K) = (1 / π) * ∫ θ in (0 : ℝ)..π, (Real.exp (K * Real.cos θ)) ^ 2 ∧
    besselSpectralPurity K = (1 / π) * ∫ θ in (0 : ℝ)..π, (Real.exp (K * (Real.cos θ - 1))) ^ 2 ∧
    besselSpectralPurity K = Real.exp (-renyi2 K) ∧
    renyi2 K = channelCapacity (2 * K) + 2 * K * (1 - R0 (2 * K)) := by
  have hI0 : I0 (2 * K) = (1 / π) * ∫ θ in (0 : ℝ)..π, (Real.exp (K * Real.cos θ)) ^ 2 := by
    unfold I0
    congr 1
    refine intervalIntegral.integral_congr fun θ _ => ?_
    rw [sq, ← Real.exp_add]
    congr 1; ring
  have hP : besselSpectralPurity K = (1 / π) * ∫ θ in (0 : ℝ)..π, (Real.exp (K * (Real.cos θ - 1))) ^ 2 := by
    unfold besselSpectralPurity
    rw [hI0]
    have hmul : Real.exp (-(2 * K)) * ((1 / π) * ∫ θ in (0 : ℝ)..π, (Real.exp (K * Real.cos θ)) ^ 2)
        = (1 / π) * (Real.exp (-(2 * K)) * ∫ θ in (0 : ℝ)..π, (Real.exp (K * Real.cos θ)) ^ 2) := by ring
    rw [hmul, ← intervalIntegral.integral_const_mul]
    congr 1
    refine intervalIntegral.integral_congr fun θ _ => ?_
    rw [sq, sq, ← Real.exp_add, ← Real.exp_add, ← Real.exp_add]
    congr 1; ring
  have hexp : besselSpectralPurity K = Real.exp (-renyi2 K) := by
    unfold besselSpectralPurity renyi2
    rw [neg_sub, sub_eq_add_neg, Real.exp_add, Real.exp_log (I0_pos (2 * K))]
    ring
  exact ⟨hI0, hP, hexp, renyi2_eq_capacity_add K⟩

/-- **Exact Derivatives, Strict Coupling Monotonicity, Bounds & Mathlib `StrictConcaveOn` of
`Foundation.Bessel.renyi2` & `besselSpectralPurity` (`LT-68` Thm 4.1 & Cor 4.2):** -/
theorem bessel_renyi2_monotonicity_purity_and_concavity :
    besselSpectralPurity 0 = 1 ∧
    renyi2 0 = 0 ∧
    (∀ K : ℝ, 0 < besselSpectralPurity K) ∧
    (∀ K : ℝ, HasDerivAt renyi2 (2 * (1 - R0 (2 * K))) K) ∧
    (∀ K : ℝ, HasDerivAt besselSpectralPurity (-(2 * besselSpectralPurity K * (1 - R0 (2 * K)))) K) ∧
    StrictMonoOn renyi2 (Set.Ici (0 : ℝ)) ∧
    StrictAntiOn besselSpectralPurity (Set.Ici (0 : ℝ)) ∧
    (∀ K : ℝ, 0 < K → 0 < renyi2 K ∧ besselSpectralPurity K < 1) ∧
    (∀ K : ℝ, 0 < K →
      HasDerivAt (fun x => 2 * (1 - R0 (2 * x)))
        (-(4 * (1 - R0 (2 * K) ^ 2 - R0 (2 * K) / (2 * K)))) K ∧
      -(4 * (1 - R0 (2 * K) ^ 2 - R0 (2 * K) / (2 * K))) < 0) ∧
    StrictConcaveOn ℝ (Set.Ici (0 : ℝ)) renyi2 := by
  have hP0 : besselSpectralPurity 0 = 1 := by
    unfold besselSpectralPurity; simp [Foundation.Bessel.I0_zero]
  have hS0 : renyi2 0 = 0 := by
    unfold renyi2; simp [Foundation.Bessel.I0_zero]
  have hPpos : ∀ K : ℝ, 0 < besselSpectralPurity K := fun K =>
    mul_pos (Real.exp_pos _) (I0_pos (2 * K))
  have hdS : ∀ K : ℝ, HasDerivAt renyi2 (2 * (1 - R0 (2 * K))) K := by
    intro K
    have h2 : HasDerivAt (fun x : ℝ => 2 * x) 2 K := by
      simpa using (hasDerivAt_id K).const_mul (2 : ℝ)
    have hlog : HasDerivAt (fun x : ℝ => Real.log (I0 (2 * x))) (R0 (2 * K) * 2) K :=
      (hasDerivAt_log_I0 (2 * K)).comp K h2
    have hsub : HasDerivAt renyi2 (2 - R0 (2 * K) * 2) K := h2.sub hlog
    convert hsub using 1; ring
  have hdP : ∀ K : ℝ, HasDerivAt besselSpectralPurity (-(2 * besselSpectralPurity K * (1 - R0 (2 * K)))) K := by
    intro K
    have hcomp : HasDerivAt (fun x => Real.exp (-renyi2 x))
        (Real.exp (-renyi2 K) * (-(2 * (1 - R0 (2 * K))))) K :=
      ((hdS K).neg).exp
    have hfun : (fun x => Real.exp (-renyi2 x)) = besselSpectralPurity := by
      ext x; exact (bessel_renyi2_squared_kernel_integral x).2.2.1.symm
    rw [hfun, (bessel_renyi2_squared_kernel_integral K).2.2.1.symm] at hcomp
    convert hcomp using 1; ring
  have hcontS : Continuous renyi2 := by
    have hdiff : Differentiable ℝ renyi2 := fun K => (hdS K).differentiableAt
    exact hdiff.continuous
  have hcontP : Continuous besselSpectralPurity := by
    have hdiff : Differentiable ℝ besselSpectralPurity := fun K => (hdP K).differentiableAt
    exact hdiff.continuous
  have hmonoS : StrictMonoOn renyi2 (Set.Ici (0 : ℝ)) := by
    refine strictMonoOn_of_deriv_pos (convex_Ici 0) hcontS.continuousOn ?_
    intro x hx
    rw [interior_Ici, Set.mem_Ioi] at hx
    rw [(hdS x).deriv]
    have hlt := (R0_lt_one_of_pos (2 * x) (by linarith)).2
    linarith
  have hantiP : StrictAntiOn besselSpectralPurity (Set.Ici (0 : ℝ)) := by
    refine strictAntiOn_of_deriv_neg (convex_Ici 0) hcontP.continuousOn ?_
    intro x hx
    rw [interior_Ici, Set.mem_Ioi] at hx
    rw [(hdP x).deriv]
    have hlt := (R0_lt_one_of_pos (2 * x) (by linarith)).2
    have hp := hPpos x
    nlinarith
  have hstrict : ∀ K : ℝ, 0 < K → 0 < renyi2 K ∧ besselSpectralPurity K < 1 := by
    intro K hK
    have h1 : renyi2 0 < renyi2 K := hmonoS Set.self_mem_Ici hK.le hK
    have h2 : besselSpectralPurity K < besselSpectralPurity 0 := hantiP Set.self_mem_Ici hK.le hK
    rw [hS0] at h1
    rw [hP0] at h2
    exact ⟨h1, h2⟩
  have hconc : ∀ K : ℝ, 0 < K →
      HasDerivAt (fun x => 2 * (1 - R0 (2 * x)))
        (-(4 * (1 - R0 (2 * K) ^ 2 - R0 (2 * K) / (2 * K)))) K ∧
      -(4 * (1 - R0 (2 * K) ^ 2 - R0 (2 * K) / (2 * K))) < 0 := by
    intro K hK
    have h2 : HasDerivAt (fun x : ℝ => 2 * x) 2 K := by
      simpa using (hasDerivAt_id K).const_mul (2 : ℝ)
    have hR0 : HasDerivAt (fun x => R0 (2 * x))
        ((1 - R0 (2 * K) ^ 2 - R0 (2 * K) / (2 * K)) * 2) K :=
      (hasDerivAt_R0 (2 * K) (by linarith)).comp K h2
    have h1 : HasDerivAt (fun x => 2 * (1 - R0 (2 * x)))
        (2 * (0 - (1 - R0 (2 * K) ^ 2 - R0 (2 * K) / (2 * K)) * 2)) K :=
      ((hasDerivAt_const K (1 : ℝ)).sub hR0).const_mul 2
    have hpos := R0_deriv_pos (2 * K) (by linarith)
    refine ⟨?_, by linarith⟩
    convert h1 using 1; ring
  have hstrictConcave : StrictConcaveOn ℝ (Set.Ici (0 : ℝ)) renyi2 := by
    refine strictConcaveOn_of_deriv2_neg (convex_Ici 0) hcontS.continuousOn ?_
    intro x hx
    rw [interior_Ici, Set.mem_Ioi] at hx
    have hderiv_eq : deriv renyi2 = fun y => 2 * (1 - R0 (2 * y)) := by
      ext y; exact (hdS y).deriv
    change deriv (deriv renyi2) x < 0
    rw [hderiv_eq, (hconc x hx).1.deriv]
    exact (hconc x hx).2
  exact ⟨hP0, hS0, hPpos, hdS, hdP, hmonoS, hantiP, hstrict, hconc, hstrictConcave⟩

/-- Calabrese–Cardy saturation entanglement surrogate `S_ent(K) = -(1/6) log(massGap K)`
built directly atop `EntropySpectrum.lean`'s `Foundation.Bessel.massGap` (`LT-68` Thm 5.2 / 6.1). -/
def calabreseCardySat (K : ℝ) : ℝ := -((1 : ℝ) / 6) * Real.log (massGap K)

/-- **Exact `LT-68` Theorem 6.1 (Coupling-Entanglement Growth Sign Law):**
For every `K > 0`, `Foundation.Bessel.massGap K > 0` and `calabreseCardySat` has exact strictly
positive derivative `R₀'(K) / (6 * massGap K * R₀(K)) > 0`, hence is `StrictMonoOn` on `(0, ∞)`. -/
theorem calabrese_cardy_clr_entanglement_growth :
    (∀ K : ℝ, 0 < K → 0 < massGap K) ∧
    (∀ K : ℝ, 0 < K →
      HasDerivAt calabreseCardySat
        ((1 - R0 K ^ 2 - R0 K / K) / (6 * massGap K * R0 K)) K ∧
      0 < (1 - R0 K ^ 2 - R0 K / K) / (6 * massGap K * R0 K)) ∧
    StrictMonoOn calabreseCardySat (Set.Ioi (0 : ℝ)) := by
  have hm_pos : ∀ K : ℝ, 0 < K → 0 < massGap K := by
    intro K hK
    rw [massGap_eq_neg_log_R0 K hK]
    have hb := R0_lt_one_of_pos K hK
    have hlt : Real.log (R0 K) < 0 := Real.log_neg hb.1 hb.2
    linarith
  have hd : ∀ K : ℝ, 0 < K →
      HasDerivAt calabreseCardySat
        ((1 - R0 K ^ 2 - R0 K / K) / (6 * massGap K * R0 K)) K ∧
      0 < (1 - R0 K ^ 2 - R0 K / K) / (6 * massGap K * R0 K) := by
    intro K hK
    have hR := R0_lt_one_of_pos K hK
    have hRpos : 0 < R0 K := hR.1
    have hm := hm_pos K hK
    have hR' := R0_deriv_pos K hK
    have hdR : HasDerivAt R0 (1 - R0 K ^ 2 - R0 K / K) K := hasDerivAt_R0 K hK.ne'
    have hdm_aux : HasDerivAt (fun x => -Real.log (R0 x)) (-((R0 K)⁻¹ * (1 - R0 K ^ 2 - R0 K / K))) K :=
      ((Real.hasDerivAt_log hRpos.ne').comp K hdR).neg
    have hdm : HasDerivAt massGap (-((R0 K)⁻¹ * (1 - R0 K ^ 2 - R0 K / K))) K := by
      refine hdm_aux.congr_of_eventuallyEq ?_
      filter_upwards [Ioi_mem_nhds hK] with x hx
      exact massGap_eq_neg_log_R0 x hx
    have hds : HasDerivAt calabreseCardySat
        (-((1 : ℝ) / 6) * ((massGap K)⁻¹ * (-((R0 K)⁻¹ * (1 - R0 K ^ 2 - R0 K / K))))) K := by
      unfold calabreseCardySat
      exact ((Real.hasDerivAt_log hm.ne').comp K hdm).const_mul (-((1 : ℝ) / 6))
    refine ⟨?_, div_pos hR' (mul_pos (mul_pos (by norm_num) hm) hRpos)⟩
    convert hds using 1
    field_simp [hm.ne', hRpos.ne']
  have hmono : StrictMonoOn calabreseCardySat (Set.Ioi (0 : ℝ)) := by
    refine strictMonoOn_of_deriv_pos (convex_Ioi 0) ?_ ?_
    · intro x hx
      exact (hd x hx).1.continuousAt.continuousWithinAt
    · intro x hx
      rw [interior_Ioi] at hx
      rw [(hd x hx).1.deriv]
      exact (hd x hx).2
  exact ⟨hm_pos, hd, hmono⟩

/-- Koide ratio `Q(m₁, m₂, m₃) = (m₁ + m₂ + m₃) / (√m₁ + √m₂ + √m₃)²`. -/
def koideQ (m₁ m₂ m₃ : ℝ) : ℝ :=
  (m₁ + m₂ + m₃) / (Real.sqrt m₁ + Real.sqrt m₂ + Real.sqrt m₃) ^ 2

/-- **Universal Algebraic Koide Bounds (`1/3 ≤ Q ≤ 1`) & Extremal Witnesses:** -/
theorem koideQ_universal_bounds :
    (∀ m₁ m₂ m₃ : ℝ, 0 ≤ m₁ → 0 ≤ m₂ → 0 ≤ m₃ → 0 < m₁ + m₂ + m₃ →
      (1 : ℝ) / 3 ≤ koideQ m₁ m₂ m₃ ∧ koideQ m₁ m₂ m₃ ≤ 1) ∧
    (∀ m : ℝ, 0 < m → koideQ m m m = 1 / 3 ∧ koideQ m 0 0 = 1) := by
  refine ⟨?_, ?_⟩
  · intro m₁ m₂ m₃ h1 h2 h3 hsum
    set r₁ := Real.sqrt m₁
    set r₂ := Real.sqrt m₂
    set r₃ := Real.sqrt m₃
    have hsq1 : r₁ ^ 2 = m₁ := Real.sq_sqrt h1
    have hsq2 : r₂ ^ 2 = m₂ := Real.sq_sqrt h2
    have hsq3 : r₃ ^ 2 = m₃ := Real.sq_sqrt h3
    have hcross : 0 ≤ 2 * (r₁ * r₂ + r₂ * r₃ + r₃ * r₁) := by positivity
    have hden_pos : 0 < (r₁ + r₂ + r₃) ^ 2 := by nlinarith
    unfold koideQ
    change (1 : ℝ) / 3 ≤ (m₁ + m₂ + m₃) / (r₁ + r₂ + r₃) ^ 2 ∧
      (m₁ + m₂ + m₃) / (r₁ + r₂ + r₃) ^ 2 ≤ 1
    rw [div_le_div_iff₀ (by norm_num) hden_pos, div_le_one hden_pos]
    have hcs : (r₁ + r₂ + r₃) ^ 2 ≤ 3 * (r₁ ^ 2 + r₂ ^ 2 + r₃ ^ 2) := by
      nlinarith [sq_nonneg (r₁ - r₂), sq_nonneg (r₂ - r₃), sq_nonneg (r₃ - r₁)]
    constructor <;> nlinarith
  · intro m hm
    unfold koideQ
    have hsq : Real.sqrt m ^ 2 = m := Real.sq_sqrt hm.le
    constructor
    · have hden : (Real.sqrt m + Real.sqrt m + Real.sqrt m) ^ 2 = 9 * m := by nlinarith
      rw [hden]
      field_simp [hm.ne']
      ring
    · simp only [Real.sqrt_zero, add_zero, hsq]
      field_simp [hm.ne']

/-- Brannen–Koide cone root `r_k(M, δ) = √M (1 + √2 cos(δ + 2π k / 3))`. -/
def brannenRoot (M δ : ℝ) (k : ℕ) : ℝ :=
  Real.sqrt M * (1 + Real.sqrt 2 * Real.cos (δ + 2 * Real.pi * (k : ℝ) / 3))

/-- **Exact Brannen–Koide `Q = 2/3` Geometric Cone Theorem & Concrete Positive Witness:**
For ANY `M > 0` and `δ : ℝ`, `r₀ + r₁ + r₂ = 3 √M` and `r₀² + r₁² + r₂² = 6 M`; hence
whenever all three roots are nonnegative, `koideQ (r₀²) (r₁²) (r₂²) = 2 / 3` identically!
Non-vacuity is witnessed at `M = 1, δ = 0` (`r₀ = 1 + √2 > r₁ = r₂ = 1 - √2 / 2 > 0`). -/
theorem brannen_koide_eq_two_thirds :
    (∀ M δ : ℝ, 0 < M →
      brannenRoot M δ 0 + brannenRoot M δ 1 + brannenRoot M δ 2 = 3 * Real.sqrt M ∧
      brannenRoot M δ 0 ^ 2 + brannenRoot M δ 1 ^ 2 + brannenRoot M δ 2 ^ 2 = 6 * M ∧
      (0 ≤ brannenRoot M δ 0 → 0 ≤ brannenRoot M δ 1 → 0 ≤ brannenRoot M δ 2 →
        koideQ (brannenRoot M δ 0 ^ 2) (brannenRoot M δ 1 ^ 2) (brannenRoot M δ 2 ^ 2) = 2 / 3)) ∧
    (0 < brannenRoot 1 0 0 ∧ 0 < brannenRoot 1 0 1 ∧ 0 < brannenRoot 1 0 2 ∧
      koideQ (brannenRoot 1 0 0 ^ 2) (brannenRoot 1 0 1 ^ 2) (brannenRoot 1 0 2 ^ 2) = 2 / 3) := by
  have hcos_sum : ∀ δ : ℝ,
      Real.cos δ + Real.cos (δ + 2 * Real.pi / 3) + Real.cos (δ + 4 * Real.pi / 3) = 0 := by
    intro δ
    rw [Real.cos_add, Real.cos_add]
    have hc1 : Real.cos (2 * Real.pi / 3) = -(1 / 2) := by
      have : 2 * Real.pi / 3 = Real.pi - Real.pi / 3 := by ring
      rw [this, Real.cos_pi_sub, Real.cos_pi_div_three]
    have hs1 : Real.sin (2 * Real.pi / 3) = Real.sqrt 3 / 2 := by
      have : 2 * Real.pi / 3 = Real.pi - Real.pi / 3 := by ring
      rw [this, Real.sin_pi_sub, Real.sin_pi_div_three]
    have hc2 : Real.cos (4 * Real.pi / 3) = -(1 / 2) := by
      have : 4 * Real.pi / 3 = Real.pi / 3 + Real.pi := by ring
      rw [this, Real.cos_add_pi, Real.cos_pi_div_three]
    have hs2 : Real.sin (4 * Real.pi / 3) = -(Real.sqrt 3 / 2) := by
      have : 4 * Real.pi / 3 = Real.pi / 3 + Real.pi := by ring
      rw [this, Real.sin_add_pi, Real.sin_pi_div_three]
    rw [hc1, hs1, hc2, hs2]; ring
  have hcos_sq_sum : ∀ δ : ℝ,
      Real.cos δ ^ 2 + Real.cos (δ + 2 * Real.pi / 3) ^ 2 + Real.cos (δ + 4 * Real.pi / 3) ^ 2 = 3 / 2 := by
    intro δ
    have h2 : ∀ x : ℝ, Real.cos x ^ 2 = (1 + Real.cos (2 * x)) / 2 := by
      intro x; linarith [Real.cos_two_mul x]
    rw [h2, h2, h2]
    have ha1 : 2 * (δ + 2 * Real.pi / 3) = 2 * δ + 4 * Real.pi / 3 := by ring
    have ha2 : 2 * (δ + 4 * Real.pi / 3) = (2 * δ + 2 * Real.pi / 3) + 2 * Real.pi := by ring
    rw [ha1, ha2, Real.cos_add_two_pi]
    linarith [hcos_sum (2 * δ)]
  have hmain : ∀ M δ : ℝ, 0 < M →
      brannenRoot M δ 0 + brannenRoot M δ 1 + brannenRoot M δ 2 = 3 * Real.sqrt M ∧
      brannenRoot M δ 0 ^ 2 + brannenRoot M δ 1 ^ 2 + brannenRoot M δ 2 ^ 2 = 6 * M ∧
      (0 ≤ brannenRoot M δ 0 → 0 ≤ brannenRoot M δ 1 → 0 ≤ brannenRoot M δ 2 →
        koideQ (brannenRoot M δ 0 ^ 2) (brannenRoot M δ 1 ^ 2) (brannenRoot M δ 2 ^ 2) = 2 / 3) := by
    intro M δ hM
    have h0 : δ + 2 * Real.pi * ((0 : ℕ) : ℝ) / 3 = δ := by simp
    have h1 : δ + 2 * Real.pi * ((1 : ℕ) : ℝ) / 3 = δ + 2 * Real.pi / 3 := by simp
    have h2 : δ + 2 * Real.pi * ((2 : ℕ) : ℝ) / 3 = δ + 4 * Real.pi / 3 := by push_cast; ring
    have hsum : brannenRoot M δ 0 + brannenRoot M δ 1 + brannenRoot M δ 2 = 3 * Real.sqrt M := by
      unfold brannenRoot
      rw [h0, h1, h2]
      have hc := hcos_sum δ
      calc Real.sqrt M * (1 + Real.sqrt 2 * Real.cos δ) +
            Real.sqrt M * (1 + Real.sqrt 2 * Real.cos (δ + 2 * Real.pi / 3)) +
            Real.sqrt M * (1 + Real.sqrt 2 * Real.cos (δ + 4 * Real.pi / 3))
          = 3 * Real.sqrt M + Real.sqrt M * Real.sqrt 2 *
              (Real.cos δ + Real.cos (δ + 2 * Real.pi / 3) + Real.cos (δ + 4 * Real.pi / 3)) := by ring
        _ = 3 * Real.sqrt M := by rw [hc]; ring
    have hsq : brannenRoot M δ 0 ^ 2 + brannenRoot M δ 1 ^ 2 + brannenRoot M δ 2 ^ 2 = 6 * M := by
      unfold brannenRoot
      rw [h0, h1, h2]
      have hc := hcos_sum δ
      have hc2 := hcos_sq_sum δ
      have hMsq : Real.sqrt M ^ 2 = M := Real.sq_sqrt hM.le
      have h2sq : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
      calc (Real.sqrt M * (1 + Real.sqrt 2 * Real.cos δ)) ^ 2 +
            (Real.sqrt M * (1 + Real.sqrt 2 * Real.cos (δ + 2 * Real.pi / 3))) ^ 2 +
            (Real.sqrt M * (1 + Real.sqrt 2 * Real.cos (δ + 4 * Real.pi / 3))) ^ 2
          = Real.sqrt M ^ 2 * (3 + 2 * Real.sqrt 2 * (Real.cos δ + Real.cos (δ + 2 * Real.pi / 3) +
              Real.cos (δ + 4 * Real.pi / 3)) +
              Real.sqrt 2 ^ 2 * (Real.cos δ ^ 2 + Real.cos (δ + 2 * Real.pi / 3) ^ 2 +
              Real.cos (δ + 4 * Real.pi / 3) ^ 2)) := by ring
        _ = 6 * M := by rw [hMsq, hc, hc2, h2sq]; ring
    refine ⟨hsum, hsq, ?_⟩
    intro hr0 hr1 hr2
    unfold koideQ
    rw [Real.sqrt_sq hr0, Real.sqrt_sq hr1, Real.sqrt_sq hr2, hsum, hsq]
    have hMsq : (3 * Real.sqrt M) ^ 2 = 9 * M := by nlinarith [Real.sq_sqrt hM.le]
    rw [hMsq]
    field_simp [hM.ne']
    ring
  -- Concrete positive witness at M = 1, δ = 0: r0 = 1 + √2 > r1 = r2 = 1 - √2/2 > 0
  have hsqrt2_lt : Real.sqrt 2 < 2 := by
    have hsq : (Real.sqrt 2) ^ 2 < 2 ^ 2 := by rw [Real.sq_sqrt (by norm_num)]; norm_num
    nlinarith [Real.sqrt_nonneg 2]
  have hw0 : 0 < brannenRoot 1 0 0 := by
    unfold brannenRoot; simp; linarith [Real.sqrt_nonneg 2]
  have hw1 : 0 < brannenRoot 1 0 1 := by
    unfold brannenRoot
    have ha : (0 : ℝ) + 2 * Real.pi * ((1 : ℕ) : ℝ) / 3 = Real.pi - Real.pi / 3 := by push_cast; ring
    rw [ha, Real.cos_pi_sub, Real.cos_pi_div_three, Real.sqrt_one, one_mul]
    linarith
  have hw2 : 0 < brannenRoot 1 0 2 := by
    unfold brannenRoot
    have ha : (0 : ℝ) + 2 * Real.pi * ((2 : ℕ) : ℝ) / 3 = Real.pi / 3 + Real.pi := by push_cast; ring
    rw [ha, Real.cos_add_pi, Real.cos_pi_div_three, Real.sqrt_one, one_mul]
    linarith
  exact ⟨hmain, hw0, hw1, hw2, (hmain 1 0 one_pos).2.2 hw0.le hw1.le hw2.le⟩

/-- Unit tetrahedral bond vectors `ê_a = δ_a / √3` on `Foundation.Rung2.δ`. -/
def unitDiamondBond (a : Fin 4) (μ : Fin 3) : ℝ :=
  diamondBondVec a μ / Real.sqrt 3

/-- **`LT-215` 3D Diamond Quadratic (Rank-2) Simplex-Isotropy Equal-Mass No-Go & Rank-4 Contrast:**
1. Every `unitDiamondBond a` is a unit vector (`∑_μ ê_{a,μ}² = 1`);
2. Exact rank-2 isotropy tensor: `∑_a ê_{a,μ} ê_{a,ν} = (4/3) δ_{μν}`;
3. Exact quadratic plane-projection invariants for EVERY unit plane normal `n : Fin 3 → ℝ`
   (`∑_μ n_μ² = 1`): `∑_a (ê_a · n)² = 4 / 3`, `∑_a (1 - (ê_a · n)²) = 8 / 3`, and per-bond mean
   `(1 / 4) * ∑_a (1 - (ê_a · n)²) = 2 / 3` (independent of plane orientation `n`!);
4. Equal-mass / `Q = 1/3` collapse: ANY positive mass functional `f : ℝ → ℝ` evaluated on the
   quadratic rank-2 in-plane projection invariant `∑_a (1 - (ê_a · n)²)` on three planes gives
   identical masses `m₁ = m₂ = m₃` and `koideQ m₁ m₂ m₃ = 1 / 3` (never `2 / 3`);
5. Sharp rank-4 non-isotropy contrast (`T_d ⊊ SO(3)`): on unit normals `n_{100} = ![1, 0, 0]` and
   `n_{111} = ![1/√3, 1/√3, 1/√3]`, the quartic bond invariant distinguishes planes:
   `∑_a (ê_a · n_{100})^4 = 4 / 9 ≠ 28 / 27 = ∑_a (ê_a · n_{111})^4`. -/
theorem diamond_simplex_isotropy_equal_mass_nogo :
    (∀ a : Fin 4, ∑ μ : Fin 3, unitDiamondBond a μ ^ 2 = 1) ∧
    (∀ μ ν : Fin 3, ∑ a : Fin 4, unitDiamondBond a μ * unitDiamondBond a ν =
      if μ = ν then (4 : ℝ) / 3 else 0) ∧
    (∀ n : Fin 3 → ℝ, (∑ μ : Fin 3, n μ ^ 2 = 1) →
      (∑ a : Fin 4, (∑ μ : Fin 3, unitDiamondBond a μ * n μ) ^ 2 = 4 / 3) ∧
      (∑ a : Fin 4, (1 - (∑ μ : Fin 3, unitDiamondBond a μ * n μ) ^ 2) = 8 / 3) ∧
      (((1 : ℝ) / 4) * ∑ a : Fin 4, (1 - (∑ μ : Fin 3, unitDiamondBond a μ * n μ) ^ 2) = 2 / 3)) ∧
    (∀ (n₁ n₂ n₃ : Fin 3 → ℝ) (f : ℝ → ℝ),
      (∑ μ : Fin 3, n₁ μ ^ 2 = 1) → (∑ μ : Fin 3, n₂ μ ^ 2 = 1) → (∑ μ : Fin 3, n₃ μ ^ 2 = 1) →
      (∀ x : ℝ, 0 < f x) →
      let m₁ := f (∑ a : Fin 4, (1 - (∑ μ : Fin 3, unitDiamondBond a μ * n₁ μ) ^ 2))
      let m₂ := f (∑ a : Fin 4, (1 - (∑ μ : Fin 3, unitDiamondBond a μ * n₂ μ) ^ 2))
      let m₃ := f (∑ a : Fin 4, (1 - (∑ μ : Fin 3, unitDiamondBond a μ * n₃ μ) ^ 2))
      m₁ = m₂ ∧ m₂ = m₃ ∧ koideQ m₁ m₂ m₃ = 1 / 3) ∧
    (let n100 : Fin 3 → ℝ := ![1, 0, 0]
     let n111 : Fin 3 → ℝ := ![1 / Real.sqrt 3, 1 / Real.sqrt 3, 1 / Real.sqrt 3]
     (∑ μ : Fin 3, n100 μ ^ 2 = 1) ∧
     (∑ μ : Fin 3, n111 μ ^ 2 = 1) ∧
     (∑ a : Fin 4, (∑ μ : Fin 3, unitDiamondBond a μ * n100 μ) ^ 4 = 4 / 9) ∧
     (∑ a : Fin 4, (∑ μ : Fin 3, unitDiamondBond a μ * n111 μ) ^ 4 = 28 / 27)) := by
  have hsq3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hsqrt_ne : Real.sqrt 3 ≠ 0 := Real.sqrt_ne_zero'.mpr (by norm_num)
  have hunit : ∀ a : Fin 4, ∑ μ : Fin 3, unitDiamondBond a μ ^ 2 = 1 := by
    intro a
    rw [Fin.sum_univ_three]
    fin_cases a <;>
      simp [unitDiamondBond, diamondBondVec, Foundation.Rung2.δ, div_pow, hsq3] <;> norm_num
  have hiso : ∀ μ ν : Fin 3, ∑ a : Fin 4, unitDiamondBond a μ * unitDiamondBond a ν =
      if μ = ν then (4 : ℝ) / 3 else 0 := by
    intro μ ν
    rw [Fin.sum_univ_four]
    fin_cases μ <;> fin_cases ν <;>
      simp [unitDiamondBond, diamondBondVec, Foundation.Rung2.δ] <;>
      field_simp [hsqrt_ne] <;>
      nlinarith [hsq3]
  have hproj : ∀ n : Fin 3 → ℝ, (∑ μ : Fin 3, n μ ^ 2 = 1) →
      (∑ a : Fin 4, (∑ μ : Fin 3, unitDiamondBond a μ * n μ) ^ 2 = 4 / 3) ∧
      (∑ a : Fin 4, (1 - (∑ μ : Fin 3, unitDiamondBond a μ * n μ) ^ 2) = 8 / 3) ∧
      (((1 : ℝ) / 4) * ∑ a : Fin 4, (1 - (∑ μ : Fin 3, unitDiamondBond a μ * n μ) ^ 2) = 2 / 3) := by
    intro n hn
    rw [Fin.sum_univ_three] at hn
    have hnorm4 : ∑ a : Fin 4, (∑ μ : Fin 3, unitDiamondBond a μ * n μ) ^ 2 = 4 / 3 := by
      rw [Fin.sum_univ_four]
      simp only [Fin.sum_univ_three, unitDiamondBond, diamondBondVec, Foundation.Rung2.δ,
        Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two]
      have h4 :
          ((1 : ℝ) / Real.sqrt 3 * n 0 + (1 : ℝ) / Real.sqrt 3 * n 1 + (1 : ℝ) / Real.sqrt 3 * n 2) ^ 2 +
          ((1 : ℝ) / Real.sqrt 3 * n 0 + (-1 : ℝ) / Real.sqrt 3 * n 1 + (-1 : ℝ) / Real.sqrt 3 * n 2) ^ 2 +
          ((-1 : ℝ) / Real.sqrt 3 * n 0 + (1 : ℝ) / Real.sqrt 3 * n 1 + (-1 : ℝ) / Real.sqrt 3 * n 2) ^ 2 +
          ((-1 : ℝ) / Real.sqrt 3 * n 0 + (-1 : ℝ) / Real.sqrt 3 * n 1 + (1 : ℝ) / Real.sqrt 3 * n 2) ^ 2
          = (4 / Real.sqrt 3 ^ 2) * (n 0 ^ 2 + n 1 ^ 2 + n 2 ^ 2) := by
        field_simp [hsqrt_ne]
        ring
      norm_num at h4 ⊢
      linarith
    have hcomp : ∑ a : Fin 4, (1 - (∑ μ : Fin 3, unitDiamondBond a μ * n μ) ^ 2) = 8 / 3 := by
      rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin]
      simp only [nsmul_eq_mul, mul_one, Nat.cast_ofNat]
      linarith
    refine ⟨hnorm4, hcomp, ?_⟩
    rw [hcomp]; norm_num
  have hcoll : ∀ (n₁ n₂ n₃ : Fin 3 → ℝ) (f : ℝ → ℝ),
      (∑ μ : Fin 3, n₁ μ ^ 2 = 1) → (∑ μ : Fin 3, n₂ μ ^ 2 = 1) → (∑ μ : Fin 3, n₃ μ ^ 2 = 1) →
      (∀ x : ℝ, 0 < f x) →
      let m₁ := f (∑ a : Fin 4, (1 - (∑ μ : Fin 3, unitDiamondBond a μ * n₁ μ) ^ 2))
      let m₂ := f (∑ a : Fin 4, (1 - (∑ μ : Fin 3, unitDiamondBond a μ * n₂ μ) ^ 2))
      let m₃ := f (∑ a : Fin 4, (1 - (∑ μ : Fin 3, unitDiamondBond a μ * n₃ μ) ^ 2))
      m₁ = m₂ ∧ m₂ = m₃ ∧ koideQ m₁ m₂ m₃ = 1 / 3 := by
    intro n₁ n₂ n₃ f hn₁ hn₂ hn₃ hf
    dsimp only
    rw [(hproj n₁ hn₁).2.1, (hproj n₂ hn₂).2.1, (hproj n₃ hn₃).2.1]
    exact ⟨rfl, rfl, (koideQ_universal_bounds.2 (f (8 / 3)) (hf (8 / 3))).1⟩
  have hquartic :
      let n100 : Fin 3 → ℝ := ![1, 0, 0]
      let n111 : Fin 3 → ℝ := ![1 / Real.sqrt 3, 1 / Real.sqrt 3, 1 / Real.sqrt 3]
      (∑ μ : Fin 3, n100 μ ^ 2 = 1) ∧
      (∑ μ : Fin 3, n111 μ ^ 2 = 1) ∧
      (∑ a : Fin 4, (∑ μ : Fin 3, unitDiamondBond a μ * n100 μ) ^ 4 = 4 / 9) ∧
      (∑ a : Fin 4, (∑ μ : Fin 3, unitDiamondBond a μ * n111 μ) ^ 4 = 28 / 27) := by
    refine ⟨?_, ?_, ?_, ?_⟩
    · simp [Fin.sum_univ_three]
    · simp [Fin.sum_univ_three, hsq3]; norm_num
    · rw [Fin.sum_univ_four]
      simp [Fin.sum_univ_three, unitDiamondBond, diamondBondVec, Foundation.Rung2.δ]
      field_simp [hsqrt_ne]
      rw [show Real.sqrt 3 ^ 4 = (Real.sqrt 3 ^ 2) ^ 2 by ring, hsq3]
      norm_num
    · rw [Fin.sum_univ_four]
      simp [Fin.sum_univ_three, unitDiamondBond, diamondBondVec, Foundation.Rung2.δ]
      have hinv2 : (Real.sqrt 3)⁻¹ * (Real.sqrt 3)⁻¹ = 1 / 3 := by
        field_simp [hsqrt_ne]; rw [hsq3]
      have hterm1 : (Real.sqrt 3)⁻¹ * (Real.sqrt 3)⁻¹ + (Real.sqrt 3)⁻¹ * (Real.sqrt 3)⁻¹ +
          (Real.sqrt 3)⁻¹ * (Real.sqrt 3)⁻¹ = 1 := by linarith
      have hterm2 : (Real.sqrt 3)⁻¹ * (Real.sqrt 3)⁻¹ + -1 / Real.sqrt 3 * (Real.sqrt 3)⁻¹ +
          -1 / Real.sqrt 3 * (Real.sqrt 3)⁻¹ = -(1 / 3) := by
        have hneg : -1 / Real.sqrt 3 * (Real.sqrt 3)⁻¹ = -((Real.sqrt 3)⁻¹ * (Real.sqrt 3)⁻¹) := by ring
        rw [hneg]; linarith
      have hterm3 : -1 / Real.sqrt 3 * (Real.sqrt 3)⁻¹ + (Real.sqrt 3)⁻¹ * (Real.sqrt 3)⁻¹ +
          -1 / Real.sqrt 3 * (Real.sqrt 3)⁻¹ = -(1 / 3) := by linarith
      have hterm4 : -1 / Real.sqrt 3 * (Real.sqrt 3)⁻¹ + -1 / Real.sqrt 3 * (Real.sqrt 3)⁻¹ +
          (Real.sqrt 3)⁻¹ * (Real.sqrt 3)⁻¹ = -(1 / 3) := by linarith
      rw [hterm1, hterm2, hterm3, hterm4]
      norm_num
  exact ⟨hunit, hiso, hproj, hcoll, hquartic⟩

/-- BKT essential-singularity mass functional `M(α_sub, t) = exp(-π / √t) * t ^ α_sub`
(`koide_frame_dressing/paper.tex` Eq. 2 & `mass_spectrum_diamond/paper.tex` Eq. 3). -/
def bktMassFunc (α_sub t : ℝ) : ℝ :=
  Real.exp (-Real.pi / Real.sqrt t) * t ^ α_sub

/-- **BKT Essential-Singularity Mass Functional Positivity, Exact Derivative, Strict Monotonicity,
Full Essential-Singularity Collapse `bktMassFunc α_sub t → 0` for ALL `α_sub : ℝ`, & Postulated
Path-Casimir Mass Ordering:** -/
theorem bkt_mass_functional_monotonicity_and_singularity :
    (∀ α_sub t : ℝ, 0 < t → 0 < bktMassFunc α_sub t) ∧
    (∀ α_sub t : ℝ, 0 ≤ α_sub → 0 < t →
      HasDerivAt (bktMassFunc α_sub)
        (bktMassFunc α_sub t * (Real.pi / (2 * t * Real.sqrt t) + α_sub / t)) t ∧
      0 < bktMassFunc α_sub t * (Real.pi / (2 * t * Real.sqrt t) + α_sub / t)) ∧
    (∀ α_sub : ℝ, 0 ≤ α_sub → StrictMonoOn (bktMassFunc α_sub) (Set.Ioi (0 : ℝ))) ∧
    (∀ α_sub : ℝ, Tendsto (bktMassFunc α_sub) (𝓝[>] (0 : ℝ)) (𝓝 0)) ∧
    (∀ α_sub ε : ℝ, 0 ≤ α_sub → 0 < ε → ε < 5 →
      (0 : ℝ) < ((1 : ℝ) / 2) * (1 / 2 + 1) ∧
      ((1 : ℝ) / 2) * (1 / 2 + 1) < ((3 : ℝ) / 2) * (3 / 2 + 1) ∧
      ((3 : ℝ) / 2) * (3 / 2 + 1) < 4 * (((3 : ℝ) / 2) * (3 / 2 + 1)) ∧
      4 * (((3 : ℝ) / 2) * (3 / 2 + 1)) < (5 * (5 + 1)) * (1 - ε / 10) ∧
      (5 * (5 + 1)) * (1 - ε / 10) < 5 * (5 + 1) ∧
      bktMassFunc α_sub (((1 : ℝ) / 2) * (1 / 2 + 1)) < bktMassFunc α_sub (((3 : ℝ) / 2) * (3 / 2 + 1)) ∧
      bktMassFunc α_sub (((3 : ℝ) / 2) * (3 / 2 + 1)) < bktMassFunc α_sub (4 * (((3 : ℝ) / 2) * (3 / 2 + 1))) ∧
      bktMassFunc α_sub (4 * (((3 : ℝ) / 2) * (3 / 2 + 1))) < bktMassFunc α_sub ((5 * (5 + 1)) * (1 - ε / 10)) ∧
      bktMassFunc α_sub ((5 * (5 + 1)) * (1 - ε / 10)) < bktMassFunc α_sub (5 * (5 + 1))) := by
  have hpos : ∀ α_sub t : ℝ, 0 < t → 0 < bktMassFunc α_sub t := fun α_sub t ht =>
    mul_pos (Real.exp_pos _) (Real.rpow_pos_of_pos ht α_sub)
  have hd : ∀ α_sub t : ℝ, 0 ≤ α_sub → 0 < t →
      HasDerivAt (bktMassFunc α_sub)
        (bktMassFunc α_sub t * (Real.pi / (2 * t * Real.sqrt t) + α_sub / t)) t ∧
      0 < bktMassFunc α_sub t * (Real.pi / (2 * t * Real.sqrt t) + α_sub / t) := by
    intro α_sub t hα ht
    have hsq_pos : 0 < Real.sqrt t := Real.sqrt_pos.mpr ht
    have hdsqrt : HasDerivAt Real.sqrt (1 / (2 * Real.sqrt t)) t := Real.hasDerivAt_sqrt ht.ne'
    have hdiv : HasDerivAt (fun x => -Real.pi / Real.sqrt x)
        (Real.pi / (2 * t * Real.sqrt t)) t := by
      have h1 := (hasDerivAt_const t (-Real.pi)).div hdsqrt hsq_pos.ne'
      convert h1 using 1
      have htsq : Real.sqrt t ^ 2 = t := Real.sq_sqrt ht.le
      field_simp [hsq_pos.ne', ht.ne']
      rw [htsq]; ring
    have hexp : HasDerivAt (fun x => Real.exp (-Real.pi / Real.sqrt x))
        (Real.exp (-Real.pi / Real.sqrt t) * (Real.pi / (2 * t * Real.sqrt t))) t :=
      hdiv.exp
    have hrpow : HasDerivAt (fun x : ℝ => x ^ α_sub) (α_sub * t ^ (α_sub - 1)) t :=
      Real.hasDerivAt_rpow_const (Or.inl ht.ne')
    have hprod := hexp.mul hrpow
    have hrpow_id : α_sub * t ^ (α_sub - 1) = t ^ α_sub * (α_sub / t) := by
      rw [Real.rpow_sub ht, Real.rpow_one]
      field_simp [ht.ne']
    have hres : HasDerivAt (bktMassFunc α_sub)
        (bktMassFunc α_sub t * (Real.pi / (2 * t * Real.sqrt t) + α_sub / t)) t := by
      convert hprod using 1
      unfold bktMassFunc
      rw [hrpow_id]
      ring
    have hfac_pos : 0 < Real.pi / (2 * t * Real.sqrt t) + α_sub / t := by
      have h1 : 0 < Real.pi / (2 * t * Real.sqrt t) := div_pos Real.pi_pos (by positivity)
      have h2 : 0 ≤ α_sub / t := div_nonneg hα ht.le
      linarith
    exact ⟨hres, mul_pos (hpos α_sub t ht) hfac_pos⟩
  have hmono : ∀ α_sub : ℝ, 0 ≤ α_sub → StrictMonoOn (bktMassFunc α_sub) (Set.Ioi (0 : ℝ)) := by
    intro α_sub hα
    refine strictMonoOn_of_deriv_pos (convex_Ioi 0) ?_ ?_
    · intro x hx
      exact (hd α_sub x hα hx).1.continuousAt.continuousWithinAt
    · intro x hx
      rw [interior_Ioi] at hx
      rw [(hd α_sub x hα hx).1.deriv]
      exact (hd α_sub x hα hx).2
  have hsing : ∀ α_sub : ℝ, Tendsto (bktMassFunc α_sub) (𝓝[>] (0 : ℝ)) (𝓝 0) := by
    intro α_sub
    obtain ⟨n, hn⟩ := exists_nat_ge (-(2 * α_sub))
    have hsqrt_lim : Tendsto Real.sqrt (𝓝[>] (0 : ℝ)) (𝓝[>] (0 : ℝ)) := by
      rw [tendsto_nhdsWithin_iff]
      refine ⟨?_, ?_⟩
      · have h0 : Tendsto Real.sqrt (𝓝 (0 : ℝ)) (𝓝 (Real.sqrt 0)) := Real.continuous_sqrt.tendsto 0
        rw [Real.sqrt_zero] at h0
        exact h0.mono_left nhdsWithin_le_nhds
      · filter_upwards [self_mem_nhdsWithin] with t ht
        exact Real.sqrt_pos.mpr ht
    have hu_lim : Tendsto (fun t : ℝ => Real.pi / Real.sqrt t) (𝓝[>] (0 : ℝ)) atTop := by
      have hinv : Tendsto (fun t : ℝ => (Real.sqrt t)⁻¹) (𝓝[>] (0 : ℝ)) atTop :=
        tendsto_inv_nhdsGT_zero.comp hsqrt_lim
      have hpi : Tendsto (fun t : ℝ => Real.pi * (Real.sqrt t)⁻¹) (𝓝[>] (0 : ℝ)) atTop :=
        Tendsto.const_mul_atTop Real.pi_pos hinv
      simpa only [div_eq_mul_inv] using hpi
    have hdom_lim : Tendsto (fun t : ℝ => (Real.pi ^ n)⁻¹ * ((Real.pi / Real.sqrt t) ^ n *
        Real.exp (-(Real.pi / Real.sqrt t)))) (𝓝[>] (0 : ℝ)) (𝓝 0) := by
      have h1 := (Real.tendsto_pow_mul_exp_neg_atTop_nhds_zero n).comp hu_lim
      simpa [mul_zero] using h1.const_mul (Real.pi ^ n)⁻¹
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hdom_lim ?_ ?_
    · filter_upwards [self_mem_nhdsWithin] with t ht
      exact (hpos α_sub t ht).le
    · have hIoo : Set.Ioo (0 : ℝ) 1 ∈ 𝓝[>] (0 : ℝ) := Ioo_mem_nhdsGT (by norm_num)
      filter_upwards [hIoo] with t ht
      have ht_pos : 0 < t := ht.1
      have ht_le1 : t ≤ 1 := ht.2.le
      have hsq_pos : 0 < Real.sqrt t := Real.sqrt_pos.mpr ht_pos
      have hsq_le1 : Real.sqrt t ≤ 1 := by
        rw [← Real.sqrt_one]; exact Real.sqrt_le_sqrt ht_le1
      have hinv_ge1 : 1 ≤ (Real.sqrt t)⁻¹ := one_le_inv₀ hsq_pos |>.mpr hsq_le1
      have hpow_le : t ^ α_sub ≤ ((Real.sqrt t)⁻¹) ^ n := by
        have ht_eq : t ^ α_sub = ((Real.sqrt t)⁻¹) ^ (-(2 * α_sub)) := by
          have h1 : t = (Real.sqrt t) ^ (2 : ℝ) := by
            rw [Real.rpow_two, Real.sq_sqrt ht_pos.le]
          conv_lhs => rw [h1]
          rw [← Real.rpow_mul hsq_pos.le, Real.inv_rpow hsq_pos.le, ← Real.rpow_neg hsq_pos.le]
          congr 1; ring
        rw [ht_eq, ← Real.rpow_natCast]
        exact Real.rpow_le_rpow_of_exponent_le hinv_ge1 hn
      have halg : (Real.pi ^ n)⁻¹ * ((Real.pi / Real.sqrt t) ^ n * Real.exp (-(Real.pi / Real.sqrt t)))
          = Real.exp (-Real.pi / Real.sqrt t) * ((Real.sqrt t)⁻¹) ^ n := by
        have hpi_ne : Real.pi ^ n ≠ 0 := pow_ne_zero n Real.pi_ne_zero
        have hexp_eq : -(Real.pi / Real.sqrt t) = -Real.pi / Real.sqrt t := by ring
        rw [hexp_eq, div_eq_mul_inv, mul_pow]
        field_simp [hpi_ne]
      rw [halg]
      unfold bktMassFunc
      exact mul_le_mul_of_nonneg_left hpow_le (Real.exp_pos _).le
  have hcas : ∀ α_sub ε : ℝ, 0 ≤ α_sub → 0 < ε → ε < 5 →
      (0 : ℝ) < ((1 : ℝ) / 2) * (1 / 2 + 1) ∧
      ((1 : ℝ) / 2) * (1 / 2 + 1) < ((3 : ℝ) / 2) * (3 / 2 + 1) ∧
      ((3 : ℝ) / 2) * (3 / 2 + 1) < 4 * (((3 : ℝ) / 2) * (3 / 2 + 1)) ∧
      4 * (((3 : ℝ) / 2) * (3 / 2 + 1)) < (5 * (5 + 1)) * (1 - ε / 10) ∧
      (5 * (5 + 1)) * (1 - ε / 10) < 5 * (5 + 1) ∧
      bktMassFunc α_sub (((1 : ℝ) / 2) * (1 / 2 + 1)) < bktMassFunc α_sub (((3 : ℝ) / 2) * (3 / 2 + 1)) ∧
      bktMassFunc α_sub (((3 : ℝ) / 2) * (3 / 2 + 1)) < bktMassFunc α_sub (4 * (((3 : ℝ) / 2) * (3 / 2 + 1))) ∧
      bktMassFunc α_sub (4 * (((3 : ℝ) / 2) * (3 / 2 + 1))) < bktMassFunc α_sub ((5 * (5 + 1)) * (1 - ε / 10)) ∧
      bktMassFunc α_sub ((5 * (5 + 1)) * (1 - ε / 10)) < bktMassFunc α_sub (5 * (5 + 1)) := by
    intro α_sub ε hα hε1 hε2
    have h01 : (0 : ℝ) < ((1 : ℝ) / 2) * (1 / 2 + 1) := by norm_num
    have h12 : ((1 : ℝ) / 2) * (1 / 2 + 1) < ((3 : ℝ) / 2) * (3 / 2 + 1) := by norm_num
    have h23 : ((3 : ℝ) / 2) * (3 / 2 + 1) < 4 * (((3 : ℝ) / 2) * (3 / 2 + 1)) := by norm_num
    have h34 : 4 * (((3 : ℝ) / 2) * (3 / 2 + 1)) < (5 * (5 + 1)) * (1 - ε / 10) := by linarith
    have h45 : (5 * (5 + 1)) * (1 - ε / 10) < (5 : ℝ) * (5 + 1) := by linarith
    have hp1 : ((1 : ℝ) / 2) * (1 / 2 + 1) ∈ Set.Ioi (0 : ℝ) := h01
    have hp2 : ((3 : ℝ) / 2) * (3 / 2 + 1) ∈ Set.Ioi (0 : ℝ) := lt_trans h01 h12
    have hp3 : 4 * (((3 : ℝ) / 2) * (3 / 2 + 1)) ∈ Set.Ioi (0 : ℝ) := lt_trans hp2 h23
    have hp4 : (5 * (5 + 1)) * (1 - ε / 10) ∈ Set.Ioi (0 : ℝ) := lt_trans hp3 h34
    have hp5 : (5 : ℝ) * (5 + 1) ∈ Set.Ioi (0 : ℝ) := lt_trans hp4 h45
    have hm := hmono α_sub hα
    exact ⟨h01, h12, h23, h34, h45,
      hm hp1 hp2 h12, hm hp2 hp3 h23, hm hp3 hp4 h34, hm hp4 hp5 h45⟩
  exact ⟨hpos, hd, hmono, hsing, hcas⟩

/-- **Master Packaged Theorem 2 (Module 35, `LT-68` + Koide / `LT-215` Quadratic No-Go / BKT Algebra):**
Unifies exact Bessel Rényi-2 squared-kernel integral representations, strict coupling monotonicity
and Mathlib `StrictConcaveOn ℝ (Set.Ici 0)` of `Foundation.Bessel.renyi2`, spectral purity
`P(K) = e^{-2K} I₀(2K)` strict antitonicity, Calabrese–Cardy coupling-entanglement growth on
`Foundation.Bessel.massGap` (`dS_ent/dK > 0`), universal Koide algebraic bounds `1/3 ≤ Q ≤ 1`,
exact Brannen `Q = 2/3` geometric cone identity, `LT-215` diamond unit-bond / rank-2 isotropy
tensor / quadratic equal-mass `Q = 1/3` no-go + `{100}` vs `{111}` rank-4 quartic anisotropy
contrast, and BKT essential-singularity mass-functional monotonicity, full `∀ α_sub : ℝ`
essential-singularity `t → 0⁺` collapse, and Casimir-chain mass ordering. -/
theorem bessel_renyi2_spectral_purity_and_koide_bkt_mass_algebra :
    -- (2a) LT-68 Bessel Rényi-2 squared-kernel integral, monotonicity, purity bounds & StrictConcaveOn
    ((∀ K : ℝ,
        I0 (2 * K) = (1 / π) * ∫ θ in (0 : ℝ)..π, (Real.exp (K * Real.cos θ)) ^ 2 ∧
        besselSpectralPurity K = (1 / π) * ∫ θ in (0 : ℝ)..π, (Real.exp (K * (Real.cos θ - 1))) ^ 2 ∧
        besselSpectralPurity K = Real.exp (-renyi2 K) ∧
        renyi2 K = channelCapacity (2 * K) + 2 * K * (1 - R0 (2 * K))) ∧
     besselSpectralPurity 0 = 1 ∧
     renyi2 0 = 0 ∧
     (∀ K : ℝ, 0 < besselSpectralPurity K) ∧
     (∀ K : ℝ, HasDerivAt renyi2 (2 * (1 - R0 (2 * K))) K) ∧
     (∀ K : ℝ, HasDerivAt besselSpectralPurity (-(2 * besselSpectralPurity K * (1 - R0 (2 * K)))) K) ∧
     StrictMonoOn renyi2 (Set.Ici (0 : ℝ)) ∧
     StrictAntiOn besselSpectralPurity (Set.Ici (0 : ℝ)) ∧
     (∀ K : ℝ, 0 < K → 0 < renyi2 K ∧ besselSpectralPurity K < 1) ∧
     (∀ K : ℝ, 0 < K →
       HasDerivAt (fun x => 2 * (1 - R0 (2 * x)))
         (-(4 * (1 - R0 (2 * K) ^ 2 - R0 (2 * K) / (2 * K)))) K ∧
       -(4 * (1 - R0 (2 * K) ^ 2 - R0 (2 * K) / (2 * K))) < 0) ∧
     StrictConcaveOn ℝ (Set.Ici (0 : ℝ)) renyi2) ∧
    -- (2b) LT-68 Thm 6.1: Calabrese–Cardy mass-gap entanglement growth sign law
    ((∀ K : ℝ, 0 < K → 0 < massGap K) ∧
     (∀ K : ℝ, 0 < K →
       HasDerivAt calabreseCardySat
         ((1 - R0 K ^ 2 - R0 K / K) / (6 * massGap K * R0 K)) K ∧
       0 < (1 - R0 K ^ 2 - R0 K / K) / (6 * massGap K * R0 K)) ∧
     StrictMonoOn calabreseCardySat (Set.Ioi (0 : ℝ))) ∧
    -- (2c) Koide bounds, Brannen Q = 2/3 cone, LT-215 rank-2 no-go + rank-4 contrast, & BKT functional
    ((∀ m₁ m₂ m₃ : ℝ, 0 ≤ m₁ → 0 ≤ m₂ → 0 ≤ m₃ → 0 < m₁ + m₂ + m₃ →
       (1 : ℝ) / 3 ≤ koideQ m₁ m₂ m₃ ∧ koideQ m₁ m₂ m₃ ≤ 1) ∧
     (∀ m : ℝ, 0 < m → koideQ m m m = 1 / 3 ∧ koideQ m 0 0 = 1) ∧
     (∀ M δ : ℝ, 0 < M →
       brannenRoot M δ 0 + brannenRoot M δ 1 + brannenRoot M δ 2 = 3 * Real.sqrt M ∧
       brannenRoot M δ 0 ^ 2 + brannenRoot M δ 1 ^ 2 + brannenRoot M δ 2 ^ 2 = 6 * M ∧
       (0 ≤ brannenRoot M δ 0 → 0 ≤ brannenRoot M δ 1 → 0 ≤ brannenRoot M δ 2 →
         koideQ (brannenRoot M δ 0 ^ 2) (brannenRoot M δ 1 ^ 2) (brannenRoot M δ 2 ^ 2) = 2 / 3)) ∧
     (0 < brannenRoot 1 0 0 ∧ 0 < brannenRoot 1 0 1 ∧ 0 < brannenRoot 1 0 2 ∧
       koideQ (brannenRoot 1 0 0 ^ 2) (brannenRoot 1 0 1 ^ 2) (brannenRoot 1 0 2 ^ 2) = 2 / 3) ∧
     (∀ a : Fin 4, ∑ μ : Fin 3, unitDiamondBond a μ ^ 2 = 1) ∧
     (∀ μ ν : Fin 3, ∑ a : Fin 4, unitDiamondBond a μ * unitDiamondBond a ν =
       if μ = ν then (4 : ℝ) / 3 else 0) ∧
     (∀ n : Fin 3 → ℝ, (∑ μ : Fin 3, n μ ^ 2 = 1) →
       (∑ a : Fin 4, (∑ μ : Fin 3, unitDiamondBond a μ * n μ) ^ 2 = 4 / 3) ∧
       (∑ a : Fin 4, (1 - (∑ μ : Fin 3, unitDiamondBond a μ * n μ) ^ 2) = 8 / 3) ∧
       (((1 : ℝ) / 4) * ∑ a : Fin 4, (1 - (∑ μ : Fin 3, unitDiamondBond a μ * n μ) ^ 2) = 2 / 3)) ∧
     (∀ (n₁ n₂ n₃ : Fin 3 → ℝ) (f : ℝ → ℝ),
       (∑ μ : Fin 3, n₁ μ ^ 2 = 1) → (∑ μ : Fin 3, n₂ μ ^ 2 = 1) → (∑ μ : Fin 3, n₃ μ ^ 2 = 1) →
       (∀ x : ℝ, 0 < f x) →
       let m₁ := f (∑ a : Fin 4, (1 - (∑ μ : Fin 3, unitDiamondBond a μ * n₁ μ) ^ 2))
       let m₂ := f (∑ a : Fin 4, (1 - (∑ μ : Fin 3, unitDiamondBond a μ * n₂ μ) ^ 2))
       let m₃ := f (∑ a : Fin 4, (1 - (∑ μ : Fin 3, unitDiamondBond a μ * n₃ μ) ^ 2))
       m₁ = m₂ ∧ m₂ = m₃ ∧ koideQ m₁ m₂ m₃ = 1 / 3) ∧
     (let n100 : Fin 3 → ℝ := ![1, 0, 0]
      let n111 : Fin 3 → ℝ := ![1 / Real.sqrt 3, 1 / Real.sqrt 3, 1 / Real.sqrt 3]
      (∑ μ : Fin 3, n100 μ ^ 2 = 1) ∧
      (∑ μ : Fin 3, n111 μ ^ 2 = 1) ∧
      (∑ a : Fin 4, (∑ μ : Fin 3, unitDiamondBond a μ * n100 μ) ^ 4 = 4 / 9) ∧
      (∑ a : Fin 4, (∑ μ : Fin 3, unitDiamondBond a μ * n111 μ) ^ 4 = 28 / 27)) ∧
     (∀ α_sub t : ℝ, 0 < t → 0 < bktMassFunc α_sub t) ∧
     (∀ α_sub t : ℝ, 0 ≤ α_sub → 0 < t →
       HasDerivAt (bktMassFunc α_sub)
         (bktMassFunc α_sub t * (Real.pi / (2 * t * Real.sqrt t) + α_sub / t)) t ∧
       0 < bktMassFunc α_sub t * (Real.pi / (2 * t * Real.sqrt t) + α_sub / t)) ∧
     (∀ α_sub : ℝ, 0 ≤ α_sub → StrictMonoOn (bktMassFunc α_sub) (Set.Ioi (0 : ℝ))) ∧
     (∀ α_sub : ℝ, Tendsto (bktMassFunc α_sub) (𝓝[>] (0 : ℝ)) (𝓝 0)) ∧
     (∀ α_sub ε : ℝ, 0 ≤ α_sub → 0 < ε → ε < 5 →
       (0 : ℝ) < ((1 : ℝ) / 2) * (1 / 2 + 1) ∧
       ((1 : ℝ) / 2) * (1 / 2 + 1) < ((3 : ℝ) / 2) * (3 / 2 + 1) ∧
       ((3 : ℝ) / 2) * (3 / 2 + 1) < 4 * (((3 : ℝ) / 2) * (3 / 2 + 1)) ∧
       4 * (((3 : ℝ) / 2) * (3 / 2 + 1)) < (5 * (5 + 1)) * (1 - ε / 10) ∧
       (5 * (5 + 1)) * (1 - ε / 10) < 5 * (5 + 1) ∧
       bktMassFunc α_sub (((1 : ℝ) / 2) * (1 / 2 + 1)) < bktMassFunc α_sub (((3 : ℝ) / 2) * (3 / 2 + 1)) ∧
       bktMassFunc α_sub (((3 : ℝ) / 2) * (3 / 2 + 1)) < bktMassFunc α_sub (4 * (((3 : ℝ) / 2) * (3 / 2 + 1))) ∧
       bktMassFunc α_sub (4 * (((3 : ℝ) / 2) * (3 / 2 + 1))) < bktMassFunc α_sub ((5 * (5 + 1)) * (1 - ε / 10)) ∧
       bktMassFunc α_sub ((5 * (5 + 1)) * (1 - ε / 10)) < bktMassFunc α_sub (5 * (5 + 1)))) := by
  exact ⟨⟨bessel_renyi2_squared_kernel_integral, bessel_renyi2_monotonicity_purity_and_concavity.1,
    bessel_renyi2_monotonicity_purity_and_concavity.2.1,
    bessel_renyi2_monotonicity_purity_and_concavity.2.2.1,
    bessel_renyi2_monotonicity_purity_and_concavity.2.2.2.1,
    bessel_renyi2_monotonicity_purity_and_concavity.2.2.2.2.1,
    bessel_renyi2_monotonicity_purity_and_concavity.2.2.2.2.2.1,
    bessel_renyi2_monotonicity_purity_and_concavity.2.2.2.2.2.2.1,
    bessel_renyi2_monotonicity_purity_and_concavity.2.2.2.2.2.2.2.1,
    bessel_renyi2_monotonicity_purity_and_concavity.2.2.2.2.2.2.2.2.1,
    bessel_renyi2_monotonicity_purity_and_concavity.2.2.2.2.2.2.2.2.2⟩,
    calabrese_cardy_clr_entanglement_growth,
    ⟨koideQ_universal_bounds.1, koideQ_universal_bounds.2,
     brannen_koide_eq_two_thirds.1, brannen_koide_eq_two_thirds.2,
     diamond_simplex_isotropy_equal_mass_nogo.1,
     diamond_simplex_isotropy_equal_mass_nogo.2.1,
     diamond_simplex_isotropy_equal_mass_nogo.2.2.1,
     diamond_simplex_isotropy_equal_mass_nogo.2.2.2.1,
     diamond_simplex_isotropy_equal_mass_nogo.2.2.2.2,
     bkt_mass_functional_monotonicity_and_singularity.1,
     bkt_mass_functional_monotonicity_and_singularity.2.1,
     bkt_mass_functional_monotonicity_and_singularity.2.2.1,
     bkt_mass_functional_monotonicity_and_singularity.2.2.2.1,
     bkt_mass_functional_monotonicity_and_singularity.2.2.2.2⟩⟩

end BesselRenyiAndKoideBKT

/-! ## Registered Rung-2 NodeMeta Entries -/

section RegisteredNodes

def node_weyl_diamond_a_d_cartan_roots_character_and_denominator : NodeMeta :=
  { decl := ``weyl_diamond_a_d_cartan_roots_character_and_denominator,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: general-d equiangular (d+1)-vector simplex with s - c = 1 (bridged to Foundation.Rung2.Simplex.equiangular_zero_sum_inner), Foundation.Rung2.δ normalized 3D diamond bonds (s = 3/4, c = -1/4), Module 29B diamondStructFactor and diamondFccPair, SU(4) Cartan torus fundamental character su4FundChar and complex Weyl denominator su4WeylDenom, pure-gauge vertex coboundaries U_{ij} = g_i⁻¹ g_j / R_iᵀ R_j on 4-cycles and 6-cycles, and Hermitian chiral-anticommuting pairs {τ, H} = 0",
      "SCOPE: exact algebraic Cartan-matrix, root-system, unimodular Bravais-to-root, direct Bravais Gram, Cartan-character, Complex.normSq Weyl-denominator factorization & chamber-wall (LT-87), 4/6-cycle pure-gauge flatness (LT-36), and chiral-expectation no-go + Pauli witness (LT-173) identities; does NOT formalize LieAlgebra representation theory, Standard Model SU(3)_c × SU(2)_L × U(1)_Y anomaly cancellation, Weinberg angle θ_W, or W/Z boson masses"
    ],
    title := "WEYL–DIAMOND LIE-THEORY BRIDGE (LT-87) & GAUGE/CHIRAL OBSTRUCTIONS (LT-36, LT-173): proves for all d the Simplex zero-sum normalization, exact index-coincidence root inner products, A_d Cartan matrix, root length 2, distinctness, and d(d+1)/2 positive roots; instantiates on 3D Foundation.Rung2.δ (A_3 Cartan det=4, unimodular Bravais bridge det=-1, direct Bravais Gram I_3+J_3), proves Cartan tracelessness, diamondStructFactor = su4FundChar, diamondFccPair positive-root bijection, and exact Complex.normSq SU(4) Weyl-denominator factorization & chamber-wall zeros on Module 29B, plus LT-36 4/6-cycle pure-gauge flatness and LT-173 chiral-expectation vanishing with Pauli witness",
    paper := "Foundation/Rung2_Matter_3D/WeylDiamondLieAndBesselRenyiKoide.lean (Module 35, Part 1; LT-87, LT-36, LT-173)" }

def node_bessel_renyi2_spectral_purity_and_koide_bkt_mass_algebra : NodeMeta :=
  { decl := ``bessel_renyi2_spectral_purity_and_koide_bkt_mass_algebra,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: Foundation.Bessel I0/I1/R0, ChannelCapacity.renyi2, EntropySpectrum.massGap, spectral purity P(K) = e^{-2K} I₀(2K), Calabrese–Cardy surrogate -(1/6) log(massGap K), Koide ratio Q(m₁,m₂,m₃), Brannen Q = 2/3 cone parametrization, unitDiamondBond rank-2/rank-4 tetrahedral projections (LT-215), and BKT essential-singularity mass functional exp(-π/√t) * t^α_sub",
      "SCOPE: exact squared-kernel integral representations (discrete Bessel Fourier Parseval sum ∑ I_n² = I₀(2K) remains carried), HasDerivAt, strict coupling monotonicity and StrictConcaveOn ℝ (Set.Ici 0) on renyi2, algebraic Koide bounds, formal LT-215 quadratic (rank-2) projection equal-mass Q = 1/3 no-go with {100} vs {111} rank-4 quartic anisotropy contrast (4/9 ≠ 28/27), and full ∀ α_sub : ℝ essential-singularity collapse bktMassFunc α_sub t → 0; Calabrese–Cardy CFT identification is external (no quantum Hilbert-space entanglement or Bell/CHSH 2√2), and lepton/proton path assignments j = (1/2, 3/2, 5) / z R₀⁴ remain postulated (with unresolved double-hexagon n = 10 vs 11 counting and integer j = 5 spin gaps in legacy LT-216)"
    ],
    title := "BESSEL RÉNYI-2 SPECTRAL PURITY (LT-68), KOIDE / LT-215 QUADRATIC ISOTROPY NO-GO & BKT MASS ALGEBRA: proves exact squared-kernel integrals, strict coupling monotonicity and StrictConcaveOn ℝ [0,∞) on Foundation.Bessel.renyi2, strict antitonicity on spectral purity P(K) = e^{-2K} I₀(2K), strict positivity of Calabrese–Cardy coupling-entanglement growth dS_ent/dK > 0 on Foundation.Bessel.massGap (LT-68 Thm 6.1), universal Koide bounds 1/3 ≤ Q ≤ 1, exact Brannen Q = 2/3 cone identity, LT-215 unit-bond rank-2 isotropy equal-mass Q = 1/3 no-go + rank-4 {100}/{111} contrast, and full ∀ α_sub : ℝ BKT essential-singularity t → 0⁺ collapse & Casimir mass ordering",
    paper := "Foundation/Rung2_Matter_3D/WeylDiamondLieAndBesselRenyiKoide.lean (Module 35, Part 2; LT-68, LT-215, Koide/BKT)" }

end RegisteredNodes

end

end Foundation.Rung2.WeylDiamondLieAndBesselRenyiKoide
