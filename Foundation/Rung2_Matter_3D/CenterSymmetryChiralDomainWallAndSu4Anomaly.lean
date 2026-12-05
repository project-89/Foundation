/-
Rung 2 (matter / 3D) — CENTER-SYMMETRY FERMION OBSTRUCTION, POISSON BESSEL POSITIVITY & BINARY
OCTAHEDRAL `2O` (`LT-116`), MASSIVE BIPARTITE / FURRY / X-POINT SEMI-DIRAC OBSTRUCTIONS (`LT-176C`,
`LT-71`, `LT-100`), GINSPARG–WILSON & KAPLAN DOMAIN-WALL CHIRAL ZERO MODES, `SU(4) → SU(3)_c × U(1)_{B-L}`
TETRAHEDRAL BRANCHING, SM HYPERCHARGE ANOMALY UNIQUENESS, AND JARLSKOG `N_gen ≥ 3` CP VIOLATION
(Module 41 — Gap 3).

Directly extends:
- `Foundation.Bessel` (`Bessel.lean`, `BesselFamily.lean`: `I0`, `I1`, `In`, `In_recurrence`);
- `Foundation.Rung0.BinaryTetrahedralObstruction` (`BinaryTetrahedral` `2T` of order `24`);
- `Foundation.Rung2.Diamond` (`δ`) & `Foundation.Rung2.Dirac` (`chiralΓ`, `σy`);
- `Foundation.Rung2.DiamondEmergentMetric` (Module 29B, `DiamondEmergentMetricAndSpin2.lean`:
  `diamondStructFactor`, `diamondStructFactorRe`, `diamondStructFactorIm`, `diamondBondVec`,
  `diamondFccPair`);
- `Foundation.Rung2.WeylDiamondLieAndBesselRenyiKoide` (Module 35: `normDiamondBond`).

WHAT IS PROVEN (3 registered Rung-2 headline theorems with `NodeMeta`; `0 sorry`, standard Lean
axioms `[propext, Classical.choice, Quot.sound]` only; all `root := .mathematics`):

1. **Center-Symmetry Fermion Obstruction, General Poisson Integral Positivity of `In`, Fundamental
   `SU(2)` Bessel-Difference Formula & Binary Octahedral Double Group `2O` (`LT-116`)
   (`center_symmetry_fermion_obstruction_bessel_diff_and_2O`, `rung := 2, root := .mathematics`):**
   - **(1a) Exact `ℤ₂` Center-Symmetry Fermion Obstruction (`LT-116` Thm 2.1):**
     For ANY center-even weight `w : ℝ → ℝ` (`∀ φ, w (π - φ) = w φ`) — instantiated concretely by
     the `SO(3)` adjoint Boltzmann weight `w_adj K φ = exp (K * (1 + 2 cos (2φ)))` (whose spin-`0`
     coefficient is strictly positive for every `K : ℝ`) — and EVERY half-integer spin `m = 2k + 1`
     (`j = k + 1/2`), the smooth Haar-weighted Peter–Weyl coefficient
     `(2 / π) ∫_0^π w(φ) sin((m + 1) φ) sin φ dφ` vanishes IDENTICALLY (`= 0`)!
   - **(1b) Exact Poisson Integral Formula & Universal Positivity of `In n x` (`BesselFamily`):**
     For EVERY `n : ℕ` and EVERY `x : ℝ`, proves Poisson's integral representation
     `In n x = (x ^ n / (π * oddDoubleFact n)) * ∫_0^π exp (x cos θ) sin^(2n) θ dθ`,
     yielding universal strict positivity `0 < In n x` for ALL `n : ℕ` and ALL `x > 0`!
   - **(1c) Fundamental `SU(2)` Bessel-Difference Formula (`LT-116` Thm 4.1):**
     For the fundamental `SU(2)` weight `w_fund K φ = exp (2 K cos φ)`, proves for EVERY `m : ℕ`
     (`j = m / 2`, both integer AND half-integer spins!) that
     `su2FundCoeff m K = In m (2 * K) - In (m + 2) (2 * K) = ((m + 1) / K) * In (m + 1) (2 * K)`,
     is strictly positive (`> 0`) for ALL `K > 0`, breaking the center-symmetry fermion obstruction
     (paired with the arithmetic Casimir reference identity `((1/2)(3/2)) / (1·2) = 3 / 8`).
   - **(1d) Binary Octahedral Double Group `2O : Subgroup (unitary ℍ)` (Order 48, Extending `2T`):**
     Constructs `BinaryOctahedral : Subgroup (unitary ℍ)` directly as the index-2 extension
     `2T ⊔ s₀ · 2T` (`s₀ = (1 + i) / √2`) of `BinaryTetrahedralObstruction.BinaryTetrahedral`,
     proving exact subgroup closure, strict containment `BinaryTetrahedral < BinaryOctahedral`,
     exact cardinality `Nat.card BinaryOctahedral = 48` (`2 × 24`), exact match to the explicit
     48-element enumeration `binaryOctahedralElem`, non-abelian multiplication, and the arithmetic
     Burnside reference sum `1² + 1² + 2² + 3² + 3² + 2² + 2² + 4² = 48`.

2. **Massive Bipartite `±E` No-Go (`LT-176C`), Furry `C`-Parity Trilinear Obstruction (`LT-71`),
   3D Diamond `X`-Point Semi-Dirac Valleys (`LT-100`), Ginsparg–Wilson Chirality & Kaplan
   Domain-Wall Chiral Zero Modes
   (`bipartite_chiral_furry_xpoint_and_kaplan_domain_wall`, `rung := 2, root := .mathematics`):**
   - **(2a) `LT-176C` Massive Bipartite `±E` Spectral Pairing No-Go + Nontrivial Witness:**
     For ANY finite `n`, ANY real staggered Semenoff mass `m : ℝ`, and ANY complex hopping block
     `F : Matrix (Fin n) (Fin n) ℂ` (including arbitrary `U(1)` or `SU(2)` bond links and `π`-flux),
     the Hermitian block Hamiltonian `H = [[m I, F], [Fᴴ, -m I]]` satisfies exact block-diagonal
     squaring `H² = blockDiag (m² I + F Fᴴ, m² I + Fᴴ F)` AND exact `±E` eigenpair duality: for
     every eigenvector `ψ` with `H ψ = E ψ`, the explicit partner `φ = (F ψ_B, -Fᴴ ψ_A)` satisfies
     `H φ = -E φ`, `‖φ‖² = (E² - m²) ‖ψ‖²`, and `ψ ≠ 0 → E² ≠ m² → φ ≠ 0` — certified by an
     explicit nontrivial witness (`n = 1, m = 3, F = !![4], E = 5, ψ = (2, 1), φ = (4, -8) ≠ 0`).
   - **(2b) `LT-71` Furry Charge-Conjugation Trilinear Obstruction:**
     For ANY finite configuration space `Ω` with involution `C : Ω → Ω` (`C (C ω) = ω`), `C`-even
     weight `W (C ω) = W ω`, `C`-odd observable `A (C ω) = -A ω`, and `C`-even observable
     `M (C ω) = M ω`, ALL odd-power correlators `∑_ω W(ω) A(ω)^(2k+1) M(ω) = 0` vanish identically
     (instantiated on cosine-coupled phase-frame weights under `θ ↦ -θ` with an explicit strictly
     positive even-power contrast).
   - **(2c) `LT-100` 3D Diamond `X`-Point Semi-Dirac Valleys & `C₃` Triplet Symmetry:**
     Directly on Module 29B's `diamondStructFactor 1 k`, proves exact vanishing at all three
     distinct `X`-valleys `X_x = (π/2, 0, 0)`, `X_y = (0, π/2, 0)`, `X_z = (0, 0, π/2)`, exact `C₃`
     cyclic permutation invariance `(k_x, k_y, k_z) ↦ (k_y, k_z, k_x)` (sending
     `X_y → X_x`, `X_z → X_y`, `X_x → X_z`, i.e. `X_x ↦ X_z ↦ X_y ↦ X_x`),
     and the exact closed-form semi-Dirac dispersion around `X_x`:
     `diamondStructFactor 1 (X_x + q) = -4 sin q_x cos q_y cos q_z - 4 i cos q_x sin q_y sin q_z`
     (linear `-4 q_x` along `x`, quadratic `-4 i q_y q_z` along `y, z`).
   - **(2d) Ginsparg–Wilson Lattice Chirality & 1D Kaplan Domain-Wall Unpaired Chiral Zero Mode:**
     1. For ANY matrix `D` obeying the Ginsparg–Wilson relation `D γ₅ + γ₅ D = a D γ₅ D` with
        `γ₅² = 1`, the modified lattice chirality `γ̂₅ := γ₅ (1 - a D)` satisfies BOTH exact
        modified anticommutation `D γ̂₅ + γ₅ D = 0` AND exact involution `γ̂₅² = 1` — certified by
        an explicit nonzero `γ₅`-Hermitian `2 × 2` overlap family
        `D(θ) = (1/a)(1 - cos θ · 1 - i sin θ · σ_y)` with `chiralΓ² = 1` for which naive
        chirality strictly fails (`D(θ) chiralΓ + chiralΓ D(θ) ≠ 0`) whenever `cos θ ≠ 1`;
     2. For the 1D continuous Kaplan/Jackiw–Rebbi kink `M(s) = M₀ tanh (κ s)` (`M₀ > 0, κ > 0`):
        the right-handed spinor `ψ₊(s) = (cosh (κ s))^(-M₀/κ) ![1, 0]` is the UNIQUE (up to scalar
        multiple) solution of `φ₊' + M(s) φ₊ = 0`, obeys `chiralΓ ψ₊ = +ψ₊`, exponential
        localization `0 < φ₊(s) ≤ 2^(M₀/κ) exp (-M₀ |s|)`, and genuine `L²(ℝ)` integrability
        `Integrable (fun s => φ₊(s) ^ 2) volume`, whereas every left-handed partner
        (`chiralΓ ψ₋ = -ψ₋`, `φ₋' - M φ₋ = 0`) satisfies `φ₋(s) = φ₋(0) (cosh (κ s))^(+M₀/κ)`,
        diverging to `+∞` as BOTH `s → +∞` AND `s → -∞` and failing `L²(ℝ)` integrability
        whenever `φ₋(0) ≠ 0` — leaving a SINGLE `L²`-normalizable unpaired chiral fermion!

3. **`SU(4) → SU(3)_c × U(1)_{B-L}` Tetrahedral `[111]` Branching, 1-Generation Minimal Standard
   Model Chiral Anomaly Hypercharge Uniqueness, & Kobayashi–Maskawa / Jarlskog `N_gen ≥ 3` CP
   Violation (`su4_to_su3_u1_branching_sm_anomaly_uniqueness_and_jarlskog`, `rung := 2, root := .mathematics`):**
   - **(3a) `A₃ = SU(4) → SU(3)_c × U(1)_{B-L}` `[111]` Branching on `Foundation.Rung2.δ`:**
     Splitting the 4 tetrahedral weights `normDiamondBond` (Module 35) into apex `a = 0` (`[111]`
     lepton) and basal triangle `a ∈ {1, 2, 3}` (3 colors), proves:
     1. Exact `[111]` linear charge projection `tetrahedralBLProj v := -(4/3) (v · δ̃₀)` yields
        `B - L` eigenvalues `-1` (apex `δ̃₀`) and `+1/3` (basal color triplet `δ̃₁, δ̃₂, δ̃₃`) with
        tracelessness `-1 + 3(1/3) = 0`;
     2. Exact split of the `6` positive `A₃` root pairs `diamondFccPair` (Module 29B) into **3 color
        `A₂ = SU(3)_c` roots** (`p ∈ {3, 4, 5}`, `δ̃_a - δ̃_b` orthogonal to `[111]`, `tetrahedralBLProj = 0`,
        with simple roots `β₁ = δ̃₂ - δ̃₁, β₂ = δ̃₃ - δ̃₂` having exact `A₂` Cartan Gram matrix
        `!![2, -1; -1, 2]`, `det = 3`) and **3 leptoquark coset roots** (`p ∈ {0, 1, 2}`, carrying
        exact `[111]` projection `tetrahedralBLProj (δ̃₀ - δ̃_a) = -4/3` and
        `tetrahedralBLProj (δ̃_a - δ̃₀) = +4/3`).
   - **(3b) Exact 1-Generation Minimal 5-Multiplet SM Chiral Anomaly Cancellation & Uniqueness:**
     For the minimal 5-multiplet 1-generation Standard Model left-handed Weyl hypercharges
     `(y_Q, y_u, y_d, y_L, y_e) : ℝ⁵` (without a sterile right-handed neutrino `ν_R^c`), proves:
     1. The canonical SM assignment `(1/6, -2/3, 1/3, -1/2, 1)` satisfies all four anomaly equations
        (`[SU(3)]² U(1)`, `[SU(2)]² U(1)`, `[grav]² U(1)`, `[U(1)]³`) alongside the arithmetic Witten
        `SU(2)_L` doublet-count parity check `(3 + 1) % 2 = 0`;
     2. **Complete Algebraic Uniqueness & Derived Charge Neutrality:** ANY real solution of
        `SmChiralAnomalyFree` satisfies `y_L = -3 y_Q`, `y_e = 6 y_Q`, `y_u + y_d = -2 y_Q`,
        **exact derived hydrogen/proton–electron electric-charge neutrality**
        `2 (1/2 + y_Q) + (-1/2 + y_Q) + (-1/2 + y_L) = 0` (directly from `3 y_Q + y_L = 0`), AND
        (via the factored cubic `-18 y_Q (y_u + 4 y_Q) (y_u - 2 y_Q) = 0`) whenever `y_Q ≠ 0` is
        forced to equal the canonical SM hypercharge ratios up to overall normalization and
        `u_R^c ↔ d_R^c` relabeling (with exact vector-like EM matching `Q(u_L) = -y_u = 2/3`,
        `Q(d_L) = -y_d = -1/3`, `Q(e_L) = -y_e = -1`, `Q(ν_L) = 0` at `y_Q = 1/6, y_u = -4 y_Q`)!
   - **(3c) Kobayashi–Maskawa / Jarlskog `N_gen ≥ 3` CP-Violation Necessity:**
     1. Exact phase-counting identity `N² - N(N-1)/2 - (2N - 1) = (N - 1)(N - 2)/2` (`= 0` for
        `N = 1, 2` and `= 1` for `N = 3`);
     2. **Explicit `N = 2` Zero-CP-Violation Theorem:** For EVERY `2 × 2` unitary matrix `U ∈ U(2)`,
        row orthogonality forces `U₀₀ U₁₁ U₀₁* U₁₀* = -|U₀₁|² |U₁₁|² ∈ ℝ`, so its Jarlskog
        invariant vanishes identically (`jarlskog U = 0`);
     3. **Explicit `N = 3` Jarlskog Rephasing Invariance & Irremovable-Phase `U(3)` Witness:** Proves
        `jarlskog V := (V 0 0 * V 1 1 * star (V 0 1) * star (V 1 0)).im` is strictly invariant under
        ALL diagonal rephasings `V ↦ diag(d_L) * V * diag(d_R)` (`‖d_L i‖ = ‖d_R j‖ = 1`),
        constructs the explicit `3 × 3` unitary DFT matrix `dft3Matrix ∈ U(3)` with strictly nonzero
        Jarlskog invariant `jarlskog dft3Matrix = +√3 / 18 ≠ 0`, and deduces as a corollary that NO
        diagonal unitary rephasing can make `dft3Matrix` entrywise real!

HARD BOUNDARY (do not round up):
- **Center Symmetry & `2O` (Part 1):** Certifies the exact `ℤ₂` center-symmetry fermion obstruction,
  universal Poisson positivity of `In n x`, fundamental `SU(2)` Bessel-difference propagation
  `b_m(K) > 0`, and the 48-element double group `2O ⊂ unitary ℍ`. The Casimir ratio `3/8` and
  Burnside sum `1²+1²+2²+3²+3²+2²+2²+4² = 48` are included strictly as arithmetic reference
  identities (no Casimir differential operator and no `2O` irrep/conjugacy-class classification are
  formalized). Does NOT derive fermion statistics from bosonic spin frames dynamically or compute
  full 3D interacting lattice Green's functions.
- **Chirality & Domain Walls (Part 2):** Certifies exact massive bipartite `±E` pairing (`LT-176C`),
  Furry `C`-parity trilinear vanishing (`LT-71`), 3D diamond `X`-valley semi-Dirac geometry
  (`LT-100`), Ginsparg–Wilson modified chirality (with `γ₅`-Hermitian overlap witness breaking naive
  chirality), and the 1D continuous Kaplan/Jackiw–Rebbi unique `L²`-normalizable unpaired chiral
  zero mode vs two-sided divergent non-`L²` opposite-chirality partner. Does NOT prove dynamical
  spontaneous breaking of `Fd-3m → F-43m` or construct a 4+1D interacting lattice chiral gauge theory.
- **SM Branching, Anomalies & `N_gen ≥ 3` (Part 3):** Certifies the exact algebraic `A₃ → A₂ × U(1)`
  `[111]` tetrahedral root split on `diamondFccPair`, exact minimal 5-multiplet 1-generation SM
  hypercharge anomaly uniqueness (assuming no sterile right-handed neutrino `ν_R^c`; adding `ν_R^c`
  reopens a 1-parameter `B - L` shift unless `y_ν = 0`) + derived charge neutrality, and
  Kobayashi–Maskawa / Jarlskog `N_gen ≥ 3` CP-violation necessity. Full `15 = 8 ⊕ 1 ⊕ 3 ⊕ 3̄`
  `su(4)` Lie-bracket / adjoint representation theory and `π₄(SU(2)) = ℤ₂` homotopy (`(3+1)%2=0`
  is an arithmetic doublet-count parity check only) are NOT formalized; does NOT derive electroweak
  symmetry breaking (`SU(2)_L × U(1)_Y → U(1)_em`), Higgs VEV, Yukawa mass hierarchies, or measured
  CKM/PMNS mixing angles from first-principles lattice dynamics.
- **Rooting classification:** All three master theorems are honestly marked `root := .mathematics`.

