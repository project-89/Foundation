/-
Rung 2 (matter / 3D) — HARTLE–HAWKING NO-BOUNDARY `S⁴` HEMISPHERE GLUING & GIBBONS–HAWKING
DE SITTER ACTION, EXACT STAROBINSKY `R²` / `α`-ATTRACTOR CONFORMAL PLATEAU & PLANCK / BK18 /
LITEBIRD `(n_s, r)` BOUNDS, UNIVERSAL `S_dS · A_s · r = 16` ENTROPY–CMB LAW & MELTED-BRANE
REHEATING BRIDGE, AND ROOTED `Spine.clr` / `COHERENCE CAPITAL` NON-MINIMAL PLATEAU INFLATION
UNIFICATION (Module 57).

Formalizes four substantive, non-tautological pillars of the smooth no-boundary genesis,
conformal-plateau inflation, primordial perturbation amplitude, post-inflationary reheating into
the melted `5D AdS₅` black-brane phase, and the Rung-0 `Spine.clr` / `Coherence Capital`
non-minimal inflationary plateau bridge chaining Modules 47, 50, 53, and 56:

1. **Part 1 — Exact Hartle–Hawking No-Boundary `S⁴` Hemisphere Gluing, Singular FRW Contrast &
   Gibbons–Hawking de Sitter Action (`root := .mathematics`, chaining Mod 50 `deSitterV3`):**
   - Defines:
     - `scaleEuclidS4 R τ := R * Real.cos (τ / R)` (Euclidean round `S⁴` scale factor),
     - `scaleLorentzDS R t := R * Real.cosh (t / R)` (Lorentzian closed `k = +1` de Sitter scale factor),
     - `scaleRadFRW c t := c * Real.sqrt t` (singular radiation-dominated FRW Big Bang scale factor),
     - `deSitterEntropy M_Pl V_0 := 24 * Real.pi ^ 2 * M_Pl ^ 4 / V_0`
       (Gibbons–Hawking de Sitter horizon entropy in reduced Planck units `8 π G = 1 / M_Pl²`),
     - `hemiActionHH M_Pl V_0 := -(12 * Real.pi ^ 2 * M_Pl ^ 4 / V_0)`
       (Euclidean on-shell action of the Hartle–Hawking `S⁴` hemisphere);
   - `hartle_hawking_s4_no_boundary_gluing_and_ds_action` proves from first principles via
     `HasDerivAt` and the Fundamental Theorem of Calculus (`intervalIntegral`) for ALL
     `R > 0, M_Pl > 0, V_0 > 0, c > 0`:
     1. **Smooth South-Pole Regularity (`τ = -π R / 2`):**
        - `HasDerivAt (scaleEuclidS4 R) (-Real.sin (τ / R)) τ` and
          `HasDerivAt (fun x => -Real.sin (x / R)) (-(Real.cos (τ / R) / R)) τ` for all `τ : ℝ`,
        - `scaleEuclidS4 R (-(Real.pi * R / 2)) = 0` AND
          `deriv (scaleEuclidS4 R) (-(Real.pi * R / 2)) = 1` (exact zero-conical-defect unit slope);
     2. **Contrast with Singular Radiation-Dominated FRW Big Bang (`a_FRW(t) = c √t`):**
        - for all `t > 0`, `HasDerivAt (scaleRadFRW c) (c / (2 * Real.sqrt t)) t`,
        - exact Hubble-squared blowup `(deriv (scaleRadFRW c) t / scaleRadFRW c t) ^ 2 = 1 / (4 * t ^ 2)`,
        - `Filter.Tendsto (fun t => 1 / (4 * t ^ 2)) (nhdsWithin 0 (Set.Ioi 0)) Filter.atTop`
          (divergent Hubble curvature at `t → 0⁺`, contrasted against finite constant `1 / R²` on `S⁴`);
     3. **Exact Smooth `C¹` Equatorial Gluing (`τ = 0 ↔ t = 0`) & Closed `k = +1` Friedmann Equations:**
        - `HasDerivAt (scaleLorentzDS R) (Real.sinh (t / R)) t` and
          `HasDerivAt (fun x => Real.sinh (x / R)) (Real.cosh (t / R) / R) t` for all `t : ℝ`,
        - `scaleEuclidS4 R 0 = R ∧ scaleLorentzDS R 0 = R` (exact 3-sphere radius match),
        - `deriv (scaleEuclidS4 R) 0 = 0 ∧ deriv (scaleLorentzDS R) 0 = 0`
          (exact vanishing extrinsic curvature `K_{ij} = 0`),
        - exact acceleration sign flip at gluing:
          `-(Real.cos (0 / R) / R) = -(1 / R) ∧ -(1 / R) < 0` (Euclidean deceleration) vs.
          `Real.cosh (0 / R) / R = 1 / R ∧ 0 < 1 / R` (Lorentzian de Sitter expansion),
        - exact Lorentzian closed `k = +1` de Sitter Friedmann equation for ALL `t : ℝ`:
          `(Real.sinh (t / R) / scaleLorentzDS R t) ^ 2 + 1 / (scaleLorentzDS R t) ^ 2 = 1 / R ^ 2`,
        - exact Euclidean Friedmann equation for ALL `τ : ℝ` with `Real.cos (τ / R) ≠ 0`:
          `((-Real.sin (τ / R)) / scaleEuclidS4 R τ) ^ 2 - 1 / (scaleEuclidS4 R τ) ^ 2 = -(1 / R ^ 2)`;
     4. **Exact Hemisphere 4-Volume (via Mod 50 `deSitterV3`) & Gibbons–Hawking / Hartle–Hawking Action:**
        - `∫ τ in (-(Real.pi * R / 2))..(0 : ℝ), deSitterV3 R τ = (4 / 3) * Real.pi ^ 2 * R ^ 4`
          (proved via FTC),
        - whenever `R ^ 2 = 3 * M_Pl ^ 2 / V_0`:
          `-(V_0 * ((4 / 3) * Real.pi ^ 2 * R ^ 4)) = hemiActionHH M_Pl V_0`,
          `-(2 * hemiActionHH M_Pl V_0) = deSitterEntropy M_Pl V_0`, AND
          `deSitterEntropy M_Pl V_0 = 8 * Real.pi ^ 2 * M_Pl ^ 2 * R ^ 2`
          (exact Gibbons–Hawking area law `A_dS / (4 G)` in reduced Planck units `8 π G = 1 / M_Pl²`),
        - exact opposite monotonicity in `V_0 > 0`: Hartle–Hawking weight
          `Real.exp (-(2 * hemiActionHH M_Pl V_0)) = Real.exp (deSitterEntropy M_Pl V_0)` is
          `StrictAntiOn` on `Set.Ioi 0`, while Vilenkin tunneling weight
          `Real.exp (2 * hemiActionHH M_Pl V_0) = Real.exp (-(deSitterEntropy M_Pl V_0))` is
          `StrictMonoOn` on `Set.Ioi 0`.
   - **HARD BOUNDARY:** Analyzes classical homogeneous isotropic minisuperspace `S⁴` / `dS₄` and
     radiation-FRW scale factors plus the on-shell Euclidean hemisphere volume action
     `I_E = -V_0 Vol(S⁴_+) = -12 π² M_Pl⁴ / V_0` in reduced Planck units `8 π G = 1 / M_Pl²` only;
     does NOT evaluate the full Lorentzian/Euclidean gravitational path integral over inhomogeneous
     metrics, Lefschetz-thimble Picard–Lefschetz contours, or one-loop fluctuation determinants.

2. **Part 2 — Exact Starobinsky `R²` / `α`-Attractor Conformal Plateau, Exact FTC `e`-Fold Integral
   & Kernel-Certified Planck / BK18 / LiteBIRD `(n_s, r)` Bounds (`root := .mathematics`):**
   - Defines (in dimensionless canonical field coordinate `x = √(2 / (3 α)) * φ / M_Pl > 0` with
     `α > 0`, where `α = 1` is exact 1-loop Sakharov `R²` Starobinsky and universal large-`ξ`
     non-minimal plateau inflation):
     - `starobinskyPot V_0 x := V_0 * (1 - Real.exp (-x)) ^ 2`,
     - `slowRollEps α x := 4 / (3 * α * (Real.exp x - 1) ^ 2)`,
     - `slowRollEta α x := 4 * (2 - Real.exp x) / (3 * α * (Real.exp x - 1) ^ 2)`,
     - `efoldIntegral α x_1 x_2 := (3 * α / 4) * ((Real.exp x_2 - Real.exp x_1) - (x_2 - x_1))`,
     - `spectralTiltNs α x := 1 - 6 * slowRollEps α x + 2 * slowRollEta α x`,
     - `tensorToScalarR α x := 16 * slowRollEps α x`;
   - `starobinsky_plateau_slow_roll_efolds_and_planck_bounds` proves from first principles via
     `HasDerivAt` and FTC (`intervalIntegral`) for ALL `V_0 > 0, α > 0`:
     1. **Exact Slow-Roll Derivative Verification (`c = √(2 / (3 α))`, units `M_Pl = 1`):**
        for `φ_pot φ := starobinskyPot V_0 (c * φ)`:
        exact 1st and 2nd `HasDerivAt` on all of `ℝ`, proving for every `φ > 0` (`x = c * φ`):
        `(1 / 2) * (deriv φ_pot φ / φ_pot φ) ^ 2 = slowRollEps α (c * φ)` AND
        `deriv (deriv φ_pot) φ / φ_pot φ = slowRollEta α (c * φ)`;
     2. **Exact Slow-Roll Monotonicity, Concavity & End of Inflation:**
        - `∀ x > 0, 0 < slowRollEps α x`, `StrictAntiOn (slowRollEps α) (Set.Ioi 0)`,
        - `∀ x > 0, slowRollEta α x < 0 ↔ 2 < Real.exp x`,
        - exact end of slow-roll at `x_end := Real.log (1 + 2 / Real.sqrt (3 * α))`:
          `0 < x_end ∧ slowRollEps α x_end = 1`;
     3. **Exact FTC `e`-Fold Integral & `V / V'_φ` Integrand Identity:**
        - for all `0 < x_1` and `x_1 ≤ x_2`:
          `∫ x in x_1..x_2, (3 * α / 4) * (Real.exp x - 1) = efoldIntegral α x_1 x_2`,
        - for all `x > 0`:
          `(3 * α / 4) * (Real.exp x - 1) = (1 / c) * (φ_pot (x / c) / deriv φ_pot (x / c))`;
     4. **Exact Closed-Form `(n_s, r)` Laws, Consistency Relation & Kernel-Certified Planck / BK18 /
        LiteBIRD Window (`α = 1`):**
        - `1 - spectralTiltNs α x = 8 * (Real.exp x + 1) / (3 * α * (Real.exp x - 1) ^ 2)`,
        - `tensorToScalarR α x = 64 / (3 * α * (Real.exp x - 1) ^ 2)`,
        - `tensorToScalarR α x = (8 / (Real.exp x + 1)) * (1 - spectralTiltNs α x)`,
        - for ALL `x > 0` with `75 ≤ Real.exp x ∧ Real.exp x ≤ 85` (certified `51 < N_* < 60`,
          numerically `N_* ≈ 51.97–59.38` `e`-folds at `α = 1`):
          `96 / 100 < spectralTiltNs 1 x ∧ spectralTiltNs 1 x < 97 / 100`,
          `3 / 1000 < tensorToScalarR 1 x ∧ tensorToScalarR 1 x < 4 / 1000`, AND
          `51 < efoldIntegral 1 (Real.log (1 + 2 / Real.sqrt 3)) x ∧ efoldIntegral 1 (Real.log (1 + 2 / Real.sqrt 3)) x < 60`.
   - **HARD BOUNDARY:** Certifies the leading-order slow-roll Einstein-frame potential parameters
     `(ε_V, η_V, N_e, n_s, r)` of `starobinskyPot` (`V_0 (1 - e^{-x})²`) in the slow-roll
     approximation only; does NOT solve the exact Mukhanov–Sasaki mode equations, compute
     next-to-leading-order slow-roll corrections, or derive the post-inflationary reheating
     `e`-fold number `N_*` from a specific reheating equation-of-state history.

3. **Part 3 — Exact Primordial Scalar Amplitude `A_s`, Universal `S_dS · A_s · r = 16`
   Entropy–CMB Law & Post-Inflationary Reheating Above Module 56 `critTemp`
   (`root := .mathematics`, chaining Mod 56 `vacDepth`, `critTemp`, `freeEnergyBB`):**
   - Defines:
     - `scalarAmplitudeAs α V_0 M_Pl x := starobinskyPot V_0 x / (24 * Real.pi ^ 2 * M_Pl ^ 4 * slowRollEps α x)`,
     - `inflatonReheatTemp c_rad M_Pl Γ_φ := (3 * M_Pl ^ 2 * Γ_φ ^ 2 / c_rad) ^ ((1 : ℝ) / 4)`
       (sudden-decay perturbative reheating condition `H(T_rh) = Γ_φ`, contrasted with `3 H = Γ_φ`
       which rescales `T_rh` by `3^{-1/2}`, using the relativistic energy-density coefficient
       `c_rad = (π² / 30) g_*`, so `ρ_rad = c_rad T_rh⁴ = 3 M_Pl² Γ_φ²` and pure 5D
       `AdS₅`–Schwarzschild black-brane dominance gives `c_rad = 3 * cBB` in Module 56's
       free-energy coefficient convention `F_BB = -cBB T⁴`, `ρ_BB = 3 cBB T⁴`);
   - `primordial_amplitude_ds_entropy_law_and_reheating_bridge` proves for ALL
     `α > 0, V_0 > 0, M_Pl > 0, x > 0, c_rad > 0, Γ_φ > 0, cBB > 0, κ > 0, ε > 0, χ_star > 0`:
     1. **Exact Closed-Form `A_s` & Positivity:**
        `scalarAmplitudeAs α V_0 M_Pl x = α * V_0 * (Real.exp x - 1) ^ 4 / (32 * Real.pi ^ 2 * M_Pl ^ 4 * Real.exp (2 * x))`
        and `0 < scalarAmplitudeAs α V_0 M_Pl x`;
     2. **Universal de Sitter Entropy–CMB Identity (Local `V(x) = starobinskyPot V_0 x`):**
        `deSitterEntropy M_Pl (starobinskyPot V_0 x) * scalarAmplitudeAs α V_0 M_Pl x * tensorToScalarR α x = 16`,
        where `deSitterEntropy M_Pl (starobinskyPot V_0 x)` is the instantaneous quasi-de Sitter
        Hubble-horizon entropy evaluated at the local slow-roll potential `V(x) = starobinskyPot V_0 x`
        (not the asymptotic plateau `V_0`);
     3. **Exact Melted-Black-Brane Reheating Entry Biconditional (Chaining Mod 56):**
        `critTemp cBB κ ε χ_star < inflatonReheatTemp c_rad M_Pl Γ_φ ↔ (c_rad / cBB) * vacDepth κ ε χ_star < 3 * M_Pl ^ 2 * Γ_φ ^ 2`,
        and whenever this holds,
        `freeEnergyBB cBB (inflatonReheatTemp c_rad M_Pl Γ_φ) < -(vacDepth κ ε χ_star)`;
     4. **Concrete SM Gravitational-Decay Reheating Certificate (GeV units, for ALL `cBB > 0` and
        ALL `Γ_φ ≥ 30` GeV):**
        at `M_Pl = 2435 * 10 ^ 15` (`2.435 × 10¹⁸ GeV`), Witness B `χ_star = 22270` (`22.27 TeV`),
        `c_rad = 3 * cBB`, `κ = 1`, `ε = 1 / 16`, and realistic SM gravitational scalaron decay
        width `Γ_φ ≥ 30` GeV (`Γ_grav = N_s (1 - 6 ξ_h)² M³ / (192 π M_Pl²) ≈ 30 GeV` for SM
        `N_s = 4, ξ_h = 0, M ≈ 3 × 10¹³ GeV`):
        `critTemp cBB 1 (1 / 16) 22270 < inflatonReheatTemp (3 * cBB) (2435 * 10 ^ 15) Γ_φ`,
        `(10 : ℝ) ^ 6 * critTemp cBB 1 (1 / 16) 22270 < inflatonReheatTemp (3 * cBB) (2435 * 10 ^ 15) Γ_φ`,
        and `freeEnergyBB cBB (inflatonReheatTemp (3 * cBB) (2435 * 10 ^ 15) Γ_φ) < -(vacDepth 1 (1 / 16) 22270)`.
   - **HARD BOUNDARY:** Uses leading-order slow-roll primordial amplitude `A_s = V / (24 π² M_Pl⁴ ε)`
     and sudden-decay perturbative reheating `H(T_rh) = Γ_φ` (`c_rad T_rh⁴ = 3 M_Pl² Γ_φ²`,
     contrasted with `3 H = Γ_φ` which rescales `T_rh` by `3^{-1/2}`, with relativistic
     energy-density coefficient `c_rad = (π² / 30) g_*` and Module 56's free-energy / pressure
     coefficient `cBB` so `c_rad = 3 * cBB` under pure black-brane dominance), valid in the
     slow-decay regime `Γ_φ ≤ H_end = √(V_end / (3 M_Pl²))` and omitting the instantaneous-reheating
     energy cap `T_rh ≤ (V_end / c_rad)^(1/4)`; does NOT model non-perturbative preheating /
     parametric resonance, finite-time thermalization, or post-reheating entropy dilution.

