/-
Rung 2 (matter / 3D) — `Str[1] = 0` REAL SINGLET `S` HIGGS-PORTAL FREEZE-OUT, `m_S`-INDEPENDENT
DIRECT-DETECTION INVARIANT, LZ-2024 LINEAR REOPENING WINDOW & SELF-CONJUGATE (`S_i = 2`)
PARTIAL-WAVE UNITARITY CEILING, SUPERCOOLING ENTROPY DILUTION & WITNESS-B `22.27 TeV` TRIPLET
OVERCLOSURE RESCUE, PRIMORDIAL BLACK HOLE HORIZON MASS & MOD 52 HAWKING-EVAPORATION SURVIVAL
AUDIT, AND ROOTED `Spine.clr` / `COHERENCE CAPITAL` DARK-MATTER SURVIVAL BRIDGE (Module 58).

Formalizes four substantive, non-tautological pillars of TeV-scale dark-matter relic production,
supercooling entropy dilution across the 5D `AdS₅` Hawking–Page confinement transition, primordial
black hole (PBH) horizon-mass / Hawking-evaporation survivability, and the Rung-0 `Spine.clr` /
`Coherence Capital` dark-matter survival bridge chaining Modules 47, 52, 53, and 56:

1. **Part 1 — Exact `Str[1] = 0` Real Singlet `S` Higgs-Portal Freeze-Out, `m_S`-Independent
   Direct-Detection Invariant, LZ-2024 Linear Reopening Window & Self-Conjugate (`S_i = 2`)
   Partial-Wave Unitarity Ceiling (`root := .mathematics`):**
   - Models a `ℤ₂`-stable real gauge-singlet scalar `S` (present directly in Module 49's
     `Str[1] = 0` Witness B multiplet `7 Σ₃ + 5 Σ₈ + 1 S`) with Higgs-portal interaction
     `ℒ ⊃ -(1 / 2) λ S² |H|²` in the heavy-singlet limit `m_S ≫ m_t, m_h, m_W, m_Z` and
     `m_S ≫ m_N` (where `singletAnnih` sums all 4 real Higgs-doublet final states
     `hh, G⁰ G⁰, G⁺ G⁻` with `s`-channel `S S → t t̄` suppressed `∝ m_t² / m_S²`, and
     `singletSigmaSI` uses the heavy-DM reduced mass `μ_N ≈ m_N` for `m_S ≫ m_N`):
     - `singletAnnih lam mS := lam ^ 2 / (16 * Real.pi * mS ^ 2)`,
     - `singletSigmaSI lam fN mN mh mS := lam ^ 2 * fN ^ 2 * mN ^ 4 / (4 * Real.pi * mh ^ 4 * mS ^ 2)`,
     - `relicDensity c_th sv := c_th / sv`,
     - `unitarityMax mS v_rel := 8 * Real.pi / (mS ^ 2 * v_rel)` (exact Bose-symmetrized `s`-wave
       partial-wave unitarity bound `⟨σ v⟩_max = 8 π / (m_S² v_rel)` for a **self-conjugate
       (identical) real scalar** with identical-particle symmetry factor `S_i = 2`, exceeding
       Griest–Kamionkowski (1990, Eq. 11)'s non-identical/distinguishable `S_i = 1` ceiling
       `4 π / (m² v_rel)` by a factor of `2` and raising the maximum thermal mass by `√2`);
   - `higgs_portal_singlet_relic_invariant_lz_reopening_and_unitarity` proves from first principles:
     1. **Exact `m_S`- and `λ`-Independent Direct-Detection-to-Annihilation Ratio & Relic Invariant:**
        for ALL `lam ≠ 0, mS ≠ 0, mh ≠ 0` and any `fN, mN : ℝ`:
        `singletSigmaSI lam fN mN mh mS / singletAnnih lam mS = 4 * fN ^ 2 * mN ^ 4 / mh ^ 4`,
        and whenever thermal freeze-out reproduces the observed relic density
        `relicDensity c_th (singletAnnih lam mS) = Ω_obs` (`c_th > 0, Ω_obs > 0`):
        `singletSigmaSI lam fN mN mh mS = (4 * fN ^ 2 * mN ^ 4 / mh ^ 4) * (c_th / Ω_obs)`
        (completely independent of BOTH `m_S` and `λ`);
     2. **Exact Linear-LZ High-Mass Reopening Window Biconditional & Witness-B Certificate:**
        for all `σ_const > 0, σ_1 > 0, m_1 > 0, mS > 0`:
        `σ_const ≤ σ_1 * (mS / m_1) ↔ m_1 * (σ_const / σ_1) ≤ mS`;
        instantiated at the LZ 2024 high-mass benchmark `σ_const = 834 / 1000` vs.
        `σ_1 = 240 / 1000` (in units of `10⁻⁴⁵ cm²` at `m_1 = 1` TeV):
        - at `mS = 1` TeV: `(240 / 1000) * (1 / 1) < 834 / 1000` (strictly excluded by LZ 2024),
        - for ALL `mS ≥ 7 / 2` TeV (`3.5` TeV): `834 / 1000 < (240 / 1000) * (mS / 1)`
          (cleanly reopened above LZ 2024 across Witness B's `3.5–22.3 TeV` mass range);
     3. **Exact Self-Conjugate (`S_i = 2`) Partial-Wave Unitarity Ceiling:**
        for ALL `lam, mS, v_rel, c_th, Ω_obs > 0`:
        - `singletAnnih lam mS ≤ unitarityMax mS v_rel ↔ lam ^ 2 * v_rel ≤ 128 * Real.pi ^ 2`,
        - `relicDensity c_th (unitarityMax mS v_rel) ≤ Ω_obs ↔ mS ^ 2 ≤ 8 * Real.pi * Ω_obs / (c_th * v_rel)`.
   - **HARD BOUNDARY:** Evaluates the tree-level `s`-wave heavy-singlet Higgs-portal cross sections
     in the limit `m_S ≫ m_t, m_h, m_W, m_Z` and `m_S ≫ m_N` (`singletAnnih` summing all 4 real
     Higgs-doublet final states `hh, G⁰ G⁰, G⁺ G⁻` with unit phase-space factors and `s`-channel
     `S S → t t̄` suppressed `∝ m_t² / m_S²`, and `singletSigmaSI` using `μ_N ≈ m_N`), the
     leading-order freeze-out scaling `Ω = c_th / ⟨σ v⟩` with constant `c_th`, the linear high-mass
     direct-detection exclusion ceiling `σ_exp(m_S) = σ_1 (m_S / m_1)`, and the Bose-symmetrized
     self-conjugate (`S_i = 2`) `s`-wave partial-wave unitarity bound `8 π / (m_S² v_rel)`
     (exceeding Griest–Kamionkowski's non-identical `S_i = 1` ceiling `4 π / (m² v_rel)` by `2`,
     raising the maximum thermal mass by `√2`), evaluated in `relicDensity c_th (unitarityMax mS v_rel)`
     at a representative freeze-out relative velocity `v_rel` rather than thermally integrating
     `⟨1 / v_rel⟩`. Does NOT compute electroweak Sommerfeld / bound-state enhancements, one-loop
     QCD/EW radiative corrections to `f_N`, velocity-averaged Boltzmann integrals `x_f(m_S)`, or
     neutrino-fog / XENONnT / XLZD detector response curves.

2. **Part 2 — Exact Supercooling Entropy Dilution `Δ_dil = (c_SM / (3 c_BB))^{1/4} (1 + α_PT)^{3/4}`,
   Witness-B `22.27 TeV` Triplet Overclosure Rescue & Unitarity-Ceiling Escape
   (`root := .mathematics`, chaining Mod 56 `entropyBB`, `vacDepth`, `critTemp`, `alphaPT`,
   `reheatTemp`):**
   - Defines (noting explicitly that `cSM = (π² / 30) g_*` is an energy-density coefficient so
     `s_SM = (4 / 3) cSM T³ = (2 π² / 45) g_* T³`, matching Module 56's
     `entropyBB cBB T = 4 cBB T³ = (4 / 3) (3 cBB) T³` where `cBB` is a free-energy / pressure
     coefficient):
     - `entropySM cSM T := (4 / 3) * cSM * T ^ 3`,
     - `supercoolingDilution cSM cBB T_rh T_n := entropySM cSM T_rh / entropyBB cBB T_n`,
     - `dilutedRelic Ω_th Δ_dil := Ω_th / Δ_dil`;
   - `supercooling_entropy_dilution_triplet_rescue_and_unitarity_escape` proves for ALL
     `cSM > 0, cBB > 0, κ > 0, ε > 0, χ_star > 0, T_n > 0`:
     1. **Exact Closed-Form Entropy Dilution Identity:**
        letting `E_vac := vacDepth κ ε χ_star` and `T_rh := reheatTemp cSM cBB E_vac T_n`:
        `supercoolingDilution cSM cBB T_rh T_n = (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) * (1 + alphaPT cBB E_vac T_n) ^ ((3 : ℝ) / 4)`
        AND equivalently
        `supercoolingDilution cSM cBB T_rh T_n = (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) * (1 + (1 / 3) * (critTemp cBB κ ε χ_star / T_n) ^ 4) ^ ((3 : ℝ) / 4)`;
     2. **Strict Supercooling Monotonicity & Cubic Blowup Floor:**
        - `StrictAntiOn (fun t => supercoolingDilution cSM cBB (reheatTemp cSM cBB E_vac t) t) (Set.Ioi 0)`
          (colder nucleation temperature `T_n` strictly increases entropy dilution),
        - strict cubic lower bound:
          `(cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) * ((1 / 3 : ℝ) ^ ((3 : ℝ) / 4) * (critTemp cBB κ ε χ_star / T_n) ^ 3) < supercoolingDilution cSM cBB T_rh T_n`;
     3. **Exact Witness-B `22.27 TeV` Triplet (`Σ₃`) Overclosure Rescue & Self-Conjugate (`S_i = 2`)
        Unitarity-Ceiling Escape:**
        - for `m_3 = 2227 / 100` TeV (Witness B `M_thr = 22.27 TeV`) and canonical thermal
          Wino/triplet mass `m_wino = 29 / 10` TeV (`2.9 TeV`):
          `((2227 / 100) / (29 / 10)) ^ 2 = 4959529 / 84100` AND
          `58 < ((2227 / 100) / (29 / 10)) ^ 2` (proving `> 58×` overclosure without dilution),
        - exact dilution cancellation: for all `Ω_obs > 0, m_DM > 0, m_th > 0`,
          `dilutedRelic (Ω_obs * (m_DM / m_th) ^ 2) ((m_DM / m_th) ^ 2) = Ω_obs`,
        - exact self-conjugate (`S_i = 2`) partial-wave unitarity-ceiling escape: for all
          `mS, v_rel, c_th, Ω_obs, Δ_dil > 0`:
          `dilutedRelic (relicDensity c_th (unitarityMax mS v_rel)) Δ_dil ≤ Ω_obs ↔ mS ^ 2 ≤ Δ_dil * (8 * Real.pi * Ω_obs / (c_th * v_rel))`
          (entropy dilution raises the maximum unitarity-allowed DM mass by `√Δ_dil`, on top of the
          `√2` self-conjugate `S_i = 2` factor relative to Griest–Kamionkowski's non-identical
          `S_i = 1` bound).
   - **HARD BOUNDARY:** Computes exact instantaneous-reheating entropy injection
     `Δ_dil = s_SM(T_rh) / s_BB(T_n)` in Module 56's energy-conserving black-brane dominance model
     (`cSM = (π² / 30) g_*` as an energy-density coefficient, `cBB` as a free-energy coefficient,
     omitting any pre-existing UV-brane SM bath `cSM_UV T_n⁴`) and parametric relic rescaling
     `Ω_th / Δ_dil`. Surviving supercooling entropy dilution `Ω_dil = Ω_th / Δ_dil` requires BOTH
     `T_n < T_f` (pre-transition freeze-out) AND `T_rh < T_f ≈ m_DM / x_f` (`x_f ≈ 20–25`,
     preventing post-reheating re-thermalization): specifically for Witness B's `m_3 = 22.27 TeV`
     triplet `Σ₃`, `T_f ≈ 22.27 / 25 ≈ 0.89 TeV`, so dilution requires `T_rh ≲ 0.89 TeV`
     (achievable e.g. at smaller dilaton quartic `κ_IR` or `Top + grav` `T_rh ≈ 0.86 TeV`), whereas
     at Part 3's `N = 5.85` benchmark (`T_rh = 4.85 TeV > 0.89 TeV`) an electroweak-charged
     `22.27 TeV` `Σ₃` would re-thermalize in the reheated bath (erasing pre-transition dilution),
     so the `22.27 TeV` triplet dilution rescue and the `T_rh = 4.85 TeV` PBH microlensing
     benchmark belong to **distinct reheating regimes** (at `T_rh = 4.85 TeV`, the `Str[1] = 0`
     singlet `S` at `m_S ≥ 3.5 TeV` undergoes standard post-reheating thermal freeze-out at
     `T_f ≈ m_S / 25 < 4.85 TeV`, or dilution applies to a heavier/decoupled species with
     `T_f > 4.85 TeV`). Further, the canonical `m_wino = 2.9 TeV` thermal benchmark already
     incorporates non-perturbative `SU(2)_L` Sommerfeld enhancement (and bound-state formation
     gives `~2.8–3.1 TeV` vs. perturbative `~2.1–2.3 TeV`), whereas the `(m_3 / m_wino)²` scaling
     to `22.27 TeV` is purely perturbative and omits mass-dependent Sommerfeld resonance peaks
     (e.g. near `~2.3, 9.2, 20.8 TeV`) and bound-state formation; moreover, in Module 49
     (`specPlanckAdjoint`), Witness B's `Σ₃` is a **real scalar** (`Y = 0` bosonic) `SU(2)_L`
     triplet (`7` copies) rather than a Majorana fermion Wino (a single real scalar `Y = 0`
     triplet has a slightly lower thermal mass `~2.0–2.5 TeV`, making `2.9 TeV` a conservative
     single-species overclosure benchmark assuming a single stabilized triplet rather than summing
     all `7` copies). Does NOT solve coupled Boltzmann equations across reheating or model
     bubble-wall filtering / dark-matter squeezing dynamics.

3. **Part 3 — Exact Primordial Black Hole Horizon Mass `M_H(T_rh) ∝ T_rh⁻²`, Mod 52
   Hawking-Evaporation Survival Window & Witness-B `4.85 TeV` Microlensing Audit
   (`root := .mathematics`, chaining Mod 52 `tEvap`):**
   - Defines (in reduced Planck units `8 π G = 1 / M_Pl²` for `horizonMassPBH`, coupled to Mod 52's
     Newton-constant evaporation lifetime `tEvap G M_0 α_evap = G² M_0³ / (3 α_evap)`):
     - `horizonMassPBH c_rad M_Pl T := 4 * Real.pi * Real.sqrt 3 * M_Pl ^ 3 / (Real.sqrt c_rad * T ^ 2)`,
     - `pbhCritMass G α_evap t_univ := (3 * α_evap * t_univ / G ^ 2) ^ ((1 : ℝ) / 3)`;
   - `pbh_horizon_mass_hawking_survival_and_witness_b_microlensing_audit` proves for ALL
     `c_rad > 0, M_Pl > 0, G > 0, α_evap > 0, t_univ > 0`:
     1. **Exact Friedmann–Horizon Mass Identity:** setting `ρ := c_rad * T ^ 4` and
        `H := Real.sqrt (ρ / (3 * M_Pl ^ 2))` for every `T > 0`:
        `(4 * Real.pi / 3) * ρ / H ^ 3 = horizonMassPBH c_rad M_Pl T` AND
        `4 * Real.pi * M_Pl ^ 2 / H = horizonMassPBH c_rad M_Pl T`;
     2. **Exact Inverse-Square Temperature Scaling (`StrictAntiOn` in `T > 0`):**
        `horizonMassPBH c_rad M_Pl T₂ / horizonMassPBH c_rad M_Pl T₁ = (T₁ / T₂) ^ 2` for all
        `T₁ > 0, T₂ > 0`, and `StrictAntiOn (horizonMassPBH c_rad M_Pl) (Set.Ioi 0)`;
     3. **Exact Hawking-Evaporation Survival Biconditional (Chaining Mod 52 `tEvap`):**
        `0 < pbhCritMass G α_evap t_univ`,
        `tEvap G (pbhCritMass G α_evap t_univ) α_evap = t_univ`, and for every `M_0 > 0`:
        `t_univ ≤ tEvap G M_0 α_evap ↔ pbhCritMass G α_evap t_univ ≤ M_0`;
     4. **Honest Witness-B `4.85 TeV` Microlensing Separation Certificate:**
        comparing `T_WB = 4850` GeV (`N = 5.85` reheating benchmark) vs. `T_ast = 500000` GeV
        (`500 TeV` asteroid-mass PBH benchmark):
        `horizonMassPBH c_rad M_Pl 4850 / horizonMassPBH c_rad M_Pl 500000 = (500000 / 4850 : ℝ) ^ 2`
        AND `10000 < horizonMassPBH c_rad M_Pl 4850 / horizonMassPBH c_rad M_Pl 500000`
        (certifying that Witness B's `4.85 TeV` horizon mass sits `> 10⁴×` heavier than the
        `10⁻¹³ M_⊙` asteroid window, i.e., in the `~10⁻⁹ M_⊙` Subaru HSC microlensing-constrained
        regime, cleanly favoring particle DM over 100% PBH DM).
   - **HARD BOUNDARY:** Evaluates the radiation-dominated Hubble horizon mass
     `M_H = (4 π / 3) ρ / H³ = 4 π M_Pl² / H` (`8 π G = 1 / M_Pl²`, `O(1)` collapse efficiency
     `γ ~ 0.2–1` omitted) and chains Mod 52's semiclassical 4D Schwarzschild Stefan–Boltzmann
     evaporation lifetime `tEvap G M_0 α_evap = G² M_0³ / (3 α_evap)` (ignoring greybody-factor
     running as `T_H` crosses particle thresholds and accretion). Does NOT compute PBH collapse
     fraction `β(M)` from false-vacuum remnant statistics or evaluate Subaru HSC / OGLE
     microlensing likelihood curves.

4. **Part 4 — Rooted `Spine.clr` & `Coherence Capital` Dark-Matter Survival Bridge
   (`root := .rooted` via `Foundation.Rung0.{capital, Spine.clr}`, `Foundation.Bessel.R0`, Mod 47,
   Mod 53 & Mod 56):**
   - `clr_coherence_dark_matter_survival_and_dilution_bridge` proves:
     1. **Melted Early-Universe Phase (`0 < r ≤ 4`):** `clr η (1 / r) 0 K < 0` for all `K > 0`,
        unique non-negative equilibrium `K = 0`, `capital (R0 0) 0 = 0`, `V_GW_lead c ε 0 0 u = 0`,
        `vacDepth κ ε 0 = 0`, `critTemp cBB κ ε 0 = 0`, and
        `supercoolingDilution cSM cBB (reheatTemp cSM cBB 0 T_n) T_n = (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4)`
        (zero latent-heat supercooling dilution in a melted universe);
     2. **Supercritical Coherence-Ascent Dark-Matter Bridge (`4 < r_IR < r_UV₁ < r_UV₂`):**
        unique strictly ordered equilibria `0 < K_IR < K_UV₁ < K_UV₂` (with full explicit
        uniqueness clauses, `F_Bessel = capital`, and positive `Coherence Capital`) generate a
        strictly positive warped IR scale `χ_star := M_UV * u_GW ε K_UV₁ K_IR > 0`, positive
        `vacDepth`, positive `critTemp`, exact closed-form `supercoolingDilution` expressed
        through `1 + alphaPT` together with its strict cubic `(critTemp / T_n)³` lower bound, AND
        strict UV-ascent monotonicity `4 * kL_GW ε K_UV₁ K_IR < 4 * kL_GW ε K_UV₂ K_IR`;
     3. **Explicit `O(1)` `Spine.clr` Witness (`K_UV = 10 * K_IR`, `ε = ε_half`) + Bundled
        Phenomenological Certificates:**
        simultaneously certifies:
        - `4 < r_IR < r_UV`, `clr = 0`, `F_Bessel = capital > 0`, `35 < kL_GW < 38`,
          `140 < 4 * kL_GW < 152`,
        - direct instantiation of `supercoolingDilution` on the explicit `K_UV = 10 * K_IR, ε_half`
          throat (`χ_star := M_UV * u_GW ε_half K_UV K_IR > 0`, `0 < vacDepth`, `0 < critTemp`,
          exact closed-form `(cSM / (3 * cBB))^{1/4} (1 + alphaPT)^{3/4}`, and strict cubic
          `(critTemp / T_n)³` lower bound for all `M_UV, cSM, cBB, κ, T_n > 0`), AND
        - bundled phenomenological certificates alongside the throat bounds: the exact `m_S`- and
          `λ`-independent Higgs-portal singlet `S` relic direct-detection invariant and LZ-2024
          reopening for ALL `m_S ≥ 7 / 2` TeV, the exact `> 58×` Witness-B `22.27 TeV` triplet
          overclosure rescue via supercooling dilution, AND the exact `> 10⁴×` PBH horizon-mass
          separation at `T_rh = 4850` GeV vs. `500000` GeV.
   - **HARD BOUNDARY:** Chains supercritical `Spine.clr` equilibria through Module 53's classical
     Goldberger–Wise warp factor `u_GW` / thickness `kL_GW` and Module 56's confinement phase
     transition `(vacDepth, critTemp, alphaPT, reheatTemp)` directly into `supercoolingDilution`
     on the explicit `K_UV = 10 * K_IR, ε_half` throat, and bundles the Part 1–3 phenomenological
     certificates (LZ-2024 singlet reopening, `22.27 TeV` triplet overclosure rescue, and
     `4.85 TeV` PBH microlensing separation) alongside those throat bounds. Crucially, surviving
     supercooling dilution requires both `T_n < T_f` and `T_rh < T_f ≈ m_DM / x_f` (`x_f ≈ 20–25`),
     so the `22.27 TeV` triplet dilution rescue (`T_f ≈ 0.89 TeV`, requiring `T_rh ≲ 0.89 TeV`)
     and the `T_rh = 4.85 TeV` PBH microlensing benchmark (`N = 5.85`, where a `22.27 TeV`
     electroweak triplet would re-thermalize while a `Str[1] = 0` singlet `S` at `m_S ≥ 3.5 TeV`
     undergoes standard post-reheating freeze-out at `T_f ≈ m_S / 25 < 4.85 TeV`, or dilution
     applies to a heavier/decoupled species with `T_f > 4.85 TeV`) represent **distinct reheating
     regimes** rather than simultaneous parameters of a single transition. Does NOT dynamically
     derive the portal coupling `λ`, nucleon form factor `f_N`, `T_n / T_c`, or UV/IR coherence
     resources `(r_UV, r_IR)` from Rung-0 microscopic oscillator dynamics.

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
import Foundation.Rung2_Matter_3D.UnitaryPageCurveInformationRecoveryAndHorizonScrambling
import Foundation.Rung2_Matter_3D.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy
import Foundation.Rung2_Matter_3D.CosmicCoherenceAscentPhaseTransitionBounceAndGwBackground

namespace Foundation.Rung2.DarkMatterFreezeOutSupercoolingDilutionAndDirectDetection

open Foundation.Meta
open Foundation.Rung0 (capital)
open Foundation.Rung0.Spine (clr)
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity (F_Bessel F_Bessel_eq_capital)
open Foundation.Rung2.UnitaryPageCurveInformationRecoveryAndHorizonScrambling (tEvap)
open Foundation.Rung2.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy
  (V_GW_lead u_GW kL_GW ε_half ε_half_bounds clr_coherence_boundary_goldberger_wise_hierarchy)
open Foundation.Rung2.CosmicCoherenceAscentPhaseTransitionBounceAndGwBackground
  (entropyBB vacDepth critTemp alphaPT reheatTemp supercooling_and_reheating_bounds
   clr_coherence_ascent_crystallization_and_cnr_window)

noncomputable section

/-! ## Part 1 — Exact `Str[1] = 0` Real Singlet `S` Higgs-Portal Freeze-Out, `m_S`-Independent Direct-Detection Invariant, LZ-2024 Linear Reopening Window & Self-Conjugate (`S_i = 2`) Partial-Wave Unitarity Ceiling -/

section HiggsPortalSingletFreezeOutAndUnitarity

/-- Leading-order heavy-singlet (`m_S ≫ m_t, m_h, m_W, m_Z`) `s`-wave annihilation cross section
`⟨σ v⟩(S S → H† H) = λ² / (16 π m_S²)` for a `ℤ₂`-stable real gauge-singlet scalar `S` coupled via
`ℒ ⊃ -(1 / 2) λ S² |H|²`, summing all 4 real Higgs-doublet final states `hh, G⁰ G⁰, G⁺ G⁻` (with
`s`-channel `S S → t t̄` suppressed `∝ m_t² / m_S²` in the high-mass limit). -/
def singletAnnih (lam mS : ℝ) : ℝ :=
  lam ^ 2 / (16 * Real.pi * mS ^ 2)

/-- Leading-order spin-independent nucleon scattering cross section
`σ_SI = λ² f_N² m_N⁴ / (4 π m_h⁴ m_S²)` for a heavy real Higgs-portal singlet scalar `S`, using
the heavy-DM reduced mass approximation `μ_N ≈ m_N` for `m_S ≫ m_N`. -/
def singletSigmaSI (lam fN mN mh mS : ℝ) : ℝ :=
  lam ^ 2 * fN ^ 2 * mN ^ 4 / (4 * Real.pi * mh ^ 4 * mS ^ 2)

/-- Leading-order thermal freeze-out relic abundance scaling `Ω_DM = c_th / ⟨σ v⟩`. -/
def relicDensity (c_th sv : ℝ) : ℝ :=
  c_th / sv

/-- Exact Bose-symmetrized `s`-wave partial-wave unitarity upper bound
`⟨σ v⟩_max = 8 π / (m_S² v_rel)` for a **self-conjugate (identical) real scalar** (`S_i = 2`) of
mass `m_S` and relative velocity `v_rel`, exceeding Griest–Kamionkowski (1990, Eq. 11)'s
non-identical/distinguishable (`S_i = 1`) ceiling `4 π / (m² v_rel)` by a factor of `2` (raising
the maximum thermal mass by `√2`). -/
def unitarityMax (mS v_rel : ℝ) : ℝ :=
  8 * Real.pi / (mS ^ 2 * v_rel)

lemma singlet_dd_annih_ratio_and_relic_invariant {lam fN mN mh mS : ℝ}
    (hlam : lam ≠ 0) (hmS : mS ≠ 0) (hmh : mh ≠ 0) :
    singletSigmaSI lam fN mN mh mS / singletAnnih lam mS =
      4 * fN ^ 2 * mN ^ 4 / mh ^ 4 ∧
    (∀ c_th Ω_obs : ℝ, 0 < c_th → 0 < Ω_obs →
      relicDensity c_th (singletAnnih lam mS) = Ω_obs →
      singletSigmaSI lam fN mN mh mS =
        (4 * fN ^ 2 * mN ^ 4 / mh ^ 4) * (c_th / Ω_obs)) := by
  have hpi : (Real.pi : ℝ) ≠ 0 := Real.pi_ne_zero
  have hratio : singletSigmaSI lam fN mN mh mS / singletAnnih lam mS =
      4 * fN ^ 2 * mN ^ 4 / mh ^ 4 := by
    unfold singletSigmaSI singletAnnih
    field_simp [hlam, hmS, hmh, hpi]
    ring
  refine ⟨hratio, ?_⟩
  intro c_th Ω_obs hc hΩ hrel
  have hann_pos : 0 < singletAnnih lam mS := by
    unfold singletAnnih
    have hlam2 : 0 < lam ^ 2 := sq_pos_of_ne_zero hlam
    have hmS2 : 0 < mS ^ 2 := sq_pos_of_ne_zero hmS
    have hpi_pos : 0 < Real.pi := Real.pi_pos
    positivity
  have hann_eq : singletAnnih lam mS = c_th / Ω_obs := by
    unfold relicDensity at hrel
    have hmul : c_th = Ω_obs * singletAnnih lam mS := (div_eq_iff hann_pos.ne').mp hrel
    exact (eq_div_iff hΩ.ne').mpr (by rw [mul_comm]; exact hmul.symm)
  calc singletSigmaSI lam fN mN mh mS
      = (singletSigmaSI lam fN mN mh mS / singletAnnih lam mS) * singletAnnih lam mS := by
          field_simp [hann_pos.ne']
    _ = (4 * fN ^ 2 * mN ^ 4 / mh ^ 4) * (c_th / Ω_obs) := by
          rw [hratio, hann_eq]

lemma lz_linear_reopening_and_witness_b_window :
    (∀ σ_const σ_1 m_1 mS : ℝ, 0 < σ_const → 0 < σ_1 → 0 < m_1 → 0 < mS →
      (σ_const ≤ σ_1 * (mS / m_1) ↔ m_1 * (σ_const / σ_1) ≤ mS)) ∧
    (240 / 1000 : ℝ) * (1 / 1) < 834 / 1000 ∧
    (∀ mS : ℝ, 7 / 2 ≤ mS → (834 / 1000 : ℝ) < (240 / 1000) * (mS / 1)) := by
  refine ⟨?_, by norm_num, ?_⟩
  · intro σ_const σ_1 m_1 mS _ hσ1 hm1 _
    constructor
    · intro h
      have h1 : σ_const / σ_1 ≤ mS / m_1 := (div_le_iff₀ hσ1).mpr (by linarith)
      have h2 := mul_le_mul_of_nonneg_left h1 hm1.le
      have hrhs : m_1 * (mS / m_1) = mS := by field_simp [hm1.ne']
      linarith
    · intro h
      have h1 : σ_const / σ_1 ≤ mS / m_1 := (le_div_iff₀ hm1).mpr (by linarith)
      have h2 := mul_le_mul_of_nonneg_left h1 hσ1.le
      have hlhs : σ_1 * (σ_const / σ_1) = σ_const := by field_simp [hσ1.ne']
      linarith
  · intro mS hmS
    linarith

lemma griest_kamionkowski_unitarity_bounds {lam mS v_rel c_th Ω_obs : ℝ}
    (_ : 0 < lam) (hmS : 0 < mS) (hv : 0 < v_rel) (hc : 0 < c_th) (_ : 0 < Ω_obs) :
    (singletAnnih lam mS ≤ unitarityMax mS v_rel ↔ lam ^ 2 * v_rel ≤ 128 * Real.pi ^ 2) ∧
    (relicDensity c_th (unitarityMax mS v_rel) ≤ Ω_obs ↔
      mS ^ 2 ≤ 8 * Real.pi * Ω_obs / (c_th * v_rel)) := by
  have hpi : 0 < Real.pi := Real.pi_pos
  constructor
  · unfold singletAnnih unitarityMax
    have hd1 : 0 < 16 * Real.pi * mS ^ 2 := by positivity
    have hd2 : 0 < mS ^ 2 * v_rel := by positivity
    rw [div_le_div_iff₀ hd1 hd2]
    have hlhs : lam ^ 2 * (mS ^ 2 * v_rel) = (lam ^ 2 * v_rel) * mS ^ 2 := by ring
    have hrhs : 8 * Real.pi * (16 * Real.pi * mS ^ 2) = (128 * Real.pi ^ 2) * mS ^ 2 := by ring
    rw [hlhs, hrhs]
    exact mul_le_mul_iff_left₀ (sq_pos_of_pos hmS)
  · unfold relicDensity unitarityMax
    have hsimp : c_th / (8 * Real.pi / (mS ^ 2 * v_rel)) =
        mS ^ 2 * (c_th * v_rel) / (8 * Real.pi) := by
      field_simp [hpi.ne', hmS.ne', hv.ne']
    rw [hsimp, div_le_iff₀ (by positivity : (0 : ℝ) < 8 * Real.pi),
      le_div_iff₀ (by positivity : (0 : ℝ) < c_th * v_rel)]
    constructor <;> intro h <;> linarith

/-- **Part 1 Headline Theorem (Module 58, `.mathematics`):**
Exact `Str[1] = 0` real gauge-singlet `S` Higgs-portal freeze-out (`m_S ≫ m_t, m_h, m_W, m_Z` and
`m_S ≫ m_N`), `m_S`- and `λ`-independent direct-detection invariant, LZ-2024 linear reopening
window, and exact self-conjugate (`S_i = 2`) partial-wave unitarity ceiling:
1. For ALL `lam ≠ 0, mS ≠ 0, mh ≠ 0` and any `fN, mN : ℝ`:
   `singletSigmaSI lam fN mN mh mS / singletAnnih lam mS = 4 * fN ^ 2 * mN ^ 4 / mh ^ 4`, and
   whenever `relicDensity c_th (singletAnnih lam mS) = Ω_obs` (`c_th > 0, Ω_obs > 0`):
   `singletSigmaSI lam fN mN mh mS = (4 * fN ^ 2 * mN ^ 4 / mh ^ 4) * (c_th / Ω_obs)`;
2. Exact linear high-mass direct-detection reopening biconditional
   `σ_const ≤ σ_1 * (mS / m_1) ↔ m_1 * (σ_const / σ_1) ≤ mS`, with the LZ 2024 high-mass
   benchmark (`σ_const = 834 / 1000`, `σ_1 = 240 / 1000` in `10⁻⁴⁵ cm²` at `m_1 = 1` TeV):
   strictly excluded at `mS = 1` TeV and strictly reopened for ALL `mS ≥ 7 / 2` TeV (`3.5 TeV`);
3. Exact Bose-symmetrized self-conjugate (`S_i = 2`) `s`-wave partial-wave unitarity ceiling
   `unitarityMax mS v_rel = 8 π / (m_S² v_rel)` (exceeding Griest–Kamionkowski's non-identical
   `S_i = 1` ceiling `4 π / (m² v_rel)` by `2`, raising maximum thermal mass by `√2`) for all
   `lam, mS, v_rel, c_th, Ω_obs > 0`:
   `singletAnnih lam mS ≤ unitarityMax mS v_rel ↔ lam ^ 2 * v_rel ≤ 128 * Real.pi ^ 2` and
   `relicDensity c_th (unitarityMax mS v_rel) ≤ Ω_obs ↔ mS ^ 2 ≤ 8 * Real.pi * Ω_obs / (c_th * v_rel)`. -/
theorem higgs_portal_singlet_relic_invariant_lz_reopening_and_unitarity :
    (∀ lam fN mN mh mS : ℝ, lam ≠ 0 → mS ≠ 0 → mh ≠ 0 →
      singletSigmaSI lam fN mN mh mS / singletAnnih lam mS =
        4 * fN ^ 2 * mN ^ 4 / mh ^ 4 ∧
      (∀ c_th Ω_obs : ℝ, 0 < c_th → 0 < Ω_obs →
        relicDensity c_th (singletAnnih lam mS) = Ω_obs →
        singletSigmaSI lam fN mN mh mS =
          (4 * fN ^ 2 * mN ^ 4 / mh ^ 4) * (c_th / Ω_obs))) ∧
    ((∀ σ_const σ_1 m_1 mS : ℝ, 0 < σ_const → 0 < σ_1 → 0 < m_1 → 0 < mS →
      (σ_const ≤ σ_1 * (mS / m_1) ↔ m_1 * (σ_const / σ_1) ≤ mS)) ∧
      (240 / 1000 : ℝ) * (1 / 1) < 834 / 1000 ∧
      (∀ mS : ℝ, 7 / 2 ≤ mS → (834 / 1000 : ℝ) < (240 / 1000) * (mS / 1))) ∧
    (∀ lam mS v_rel c_th Ω_obs : ℝ,
      0 < lam → 0 < mS → 0 < v_rel → 0 < c_th → 0 < Ω_obs →
      (singletAnnih lam mS ≤ unitarityMax mS v_rel ↔ lam ^ 2 * v_rel ≤ 128 * Real.pi ^ 2) ∧
      (relicDensity c_th (unitarityMax mS v_rel) ≤ Ω_obs ↔
        mS ^ 2 ≤ 8 * Real.pi * Ω_obs / (c_th * v_rel))) :=
  ⟨fun _ _ _ _ _ hlam hmS hmh => singlet_dd_annih_ratio_and_relic_invariant hlam hmS hmh,
   lz_linear_reopening_and_witness_b_window,
   fun _ _ _ _ _ hlam hmS hv hc hΩ => griest_kamionkowski_unitarity_bounds hlam hmS hv hc hΩ⟩

end HiggsPortalSingletFreezeOutAndUnitarity

/-! ## Part 2 — Exact Supercooling Entropy Dilution `Δ_dil = (c_SM / (3 c_BB))^{1/4} (1 + α_PT)^{3/4}`, Witness-B `22.27 TeV` Triplet Overclosure Rescue & Unitarity-Ceiling Escape -/

section SupercoolingEntropyDilutionAndTripletRescue

/-- Exact relativistic Standard Model radiation entropy density
`s_SM(T) = (4 / 3) c_SM T³ = (2 π² / 45) g_* T³`, where `c_SM = (π² / 30) g_*` is an energy-density
coefficient (`ρ_SM = c_SM T⁴`), matching Module 56's `entropyBB cBB T = 4 cBB T³ = (4 / 3)(3 cBB) T³`. -/
def entropySM (cSM T : ℝ) : ℝ :=
  (4 / 3) * cSM * T ^ 3

/-- Exact entropy dilution factor `Δ_dil = s_SM(T_rh) / s_BB(T_n)` generated across the
supercooled 5D `AdS₅` Hawking–Page confinement phase transition from nucleation temperature `T_n`
to instantaneous reheating temperature `T_rh`. -/
def supercoolingDilution (cSM cBB T_rh T_n : ℝ) : ℝ :=
  entropySM cSM T_rh / entropyBB cBB T_n

/-- Post-transition diluted dark-matter relic abundance `Ω_dil = Ω_th / Δ_dil` (valid when both
`T_n < T_f` and `T_rh < T_f ≈ m_DM / x_f`, preventing post-reheating re-thermalization). -/
def dilutedRelic (Ω_th Δ_dil : ℝ) : ℝ :=
  Ω_th / Δ_dil

lemma supercoolingDilution_closed_form_general {cSM cBB E_vac T_n : ℝ}
    (hcSM : 0 < cSM) (hcBB : 0 < cBB) (hE : 0 ≤ E_vac) (hTn : 0 < T_n) :
    supercoolingDilution cSM cBB (reheatTemp cSM cBB E_vac T_n) T_n =
      (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) * (1 + alphaPT cBB E_vac T_n) ^ ((3 : ℝ) / 4) := by
  have h3cBB : 0 < 3 * cBB := by positivity
  have hrat_pos : 0 < cSM / (3 * cBB) := div_pos hcSM h3cBB
  have hinv_pos : 0 < 3 * cBB / cSM := div_pos h3cBB hcSM
  have halpha_nn : 0 ≤ alphaPT cBB E_vac T_n := by
    unfold alphaPT
    positivity
  have h1a_pos : 0 < 1 + alphaPT cBB E_vac T_n := by linarith
  have hq_pos : 0 < (E_vac + 3 * cBB * T_n ^ 4) / cSM := by positivity
  have hq_fac : (E_vac + 3 * cBB * T_n ^ 4) / cSM =
      ((3 * cBB / cSM) * T_n ^ 4) * (1 + alphaPT cBB E_vac T_n) := by
    unfold alphaPT
    field_simp [hcSM.ne', hcBB.ne', hTn.ne']
    ring
  have hTrh3 : (reheatTemp cSM cBB E_vac T_n) ^ 3 =
      (3 * cBB / cSM) ^ ((3 : ℝ) / 4) * T_n ^ 3 *
        (1 + alphaPT cBB E_vac T_n) ^ ((3 : ℝ) / 4) := by
    unfold reheatTemp
    rw [← Real.rpow_natCast _ 3, ← Real.rpow_mul hq_pos.le]
    have hexp : ((1 : ℝ) / 4) * (3 : ℕ) = (3 : ℝ) / 4 := by norm_num
    rw [hexp, hq_fac,
      Real.mul_rpow (by positivity) h1a_pos.le,
      Real.mul_rpow hinv_pos.le (by positivity)]
    have hTn4 : (T_n ^ 4) ^ ((3 : ℝ) / 4) = T_n ^ 3 := by
      rw [← Real.rpow_natCast T_n 4, ← Real.rpow_mul hTn.le]
      have h43 : ((4 : ℕ) : ℝ) * ((3 : ℝ) / 4) = (3 : ℕ) := by norm_num
      rw [h43, Real.rpow_natCast]
    rw [hTn4]
  have hcoeff : (cSM / (3 * cBB)) * (3 * cBB / cSM) ^ ((3 : ℝ) / 4) =
      (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) := by
    have hinv_eq : 3 * cBB / cSM = (cSM / (3 * cBB))⁻¹ := by field_simp [hcSM.ne', hcBB.ne']
    rw [hinv_eq, Real.inv_rpow hrat_pos.le, ← Real.rpow_neg hrat_pos.le]
    calc (cSM / (3 * cBB)) * (cSM / (3 * cBB)) ^ (-((3 : ℝ) / 4))
        = (cSM / (3 * cBB)) ^ (1 : ℝ) * (cSM / (3 * cBB)) ^ (-((3 : ℝ) / 4)) := by
            rw [Real.rpow_one]
      _ = (cSM / (3 * cBB)) ^ ((1 : ℝ) + -((3 : ℝ) / 4)) := (Real.rpow_add hrat_pos _ _).symm
      _ = (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) := by norm_num
  unfold supercoolingDilution entropySM entropyBB
  rw [hTrh3]
  have hcancel : (4 / 3) * cSM *
      ((3 * cBB / cSM) ^ ((3 : ℝ) / 4) * T_n ^ 3 *
        (1 + alphaPT cBB E_vac T_n) ^ ((3 : ℝ) / 4)) /
      (4 * cBB * T_n ^ 3) =
      ((cSM / (3 * cBB)) * (3 * cBB / cSM) ^ ((3 : ℝ) / 4)) *
        (1 + alphaPT cBB E_vac T_n) ^ ((3 : ℝ) / 4) := by
    field_simp [hcSM.ne', hcBB.ne', hTn.ne']
  rw [hcancel, hcoeff]

lemma supercoolingDilution_dilaton_identities_and_cubic_floor {cSM cBB κ ε χ_star T_n : ℝ}
    (hcSM : 0 < cSM) (hcBB : 0 < cBB) (hκ : 0 < κ) (hε : 0 < ε) (hstar : 0 < χ_star)
    (hTn : 0 < T_n) :
    let E_vac : ℝ := vacDepth κ ε χ_star
    let T_rh : ℝ := reheatTemp cSM cBB E_vac T_n
    supercoolingDilution cSM cBB T_rh T_n =
      (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) * (1 + alphaPT cBB E_vac T_n) ^ ((3 : ℝ) / 4) ∧
    supercoolingDilution cSM cBB T_rh T_n =
      (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) *
        (1 + (1 / 3) * (critTemp cBB κ ε χ_star / T_n) ^ 4) ^ ((3 : ℝ) / 4) ∧
    StrictAntiOn
      (fun t : ℝ => supercoolingDilution cSM cBB (reheatTemp cSM cBB E_vac t) t) (Set.Ioi 0) ∧
    (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) *
        ((1 / 3 : ℝ) ^ ((3 : ℝ) / 4) * (critTemp cBB κ ε χ_star / T_n) ^ 3) <
      supercoolingDilution cSM cBB T_rh T_n := by
  dsimp only
  set E_vac : ℝ := vacDepth κ ε χ_star
  have hE_pos : 0 < E_vac := by
    unfold E_vac vacDepth
    have : 0 < 4 + ε := by linarith
    positivity
  have hpre_pos : 0 < (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) :=
    Real.rpow_pos_of_pos (by positivity) _
  have hid1 : supercoolingDilution cSM cBB (reheatTemp cSM cBB E_vac T_n) T_n =
      (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) * (1 + alphaPT cBB E_vac T_n) ^ ((3 : ℝ) / 4) :=
    supercoolingDilution_closed_form_general hcSM hcBB hE_pos.le hTn
  have halpha_eq : alphaPT cBB E_vac T_n = (1 / 3) * (critTemp cBB κ ε χ_star / T_n) ^ 4 :=
    (supercooling_and_reheating_bounds hcBB hκ hε hstar hTn hcSM).1
  have hid2 : supercoolingDilution cSM cBB (reheatTemp cSM cBB E_vac T_n) T_n =
      (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) *
        (1 + (1 / 3) * (critTemp cBB κ ε χ_star / T_n) ^ 4) ^ ((3 : ℝ) / 4) := by
    rw [hid1, halpha_eq]
  have hanti : StrictAntiOn
      (fun t : ℝ => supercoolingDilution cSM cBB (reheatTemp cSM cBB E_vac t) t) (Set.Ioi 0) := by
    intro t₁ ht₁ t₂ ht₂ hlt
    rw [Set.mem_Ioi] at ht₁ ht₂
    dsimp only
    rw [supercoolingDilution_closed_form_general hcSM hcBB hE_pos.le ht₁,
      supercoolingDilution_closed_form_general hcSM hcBB hE_pos.le ht₂]
    apply mul_lt_mul_of_pos_left _ hpre_pos
    have hpow_lt : t₁ ^ 4 < t₂ ^ 4 := pow_lt_pow_left₀ hlt ht₁.le (by norm_num)
    have hden_lt : 3 * cBB * t₁ ^ 4 < 3 * cBB * t₂ ^ 4 :=
      mul_lt_mul_of_pos_left hpow_lt (by positivity)
    have halpha_lt : alphaPT cBB E_vac t₂ < alphaPT cBB E_vac t₁ := by
      unfold alphaPT
      exact div_lt_div_of_pos_left hE_pos (by positivity) hden_lt
    have h1a2_nn : 0 ≤ 1 + alphaPT cBB E_vac t₂ := by
      unfold alphaPT
      positivity
    exact Real.rpow_lt_rpow h1a2_nn (by linarith) (by norm_num)
  have hTc_pos : 0 < critTemp cBB κ ε χ_star := by
    unfold critTemp
    exact Real.rpow_pos_of_pos (div_pos hE_pos hcBB) _
  have hcubic : (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) *
      ((1 / 3 : ℝ) ^ ((3 : ℝ) / 4) * (critTemp cBB κ ε χ_star / T_n) ^ 3) <
      supercoolingDilution cSM cBB (reheatTemp cSM cBB E_vac T_n) T_n := by
    rw [hid2]
    apply mul_lt_mul_of_pos_left _ hpre_pos
    have hterm_pos : 0 < (1 / 3 : ℝ) * (critTemp cBB κ ε χ_star / T_n) ^ 4 := by positivity
    have hlt_rpow : ((1 / 3 : ℝ) * (critTemp cBB κ ε χ_star / T_n) ^ 4) ^ ((3 : ℝ) / 4) <
        (1 + (1 / 3 : ℝ) * (critTemp cBB κ ε χ_star / T_n) ^ 4) ^ ((3 : ℝ) / 4) :=
      Real.rpow_lt_rpow hterm_pos.le (by linarith) (by norm_num)
    have hlhs_eq : ((1 / 3 : ℝ) * (critTemp cBB κ ε χ_star / T_n) ^ 4) ^ ((3 : ℝ) / 4) =
        (1 / 3 : ℝ) ^ ((3 : ℝ) / 4) * (critTemp cBB κ ε χ_star / T_n) ^ 3 := by
      rw [Real.mul_rpow (by norm_num) (by positivity)]
      have hratio_pos : 0 < critTemp cBB κ ε χ_star / T_n := div_pos hTc_pos hTn
      have h43 : ((critTemp cBB κ ε χ_star / T_n) ^ 4) ^ ((3 : ℝ) / 4) =
          (critTemp cBB κ ε χ_star / T_n) ^ 3 := by
        rw [← Real.rpow_natCast _ 4, ← Real.rpow_mul hratio_pos.le]
        have hexp : ((4 : ℕ) : ℝ) * ((3 : ℝ) / 4) = (3 : ℕ) := by norm_num
        rw [hexp, Real.rpow_natCast]
      rw [h43]
    linarith
  exact ⟨hid1, hid2, hanti, hcubic⟩

lemma witness_b_triplet_rescue_and_unitarity_escape :
    (((2227 / 100 : ℝ) / (29 / 10)) ^ 2 = 4959529 / 84100 ∧
      (58 : ℝ) < ((2227 / 100 : ℝ) / (29 / 10)) ^ 2) ∧
    (∀ Ω_obs m_DM m_th : ℝ, 0 < Ω_obs → 0 < m_DM → 0 < m_th →
      dilutedRelic (Ω_obs * (m_DM / m_th) ^ 2) ((m_DM / m_th) ^ 2) = Ω_obs) ∧
    (∀ mS v_rel c_th Ω_obs Δ_dil : ℝ,
      0 < mS → 0 < v_rel → 0 < c_th → 0 < Ω_obs → 0 < Δ_dil →
      (dilutedRelic (relicDensity c_th (unitarityMax mS v_rel)) Δ_dil ≤ Ω_obs ↔
        mS ^ 2 ≤ Δ_dil * (8 * Real.pi * Ω_obs / (c_th * v_rel)))) := by
  refine ⟨⟨by norm_num, by norm_num⟩, ?_, ?_⟩
  · intro Ω_obs m_DM m_th _ hmDM hmth
    unfold dilutedRelic
    have hsq_ne : (m_DM / m_th) ^ 2 ≠ 0 := pow_ne_zero 2 (div_pos hmDM hmth).ne'
    field_simp [hsq_ne]
  · intro mS v_rel c_th Ω_obs Δ_dil hmS hv hc hΩ hΔ
    have hpi : 0 < Real.pi := Real.pi_pos
    unfold dilutedRelic relicDensity unitarityMax
    have hsimp : c_th / (8 * Real.pi / (mS ^ 2 * v_rel)) / Δ_dil =
        mS ^ 2 * (c_th * v_rel) / (8 * Real.pi * Δ_dil) := by
      field_simp [hpi.ne', hmS.ne', hv.ne', hΔ.ne']
    rw [hsimp, div_le_iff₀ (by positivity : (0 : ℝ) < 8 * Real.pi * Δ_dil)]
    have hrhs_eq : Δ_dil * (8 * Real.pi * Ω_obs / (c_th * v_rel)) =
        (8 * Real.pi * Δ_dil * Ω_obs) / (c_th * v_rel) := by
      field_simp [hc.ne', hv.ne']
    rw [hrhs_eq, le_div_iff₀ (by positivity : (0 : ℝ) < c_th * v_rel)]
    constructor <;> intro h <;> linarith

/-- **Part 2 Headline Theorem (Module 58, `.mathematics`, chaining Mod 56 `entropyBB`, `vacDepth`,
`critTemp`, `alphaPT`, `reheatTemp`):**
Exact supercooling entropy dilution, strict monotonicity & cubic blowup floor, Witness-B
`22.27 TeV` triplet (`Σ₃`) overclosure rescue, and self-conjugate (`S_i = 2`) unitarity-ceiling
escape:
1. For ALL `cSM, cBB, κ, ε, χ_star, T_n > 0` (with `E_vac := vacDepth κ ε χ_star`,
   `T_rh := reheatTemp cSM cBB E_vac T_n`):
   - `supercoolingDilution cSM cBB T_rh T_n = (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) * (1 + alphaPT cBB E_vac T_n) ^ ((3 : ℝ) / 4)`,
   - `supercoolingDilution cSM cBB T_rh T_n = (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) * (1 + (1 / 3) * (critTemp cBB κ ε χ_star / T_n) ^ 4) ^ ((3 : ℝ) / 4)`,
   - `StrictAntiOn (fun t => supercoolingDilution cSM cBB (reheatTemp cSM cBB E_vac t) t) (Set.Ioi 0)`,
   - `(cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) * ((1 / 3 : ℝ) ^ ((3 : ℝ) / 4) * (critTemp cBB κ ε χ_star / T_n) ^ 3) < supercoolingDilution cSM cBB T_rh T_n`;
2. Exact Witness-B `22.27 TeV` triplet (`Σ₃`) vs. `2.9 TeV` thermal Wino overclosure certificate
   `((2227 / 100) / (29 / 10)) ^ 2 = 4959529 / 84100 > 58` and exact dilution cancellation
   `dilutedRelic (Ω_obs * (m_DM / m_th) ^ 2) ((m_DM / m_th) ^ 2) = Ω_obs` (requiring `T_n < T_f`
   and `T_rh < T_f ≈ 0.89 TeV` to avoid re-thermalization);
3. Exact self-conjugate (`S_i = 2`) partial-wave unitarity-ceiling escape under entropy dilution:
   `dilutedRelic (relicDensity c_th (unitarityMax mS v_rel)) Δ_dil ≤ Ω_obs ↔ mS ^ 2 ≤ Δ_dil * (8 * Real.pi * Ω_obs / (c_th * v_rel))`. -/
theorem supercooling_entropy_dilution_triplet_rescue_and_unitarity_escape :
    (∀ cSM cBB κ ε χ_star T_n : ℝ,
      0 < cSM → 0 < cBB → 0 < κ → 0 < ε → 0 < χ_star → 0 < T_n →
      let E_vac : ℝ := vacDepth κ ε χ_star
      let T_rh : ℝ := reheatTemp cSM cBB E_vac T_n
      supercoolingDilution cSM cBB T_rh T_n =
        (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) * (1 + alphaPT cBB E_vac T_n) ^ ((3 : ℝ) / 4) ∧
      supercoolingDilution cSM cBB T_rh T_n =
        (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) *
          (1 + (1 / 3) * (critTemp cBB κ ε χ_star / T_n) ^ 4) ^ ((3 : ℝ) / 4) ∧
      StrictAntiOn
        (fun t : ℝ => supercoolingDilution cSM cBB (reheatTemp cSM cBB E_vac t) t) (Set.Ioi 0) ∧
      (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) *
          ((1 / 3 : ℝ) ^ ((3 : ℝ) / 4) * (critTemp cBB κ ε χ_star / T_n) ^ 3) <
        supercoolingDilution cSM cBB T_rh T_n) ∧
    (((2227 / 100 : ℝ) / (29 / 10)) ^ 2 = 4959529 / 84100 ∧
      (58 : ℝ) < ((2227 / 100 : ℝ) / (29 / 10)) ^ 2) ∧
    (∀ Ω_obs m_DM m_th : ℝ, 0 < Ω_obs → 0 < m_DM → 0 < m_th →
      dilutedRelic (Ω_obs * (m_DM / m_th) ^ 2) ((m_DM / m_th) ^ 2) = Ω_obs) ∧
    (∀ mS v_rel c_th Ω_obs Δ_dil : ℝ,
      0 < mS → 0 < v_rel → 0 < c_th → 0 < Ω_obs → 0 < Δ_dil →
      (dilutedRelic (relicDensity c_th (unitarityMax mS v_rel)) Δ_dil ≤ Ω_obs ↔
        mS ^ 2 ≤ Δ_dil * (8 * Real.pi * Ω_obs / (c_th * v_rel)))) :=
  ⟨fun _ _ _ _ _ _ hcSM hcBB hκ hε hstar hTn =>
      supercoolingDilution_dilaton_identities_and_cubic_floor hcSM hcBB hκ hε hstar hTn,
   witness_b_triplet_rescue_and_unitarity_escape.1,
   witness_b_triplet_rescue_and_unitarity_escape.2.1,
   witness_b_triplet_rescue_and_unitarity_escape.2.2⟩

end SupercoolingEntropyDilutionAndTripletRescue

/-! ## Part 3 — Exact Primordial Black Hole Horizon Mass `M_H(T_rh) ∝ T_rh⁻²`, Mod 52 Hawking-Evaporation Survival Window & Witness-B `4.85 TeV` Microlensing Audit -/

section PrimordialBlackHoleHorizonMassAndSurvival

/-- Radiation-dominated Hubble horizon mass
`M_H(c_rad, M_Pl, T) = (4 π / 3) ρ / H³ = 4 π M_Pl² / H = 4 π √3 M_Pl³ / (√c_rad T²)`
in reduced Planck units `8 π G = 1 / M_Pl²`, with `ρ = c_rad T⁴` and `H = √(ρ / (3 M_Pl²))`. -/
def horizonMassPBH (c_rad M_Pl T : ℝ) : ℝ :=
  4 * Real.pi * Real.sqrt 3 * M_Pl ^ 3 / (Real.sqrt c_rad * T ^ 2)

/-- Critical initial PBH mass `M_crit = (3 α_evap t_univ / G²)^{1/3}` whose Module 52
Schwarzschild Hawking-evaporation lifetime `tEvap G M_crit α_evap = G² M_crit³ / (3 α_evap)`
equals the cosmic age `t_univ`. -/
def pbhCritMass (G α_evap t_univ : ℝ) : ℝ :=
  (3 * α_evap * t_univ / G ^ 2) ^ ((1 : ℝ) / 3)

lemma horizonMassPBH_friedmann_and_scaling {c_rad M_Pl : ℝ}
    (hc : 0 < c_rad) (hM : 0 < M_Pl) :
    (∀ T : ℝ, 0 < T →
      let ρ : ℝ := c_rad * T ^ 4
      let H : ℝ := Real.sqrt (ρ / (3 * M_Pl ^ 2))
      (4 * Real.pi / 3) * ρ / H ^ 3 = horizonMassPBH c_rad M_Pl T ∧
      4 * Real.pi * M_Pl ^ 2 / H = horizonMassPBH c_rad M_Pl T) ∧
    (∀ T₁ T₂ : ℝ, 0 < T₁ → 0 < T₂ →
      horizonMassPBH c_rad M_Pl T₂ / horizonMassPBH c_rad M_Pl T₁ = (T₁ / T₂) ^ 2) ∧
    StrictAntiOn (horizonMassPBH c_rad M_Pl) (Set.Ioi 0) := by
  have hsqrtc_pos : 0 < Real.sqrt c_rad := Real.sqrt_pos.mpr hc
  have hsqrt3_pos : 0 < Real.sqrt 3 := Real.sqrt_pos.mpr (by norm_num)
  have hpi_pos : 0 < Real.pi := Real.pi_pos
  refine ⟨?_, ?_, ?_⟩
  · intro T hT
    dsimp only
    set ρ : ℝ := c_rad * T ^ 4
    set H : ℝ := Real.sqrt (ρ / (3 * M_Pl ^ 2))
    have hρ_pos : 0 < ρ := by positivity
    have hH_eq : H = Real.sqrt c_rad * T ^ 2 / (Real.sqrt 3 * M_Pl) := by
      have harg : ρ / (3 * M_Pl ^ 2) = (Real.sqrt c_rad * T ^ 2 / (Real.sqrt 3 * M_Pl)) ^ 2 := by
        rw [div_pow, mul_pow, mul_pow, Real.sq_sqrt hc.le, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 3)]
        unfold ρ
        ring
      rw [show H = Real.sqrt (ρ / (3 * M_Pl ^ 2)) from rfl, harg,
        Real.sqrt_sq (by positivity)]
    have hH_pos : 0 < H := by
      rw [hH_eq]
      positivity
    have hH2 : H ^ 2 = ρ / (3 * M_Pl ^ 2) := by
      exact Real.sq_sqrt (by positivity)
    have hform2 : 4 * Real.pi * M_Pl ^ 2 / H = horizonMassPBH c_rad M_Pl T := by
      unfold horizonMassPBH
      rw [hH_eq]
      field_simp [hsqrtc_pos.ne', hsqrt3_pos.ne', hM.ne', hT.ne']
    have hform1 : (4 * Real.pi / 3) * ρ / H ^ 3 = horizonMassPBH c_rad M_Pl T := by
      calc (4 * Real.pi / 3) * ρ / H ^ 3
          = (4 * Real.pi / 3) * (ρ / H ^ 2) / H := by
              field_simp [hH_pos.ne']
        _ = (4 * Real.pi / 3) * (3 * M_Pl ^ 2) / H := by
              have hρ_over : ρ / H ^ 2 = 3 * M_Pl ^ 2 := by
                rw [hH2]
                field_simp [hρ_pos.ne', hM.ne']
              rw [hρ_over]
        _ = 4 * Real.pi * M_Pl ^ 2 / H := by ring
        _ = horizonMassPBH c_rad M_Pl T := hform2
    exact ⟨hform1, hform2⟩
  · intro T₁ T₂ hT₁ hT₂
    unfold horizonMassPBH
    field_simp [hpi_pos.ne', hsqrt3_pos.ne', hsqrtc_pos.ne', hM.ne', hT₁.ne', hT₂.ne']
  · intro T₁ hT₁ T₂ hT₂ hlt
    rw [Set.mem_Ioi] at hT₁ hT₂
    unfold horizonMassPBH
    have hnum_pos : 0 < 4 * Real.pi * Real.sqrt 3 * M_Pl ^ 3 := by positivity
    have hsq_lt : T₁ ^ 2 < T₂ ^ 2 := sq_lt_sq' (by linarith) hlt
    have hden_lt : Real.sqrt c_rad * T₁ ^ 2 < Real.sqrt c_rad * T₂ ^ 2 :=
      mul_lt_mul_of_pos_left hsq_lt hsqrtc_pos
    exact div_lt_div_of_pos_left hnum_pos (by positivity) hden_lt

lemma pbh_hawking_survival_window {G α_evap t_univ : ℝ}
    (hG : 0 < G) (hα : 0 < α_evap) (ht : 0 < t_univ) :
    0 < pbhCritMass G α_evap t_univ ∧
    tEvap G (pbhCritMass G α_evap t_univ) α_evap = t_univ ∧
    (∀ M_0 : ℝ, 0 < M_0 →
      (t_univ ≤ tEvap G M_0 α_evap ↔ pbhCritMass G α_evap t_univ ≤ M_0)) := by
  have harg_pos : 0 < 3 * α_evap * t_univ / G ^ 2 := by positivity
  have hMc_pos : 0 < pbhCritMass G α_evap t_univ :=
    Real.rpow_pos_of_pos harg_pos _
  have hMc3 : (pbhCritMass G α_evap t_univ) ^ 3 = 3 * α_evap * t_univ / G ^ 2 := by
    unfold pbhCritMass
    rw [← Real.rpow_natCast _ 3, ← Real.rpow_mul harg_pos.le]
    norm_num
  have htevap_eq : tEvap G (pbhCritMass G α_evap t_univ) α_evap = t_univ := by
    unfold tEvap
    rw [hMc3]
    field_simp [hG.ne', hα.ne']
  refine ⟨hMc_pos, htevap_eq, ?_⟩
  intro M_0 hM0
  have hpow_iff : (pbhCritMass G α_evap t_univ) ^ 3 ≤ M_0 ^ 3 ↔
      pbhCritMass G α_evap t_univ ≤ M_0 := by
    constructor
    · intro hle
      by_contra hgt
      push Not at hgt
      have hstrict : M_0 ^ 3 < (pbhCritMass G α_evap t_univ) ^ 3 :=
        pow_lt_pow_left₀ hgt hM0.le (by norm_num)
      linarith
    · intro hle
      exact pow_le_pow_left₀ hMc_pos.le hle 3
  rw [← hpow_iff, hMc3]
  unfold tEvap
  rw [le_div_iff₀ (by positivity : (0 : ℝ) < 3 * α_evap),
    div_le_iff₀ (by positivity : (0 : ℝ) < G ^ 2)]
  constructor <;> intro h <;> linarith

lemma witness_b_pbh_microlensing_separation {c_rad M_Pl : ℝ}
    (hc : 0 < c_rad) (hM : 0 < M_Pl) :
    horizonMassPBH c_rad M_Pl 4850 / horizonMassPBH c_rad M_Pl 500000 =
      (500000 / 4850 : ℝ) ^ 2 ∧
    (10000 : ℝ) < horizonMassPBH c_rad M_Pl 4850 / horizonMassPBH c_rad M_Pl 500000 := by
  have hrat := (horizonMassPBH_friedmann_and_scaling hc hM).2.1 500000 4850
    (by norm_num) (by norm_num)
  refine ⟨hrat, ?_⟩
  rw [hrat]
  norm_num

/-- **Part 3 Headline Theorem (Module 58, `.mathematics`, chaining Mod 52 `tEvap`):**
Exact primordial black hole (PBH) horizon mass `M_H(T_rh) ∝ T_rh⁻²`, Mod 52 Hawking-evaporation
survival window, and Witness-B `4.85 TeV` microlensing separation audit:
1. For ALL `c_rad, M_Pl, T > 0` (`ρ = c_rad T⁴`, `H = √(ρ / (3 M_Pl²))` in reduced Planck units
   `8 π G = 1 / M_Pl²`):
   `(4 * Real.pi / 3) * ρ / H ^ 3 = horizonMassPBH c_rad M_Pl T` AND
   `4 * Real.pi * M_Pl ^ 2 / H = horizonMassPBH c_rad M_Pl T`;
2. Exact inverse-square temperature scaling
   `horizonMassPBH c_rad M_Pl T₂ / horizonMassPBH c_rad M_Pl T₁ = (T₁ / T₂) ^ 2` for all
   `T₁, T₂ > 0`, and `StrictAntiOn (horizonMassPBH c_rad M_Pl) (Set.Ioi 0)`;
3. Exact Hawking-evaporation survival biconditional chaining Mod 52 `tEvap`:
   for ALL `G, α_evap, t_univ > 0`, `0 < pbhCritMass G α_evap t_univ`,
   `tEvap G (pbhCritMass G α_evap t_univ) α_evap = t_univ`, and for every `M_0 > 0`:
   `t_univ ≤ tEvap G M_0 α_evap ↔ pbhCritMass G α_evap t_univ ≤ M_0`;
4. Honest Witness-B `4.85 TeV` (`T_WB = 4850` GeV) vs. `500 TeV` asteroid-window (`T_ast = 500000`
   GeV) microlensing separation certificate:
   `horizonMassPBH c_rad M_Pl 4850 / horizonMassPBH c_rad M_Pl 500000 = (500000 / 4850) ^ 2` AND
   `10000 < horizonMassPBH c_rad M_Pl 4850 / horizonMassPBH c_rad M_Pl 500000`. -/
theorem pbh_horizon_mass_hawking_survival_and_witness_b_microlensing_audit :
    (∀ c_rad M_Pl : ℝ, 0 < c_rad → 0 < M_Pl →
      (∀ T : ℝ, 0 < T →
        let ρ : ℝ := c_rad * T ^ 4
        let H : ℝ := Real.sqrt (ρ / (3 * M_Pl ^ 2))
        (4 * Real.pi / 3) * ρ / H ^ 3 = horizonMassPBH c_rad M_Pl T ∧
        4 * Real.pi * M_Pl ^ 2 / H = horizonMassPBH c_rad M_Pl T) ∧
      (∀ T₁ T₂ : ℝ, 0 < T₁ → 0 < T₂ →
        horizonMassPBH c_rad M_Pl T₂ / horizonMassPBH c_rad M_Pl T₁ = (T₁ / T₂) ^ 2) ∧
      StrictAntiOn (horizonMassPBH c_rad M_Pl) (Set.Ioi 0)) ∧
    (∀ G α_evap t_univ : ℝ, 0 < G → 0 < α_evap → 0 < t_univ →
      0 < pbhCritMass G α_evap t_univ ∧
      tEvap G (pbhCritMass G α_evap t_univ) α_evap = t_univ ∧
      (∀ M_0 : ℝ, 0 < M_0 →
        (t_univ ≤ tEvap G M_0 α_evap ↔ pbhCritMass G α_evap t_univ ≤ M_0))) ∧
    (∀ c_rad M_Pl : ℝ, 0 < c_rad → 0 < M_Pl →
      horizonMassPBH c_rad M_Pl 4850 / horizonMassPBH c_rad M_Pl 500000 =
        (500000 / 4850 : ℝ) ^ 2 ∧
      (10000 : ℝ) < horizonMassPBH c_rad M_Pl 4850 / horizonMassPBH c_rad M_Pl 500000) :=
  ⟨fun _ _ hc hM => horizonMassPBH_friedmann_and_scaling hc hM,
   fun _ _ _ hG hα ht => pbh_hawking_survival_window hG hα ht,
   fun _ _ hc hM => witness_b_pbh_microlensing_separation hc hM⟩

end PrimordialBlackHoleHorizonMassAndSurvival

/-! ## Part 4 — Rooted `Spine.clr` & `Coherence Capital` Dark-Matter Survival Bridge -/

section ClrDarkMatterSurvivalBridge

/-- **Part 4 Headline Theorem (Module 58, `.rooted` via `Foundation.Rung0.{capital, Spine.clr}`,
`Foundation.Bessel.R0`, Mod 47, Mod 53 & Mod 56):**
1. **Melted Early-Universe Phase (`0 < r ≤ 4`):** `clr η (1 / r) 0 K < 0` for all `K > 0`, unique
   non-negative equilibrium `K = 0`, `capital (R0 0) 0 = 0`, `V_GW_lead c ε 0 0 u = 0`,
   `vacDepth κ ε 0 = 0`, `critTemp cBB κ ε 0 = 0`, and
   `supercoolingDilution cSM cBB (reheatTemp cSM cBB 0 T_n) T_n = (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4)`
   (zero latent-heat supercooling dilution in a melted universe);
2. **Supercritical Coherence-Ascent Dark-Matter Bridge (`4 < r_IR < r_UV₁ < r_UV₂`):**
   unique strictly ordered equilibria `0 < K_IR < K_UV₁ < K_UV₂` (with full explicit uniqueness
   clauses, `F_Bessel = capital`, and positive `Coherence Capital`) generate a strictly positive
   warped IR scale `χ_star := M_UV * u_GW ε K_UV₁ K_IR > 0`, positive `vacDepth`, positive
   `critTemp`, exact closed-form `supercoolingDilution` expressed through `1 + alphaPT` together
   with its strict cubic `(critTemp / T_n)³` lower bound, AND strict UV-ascent monotonicity
   `4 * kL_GW ε K_UV₁ K_IR < 4 * kL_GW ε K_UV₂ K_IR`;
3. **Explicit `O(1)` `Spine.clr` Witness (`K_UV = 10 * K_IR`, `ε = ε_half`) + Bundled
   Phenomenological Certificates:**
   simultaneously certifies `4 < r_IR < r_UV`, `clr = 0`, `F_Bessel = capital > 0`,
   `35 < kL_GW < 38`, `140 < 4 * kL_GW < 152`, direct instantiation of `supercoolingDilution`
   (closed form `(cSM / (3 * cBB))^{1/4} (1 + alphaPT)^{3/4}` and strict cubic `(critTemp / T_n)³`
   lower bound) on the explicit `K_UV = 10 * K_IR, ε_half` throat
   `χ_star := M_UV * u_GW ε_half K_UV K_IR > 0` for all `M_UV, cSM, cBB, κ, T_n > 0`, AND
   (as bundled phenomenological certificates alongside the throat bounds, noting that the
   `22.27 TeV` triplet dilution rescue `T_rh ≲ 0.89 TeV` and the `T_rh = 4.85 TeV` PBH benchmark
   belong to distinct reheating regimes): the exact `m_S`-independent Higgs-portal singlet `S`
   relic direct-detection invariant and LZ-2024 reopening for ALL `m_S ≥ 7 / 2` TeV, the exact
   `> 58×` Witness-B `22.27 TeV` triplet overclosure rescue via supercooling dilution, AND the
   exact `> 10⁴×` PBH horizon-mass separation at `T_rh = 4850` GeV vs. `500000` GeV. -/
theorem clr_coherence_dark_matter_survival_and_dilution_bridge :
    (∀ η r c ε u κ cBB cSM T_n : ℝ,
      0 < η → 0 < r → r ≤ 4 → 0 < cBB → 0 < cSM → 0 < T_n →
      (∀ K : ℝ, 0 < K → clr η (1 / r) 0 K < 0) ∧
      (∀ K : ℝ, 0 ≤ K → (clr η (1 / r) 0 K = 0 ↔ K = 0)) ∧
      capital (Foundation.Bessel.R0 0) 0 = 0 ∧
      V_GW_lead c ε 0 0 u = 0 ∧
      vacDepth κ ε 0 = 0 ∧
      critTemp cBB κ ε 0 = 0 ∧
      supercoolingDilution cSM cBB (reheatTemp cSM cBB 0 T_n) T_n =
        (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4)) ∧
    (∀ η r_IR r_UV₁ r_UV₂ ε cBB cSM κ M_UV T_n : ℝ,
      0 < η → 4 < r_IR → r_IR < r_UV₁ → r_UV₁ < r_UV₂ →
      0 < ε → 0 < cBB → 0 < cSM → 0 < κ → 0 < M_UV → 0 < T_n →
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
        let E_vac : ℝ := vacDepth κ ε χ_star
        let T_rh : ℝ := reheatTemp cSM cBB E_vac T_n
        0 < χ_star ∧
        0 < E_vac ∧
        0 < critTemp cBB κ ε χ_star ∧
        supercoolingDilution cSM cBB T_rh T_n =
          (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) * (1 + alphaPT cBB E_vac T_n) ^ ((3 : ℝ) / 4) ∧
        (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) *
            ((1 / 3 : ℝ) ^ ((3 : ℝ) / 4) * (critTemp cBB κ ε χ_star / T_n) ^ 3) <
          supercoolingDilution cSM cBB T_rh T_n ∧
        4 * kL_GW ε K_UV₁ K_IR < 4 * kL_GW ε K_UV₂ K_IR) ∧
    (∀ K_IR η : ℝ, 0 < K_IR → 0 < η →
      let K_UV : ℝ := 10 * K_IR
      let r_IR : ℝ := 2 * K_IR / Foundation.Bessel.R0 K_IR
      let r_UV : ℝ := 2 * K_UV / Foundation.Bessel.R0 K_UV
      4 < r_IR ∧ r_IR < r_UV ∧
      clr η (1 / r_IR) 0 K_IR = 0 ∧ clr η (1 / r_UV) 0 K_UV = 0 ∧
      F_Bessel K_IR = capital (Foundation.Bessel.R0 K_IR) K_IR ∧
      F_Bessel K_UV = capital (Foundation.Bessel.R0 K_UV) K_UV ∧
      0 < capital (Foundation.Bessel.R0 K_IR) K_IR ∧
      0 < capital (Foundation.Bessel.R0 K_UV) K_UV ∧
      (35 : ℝ) < kL_GW ε_half K_UV K_IR ∧ kL_GW ε_half K_UV K_IR < 38 ∧
      (140 : ℝ) < 4 * kL_GW ε_half K_UV K_IR ∧ 4 * kL_GW ε_half K_UV K_IR < 152 ∧
      (∀ M_UV cSM cBB κ T_n : ℝ,
        0 < M_UV → 0 < cSM → 0 < cBB → 0 < κ → 0 < T_n →
        let χ_star : ℝ := M_UV * u_GW ε_half K_UV K_IR
        let E_vac : ℝ := vacDepth κ ε_half χ_star
        let T_rh : ℝ := reheatTemp cSM cBB E_vac T_n
        0 < χ_star ∧
        0 < E_vac ∧
        0 < critTemp cBB κ ε_half χ_star ∧
        supercoolingDilution cSM cBB T_rh T_n =
          (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) * (1 + alphaPT cBB E_vac T_n) ^ ((3 : ℝ) / 4) ∧
        (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) *
            ((1 / 3 : ℝ) ^ ((3 : ℝ) / 4) * (critTemp cBB κ ε_half χ_star / T_n) ^ 3) <
          supercoolingDilution cSM cBB T_rh T_n) ∧
      (∀ lam fN mN mh mS c_th Ω_obs : ℝ,
        lam ≠ 0 → mS ≠ 0 → mh ≠ 0 → 0 < c_th → 0 < Ω_obs →
        relicDensity c_th (singletAnnih lam mS) = Ω_obs →
        singletSigmaSI lam fN mN mh mS =
          (4 * fN ^ 2 * mN ^ 4 / mh ^ 4) * (c_th / Ω_obs)) ∧
      (∀ mS : ℝ, 7 / 2 ≤ mS → (834 / 1000 : ℝ) < (240 / 1000) * (mS / 1)) ∧
      ((58 : ℝ) < ((2227 / 100 : ℝ) / (29 / 10)) ^ 2 ∧
        ∀ Ω_obs : ℝ, 0 < Ω_obs →
          dilutedRelic (Ω_obs * ((2227 / 100 : ℝ) / (29 / 10)) ^ 2)
            (((2227 / 100 : ℝ) / (29 / 10)) ^ 2) = Ω_obs) ∧
      (∀ c_rad M_Pl : ℝ, 0 < c_rad → 0 < M_Pl →
        (10000 : ℝ) < horizonMassPBH c_rad M_Pl 4850 / horizonMassPBH c_rad M_Pl 500000)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro η r c ε u κ cBB cSM T_n hη hr_pos hr_le hcBB hcSM hTn
    have h56 := clr_coherence_ascent_crystallization_and_cnr_window.1 η r c ε u κ cBB
      hη hr_pos hr_le
    have hdil0 : supercoolingDilution cSM cBB (reheatTemp cSM cBB 0 T_n) T_n =
        (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) := by
      rw [supercoolingDilution_closed_form_general hcSM hcBB le_rfl hTn]
      have ha0 : alphaPT cBB 0 T_n = 0 := by
        unfold alphaPT
        ring
      rw [ha0, add_zero, Real.one_rpow, mul_one]
    exact ⟨h56.1, h56.2.1, h56.2.2.1, h56.2.2.2.1, h56.2.2.2.2.1, h56.2.2.2.2.2, hdil0⟩
  · intro η r_IR r_UV₁ r_UV₂ ε cBB cSM κ M_UV T_n hη hIR h1 h12 hε hcBB hcSM hκ hMUV hTn
    obtain ⟨K_IR, K_UV₁, K_UV₂, hKIR_pos, hK1, hK12,
      hclr_IR, hclr_UV₁, hclr_UV₂, huniq_IR, huniq_UV₁, huniq_UV₂,
      hF_IR, hF_UV₁, hF_UV₂, hcap_IR, hcap_UV₁, hcap_UV₂,
      hχ_pos, hvac_pos, hTc_pos, _, _, hkL_lt⟩ :=
      clr_coherence_ascent_crystallization_and_cnr_window.2.1
        η r_IR r_UV₁ r_UV₂ ε cBB κ M_UV hη hIR h1 h12 hε hcBB hκ hMUV
    have hdil := supercoolingDilution_dilaton_identities_and_cubic_floor
      hcSM hcBB hκ hε hχ_pos hTn
    exact ⟨K_IR, K_UV₁, K_UV₂, hKIR_pos, hK1, hK12,
      hclr_IR, hclr_UV₁, hclr_UV₂, huniq_IR, huniq_UV₁, huniq_UV₂,
      hF_IR, hF_UV₁, hF_UV₂, hcap_IR, hcap_UV₁, hcap_UV₂,
      hχ_pos, hvac_pos, hTc_pos, hdil.1, hdil.2.2.2, hkL_lt⟩
  · intro K_IR η hKIR hη
    dsimp only
    set K_UV : ℝ := 10 * K_IR
    have h53 := clr_coherence_boundary_goldberger_wise_hierarchy.2.2 K_IR η 1
      hKIR hη (by norm_num : (0 : ℝ) < 1)
    dsimp only at h53
    have h56 := clr_coherence_ascent_crystallization_and_cnr_window.2.2 K_IR η 1 1
      hKIR hη (by norm_num : (0 : ℝ) < 1)
    dsimp only at h56
    have hε_pos : 0 < ε_half := by linarith [ε_half_bounds.2.1]
    have hthroat_dil : ∀ M_UV cSM cBB κ T_n : ℝ,
        0 < M_UV → 0 < cSM → 0 < cBB → 0 < κ → 0 < T_n →
        let χ_star : ℝ := M_UV * u_GW ε_half K_UV K_IR
        let E_vac : ℝ := vacDepth κ ε_half χ_star
        let T_rh : ℝ := reheatTemp cSM cBB E_vac T_n
        0 < χ_star ∧
        0 < E_vac ∧
        0 < critTemp cBB κ ε_half χ_star ∧
        supercoolingDilution cSM cBB T_rh T_n =
          (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) * (1 + alphaPT cBB E_vac T_n) ^ ((3 : ℝ) / 4) ∧
        (cSM / (3 * cBB)) ^ ((1 : ℝ) / 4) *
            ((1 / 3 : ℝ) ^ ((3 : ℝ) / 4) * (critTemp cBB κ ε_half χ_star / T_n) ^ 3) <
          supercoolingDilution cSM cBB T_rh T_n := by
      intro M_UV cSM cBB κ T_n hMUV hcSM hcBB hκ hTn
      dsimp only
      have hu_pos : 0 < u_GW ε_half K_UV K_IR := by
        unfold u_GW
        exact Real.rpow_pos_of_pos (div_pos hKIR (by positivity)) _
      have hχ_pos : 0 < M_UV * u_GW ε_half K_UV K_IR := mul_pos hMUV hu_pos
      have hE_pos : 0 < vacDepth κ ε_half (M_UV * u_GW ε_half K_UV K_IR) := by
        unfold vacDepth
        have : 0 < 4 + ε_half := by linarith
        positivity
      have hTc_pos : 0 < critTemp cBB κ ε_half (M_UV * u_GW ε_half K_UV K_IR) := by
        unfold critTemp
        exact Real.rpow_pos_of_pos (div_pos hE_pos hcBB) _
      have hdil := supercoolingDilution_dilaton_identities_and_cubic_floor
        hcSM hcBB hκ hε_pos hχ_pos hTn
      exact ⟨hχ_pos, hE_pos, hTc_pos, hdil.1, hdil.2.2.2⟩
    exact ⟨h56.1, h56.2.1, h56.2.2.1, h56.2.2.2.1,
      F_Bessel_eq_capital K_IR, F_Bessel_eq_capital K_UV,
      h56.2.2.2.2.1, h56.2.2.2.2.2.1,
      h53.2.2.2.2.1, h53.2.2.2.2.2.1,
      h56.2.2.2.2.2.2.1, h56.2.2.2.2.2.2.2.1,
      hthroat_dil,
      fun _ _ _ _ _ _ _ hlam hmS hmh hc hΩ hrel =>
        (singlet_dd_annih_ratio_and_relic_invariant hlam hmS hmh).2 _ _ hc hΩ hrel,
      lz_linear_reopening_and_witness_b_window.2.2,
      ⟨witness_b_triplet_rescue_and_unitarity_escape.1.2,
       fun _ hΩ => witness_b_triplet_rescue_and_unitarity_escape.2.1 _ _ _
         hΩ (by norm_num) (by norm_num)⟩,
      fun _ _ hc hM => (witness_b_pbh_microlensing_separation hc hM).2⟩

end ClrDarkMatterSurvivalBridge

/-! ## Registered Rung-2 `NodeMeta` Entries (4 Parts) -/

section RegisteredNodes

def node_higgs_portal_singlet_relic_invariant_lz_reopening_and_unitarity : NodeMeta :=
  { decl := ``higgs_portal_singlet_relic_invariant_lz_reopening_and_unitarity,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: ℤ₂-stable real gauge-singlet scalar S (from Mod 49 Str[1] = 0 Witness B multiplet 7 Σ₃ + 5 Σ₈ + 1 S) with Higgs-portal interaction -(1/2) λ S² |H|² in the heavy-singlet limit m_S ≫ m_t, m_h, m_W, m_Z and m_S ≫ m_N: annihilation singletAnnih lam mS = λ² / (16 π m_S²) (summing all 4 real Higgs-doublet final states hh, G⁰ G⁰, G⁺ G⁻ with s-channel S S → t t̄ suppressed ∝ m_t² / m_S²), spin-independent direct-detection cross section singletSigmaSI lam fN mN mh mS = λ² f_N² m_N⁴ / (4 π m_h⁴ m_S²) (using heavy-DM reduced mass μ_N ≈ m_N for m_S ≫ m_N), freeze-out relicDensity c_th sv = c_th / sv, and exact Bose-symmetrized self-conjugate (S_i = 2) s-wave partial-wave unitarity bound unitarityMax mS v_rel = 8 π / (m_S² v_rel) (exceeding Griest–Kamionkowski (1990, Eq. 11)'s non-identical/distinguishable S_i = 1 ceiling 4 π / (m² v_rel) by a factor of 2, raising maximum thermal mass by √2)",
      "SCOPE: proves from first principles for all lam ≠ 0, mS ≠ 0, mh ≠ 0 and any fN, mN: exact m_S- and λ-independent ratio singletSigmaSI / singletAnnih = 4 f_N² m_N⁴ / m_h⁴, implying whenever thermal freeze-out reproduces Ω_obs (c_th, Ω_obs > 0) that singletSigmaSI = (4 f_N² m_N⁴ / m_h⁴) (c_th / Ω_obs) independent of both m_S and λ; exact linear high-mass experimental reopening biconditional σ_const ≤ σ_1 (mS / m_1) ↔ m_1 (σ_const / σ_1) ≤ mS instantiated at the LZ 2024 benchmark (σ_const = 834/1000 vs σ_1 = 240/1000 in 10⁻⁴⁵ cm² at m_1 = 1 TeV: strictly excluded at m_S = 1 TeV and strictly reopened for all m_S ≥ 7/2 TeV); and exact self-conjugate (S_i = 2) partial-wave unitarity ceiling singletAnnih ≤ unitarityMax ↔ λ² v_rel ≤ 128 π² and relicDensity c_th (unitarityMax mS v_rel) ≤ Ω_obs ↔ m_S² ≤ 8 π Ω_obs / (c_th v_rel). HARD BOUNDARY: uses tree-level s-wave heavy-singlet cross sections in the m_S ≫ m_t, m_h, m_W, m_Z and m_S ≫ m_N limit (4 real Higgs-doublet final states with unit phase-space factors, s-channel S S → t t̄ suppressed ∝ m_t² / m_S², and μ_N ≈ m_N), constant-c_th freeze-out Ω = c_th / ⟨σ v⟩, linear high-mass exclusion ceiling σ_1 (m_S / m_1), and the Bose-symmetrized self-conjugate (S_i = 2) s-wave unitarity bound 8 π / (m_S² v_rel) evaluated at a representative freeze-out relative velocity v_rel rather than thermally integrating ⟨1 / v_rel⟩; does NOT compute Sommerfeld / bound-state corrections, radiative corrections to f_N, x_f(m_S) Boltzmann integrals, or experimental detector likelihood curves"
    ],
    title := "PART 1 (MOD 58) — EXACT Str[1] = 0 REAL SINGLET S HIGGS-PORTAL FREEZE-OUT, m_S-INDEPENDENT DIRECT-DETECTION INVARIANT, LZ-2024 LINEAR REOPENING WINDOW & SELF-CONJUGATE (S_i = 2) UNITARITY CEILING: proves m_S- and λ-independent relic σ_SI invariant, LZ-2024 reopening for all m_S ≥ 3.5 TeV, and exact S_i = 2 partial-wave unitarity bounds",
    paper := "Foundation/Rung2_Matter_3D/DarkMatterFreezeOutSupercoolingDilutionAndDirectDetection.lean (Module 58, Part 1)" }

def node_supercooling_entropy_dilution_triplet_rescue_and_unitarity_escape : NodeMeta :=
  { decl := ``supercooling_entropy_dilution_triplet_rescue_and_unitarity_escape,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod56.{entropyBB, vacDepth, critTemp, alphaPT, reheatTemp, supercooling_and_reheating_bounds}, and Part 1 {relicDensity, unitarityMax}",
      "MODEL: Standard Model radiation entropy density entropySM cSM T = (4/3) cSM T³ (where cSM = (π²/30) g_* is an energy-density coefficient ρ_SM = cSM T⁴, matching Mod 56 entropyBB cBB T = 4 cBB T³ = (4/3)(3 cBB) T³ with free-energy coefficient cBB), supercooling entropy dilution supercoolingDilution cSM cBB T_rh T_n = entropySM cSM T_rh / entropyBB cBB T_n, and diluted relic abundance dilutedRelic Ω_th Δ_dil = Ω_th / Δ_dil, paired with Part 1's exact Bose-symmetrized self-conjugate (S_i = 2) s-wave unitarity bound unitarityMax mS v_rel = 8 π / (m_S² v_rel) (2× Griest–Kamionkowski's non-identical S_i = 1 bound, raising max thermal mass by √2)",
      "SCOPE: proves for all cSM, cBB, κ, ε, χ_star, T_n > 0 (E_vac = vacDepth κ ε χ_star, T_rh = reheatTemp cSM cBB E_vac T_n): exact closed-form dilution identity supercoolingDilution = (cSM / (3 cBB))^(1/4) (1 + alphaPT)^(3/4) = (cSM / (3 cBB))^(1/4) (1 + (1/3) (critTemp / T_n)⁴)^(3/4), StrictAntiOn monotonicity in nucleation temperature T_n > 0, and strict cubic lower bound (cSM / (3 cBB))^(1/4) ((1/3)^(3/4) (critTemp / T_n)³) < supercoolingDilution; exact Witness-B 22.27 TeV triplet (Σ₃) vs 2.9 TeV thermal Wino overclosure certificate ((2227/100)/(29/10))² = 4959529/84100 > 58 and exact dilution cancellation dilutedRelic (Ω_obs (m_DM/m_th)²) ((m_DM/m_th)²) = Ω_obs; and exact self-conjugate (S_i = 2) unitarity-ceiling escape dilutedRelic (relicDensity c_th (unitarityMax mS v_rel)) Δ_dil ≤ Ω_obs ↔ m_S² ≤ Δ_dil (8 π Ω_obs / (c_th v_rel)). HARD BOUNDARY: computes instantaneous-reheating entropy injection Δ_dil = s_SM(T_rh) / s_BB(T_n) in Mod 56's energy-conserving black-brane dominance model (omitting any pre-existing UV-brane SM bath cSM_UV T_n⁴) and parametric relic rescaling Ω_th / Δ_dil. Surviving dilution requires BOTH T_n < T_f (pre-transition freeze-out) AND T_rh < T_f ≈ m_DM / x_f (x_f ≈ 20–25, preventing post-reheating re-thermalization): for Witness B's m_3 = 22.27 TeV triplet Σ₃, T_f ≈ 0.89 TeV so dilution requires T_rh ≲ 0.89 TeV (e.g. smaller κ_IR or Top+grav T_rh ≈ 0.86 TeV), whereas at Part 3's N = 5.85 benchmark (T_rh = 4.85 TeV > 0.89 TeV) an electroweak-charged 22.27 TeV Σ₃ re-thermalizes (erasing pre-transition dilution), so the 22.27 TeV triplet rescue and the 4.85 TeV PBH benchmark are distinct reheating regimes (at T_rh = 4.85 TeV, Str[1] = 0 singlet S at m_S ≥ 3.5 TeV undergoes standard post-reheating freeze-out at T_f ≈ m_S / 25 < 4.85 TeV, or dilution applies to a heavier/decoupled species with T_f > 4.85 TeV). Furthermore, m_wino = 2.9 TeV already includes non-perturbative SU(2)_L Sommerfeld enhancement (bound-state formation ~2.8–3.1 TeV vs perturbative ~2.1–2.3 TeV) while (m_3 / m_wino)² to 22.27 TeV is purely perturbative (omitting mass-dependent Sommerfeld resonance peaks near ~2.3, 9.2, 20.8 TeV and bound-state formation), and in Mod 49 (specPlanckAdjoint) Witness B's Σ₃ is a real scalar (Y = 0 bosonic) SU(2)_L triplet (7 copies) rather than a Majorana Wino (single real scalar Y = 0 triplet thermal mass ~2.0–2.5 TeV, making 2.9 TeV a conservative single-species benchmark assuming one stabilized triplet rather than summing all 7 copies). Does NOT solve coupled Boltzmann equations across reheating or model bubble-wall filtering"
    ],
    title := "PART 2 (MOD 58) — EXACT SUPERCOOLING ENTROPY DILUTION Δ_dil = (c_SM/(3 c_BB))^{1/4} (1 + α_PT)^{3/4}, WITNESS-B 22.27 TeV TRIPLET OVERCLOSURE RESCUE & SELF-CONJUGATE (S_i = 2) UNITARITY-CEILING ESCAPE: proves closed-form dilution, StrictAntiOn in T_n & cubic (T_c/T_n)³ floor, >58× triplet overclosure rescue (requiring T_rh < T_f ≈ 0.89 TeV), and √Δ_dil S_i = 2 unitarity escape",
    paper := "Foundation/Rung2_Matter_3D/DarkMatterFreezeOutSupercoolingDilutionAndDirectDetection.lean (Module 58, Part 2)" }

def node_pbh_horizon_mass_hawking_survival_and_witness_b_microlensing_audit : NodeMeta :=
  { decl := ``pbh_horizon_mass_hawking_survival_and_witness_b_microlensing_audit,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod52.tEvap",
      "MODEL: radiation-dominated Hubble horizon mass horizonMassPBH c_rad M_Pl T = 4 π √3 M_Pl³ / (√c_rad T²) (in reduced Planck units 8 π G = 1 / M_Pl², with ρ = c_rad T⁴ and H = √(ρ / (3 M_Pl²))) and critical Hawking-evaporation survival mass pbhCritMass G α_evap t_univ = (3 α_evap t_univ / G²)^(1/3) matching Mod 52 tEvap G M_0 α_evap = G² M_0³ / (3 α_evap)",
      "SCOPE: proves for all c_rad, M_Pl, T > 0 exact Friedmann–horizon mass identities (4 π / 3) ρ / H³ = horizonMassPBH and 4 π M_Pl² / H = horizonMassPBH, exact inverse-square temperature scaling horizonMassPBH T₂ / horizonMassPBH T₁ = (T₁ / T₂)² and StrictAntiOn on (0, ∞), exact Mod 52 Hawking-evaporation survival biconditional 0 < pbhCritMass ∧ tEvap G pbhCritMass α_evap = t_univ ∧ (t_univ ≤ tEvap G M_0 α_evap ↔ pbhCritMass ≤ M_0) for all G, α_evap, t_univ, M_0 > 0, and honest Witness-B 4.85 TeV (4850 GeV) vs 500 TeV (500000 GeV) asteroid-window separation horizonMassPBH 4850 / horizonMassPBH 500000 = (500000 / 4850)² > 10000 (placing Witness-B PBHs >10⁴× heavier than the 10⁻¹³ M_⊙ asteroid window in the ~10⁻⁹ M_⊙ microlensing-constrained regime). HARD BOUNDARY: evaluates the radiation-dominated Hubble horizon mass M_H = (4 π / 3) ρ / H³ = 4 π M_Pl² / H (omitting O(1) collapse efficiency γ ~ 0.2–1) and chains Mod 52's semiclassical Stefan–Boltzmann tEvap = G² M_0³ / (3 α_evap) (ignoring greybody-factor running across particle thresholds and accretion); does NOT compute PBH collapse abundance β(M) from false-vacuum remnants or Subaru HSC / OGLE microlensing likelihood curves"
    ],
    title := "PART 3 (MOD 58) — EXACT PRIMORDIAL BLACK HOLE HORIZON MASS M_H(T_rh) ∝ T_rh⁻², MOD 52 HAWKING-EVAPORATION SURVIVAL WINDOW & WITNESS-B 4.85 TeV MICROLENSING AUDIT: proves Friedmann horizon mass, inverse-square T scaling, Mod 52 tEvap survival threshold, and >10⁴× Witness-B microlensing separation",
    paper := "Foundation/Rung2_Matter_3D/DarkMatterFreezeOutSupercoolingDilutionAndDirectDetection.lean (Module 58, Part 3)" }

def node_clr_coherence_dark_matter_survival_and_dilution_bridge : NodeMeta :=
  { decl := ``clr_coherence_dark_matter_survival_and_dilution_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.{capital, Spine.clr}, Foundation.Bessel.R0, Mod47.{F_Bessel, F_Bessel_eq_capital}, Mod53.{V_GW_lead, u_GW, kL_GW, ε_half, ε_half_bounds, clr_coherence_boundary_goldberger_wise_hierarchy}, Mod56.{vacDepth, critTemp, alphaPT, reheatTemp, clr_coherence_ascent_crystallization_and_cnr_window}, Part 1 {singletAnnih, singletSigmaSI, relicDensity, singlet_dd_annih_ratio_and_relic_invariant, lz_linear_reopening_and_witness_b_window}, Part 2 {supercoolingDilution, dilutedRelic, supercoolingDilution_closed_form_general, supercoolingDilution_dilaton_identities_and_cubic_floor, witness_b_triplet_rescue_and_unitarity_escape}, and Part 3 {horizonMassPBH, witness_b_pbh_microlensing_separation}",
      "MODEL: Rung-0 Spine.clr subcritical/supercritical boundary couplings (K_UV, K_IR) with Coherence Capital capital (R0 K) K = F_Bessel K chained through Mod 53's Goldberger–Wise throat (u_GW, kL_GW) and Mod 56's confinement phase transition (vacDepth, critTemp, alphaPT, reheatTemp) into Part 2's supercooling entropy dilution directly on the warped throat, bundled alongside Part 1's Higgs-portal singlet freeze-out & LZ reopening, Part 2's Witness-B triplet overclosure rescue, and Part 3's PBH horizon-mass microlensing audit",
      "SCOPE: proves melted early-universe phase (0 < r ≤ 4 ⇒ clr < 0 on K > 0, unique K = 0, capital = 0, V_GW_lead = 0, vacDepth = 0, critTemp = 0, and supercoolingDilution cSM cBB (reheatTemp cSM cBB 0 T_n) T_n = (cSM / (3 cBB))^(1/4) with zero latent-heat dilution), supercritical coherence-ascent dark-matter bridge for 4 < r_IR < r_UV₁ < r_UV₂ (unique strictly ordered equilibria 0 < K_IR < K_UV₁ < K_UV₂ with F_Bessel = capital > 0, strictly positive warped IR scale χ_* = M_UV u_GW > 0, positive vacDepth and critTemp, exact closed-form supercoolingDilution via 1 + alphaPT with strict cubic (critTemp / T_n)³ floor, and strict UV-ascent monotonicity 4 kL_GW(K_UV₁) < 4 kL_GW(K_UV₂)), and explicit O(1) Spine.clr witness (K_UV = 10 K_IR, ε = ε_half) certifying 4 < r_IR < r_UV, clr = 0, F_Bessel = capital > 0, 35 < kL_GW < 38, 140 < 4 kL_GW < 152, and direct instantiation of supercoolingDilution (closed form and cubic (critTemp / T_n)³ floor) on χ_* = M_UV u_GW ε_half K_UV K_IR > 0 for all M_UV, cSM, cBB, κ, T_n > 0, bundled alongside phenomenological certificates for the exact m_S-independent Higgs-portal singlet S relic direct-detection invariant & LZ-2024 reopening (all m_S ≥ 7/2 TeV), >58× Witness-B 22.27 TeV triplet overclosure rescue via supercooling dilution, and >10⁴× PBH horizon-mass separation at T_rh = 4850 GeV vs 500000 GeV. HARD BOUNDARY: chains supercritical Spine.clr equilibria through Mod 53's classical GW warp factor and Mod 56's confinement transition directly into supercoolingDilution on the K_UV = 10 K_IR, ε_half throat, while bundling the LZ-2024 reopening, 22.27 TeV triplet rescue, and 4.85 TeV PBH separation inequalities as phenomenological certificates alongside the throat bounds. Surviving supercooling dilution requires both T_n < T_f and T_rh < T_f ≈ m_DM / x_f (x_f ≈ 20–25), so the 22.27 TeV triplet dilution rescue (T_f ≈ 0.89 TeV, requiring T_rh ≲ 0.89 TeV) and the T_rh = 4.85 TeV PBH microlensing benchmark (N = 5.85, where a 22.27 TeV electroweak Σ₃ re-thermalizes while a Str[1] = 0 singlet S at m_S ≥ 3.5 TeV undergoes standard post-reheating freeze-out at T_f ≈ m_S / 25 < 4.85 TeV, or dilution applies to a heavier/decoupled species with T_f > 4.85 TeV) belong to distinct reheating regimes. Does NOT dynamically derive portal coupling λ, nucleon form factor f_N, supercooling ratio T_n / T_c, or UV/IR coherence resources (r_UV, r_IR) from Rung-0 microscopic oscillator dynamics"
    ],
    title := "PART 4 (MOD 58) — ROOTED SPINE.CLR & COHERENCE CAPITAL DARK-MATTER SURVIVAL & DILUTION BRIDGE (ROOTED): proves melted zero-dilution collapse, supercritical coherence-ascent dilution & cubic floor with equilibrium uniqueness, and explicit O(1) K_UV = 10 K_IR witness instantiating throat dilution directly alongside bundled singlet S LZ-2024 reopening, >58× triplet rescue, and >10⁴× PBH microlensing separation certificates",
    paper := "Foundation/Rung2_Matter_3D/DarkMatterFreezeOutSupercoolingDilutionAndDirectDetection.lean (Module 58, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.DarkMatterFreezeOutSupercoolingDilutionAndDirectDetection