HONEST STATUS: `proven` (kernel-certified, no axioms beyond `[propext, Classical.choice, Quot.sound]`,
zero `sorry`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.BesselFamily
import Foundation.Rung0_Substrate.BinaryTetrahedralObstruction
import Foundation.Rung2_Matter_3D.Diamond
import Foundation.Rung2_Matter_3D.Dirac
import Foundation.Rung2_Matter_3D.WeylDiamondLieAndBesselRenyiKoide

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly

open Foundation.Meta
open Foundation.Bessel
open Foundation.Rung2
open Foundation.Rung2.DiamondEmergentMetric (diamondStructFactor diamondStructFactorRe
  diamondStructFactorIm diamondBondVec diamondFccPair)
open Foundation.Rung2.WeylDiamondLieAndBesselRenyiKoide
open Real intervalIntegral MeasureTheory
open scoped Matrix Quaternion

noncomputable section

/-! ## Part 1: Center-Symmetry Fermion Obstruction, Poisson Positivity of `In`, `b_m(K) > 0` & `2O` (`LT-116`) -/

section CenterSymmetryAnd2O

/-- Smooth Haar-weighted `SU(2)` character inner product `(2 / π) ∫_0^π w(φ) sin((m + 1) φ) sin φ dφ`
for spin `j = m / 2` (`m = 2j : ℕ`, pole-free everywhere on `[0, π]`). -/
def su2PeterWeylCoeff (w : ℝ → ℝ) (m : ℕ) : ℝ :=
  (2 / π) * ∫ φ in (0 : ℝ)..π, w φ * (Real.sin (((m : ℝ) + 1) * φ) * Real.sin φ)

/-- The `SO(3)` adjoint Boltzmann weight on `SU(2)` class angles:
`w_adj(K, φ) = exp (K * (1 + 2 cos (2φ))) = exp (K * χ_1(φ))`. -/
def su2AdjointWeight (K φ : ℝ) : ℝ :=
  Real.exp (K * (1 + 2 * Real.cos (2 * φ)))

/-- The `SU(2)` fundamental Boltzmann weight on class angles:
`w_fund(K, φ) = exp (2 K cos φ) = exp (K * χ_{1/2}(φ))`. -/
def su2FundWeight (K φ : ℝ) : ℝ :=
  Real.exp (2 * K * Real.cos φ)

lemma su2AdjointWeight_center_even (K φ : ℝ) :
    su2AdjointWeight K (π - φ) = su2AdjointWeight K φ := by
  unfold su2AdjointWeight
  congr 2
  have h : 2 * (π - φ) = 2 * π - 2 * φ := by ring
  rw [h, Real.cos_two_pi_sub]

/-- **Exact `ℤ₂` Center-Symmetry Fermion Obstruction (`LT-116` Thm 2.1):**
For ANY center-even weight `w` (`∀ φ, w (π - φ) = w φ`) and EVERY half-integer spin `j = k + 1/2`
(`m = 2k + 1`), the Peter–Weyl coefficient `su2PeterWeylCoeff w (2 * k + 1)` vanishes IDENTICALLY! -/
theorem center_even_kills_half_integer_spin (w : ℝ → ℝ)
    (heven : ∀ φ, w (π - φ) = w φ) (k : ℕ) :
    su2PeterWeylCoeff w (2 * k + 1) = 0 := by
  unfold su2PeterWeylCoeff
  suffices hint : (∫ φ in (0 : ℝ)..π,
      w φ * (Real.sin ((((2 * k + 1 : ℕ) : ℝ) + 1) * φ) * Real.sin φ)) = 0 by
    rw [hint, mul_zero]
  have hsub := intervalIntegral.integral_comp_sub_left
    (fun φ => w φ * (Real.sin ((((2 * k + 1 : ℕ) : ℝ) + 1) * φ) * Real.sin φ)) π (a := (0 : ℝ)) (b := π)
  simp only [sub_self, sub_zero] at hsub
  have hneg : (∫ φ in (0 : ℝ)..π,
      w (π - φ) * (Real.sin ((((2 * k + 1 : ℕ) : ℝ) + 1) * (π - φ)) * Real.sin (π - φ))) =
      -(∫ φ in (0 : ℝ)..π,
        w φ * (Real.sin ((((2 * k + 1 : ℕ) : ℝ) + 1) * φ) * Real.sin φ)) := by
    rw [← intervalIntegral.integral_neg]
    refine intervalIntegral.integral_congr fun φ _ => ?_
    rw [heven φ, Real.sin_pi_sub]
    have hsin : Real.sin ((((2 * k + 1 : ℕ) : ℝ) + 1) * (π - φ)) =
        -Real.sin ((((2 * k + 1 : ℕ) : ℝ) + 1) * φ) := by
      have hang : ((((2 * k + 1 : ℕ) : ℝ) + 1) * (π - φ)) =
          ((k + 1 : ℕ) : ℝ) * (2 * π) - ((((2 * k + 1 : ℕ) : ℝ) + 1) * φ) := by
        push_cast; ring
      rw [hang]
      have hper : Real.sin (((k + 1 : ℕ) : ℝ) * (2 * π) - ((((2 * k + 1 : ℕ) : ℝ) + 1) * φ)) =
          Real.sin (-((((2 * k + 1 : ℕ) : ℝ) + 1) * φ)) := by
        have h1 : ((k + 1 : ℕ) : ℝ) * (2 * π) - ((((2 * k + 1 : ℕ) : ℝ) + 1) * φ) =
            -((((2 * k + 1 : ℕ) : ℝ) + 1) * φ) + ((k + 1 : ℕ) : ℝ) * (2 * π) := by ring
        rw [h1, Real.sin_add_nat_mul_two_pi]
      rw [hper, Real.sin_neg]
    rw [hsin]; ring
  linarith

/-- Odd double factorial `(2n - 1)!!` as a positive real number (`1, 1, 3, 15, 105, ...`):
`oddDoubleFact 0 = 1`, `oddDoubleFact (n + 1) = (2n + 1) * oddDoubleFact n`. -/
def oddDoubleFact : ℕ → ℝ
  | 0 => 1
  | n + 1 => (2 * (n : ℝ) + 1) * oddDoubleFact n

lemma oddDoubleFact_pos : ∀ n : ℕ, 0 < oddDoubleFact n
  | 0 => by simp [oddDoubleFact]
  | n + 1 => by
    unfold oddDoubleFact
    have h1 : (0 : ℝ) < 2 * (n : ℝ) + 1 := by positivity
    exact mul_pos h1 (oddDoubleFact_pos n)

/-- Poisson integral kernel `poissonBessel n x = (x^n / (π * oddDoubleFact n)) ∫_0^π e^{x cos θ} sin^{2n} θ dθ`. -/
def poissonBessel (n : ℕ) (x : ℝ) : ℝ :=
  (x ^ n / (π * oddDoubleFact n)) *
    ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (Real.sin θ) ^ (2 * n)

/-- **Exact Poisson Integral Representation of `Foundation.Bessel.In`:**
For EVERY `n : ℕ` and EVERY `x : ℝ`, `In n x = poissonBessel n x`!
Proved cleanly by induction from `n = 0, 1` and matching the three-term recurrence `In_recurrence`
via two elementary FTC integrations by parts on `e^{x cos θ} sin^{2n+1} θ cos θ` and
`e^{x cos θ} sin^{2n+3} θ`. -/
theorem In_eq_poissonBessel (n : ℕ) (x : ℝ) : In n x = poissonBessel n x := by
  let J : ℕ → ℝ := fun k => ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (Real.sin θ) ^ (2 * k)
  -- Base case `n = 0`:
  have h0 : In 0 x = poissonBessel 0 x := by
    unfold In poissonBessel oddDoubleFact
    simp
  -- Base case `n = 1`: from `(e^{x cos θ} sin θ)' = e^{x cos θ}(cos θ - x sin² θ)`!
  have h1 : In 1 x = poissonBessel 1 x := by
    have hderiv : ∀ θ ∈ Set.uIcc (0 : ℝ) π,
        HasDerivAt (fun y => Real.exp (x * Real.cos y) * Real.sin y)
          (Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin θ +
           Real.exp (x * Real.cos θ) * Real.cos θ) θ := by
      intro θ _
      exact (((Real.hasDerivAt_cos θ).const_mul x).exp).mul (Real.hasDerivAt_sin θ)
    have hInt1 : IntervalIntegrable (fun θ => Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin θ) volume 0 π :=
      (by fun_prop : Continuous fun θ => Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin θ).intervalIntegrable _ _
    have hInt2 : IntervalIntegrable (fun θ => Real.exp (x * Real.cos θ) * Real.cos θ) volume 0 π :=
      (by fun_prop : Continuous fun θ => Real.exp (x * Real.cos θ) * Real.cos θ).intervalIntegrable _ _
    have hftc : (∫ θ in (0 : ℝ)..π,
        (Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin θ +
         Real.exp (x * Real.cos θ) * Real.cos θ)) = 0 := by
      rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv (hInt1.add hInt2)]
      simp
    rw [intervalIntegral.integral_add hInt1 hInt2] at hftc
    have hmul : (∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin θ) =
        (-x) * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (Real.sin θ) ^ 2 := by
      rw [← intervalIntegral.integral_const_mul]
      refine intervalIntegral.integral_congr fun θ _ => by ring
    rw [hmul] at hftc
    unfold In poissonBessel oddDoubleFact
    simp only [oddDoubleFact, Nat.cast_one, one_mul, pow_one, mul_one]
    have heq : (∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * Real.cos θ) =
        x * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (Real.sin θ) ^ 2 := by linarith
    rw [heq]; ring
  -- Three-term recurrence for `poissonBessel`:
  have hrec : ∀ k : ℕ, ((k : ℝ) + 1) * poissonBessel (k + 1) x =
      (x / 2) * (poissonBessel k x - poissonBessel (k + 2) x) := by
    intro k
    -- IBP 1: `f(θ) = e^{x cos θ} sin^{2k+3} θ` gives `(2k+3) ∫ e^{x cos} sin^{2k+2} cos = x J (k + 2)`
    have hibp1 : (2 * (k : ℝ) + 3) * (∫ θ in (0 : ℝ)..π,
        Real.exp (x * Real.cos θ) * (Real.sin θ) ^ (2 * k + 2) * Real.cos θ) = x * J (k + 2) := by
      have hd : ∀ θ ∈ Set.uIcc (0 : ℝ) π,
          HasDerivAt (fun y => Real.exp (x * Real.cos y) * (Real.sin y) ^ (2 * k + 3))
            (Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * (Real.sin θ) ^ (2 * k + 3) +
             Real.exp (x * Real.cos θ) * (((2 * k + 3 : ℕ) : ℝ) * (Real.sin θ) ^ (2 * k + 2) * Real.cos θ)) θ := by
        intro θ _
        have h1' : HasDerivAt (fun y => Real.exp (x * Real.cos y))
            (Real.exp (x * Real.cos θ) * (x * -Real.sin θ)) θ :=
          ((Real.hasDerivAt_cos θ).const_mul x).exp
        have h2' : HasDerivAt (fun y => (Real.sin y) ^ (2 * k + 3))
            (((2 * k + 3 : ℕ) : ℝ) * (Real.sin θ) ^ (2 * k + 2) * Real.cos θ) θ := by
          simpa [Nat.add_sub_cancel] using (Real.hasDerivAt_sin θ).fun_pow (2 * k + 3)
        exact h1'.fun_mul h2'
      have hI1 : IntervalIntegrable (fun θ => Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * (Real.sin θ) ^ (2 * k + 3)) volume 0 π :=
        (by fun_prop : Continuous fun θ => Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * (Real.sin θ) ^ (2 * k + 3)).intervalIntegrable _ _
      have hI2 : IntervalIntegrable (fun θ => Real.exp (x * Real.cos θ) * (((2 * k + 3 : ℕ) : ℝ) * (Real.sin θ) ^ (2 * k + 2) * Real.cos θ)) volume 0 π :=
        (by fun_prop : Continuous fun θ => Real.exp (x * Real.cos θ) * (((2 * k + 3 : ℕ) : ℝ) * (Real.sin θ) ^ (2 * k + 2) * Real.cos θ)).intervalIntegrable _ _
      have hftc : (∫ θ in (0 : ℝ)..π,
          (Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * (Real.sin θ) ^ (2 * k + 3) +
           Real.exp (x * Real.cos θ) * (((2 * k + 3 : ℕ) : ℝ) * (Real.sin θ) ^ (2 * k + 2) * Real.cos θ))) = 0 := by
        rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd (hI1.add hI2)]
        simp [zero_pow (Nat.succ_ne_zero _)]
      rw [intervalIntegral.integral_add hI1 hI2] at hftc
      have hm1 : (∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * (Real.sin θ) ^ (2 * k + 3)) =
          (-x) * J (k + 2) := by
        dsimp only [J]; rw [← intervalIntegral.integral_const_mul]
        refine intervalIntegral.integral_congr fun θ _ => ?_
        rw [show 2 * (k + 2) = (2 * k + 3) + 1 by omega, pow_succ]; ring
      have hm2 : (∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (((2 * k + 3 : ℕ) : ℝ) * (Real.sin θ) ^ (2 * k + 2) * Real.cos θ)) =
          (2 * (k : ℝ) + 3) * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (Real.sin θ) ^ (2 * k + 2) * Real.cos θ := by
        rw [← intervalIntegral.integral_const_mul]
        refine intervalIntegral.integral_congr fun θ _ => by push_cast; ring
      rw [hm1, hm2] at hftc; linarith
    -- IBP 2: `g(θ) = e^{x cos θ} sin^{2k+1} θ cos θ` gives `(2k+1) J k - (2k+2) J (k+1) = x ∫ e^{x cos} sin^{2k+2} cos`
    have hibp2 : (2 * (k : ℝ) + 1) * J k - (2 * (k : ℝ) + 2) * J (k + 1) =
        x * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (Real.sin θ) ^ (2 * k + 2) * Real.cos θ := by
      have hd : ∀ θ ∈ Set.uIcc (0 : ℝ) π,
          HasDerivAt (fun y => Real.exp (x * Real.cos y) * ((Real.sin y) ^ (2 * k + 1) * Real.cos y))
            (Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * ((Real.sin θ) ^ (2 * k + 1) * Real.cos θ) +
             Real.exp (x * Real.cos θ) *
               ((((2 * k + 1 : ℕ) : ℝ) * (Real.sin θ) ^ (2 * k) * Real.cos θ) * Real.cos θ +
                (Real.sin θ) ^ (2 * k + 1) * (-Real.sin θ))) θ := by
        intro θ _
        have h1' : HasDerivAt (fun y => Real.exp (x * Real.cos y))
            (Real.exp (x * Real.cos θ) * (x * -Real.sin θ)) θ :=
          ((Real.hasDerivAt_cos θ).const_mul x).exp
        have h2a : HasDerivAt (fun y => (Real.sin y) ^ (2 * k + 1))
            (((2 * k + 1 : ℕ) : ℝ) * (Real.sin θ) ^ (2 * k) * Real.cos θ) θ := by
          simpa [Nat.add_sub_cancel] using (Real.hasDerivAt_sin θ).fun_pow (2 * k + 1)
        have h2' : HasDerivAt (fun y => (Real.sin y) ^ (2 * k + 1) * Real.cos y)
            ((((2 * k + 1 : ℕ) : ℝ) * (Real.sin θ) ^ (2 * k) * Real.cos θ) * Real.cos θ +
             (Real.sin θ) ^ (2 * k + 1) * (-Real.sin θ)) θ :=
          h2a.fun_mul (Real.hasDerivAt_cos θ)
        exact h1'.fun_mul h2'
      have hIA : IntervalIntegrable (fun θ => Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * ((Real.sin θ) ^ (2 * k + 1) * Real.cos θ)) volume 0 π :=
        (by fun_prop : Continuous fun θ => Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * ((Real.sin θ) ^ (2 * k + 1) * Real.cos θ)).intervalIntegrable _ _
      have hIB : IntervalIntegrable (fun θ => Real.exp (x * Real.cos θ) *
          ((((2 * k + 1 : ℕ) : ℝ) * (Real.sin θ) ^ (2 * k) * Real.cos θ) * Real.cos θ +
           (Real.sin θ) ^ (2 * k + 1) * (-Real.sin θ))) volume 0 π :=
        (by fun_prop : Continuous fun θ => Real.exp (x * Real.cos θ) *
          ((((2 * k + 1 : ℕ) : ℝ) * (Real.sin θ) ^ (2 * k) * Real.cos θ) * Real.cos θ +
           (Real.sin θ) ^ (2 * k + 1) * (-Real.sin θ))).intervalIntegrable _ _
      have hftc : (∫ θ in (0 : ℝ)..π,
          (Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * ((Real.sin θ) ^ (2 * k + 1) * Real.cos θ) +
           Real.exp (x * Real.cos θ) *
             ((((2 * k + 1 : ℕ) : ℝ) * (Real.sin θ) ^ (2 * k) * Real.cos θ) * Real.cos θ +
              (Real.sin θ) ^ (2 * k + 1) * (-Real.sin θ)))) = 0 := by
        rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd (hIA.add hIB)]
        simp [zero_pow (Nat.succ_ne_zero _)]
      rw [intervalIntegral.integral_add hIA hIB] at hftc
      have hmA : (∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * ((Real.sin θ) ^ (2 * k + 1) * Real.cos θ)) =
          (-x) * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (Real.sin θ) ^ (2 * k + 2) * Real.cos θ := by
        rw [← intervalIntegral.integral_const_mul]
        refine intervalIntegral.integral_congr fun θ _ => ?_
        rw [show 2 * k + 2 = (2 * k + 1) + 1 by omega, pow_succ]; ring
      have hIntJ0 : IntervalIntegrable (fun θ => Real.exp (x * Real.cos θ) * (Real.sin θ) ^ (2 * k)) volume 0 π :=
        (by fun_prop : Continuous fun θ => Real.exp (x * Real.cos θ) * (Real.sin θ) ^ (2 * k)).intervalIntegrable _ _
      have hIntJ1 : IntervalIntegrable (fun θ => Real.exp (x * Real.cos θ) * (Real.sin θ) ^ (2 * (k + 1))) volume 0 π :=
        (by fun_prop : Continuous fun θ => Real.exp (x * Real.cos θ) * (Real.sin θ) ^ (2 * (k + 1))).intervalIntegrable _ _
      have hmB : (∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) *
            ((((2 * k + 1 : ℕ) : ℝ) * (Real.sin θ) ^ (2 * k) * Real.cos θ) * Real.cos θ +
             (Real.sin θ) ^ (2 * k + 1) * (-Real.sin θ))) =
          (2 * (k : ℝ) + 1) * J k - (2 * (k : ℝ) + 2) * J (k + 1) := by
        dsimp only [J]
        rw [← intervalIntegral.integral_const_mul, ← intervalIntegral.integral_const_mul,
          ← intervalIntegral.integral_sub (hIntJ0.const_mul _) (hIntJ1.const_mul _)]
        refine intervalIntegral.integral_congr fun θ _ => ?_
        have hcs : Real.cos θ * Real.cos θ = 1 - Real.sin θ * Real.sin θ := by
          nlinarith [Real.sin_sq_add_cos_sq θ]
        have hp2 : (Real.sin θ) ^ (2 * (k + 1)) = (Real.sin θ) ^ (2 * k) * (Real.sin θ * Real.sin θ) := by
          rw [show 2 * (k + 1) = 2 * k + 2 by omega, pow_add, sq]
        have hp1 : (Real.sin θ) ^ (2 * k + 1) * Real.sin θ = (Real.sin θ) ^ (2 * k) * (Real.sin θ * Real.sin θ) := by
          rw [pow_succ]; ring
        push_cast
        linear_combination (2 * (k : ℝ) + 1) * Real.exp (x * Real.cos θ) * (Real.sin θ) ^ (2 * k) * hcs +
          (-Real.exp (x * Real.cos θ)) * hp1 + (2 * (k : ℝ) + 2) * Real.exp (x * Real.cos θ) * hp2
      rw [hmA, hmB] at hftc; linarith
    -- Combine IBP 1 & IBP 2: `(2k+3)((2k+1) J k - (2k+2) J (k+1)) = x^2 J (k+2)`
    have hcomb : (2 * (k : ℝ) + 3) * ((2 * (k : ℝ) + 1) * J k - (2 * (k : ℝ) + 2) * J (k + 1)) =
        x ^ 2 * J (k + 2) := by
      calc (2 * (k : ℝ) + 3) * ((2 * (k : ℝ) + 1) * J k - (2 * (k : ℝ) + 2) * J (k + 1))
          = (2 * (k : ℝ) + 3) * (x * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (Real.sin θ) ^ (2 * k + 2) * Real.cos θ) := by
            rw [hibp2]
        _ = x * ((2 * (k : ℝ) + 3) * ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (Real.sin θ) ^ (2 * k + 2) * Real.cos θ) := by
            ring
        _ = x * (x * J (k + 2)) := by rw [hibp1]
        _ = x ^ 2 * J (k + 2) := by ring
    unfold poissonBessel
    change ((k : ℝ) + 1) * (x ^ (k + 1) / (π * oddDoubleFact (k + 1)) * J (k + 1)) =
      x / 2 * (x ^ k / (π * oddDoubleFact k) * J k - x ^ (k + 2) / (π * oddDoubleFact (k + 2)) * J (k + 2))
    have hdf1 : oddDoubleFact (k + 1) = (2 * (k : ℝ) + 1) * oddDoubleFact k := rfl
    have hdf2 : oddDoubleFact (k + 2) = (2 * (k : ℝ) + 3) * ((2 * (k : ℝ) + 1) * oddDoubleFact k) := by
      simp only [oddDoubleFact, Nat.cast_add, Nat.cast_one]; ring
    have hpi : π ≠ 0 := ne_of_gt Real.pi_pos
    have hdk : oddDoubleFact k ≠ 0 := ne_of_gt (oddDoubleFact_pos k)
    have h2k1 : 2 * (k : ℝ) + 1 ≠ 0 := by positivity
    have h2k3 : 2 * (k : ℝ) + 3 ≠ 0 := by positivity
    rw [hdf1, hdf2]
    field_simp [hpi, hdk, h2k1, h2k3]
    rw [pow_succ, pow_succ]
    linear_combination -x ^ k * x * hcomb
  -- Strong 2-step induction using `In_recurrence` and `hrec`!
  by_cases hx0 : x = 0
  · subst hx0
    cases n with
    | zero => exact h0
    | succ m =>
      have hin : In (m + 1) 0 = 0 := by
        unfold In
        have hzero : (∫ θ in (0 : ℝ)..π, Real.exp (0 * Real.cos θ) * Real.cos (((m + 1 : ℕ) : ℝ) * θ)) = 0 := by
          have hd : ∀ θ ∈ Set.uIcc (0 : ℝ) π,
              HasDerivAt (fun y => Real.sin (((m + 1 : ℕ) : ℝ) * y) / ((m + 1 : ℕ) : ℝ))
                (Real.exp (0 * Real.cos θ) * Real.cos (((m + 1 : ℕ) : ℝ) * θ)) θ := by
            intro θ _
            have hne : ((m + 1 : ℕ) : ℝ) ≠ 0 := by positivity
            have h := (((hasDerivAt_id θ).const_mul ((m + 1 : ℕ) : ℝ)).sin).div_const ((m + 1 : ℕ) : ℝ)
            refine h.congr_deriv ?_
            simp only [zero_mul, Real.exp_zero, one_mul, mul_one, id_eq]
            field_simp [hne]
          have hI : IntervalIntegrable (fun θ => Real.exp (0 * Real.cos θ) * Real.cos (((m + 1 : ℕ) : ℝ) * θ)) volume 0 π :=
            (by fun_prop : Continuous fun θ => Real.exp (0 * Real.cos θ) * Real.cos (((m + 1 : ℕ) : ℝ) * θ)).intervalIntegrable _ _
          rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd hI]
          simp only [mul_zero, Real.sin_zero, zero_div, sub_zero, div_eq_zero_iff]
          left
          exact_mod_cast Real.sin_nat_mul_pi (m + 1)
        rw [hzero, mul_zero]
      rw [hin]
      unfold poissonBessel
      simp [zero_pow (Nat.succ_ne_zero m)]
  · suffices hpair : ∀ k : ℕ, In k x = poissonBessel k x ∧ In (k + 1) x = poissonBessel (k + 1) x from
      (hpair n).1
    intro k
    induction k with
    | zero => exact ⟨h0, h1⟩
    | succ m ih =>
      refine ⟨ih.2, ?_⟩
      have hA := In_recurrence m x
      have hB := hrec m
      rw [ih.1, ih.2] at hA
      have hdiff : (x / 2) * (poissonBessel (m + 2) x - In (m + 2) x) = 0 := by linarith
      have hx2 : x / 2 ≠ 0 := div_ne_zero hx0 (by norm_num)
      rcases mul_eq_zero.mp hdiff with hbad | heq
      · exact absurd hbad hx2
      · linarith

/-- **Universal Strict Positivity of `Foundation.Bessel.In` for ALL `n : ℕ` and ALL `x > 0`:**
Direct consequence of the exact Poisson integral formula `In_eq_poissonBessel`! -/
theorem In_pos_of_pos (n : ℕ) {x : ℝ} (hx : 0 < x) : 0 < In n x := by
  rw [In_eq_poissonBessel]
  unfold poissonBessel
  have hpre : 0 < x ^ n / (π * oddDoubleFact n) := by
    exact div_pos (pow_pos hx n) (mul_pos Real.pi_pos (oddDoubleFact_pos n))
  have hint : 0 < ∫ θ in (0 : ℝ)..π, Real.exp (x * Real.cos θ) * (Real.sin θ) ^ (2 * n) := by
    refine intervalIntegral.integral_pos Real.pi_pos
      (by fun_prop : ContinuousOn (fun θ => Real.exp (x * Real.cos θ) * (Real.sin θ) ^ (2 * n)) (Set.Icc 0 π))
      (fun θ hθ => mul_nonneg (Real.exp_pos _).le (pow_nonneg (Real.sin_nonneg_of_mem_Icc ⟨hθ.1.le, hθ.2⟩) _))
      ⟨π / 2, ⟨by linarith [Real.pi_pos], by linarith [Real.pi_pos]⟩, ?_⟩
    simp [Real.sin_pi_div_two]
  exact mul_pos hpre hint

