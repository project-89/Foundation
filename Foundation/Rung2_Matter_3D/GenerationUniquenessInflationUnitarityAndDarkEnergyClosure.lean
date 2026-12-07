/-
Rung 2 (matter / 3D) — EXACT JOINT `(N_g, n_3, n_8, n_1) = (3, 7, 5, 1)` GENERATION–SPECTRUM
UNIQUENESS, PRIMORDIAL HORIZON-ENTROPY RADIUS, SAKHAROV 1-LOOP `R²` SPECIES NO-GO & PERTURBATIVE
INFLATION–REHEATING UNITARITY CORRIDOR, EXACT KALOPER–PADILLA TURNAROUND CEILING
(`Ω_Λ < 0.46 < 0.685`), GHOST-FREE `F(K) R` PHANTOM CROSSING & STAGE-IV VOID-LENSING DISCRIMINATOR,
AND COMPLETE THEORETICAL-CLOSURE MASTER BRIDGE (Module 61).

Formalizes four substantive, non-tautological theoretical closures chaining Modules 41, 47, 53, 57,
and 60 onto the Rung-0 `Spine.clr` / `Coherence Capital` substrate:

1. **Part 1 — Exact Joint `(N_g, n_3, n_8, n_1) = (3, 7, 5, 1)` Generation–Spectrum Uniqueness
   Theorem (`root := .mathematics`, chaining Mod 41 & Mod 60):**
   - Defines the general `N_g`-generation 1-loop SM + real adjoint `(n_3, n_8)` beta coefficients:
     - `b1_gen Ng := (4 / 3) * Ng + 1 / 10`,
     - `b2_gen Ng n3 := -43 / 6 + (4 / 3) * Ng + n3 / 3`,
     - `b3_gen Ng n8 := -11 + (4 / 3) * Ng + n8 / 2`,
     - `bRatioGen Ng n3 n8 := (b2_gen Ng n3 - b3_gen Ng n8) / (b1_gen Ng - b2_gen Ng n3)`.
   - **1A. Exact `N_g`-Invariance of `bRatioGen` (`bRatioGen_ng_invariance`):**
     For ALL `Ng, n3, n8 : ℕ`:
     - `b2_gen Ng n3 - b3_gen Ng n8 = b2_adj n3 - b3_adj n8` (`N_g` cancels identically because
       every chiral generation is a complete `SU(5)` multiplet `10 ⊕ 5̄`),
     - `b1_gen Ng - b2_gen Ng n3 = b1_adj - b2_adj n3`,
     - **`bRatioGen Ng n3 n8 = bRatioAdj n3 n8`**, with `b1_gen 3 = b1_adj`,
       `b2_gen 3 n3 = b2_adj n3`, `b3_gen 3 n8 = b3_adj n8`.
   - **1B. Exact Generation Ceiling, `N_g = 4` Singlet-Explosion Wall & Honest `N_g = 2` Necessity
     of Mod 41 Jarlskog CP (`generation_ceiling_singlet_wall_and_ng2_cp_necessity`):**
     1. **`N_g ≥ 6`:** `∀ Ng ≥ 6, ∀ n3 : ℕ, 0 < b2_gen Ng n3` (SM itself loses `SU(2)_L` asymptotic
        freedom even at `n3 = 0`);
     2. **`N_g = 5`:** `∀ n3 n8 : ℕ, b2_gen 5 n3 < 0 → bRatioGen 5 n3 n8 < 7172 / 10000`
        (`b2_gen 5 n3 < 0 ↔ n3 ≤ 1`, forcing `B ≤ 125 / 208 < 0.7172` — **ZERO unification
        solutions for ANY `n1 : ℕ`**);
     3. **`N_g = 4` Singlet-Explosion Wall:**
        `∀ n3 n8 n1 : ℕ, 3 n3 + 8 n8 + n1 = 92 → b2_gen 4 n3 < 0 → 7172 / 10000 < bRatioGen 4 n3 n8 → n3 ≤ 5 ∧ n8 ≤ 2 ∧ 61 ≤ n1`
        (**ZERO solutions for ANY `n1 ≤ 60`**);
     4. **`N_g = 0` & `N_g = 1`:** `28 + 3 n3 + 8 n8 + n1 = 30 * 0` is impossible, and
        `28 + 3 n3 + 8 n8 + n1 = 30 * 1` forces `n3 = 0 ∧ n8 = 0` giving
        `bRatioGen 1 0 0 = 115 / 218 < 7172 / 10000` (ZERO unification for ANY `n1`);
     5. **`N_g = 2` (Honest Necessity of Mod 41 Jarlskog CP):**
        Exhibits `(n3, n8, n1) = (5, 2, 1)` satisfying `28 + 3*5 + 8*2 + 1 = 30 * 2`,
        `3*5 + 8*2 + 1 = 32`, `b2_gen 2 5 < 0`, `b3_gen 2 2 < 0`, and
        `bRatioGen 2 5 2 = 45 / 56 > 7172 / 10000`, paired directly with Mod 41's `U(2)` Jarlskog
        CP vanishing (`∀ U ∈ U(2), jarlskog U = 0`) and explicit `U(3)` CP witness
        (`jarlskog dft3Matrix = √3 / 18 ≠ 0`) — proving Mod 41's `N_g ≥ 3` CP requirement is
        **genuinely non-redundant** for ruling out `N_g = 2`.
   - **1C. Exact Joint `(N_g, n_3, n_8, n_1) = (3, 7, 5, 1)` Uniqueness in `ℕ⁴` + 16-Weyl Companion
     (`joint_generation_spectrum_uniqueness_15weyl_and_16weyl`):**
     - **15-Weyl (`28 + 3 n3 + 8 n8 + n1 = 30 Ng`):** for ALL `Ng, n3, n8, n1 : ℕ`,
       `3 ≤ Ng ∧ n1 ≤ 2 ∧ 28 + 3 n3 + 8 n8 + n1 = 30 Ng ∧ b2_gen Ng n3 < 0 ∧ b3_gen Ng n8 < 0 ∧ 7172/10000 < bRatioGen Ng n3 n8 ↔ (Ng = 3 ∧ n3 = 7 ∧ n8 = 5 ∧ n1 = 1)`!
     - **16-Weyl (`+Ng ν_R`, `28 + 3 n3 + 8 n8 + n1 = 32 Ng`):** `Ng ≥ 5` has ZERO solutions for
       ALL `n1`, `Ng = 4` forces `n3 ≤ 5 ∧ n8 ≤ 2 ∧ 69 ≤ n1` (ZERO solutions for `n1 ≤ 68`),
       `3 ≤ Ng, n1 = 1` uniquely selects `(3, 9, 5, 1)`, and `3 ≤ Ng, n1 = 7` uniquely selects
       `(3, 7, 5, 7)`.
   - **HARD BOUNDARY:** Certifies exact 1-loop rational beta-function Diophantine classification over
     `ℕ⁴` under `N_g ≥ 3` (Mod 41 Jarlskog CP) and minimal-singlet `n1 ≤ 2` (or 16-Weyl fixed
     slices `n1 = 1, 7`); leaving `n1 ≥ 3` unconstrained still admits 26 `N_g = 3` solutions
     (disclosed in Mod 60) and `N_g = 4` solutions for `n1 ≥ 61` (15-Weyl) or `n1 ≥ 69` (16-Weyl);
     excludes 2-loop RG running, Yukawa feedback, threshold splittings, and proton-decay lifetimes.

2. **Part 2 — Primordial Horizon-Entropy Radius, Sakharov 1-Loop `R²` Species No-Go & Perturbative
   Inflation–Reheating Unitarity Corridor (`root := .mathematics`, chaining Mod 57):**
   - **2A. Primordial Horizon-Entropy & Radius Bounds (Chaining Mod 57 `S_dS · A_s · r = 16`):**
     Defines `horizonRadiusPl SdS := Real.sqrt (SdS / (8 * Real.pi ^ 2))`, proves directly from
     `SdS * As * r = 16` (`SdS, As, r > 0`) that `horizonRadiusPl SdS = √(2 / (As * r)) / π`
     (and chains directly to Mod 57's `deSitterEntropy`, `scalarAmplitudeAs`, `tensorToScalarR`),
     and certifies concrete Planck + BK18 (`As = 21 / 10¹⁰`, `0 < r ≤ 36 / 1000` ⇒
     `2 × 10¹¹ < S_dS ∧ 5 × 10⁴ < horizonRadiusPl S_dS`) and Starobinsky (`r = 355 / 100000` ⇒
     `2 × 10¹² < S_dS ∧ 16 × 10⁴ < horizonRadiusPl S_dS`) bounds.
   - **2B. Exact Sakharov 1-Loop Minimal-Coupling `R²` Species No-Go:**
     In action normalization `L ⊃ (1/2) M̄_Pl² R + (1/2) α_R R²` (so Starobinsky `α_R ≈ 1.120 × 10⁹`
     pairs with Birrell–Davies/Vassilevich 1-loop Seeley–DeWitt `a_2` `R²` coefficients per unit
     `ln(Λ² / μ²)`: minimally coupled real scalar `1 / (1152 π²)`, conformally coupled scalar `0`,
     massless Weyl/Dirac fermion `0`, massless spin-1 gauge boson `0`, massive Proca vector boson
     `1 / (1152 π²)`), defines `sakharovR2Coeff Neff c1 := Neff * c1` and proves that for ANY
     per-species coefficient `0 < c1 ≤ 1 / (100 * π²)` (absorbing up to `ln(Λ² / μ²) ≲ 11.5`),
     achieving Starobinsky's `10⁹ ≤ sakharovR2Coeff Neff c1` forces **`9 × 10¹¹ < Neff`** (and at
     the exact minimally coupled real-scalar coefficient `c1 = 1 / (1152 π²)` per unit log forces
     **`10¹³ < Neff`**), formally ruling out minimal-coupling 1-loop Sakharov induction of
     Starobinsky `α_R ≈ 1.120 × 10⁹` from `O(10²–10³)` Witness-B fields.
   - **2C. Exact Non-Minimal `F_Bessel(K)` Metric-Formalism Perturbative Inflation & Reheating
     Unitarity Corridor:**
     Defines (in reduced Planck units `M̄_Pl = 1`, matching Mod 57 `coherenceEinsteinPot` plateau
     `V0 = lamK / ξ²`):
     - `unitarityCutoff ξ := 1 / ξ` (the **Metric-formalism vacuum/reheating** perturbative
       unitarity cutoff `Λ_unit^vac = M̄_Pl / ξ` from the Einstein-frame dim-6 operator
       `∝ ξ² K² (∂K)² / M̄_Pl²`, matching `C(K) = K I_1(K) / I_0(K) = (1/2) K² + O(K⁴)` at small
       `K`; in the **Palatini** formalism the vacuum cutoff is higher, `M̄_Pl / √ξ`, and in the
       Metric formalism during large-field plateau inflation the background-dependent cutoff rises
       to `~ M̄_Pl / √ξ`, making `H_inf < 1 / ξ` a conservative inflation bound for `ξ > 1` while
       `V_0^{1/4} < 1 / ξ` is the binding Metric-formalism reheating/preheating unitarity criterion),
     - `hubblePlateau lamK ξ := Real.sqrt (lamK / (3 * ξ ^ 2))`,
     - `energyScalePlateau lamK ξ := (lamK / ξ ^ 2) ^ ((1 : ℝ) / 4)`.
     Proves:
     1. Exact `ξ`-independent inflation-era unitarity ratio
        `unitarityCutoff ξ / hubblePlateau lamK ξ = √(3 / lamK)` and
        `hubblePlateau lamK ξ < unitarityCutoff ξ ↔ lamK < 3`;
     2. Exact reheating-era unitarity biconditionals (`V0 := lamK / ξ²`):
        `energyScalePlateau lamK ξ < unitarityCutoff ξ ↔ lamK * ξ² < 1`,
        `↔ lamK < √V0`, and `↔ ξ < V0^(-1/4)`;
     3. Concrete Witness-B 2-loop radiative quartic certificate (`lamK = 506 / 10⁸`, `ξ = 213`):
        - plateau height `11 / 10¹¹ < lamK / ξ² < 12 / 10¹¹` (matching Planck `1.116 × 10⁻¹⁰`),
        - `700 < unitarityCutoff 213 / hubblePlateau (506 / 10⁸) 213` (`> 700×` conservative
          inflation margin against `Λ_unit^vac = 1 / ξ`),
        - `14 / 10 < unitarityCutoff 213 / energyScalePlateau (506 / 10⁸) 213` (`> 1.4×` binding
          Metric-formalism reheating margin, well below the `V_0^{-1/4} > 307` ceiling!).
   - **HARD BOUNDARY:** Certifies the tree-level reduced-Planck (`M̄_Pl = 1`) **Metric-formalism
     vacuum/reheating** perturbative unitarity cutoff `Λ_unit^vac = 1 / ξ` (noting Palatini raises
     the vacuum cutoff to `M̄_Pl / √ξ` and large-field Metric inflation raises the background cutoff
     to `~ M̄_Pl / √ξ`, so `H_inf < 1 / ξ` is conservative for `ξ > 1` while `V_0^{1/4} < 1 / ξ` is
     the binding Metric-formalism reheating criterion), the 1-loop Seeley–DeWitt `a_2` species no-go
     in `L ⊃ (1/2) M̄_Pl² R + (1/2) α_R R²`, and the Witness-B 2-loop radiative quartic corridor
     `(lamK = 5.06 × 10⁻⁶, ξ = 213)`. While this proves a clean unitary corridor (`> 700×`
     inflation margin, `> 1.4×` reheating margin), deriving *why* `lamK` enters specifically at
     2-loop (`5.06 × 10⁻⁶`) and `ξ ≈ 213` dynamically from the lattice remains an open UV-completion
     problem; does NOT compute multi-field unitarity partial-wave matrices or non-perturbative
     preheating scattering amplitudes.

3. **Part 3 — Exact Kaloper–Padilla Turnaround Ceiling (`Ω_Λ < 0.46 < 0.685`), Ghost-Free
   Jordan-Frame Sakharov `F(K) R` Apparent Phantom Crossing & Stage-IV Cosmic-Void Weak-Lensing
   Discriminator (`root := .mathematics`):**
   - **3A. Exact Kaloper–Padilla Self-Consistent Turnaround Ceiling:**
     Defines `kpTurnaroundEq u := Real.sinh (2 * u) - 3 * u` and
     `kpOmegaLambda u := (Real.sinh u) ^ 2 / (Real.cosh u) ^ 2`.
     Proves from first principles via `HasDerivAt`, `strictMonoOn_of_deriv_pos`, MVT, and IVT
     (`intermediate_value_Icc`) with kernel-certified `Real.exp 1` bounds:
     1. Exact 1st and 2nd derivatives `2 cosh(2 u) - 3` and `4 sinh(2 u)` everywhere on `ℝ`;
     2. `kpTurnaroundEq 0 = 0`, `kpTurnaroundEq (4 / 5) < 0`, `0 < kpTurnaroundEq (82 / 100)`;
     3. **`∃! u_star : ℝ, 0 < u_star ∧ kpTurnaroundEq u_star = 0`**, with
        `4 / 5 < u_star < 82 / 100` (`u_* ≈ 0.811066`), strictly negative on `(0, u_*)` and
        strictly positive on `(u_*, ∞)`;
     4. Exact dark-energy fraction ceiling **`kpOmegaLambda u_star < 46 / 100`** (`≈ 0.4491 < 0.685`
        Planck — formally proving bare constant-`V` future-turnaround sequestering CANNOT reach
        observed late-time dark energy!).
   - **3B. Ghost-Free Jordan-Frame Sakharov `F(K) R` Kinetic Positivity & Chain-Rule-Consistent
     Apparent Phantom Crossing:**
     Under Weyl rescaling `g̃_μν = F g_μν` of `L = (1/2) F(K) R - (1/2) (∂K)² - V(K)` in reduced
     Planck units `M̄_Pl = 1`, the exact Einstein-frame scalar kinetic coefficient is `K_E = Q_s / F²`,
     so `jordanKineticQs F dF := F + (3 / 2) * dF ^ 2` is its numerator `Q_s = F² K_E`
     (positivity-equivalent to `K_E > 0` for `F > 0`). Defines
     `jordanEnthalpy F X Fddot H Fdot := (2 * X + Fddot - H * Fdot) / F`.
     Proves:
     1. `∀ F dF, 0 < F → F ≤ jordanKineticQs F dF ∧ 0 < jordanKineticQs F dF` (100% ghost-free
        everywhere `F > 0`);
     2. Exact phantom-crossing biconditional for `0 < F`:
        `jordanEnthalpy F X Fddot H Fdot < 0 ↔ Fddot - H * Fdot < -(2 * X)`;
     3. Concrete **chain-rule-consistent** ghost-free apparent phantom crossing witness
        (`F = 1013 / 1000`, `dF = 1 / 10`, `Kdot = 1 / 20`, `X = Kdot² / 2 = 1 / 800 > 0`,
        `Fdot = dF * Kdot = 1 / 200`, `H = 1`, `Fddot = 0`) explicitly certifying
        `Fdot² = 2 * X * dF²` (exact single-scalar chain rule `Ḟ = F' K̇` with `X = (1/2) K̇²`),
        `jordanKineticQs (1013 / 1000) (1 / 10) = 1028 / 1000 > 0`, AND
        `jordanEnthalpy (1013 / 1000) (1 / 800) 0 1 (1 / 200) = -(5 / 2026) < 0` (`w_eff < -1` with
        strictly positive canonical kinetic energy `X > 0`!).
   - **3C. Exact Stage-IV Cosmic-Void Weak-Lensing Discriminator:**
     Defines `voidLensingShift F := 1 / F - 1` (the unscreened Weyl-potential **lensing coupling
     shift** `ΔG_light / G_N = Σ - 1 = 1 / F - 1` vs. `0` in GR / CPL / screened clusters,
     distinct from the non-relativistic matter clustering coupling
     `G_matter / G_N = (1 / F) (F + 2 (F')²) / (F + (3/2) (F')²)`), proves `voidLensingShift 1 = 0`,
     `∀ F > 1, voidLensingShift F < 0`, `StrictAntiOn voidLensingShift (Set.Ioi 0)`, and the
     concrete `F = 1013 / 1000` certificate `voidLensingShift (1013 / 1000) = -(13 / 1013)` with
     `-(14 / 1000) < voidLensingShift (1013 / 1000) < -(12 / 1000)` (`-1.28%` vs. `0.00%`).
   - **HARD BOUNDARY:** Certifies the flat-FLRW self-consistent turnaround equation
     `sinh(2 u) = 3 u`, the homogeneous Jordan-frame kinetic numerator `Q_s = F² K_E = F + (3/2) F'²`
     and effective dark-energy enthalpy `(2 X + F̈ - H Ḟ) / F` (pure scalar+non-minimal sector),
     and the quasi-static unscreened Weyl-potential lensing coupling shift
     `ΔG_light / G_N = Σ - 1 = 1 / F - 1` (distinct from `G_matter / G_N`); does NOT solve coupled
     nonlinear Boltzmann / N-body cosmic-void clustering equations or derive the late-time value
     `F = 1.013` dynamically from Rung-0 microscopic oscillator dynamics.

4. **Part 4 — Complete Theoretical-Closure Master Bridge (`root := .rooted` via
   `Foundation.Rung0.{capital, Spine.clr}`, `Foundation.Bessel.R0`, Mod 41, Mod 47, Mod 53, Mod 57
   & Mod 60):**
   Cleanly separates quantifier scopes across 4 unified closure pillars on ONE `Spine.clr` +
   `Coherence Capital` substrate:
   1. **Joint `(N_g, n_3, n_8, n_1) = (3, 7, 5, 1)` Generation–Spectrum Uniqueness** chained
      directly to Mod 41's `U(2)` Jarlskog CP vanishing (`N_g ≤ 2 → J = 0`), Mod 41's `U(3)` DFT
      witness (`J = √3 / 18 ≠ 0`), Mod 60's Diophantine uniqueness, `N_g ≥ 5` universal no-go,
      `N_g = 4 → n1 ≥ 61` singlet wall, and the 16-Weyl companion;
   2. **Zero-Knob `Spine.clr` Coordination Fixed Points** (`r_4D = 5`, `r_5D = 7` from Mod 60):
      unique `K_4D ∈ (1, 2)`, `K_5D ∈ (2, 3)`, `7 / 6 < K_5D / K_4D < 8 / 3`,
      `F_Bessel = capital (R0 K) K`, strict `capital` ascent, and positive Mod 53 `kL_GW`;
   3. **Primordial `F_Bessel(K) = capital (R0 K) K` Conformal Plateau Unitarity Closure** chaining
      Mod 57's `coherenceEinsteinPot` asymptotic limit `lamK / ξ²`, Mod 57's `S_dS · A_s · r = 16`
      with Part 2's `horizonRadiusPl` & Planck/BK18/Starobinsky bounds, Sakharov `N_eff > 9 × 10¹¹`
      species no-go, and Witness-B 2-loop unitary corridor (`lamK = 506 / 10⁸`, `ξ = 213`,
      `> 700×` inflation & `> 1.4×` reheating unitarity margins);
   4. **Late-Time Dark-Energy Closure** chaining Part 3's Kaloper–Padilla ceiling
      (`Ω_Λ < 0.46 < 0.685`), ghost-free Jordan-frame kinetic positivity `Q_s = F² K_E ≥ F > 0`,
      **universal chain-rule-consistent apparent phantom-crossing realizability**
      (`∀ H > 0, dF ≠ 0`, `Kdot = H dF / 2`, `X = Kdot² / 2 > 0`, `Fdot = dF * Kdot`,
      `Fdot² = 2 X dF²`, `jordanEnthalpy F_K X 0 H Fdot = -(H dF)² / (4 F_K) < 0`), and strict
      negative Stage-IV cosmic-void Weyl-potential lensing coupling shift
      `ΔG_light / G_N = Σ - 1 = 1 / F_K - 1 < 0` **wired directly onto
      `F_K = 1 + α_F * capital (R0 K) K = 1 + α_F * F_Bessel K > 1`** for every `K > 0, α_F > 0`,
      alongside the concrete `F = 1013 / 1000` (`-1.28%` vs. `0%`) void lensing discriminator.

HONEST STATUS: `proven`, 4 registered Rung-2 `NodeMeta` records (`Parts 1, 2, 3`
`root := .mathematics`, `Part 4` `root := .rooted`; completely kernel-certified with zero
placeholders, zero custom axioms, zero warnings, zero compiler option overrides, and zero global
instances; strictly standard Lean logical foundations `[propext, Classical.choice, Quot.sound]`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung2_Matter_3D.CenterSymmetryChiralDomainWallAndSu4Anomaly
import Foundation.Rung2_Matter_3D.SimplexProjectorAndLiquidCrystalGravity
import Foundation.Rung2_Matter_3D.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy
import Foundation.Rung2_Matter_3D.NoBoundaryGenesisStarobinskyInflationAndReheating
import Foundation.Rung2_Matter_3D.ZeroParameterDiophantineSpectrumSu5QuantizationAndRadiativeResonance

namespace Foundation.Rung2.GenerationUniquenessInflationUnitarityAndDarkEnergyClosure

open Foundation.Meta
open Foundation.Rung0 (capital)
open Foundation.Rung0.Spine (clr)
open Foundation.Rung2.CenterSymmetryChiralDomainWallAndSu4Anomaly
  (jarlskog kmPhaseCount dft3Matrix
   su4_to_su3_u1_branching_sm_anomaly_uniqueness_and_jarlskog)
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
  (F_Bessel F_Bessel_eq_capital)
open Foundation.Rung2.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy
  (kL_GW)
open Foundation.Rung2.NoBoundaryGenesisStarobinskyInflationAndReheating
  (deSitterEntropy starobinskyPot scalarAmplitudeAs tensorToScalarR coherenceEinsteinPot
   primordial_amplitude_ds_entropy_law_and_reheating_bridge
   clr_coherence_capital_plateau_inflation_and_genesis_bridge)
open Foundation.Rung2.ZeroParameterDiophantineSpectrumSu5QuantizationAndRadiativeResonance
  (b1_adj b2_adj b3_adj bRatioAdj bRatioAdj_eq
   diophantine_uniqueness_witness_b_n1_le_2 diophantine_classification_16weyl
   clr_coordination_5_7_fixed_points)

noncomputable section

/-! ## Part 1 — Exact Joint `(N_g, n_3, n_8, n_1) = (3, 7, 5, 1)` Generation–Spectrum Uniqueness Theorem -/

section GenerationUniqueness

/-- General `N_g`-generation 1-loop `U(1)_Y` (GUT-normalized) beta coefficient for SM + pure real
`SU(2)_L` / `SU(3)_c` adjoint fragments (`Δb_1 = 0`): `b1_gen Ng = (4 / 3) * Ng + 1 / 10`. -/
def b1_gen (Ng : ℕ) : ℝ := (4 : ℝ) / 3 * (Ng : ℝ) + 1 / 10

/-- General `N_g`-generation 1-loop `SU(2)_L` beta coefficient for SM + `n3` real scalar triplets
`(1, 3)_0`: `b2_gen Ng n3 = -43 / 6 + (4 / 3) * Ng + n3 / 3`. -/
def b2_gen (Ng n3 : ℕ) : ℝ := -(43 : ℝ) / 6 + (4 : ℝ) / 3 * (Ng : ℝ) + (n3 : ℝ) / 3

/-- General `N_g`-generation 1-loop `SU(3)_c` beta coefficient for SM + `n8` real scalar octets
`(8, 1)_0`: `b3_gen Ng n8 = -11 + (4 / 3) * Ng + n8 / 2`. -/
def b3_gen (Ng n8 : ℕ) : ℝ := -(11 : ℝ) + (4 : ℝ) / 3 * (Ng : ℝ) + (n8 : ℝ) / 2

/-- General `N_g`-generation 1-loop `SU(5)` gauge-unification `B`-ratio
`(b_2 - b_3) / (b_1 - b_2)` for SM + `(n3, n8)` real adjoint scalars. -/
def bRatioGen (Ng n3 n8 : ℕ) : ℝ :=
  (b2_gen Ng n3 - b3_gen Ng n8) / (b1_gen Ng - b2_gen Ng n3)

/-- **Theorem 1A — Exact `N_g`-Invariance of `bRatioGen`:**
Because every chiral SM generation fills a complete `SU(5)` multiplet (`10 ⊕ 5̄`), shifting all
three 1-loop gauge beta coefficients by the identical amount `+(4 / 3) N_g`, both beta differences
and the 1-loop `SU(5)` unification ratio `bRatioGen Ng n3 n8` are identically independent of `Ng`
and equal to Module 60's `bRatioAdj n3 n8` (with `b1_gen 3 = b1_adj`, `b2_gen 3 n3 = b2_adj n3`,
`b3_gen 3 n8 = b3_adj n8`). -/
theorem bRatioGen_ng_invariance (Ng n3 n8 : ℕ) :
    b2_gen Ng n3 - b3_gen Ng n8 = b2_adj n3 - b3_adj n8 ∧
    b1_gen Ng - b2_gen Ng n3 = b1_adj - b2_adj n3 ∧
    bRatioGen Ng n3 n8 = bRatioAdj n3 n8 ∧
    b1_gen 3 = b1_adj ∧
    b2_gen 3 n3 = b2_adj n3 ∧
    b3_gen 3 n8 = b3_adj n8 := by
  have hnum : b2_gen Ng n3 - b3_gen Ng n8 = b2_adj n3 - b3_adj n8 := by
    unfold b2_gen b3_gen b2_adj b3_adj; ring
  have hden : b1_gen Ng - b2_gen Ng n3 = b1_adj - b2_adj n3 := by
    unfold b1_gen b2_gen b1_adj b2_adj; ring
  refine ⟨hnum, hden, ?_, ?_, ?_, ?_⟩
  · unfold bRatioGen bRatioAdj
    rw [hnum, hden]
  · unfold b1_gen b1_adj; norm_num
  · unfold b2_gen b2_adj; ring
  · unfold b3_gen b3_adj; ring

/-- Helper: `b2_gen 5 n3 < 0` forces `n3 ≤ 1` over `ℕ`. -/
lemma ng5_b2_neg_le_one {n3 : ℕ} (hb2 : b2_gen 5 n3 < 0) : n3 ≤ 1 := by
  unfold b2_gen at hb2
  have hlt : (n3 : ℝ) < 2 := by norm_num at hb2; linarith
  have hnat : n3 < 2 := by exact_mod_cast hlt
  omega

/-- Helper: `b2_gen 4 n3 < 0` forces `n3 ≤ 5` over `ℕ`. -/
lemma ng4_b2_neg_le_five {n3 : ℕ} (hb2 : b2_gen 4 n3 < 0) : n3 ≤ 5 := by
  unfold b2_gen at hb2
  have hlt : (n3 : ℝ) < 6 := by norm_num at hb2; linarith
  have hnat : n3 < 6 := by exact_mod_cast hlt
  omega

/-- Helper: At `Ng = 4`, `b2_gen 4 n3 < 0` and `7172 / 10000 < bRatioGen 4 n3 n8` force
`n3 ≤ 5 ∧ n8 ≤ 2 ∧ 3 * n3 + 8 * n8 ≤ 31`. -/
lemma ng4_af_and_bRatio_bounds {n3 n8 : ℕ} (hb2 : b2_gen 4 n3 < 0)
    (hB : (7172 / 10000 : ℝ) < bRatioGen 4 n3 n8) :
    n3 ≤ 5 ∧ n8 ≤ 2 ∧ 3 * n3 + 8 * n8 ≤ 31 := by
  have hn3 : n3 ≤ 5 := ng4_b2_neg_le_five hb2
  rw [(bRatioGen_ng_invariance 4 n3 n8).2.2.1, bRatioAdj_eq] at hB
  have hden_pos : (0 : ℝ) < 218 - 10 * (n3 : ℝ) := by
    have hn3r : (n3 : ℝ) ≤ 5 := by exact_mod_cast hn3
    linarith
  rw [lt_div_iff₀ hden_pos] at hB
  have hn8 : n8 ≤ 2 := by
    have hn3r : (n3 : ℝ) ≤ 5 := by exact_mod_cast hn3
    have hn8r : (n8 : ℝ) < 3 := by linarith
    have hnat : n8 < 3 := by exact_mod_cast hn8r
    omega
  refine ⟨hn3, hn8, by omega⟩

/-- **Theorem 1B — Exact Generation Ceiling, `N_g = 4` Singlet-Explosion Wall & Honest `N_g = 2`
Necessity of Mod 41 Jarlskog CP:**
1. **`N_g ≥ 6`:** `SU(2)_L` asymptotic freedom fails universally (`0 < b2_gen Ng n3` even at `n3 = 0`);
2. **`N_g = 5`:** `b2_gen 5 n3 < 0` forces `bRatioGen 5 n3 n8 < 7172 / 10000` (ZERO unification
   solutions for ANY `n1 : ℕ`!);
3. **`N_g = 4` Singlet-Explosion Wall:** `3 n3 + 8 n8 + n1 = 92 ∧ b2_gen 4 n3 < 0 ∧ 7172/10000 < bRatioGen 4 n3 n8`
   forces `n3 ≤ 5 ∧ n8 ≤ 2 ∧ 61 ≤ n1` (ZERO solutions for ANY `n1 ≤ 60`!);
4. **`N_g = 0` & `N_g = 1`:** `N_g = 0` is impossible for `28 + 3 n3 + 8 n8 + n1 = 30 Ng`, and
   `N_g = 1` forces `n3 = 0 ∧ n8 = 0` with `bRatioGen 1 0 0 = 115 / 218 < 7172 / 10000`
   (ZERO unification for ANY `n1`!);
5. **`N_g = 2` (Honest Necessity of Mod 41 Jarlskog CP):** Exhibits `(n3, n8, n1) = (5, 2, 1)`
   satisfying `28 + 3*5 + 8*2 + 1 = 30 * 2`, `b2_gen 2 5 < 0`, `b3_gen 2 2 < 0`, and
   `bRatioGen 2 5 2 = 45 / 56 > 7172 / 10000`, explicitly chained to Mod 41's `U(2)` Jarlskog CP
   vanishing (`∀ U ∈ U(2), jarlskog U = 0`) and `U(3)` non-vanishing DFT witness
   (`jarlskog dft3Matrix = √3 / 18 ≠ 0`). -/
theorem generation_ceiling_singlet_wall_and_ng2_cp_necessity :
    -- (1) N_g ≥ 6 universal SU(2)_L asymptotic-freedom ceiling
    (∀ Ng : ℕ, 6 ≤ Ng → ∀ n3 : ℕ, 0 < b2_gen Ng n3) ∧
    -- (2) N_g = 5 universal unification no-go (for ALL n1)
    (∀ n3 n8 : ℕ, b2_gen 5 n3 < 0 → bRatioGen 5 n3 n8 < 7172 / 10000) ∧
    -- (3) N_g = 4 singlet-explosion wall (15-Weyl: 3 n3 + 8 n8 + n1 = 92 ⇒ n1 ≥ 61)
    (∀ n3 n8 n1 : ℕ, 3 * n3 + 8 * n8 + n1 = 92 →
      b2_gen 4 n3 < 0 → (7172 / 10000 : ℝ) < bRatioGen 4 n3 n8 →
      n3 ≤ 5 ∧ n8 ≤ 2 ∧ 61 ≤ n1) ∧
    -- (4) N_g = 0 impossible & N_g = 1 universal unification no-go
    ((∀ n3 n8 n1 : ℕ, 28 + 3 * n3 + 8 * n8 + n1 ≠ 30 * 0) ∧
      (∀ n3 n8 n1 : ℕ, 28 + 3 * n3 + 8 * n8 + n1 = 30 * 1 →
        n3 = 0 ∧ n8 = 0 ∧ bRatioGen 1 n3 n8 = 115 / 218 ∧
        bRatioGen 1 n3 n8 < 7172 / 10000)) ∧
    -- (5) N_g = 2 Diophantine+AF+B witness (5, 2, 1) + Mod 41 U(2) Jarlskog CP vanishing necessity
    ((28 + 3 * 5 + 8 * 2 + 1 = 30 * 2 ∧ 3 * 5 + 8 * 2 + 1 = 32 ∧
      b2_gen 2 5 < 0 ∧ b3_gen 2 2 < 0 ∧
      bRatioGen 2 5 2 = 45 / 56 ∧ (7172 / 10000 : ℝ) < bRatioGen 2 5 2) ∧
      (kmPhaseCount 1 = 0 ∧ kmPhaseCount 2 = 0 ∧ kmPhaseCount 3 = 1 ∧
       (∀ U : Matrix.unitaryGroup (Fin 2) ℂ, jarlskog (by omega) U.1 = 0) ∧
       (dft3Matrix ∈ Matrix.unitaryGroup (Fin 3) ℂ ∧
        jarlskog (by omega) dft3Matrix = Real.sqrt 3 / 18 ∧
        jarlskog (by omega) dft3Matrix ≠ 0))) := by
  refine ⟨?_, ?_, ?_, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · intro Ng hNg n3
    unfold b2_gen
    have hNgr : (6 : ℝ) ≤ (Ng : ℝ) := by exact_mod_cast hNg
    have hn3r : (0 : ℝ) ≤ (n3 : ℝ) := Nat.cast_nonneg n3
    linarith
  · intro n3 n8 hb2
    have hn3 : n3 ≤ 1 := ng5_b2_neg_le_one hb2
    rw [(bRatioGen_ng_invariance 5 n3 n8).2.2.1, bRatioAdj_eq]
    have hn8r : (0 : ℝ) ≤ (n8 : ℝ) := Nat.cast_nonneg n8
    interval_cases n3
    · have hden : (0 : ℝ) < 218 - 10 * ((0 : ℕ) : ℝ) := by norm_num
      rw [div_lt_iff₀ hden]; norm_num; linarith
    · have hden : (0 : ℝ) < 218 - 10 * ((1 : ℕ) : ℝ) := by norm_num
      rw [div_lt_iff₀ hden]; norm_num; linarith
  · intro n3 n8 n1 hEq hb2 hB
    obtain ⟨hn3, hn8, hsum⟩ := ng4_af_and_bRatio_bounds hb2 hB
    exact ⟨hn3, hn8, by omega⟩
  · intro n3 n8 n1; omega
  · intro n3 n8 n1 hEq
    have h0 : n3 = 0 ∧ n8 = 0 := by omega
    rcases h0 with ⟨rfl, rfl⟩
    refine ⟨rfl, rfl, ?_, ?_⟩
    · rw [(bRatioGen_ng_invariance 1 0 0).2.2.1, bRatioAdj_eq]; norm_num
    · rw [(bRatioGen_ng_invariance 1 0 0).2.2.1, bRatioAdj_eq]; norm_num
  · refine ⟨by norm_num, by norm_num, ?_, ?_, ?_, ?_⟩
    · unfold b2_gen; norm_num
    · unfold b3_gen; norm_num
    · rw [(bRatioGen_ng_invariance 2 5 2).2.2.1, bRatioAdj_eq]; norm_num
    · rw [(bRatioGen_ng_invariance 2 5 2).2.2.1, bRatioAdj_eq]; norm_num
  · have h41 := su4_to_su3_u1_branching_sm_anomaly_uniqueness_and_jarlskog.2.2
    exact ⟨h41.2.1, h41.2.2.1, h41.2.2.2.1, h41.2.2.2.2.1, h41.2.2.2.2.2.2.1⟩

/-- **Theorem 1C — Exact Joint `(N_g, n_3, n_8, n_1) = (3, 7, 5, 1)` Uniqueness in `ℕ⁴` &
16-Weyl (`+N_g ν_R`) Companion:**
1. **15-Weyl Joint Uniqueness in `ℕ⁴`:** For ALL `Ng, n3, n8, n1 : ℕ`:
   `3 ≤ Ng ∧ n1 ≤ 2 ∧ 28 + 3 n3 + 8 n8 + n1 = 30 Ng ∧ b2_gen Ng n3 < 0 ∧ b3_gen Ng n8 < 0 ∧ 7172 / 10000 < bRatioGen Ng n3 n8 ↔ (Ng = 3 ∧ n3 = 7 ∧ n8 = 5 ∧ n1 = 1)`;
2. **16-Weyl Companion (`28 + 3 n3 + 8 n8 + n1 = 32 Ng`):**
   - `Ng ≥ 5`: ZERO solutions for ALL `n1 : ℕ`,
   - `Ng = 4`: forces `n3 ≤ 5 ∧ n8 ≤ 2 ∧ 69 ≤ n1` (ZERO solutions for ALL `n1 ≤ 68`),
   - `3 ≤ Ng ∧ n1 = 1`: uniquely selects `(Ng, n3, n8) = (3, 9, 5)`,
   - `3 ≤ Ng ∧ n1 = 7`: uniquely selects `(Ng, n3, n8) = (3, 7, 5)`. -/
theorem joint_generation_spectrum_uniqueness_15weyl_and_16weyl :
    -- (1) Exact 15-Weyl joint (Ng, n3, n8, n1) = (3, 7, 5, 1) uniqueness in ℕ⁴
    (∀ Ng n3 n8 n1 : ℕ,
      (3 ≤ Ng ∧ n1 ≤ 2 ∧ 28 + 3 * n3 + 8 * n8 + n1 = 30 * Ng ∧
        b2_gen Ng n3 < 0 ∧ b3_gen Ng n8 < 0 ∧ (7172 / 10000 : ℝ) < bRatioGen Ng n3 n8) ↔
      (Ng = 3 ∧ n3 = 7 ∧ n8 = 5 ∧ n1 = 1)) ∧
    -- (2a) 16-Weyl Ng ≥ 5 universal no-go (for ALL n1)
    (∀ Ng : ℕ, 5 ≤ Ng → ∀ n3 n8 : ℕ,
      ¬ (b2_gen Ng n3 < 0 ∧ (7172 / 10000 : ℝ) < bRatioGen Ng n3 n8)) ∧
    -- (2b) 16-Weyl Ng = 4 singlet-explosion wall (n1 ≥ 69; zero solutions for n1 ≤ 68)
    (∀ n3 n8 n1 : ℕ, 28 + 3 * n3 + 8 * n8 + n1 = 32 * 4 →
      b2_gen 4 n3 < 0 → (7172 / 10000 : ℝ) < bRatioGen 4 n3 n8 →
      n3 ≤ 5 ∧ n8 ≤ 2 ∧ 69 ≤ n1) ∧
    -- (2c) 16-Weyl minimal-singlet slice n1 = 1 uniquely selects (3, 9, 5)
    (∀ Ng n3 n8 : ℕ,
      (3 ≤ Ng ∧ 28 + 3 * n3 + 8 * n8 + 1 = 32 * Ng ∧
        b2_gen Ng n3 < 0 ∧ b3_gen Ng n8 < 0 ∧ (7172 / 10000 : ℝ) < bRatioGen Ng n3 n8) ↔
      (Ng = 3 ∧ n3 = 9 ∧ n8 = 5)) ∧
    -- (2d) 16-Weyl n1 = 7 slice uniquely selects (3, 7, 5)
    (∀ Ng n3 n8 : ℕ,
      (3 ≤ Ng ∧ 28 + 3 * n3 + 8 * n8 + 7 = 32 * Ng ∧
        b2_gen Ng n3 < 0 ∧ b3_gen Ng n8 < 0 ∧ (7172 / 10000 : ℝ) < bRatioGen Ng n3 n8) ↔
      (Ng = 3 ∧ n3 = 7 ∧ n8 = 5)) := by
  have hge5 : ∀ Ng : ℕ, 5 ≤ Ng → ∀ n3 n8 : ℕ,
      ¬ (b2_gen Ng n3 < 0 ∧ (7172 / 10000 : ℝ) < bRatioGen Ng n3 n8) := by
    intro Ng hNg n3 n8 ⟨hb2, hB⟩
    rcases Nat.eq_or_lt_of_le hNg with rfl | hgt
    · exact absurd hB (not_lt.mpr (generation_ceiling_singlet_wall_and_ng2_cp_necessity.2.1 n3 n8 hb2).le)
    · have h6 : 6 ≤ Ng := by omega
      exact absurd hb2 (not_lt.mpr (generation_ceiling_singlet_wall_and_ng2_cp_necessity.1 Ng h6 n3).le)
  have hng4_16 : ∀ n3 n8 n1 : ℕ, 28 + 3 * n3 + 8 * n8 + n1 = 32 * 4 →
      b2_gen 4 n3 < 0 → (7172 / 10000 : ℝ) < bRatioGen 4 n3 n8 →
      n3 ≤ 5 ∧ n8 ≤ 2 ∧ 69 ≤ n1 := by
    intro n3 n8 n1 hEq hb2 hB
    obtain ⟨hn3, hn8, hsum⟩ := ng4_af_and_bRatio_bounds hb2 hB
    exact ⟨hn3, hn8, by omega⟩
  refine ⟨?_, hge5, hng4_16, ?_, ?_⟩
  · intro Ng n3 n8 n1
    constructor
    · rintro ⟨hNg3, hn1, hEq, hb2, hb3, hB⟩
      have hNg_eq3 : Ng = 3 := by
        by_contra hne
        have h4 : 4 ≤ Ng := by omega
        rcases Nat.eq_or_lt_of_le h4 with rfl | hgt
        · have h92 : 3 * n3 + 8 * n8 + n1 = 92 := by omega
          have hwall := generation_ceiling_singlet_wall_and_ng2_cp_necessity.2.2.1
            n3 n8 n1 h92 hb2 hB
          omega
        · exact hge5 Ng (by omega) n3 n8 ⟨hb2, hB⟩
      subst hNg_eq3
      have h62 : 3 * n3 + 8 * n8 + n1 = 62 := by omega
      have hinv := bRatioGen_ng_invariance 3 n3 n8
      rw [hinv.2.2.2.2.1] at hb2
      rw [hinv.2.2.2.2.2] at hb3
      rw [hinv.2.2.1] at hB
      have huniq := (diophantine_uniqueness_witness_b_n1_le_2.1 n3 n8 n1 hn1).mp
        ⟨h62, hb2, hb3, hB⟩
      exact ⟨rfl, huniq⟩
    · rintro ⟨rfl, rfl, rfl, rfl⟩
      have hinv := bRatioGen_ng_invariance 3 7 5
      have h751 := (diophantine_uniqueness_witness_b_n1_le_2.1 7 5 1 (by omega)).mpr ⟨rfl, rfl, rfl⟩
      refine ⟨by omega, by omega, by norm_num, ?_, ?_, ?_⟩
      · rw [hinv.2.2.2.2.1]; exact h751.2.1
      · rw [hinv.2.2.2.2.2]; exact h751.2.2.1
      · rw [hinv.2.2.1]; exact h751.2.2.2
  · intro Ng n3 n8
    constructor
    · rintro ⟨hNg3, hEq, hb2, hb3, hB⟩
      have hNg_eq3 : Ng = 3 := by
        by_contra hne
        have h4 : 4 ≤ Ng := by omega
        rcases Nat.eq_or_lt_of_le h4 with rfl | hgt
        · have hwall := hng4_16 n3 n8 1 hEq hb2 hB
          omega
        · exact hge5 Ng (by omega) n3 n8 ⟨hb2, hB⟩
      subst hNg_eq3
      have h68 : 3 * n3 + 8 * n8 + 1 = 68 := by omega
      have hinv := bRatioGen_ng_invariance 3 n3 n8
      rw [hinv.2.2.2.2.1] at hb2
      rw [hinv.2.2.2.2.2] at hb3
      rw [hinv.2.2.1] at hB
      have h95 := diophantine_classification_16weyl.2.1 n3 n8 h68 hb2 hb3 hB
      exact ⟨rfl, h95⟩
    · rintro ⟨rfl, rfl, rfl⟩
      have hinv := bRatioGen_ng_invariance 3 9 5
      have hc := diophantine_classification_16weyl.2.2.1
      refine ⟨by omega, by norm_num, ?_, ?_, ?_⟩
      · rw [hinv.2.2.2.2.1]; exact hc.2.2.1
      · rw [hinv.2.2.2.2.2]; exact hc.2.2.2.2.1
      · rw [hinv.2.2.1]; exact hc.2.2.2.2.2.2
  · intro Ng n3 n8
    constructor
    · rintro ⟨hNg3, hEq, hb2, hb3, hB⟩
      have hNg_eq3 : Ng = 3 := by
        by_contra hne
        have h4 : 4 ≤ Ng := by omega
        rcases Nat.eq_or_lt_of_le h4 with rfl | hgt
        · have hwall := hng4_16 n3 n8 7 hEq hb2 hB
          omega
        · exact hge5 Ng (by omega) n3 n8 ⟨hb2, hB⟩
      subst hNg_eq3
      have h68 : 3 * n3 + 8 * n8 + 7 = 68 := by omega
      have hinv := bRatioGen_ng_invariance 3 n3 n8
      rw [hinv.2.2.2.2.1] at hb2
      rw [hinv.2.2.2.2.2] at hb3
      have h75 := diophantine_classification_16weyl.2.2.2.2.2 n3 n8 h68 hb2 hb3
      exact ⟨rfl, h75⟩
    · rintro ⟨rfl, rfl, rfl⟩
      have hinv := bRatioGen_ng_invariance 3 7 5
      have h751 := (diophantine_uniqueness_witness_b_n1_le_2.1 7 5 1 (by omega)).mpr ⟨rfl, rfl, rfl⟩
      refine ⟨by omega, by norm_num, ?_, ?_, ?_⟩
      · rw [hinv.2.2.2.2.1]; exact h751.2.1
      · rw [hinv.2.2.2.2.2]; exact h751.2.2.1
      · rw [hinv.2.2.1]; exact h751.2.2.2

/-- **Part 1 Headline Theorem (Module 61, `.mathematics`, chaining Mod 41 & Mod 60):**
Exact joint `(N_g, n_3, n_8, n_1) = (3, 7, 5, 1)` generation–spectrum uniqueness in `ℕ⁴` from
exact `N_g`-invariance of `bRatioGen`, the universal `N_g ≥ 6` asymptotic-freedom ceiling, the
universal `N_g = 5` unification no-go, the `N_g = 4` singlet-explosion wall (`n1 ≥ 61` for 15-Weyl,
`n1 ≥ 69` for 16-Weyl), the `N_g ∈ {0, 1}` exclusions, the honest `N_g = 2` Diophantine witness
`(5, 2, 1)` proving non-redundancy of Mod 41's `U(2)` Jarlskog CP vanishing (`N_g ≥ 3`), and the
complete 16-Weyl companion (`n1 = 1 → (3, 9, 5)`, `n1 = 7 → (3, 7, 5)`). -/
theorem joint_generation_spectrum_uniqueness_and_cp_necessity :
    (∀ Ng n3 n8 : ℕ,
      b2_gen Ng n3 - b3_gen Ng n8 = b2_adj n3 - b3_adj n8 ∧
      b1_gen Ng - b2_gen Ng n3 = b1_adj - b2_adj n3 ∧
      bRatioGen Ng n3 n8 = bRatioAdj n3 n8 ∧
      b1_gen 3 = b1_adj ∧ b2_gen 3 n3 = b2_adj n3 ∧ b3_gen 3 n8 = b3_adj n8) ∧
    ((∀ Ng : ℕ, 6 ≤ Ng → ∀ n3 : ℕ, 0 < b2_gen Ng n3) ∧
      (∀ n3 n8 : ℕ, b2_gen 5 n3 < 0 → bRatioGen 5 n3 n8 < 7172 / 10000) ∧
      (∀ n3 n8 n1 : ℕ, 3 * n3 + 8 * n8 + n1 = 92 →
        b2_gen 4 n3 < 0 → (7172 / 10000 : ℝ) < bRatioGen 4 n3 n8 →
        n3 ≤ 5 ∧ n8 ≤ 2 ∧ 61 ≤ n1) ∧
      ((∀ n3 n8 n1 : ℕ, 28 + 3 * n3 + 8 * n8 + n1 ≠ 30 * 0) ∧
        (∀ n3 n8 n1 : ℕ, 28 + 3 * n3 + 8 * n8 + n1 = 30 * 1 →
          n3 = 0 ∧ n8 = 0 ∧ bRatioGen 1 n3 n8 = 115 / 218 ∧
          bRatioGen 1 n3 n8 < 7172 / 10000)) ∧
      ((28 + 3 * 5 + 8 * 2 + 1 = 30 * 2 ∧ 3 * 5 + 8 * 2 + 1 = 32 ∧
        b2_gen 2 5 < 0 ∧ b3_gen 2 2 < 0 ∧
        bRatioGen 2 5 2 = 45 / 56 ∧ (7172 / 10000 : ℝ) < bRatioGen 2 5 2) ∧
        (kmPhaseCount 1 = 0 ∧ kmPhaseCount 2 = 0 ∧ kmPhaseCount 3 = 1 ∧
         (∀ U : Matrix.unitaryGroup (Fin 2) ℂ, jarlskog (by omega) U.1 = 0) ∧
         (dft3Matrix ∈ Matrix.unitaryGroup (Fin 3) ℂ ∧
          jarlskog (by omega) dft3Matrix = Real.sqrt 3 / 18 ∧
          jarlskog (by omega) dft3Matrix ≠ 0)))) ∧
    ((∀ Ng n3 n8 n1 : ℕ,
        (3 ≤ Ng ∧ n1 ≤ 2 ∧ 28 + 3 * n3 + 8 * n8 + n1 = 30 * Ng ∧
          b2_gen Ng n3 < 0 ∧ b3_gen Ng n8 < 0 ∧ (7172 / 10000 : ℝ) < bRatioGen Ng n3 n8) ↔
        (Ng = 3 ∧ n3 = 7 ∧ n8 = 5 ∧ n1 = 1)) ∧
      (∀ Ng : ℕ, 5 ≤ Ng → ∀ n3 n8 : ℕ,
        ¬ (b2_gen Ng n3 < 0 ∧ (7172 / 10000 : ℝ) < bRatioGen Ng n3 n8)) ∧
      (∀ n3 n8 n1 : ℕ, 28 + 3 * n3 + 8 * n8 + n1 = 32 * 4 →
        b2_gen 4 n3 < 0 → (7172 / 10000 : ℝ) < bRatioGen 4 n3 n8 →
        n3 ≤ 5 ∧ n8 ≤ 2 ∧ 69 ≤ n1) ∧
      (∀ Ng n3 n8 : ℕ,
        (3 ≤ Ng ∧ 28 + 3 * n3 + 8 * n8 + 1 = 32 * Ng ∧
          b2_gen Ng n3 < 0 ∧ b3_gen Ng n8 < 0 ∧ (7172 / 10000 : ℝ) < bRatioGen Ng n3 n8) ↔
        (Ng = 3 ∧ n3 = 9 ∧ n8 = 5)) ∧
      (∀ Ng n3 n8 : ℕ,
        (3 ≤ Ng ∧ 28 + 3 * n3 + 8 * n8 + 7 = 32 * Ng ∧
          b2_gen Ng n3 < 0 ∧ b3_gen Ng n8 < 0 ∧ (7172 / 10000 : ℝ) < bRatioGen Ng n3 n8) ↔
        (Ng = 3 ∧ n3 = 7 ∧ n8 = 5))) :=
  ⟨bRatioGen_ng_invariance,
   generation_ceiling_singlet_wall_and_ng2_cp_necessity,
   joint_generation_spectrum_uniqueness_15weyl_and_16weyl⟩

end GenerationUniqueness

/-! ## Part 2 — Primordial Horizon-Entropy Radius, Sakharov 1-Loop `R²` Species No-Go & Perturbative Inflation–Reheating Unitarity Corridor -/

section PrimordialHorizonSakharovAndUnitarity