4. **Part 4 — Rooted `Spine.clr` & `Coherence Capital` Non-Minimal Inflationary Plateau & Complete
   `t = 0 → Crystallization` Unification Bridge (`root := .rooted` via `Foundation.Rung0.{capital,
   Spine.clr}`, `Foundation.Bessel.{R0, I0_pos, I1_pos, R0_strictMonoOn}`, Mod 47, Mod 50, Mod 53
   & Mod 56):**
   - Defines the exact **Coherence-Ascent Einstein-Frame Non-Minimal Potential** directly in terms of
     `capital (Foundation.Bessel.R0 K) K`:
     `coherenceEinsteinPot ξ lamK K := lamK * (capital (Foundation.Bessel.R0 K) K) ^ 2 / (1 + ξ * capital (Foundation.Bessel.R0 K) K) ^ 2`;
   - `clr_coherence_capital_plateau_inflation_and_genesis_bridge` proves:
     1. **Melted Origin Vanishing, Strict Positivity, Plateau Ceiling & Strict Monotonicity on
        `(0, ∞)` (for ALL `ξ > 0, lamK > 0`):**
        - `coherenceEinsteinPot ξ lamK 0 = 0`,
        - `∀ K > 0, 0 < coherenceEinsteinPot ξ lamK K ∧ coherenceEinsteinPot ξ lamK K < lamK / ξ ^ 2`,
        - `StrictMonoOn (coherenceEinsteinPot ξ lamK) (Set.Ioi 0)`;
     2. **Exact Asymptotic Conformal / Non-Minimal Plateau Limit (`K → +∞`):**
        - `Filter.Tendsto (fun K => capital (Foundation.Bessel.R0 K) K) Filter.atTop Filter.atTop`,
        - `Filter.Tendsto (coherenceEinsteinPot ξ lamK) Filter.atTop (nhds (lamK / ξ ^ 2))`;
     3. **Complete Unbroken `t = 0 → Inflation → Melted Black Brane → Witness-B Crystallization`
        Bridge:**
        - smooth `S⁴` hemisphere South Pole & equatorial gluing (`scaleEuclidS4`, `scaleLorentzDS`,
          hemisphere volume `(4 / 3) π² R⁴` via Mod 50 `deSitterV3`),
        - non-empty Starobinsky `α = 1` slow-roll window (`75 ≤ Real.exp x ≤ 85` ⇒
          `96 / 100 < spectralTiltNs 1 x < 97 / 100`, `3 / 1000 < tensorToScalarR 1 x < 4 / 1000`,
          `51 < efoldIntegral 1 (Real.log (1 + 2 / Real.sqrt 3)) x < 60`, and the local-`V(x)`
          quasi-de Sitter entropy–CMB identity
          `deSitterEntropy M_Pl (starobinskyPot V_0 x) * scalarAmplitudeAs 1 V_0 M_Pl x * tensorToScalarR 1 x = 16`),
        - subcritical melted black-brane collapse (`0 < r_sub ≤ 4` ⇒ `clr < 0` on `K > 0`, unique
          `K = 0`, `capital = 0`, `coherenceEinsteinPot = 0`, `vacDepth = 0`, `critTemp = 0`), AND
        - supercritical `Spine.clr` Witness-B crystallization (`K_UV = 10 * K_IR`, `ε = ε_half`,
          `4 < r_IR < r_UV`, `clr = 0`, `F_Bessel = capital > 0`, strictly higher Einstein-frame
          potential at `K_UV` than `K_IR`, `35 < kL_GW < 38`, `140 < 4 * kL_GW < 152`, and
          post-inflationary reheating strictly into Module 56's melted black-brane phase
          `critTemp < inflatonReheatTemp` with `freeEnergyBB < -vacDepth` for all SM gravitational
          decay widths `Γ_φ ≥ 30` GeV).
   - **HARD BOUNDARY:** Proves exact Einstein-frame plateau flattening of the non-minimal
     `Coherence Capital` potential `coherenceEinsteinPot ξ lamK K` (`K → +∞ ↦ lamK / ξ²`) and
     unifies Parts 1–3 with Mod 47, Mod 50, Mod 53, and Mod 56 only; does NOT canonically normalize
     the kinetic term of the Bessel coupling `K` into the exact `starobinskyPot` coordinate `x` or
     derive the parameters `(ξ, lamK, M_Pl, Γ_φ, cBB, κ)` dynamically from Rung-0 microscopic
     oscillator equations.

