/-
Rung 2 (matter / 3D) — 5D AdS₅ HAWKING–PAGE / DILATON PHASE TRANSITION, SUPERCOOLING & REHEATING,
EXACT O(3) THERMAL & O(4) QUANTUM BOUNCE BARRIERS & CREMINELLI–NICOLIS–RATTAZZI ETERNAL-INFLATION
BOUNDARY, STOCHASTIC GRAVITATIONAL-WAVE BACKGROUND SPECTRAL PEAK & DETECTOR BANDS, AND ROOTED
`Spine.clr` / `COHERENCE CAPITAL` COSMIC CRYSTALLIZATION BRIDGE (Module 56).

Formalizes four substantive, non-tautological pillars of the cosmological AdS₅-Schwarzschild
black-brane to stabilized-throat confinement phase transition, bubble nucleation, stochastic
gravitational-wave (SGWB) emission, and the Rung-0 `Spine.clr` / `Coherence Capital` cosmic
crystallization bridge extending Module 53's Goldberger–Wise throat:

1. **Part 1 — Exact 5D `AdS₅` Hawking–Page / Dilaton Free-Energy Dichotomy, Critical Temperature
   `T_c`, Supercooling Strength `α_PT` & Reheating Lower Bound (`root := .mathematics`):**
   - Defines:
     - `freeEnergyBB cBB T := -(cBB * T ^ 4)`,
     - `entropyBB cBB T := 4 * cBB * T ^ 3`,
     - `energyBB cBB T := 3 * cBB * T ^ 4`
       (where `cBB` is a free-energy / pressure coefficient: `F_BB = -cBB T⁴`, `ρ_BB = 3 cBB T⁴`;
       for the `AdS₅`–Schwarzschild black brane dual to 4D `𝒩 = 4` `SU(N)` SYM at strong coupling,
       `cBB = (π² / 8) N²`, reflecting the Gubser–Klebanov–Peet `3 / 4` strong-coupling entropy
       factor relative to the free-field 4D `𝒩 = 4` `SU(N)` SYM benchmark `(π² / 6) N²` with
       `g_*^{free} = 15 N²`, which defines the standard `N_eff` normalization),
     - `dilatonPot κ ε χ_star χ := κ * χ ^ 4 * ((4 / (4 + ε)) * (χ / χ_star) ^ ε - 1)`
       (the 4D effective Rattazzi–Zaffaroni / Creminelli–Nicolis–Rattazzi dilaton potential with
       IR brane-tension detuning so `V(χ_*) = -E_vac < 0`, distinct from Module 53's compensated
       `V_GW_lead` whose minimum vanishes),
     - `vacDepth κ ε χ_star := (ε / (4 + ε)) * κ * χ_star ^ 4`,
     - `critTemp cBB κ ε χ_star := (vacDepth κ ε χ_star / cBB) ^ ((1 : ℝ) / 4)`,
     - `alphaPT cBB E_vac T_n := E_vac / (3 * cBB * T_n ^ 4)`
       (assuming the deconfined CFT black-brane plasma dominates pre-transition radiation,
       `ρ_rad(T_n) = ρ_BB(T_n)`),
     - `reheatTemp cSM cBB E_vac T_n := ((E_vac + 3 * cBB * T_n ^ 4) / cSM) ^ ((1 : ℝ) / 4)`
       (where `cSM` is an energy-density coefficient `ρ_SM = cSM T_rh⁴ = (π² / 30) g_* T_rh⁴`,
       differing by a factor of `3` from a free-energy / pressure coefficient);
   - `ads5_hawking_page_dilaton_dichotomy_and_supercooling` proves from first principles via
     `HasDerivAt` (for ALL `cBB > 0, κ > 0, ε > 0, χ_star > 0`):
     1. **Exact Black-Brane Thermodynamics:**
        `HasDerivAt (freeEnergyBB cBB) (-(entropyBB cBB T)) T`, exact Legendre identity
        `freeEnergyBB cBB T + T * entropyBB cBB T = energyBB cBB T`, and exact conformal equation
        of state `-(freeEnergyBB cBB T) = (1 / 3) * energyBB cBB T`;
     2. **Exact Dilaton Potential Unique Global Minimum on `(0, ∞)`:**
        - `HasDerivAt (dilatonPot κ ε χ_star) (4 * κ * χ ^ 3 * ((χ / χ_star) ^ ε - 1)) χ` for all
          `χ > 0`,
        - `HasDerivAt (fun x => 4 * κ * x ^ 3 * ((x / χ_star) ^ ε - 1)) (4 * κ * ε * χ_star ^ 2) χ_star`
          with strictly positive radion potential curvature (radion mass-squared in canonical
          normalization) `0 < 4 * κ * ε * χ_star ^ 2`,
        - `dilatonPot κ ε χ_star χ_star = -(vacDepth κ ε χ_star)` and `0 < vacDepth κ ε χ_star`,
        - strict unique global minimum on `(0, ∞)`:
          `∀ χ > 0, χ ≠ χ_star → -(vacDepth κ ε χ_star) < dilatonPot κ ε χ_star χ`;
     3. **Exact First-Order Hawking–Page Phase Dichotomy & Latent Heat:**
        - `0 < critTemp cBB κ ε χ_star` and
          `(critTemp cBB κ ε χ_star) ^ 4 = vacDepth κ ε χ_star / cBB`,
        - `freeEnergyBB cBB (critTemp cBB κ ε χ_star) = -(vacDepth κ ε χ_star)`,
        - for `T > 0`:
          `T < critTemp cBB κ ε χ_star ↔ -(vacDepth κ ε χ_star) < freeEnergyBB cBB T` (crystallized
          throat favored below `T_c`) AND
          `critTemp cBB κ ε χ_star < T ↔ freeEnergyBB cBB T < -(vacDepth κ ε χ_star)` (melted black
          brane favored above `T_c`),
        - discontinuous entropy jump `0 < entropyBB cBB (critTemp cBB κ ε χ_star)` and exact latent
          heat `critTemp cBB κ ε χ_star * entropyBB cBB (critTemp cBB κ ε χ_star) = 4 * vacDepth κ ε χ_star`;
     4. **Exact Supercooling Quartic Blowup & Reheating Floor (`T_n > 0, cSM > 0`):**
        - `alphaPT cBB (vacDepth κ ε χ_star) T_n = (1 / 3) * (critTemp cBB κ ε χ_star / T_n) ^ 4`,
        - `alphaPT cBB (vacDepth κ ε χ_star) (critTemp cBB κ ε χ_star) = 1 / 3`,
        - at `T_n = critTemp cBB κ ε χ_star / 10`:
          `alphaPT cBB (vacDepth κ ε χ_star) (critTemp cBB κ ε χ_star / 10) = 10000 / 3` and
          `3333 < alphaPT cBB (vacDepth κ ε χ_star) (critTemp cBB κ ε χ_star / 10)`,
        - exact reheating lower bound
          `(vacDepth κ ε χ_star / cSM) ^ ((1 : ℝ) / 4) < reheatTemp cSM cBB (vacDepth κ ε χ_star) T_n`.
   - **HARD BOUNDARY:** Uses `cBB` as a free-energy / pressure coefficient (`F_BB = -cBB T⁴`,
     `ρ_BB = 3 cBB T⁴`) and `cSM` as an energy-density coefficient (`ρ_SM = cSM T_rh⁴`,
     `cSM = (π² / 30) g_*`, differing by a factor of `3` from a free-energy coefficient); assumes
     in `alphaPT` and `reheatTemp` that the deconfined CFT black-brane plasma dominates
     pre-transition radiation (`ρ_rad(T_n) = ρ_BB(T_n)`), omitting any pre-existing UV-brane
     elementary SM radiation bath `cSM_UV T_n⁴`; and analyzes the 4D effective Rattazzi–Zaffaroni /
     CNR dilaton potential `dilatonPot κ ε χ_star χ` (including IR brane-tension detuning so
     `V(χ_*) = -E_vac < 0`, NOT derived directly from the exact 5D Einstein–scalar bulk action and
     distinct from Module 53's compensated `V_GW_lead` whose minimum is `0`), ignoring subleading
     thermal corrections to the confined phase, 5D gravitational backreaction near `χ = 0`,
     finite-`N` / `1 / N²` corrections, and non-instantaneous reheating dynamics.

2. **Part 2 — Exact `O(3)` Thermal & `O(4)` Quantum Bounce Saddle-Point Barriers, Thermal-to-Quantum
   Crossover & Creminelli–Nicolis–Rattazzi Eternal-Inflation Boundary (`root := .mathematics`):**
   - Defines:
     - `bounceO3 σ dV R := 4 * Real.pi * σ * R ^ 2 - (4 * Real.pi / 3) * dV * R ^ 3`,
     - `critRadiusO3 σ dV := 2 * σ / dV`,
     - `bounceO3Star σ dV := 16 * Real.pi * σ ^ 3 / (3 * dV ^ 2)`,
     - `bounceO4 σ dV R := 2 * Real.pi ^ 2 * σ * R ^ 3 - (Real.pi ^ 2 / 2) * dV * R ^ 4`,
     - `critRadiusO4 σ dV := 3 * σ / dV`,
     - `bounceO4Star σ dV := 27 * Real.pi ^ 2 * σ ^ 4 / (2 * dV ^ 3)`,
     - `cnrBounceAction N cB ε := cB * N ^ 2 / ε`;
   - `thin_wall_o3_o4_bounce_barriers_and_cnr_nucleation_boundary` proves from first principles via
     `HasDerivAt` (for ALL `σ > 0, dV > 0`):
     1. **`O(3)` Thermal Bounce:** exact 1st & 2nd `HasDerivAt` derivatives, `0 < critRadiusO3 σ dV`,
        `deriv (bounceO3 σ dV) (critRadiusO3 σ dV) = 0`, negative saddle-mode curvature
        `8 * Real.pi * (σ - dV * critRadiusO3 σ dV) = -(8 * Real.pi * σ) < 0`,
        `bounceO3 σ dV (critRadiusO3 σ dV) = bounceO3Star σ dV > 0`, and strict unique global
        maximum on `(0, ∞)`: `∀ R > 0, R ≠ critRadiusO3 σ dV → bounceO3 σ dV R < bounceO3Star σ dV`;
     2. **`O(4)` Quantum-Tunneling Bounce:** exact 1st & 2nd `HasDerivAt` derivatives,
        `0 < critRadiusO4 σ dV`, `deriv (bounceO4 σ dV) (critRadiusO4 σ dV) = 0`, negative
        saddle-mode curvature at `critRadiusO4 σ dV` (`-(6 * Real.pi ^ 2 * σ * critRadiusO4 σ dV) < 0`),
        `bounceO4 σ dV (critRadiusO4 σ dV) = bounceO4Star σ dV > 0`, and strict unique global
        maximum on `(0, ∞)`: `∀ R > 0, R ≠ critRadiusO4 σ dV → bounceO4 σ dV R < bounceO4Star σ dV`;
     3. **Exact `O(3)/T` vs. `O(4)` Thermal-to-Quantum Crossover:** for all `σ > 0, dV > 0, T > 0`,
        `bounceO3Star σ dV / T < bounceO4Star σ dV ↔ 32 * dV / (81 * Real.pi * σ) < T`;
     4. **Exact Creminelli–Nicolis–Rattazzi Large-`N` Eternal-Inflation Boundary:** for all
        `N : ℝ, cB > 0, ε > 0, S_crit > 0`,
        `cnrBounceAction N cB ε ≤ S_crit ↔ N ^ 2 ≤ ε * S_crit / cB` and
        `S_crit < cnrBounceAction N cB ε ↔ ε * S_crit / cB < N ^ 2`.
   - **HARD BOUNDARY:** Analyzes the flat-space thin-wall Coleman / Linde Euclidean bounce
     functionals `bounceO3`, `bounceO4` for fixed wall tension `σ` and vacuum splitting `dV`, plus
     the parametric Creminelli–Nicolis–Rattazzi large-`N` scaling law `cnrBounceAction N cB ε = cB * N ^ 2 / ε`
     only; does NOT solve the thick-wall nonlinear 5D radion bounce ODE, include Coleman–De Luccia
     gravitational backreaction, or derive the `O(1)` geometry coefficient `cB` from a specific 5D
     bulk-scalar potential.

3. **Part 3 — Exact Stochastic Gravitational-Wave Background Efficiency Saturation, 3-Parameter
   Smoothly Broken Power-Law Spectral-Peak Uniqueness (`S_{a,b,c}`) & LISA / DECIGO / ET / CE
   Frequency Scaling (`root := .mathematics`):**
   - Defines:
     - `vacEfficiency α := α / (1 + α)`,
     - `gwPeakFreq c_f β_H v_w T_rh g_star := c_f * (β_H / v_w) * T_rh * (g_star / 100) ^ ((1 : ℝ) / 6)`,
     - `gwPeakOmega A_gw β_H α v_w g_star p := A_gw * (1 / β_H) ^ p * (vacEfficiency α) ^ 2 * v_w * (100 / g_star) ^ ((1 : ℝ) / 3)`
       (absorbing the fluid-kinetic / scalar-gradient efficiency factor `κ_v²` or `κ_φ²` — which
       approaches `1` for ultra-supercooled `v_w → 1` transitions — into `A_gw`, and using the
       linear `v_w` / `1 / v_w` Caprini acoustic sound-wave (`p = 1`) scaling, which matches the
       nonlinear Caprini bubble-collision (`p = 2`) `v_w`-factors at fixed `v_w = 1` with those
       numerical constants absorbed into `A_gw` and `c_f`),
     - `gwSpectralShape a b c f f_p := (f / f_p) ^ a * ((a + b) / (b + a * (f / f_p) ^ c)) ^ ((a + b) / c)`;
   - `stochastic_gw_efficiency_spectral_peak_and_detector_bands` proves from first principles:
     1. **Exact Vacuum-Efficiency Saturation (`vacEfficiency`):**
        `∀ α > 0, 0 < vacEfficiency α ∧ vacEfficiency α < 1`,
        `StrictMonoOn vacEfficiency (Set.Ioi 0)`,
        `Filter.Tendsto vacEfficiency Filter.atTop (nhds 1)`, and sharp supercooling saturation
        `∀ α ≥ 10, 10 / 11 ≤ vacEfficiency α ∧ 100 / 121 ≤ (vacEfficiency α) ^ 2`;
     2. **Exact 3-Parameter Smoothly Broken Power-Law GW Spectral Template Uniqueness
        (`gwSpectralShape a b c f f_p`) & Exact Caprini Specializations:**
        for ALL `a > 0, b > 0, c > 0, f_p > 0`:
        - `gwSpectralShape a b c f_p f_p = 1`,
        - `∀ f > 0, 0 < gwSpectralShape a b c f f_p`,
        - exact `HasDerivAt` for every `f > 0`:
          `HasDerivAt (fun x => gwSpectralShape a b c x f_p) (gwSpectralShape a b c f f_p * (a * b * (1 - (f / f_p) ^ c)) / (f * (b + a * (f / f_p) ^ c))) f`,
        - strict unique global maximum on `(0, ∞)` at `f = f_p`:
          `∀ f > 0, f ≠ f_p → gwSpectralShape a b c f f_p < 1`;
        - exact Caprini et al. (2016 eq. 17; 2020 eq. 27) acoustic sound-wave specialization at
          `(a = 3, b = 4, c = 2)`:
          `gwSpectralShape 3 4 2 f f_p = (f / f_p) ^ 3 * (7 / (4 + 3 * (f / f_p) ^ 2)) ^ ((7 : ℝ) / 2)`,
        - exact Huber–Konstandin / Caprini et al. (2016 eq. 11) bubble-collision envelope
          specialization at `(a = 14 / 5, b = 1, c = 19 / 5)`:
          `gwSpectralShape (14 / 5) 1 (19 / 5) f f_p = (19 / 5) * (f / f_p) ^ ((14 : ℝ) / 5) / (1 + (14 / 5) * (f / f_p) ^ ((19 : ℝ) / 5))`;
     3. **Exact Slow-Transition Loudness & Frequency Scaling (`p ≥ 1`):**
        `StrictAntiOn (fun β_H => gwPeakOmega A_gw β_H α v_w g_star p) (Set.Ioi 0)` and
        `StrictMonoOn (fun β_H => gwPeakFreq c_f β_H v_w T_rh g_star) (Set.Ioi 0)`;
     4. **Witness-B Frequency-Band Certificate** at the exact Caprini et al. (2016 eq. 19) acoustic
        redshifting constant `c_f = 19 / 100000000` (`1.9 × 10⁻⁷ Hz / GeV`, from
        `f_sw = 1.9 × 10⁻⁵ Hz · (β / H_*) / v_w · (T_rh / 100 GeV) · (g_* / 100)^(1 / 6)`),
        `v_w = 1`, `g_star = 100`:
        - Core **LISA** band (`T_rh = 1000 GeV, β_H = 10`):
          `gwPeakFreq = 19 / 10000` (`= 1.9 mHz ∈ (1 / 10000, 1 / 10)` Hz),
        - Upper **LISA / DECIGO** bridge (`T_rh = 5000 GeV, β_H = 10`):
          `gwPeakFreq = 19 / 2000` (`= 9.5 mHz ∈ (1 / 1000, 1 / 10)` Hz) and
          (`T_rh = 10000 GeV, β_H = 50`):
          `gwPeakFreq = 19 / 200` (`= 95 mHz ∈ (1 / 100, 1)` Hz),
        - **Einstein Telescope / Cosmic Explorer** band (`T_rh = 10000 GeV, β_H = 1000`):
          `gwPeakFreq = 19 / 10` (`= 1.9 Hz ∈ (1, 100)` Hz).
   - **HARD BOUNDARY:** Analyzes the parametric 3-parameter smoothly broken power-law SGWB spectral
     template `gwSpectralShape`, vacuum-energy efficiency saturation `vacEfficiency`, and
     redshifted peak scaling formulas `gwPeakFreq`, `gwPeakOmega` for fixed phenomenological inputs
     `(c_f, A_gw, β_H, v_w, T_rh, g_star, p)` only: `gwPeakOmega` absorbs the fluid-kinetic /
     scalar-gradient efficiency factor `κ_v²` (or `κ_φ²`, approaching `1` for ultra-supercooled
     `v_w → 1` transitions) into `A_gw`, and the linear `v_w` / `1 / v_w` factors follow the
     Caprini acoustic sound-wave (`p = 1`) scaling (matching the nonlinear Caprini bubble-collision
     `p = 2` `v_w`-factors only at fixed `v_w = 1` with those numerical constants absorbed into
     `A_gw` and `c_f`). Does NOT run 3D hydrodynamic or lattice scalar-field simulations to compute
     `(A_gw, c_f, v_w)`, model shock-formation lifetime suppression `Υ(τ_sh)`, or evaluate detector
     noise power spectral densities / SNR integrals.

4. **Part 4 — Rooted `Spine.clr` & `Coherence Capital` Cosmic Crystallization Bridge
   (`root := .rooted` via `Foundation.Rung0.{capital, Spine.clr}`, `Foundation.Bessel.R0`, Mod 47
   & Mod 53):**
   - `clr_coherence_ascent_crystallization_and_cnr_window` proves:
     1. **Melted Early-Universe Phase (`0 < r ≤ 4`):** `clr η (1 / r) 0 K < 0` for all `K > 0`,
        unique non-negative equilibrium `K = 0` with `capital (R0 0) 0 = 0`,
        `V_GW_lead c ε 0 0 u = 0`, `vacDepth κ ε 0 = 0`, and `critTemp cBB κ ε 0 = 0` (the melted
        `K = 0` cosmos has zero IR brane, zero crystallization vacuum depth, and zero `T_c`);
     2. **Supercritical Coherence-Ascent Crystallization & UV-Ascent Nucleation Threshold
        Monotonicity (`4 < r_IR < r_UV₁ < r_UV₂`):** for any `η > 0, ε > 0, cBB > 0, κ > 0, M_UV > 0`,
        unique strictly ordered equilibria `0 < K_IR < K_UV₁ < K_UV₂` (with full explicit
        uniqueness clauses, `F_Bessel = capital`, and positive `Coherence Capital`) generate a
        strictly positive warped IR scale `χ_star := M_UV * u_GW ε K_UV₁ K_IR > 0`, positive
        vacuum depth `0 < vacDepth κ ε χ_star`, positive critical temperature
        `0 < critTemp cBB κ ε χ_star`, positive latent heat
        `critTemp cBB κ ε χ_star * entropyBB cBB (critTemp cBB κ ε χ_star) = 4 * vacDepth κ ε χ_star > 0`,
        and strictly increased nucleation action benchmark
        `4 * kL_GW ε K_UV₁ K_IR < 4 * kL_GW ε K_UV₂ K_IR` under UV coherence ascent;
     3. **Explicit `O(1)` `Spine.clr` Witness (`K_UV = 10 * K_IR`, `ε = ε_half`) Certifying the
        Quantitative TeV-Scale CNR Eternal-Inflation Window:** for ANY
        `K_IR > 0, η > 0, cB > 0, N : ℝ`, supercritical `Spine.clr` radii `4 < r_IR < r_UV`
        (`clr = 0`, positive `Coherence Capital`) certify `140 < 4 * kL_GW ε_half K_UV K_IR < 152`
        (for `kL_GW ∈ (35, 38)`), guaranteeing nucleation completion for `cB * N ^ 2 ≤ 427 / 50`
        (`cnrBounceAction N cB ε_half < 4 * kL_GW ε_half K_UV K_IR`) and the eternal-inflation trap
        for `1178 / 125 ≤ cB * N ^ 2`
        (`4 * kL_GW ε_half K_UV K_IR < cnrBounceAction N cB ε_half`).
   - **HARD BOUNDARY:** Chains supercritical `Spine.clr` boundary couplings `(K_UV, K_IR)` through
     Module 53's classical Goldberger–Wise warp factor `u_GW` and thickness `kL_GW` into Part 1's
     crystallization scale `(vacDepth, critTemp)` and Part 2's parametric CNR action boundary
     `cnrBounceAction` only. The cosmological nucleation benchmark
     `S_crit ≈ 4 kL_GW = 4 ln(M_Pl / Λ_IR)` assumes `M_UV ~ M_Pl` and `T_n ~ Λ_IR`; strong
     supercooling (`T_n ≪ Λ_IR`) shifts the Hubble-volume threshold by `± 4 ln(Λ_IR / T_n)` (plus
     `O(1–15)` prefactor / `ln(S / (2 π))` / `g_*` corrections). Does NOT dynamically derive
     `(ε, cBB, κ, M_UV, cB, N)` or the UV/IR coherence resources `(r_UV, r_IR)` from Rung-0
     microscopic dynamics.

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
import Foundation.Rung2_Matter_3D.SimplexProjectorAndLiquidCrystalGravity
import Foundation.Rung2_Matter_3D.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy

namespace Foundation.Rung2.CosmicCoherenceAscentPhaseTransitionBounceAndGwBackground

open Foundation.Meta
open Foundation.Rung0 (capital)
open Foundation.Rung0.Spine (clr)
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity (F_Bessel)
open Foundation.Rung2.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy
  (V_GW_lead u_GW kL_GW ε_half ε_half_bounds gw_leading_unique_global_min
   clr_supercritical_ordered_pair_exists clr_coherence_boundary_goldberger_wise_hierarchy)

noncomputable section

/-! ## Part 1 — Exact 5D `AdS₅` Hawking–Page / Dilaton Free-Energy Dichotomy, Critical Temperature `T_c`, Supercooling Strength `α_PT` & Reheating Lower Bound -/

section Ads5HawkingPageDilatonSupercooling

/-- Exact 5D `AdS₅`–Schwarzschild black-brane free-energy density `F_BB(T) = -c_BB T⁴`, where
`c_BB` is a free-energy / pressure coefficient (`ρ_BB = 3 c_BB T⁴`). For the black brane dual to
strongly coupled 4D `𝒩 = 4` `SU(N)` SYM, `c_BB = (π² / 8) N²`, reflecting the Gubser–Klebanov–Peet
`3 / 4` strong-coupling entropy factor relative to the free-field 4D `𝒩 = 4` `SU(N)` SYM benchmark
`(π² / 6) N²` (`g_*^{free} = 15 N²`), which defines the standard `N_eff` normalization. -/
def freeEnergyBB (cBB T : ℝ) : ℝ := -(cBB * T ^ 4)

/-- Exact 5D `AdS₅`–Schwarzschild black-brane entropy density `s_BB(T) = -∂F_BB/∂T = 4 c_BB T³`. -/
def entropyBB (cBB T : ℝ) : ℝ := 4 * cBB * T ^ 3

/-- Exact 5D `AdS₅`–Schwarzschild black-brane energy density `ρ_BB(T) = F_BB + T s_BB = 3 c_BB T⁴`. -/
def energyBB (cBB T : ℝ) : ℝ := 3 * cBB * T ^ 4

/-- Exact 4D effective Rattazzi–Zaffaroni / Creminelli–Nicolis–Rattazzi radion / dilaton potential
`V(χ) = κ χ⁴ ((4 / (4 + ε)) (χ / χ_*)^ε - 1)` generated by a nearly marginal Goldberger–Wise
deformation of scaling dimension `4 + ε` (`ε > 0`) together with IR brane-tension detuning so
`V(χ_*) = -E_vac < 0` (distinct from Module 53's compensated `V_GW_lead` whose minimum is `0`). -/
def dilatonPot (κ ε χ_star χ : ℝ) : ℝ :=
  κ * χ ^ 4 * ((4 / (4 + ε)) * (χ / χ_star) ^ ε - 1)

/-- Exact zero-temperature vacuum crystallization depth
`E_vac = -V(χ_*) = (ε / (4 + ε)) κ χ_*⁴`. -/
def vacDepth (κ ε χ_star : ℝ) : ℝ :=
  (ε / (4 + ε)) * κ * χ_star ^ 4

/-- Exact Hawking–Page critical temperature `T_c = (E_vac / c_BB)^(1/4)` where the black-brane
free energy `F_BB(T_c) = -c_BB T_c⁴` crosses the confined-throat vacuum energy `-E_vac`. -/
def critTemp (cBB κ ε χ_star : ℝ) : ℝ :=
  (vacDepth κ ε χ_star / cBB) ^ ((1 : ℝ) / 4)

/-- Exact phase-transition supercooling strength `α_PT = E_vac / ρ_rad(T_n) = E_vac / (3 c_BB T_n⁴)`,
assuming the deconfined CFT black-brane plasma dominates pre-transition radiation
(`ρ_rad(T_n) = ρ_BB(T_n)`, omitting any pre-existing UV-brane elementary SM bath `cSM_UV T_n⁴`). -/
def alphaPT (cBB E_vac T_n : ℝ) : ℝ :=
  E_vac / (3 * cBB * T_n ^ 4)

/-- Exact instantaneous-reheating temperature `T_rh = ((E_vac + 3 c_BB T_n⁴) / c_SM)^(1/4)` from
total energy conservation across the confinement transition, where `c_SM` is an energy-density
coefficient (`ρ_SM = c_SM T_rh⁴ = (π² / 30) g_* T_rh⁴`, differing by a factor of `3` from the
free-energy / pressure coefficient `c_BB`), assuming `ρ_rad(T_n) = ρ_BB(T_n)`. -/
def reheatTemp (cSM cBB E_vac T_n : ℝ) : ℝ :=
  ((E_vac + 3 * cBB * T_n ^ 4) / cSM) ^ ((1 : ℝ) / 4)

lemma freeEnergyBB_thermodynamics (cBB T : ℝ) :
    HasDerivAt (freeEnergyBB cBB) (-(entropyBB cBB T)) T ∧
    freeEnergyBB cBB T + T * entropyBB cBB T = energyBB cBB T ∧
    -(freeEnergyBB cBB T) = (1 / 3) * energyBB cBB T := by
  refine ⟨?_, ?_, ?_⟩
  · have h1 : HasDerivAt (fun x : ℝ => -(cBB * x ^ 4)) (-(cBB * (4 * T ^ 3))) T := by
      have hp : HasDerivAt (fun x : ℝ => x ^ 4) (4 * T ^ 3) T := by
        simpa using hasDerivAt_pow 4 T
      exact (hp.const_mul cBB).neg
    convert h1 using 1
    unfold entropyBB
    ring
  · unfold freeEnergyBB entropyBB energyBB
    ring
  · unfold freeEnergyBB energyBB
    ring

lemma dilatonPot_hasDerivAt {κ ε χ_star χ : ℝ} (hε : 0 < ε) (hstar : 0 < χ_star) (hχ : 0 < χ) :
    HasDerivAt (dilatonPot κ ε χ_star) (4 * κ * χ ^ 3 * ((χ / χ_star) ^ ε - 1)) χ := by
  have h4e_ne : (4 + ε : ℝ) ≠ 0 := by linarith
  have hratio_pos : 0 < χ / χ_star := div_pos hχ hstar
  have hdiv : HasDerivAt (fun x : ℝ => x / χ_star) (1 / χ_star) χ := by
    convert (hasDerivAt_id χ).div_const χ_star using 1
  have hrpow : HasDerivAt (fun x : ℝ => (x / χ_star) ^ ε)
      (ε * (χ / χ_star) ^ (ε - 1) * (1 / χ_star)) χ := by
    convert hdiv.rpow_const (Or.inl hratio_pos.ne') using 1
    ring
  have hfac2 : HasDerivAt (fun x : ℝ => (4 / (4 + ε)) * (x / χ_star) ^ ε - 1)
      ((4 / (4 + ε)) * (ε * (χ / χ_star) ^ (ε - 1) * (1 / χ_star))) χ := by
    exact (hrpow.const_mul (4 / (4 + ε))).sub_const 1
  have hfac1 : HasDerivAt (fun x : ℝ => κ * x ^ 4) (4 * κ * χ ^ 3) χ := by
    convert (hasDerivAt_pow 4 χ).const_mul κ using 1
    ring
  have hprod := hfac1.fun_mul hfac2
  have hfun : (fun x : ℝ => κ * x ^ 4 * ((4 / (4 + ε)) * (x / χ_star) ^ ε - 1)) =
      dilatonPot κ ε χ_star := by
    funext x; rfl
  rw [hfun] at hprod
  convert hprod using 1
  have hpow_shift : (χ / χ_star) ^ (ε - 1) * (χ / χ_star) = (χ / χ_star) ^ ε := by
    conv_rhs => rw [show ε = (ε - 1) + 1 by ring]
    rw [Real.rpow_add hratio_pos, Real.rpow_one]
  have hterm_eq : χ ^ 4 * ((χ / χ_star) ^ (ε - 1) * (1 / χ_star)) =
      χ ^ 3 * (χ / χ_star) ^ ε := by
    calc χ ^ 4 * ((χ / χ_star) ^ (ε - 1) * (1 / χ_star))
        = χ ^ 3 * ((χ / χ_star) ^ (ε - 1) * (χ / χ_star)) := by
            field_simp [hstar.ne']
      _ = χ ^ 3 * (χ / χ_star) ^ ε := by rw [hpow_shift]
  calc 4 * κ * χ ^ 3 * ((χ / χ_star) ^ ε - 1)
      = 4 * κ * χ ^ 3 * ((4 / (4 + ε)) * (χ / χ_star) ^ ε - 1) +
        κ * (4 / (4 + ε)) * ε * (χ ^ 3 * (χ / χ_star) ^ ε) := by
          field_simp [h4e_ne]
          ring
    _ = 4 * κ * χ ^ 3 * ((4 / (4 + ε)) * (χ / χ_star) ^ ε - 1) +
        κ * (4 / (4 + ε)) * ε * (χ ^ 4 * ((χ / χ_star) ^ (ε - 1) * (1 / χ_star))) := by
          rw [hterm_eq]
    _ = 4 * κ * χ ^ 3 * ((4 / (4 + ε)) * (χ / χ_star) ^ ε - 1) +
        κ * χ ^ 4 * (4 / (4 + ε) * (ε * (χ / χ_star) ^ (ε - 1) * (1 / χ_star))) := by ring

lemma dilatonPot_secondDeriv_at_star {κ ε χ_star : ℝ} (hstar : 0 < χ_star) :
    HasDerivAt (fun x : ℝ => 4 * κ * x ^ 3 * ((x / χ_star) ^ ε - 1))
      (4 * κ * ε * χ_star ^ 2) χ_star := by
  have hdiv : HasDerivAt (fun x : ℝ => x / χ_star) (1 / χ_star) χ_star := by
    convert (hasDerivAt_id χ_star).div_const χ_star using 1
  have h1_pos : (0 : ℝ) < χ_star / χ_star := by rw [div_self hstar.ne']; norm_num
  have hrpow : HasDerivAt (fun x : ℝ => (x / χ_star) ^ ε - 1)
      (ε * (χ_star / χ_star) ^ (ε - 1) * (1 / χ_star)) χ_star := by
    convert (hdiv.rpow_const (Or.inl h1_pos.ne')).sub_const 1 using 1
    ring
  have hcub : HasDerivAt (fun x : ℝ => 4 * κ * x ^ 3) (12 * κ * χ_star ^ 2) χ_star := by
    convert (hasDerivAt_pow 3 χ_star).const_mul (4 * κ) using 1
    ring
  have hprod := hcub.mul hrpow
  convert hprod using 1
  rw [div_self hstar.ne', Real.one_rpow, Real.one_rpow]
  field_simp [hstar.ne']
  ring

lemma dilatonPot_unique_global_min {κ ε χ_star : ℝ}
    (hκ : 0 < κ) (hε : 0 < ε) (hstar : 0 < χ_star) :
    dilatonPot κ ε χ_star χ_star = -(vacDepth κ ε χ_star) ∧
    0 < vacDepth κ ε χ_star ∧
    (∀ χ : ℝ, 0 < χ → χ ≠ χ_star → -(vacDepth κ ε χ_star) < dilatonPot κ ε χ_star χ) := by
  have h4e : 0 < 4 + ε := by linarith
  have hval : dilatonPot κ ε χ_star χ_star = -(vacDepth κ ε χ_star) := by
    unfold dilatonPot vacDepth
    rw [div_self hstar.ne', Real.one_rpow]
    field_simp [h4e.ne']
    ring
  have hvac_pos : 0 < vacDepth κ ε χ_star := by
    unfold vacDepth
    positivity
  have hcont_pos : ∀ x : ℝ, 0 < x → ContinuousAt (dilatonPot κ ε χ_star) x :=
    fun x hx => (dilatonPot_hasDerivAt hε hstar hx).continuousAt
  have hanti : StrictAntiOn (dilatonPot κ ε χ_star) (Set.Ioc 0 χ_star) := by
    apply strictAntiOn_of_deriv_neg (convex_Ioc 0 χ_star)
    · exact fun x hx => (hcont_pos x hx.1).continuousWithinAt
    · intro x hx
      rw [interior_Ioc] at hx
      have hx_pos : 0 < x := hx.1
      rw [(dilatonPot_hasDerivAt hε hstar hx_pos).deriv]
      have hrat_pos : 0 < x / χ_star := div_pos hx_pos hstar
      have hrat_lt1 : x / χ_star < 1 := (div_lt_one hstar).mpr hx.2
      have hrpow_lt1 : (x / χ_star) ^ ε < 1 := Real.rpow_lt_one hrat_pos.le hrat_lt1 hε
      have hpre_pos : 0 < 4 * κ * x ^ 3 := by positivity
      nlinarith
  have hmono : StrictMonoOn (dilatonPot κ ε χ_star) (Set.Ici χ_star) := by
    apply strictMonoOn_of_deriv_pos (convex_Ici χ_star)
    · exact fun x hx => (hcont_pos x (lt_of_lt_of_le hstar hx)).continuousWithinAt
    · intro x hx
      rw [interior_Ici] at hx
      have hx_pos : 0 < x := lt_trans hstar hx
      rw [(dilatonPot_hasDerivAt hε hstar hx_pos).deriv]
      have hrat_gt1 : 1 < x / χ_star := (one_lt_div hstar).mpr hx
      have hrpow_gt1 : 1 < (x / χ_star) ^ ε := Real.one_lt_rpow hrat_gt1 hε
      have hpre_pos : 0 < 4 * κ * x ^ 3 := by positivity
      nlinarith
  refine ⟨hval, hvac_pos, ?_⟩
  intro χ hχ hne
  rw [← hval]
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · exact hanti ⟨hχ, hlt.le⟩ ⟨hstar, le_rfl⟩ hlt
  · exact hmono Set.self_mem_Ici (Set.mem_Ici.mpr hgt.le) hgt

lemma critTemp_pow_four {cBB κ ε χ_star : ℝ}
    (hcBB : 0 < cBB) (hκ : 0 < κ) (hε : 0 < ε) (hstar : 0 < χ_star) :
    0 < critTemp cBB κ ε χ_star ∧
    (critTemp cBB κ ε χ_star) ^ 4 = vacDepth κ ε χ_star / cBB := by
  have hvac_pos : 0 < vacDepth κ ε χ_star := by
    unfold vacDepth
    have : 0 < 4 + ε := by linarith
    positivity
  have hq_pos : 0 < vacDepth κ ε χ_star / cBB := div_pos hvac_pos hcBB
  refine ⟨Real.rpow_pos_of_pos hq_pos _, ?_⟩
  unfold critTemp
  rw [← Real.rpow_natCast, ← Real.rpow_mul hq_pos.le]
  norm_num

lemma hawking_page_phase_dichotomy {cBB κ ε χ_star : ℝ}
    (hcBB : 0 < cBB) (hκ : 0 < κ) (hε : 0 < ε) (hstar : 0 < χ_star) :
    freeEnergyBB cBB (critTemp cBB κ ε χ_star) = -(vacDepth κ ε χ_star) ∧
    (∀ T : ℝ, 0 < T →
      (T < critTemp cBB κ ε χ_star ↔ -(vacDepth κ ε χ_star) < freeEnergyBB cBB T) ∧
      (critTemp cBB κ ε χ_star < T ↔ freeEnergyBB cBB T < -(vacDepth κ ε χ_star))) ∧
    0 < entropyBB cBB (critTemp cBB κ ε χ_star) ∧
    critTemp cBB κ ε χ_star * entropyBB cBB (critTemp cBB κ ε χ_star) =
      4 * vacDepth κ ε χ_star := by
  obtain ⟨hTc_pos, hTc4⟩ := critTemp_pow_four hcBB hκ hε hstar
  have hF_eq : freeEnergyBB cBB (critTemp cBB κ ε χ_star) = -(vacDepth κ ε χ_star) := by
    unfold freeEnergyBB
    rw [hTc4]
    field_simp [hcBB.ne']
  have hvac_eq : cBB * (critTemp cBB κ ε χ_star) ^ 4 = vacDepth κ ε χ_star := by
    rw [hTc4]
    field_simp [hcBB.ne']
  have hdich : ∀ T : ℝ, 0 < T →
      (T < critTemp cBB κ ε χ_star ↔ -(vacDepth κ ε χ_star) < freeEnergyBB cBB T) ∧
      (critTemp cBB κ ε χ_star < T ↔ freeEnergyBB cBB T < -(vacDepth κ ε χ_star)) := by
    intro T hT
    unfold freeEnergyBB
    constructor
    · constructor
      · intro hlt
        have h4 : T ^ 4 < (critTemp cBB κ ε χ_star) ^ 4 :=
          pow_lt_pow_left₀ hlt hT.le (by norm_num)
        have hm := mul_lt_mul_of_pos_left h4 hcBB
        linarith
      · intro hlt
        by_contra hge
        push Not at hge
        have h4 : (critTemp cBB κ ε χ_star) ^ 4 ≤ T ^ 4 :=
          pow_le_pow_left₀ hTc_pos.le hge 4
        have hm := mul_le_mul_of_nonneg_left h4 hcBB.le
        linarith
    · constructor
      · intro hlt
        have h4 : (critTemp cBB κ ε χ_star) ^ 4 < T ^ 4 :=
          pow_lt_pow_left₀ hlt hTc_pos.le (by norm_num)
        have hm := mul_lt_mul_of_pos_left h4 hcBB
        linarith
      · intro hlt
        by_contra hle
        push Not at hle
        have h4 : T ^ 4 ≤ (critTemp cBB κ ε χ_star) ^ 4 :=
          pow_le_pow_left₀ hT.le hle 4
        have hm := mul_le_mul_of_nonneg_left h4 hcBB.le
        linarith
  have hs_pos : 0 < entropyBB cBB (critTemp cBB κ ε χ_star) := by
    unfold entropyBB
    positivity
  have hlat : critTemp cBB κ ε χ_star * entropyBB cBB (critTemp cBB κ ε χ_star) =
      4 * vacDepth κ ε χ_star := by
    unfold entropyBB
    have hpow : critTemp cBB κ ε χ_star * (4 * cBB * critTemp cBB κ ε χ_star ^ 3) =
        4 * (cBB * critTemp cBB κ ε χ_star ^ 4) := by ring
    rw [hpow, hvac_eq]
  exact ⟨hF_eq, hdich, hs_pos, hlat⟩

lemma supercooling_and_reheating_bounds {cBB κ ε χ_star T_n cSM : ℝ}
    (hcBB : 0 < cBB) (hκ : 0 < κ) (hε : 0 < ε) (hstar : 0 < χ_star)
    (hTn : 0 < T_n) (hcSM : 0 < cSM) :
    alphaPT cBB (vacDepth κ ε χ_star) T_n =
      (1 / 3) * (critTemp cBB κ ε χ_star / T_n) ^ 4 ∧
    alphaPT cBB (vacDepth κ ε χ_star) (critTemp cBB κ ε χ_star) = 1 / 3 ∧
    alphaPT cBB (vacDepth κ ε χ_star) (critTemp cBB κ ε χ_star / 10) = 10000 / 3 ∧
    (3333 : ℝ) < alphaPT cBB (vacDepth κ ε χ_star) (critTemp cBB κ ε χ_star / 10) ∧
    (vacDepth κ ε χ_star / cSM) ^ ((1 : ℝ) / 4) <
      reheatTemp cSM cBB (vacDepth κ ε χ_star) T_n := by
  obtain ⟨hTc_pos, hTc4⟩ := critTemp_pow_four hcBB hκ hε hstar
  have hvac_eq : vacDepth κ ε χ_star = cBB * (critTemp cBB κ ε χ_star) ^ 4 := by
    rw [hTc4]
    field_simp [hcBB.ne']
  have halpha_gen : ∀ T : ℝ, 0 < T →
      alphaPT cBB (vacDepth κ ε χ_star) T =
        (1 / 3) * (critTemp cBB κ ε χ_star / T) ^ 4 := by
    intro T hT
    unfold alphaPT
    rw [hvac_eq]
    field_simp [hcBB.ne', hT.ne']
  have halpha_Tn := halpha_gen T_n hTn
  have halpha_Tc : alphaPT cBB (vacDepth κ ε χ_star) (critTemp cBB κ ε χ_star) = 1 / 3 := by
    rw [halpha_gen _ hTc_pos, div_self hTc_pos.ne']
    norm_num
  have halpha_10 : alphaPT cBB (vacDepth κ ε χ_star) (critTemp cBB κ ε χ_star / 10) = 10000 / 3 := by
    rw [halpha_gen _ (by positivity)]
    have hdiv10 : critTemp cBB κ ε χ_star / (critTemp cBB κ ε χ_star / 10) = 10 := by
      field_simp [hTc_pos.ne']
    rw [hdiv10]
    norm_num
  have hreheat : (vacDepth κ ε χ_star / cSM) ^ ((1 : ℝ) / 4) <
      reheatTemp cSM cBB (vacDepth κ ε χ_star) T_n := by
    unfold reheatTemp
    have hvac_pos : 0 < vacDepth κ ε χ_star := by
      unfold vacDepth
      have : 0 < 4 + ε := by linarith
      positivity
    have hbase_lt : vacDepth κ ε χ_star / cSM <
        (vacDepth κ ε χ_star + 3 * cBB * T_n ^ 4) / cSM := by
      apply div_lt_div_of_pos_right _ hcSM
      have : 0 < 3 * cBB * T_n ^ 4 := by positivity
      linarith
    exact Real.rpow_lt_rpow (div_pos hvac_pos hcSM).le hbase_lt (by norm_num)
  exact ⟨halpha_Tn, halpha_Tc, halpha_10, by linarith, hreheat⟩

/-- **Part 1 Headline Theorem (Module 56, `.mathematics`):**
Exact 5D `AdS₅` Hawking–Page / dilaton free-energy dichotomy, critical temperature `T_c`,
supercooling quartic blowup `α_PT`, and reheating floor for ALL `cBB, κ, ε, χ_star, T_n, cSM > 0`:
1. Exact black-brane thermodynamics via `HasDerivAt` (`dF_BB/dT = -s_BB`, `F_BB + T s_BB = ρ_BB`,
   conformal EoS `-F_BB = (1 / 3) ρ_BB`);
2. Exact dilaton potential 1st & 2nd derivatives via `HasDerivAt`, strictly positive radion
   potential curvature (radion mass-squared in canonical normalization) `4 κ ε χ_*² > 0`, exact
   minimum value `-vacDepth < 0`, and strict unique global minimum on `(0, ∞)`;
3. Exact first-order Hawking–Page critical temperature `T_c > 0` (`T_c⁴ = E_vac / c_BB`), exact
   phase dichotomy below/above `T_c`, discontinuous entropy jump `s_BB(T_c) > 0`, and exact latent
   heat `T_c s_BB(T_c) = 4 E_vac`;
4. Exact supercooling quartic scaling `α_PT(T_n) = (1 / 3) (T_c / T_n)⁴`, `α_PT(T_c) = 1 / 3`,
   `α_PT(T_c / 10) = 10000 / 3 > 3333`, and strict reheating floor
   `(E_vac / c_SM)^(1 / 4) < reheatTemp`. -/
theorem ads5_hawking_page_dilaton_dichotomy_and_supercooling :
    (∀ cBB T : ℝ,
      HasDerivAt (freeEnergyBB cBB) (-(entropyBB cBB T)) T ∧
      freeEnergyBB cBB T + T * entropyBB cBB T = energyBB cBB T ∧
      -(freeEnergyBB cBB T) = (1 / 3) * energyBB cBB T) ∧
    (∀ κ ε χ_star : ℝ, 0 < κ → 0 < ε → 0 < χ_star →
      (∀ χ : ℝ, 0 < χ →
        HasDerivAt (dilatonPot κ ε χ_star) (4 * κ * χ ^ 3 * ((χ / χ_star) ^ ε - 1)) χ) ∧
      HasDerivAt (fun x : ℝ => 4 * κ * x ^ 3 * ((x / χ_star) ^ ε - 1))
        (4 * κ * ε * χ_star ^ 2) χ_star ∧
      0 < 4 * κ * ε * χ_star ^ 2 ∧
      dilatonPot κ ε χ_star χ_star = -(vacDepth κ ε χ_star) ∧
      0 < vacDepth κ ε χ_star ∧
      (∀ χ : ℝ, 0 < χ → χ ≠ χ_star → -(vacDepth κ ε χ_star) < dilatonPot κ ε χ_star χ)) ∧
    (∀ cBB κ ε χ_star : ℝ, 0 < cBB → 0 < κ → 0 < ε → 0 < χ_star →
      0 < critTemp cBB κ ε χ_star ∧
      (critTemp cBB κ ε χ_star) ^ 4 = vacDepth κ ε χ_star / cBB ∧
      freeEnergyBB cBB (critTemp cBB κ ε χ_star) = -(vacDepth κ ε χ_star) ∧
      (∀ T : ℝ, 0 < T →
        (T < critTemp cBB κ ε χ_star ↔ -(vacDepth κ ε χ_star) < freeEnergyBB cBB T) ∧
        (critTemp cBB κ ε χ_star < T ↔ freeEnergyBB cBB T < -(vacDepth κ ε χ_star))) ∧
      0 < entropyBB cBB (critTemp cBB κ ε χ_star) ∧
      critTemp cBB κ ε χ_star * entropyBB cBB (critTemp cBB κ ε χ_star) =
        4 * vacDepth κ ε χ_star) ∧
    (∀ cBB κ ε χ_star T_n cSM : ℝ,
      0 < cBB → 0 < κ → 0 < ε → 0 < χ_star → 0 < T_n → 0 < cSM →
      alphaPT cBB (vacDepth κ ε χ_star) T_n =
        (1 / 3) * (critTemp cBB κ ε χ_star / T_n) ^ 4 ∧
      alphaPT cBB (vacDepth κ ε χ_star) (critTemp cBB κ ε χ_star) = 1 / 3 ∧
      alphaPT cBB (vacDepth κ ε χ_star) (critTemp cBB κ ε χ_star / 10) = 10000 / 3 ∧
      (3333 : ℝ) < alphaPT cBB (vacDepth κ ε χ_star) (critTemp cBB κ ε χ_star / 10) ∧
      (vacDepth κ ε χ_star / cSM) ^ ((1 : ℝ) / 4) <
        reheatTemp cSM cBB (vacDepth κ ε χ_star) T_n) := by
  refine ⟨freeEnergyBB_thermodynamics, ?_, ?_, ?_⟩
  · intro κ ε χ_star hκ hε hstar
    obtain ⟨hval, hvac_pos, huniq⟩ := dilatonPot_unique_global_min hκ hε hstar
    exact ⟨fun _ hχ => dilatonPot_hasDerivAt hε hstar hχ,
      dilatonPot_secondDeriv_at_star hstar, by positivity, hval, hvac_pos, huniq⟩
  · intro cBB κ ε χ_star hcBB hκ hε hstar
    obtain ⟨hTc_pos, hTc4⟩ := critTemp_pow_four hcBB hκ hε hstar
    obtain ⟨hF_eq, hdich, hs_pos, hlat⟩ := hawking_page_phase_dichotomy hcBB hκ hε hstar
    exact ⟨hTc_pos, hTc4, hF_eq, hdich, hs_pos, hlat⟩
  · intro cBB κ ε χ_star T_n cSM hcBB hκ hε hstar hTn hcSM
    exact supercooling_and_reheating_bounds hcBB hκ hε hstar hTn hcSM

end Ads5HawkingPageDilatonSupercooling

/-! ## Part 2 — Exact `O(3)` Thermal & `O(4)` Quantum Bounce Saddle-Point Barriers, Thermal-to-Quantum Crossover & Creminelli–Nicolis–Rattazzi Eternal-Inflation Boundary -/

section ThinWallBounceAndCnrBoundary

/-- Exact thin-wall `O(3)` thermal-nucleation Euclidean action `S_3(R) = 4 π σ R² - (4 π / 3) ΔV R³`. -/
def bounceO3 (σ dV R : ℝ) : ℝ :=
  4 * Real.pi * σ * R ^ 2 - (4 * Real.pi / 3) * dV * R ^ 3

/-- Exact `O(3)` critical bubble radius `R_{c3} = 2 σ / ΔV`. -/
def critRadiusO3 (σ dV : ℝ) : ℝ := 2 * σ / dV

/-- Exact `O(3)` saddle-point bounce barrier `S_3^* = 16 π σ³ / (3 ΔV²)`. -/
def bounceO3Star (σ dV : ℝ) : ℝ := 16 * Real.pi * σ ^ 3 / (3 * dV ^ 2)

/-- Exact thin-wall `O(4)` quantum-tunneling Euclidean action
`S_4(R) = 2 π² σ R³ - (π² / 2) ΔV R⁴`. -/
def bounceO4 (σ dV R : ℝ) : ℝ :=
  2 * Real.pi ^ 2 * σ * R ^ 3 - (Real.pi ^ 2 / 2) * dV * R ^ 4

/-- Exact `O(4)` critical bubble radius `R_{c4} = 3 σ / ΔV`. -/
def critRadiusO4 (σ dV : ℝ) : ℝ := 3 * σ / dV

/-- Exact `O(4)` saddle-point bounce barrier `S_4^* = 27 π² σ⁴ / (2 ΔV³)`. -/
def bounceO4Star (σ dV : ℝ) : ℝ := 27 * Real.pi ^ 2 * σ ^ 4 / (2 * dV ^ 3)

/-- Exact Creminelli–Nicolis–Rattazzi large-`N` holographic bounce action scaling
`S_CNR = c_B N² / ε`. -/
def cnrBounceAction (N cB ε : ℝ) : ℝ := cB * N ^ 2 / ε

lemma bounceO3_saddle_and_unique_max {σ dV : ℝ} (hσ : 0 < σ) (hdV : 0 < dV) :
    (∀ R : ℝ, HasDerivAt (bounceO3 σ dV) (4 * Real.pi * R * (2 * σ - dV * R)) R) ∧
    (∀ R : ℝ, HasDerivAt (fun r : ℝ => 4 * Real.pi * r * (2 * σ - dV * r))
      (8 * Real.pi * (σ - dV * R)) R) ∧
    0 < critRadiusO3 σ dV ∧
    deriv (bounceO3 σ dV) (critRadiusO3 σ dV) = 0 ∧
    8 * Real.pi * (σ - dV * critRadiusO3 σ dV) = -(8 * Real.pi * σ) ∧
    -(8 * Real.pi * σ) < 0 ∧
    bounceO3 σ dV (critRadiusO3 σ dV) = bounceO3Star σ dV ∧
    0 < bounceO3Star σ dV ∧
    (∀ R : ℝ, 0 < R → R ≠ critRadiusO3 σ dV → bounceO3 σ dV R < bounceO3Star σ dV) := by
  have hderiv1 : ∀ R : ℝ, HasDerivAt (bounceO3 σ dV) (4 * Real.pi * R * (2 * σ - dV * R)) R := by
    intro R
    have h1 : HasDerivAt (fun r : ℝ => 4 * Real.pi * σ * r ^ 2)
        (4 * Real.pi * σ * (2 * R)) R := by
      simpa using (hasDerivAt_pow 2 R).const_mul (4 * Real.pi * σ)
    have h2 : HasDerivAt (fun r : ℝ => (4 * Real.pi / 3) * dV * r ^ 3)
        ((4 * Real.pi / 3) * dV * (3 * R ^ 2)) R := by
      simpa using (hasDerivAt_pow 3 R).const_mul ((4 * Real.pi / 3) * dV)
    have hsub := h1.fun_sub h2
    have hfun : (fun r : ℝ => 4 * Real.pi * σ * r ^ 2 - (4 * Real.pi / 3) * dV * r ^ 3) =
        bounceO3 σ dV := by
      funext r; rfl
    rw [hfun] at hsub
    convert hsub using 1
    ring
  have hderiv2 : ∀ R : ℝ, HasDerivAt (fun r : ℝ => 4 * Real.pi * r * (2 * σ - dV * r))
      (8 * Real.pi * (σ - dV * R)) R := by
    intro R
    have h1 : HasDerivAt (fun r : ℝ => 4 * Real.pi * r) (4 * Real.pi) R := by
      simpa using (hasDerivAt_id R).const_mul (4 * Real.pi)
    have h2 : HasDerivAt (fun r : ℝ => 2 * σ - dV * r) (-dV) R := by
      have hm : HasDerivAt (fun r : ℝ => dV * r) dV R := by
        simpa using (hasDerivAt_id R).const_mul dV
      convert (hasDerivAt_const R (2 * σ)).sub hm using 1
      ring
    convert h1.mul h2 using 1
    ring
  have hRc_pos : 0 < critRadiusO3 σ dV := by
    unfold critRadiusO3; positivity
  have hstat : deriv (bounceO3 σ dV) (critRadiusO3 σ dV) = 0 := by
    rw [(hderiv1 (critRadiusO3 σ dV)).deriv]
    unfold critRadiusO3
    field_simp [hdV.ne']
    ring
  have hcurv_eq : 8 * Real.pi * (σ - dV * critRadiusO3 σ dV) = -(8 * Real.pi * σ) := by
    unfold critRadiusO3
    field_simp [hdV.ne']
    ring
  have hcurv_neg : -(8 * Real.pi * σ) < 0 := by
    have : 0 < 8 * Real.pi * σ := by positivity
    linarith
  have hval : bounceO3 σ dV (critRadiusO3 σ dV) = bounceO3Star σ dV := by
    unfold bounceO3 critRadiusO3 bounceO3Star
    field_simp [hdV.ne']
    ring
  have hstar_pos : 0 < bounceO3Star σ dV := by
    unfold bounceO3Star
    positivity
  have huniq : ∀ R : ℝ, 0 < R → R ≠ critRadiusO3 σ dV → bounceO3 σ dV R < bounceO3Star σ dV := by
    intro R hR hne
    have hdiff : bounceO3Star σ dV - bounceO3 σ dV R =
        (4 * Real.pi / (3 * dV ^ 2)) * (dV * R - 2 * σ) ^ 2 * (dV * R + σ) := by
      unfold bounceO3Star bounceO3
      field_simp [hdV.ne']
      ring
    have hne_fac : dV * R - 2 * σ ≠ 0 := by
      intro h0
      apply hne
      unfold critRadiusO3
      rw [eq_div_iff hdV.ne']
      linarith
    have hpos_diff : 0 < (4 * Real.pi / (3 * dV ^ 2)) * (dV * R - 2 * σ) ^ 2 * (dV * R + σ) := by
      have h1 : 0 < 4 * Real.pi / (3 * dV ^ 2) := by positivity
      have h2 : 0 < (dV * R - 2 * σ) ^ 2 := sq_pos_of_ne_zero hne_fac
      have h3 : 0 < dV * R + σ := by positivity
      positivity
    linarith
  exact ⟨hderiv1, hderiv2, hRc_pos, hstat, hcurv_eq, hcurv_neg, hval, hstar_pos, huniq⟩

lemma bounceO4_saddle_and_unique_max {σ dV : ℝ} (hσ : 0 < σ) (hdV : 0 < dV) :
    (∀ R : ℝ, HasDerivAt (bounceO4 σ dV) (2 * Real.pi ^ 2 * R ^ 2 * (3 * σ - dV * R)) R) ∧
    (∀ R : ℝ, HasDerivAt (fun r : ℝ => 2 * Real.pi ^ 2 * r ^ 2 * (3 * σ - dV * r))
      (6 * Real.pi ^ 2 * R * (2 * σ - dV * R)) R) ∧
    0 < critRadiusO4 σ dV ∧
    deriv (bounceO4 σ dV) (critRadiusO4 σ dV) = 0 ∧
    6 * Real.pi ^ 2 * critRadiusO4 σ dV * (2 * σ - dV * critRadiusO4 σ dV) =
      -(6 * Real.pi ^ 2 * σ * critRadiusO4 σ dV) ∧
    -(6 * Real.pi ^ 2 * σ * critRadiusO4 σ dV) < 0 ∧
    bounceO4 σ dV (critRadiusO4 σ dV) = bounceO4Star σ dV ∧
    0 < bounceO4Star σ dV ∧
    (∀ R : ℝ, 0 < R → R ≠ critRadiusO4 σ dV → bounceO4 σ dV R < bounceO4Star σ dV) := by
  have hderiv1 : ∀ R : ℝ,
      HasDerivAt (bounceO4 σ dV) (2 * Real.pi ^ 2 * R ^ 2 * (3 * σ - dV * R)) R := by
    intro R
    have h1 : HasDerivAt (fun r : ℝ => 2 * Real.pi ^ 2 * σ * r ^ 3)
        (2 * Real.pi ^ 2 * σ * (3 * R ^ 2)) R := by
      simpa using (hasDerivAt_pow 3 R).const_mul (2 * Real.pi ^ 2 * σ)
    have h2 : HasDerivAt (fun r : ℝ => (Real.pi ^ 2 / 2) * dV * r ^ 4)
        ((Real.pi ^ 2 / 2) * dV * (4 * R ^ 3)) R := by
      simpa using (hasDerivAt_pow 4 R).const_mul ((Real.pi ^ 2 / 2) * dV)
    have hsub := h1.fun_sub h2
    have hfun : (fun r : ℝ => 2 * Real.pi ^ 2 * σ * r ^ 3 - (Real.pi ^ 2 / 2) * dV * r ^ 4) =
        bounceO4 σ dV := by
      funext r; rfl
    rw [hfun] at hsub
    convert hsub using 1
    ring
  have hderiv2 : ∀ R : ℝ,
      HasDerivAt (fun r : ℝ => 2 * Real.pi ^ 2 * r ^ 2 * (3 * σ - dV * r))
        (6 * Real.pi ^ 2 * R * (2 * σ - dV * R)) R := by
    intro R
    have h1 : HasDerivAt (fun r : ℝ => 2 * Real.pi ^ 2 * r ^ 2)
        (4 * Real.pi ^ 2 * R) R := by
      convert (hasDerivAt_pow 2 R).const_mul (2 * Real.pi ^ 2) using 1
      ring
    have h2 : HasDerivAt (fun r : ℝ => 3 * σ - dV * r) (-dV) R := by
      have hm : HasDerivAt (fun r : ℝ => dV * r) dV R := by
        simpa using (hasDerivAt_id R).const_mul dV
      convert (hasDerivAt_const R (3 * σ)).sub hm using 1
      ring
    convert h1.mul h2 using 1
    ring
  have hRc_pos : 0 < critRadiusO4 σ dV := by
    unfold critRadiusO4; positivity
  have hstat : deriv (bounceO4 σ dV) (critRadiusO4 σ dV) = 0 := by
    rw [(hderiv1 (critRadiusO4 σ dV)).deriv]
    unfold critRadiusO4
    field_simp [hdV.ne']
    ring
  have hcurv_eq : 6 * Real.pi ^ 2 * critRadiusO4 σ dV * (2 * σ - dV * critRadiusO4 σ dV) =
      -(6 * Real.pi ^ 2 * σ * critRadiusO4 σ dV) := by
    unfold critRadiusO4
    field_simp [hdV.ne']
    ring
  have hcurv_neg : -(6 * Real.pi ^ 2 * σ * critRadiusO4 σ dV) < 0 := by
    have : 0 < 6 * Real.pi ^ 2 * σ * critRadiusO4 σ dV := by positivity
    linarith
  have hval : bounceO4 σ dV (critRadiusO4 σ dV) = bounceO4Star σ dV := by
    unfold bounceO4 critRadiusO4 bounceO4Star
    field_simp [hdV.ne']
    ring
  have hstar_pos : 0 < bounceO4Star σ dV := by
    unfold bounceO4Star
    positivity
  have huniq : ∀ R : ℝ, 0 < R → R ≠ critRadiusO4 σ dV → bounceO4 σ dV R < bounceO4Star σ dV := by
    intro R hR hne
    have hdiff : bounceO4Star σ dV - bounceO4 σ dV R =
        (Real.pi ^ 2 / (2 * dV ^ 3)) * (dV * R - 3 * σ) ^ 2 *
          (dV ^ 2 * R ^ 2 + 2 * σ * dV * R + 3 * σ ^ 2) := by
      unfold bounceO4Star bounceO4
      field_simp [hdV.ne']
      ring
    have hne_fac : dV * R - 3 * σ ≠ 0 := by
      intro h0
      apply hne
      unfold critRadiusO4
      rw [eq_div_iff hdV.ne']
      linarith
    have hpos_diff : 0 < (Real.pi ^ 2 / (2 * dV ^ 3)) * (dV * R - 3 * σ) ^ 2 *
        (dV ^ 2 * R ^ 2 + 2 * σ * dV * R + 3 * σ ^ 2) := by
      have h1 : 0 < Real.pi ^ 2 / (2 * dV ^ 3) := by positivity
      have h2 : 0 < (dV * R - 3 * σ) ^ 2 := sq_pos_of_ne_zero hne_fac
      have h3 : 0 < dV ^ 2 * R ^ 2 + 2 * σ * dV * R + 3 * σ ^ 2 := by positivity
      positivity
    linarith
  exact ⟨hderiv1, hderiv2, hRc_pos, hstat, hcurv_eq, hcurv_neg, hval, hstar_pos, huniq⟩

lemma thermal_to_quantum_bounce_crossover {σ dV T : ℝ}
    (hσ : 0 < σ) (hdV : 0 < dV) (hT : 0 < T) :
    bounceO3Star σ dV / T < bounceO4Star σ dV ↔ 32 * dV / (81 * Real.pi * σ) < T := by
  have hS4_pos : 0 < bounceO4Star σ dV := by
    unfold bounceO4Star
    positivity
  have hratio : bounceO3Star σ dV / bounceO4Star σ dV = 32 * dV / (81 * Real.pi * σ) := by
    unfold bounceO3Star bounceO4Star
    field_simp [Real.pi_pos.ne', hσ.ne', hdV.ne']
    ring
  rw [div_lt_iff₀ hT, ← div_lt_iff₀' hS4_pos, hratio]

lemma cnr_eternal_inflation_boundary (N : ℝ) {cB ε S_crit : ℝ}
    (hcB : 0 < cB) (hε : 0 < ε) :
    (cnrBounceAction N cB ε ≤ S_crit ↔ N ^ 2 ≤ ε * S_crit / cB) ∧
    (S_crit < cnrBounceAction N cB ε ↔ ε * S_crit / cB < N ^ 2) := by
  unfold cnrBounceAction
  constructor
  · rw [div_le_iff₀ hε, le_div_iff₀ hcB]
    constructor <;> intro h <;> linarith
  · rw [lt_div_iff₀ hε, div_lt_iff₀ hcB]
    constructor <;> intro h <;> linarith

/-- **Part 2 Headline Theorem (Module 56, `.mathematics`):**
Exact `O(3)` thermal and `O(4)` quantum thin-wall bounce saddle-point barriers, thermal-to-quantum
crossover temperature, and Creminelli–Nicolis–Rattazzi large-`N` eternal-inflation boundary:
1. Exact `O(3)` 1st/2nd `HasDerivAt` derivatives, stationarity at `R_{c3} = 2 σ / ΔV > 0`, negative
   saddle-mode curvature `-(8 π σ) < 0`, positive barrier `S_3^* = 16 π σ³ / (3 ΔV²) > 0`, and
   strict unique global maximum on `(0, ∞)`;
2. Exact `O(4)` 1st/2nd `HasDerivAt` derivatives, stationarity at `R_{c4} = 3 σ / ΔV > 0`, negative
   saddle-mode curvature `-(6 π² σ R_{c4}) < 0`, positive barrier `S_4^* = 27 π² σ⁴ / (2 ΔV³) > 0`,
   and strict unique global maximum on `(0, ∞)`;
3. Exact `O(3)/T` vs. `O(4)` crossover biconditional
   `S_3^* / T < S_4^* ↔ 32 ΔV / (81 π σ) < T`;
4. Exact Creminelli–Nicolis–Rattazzi large-`N` completion / eternal-inflation boundary
   `c_B N² / ε ≤ S_crit ↔ N² ≤ ε S_crit / c_B` and
   `S_crit < c_B N² / ε ↔ ε S_crit / c_B < N²`. -/
theorem thin_wall_o3_o4_bounce_barriers_and_cnr_nucleation_boundary :
    (∀ σ dV : ℝ, 0 < σ → 0 < dV →
      (∀ R : ℝ, HasDerivAt (bounceO3 σ dV) (4 * Real.pi * R * (2 * σ - dV * R)) R) ∧
      (∀ R : ℝ, HasDerivAt (fun r : ℝ => 4 * Real.pi * r * (2 * σ - dV * r))
        (8 * Real.pi * (σ - dV * R)) R) ∧
      0 < critRadiusO3 σ dV ∧
      deriv (bounceO3 σ dV) (critRadiusO3 σ dV) = 0 ∧
      8 * Real.pi * (σ - dV * critRadiusO3 σ dV) = -(8 * Real.pi * σ) ∧
      -(8 * Real.pi * σ) < 0 ∧
      bounceO3 σ dV (critRadiusO3 σ dV) = bounceO3Star σ dV ∧
      0 < bounceO3Star σ dV ∧
      (∀ R : ℝ, 0 < R → R ≠ critRadiusO3 σ dV → bounceO3 σ dV R < bounceO3Star σ dV)) ∧
    (∀ σ dV : ℝ, 0 < σ → 0 < dV →
      (∀ R : ℝ, HasDerivAt (bounceO4 σ dV) (2 * Real.pi ^ 2 * R ^ 2 * (3 * σ - dV * R)) R) ∧
      (∀ R : ℝ, HasDerivAt (fun r : ℝ => 2 * Real.pi ^ 2 * r ^ 2 * (3 * σ - dV * r))
        (6 * Real.pi ^ 2 * R * (2 * σ - dV * R)) R) ∧
      0 < critRadiusO4 σ dV ∧
      deriv (bounceO4 σ dV) (critRadiusO4 σ dV) = 0 ∧
      6 * Real.pi ^ 2 * critRadiusO4 σ dV * (2 * σ - dV * critRadiusO4 σ dV) =
        -(6 * Real.pi ^ 2 * σ * critRadiusO4 σ dV) ∧
      -(6 * Real.pi ^ 2 * σ * critRadiusO4 σ dV) < 0 ∧
      bounceO4 σ dV (critRadiusO4 σ dV) = bounceO4Star σ dV ∧
      0 < bounceO4Star σ dV ∧
      (∀ R : ℝ, 0 < R → R ≠ critRadiusO4 σ dV → bounceO4 σ dV R < bounceO4Star σ dV)) ∧
    (∀ σ dV T : ℝ, 0 < σ → 0 < dV → 0 < T →
      (bounceO3Star σ dV / T < bounceO4Star σ dV ↔ 32 * dV / (81 * Real.pi * σ) < T)) ∧
    (∀ N cB ε S_crit : ℝ, 0 < cB → 0 < ε → 0 < S_crit →
      (cnrBounceAction N cB ε ≤ S_crit ↔ N ^ 2 ≤ ε * S_crit / cB) ∧
      (S_crit < cnrBounceAction N cB ε ↔ ε * S_crit / cB < N ^ 2)) :=
  ⟨fun _ _ hσ hdV => bounceO3_saddle_and_unique_max hσ hdV,
   fun _ _ hσ hdV => bounceO4_saddle_and_unique_max hσ hdV,
   fun _ _ _ hσ hdV hT => thermal_to_quantum_bounce_crossover hσ hdV hT,
   fun N _ _ _ hcB hε _ => cnr_eternal_inflation_boundary N hcB hε⟩

end ThinWallBounceAndCnrBoundary

/-! ## Part 3 — Exact Stochastic Gravitational-Wave Background Efficiency Saturation, Spectral-Peak Uniqueness (`S_env`) & LISA / ET / CE Frequency Scaling -/

section StochasticGwBackgroundAndDetectorBands

/-- Exact vacuum-energy conversion fraction `α / (1 + α)` entering the SGWB amplitude. -/
def vacEfficiency (α : ℝ) : ℝ := α / (1 + α)

/-- Redshifted stochastic gravitational-wave peak frequency
`f_p = c_f (β / H_*) (1 / v_w) T_rh (g_* / 100)^(1 / 6)`, using the linear `1 / v_w` Caprini
acoustic sound-wave scaling (matching nonlinear bubble-collision `v_w`-factors at fixed `v_w = 1`
with numerical constants absorbed into `c_f`). -/
def gwPeakFreq (c_f β_H v_w T_rh g_star : ℝ) : ℝ :=
  c_f * (β_H / v_w) * T_rh * (g_star / 100) ^ ((1 : ℝ) / 6)

/-- Peak stochastic gravitational-wave energy-density parameter
`Ω_GW,peak h² = A_gw (H_* / β)^p (α / (1 + α))² v_w (100 / g_*)^(1 / 3)`, absorbing the
fluid-kinetic / scalar-gradient efficiency factor `κ_v²` (or `κ_φ²`, approaching `1` for
ultra-supercooled `v_w → 1` transitions) into `A_gw`, and using the linear `v_w` Caprini acoustic
sound-wave (`p = 1`) scaling (matching nonlinear bubble-collision `p = 2` `v_w`-factors at fixed
`v_w = 1` with those numerical constants absorbed into `A_gw`). -/
def gwPeakOmega (A_gw β_H α v_w g_star : ℝ) (p : ℕ) : ℝ :=
  A_gw * (1 / β_H) ^ p * (vacEfficiency α) ^ 2 * v_w * (100 / g_star) ^ ((1 : ℝ) / 3)

/-- Exact 3-parameter smoothly broken power-law gravitational-wave spectral shape
`S_{a,b,c}(f) = (f / f_p)^a * ((a + b) / (b + a (f / f_p)^c))^((a + b) / c)`, unifying the exact
Caprini et al. (2016 eq. 17; 2020 eq. 27) acoustic sound-wave template `(a = 3, b = 4, c = 2)` and
the Huber–Konstandin / Caprini et al. (2016 eq. 11) bubble-collision envelope template
`(a = 14 / 5, b = 1, c = 19 / 5)`. -/
def gwSpectralShape (a b c f f_p : ℝ) : ℝ :=
  (f / f_p) ^ a * ((a + b) / (b + a * (f / f_p) ^ c)) ^ ((a + b) / c)

lemma vacEfficiency_properties :
    (∀ α : ℝ, 0 < α → 0 < vacEfficiency α ∧ vacEfficiency α < 1) ∧
    StrictMonoOn vacEfficiency (Set.Ioi 0) ∧
    Filter.Tendsto vacEfficiency Filter.atTop (nhds 1) ∧
    (∀ α : ℝ, 10 ≤ α → (10 / 11 : ℝ) ≤ vacEfficiency α ∧ (100 / 121 : ℝ) ≤ (vacEfficiency α) ^ 2) := by
  have hbounds : ∀ α : ℝ, 0 < α → 0 < vacEfficiency α ∧ vacEfficiency α < 1 := by
    intro α hα
    unfold vacEfficiency
    have hden : 0 < 1 + α := by linarith
    exact ⟨div_pos hα hden, (div_lt_one hden).mpr (by linarith)⟩
  have hmono : StrictMonoOn vacEfficiency (Set.Ioi 0) := by
    intro α₁ hα₁ α₂ hα₂ hlt
    rw [Set.mem_Ioi] at hα₁ hα₂
    unfold vacEfficiency
    have h1 : 0 < 1 + α₁ := by linarith
    have h2 : 0 < 1 + α₂ := by linarith
    rw [div_lt_div_iff₀ h1 h2]
    nlinarith
  have htend : Filter.Tendsto vacEfficiency Filter.atTop (nhds 1) := by
    have h1 : Filter.Tendsto (fun α : ℝ => 1 - (1 + α)⁻¹) Filter.atTop (nhds (1 - 0)) := by
      apply Filter.Tendsto.sub tendsto_const_nhds
      apply Filter.Tendsto.inv_tendsto_atTop
      exact Filter.tendsto_atTop_add_const_left Filter.atTop 1 Filter.tendsto_id
    rw [sub_zero] at h1
    refine h1.congr' ?_
    filter_upwards [Filter.eventually_gt_atTop (0 : ℝ)] with α hα
    unfold vacEfficiency
    have hden : (1 + α : ℝ) ≠ 0 := by linarith
    field_simp [hden]
    ring
  have hsat : ∀ α : ℝ, 10 ≤ α →
      (10 / 11 : ℝ) ≤ vacEfficiency α ∧ (100 / 121 : ℝ) ≤ (vacEfficiency α) ^ 2 := by
    intro α hα
    have hle : (10 / 11 : ℝ) ≤ vacEfficiency α := by
      unfold vacEfficiency
      have hden : 0 < 1 + α := by linarith
      rw [div_le_div_iff₀ (by norm_num) hden]
      linarith
    have hsq : (100 / 121 : ℝ) ≤ (vacEfficiency α) ^ 2 := by
      have h1 : ((10 / 11 : ℝ)) ^ 2 ≤ (vacEfficiency α) ^ 2 :=
        pow_le_pow_left₀ (by norm_num) hle 2
      linarith [show ((10 / 11 : ℝ)) ^ 2 = 100 / 121 by norm_num]
    exact ⟨hle, hsq⟩
  exact ⟨hbounds, hmono, htend, hsat⟩

lemma gwSpectralShape_hasDerivAt {a b c f f_p : ℝ}
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hfp : 0 < f_p) (hf : 0 < f) :
    HasDerivAt (fun x : ℝ => gwSpectralShape a b c x f_p)
      (gwSpectralShape a b c f f_p * (a * b * (1 - (f / f_p) ^ c)) /
        (f * (b + a * (f / f_p) ^ c))) f := by
  have hab : 0 < a + b := by linarith
  have hrat_pos : 0 < f / f_p := div_pos hf hfp
  have hden_pos : 0 < b + a * (f / f_p) ^ c := by
    have : 0 < (f / f_p) ^ c := Real.rpow_pos_of_pos hrat_pos _
    positivity
  have hQ_pos : 0 < (a + b) / (b + a * (f / f_p) ^ c) := div_pos hab hden_pos
  have hdiv : HasDerivAt (fun x : ℝ => x / f_p) (1 / f_p) f := by
    convert (hasDerivAt_id f).div_const f_p using 1
  have hrpow_a : HasDerivAt (fun x : ℝ => (x / f_p) ^ a)
      (a * (f / f_p) ^ (a - 1) * (1 / f_p)) f := by
    convert hdiv.rpow_const (Or.inl hrat_pos.ne') using 1
    ring
  have hrpow_c : HasDerivAt (fun x : ℝ => (x / f_p) ^ c)
      (c * (f / f_p) ^ (c - 1) * (1 / f_p)) f := by
    convert hdiv.rpow_const (Or.inl hrat_pos.ne') using 1
    ring
  have hden : HasDerivAt (fun x : ℝ => b + a * (x / f_p) ^ c)
      (a * (c * (f / f_p) ^ (c - 1) * (1 / f_p))) f := by
    convert (hasDerivAt_const f b).add (hrpow_c.const_mul a) using 1
    ring
  have hQ : HasDerivAt (fun x : ℝ => (a + b) / (b + a * (x / f_p) ^ c))
      (-((a + b) * (a * (c * (f / f_p) ^ (c - 1) * (1 / f_p))) /
        (b + a * (f / f_p) ^ c) ^ 2)) f := by
    convert (hasDerivAt_const f (a + b)).fun_div hden hden_pos.ne' using 1
    ring
  have hQpow : HasDerivAt (fun x : ℝ => ((a + b) / (b + a * (x / f_p) ^ c)) ^ ((a + b) / c))
      (((a + b) / c) * ((a + b) / (b + a * (f / f_p) ^ c)) ^ ((a + b) / c - 1) *
        (-((a + b) * (a * (c * (f / f_p) ^ (c - 1) * (1 / f_p))) /
          (b + a * (f / f_p) ^ c) ^ 2))) f := by
    convert hQ.rpow_const (Or.inl hQ_pos.ne') using 1
    ring
  have hprod := hrpow_a.fun_mul hQpow
  have hfun : (fun x : ℝ => (x / f_p) ^ a * ((a + b) / (b + a * (x / f_p) ^ c)) ^ ((a + b) / c)) =
      fun x : ℝ => gwSpectralShape a b c x f_p := by
    funext x; rfl
  rw [hfun] at hprod
  convert hprod using 1
  have hshift_a : a * (f / f_p) ^ (a - 1) * (1 / f_p) = a * ((f / f_p) ^ a / f) := by
    have hmul : (f / f_p) ^ (a - 1) * (f / f_p) = (f / f_p) ^ a := by
      conv_rhs => rw [show a = (a - 1) + 1 by ring]
      rw [Real.rpow_add hrat_pos, Real.rpow_one]
    have h1 : (f / f_p) ^ (a - 1) * (1 / f_p) = (f / f_p) ^ a / f := by
      rw [eq_div_iff hf.ne']
      calc (f / f_p) ^ (a - 1) * (1 / f_p) * f
          = (f / f_p) ^ (a - 1) * (f / f_p) := by ring
        _ = (f / f_p) ^ a := hmul
    rw [mul_assoc, h1]
  have hshift_c : c * (f / f_p) ^ (c - 1) * (1 / f_p) = c * ((f / f_p) ^ c / f) := by
    have hmul : (f / f_p) ^ (c - 1) * (f / f_p) = (f / f_p) ^ c := by
      conv_rhs => rw [show c = (c - 1) + 1 by ring]
      rw [Real.rpow_add hrat_pos, Real.rpow_one]
    have h1 : (f / f_p) ^ (c - 1) * (1 / f_p) = (f / f_p) ^ c / f := by
      rw [eq_div_iff hf.ne']
      calc (f / f_p) ^ (c - 1) * (1 / f_p) * f
          = (f / f_p) ^ (c - 1) * (f / f_p) := by ring
        _ = (f / f_p) ^ c := hmul
    rw [mul_assoc, h1]
  have hshift_Q : ((a + b) / (b + a * (f / f_p) ^ c)) ^ ((a + b) / c - 1) =
      ((a + b) / (b + a * (f / f_p) ^ c)) ^ ((a + b) / c) *
        ((b + a * (f / f_p) ^ c) / (a + b)) := by
    have hmul : ((a + b) / (b + a * (f / f_p) ^ c)) ^ ((a + b) / c - 1) *
        ((a + b) / (b + a * (f / f_p) ^ c)) =
        ((a + b) / (b + a * (f / f_p) ^ c)) ^ ((a + b) / c) := by
      conv_rhs => rw [show (a + b) / c = ((a + b) / c - 1) + 1 by ring]
      rw [Real.rpow_add hQ_pos, Real.rpow_one]
    calc ((a + b) / (b + a * (f / f_p) ^ c)) ^ ((a + b) / c - 1)
        = ((a + b) / (b + a * (f / f_p) ^ c)) ^ ((a + b) / c - 1) *
            ((a + b) / (b + a * (f / f_p) ^ c)) *
            ((b + a * (f / f_p) ^ c) / (a + b)) := by
              field_simp [hab.ne', hden_pos.ne']
      _ = ((a + b) / (b + a * (f / f_p) ^ c)) ^ ((a + b) / c) *
            ((b + a * (f / f_p) ^ c) / (a + b)) := by rw [hmul]
  rw [hshift_a, hshift_c, hshift_Q]
  unfold gwSpectralShape
  field_simp [hf.ne', hc.ne', hab.ne', hden_pos.ne']
  ring

lemma gwSpectralShape_unique_peak {a b c f_p : ℝ}
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hfp : 0 < f_p) :
    gwSpectralShape a b c f_p f_p = 1 ∧
    (∀ f : ℝ, 0 < f → 0 < gwSpectralShape a b c f f_p) ∧
    (∀ f : ℝ, 0 < f →
      HasDerivAt (fun x : ℝ => gwSpectralShape a b c x f_p)
        (gwSpectralShape a b c f f_p * (a * b * (1 - (f / f_p) ^ c)) /
          (f * (b + a * (f / f_p) ^ c))) f) ∧
    (∀ f : ℝ, 0 < f → f ≠ f_p → gwSpectralShape a b c f f_p < 1) := by
  have hab : 0 < a + b := by linarith
  have hpeak : gwSpectralShape a b c f_p f_p = 1 := by
    unfold gwSpectralShape
    rw [div_self hfp.ne', Real.one_rpow, Real.one_rpow]
    have hq : (a + b) / (b + a * 1) = 1 := by
      field_simp [hab.ne']
      ring
    rw [hq, Real.one_rpow, one_mul]
  have hpos : ∀ f : ℝ, 0 < f → 0 < gwSpectralShape a b c f f_p := by
    intro f hf
    unfold gwSpectralShape
    have hrat_pos : 0 < f / f_p := div_pos hf hfp
    have h1 : 0 < (f / f_p) ^ a := Real.rpow_pos_of_pos hrat_pos _
    have hden_pos : 0 < b + a * (f / f_p) ^ c := by
      have : 0 < (f / f_p) ^ c := Real.rpow_pos_of_pos hrat_pos _
      positivity
    have h2 : 0 < ((a + b) / (b + a * (f / f_p) ^ c)) ^ ((a + b) / c) :=
      Real.rpow_pos_of_pos (div_pos hab hden_pos) _
    exact mul_pos h1 h2
  have hderiv : ∀ f : ℝ, 0 < f →
      HasDerivAt (fun x : ℝ => gwSpectralShape a b c x f_p)
        (gwSpectralShape a b c f f_p * (a * b * (1 - (f / f_p) ^ c)) /
          (f * (b + a * (f / f_p) ^ c))) f :=
    fun _ hf => gwSpectralShape_hasDerivAt ha hb hc hfp hf
  have hcont : ∀ x : ℝ, 0 < x → ContinuousAt (fun t : ℝ => gwSpectralShape a b c t f_p) x :=
    fun x hx => (hderiv x hx).continuousAt
  have hmono : StrictMonoOn (fun t : ℝ => gwSpectralShape a b c t f_p) (Set.Ioc 0 f_p) := by
    apply strictMonoOn_of_deriv_pos (convex_Ioc 0 f_p)
    · exact fun x hx => (hcont x hx.1).continuousWithinAt
    · intro x hx
      rw [interior_Ioc] at hx
      have hx_pos : 0 < x := hx.1
      rw [(hderiv x hx_pos).deriv]
      have hrat_pos : 0 < x / f_p := div_pos hx_pos hfp
      have hrat_lt1 : x / f_p < 1 := (div_lt_one hfp).mpr hx.2
      have hrpow_lt1 : (x / f_p) ^ c < 1 := Real.rpow_lt_one hrat_pos.le hrat_lt1 hc
      have hS_pos : 0 < gwSpectralShape a b c x f_p := hpos x hx_pos
      have hpc : 0 < (x / f_p) ^ c := Real.rpow_pos_of_pos hrat_pos _
      have hnum : 0 < gwSpectralShape a b c x f_p * (a * b * (1 - (x / f_p) ^ c)) := by
        have h1m : 0 < 1 - (x / f_p) ^ c := by linarith
        positivity
      have hden : 0 < x * (b + a * (x / f_p) ^ c) := by positivity
      exact div_pos hnum hden
  have hanti : StrictAntiOn (fun t : ℝ => gwSpectralShape a b c t f_p) (Set.Ici f_p) := by
    apply strictAntiOn_of_deriv_neg (convex_Ici f_p)
    · exact fun x hx => (hcont x (lt_of_lt_of_le hfp hx)).continuousWithinAt
    · intro x hx
      rw [interior_Ici] at hx
      have hx_pos : 0 < x := lt_trans hfp hx
      rw [(hderiv x hx_pos).deriv]
      have hrat_pos : 0 < x / f_p := div_pos hx_pos hfp
      have hrat_gt1 : 1 < x / f_p := (one_lt_div hfp).mpr hx
      have hrpow_gt1 : 1 < (x / f_p) ^ c := Real.one_lt_rpow hrat_gt1 hc
      have hS_pos : 0 < gwSpectralShape a b c x f_p := hpos x hx_pos
      have hpc : 0 < (x / f_p) ^ c := Real.rpow_pos_of_pos hrat_pos _
      have hnum : gwSpectralShape a b c x f_p * (a * b * (1 - (x / f_p) ^ c)) < 0 := by
        have hpre : 0 < gwSpectralShape a b c x f_p * (a * b) := by positivity
        nlinarith
      have hden : 0 < x * (b + a * (x / f_p) ^ c) := by positivity
      exact div_neg_of_neg_of_pos hnum hden
  refine ⟨hpeak, hpos, hderiv, ?_⟩
  intro f hf hne
  rw [← hpeak]
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · exact hmono ⟨hf, hlt.le⟩ ⟨hfp, le_rfl⟩ hlt
  · exact hanti Set.self_mem_Ici (Set.mem_Ici.mpr hgt.le) hgt

lemma gwSpectralShape_caprini_specializations (f f_p : ℝ) :
    gwSpectralShape 3 4 2 f f_p =
      (f / f_p) ^ 3 * (7 / (4 + 3 * (f / f_p) ^ 2)) ^ ((7 : ℝ) / 2) ∧
    gwSpectralShape (14 / 5) 1 (19 / 5) f f_p =
      (19 / 5) * (f / f_p) ^ ((14 : ℝ) / 5) /
        (1 + (14 / 5) * (f / f_p) ^ ((19 : ℝ) / 5)) := by
  constructor
  · unfold gwSpectralShape
    have h3 : (f / f_p) ^ (3 : ℝ) = (f / f_p) ^ (3 : ℕ) := by simp
    have h2 : (f / f_p) ^ (2 : ℝ) = (f / f_p) ^ (2 : ℕ) := by simp
    rw [h3, h2]
    norm_num
  · unfold gwSpectralShape
    have hsum : (14 / 5 : ℝ) + 1 = 19 / 5 := by norm_num
    have hexp : ((14 / 5 : ℝ) + 1) / (19 / 5) = 1 := by norm_num
    rw [hexp, Real.rpow_one, hsum]
    ring

lemma gw_beta_scaling_and_detector_bands :
    (∀ A_gw α v_w g_star : ℝ, ∀ p : ℕ,
      0 < A_gw → 0 < α → 0 < v_w → 0 < g_star → 1 ≤ p →
      StrictAntiOn (fun β_H : ℝ => gwPeakOmega A_gw β_H α v_w g_star p) (Set.Ioi 0)) ∧
    (∀ c_f v_w T_rh g_star : ℝ,
      0 < c_f → 0 < v_w → 0 < T_rh → 0 < g_star →
      StrictMonoOn (fun β_H : ℝ => gwPeakFreq c_f β_H v_w T_rh g_star) (Set.Ioi 0)) ∧
    (gwPeakFreq (19 / 100000000) 10 1 1000 100 = 19 / 10000 ∧
      (1 / 10000 : ℝ) < gwPeakFreq (19 / 100000000) 10 1 1000 100 ∧
      gwPeakFreq (19 / 100000000) 10 1 1000 100 < 1 / 10) ∧
    (gwPeakFreq (19 / 100000000) 10 1 5000 100 = 19 / 2000 ∧
      (1 / 1000 : ℝ) < gwPeakFreq (19 / 100000000) 10 1 5000 100 ∧
      gwPeakFreq (19 / 100000000) 10 1 5000 100 < 1 / 10) ∧
    (gwPeakFreq (19 / 100000000) 50 1 10000 100 = 19 / 200 ∧
      (1 / 100 : ℝ) < gwPeakFreq (19 / 100000000) 50 1 10000 100 ∧
      gwPeakFreq (19 / 100000000) 50 1 10000 100 < 1) ∧
    (gwPeakFreq (19 / 100000000) 1000 1 10000 100 = 19 / 10 ∧
      (1 : ℝ) < gwPeakFreq (19 / 100000000) 1000 1 10000 100 ∧
      gwPeakFreq (19 / 100000000) 1000 1 10000 100 < 100) := by
  have hanti : ∀ A_gw α v_w g_star : ℝ, ∀ p : ℕ,
      0 < A_gw → 0 < α → 0 < v_w → 0 < g_star → 1 ≤ p →
      StrictAntiOn (fun β_H : ℝ => gwPeakOmega A_gw β_H α v_w g_star p) (Set.Ioi 0) := by
    intro A_gw α v_w g_star p hA hα hvw hg hp β₁ hβ₁ β₂ hβ₂ hlt
    rw [Set.mem_Ioi] at hβ₁ hβ₂
    unfold gwPeakOmega
    have hinv : 1 / β₂ < 1 / β₁ := one_div_lt_one_div_of_lt hβ₁ hlt
    have hpow : (1 / β₂) ^ p < (1 / β₁) ^ p :=
      pow_lt_pow_left₀ hinv (one_div_nonneg.mpr hβ₂.le) (by omega)
    have heff : 0 < vacEfficiency α := (vacEfficiency_properties.1 α hα).1
    have hg_pow : 0 < (100 / g_star) ^ ((1 : ℝ) / 3) :=
      Real.rpow_pos_of_pos (div_pos (by norm_num) hg) _
    have hstep1 : A_gw * (1 / β₂) ^ p < A_gw * (1 / β₁) ^ p :=
      mul_lt_mul_of_pos_left hpow hA
    have hstep2 : A_gw * (1 / β₂) ^ p * (vacEfficiency α) ^ 2 <
        A_gw * (1 / β₁) ^ p * (vacEfficiency α) ^ 2 :=
      mul_lt_mul_of_pos_right hstep1 (sq_pos_of_pos heff)
    have hstep3 : A_gw * (1 / β₂) ^ p * (vacEfficiency α) ^ 2 * v_w <
        A_gw * (1 / β₁) ^ p * (vacEfficiency α) ^ 2 * v_w :=
      mul_lt_mul_of_pos_right hstep2 hvw
    exact mul_lt_mul_of_pos_right hstep3 hg_pow
  have hmono : ∀ c_f v_w T_rh g_star : ℝ,
      0 < c_f → 0 < v_w → 0 < T_rh → 0 < g_star →
      StrictMonoOn (fun β_H : ℝ => gwPeakFreq c_f β_H v_w T_rh g_star) (Set.Ioi 0) := by
    intro c_f v_w T_rh g_star hcf hvw hT hg β₁ _ β₂ _ hlt
    unfold gwPeakFreq
    have hg_pow : 0 < (g_star / 100) ^ ((1 : ℝ) / 6) :=
      Real.rpow_pos_of_pos (div_pos hg (by norm_num)) _
    have h1 : c_f * (β₁ / v_w) < c_f * (β₂ / v_w) :=
      mul_lt_mul_of_pos_left (div_lt_div_of_pos_right hlt hvw) hcf
    have h2 : c_f * (β₁ / v_w) * T_rh < c_f * (β₂ / v_w) * T_rh :=
      mul_lt_mul_of_pos_right h1 hT
    exact mul_lt_mul_of_pos_right h2 hg_pow
  have hband1 : gwPeakFreq (19 / 100000000) 10 1 1000 100 = 19 / 10000 := by
    unfold gwPeakFreq
    norm_num
  have hband2 : gwPeakFreq (19 / 100000000) 10 1 5000 100 = 19 / 2000 := by
    unfold gwPeakFreq
    norm_num
  have hband3 : gwPeakFreq (19 / 100000000) 50 1 10000 100 = 19 / 200 := by
    unfold gwPeakFreq
    norm_num
  have hband4 : gwPeakFreq (19 / 100000000) 1000 1 10000 100 = 19 / 10 := by
    unfold gwPeakFreq
    norm_num
  refine ⟨hanti, hmono, ⟨hband1, by linarith, by linarith⟩,
    ⟨hband2, by linarith, by linarith⟩, ⟨hband3, by linarith, by linarith⟩,
    ⟨hband4, by linarith, by linarith⟩⟩

/-- **Part 3 Headline Theorem (Module 56, `.mathematics`):**
Exact stochastic gravitational-wave background efficiency saturation, 3-parameter smoothly broken
power-law spectral peak uniqueness (`S_{a,b,c}`), exact Caprini specializations, and
slow-transition detector-band scaling:
1. Exact vacuum-efficiency saturation: `0 < vacEfficiency α < 1`, `StrictMonoOn` on `(0, ∞)`,
   `Tendsto vacEfficiency atTop (nhds 1)`, and `α ≥ 10 → 10 / 11 ≤ vacEfficiency α ∧ 100 / 121 ≤ (vacEfficiency α)²`;
2. Exact 3-parameter smoothly broken power-law GW spectral template uniqueness for all
   `a, b, c, f_p > 0`: `gwSpectralShape a b c f_p f_p = 1`, strict positivity on `(0, ∞)`, exact
   `HasDerivAt`, strict unique global maximum on `(0, ∞)` at `f = f_p`, plus exact specializations
   to the Caprini et al. (2016 eq. 17; 2020 eq. 27) acoustic sound-wave template `(3, 4, 2)` and
   the Huber–Konstandin / Caprini et al. (2016 eq. 11) bubble-collision envelope template
   `(14 / 5, 1, 19 / 5)`;
3. Exact slow-transition loudness (`StrictAntiOn` of `gwPeakOmega` in `β_H` for `p ≥ 1`, absorbing
   `κ_v²` / `κ_φ²` into `A_gw` under linear acoustic `v_w` scaling) and frequency monotonicity
   (`StrictMonoOn` of `gwPeakFreq` in `β_H`);
4. Concrete Witness-B frequency-band certificate at exact Caprini et al. (2016 eq. 19) acoustic
   redshifting constant `c_f = 19 / 100000000` (`1.9 × 10⁻⁷ Hz / GeV`), `v_w = 1`, `g_star = 100`:
   - Core **LISA** (`T_rh = 1000, β_H = 10`) → `19 / 10000 = 1.9 mHz ∈ (1 / 10000, 1 / 10)` Hz,
   - Upper **LISA / DECIGO** bridge (`T_rh = 5000, β_H = 10`) → `19 / 2000 = 9.5 mHz ∈ (1 / 1000, 1 / 10)` Hz
     and (`T_rh = 10000, β_H = 50`) → `19 / 200 = 95 mHz ∈ (1 / 100, 1)` Hz,
   - **ET / CE** (`T_rh = 10000, β_H = 1000`) → `19 / 10 = 1.9 Hz ∈ (1, 100)` Hz. -/
theorem stochastic_gw_efficiency_spectral_peak_and_detector_bands :
    ((∀ α : ℝ, 0 < α → 0 < vacEfficiency α ∧ vacEfficiency α < 1) ∧
      StrictMonoOn vacEfficiency (Set.Ioi 0) ∧
      Filter.Tendsto vacEfficiency Filter.atTop (nhds 1) ∧
      (∀ α : ℝ, 10 ≤ α → (10 / 11 : ℝ) ≤ vacEfficiency α ∧ (100 / 121 : ℝ) ≤ (vacEfficiency α) ^ 2)) ∧
    (∀ a b c f_p : ℝ, 0 < a → 0 < b → 0 < c → 0 < f_p →
      gwSpectralShape a b c f_p f_p = 1 ∧
      (∀ f : ℝ, 0 < f → 0 < gwSpectralShape a b c f f_p) ∧
      (∀ f : ℝ, 0 < f →
        HasDerivAt (fun x : ℝ => gwSpectralShape a b c x f_p)
          (gwSpectralShape a b c f f_p * (a * b * (1 - (f / f_p) ^ c)) /
            (f * (b + a * (f / f_p) ^ c))) f) ∧
      (∀ f : ℝ, 0 < f → f ≠ f_p → gwSpectralShape a b c f f_p < 1)) ∧
    (∀ f f_p : ℝ,
      gwSpectralShape 3 4 2 f f_p =
        (f / f_p) ^ 3 * (7 / (4 + 3 * (f / f_p) ^ 2)) ^ ((7 : ℝ) / 2) ∧
      gwSpectralShape (14 / 5) 1 (19 / 5) f f_p =
        (19 / 5) * (f / f_p) ^ ((14 : ℝ) / 5) /
          (1 + (14 / 5) * (f / f_p) ^ ((19 : ℝ) / 5))) ∧
    (∀ A_gw α v_w g_star : ℝ, ∀ p : ℕ,
      0 < A_gw → 0 < α → 0 < v_w → 0 < g_star → 1 ≤ p →
      StrictAntiOn (fun β_H : ℝ => gwPeakOmega A_gw β_H α v_w g_star p) (Set.Ioi 0)) ∧
    (∀ c_f v_w T_rh g_star : ℝ,
      0 < c_f → 0 < v_w → 0 < T_rh → 0 < g_star →
      StrictMonoOn (fun β_H : ℝ => gwPeakFreq c_f β_H v_w T_rh g_star) (Set.Ioi 0)) ∧
    (gwPeakFreq (19 / 100000000) 10 1 1000 100 = 19 / 10000 ∧
      (1 / 10000 : ℝ) < gwPeakFreq (19 / 100000000) 10 1 1000 100 ∧
      gwPeakFreq (19 / 100000000) 10 1 1000 100 < 1 / 10) ∧
    (gwPeakFreq (19 / 100000000) 10 1 5000 100 = 19 / 2000 ∧
      (1 / 1000 : ℝ) < gwPeakFreq (19 / 100000000) 10 1 5000 100 ∧
      gwPeakFreq (19 / 100000000) 10 1 5000 100 < 1 / 10) ∧
    (gwPeakFreq (19 / 100000000) 50 1 10000 100 = 19 / 200 ∧
      (1 / 100 : ℝ) < gwPeakFreq (19 / 100000000) 50 1 10000 100 ∧
      gwPeakFreq (19 / 100000000) 50 1 10000 100 < 1) ∧
    (gwPeakFreq (19 / 100000000) 1000 1 10000 100 = 19 / 10 ∧
      (1 : ℝ) < gwPeakFreq (19 / 100000000) 1000 1 10000 100 ∧
      gwPeakFreq (19 / 100000000) 1000 1 10000 100 < 100) :=
  ⟨vacEfficiency_properties,
   fun _ _ _ _ ha hb hc hfp => gwSpectralShape_unique_peak ha hb hc hfp,
   gwSpectralShape_caprini_specializations,
   gw_beta_scaling_and_detector_bands.1,
   gw_beta_scaling_and_detector_bands.2.1,
   gw_beta_scaling_and_detector_bands.2.2.1,
   gw_beta_scaling_and_detector_bands.2.2.2.1,
   gw_beta_scaling_and_detector_bands.2.2.2.2.1,
   gw_beta_scaling_and_detector_bands.2.2.2.2.2⟩

end StochasticGwBackgroundAndDetectorBands

/-! ## Part 4 — Rooted `Spine.clr` & `Coherence Capital` Cosmic Crystallization Bridge -/

section ClrCosmicCrystallizationBridge

lemma kL_GW_strictMono_UV {ε K_IR K_UV₁ K_UV₂ : ℝ}
    (hε : 0 < ε) (hIR : 0 < K_IR) (h1 : K_IR < K_UV₁) (h12 : K_UV₁ < K_UV₂) :
    kL_GW ε K_UV₁ K_IR < kL_GW ε K_UV₂ K_IR := by
  unfold kL_GW
  apply mul_lt_mul_of_pos_left _ (one_div_pos.mpr hε)
  exact Real.log_lt_log (div_pos (lt_trans hIR h1) hIR) (div_lt_div_of_pos_right h12 hIR)

/-- **Part 4 Headline Theorem (Module 56, `.rooted` via `Foundation.Rung0.{capital, Spine.clr}`,
`Foundation.Bessel.R0`, Mod 47 & Mod 53):**
1. **Melted Early-Universe Phase (`0 < r ≤ 4`):** `clr η (1 / r) 0 K < 0` for all `K > 0`, unique
   non-negative equilibrium `K = 0` with `capital (R0 0) 0 = 0`, `V_GW_lead c ε 0 0 u = 0`,
   `vacDepth κ ε 0 = 0`, and `critTemp cBB κ ε 0 = 0` (the melted `K = 0` cosmos has zero IR brane,
   zero crystallization vacuum depth, and zero `T_c`);
2. **Supercritical Coherence-Ascent Crystallization & UV-Ascent Nucleation Threshold Monotonicity
   (`4 < r_IR < r_UV₁ < r_UV₂`):** for any `η > 0, ε > 0, cBB > 0, κ > 0, M_UV > 0`, unique
   strictly ordered equilibria `0 < K_IR < K_UV₁ < K_UV₂` (with full explicit uniqueness clauses,
   `F_Bessel = capital`, and positive `Coherence Capital`) yield a strictly positive warped IR scale
   `χ_* := M_UV * u_GW ε K_UV₁ K_IR > 0`, positive vacuum depth `0 < vacDepth κ ε χ_*`, positive
   critical temperature `0 < critTemp cBB κ ε χ_*`, positive latent heat
   `critTemp cBB κ ε χ_* * entropyBB cBB (critTemp cBB κ ε χ_*) = 4 * vacDepth κ ε χ_* > 0`, and
   strictly larger nucleation action benchmark
   `4 * kL_GW ε K_UV₁ K_IR < 4 * kL_GW ε K_UV₂ K_IR`;
3. **Explicit `O(1)` `Spine.clr` Witness (`K_UV = 10 * K_IR`, `ε = ε_half`) Certifying the
   Quantitative TeV-Scale CNR Eternal-Inflation Window:** for ANY `K_IR > 0, η > 0, cB > 0, N : ℝ`,
   supercritical `Spine.clr` radii `4 < r_IR < r_UV` (`clr = 0`, positive `Coherence Capital`)
   certify `140 < 4 * kL_GW ε_half K_UV K_IR < 152` (for `kL_GW ∈ (35, 38)`), with guaranteed
   nucleation completion for `cB * N ^ 2 ≤ 427 / 50`
   (`cnrBounceAction N cB ε_half < 4 * kL_GW ε_half K_UV K_IR`) and eternal-inflation trap for
   `1178 / 125 ≤ cB * N ^ 2` (`4 * kL_GW ε_half K_UV K_IR < cnrBounceAction N cB ε_half`). -/
theorem clr_coherence_ascent_crystallization_and_cnr_window :
    (∀ η r c ε u κ cBB : ℝ, 0 < η → 0 < r → r ≤ 4 →
      (∀ K : ℝ, 0 < K → clr η (1 / r) 0 K < 0) ∧
      (∀ K : ℝ, 0 ≤ K → (clr η (1 / r) 0 K = 0 ↔ K = 0)) ∧
      capital (Foundation.Bessel.R0 0) 0 = 0 ∧
      V_GW_lead c ε 0 0 u = 0 ∧
      vacDepth κ ε 0 = 0 ∧
      critTemp cBB κ ε 0 = 0) ∧
    (∀ η r_IR r_UV₁ r_UV₂ ε cBB κ M_UV : ℝ,
      0 < η → 4 < r_IR → r_IR < r_UV₁ → r_UV₁ < r_UV₂ →
      0 < ε → 0 < cBB → 0 < κ → 0 < M_UV →
      ∃ K_IR K_UV₁ K_UV₂ : ℝ,
        0 < K_IR ∧ K_IR < K_UV₁ ∧ K_UV₁ < K_UV₂ ∧
        clr η (1 / r_IR) 0 K_IR = 0 ∧
        clr η (1 / r_UV₁) 0 K_UV₁ = 0 ∧
        clr η (1 / r_UV₂) 0 K_UV₂ = 0 ∧
        (∀ K : ℝ, 0 < K → clr η (1 / r_IR) 0 K = 0 → K = K_IR) ∧
        (∀ K : ℝ, 0 < K → clr η (1 / r_UV₁) 0 K = 0 → K = K_UV₁) ∧
        (∀ K : ℝ, 0 < K → clr η (1 / r_UV₂) 0 K = 0 → K = K_UV₂) ∧
        F_Bessel K_IR = capital (Foundation.Bessel.R0 K_IR) K_IR ∧
        F_Bessel K_UV₁ = capital (Foundation.Bessel.R0 K_UV₁) K_UV₁ ∧
        F_Bessel K_UV₂ = capital (Foundation.Bessel.R0 K_UV₂) K_UV₂ ∧
        0 < capital (Foundation.Bessel.R0 K_IR) K_IR ∧
        0 < capital (Foundation.Bessel.R0 K_UV₁) K_UV₁ ∧
        0 < capital (Foundation.Bessel.R0 K_UV₂) K_UV₂ ∧
        let χ_star : ℝ := M_UV * u_GW ε K_UV₁ K_IR
        0 < χ_star ∧
        0 < vacDepth κ ε χ_star ∧
        0 < critTemp cBB κ ε χ_star ∧
        0 < 4 * vacDepth κ ε χ_star ∧
        critTemp cBB κ ε χ_star * entropyBB cBB (critTemp cBB κ ε χ_star) =
          4 * vacDepth κ ε χ_star ∧
        4 * kL_GW ε K_UV₁ K_IR < 4 * kL_GW ε K_UV₂ K_IR) ∧
    (∀ K_IR η cB N : ℝ, 0 < K_IR → 0 < η → 0 < cB →
      let K_UV : ℝ := 10 * K_IR
      let r_IR : ℝ := 2 * K_IR / Foundation.Bessel.R0 K_IR
      let r_UV : ℝ := 2 * K_UV / Foundation.Bessel.R0 K_UV
      4 < r_IR ∧ r_IR < r_UV ∧
      clr η (1 / r_IR) 0 K_IR = 0 ∧ clr η (1 / r_UV) 0 K_UV = 0 ∧
      0 < capital (Foundation.Bessel.R0 K_IR) K_IR ∧
      0 < capital (Foundation.Bessel.R0 K_UV) K_UV ∧
      (140 : ℝ) < 4 * kL_GW ε_half K_UV K_IR ∧
      4 * kL_GW ε_half K_UV K_IR < 152 ∧
      (cB * N ^ 2 ≤ 427 / 50 → cnrBounceAction N cB ε_half < 4 * kL_GW ε_half K_UV K_IR) ∧
      (1178 / 125 ≤ cB * N ^ 2 → 4 * kL_GW ε_half K_UV K_IR < cnrBounceAction N cB ε_half)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro η r c ε u κ cBB hη hr_pos hr_le
    have h53 := clr_coherence_boundary_goldberger_wise_hierarchy.1 η r c ε u hη hr_pos hr_le
    have hvac0 : vacDepth κ ε 0 = 0 := by
      unfold vacDepth
      ring
    have hTc0 : critTemp cBB κ ε 0 = 0 := by
      unfold critTemp
      rw [hvac0, zero_div, Real.zero_rpow (by norm_num)]
    exact ⟨h53.1, h53.2.1, h53.2.2.1, h53.2.2.2, hvac0, hTc0⟩
  · intro η r_IR r_UV₁ r_UV₂ ε cBB κ M_UV hη hIR h1 h12 hε hcBB hκ hMUV
    obtain ⟨K_IR, K_UV₁, hKIR_pos, hK1, _, _, hclr_IR, hclr_UV₁, huniq_IR, huniq_UV₁,
      hF_IR, hF_UV₁, hcap_IR, hcap_UV₁⟩ :=
      clr_supercritical_ordered_pair_exists hη hIR h1
    obtain ⟨K_UV₁', K_UV₂, hKUV1'_pos, hK12', _, _, hclr_UV₁', hclr_UV₂, _, huniq_UV₂,
      _, hF_UV₂, _, hcap_UV₂⟩ :=
      clr_supercritical_ordered_pair_exists hη (lt_trans hIR h1) h12
    have hKUV1_eq : K_UV₁' = K_UV₁ := huniq_UV₁ K_UV₁' hKUV1'_pos hclr_UV₁'
    rw [hKUV1_eq] at hK12'
    have hu_pos : 0 < u_GW ε K_UV₁ K_IR :=
      (gw_leading_unique_global_min (by norm_num : (0 : ℝ) < 1) hε hKIR_pos hK1).1
    set χ_star : ℝ := M_UV * u_GW ε K_UV₁ K_IR
    have hχ_pos : 0 < χ_star := mul_pos hMUV hu_pos
    have hvac_pos : 0 < vacDepth κ ε χ_star := (dilatonPot_unique_global_min hκ hε hχ_pos).2.1
    have hTc_pos : 0 < critTemp cBB κ ε χ_star := (critTemp_pow_four hcBB hκ hε hχ_pos).1
    have hlat := (hawking_page_phase_dichotomy hcBB hκ hε hχ_pos).2.2.2
    have hkL_lt := kL_GW_strictMono_UV hε hKIR_pos hK1 hK12'
    exact ⟨K_IR, K_UV₁, K_UV₂, hKIR_pos, hK1, hK12',
      hclr_IR, hclr_UV₁, hclr_UV₂, huniq_IR, huniq_UV₁, huniq_UV₂,
      hF_IR, hF_UV₁, hF_UV₂, hcap_IR, hcap_UV₁, hcap_UV₂,
      hχ_pos, hvac_pos, hTc_pos, by linarith, hlat, by linarith⟩
  · intro K_IR η cB N hKIR hη _
    dsimp only
    set K_UV : ℝ := 10 * K_IR
    have hKUV_pos : 0 < K_UV := by positivity
    have h53 := clr_coherence_boundary_goldberger_wise_hierarchy.2.2 K_IR η 1
      hKIR hη (by norm_num : (0 : ℝ) < 1)
    dsimp only at h53
    have hr_IR_gt4 : 4 < 2 * K_IR / Foundation.Bessel.R0 K_IR := h53.1
    have hr_ord : 2 * K_IR / Foundation.Bessel.R0 K_IR <
        2 * K_UV / Foundation.Bessel.R0 K_UV := h53.2.1
    have hclr_IR : clr η (1 / (2 * K_IR / Foundation.Bessel.R0 K_IR)) 0 K_IR = 0 := h53.2.2.1
    have hclr_UV : clr η (1 / (2 * K_UV / Foundation.Bessel.R0 K_UV)) 0 K_UV = 0 := h53.2.2.2.1
    obtain ⟨K_IR', K_UV', _, _, _, _, _, _, huniq_IR, huniq_UV, _, _, hcap_IR', hcap_UV'⟩ :=
      clr_supercritical_ordered_pair_exists hη hr_IR_gt4 hr_ord
    have hcap_IR : 0 < capital (Foundation.Bessel.R0 K_IR) K_IR := by
      have heq : K_IR = K_IR' := huniq_IR K_IR hKIR hclr_IR
      simpa [heq] using hcap_IR'
    have hcap_UV : 0 < capital (Foundation.Bessel.R0 K_UV) K_UV := by
      have heq : K_UV = K_UV' := huniq_UV K_UV hKUV_pos hclr_UV
      simpa [heq] using hcap_UV'
    have hkL_lo : (35 : ℝ) < kL_GW ε_half K_UV K_IR := h53.2.2.2.2.1
    have hkL_hi : kL_GW ε_half K_UV K_IR < 38 := h53.2.2.2.2.2.1
    have h4kL_lo : (140 : ℝ) < 4 * kL_GW ε_half K_UV K_IR := by linarith
    have h4kL_hi : 4 * kL_GW ε_half K_UV K_IR < 152 := by linarith
    have hε_lo : (61 / 1000 : ℝ) < ε_half := ε_half_bounds.2.1
    have hε_hi : ε_half < 62 / 1000 := ε_half_bounds.2.2
    have hε_pos : 0 < ε_half := by linarith
    have hcomp : cB * N ^ 2 ≤ 427 / 50 →
        cnrBounceAction N cB ε_half < 4 * kL_GW ε_half K_UV K_IR := by
      intro hN
      unfold cnrBounceAction
      have h1 : cB * N ^ 2 / ε_half ≤ (427 / 50 : ℝ) / ε_half :=
        div_le_div_of_nonneg_right hN hε_pos.le
      have h2 : (427 / 50 : ℝ) / ε_half ≤ (427 / 50 : ℝ) / (61 / 1000) :=
        div_le_div_of_nonneg_left (by norm_num) (by norm_num) hε_lo.le
      have h3 : (427 / 50 : ℝ) / (61 / 1000) = 140 := by norm_num
      linarith
    have htrap : 1178 / 125 ≤ cB * N ^ 2 →
        4 * kL_GW ε_half K_UV K_IR < cnrBounceAction N cB ε_half := by
      intro hN
      unfold cnrBounceAction
      have h1 : (1178 / 125 : ℝ) / (62 / 1000) = 152 := by norm_num
      have h2 : (1178 / 125 : ℝ) / (62 / 1000) < (1178 / 125 : ℝ) / ε_half :=
        div_lt_div_of_pos_left (by norm_num) hε_pos hε_hi
      have h3 : (1178 / 125 : ℝ) / ε_half ≤ cB * N ^ 2 / ε_half :=
        div_le_div_of_nonneg_right hN hε_pos.le
      linarith
    exact ⟨hr_IR_gt4, hr_ord, hclr_IR, hclr_UV, hcap_IR, hcap_UV,
      h4kL_lo, h4kL_hi, hcomp, htrap⟩

end ClrCosmicCrystallizationBridge

/-! ## Registered Rung-2 `NodeMeta` Entries (4 Parts) -/

section RegisteredNodes

def node_ads5_hawking_page_dilaton_dichotomy_and_supercooling : NodeMeta :=
  { decl := ``ads5_hawking_page_dilaton_dichotomy_and_supercooling,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 5D AdS₅–Schwarzschild black-brane thermodynamics freeEnergyBB cBB T = -(cBB T⁴), entropyBB cBB T = 4 cBB T³, energyBB cBB T = 3 cBB T⁴ (where cBB is a free-energy/pressure coefficient; for the AdS₅–Schwarzschild black brane dual to strongly coupled 4D 𝒩=4 SU(N) SYM, cBB = (π²/8) N², reflecting the Gubser–Klebanov–Peet 3/4 factor relative to free-field 4D 𝒩=4 SU(N) SYM (π²/6) N² with g_*^{free} = 15 N², defining the standard N_eff normalization), 4D effective Rattazzi–Zaffaroni / CNR dilaton potential dilatonPot κ ε χ_star χ = κ χ⁴ ((4/(4+ε))(χ/χ_star)^ε - 1) (with IR brane-tension detuning so V(χ_*) = -E_vac < 0, distinct from Mod 53's compensated V_GW_lead whose min is 0), vacuum crystallization depth vacDepth κ ε χ_star = (ε/(4+ε)) κ χ_star⁴, critical temperature critTemp cBB κ ε χ_star = (vacDepth / cBB)^(1/4), supercooling strength alphaPT cBB E_vac T_n = E_vac / (3 cBB T_n⁴), and instantaneous reheating temperature reheatTemp cSM cBB E_vac T_n = ((E_vac + 3 cBB T_n⁴) / cSM)^(1/4) (where cSM is an energy-density coefficient ρ_SM = cSM T_rh⁴ = (π²/30) g_* T_rh⁴, differing by a factor of 3 from a free-energy coefficient)",
      "SCOPE: proves from first principles via HasDerivAt for all cBB, κ, ε, χ_star, T_n, cSM > 0: exact black-brane thermodynamics (dF_BB/dT = -s_BB, F_BB + T s_BB = ρ_BB, -F_BB = (1/3) ρ_BB), exact 1st/2nd derivatives and positive radion potential curvature (radion mass-squared in canonical normalization) 4 κ ε χ_star² > 0 of dilatonPot with strict unique global minimum -vacDepth < 0 on (0, ∞), exact first-order Hawking–Page critical temperature T_c > 0 (T_c⁴ = vacDepth / cBB), exact phase dichotomy below/above T_c, discontinuous entropy jump s_BB(T_c) > 0 and exact latent heat T_c s_BB(T_c) = 4 vacDepth, exact supercooling quartic blowup alphaPT(T_n) = (1/3)(T_c/T_n)⁴ with alphaPT(T_c) = 1/3 and alphaPT(T_c/10) = 10000/3 > 3333, and strict reheating floor (vacDepth / cSM)^(1/4) < reheatTemp. HARD BOUNDARY: uses cBB as a free-energy/pressure coefficient and cSM as an energy-density coefficient (factor-of-3 convention difference); assumes in alphaPT and reheatTemp that the deconfined CFT black-brane plasma dominates pre-transition radiation (ρ_rad(T_n) = ρ_BB(T_n), omitting any pre-existing UV-brane elementary SM radiation bath cSM_UV T_n⁴); and analyzes the 4D effective Rattazzi–Zaffaroni / CNR dilaton potential (with IR brane-tension detuning, NOT derived directly from the exact 5D Einstein–scalar bulk action and distinct from Mod 53's compensated V_GW_lead) against -(cBB T⁴) only, ignoring confined-phase thermal pressure, 5D metric backreaction near χ = 0, finite-N corrections, and non-instantaneous reheating dynamics"
    ],
    title := "PART 1 (MOD 56) — EXACT 5D AdS₅ HAWKING–PAGE / DILATON FREE-ENERGY DICHOTOMY, CRITICAL TEMPERATURE T_c, SUPERCOOLING α_PT & REHEATING FLOOR: proves black-brane thermodynamics, strict unique global min of dilatonPot, exact phase dichotomy & latent heat 4 E_vac, quartic supercooling blowup α_PT(T_c/10) = 10000/3 > 3333, and strict reheating lower bound",
    paper := "Foundation/Rung2_Matter_3D/CosmicCoherenceAscentPhaseTransitionBounceAndGwBackground.lean (Module 56, Part 1)" }

def node_thin_wall_o3_o4_bounce_barriers_and_cnr_nucleation_boundary : NodeMeta :=
  { decl := ``thin_wall_o3_o4_bounce_barriers_and_cnr_nucleation_boundary,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: thin-wall O(3) thermal bounce action bounceO3 σ dV R = 4 π σ R² - (4 π / 3) dV R³ (critical radius critRadiusO3 = 2 σ / dV, barrier bounceO3Star = 16 π σ³ / (3 dV²)), thin-wall O(4) quantum-tunneling bounce action bounceO4 σ dV R = 2 π² σ R³ - (π² / 2) dV R⁴ (critical radius critRadiusO4 = 3 σ / dV, barrier bounceO4Star = 27 π² σ⁴ / (2 dV³)), and Creminelli–Nicolis–Rattazzi large-N bounce scaling cnrBounceAction N cB ε = cB N² / ε",
      "SCOPE: proves from first principles via HasDerivAt for all σ, dV > 0: exact 1st/2nd derivatives, critical stationarity, negative saddle-mode curvatures (-(8 π σ) < 0 for O(3), -(6 π² σ R_{c4}) < 0 for O(4)), positive saddle barriers, and strict unique global maxima on (0, ∞) for both bounceO3 and bounceO4; exact thermal-to-quantum crossover biconditional bounceO3Star / T < bounceO4Star ↔ 32 dV / (81 π σ) < T for all T > 0; and exact Creminelli–Nicolis–Rattazzi large-N completion / eternal-inflation boundary cnrBounceAction ≤ S_crit ↔ N² ≤ ε S_crit / cB and S_crit < cnrBounceAction ↔ ε S_crit / cB < N². HARD BOUNDARY: analyzes flat-space thin-wall Euclidean bounce functionals for fixed (σ, dV) and parametric CNR large-N scaling cB N² / ε only; does NOT solve the thick-wall nonlinear 5D radion bounce ODE, include Coleman–De Luccia gravitational backreaction, or derive cB from a specific 5D bulk-scalar potential"
    ],
    title := "PART 2 (MOD 56) — EXACT O(3) THERMAL & O(4) QUANTUM BOUNCE SADDLE-POINT BARRIERS, THERMAL-TO-QUANTUM CROSSOVER & CREMINELLI–NICOLIS–RATTAZZI ETERNAL-INFLATION BOUNDARY: proves HasDerivAt saddle maxima on (0, ∞), crossover T > 32 ΔV / (81 π σ), and exact CNR N² ≤ ε S_crit / c_B nucleation boundary",
    paper := "Foundation/Rung2_Matter_3D/CosmicCoherenceAscentPhaseTransitionBounceAndGwBackground.lean (Module 56, Part 2)" }

def node_stochastic_gw_efficiency_spectral_peak_and_detector_bands : NodeMeta :=
  { decl := ``stochastic_gw_efficiency_spectral_peak_and_detector_bands,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: vacuum-energy conversion efficiency vacEfficiency α = α / (1 + α), redshifted SGWB peak frequency gwPeakFreq c_f β_H v_w T_rh g_star = c_f (β_H / v_w) T_rh (g_star / 100)^(1/6), peak SGWB density gwPeakOmega A_gw β_H α v_w g_star p = A_gw (1 / β_H)^p (vacEfficiency α)² v_w (100 / g_star)^(1/3) (absorbing fluid-kinetic / scalar-gradient efficiency κ_v² or κ_φ² into A_gw under linear Caprini acoustic v_w scaling), and 3-parameter smoothly broken power-law spectral template gwSpectralShape a b c f f_p = (f / f_p)^a * ((a + b) / (b + a (f / f_p)^c))^((a + b) / c)",
      "SCOPE: proves exact vacuum-efficiency saturation (0 < vacEfficiency α < 1, StrictMonoOn on (0, ∞), Tendsto atTop (nhds 1), and α ≥ 10 → 10/11 ≤ vacEfficiency α ∧ 100/121 ≤ (vacEfficiency α)²), exact 3-parameter smoothly broken power-law spectral peak uniqueness for all a, b, c, f_p > 0 (gwSpectralShape a b c f_p f_p = 1, positivity, exact HasDerivAt, and strict unique global maximum on (0, ∞) at f = f_p), exact specializations to Caprini et al. (2016 eq. 17; 2020 eq. 27) acoustic sound-wave (3, 4, 2) and Huber–Konstandin / Caprini et al. (2016 eq. 11) bubble-collision envelope (14/5, 1, 19/5) templates, strict slow-transition loudness (StrictAntiOn of gwPeakOmega in β_H for p ≥ 1) and frequency monotonicity (StrictMonoOn of gwPeakFreq in β_H), plus Witness-B frequency-band certificates at exact Caprini et al. (2016 eq. 19) c_f = 19/100000000 (1.9×10⁻⁷ Hz/GeV), v_w = 1, g_star = 100 hitting 19/10000 = 1.9 mHz ∈ (1/10000, 1/10) Hz (core LISA), 19/2000 = 9.5 mHz ∈ (1/1000, 1/10) Hz and 19/200 = 95 mHz ∈ (1/100, 1) Hz (upper LISA / DECIGO bridge), and 19/10 = 1.9 Hz ∈ (1, 100) Hz (ET / CE). HARD BOUNDARY: analyzes parametric SGWB efficiency, 3-parameter smoothly broken power-law spectral templates, and redshifted peak scaling for fixed phenomenological inputs only; gwPeakOmega absorbs κ_v² (or κ_φ², approaching 1 for ultra-supercooled v_w → 1 transitions) into A_gw, and the linear v_w / 1/v_w factors follow Caprini acoustic sound-wave (p = 1) scaling (matching nonlinear bubble-collision p = 2 v_w-factors only at fixed v_w = 1 with those constants absorbed into A_gw and c_f); does NOT run 3D hydrodynamic/lattice simulations, model acoustic shock suppression Υ(τ_sh), or integrate detector noise curves"
    ],
    title := "PART 3 (MOD 56) — STOCHASTIC GRAVITATIONAL-WAVE EFFICIENCY SATURATION, 3-PARAMETER SMOOTHLY BROKEN POWER-LAW SPECTRAL-PEAK UNIQUENESS & LISA / DECIGO / ET / CE DETECTOR BANDS: proves α/(1+α) → 1 saturation, exact HasDerivAt strict unique max of S_{a,b,c} at f = f_p with exact Caprini acoustic & envelope specializations, slow-transition β/H scaling, and exact 1.9×10⁻⁷ Hz/GeV LISA / DECIGO / ET / CE frequency witnesses",
    paper := "Foundation/Rung2_Matter_3D/CosmicCoherenceAscentPhaseTransitionBounceAndGwBackground.lean (Module 56, Part 3)" }

def node_clr_coherence_ascent_crystallization_and_cnr_window : NodeMeta :=
  { decl := ``clr_coherence_ascent_crystallization_and_cnr_window,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.{capital, Spine.clr}, Foundation.Bessel.R0, Mod47.F_Bessel, Mod53.{V_GW_lead, u_GW, kL_GW, ε_half, ε_half_bounds, gw_leading_unique_global_min, clr_supercritical_ordered_pair_exists, clr_coherence_boundary_goldberger_wise_hierarchy}, Part 1 {entropyBB, vacDepth, critTemp, dilatonPot_unique_global_min, critTemp_pow_four, hawking_page_phase_dichotomy}, and Part 2 {cnrBounceAction}",
      "MODEL: Rung-0 Spine.clr subcritical/supercritical boundary couplings (K_UV, K_IR) with Coherence Capital capital (R0 K) K = F_Bessel K chained through Mod 53's Goldberger–Wise warp factor u_GW ε K_UV K_IR and thickness kL_GW ε K_UV K_IR into Part 1's crystallization scale (vacDepth, critTemp, latent heat) and Part 2's Creminelli–Nicolis–Rattazzi nucleation action cnrBounceAction N cB ε",
      "SCOPE: proves melted early-universe collapse for 0 < r ≤ 4 (clr < 0 on K > 0, unique K = 0, capital = 0, V_GW_lead = 0, vacDepth = 0, critTemp = 0), supercritical coherence-ascent crystallization for 4 < r_IR < r_UV₁ < r_UV₂ (unique strictly ordered equilibria 0 < K_IR < K_UV₁ < K_UV₂ with F_Bessel = capital > 0, strictly positive warped IR scale χ_* = M_UV u_GW > 0, positive vacDepth, critTemp, and latent heat 4 vacDepth, plus strict monotonicity 4 kL_GW(K_UV₁) < 4 kL_GW(K_UV₂) of the nucleation benchmark under UV coherence ascent), and explicit O(1) Spine.clr witness (K_UV = 10 K_IR, ε = ε_half) certifying 4 < r_IR < r_UV, positive Coherence Capital, TeV-scale benchmark 140 < 4 kL_GW < 152 (for kL_GW ∈ (35, 38)), guaranteed nucleation completion for cB N² ≤ 427/50, and eternal-inflation trap for 1178/125 ≤ cB N². HARD BOUNDARY: chains supercritical Spine.clr equilibria through Mod 53's classical GW warp factor and thickness into Part 1's crystallization scale and Part 2's parametric CNR action boundary only; the nucleation benchmark S_crit ≈ 4 kL_GW = 4 ln(M_Pl / Λ_IR) assumes M_UV ~ M_Pl and T_n ~ Λ_IR, whereas strong supercooling (T_n ≪ Λ_IR) shifts the Hubble-volume threshold by ± 4 ln(Λ_IR / T_n) (plus O(1–15) prefactor / ln(S / (2 π)) / g_* corrections); does NOT dynamically derive (ε, cBB, κ, M_UV, cB, N) or UV/IR resources (r_UV, r_IR) from Rung-0 dynamics"
    ],
    title := "PART 4 (MOD 56) — ROOTED SPINE.CLR & COHERENCE CAPITAL COSMIC CRYSTALLIZATION BRIDGE & QUANTITATIVE CNR WINDOW (ROOTED): proves melted early-universe vacDepth = T_c = 0 collapse, supercritical UV-ascent crystallization & nucleation benchmark monotonicity with equilibrium uniqueness, and explicit O(1) K_UV = 10 K_IR witness certifying TeV-scale 140 < 4 kL_GW < 152 and exact CNR completion vs eternal-inflation bounds",
    paper := "Foundation/Rung2_Matter_3D/CosmicCoherenceAscentPhaseTransitionBounceAndGwBackground.lean (Module 56, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.CosmicCoherenceAscentPhaseTransitionBounceAndGwBackground