/-- Primordial de Sitter horizon radius `R_dS / M_Pl⁻¹ = √(S_dS / (8 π²))` in reduced Planck units
(`8 π G = 1 / M_Pl²`, inverting Mod 57's Gibbons–Hawking area law `S_dS = 8 π² M_Pl² R²`). -/
def horizonRadiusPl (SdS : ℝ) : ℝ := Real.sqrt (SdS / (8 * Real.pi ^ 2))

/-- 1-loop minimal-coupling Sakharov `R²` coefficient `α_R = N_eff * c_1` in action normalization
`L ⊃ (1 / 2) M̄_Pl² R + (1 / 2) α_R R²` from `N_eff` effective species with per-species 1-loop
Seeley–DeWitt `a_2` coefficient `c_1` (per unit `ln(Λ² / μ²)`). -/
def sakharovR2Coeff (Neff c1 : ℝ) : ℝ := Neff * c1

/-- Tree-level **Metric-formalism vacuum/reheating** perturbative unitarity cutoff
`Λ_unit^vac = M̄_Pl / ξ = 1 / ξ` (in reduced Planck units `M̄_Pl = 1`) for a non-minimally coupled
scalar `F(K) R = (1 + ξ C(K)) R`, arising from the Einstein-frame dimension-6 operator
`∝ ξ² K² (∂K)² / M̄_Pl²` (matching `C(K) = K I_1(K) / I_0(K) = (1 / 2) K² + O(K⁴)` at small `K`).
Note: in the **Palatini** formalism the vacuum cutoff is higher (`M̄_Pl / √ξ`), and in the Metric
formalism during large-field plateau inflation the background-dependent cutoff rises to
`~ M̄_Pl / √ξ`, making `H_inf < 1 / ξ` a conservative inflation bound for `ξ > 1` while
`V_0^{1/4} < 1 / ξ` is the binding Metric-formalism reheating/preheating unitarity criterion. -/
def unitarityCutoff (ξ : ℝ) : ℝ := 1 / ξ

/-- Inflationary Hubble scale on the non-minimal plateau `V_0 = λ_K / ξ²` (in reduced Planck units
`M_Pl = 1`): `H_inf = √(V_0 / 3) = √(λ_K / (3 ξ²))`. -/
def hubblePlateau (lamK ξ : ℝ) : ℝ := Real.sqrt (lamK / (3 * ξ ^ 2))

/-- Inflationary energy scale `V_0^{1/4} = (λ_K / ξ²)^{1/4}` governing post-inflationary
reheating unitarity (`M_Pl = 1`). -/
def energyScalePlateau (lamK ξ : ℝ) : ℝ := (lamK / ξ ^ 2) ^ ((1 : ℝ) / 4)

/-- **Theorem 2A — Primordial Horizon-Entropy & Radius Bounds (Chaining Mod 57 `S_dS · A_s · r = 16`):**
1. Exact algebraic inversion: for ALL `SdS, As, r > 0` with `SdS * As * r = 16`,
   `horizonRadiusPl SdS = Real.sqrt (2 / (As * r)) / Real.pi`;
2. Direct chaining onto Mod 57's local-`V(x)` quasi-de Sitter entropy–CMB identity:
   `deSitterEntropy M_Pl (starobinskyPot V_0 x) * scalarAmplitudeAs α V_0 M_Pl x * tensorToScalarR α x = 16`
   and `horizonRadiusPl (deSitterEntropy M_Pl (starobinskyPot V_0 x)) = √(2 / (As * r)) / π`;
3. Concrete Planck 2018 + BK18 bounds (`As = 21 / 10¹⁰`, `0 < r ≤ 36 / 1000`):
   `2 × 10¹¹ < S_dS` and `5 × 10⁴ < horizonRadiusPl S_dS`;
4. Concrete Starobinsky (`α = 1`, `As = 21 / 10¹⁰`, `r = 355 / 100000`) bounds:
   `2 × 10¹² < S_dS` and `16 × 10⁴ < horizonRadiusPl S_dS`. -/
theorem primordial_horizon_entropy_and_radius_bounds :
    (∀ SdS As r : ℝ, 0 < SdS → 0 < As → 0 < r → SdS * As * r = 16 →
      horizonRadiusPl SdS = Real.sqrt (2 / (As * r)) / Real.pi) ∧
    (∀ α V_0 M_Pl x : ℝ, 0 < α → 0 < V_0 → 0 < M_Pl → 0 < x →
      deSitterEntropy M_Pl (starobinskyPot V_0 x) *
        scalarAmplitudeAs α V_0 M_Pl x * tensorToScalarR α x = 16 ∧
      horizonRadiusPl (deSitterEntropy M_Pl (starobinskyPot V_0 x)) =
        Real.sqrt (2 / (scalarAmplitudeAs α V_0 M_Pl x * tensorToScalarR α x)) / Real.pi) ∧
    (∀ SdS r : ℝ, 0 < r → r ≤ 36 / 1000 → SdS * (21 / (10 : ℝ) ^ 10) * r = 16 →
      2 * (10 : ℝ) ^ 11 < SdS ∧ 5 * (10 : ℝ) ^ 4 < horizonRadiusPl SdS) ∧
    (∀ SdS : ℝ, SdS * (21 / (10 : ℝ) ^ 10) * (355 / 100000) = 16 →
      2 * (10 : ℝ) ^ 12 < SdS ∧ 16 * (10 : ℝ) ^ 4 < horizonRadiusPl SdS) := by
  have hpi_pos : 0 < Real.pi := Real.pi_pos
  have hpi_hi : Real.pi < 315 / 100 := by linarith [Real.pi_lt_d2]
  have hinv : ∀ SdS As r : ℝ, 0 < SdS → 0 < As → 0 < r → SdS * As * r = 16 →
      horizonRadiusPl SdS = Real.sqrt (2 / (As * r)) / Real.pi := by
    intro SdS As r _ hAs hr hlaw
    have hSdS_eq : SdS = 16 / (As * r) := by
      have hAr : As * r ≠ 0 := (mul_pos hAs hr).ne'
      field_simp [hAr]; linarith
    have harg : SdS / (8 * Real.pi ^ 2) = (2 / (As * r)) / Real.pi ^ 2 := by
      rw [hSdS_eq]
      have hAr : As * r ≠ 0 := (mul_pos hAs hr).ne'
      field_simp [hAr, hpi_pos.ne']
      ring
    unfold horizonRadiusPl
    rw [harg, Real.sqrt_div (by positivity), Real.sqrt_sq hpi_pos.le]
  refine ⟨hinv, ?_, ?_, ?_⟩
  · intro α V_0 M_Pl x hα hV hM hx
    have h57 := primordial_amplitude_ds_entropy_law_and_reheating_bridge.1 α V_0 M_Pl x hα hV hM hx
    have hSdS_pos : 0 < deSitterEntropy M_Pl (starobinskyPot V_0 x) := by
      unfold deSitterEntropy starobinskyPot
      have hsub : 0 < 1 - Real.exp (-x) := by
        have hlt : Real.exp (-x) < 1 := by
          rw [Real.exp_lt_one_iff]; linarith
        linarith
      positivity
    have hr_pos : 0 < tensorToScalarR α x := by
      unfold tensorToScalarR
      have hexp : 1 < Real.exp x := Real.one_lt_exp_iff.mpr hx
      have hsub : 0 < Real.exp x - 1 := by linarith
      unfold Foundation.Rung2.NoBoundaryGenesisStarobinskyInflationAndReheating.slowRollEps
      positivity
    exact ⟨h57.2.2, hinv _ _ _ hSdS_pos h57.2.1 hr_pos h57.2.2⟩
  · intro SdS r hr hr_le hlaw
    have hAsr_pos : 0 < (21 / (10 : ℝ) ^ 10) * r := by positivity
    have hSdS_eq : SdS = 16 / ((21 / (10 : ℝ) ^ 10) * r) := by
      field_simp [hAsr_pos.ne']; linarith
    have hAsr_le : (21 / (10 : ℝ) ^ 10) * r ≤ (21 / (10 : ℝ) ^ 10) * (36 / 1000) :=
      mul_le_mul_of_nonneg_left hr_le (by positivity)
    have hSdS_ge : 16 / ((21 / (10 : ℝ) ^ 10) * (36 / 1000)) ≤ SdS := by
      rw [hSdS_eq]
      exact div_le_div_of_nonneg_left (by norm_num) hAsr_pos hAsr_le
    have hSdS_gt : 2 * (10 : ℝ) ^ 11 < SdS := by linarith [show (2 * (10 : ℝ) ^ 11) <
      16 / ((21 / (10 : ℝ) ^ 10) * (36 / 1000)) by norm_num]
    have hrad_gt : 5 * (10 : ℝ) ^ 4 < horizonRadiusPl SdS := by
      unfold horizonRadiusPl
      rw [Real.lt_sqrt (by positivity), lt_div_iff₀ (by positivity)]
      have hpi2 : Real.pi ^ 2 < (315 / 100 : ℝ) ^ 2 := by nlinarith
      nlinarith
    exact ⟨hSdS_gt, hrad_gt⟩
  · intro SdS hlaw
    have hSdS_eq : SdS = 16 / ((21 / (10 : ℝ) ^ 10) * (355 / 100000)) := by
      have hne : (21 / (10 : ℝ) ^ 10) * (355 / 100000) ≠ 0 := by norm_num
      field_simp [hne]; linarith
    have hSdS_gt : 2 * (10 : ℝ) ^ 12 < SdS := by rw [hSdS_eq]; norm_num
    have hrad_gt : 16 * (10 : ℝ) ^ 4 < horizonRadiusPl SdS := by
      unfold horizonRadiusPl
      rw [Real.lt_sqrt (by positivity), lt_div_iff₀ (by positivity)]
      have hpi2 : Real.pi ^ 2 < (315 / 100 : ℝ) ^ 2 := by nlinarith
      have hnum : (16 * (10 : ℝ) ^ 4) ^ 2 * (8 * (315 / 100 : ℝ) ^ 2) <
          16 / ((21 / (10 : ℝ) ^ 10) * (355 / 100000)) := by norm_num
      rw [hSdS_eq]
      nlinarith
    exact ⟨hSdS_gt, hrad_gt⟩

/-- **Theorem 2B — Exact Sakharov 1-Loop Minimal-Coupling `R²` Species No-Go:**
In action normalization `L ⊃ (1/2) M̄_Pl² R + (1/2) α_R R²` (so Starobinsky `α_R ≈ 1.120 × 10⁹`
pairs with Birrell–Davies/Vassilevich 1-loop Seeley–DeWitt `a_2` `R²` coefficients per unit
`ln(Λ² / μ²)`: minimally coupled real scalar `1 / (1152 π²)`, conformally coupled scalar `0`,
massless Weyl/Dirac fermion `0`, massless spin-1 gauge boson `0`, massive Proca vector boson
`1 / (1152 π²)`), for ANY per-species 1-loop coefficient `0 < c1 ≤ 1 / (100 * π²)` (absorbing up
to `ln(Λ² / μ²) ≲ 11.5`), achieving Starobinsky's `α_R ≥ 10⁹` (`10⁹ ≤ sakharovR2Coeff Neff c1`)
forces **`9 × 10¹¹ < Neff`** (and at the exact minimally coupled real-scalar / Proca coefficient
`c1 = 1 / (1152 π²)` per unit log forces **`10¹³ < Neff`**), formally ruling out minimal-coupling
1-loop Sakharov induction from `O(10²–10³)` Witness-B / bulk fields! -/
theorem sakharov_oneloop_minimal_r2_species_nogo :
    (∀ Neff c1 : ℝ, 0 < c1 → c1 ≤ 1 / (100 * Real.pi ^ 2) →
      (10 : ℝ) ^ 9 ≤ sakharovR2Coeff Neff c1 → 9 * (10 : ℝ) ^ 11 < Neff) ∧
    (1 / (1152 * Real.pi ^ 2) ≤ 1 / (100 * Real.pi ^ 2) ∧
      ∀ Neff : ℝ, (10 : ℝ) ^ 9 ≤ sakharovR2Coeff Neff (1 / (1152 * Real.pi ^ 2)) →
        (10 : ℝ) ^ 13 < Neff) := by
  have hpi3 : (3 : ℝ) < Real.pi := Real.pi_gt_three
  have hpi2 : (9 : ℝ) < Real.pi ^ 2 := by nlinarith
  refine ⟨?_, ?_, ?_⟩
  · intro Neff c1 hc1 hc1_le hbig
    unfold sakharovR2Coeff at hbig
    have hNeff_pos : 0 < Neff := by
      by_contra hle
      push Not at hle
      have : Neff * c1 ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hle hc1.le
      linarith
    have hbound : (10 : ℝ) ^ 9 ≤ Neff * (1 / (100 * Real.pi ^ 2)) :=
      le_trans hbig (mul_le_mul_of_nonneg_left hc1_le hNeff_pos.le)
    have hmul : (10 : ℝ) ^ 9 * (100 * Real.pi ^ 2) ≤ Neff := by
      have hpos : 0 < 100 * Real.pi ^ 2 := by positivity
      have h1 : (10 : ℝ) ^ 9 * (100 * Real.pi ^ 2) ≤
          Neff * (1 / (100 * Real.pi ^ 2)) * (100 * Real.pi ^ 2) :=
        mul_le_mul_of_nonneg_right hbound hpos.le
      have h2 : Neff * (1 / (100 * Real.pi ^ 2)) * (100 * Real.pi ^ 2) = Neff := by
        field_simp [hpos.ne']
      linarith
    nlinarith
  · exact div_le_div_of_nonneg_left (by norm_num) (by positivity) (by nlinarith)
  · intro Neff hbig
    unfold sakharovR2Coeff at hbig
    have hpos : 0 < 1152 * Real.pi ^ 2 := by positivity
    have h1 : (10 : ℝ) ^ 9 * (1152 * Real.pi ^ 2) ≤
        Neff * (1 / (1152 * Real.pi ^ 2)) * (1152 * Real.pi ^ 2) :=
      mul_le_mul_of_nonneg_right hbig hpos.le
    have h2 : Neff * (1 / (1152 * Real.pi ^ 2)) * (1152 * Real.pi ^ 2) = Neff := by
      field_simp [hpos.ne']
    nlinarith

/-- **Theorem 2C — Exact Non-Minimal `F_Bessel(K)` Metric-Formalism Perturbative Inflation &
Reheating Unitarity Corridor (`M̄_Pl = 1`, `Λ_unit^vac = 1 / ξ`):**
Evaluates the **Metric-formalism vacuum/reheating** perturbative unitarity cutoff `Λ_unit^vac = 1/ξ`
(from the Einstein-frame dim-6 operator `∝ ξ² K² (∂K)² / M̄_Pl²`, matching `C(K) = (1/2) K² + O(K⁴)`
at small `K`; in Palatini formalism the vacuum cutoff is `M̄_Pl / √ξ`, and in Metric formalism during
large-field plateau inflation the background cutoff rises to `~ M̄_Pl / √ξ`, so `H_inf < 1 / ξ` is a
conservative inflation bound for `ξ > 1` while `V_0^{1/4} < 1 / ξ` is the binding reheating/preheating
Metric-formalism unitarity criterion):
1. **Exact `ξ`-Independent Inflation-Era Unitarity Ratio:** For ALL `lamK > 0, ξ > 0`:
   `unitarityCutoff ξ / hubblePlateau lamK ξ = Real.sqrt (3 / lamK)` and
   `hubblePlateau lamK ξ < unitarityCutoff ξ ↔ lamK < 3`;
2. **Exact Reheating-Era Unitarity Biconditionals (`V0 := lamK / ξ²`):** For ALL `lamK > 0, ξ > 0`:
   `energyScalePlateau lamK ξ < unitarityCutoff ξ ↔ lamK * ξ ^ 2 < 1`,
   `↔ lamK < Real.sqrt V0`, AND `↔ ξ < V0 ^ (-(1 : ℝ) / 4)`;
3. **Witness-B 2-Loop Radiative Quartic Unitarity Certificate (`lamK = 506 / 10⁸`, `ξ = 213`):**
   - Planck plateau height `11 / 10¹¹ < lamK / ξ² < 12 / 10¹¹`,
   - `> 700×` conservative inflation margin `700 < unitarityCutoff 213 / hubblePlateau (506 / 10⁸) 213`,
   - `> 1.4×` binding Metric-formalism reheating margin `14 / 10 < unitarityCutoff 213 / energyScalePlateau (506 / 10⁸) 213`,
   - strict sub-cutoff hierarchy `hubblePlateau < unitarityCutoff`, `energyScalePlateau < unitarityCutoff`,
     and Planck reheating ceiling `307 < (1116 / 10¹³)^(-1/4)`. -/
theorem nonminimal_inflation_and_reheating_unitarity_corridor :
    (∀ lamK ξ : ℝ, 0 < lamK → 0 < ξ →
      unitarityCutoff ξ / hubblePlateau lamK ξ = Real.sqrt (3 / lamK) ∧
      (hubblePlateau lamK ξ < unitarityCutoff ξ ↔ lamK < 3)) ∧
    (∀ lamK ξ : ℝ, 0 < lamK → 0 < ξ →
      let V0 : ℝ := lamK / ξ ^ 2
      (energyScalePlateau lamK ξ < unitarityCutoff ξ ↔ lamK * ξ ^ 2 < 1) ∧
      (energyScalePlateau lamK ξ < unitarityCutoff ξ ↔ lamK < Real.sqrt V0) ∧
      (energyScalePlateau lamK ξ < unitarityCutoff ξ ↔ ξ < V0 ^ (-(1 : ℝ) / 4))) ∧
    ((11 / (10 : ℝ) ^ 11 < (506 / (10 : ℝ) ^ 8) / 213 ^ 2 ∧
      (506 / (10 : ℝ) ^ 8) / 213 ^ 2 < 12 / (10 : ℝ) ^ 11) ∧
      (700 : ℝ) < unitarityCutoff 213 / hubblePlateau (506 / (10 : ℝ) ^ 8) 213 ∧
      (14 / 10 : ℝ) < unitarityCutoff 213 / energyScalePlateau (506 / (10 : ℝ) ^ 8) 213 ∧
      hubblePlateau (506 / (10 : ℝ) ^ 8) 213 < unitarityCutoff 213 ∧
      energyScalePlateau (506 / (10 : ℝ) ^ 8) 213 < unitarityCutoff 213 ∧
      (307 : ℝ) < (1116 / (10 : ℝ) ^ 13) ^ (-(1 : ℝ) / 4)) := by
  have hinf : ∀ lamK ξ : ℝ, 0 < lamK → 0 < ξ →
      unitarityCutoff ξ / hubblePlateau lamK ξ = Real.sqrt (3 / lamK) ∧
      (hubblePlateau lamK ξ < unitarityCutoff ξ ↔ lamK < 3) := by
    intro lamK ξ hlam hξ
    have hH_eq : hubblePlateau lamK ξ = Real.sqrt (lamK / 3) / ξ := by
      unfold hubblePlateau
      have harg : lamK / (3 * ξ ^ 2) = (lamK / 3) / ξ ^ 2 := by ring
      rw [harg, Real.sqrt_div (by positivity), Real.sqrt_sq hξ.le]
    have hrat : unitarityCutoff ξ / hubblePlateau lamK ξ = Real.sqrt (3 / lamK) := by
      rw [hH_eq]
      unfold unitarityCutoff
      have hs_pos : 0 < Real.sqrt (lamK / 3) := Real.sqrt_pos.mpr (by positivity)
      have hstep : (1 / ξ) / (Real.sqrt (lamK / 3) / ξ) = 1 / Real.sqrt (lamK / 3) := by
        field_simp [hξ.ne', hs_pos.ne']
      rw [hstep]
      have hinv_sqrt : 1 / Real.sqrt (lamK / 3) = Real.sqrt (3 / lamK) := by
        rw [Real.sqrt_div (by positivity), Real.sqrt_div (by positivity)]
        have hs3 : 0 < Real.sqrt 3 := Real.sqrt_pos.mpr (by norm_num)
        have hsl : 0 < Real.sqrt lamK := Real.sqrt_pos.mpr hlam
        field_simp [hs3.ne', hsl.ne']
      exact hinv_sqrt
    have hiff : hubblePlateau lamK ξ < unitarityCutoff ξ ↔ lamK < 3 := by
      rw [hH_eq]
      unfold unitarityCutoff
      rw [div_lt_div_iff_of_pos_right hξ]
      constructor
      · intro h
        have hsq := pow_lt_pow_left₀ h (Real.sqrt_nonneg _) (by norm_num : 2 ≠ 0)
        rw [Real.sq_sqrt (by positivity)] at hsq
        linarith
      · intro h
        rw [Real.sqrt_lt' (by norm_num)]
        linarith
    exact ⟨hrat, hiff⟩
  have hreh : ∀ lamK ξ : ℝ, 0 < lamK → 0 < ξ →
      let V0 : ℝ := lamK / ξ ^ 2
      (energyScalePlateau lamK ξ < unitarityCutoff ξ ↔ lamK * ξ ^ 2 < 1) ∧
      (energyScalePlateau lamK ξ < unitarityCutoff ξ ↔ lamK < Real.sqrt V0) ∧
      (energyScalePlateau lamK ξ < unitarityCutoff ξ ↔ ξ < V0 ^ (-(1 : ℝ) / 4)) := by
    intro lamK ξ hlam hξ
    dsimp only
    set V0 : ℝ := lamK / ξ ^ 2
    have hV0_pos : 0 < V0 := by positivity
    have hE_pos : 0 < energyScalePlateau lamK ξ := Real.rpow_pos_of_pos hV0_pos _
    have hU_pos : 0 < unitarityCutoff ξ := by unfold unitarityCutoff; positivity
    have hE4 : (energyScalePlateau lamK ξ) ^ 4 = V0 := by
      unfold energyScalePlateau
      rw [← Real.rpow_natCast, ← Real.rpow_mul hV0_pos.le]
      norm_num
    have hU4 : (unitarityCutoff ξ) ^ 4 = 1 / ξ ^ 4 := by
      unfold unitarityCutoff; rw [div_pow, one_pow]
    have hiff1 : energyScalePlateau lamK ξ < unitarityCutoff ξ ↔ lamK * ξ ^ 2 < 1 := by
      constructor
      · intro h
        have h4 : (energyScalePlateau lamK ξ) ^ 4 < (unitarityCutoff ξ) ^ 4 :=
          pow_lt_pow_left₀ h hE_pos.le (by norm_num)
        rw [hE4, hU4] at h4
        have hmul : V0 * ξ ^ 4 < (1 / ξ ^ 4) * ξ ^ 4 :=
          mul_lt_mul_of_pos_right h4 (by positivity)
        have hL : V0 * ξ ^ 4 = lamK * ξ ^ 2 := by
          dsimp only [V0]; field_simp [hξ.ne']
        have hR : (1 / ξ ^ 4) * ξ ^ 4 = 1 := by field_simp [hξ.ne']
        linarith
      · intro h
        have h4 : V0 < 1 / ξ ^ 4 := by
          rw [lt_div_iff₀ (by positivity)]
          have hL : V0 * ξ ^ 4 = lamK * ξ ^ 2 := by
            dsimp only [V0]; field_simp [hξ.ne']
          linarith
        have h4' : (energyScalePlateau lamK ξ) ^ 4 < (unitarityCutoff ξ) ^ 4 := by
          rw [hE4, hU4]; exact h4
        by_contra hge
        push Not at hge
        have : (unitarityCutoff ξ) ^ 4 ≤ (energyScalePlateau lamK ξ) ^ 4 :=
          pow_le_pow_left₀ hU_pos.le hge 4
        linarith
    have hiff2 : energyScalePlateau lamK ξ < unitarityCutoff ξ ↔ lamK < Real.sqrt V0 := by
      rw [hiff1]
      constructor
      · intro h
        rw [Real.lt_sqrt hlam.le]
        have hV0_eq : lamK ^ 2 < V0 := by
          dsimp only [V0]
          rw [lt_div_iff₀ (sq_pos_of_pos hξ)]
          nlinarith
        exact hV0_eq
      · intro h
        have hsq : lamK ^ 2 < V0 := by
          have := pow_lt_pow_left₀ h hlam.le (by norm_num : 2 ≠ 0)
          rwa [Real.sq_sqrt hV0_pos.le] at this
        dsimp only [V0] at hsq
        rw [lt_div_iff₀ (sq_pos_of_pos hξ)] at hsq
        nlinarith
    have hiff3 : energyScalePlateau lamK ξ < unitarityCutoff ξ ↔ ξ < V0 ^ (-(1 : ℝ) / 4) := by
      unfold energyScalePlateau unitarityCutoff
      have hneg : V0 ^ (-(1 : ℝ) / 4) = 1 / V0 ^ ((1 : ℝ) / 4) := by
        have heq : (-(1 : ℝ) / 4) = -((1 : ℝ) / 4) := by ring
        rw [heq, Real.rpow_neg hV0_pos.le, ← one_div]
      rw [hneg, lt_div_iff₀ hξ, lt_div_iff₀ (Real.rpow_pos_of_pos hV0_pos _), mul_comm]
    exact ⟨hiff1, hiff2, hiff3⟩
  refine ⟨hinf, hreh, ?_⟩
  have hlam : (0 : ℝ) < 506 / (10 : ℝ) ^ 8 := by positivity
  have hξ : (0 : ℝ) < 213 := by norm_num
  have hplat : 11 / (10 : ℝ) ^ 11 < (506 / (10 : ℝ) ^ 8) / 213 ^ 2 ∧
      (506 / (10 : ℝ) ^ 8) / 213 ^ 2 < 12 / (10 : ℝ) ^ 11 := by
    constructor <;> norm_num
  have hinf_margin : (700 : ℝ) < unitarityCutoff 213 / hubblePlateau (506 / (10 : ℝ) ^ 8) 213 := by
    rw [(hinf _ _ hlam hξ).1, Real.lt_sqrt (by norm_num)]
    norm_num
  have hreh_margin : (14 / 10 : ℝ) <
      unitarityCutoff 213 / energyScalePlateau (506 / (10 : ℝ) ^ 8) 213 := by
    have hV0 : (0 : ℝ) < (506 / (10 : ℝ) ^ 8) / 213 ^ 2 := by positivity
    have hE_pos : 0 < energyScalePlateau (506 / (10 : ℝ) ^ 8) 213 :=
      Real.rpow_pos_of_pos hV0 _
    rw [lt_div_iff₀ hE_pos]
    have hE4 : (energyScalePlateau (506 / (10 : ℝ) ^ 8) 213) ^ 4 =
        (506 / (10 : ℝ) ^ 8) / 213 ^ 2 := by
      unfold energyScalePlateau
      rw [← Real.rpow_natCast, ← Real.rpow_mul hV0.le]
      norm_num
    have hU4 : (unitarityCutoff 213) ^ 4 = 1 / (213 : ℝ) ^ 4 := by
      unfold unitarityCutoff; rw [div_pow, one_pow]
    have hpow : ((14 / 10 : ℝ) * energyScalePlateau (506 / (10 : ℝ) ^ 8) 213) ^ 4 <
        (unitarityCutoff 213) ^ 4 := by
      rw [mul_pow, hE4, hU4]; norm_num
    by_contra hge
    push Not at hge
    have hU_pos : 0 < unitarityCutoff 213 := by unfold unitarityCutoff; norm_num
    have := pow_le_pow_left₀ hU_pos.le hge 4
    linarith
  have hsub_H : hubblePlateau (506 / (10 : ℝ) ^ 8) 213 < unitarityCutoff 213 :=
    (hinf _ _ hlam hξ).2.mpr (by norm_num)
  have hsub_E : energyScalePlateau (506 / (10 : ℝ) ^ 8) 213 < unitarityCutoff 213 :=
    (hreh _ _ hlam hξ).1.mpr (by norm_num)
  have hceil : (307 : ℝ) < (1116 / (10 : ℝ) ^ 13) ^ (-(1 : ℝ) / 4) := by
    have hV : (0 : ℝ) < 1116 / (10 : ℝ) ^ 13 := by positivity
    have hneg : (1116 / (10 : ℝ) ^ 13) ^ (-(1 : ℝ) / 4) =
        1 / (1116 / (10 : ℝ) ^ 13) ^ ((1 : ℝ) / 4) := by
      have heq : (-(1 : ℝ) / 4) = -((1 : ℝ) / 4) := by ring
      rw [heq, Real.rpow_neg hV.le, ← one_div]
    rw [hneg, lt_div_iff₀ (Real.rpow_pos_of_pos hV _)]
    have hV4 : ((1116 / (10 : ℝ) ^ 13) ^ ((1 : ℝ) / 4)) ^ 4 = 1116 / (10 : ℝ) ^ 13 := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul hV.le]
      norm_num
    have h4 : ((307 : ℝ) * (1116 / (10 : ℝ) ^ 13) ^ ((1 : ℝ) / 4)) ^ 4 < 1 ^ 4 := by
      rw [mul_pow, hV4]
      norm_num
    by_contra hge
    push Not at hge
    have := pow_le_pow_left₀ (by norm_num : (0 : ℝ) ≤ 1) hge 4
    linarith
  exact ⟨hplat, hinf_margin, hreh_margin, hsub_H, hsub_E, hceil⟩

/-- **Part 2 Headline Theorem (Module 61, `.mathematics`, chaining Mod 57):**
Combines the primordial horizon-entropy radius identity & Planck/BK18/Starobinsky bounds (chained
directly to Mod 57's `S_dS · A_s · r = 16`), the exact Sakharov 1-loop minimal-coupling `R²`
species no-go (`N_eff > 9 × 10¹¹`; `> 10¹³` for minimal scalars), and the exact non-minimal
`F_Bessel(K)` perturbative inflation & reheating unitarity corridor with Witness-B 2-loop
radiative quartic certificate (`lamK = 506 / 10⁸`, `ξ = 213`, `> 700×` inflation & `> 1.4×`
reheating unitarity margins). -/
theorem primordial_horizon_sakharov_nogo_and_unitarity_corridor :
    ((∀ SdS As r : ℝ, 0 < SdS → 0 < As → 0 < r → SdS * As * r = 16 →
        horizonRadiusPl SdS = Real.sqrt (2 / (As * r)) / Real.pi) ∧
      (∀ α V_0 M_Pl x : ℝ, 0 < α → 0 < V_0 → 0 < M_Pl → 0 < x →
        deSitterEntropy M_Pl (starobinskyPot V_0 x) *
          scalarAmplitudeAs α V_0 M_Pl x * tensorToScalarR α x = 16 ∧
        horizonRadiusPl (deSitterEntropy M_Pl (starobinskyPot V_0 x)) =
          Real.sqrt (2 / (scalarAmplitudeAs α V_0 M_Pl x * tensorToScalarR α x)) / Real.pi) ∧
      (∀ SdS r : ℝ, 0 < r → r ≤ 36 / 1000 → SdS * (21 / (10 : ℝ) ^ 10) * r = 16 →
        2 * (10 : ℝ) ^ 11 < SdS ∧ 5 * (10 : ℝ) ^ 4 < horizonRadiusPl SdS) ∧
      (∀ SdS : ℝ, SdS * (21 / (10 : ℝ) ^ 10) * (355 / 100000) = 16 →
        2 * (10 : ℝ) ^ 12 < SdS ∧ 16 * (10 : ℝ) ^ 4 < horizonRadiusPl SdS)) ∧
    ((∀ Neff c1 : ℝ, 0 < c1 → c1 ≤ 1 / (100 * Real.pi ^ 2) →
        (10 : ℝ) ^ 9 ≤ sakharovR2Coeff Neff c1 → 9 * (10 : ℝ) ^ 11 < Neff) ∧
      (1 / (1152 * Real.pi ^ 2) ≤ 1 / (100 * Real.pi ^ 2) ∧
        ∀ Neff : ℝ, (10 : ℝ) ^ 9 ≤ sakharovR2Coeff Neff (1 / (1152 * Real.pi ^ 2)) →
          (10 : ℝ) ^ 13 < Neff)) ∧
    ((∀ lamK ξ : ℝ, 0 < lamK → 0 < ξ →
        unitarityCutoff ξ / hubblePlateau lamK ξ = Real.sqrt (3 / lamK) ∧
        (hubblePlateau lamK ξ < unitarityCutoff ξ ↔ lamK < 3)) ∧
      (∀ lamK ξ : ℝ, 0 < lamK → 0 < ξ →
        let V0 : ℝ := lamK / ξ ^ 2
        (energyScalePlateau lamK ξ < unitarityCutoff ξ ↔ lamK * ξ ^ 2 < 1) ∧
        (energyScalePlateau lamK ξ < unitarityCutoff ξ ↔ lamK < Real.sqrt V0) ∧
        (energyScalePlateau lamK ξ < unitarityCutoff ξ ↔ ξ < V0 ^ (-(1 : ℝ) / 4))) ∧
      ((11 / (10 : ℝ) ^ 11 < (506 / (10 : ℝ) ^ 8) / 213 ^ 2 ∧
        (506 / (10 : ℝ) ^ 8) / 213 ^ 2 < 12 / (10 : ℝ) ^ 11) ∧
        (700 : ℝ) < unitarityCutoff 213 / hubblePlateau (506 / (10 : ℝ) ^ 8) 213 ∧
        (14 / 10 : ℝ) < unitarityCutoff 213 / energyScalePlateau (506 / (10 : ℝ) ^ 8) 213 ∧
        hubblePlateau (506 / (10 : ℝ) ^ 8) 213 < unitarityCutoff 213 ∧
        energyScalePlateau (506 / (10 : ℝ) ^ 8) 213 < unitarityCutoff 213 ∧
        (307 : ℝ) < (1116 / (10 : ℝ) ^ 13) ^ (-(1 : ℝ) / 4))) :=
  ⟨primordial_horizon_entropy_and_radius_bounds,
   sakharov_oneloop_minimal_r2_species_nogo,
   nonminimal_inflation_and_reheating_unitarity_corridor⟩

end PrimordialHorizonSakharovAndUnitarity

/-! ## Part 3 — Exact Kaloper–Padilla Turnaround Ceiling, Ghost-Free `F(K) R` Phantom Crossing & Stage-IV Void-Lensing Discriminator -/

section DarkEnergyClosure

/-- Self-consistent Kaloper–Padilla future-turnaround dark-energy equation `sinh(2 u) - 3 u = 0`
for dimensionless epoch parameter `u > 0`. -/
def kpTurnaroundEq (u : ℝ) : ℝ := Real.sinh (2 * u) - 3 * u

/-- Dark-energy density fraction `Ω_Λ(u) = sinh²(u) / cosh²(u) = tanh²(u)` at dimensionless
epoch `u`. -/
def kpOmegaLambda (u : ℝ) : ℝ := (Real.sinh u) ^ 2 / (Real.cosh u) ^ 2

/-- Numerator `Q_s = F² K_E = F + (3 / 2) (F')²` of the exact Einstein-frame scalar kinetic
coefficient `K_E = Q_s / F²` under Weyl rescaling `g̃_μν = F g_μν` of the Jordan-frame action
`L = (1 / 2) F(K) R - (1 / 2) (∂K)² - V(K)` (in reduced Planck units `M̄_Pl = 1`); strictly
positivity-equivalent to `K_E > 0` whenever `F > 0`. -/
def jordanKineticQs (F dF : ℝ) : ℝ := F + (3 / 2) * dF ^ 2

/-- Effective dark-energy enthalpy density `(ρ_DE + p_DE)_eff = (2 X + F̈ - H Ḟ) / F` in the
Jordan frame (pure scalar + non-minimal `F(K) R` sector in reduced Planck units `M̄_Pl = 1`). -/
def jordanEnthalpy (F X Fddot H Fdot : ℝ) : ℝ := (2 * X + Fddot - H * Fdot) / F

/-- Stage-IV unscreened cosmic-void Weyl-potential **lensing coupling shift**
`ΔG_light / G_N = Σ - 1 = 1 / F - 1` relative to GR / CPL (`F = 1 ↦ 0`), distinct from the
non-relativistic matter clustering coupling
`G_matter / G_N = (1 / F) * (F + 2 (F')²) / (F + (3 / 2) (F')²)`. -/
def voidLensingShift (F : ℝ) : ℝ := 1 / F - 1

lemma kpTurnaroundEq_derivs (u : ℝ) :
    HasDerivAt kpTurnaroundEq (2 * Real.cosh (2 * u) - 3) u ∧
    HasDerivAt (fun t => 2 * Real.cosh (2 * t) - 3) (4 * Real.sinh (2 * u)) u := by
  have h2 : HasDerivAt (fun t : ℝ => 2 * t) 2 u := by
    simpa using (hasDerivAt_id u).const_mul (2 : ℝ)
  constructor
  · have hs : HasDerivAt (fun t : ℝ => Real.sinh (2 * t)) (Real.cosh (2 * u) * 2) u :=
      (Real.hasDerivAt_sinh (2 * u)).comp u h2
    have h3 : HasDerivAt (fun t : ℝ => 3 * t) 3 u := by
      simpa using (hasDerivAt_id u).const_mul (3 : ℝ)
    convert hs.sub h3 using 1
    ring
  · have hc : HasDerivAt (fun t : ℝ => Real.cosh (2 * t)) (Real.sinh (2 * u) * 2) u :=
      (Real.hasDerivAt_cosh (2 * u)).comp u h2
    have hc2 := (hc.const_mul (2 : ℝ)).sub_const (3 : ℝ)
    convert hc2 using 1
    ring

lemma kpTurnaroundEq_deriv_strictMonoOn :
    StrictMonoOn (fun t : ℝ => 2 * Real.cosh (2 * t) - 3) (Set.Ici (0 : ℝ)) := by
  refine strictMonoOn_of_deriv_pos (convex_Ici (0 : ℝ)) ?_ ?_
  · exact (continuous_iff_continuousAt.mpr
      (fun u => (kpTurnaroundEq_derivs u).2.continuousAt)).continuousOn
  · intro u hu
    rw [interior_Ici, Set.mem_Ioi] at hu
    rw [(kpTurnaroundEq_derivs u).2.deriv]
    have hsinh : 0 < Real.sinh (2 * u) := Real.sinh_pos_iff.mpr (by linarith)
    linarith

lemma kpTurnaroundEq_endpoint_signs :
    kpTurnaroundEq 0 = 0 ∧
    kpTurnaroundEq (4 / 5) < 0 ∧
    0 < kpTurnaroundEq (82 / 100) ∧
    Real.exp (2 * (82 / 100 : ℝ)) < 26 / 5 := by
  have he_lo : (271 / 100 : ℝ) < Real.exp 1 := by linarith [Real.exp_one_gt_d9]
  have he_hi : Real.exp 1 < 68 / 25 := by linarith [Real.exp_one_lt_d9]
  have hexp_lo_lt5 : Real.exp (8 / 5 : ℝ) < 5 := by
    have hpow : (Real.exp (8 / 5 : ℝ)) ^ 5 < (5 : ℝ) ^ 5 := by
      have h1 : (Real.exp (8 / 5 : ℝ)) ^ 5 = (Real.exp 1) ^ 8 := by
        rw [← Real.exp_nat_mul, ← Real.exp_nat_mul]
        congr 1; norm_num
      rw [h1]
      have h2 : (Real.exp 1) ^ 8 < (68 / 25 : ℝ) ^ 8 :=
        pow_lt_pow_left₀ he_hi (Real.exp_pos 1).le (by norm_num)
      have h3 : (68 / 25 : ℝ) ^ 8 < (5 : ℝ) ^ 5 := by norm_num
      linarith
    by_contra hge
    push Not at hge
    have := pow_le_pow_left₀ (by norm_num : (0 : ℝ) ≤ 5) hge 5
    linarith
  have hexp_hi_gt : (41 / 8 : ℝ) < Real.exp (41 / 25 : ℝ) := by
    have hpow : (41 / 8 : ℝ) ^ 25 < (Real.exp (41 / 25 : ℝ)) ^ 25 := by
      have h1 : (Real.exp (41 / 25 : ℝ)) ^ 25 = (Real.exp 1) ^ 41 := by
        rw [← Real.exp_nat_mul, ← Real.exp_nat_mul]
        congr 1; norm_num
      rw [h1]
      have h2 : (271 / 100 : ℝ) ^ 41 < (Real.exp 1) ^ 41 :=
        pow_lt_pow_left₀ he_lo (by norm_num) (by norm_num)
      have h3 : (41 / 8 : ℝ) ^ 25 < (271 / 100 : ℝ) ^ 41 := by norm_num
      linarith
    by_contra hle
    push Not at hle
    have := pow_le_pow_left₀ (Real.exp_pos _).le hle 25
    linarith
  have hexp_hi_lt : Real.exp (41 / 25 : ℝ) < 26 / 5 := by
    have hpow : (Real.exp (41 / 25 : ℝ)) ^ 25 < (26 / 5 : ℝ) ^ 25 := by
      have h1 : (Real.exp (41 / 25 : ℝ)) ^ 25 = (Real.exp 1) ^ 41 := by
        rw [← Real.exp_nat_mul, ← Real.exp_nat_mul]
        congr 1; norm_num
      rw [h1]
      have h2 : (Real.exp 1) ^ 41 < (68 / 25 : ℝ) ^ 41 :=
        pow_lt_pow_left₀ he_hi (Real.exp_pos 1).le (by norm_num)
      have h3 : (68 / 25 : ℝ) ^ 41 < (26 / 5 : ℝ) ^ 25 := by norm_num
      linarith
    by_contra hge
    push Not at hge
    have := pow_le_pow_left₀ (by norm_num : (0 : ℝ) ≤ 26 / 5) hge 25
    linarith
  refine ⟨?_, ?_, ?_, ?_⟩
  · unfold kpTurnaroundEq; simp
  · unfold kpTurnaroundEq
    have h2 : 2 * (4 / 5 : ℝ) = 8 / 5 := by norm_num
    rw [h2, Real.sinh_eq, Real.exp_neg]
    have hepos : 0 < Real.exp (8 / 5 : ℝ) := Real.exp_pos _
    have hinv : (5 : ℝ)⁻¹ < (Real.exp (8 / 5 : ℝ))⁻¹ :=
      inv_strictAnti₀ hepos hexp_lo_lt5
    linarith
  · unfold kpTurnaroundEq
    have h2 : 2 * (82 / 100 : ℝ) = 41 / 25 := by norm_num
    rw [h2, Real.sinh_eq, Real.exp_neg]
    have hinv : (Real.exp (41 / 25 : ℝ))⁻¹ < (41 / 8 : ℝ)⁻¹ :=
      inv_strictAnti₀ (by norm_num) hexp_hi_gt
    linarith
  · have h2 : 2 * (82 / 100 : ℝ) = 41 / 25 := by norm_num
    rw [h2]
    exact hexp_hi_lt

lemma kpOmegaLambda_eq_exp (u : ℝ) :
    kpOmegaLambda u = ((Real.exp (2 * u) - 1) / (Real.exp (2 * u) + 1)) ^ 2 := by
  unfold kpOmegaLambda
  rw [← div_pow, Real.sinh_eq, Real.cosh_eq, Real.exp_neg]
  have he : 0 < Real.exp u := Real.exp_pos u
  have hden1 : Real.exp u + (Real.exp u)⁻¹ ≠ 0 := by positivity
  have hden2 : Real.exp (2 * u) + 1 ≠ 0 := by positivity
  have h2u : Real.exp (2 * u) = Real.exp u * Real.exp u := by
    rw [← Real.exp_add]; congr 1; ring
  congr 1
  rw [h2u]
  field_simp [he.ne', hden1, hden2]

/-- **Theorem 3A — Exact Kaloper–Padilla Self-Consistent Turnaround Ceiling
(`Ω_Λ < 0.46 < 0.685`):**
1. Exact 1st and 2nd derivatives of `kpTurnaroundEq u = sinh(2 u) - 3 u`;
2. Exact root bracket `kpTurnaroundEq 0 = 0`, `kpTurnaroundEq (4 / 5) < 0`,
   `0 < kpTurnaroundEq (82 / 100)`;
3. Existence and uniqueness of the positive turnaround root
   `∃! u_star : ℝ, 0 < u_star ∧ kpTurnaroundEq u_star = 0`;
4. For the unique positive root `u_star`: `4 / 5 < u_star < 82 / 100` (`u_* ≈ 0.811066`),
   `kpTurnaroundEq < 0` on `(0, u_star)` and `0 < kpTurnaroundEq` on `(u_star, ∞)`, and the exact
   ceiling **`kpOmegaLambda u_star < 46 / 100`** (`≈ 0.4491 < 0.685` Planck — proving bare
   constant-`V` future-turnaround sequestering CANNOT reach observed dark energy!). -/
theorem kaloper_padilla_turnaround_ceiling :
    (∀ u : ℝ, HasDerivAt kpTurnaroundEq (2 * Real.cosh (2 * u) - 3) u ∧
      HasDerivAt (fun t => 2 * Real.cosh (2 * t) - 3) (4 * Real.sinh (2 * u)) u) ∧
    (kpTurnaroundEq 0 = 0 ∧ kpTurnaroundEq (4 / 5) < 0 ∧ 0 < kpTurnaroundEq (82 / 100)) ∧
    (∃! u_star : ℝ, 0 < u_star ∧ kpTurnaroundEq u_star = 0) ∧
    (∀ u_star : ℝ, 0 < u_star → kpTurnaroundEq u_star = 0 →
      (4 / 5 : ℝ) < u_star ∧ u_star < 82 / 100 ∧
      (∀ u : ℝ, 0 < u → u < u_star → kpTurnaroundEq u < 0) ∧
      (∀ u : ℝ, u_star < u → 0 < kpTurnaroundEq u) ∧
      kpOmegaLambda u_star < 46 / 100 ∧
      kpOmegaLambda u_star < 685 / 1000) := by
  have hsign := kpTurnaroundEq_endpoint_signs
  have hcont : Continuous kpTurnaroundEq :=
    continuous_iff_continuousAt.mpr (fun u => (kpTurnaroundEq_derivs u).1.continuousAt)
  -- Strict-convexity secant inequality on [0, ∞) from MVT + StrictMonoOn of derivative
  have hsec : ∀ a x b : ℝ, 0 ≤ a → a < x → x < b →
      (kpTurnaroundEq x - kpTurnaroundEq a) / (x - a) <
        (kpTurnaroundEq b - kpTurnaroundEq x) / (b - x) := by
    intro a x b ha hax hxb
    obtain ⟨c1, ⟨hc1a, hc1x⟩, hc1eq⟩ :=
      exists_hasDerivAt_eq_slope kpTurnaroundEq (fun t => 2 * Real.cosh (2 * t) - 3) hax
        hcont.continuousOn (fun t _ => (kpTurnaroundEq_derivs t).1)
    obtain ⟨c2, ⟨hc2x, hc2b⟩, hc2eq⟩ :=
      exists_hasDerivAt_eq_slope kpTurnaroundEq (fun t => 2 * Real.cosh (2 * t) - 3) hxb
        hcont.continuousOn (fun t _ => (kpTurnaroundEq_derivs t).1)
    rw [← hc1eq, ← hc2eq]
    exact kpTurnaroundEq_deriv_strictMonoOn
      (Set.mem_Ici.mpr (by linarith)) (Set.mem_Ici.mpr (by linarith)) (lt_trans hc1x hc2x)
  -- Sign on (0, u_star) and (u_star, ∞) for ANY positive root u_star
  have hroot_props : ∀ u_star : ℝ, 0 < u_star → kpTurnaroundEq u_star = 0 →
      (∀ u : ℝ, 0 < u → u < u_star → kpTurnaroundEq u < 0) ∧
      (∀ u : ℝ, u_star < u → 0 < kpTurnaroundEq u) := by
    intro u_star hu_pos hu_zero
    constructor
    · intro u hu_pos' hu_lt
      have hs := hsec 0 u u_star (le_refl 0) hu_pos' hu_lt
      rw [hsign.1, hu_zero, sub_zero, zero_sub, sub_zero] at hs
      have h1 : 0 < u_star - u := sub_pos.mpr hu_lt
      rw [div_lt_div_iff₀ hu_pos' h1] at hs
      nlinarith
    · intro u hu_gt
      have hs := hsec 0 u_star u (le_refl 0) hu_pos hu_gt
      rw [hsign.1, hu_zero, sub_zero, sub_zero, sub_zero, zero_div] at hs
      have h1 : 0 < u - u_star := sub_pos.mpr hu_gt
      exact (div_pos_iff_of_pos_right h1).mp hs
  -- Existence by IVT on [4/5, 82/100]
  have hex : ∃ u_star : ℝ, (4 / 5 : ℝ) ≤ u_star ∧ u_star ≤ 82 / 100 ∧
      kpTurnaroundEq u_star = 0 := by
    have hmem : (0 : ℝ) ∈ Set.Icc (kpTurnaroundEq (4 / 5)) (kpTurnaroundEq (82 / 100)) :=
      ⟨hsign.2.1.le, hsign.2.2.1.le⟩
    obtain ⟨u_star, ⟨hlo, hhi⟩, hu0⟩ :=
      intermediate_value_Icc (by norm_num : (4 / 5 : ℝ) ≤ 82 / 100) hcont.continuousOn hmem
    exact ⟨u_star, hlo, hhi, hu0⟩
  -- Uniqueness of positive root
  have huniq : ∃! u_star : ℝ, 0 < u_star ∧ kpTurnaroundEq u_star = 0 := by
    obtain ⟨u_star, hlo, _, hu0⟩ := hex
    refine ⟨u_star, ⟨by linarith, hu0⟩, ?_⟩
    intro v ⟨hv_pos, hv0⟩
    rcases lt_trichotomy v u_star with hlt | heq | hgt
    · exact absurd hv0 ((hroot_props u_star (by linarith) hu0).1 v hv_pos hlt).ne
    · exact heq
    · exact absurd hv0 ((hroot_props u_star (by linarith) hu0).2 v hgt).ne'
  refine ⟨kpTurnaroundEq_derivs, ⟨hsign.1, hsign.2.1, hsign.2.2.1⟩, huniq, ?_⟩
  intro u_star hu_pos hu0
  have hps := hroot_props u_star hu_pos hu0
  have hlo : (4 / 5 : ℝ) < u_star := by
    by_contra hle
    push Not at hle
    rcases lt_or_eq_of_le hle with hlt | heq
    · exact absurd hsign.2.1 (not_lt.mpr (hps.2 (4 / 5) hlt).le)
    · rw [← heq, hu0] at hsign; exact lt_irrefl 0 hsign.2.1
  have hhi : u_star < 82 / 100 := by
    by_contra hge
    push Not at hge
    rcases lt_or_eq_of_le hge with hlt | heq
    · exact absurd hsign.2.2.1 (not_lt.mpr (hps.1 (82 / 100) (by norm_num) hlt).le)
    · rw [heq, hu0] at hsign; exact lt_irrefl 0 hsign.2.2.1
  have hOm : kpOmegaLambda u_star < 46 / 100 := by
    rw [kpOmegaLambda_eq_exp]
    have he_gt1 : (1 : ℝ) < Real.exp (2 * u_star) := Real.one_lt_exp_iff.mpr (by linarith)
    have he_lt : Real.exp (2 * u_star) < 26 / 5 :=
      lt_trans (Real.exp_lt_exp.mpr (by linarith)) hsign.2.2.2
    have hfrac_lt : (Real.exp (2 * u_star) - 1) / (Real.exp (2 * u_star) + 1) <
        ((26 / 5 : ℝ) - 1) / ((26 / 5 : ℝ) + 1) := by
      rw [div_lt_div_iff₀ (by linarith) (by norm_num)]
      linarith
    have hfrac_pos : 0 < (Real.exp (2 * u_star) - 1) / (Real.exp (2 * u_star) + 1) :=
      div_pos (by linarith) (by linarith)
    have hsq : ((Real.exp (2 * u_star) - 1) / (Real.exp (2 * u_star) + 1)) ^ 2 <
        (((26 / 5 : ℝ) - 1) / ((26 / 5 : ℝ) + 1)) ^ 2 := by
      nlinarith
    have hnum : (((26 / 5 : ℝ) - 1) / ((26 / 5 : ℝ) + 1)) ^ 2 < 46 / 100 := by norm_num
    linarith
  exact ⟨hlo, hhi, hps.1, hps.2, hOm, by linarith⟩

/-- **Theorem 3B — Ghost-Free Jordan-Frame Sakharov `F(K) R` Kinetic Positivity &
Chain-Rule-Consistent Apparent Phantom Crossing:**
1. **100% Ghost-Free Everywhere `F > 0`:** `∀ F dF, 0 < F → F ≤ jordanKineticQs F dF ∧ 0 < jordanKineticQs F dF`
   (positivity-equivalent to Einstein-frame kinetic coefficient `K_E = Q_s / F² > 0`);
2. **Exact Apparent Phantom-Crossing Biconditional:** for `0 < F`,
   `jordanEnthalpy F X Fddot H Fdot < 0 ↔ Fddot - H * Fdot < -(2 * X)`;
3. **Chain-Rule-Consistent Ghost-Free Apparent Phantom-Crossing Witness:** at `F = 1013 / 1000`,
   `dF = 1 / 10`, `Kdot = 1 / 20`, `X = Kdot² / 2 = 1 / 800 > 0`, `Fdot = dF * Kdot = 1 / 200`,
   `H = 1`, `Fddot = 0`, explicitly satisfying the exact single-scalar chain rule
   `Fdot² = 2 * X * dF²`, ghost-free kinetic numerator `jordanKineticQs = 1028 / 1000 > 0`, AND
   apparent phantom crossing `jordanEnthalpy = -(5 / 2026) < 0` (`w_eff < -1` with `X > 0`). -/
theorem jordan_frame_ghost_free_and_apparent_phantom_crossing :
    (∀ F dF : ℝ, 0 < F → F ≤ jordanKineticQs F dF ∧ 0 < jordanKineticQs F dF) ∧
    (∀ F X Fddot H Fdot : ℝ, 0 < F →
      (jordanEnthalpy F X Fddot H Fdot < 0 ↔ Fddot - H * Fdot < -(2 * X))) ∧
    ((0 : ℝ) < 1013 / 1000 ∧ (0 : ℝ) < 1 / 800 ∧
      ((1 / 200 : ℝ) ^ 2 = 2 * (1 / 800) * (1 / 10) ^ 2) ∧
      jordanKineticQs (1013 / 1000) (1 / 10) = 1028 / 1000 ∧
      (1013 / 1000 : ℝ) ≤ jordanKineticQs (1013 / 1000) (1 / 10) ∧
      0 < jordanKineticQs (1013 / 1000) (1 / 10) ∧
      jordanEnthalpy (1013 / 1000) (1 / 800) 0 1 (1 / 200) = -(5 / 2026) ∧
      jordanEnthalpy (1013 / 1000) (1 / 800) 0 1 (1 / 200) < 0) := by
  refine ⟨?_, ?_, ?_⟩
  · intro F dF hF
    unfold jordanKineticQs
    constructor <;> nlinarith
  · intro F X Fddot H Fdot hF
    unfold jordanEnthalpy
    rw [div_neg_iff]
    constructor
    · rintro (⟨_, hneg⟩ | ⟨hnum, _⟩)
      · linarith
      · linarith
    · intro h
      right
      exact ⟨by linarith, hF⟩
  · refine ⟨by norm_num, by norm_num, by norm_num, ?_, ?_, ?_, ?_, ?_⟩
    · unfold jordanKineticQs; norm_num
    · unfold jordanKineticQs; norm_num
    · unfold jordanKineticQs; norm_num
    · unfold jordanEnthalpy; norm_num
    · unfold jordanEnthalpy; norm_num

/-- **Theorem 3C — Exact Stage-IV Cosmic-Void Weyl-Potential Weak-Lensing Discriminator:**
1. Exact GR & CPL null: `voidLensingShift 1 = 0` (`Σ = G_light / G_N = 1`);
2. Strict negative lensing coupling shift `ΔG_light / G_N = Σ - 1 = 1 / F - 1 < 0` in unscreened
   voids whenever `1 < F` (distinct from `G_matter / G_N`);
3. Strict antitonicity on `(0, ∞)`: `StrictAntiOn voidLensingShift (Set.Ioi 0)`;
4. Concrete `F = 1013 / 1000` certificate: `voidLensingShift (1013 / 1000) = -(13 / 1013)` with
   `-(14 / 1000) < voidLensingShift (1013 / 1000) < -(12 / 1000)` (`-1.28%` vs. `0.00%`). -/
theorem stage_iv_cosmic_void_weak_lensing_discriminator :
    voidLensingShift 1 = 0 ∧
    (∀ F : ℝ, 1 < F → voidLensingShift F < 0) ∧
    StrictAntiOn voidLensingShift (Set.Ioi (0 : ℝ)) ∧
    (voidLensingShift (1013 / 1000) = -(13 / 1013) ∧
      -(14 / 1000 : ℝ) < voidLensingShift (1013 / 1000) ∧
      voidLensingShift (1013 / 1000) < -(12 / 1000)) := by
  refine ⟨by unfold voidLensingShift; norm_num, ?_, ?_, ?_⟩
  · intro F hF
    unfold voidLensingShift
    have hlt : 1 / F < 1 := (div_lt_one (by linarith)).mpr hF
    linarith
  · intro F₁ hF₁ F₂ hF₂ hlt
    rw [Set.mem_Ioi] at hF₁ hF₂
    unfold voidLensingShift
    have hdiv : 1 / F₂ < 1 / F₁ := one_div_lt_one_div_of_lt hF₁ hlt
    linarith
  · unfold voidLensingShift
    refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- **Part 3 Headline Theorem (Module 61, `.mathematics`):**
Combines the exact Kaloper–Padilla self-consistent turnaround ceiling (`∃! u_* ∈ (4/5, 82/100)`,
`kpOmegaLambda u_* < 46/100 < 685/1000`), ghost-free Jordan-frame Sakharov `F(K) R` kinetic
numerator positivity (`Q_s = F² K_E ≥ F > 0`) & chain-rule-consistent apparent phantom crossing
(`Fdot² = 2 X dF²`, `w_eff < -1` with `X = 1/800 > 0`), and the exact Stage-IV cosmic-void
Weyl-potential lensing coupling discriminator (`ΔG_light / G_N = Σ - 1 = 1 / F - 1`, `= 0` at
`F = 1`, `< 0` for `F > 1`, `-(13/1013) ∈ (-14/1000, -12/1000)` at `F = 1013/1000`). -/
theorem kaloper_padilla_ceiling_phantom_crossing_and_void_lensing_discriminator :
    ((∀ u : ℝ, HasDerivAt kpTurnaroundEq (2 * Real.cosh (2 * u) - 3) u ∧
        HasDerivAt (fun t => 2 * Real.cosh (2 * t) - 3) (4 * Real.sinh (2 * u)) u) ∧
      (kpTurnaroundEq 0 = 0 ∧ kpTurnaroundEq (4 / 5) < 0 ∧ 0 < kpTurnaroundEq (82 / 100)) ∧
      (∃! u_star : ℝ, 0 < u_star ∧ kpTurnaroundEq u_star = 0) ∧
      (∀ u_star : ℝ, 0 < u_star → kpTurnaroundEq u_star = 0 →
        (4 / 5 : ℝ) < u_star ∧ u_star < 82 / 100 ∧
        (∀ u : ℝ, 0 < u → u < u_star → kpTurnaroundEq u < 0) ∧
        (∀ u : ℝ, u_star < u → 0 < kpTurnaroundEq u) ∧
        kpOmegaLambda u_star < 46 / 100 ∧
        kpOmegaLambda u_star < 685 / 1000)) ∧
    ((∀ F dF : ℝ, 0 < F → F ≤ jordanKineticQs F dF ∧ 0 < jordanKineticQs F dF) ∧
      (∀ F X Fddot H Fdot : ℝ, 0 < F →
        (jordanEnthalpy F X Fddot H Fdot < 0 ↔ Fddot - H * Fdot < -(2 * X))) ∧
      ((0 : ℝ) < 1013 / 1000 ∧ (0 : ℝ) < 1 / 800 ∧
        ((1 / 200 : ℝ) ^ 2 = 2 * (1 / 800) * (1 / 10) ^ 2) ∧
        jordanKineticQs (1013 / 1000) (1 / 10) = 1028 / 1000 ∧
        (1013 / 1000 : ℝ) ≤ jordanKineticQs (1013 / 1000) (1 / 10) ∧
        0 < jordanKineticQs (1013 / 1000) (1 / 10) ∧
        jordanEnthalpy (1013 / 1000) (1 / 800) 0 1 (1 / 200) = -(5 / 2026) ∧
        jordanEnthalpy (1013 / 1000) (1 / 800) 0 1 (1 / 200) < 0)) ∧
    (voidLensingShift 1 = 0 ∧
      (∀ F : ℝ, 1 < F → voidLensingShift F < 0) ∧
      StrictAntiOn voidLensingShift (Set.Ioi (0 : ℝ)) ∧
      (voidLensingShift (1013 / 1000) = -(13 / 1013) ∧
        -(14 / 1000 : ℝ) < voidLensingShift (1013 / 1000) ∧
        voidLensingShift (1013 / 1000) < -(12 / 1000))) :=
  ⟨kaloper_padilla_turnaround_ceiling,
   jordan_frame_ghost_free_and_apparent_phantom_crossing,
   stage_iv_cosmic_void_weak_lensing_discriminator⟩

end DarkEnergyClosure

/-! ## Part 4 — Complete Theoretical-Closure Master Bridge (`.rooted`) -/

section FinalTheoreticalClosuresMaster

/-- **Part 4 Headline Theorem (Module 61, `.rooted` via `Foundation.Rung0.{capital, Spine.clr}`,
`Foundation.Bessel.R0`, Mod 41, Mod 47, Mod 53, Mod 57 & Mod 60) — Complete Theoretical-Closure
Master Bridge:**
Unifies all four final theoretical closures with clean quantifier scoping on ONE `Spine.clr` +
`Coherence Capital` substrate:
1. **Joint `(N_g, n_3, n_8, n_1) = (3, 7, 5, 1)` Generation–Spectrum Uniqueness** wired directly to
   Mod 41's `U(2)` Jarlskog CP vanishing (`N_g ≤ 2 → J = 0`), Mod 41's `U(3)` DFT witness
   (`J = √3 / 18 ≠ 0`), exact `N_g`-invariance `bRatioGen = bRatioAdj`, `N_g ≥ 5` universal no-go,
   `N_g = 4 → n1 ≥ 61` singlet wall, `N_g = 2` necessity witness `(5, 2, 1)`, exact 15-Weyl
   uniqueness in `ℕ⁴`, and 16-Weyl companion;
2. **Zero-Knob `Spine.clr` Coordination Fixed Points (`r_4D = 5`, `r_5D = 7` from Mod 60):**
   unique `K_4D ∈ (1, 2)`, `K_5D ∈ (2, 3)`, `7 / 6 < K_5D / K_4D < 8 / 3`,
   `F_Bessel = capital (R0 K) K`, strict `capital` ascent, and positive Mod 53 `kL_GW`;
3. **Primordial `F_Bessel(K) = capital (R0 K) K` Conformal Plateau Unitarity Closure** chaining
   Mod 57's `coherenceEinsteinPot` asymptotic limit `lamK / ξ²`, Mod 57's `S_dS · A_s · r = 16`
   with Part 2's `horizonRadiusPl` & Planck/BK18/Starobinsky bounds, Sakharov `N_eff > 9 × 10¹¹`
   species no-go, and Witness-B 2-loop unitary corridor (`lamK = 506 / 10⁸`, `ξ = 213`,
   `> 700×` inflation & `> 1.4×` reheating unitarity margins);
4. **Late-Time Dark-Energy Closure** chaining Part 3's Kaloper–Padilla ceiling
   (`Ω_Λ < 0.46 < 0.685`), ghost-free Jordan-frame kinetic positivity `Q_s = F² K_E ≥ F > 0`,
   **universal chain-rule-consistent apparent phantom-crossing realizability** (`∀ H > 0, dF ≠ 0`,
   `Kdot = H dF / 2`, `X = Kdot² / 2 > 0`, `Fdot = dF * Kdot`, `Fdot² = 2 X dF²`,
   `jordanEnthalpy F_K X 0 H Fdot = -(H dF)² / (4 F_K) < 0`), and strict negative Stage-IV
   cosmic-void Weyl-potential lensing coupling shift `ΔG_light / G_N = Σ - 1 = 1 / F_K - 1 < 0`
   wired directly onto `F_K = 1 + α_F * capital (R0 K) K = 1 + α_F * F_Bessel K > 1` for every
   `K > 0, α_F > 0`, alongside the concrete `F = 1013 / 1000` (`-1.28%` vs. `0%`) void lensing
   discriminator. -/
theorem clr_final_theoretical_closures_master_bridge :
    -- (1) Joint (N_g, n_3, n_8, n_1) = (3, 7, 5, 1) generation-spectrum uniqueness + Mod 41 CP necessity
    ((∀ Ng n3 n8 : ℕ, bRatioGen Ng n3 n8 = bRatioAdj n3 n8) ∧
      (∀ Ng : ℕ, 5 ≤ Ng → ∀ n3 n8 : ℕ,
        ¬ (b2_gen Ng n3 < 0 ∧ (7172 / 10000 : ℝ) < bRatioGen Ng n3 n8)) ∧
      (∀ n3 n8 n1 : ℕ, 3 * n3 + 8 * n8 + n1 = 92 →
        b2_gen 4 n3 < 0 → (7172 / 10000 : ℝ) < bRatioGen 4 n3 n8 → 61 ≤ n1) ∧
      (28 + 3 * 5 + 8 * 2 + 1 = 30 * 2 ∧ b2_gen 2 5 < 0 ∧ b3_gen 2 2 < 0 ∧
        (7172 / 10000 : ℝ) < bRatioGen 2 5 2) ∧
      (∀ U : Matrix.unitaryGroup (Fin 2) ℂ, jarlskog (by omega) U.1 = 0) ∧
      (dft3Matrix ∈ Matrix.unitaryGroup (Fin 3) ℂ ∧
        jarlskog (by omega) dft3Matrix = Real.sqrt 3 / 18 ∧
        jarlskog (by omega) dft3Matrix ≠ 0) ∧
      (∀ Ng n3 n8 n1 : ℕ,
        (3 ≤ Ng ∧ n1 ≤ 2 ∧ 28 + 3 * n3 + 8 * n8 + n1 = 30 * Ng ∧
          b2_gen Ng n3 < 0 ∧ b3_gen Ng n8 < 0 ∧ (7172 / 10000 : ℝ) < bRatioGen Ng n3 n8) ↔
        (Ng = 3 ∧ n3 = 7 ∧ n8 = 5 ∧ n1 = 1)) ∧
      (∀ Ng n3 n8 : ℕ,
        (3 ≤ Ng ∧ 28 + 3 * n3 + 8 * n8 + 1 = 32 * Ng ∧
          b2_gen Ng n3 < 0 ∧ b3_gen Ng n8 < 0 ∧ (7172 / 10000 : ℝ) < bRatioGen Ng n3 n8) ↔
        (Ng = 3 ∧ n3 = 9 ∧ n8 = 5)) ∧
      (∀ Ng n3 n8 : ℕ,
        (3 ≤ Ng ∧ 28 + 3 * n3 + 8 * n8 + 7 = 32 * Ng ∧
          b2_gen Ng n3 < 0 ∧ b3_gen Ng n8 < 0 ∧ (7172 / 10000 : ℝ) < bRatioGen Ng n3 n8) ↔
        (Ng = 3 ∧ n3 = 7 ∧ n8 = 5))) ∧
    -- (2) Zero-knob Spine.clr coordination fixed points (r_4D = 5, r_5D = 7) from Mod 60
    (∀ η : ℝ, 0 < η →
      ∃ K_4D K_5D : ℝ,
        0 < K_4D ∧ K_4D < K_5D ∧
        clr η (1 / 5) 0 K_4D = 0 ∧ clr η (1 / 7) 0 K_5D = 0 ∧
        (1 : ℝ) < K_4D ∧ K_4D < 2 ∧
        (2 : ℝ) < K_5D ∧ K_5D < 3 ∧
        (7 / 6 : ℝ) < K_5D / K_4D ∧ K_5D / K_4D < 8 / 3 ∧
        F_Bessel K_4D = capital (Foundation.Bessel.R0 K_4D) K_4D ∧
        F_Bessel K_5D = capital (Foundation.Bessel.R0 K_5D) K_5D ∧
        0 < capital (Foundation.Bessel.R0 K_4D) K_4D ∧
        capital (Foundation.Bessel.R0 K_4D) K_4D < capital (Foundation.Bessel.R0 K_5D) K_5D ∧
        (∀ ε : ℝ, 0 < ε → 0 < kL_GW ε K_5D K_4D)) ∧
    -- (3) Primordial F_Bessel(K) = capital (R0 K) K conformal plateau unitarity closure
    ((∀ ξ lamK : ℝ, 0 < ξ → 0 < lamK →
        Filter.Tendsto (coherenceEinsteinPot ξ lamK) Filter.atTop (nhds (lamK / ξ ^ 2))) ∧
      (∀ α V_0 M_Pl x : ℝ, 0 < α → 0 < V_0 → 0 < M_Pl → 0 < x →
        deSitterEntropy M_Pl (starobinskyPot V_0 x) *
          scalarAmplitudeAs α V_0 M_Pl x * tensorToScalarR α x = 16 ∧
        horizonRadiusPl (deSitterEntropy M_Pl (starobinskyPot V_0 x)) =
          Real.sqrt (2 / (scalarAmplitudeAs α V_0 M_Pl x * tensorToScalarR α x)) / Real.pi) ∧
      (∀ SdS r : ℝ, 0 < r → r ≤ 36 / 1000 → SdS * (21 / (10 : ℝ) ^ 10) * r = 16 →
        2 * (10 : ℝ) ^ 11 < SdS ∧ 5 * (10 : ℝ) ^ 4 < horizonRadiusPl SdS) ∧
      (∀ SdS : ℝ, SdS * (21 / (10 : ℝ) ^ 10) * (355 / 100000) = 16 →
        2 * (10 : ℝ) ^ 12 < SdS ∧ 16 * (10 : ℝ) ^ 4 < horizonRadiusPl SdS) ∧
      (∀ Neff c1 : ℝ, 0 < c1 → c1 ≤ 1 / (100 * Real.pi ^ 2) →
        (10 : ℝ) ^ 9 ≤ sakharovR2Coeff Neff c1 → 9 * (10 : ℝ) ^ 11 < Neff) ∧
      (Filter.Tendsto (coherenceEinsteinPot 213 (506 / (10 : ℝ) ^ 8)) Filter.atTop
          (nhds ((506 / (10 : ℝ) ^ 8) / 213 ^ 2)) ∧
        11 / (10 : ℝ) ^ 11 < (506 / (10 : ℝ) ^ 8) / 213 ^ 2 ∧
        (506 / (10 : ℝ) ^ 8) / 213 ^ 2 < 12 / (10 : ℝ) ^ 11 ∧
        (700 : ℝ) < unitarityCutoff 213 / hubblePlateau (506 / (10 : ℝ) ^ 8) 213 ∧
        (14 / 10 : ℝ) < unitarityCutoff 213 / energyScalePlateau (506 / (10 : ℝ) ^ 8) 213)) ∧
    -- (4) Late-time dark-energy closure wired directly onto F(K) = 1 + α_F * capital (R0 K) K
    ((∃! u_star : ℝ, 0 < u_star ∧ kpTurnaroundEq u_star = 0) ∧
      (∀ u_star : ℝ, 0 < u_star → kpTurnaroundEq u_star = 0 →
        (4 / 5 : ℝ) < u_star ∧ u_star < 82 / 100 ∧
        kpOmegaLambda u_star < 46 / 100 ∧ kpOmegaLambda u_star < 685 / 1000) ∧
      (∀ K α_F dF : ℝ, 0 < K → 0 < α_F →
        let F_K : ℝ := 1 + α_F * capital (Foundation.Bessel.R0 K) K
        F_K = 1 + α_F * F_Bessel K ∧
        1 < F_K ∧
        F_K ≤ jordanKineticQs F_K dF ∧
        0 < jordanKineticQs F_K dF ∧
        voidLensingShift F_K < 0 ∧
        (∀ X Fddot H Fdot : ℝ, 0 < X → Fddot - H * Fdot < -(2 * X) →
          jordanEnthalpy F_K X Fddot H Fdot < 0) ∧
        (∀ H : ℝ, 0 < H → dF ≠ 0 →
          let Kdot : ℝ := H * dF / 2
          let X : ℝ := Kdot ^ 2 / 2
          let Fdot : ℝ := dF * Kdot
          0 < X ∧
          Fdot ^ 2 = 2 * X * dF ^ 2 ∧
          jordanEnthalpy F_K X 0 H Fdot = -((H * dF) ^ 2) / (4 * F_K) ∧
          jordanEnthalpy F_K X 0 H Fdot < 0)) ∧
      (voidLensingShift 1 = 0 ∧
        -(14 / 1000 : ℝ) < voidLensingShift (1013 / 1000) ∧
        voidLensingShift (1013 / 1000) < -(12 / 1000))) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · have h1B := generation_ceiling_singlet_wall_and_ng2_cp_necessity
    have h1C := joint_generation_spectrum_uniqueness_15weyl_and_16weyl
    exact ⟨fun Ng n3 n8 => (bRatioGen_ng_invariance Ng n3 n8).2.2.1,
      h1C.2.1,
      fun n3 n8 n1 h92 hb2 hB => (h1B.2.2.1 n3 n8 n1 h92 hb2 hB).2.2,
      ⟨h1B.2.2.2.2.1.1, h1B.2.2.2.2.1.2.2.1, h1B.2.2.2.2.1.2.2.2.1, h1B.2.2.2.2.1.2.2.2.2.2⟩,
      h1B.2.2.2.2.2.2.2.2.1,
      h1B.2.2.2.2.2.2.2.2.2,
      h1C.1,
      h1C.2.2.2.1,
      h1C.2.2.2.2⟩
  · intro η hη
    obtain ⟨K_4D, K_5D, hK4_pos, hK45, _, _, hclr4, hclr5, _, _, _, _,
      hK4_gt1, hK4_lt2, _, _, hK5_gt2, hK5_lt3, _, _, hrat_lo, hrat_hi,
      hF4, hF5, hcap4, hcap_lt, hfn⟩ := clr_coordination_5_7_fixed_points hη
    exact ⟨K_4D, K_5D, hK4_pos, hK45, hclr4, hclr5, hK4_gt1, hK4_lt2, hK5_gt2, hK5_lt3,
      hrat_lo, hrat_hi, hF4, hF5, hcap4, hcap_lt, fun ε hε => (hfn ε hε).1⟩
  · have h57 := clr_coherence_capital_plateau_inflation_and_genesis_bridge.2.1
    have h2A := primordial_horizon_entropy_and_radius_bounds
    have h2B := sakharov_oneloop_minimal_r2_species_nogo
    have h2C := nonminimal_inflation_and_reheating_unitarity_corridor
    exact ⟨fun ξ lamK hξ hlam => (h57 ξ lamK hξ hlam).2.2.2,
      h2A.2.1,
      h2A.2.2.1,
      h2A.2.2.2,
      h2B.1,
      ⟨(h57 213 (506 / (10 : ℝ) ^ 8) (by norm_num) (by positivity)).2.2.2,
       h2C.2.2.1.1, h2C.2.2.1.2, h2C.2.2.2.1, h2C.2.2.2.2.1⟩⟩
  · have h3A := kaloper_padilla_turnaround_ceiling
    have h3B := jordan_frame_ghost_free_and_apparent_phantom_crossing
    have h3C := stage_iv_cosmic_void_weak_lensing_discriminator
    refine ⟨h3A.2.2.1, fun u_star hu_pos hu0 => ?_, ?_, ⟨h3C.1, h3C.2.2.2.2.1, h3C.2.2.2.2.2⟩⟩
    · have hp := h3A.2.2.2 u_star hu_pos hu0
      exact ⟨hp.1, hp.2.1, hp.2.2.2.2.1, hp.2.2.2.2.2⟩
    · intro K α_F dF hK hαF
      dsimp only
      set F_K : ℝ := 1 + α_F * capital (Foundation.Bessel.R0 K) K
      have hcap_pos : 0 < capital (Foundation.Bessel.R0 K) K := by
        unfold capital
        have hR0_pos : 0 < Foundation.Bessel.R0 K :=
          div_pos (Foundation.Bessel.I1_pos K hK) (Foundation.Bessel.I0_pos K)
        exact mul_pos hR0_pos hK
      have hF_gt1 : 1 < F_K := by
        dsimp only [F_K]
        linarith [mul_pos hαF hcap_pos]
      have hF_pos : 0 < F_K := by linarith
      have hQs := h3B.1 F_K dF hF_pos
      refine ⟨?_, hF_gt1, hQs.1, hQs.2, h3C.2.1 F_K hF_gt1, ?_, ?_⟩
      · dsimp only [F_K]; rw [F_Bessel_eq_capital K]
      · intro X Fddot H Fdot _ hcond
        exact (h3B.2.1 F_K X Fddot H Fdot hF_pos).mpr hcond
      · intro H hH hdF
        have hHdF_ne : H * dF ≠ 0 := mul_ne_zero hH.ne' hdF
        have hHdF_sq_pos : 0 < (H * dF) ^ 2 := sq_pos_of_ne_zero hHdF_ne
        have hKdot_sq_pos : 0 < (H * dF / 2) ^ 2 := by positivity
        refine ⟨by positivity, by ring, ?_, ?_⟩
        · unfold jordanEnthalpy
          field_simp [hF_pos.ne']
          ring
        · unfold jordanEnthalpy
          have hnum : 2 * ((H * dF / 2) ^ 2 / 2) + 0 - H * (dF * (H * dF / 2)) =
              -((H * dF) ^ 2) / 4 := by ring
          rw [hnum]
          exact div_neg_of_neg_of_pos (by linarith) hF_pos

end FinalTheoreticalClosuresMaster

/-! ## Registered Rung-2 `NodeMeta` Entries (4 Parts) -/

section RegisteredNodes

def node_joint_generation_spectrum_uniqueness_and_cp_necessity : NodeMeta :=
  { decl := ``joint_generation_spectrum_uniqueness_and_cp_necessity,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod41.{jarlskog, kmPhaseCount, dft3Matrix, su4_to_su3_u1_branching_sm_anomaly_uniqueness_and_jarlskog}, Mod60.{b1_adj, b2_adj, b3_adj, bRatioAdj, bRatioAdj_eq, diophantine_uniqueness_witness_b_n1_le_2, diophantine_classification_16weyl}",
      "MODEL: general N_g-generation 1-loop SM + real adjoint (n_3, n_8) beta coefficients b1_gen Ng = (4/3) Ng + 1/10, b2_gen Ng n3 = -43/6 + (4/3) Ng + n3/3, b3_gen Ng n8 = -11 + (4/3) Ng + n8/2, and SU(5) unification ratio bRatioGen Ng n3 n8 = (b2_gen - b3_gen) / (b1_gen - b2_gen)",
      "SCOPE: proves exact N_g-invariance b2_gen - b3_gen = b2_adj - b3_adj, b1_gen - b2_gen = b1_adj - b2_adj, and bRatioGen Ng n3 n8 = bRatioAdj n3 n8 for ALL Ng, n3, n8 : ℕ (complete SU(5) generation multiplets); proves exact generation ceiling and singlet-explosion wall: Ng ≥ 6 universally breaks SU(2)_L asymptotic freedom (0 < b2_gen), Ng = 5 forces bRatioGen < 7172/10000 for ALL n1 : ℕ (zero unification), Ng = 4 forces n3 ≤ 5 ∧ n8 ≤ 2 ∧ 61 ≤ n1 (15-Weyl, zero solutions for n1 ≤ 60) and 69 ≤ n1 (16-Weyl, zero solutions for n1 ≤ 68), Ng = 0 is impossible and Ng = 1 forces n3 = n8 = 0 with B = 115/218 < 7172/10000; exhibits the honest Ng = 2 witness (n3, n8, n1) = (5, 2, 1) satisfying 28 + 3*5 + 8*2 + 1 = 30*2, b2_gen < 0, b3_gen < 0, and B = 45/56 > 7172/10000, chained directly to Mod 41's U(2) Jarlskog CP vanishing (∀ U ∈ U(2), jarlskog U = 0) and U(3) DFT CP witness (jarlskog dft3Matrix = √3/18 ≠ 0) to prove Mod 41's Ng ≥ 3 CP requirement is genuinely non-redundant; proves exact joint (Ng, n3, n8, n1) = (3, 7, 5, 1) uniqueness over ℕ⁴ for 15-Weyl (3 ≤ Ng ∧ n1 ≤ 2) and complete 16-Weyl (+Ng ν_R) companion (n1 = 1 → (3, 9, 5), n1 = 7 → (3, 7, 5)). HARD BOUNDARY: 1-loop rational beta-function Diophantine classification under Ng ≥ 3 (Mod 41 Jarlskog CP) and minimal-singlet n1 ≤ 2 (or 16-Weyl fixed slices n1 = 1, 7); unconstrained n1 ≥ 3 still admits 26 Ng = 3 solutions (Mod 60) and Ng = 4 solutions at n1 ≥ 61 (15-Weyl) / n1 ≥ 69 (16-Weyl); excludes 2-loop RG running, Yukawa feedback, multiplet splittings, and proton-decay bounds"
    ],
    title := "PART 1 (MOD 61) — EXACT JOINT (N_g, n_3, n_8, n_1) = (3, 7, 5, 1) GENERATION–SPECTRUM UNIQUENESS IN ℕ⁴: proves exact N_g-invariance of bRatioGen, N_g ≥ 6 AF ceiling, N_g = 5 universal no-go, N_g = 4 singlet wall (n1 ≥ 61 / 69), honest N_g = 2 witness (5, 2, 1) certifying non-redundancy of Mod 41 U(2) Jarlskog CP vanishing, and 15/16-Weyl joint uniqueness",
    paper := "Foundation/Rung2_Matter_3D/GenerationUniquenessInflationUnitarityAndDarkEnergyClosure.lean (Module 61, Part 1)" }

def node_primordial_horizon_sakharov_nogo_and_unitarity_corridor : NodeMeta :=
  { decl := ``primordial_horizon_sakharov_nogo_and_unitarity_corridor,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod57.{deSitterEntropy, starobinskyPot, scalarAmplitudeAs, tensorToScalarR, primordial_amplitude_ds_entropy_law_and_reheating_bridge}",
      "MODEL: primordial horizon radius horizonRadiusPl SdS = √(SdS / (8 π²)), 1-loop Sakharov R² coefficient sakharovR2Coeff Neff c1 = Neff * c1 in action normalization L ⊃ (1/2) M̄_Pl² R + (1/2) α_R R² (Birrell–Davies/Vassilevich a_2 R² coefficients per unit ln(Λ²/μ²): minimal real scalar 1/(1152 π²), conformal scalar 0, massless Weyl/Dirac fermion 0, massless spin-1 gauge boson 0, massive Proca vector boson 1/(1152 π²)), and Metric-formalism vacuum/reheating reduced-Planck (M̄_Pl = 1) unitarity scales unitarityCutoff ξ = 1/ξ (from Einstein-frame dim-6 operator ∝ ξ² K² (∂K)² / M̄_Pl² matching C(K) = (1/2) K² + O(K⁴) at small K), hubblePlateau lamK ξ = √(lamK / (3 ξ²)), energyScalePlateau lamK ξ = (lamK / ξ²)^(1/4)",
      "SCOPE: proves exact inversion horizonRadiusPl SdS = √(2 / (As * r)) / π from SdS * As * r = 16 chained directly onto Mod 57's local-V(x) deSitterEntropy * scalarAmplitudeAs * tensorToScalarR = 16, certifying Planck+BK18 (As = 21/10¹⁰, r ≤ 36/1000 ⇒ S_dS > 2×10¹¹, R_dS > 5×10⁴ M̄_Pl⁻¹) and Starobinsky (r = 355/100000 ⇒ S_dS > 2×10¹², R_dS > 16×10⁴ M̄_Pl⁻¹); proves exact Sakharov 1-loop minimal-coupling R² species no-go in L ⊃ (1/2) M̄_Pl² R + (1/2) α_R R² (∀ c1 ∈ (0, 1/(100 π²)] absorbing up to ln(Λ²/μ²) ≲ 11.5, 10⁹ ≤ Neff * c1 ⇒ 9×10¹¹ < Neff, and at minimal real scalar / Proca c1 = 1/(1152 π²) per unit log ⇒ 10¹³ < Neff); proves exact ξ-independent inflation-era ratio unitarityCutoff / hubblePlateau = √(3 / lamK) (H < Λ_unit^vac ↔ lamK < 3), exact reheating-era unitarity biconditionals V_0^(1/4) < Λ_unit^vac ↔ lamK ξ² < 1 ↔ lamK < √V_0 ↔ ξ < V_0^(-1/4), and concrete Witness-B 2-loop radiative quartic certificate (lamK = 506/10⁸, ξ = 213) hitting Planck plateau V_0 ∈ (11×10⁻¹¹, 12×10⁻¹¹) with > 700× conservative inflation margin and > 1.4× binding Metric-formalism reheating margin (ξ = 213 < 307 < (1116/10¹³)^(-1/4)). HARD BOUNDARY: certifies the tree-level M̄_Pl = 1 Metric-formalism vacuum/reheating perturbative unitarity cutoff Λ_unit^vac = 1/ξ (in Palatini formalism the vacuum cutoff is higher, M̄_Pl/√ξ, and in Metric formalism during large-field plateau inflation the background-dependent cutoff rises to ~ M̄_Pl/√ξ, making H_inf < 1/ξ a conservative inflation bound for ξ > 1 while V_0^(1/4) < 1/ξ is the binding reheating/preheating Metric-formalism criterion), the 1-loop Seeley–DeWitt a_2 species no-go, and the Witness-B 2-loop radiative quartic corridor; deriving dynamically WHY lamK enters at 2-loop (5.06×10⁻⁶) and ξ ≈ 213 from the lattice remains an open UV-completion problem; excludes multi-field partial-wave unitarity matrices and non-perturbative preheating"
    ],
    title := "PART 2 (MOD 61) — PRIMORDIAL HORIZON-ENTROPY RADIUS, SAKHAROV 1-LOOP R² SPECIES NO-GO & METRIC-FORMALISM NON-MINIMAL INFLATION–REHEATING UNITARITY CORRIDOR: proves R_dS = √(2/(A_s r))/π & Planck/BK18/Starobinsky bounds, Sakharov N_eff > 9×10¹¹ species no-go, exact Metric-formalism Λ_unit^vac = 1/ξ inflation/reheating unitarity biconditionals, and Witness-B 2-loop corridor (λ_K = 5.06×10⁻⁶, ξ = 213)",
    paper := "Foundation/Rung2_Matter_3D/GenerationUniquenessInflationUnitarityAndDarkEnergyClosure.lean (Module 61, Part 2)" }

def node_kaloper_padilla_ceiling_phantom_crossing_and_void_lensing_discriminator : NodeMeta :=
  { decl := ``kaloper_padilla_ceiling_phantom_crossing_and_void_lensing_discriminator,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: Kaloper–Padilla self-consistent turnaround equation kpTurnaroundEq u = sinh(2 u) - 3 u and dark-energy fraction kpOmegaLambda u = sinh²(u) / cosh²(u), Jordan-frame Sakharov F(K) R Einstein-frame kinetic numerator jordanKineticQs F dF = Q_s = F² K_E = F + (3/2) dF² (under Weyl rescaling g̃_μν = F g_μν, exact Einstein-frame kinetic coefficient K_E = Q_s / F², positivity-equivalent to Q_s > 0 for F > 0), effective dark-energy enthalpy jordanEnthalpy F X Fddot H Fdot = (2 X + Fddot - H Fdot) / F, and Stage-IV unscreened cosmic-void Weyl-potential lensing coupling shift voidLensingShift F = ΔG_light / G_N = Σ - 1 = 1 / F - 1 (distinct from non-relativistic clustering coupling G_matter / G_N = (1/F)(F + 2 (F')²)/(F + (3/2)(F')²))",
      "SCOPE: proves from first principles via HasDerivAt, strictMonoOn_of_deriv_pos, MVT, and IVT with kernel-certified Real.exp 1 bounds that kpTurnaroundEq has a UNIQUE positive root u_star ∈ (4/5, 82/100) (≈ 0.811066), strictly negative on (0, u_star) and strictly positive on (u_star, ∞), enforcing the exact ceiling kpOmegaLambda u_star < 46/100 < 685/1000 (≈ 0.4491, proving bare constant-V future-turnaround sequestering CANNOT reach observed dark energy); proves Jordan-frame F(K) R kinetic numerator positivity F ≤ Q_s = F² K_E and 0 < Q_s everywhere F > 0 (100% ghost-free), exact apparent phantom-crossing biconditional jordanEnthalpy < 0 ↔ Fddot - H Fdot < -2 X, and an explicit single-scalar chain-rule-consistent ghost-free apparent phantom-crossing witness (F = 1013/1000, dF = 1/10, Kdot = 1/20, X = Kdot²/2 = 1/800 > 0, Fdot = dF * Kdot = 1/200, H = 1, Fddot = 0) certifying Fdot² = 2 X dF², Q_s = 1028/1000 > 0, and jordanEnthalpy = -(5/2026) < 0; proves exact Stage-IV cosmic-void Weyl-potential lensing coupling discriminator voidLensingShift 1 = 0 (GR/CPL null), voidLensingShift F < 0 for all F > 1, StrictAntiOn on (0, ∞), and concrete F = 1013/1000 certificate voidLensingShift = -(13/1013) ∈ (-14/1000, -12/1000) (-1.28% vs 0.00%). HARD BOUNDARY: certifies flat-FLRW self-consistent turnaround algebra, homogeneous Jordan-frame kinetic numerator Q_s = F² K_E and pure scalar+non-minimal enthalpy, and quasi-static unscreened Weyl-potential lensing shift ΔG_light / G_N = Σ - 1 = 1/F - 1 (distinct from G_matter / G_N); does NOT solve nonlinear N-body void clustering or dynamically derive F = 1.013 from Rung-0 microscopic oscillator equations"
    ],
    title := "PART 3 (MOD 61) — EXACT KALOPER–PADILLA TURNAROUND CEILING (Ω_Λ < 0.46 < 0.685), GHOST-FREE F(K) R CHAIN-RULE PHANTOM CROSSING & STAGE-IV COSMIC-VOID LENSING DISCRIMINATOR: proves ∃! u_* ∈ (4/5, 82/100) with Ω_Λ < 46/100, ghost-free Q_s = F² K_E ≥ F > 0 with chain-rule-consistent phantom crossing witness (Fdot² = 2 X dF², w_eff < -1), and Weyl-potential lensing shift ΔG_light/G_N = 1/F - 1 ∈ (-14/1000, -12/1000) at F = 1.013",
    paper := "Foundation/Rung2_Matter_3D/GenerationUniquenessInflationUnitarityAndDarkEnergyClosure.lean (Module 61, Part 3)" }

def node_clr_final_theoretical_closures_master_bridge : NodeMeta :=
  { decl := ``clr_final_theoretical_closures_master_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.{capital, Spine.clr}, Foundation.Bessel.{R0, I0_pos, I1_pos}, Mod41.{jarlskog, dft3Matrix, su4_to_su3_u1_branching_sm_anomaly_uniqueness_and_jarlskog}, Mod47.{F_Bessel, F_Bessel_eq_capital}, Mod53.{kL_GW}, Mod57.{deSitterEntropy, starobinskyPot, scalarAmplitudeAs, tensorToScalarR, coherenceEinsteinPot, clr_coherence_capital_plateau_inflation_and_genesis_bridge}, Mod60.{bRatioAdj, clr_coordination_5_7_fixed_points}, and Parts 1–3",
      "MODEL: Rung-0 Spine.clr supercritical coordination fixed points (r_4D = 5, r_5D = 7) and Coherence Capital capital (R0 K) K = F_Bessel K driving BOTH the primordial non-minimal conformal inflationary plateau coherenceEinsteinPot and the late-time ghost-free Jordan-frame non-minimal coupling F(K) = 1 + α_F * capital (R0 K) K, unified with exact joint (N_g, n_3, n_8, n_1) = (3, 7, 5, 1) generation–spectrum uniqueness",
      "SCOPE: cleanly chains 4 properly-scoped theoretical-closure pillars on ONE Spine.clr + Coherence Capital substrate: (1) joint (Ng, n3, n8, n1) = (3, 7, 5, 1) generation–spectrum uniqueness wired directly to Mod 41 U(2) Jarlskog CP vanishing and U(3) DFT CP witness, exact N_g-invariance bRatioGen = bRatioAdj, Ng ≥ 5 universal no-go, Ng = 4 singlet wall (n1 ≥ 61), Ng = 2 necessity witness (5, 2, 1), and 16-Weyl companion; (2) Mod 60 zero-knob Spine.clr coordination fixed points (r_4D = 5, r_5D = 7) with K_4D ∈ (1, 2), K_5D ∈ (2, 3), 7/6 < K_5D/K_4D < 8/3, strict Coherence Capital ascent, and positive Mod 53 kL_GW; (3) primordial F_Bessel(K) = capital (R0 K) K conformal plateau unitarity closure combining Mod 57 Tendsto (coherenceEinsteinPot ξ lamK) atTop (nhds (lamK / ξ²)), Mod 57 S_dS · A_s · r = 16 + horizonRadiusPl Planck/BK18/Starobinsky bounds, Sakharov N_eff > 9×10¹¹ species no-go (in L ⊃ (1/2) M̄_Pl² R + (1/2) α_R R²), and Witness-B 2-loop Metric-formalism vacuum/reheating unitary corridor (lamK = 506/10⁸, ξ = 213, > 700× conservative inflation & > 1.4× binding reheating unitarity margins against Λ_unit^vac = 1/ξ); and (4) late-time dark-energy closure combining the Kaloper–Padilla ceiling (∃! u_* ∈ (4/5, 82/100), Ω_Λ < 46/100 < 685/1000), ghost-free Jordan-frame kinetic positivity Q_s = F² K_E ≥ F_K > 0, universal single-scalar chain-rule-consistent apparent phantom-crossing realizability (∀ H > 0, dF ≠ 0, Kdot = H dF / 2, X = Kdot² / 2 > 0, Fdot = dF * Kdot ⇒ Fdot² = 2 X dF² ∧ jordanEnthalpy F_K X 0 H Fdot = -(H dF)² / (4 F_K) < 0), and strict negative Stage-IV cosmic-void Weyl-potential lensing coupling shift ΔG_light / G_N = Σ - 1 = voidLensingShift F_K < 0 wired directly onto F_K = 1 + α_F * capital (R0 K) K = 1 + α_F * F_Bessel K > 1 for every K > 0, α_F > 0, alongside the F = 1013/1000 (-1.28% vs 0.00%) void lensing discriminator. HARD BOUNDARY: unifies exact algebraic/analytic closures on the Rung-0 Spine.clr / Coherence Capital substrate; Metric-formalism cutoff Λ_unit^vac = 1/ξ is the vacuum/reheating scale (Palatini vacuum & large-field Metric cutoffs scale as M̄_Pl/√ξ); voidLensingShift = ΔG_light/G_N = Σ - 1 is distinct from G_matter/G_N; deriving dynamically why lamK enters at 2-loop (5.06×10⁻⁶), ξ ≈ 213, and late-time F ≈ 1.013 from microscopic Rung-0 oscillator dynamics remains an open UV/IR completion problem"
    ],
    title := "PART 4 (MOD 61) — COMPLETE THEORETICAL-CLOSURE MASTER BRIDGE (ROOTED): unifies joint (N_g, n_3, n_8, n_1) = (3, 7, 5, 1) generation–spectrum uniqueness + Mod 41 CP necessity, zero-knob Spine.clr (5, 7) fixed points, primordial F_Bessel(K) conformal plateau Metric-formalism unitarity closure (Sakharov no-go + 2-loop ξ = 213 corridor), and late-time Kaloper–Padilla ceiling + ghost-free F(K) = 1 + α_F capital(K) universal chain-rule phantom crossing & negative Weyl-potential void lensing",
    paper := "Foundation/Rung2_Matter_3D/GenerationUniquenessInflationUnitarityAndDarkEnergyClosure.lean (Module 61, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.GenerationUniquenessInflationUnitarityAndDarkEnergyClosure