HONEST STATUS: `proven`, 4 registered Rung-2 `NodeMeta` records (`Parts 1, 2, 3`
`root := .mathematics`, `Part 4` `root := .rooted`; completely kernel-certified with zero
placeholders, zero custom axioms, zero warnings, zero compiler option overrides, and zero global
instances; strictly standard Lean logical foundations `[propext, Classical.choice, Quot.sound]`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.EntropySpectrum
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung2_Matter_3D.SimplexProjectorAndLiquidCrystalGravity
import Foundation.Rung2_Matter_3D.FourDimCausalTriangulationsAndWickReggeAction
import Foundation.Rung2_Matter_3D.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy
import Foundation.Rung2_Matter_3D.CosmicCoherenceAscentPhaseTransitionBounceAndGwBackground

namespace Foundation.Rung2.NoBoundaryGenesisStarobinskyInflationAndReheating

open Foundation.Meta
open Foundation.Rung0 (capital)
open Foundation.Rung0.Spine (clr)
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity (F_Bessel F_Bessel_eq_capital)
open Foundation.Rung2.FourDimCausalTriangulationsAndWickReggeAction (deSitterV3)
open Foundation.Rung2.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy
  (kL_GW ε_half clr_coherence_boundary_goldberger_wise_hierarchy)
open Foundation.Rung2.CosmicCoherenceAscentPhaseTransitionBounceAndGwBackground
  (vacDepth critTemp freeEnergyBB clr_coherence_ascent_crystallization_and_cnr_window)

noncomputable section

/-! ## Part 1 — Exact Hartle–Hawking No-Boundary `S⁴` Hemisphere Gluing, Singular FRW Contrast & Gibbons–Hawking de Sitter Action -/

section HartleHawkingNoBoundaryGluingAndAction

/-- Euclidean round `S⁴` scale factor `a_E(τ) = R cos(τ / R)` on `τ ∈ [-π R / 2, 0]`, interpolating
smoothly from the no-boundary South Pole `a_E(-π R / 2) = 0` to the equator `a_E(0) = R`. -/
def scaleEuclidS4 (R τ : ℝ) : ℝ := R * Real.cos (τ / R)

/-- Lorentzian closed `k = +1` de Sitter scale factor `a_L(t) = R cosh(t / R)` emerging smoothly
from the `t = 0` equator `a_L(0) = R`. -/
def scaleLorentzDS (R t : ℝ) : ℝ := R * Real.cosh (t / R)

/-- Singular radiation-dominated FRW Big Bang scale factor `a_FRW(t) = c √t` (`c > 0, t > 0`). -/
def scaleRadFRW (c t : ℝ) : ℝ := c * Real.sqrt t

/-- Gibbons–Hawking de Sitter horizon entropy `S_dS = 24 π² M_Pl⁴ / V_0` in reduced Planck
convention `8 π G = 1 / M_Pl²` (`R² = 3 M_Pl² / V_0`, `A_dS / (4 G) = 8 π² M_Pl² R²`). -/
def deSitterEntropy (M_Pl V_0 : ℝ) : ℝ := 24 * Real.pi ^ 2 * M_Pl ^ 4 / V_0

/-- On-shell Euclidean gravitational action of the Hartle–Hawking `S⁴` hemisphere,
`I_E(S⁴_+) = -V_0 Vol(S⁴_+) = -12 π² M_Pl⁴ / V_0 = -S_dS / 2`. -/
def hemiActionHH (M_Pl V_0 : ℝ) : ℝ := -(12 * Real.pi ^ 2 * M_Pl ^ 4 / V_0)

lemma scaleEuclidS4_derivs {R : ℝ} (hR : 0 < R) (τ : ℝ) :
    HasDerivAt (scaleEuclidS4 R) (-Real.sin (τ / R)) τ ∧
    HasDerivAt (fun x : ℝ => -Real.sin (x / R)) (-(Real.cos (τ / R) / R)) τ := by
  have hdiv : HasDerivAt (fun x : ℝ => x / R) (1 / R) τ := by
    simpa using (hasDerivAt_id τ).div_const R
  constructor
  · have h1 : HasDerivAt (scaleEuclidS4 R) (R * (-Real.sin (τ / R) * (1 / R))) τ :=
      hdiv.cos.const_mul R
    convert h1 using 1
    field_simp [hR.ne']
  · have h2 : HasDerivAt (fun x : ℝ => -Real.sin (x / R)) (-(Real.cos (τ / R) * (1 / R))) τ :=
      hdiv.sin.neg
    convert h2 using 1
    ring

lemma scaleEuclidS4_south_pole {R : ℝ} (hR : 0 < R) :
    scaleEuclidS4 R (-(Real.pi * R / 2)) = 0 ∧
    deriv (scaleEuclidS4 R) (-(Real.pi * R / 2)) = 1 := by
  have harg : -(Real.pi * R / 2) / R = -(Real.pi / 2) := by
    field_simp [hR.ne']
  constructor
  · unfold scaleEuclidS4
    rw [harg, Real.cos_neg, Real.cos_pi_div_two, mul_zero]
  · rw [(scaleEuclidS4_derivs hR (-(Real.pi * R / 2))).1.deriv, harg,
      Real.sin_neg, neg_neg, Real.sin_pi_div_two]

lemma scaleRadFRW_hubble_blowup {c : ℝ} (hc : 0 < c) :
    (∀ t : ℝ, 0 < t →
      HasDerivAt (scaleRadFRW c) (c / (2 * Real.sqrt t)) t ∧
      (deriv (scaleRadFRW c) t / scaleRadFRW c t) ^ 2 = 1 / (4 * t ^ 2)) ∧
    Filter.Tendsto (fun t : ℝ => 1 / (4 * t ^ 2)) (nhdsWithin 0 (Set.Ioi 0)) Filter.atTop := by
  constructor
  · intro t ht
    have hd : HasDerivAt (scaleRadFRW c) (c / (2 * Real.sqrt t)) t := by
      have h1 : HasDerivAt (scaleRadFRW c) (c * (1 / (2 * Real.sqrt t))) t :=
        (Real.hasDerivAt_sqrt ht.ne').const_mul c
      convert h1 using 1
      ring
    refine ⟨hd, ?_⟩
    rw [hd.deriv]
    unfold scaleRadFRW
    have hsq_pos : 0 < Real.sqrt t := Real.sqrt_pos.mpr ht
    have hsq_sq : Real.sqrt t ^ 2 = t := Real.sq_sqrt ht.le
    have hratio : c / (2 * Real.sqrt t) / (c * Real.sqrt t) = 1 / (2 * t) := by
      field_simp [hc.ne', hsq_pos.ne', ht.ne']
      exact hsq_sq.symm
    rw [hratio]
    field_simp [ht.ne']
    ring
  · rw [Filter.tendsto_atTop]
    intro b
    set B : ℝ := max b 1
    have hB_pos : 0 < B := lt_of_lt_of_le (by norm_num) (le_max_right b 1)
    have hb_le_B : b ≤ B := le_max_left b 1
    set δ : ℝ := 1 / (2 * Real.sqrt B)
    have hδ_pos : 0 < δ := by positivity
    refine Filter.eventually_of_mem (Ioo_mem_nhdsGT hδ_pos) ?_
    intro t ht
    have ht_pos : 0 < t := ht.1
    have ht_lt : t < δ := ht.2
    have hsq_lt : t ^ 2 < δ ^ 2 := by nlinarith
    have hδ_sq : 4 * δ ^ 2 = 1 / B := by
      simp only [δ]
      have hsqrt_pos : 0 < Real.sqrt B := Real.sqrt_pos.mpr hB_pos
      field_simp [hsqrt_pos.ne', hB_pos.ne']
      rw [Real.sq_sqrt hB_pos.le]
      ring
    have h4t_lt : 4 * t ^ 2 < 1 / B := by linarith
    have h4t_pos : 0 < 4 * t ^ 2 := by positivity
    have hB_lt : B < 1 / (4 * t ^ 2) := by
      rw [lt_div_iff₀ h4t_pos]
      have hmul := (lt_div_iff₀ hB_pos).mp h4t_lt
      linarith
    linarith

lemma scaleLorentzDS_derivs_and_gluing {R : ℝ} (hR : 0 < R) :
    (∀ t : ℝ, HasDerivAt (scaleLorentzDS R) (Real.sinh (t / R)) t ∧
      HasDerivAt (fun x : ℝ => Real.sinh (x / R)) (Real.cosh (t / R) / R) t) ∧
    scaleEuclidS4 R 0 = R ∧ scaleLorentzDS R 0 = R ∧
    deriv (scaleEuclidS4 R) 0 = 0 ∧ deriv (scaleLorentzDS R) 0 = 0 ∧
    (-(Real.cos (0 / R) / R) = -(1 / R) ∧ -(1 / R) < 0) ∧
    (Real.cosh (0 / R) / R = 1 / R ∧ 0 < 1 / R) ∧
    (∀ t : ℝ,
      (Real.sinh (t / R) / scaleLorentzDS R t) ^ 2 + 1 / (scaleLorentzDS R t) ^ 2 = 1 / R ^ 2) ∧
    (∀ τ : ℝ, Real.cos (τ / R) ≠ 0 →
      ((-Real.sin (τ / R)) / scaleEuclidS4 R τ) ^ 2 - 1 / (scaleEuclidS4 R τ) ^ 2 = -(1 / R ^ 2)) := by
  have hLderiv : ∀ t : ℝ, HasDerivAt (scaleLorentzDS R) (Real.sinh (t / R)) t ∧
      HasDerivAt (fun x : ℝ => Real.sinh (x / R)) (Real.cosh (t / R) / R) t := by
    intro t
    have hdiv : HasDerivAt (fun x : ℝ => x / R) (1 / R) t := by
      simpa using (hasDerivAt_id t).div_const R
    constructor
    · have h1 : HasDerivAt (scaleLorentzDS R) (R * (Real.sinh (t / R) * (1 / R))) t :=
        hdiv.cosh.const_mul R
      convert h1 using 1
      field_simp [hR.ne']
    · have h2 : HasDerivAt (fun x : ℝ => Real.sinh (x / R)) (Real.cosh (t / R) * (1 / R)) t :=
        hdiv.sinh
      convert h2 using 1
      ring
  refine ⟨hLderiv, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simp [scaleEuclidS4]
  · simp [scaleLorentzDS]
  · rw [(scaleEuclidS4_derivs hR 0).1.deriv]
    simp
  · rw [(hLderiv 0).1.deriv]
    simp
  · constructor
    · simp
    · have : 0 < 1 / R := one_div_pos.mpr hR
      linarith
  · constructor
    · simp
    · exact one_div_pos.mpr hR
  · intro t
    unfold scaleLorentzDS
    have hcosh_ne : Real.cosh (t / R) ≠ 0 := (Real.cosh_pos (t / R)).ne'
    have hcs : Real.cosh (t / R) ^ 2 - Real.sinh (t / R) ^ 2 = 1 :=
      Real.cosh_sq_sub_sinh_sq (t / R)
    field_simp [hR.ne', hcosh_ne]
    nlinarith
  · intro τ hcos_ne
    unfold scaleEuclidS4
    have hsc : Real.sin (τ / R) ^ 2 + Real.cos (τ / R) ^ 2 = 1 :=
      Real.sin_sq_add_cos_sq (τ / R)
    field_simp [hR.ne', hcos_ne]
    nlinarith

lemma deSitter_hemisphere_4volume {R : ℝ} (hR : 0 < R) :
    ∫ τ in (-(Real.pi * R / 2))..(0 : ℝ), deSitterV3 R τ = (4 / 3) * Real.pi ^ 2 * R ^ 4 := by
  let G : ℝ → ℝ := fun τ =>
    2 * Real.pi ^ 2 * R ^ 4 * (Real.sin (τ / R) - (Real.sin (τ / R)) ^ 3 / 3)
  have hderiv : ∀ τ ∈ Set.uIcc (-(Real.pi * R / 2)) (0 : ℝ),
      HasDerivAt G (deSitterV3 R τ) τ := by
    intro τ _
    have hdiv : HasDerivAt (fun t : ℝ => t / R) (1 / R) τ := by
      simpa using (hasDerivAt_id τ).div_const R
    have hsin : HasDerivAt (fun t : ℝ => Real.sin (t / R)) (Real.cos (τ / R) * (1 / R)) τ :=
      hdiv.sin
    have hsin3 : HasDerivAt (fun t : ℝ => (Real.sin (t / R)) ^ 3 / 3)
        (3 * (Real.sin (τ / R)) ^ 2 * (Real.cos (τ / R) * (1 / R)) / 3) τ := by
      simpa [mul_assoc] using ((hsin.pow 3).div_const (3 : ℝ))
    have hG : HasDerivAt G
        (2 * Real.pi ^ 2 * R ^ 4 *
          (Real.cos (τ / R) * (1 / R) -
            3 * (Real.sin (τ / R)) ^ 2 * (Real.cos (τ / R) * (1 / R)) / 3)) τ :=
      (hsin.sub hsin3).const_mul (2 * Real.pi ^ 2 * R ^ 4)
    convert hG using 1
    unfold deSitterV3
    have hsin2 : (Real.sin (τ / R)) ^ 2 = 1 - (Real.cos (τ / R)) ^ 2 := by
      linarith [Real.sin_sq_add_cos_sq (τ / R)]
    field_simp [hR.ne']
    rw [hsin2]
    ring
  have hint : IntervalIntegrable (deSitterV3 R) MeasureTheory.volume
      (-(Real.pi * R / 2)) (0 : ℝ) := by
    have hcont : Continuous (deSitterV3 R) := by
      unfold deSitterV3
      fun_prop
    exact hcont.intervalIntegrable _ _
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint]
  have harg_lo : -(Real.pi * R / 2) / R = -(Real.pi / 2) := by
    field_simp [hR.ne']
  simp only [G, zero_div, Real.sin_zero, harg_lo, Real.sin_neg, Real.sin_pi_div_two]
  ring

lemma hemiActionHH_gibbons_hawking_and_monotonicity {M_Pl : ℝ} (hM : 0 < M_Pl) :
    (∀ R V_0 : ℝ, 0 < R → 0 < V_0 → R ^ 2 = 3 * M_Pl ^ 2 / V_0 →
      -(V_0 * ((4 / 3) * Real.pi ^ 2 * R ^ 4)) = hemiActionHH M_Pl V_0 ∧
      -(2 * hemiActionHH M_Pl V_0) = deSitterEntropy M_Pl V_0 ∧
      deSitterEntropy M_Pl V_0 = 8 * Real.pi ^ 2 * M_Pl ^ 2 * R ^ 2) ∧
    (∀ V_0 : ℝ, 0 < V_0 →
      Real.exp (-(2 * hemiActionHH M_Pl V_0)) = Real.exp (deSitterEntropy M_Pl V_0) ∧
      Real.exp (2 * hemiActionHH M_Pl V_0) = Real.exp (-(deSitterEntropy M_Pl V_0))) ∧
    StrictAntiOn (fun V_0 : ℝ => Real.exp (-(2 * hemiActionHH M_Pl V_0))) (Set.Ioi 0) ∧
    StrictMonoOn (fun V_0 : ℝ => Real.exp (2 * hemiActionHH M_Pl V_0)) (Set.Ioi 0) := by
  have hcoeff : 0 < 24 * Real.pi ^ 2 * M_Pl ^ 4 := by positivity
  have hHH_eq : ∀ V_0 : ℝ, -(2 * hemiActionHH M_Pl V_0) = deSitterEntropy M_Pl V_0 := by
    intro V_0
    unfold hemiActionHH deSitterEntropy
    ring
  have hV_eq : ∀ V_0 : ℝ, 2 * hemiActionHH M_Pl V_0 = -(deSitterEntropy M_Pl V_0) := by
    intro V_0
    unfold hemiActionHH deSitterEntropy
    ring
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro R V_0 _ hV hR2
    have hR4 : R ^ 4 = (3 * M_Pl ^ 2 / V_0) ^ 2 := by
      calc R ^ 4 = (R ^ 2) ^ 2 := by ring
        _ = (3 * M_Pl ^ 2 / V_0) ^ 2 := by rw [hR2]
    refine ⟨?_, hHH_eq V_0, ?_⟩
    · rw [hR4]
      unfold hemiActionHH
      field_simp [hV.ne']
      ring
    · rw [hR2]
      unfold deSitterEntropy
      field_simp [hV.ne']
      ring
  · intro V_0 _
    rw [hHH_eq V_0, hV_eq V_0]
    exact ⟨rfl, rfl⟩
  · intro V₁ hV₁ V₂ hV₂ hlt
    rw [Set.mem_Ioi] at hV₁ hV₂
    dsimp only
    rw [hHH_eq V₁, hHH_eq V₂, Real.exp_lt_exp]
    unfold deSitterEntropy
    exact div_lt_div_of_pos_left hcoeff hV₁ hlt
  · intro V₁ hV₁ V₂ hV₂ hlt
    rw [Set.mem_Ioi] at hV₁ hV₂
    dsimp only
    rw [hV_eq V₁, hV_eq V₂, Real.exp_lt_exp]
    unfold deSitterEntropy
    have hdiv : 24 * Real.pi ^ 2 * M_Pl ^ 4 / V₂ < 24 * Real.pi ^ 2 * M_Pl ^ 4 / V₁ :=
      div_lt_div_of_pos_left hcoeff hV₁ hlt
    linarith

/-- **Part 1 Headline Theorem (Module 57, `.mathematics`, chaining Mod 50 `deSitterV3`):**
Exact Hartle–Hawking no-boundary `S⁴` hemisphere regularity, singular radiation-FRW Big Bang
contrast, smooth `C¹` equatorial gluing (`τ = 0 ↔ t = 0`) with closed `k = +1` Friedmann
equations, exact FTC hemisphere 4-volume `(4 / 3) π² R⁴`, Gibbons–Hawking area law
`S_dS = 8 π² M_Pl² R²`, and exact opposite monotonicity of Hartle–Hawking vs. Vilenkin
nucleation weights in `V_0 > 0`. -/
theorem hartle_hawking_s4_no_boundary_gluing_and_ds_action :
    (∀ R : ℝ, 0 < R →
      (∀ τ : ℝ, HasDerivAt (scaleEuclidS4 R) (-Real.sin (τ / R)) τ ∧
        HasDerivAt (fun x : ℝ => -Real.sin (x / R)) (-(Real.cos (τ / R) / R)) τ) ∧
      scaleEuclidS4 R (-(Real.pi * R / 2)) = 0 ∧
      deriv (scaleEuclidS4 R) (-(Real.pi * R / 2)) = 1) ∧
    (∀ c : ℝ, 0 < c →
      (∀ t : ℝ, 0 < t →
        HasDerivAt (scaleRadFRW c) (c / (2 * Real.sqrt t)) t ∧
        (deriv (scaleRadFRW c) t / scaleRadFRW c t) ^ 2 = 1 / (4 * t ^ 2)) ∧
      Filter.Tendsto (fun t : ℝ => 1 / (4 * t ^ 2)) (nhdsWithin 0 (Set.Ioi 0)) Filter.atTop) ∧
    (∀ R : ℝ, 0 < R →
      (∀ t : ℝ, HasDerivAt (scaleLorentzDS R) (Real.sinh (t / R)) t ∧
        HasDerivAt (fun x : ℝ => Real.sinh (x / R)) (Real.cosh (t / R) / R) t) ∧
      scaleEuclidS4 R 0 = R ∧ scaleLorentzDS R 0 = R ∧
      deriv (scaleEuclidS4 R) 0 = 0 ∧ deriv (scaleLorentzDS R) 0 = 0 ∧
      (-(Real.cos (0 / R) / R) = -(1 / R) ∧ -(1 / R) < 0) ∧
      (Real.cosh (0 / R) / R = 1 / R ∧ 0 < 1 / R) ∧
      (∀ t : ℝ,
        (Real.sinh (t / R) / scaleLorentzDS R t) ^ 2 + 1 / (scaleLorentzDS R t) ^ 2 = 1 / R ^ 2) ∧
      (∀ τ : ℝ, Real.cos (τ / R) ≠ 0 →
        ((-Real.sin (τ / R)) / scaleEuclidS4 R τ) ^ 2 - 1 / (scaleEuclidS4 R τ) ^ 2 = -(1 / R ^ 2))) ∧
    (∀ R : ℝ, 0 < R →
      ∫ τ in (-(Real.pi * R / 2))..(0 : ℝ), deSitterV3 R τ = (4 / 3) * Real.pi ^ 2 * R ^ 4) ∧
    (∀ M_Pl : ℝ, 0 < M_Pl →
      (∀ R V_0 : ℝ, 0 < R → 0 < V_0 → R ^ 2 = 3 * M_Pl ^ 2 / V_0 →
        -(V_0 * ((4 / 3) * Real.pi ^ 2 * R ^ 4)) = hemiActionHH M_Pl V_0 ∧
        -(2 * hemiActionHH M_Pl V_0) = deSitterEntropy M_Pl V_0 ∧
        deSitterEntropy M_Pl V_0 = 8 * Real.pi ^ 2 * M_Pl ^ 2 * R ^ 2) ∧
      (∀ V_0 : ℝ, 0 < V_0 →
        Real.exp (-(2 * hemiActionHH M_Pl V_0)) = Real.exp (deSitterEntropy M_Pl V_0) ∧
        Real.exp (2 * hemiActionHH M_Pl V_0) = Real.exp (-(deSitterEntropy M_Pl V_0))) ∧
      StrictAntiOn (fun V_0 : ℝ => Real.exp (-(2 * hemiActionHH M_Pl V_0))) (Set.Ioi 0) ∧
      StrictMonoOn (fun V_0 : ℝ => Real.exp (2 * hemiActionHH M_Pl V_0)) (Set.Ioi 0)) :=
  ⟨fun _ hR => ⟨scaleEuclidS4_derivs hR, (scaleEuclidS4_south_pole hR).1, (scaleEuclidS4_south_pole hR).2⟩,
   fun _ hc => scaleRadFRW_hubble_blowup hc,
   fun _ hR => scaleLorentzDS_derivs_and_gluing hR,
   fun _ hR => deSitter_hemisphere_4volume hR,
   fun _ hM => hemiActionHH_gibbons_hawking_and_monotonicity hM⟩

end HartleHawkingNoBoundaryGluingAndAction

/-! ## Part 2 — Exact Starobinsky `R²` / `α`-Attractor Conformal Plateau, Exact FTC `e`-Fold Integral & Kernel-Certified Planck / BK18 / LiteBIRD `(n_s, r)` Bounds -/

section StarobinskyPlateauSlowRollAndPlanck

/-- Exact Starobinsky `R²` / `α`-attractor Einstein-frame conformal plateau potential
`V(x) = V_0 (1 - e^{-x})²` in dimensionless canonical field coordinate
`x = √(2 / (3 α)) * φ / M_Pl` (`α = 1` is exact 1-loop Sakharov `R²` Starobinsky and universal
large-`ξ` non-minimal inflation). -/
def starobinskyPot (V_0 x : ℝ) : ℝ := V_0 * (1 - Real.exp (-x)) ^ 2

/-- Exact first potential slow-roll parameter `ε_V(α, x) = 4 / (3 α (e^x - 1)²)`. -/
def slowRollEps (α x : ℝ) : ℝ := 4 / (3 * α * (Real.exp x - 1) ^ 2)

/-- Exact second potential slow-roll parameter `η_V(α, x) = 4 (2 - e^x) / (3 α (e^x - 1)²)`. -/
def slowRollEta (α x : ℝ) : ℝ := 4 * (2 - Real.exp x) / (3 * α * (Real.exp x - 1) ^ 2)

/-- Exact slow-roll `e`-fold count `N_e(α, x_1, x_2) = (3 α / 4) ((e^{x_2} - e^{x_1}) - (x_2 - x_1))`
integrated from `x_1` to `x_2`. -/
def efoldIntegral (α x_1 x_2 : ℝ) : ℝ :=
  (3 * α / 4) * ((Real.exp x_2 - Real.exp x_1) - (x_2 - x_1))

/-- Leading-order slow-roll scalar spectral index `n_s(α, x) = 1 - 6 ε_V(α, x) + 2 η_V(α, x)`. -/
def spectralTiltNs (α x : ℝ) : ℝ := 1 - 6 * slowRollEps α x + 2 * slowRollEta α x

/-- Leading-order slow-roll tensor-to-scalar ratio `r(α, x) = 16 ε_V(α, x)`. -/
def tensorToScalarR (α x : ℝ) : ℝ := 16 * slowRollEps α x

lemma starobinsky_canonical_derivs_and_slowRoll {V_0 α : ℝ} (hV : 0 < V_0) (hα : 0 < α) :
    let c : ℝ := Real.sqrt (2 / (3 * α))
    let φ_pot : ℝ → ℝ := fun φ => starobinskyPot V_0 (c * φ)
    (∀ φ : ℝ,
      HasDerivAt φ_pot (2 * c * V_0 * Real.exp (-(c * φ)) * (1 - Real.exp (-(c * φ)))) φ ∧
      HasDerivAt (deriv φ_pot)
        (2 * c ^ 2 * V_0 * Real.exp (-(c * φ)) * (2 * Real.exp (-(c * φ)) - 1)) φ) ∧
    (∀ φ : ℝ, 0 < φ →
      (1 / 2) * (deriv φ_pot φ / φ_pot φ) ^ 2 = slowRollEps α (c * φ) ∧
      deriv (deriv φ_pot) φ / φ_pot φ = slowRollEta α (c * φ)) ∧
    (∀ x : ℝ, 0 < x →
      (3 * α / 4) * (Real.exp x - 1) = (1 / c) * (φ_pot (x / c) / deriv φ_pot (x / c))) := by
  dsimp only
  set c : ℝ := Real.sqrt (2 / (3 * α))
  set φ_pot : ℝ → ℝ := fun φ => starobinskyPot V_0 (c * φ)
  have hc_pos : 0 < c := Real.sqrt_pos.mpr (by positivity)
  have hc_sq : c ^ 2 = 2 / (3 * α) := Real.sq_sqrt (by positivity)
  have h1 : ∀ φ : ℝ,
      HasDerivAt φ_pot (2 * c * V_0 * Real.exp (-(c * φ)) * (1 - Real.exp (-(c * φ)))) φ := by
    intro φ
    have hlin : HasDerivAt (fun ψ : ℝ => -(c * ψ)) (-c) φ := by
      simpa using (((hasDerivAt_id φ).const_mul c).fun_neg)
    have hexp : HasDerivAt (fun ψ : ℝ => Real.exp (-(c * ψ))) (Real.exp (-(c * φ)) * (-c)) φ :=
      hlin.exp
    have hsub : HasDerivAt (fun ψ : ℝ => 1 - Real.exp (-(c * ψ)))
        (-(Real.exp (-(c * φ)) * (-c))) φ :=
      hexp.const_sub 1
    have hsq : HasDerivAt (fun ψ : ℝ => (1 - Real.exp (-(c * ψ))) ^ 2)
        (2 * (1 - Real.exp (-(c * φ))) * (-(Real.exp (-(c * φ)) * (-c)))) φ := by
      simpa [pow_one] using hsub.fun_pow 2
    have hmul : HasDerivAt φ_pot
        (V_0 * (2 * (1 - Real.exp (-(c * φ))) * (-(Real.exp (-(c * φ)) * (-c))))) φ :=
      hsq.const_mul V_0
    convert hmul using 1
    ring
  have hderiv_fun : deriv φ_pot =
      fun ψ : ℝ => 2 * c * V_0 * Real.exp (-(c * ψ)) * (1 - Real.exp (-(c * ψ))) := by
    funext ψ
    exact (h1 ψ).deriv
  have h2 : ∀ φ : ℝ,
      HasDerivAt (deriv φ_pot)
        (2 * c ^ 2 * V_0 * Real.exp (-(c * φ)) * (2 * Real.exp (-(c * φ)) - 1)) φ := by
    intro φ
    rw [hderiv_fun]
    have hlin : HasDerivAt (fun ψ : ℝ => -(c * ψ)) (-c) φ := by
      simpa using (((hasDerivAt_id φ).const_mul c).fun_neg)
    have hexp : HasDerivAt (fun ψ : ℝ => Real.exp (-(c * ψ))) (Real.exp (-(c * φ)) * (-c)) φ :=
      hlin.exp
    have hsub : HasDerivAt (fun ψ : ℝ => 1 - Real.exp (-(c * ψ)))
        (-(Real.exp (-(c * φ)) * (-c))) φ :=
      hexp.const_sub 1
    have hprod := (hexp.const_mul (2 * c * V_0)).mul hsub
    convert hprod using 1
    ring
  refine ⟨fun φ => ⟨h1 φ, h2 φ⟩, ?_, ?_⟩
  · intro φ hφ
    have hx_pos : 0 < c * φ := mul_pos hc_pos hφ
    have hexp_gt1 : 1 < Real.exp (c * φ) := Real.one_lt_exp_iff.mpr hx_pos
    have hexp_sub_ne : Real.exp (c * φ) - 1 ≠ 0 := sub_ne_zero.mpr hexp_gt1.ne'
    have hexp_pos : 0 < Real.exp (c * φ) := Real.exp_pos _
    have hneg_exp : Real.exp (-(c * φ)) = (Real.exp (c * φ))⁻¹ := Real.exp_neg (c * φ)
    have h1sub_ne : 1 - Real.exp (-(c * φ)) ≠ 0 := by
      rw [hneg_exp]
      have hinv_lt1 : (Real.exp (c * φ))⁻¹ < 1 := inv_lt_one_of_one_lt₀ hexp_gt1
      linarith
    constructor
    · rw [(h1 φ).deriv]
      simp only [starobinskyPot, slowRollEps, hneg_exp]
      have hrat : 2 * c * V_0 * (Real.exp (c * φ))⁻¹ * (1 - (Real.exp (c * φ))⁻¹) /
          (V_0 * (1 - (Real.exp (c * φ))⁻¹) ^ 2) = 2 * c / (Real.exp (c * φ) - 1) := by
        field_simp [hV.ne', hexp_pos.ne', hexp_sub_ne]
      rw [hrat]
      have hstep : (1 / 2 : ℝ) * (2 * c / (Real.exp (c * φ) - 1)) ^ 2 =
          2 * c ^ 2 / (Real.exp (c * φ) - 1) ^ 2 := by
        field_simp [hexp_sub_ne]
      rw [hstep, hc_sq]
      field_simp [hα.ne', hexp_sub_ne]
      ring
    · rw [(h2 φ).deriv]
      simp only [starobinskyPot, slowRollEta, hneg_exp]
      have hstep : 2 * c ^ 2 * V_0 * (Real.exp (c * φ))⁻¹ * (2 * (Real.exp (c * φ))⁻¹ - 1) /
          (V_0 * (1 - (Real.exp (c * φ))⁻¹) ^ 2) =
          2 * c ^ 2 * (2 - Real.exp (c * φ)) / (Real.exp (c * φ) - 1) ^ 2 := by
        field_simp [hV.ne', hexp_pos.ne', hexp_sub_ne, h1sub_ne]
      rw [hstep, hc_sq]
      field_simp [hα.ne', hexp_sub_ne]
      ring
  · intro x hx
    have hcx : c * (x / c) = x := mul_div_cancel₀ x hc_pos.ne'
    have hexp_gt1 : 1 < Real.exp x := Real.one_lt_exp_iff.mpr hx
    have hexp_pos : 0 < Real.exp x := Real.exp_pos x
    have hneg_exp : Real.exp (-x) = (Real.exp x)⁻¹ := Real.exp_neg x
    have h1sub_ne : 1 - (Real.exp x)⁻¹ ≠ 0 := by
      have hinv_lt1 : (Real.exp x)⁻¹ < 1 := inv_lt_one_of_one_lt₀ hexp_gt1
      linarith
    rw [(h1 (x / c)).deriv]
    simp only [starobinskyPot, hcx, hneg_exp]
    have hstep : (1 / c) * (V_0 * (1 - (Real.exp x)⁻¹) ^ 2 /
        (2 * c * V_0 * (Real.exp x)⁻¹ * (1 - (Real.exp x)⁻¹))) =
        (Real.exp x - 1) / (2 * c ^ 2) := by
      field_simp [hc_pos.ne', hV.ne', hexp_pos.ne', h1sub_ne]
    rw [hstep, hc_sq]
    field_simp [hα.ne']
    ring

lemma slowRoll_monotone_concavity_and_end {α : ℝ} (hα : 0 < α) :
    (∀ x : ℝ, 0 < x → 0 < slowRollEps α x) ∧
    StrictAntiOn (slowRollEps α) (Set.Ioi 0) ∧
    (∀ x : ℝ, 0 < x → (slowRollEta α x < 0 ↔ 2 < Real.exp x)) ∧
    (let x_end : ℝ := Real.log (1 + 2 / Real.sqrt (3 * α));
      0 < x_end ∧ slowRollEps α x_end = 1) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro x hx
    unfold slowRollEps
    have hsub : 0 < Real.exp x - 1 := sub_pos.mpr (Real.one_lt_exp_iff.mpr hx)
    positivity
  · intro x₁ hx₁ x₂ hx₂ hlt
    rw [Set.mem_Ioi] at hx₁ hx₂
    unfold slowRollEps
    have h1 : 0 < Real.exp x₁ - 1 := sub_pos.mpr (Real.one_lt_exp_iff.mpr hx₁)
    have hlt_exp : Real.exp x₁ - 1 < Real.exp x₂ - 1 :=
      sub_lt_sub_right (Real.exp_lt_exp.mpr hlt) 1
    have hsq : (Real.exp x₁ - 1) ^ 2 < (Real.exp x₂ - 1) ^ 2 := by nlinarith
    have hden1 : 0 < 3 * α * (Real.exp x₁ - 1) ^ 2 := by positivity
    have hden_lt : 3 * α * (Real.exp x₁ - 1) ^ 2 < 3 * α * (Real.exp x₂ - 1) ^ 2 :=
      mul_lt_mul_of_pos_left hsq (by positivity)
    exact div_lt_div_of_pos_left (by norm_num) hden1 hden_lt
  · intro x hx
    unfold slowRollEta
    have hsub : 0 < Real.exp x - 1 := sub_pos.mpr (Real.one_lt_exp_iff.mpr hx)
    have hden : 0 < 3 * α * (Real.exp x - 1) ^ 2 := by positivity
    rw [div_lt_iff₀ hden, zero_mul]
    constructor <;> intro h <;> linarith
  · dsimp only
    have hsq3α : 0 < Real.sqrt (3 * α) := Real.sqrt_pos.mpr (by positivity)
    have harg_gt1 : 1 < 1 + 2 / Real.sqrt (3 * α) := by
      have : 0 < 2 / Real.sqrt (3 * α) := by positivity
      linarith
    have hx_pos : 0 < Real.log (1 + 2 / Real.sqrt (3 * α)) := Real.log_pos harg_gt1
    refine ⟨hx_pos, ?_⟩
    unfold slowRollEps
    rw [Real.exp_log (by linarith)]
    have hsub : 1 + 2 / Real.sqrt (3 * α) - 1 = 2 / Real.sqrt (3 * α) := by ring
    rw [hsub]
    have hsq_eq : (2 / Real.sqrt (3 * α)) ^ 2 = 4 / (3 * α) := by
      rw [div_pow, Real.sq_sqrt (by positivity)]
      norm_num
    rw [hsq_eq]
    field_simp [hα.ne']

lemma efoldIntegral_ftc {α x_1 x_2 : ℝ} :
    ∫ x in x_1..x_2, (3 * α / 4) * (Real.exp x - 1) = efoldIntegral α x_1 x_2 := by
  let G : ℝ → ℝ := fun x => (3 * α / 4) * (Real.exp x - x)
  have hderiv : ∀ x ∈ Set.uIcc x_1 x_2, HasDerivAt G ((3 * α / 4) * (Real.exp x - 1)) x := by
    intro x _
    exact ((Real.hasDerivAt_exp x).sub (hasDerivAt_id x)).const_mul (3 * α / 4)
  have hint : IntervalIntegrable (fun x : ℝ => (3 * α / 4) * (Real.exp x - 1))
      MeasureTheory.volume x_1 x_2 := by
    have hcont : Continuous (fun x : ℝ => (3 * α / 4) * (Real.exp x - 1)) := by fun_prop
    exact hcont.intervalIntegrable _ _
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint]
  simp only [G, efoldIntegral]
  ring

lemma spectral_observables_and_planck_window :
    (∀ α x : ℝ, 0 < α → 0 < x →
      1 - spectralTiltNs α x = 8 * (Real.exp x + 1) / (3 * α * (Real.exp x - 1) ^ 2) ∧
      tensorToScalarR α x = 64 / (3 * α * (Real.exp x - 1) ^ 2) ∧
      tensorToScalarR α x = (8 / (Real.exp x + 1)) * (1 - spectralTiltNs α x)) ∧
    (∀ x : ℝ, 0 < x → 75 ≤ Real.exp x → Real.exp x ≤ 85 →
      (96 / 100 : ℝ) < spectralTiltNs 1 x ∧ spectralTiltNs 1 x < 97 / 100 ∧
      (3 / 1000 : ℝ) < tensorToScalarR 1 x ∧ tensorToScalarR 1 x < 4 / 1000 ∧
      (51 : ℝ) < efoldIntegral 1 (Real.log (1 + 2 / Real.sqrt 3)) x ∧
      efoldIntegral 1 (Real.log (1 + 2 / Real.sqrt 3)) x < 60) := by
  have hgen : ∀ α x : ℝ, 0 < α → 0 < x →
      1 - spectralTiltNs α x = 8 * (Real.exp x + 1) / (3 * α * (Real.exp x - 1) ^ 2) ∧
      tensorToScalarR α x = 64 / (3 * α * (Real.exp x - 1) ^ 2) ∧
      tensorToScalarR α x = (8 / (Real.exp x + 1)) * (1 - spectralTiltNs α x) := by
    intro α x hα hx
    have hsub_ne : Real.exp x - 1 ≠ 0 := sub_ne_zero.mpr (Real.one_lt_exp_iff.mpr hx).ne'
    have hadd_ne : Real.exp x + 1 ≠ 0 := by linarith [Real.exp_pos x]
    have hns : 1 - spectralTiltNs α x = 8 * (Real.exp x + 1) / (3 * α * (Real.exp x - 1) ^ 2) := by
      unfold spectralTiltNs slowRollEps slowRollEta
      field_simp [hα.ne', hsub_ne]
      ring
    have hr : tensorToScalarR α x = 64 / (3 * α * (Real.exp x - 1) ^ 2) := by
      unfold tensorToScalarR slowRollEps
      ring
    refine ⟨hns, hr, ?_⟩
    rw [hns, hr]
    field_simp [hα.ne', hsub_ne, hadd_ne]
    ring
  refine ⟨hgen, ?_⟩
  intro x hx hlo hhi
  obtain ⟨hns, hr, _⟩ := hgen 1 x (by norm_num) hx
  set u : ℝ := Real.exp x
  have hden_pos : 0 < 3 * (1 : ℝ) * (u - 1) ^ 2 := by nlinarith
  have hns_lo : 8 * (u + 1) / (3 * (1 : ℝ) * (u - 1) ^ 2) < 4 / 100 := by
    rw [div_lt_iff₀ hden_pos]
    nlinarith
  have hns_hi : (3 / 100 : ℝ) < 8 * (u + 1) / (3 * (1 : ℝ) * (u - 1) ^ 2) := by
    rw [lt_div_iff₀ hden_pos]
    nlinarith
  have hr_lo : (3 / 1000 : ℝ) < 64 / (3 * (1 : ℝ) * (u - 1) ^ 2) := by
    rw [lt_div_iff₀ hden_pos]
    nlinarith
  have hr_hi : 64 / (3 * (1 : ℝ) * (u - 1) ^ 2) < 4 / 1000 := by
    rw [div_lt_iff₀ hden_pos]
    nlinarith
  -- Kernel-certified e-fold bounds 51 < N_* < 60 at α = 1 for 75 ≤ e^x ≤ 85
  set x_end : ℝ := Real.log (1 + 2 / Real.sqrt 3)
  have hsq3_pos : 0 < Real.sqrt 3 := Real.sqrt_pos.mpr (by norm_num)
  have hsq3_lo : (5 / 3 : ℝ) < Real.sqrt 3 := by
    have h := Real.sqrt_lt_sqrt (by norm_num) (by norm_num : (25 / 9 : ℝ) < 3)
    have h25 : Real.sqrt (25 / 9 : ℝ) = 5 / 3 := by
      rw [show (25 / 9 : ℝ) = (5 / 3) ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
    linarith
  have hsq3_hi : Real.sqrt 3 < 2 := by
    have h := Real.sqrt_lt_sqrt (by norm_num) (by norm_num : (3 : ℝ) < 4)
    have h4 : Real.sqrt (4 : ℝ) = 2 := by
      rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
    linarith
  have h2div_lo : (1 : ℝ) < 2 / Real.sqrt 3 := by
    rw [lt_div_iff₀ hsq3_pos]
    linarith
  have h2div_hi : 2 / Real.sqrt 3 < 6 / 5 := by
    rw [div_lt_iff₀ hsq3_pos]
    linarith
  have hexp_end : Real.exp x_end = 1 + 2 / Real.sqrt 3 := Real.exp_log (by linarith)
  have he1_lo : (27 / 10 : ℝ) < Real.exp 1 := by
    linarith [Real.exp_one_gt_d9]
  have he1_hi : Real.exp 1 < 272 / 100 := by
    linarith [Real.exp_one_lt_d9]
  have hxend_lo : (1 / 2 : ℝ) < x_end := by
    have hexp_half_sq : Real.exp (1 / 2 : ℝ) ^ 2 = Real.exp 1 := by
      rw [pow_two, ← Real.exp_add]
      norm_num
    have hexp_half_lt2 : Real.exp (1 / 2 : ℝ) < 2 := by
      have hpos : 0 < Real.exp (1 / 2 : ℝ) := Real.exp_pos _
      nlinarith
    have hlt : Real.exp (1 / 2 : ℝ) < Real.exp x_end := by linarith
    exact Real.exp_lt_exp.mp hlt
  have hxend_hi : x_end < 1 := by
    have hlt : Real.exp x_end < Real.exp 1 := by linarith
    exact Real.exp_lt_exp.mp hlt
  have hx_lo : (4 : ℝ) < x := by
    have he4_eq : Real.exp 4 = Real.exp 1 ^ 4 := by
      rw [← Real.exp_nat_mul]
      norm_num
    have he4_lt : Real.exp 1 ^ 4 < (272 / 100 : ℝ) ^ 4 :=
      pow_lt_pow_left₀ he1_hi (Real.exp_pos 1).le (by norm_num)
    have h75 : (272 / 100 : ℝ) ^ 4 < 75 := by norm_num
    have hlt : Real.exp 4 < Real.exp x := by linarith
    exact Real.exp_lt_exp.mp hlt
  have hx_hi : x < 5 := by
    have he5_eq : Real.exp 5 = Real.exp 1 ^ 5 := by
      rw [← Real.exp_nat_mul]
      norm_num
    have he5_gt : (27 / 10 : ℝ) ^ 5 < Real.exp 1 ^ 5 :=
      pow_lt_pow_left₀ he1_lo (by norm_num) (by norm_num)
    have h85 : (85 : ℝ) < (27 / 10 : ℝ) ^ 5 := by norm_num
    have hlt : Real.exp x < Real.exp 5 := by linarith
    exact Real.exp_lt_exp.mp hlt
  have hN_lo : (51 : ℝ) < efoldIntegral 1 x_end x := by
    unfold efoldIntegral
    linarith
  have hN_hi : efoldIntegral 1 x_end x < 60 := by
    unfold efoldIntegral
    linarith
  refine ⟨by linarith, by linarith, by linarith, by linarith, hN_lo, hN_hi⟩

/-- **Part 2 Headline Theorem (Module 57, `.mathematics`):**
Exact Starobinsky `R²` / `α`-attractor Einstein-frame conformal plateau slow-roll derivatives
(in units `M_Pl = 1`), monotonicity, concavity threshold `e^x > 2`, exact end of slow-roll at
`x_end = log(1 + 2 / √(3 α))`, exact FTC `e`-fold integral connected directly to `V / V'_φ`,
closed-form `(n_s, r)` laws with universal consistency relation, and kernel-certified Planck 2018 +
BK18 + LiteBIRD window (`0.96 < n_s < 0.97`, `0.003 < r < 0.004`, and `51 < N_* < 60` `e`-folds
for `α = 1`, `75 ≤ e^x ≤ 85`). -/
theorem starobinsky_plateau_slow_roll_efolds_and_planck_bounds :
    (∀ V_0 α : ℝ, 0 < V_0 → 0 < α →
      let c : ℝ := Real.sqrt (2 / (3 * α))
      let φ_pot : ℝ → ℝ := fun φ => starobinskyPot V_0 (c * φ)
      (∀ φ : ℝ,
        HasDerivAt φ_pot (2 * c * V_0 * Real.exp (-(c * φ)) * (1 - Real.exp (-(c * φ)))) φ ∧
        HasDerivAt (deriv φ_pot)
          (2 * c ^ 2 * V_0 * Real.exp (-(c * φ)) * (2 * Real.exp (-(c * φ)) - 1)) φ) ∧
      (∀ φ : ℝ, 0 < φ →
        (1 / 2) * (deriv φ_pot φ / φ_pot φ) ^ 2 = slowRollEps α (c * φ) ∧
        deriv (deriv φ_pot) φ / φ_pot φ = slowRollEta α (c * φ)) ∧
      (∀ x : ℝ, 0 < x →
        (3 * α / 4) * (Real.exp x - 1) = (1 / c) * (φ_pot (x / c) / deriv φ_pot (x / c)))) ∧
    (∀ α : ℝ, 0 < α →
      (∀ x : ℝ, 0 < x → 0 < slowRollEps α x) ∧
      StrictAntiOn (slowRollEps α) (Set.Ioi 0) ∧
      (∀ x : ℝ, 0 < x → (slowRollEta α x < 0 ↔ 2 < Real.exp x)) ∧
      (let x_end : ℝ := Real.log (1 + 2 / Real.sqrt (3 * α));
        0 < x_end ∧ slowRollEps α x_end = 1)) ∧
    (∀ α x_1 x_2 : ℝ, 0 < α → 0 < x_1 → x_1 ≤ x_2 →
      ∫ x in x_1..x_2, (3 * α / 4) * (Real.exp x - 1) = efoldIntegral α x_1 x_2) ∧
    (∀ α x : ℝ, 0 < α → 0 < x →
      1 - spectralTiltNs α x = 8 * (Real.exp x + 1) / (3 * α * (Real.exp x - 1) ^ 2) ∧
      tensorToScalarR α x = 64 / (3 * α * (Real.exp x - 1) ^ 2) ∧
      tensorToScalarR α x = (8 / (Real.exp x + 1)) * (1 - spectralTiltNs α x)) ∧
    (∀ x : ℝ, 0 < x → 75 ≤ Real.exp x → Real.exp x ≤ 85 →
      (96 / 100 : ℝ) < spectralTiltNs 1 x ∧ spectralTiltNs 1 x < 97 / 100 ∧
      (3 / 1000 : ℝ) < tensorToScalarR 1 x ∧ tensorToScalarR 1 x < 4 / 1000 ∧
      (51 : ℝ) < efoldIntegral 1 (Real.log (1 + 2 / Real.sqrt 3)) x ∧
      efoldIntegral 1 (Real.log (1 + 2 / Real.sqrt 3)) x < 60) :=
  ⟨fun _ _ hV hα => starobinsky_canonical_derivs_and_slowRoll hV hα,
   fun _ hα => slowRoll_monotone_concavity_and_end hα,
   fun _ _ _ _ _ _ => efoldIntegral_ftc,
   spectral_observables_and_planck_window.1,
   spectral_observables_and_planck_window.2⟩

end StarobinskyPlateauSlowRollAndPlanck

/-! ## Part 3 — Exact Primordial Scalar Amplitude `A_s`, Universal `S_dS · A_s · r = 16` Entropy–CMB Law & Post-Inflationary Reheating Above Module 56 `critTemp` -/

section PrimordialAmplitudeEntropyLawAndReheating

/-- Leading-order slow-roll primordial scalar perturbation amplitude
`A_s = V(x) / (24 π² M_Pl⁴ ε_V(α, x))`. -/
def scalarAmplitudeAs (α V_0 M_Pl x : ℝ) : ℝ :=
  starobinskyPot V_0 x / (24 * Real.pi ^ 2 * M_Pl ^ 4 * slowRollEps α x)

/-- Sudden-decay perturbative post-inflationary reheating temperature
`T_rh = (3 M_Pl² Γ_φ² / c_rad)^(1/4)` from the slow-decay reheating condition `H(T_rh) = Γ_φ`
(`c_rad T_rh⁴ = 3 M_Pl² Γ_φ²`; contrasted with `3 H = Γ_φ`, which rescales `T_rh` by `3^{-1/2}`),
where `c_rad = (π² / 30) g_*` is a relativistic energy-density coefficient (`ρ_rad = c_rad T_rh⁴`,
so pure `AdS₅`–Schwarzschild black-brane dominance gives `c_rad = 3 * cBB` in Module 56's
free-energy coefficient convention `F_BB = -cBB T⁴`, `ρ_BB = 3 cBB T⁴`). Valid in the slow-decay
regime `Γ_φ ≤ H_end = √(V_end / (3 M_Pl²))`, omitting the instantaneous-reheating energy cap
`T_rh ≤ (V_end / c_rad)^(1/4)`. -/
def inflatonReheatTemp (c_rad M_Pl Γ_φ : ℝ) : ℝ :=
  (3 * M_Pl ^ 2 * Γ_φ ^ 2 / c_rad) ^ ((1 : ℝ) / 4)

lemma scalarAmplitudeAs_closed_form_and_entropy_law
    {α V_0 M_Pl x : ℝ} (hα : 0 < α) (hV : 0 < V_0) (hM : 0 < M_Pl) (hx : 0 < x) :
    scalarAmplitudeAs α V_0 M_Pl x =
      α * V_0 * (Real.exp x - 1) ^ 4 / (32 * Real.pi ^ 2 * M_Pl ^ 4 * Real.exp (2 * x)) ∧
    0 < scalarAmplitudeAs α V_0 M_Pl x ∧
    deSitterEntropy M_Pl (starobinskyPot V_0 x) * scalarAmplitudeAs α V_0 M_Pl x *
      tensorToScalarR α x = 16 := by
  have hexp_pos : 0 < Real.exp x := Real.exp_pos x
  have hexp_gt1 : 1 < Real.exp x := Real.one_lt_exp_iff.mpr hx
  have hsub_pos : 0 < Real.exp x - 1 := sub_pos.mpr hexp_gt1
  have hneg_exp : Real.exp (-x) = (Real.exp x)⁻¹ := Real.exp_neg x
  have hexp2 : Real.exp (2 * x) = Real.exp x ^ 2 := by
    rw [two_mul, Real.exp_add, pow_two]
  have hpot_pos : 0 < starobinskyPot V_0 x := by
    unfold starobinskyPot
    have h1sub : 0 < 1 - Real.exp (-x) := by
      rw [hneg_exp]
      have hinv_lt1 : (Real.exp x)⁻¹ < 1 := inv_lt_one_of_one_lt₀ hexp_gt1
      linarith
    positivity
  have heps_pos : 0 < slowRollEps α x := (slowRoll_monotone_concavity_and_end hα).1 x hx
  have hclosed : scalarAmplitudeAs α V_0 M_Pl x =
      α * V_0 * (Real.exp x - 1) ^ 4 / (32 * Real.pi ^ 2 * M_Pl ^ 4 * Real.exp (2 * x)) := by
    unfold scalarAmplitudeAs starobinskyPot slowRollEps
    rw [hneg_exp, hexp2]
    have hpi_ne : Real.pi ≠ 0 := Real.pi_ne_zero
    field_simp [hα.ne', hM.ne', hpi_ne, hexp_pos.ne', hsub_pos.ne']
    ring
  have hAs_pos : 0 < scalarAmplitudeAs α V_0 M_Pl x := by
    rw [hclosed]
    have h2x_pos : 0 < Real.exp (2 * x) := Real.exp_pos (2 * x)
    positivity
  have hlaw : deSitterEntropy M_Pl (starobinskyPot V_0 x) * scalarAmplitudeAs α V_0 M_Pl x *
      tensorToScalarR α x = 16 := by
    unfold deSitterEntropy scalarAmplitudeAs tensorToScalarR
    have hpi_ne : Real.pi ≠ 0 := Real.pi_ne_zero
    field_simp [hpot_pos.ne', hM.ne', hpi_ne, heps_pos.ne']
  exact ⟨hclosed, hAs_pos, hlaw⟩

lemma reheating_entry_biconditional
    {c_rad M_Pl Γ_φ cBB κ ε χ_star : ℝ}
    (hcr : 0 < c_rad) (hM : 0 < M_Pl) (hΓ : 0 < Γ_φ)
    (hcBB : 0 < cBB) (hκ : 0 < κ) (hε : 0 < ε) (hχ : 0 < χ_star) :
    (critTemp cBB κ ε χ_star < inflatonReheatTemp c_rad M_Pl Γ_φ ↔
      (c_rad / cBB) * vacDepth κ ε χ_star < 3 * M_Pl ^ 2 * Γ_φ ^ 2) ∧
    ((c_rad / cBB) * vacDepth κ ε χ_star < 3 * M_Pl ^ 2 * Γ_φ ^ 2 →
      freeEnergyBB cBB (inflatonReheatTemp c_rad M_Pl Γ_φ) < -(vacDepth κ ε χ_star)) := by
  have hvac_pos : 0 < vacDepth κ ε χ_star := by
    unfold vacDepth
    have : 0 < 4 + ε := by linarith
    positivity
  have hA_pos : 0 < vacDepth κ ε χ_star / cBB := div_pos hvac_pos hcBB
  have hB_pos : 0 < 3 * M_Pl ^ 2 * Γ_φ ^ 2 / c_rad := by positivity
  have hTc_pos : 0 < critTemp cBB κ ε χ_star := Real.rpow_pos_of_pos hA_pos _
  have hTrh_pos : 0 < inflatonReheatTemp c_rad M_Pl Γ_φ := Real.rpow_pos_of_pos hB_pos _
  have hTc4 : (critTemp cBB κ ε χ_star) ^ 4 = vacDepth κ ε χ_star / cBB := by
    unfold critTemp
    rw [← Real.rpow_natCast, ← Real.rpow_mul hA_pos.le]
    norm_num
  have hTrh4 : (inflatonReheatTemp c_rad M_Pl Γ_φ) ^ 4 = 3 * M_Pl ^ 2 * Γ_φ ^ 2 / c_rad := by
    unfold inflatonReheatTemp
    rw [← Real.rpow_natCast, ← Real.rpow_mul hB_pos.le]
    norm_num
  have hiff : critTemp cBB κ ε χ_star < inflatonReheatTemp c_rad M_Pl Γ_φ ↔
      (c_rad / cBB) * vacDepth κ ε χ_star < 3 * M_Pl ^ 2 * Γ_φ ^ 2 := by
    constructor
    · intro hlt
      have hpow : (critTemp cBB κ ε χ_star) ^ 4 < (inflatonReheatTemp c_rad M_Pl Γ_φ) ^ 4 :=
        pow_lt_pow_left₀ hlt hTc_pos.le (by norm_num)
      rw [hTc4, hTrh4, div_lt_div_iff₀ hcBB hcr] at hpow
      have hmul : c_rad * vacDepth κ ε χ_star / cBB < 3 * M_Pl ^ 2 * Γ_φ ^ 2 := by
        rw [div_lt_iff₀ hcBB]
        linarith
      calc (c_rad / cBB) * vacDepth κ ε χ_star
          = c_rad * vacDepth κ ε χ_star / cBB := by ring
        _ < 3 * M_Pl ^ 2 * Γ_φ ^ 2 := hmul
    · intro hlt
      have hdiv : vacDepth κ ε χ_star / cBB < 3 * M_Pl ^ 2 * Γ_φ ^ 2 / c_rad := by
        rw [div_lt_div_iff₀ hcBB hcr]
        have hstep := (div_lt_iff₀ hcBB).mp
          (by simpa [div_mul_eq_mul_div] using hlt :
            c_rad * vacDepth κ ε χ_star / cBB < 3 * M_Pl ^ 2 * Γ_φ ^ 2)
        linarith
      unfold critTemp inflatonReheatTemp
      exact Real.rpow_lt_rpow hA_pos.le hdiv (by norm_num)
  refine ⟨hiff, ?_⟩
  intro hcond
  have hlt : critTemp cBB κ ε χ_star < inflatonReheatTemp c_rad M_Pl Γ_φ := hiff.mpr hcond
  have hpow : (critTemp cBB κ ε χ_star) ^ 4 < (inflatonReheatTemp c_rad M_Pl Γ_φ) ^ 4 :=
    pow_lt_pow_left₀ hlt hTc_pos.le (by norm_num)
  have hvac_eq : cBB * (critTemp cBB κ ε χ_star) ^ 4 = vacDepth κ ε χ_star := by
    rw [hTc4]
    field_simp [hcBB.ne']
  have hmul : cBB * (critTemp cBB κ ε χ_star) ^ 4 <
      cBB * (inflatonReheatTemp c_rad M_Pl Γ_φ) ^ 4 :=
    mul_lt_mul_of_pos_left hpow hcBB
  unfold freeEnergyBB
  linarith

lemma witnessB_gravitational_reheating_certificate {cBB Γ_φ : ℝ}
    (hcBB : 0 < cBB) (hΓ30 : 30 ≤ Γ_φ) :
    critTemp cBB 1 (1 / 16) 22270 < inflatonReheatTemp (3 * cBB) (2435 * 10 ^ 15) Γ_φ ∧
    (10 : ℝ) ^ 6 * critTemp cBB 1 (1 / 16) 22270 <
      inflatonReheatTemp (3 * cBB) (2435 * 10 ^ 15) Γ_φ ∧
    freeEnergyBB cBB (inflatonReheatTemp (3 * cBB) (2435 * 10 ^ 15) Γ_φ) <
      -(vacDepth 1 (1 / 16) 22270) := by
  have hcr : 0 < 3 * cBB := by positivity
  have hM : (0 : ℝ) < 2435 * 10 ^ 15 := by positivity
  have hΓ : (0 : ℝ) < Γ_φ := by linarith
  have hκ : (0 : ℝ) < 1 := by norm_num
  have hε : (0 : ℝ) < 1 / 16 := by norm_num
  have hχ : (0 : ℝ) < 22270 := by norm_num
  have hΓ_sq : (30 : ℝ) ^ 2 ≤ Γ_φ ^ 2 := by nlinarith
  have hratio : (3 * cBB) / cBB = 3 := by field_simp [hcBB.ne']
  have hcond : ((3 * cBB) / cBB) * vacDepth 1 (1 / 16) 22270 <
      3 * (2435 * 10 ^ 15) ^ 2 * Γ_φ ^ 2 := by
    rw [hratio]
    have hbase : 3 * vacDepth 1 (1 / 16) 22270 < 3 * (2435 * 10 ^ 15 : ℝ) ^ 2 * 30 ^ 2 := by
      unfold vacDepth
      norm_num
    have hmono : 3 * (2435 * 10 ^ 15 : ℝ) ^ 2 * 30 ^ 2 ≤ 3 * (2435 * 10 ^ 15 : ℝ) ^ 2 * Γ_φ ^ 2 :=
      mul_le_mul_of_nonneg_left hΓ_sq (by positivity)
    linarith
  have hbic := reheating_entry_biconditional hcr hM hΓ hcBB hκ hε hχ
  have hlt1 : critTemp cBB 1 (1 / 16) 22270 <
      inflatonReheatTemp (3 * cBB) (2435 * 10 ^ 15) Γ_φ := hbic.1.mpr hcond
  have hfree : freeEnergyBB cBB (inflatonReheatTemp (3 * cBB) (2435 * 10 ^ 15) Γ_φ) <
      -(vacDepth 1 (1 / 16) 22270) := hbic.2 hcond
  have hlt106 : (10 : ℝ) ^ 6 * critTemp cBB 1 (1 / 16) 22270 <
      inflatonReheatTemp (3 * cBB) (2435 * 10 ^ 15) Γ_φ := by
    have hvac_pos : 0 < vacDepth 1 (1 / 16) 22270 := by
      unfold vacDepth
      norm_num
    have hA_pos : 0 < vacDepth 1 (1 / 16) 22270 / cBB := div_pos hvac_pos hcBB
    have hB_pos : 0 < 3 * (2435 * 10 ^ 15 : ℝ) ^ 2 * Γ_φ ^ 2 / (3 * cBB) := by positivity
    have hTrh_pos : 0 < inflatonReheatTemp (3 * cBB) (2435 * 10 ^ 15) Γ_φ :=
      Real.rpow_pos_of_pos hB_pos _
    have hTc4 : (critTemp cBB 1 (1 / 16) 22270) ^ 4 = vacDepth 1 (1 / 16) 22270 / cBB := by
      unfold critTemp
      rw [← Real.rpow_natCast, ← Real.rpow_mul hA_pos.le]
      norm_num
    have hTrh4 : (inflatonReheatTemp (3 * cBB) (2435 * 10 ^ 15) Γ_φ) ^ 4 =
        3 * (2435 * 10 ^ 15 : ℝ) ^ 2 * Γ_φ ^ 2 / (3 * cBB) := by
      unfold inflatonReheatTemp
      rw [← Real.rpow_natCast, ← Real.rpow_mul hB_pos.le]
      norm_num
    have hpow_lt : ((10 : ℝ) ^ 6 * critTemp cBB 1 (1 / 16) 22270) ^ 4 <
        (inflatonReheatTemp (3 * cBB) (2435 * 10 ^ 15) Γ_φ) ^ 4 := by
      rw [mul_pow, hTc4, hTrh4]
      have hnum0 : ((10 : ℝ) ^ 6) ^ 4 * (vacDepth 1 (1 / 16) 22270) <
          (2435 * 10 ^ 15 : ℝ) ^ 2 * 30 ^ 2 := by
        unfold vacDepth
        norm_num
      have hnum_mono : (2435 * 10 ^ 15 : ℝ) ^ 2 * 30 ^ 2 ≤ (2435 * 10 ^ 15 : ℝ) ^ 2 * Γ_φ ^ 2 :=
        mul_le_mul_of_nonneg_left hΓ_sq (by positivity)
      have hnum : ((10 : ℝ) ^ 6) ^ 4 * (vacDepth 1 (1 / 16) 22270) <
          (2435 * 10 ^ 15 : ℝ) ^ 2 * Γ_φ ^ 2 := lt_of_lt_of_le hnum0 hnum_mono
      have hsimp : 3 * (2435 * 10 ^ 15 : ℝ) ^ 2 * Γ_φ ^ 2 / (3 * cBB) =
          (2435 * 10 ^ 15 : ℝ) ^ 2 * Γ_φ ^ 2 / cBB := by
        field_simp [hcBB.ne']
      rw [hsimp, ← mul_div_assoc]
      exact div_lt_div_of_pos_right hnum hcBB
    by_contra hge
    push Not at hge
    have hpow_ge : (inflatonReheatTemp (3 * cBB) (2435 * 10 ^ 15) Γ_φ) ^ 4 ≤
        ((10 : ℝ) ^ 6 * critTemp cBB 1 (1 / 16) 22270) ^ 4 :=
      pow_le_pow_left₀ hTrh_pos.le hge 4
    linarith
  exact ⟨hlt1, hlt106, hfree⟩

/-- **Part 3 Headline Theorem (Module 57, `.mathematics`, chaining Mod 56 `vacDepth`, `critTemp`,
`freeEnergyBB`):**
Exact closed-form primordial scalar amplitude `A_s`, the universal local-`V(x)` quasi-de Sitter
Hubble-horizon entropy–CMB identity
`deSitterEntropy M_Pl (starobinskyPot V_0 x) * scalarAmplitudeAs α V_0 M_Pl x * tensorToScalarR α x = 16`,
exact melted-black-brane reheating entry biconditional chaining Module 56's `critTemp`, `vacDepth`,
and `freeEnergyBB`, and the concrete SM gravitational-decay Witness-B certificate (in GeV units:
`M_Pl = 2.435 × 10¹⁸ GeV`, `χ_star = 22.27 TeV = 22270 GeV`, `c_rad = 3 * cBB`, `κ = 1`,
`ε = 1 / 16`, `Γ_φ ≥ 30 GeV` matching `Γ_grav = N_s (1 - 6 ξ_h)² M³ / (192 π M_Pl²) ≈ 30 GeV`
for SM `N_s = 4, ξ_h = 0, M ≈ 3 × 10¹³ GeV`) proving `T_rh / T_c > 10^6` and
`freeEnergyBB cBB T_rh < -vacDepth`. -/
theorem primordial_amplitude_ds_entropy_law_and_reheating_bridge :
    (∀ α V_0 M_Pl x : ℝ, 0 < α → 0 < V_0 → 0 < M_Pl → 0 < x →
      scalarAmplitudeAs α V_0 M_Pl x =
        α * V_0 * (Real.exp x - 1) ^ 4 / (32 * Real.pi ^ 2 * M_Pl ^ 4 * Real.exp (2 * x)) ∧
      0 < scalarAmplitudeAs α V_0 M_Pl x ∧
      deSitterEntropy M_Pl (starobinskyPot V_0 x) * scalarAmplitudeAs α V_0 M_Pl x *
        tensorToScalarR α x = 16) ∧
    (∀ c_rad M_Pl Γ_φ cBB κ ε χ_star : ℝ,
      0 < c_rad → 0 < M_Pl → 0 < Γ_φ → 0 < cBB → 0 < κ → 0 < ε → 0 < χ_star →
      (critTemp cBB κ ε χ_star < inflatonReheatTemp c_rad M_Pl Γ_φ ↔
        (c_rad / cBB) * vacDepth κ ε χ_star < 3 * M_Pl ^ 2 * Γ_φ ^ 2) ∧
      ((c_rad / cBB) * vacDepth κ ε χ_star < 3 * M_Pl ^ 2 * Γ_φ ^ 2 →
        freeEnergyBB cBB (inflatonReheatTemp c_rad M_Pl Γ_φ) < -(vacDepth κ ε χ_star))) ∧
    (∀ cBB Γ_φ : ℝ, 0 < cBB → 30 ≤ Γ_φ →
      critTemp cBB 1 (1 / 16) 22270 < inflatonReheatTemp (3 * cBB) (2435 * 10 ^ 15) Γ_φ ∧
      (10 : ℝ) ^ 6 * critTemp cBB 1 (1 / 16) 22270 <
        inflatonReheatTemp (3 * cBB) (2435 * 10 ^ 15) Γ_φ ∧
      freeEnergyBB cBB (inflatonReheatTemp (3 * cBB) (2435 * 10 ^ 15) Γ_φ) <
        -(vacDepth 1 (1 / 16) 22270)) :=
  ⟨fun _ _ _ _ hα hV hM hx => scalarAmplitudeAs_closed_form_and_entropy_law hα hV hM hx,
   fun _ _ _ _ _ _ _ hcr hM hΓ hcBB hκ hε hχ =>
     reheating_entry_biconditional hcr hM hΓ hcBB hκ hε hχ,
   fun _ _ hcBB hΓ30 => witnessB_gravitational_reheating_certificate hcBB hΓ30⟩

end PrimordialAmplitudeEntropyLawAndReheating

/-! ## Part 4 — Rooted `Spine.clr` & `Coherence Capital` Non-Minimal Inflationary Plateau & Complete `t = 0 → Crystallization` Unification Bridge -/

section ClrCoherenceCapitalPlateauAndGenesisBridge

/-- Exact Coherence-Ascent Einstein-frame non-minimal inflationary potential built directly from
Rung-0 `Coherence Capital` `C(K) = capital (R0 K) K` (`= F_Bessel K`):
`V_E(ξ, λ_K, K) = λ_K C(K)² / (1 + ξ C(K))²`. -/
def coherenceEinsteinPot (ξ lamK K : ℝ) : ℝ :=
  lamK * (capital (Foundation.Bessel.R0 K) K) ^ 2 /
    (1 + ξ * capital (Foundation.Bessel.R0 K) K) ^ 2

lemma capital_R0_pos_mono_and_tendsto :
    (∀ K : ℝ, 0 < K → 0 < capital (Foundation.Bessel.R0 K) K) ∧
    StrictMonoOn (fun K : ℝ => capital (Foundation.Bessel.R0 K) K) (Set.Ioi 0) ∧
    Filter.Tendsto (fun K : ℝ => capital (Foundation.Bessel.R0 K) K) Filter.atTop Filter.atTop := by
  have hR0_pos : ∀ K : ℝ, 0 < K → 0 < Foundation.Bessel.R0 K := fun K hK =>
    div_pos (Foundation.Bessel.I1_pos K hK) (Foundation.Bessel.I0_pos K)
  have hcap_pos : ∀ K : ℝ, 0 < K → 0 < capital (Foundation.Bessel.R0 K) K := fun K hK =>
    mul_pos (hR0_pos K hK) hK
  have hmono : StrictMonoOn (fun K : ℝ => capital (Foundation.Bessel.R0 K) K) (Set.Ioi 0) := by
    intro K₁ hK₁ K₂ hK₂ hlt
    rw [Set.mem_Ioi] at hK₁ hK₂
    unfold capital
    have hR0_lt : Foundation.Bessel.R0 K₁ < Foundation.Bessel.R0 K₂ :=
      Foundation.Bessel.R0_strictMonoOn (Set.mem_Ici.mpr hK₁.le) (Set.mem_Ici.mpr hK₂.le) hlt
    exact mul_lt_mul'' hR0_lt hlt (hR0_pos K₁ hK₁).le hK₁.le
  have htop : Filter.Tendsto (fun K : ℝ => capital (Foundation.Bessel.R0 K) K)
      Filter.atTop Filter.atTop := by
    have hR01_pos : 0 < Foundation.Bessel.R0 1 := hR0_pos 1 (by norm_num)
    have hlin : Filter.Tendsto (fun K : ℝ => Foundation.Bessel.R0 1 * K)
        Filter.atTop Filter.atTop :=
      Filter.Tendsto.const_mul_atTop hR01_pos Filter.tendsto_id
    refine Filter.tendsto_atTop_mono' Filter.atTop ?_ hlin
    filter_upwards [Filter.eventually_ge_atTop (1 : ℝ)] with K hK
    unfold capital
    have hR0_le : Foundation.Bessel.R0 1 ≤ Foundation.Bessel.R0 K :=
      Foundation.Bessel.R0_strictMonoOn.monotoneOn
        (Set.mem_Ici.mpr (by norm_num)) (Set.mem_Ici.mpr (by linarith)) hK
    exact mul_le_mul_of_nonneg_right hR0_le (by linarith)
  exact ⟨hcap_pos, hmono, htop⟩

lemma coherenceEinsteinPot_plateau_properties {ξ lamK : ℝ} (hξ : 0 < ξ) (hlam : 0 < lamK) :
    coherenceEinsteinPot ξ lamK 0 = 0 ∧
    (∀ K : ℝ, 0 < K →
      0 < coherenceEinsteinPot ξ lamK K ∧ coherenceEinsteinPot ξ lamK K < lamK / ξ ^ 2) ∧
    StrictMonoOn (coherenceEinsteinPot ξ lamK) (Set.Ioi 0) ∧
    Filter.Tendsto (coherenceEinsteinPot ξ lamK) Filter.atTop (nhds (lamK / ξ ^ 2)) := by
  obtain ⟨hcap_pos, hcap_mono, hcap_top⟩ := capital_R0_pos_mono_and_tendsto
  refine ⟨?_, ?_, ?_, ?_⟩
  · unfold coherenceEinsteinPot capital
    ring
  · intro K hK
    have hC_pos : 0 < capital (Foundation.Bessel.R0 K) K := hcap_pos K hK
    have hden_pos : 0 < 1 + ξ * capital (Foundation.Bessel.R0 K) K := by positivity
    unfold coherenceEinsteinPot
    constructor
    · positivity
    · have hlt_den : ξ * capital (Foundation.Bessel.R0 K) K <
          1 + ξ * capital (Foundation.Bessel.R0 K) K := by linarith
      have hsq_lt : (ξ * capital (Foundation.Bessel.R0 K) K) ^ 2 <
          (1 + ξ * capital (Foundation.Bessel.R0 K) K) ^ 2 := by nlinarith
      have hxiC_sq : 0 < (ξ * capital (Foundation.Bessel.R0 K) K) ^ 2 := by positivity
      have hstep : lamK * (capital (Foundation.Bessel.R0 K) K) ^ 2 /
          (1 + ξ * capital (Foundation.Bessel.R0 K) K) ^ 2 <
          lamK * (capital (Foundation.Bessel.R0 K) K) ^ 2 /
          (ξ * capital (Foundation.Bessel.R0 K) K) ^ 2 :=
        div_lt_div_of_pos_left (by positivity) hxiC_sq hsq_lt
      have heq : lamK * (capital (Foundation.Bessel.R0 K) K) ^ 2 /
          (ξ * capital (Foundation.Bessel.R0 K) K) ^ 2 = lamK / ξ ^ 2 := by
        field_simp [hξ.ne', hC_pos.ne']
      linarith
  · intro K₁ hK₁ K₂ hK₂ hlt
    rw [Set.mem_Ioi] at hK₁ hK₂
    have hC1 : 0 < capital (Foundation.Bessel.R0 K₁) K₁ := hcap_pos K₁ hK₁
    have hC2 : 0 < capital (Foundation.Bessel.R0 K₂) K₂ := hcap_pos K₂ hK₂
    have hC_lt : capital (Foundation.Bessel.R0 K₁) K₁ < capital (Foundation.Bessel.R0 K₂) K₂ :=
      hcap_mono hK₁ hK₂ hlt
    have hD1 : 0 < 1 + ξ * capital (Foundation.Bessel.R0 K₁) K₁ := by positivity
    have hD2 : 0 < 1 + ξ * capital (Foundation.Bessel.R0 K₂) K₂ := by positivity
    have hrat_lt : capital (Foundation.Bessel.R0 K₁) K₁ /
        (1 + ξ * capital (Foundation.Bessel.R0 K₁) K₁) <
        capital (Foundation.Bessel.R0 K₂) K₂ /
        (1 + ξ * capital (Foundation.Bessel.R0 K₂) K₂) := by
      rw [div_lt_div_iff₀ hD1 hD2]
      nlinarith
    have hrat1_pos : 0 < capital (Foundation.Bessel.R0 K₁) K₁ /
        (1 + ξ * capital (Foundation.Bessel.R0 K₁) K₁) := div_pos hC1 hD1
    have hsq_lt : (capital (Foundation.Bessel.R0 K₁) K₁ /
        (1 + ξ * capital (Foundation.Bessel.R0 K₁) K₁)) ^ 2 <
        (capital (Foundation.Bessel.R0 K₂) K₂ /
        (1 + ξ * capital (Foundation.Bessel.R0 K₂) K₂)) ^ 2 := by nlinarith
    unfold coherenceEinsteinPot
    have h1 : lamK * (capital (Foundation.Bessel.R0 K₁) K₁) ^ 2 /
        (1 + ξ * capital (Foundation.Bessel.R0 K₁) K₁) ^ 2 =
        lamK * (capital (Foundation.Bessel.R0 K₁) K₁ /
          (1 + ξ * capital (Foundation.Bessel.R0 K₁) K₁)) ^ 2 := by
      rw [div_pow, mul_div_assoc]
    have h2 : lamK * (capital (Foundation.Bessel.R0 K₂) K₂) ^ 2 /
        (1 + ξ * capital (Foundation.Bessel.R0 K₂) K₂) ^ 2 =
        lamK * (capital (Foundation.Bessel.R0 K₂) K₂ /
          (1 + ξ * capital (Foundation.Bessel.R0 K₂) K₂)) ^ 2 := by
      rw [div_pow, mul_div_assoc]
    rw [h1, h2]
    exact mul_lt_mul_of_pos_left hsq_lt hlam
  · have hinv : Filter.Tendsto (fun K : ℝ => (1 : ℝ) / capital (Foundation.Bessel.R0 K) K)
        Filter.atTop (nhds 0) :=
      tendsto_const_nhds.div_atTop hcap_top
    have hadd : Filter.Tendsto (fun K : ℝ => 1 / capital (Foundation.Bessel.R0 K) K + ξ)
        Filter.atTop (nhds (0 + ξ)) :=
      hinv.add tendsto_const_nhds
    rw [zero_add] at hadd
    have hsq : Filter.Tendsto (fun K : ℝ => (1 / capital (Foundation.Bessel.R0 K) K + ξ) ^ 2)
        Filter.atTop (nhds (ξ ^ 2)) :=
      hadd.pow 2
    have hdiv : Filter.Tendsto
        (fun K : ℝ => lamK / (1 / capital (Foundation.Bessel.R0 K) K + ξ) ^ 2)
        Filter.atTop (nhds (lamK / ξ ^ 2)) :=
      tendsto_const_nhds.div hsq (pow_ne_zero 2 hξ.ne')
    refine Filter.Tendsto.congr' ?_ hdiv
    filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with K hK
    have hC_ne : capital (Foundation.Bessel.R0 K) K ≠ 0 := (hcap_pos K hK).ne'
    have hD_ne : 1 + ξ * capital (Foundation.Bessel.R0 K) K ≠ 0 := by
      have := hcap_pos K hK
      positivity
    unfold coherenceEinsteinPot
    field_simp [hC_ne, hD_ne]

/-- **Part 4 Headline Theorem (Module 57, `.rooted` via `Foundation.Rung0.{capital, Spine.clr}`,
`Foundation.Bessel.{R0, I0_pos, I1_pos, R0_strictMonoOn}`, Mod 47, Mod 50, Mod 53 & Mod 56):**
1. **Exact Non-Minimal `Coherence Capital` Inflationary Plateau (for ALL `ξ > 0, lamK > 0`):**
   `coherenceEinsteinPot ξ lamK 0 = 0`, strict positivity & ceiling
   `0 < coherenceEinsteinPot ξ lamK K < lamK / ξ²` on `(0, ∞)`, `StrictMonoOn` on `(0, ∞)`,
   `Tendsto (fun K => capital (R0 K) K) atTop atTop`, and exact asymptotic conformal / non-minimal
   plateau limit `Tendsto (coherenceEinsteinPot ξ lamK) atTop (nhds (lamK / ξ²))`;
2. **Complete Unbroken `t = 0 → Inflation → Melted Black Brane → Witness-B Crystallization`
   Unification Bridge:**
   - smooth `S⁴` hemisphere South Pole (`a_E(-π R / 2) = 0, a_E'(-π R / 2) = 1`), `C¹` equatorial
     gluing (`a_E(0) = a_L(0) = R`, `a_E'(0) = a_L'(0) = 0`), and FTC hemisphere 4-volume
     `∫_{-πR/2}^0 deSitterV3 R τ dτ = (4 / 3) π² R⁴`,
   - non-empty Starobinsky `α = 1` slow-roll window (`∃ x > 0, 75 ≤ e^x ≤ 85`, and for EVERY such
     `x`, `96 / 100 < n_s < 97 / 100`, `3 / 1000 < r < 4 / 1000`,
     `51 < efoldIntegral 1 (Real.log (1 + 2 / Real.sqrt 3)) x < 60`, and the local-`V(x)`
     quasi-de Sitter Hubble-horizon entropy–CMB identity
     `deSitterEntropy M_Pl (starobinskyPot V_0 x) * scalarAmplitudeAs 1 V_0 M_Pl x * tensorToScalarR 1 x = 16`),
   - subcritical melted black-brane collapse (`0 < r_sub ≤ 4` ⇒ `clr < 0` on `K > 0`, unique
     `K = 0`, `capital = 0`, `coherenceEinsteinPot = 0`, `vacDepth = 0`, `critTemp = 0`), AND
   - supercritical `Spine.clr` Witness-B crystallization (`K_UV = 10 * K_IR`, `ε = ε_half`,
     `4 < r_IR < r_UV`, `clr = 0`, `F_Bessel = capital > 0`,
     `coherenceEinsteinPot ξ lamK K_IR < coherenceEinsteinPot ξ lamK K_UV`,
     `35 < kL_GW < 38`, `140 < 4 * kL_GW < 152`, and post-inflationary reheating strictly above
     Module 56's `critTemp` into the melted black-brane phase `freeEnergyBB < -vacDepth` for all
     SM gravitational decay widths `Γ_φ ≥ 30` GeV at `M_Pl = 2.435 × 10¹⁸ GeV`,
     `χ_star = 22.27 TeV`). -/
theorem clr_coherence_capital_plateau_inflation_and_genesis_bridge :
    Filter.Tendsto (fun K : ℝ => capital (Foundation.Bessel.R0 K) K) Filter.atTop Filter.atTop ∧
    (∀ ξ lamK : ℝ, 0 < ξ → 0 < lamK →
      coherenceEinsteinPot ξ lamK 0 = 0 ∧
      (∀ K : ℝ, 0 < K →
        0 < coherenceEinsteinPot ξ lamK K ∧ coherenceEinsteinPot ξ lamK K < lamK / ξ ^ 2) ∧
      StrictMonoOn (coherenceEinsteinPot ξ lamK) (Set.Ioi 0) ∧
      Filter.Tendsto (coherenceEinsteinPot ξ lamK) Filter.atTop (nhds (lamK / ξ ^ 2))) ∧
    (∀ R : ℝ, 0 < R →
      scaleEuclidS4 R (-(Real.pi * R / 2)) = 0 ∧
      deriv (scaleEuclidS4 R) (-(Real.pi * R / 2)) = 1 ∧
      scaleEuclidS4 R 0 = R ∧ scaleLorentzDS R 0 = R ∧
      deriv (scaleEuclidS4 R) 0 = 0 ∧ deriv (scaleLorentzDS R) 0 = 0 ∧
      ∫ τ in (-(Real.pi * R / 2))..(0 : ℝ), deSitterV3 R τ = (4 / 3) * Real.pi ^ 2 * R ^ 4) ∧
    ((∃ x : ℝ, 0 < x ∧ 75 ≤ Real.exp x ∧ Real.exp x ≤ 85) ∧
      ∀ V_0 M_Pl x : ℝ, 0 < V_0 → 0 < M_Pl → 0 < x → 75 ≤ Real.exp x → Real.exp x ≤ 85 →
        (96 / 100 : ℝ) < spectralTiltNs 1 x ∧ spectralTiltNs 1 x < 97 / 100 ∧
        (3 / 1000 : ℝ) < tensorToScalarR 1 x ∧ tensorToScalarR 1 x < 4 / 1000 ∧
        (51 : ℝ) < efoldIntegral 1 (Real.log (1 + 2 / Real.sqrt 3)) x ∧
        efoldIntegral 1 (Real.log (1 + 2 / Real.sqrt 3)) x < 60 ∧
        deSitterEntropy M_Pl (starobinskyPot V_0 x) * scalarAmplitudeAs 1 V_0 M_Pl x *
          tensorToScalarR 1 x = 16) ∧
    (∀ η r_sub ξ lamK κ ε cBB : ℝ,
      0 < η → 0 < r_sub → r_sub ≤ 4 → 0 < ξ → 0 < lamK → 0 < κ → 0 < ε → 0 < cBB →
      (∀ K : ℝ, 0 < K → clr η (1 / r_sub) 0 K < 0) ∧
      (∀ K : ℝ, 0 ≤ K → (clr η (1 / r_sub) 0 K = 0 ↔ K = 0)) ∧
      capital (Foundation.Bessel.R0 0) 0 = 0 ∧
      coherenceEinsteinPot ξ lamK 0 = 0 ∧
      vacDepth κ ε 0 = 0 ∧
      critTemp cBB κ ε 0 = 0) ∧
    (∀ K_IR η cBB ξ lamK Γ_φ : ℝ,
      0 < K_IR → 0 < η → 0 < cBB → 0 < ξ → 0 < lamK → 30 ≤ Γ_φ →
      let K_UV : ℝ := 10 * K_IR
      let r_IR : ℝ := 2 * K_IR / Foundation.Bessel.R0 K_IR
      let r_UV : ℝ := 2 * K_UV / Foundation.Bessel.R0 K_UV
      4 < r_IR ∧ r_IR < r_UV ∧
      clr η (1 / r_IR) 0 K_IR = 0 ∧ clr η (1 / r_UV) 0 K_UV = 0 ∧
      F_Bessel K_IR = capital (Foundation.Bessel.R0 K_IR) K_IR ∧
      F_Bessel K_UV = capital (Foundation.Bessel.R0 K_UV) K_UV ∧
      0 < capital (Foundation.Bessel.R0 K_IR) K_IR ∧
      0 < capital (Foundation.Bessel.R0 K_UV) K_UV ∧
      coherenceEinsteinPot ξ lamK K_IR < coherenceEinsteinPot ξ lamK K_UV ∧
      (35 : ℝ) < kL_GW ε_half K_UV K_IR ∧ kL_GW ε_half K_UV K_IR < 38 ∧
      (140 : ℝ) < 4 * kL_GW ε_half K_UV K_IR ∧ 4 * kL_GW ε_half K_UV K_IR < 152 ∧
      critTemp cBB 1 (1 / 16) 22270 < inflatonReheatTemp (3 * cBB) (2435 * 10 ^ 15) Γ_φ ∧
      freeEnergyBB cBB (inflatonReheatTemp (3 * cBB) (2435 * 10 ^ 15) Γ_φ) <
        -(vacDepth 1 (1 / 16) 22270)) := by
  refine ⟨capital_R0_pos_mono_and_tendsto.2.2,
    fun _ _ hξ hlam => coherenceEinsteinPot_plateau_properties hξ hlam, ?_, ?_, ?_, ?_⟩
  · intro R hR
    have hsp := scaleEuclidS4_south_pole hR
    have hgl := scaleLorentzDS_derivs_and_gluing hR
    have hvol := deSitter_hemisphere_4volume hR
    exact ⟨hsp.1, hsp.2, hgl.2.1, hgl.2.2.1, hgl.2.2.2.1, hgl.2.2.2.2.1, hvol⟩
  · constructor
    · refine ⟨Real.log 80, Real.log_pos (by norm_num), ?_, ?_⟩
      · rw [Real.exp_log (by norm_num)]; norm_num
      · rw [Real.exp_log (by norm_num)]; norm_num
    · intro V_0 M_Pl x hV hM hx hlo hhi
      have hpl := spectral_observables_and_planck_window.2 x hx hlo hhi
      have hlaw := (scalarAmplitudeAs_closed_form_and_entropy_law (by norm_num : (0 : ℝ) < 1)
        hV hM hx).2.2
      exact ⟨hpl.1, hpl.2.1, hpl.2.2.1, hpl.2.2.2.1, hpl.2.2.2.2.1, hpl.2.2.2.2.2, hlaw⟩
  · intro η r_sub ξ lamK κ ε cBB hη hr_pos hr_le hξ hlam _ _ _
    have h56 := clr_coherence_ascent_crystallization_and_cnr_window.1 η r_sub 1 ε 1 κ cBB
      hη hr_pos hr_le
    have hpot0 : coherenceEinsteinPot ξ lamK 0 = 0 :=
      (coherenceEinsteinPot_plateau_properties hξ hlam).1
    exact ⟨h56.1, h56.2.1, h56.2.2.1, hpot0, h56.2.2.2.2.1, h56.2.2.2.2.2⟩
  · intro K_IR η cBB ξ lamK Γ_φ hKIR hη hcBB hξ hlam hΓ30
    dsimp only
    set K_UV : ℝ := 10 * K_IR
    have h53 := clr_coherence_boundary_goldberger_wise_hierarchy.2.2 K_IR η 1
      hKIR hη (by norm_num : (0 : ℝ) < 1)
    dsimp only at h53
    have h56 := clr_coherence_ascent_crystallization_and_cnr_window.2.2 K_IR η 1 1
      hKIR hη (by norm_num : (0 : ℝ) < 1)
    dsimp only at h56
    have hreh := witnessB_gravitational_reheating_certificate hcBB hΓ30
    have hpot_lt : coherenceEinsteinPot ξ lamK K_IR < coherenceEinsteinPot ξ lamK K_UV :=
      (coherenceEinsteinPot_plateau_properties hξ hlam).2.2.1
        (Set.mem_Ioi.mpr hKIR) (Set.mem_Ioi.mpr (by linarith)) (by linarith)
    exact ⟨h56.1, h56.2.1, h56.2.2.1, h56.2.2.2.1,
      F_Bessel_eq_capital K_IR, F_Bessel_eq_capital K_UV,
      h56.2.2.2.2.1, h56.2.2.2.2.2.1, hpot_lt,
      h53.2.2.2.2.1, h53.2.2.2.2.2.1,
      h56.2.2.2.2.2.2.1, h56.2.2.2.2.2.2.2.1,
      hreh.1, hreh.2.2⟩

end ClrCoherenceCapitalPlateauAndGenesisBridge

/-! ## Registered Rung-2 `NodeMeta` Entries (4 Parts) -/

section RegisteredNodes

def node_hartle_hawking_s4_no_boundary_gluing_and_ds_action : NodeMeta :=
  { decl := ``hartle_hawking_s4_no_boundary_gluing_and_ds_action,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod50.deSitterV3",
      "MODEL: Euclidean round S⁴ scale factor scaleEuclidS4 R τ = R cos(τ/R), Lorentzian closed k = +1 de Sitter scale factor scaleLorentzDS R t = R cosh(t/R), singular radiation-dominated FRW scale factor scaleRadFRW c t = c √t, Gibbons–Hawking de Sitter entropy deSitterEntropy M_Pl V_0 = 24 π² M_Pl⁴ / V_0 (in reduced Planck convention 8 π G = 1 / M_Pl²), and Hartle–Hawking hemisphere Euclidean action hemiActionHH M_Pl V_0 = -(12 π² M_Pl⁴ / V_0)",
      "SCOPE: proves from first principles via HasDerivAt and FTC (intervalIntegral) for all R, M_Pl, V_0, c > 0: smooth South-Pole regularity scaleEuclidS4 R (-π R / 2) = 0 with exact unit slope deriv = 1 (zero conical defect), contrast with radiation-FRW Hubble-squared blowup (a'/a)² = 1/(4 t²) → +∞ as t → 0⁺, smooth C¹ equatorial gluing at τ = 0 ↔ t = 0 (a_E(0) = a_L(0) = R, a_E'(0) = a_L'(0) = 0) with acceleration sign flip -(1/R) < 0 vs +(1/R) > 0, exact Lorentzian and Euclidean closed k = +1 Friedmann equations, exact FTC hemisphere 4-volume ∫_{-πR/2}^0 deSitterV3 R τ dτ = (4/3) π² R⁴, Gibbons–Hawking area law S_dS = 8 π² M_Pl² R² and I_E = -V_0 Vol(S⁴_+) = -S_dS / 2 when R² = 3 M_Pl² / V_0, plus exact opposite monotonicity of Hartle–Hawking weight exp(-2 I_E) = exp(S_dS) (StrictAntiOn in V_0 > 0) vs Vilenkin tunneling weight exp(2 I_E) = exp(-S_dS) (StrictMonoOn in V_0 > 0). HARD BOUNDARY: analyzes classical homogeneous isotropic minisuperspace S⁴ / dS₄ and radiation-FRW scale factors plus on-shell hemisphere volume action in reduced Planck units 8 π G = 1 / M_Pl² only; does NOT evaluate the full gravitational path integral over inhomogeneous metrics, Picard–Lefschetz contours, or one-loop fluctuation determinants"
    ],
    title := "PART 1 (MOD 57) — EXACT HARTLE–HAWKING NO-BOUNDARY S⁴ HEMISPHERE GLUING, SINGULAR FRW CONTRAST & GIBBONS–HAWKING DE SITTER ACTION: proves South-Pole unit slope, FRW Hubble 1/(4 t²) → +∞ contrast, C¹ equatorial gluing & closed Friedmann equations, FTC hemisphere 4-volume (4/3) π² R⁴, Gibbons–Hawking area law S_dS = 8 π² M_Pl² R², and Hartle–Hawking vs Vilenkin monotonicity",
    paper := "Foundation/Rung2_Matter_3D/NoBoundaryGenesisStarobinskyInflationAndReheating.lean (Module 57, Part 1)" }

def node_starobinsky_plateau_slow_roll_efolds_and_planck_bounds : NodeMeta :=
  { decl := ``starobinsky_plateau_slow_roll_efolds_and_planck_bounds,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: Starobinsky R² / α-attractor Einstein-frame conformal plateau potential starobinskyPot V_0 x = V_0 (1 - e^{-x})² in dimensionless canonical coordinate x = √(2/(3 α)) φ / M_Pl (α = 1 is exact 1-loop Sakharov R² Starobinsky and universal large-ξ non-minimal plateau inflation), slow-roll parameters slowRollEps α x = 4/(3 α (e^x - 1)²) and slowRollEta α x = 4 (2 - e^x)/(3 α (e^x - 1)²), e-fold integral efoldIntegral α x_1 x_2 = (3 α / 4) ((e^{x_2} - e^{x_1}) - (x_2 - x_1)), scalar spectral tilt spectralTiltNs α x = 1 - 6 ε_V + 2 η_V, and tensor-to-scalar ratio tensorToScalarR α x = 16 ε_V",
      "SCOPE: proves from first principles via HasDerivAt and FTC (intervalIntegral) for all V_0, α > 0: exact 1st and 2nd derivatives of φ ↦ starobinskyPot V_0 (c φ) (c = √(2/(3 α)), in units M_Pl = 1) recovering slowRollEps and slowRollEta identically for φ > 0 and connecting the integrand (3 α / 4)(e^x - 1) literally to (1/c)(V(x/c)/V'_φ(x/c)), strict positivity and StrictAntiOn of slowRollEps on (0, ∞), concavity threshold slowRollEta < 0 ↔ 2 < e^x, exact end of slow-roll slowRollEps α (log(1 + 2/√(3 α))) = 1, exact FTC e-fold integral, closed-form (1 - n_s, r) and universal relation r = (8/(e^x + 1))(1 - n_s), plus kernel-certified Planck 2018 + BK18 + LiteBIRD window 96/100 < n_s < 97/100, 3/1000 < r < 4/1000, and 51 < efoldIntegral 1 (log(1 + 2/√3)) x < 60 (numerically N_* ≈ 51.97–59.38) for α = 1 and all x > 0 with 75 ≤ e^x ≤ 85. HARD BOUNDARY: certifies leading-order Einstein-frame potential slow-roll parameters (ε_V, η_V, N_e, n_s, r) of starobinskyPot only; does NOT solve the exact Mukhanov–Sasaki mode equations, compute next-to-leading-order slow-roll corrections, or derive the exact reheating e-fold count N_* from a reheating equation-of-state history"
    ],
    title := "PART 2 (MOD 57) — EXACT STAROBINSKY R² / α-ATTRACTOR CONFORMAL PLATEAU, FTC e-FOLD INTEGRAL & KERNEL-CERTIFIED PLANCK / BK18 / LITEBIRD (n_s, r, N_*) BOUNDS: proves exact HasDerivAt slow-roll parameters (M_Pl = 1), concavity e^x > 2, end of slow-roll, FTC e-fold integral, universal r = (8/(e^x+1))(1-n_s), and certified 0.96 < n_s < 0.97, 0.003 < r < 0.004, 51 < N_* < 60 window",
    paper := "Foundation/Rung2_Matter_3D/NoBoundaryGenesisStarobinskyInflationAndReheating.lean (Module 57, Part 2)" }

def node_primordial_amplitude_ds_entropy_law_and_reheating_bridge : NodeMeta :=
  { decl := ``primordial_amplitude_ds_entropy_law_and_reheating_bridge,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod56.{vacDepth, critTemp, freeEnergyBB}, Part 1 {deSitterEntropy}, and Part 2 {starobinskyPot, slowRollEps, tensorToScalarR, slowRoll_monotone_concavity_and_end}",
      "MODEL: leading-order slow-roll primordial scalar amplitude scalarAmplitudeAs α V_0 M_Pl x = starobinskyPot V_0 x / (24 π² M_Pl⁴ slowRollEps α x) and sudden-decay perturbative post-inflationary reheating temperature inflatonReheatTemp c_rad M_Pl Γ_φ = (3 M_Pl² Γ_φ² / c_rad)^(1/4) from H(T_rh) = Γ_φ (contrasted with 3 H = Γ_φ, which rescales T_rh by 3^{-1/2}), where c_rad = (π² / 30) g_* is a relativistic energy-density coefficient ρ_rad = c_rad T_rh⁴ (so pure AdS₅–Schwarzschild black-brane dominance gives c_rad = 3 cBB in Mod 56's free-energy coefficient convention F_BB = -cBB T⁴, ρ_BB = 3 cBB T⁴)",
      "SCOPE: proves for all α, V_0, M_Pl, x, c_rad, Γ_φ, cBB, κ, ε, χ_star > 0: exact closed-form positive scalarAmplitudeAs = α V_0 (e^x - 1)⁴ / (32 π² M_Pl⁴ e^{2 x}), the universal local-V(x) quasi-de Sitter Hubble-horizon entropy–CMB identity deSitterEntropy M_Pl (starobinskyPot V_0 x) * scalarAmplitudeAs α V_0 M_Pl x * tensorToScalarR α x = 16 (evaluated at the local slow-roll potential V(x) = starobinskyPot V_0 x, not the asymptotic plateau V_0), the exact melted-black-brane reheating entry biconditional critTemp < inflatonReheatTemp ↔ (c_rad / cBB) vacDepth < 3 M_Pl² Γ_φ² implying freeEnergyBB cBB T_rh < -vacDepth, and the concrete SM gravitational-decay Witness-B certificate in GeV units (M_Pl = 2.435×10¹⁸ GeV = 2435×10¹⁵, Witness B χ_star = 22.27 TeV = 22270 GeV, c_rad = 3 cBB, κ = 1, ε = 1/16, and all Γ_φ ≥ 30 GeV matching SM gravitational scalaron decay Γ_grav = N_s (1 - 6 ξ_h)² M³ / (192 π M_Pl²) ≈ 30 GeV for N_s = 4, ξ_h = 0, M ≈ 3×10¹³ GeV) proving T_rh > T_c, T_rh > 10⁶ T_c, and freeEnergyBB cBB T_rh < -vacDepth for all cBB > 0. HARD BOUNDARY: uses leading-order slow-roll amplitude A_s = V/(24 π² M_Pl⁴ ε) and sudden-decay perturbative reheating H(T_rh) = Γ_φ (c_rad T_rh⁴ = 3 M_Pl² Γ_φ², contrasted with 3 H = Γ_φ which rescales T_rh by 3^{-1/2}, with relativistic energy-density coefficient c_rad = (π² / 30) g_* and Mod 56's free-energy coefficient cBB), valid in the slow-decay regime Γ_φ ≤ H_end = √(V_end / (3 M_Pl²)) and omitting the instantaneous-reheating energy cap T_rh ≤ (V_end / c_rad)^(1/4); does NOT model non-perturbative preheating / parametric resonance, finite-time thermalization, or post-reheating entropy dilution"
    ],
    title := "PART 3 (MOD 57) — PRIMORDIAL SCALAR AMPLITUDE A_s, UNIVERSAL LOCAL-V(x) S_dS · A_s · r = 16 ENTROPY–CMB LAW & MELTED-BRANE REHEATING BRIDGE: proves exact closed-form A_s, S_dS(V(x)) · A_s · r = 16, Mod 56 critTemp < inflatonReheatTemp biconditional & melted freeEnergyBB entry, and Witness-B SM gravitational-decay certificate (Γ_φ ≥ 30 GeV) with T_rh / T_c > 10⁶",
    paper := "Foundation/Rung2_Matter_3D/NoBoundaryGenesisStarobinskyInflationAndReheating.lean (Module 57, Part 3)" }

def node_clr_coherence_capital_plateau_inflation_and_genesis_bridge : NodeMeta :=
  { decl := ``clr_coherence_capital_plateau_inflation_and_genesis_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.{capital, Spine.clr}, Foundation.Bessel.{R0, I0_pos, I1_pos, R0_strictMonoOn}, Mod47.{F_Bessel, F_Bessel_eq_capital}, Mod50.deSitterV3, Mod53.{kL_GW, ε_half, clr_coherence_boundary_goldberger_wise_hierarchy}, Mod56.{vacDepth, critTemp, freeEnergyBB, clr_coherence_ascent_crystallization_and_cnr_window}, Part 1 {scaleEuclidS4, scaleLorentzDS, deSitterEntropy, scaleEuclidS4_south_pole, scaleLorentzDS_derivs_and_gluing, deSitter_hemisphere_4volume}, Part 2 {starobinskyPot, efoldIntegral, spectralTiltNs, tensorToScalarR, spectral_observables_and_planck_window}, and Part 3 {scalarAmplitudeAs, inflatonReheatTemp, scalarAmplitudeAs_closed_form_and_entropy_law, witnessB_gravitational_reheating_certificate}",
      "MODEL: non-minimal Coherence-Ascent Einstein-frame potential coherenceEinsteinPot ξ lamK K = lamK (capital (R0 K) K)² / (1 + ξ capital (R0 K) K)² built directly from Rung-0 Coherence Capital C(K) = capital (R0 K) K = F_Bessel K, unified with Part 1 S⁴ hemisphere gluing, Part 2 Starobinsky plateau observables, Part 3 local-V(x) S_dS · A_s · r = 16 & reheating bridge, and Mod 53 / Mod 56 Spine.clr crystallization",
      "SCOPE: proves Tendsto (fun K => capital (R0 K) K) atTop atTop, melted origin vanishing coherenceEinsteinPot ξ lamK 0 = 0, strict positivity & ceiling 0 < coherenceEinsteinPot < lamK / ξ² and StrictMonoOn on (0, ∞), exact asymptotic conformal / non-minimal plateau limit Tendsto (coherenceEinsteinPot ξ lamK) atTop (nhds (lamK / ξ²)) for all ξ, lamK > 0, and a complete unbroken t = 0 → Inflation → Melted Black Brane → Witness-B Crystallization bridge combining smooth S⁴ hemisphere gluing and FTC volume (4/3) π² R⁴, non-empty α = 1 Planck/BK18/LiteBIRD window (0.96 < n_s < 0.97, 0.003 < r < 0.004, 51 < N_* < 60) with local-V(x) S_dS(V(x)) · A_s · r = 16, subcritical 0 < r_sub ≤ 4 melted collapse (K = 0, capital = 0, coherenceEinsteinPot = 0, vacDepth = 0, critTemp = 0), and supercritical Spine.clr Witness-B crystallization (K_UV = 10 K_IR, ε = ε_half, 4 < r_IR < r_UV, F_Bessel = capital > 0, coherenceEinsteinPot K_IR < coherenceEinsteinPot K_UV, 35 < kL_GW < 38, 140 < 4 kL_GW < 152, and reheating into the melted black-brane phase critTemp < inflatonReheatTemp, freeEnergyBB < -vacDepth for all SM gravitational decay widths Γ_φ ≥ 30 GeV at M_Pl = 2.435×10¹⁸ GeV, χ_star = 22.27 TeV). HARD BOUNDARY: proves exact Einstein-frame plateau flattening of coherenceEinsteinPot ξ lamK K (K → +∞ ↦ lamK / ξ²) and unifies Parts 1–3 with Mod 47, Mod 50, Mod 53, and Mod 56 only; does NOT canonically normalize the kinetic term of K into the exact starobinskyPot coordinate x or derive (ξ, lamK, M_Pl, Γ_φ, cBB, κ) dynamically from Rung-0 microscopic oscillator equations"
    ],
    title := "PART 4 (MOD 57) — ROOTED SPINE.CLR & COHERENCE CAPITAL NON-MINIMAL PLATEAU INFLATION & COMPLETE t = 0 → CRYSTALLIZATION UNIFICATION BRIDGE (ROOTED): proves asymptotic conformal / non-minimal plateau limit lamK / ξ² of coherenceEinsteinPot from R0_strictMonoOn and unifies smooth S⁴ genesis, Planck/BK18/LiteBIRD (n_s, r, N_*) window, local-V(x) S_dS · A_s · r = 16, melted black-brane collapse, SM gravitational reheating (Γ_φ ≥ 30 GeV), and Witness-B Spine.clr crystallization",
    paper := "Foundation/Rung2_Matter_3D/NoBoundaryGenesisStarobinskyInflationAndReheating.lean (Module 57, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.NoBoundaryGenesisStarobinskyInflationAndReheating