/-- **Exact Fundamental `SU(2)` Bessel-Difference Formula & Strict Positivity (`LT-116` Thm 4.1):**
For EVERY spin `j = m / 2` (`m : ℕ`, both integer AND half-integer!),
`su2PeterWeylCoeff (su2FundWeight K) m = In m (2 * K) - In (m + 2) (2 * K)`,
equals `((m + 1) / K) * In (m + 1) (2 * K)` for `K ≠ 0`, and is **strictly positive** for every `K > 0`! -/
theorem su2_fund_bessel_diff_and_pos (m : ℕ) (K : ℝ) :
    su2PeterWeylCoeff (su2FundWeight K) m = In m (2 * K) - In (m + 2) (2 * K) ∧
    (K ≠ 0 → su2PeterWeylCoeff (su2FundWeight K) m = (((m : ℝ) + 1) / K) * In (m + 1) (2 * K)) ∧
    (0 < K → 0 < su2PeterWeylCoeff (su2FundWeight K) m) := by
  have hdiff : su2PeterWeylCoeff (su2FundWeight K) m = In m (2 * K) - In (m + 2) (2 * K) := by
    unfold su2PeterWeylCoeff su2FundWeight In
    have hI0 : IntervalIntegrable (fun θ => Real.exp (2 * K * Real.cos θ) * Real.cos ((m : ℝ) * θ)) volume 0 π :=
      (by fun_prop : Continuous fun θ => Real.exp (2 * K * Real.cos θ) * Real.cos ((m : ℝ) * θ)).intervalIntegrable _ _
    have hI2 : IntervalIntegrable (fun θ => Real.exp (2 * K * Real.cos θ) * Real.cos (((m + 2 : ℕ) : ℝ) * θ)) volume 0 π :=
      (by fun_prop : Continuous fun θ => Real.exp (2 * K * Real.cos θ) * Real.cos (((m + 2 : ℕ) : ℝ) * θ)).intervalIntegrable _ _
    rw [← mul_sub, ← intervalIntegral.integral_sub hI0 hI2]
    have h2 : (2 / π : ℝ) * ∫ φ in (0 : ℝ)..π, Real.exp (2 * K * Real.cos φ) * (Real.sin (((m : ℝ) + 1) * φ) * Real.sin φ) =
        (1 / π) * ∫ φ in (0 : ℝ)..π, 2 * (Real.exp (2 * K * Real.cos φ) * (Real.sin (((m : ℝ) + 1) * φ) * Real.sin φ)) := by
      rw [intervalIntegral.integral_const_mul]; ring
    rw [h2]; congr 1
    refine intervalIntegral.integral_congr fun φ _ => ?_
    have hps := Real.two_mul_sin_mul_sin (((m : ℝ) + 1) * φ) φ
    have h1 : ((m : ℝ) + 1) * φ - φ = (m : ℝ) * φ := by ring
    have h2' : ((m : ℝ) + 1) * φ + φ = (((m + 2 : ℕ) : ℝ) * φ) := by push_cast; ring
    rw [h1, h2'] at hps
    linear_combination Real.exp (2 * K * Real.cos φ) * hps
  have hrec : K ≠ 0 → su2PeterWeylCoeff (su2FundWeight K) m = (((m : ℝ) + 1) / K) * In (m + 1) (2 * K) := by
    intro hK
    rw [hdiff]
    have h := In_recurrence m (2 * K)
    field_simp [hK]
    linarith
  have hpos : 0 < K → 0 < su2PeterWeylCoeff (su2FundWeight K) m := by
    intro hK
    rw [hrec (ne_of_gt hK)]
    exact mul_pos (div_pos (by positivity) hK) (In_pos_of_pos (m + 1) (by linarith))
  exact ⟨hdiff, hrec, hpos⟩

/-- The octahedral coset generator `s₀ = (1 + i) / √2 ∈ unitary ℍ` (`s₀² = i ∈ 2T`, normalizing `2T`). -/
def octGenQuat : ℍ := ⟨(Real.sqrt 2)⁻¹, (Real.sqrt 2)⁻¹, 0, 0⟩

private lemma inv_sqrt2_mul_self : (Real.sqrt 2)⁻¹ * (Real.sqrt 2)⁻¹ = 1 / 2 := by
  rw [← mul_inv, Real.mul_self_sqrt (by norm_num)]; norm_num

private lemma octGenQuat_normSq : Quaternion.normSq octGenQuat = 1 := by
  simp [octGenQuat, Quaternion.normSq_def']; norm_num

def octGen : unitary ℍ :=
  ⟨octGenQuat, by
    rw [Unitary.mem_iff]
    constructor
    · rw [Quaternion.star_mul_self, octGenQuat_normSq]; exact Quaternion.coe_one
    · rw [Quaternion.self_mul_star, octGenQuat_normSq]; exact Quaternion.coe_one⟩

private lemma octGen_sq_mem_2T : octGen * octGen ∈ Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral := by
  refine ⟨0, 2, 0, 0, ?_, by norm_num⟩
  change octGenQuat * octGenQuat = Foundation.Rung0.BinaryTetrahedralObstruction.hurwitzQuat 0 2 0 0
  ext <;> simp [octGenQuat, Foundation.Rung0.BinaryTetrahedralObstruction.hurwitzQuat,
    Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul, inv_sqrt2_mul_self]
  norm_num

private lemma octGen_not_mem_2T : octGen ∉ Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral := by
  rintro ⟨a, b, c, d, heq, _⟩
  have hre : (Real.sqrt 2)⁻¹ = (a : ℝ) / 2 := congrArg QuaternionAlgebra.re heq
  have ha2R : ((a : ℝ) ^ 2) = 2 := by
    have h1 := congrArg (fun t : ℝ => t * t) hre
    rw [inv_sqrt2_mul_self] at h1; linarith
  have ha2 : a ^ 2 = 2 := by exact_mod_cast ha2R
  have hmod : (a ^ 2) % 4 = 2 := by rw [ha2]; norm_num
  have h01 : a % 2 = 0 ∨ a % 2 = 1 := Int.emod_two_eq_zero_or_one a
  rcases h01 with h0 | h1
  · have h2 : a = 2 * (a / 2) := by omega
    rw [h2] at hmod; ring_nf at hmod; omega
  · have h2 : a = 2 * (a / 2) + 1 := by omega
    rw [h2] at hmod; ring_nf at hmod; omega

private lemma octGen_inv_conj_mem_2T {t : unitary ℍ}
    (ht : t ∈ Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral) :
    octGen⁻¹ * t * octGen ∈ Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral := by
  rcases ht with ⟨a, b, c, d, ht_eq, hsum⟩
  refine ⟨a, b, d, -c, ?_, by linarith⟩
  have hinv_coe : (octGen⁻¹ : unitary ℍ).1 = star octGenQuat := rfl
  change (octGen⁻¹ : unitary ℍ).1 * t.1 * octGenQuat =
    Foundation.Rung0.BinaryTetrahedralObstruction.hurwitzQuat a b d (-c)
  rw [hinv_coe, ht_eq]
  have hs_sq : (Real.sqrt 2)⁻¹ ^ 2 = 1 / 2 := by rw [sq]; exact inv_sqrt2_mul_self
  ext <;>
    (simp [octGenQuat, Foundation.Rung0.BinaryTetrahedralObstruction.hurwitzQuat,
       Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul];
     ring_nf; rw [hs_sq]; ring)

/-- **THE BINARY OCTAHEDRAL DOUBLE GROUP `2O : Subgroup (unitary ℍ)` (Order 48)** constructed
directly as the index-2 extension `2T ⊔ s₀ · 2T` of `BinaryTetrahedralObstruction.BinaryTetrahedral`! -/
def BinaryOctahedral : Subgroup (unitary ℍ) where
  carrier := {u | u ∈ Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral ∨
                  ∃ t ∈ Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral, u = octGen * t}
  one_mem' := Or.inl Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.one_mem
  mul_mem' := by
    intro u v hu hv
    rcases hu with hu | ⟨t₁, ht₁, rfl⟩ <;> rcases hv with hv | ⟨t₂, ht₂, rfl⟩
    · exact Or.inl (Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.mul_mem hu hv)
    · right
      refine ⟨(octGen⁻¹ * u * octGen) * t₂,
        Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.mul_mem (octGen_inv_conj_mem_2T hu) ht₂, ?_⟩
      group
    · right
      exact ⟨t₁ * v, Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.mul_mem ht₁ hv, by group⟩
    · left
      have hconj := octGen_inv_conj_mem_2T ht₁
      have hmem := Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.mul_mem
        (Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.mul_mem octGen_sq_mem_2T hconj) ht₂
      have heq : octGen * t₁ * (octGen * t₂) = octGen * octGen * (octGen⁻¹ * t₁ * octGen) * t₂ := by group
      rwa [heq]
  inv_mem' := by
    intro u hu
    rcases hu with hu | ⟨t, ht, rfl⟩
    · exact Or.inl (Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.inv_mem hu)
    · right
      have hsq_inv : (octGen * octGen)⁻¹ ∈ Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral :=
        Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.inv_mem octGen_sq_mem_2T
      have hconj := octGen_inv_conj_mem_2T
        (Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.inv_mem ht)
      refine ⟨(octGen⁻¹ * t⁻¹ * octGen) * (octGen * octGen)⁻¹,
        Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.mul_mem hconj hsq_inv, ?_⟩
      group

/-- Explicit decidable table of the 24 Hurwitz unit tuples `(a, b, c, d) ∈ ℤ⁴` (`a²+b²+c²+d² = 4`). -/
def hurwitz24Table (j : Fin 24) : ℤ × ℤ × ℤ × ℤ :=
  match j.1 with
  | 0  => (2, 0, 0, 0)    | 1  => (-2, 0, 0, 0)   | 2  => (0, 2, 0, 0)    | 3  => (0, -2, 0, 0)
  | 4  => (0, 0, 2, 0)    | 5  => (0, 0, -2, 0)   | 6  => (0, 0, 0, 2)    | 7  => (0, 0, 0, -2)
  | 8  => (1, 1, 1, 1)    | 9  => (1, 1, 1, -1)   | 10 => (1, 1, -1, 1)   | 11 => (1, 1, -1, -1)
  | 12 => (1, -1, 1, 1)   | 13 => (1, -1, 1, -1)  | 14 => (1, -1, -1, 1)  | 15 => (1, -1, -1, -1)
  | 16 => (-1, 1, 1, 1)   | 17 => (-1, 1, 1, -1)  | 18 => (-1, 1, -1, 1)  | 19 => (-1, 1, -1, -1)
  | 20 => (-1, -1, 1, 1)  | 21 => (-1, -1, 1, -1) | 22 => (-1, -1, -1, 1) | _  => (-1, -1, -1, -1)

/-- Explicit 48-element enumeration of `BinaryOctahedral` (`2O = 2T ⊔ s₀ · 2T`, order 48):
- `0..23`: the 24 Hurwitz units `2T`,
- `24..47`: the 24 octahedral coset elements `s₀ · t` (`(±e_a ± e_b) / √2`). -/
def binaryOctahedralElem (k : Fin 48) : ℍ :=
  if h : k.1 < 24 then
    let t := hurwitz24Table ⟨k.1, h⟩
    Foundation.Rung0.BinaryTetrahedralObstruction.hurwitzQuat t.1 t.2.1 t.2.2.1 t.2.2.2
  else
    let t := hurwitz24Table ⟨k.1 - 24, by omega⟩
    octGenQuat * Foundation.Rung0.BinaryTetrahedralObstruction.hurwitzQuat t.1 t.2.1 t.2.2.1 t.2.2.2

theorem binaryOctahedral_subgroup_properties :
    Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral < BinaryOctahedral ∧
    Nat.card BinaryOctahedral = 48 ∧
    (∀ k : Fin 48, ∃ u ∈ BinaryOctahedral, u.1 = binaryOctahedralElem k) ∧
    (∀ k : Fin 48, Quaternion.normSq (binaryOctahedralElem k) = 1) ∧
    Function.Injective binaryOctahedralElem ∧
    (binaryOctahedralElem ⟨24, by omega⟩ * binaryOctahedralElem ⟨4, by omega⟩ ≠
     binaryOctahedralElem ⟨4, by omega⟩ * binaryOctahedralElem ⟨24, by omega⟩) ∧
    (1 ^ 2 + 1 ^ 2 + 2 ^ 2 + 3 ^ 2 + 3 ^ 2 + 2 ^ 2 + 2 ^ 2 + 4 ^ 2 = 48) := by
  have h24_sum : ∀ j : Fin 24,
      let t := hurwitz24Table j
      t.1 ^ 2 + t.2.1 ^ 2 + t.2.2.1 ^ 2 + t.2.2.2 ^ 2 = 4 := by decide
  have h24_inj : Function.Injective hurwitz24Table := by decide
  have hhurw_inj : ∀ t₁ t₂ : ℤ × ℤ × ℤ × ℤ,
      Foundation.Rung0.BinaryTetrahedralObstruction.hurwitzQuat t₁.1 t₁.2.1 t₁.2.2.1 t₁.2.2.2 =
      Foundation.Rung0.BinaryTetrahedralObstruction.hurwitzQuat t₂.1 t₂.2.1 t₂.2.2.1 t₂.2.2.2 →
      t₁ = t₂ := by
    rintro ⟨a₁, b₁, c₁, d₁⟩ ⟨a₂, b₂, c₂, d₂⟩ h
    have hr := congrArg QuaternionAlgebra.re h
    have hi := congrArg QuaternionAlgebra.imI h
    have hj := congrArg QuaternionAlgebra.imJ h
    have hk := congrArg QuaternionAlgebra.imK h
    simp only [Foundation.Rung0.BinaryTetrahedralObstruction.hurwitzQuat] at hr hi hj hk
    have ha : a₁ = a₂ := by exact_mod_cast (by linarith : (a₁ : ℝ) = a₂)
    have hb : b₁ = b₂ := by exact_mod_cast (by linarith : (b₁ : ℝ) = b₂)
    have hc : c₁ = c₂ := by exact_mod_cast (by linarith : (c₁ : ℝ) = c₂)
    have hd : d₁ = d₂ := by exact_mod_cast (by linarith : (d₁ : ℝ) = d₂)
    subst ha; subst hb; subst hc; subst hd; rfl
  have hunit_of : ∀ q : ℍ, Quaternion.normSq q = 1 → q ∈ unitary ℍ := fun q hq => by
    rw [Unitary.mem_iff]
    exact ⟨by rw [Quaternion.star_mul_self, hq]; exact Quaternion.coe_one,
           by rw [Quaternion.self_mul_star, hq]; exact Quaternion.coe_one⟩
  have h24_norm : ∀ j : Fin 24,
      let t := hurwitz24Table j
      Quaternion.normSq (Foundation.Rung0.BinaryTetrahedralObstruction.hurwitzQuat t.1 t.2.1 t.2.2.1 t.2.2.2) = 1 := by
    intro j
    have hs := h24_sum j
    dsimp only at hs ⊢
    rw [Quaternion.normSq_def']
    have hR : ((hurwitz24Table j).1 : ℝ) ^ 2 + ((hurwitz24Table j).2.1 : ℝ) ^ 2 +
        ((hurwitz24Table j).2.2.1 : ℝ) ^ 2 + ((hurwitz24Table j).2.2.2 : ℝ) ^ 2 = 4 := by
      exact_mod_cast hs
    simp only [Foundation.Rung0.BinaryTetrahedralObstruction.hurwitzQuat]; nlinarith
  have hle : Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral ≤ BinaryOctahedral :=
    fun _ hu => Or.inl hu
  have hlt : Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral < BinaryOctahedral := by
    refine lt_of_le_of_ne hle fun heq => octGen_not_mem_2T ?_
    rw [heq]
    exact Or.inr ⟨1, Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.one_mem, by simp⟩
  have hcard : Nat.card BinaryOctahedral = 48 := by
    let f : Bool × Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral → BinaryOctahedral :=
      fun p => if p.1 then ⟨octGen * p.2.1, Or.inr ⟨p.2.1, p.2.2, rfl⟩⟩ else ⟨p.2.1, Or.inl p.2.2⟩
    have hf_inj : Function.Injective f := by
      rintro ⟨b₁, t₁⟩ ⟨b₂, t₂⟩ h
      cases b₁ <;> cases b₂
      · simp only [f, Bool.false_eq_true, ↓reduceIte, Subtype.mk.injEq] at h
        exact Prod.ext rfl (Subtype.ext h)
      · exfalso
        simp only [f, Bool.false_eq_true, ↓reduceIte, Subtype.mk.injEq] at h
        have hmem : octGen ∈ Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral := by
          have heq : octGen = t₁.1 * t₂.1⁻¹ := by rw [h]; group
          rw [heq]
          exact Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.mul_mem t₁.2
            (Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.inv_mem t₂.2)
        exact octGen_not_mem_2T hmem
      · exfalso
        simp only [f, Bool.false_eq_true, ↓reduceIte, Subtype.mk.injEq] at h
        have hmem : octGen ∈ Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral := by
          have heq : octGen = t₂.1 * t₁.1⁻¹ := by rw [← h]; group
          rw [heq]
          exact Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.mul_mem t₂.2
            (Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.inv_mem t₁.2)
        exact octGen_not_mem_2T hmem
      · simp only [f, ↓reduceIte, Subtype.mk.injEq, mul_right_inj] at h
        exact Prod.ext rfl (Subtype.ext h)
    have hf_surj : Function.Surjective f := by
      rintro ⟨u, hu⟩
      rcases hu with hu | ⟨t, ht, rfl⟩
      · exact ⟨(false, ⟨u, hu⟩), by simp [f]⟩
      · exact ⟨(true, ⟨t, ht⟩), by simp [f]⟩
    have hbij := Nat.card_congr (Equiv.ofBijective f ⟨hf_inj, hf_surj⟩)
    rw [← hbij, Nat.card_prod, Nat.card_eq_fintype_card, Nat.card_eq_fintype_card,
      Fintype.card_bool, Foundation.Rung0.BinaryTetrahedralObstruction.binaryTetrahedral_card]
  have hmem_all : ∀ k : Fin 48, ∃ u ∈ BinaryOctahedral, u.1 = binaryOctahedralElem k := by
    intro k
    unfold binaryOctahedralElem
    split_ifs with hk
    · let j : Fin 24 := ⟨k.1, hk⟩
      refine ⟨⟨_, hunit_of _ (h24_norm j)⟩, Or.inl ⟨_, _, _, _, rfl, h24_sum j⟩, rfl⟩
    · let j : Fin 24 := ⟨k.1 - 24, by omega⟩
      let t : unitary ℍ := ⟨_, hunit_of _ (h24_norm j)⟩
      refine ⟨octGen * t, Or.inr ⟨t, ⟨_, _, _, _, rfl, h24_sum j⟩, rfl⟩, rfl⟩
  have hunit_all : ∀ k : Fin 48, Quaternion.normSq (binaryOctahedralElem k) = 1 := by
    intro k
    unfold binaryOctahedralElem
    split_ifs with hk
    · exact h24_norm ⟨k.1, hk⟩
    · rw [map_mul, octGenQuat_normSq, h24_norm ⟨k.1 - 24, by omega⟩, mul_one]
  have hinj : Function.Injective binaryOctahedralElem := by
    intro a b hab
    unfold binaryOctahedralElem at hab
    split_ifs at hab with ha hb hb
    · have ht := hhurw_inj _ _ hab
      have hj := h24_inj ht
      have hval : a.1 = b.1 := congrArg (fun x : Fin 24 => x.1) hj
      exact Fin.ext hval
    · exfalso
      let ja : Fin 24 := ⟨a.1, ha⟩
      let jb : Fin 24 := ⟨b.1 - 24, by omega⟩
      let ua : unitary ℍ := ⟨_, hunit_of _ (h24_norm ja)⟩
      let ub : unitary ℍ := ⟨_, hunit_of _ (h24_norm jb)⟩
      have hua : ua ∈ Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral :=
        ⟨_, _, _, _, rfl, h24_sum ja⟩
      have hub : ub ∈ Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral :=
        ⟨_, _, _, _, rfl, h24_sum jb⟩
      have heq_u : ua = octGen * ub := Subtype.ext hab
      have hoct : octGen = ua * ub⁻¹ := by rw [heq_u]; group
      exact octGen_not_mem_2T (hoct ▸ Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.mul_mem hua
        (Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.inv_mem hub))
    · exfalso
      let ja : Fin 24 := ⟨a.1 - 24, by omega⟩
      let jb : Fin 24 := ⟨b.1, hb⟩
      let ua : unitary ℍ := ⟨_, hunit_of _ (h24_norm ja)⟩
      let ub : unitary ℍ := ⟨_, hunit_of _ (h24_norm jb)⟩
      have hua : ua ∈ Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral :=
        ⟨_, _, _, _, rfl, h24_sum ja⟩
      have hub : ub ∈ Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral :=
        ⟨_, _, _, _, rfl, h24_sum jb⟩
      have heq_u : ub = octGen * ua := Subtype.ext hab.symm
      have hoct : octGen = ub * ua⁻¹ := by rw [heq_u]; group
      exact octGen_not_mem_2T (hoct ▸ Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.mul_mem hub
        (Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral.inv_mem hua))
    · have hstar_mul : star octGenQuat * octGenQuat = 1 := by
        rw [Quaternion.star_mul_self, octGenQuat_normSq]; exact Quaternion.coe_one
      have hcancel := congrArg (fun q => star octGenQuat * q) hab
      dsimp only at hcancel
      rw [← mul_assoc, ← mul_assoc, hstar_mul, one_mul, one_mul] at hcancel
      have ht := hhurw_inj _ _ hcancel
      have hj := h24_inj ht
      have hval : a.1 - 24 = b.1 - 24 := congrArg Fin.val hj
      exact Fin.ext (by omega)
  have hnoncomm : binaryOctahedralElem ⟨24, by omega⟩ * binaryOctahedralElem ⟨4, by omega⟩ ≠
      binaryOctahedralElem ⟨4, by omega⟩ * binaryOctahedralElem ⟨24, by omega⟩ := by
    intro h
    have hk := congrArg QuaternionAlgebra.imK h
    simp [binaryOctahedralElem, hurwitz24Table, octGenQuat,
      Foundation.Rung0.BinaryTetrahedralObstruction.hurwitzQuat, Quaternion.imK_mul] at hk
    have hpos : (0 : ℝ) < (Real.sqrt 2)⁻¹ := inv_pos.mpr (Real.sqrt_pos.mpr (by norm_num))
    linarith
  exact ⟨hlt, hcard, hmem_all, hunit_all, hinj, hnoncomm, by norm_num⟩

/-- Non-vanishing bosonic spin-`0` contrast for the `SO(3)` adjoint weight:
`0 < su2PeterWeylCoeff (su2AdjointWeight K) 0` for every real coupling `K`. -/
lemma su2AdjointWeight_spin0_pos (K : ℝ) :
    0 < su2PeterWeylCoeff (su2AdjointWeight K) 0 := by
  unfold su2PeterWeylCoeff su2AdjointWeight
  have hpre : 0 < (2 : ℝ) / π := div_pos two_pos Real.pi_pos
  have hint : 0 < ∫ φ in (0 : ℝ)..π,
      Real.exp (K * (1 + 2 * Real.cos (2 * φ))) *
        (Real.sin ((((0 : ℕ) : ℝ) + 1) * φ) * Real.sin φ) := by
    refine intervalIntegral.integral_pos Real.pi_pos
      (by fun_prop : ContinuousOn (fun φ => Real.exp (K * (1 + 2 * Real.cos (2 * φ))) *
        (Real.sin ((((0 : ℕ) : ℝ) + 1) * φ) * Real.sin φ)) (Set.Icc 0 π))
      (fun φ _ => by
        simp only [Nat.cast_zero, zero_add, one_mul]
        exact mul_nonneg (Real.exp_pos _).le (mul_self_nonneg (Real.sin φ)))
      ⟨π / 2, ⟨by linarith [Real.pi_pos], by linarith [Real.pi_pos]⟩, ?_⟩
    simp [Real.sin_pi_div_two]
    exact Real.exp_pos _
  exact mul_pos hpre hint

/-- **Master Packaged Theorem 1 (Module 41 — `LT-116` Center-Symmetry Fermion Obstruction,
Universal Poisson Positivity of `In`, Fundamental `SU(2)` Bessel-Difference Formula & `2O`):** -/
theorem center_symmetry_fermion_obstruction_bessel_diff_and_2O :
    -- (1a) General center-even + adjoint obstruction killing EVERY half-integer spin `j = k + 1/2`,
    --      contrasted against strictly positive adjoint spin-0 (`m = 0`)
    (∀ (w : ℝ → ℝ), (∀ φ, w (π - φ) = w φ) → ∀ k : ℕ, su2PeterWeylCoeff w (2 * k + 1) = 0) ∧
    (∀ (K : ℝ) (k : ℕ), su2PeterWeylCoeff (su2AdjointWeight K) (2 * k + 1) = 0) ∧
    (∀ K : ℝ, 0 < su2PeterWeylCoeff (su2AdjointWeight K) 0) ∧
    -- (1b) Universal Poisson integral formula & strict positivity of `Foundation.Bessel.In`
    (∀ (n : ℕ) (x : ℝ), In n x = poissonBessel n x) ∧
    (∀ (n : ℕ) (x : ℝ), 0 < x → 0 < In n x) ∧
    -- (1c) Fundamental `SU(2)` Bessel-difference formula `b_m(K) = I_m(2K) - I_{m+2}(2K) > 0`
    --      + arithmetic Casimir reference ratio 3/8
    (∀ (m : ℕ) (K : ℝ),
      su2PeterWeylCoeff (su2FundWeight K) m = In m (2 * K) - In (m + 2) (2 * K) ∧
      (K ≠ 0 → su2PeterWeylCoeff (su2FundWeight K) m = (((m : ℝ) + 1) / K) * In (m + 1) (2 * K)) ∧
      (0 < K → 0 < su2PeterWeylCoeff (su2FundWeight K) m)) ∧
    (((1 / 2 : ℝ) * (1 / 2 + 1)) / ((1 : ℝ) * (1 + 1)) = 3 / 8) ∧
    -- (1d) 48-element Binary Octahedral Double Group `2O : Subgroup (unitary ℍ)` extending `2T`
    --      + arithmetic Burnside reference sum 48
    (Foundation.Rung0.BinaryTetrahedralObstruction.BinaryTetrahedral < BinaryOctahedral ∧
     Nat.card BinaryOctahedral = 48 ∧
     (∀ k : Fin 48, ∃ u ∈ BinaryOctahedral, u.1 = binaryOctahedralElem k) ∧
     (∀ k : Fin 48, Quaternion.normSq (binaryOctahedralElem k) = 1) ∧
     Function.Injective binaryOctahedralElem ∧
     (binaryOctahedralElem ⟨24, by omega⟩ * binaryOctahedralElem ⟨4, by omega⟩ ≠
      binaryOctahedralElem ⟨4, by omega⟩ * binaryOctahedralElem ⟨24, by omega⟩) ∧
     (1 ^ 2 + 1 ^ 2 + 2 ^ 2 + 3 ^ 2 + 3 ^ 2 + 2 ^ 2 + 2 ^ 2 + 4 ^ 2 = 48)) :=
  ⟨center_even_kills_half_integer_spin,
   fun K k => center_even_kills_half_integer_spin (su2AdjointWeight K) (su2AdjointWeight_center_even K) k,
   su2AdjointWeight_spin0_pos,
   In_eq_poissonBessel,
   fun n _ hx => In_pos_of_pos n hx,
   su2_fund_bessel_diff_and_pos,
   by norm_num,
   binaryOctahedral_subgroup_properties⟩

end CenterSymmetryAnd2O

/-! ## Part 2: `LT-176C` Massive Bipartite No-Go, `LT-71` Furry, `LT-100` X-Valleys, GW & Kaplan Domain Wall -/

section ChiralObstructionsAndDomainWall

/-- Massive bipartite block Hamiltonian `H = [[m I, F], [Fᴴ, -m I]]` on `Fin n ⊕ Fin n`. -/
def massiveBipartiteH {n : ℕ} (m : ℝ) (F : Matrix (Fin n) (Fin n) ℂ) :
    Matrix (Fin n ⊕ Fin n) (Fin n ⊕ Fin n) ℂ :=
  Matrix.fromBlocks ((m : ℂ) • 1) F Fᴴ ((-(m : ℂ)) • 1)

/-- **`LT-176C` Massive Bipartite `±E` Spectral Pairing No-Go:**
For ANY finite `n`, ANY real staggered Semenoff mass `m : ℝ`, and ANY complex hopping matrix
`F : Matrix (Fin n) (Fin n) ℂ` (arbitrary `U(1)` or `SU(2)` links & flux):
1. `H` is Hermitian and squares block-diagonally to `blockDiag (m² I + F Fᴴ, m² I + Fᴴ F)`;
2. For EVERY real `E` and eigenvector `ψ` (`H ψ = E ψ`), the explicit partner vector
   `φ = Sum.elim (F *ᵥ (ψ ∘ Sum.inr)) (-(Fᴴ *ᵥ (ψ ∘ Sum.inl)))` obeys `H φ = (-E) • φ`
   AND exact norm identity `⟨φ, φ⟩ = (E² - m²) ⟨ψ, ψ⟩` (so `φ ≠ 0` whenever `ψ ≠ 0` and `E² ≠ m²`)! -/
theorem massive_bipartite_pm_E_pairing {n : ℕ} (m : ℝ) (F : Matrix (Fin n) (Fin n) ℂ) :
    (massiveBipartiteH m F).IsHermitian ∧
    massiveBipartiteH m F * massiveBipartiteH m F =
      Matrix.fromBlocks (((m ^ 2 : ℝ) : ℂ) • 1 + F * Fᴴ) 0 0 (((m ^ 2 : ℝ) : ℂ) • 1 + Fᴴ * F) ∧
    (∀ (E : ℝ) (ψ : Fin n ⊕ Fin n → ℂ),
      massiveBipartiteH m F *ᵥ ψ = (E : ℂ) • ψ →
      let ψA : Fin n → ℂ := fun i => ψ (Sum.inl i)
      let ψB : Fin n → ℂ := fun i => ψ (Sum.inr i)
      let φ : Fin n ⊕ Fin n → ℂ := Sum.elim (F *ᵥ ψB) (-(Fᴴ *ᵥ ψA))
      massiveBipartiteH m F *ᵥ φ = ((-E : ℝ) : ℂ) • φ ∧
      dotProduct (star φ) φ = (((E ^ 2 - m ^ 2 : ℝ) : ℂ)) * dotProduct (star ψ) ψ ∧
      (ψ ≠ 0 → E ^ 2 ≠ m ^ 2 → φ ≠ 0)) := by
  have hH : (massiveBipartiteH m F).IsHermitian := by
    unfold massiveBipartiteH
    simp [Matrix.IsHermitian, Matrix.fromBlocks_conjTranspose, Matrix.conjTranspose_smul]
  have hsq : massiveBipartiteH m F * massiveBipartiteH m F =
      Matrix.fromBlocks (((m ^ 2 : ℝ) : ℂ) • 1 + F * Fᴴ) 0 0 (((m ^ 2 : ℝ) : ℂ) • 1 + Fᴴ * F) := by
    unfold massiveBipartiteH
    rw [Matrix.fromBlocks_multiply]
    congr 1
    · rw [Matrix.smul_mul, Matrix.one_mul, smul_smul, ← Complex.ofReal_mul, ← sq]
    · simp
    · simp
    · rw [Matrix.smul_mul, Matrix.one_mul, smul_smul, neg_mul_neg, ← Complex.ofReal_mul, ← sq, add_comm]
  have hpair : ∀ (E : ℝ) (ψ : Fin n ⊕ Fin n → ℂ),
      massiveBipartiteH m F *ᵥ ψ = (E : ℂ) • ψ →
      let ψA : Fin n → ℂ := fun i => ψ (Sum.inl i)
      let ψB : Fin n → ℂ := fun i => ψ (Sum.inr i)
      let φ : Fin n ⊕ Fin n → ℂ := Sum.elim (F *ᵥ ψB) (-(Fᴴ *ᵥ ψA))
      massiveBipartiteH m F *ᵥ φ = ((-E : ℝ) : ℂ) • φ ∧
      dotProduct (star φ) φ = (((E ^ 2 - m ^ 2 : ℝ) : ℂ)) * dotProduct (star ψ) ψ ∧
      (ψ ≠ 0 → E ^ 2 ≠ m ^ 2 → φ ≠ 0) := by
    intro E ψ heig
    dsimp only
    let ψA : Fin n → ℂ := fun i => ψ (Sum.inl i)
    let ψB : Fin n → ℂ := fun i => ψ (Sum.inr i)
    let φ : Fin n ⊕ Fin n → ℂ := Sum.elim (F *ᵥ ψB) (-(Fᴴ *ᵥ ψA))
    have hψ_elim : ψ = Sum.elim ψA ψB := by ext x; cases x <;> rfl
    have hblocks : (m : ℂ) • ψA + F *ᵥ ψB = (E : ℂ) • ψA ∧
        Fᴴ *ᵥ ψA + (-(m : ℂ)) • ψB = (E : ℂ) • ψB := by
      have h1 := heig
      rw [hψ_elim, massiveBipartiteH, Matrix.fromBlocks_mulVec] at h1
      simp only [Matrix.smul_mulVec, Matrix.one_mulVec] at h1
      constructor
      · ext i; have := congrFun h1 (Sum.inl i); simpa using this
      · ext i; have := congrFun h1 (Sum.inr i); simpa using this
    have hFB : F *ᵥ ψB = ((E - m : ℝ) : ℂ) • ψA := by
      ext i
      have h := congrFun hblocks.1 i
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Complex.ofReal_sub] at h ⊢
      linear_combination h
    have hFA : Fᴴ *ᵥ ψA = ((E + m : ℝ) : ℂ) • ψB := by
      ext i
      have h := congrFun hblocks.2 i
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Complex.ofReal_add] at h ⊢
      linear_combination h
    have hFFA : (F * Fᴴ) *ᵥ ψA = (((E ^ 2 - m ^ 2 : ℝ) : ℂ)) • ψA := by
      rw [← Matrix.mulVec_mulVec, hFA, Matrix.mulVec_smul, hFB, smul_smul]
      congr 1; push_cast; ring
    have hFFB : (Fᴴ * F) *ᵥ ψB = (((E ^ 2 - m ^ 2 : ℝ) : ℂ)) • ψB := by
      rw [← Matrix.mulVec_mulVec, hFB, Matrix.mulVec_smul, hFA, smul_smul]
      congr 1; push_cast; ring
    have hnorm : dotProduct (star φ) φ = (((E ^ 2 - m ^ 2 : ℝ) : ℂ)) * dotProduct (star ψ) ψ := by
      have hψ_elim : ψ = Sum.elim ψA ψB := by ext x; cases x <;> rfl
      rw [hψ_elim]
      simp only [φ, dotProduct, Fintype.sum_sum_type, Sum.elim_inl, Sum.elim_inr, Pi.star_apply,
        Pi.neg_apply, star_neg, neg_mul_neg]
      have hA_norm : (∑ i : Fin n, star ((Fᴴ *ᵥ ψA) i) * (Fᴴ *ᵥ ψA) i) =
          (((E ^ 2 - m ^ 2 : ℝ) : ℂ)) * (∑ i : Fin n, star (ψA i) * ψA i) := by
        have h1 : dotProduct (star (Fᴴ *ᵥ ψA)) (Fᴴ *ᵥ ψA) = dotProduct (star ψA) ((F * Fᴴ) *ᵥ ψA) := by
          simp only [dotProduct, Matrix.mulVec, Matrix.mul_apply, Matrix.conjTranspose_apply,
            Pi.star_apply, star_sum, star_mul', star_star, Finset.mul_sum, Finset.sum_mul]
          trans (∑ j : Fin n, ∑ k : Fin n, ∑ i : Fin n, star (ψA k) * F k i * star (F j i) * ψA j)
          · rw [Finset.sum_comm]
            refine Finset.sum_congr rfl fun j _ => ?_
            rw [Finset.sum_comm]
            refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun i _ => by ring
          · rw [Finset.sum_comm]
            refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun k _ =>
              Finset.sum_congr rfl fun i _ => by ring
        change dotProduct (star (Fᴴ *ᵥ ψA)) (Fᴴ *ᵥ ψA) = _
        rw [h1, hFFA, dotProduct_smul, smul_eq_mul]; rfl
      have hB_norm : (∑ i : Fin n, star ((F *ᵥ ψB) i) * (F *ᵥ ψB) i) =
          (((E ^ 2 - m ^ 2 : ℝ) : ℂ)) * (∑ i : Fin n, star (ψB i) * ψB i) := by
        have h1 : dotProduct (star (F *ᵥ ψB)) (F *ᵥ ψB) = dotProduct (star ψB) ((Fᴴ * F) *ᵥ ψB) := by
          simp only [dotProduct, Matrix.mulVec, Matrix.mul_apply, Matrix.conjTranspose_apply,
            Pi.star_apply, star_sum, star_mul', Finset.mul_sum, Finset.sum_mul]
          trans (∑ j : Fin n, ∑ k : Fin n, ∑ i : Fin n, star (ψB k) * star (F i k) * F i j * ψB j)
          · rw [Finset.sum_comm]
            refine Finset.sum_congr rfl fun j _ => ?_
            rw [Finset.sum_comm]
            refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun i _ => by ring
          · rw [Finset.sum_comm]
            refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun k _ =>
              Finset.sum_congr rfl fun i _ => by ring
        change dotProduct (star (F *ᵥ ψB)) (F *ᵥ ψB) = _
        rw [h1, hFFB, dotProduct_smul, smul_eq_mul]; rfl
      rw [hA_norm, hB_norm]; ring
    refine ⟨?_, hnorm, ?_⟩
    · unfold massiveBipartiteH
      rw [Matrix.fromBlocks_mulVec]
      have hcompL : (Sum.elim (F *ᵥ ψB) (-(Fᴴ *ᵥ ψA))) ∘ Sum.inl = F *ᵥ ψB := rfl
      have hcompR : (Sum.elim (F *ᵥ ψB) (-(Fᴴ *ᵥ ψA))) ∘ Sum.inr = -(Fᴴ *ᵥ ψA) := rfl
      rw [hcompL, hcompR]
      ext x
      cases x with
      | inl i =>
        simp only [Sum.elim_inl, Pi.add_apply, Matrix.smul_mulVec, Matrix.one_mulVec,
          Matrix.mulVec_neg, Pi.neg_apply, Pi.smul_apply, smul_eq_mul, Complex.ofReal_neg]
        have h1 := congrFun hFB i
        have h2 := congrFun hFFA i
        rw [← Matrix.mulVec_mulVec] at h2
        simp only [Pi.smul_apply, smul_eq_mul] at h1 h2
        rw [h1, h2]; push_cast; ring
      | inr i =>
        simp only [Sum.elim_inr, Pi.add_apply, Matrix.smul_mulVec, Matrix.one_mulVec,
          Pi.neg_apply, Pi.smul_apply, smul_eq_mul, Complex.ofReal_neg]
        have h1 := congrFun hFA i
        have h2 := congrFun hFFB i
        rw [← Matrix.mulVec_mulVec] at h2
        simp only [Pi.smul_apply, smul_eq_mul] at h1 h2
        rw [h1, h2]; push_cast; ring
    · intro hψ_ne hEm hφ0
      have hdot0 : dotProduct (star φ) φ = 0 := by
        have hφ0' : φ = 0 := hφ0
        rw [hφ0']; simp
      rw [hdot0] at hnorm
      have hEmC : (((E ^ 2 - m ^ 2 : ℝ) : ℂ)) ≠ 0 :=
        Complex.ofReal_ne_zero.mpr (sub_ne_zero.mpr hEm)
      have hψdot0 : dotProduct (star ψ) ψ = 0 := by
        rcases mul_eq_zero.mp hnorm.symm with hbad | hok
        · exact absurd hbad hEmC
        · exact hok
      apply hψ_ne
      ext x
      have hre : (dotProduct (star ψ) ψ).re = 0 := by rw [hψdot0, Complex.zero_re]
      have hsum_re : (dotProduct (star ψ) ψ).re = ∑ y : Fin n ⊕ Fin n, Complex.normSq (ψ y) := by
        simp only [dotProduct, Complex.re_sum, Pi.star_apply, Complex.star_def]
        refine Finset.sum_congr rfl fun y _ => ?_
        rw [mul_comm, Complex.mul_conj, Complex.ofReal_re]
      rw [hsum_re] at hre
      have hterm : Complex.normSq (ψ x) = 0 :=
        (Finset.sum_eq_zero_iff_of_nonneg (fun y _ => Complex.normSq_nonneg (ψ y))).mp hre x (Finset.mem_univ x)
      exact Complex.normSq_eq_zero.mp hterm
  exact ⟨hH, hsq, hpair⟩

/-- Explicit non-vacuity witness for `LT-176C` (`n = 1, m = 3, F = !![4], E = 5`):
`ψ = (2, 1) ≠ 0` is a `+5` eigenstate with nonzero `-5` partner `φ = (4, -8) ≠ 0` and
`⟨φ, φ⟩ = 80 = (5² - 3²) · 5`. -/
lemma massive_bipartite_nontrivial_witness :
    let F : Matrix (Fin 1) (Fin 1) ℂ := !![(4 : ℂ)]
    let ψ : Fin 1 ⊕ Fin 1 → ℂ := Sum.elim ![(2 : ℂ)] ![(1 : ℂ)]
    let φ : Fin 1 ⊕ Fin 1 → ℂ := Sum.elim (F *ᵥ (fun i => ψ (Sum.inr i))) (-(Fᴴ *ᵥ (fun i => ψ (Sum.inl i))))
    massiveBipartiteH 3 F *ᵥ ψ = (5 : ℂ) • ψ ∧
    ψ ≠ 0 ∧ φ ≠ 0 ∧
    massiveBipartiteH 3 F *ᵥ φ = ((-5 : ℝ) : ℂ) • φ ∧
    dotProduct (star φ) φ = 80 := by
  dsimp only
  set F : Matrix (Fin 1) (Fin 1) ℂ := !![(4 : ℂ)]
  set ψ : Fin 1 ⊕ Fin 1 → ℂ := Sum.elim ![(2 : ℂ)] ![(1 : ℂ)]
  set φ : Fin 1 ⊕ Fin 1 → ℂ := Sum.elim (F *ᵥ (fun i => ψ (Sum.inr i))) (-(Fᴴ *ᵥ (fun i => ψ (Sum.inl i))))
  have heig : massiveBipartiteH 3 F *ᵥ ψ = (5 : ℂ) • ψ := by
    ext x
    rcases x with i | i <;> fin_cases i <;>
      simp [massiveBipartiteH, F, ψ, Matrix.mulVec, dotProduct] <;> norm_num
  have hψne : ψ ≠ 0 := by
    intro h0
    have := congrFun h0 (Sum.inl 0)
    simp [ψ] at this
  have hpair := (massive_bipartite_pm_E_pairing 3 F).2.2 5 ψ heig
  have hφne : φ ≠ 0 := hpair.2.2 hψne (by norm_num)
  have hnorm80 : dotProduct (star φ) φ = 80 := by
    rw [hpair.2.1]
    have hψ5 : dotProduct (star ψ) ψ = 5 := by
      simp [ψ, dotProduct, Fintype.sum_sum_type, map_ofNat]; norm_num
    rw [hψ5]; norm_num
  exact ⟨heig, hψne, hφne, hpair.1, hnorm80⟩

/-- **`LT-71` Furry Charge-Conjugation Trilinear Obstruction (Exact Non-Perturbative Theorem):**
For ANY finite space `Ω` with involution `C : Ω → Ω` (`C (C ω) = ω`), `C`-even weight `W`,
`C`-odd gauge observable `A`, and `C`-even matter observable `M`, EVERY odd-power correlator
`∑_ω W(ω) * A(ω)^(2k+1) * M(ω)` vanishes IDENTICALLY! -/
theorem furry_c_parity_odd_correlator_zero {Ω : Type*} [Fintype Ω]
    (C : Ω → Ω) (hC : ∀ ω, C (C ω) = ω)
    (W A M : Ω → ℝ)
    (hW : ∀ ω, W (C ω) = W ω) (hA : ∀ ω, A (C ω) = -A ω) (hM : ∀ ω, M (C ω) = M ω)
    (k : ℕ) :
    ∑ ω : Ω, W ω * A ω ^ (2 * k + 1) * M ω = 0 := by
  let e : Ω ≃ Ω := ⟨C, C, hC, hC⟩
  have hsum : (∑ ω : Ω, W (e ω) * A (e ω) ^ (2 * k + 1) * M (e ω)) =
      ∑ ω : Ω, W ω * A ω ^ (2 * k + 1) * M ω :=
    Fintype.sum_equiv e _ _ (fun _ => rfl)
  have hneg : (∑ ω : Ω, W (e ω) * A (e ω) ^ (2 * k + 1) * M (e ω)) =
      -(∑ ω : Ω, W ω * A ω ^ (2 * k + 1) * M ω) := by
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun ω _ => ?_
    change W (C ω) * A (C ω) ^ (2 * k + 1) * M (C ω) = _
    rw [hW ω, hA ω, hM ω, Odd.neg_pow ⟨k, rfl⟩]; ring
  linarith

/-- Concrete Furry `C`-parity instantiation on cosine-coupled phase angles `θ ∈ {+φ, -φ}`
under charge conjugation `θ ↦ -θ`: every odd power vanishes (`∑ exp(K cos θ) sin(θ)^(2k+1) = 0`),
contrasted against strictly positive even-power correlation at `φ = π/2`. -/
lemma furry_cosine_phase_witness (K φ : ℝ) (k : ℕ) :
    (∑ b : Bool, Real.exp (K * Real.cos (if b then φ else -φ)) *
      (Real.sin (if b then φ else -φ)) ^ (2 * k + 1) = 0) ∧
    (0 < ∑ b : Bool, Real.exp (K * Real.cos (if b then π / 2 else -(π / 2))) *
      (Real.sin (if b then π / 2 else -(π / 2))) ^ 2) := by
  constructor
  · have h := furry_c_parity_odd_correlator_zero Bool.not (fun b => Bool.not_not b)
      (fun b => Real.exp (K * Real.cos (if b then φ else -φ)))
      (fun b => Real.sin (if b then φ else -φ)) (fun _ => 1)
      (fun b => by cases b <;> simp [Real.cos_neg])
      (fun b => by cases b <;> simp [Real.sin_neg])
      (fun _ => rfl) k
    simpa only [mul_one] using h
  · simp [Real.cos_pi_div_two, Real.sin_pi_div_two, Real.cos_neg, Real.sin_neg]

/-- The 3 distinct 3D diamond Brillouin-zone `X`-valleys (`a_lat = 1`):
`X_x = (π/2, 0, 0)`, `X_y = (0, π/2, 0)`, `X_z = (0, 0, π/2)`. -/
def diamondXValley (v : Fin 3) : Fin 3 → ℝ :=
  fun μ => if μ = v then π / 2 else 0

/-- Cyclic `C₃` `[111]`-axis rotation permuting `(k_x, k_y, k_z) ↦ (k_y, k_z, k_x)`. -/
def cyclicPerm3 (k : Fin 3 → ℝ) : Fin 3 → ℝ :=
  ![k 1, k 2, k 0]

/-- **`LT-100` 3D Diamond `X`-Point Semi-Dirac Expansion & `C₃` 3-Valley Triplet Symmetry:**
Directly on Module 29B's `diamondStructFactor 1 k`:
1. Exact vanishing at all 3 distinct `X`-valleys `X_x, X_y, X_z` (and pairwise distinctness);
2. Exact `C₃` cyclic symmetry `diamondStructFactor 1 (cyclicPerm3 k) = diamondStructFactor 1 k`
   cycling the 3 valleys (`X_y → X_x`, `X_z → X_y`, `X_x → X_z`);
3. Exact closed-form semi-Dirac formula around `X_x`:
   `diamondStructFactor 1 (X_x + q) = ⟨-4 * sin(q₀) * cos(q₁) * cos(q₂), -4 * cos(q₀) * sin(q₁) * sin(q₂)⟩`
   (linear dispersion `-4 q₀` along `x`, quadratic semi-Dirac `-4 i q₁ q₂` along `y, z`)! -/
theorem diamond_xpoint_semi_dirac_and_three_valleys :
    (∀ v : Fin 3, diamondStructFactor 1 (diamondXValley v) = 0) ∧
    (diamondXValley 0 ≠ diamondXValley 1 ∧ diamondXValley 1 ≠ diamondXValley 2 ∧
     diamondXValley 2 ≠ diamondXValley 0) ∧
    (∀ k : Fin 3 → ℝ, diamondStructFactor 1 (cyclicPerm3 k) = diamondStructFactor 1 k) ∧
    (∀ q : Fin 3 → ℝ,
      diamondStructFactor 1 (fun μ => diamondXValley 0 μ + q μ) =
        ⟨-4 * Real.sin (q 0) * Real.cos (q 1) * Real.cos (q 2),
         -4 * Real.cos (q 0) * Real.sin (q 1) * Real.sin (q 2)⟩) := by
  have hdot : ∀ k : Fin 3 → ℝ,
      (∑ μ : Fin 3, diamondBondVec 0 μ * k μ = k 0 + k 1 + k 2) ∧
      (∑ μ : Fin 3, diamondBondVec 1 μ * k μ = k 0 - k 1 - k 2) ∧
      (∑ μ : Fin 3, diamondBondVec 2 μ * k μ = -k 0 + k 1 - k 2) ∧
      (∑ μ : Fin 3, diamondBondVec 3 μ * k μ = -k 0 - k 1 + k 2) := by
    intro k
    refine ⟨?_, ?_, ?_, ?_⟩
    · simp [diamondBondVec, Fin.sum_univ_three, δ]
    · simp [diamondBondVec, Fin.sum_univ_three, δ]; ring
    · simp [diamondBondVec, Fin.sum_univ_three, δ]; ring
    · simp [diamondBondVec, Fin.sum_univ_three, δ]; ring
  have hexpand_re : ∀ k : Fin 3 → ℝ,
      diamondStructFactorRe 1 k =
        Real.cos (k 0 + k 1 + k 2) + Real.cos (k 0 - k 1 - k 2) +
        Real.cos (-k 0 + k 1 - k 2) + Real.cos (-k 0 - k 1 + k 2) := by
    intro k
    rcases hdot k with ⟨h0, h1, h2, h3⟩
    simp only [diamondStructFactorRe, Fin.sum_univ_four, Fin.isValue, one_mul, h0, h1, h2, h3]
  have hexpand_im : ∀ k : Fin 3 → ℝ,
      diamondStructFactorIm 1 k =
        Real.sin (k 0 + k 1 + k 2) + Real.sin (k 0 - k 1 - k 2) +
        Real.sin (-k 0 + k 1 - k 2) + Real.sin (-k 0 - k 1 + k 2) := by
    intro k
    rcases hdot k with ⟨h0, h1, h2, h3⟩
    simp only [diamondStructFactorIm, Fin.sum_univ_four, Fin.isValue, one_mul, h0, h1, h2, h3]
  have hsemi : ∀ q : Fin 3 → ℝ,
      diamondStructFactor 1 (fun μ => diamondXValley 0 μ + q μ) =
        ⟨-4 * Real.sin (q 0) * Real.cos (q 1) * Real.cos (q 2),
         -4 * Real.cos (q 0) * Real.sin (q 1) * Real.sin (q 2)⟩ := by
    intro q
    apply Complex.ext
    · change diamondStructFactorRe 1 (fun μ => diamondXValley 0 μ + q μ) = _
      rw [hexpand_re]
      simp only [diamondXValley, ↓reduceIte, Fin.isValue, one_ne_zero, zero_add,
        show (2 : Fin 3) ≠ 0 by decide]
      have h1 : π / 2 + q 0 + q 1 + q 2 = (q 0 + q 1 + q 2) + π / 2 := by ring
      have h2 : π / 2 + q 0 - q 1 - q 2 = (q 0 - q 1 - q 2) + π / 2 := by ring
      have h3 : -(π / 2 + q 0) + q 1 - q 2 = (-q 0 + q 1 - q 2) - π / 2 := by ring
      have h4 : -(π / 2 + q 0) - q 1 + q 2 = (-q 0 - q 1 + q 2) - π / 2 := by ring
      rw [h1, h2, h3, h4, Real.cos_add_pi_div_two, Real.cos_add_pi_div_two,
        Real.cos_sub_pi_div_two, Real.cos_sub_pi_div_two]
      simp only [Real.sin_add, Real.sin_sub, Real.cos_add, Real.cos_sub, Real.sin_neg, Real.cos_neg]
      ring
    · change diamondStructFactorIm 1 (fun μ => diamondXValley 0 μ + q μ) = _
      rw [hexpand_im]
      simp only [diamondXValley, ↓reduceIte, Fin.isValue, one_ne_zero, zero_add,
        show (2 : Fin 3) ≠ 0 by decide]
      have h1 : π / 2 + q 0 + q 1 + q 2 = (q 0 + q 1 + q 2) + π / 2 := by ring
      have h2 : π / 2 + q 0 - q 1 - q 2 = (q 0 - q 1 - q 2) + π / 2 := by ring
      have h3 : -(π / 2 + q 0) + q 1 - q 2 = (-q 0 + q 1 - q 2) - π / 2 := by ring
      have h4 : -(π / 2 + q 0) - q 1 + q 2 = (-q 0 - q 1 + q 2) - π / 2 := by ring
      rw [h1, h2, h3, h4, Real.sin_add_pi_div_two, Real.sin_add_pi_div_two,
        Real.sin_sub_pi_div_two, Real.sin_sub_pi_div_two]
      simp only [Real.sin_add, Real.sin_sub, Real.cos_add, Real.cos_sub, Real.sin_neg, Real.cos_neg]
      ring
  have hc3 : ∀ k : Fin 3 → ℝ, diamondStructFactor 1 (cyclicPerm3 k) = diamondStructFactor 1 k := by
    intro k
    have hc0 : cyclicPerm3 k 0 = k 1 := rfl
    have hc1 : cyclicPerm3 k 1 = k 2 := rfl
    have hc2 : cyclicPerm3 k 2 = k 0 := rfl
    have e1 : k 1 + k 2 + k 0 = k 0 + k 1 + k 2 := by ring
    have e2 : k 1 - k 2 - k 0 = -k 0 + k 1 - k 2 := by ring
    have e3 : -k 1 + k 2 - k 0 = -k 0 - k 1 + k 2 := by ring
    have e4 : -k 1 - k 2 + k 0 = k 0 - k 1 - k 2 := by ring
    apply Complex.ext
    · change diamondStructFactorRe 1 (cyclicPerm3 k) = diamondStructFactorRe 1 k
      rw [hexpand_re, hexpand_re, hc0, hc1, hc2, e1, e2, e3, e4]; ring
    · change diamondStructFactorIm 1 (cyclicPerm3 k) = diamondStructFactorIm 1 k
      rw [hexpand_im, hexpand_im, hc0, hc1, hc2, e1, e2, e3, e4]; ring
  have hvanish : ∀ v : Fin 3, diamondStructFactor 1 (diamondXValley v) = 0 := by
    intro v
    have hv0 : diamondStructFactor 1 (diamondXValley 0) = 0 := by
      have h := hsemi (fun _ => 0)
      have heq : (fun μ => diamondXValley 0 μ + (0 : ℝ)) = diamondXValley 0 := by funext μ; simp
      rw [heq] at h; rw [h]; apply Complex.ext <;> simp
    have h1 : diamondXValley 0 = cyclicPerm3 (diamondXValley 1) := by
      ext μ; fin_cases μ <;> simp [diamondXValley, cyclicPerm3]
    have h2 : diamondXValley 1 = cyclicPerm3 (diamondXValley 2) := by
      ext μ; fin_cases μ <;> simp [diamondXValley, cyclicPerm3]
    have hv1 : diamondStructFactor 1 (diamondXValley 1) = 0 := by
      rw [← hc3 (diamondXValley 1), ← h1, hv0]
    have hv2 : diamondStructFactor 1 (diamondXValley 2) = 0 := by
      rw [← hc3 (diamondXValley 2), ← h2, hv1]
    fin_cases v
    · exact hv0
    · exact hv1
    · exact hv2
  have hne : diamondXValley 0 ≠ diamondXValley 1 ∧ diamondXValley 1 ≠ diamondXValley 2 ∧
      diamondXValley 2 ≠ diamondXValley 0 := by
    refine ⟨?_, ?_, ?_⟩
    · intro h; have h0 := congrFun h 0; simp [diamondXValley, Real.pi_ne_zero] at h0
    · intro h; have h1 := congrFun h 1; simp [diamondXValley, Real.pi_ne_zero] at h1
    · intro h; have h2 := congrFun h 2; simp [diamondXValley, Real.pi_ne_zero] at h2
  exact ⟨hvanish, hne, hc3, hsemi⟩

/-- **Exact Ginsparg–Wilson Lattice Chirality Theorem + Nonzero `2 × 2` Overlap Family Witness:**
For ANY lattice Dirac operator `D` satisfying the Ginsparg–Wilson relation `D γ₅ + γ₅ D = a D γ₅ D`
with `γ₅² = 1`, the Lüscher modified chirality `γ̂₅ := γ₅ (1 - a D)` obeys BOTH exact modified
anticommutation `D γ̂₅ + γ₅ D = 0` AND exact involution `γ̂₅² = 1`, certified by the full 1-parameter
`γ₅`-Hermitian `2 × 2` overlap family `D(θ) = (1/a)(1 - cos θ · 1 - i sin θ · σ_y)` with
`chiralΓ² = 1`, for which `D(θ) ≠ 0` AND naive chirality strictly fails
(`D(θ) chiralΓ + chiralΓ D(θ) ≠ 0`) whenever `cos θ ≠ 1`! -/
theorem ginsparg_wilson_modified_chirality_and_witness :
    (∀ {n : ℕ} (a : ℂ) (D γ₅ : Matrix (Fin n) (Fin n) ℂ),
      γ₅ * γ₅ = 1 → D * γ₅ + γ₅ * D = a • (D * γ₅ * D) →
      let γhat := γ₅ * (1 - a • D)
      D * γhat + γ₅ * D = 0 ∧ γhat * γhat = 1) ∧
    (chiralΓ * chiralΓ = 1 ∧
     ∀ (a θ : ℝ), a ≠ 0 →
      let D : Matrix (Fin 2) (Fin 2) ℂ :=
        ((1 / a : ℝ) : ℂ) • (1 - (Real.cos θ : ℂ) • 1 - (Complex.I * (Real.sin θ : ℂ)) • σy)
      (Real.cos θ ≠ 1 → D ≠ 0) ∧
      (Real.cos θ ≠ 1 → D * chiralΓ + chiralΓ * D ≠ 0) ∧
      chiralΓ * D * chiralΓ = Dᴴ ∧
      D * chiralΓ + chiralΓ * D = (a : ℂ) • (D * chiralΓ * D)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro n a D γ₅ hγ5 hgw
    dsimp only
    have hanti : D * (γ₅ * (1 - a • D)) + γ₅ * D = 0 := by
      calc D * (γ₅ * (1 - a • D)) + γ₅ * D
          = (D * γ₅ + γ₅ * D) - a • (D * γ₅ * D) := by
            simp only [mul_sub, mul_one, Matrix.mul_smul, Matrix.mul_assoc]; abel
        _ = 0 := by rw [hgw, sub_self]
    have hsq : (γ₅ * (1 - a • D)) * (γ₅ * (1 - a • D)) = 1 := by
      have hcomm : γ₅ * (1 - a • D) * γ₅ = 1 - a • (γ₅ * D * γ₅) := by
        simp only [mul_sub, sub_mul, mul_one, Matrix.mul_smul, Matrix.smul_mul,
          Matrix.mul_assoc, hγ5]
      have h1 : γ₅ * D * γ₅ = -D + a • (γ₅ * D * γ₅ * D) := by
        have h := congrArg (fun M => γ₅ * M) hgw
        rw [mul_add, ← Matrix.mul_assoc γ₅ γ₅ D, hγ5, Matrix.one_mul,
          Matrix.mul_smul, ← Matrix.mul_assoc γ₅ D γ₅] at h
        have h' : γ₅ * D * γ₅ + D = a • (γ₅ * D * γ₅ * D) := by
          simpa only [Matrix.mul_assoc] using h
        calc γ₅ * D * γ₅ = (γ₅ * D * γ₅ + D) - D := by abel
          _ = a • (γ₅ * D * γ₅ * D) - D := by rw [h']
          _ = -D + a • (γ₅ * D * γ₅ * D) := by abel
      calc (γ₅ * (1 - a • D)) * (γ₅ * (1 - a • D))
          = (γ₅ * (1 - a • D) * γ₅) * (1 - a • D) := by simp only [Matrix.mul_assoc]
        _ = (1 - a • (γ₅ * D * γ₅)) * (1 - a • D) := by rw [hcomm]
        _ = 1 - a • D - a • (γ₅ * D * γ₅) + (a * a) • (γ₅ * D * γ₅ * D) := by
            simp only [sub_mul, mul_sub, one_mul, mul_one, Matrix.smul_mul, Matrix.mul_smul,
              smul_smul, Matrix.mul_assoc]; abel
        _ = 1 - a • (D + γ₅ * D * γ₅ - a • (γ₅ * D * γ₅ * D)) := by
            simp only [smul_sub, smul_add, smul_smul]; abel
        _ = 1 := by
            have hz : D + γ₅ * D * γ₅ - a • (γ₅ * D * γ₅ * D) = 0 := by
              conv_lhs => arg 1; arg 2; rw [h1]
              abel
            rw [hz, smul_zero, sub_zero]
    exact ⟨hanti, hsq⟩
  · ext i j; fin_cases i <;> fin_cases j <;> simp [chiralΓ, Matrix.mul_apply, Fin.sum_univ_two]
  · intro a θ ha
    dsimp only
    have haC : (a : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr ha
    have hcs : Complex.cos (θ : ℂ) ^ 2 + Complex.sin (θ : ℂ) ^ 2 = 1 :=
      Complex.cos_sq_add_sin_sq (θ : ℂ)
    have hne : Real.cos θ ≠ 1 →
        ((1 / a : ℝ) : ℂ) • (1 - (Real.cos θ : ℂ) • 1 - (Complex.I * (Real.sin θ : ℂ)) • σy) ≠ 0 := by
      intro hcos h0
      have h00 := congrFun (congrFun h0 0) 0
      simp only [Matrix.smul_apply, Matrix.sub_apply, Matrix.one_apply_eq, σy,
        Matrix.of_apply, Matrix.cons_val', Matrix.empty_val', Matrix.cons_val_fin_one,
        Matrix.cons_val_zero, smul_eq_mul, mul_zero, sub_zero, mul_one, Matrix.zero_apply] at h00
      have hinv : ((1 / a : ℝ) : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (one_div_ne_zero ha)
      rcases mul_eq_zero.mp h00 with hbad | h1c
      · exact hinv hbad
      · have hre := congrArg Complex.re h1c
        rw [Complex.sub_re, Complex.one_re, Complex.ofReal_re, Complex.zero_re] at hre
        exact hcos (by linarith)
    have hnaive : Real.cos θ ≠ 1 →
        (((1 / a : ℝ) : ℂ) • (1 - (Real.cos θ : ℂ) • 1 - (Complex.I * (Real.sin θ : ℂ)) • σy)) * chiralΓ +
        chiralΓ * (((1 / a : ℝ) : ℂ) • (1 - (Real.cos θ : ℂ) • 1 - (Complex.I * (Real.sin θ : ℂ)) • σy)) ≠ 0 := by
      intro hcos h0
      have h00 := congrFun (congrFun h0 0) 0
      simp only [Matrix.add_apply, Matrix.mul_apply, Matrix.smul_apply, Matrix.sub_apply,
        Matrix.one_apply, σy, chiralΓ, Fin.sum_univ_two, Fin.isValue, Matrix.of_apply,
        Matrix.cons_val', Matrix.empty_val', Matrix.cons_val_fin_one, Matrix.cons_val_zero,
        Matrix.cons_val_one, ↓reduceIte, zero_ne_one, one_ne_zero, smul_eq_mul, mul_zero,
        zero_mul, mul_one, one_mul, sub_zero, add_zero, Matrix.zero_apply] at h00
      have hre := congrArg Complex.re h00
      simp only [Complex.add_re, Complex.mul_re, Complex.sub_re, Complex.one_re, Complex.ofReal_re,
        Complex.ofReal_im, Complex.sub_im, Complex.one_im, mul_zero, sub_zero, Complex.zero_re] at hre
      have hprod : (1 / a) * (1 - Real.cos θ) = 0 := by linarith
      rcases mul_eq_zero.mp hprod with hbad | h1c
      · exact (one_div_ne_zero ha) hbad
      · exact hcos (by linarith)
    have hg5h :
        chiralΓ * (((1 / a : ℝ) : ℂ) • (1 - (Real.cos θ : ℂ) • 1 - (Complex.I * (Real.sin θ : ℂ)) • σy)) * chiralΓ =
        (((1 / a : ℝ) : ℂ) • (1 - (Real.cos θ : ℂ) • 1 - (Complex.I * (Real.sin θ : ℂ)) • σy))ᴴ := by
      rw [Matrix.conjTranspose_smul, Matrix.mul_smul, Matrix.smul_mul]
      have hstar_a : star ((1 / a : ℝ) : ℂ) = ((1 / a : ℝ) : ℂ) := by simp
      rw [hstar_a]
      congr 1
      ext i j
      fin_cases i <;> fin_cases j <;>
        simp [σy, chiralΓ, Matrix.mul_apply, Matrix.conjTranspose_apply, Matrix.vecMul, dotProduct,
          Fin.sum_univ_two, -Complex.ofReal_cos, -Complex.ofReal_sin] <;> ring
    have hgw :
        (((1 / a : ℝ) : ℂ) • (1 - (Real.cos θ : ℂ) • 1 - (Complex.I * (Real.sin θ : ℂ)) • σy)) * chiralΓ +
        chiralΓ * (((1 / a : ℝ) : ℂ) • (1 - (Real.cos θ : ℂ) • 1 - (Complex.I * (Real.sin θ : ℂ)) • σy)) =
        (a : ℂ) • ((((1 / a : ℝ) : ℂ) • (1 - (Real.cos θ : ℂ) • 1 - (Complex.I * (Real.sin θ : ℂ)) • σy)) *
          chiralΓ * (((1 / a : ℝ) : ℂ) • (1 - (Real.cos θ : ℂ) • 1 - (Complex.I * (Real.sin θ : ℂ)) • σy))) := by
      have hscale : (a : ℂ) * (((1 / a : ℝ) : ℂ) * ((1 / a : ℝ) : ℂ)) = ((1 / a : ℝ) : ℂ) := by
        push_cast; field_simp [haC]
      simp only [Matrix.smul_mul, Matrix.mul_smul, smul_smul, ← smul_add, hscale]
      congr 1
      have hI4 : Complex.I ^ 4 = 1 := by
        calc Complex.I ^ 4 = (Complex.I * Complex.I) * (Complex.I * Complex.I) := by ring
          _ = (-1) * (-1) := by rw [Complex.I_mul_I]
          _ = 1 := by norm_num
      ext i j
      fin_cases i <;> fin_cases j <;>
        simp [σy, chiralΓ, Matrix.mul_apply, Matrix.vecMul, dotProduct, Fin.sum_univ_two]
      · linear_combination -hcs - Complex.sin (θ : ℂ) ^ 2 * hI4
      · ring
      · ring
      · linear_combination hcs + Complex.sin (θ : ℂ) ^ 2 * hI4
    exact ⟨hne, hnaive, hg5h, hgw⟩

/-- 1D continuous Kaplan / Jackiw–Rebbi domain-wall mass profile `M(s) = M₀ tanh (κ s)`. -/
def kaplanMass (M₀ κ s : ℝ) : ℝ := M₀ * Real.tanh (κ * s)

/-- Right-handed localized chiral zero-mode profile `φ₊(s) = (cosh (κ s))^(-M₀ / κ)`. -/
def kaplanZeroModeProfile (M₀ κ s : ℝ) : ℝ := (Real.cosh (κ * s)) ^ (-(M₀ / κ))

/-- **Exact 1D Kaplan / Jackiw–Rebbi Domain-Wall Unpaired Chiral Zero-Mode Theorem:**
For EVERY `M₀ > 0` and `κ > 0`:
1. The right-handed spinor `ψ₊(s) := ![φ₊(s), 0]` satisfies exact chirality `chiralΓ *ᵥ ψ₊(s) = ψ₊(s)`,
   exact zero-mode ODE `HasDerivAt φ₊ (-kaplanMass M₀ κ s * φ₊ s) s` for EVERY `s : ℝ`, strict
   positivity `0 < φ₊(s)`, exponential localization `φ₊(s) ≤ 2^(M₀/κ) * exp (-M₀ * |s|)`, genuine
   `L²(ℝ)` integrability `Integrable (fun s => (φ₊ s) ^ 2) volume`, and 1D uniqueness
   (`∀ φ_pos, φ_pos' = -M φ_pos → φ_pos s = φ_pos 0 * φ₊ s`);
2. **Exact Opposite-Chirality Non-Normalizability:** EVERY left-handed zero-mode solution
   (`chiralΓ *ᵥ ![0, φ₋ s] = -![0, φ₋ s]`, `HasDerivAt φ₋ (kaplanMass M₀ κ s * φ₋ s) s`) satisfies
   `φ₋(s) = φ₋(0) * (cosh (κ s))^(M₀ / κ)`, hence `|φ₋(0)| ≤ |φ₋(s)|` for ALL `s : ℝ`, diverges to
   `+∞` as BOTH `s → +∞` AND `s → -∞`, and fails `L²(ℝ)` integrability whenever `φ₋(0) ≠ 0`! -/
theorem kaplan_domain_wall_unpaired_chiral_zero_mode (M₀ κ : ℝ) (hM : 0 < M₀) (hκ : 0 < κ) :
    (∀ s : ℝ,
      chiralΓ *ᵥ (![(kaplanZeroModeProfile M₀ κ s : ℂ), 0]) =
        ![(kaplanZeroModeProfile M₀ κ s : ℂ), 0] ∧
      0 < kaplanZeroModeProfile M₀ κ s ∧
      HasDerivAt (kaplanZeroModeProfile M₀ κ)
        (-kaplanMass M₀ κ s * kaplanZeroModeProfile M₀ κ s) s ∧
      kaplanZeroModeProfile M₀ κ s ≤ (2 : ℝ) ^ (M₀ / κ) * Real.exp (-M₀ * |s|)) ∧
    Integrable (fun s : ℝ => (kaplanZeroModeProfile M₀ κ s) ^ 2) volume ∧
    (∀ φ_pos : ℝ → ℝ, (∀ s : ℝ, HasDerivAt φ_pos (-kaplanMass M₀ κ s * φ_pos s) s) →
      ∀ s : ℝ, φ_pos s = φ_pos 0 * kaplanZeroModeProfile M₀ κ s) ∧
    (∀ φ_neg : ℝ → ℝ, (∀ s : ℝ, HasDerivAt φ_neg (kaplanMass M₀ κ s * φ_neg s) s) →
      (∀ s : ℝ,
        chiralΓ *ᵥ (![0, (φ_neg s : ℂ)]) = -(![0, (φ_neg s : ℂ)]) ∧
        φ_neg s = φ_neg 0 * (Real.cosh (κ * s)) ^ (M₀ / κ) ∧
        |φ_neg 0| ≤ |φ_neg s|) ∧
      (φ_neg 0 ≠ 0 →
        Filter.Tendsto (fun s => |φ_neg s|) Filter.atTop Filter.atTop ∧
        Filter.Tendsto (fun s => |φ_neg s|) Filter.atBot Filter.atTop ∧
        ¬ Integrable (fun s : ℝ => (φ_neg s) ^ 2) volume)) := by
  have hcosh_pos : ∀ s : ℝ, 0 < Real.cosh (κ * s) := fun s => Real.cosh_pos _
  have hderiv_plus : ∀ s : ℝ, HasDerivAt (kaplanZeroModeProfile M₀ κ)
      (-kaplanMass M₀ κ s * kaplanZeroModeProfile M₀ κ s) s := by
    intro s
    unfold kaplanZeroModeProfile kaplanMass
    have h1 : HasDerivAt (fun u => Real.cosh (κ * u)) (Real.sinh (κ * s) * κ) s := by
      simpa only [mul_one, id_eq] using ((hasDerivAt_id s).const_mul κ).cosh
    have h2 := h1.rpow_const (p := -(M₀ / κ)) (Or.inl (ne_of_gt (hcosh_pos s)))
    refine h2.congr_deriv ?_
    have hc_ne : Real.cosh (κ * s) ≠ 0 := ne_of_gt (hcosh_pos s)
    have hpow : (Real.cosh (κ * s)) ^ (-(M₀ / κ) - 1) =
        (Real.cosh (κ * s)) ^ (-(M₀ / κ)) / Real.cosh (κ * s) := by
      rw [Real.rpow_sub (hcosh_pos s), Real.rpow_one]
    rw [hpow, Real.tanh_eq_sinh_div_cosh]
    field_simp [ne_of_gt hκ, hc_ne]
  have hderiv_cosh_pow : ∀ s : ℝ, HasDerivAt (fun u => (Real.cosh (κ * u)) ^ (M₀ / κ))
      (kaplanMass M₀ κ s * (Real.cosh (κ * s)) ^ (M₀ / κ)) s := by
    intro s
    unfold kaplanMass
    have h1 : HasDerivAt (fun u => Real.cosh (κ * u)) (Real.sinh (κ * s) * κ) s := by
      simpa only [mul_one, id_eq] using ((hasDerivAt_id s).const_mul κ).cosh
    have h2 := h1.rpow_const (p := M₀ / κ) (Or.inl (ne_of_gt (hcosh_pos s)))
    refine h2.congr_deriv ?_
    have hc_ne : Real.cosh (κ * s) ≠ 0 := ne_of_gt (hcosh_pos s)
    have hpow : (Real.cosh (κ * s)) ^ (M₀ / κ - 1) =
        (Real.cosh (κ * s)) ^ (M₀ / κ) / Real.cosh (κ * s) := by
      rw [Real.rpow_sub (hcosh_pos s), Real.rpow_one]
    rw [hpow, Real.tanh_eq_sinh_div_cosh]
    field_simp [ne_of_gt hκ, hc_ne]
  have hloc : ∀ s : ℝ, kaplanZeroModeProfile M₀ κ s ≤ (2 : ℝ) ^ (M₀ / κ) * Real.exp (-M₀ * |s|) := by
    intro s
    unfold kaplanZeroModeProfile
    have hcosh_ge : Real.exp (κ * |s|) / 2 ≤ Real.cosh (κ * s) := by
      rw [Real.cosh_eq]
      have hle : Real.exp (κ * |s|) ≤ Real.exp (κ * s) + Real.exp (-(κ * s)) := by
        rcases le_or_gt 0 s with hs | hs
        · rw [abs_of_nonneg hs]; linarith [Real.exp_pos (-(κ * s))]
        · rw [abs_of_neg hs, mul_neg]; linarith [Real.exp_pos (κ * s)]
      linarith
    have hpos_lhs : 0 < Real.exp (κ * |s|) / 2 := div_pos (Real.exp_pos _) two_pos
    have hpow_le : (Real.cosh (κ * s)) ^ (-(M₀ / κ)) ≤ (Real.exp (κ * |s|) / 2) ^ (-(M₀ / κ)) := by
      rw [Real.rpow_neg (hcosh_pos s).le, Real.rpow_neg hpos_lhs.le]
      exact inv_anti₀ (Real.rpow_pos_of_pos hpos_lhs _)
        (Real.rpow_le_rpow hpos_lhs.le hcosh_ge (div_pos hM hκ).le)
    have hrhs_eq : (Real.exp (κ * |s|) / 2) ^ (-(M₀ / κ)) = (2 : ℝ) ^ (M₀ / κ) * Real.exp (-M₀ * |s|) := by
      rw [Real.div_rpow (Real.exp_pos _).le two_pos.le, ← Real.exp_mul, Real.rpow_neg two_pos.le,
        div_inv_eq_mul, mul_comm]
      congr 2
      field_simp [ne_of_gt hκ]
    rwa [hrhs_eq] at hpow_le
  have hint_pos : Integrable (fun s : ℝ => (kaplanZeroModeProfile M₀ κ s) ^ 2) volume := by
    have hIoi : IntegrableOn (fun s : ℝ => Real.exp (-(2 * M₀) * |s|)) (Set.Ioi 0) volume :=
      (integrableOn_exp_mul_Ioi (by linarith : -(2 * M₀) < 0) 0).congr_fun
        (fun s hs => by rw [abs_of_pos hs]) measurableSet_Ioi
    have hIic : IntegrableOn (fun s : ℝ => Real.exp (-(2 * M₀) * |s|)) (Set.Iic 0) volume :=
      (integrableOn_exp_mul_Iic (by linarith : 0 < 2 * M₀) 0).congr_fun
        (fun s hs => by rw [abs_of_nonpos hs, mul_neg, neg_mul, neg_neg]) measurableSet_Iic
    have hexp_int : Integrable (fun s : ℝ => Real.exp (-(2 * M₀) * |s|)) volume := by
      rw [← integrableOn_univ, ← Set.Iic_union_Ioi (a := (0 : ℝ))]
      exact hIic.union hIoi
    have hdom : Integrable (fun s : ℝ => ((2 : ℝ) ^ (M₀ / κ)) ^ 2 * Real.exp (-(2 * M₀) * |s|)) volume :=
      hexp_int.const_mul _
    have hmeas : AEStronglyMeasurable (fun s : ℝ => (kaplanZeroModeProfile M₀ κ s) ^ 2) volume := by
      refine Continuous.aestronglyMeasurable ?_
      unfold kaplanZeroModeProfile
      have hne : ∀ s : ℝ, Real.cosh (κ * s) ≠ 0 := fun s => ne_of_gt (hcosh_pos s)
      exact ((Continuous.rpow_const (by fun_prop) (fun s => Or.inl (hne s))).pow 2)
    refine hdom.mono' hmeas (Filter.Eventually.of_forall fun s => ?_)
    rw [Real.norm_of_nonneg (sq_nonneg _)]
    have hle1 : (kaplanZeroModeProfile M₀ κ s) ^ 2 ≤
        ((2 : ℝ) ^ (M₀ / κ) * Real.exp (-M₀ * |s|)) ^ 2 :=
      pow_le_pow_left₀ (Real.rpow_pos_of_pos (hcosh_pos s) _).le (hloc s) 2
    have heq2 : ((2 : ℝ) ^ (M₀ / κ) * Real.exp (-M₀ * |s|)) ^ 2 =
        ((2 : ℝ) ^ (M₀ / κ)) ^ 2 * Real.exp (-(2 * M₀) * |s|) := by
      rw [mul_pow, ← Real.exp_nat_mul]; congr 2; push_cast; ring
    linarith
  have huniq_pos : ∀ φ_pos : ℝ → ℝ,
      (∀ s : ℝ, HasDerivAt φ_pos (-kaplanMass M₀ κ s * φ_pos s) s) →
      ∀ s : ℝ, φ_pos s = φ_pos 0 * kaplanZeroModeProfile M₀ κ s := by
    intro φ_pos hφ_pos s
    let g : ℝ → ℝ := fun u => φ_pos u * (Real.cosh (κ * u)) ^ (M₀ / κ)
    have hg_deriv : ∀ u : ℝ, HasDerivAt g 0 u := fun u => by
      have h := (hφ_pos u).mul (hderiv_cosh_pow u)
      refine h.congr_deriv ?_; ring
    have hg_const : g s = g 0 := is_const_of_deriv_eq_zero (fun u => (hg_deriv u).differentiableAt)
      (fun u => (hg_deriv u).deriv) s 0
    have hg0 : g 0 = φ_pos 0 := by simp [g]
    have h1 : φ_pos s * (Real.cosh (κ * s)) ^ (M₀ / κ) = φ_pos 0 := hg_const.trans hg0
    have hmul := congrArg (fun t => t * (Real.cosh (κ * s)) ^ (-(M₀ / κ))) h1
    rw [mul_assoc, ← Real.rpow_add (hcosh_pos s), add_neg_cancel, Real.rpow_zero, mul_one] at hmul
    exact hmul
  refine ⟨fun s => ⟨?_, Real.rpow_pos_of_pos (hcosh_pos s) _, hderiv_plus s, hloc s⟩,
    hint_pos, huniq_pos, ?_⟩
  · ext i; fin_cases i <;> simp [chiralΓ, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  · intro φ_neg hφ_neg
    let g : ℝ → ℝ := fun u => φ_neg u * kaplanZeroModeProfile M₀ κ u
    have hg_deriv : ∀ u : ℝ, HasDerivAt g 0 u := fun u => by
      have h := (hφ_neg u).mul (hderiv_plus u)
      refine h.congr_deriv ?_; ring
    have hformula : ∀ s : ℝ, φ_neg s = φ_neg 0 * (Real.cosh (κ * s)) ^ (M₀ / κ) := by
      intro s
      have hg_const : g s = g 0 := is_const_of_deriv_eq_zero (fun u => (hg_deriv u).differentiableAt)
        (fun u => (hg_deriv u).deriv) s 0
      have hg0 : g 0 = φ_neg 0 := by simp [g, kaplanZeroModeProfile]
      have h1 : φ_neg s * (Real.cosh (κ * s)) ^ (-(M₀ / κ)) = φ_neg 0 := hg_const.trans hg0
      have hmul := congrArg (fun t => t * (Real.cosh (κ * s)) ^ (M₀ / κ)) h1
      rw [mul_assoc, ← Real.rpow_add (hcosh_pos s), neg_add_cancel, Real.rpow_zero, mul_one] at hmul
      exact hmul
    have habs_le : ∀ s : ℝ, |φ_neg 0| ≤ |φ_neg s| := by
      intro s
      have hge1 : 1 ≤ (Real.cosh (κ * s)) ^ (M₀ / κ) :=
        Real.one_le_rpow (Real.one_le_cosh _) (div_pos hM hκ).le
      rw [hformula s, abs_mul, abs_of_pos (Real.rpow_pos_of_pos (hcosh_pos s) _)]
      nlinarith [abs_nonneg (φ_neg 0)]
    refine ⟨fun s => ⟨?_, hformula s, habs_le s⟩, fun hne => ?_⟩
    · ext i; fin_cases i <;> simp [chiralΓ, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
    · have hlow : ∀ s : ℝ, 0 ≤ s →
          |φ_neg 0| * (2 : ℝ) ^ (-(M₀ / κ)) * Real.exp (M₀ * s) ≤ |φ_neg s| := by
        intro s _hs
        rw [hformula s, abs_mul, abs_of_pos (Real.rpow_pos_of_pos (hcosh_pos s) _)]
        have hcosh_ge : Real.exp (κ * s) / 2 ≤ Real.cosh (κ * s) := by
          rw [Real.cosh_eq]; linarith [Real.exp_pos (-(κ * s))]
        have hpow_ge : (Real.exp (κ * s) / 2) ^ (M₀ / κ) ≤ (Real.cosh (κ * s)) ^ (M₀ / κ) :=
          Real.rpow_le_rpow (div_pos (Real.exp_pos _) two_pos).le hcosh_ge (div_pos hM hκ).le
        have heq : (Real.exp (κ * s) / 2) ^ (M₀ / κ) = (2 : ℝ) ^ (-(M₀ / κ)) * Real.exp (M₀ * s) := by
          rw [Real.div_rpow (Real.exp_pos _).le two_pos.le, ← Real.exp_mul, Real.rpow_neg two_pos.le,
            div_eq_mul_inv, mul_comm]
          congr 2; field_simp [ne_of_gt hκ]
        rw [heq] at hpow_ge
        have hpos0 : 0 ≤ |φ_neg 0| := abs_nonneg _
        nlinarith [mul_le_mul_of_nonneg_left hpow_ge hpos0]
      have htop : Filter.Tendsto (fun s => |φ_neg s|) Filter.atTop Filter.atTop := by
        have htend : Filter.Tendsto (fun s => |φ_neg 0| * (2 : ℝ) ^ (-(M₀ / κ)) * Real.exp (M₀ * s))
            Filter.atTop Filter.atTop := by
          have hc : 0 < |φ_neg 0| * (2 : ℝ) ^ (-(M₀ / κ)) :=
            mul_pos (abs_pos.mpr hne) (Real.rpow_pos_of_pos two_pos _)
          have hexp : Filter.Tendsto (fun s : ℝ => Real.exp (M₀ * s)) Filter.atTop Filter.atTop :=
            Real.tendsto_exp_atTop.comp (Filter.Tendsto.const_mul_atTop hM Filter.tendsto_id)
          exact Filter.Tendsto.const_mul_atTop hc hexp
        refine Filter.tendsto_atTop_mono' Filter.atTop ?_ htend
        filter_upwards [Filter.eventually_ge_atTop (0 : ℝ)] with s hs
        exact hlow s hs
      have hbot : Filter.Tendsto (fun s => |φ_neg s|) Filter.atBot Filter.atTop := by
        have heven : ∀ s : ℝ, |φ_neg (-s)| = |φ_neg s| := fun s => by
          rw [hformula (-s), hformula s, mul_neg, Real.cosh_neg]
        simpa only [Function.comp_def, heven] using htop.comp Filter.tendsto_neg_atBot_atTop
      have hnot_int : ¬ Integrable (fun s : ℝ => (φ_neg s) ^ 2) volume := by
        intro hint
        have hconst : Integrable (fun _ : ℝ => (φ_neg 0) ^ 2) volume := by
          refine hint.mono' aestronglyMeasurable_const (Filter.Eventually.of_forall fun s => ?_)
          rw [Real.norm_of_nonneg (sq_nonneg _)]
          exact sq_le_sq.mpr (habs_le s)
        rcases (MeasureTheory.integrable_const_iff).mp hconst with h0 | hfin
        · exact (pow_ne_zero 2 hne) h0
        · exact hfin.measure_univ_lt_top.ne Real.volume_univ
      exact ⟨htop, hbot, hnot_int⟩

/-- **Master Packaged Theorem 2 (Module 41 — Massive Bipartite `±E` No-Go, Furry `C`-Parity,
3D Diamond `X`-Point Semi-Dirac Valleys, Ginsparg–Wilson & Kaplan Domain-Wall Chiral Fermion):** -/
theorem bipartite_chiral_furry_xpoint_and_kaplan_domain_wall :
    -- (2a) LT-176C massive bipartite ±E spectral pairing no-go + explicit nontrivial witness
    ((∀ {n : ℕ} (m : ℝ) (F : Matrix (Fin n) (Fin n) ℂ),
      (massiveBipartiteH m F).IsHermitian ∧
      massiveBipartiteH m F * massiveBipartiteH m F =
        Matrix.fromBlocks (((m ^ 2 : ℝ) : ℂ) • 1 + F * Fᴴ) 0 0 (((m ^ 2 : ℝ) : ℂ) • 1 + Fᴴ * F) ∧
      (∀ (E : ℝ) (ψ : Fin n ⊕ Fin n → ℂ),
        massiveBipartiteH m F *ᵥ ψ = (E : ℂ) • ψ →
        let ψA : Fin n → ℂ := fun i => ψ (Sum.inl i)
        let ψB : Fin n → ℂ := fun i => ψ (Sum.inr i)
        let φ : Fin n ⊕ Fin n → ℂ := Sum.elim (F *ᵥ ψB) (-(Fᴴ *ᵥ ψA))
        massiveBipartiteH m F *ᵥ φ = ((-E : ℝ) : ℂ) • φ ∧
        dotProduct (star φ) φ = (((E ^ 2 - m ^ 2 : ℝ) : ℂ)) * dotProduct (star ψ) ψ ∧
        (ψ ≠ 0 → E ^ 2 ≠ m ^ 2 → φ ≠ 0))) ∧
     (let F : Matrix (Fin 1) (Fin 1) ℂ := !![(4 : ℂ)]
      let ψ : Fin 1 ⊕ Fin 1 → ℂ := Sum.elim ![(2 : ℂ)] ![(1 : ℂ)]
      let φ : Fin 1 ⊕ Fin 1 → ℂ := Sum.elim (F *ᵥ (fun i => ψ (Sum.inr i))) (-(Fᴴ *ᵥ (fun i => ψ (Sum.inl i))))
      massiveBipartiteH 3 F *ᵥ ψ = (5 : ℂ) • ψ ∧
      ψ ≠ 0 ∧ φ ≠ 0 ∧
      massiveBipartiteH 3 F *ᵥ φ = ((-5 : ℝ) : ℂ) • φ ∧
      dotProduct (star φ) φ = 80)) ∧
    -- (2b) LT-71 Furry C-parity odd-correlator vanishing + cosine-phase odd/even witness
    ((∀ {Ω : Type} [Fintype Ω] (C : Ω → Ω), (∀ ω, C (C ω) = ω) →
        ∀ (W A M : Ω → ℝ), (∀ ω, W (C ω) = W ω) → (∀ ω, A (C ω) = -A ω) → (∀ ω, M (C ω) = M ω) →
        ∀ k : ℕ, ∑ ω : Ω, W ω * A ω ^ (2 * k + 1) * M ω = 0) ∧
     (∀ (K φ : ℝ) (k : ℕ),
        (∑ b : Bool, Real.exp (K * Real.cos (if b then φ else -φ)) *
          (Real.sin (if b then φ else -φ)) ^ (2 * k + 1) = 0) ∧
        (0 < ∑ b : Bool, Real.exp (K * Real.cos (if b then π / 2 else -(π / 2))) *
          (Real.sin (if b then π / 2 else -(π / 2))) ^ 2))) ∧
    -- (2c) LT-100 3D diamond X-point semi-Dirac valleys & C₃ symmetry
    ((∀ v : Fin 3, diamondStructFactor 1 (diamondXValley v) = 0) ∧
     (diamondXValley 0 ≠ diamondXValley 1 ∧ diamondXValley 1 ≠ diamondXValley 2 ∧
      diamondXValley 2 ≠ diamondXValley 0) ∧
     (∀ k : Fin 3 → ℝ, diamondStructFactor 1 (cyclicPerm3 k) = diamondStructFactor 1 k) ∧
     (∀ q : Fin 3 → ℝ,
       diamondStructFactor 1 (fun μ => diamondXValley 0 μ + q μ) =
         ⟨-4 * Real.sin (q 0) * Real.cos (q 1) * Real.cos (q 2),
          -4 * Real.cos (q 0) * Real.sin (q 1) * Real.sin (q 2)⟩)) ∧
    -- (2d) Ginsparg–Wilson modified chirality (γ₅-Hermitian 2×2 overlap witness breaking naive chirality)
    --      + 1D Kaplan unique L² unpaired chiral zero mode vs two-sided divergent non-L² partner
    ((∀ {n : ℕ} (a : ℂ) (D γ₅ : Matrix (Fin n) (Fin n) ℂ),
        γ₅ * γ₅ = 1 → D * γ₅ + γ₅ * D = a • (D * γ₅ * D) →
        let γhat := γ₅ * (1 - a • D)
        D * γhat + γ₅ * D = 0 ∧ γhat * γhat = 1) ∧
     (chiralΓ * chiralΓ = 1 ∧
      ∀ (a θ : ℝ), a ≠ 0 →
        let D : Matrix (Fin 2) (Fin 2) ℂ :=
          ((1 / a : ℝ) : ℂ) • (1 - (Real.cos θ : ℂ) • 1 - (Complex.I * (Real.sin θ : ℂ)) • σy)
        (Real.cos θ ≠ 1 → D ≠ 0) ∧
        (Real.cos θ ≠ 1 → D * chiralΓ + chiralΓ * D ≠ 0) ∧
        chiralΓ * D * chiralΓ = Dᴴ ∧
        D * chiralΓ + chiralΓ * D = (a : ℂ) • (D * chiralΓ * D)) ∧
     (∀ (M₀ κ : ℝ), 0 < M₀ → 0 < κ →
        (∀ s : ℝ,
          chiralΓ *ᵥ (![(kaplanZeroModeProfile M₀ κ s : ℂ), 0]) =
            ![(kaplanZeroModeProfile M₀ κ s : ℂ), 0] ∧
          0 < kaplanZeroModeProfile M₀ κ s ∧
          HasDerivAt (kaplanZeroModeProfile M₀ κ)
            (-kaplanMass M₀ κ s * kaplanZeroModeProfile M₀ κ s) s ∧
          kaplanZeroModeProfile M₀ κ s ≤ (2 : ℝ) ^ (M₀ / κ) * Real.exp (-M₀ * |s|)) ∧
        Integrable (fun s : ℝ => (kaplanZeroModeProfile M₀ κ s) ^ 2) volume ∧
        (∀ φ_pos : ℝ → ℝ, (∀ s : ℝ, HasDerivAt φ_pos (-kaplanMass M₀ κ s * φ_pos s) s) →
          ∀ s : ℝ, φ_pos s = φ_pos 0 * kaplanZeroModeProfile M₀ κ s) ∧
        (∀ φ_neg : ℝ → ℝ, (∀ s : ℝ, HasDerivAt φ_neg (kaplanMass M₀ κ s * φ_neg s) s) →
          (∀ s : ℝ,
            chiralΓ *ᵥ (![0, (φ_neg s : ℂ)]) = -(![0, (φ_neg s : ℂ)]) ∧
            φ_neg s = φ_neg 0 * (Real.cosh (κ * s)) ^ (M₀ / κ) ∧
            |φ_neg 0| ≤ |φ_neg s|) ∧
          (φ_neg 0 ≠ 0 →
            Filter.Tendsto (fun s => |φ_neg s|) Filter.atTop Filter.atTop ∧
            Filter.Tendsto (fun s => |φ_neg s|) Filter.atBot Filter.atTop ∧
            ¬ Integrable (fun s : ℝ => (φ_neg s) ^ 2) volume)))) :=
  ⟨⟨fun m F => massive_bipartite_pm_E_pairing m F, massive_bipartite_nontrivial_witness⟩,
   ⟨fun C hC W A M hW hA hM k => furry_c_parity_odd_correlator_zero C hC W A M hW hA hM k,
    furry_cosine_phase_witness⟩,
   diamond_xpoint_semi_dirac_and_three_valleys,
   ⟨ginsparg_wilson_modified_chirality_and_witness.1,
    ginsparg_wilson_modified_chirality_and_witness.2,
    kaplan_domain_wall_unpaired_chiral_zero_mode⟩⟩

end ChiralObstructionsAndDomainWall

/-! ## Part 3: `SU(4) → SU(3)_c × U(1)_{B-L}` Branching, SM Hypercharge Uniqueness & Jarlskog `N_gen ≥ 3` -/

section Su4BranchingAnomaliesAndJarlskog

/-- Exact linear `[111]` `B - L` charge functional `Q_{B-L}(v) = -(4 / 3) (v · δ̃_0)` on `ℝ³`. -/
def tetrahedralBLProj (v : Fin 3 → ℝ) : ℝ :=
  -(4 / 3 : ℝ) * ∑ μ : Fin 3, v μ * normDiamondBond 0 μ

/-- Exact `B - L` charge extracted from the `[111]` projection of the 4 normalized diamond weights
`normDiamondBond a`: `tetrahedralBLCharge a = tetrahedralBLProj (normDiamondBond a)` gives `-1` for
lepton (`a = 0`) and `+1/3` for the 3 quark colors (`a = 1, 2, 3`)! -/
def tetrahedralBLCharge (a : Fin 4) : ℝ :=
  tetrahedralBLProj (normDiamondBond a)

/-- Exact `2 × 2` Cartan matrix of `A₂ = SU(3)_c`: `!![2, -1; -1, 2]`. -/
def cartanMatrixA2 : Matrix (Fin 2) (Fin 2) ℝ := !![2, -1; -1, 2]

/-- **`A₃ = SU(4) → SU(3)_c × U(1)_{B-L}` Exact `[111]` Tetrahedral Root Branching:**
Directly on Module 35's `normDiamondBond` and Module 29B's `diamondFccPair : Fin 6 → Fin 4 × Fin 4`:
1. `B - L` charges equal `-1` on apex `a = 0` and `+1/3` on basal colors `a = 1, 2, 3`, summing to `0`;
2. Exact split of the 6 positive `A₃` root pairs `diamondFccPair`:
   - For the 3 color `A₂ = SU(3)_c` pairs `p ∈ {3, 4, 5}`, the root `δ̃_{p.1} - δ̃_{p.2}` is
     strictly orthogonal to `[111]` (`tetrahedralBLProj = 0`), and the simple color roots
     `β₁ = δ̃₂ - δ̃₁, β₂ = δ̃₃ - δ̃₂` have exact `A₂` Cartan Gram matrix `!![2, -1; -1, 2]` (`det = 3`);
   - For the 3 broken leptoquark coset pairs `p ∈ {0, 1, 2}` (`p.1 = 0, p.2 ∈ {1, 2, 3}`),
     `tetrahedralBLProj (δ̃_{p.1} - δ̃_{p.2}) = tetrahedralBLProj (δ̃₀ - δ̃_a) = -4 / 3` and
     `tetrahedralBLProj (δ̃_{p.2} - δ̃_{p.1}) = tetrahedralBLProj (δ̃_a - δ̃₀) = +4 / 3`! -/
theorem su4_to_su3_u1_tetrahedral_branching :
    tetrahedralBLCharge 0 = -1 ∧
    (∀ a : Fin 4, a ≠ 0 → tetrahedralBLCharge a = 1 / 3) ∧
    (∑ a : Fin 4, tetrahedralBLCharge a = 0) ∧
    (∀ p : Fin 6, 3 ≤ p.1 →
      tetrahedralBLProj (fun μ => normDiamondBond (diamondFccPair p).1 μ -
        normDiamondBond (diamondFccPair p).2 μ) = 0) ∧
    (∀ p : Fin 6, p.1 < 3 →
      tetrahedralBLProj (fun μ => normDiamondBond (diamondFccPair p).1 μ -
        normDiamondBond (diamondFccPair p).2 μ) = -(4 / 3 : ℝ) ∧
      tetrahedralBLProj (fun μ => normDiamondBond (diamondFccPair p).2 μ -
        normDiamondBond (diamondFccPair p).1 μ) = 4 / 3) ∧
    (let β : Fin 2 → Fin 3 → ℝ := fun i μ =>
       match i with
       | 0 => normDiamondBond 2 μ - normDiamondBond 1 μ
       | 1 => normDiamondBond 3 μ - normDiamondBond 2 μ
     Matrix.of (fun i j => ∑ μ : Fin 3, β i μ * β j μ) = cartanMatrixA2 ∧
     cartanMatrixA2.det = 3) := by
  have hbl : tetrahedralBLCharge 0 = -1 ∧ ∀ a : Fin 4, a ≠ 0 → tetrahedralBLCharge a = 1 / 3 := by
    constructor
    · simp [tetrahedralBLCharge, tetrahedralBLProj, normDiamondBond, diamondBondVec, δ,
        Fin.sum_univ_three]; norm_num
    · intro a ha
      fin_cases a
      · exact absurd rfl ha
      · simp [tetrahedralBLCharge, tetrahedralBLProj, normDiamondBond, diamondBondVec, δ,
          Fin.sum_univ_three]; norm_num
      · simp [tetrahedralBLCharge, tetrahedralBLProj, normDiamondBond, diamondBondVec, δ,
          Fin.sum_univ_three]; norm_num
      · simp [tetrahedralBLCharge, tetrahedralBLProj, normDiamondBond, diamondBondVec, δ,
          Fin.sum_univ_three]; norm_num
  refine ⟨hbl.1, hbl.2, ?_, ?_, ?_, ⟨?_, ?_⟩⟩
  · simp [Fin.sum_univ_four, hbl.1, hbl.2 1 (by decide), hbl.2 2 (by decide), hbl.2 3 (by decide)]
    norm_num
  · intro p hp
    fin_cases p
    · dsimp at hp; omega
    · dsimp at hp; omega
    · dsimp at hp; omega
    · simp [tetrahedralBLProj, diamondFccPair, normDiamondBond, diamondBondVec, δ, Fin.sum_univ_three]; norm_num
    · simp [tetrahedralBLProj, diamondFccPair, normDiamondBond, diamondBondVec, δ, Fin.sum_univ_three]; norm_num
    · simp [tetrahedralBLProj, diamondFccPair, normDiamondBond, diamondBondVec, δ, Fin.sum_univ_three]; norm_num
  · intro p hp
    fin_cases p
    · constructor <;> (simp [tetrahedralBLProj, diamondFccPair, normDiamondBond, diamondBondVec, δ,
        Fin.sum_univ_three]; norm_num)
    · constructor <;> (simp [tetrahedralBLProj, diamondFccPair, normDiamondBond, diamondBondVec, δ,
        Fin.sum_univ_three]; norm_num)
    · constructor <;> (simp [tetrahedralBLProj, diamondFccPair, normDiamondBond, diamondBondVec, δ,
        Fin.sum_univ_three]; norm_num)
    · dsimp at hp; omega
    · dsimp at hp; omega
    · dsimp at hp; omega
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [cartanMatrixA2, normDiamondBond, diamondBondVec, δ, Fin.sum_univ_three] <;> norm_num
  · simp [cartanMatrixA2, Matrix.det_fin_two]; norm_num

/-- Predicate for the 4 exact minimal 5-multiplet 1-generation Standard Model gauge + gravitational
chiral anomaly cancellation equations on left-handed Weyl hypercharges `(y_Q, y_u, y_d, y_L, y_e)`
(without a sterile right-handed neutrino `ν_R^c`). -/
def SmChiralAnomalyFree (y_Q y_u y_d y_L y_e : ℝ) : Prop :=
  (2 * y_Q + y_u + y_d = 0) ∧
  (3 * y_Q + y_L = 0) ∧
  (6 * y_Q + 3 * y_u + 3 * y_d + 2 * y_L + y_e = 0) ∧
  (6 * y_Q ^ 3 + 3 * y_u ^ 3 + 3 * y_d ^ 3 + 2 * y_L ^ 3 + y_e ^ 3 = 0)

/-- **Exact Minimal 5-Multiplet 1-Generation SM Chiral Anomaly Cancellation & Hypercharge Uniqueness:**
For left-handed Weyl hypercharges `(y_Q, y_u, y_d, y_L, y_e)` (minimal 5-multiplet SM without a
sterile right-handed neutrino `ν_R^c`):
1. Canonical SM hypercharges `(1/6, -2/3, 1/3, -1/2, 1)` satisfy `SmChiralAnomalyFree` alongside
   the arithmetic Witten `SU(2)_L` doublet-count parity check `(3 + 1) % 2 = 0`;
2. **Complete Algebraic Uniqueness & Derived Charge Neutrality:** For EVERY real solution of
   `SmChiralAnomalyFree`:
   - `y_L = -3 y_Q`, `y_e = 6 y_Q`, `y_u + y_d = -2 y_Q`,
   - **Derived proton–electron electric charge neutrality** directly from `3 y_Q + y_L = 0` under
     `Q = T₃ + Y`: `2 * (1/2 + y_Q) + (-1/2 + y_Q) + (-1/2 + y_L) = 0`,
   - Whenever `y_Q ≠ 0`, via the factored cubic `-18 y_Q (y_u + 4 y_Q)(y_u - 2 y_Q) = 0`, EITHER
     `(y_u, y_d) = (-4 y_Q, 2 y_Q)` OR `(y_u, y_d) = (2 y_Q, -4 y_Q)` — and at `y_Q = 1/6, y_u = -4 y_Q`,
     vector-like EM matching `Q(u_L) = -y_u = 2/3, Q(d_L) = -y_d = -1/3, Q(e_L) = -y_e = -1, Q(ν_L) = 0`! -/
theorem sm_chiral_anomaly_hypercharge_uniqueness :
    SmChiralAnomalyFree (1 / 6) (-2 / 3) (1 / 3) (-1 / 2) 1 ∧
    ((3 + 1) % 2 = 0) ∧
    (∀ y_Q y_u y_d y_L y_e : ℝ, SmChiralAnomalyFree y_Q y_u y_d y_L y_e →
      y_L = -3 * y_Q ∧ y_e = 6 * y_Q ∧ y_u + y_d = -2 * y_Q ∧
      2 * (1 / 2 + y_Q) + (-1 / 2 + y_Q) + (-1 / 2 + y_L) = 0 ∧
      (y_Q ≠ 0 →
        (y_u = -4 * y_Q ∧ y_d = 2 * y_Q) ∨ (y_u = 2 * y_Q ∧ y_d = -4 * y_Q)) ∧
      (y_Q = 1 / 6 → y_u = -4 * y_Q →
        1 / 2 + y_Q = -y_u ∧ -y_u = 2 / 3 ∧
        -1 / 2 + y_Q = -y_d ∧ -y_d = -1 / 3 ∧
        -1 / 2 + y_L = -y_e ∧ -y_e = -1 ∧
        1 / 2 + y_L = 0)) := by
  refine ⟨⟨by norm_num, by norm_num, by norm_num, by norm_num⟩, by decide, ?_⟩
  intro y_Q y_u y_d y_L y_e ⟨h331, h221, hgrav, h111⟩
  have hyL : y_L = -3 * y_Q := by linarith
  have hyd : y_d = -2 * y_Q - y_u := by linarith
  have hye : y_e = 6 * y_Q := by linarith
  have hneut : 2 * (1 / 2 + y_Q) + (-1 / 2 + y_Q) + (-1 / 2 + y_L) = 0 := by linarith
  refine ⟨hyL, hye, by linarith, hneut, ?_, ?_⟩
  · intro hQ
    have hfact : -18 * y_Q * (y_u + 4 * y_Q) * (y_u - 2 * y_Q) = 0 := by
      have hsub := h111
      rw [hyL, hyd, hye] at hsub
      linear_combination hsub
    have hprod : (y_u + 4 * y_Q) * (y_u - 2 * y_Q) = 0 := by
      have h18 : -18 * y_Q ≠ 0 := mul_ne_zero (by norm_num) hQ
      rcases mul_eq_zero.mp (show (-18 * y_Q) * ((y_u + 4 * y_Q) * (y_u - 2 * y_Q)) = 0 by
        linear_combination hfact) with hbad | hok
      · exact absurd hbad h18
      · exact hok
    rcases mul_eq_zero.mp hprod with h1 | h2
    · left; exact ⟨by linarith, by linarith⟩
    · right; exact ⟨by linarith, by linarith⟩
  · intro hQ6 hu
    exact ⟨by linarith, by linarith, by linarith, by linarith, by linarith, by linarith, by linarith⟩

/-- Physical CP-violating phase count `n_CP(N) = (N - 1)(N - 2) / 2` in an `N × N` unitary mixing matrix. -/
def kmPhaseCount (N : ℕ) : ℕ := (N - 1) * (N - 2) / 2

/-- Jarlskog rephasing-invariant quartic CP-violation measure `J(V) = Im (V₀₀ V₁₁ V₀₁* V₁₀*)`. -/
def jarlskog {N : ℕ} (hN : 2 ≤ N) (V : Matrix (Fin N) (Fin N) ℂ) : ℝ :=
  (V ⟨0, by omega⟩ ⟨0, by omega⟩ * V ⟨1, by omega⟩ ⟨1, by omega⟩ *
   star (V ⟨0, by omega⟩ ⟨1, by omega⟩) * star (V ⟨1, by omega⟩ ⟨0, by omega⟩)).im

/-- Exact rephasing invariance of the Jarlskog invariant under arbitrary diagonal phase matrices
`D_L * V * D_R` (`‖d_L i‖ = 1, ‖d_R j‖ = 1`). -/
theorem jarlskog_rephasing_invariant {N : ℕ} (hN : 2 ≤ N)
    (V : Matrix (Fin N) (Fin N) ℂ) (dL dR : Fin N → ℂ)
    (hdL : ∀ i, dL i * star (dL i) = 1) (hdR : ∀ j, dR j * star (dR j) = 1) :
    jarlskog hN (Matrix.diagonal dL * V * Matrix.diagonal dR) = jarlskog hN V := by
  unfold jarlskog
  congr 1
  simp only [Matrix.diagonal_mul, Matrix.mul_diagonal, star_mul']
  set i0 : Fin N := ⟨0, by omega⟩
  set i1 : Fin N := ⟨1, by omega⟩
  calc dL i0 * V i0 i0 * dR i0 * (dL i1 * V i1 i1 * dR i1) *
        (star (dL i0) * star (V i0 i1) * star (dR i1)) *
        (star (dL i1) * star (V i1 i0) * star (dR i0))
      = (dL i0 * star (dL i0)) * (dL i1 * star (dL i1)) *
        (dR i0 * star (dR i0)) * (dR i1 * star (dR i1)) *
        (V i0 i0 * V i1 i1 * star (V i0 i1) * star (V i1 i0)) := by ring
    _ = V i0 i0 * V i1 i1 * star (V i0 i1) * star (V i1 i0) := by
        rw [hdL i0, hdL i1, hdR i0, hdR i1]; ring

/-- **Explicit `N = 2` Zero-CP-Violation Theorem:**
For EVERY `2 × 2` unitary matrix `U ∈ U(2)`, its Jarlskog invariant vanishes IDENTICALLY
(`jarlskog (by omega) U.1 = 0`), proving 2 generations CANNOT support CKM CP violation! -/
theorem unitary2_jarlskog_eq_zero (U : Matrix.unitaryGroup (Fin 2) ℂ) :
    jarlskog (by omega) U.1 = 0 := by
  -- From `U * Uᴴ = 1`, row 0 and row 1 are orthogonal: `U₀₀ U₁₀* + U₀₁ U₁₁* = 0`,
  -- hence `U₀₀ U₁₁ U₀₁* U₁₀* = (U₀₀ U₁₀*) (U₁₁ U₀₁*) = - (U₀₁ U₁₁*) (U₁₁ U₀₁*) = -|U₀₁|² |U₁₁|² ∈ ℝ`!
  have hunit : U.1 * U.1ᴴ = 1 := Matrix.mem_unitaryGroup_iff.mp U.2
  have h01 : U.1 0 0 * star (U.1 1 0) + U.1 0 1 * star (U.1 1 1) = 0 := by
    have h := congrFun (congrFun hunit 0) 1
    simpa [Matrix.mul_apply, Matrix.conjTranspose_apply, Fin.sum_univ_two] using h
  have hsub : U.1 0 0 * star (U.1 1 0) = -(U.1 0 1 * star (U.1 1 1)) := by linear_combination h01
  unfold jarlskog
  have hprod : U.1 0 0 * U.1 1 1 * star (U.1 0 1) * star (U.1 1 0) =
      -(((Complex.normSq (U.1 0 1) * Complex.normSq (U.1 1 1) : ℝ) : ℂ)) := by
    calc U.1 0 0 * U.1 1 1 * star (U.1 0 1) * star (U.1 1 0)
        = (U.1 0 0 * star (U.1 1 0)) * (U.1 1 1 * star (U.1 0 1)) := by ring
      _ = -(U.1 0 1 * star (U.1 1 1)) * (U.1 1 1 * star (U.1 0 1)) := by rw [hsub]
      _ = -((U.1 0 1 * star (U.1 0 1)) * (U.1 1 1 * star (U.1 1 1))) := by ring
      _ = -(((Complex.normSq (U.1 0 1) * Complex.normSq (U.1 1 1) : ℝ) : ℂ)) := by
          rw [Complex.star_def, Complex.mul_conj, Complex.mul_conj, Complex.ofReal_mul]
  change (U.1 0 0 * U.1 1 1 * star (U.1 0 1) * star (U.1 1 0)).im = 0
  rw [hprod, Complex.neg_im, Complex.ofReal_im, neg_zero]

/-- Explicit `3 × 3` unitary DFT CKM CP-violation witness `F₃(j, k) = (1/√3) ω^{jk}` with
`ω = (-1 + i√3)/2`: unitary (`F₃ F₃ᴴ = 1`) with strictly nonzero Jarlskog invariant
`J(F₃) = Im(ω / 9) = √3 / 18 ≠ 0`! -/
def omega3 : ℂ := ⟨-(1 / 2 : ℝ), Real.sqrt 3 / 2⟩

def dft3Matrix : Matrix (Fin 3) (Fin 3) ℂ :=
  ((1 / Real.sqrt 3 : ℝ) : ℂ) •
    !![1, 1, 1;
       1, omega3, omega3 * omega3;
       1, omega3 * omega3, omega3]

theorem dft3_unitary_and_nonzero_jarlskog :
    dft3Matrix ∈ Matrix.unitaryGroup (Fin 3) ℂ ∧
    jarlskog (by omega) dft3Matrix = Real.sqrt 3 / 18 ∧
    jarlskog (by omega) dft3Matrix ≠ 0 := by
  have hsq3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hsqrt3_ne : Real.sqrt 3 ≠ 0 := Real.sqrt_ne_zero'.mpr (by norm_num)
  have hinv3 : ((1 / Real.sqrt 3 : ℝ) : ℂ) * ((1 / Real.sqrt 3 : ℝ) : ℂ) = ((1 / 3 : ℝ) : ℂ) := by
    rw [← Complex.ofReal_mul]; congr 1; field_simp [hsqrt3_ne]; rw [hsq3]
  have hω_sq : omega3 * omega3 = ⟨-(1 / 2 : ℝ), -(Real.sqrt 3 / 2)⟩ := by
    apply Complex.ext <;> simp [omega3] <;> nlinarith [hsq3]
  have hω_conj : (starRingEnd ℂ) omega3 = omega3 * omega3 := by
    rw [hω_sq]; apply Complex.ext <;> simp [omega3]
  have hω_cube : omega3 * (omega3 * omega3) = 1 := by
    rw [hω_sq]; apply Complex.ext <;> simp [omega3] <;> nlinarith [hsq3]
  have hω_sum : 1 + omega3 + omega3 * omega3 = 0 := by
    rw [hω_sq]
    apply Complex.ext
    · simp [omega3]; ring
    · simp [omega3]
  have hω4 : omega3 * omega3 * (omega3 * omega3) = omega3 := by
    calc omega3 * omega3 * (omega3 * omega3) = (omega3 * (omega3 * omega3)) * omega3 := by ring
      _ = omega3 := by rw [hω_cube, one_mul]
  have hunit : dft3Matrix * dft3Matrixᴴ = 1 := by
    unfold dft3Matrix
    rw [Matrix.conjTranspose_smul, Matrix.smul_mul, Matrix.mul_smul, smul_smul]
    have hstar_s : star ((1 / Real.sqrt 3 : ℝ) : ℂ) = ((1 / Real.sqrt 3 : ℝ) : ℂ) := by simp
    rw [hstar_s, hinv3]
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [Matrix.conjTranspose_apply, Matrix.vecMul, dotProduct, Fin.sum_univ_three, hω_conj]
    · norm_num
    · linear_combination hω_sum + hω4
    · linear_combination hω_sum + hω4
    · linear_combination hω_sum
    · linear_combination (1 / 3 : ℂ) * hω_cube + (1 / 3 : ℂ) * omega3 * omega3 * hω4 +
        (1 / 3 : ℂ) * hω_cube
    · linear_combination hω_sum + omega3 * hω4 + omega3 * hω_cube
    · linear_combination hω_sum
    · linear_combination hω_sum + omega3 * hω_cube + omega3 * hω4
    · linear_combination (1 / 3 : ℂ) * omega3 * omega3 * hω4 + (1 / 3 : ℂ) * hω_cube +
        (1 / 3 : ℂ) * hω_cube
  have hmem : dft3Matrix ∈ Matrix.unitaryGroup (Fin 3) ℂ :=
    Matrix.mem_unitaryGroup_iff.mpr hunit
  have hJ : jarlskog (by omega) dft3Matrix = Real.sqrt 3 / 18 := by
    unfold jarlskog dft3Matrix
    have hstar_s : star ((1 / Real.sqrt 3 : ℝ) : ℂ) = ((1 / Real.sqrt 3 : ℝ) : ℂ) := by simp
    change (((1 / Real.sqrt 3 : ℝ) : ℂ) * 1 * (((1 / Real.sqrt 3 : ℝ) : ℂ) * omega3) *
      star (((1 / Real.sqrt 3 : ℝ) : ℂ) * 1) * star (((1 / Real.sqrt 3 : ℝ) : ℂ) * 1)).im = Real.sqrt 3 / 18
    simp only [mul_one, hstar_s]
    have h4 : ((1 / Real.sqrt 3 : ℝ) : ℂ) * (((1 / Real.sqrt 3 : ℝ) : ℂ) * omega3) *
        ((1 / Real.sqrt 3 : ℝ) : ℂ) * ((1 / Real.sqrt 3 : ℝ) : ℂ) =
        (((1 / 9 : ℝ) : ℂ)) * omega3 := by
      calc ((1 / Real.sqrt 3 : ℝ) : ℂ) * (((1 / Real.sqrt 3 : ℝ) : ℂ) * omega3) *
            ((1 / Real.sqrt 3 : ℝ) : ℂ) * ((1 / Real.sqrt 3 : ℝ) : ℂ)
          = (((1 / Real.sqrt 3 : ℝ) : ℂ) * ((1 / Real.sqrt 3 : ℝ) : ℂ)) *
            (((1 / Real.sqrt 3 : ℝ) : ℂ) * ((1 / Real.sqrt 3 : ℝ) : ℂ)) * omega3 := by ring
        _ = ((1 / 3 : ℝ) : ℂ) * ((1 / 3 : ℝ) : ℂ) * omega3 := by rw [hinv3]
        _ = ((1 / 9 : ℝ) : ℂ) * omega3 := by push_cast; ring
    rw [h4, Complex.im_ofReal_mul]
    simp [omega3]; ring
  have hJne : jarlskog (by omega) dft3Matrix ≠ 0 := by
    rw [hJ]; exact div_ne_zero hsqrt3_ne (by norm_num)
  exact ⟨hmem, hJ, hJne⟩

/-- Exact Kobayashi–Maskawa phase-counting identity `N² - N(N-1)/2 - (2N - 1) = (N - 1)(N - 2)/2`
and exact values `n_CP(1) = 0, n_CP(2) = 0, n_CP(3) = 1`. -/
lemma km_phase_count_identity :
    (∀ N : ℕ, 1 ≤ N → 2 * N ^ 2 = N * (N - 1) + 2 * (2 * N - 1) + (N - 1) * (N - 2)) ∧
    kmPhaseCount 1 = 0 ∧ kmPhaseCount 2 = 0 ∧ kmPhaseCount 3 = 1 := by
  refine ⟨?_, by decide, by decide, by decide⟩
  intro N hN
  rcases N with _ | m
  · omega
  · cases m with
    | zero => norm_num
    | succ k =>
      have h1 : k + 1 + 1 - 1 = k + 1 := by omega
      have h2 : k + 1 + 1 - 2 = k := by omega
      have h3 : 2 * (k + 1 + 1) - 1 = 2 * k + 3 := by omega
      rw [h1, h2, h3]; ring

/-- Direct CP-phase irremovability corollary: NO diagonal unitary rephasing can transform
`dft3Matrix` into an entrywise-real matrix (since any entrywise-real matrix has `jarlskog = 0`,
whereas `jarlskog dft3Matrix = √3 / 18 ≠ 0`). -/
lemma dft3Matrix_not_rephasable_to_real (dL dR : Fin 3 → ℂ)
    (hdL : ∀ i, dL i * star (dL i) = 1) (hdR : ∀ j, dR j * star (dR j) = 1) :
    ¬ (∀ i j : Fin 3, ((Matrix.diagonal dL * dft3Matrix * Matrix.diagonal dR) i j).im = 0) := by
  intro hreal
  have h0 : jarlskog (by omega) (Matrix.diagonal dL * dft3Matrix * Matrix.diagonal dR) = 0 := by
    unfold jarlskog
    set M := Matrix.diagonal dL * dft3Matrix * Matrix.diagonal dR
    have hm : ∀ i j : Fin 3, M i j = ((M i j).re : ℂ) := fun i j =>
      Complex.ext rfl (by simp [hreal i j])
    change (M 0 0 * M 1 1 * star (M 0 1) * star (M 1 0)).im = 0
    rw [hm 0 0, hm 1 1, hm 0 1, hm 1 0]
    simp only [Complex.star_def, Complex.conj_ofReal, ← Complex.ofReal_mul, Complex.ofReal_im]
  rw [jarlskog_rephasing_invariant (by omega) dft3Matrix dL dR hdL hdR] at h0
  exact dft3_unitary_and_nonzero_jarlskog.2.2 h0

/-- **Master Packaged Theorem 3 (Module 41 — `SU(4) → SU(3)_c × U(1)_{B-L}` Tetrahedral Branching,
Minimal 5-Multiplet 1-Generation SM Chiral Anomaly Hypercharge Uniqueness & Kobayashi–Maskawa /
Jarlskog `N_gen ≥ 3`):** -/
theorem su4_to_su3_u1_branching_sm_anomaly_uniqueness_and_jarlskog :
    -- (3a) Exact A₃ = SU(4) → SU(3)_c × U(1)_{B-L} [111] branching on diamondFccPair & normDiamondBond
    (tetrahedralBLCharge 0 = -1 ∧
     (∀ a : Fin 4, a ≠ 0 → tetrahedralBLCharge a = 1 / 3) ∧
     (∑ a : Fin 4, tetrahedralBLCharge a = 0) ∧
     (∀ p : Fin 6, 3 ≤ p.1 →
       tetrahedralBLProj (fun μ => normDiamondBond (diamondFccPair p).1 μ -
         normDiamondBond (diamondFccPair p).2 μ) = 0) ∧
     (∀ p : Fin 6, p.1 < 3 →
       tetrahedralBLProj (fun μ => normDiamondBond (diamondFccPair p).1 μ -
         normDiamondBond (diamondFccPair p).2 μ) = -(4 / 3 : ℝ) ∧
       tetrahedralBLProj (fun μ => normDiamondBond (diamondFccPair p).2 μ -
         normDiamondBond (diamondFccPair p).1 μ) = 4 / 3) ∧
     (let β : Fin 2 → Fin 3 → ℝ := fun i μ =>
        match i with
        | 0 => normDiamondBond 2 μ - normDiamondBond 1 μ
        | 1 => normDiamondBond 3 μ - normDiamondBond 2 μ
      Matrix.of (fun i j => ∑ μ : Fin 3, β i μ * β j μ) = cartanMatrixA2 ∧
      cartanMatrixA2.det = 3)) ∧
    -- (3b) Minimal 5-multiplet 1-gen SM chiral anomaly uniqueness & derived charge neutrality
    (SmChiralAnomalyFree (1 / 6) (-2 / 3) (1 / 3) (-1 / 2) 1 ∧
     ((3 + 1) % 2 = 0) ∧
     (∀ y_Q y_u y_d y_L y_e : ℝ, SmChiralAnomalyFree y_Q y_u y_d y_L y_e →
       y_L = -3 * y_Q ∧ y_e = 6 * y_Q ∧ y_u + y_d = -2 * y_Q ∧
       2 * (1 / 2 + y_Q) + (-1 / 2 + y_Q) + (-1 / 2 + y_L) = 0 ∧
       (y_Q ≠ 0 →
         (y_u = -4 * y_Q ∧ y_d = 2 * y_Q) ∨ (y_u = 2 * y_Q ∧ y_d = -4 * y_Q)) ∧
       (y_Q = 1 / 6 → y_u = -4 * y_Q →
         1 / 2 + y_Q = -y_u ∧ -y_u = 2 / 3 ∧
         -1 / 2 + y_Q = -y_d ∧ -y_d = -1 / 3 ∧
         -1 / 2 + y_L = -y_e ∧ -y_e = -1 ∧
         1 / 2 + y_L = 0))) ∧
    -- (3c) Kobayashi–Maskawa N_gen ≥ 3 CP violation: N=2 vanishes, N=3 irremovable-phase DFT witness
    ((∀ N : ℕ, 1 ≤ N → 2 * N ^ 2 = N * (N - 1) + 2 * (2 * N - 1) + (N - 1) * (N - 2)) ∧
     kmPhaseCount 1 = 0 ∧ kmPhaseCount 2 = 0 ∧ kmPhaseCount 3 = 1 ∧
     (∀ U : Matrix.unitaryGroup (Fin 2) ℂ, jarlskog (by omega) U.1 = 0) ∧
     (∀ {N : ℕ} (hN : 2 ≤ N) (V : Matrix (Fin N) (Fin N) ℂ) (dL dR : Fin N → ℂ),
       (∀ i, dL i * star (dL i) = 1) → (∀ j, dR j * star (dR j) = 1) →
       jarlskog hN (Matrix.diagonal dL * V * Matrix.diagonal dR) = jarlskog hN V) ∧
     (dft3Matrix ∈ Matrix.unitaryGroup (Fin 3) ℂ ∧
      jarlskog (by omega) dft3Matrix = Real.sqrt 3 / 18 ∧
      jarlskog (by omega) dft3Matrix ≠ 0) ∧
     (∀ dL dR : Fin 3 → ℂ, (∀ i, dL i * star (dL i) = 1) → (∀ j, dR j * star (dR j) = 1) →
       ¬ (∀ i j : Fin 3, ((Matrix.diagonal dL * dft3Matrix * Matrix.diagonal dR) i j).im = 0))) :=
  ⟨su4_to_su3_u1_tetrahedral_branching,
   sm_chiral_anomaly_hypercharge_uniqueness,
   ⟨km_phase_count_identity.1, km_phase_count_identity.2.1, km_phase_count_identity.2.2.1,
    km_phase_count_identity.2.2.2, unitary2_jarlskog_eq_zero,
    fun hN V dL dR hL hR => jarlskog_rephasing_invariant hN V dL dR hL hR,
    dft3_unitary_and_nonzero_jarlskog, dft3Matrix_not_rephasable_to_real⟩⟩

end Su4BranchingAnomaliesAndJarlskog

/-! ## Registered Rung-2 NodeMeta Entries -/

section RegisteredNodes

def node_center_symmetry_fermion_obstruction_bessel_diff_and_2O : NodeMeta :=
  { decl := ``center_symmetry_fermion_obstruction_bessel_diff_and_2O,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: smooth SU(2) Haar-weighted Peter–Weyl coefficients su2PeterWeylCoeff on [0, π], general center-even & adjoint weights su2AdjointWeight, fundamental weight su2FundWeight, Foundation.Bessel.In, Poisson integral poissonBessel, and 48-element subgroup BinaryOctahedral : Subgroup (unitary ℍ) extending BinaryTetrahedralObstruction.BinaryTetrahedral",
      "SCOPE: exact ℤ₂ center-symmetry vanishing of all half-integer spins j = k + 1/2 under arbitrary center-even & adjoint weights (contrasted against strictly positive adjoint spin-0), exact Poisson integral representation In n x = poissonBessel n x & universal strict positivity 0 < In n x for all n : ℕ, x > 0, exact fundamental SU(2) Bessel-difference formula b_m(K) = I_m(2K) - I_{m+2}(2K) = ((m+1)/K) I_{m+1}(2K) > 0, and genuine 48-element non-abelian Subgroup BinaryOctahedral (BinaryTetrahedral < BinaryOctahedral, Nat.card = 48) matching binaryOctahedralElem; Casimir 3/8 and Burnside sum 48 are arithmetic reference identities only (no Casimir differential operator, no 2O irrep classification, no dynamical fermion statistics)"
    ],
    title := "LT-116 CENTER-SYMMETRY FERMION OBSTRUCTION, UNIVERSAL POISSON POSITIVITY OF In, FUNDAMENTAL SU(2) BESSEL-DIFFERENCE PROPAGATION & BINARY OCTAHEDRAL 2O: proves general center-even/adjoint obstruction kills all half-integer spins (while spin-0 > 0), proves Poisson positivity 0 < In n x and fundamental b_m(K) = I_m(2K) - I_{m+2}(2K) > 0, and constructs the 48-element Subgroup BinaryOctahedral extending BinaryTetrahedral",
    paper := "Foundation/Rung2_Matter_3D/CenterSymmetryChiralDomainWallAndSu4Anomaly.lean (Module 41, Part 1)" }

def node_bipartite_chiral_furry_xpoint_and_kaplan_domain_wall : NodeMeta :=
  { decl := ``bipartite_chiral_furry_xpoint_and_kaplan_domain_wall,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: massive bipartite block Hamiltonian massiveBipartiteH m F on Fin n ⊕ Fin n (+ nontrivial witness), finite-space involution Furry correlators (+ cosine-phase odd/even witness), Module 29B diamondStructFactor at X-valleys diamondXValley, Ginsparg–Wilson operator relation D γ₅ + γ₅ D = a D γ₅ D, and 1D continuous Kaplan kink kaplanMass M₀ κ s = M₀ tanh (κ s)",
      "SCOPE: exact LT-176C massive bipartite ±E pairing H φ = -E φ with ‖φ‖² = (E² - m²) ‖ψ‖², φ ≠ 0 corollary & explicit (m=3, F=4, E=5) witness, exact LT-71 non-perturbative Furry odd-correlator vanishing + positive even-power contrast, exact LT-100 3D diamond X-valley semi-Dirac formula & C₃ 3-valley symmetry, exact Ginsparg–Wilson modified chirality γ̂₅ with γ₅-Hermitian 2×2 overlap family D(θ) strictly breaking naive chirality, and exact 1D Kaplan unique L²(ℝ)-integrable unpaired right-handed zero mode vs two-sided divergent non-L² left-handed partner; does NOT prove dynamical spontaneous breaking of Fd-3m → F-43m or construct a 4+1D interacting chiral gauge theory"
    ],
    title := "LT-176C MASSIVE BIPARTITE ±E NO-GO, LT-71 FURRY OBSTRUCTION, LT-100 DIAMOND X-VALLEY SEMI-DIRAC TRIPLET, GINSPARG–WILSON CHIRALITY & 1D KAPLAN DOMAIN-WALL ZERO MODE: formalizes the complete lattice chirality obstruction & domain-wall/GW resolution chain",
    paper := "Foundation/Rung2_Matter_3D/CenterSymmetryChiralDomainWallAndSu4Anomaly.lean (Module 41, Part 2)" }

def node_su4_to_su3_u1_branching_sm_anomaly_uniqueness_and_jarlskog : NodeMeta :=
  { decl := ``su4_to_su3_u1_branching_sm_anomaly_uniqueness_and_jarlskog,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: Module 35 normDiamondBond, Module 29B diamondFccPair, tetrahedralBLProj/Charge, minimal 5-multiplet 1-generation Standard Model chiral anomaly equations SmChiralAnomalyFree (no sterile ν_R^c), Kobayashi–Maskawa phase count kmPhaseCount, and Jarlskog invariant jarlskog on Matrix.unitaryGroup (Fin N) ℂ",
      "SCOPE: exact A₃ = SU(4) → SU(3)_c × U(1)_{B-L} [111] root split on diamondFccPair (-1 lepton + 3×(1/3) color triplet, 3 color A₂ roots with B-L=0 & Cartan det=3, 3 leptoquark roots with B-L = ∓4/3), exact minimal 5-multiplet 1-generation SM hypercharge anomaly uniqueness (via factored cubic -18 y_Q (y_u+4 y_Q)(y_u-2 y_Q) = 0) + derived proton-electron charge neutrality & vector-like EM matching (+ arithmetic doublet parity check), exact rephasing invariance of jarlskog, vanishing on all U(2), and explicit U(3) DFT witness with J = +√3 / 18 ≠ 0 & phase-irremovability corollary; does NOT formalize full su(4) adjoint 15-dim Lie brackets, π₄(SU(2)), sterile ν_R^c, Higgs EWSB, Yukawa masses, or empirical CKM angles"
    ],
    title := "A₃ = SU(4) → SU(3)_c × U(1)_{B-L} TETRAHEDRAL BRANCHING, MINIMAL 1-GENERATION SM CHIRAL ANOMALY HYPERCHARGE UNIQUENESS & JARLSKOG N_gen ≥ 3 CP VIOLATION: proves tetrahedral color-lepton root splitting on diamondFccPair, complete algebraic uniqueness & derived neutrality of minimal 5-multiplet SM hypercharges, and N = 2 zero-CP vs explicit N = 3 irremovable-phase Jarlskog witness",
    paper := "Foundation/Rung2_Matter_3D/CenterSymmetryChiralDomainWallAndSu4Anomaly.lean (Module 41, Part 3)" }

end RegisteredNodes

end

end Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly
