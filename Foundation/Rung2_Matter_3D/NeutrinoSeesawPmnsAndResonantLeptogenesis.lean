/-
Rung 2 (matter / 3D) — EXACT TYPE-I SEESAW BLOCK DIAGONALIZATION, WARPED BULK DIRAC VS. MAJORANA
SUPPRESSION & NEUTRINO MASS-SUM ORDERING FLOORS, 6-PARAMETER MAJORANA PMNS UNITARITY, LEPTONIC
JARLSKOG INVARIANT & 0νββ |m_{ββ}| BOUNDS, PILAFTSIS–UNDERWOOD RESONANT LEPTOGENESIS &
FIRST-PRINCIPLES HARVEY–TURNER SPHALERON c_sph = 28/79, AND ROOTED 8-SECTOR COSMOLOGY-CLOSURE
`Spine.clr` UNIFICATION BRIDGE (Module 59).

Formalizes four substantive, non-tautological pillars of neutrino mass generation, leptonic CP
violation, neutrinoless double-beta decay, TeV-scale resonant leptogenesis, electroweak sphaleron
conversion, and the Rung-0 `Spine.clr` / `Coherence Capital` 8-sector cosmology-closure bridge
chaining Modules 43, 47, 53, 54, 56, and 58:

1. **Part 1 — Exact Type-I Seesaw Block Diagonalization, Warped Bulk Dirac vs. Majorana Suppression
   & Neutrino Mass-Sum Ordering Floors (`root := .mathematics`, chaining Mod 54 `fIRSq`):**
   - **1A. Exact `2 × 2` Symmetric Type-I Seesaw (`seesawMatrix2 mD MR`):**
     defines `seesawMatrix2 mD MR := !![0, mD; mD, MR]`, exact eigenvalues
     `seesawEigPlus mD MR = (MR + √(MR² + 4 mD²)) / 2`,
     `seesawEigMinus mD MR = (MR - √(MR² + 4 mD²)) / 2`, and light neutrino mass
     `seesawLightMass mD MR = -seesawEigMinus mD MR = (√(MR² + 4 mD²) - MR) / 2`.
     Proves exact trace (`λ_+ + λ_- = MR`), exact determinant (`λ_+ λ_- = -mD²`), exact
     characteristic equation (`λ_±² - MR λ_± - mD² = 0`), exact rationalized form
     `seesawLightMass mD MR = 2 mD² / (MR + √(MR² + 4 mD²)) > 0` (for `mD > 0, MR > 0`),
     exact strict finite-`M_R` seesaw sandwich
     `mD² / (MR (1 + (mD / MR)²)) < seesawLightMass mD MR < mD² / MR`, and exact error bound
     `0 < mD² / MR - seesawLightMass mD MR < mD⁴ / MR³` (valid for ALL `mD > 0, MR > 0`);
   - **1B. General `n × n` Block Type-I Seesaw Schur-Complement Congruence:**
     over ANY commutative ring `K` and finite decidable index type `n`, for any
     `mD, MR, MRinv : Matrix n n K` with `MR * MRinv = 1`, `MRinv * MR = 1`, and `MRᵀ = MR`,
     proves `MRinvᵀ = MRinv` and the exact `Matrix.fromBlocks` congruence identity
     `U * M * Uᵀ = fromBlocks (-(mD * MRinv * mDᵀ)) 0 0 MR` where
     `U = fromBlocks 1 (-(mD * MRinv)) 0 1` and `M = fromBlocks 0 mD mDᵀ MR` (noting that `U` is
     unitriangular with `det U = 1` and `U U† = 1 + O((mD M_R⁻¹)²)`, so `-mD M_R⁻¹ mDᵀ` is the
     exact Schur complement matching the unitary/Takagi light-neutrino mass matrix up to
     `O(mD⁴ / M_R³)`, as quantified sharply in 1A);
   - **1C. Warped `AdS₅` Dirac vs. TeV-Scale Majorana Seesaw Localization (Mod 54 `fIRSq`):**
     defines `warpedDiracNeutrinoMass y v cL cR T := y * v * √(fIRSq cL T) * √(fIRSq cR T)` and
     `warpedMajoranaSeesawMass y v MR cL cR T := (y * v)² / MR * fIRSq cL T * fIRSq cR T`.
     Proves the exact algebraic identity `warpedMajoranaSeesawMass = (warpedDiracNeutrinoMass)² / MR`
     (for `T > 0`), strict antitonicity of `fIRSq c T` in throat thickness `T > 0` for UV-localized
     `c > 1 / 2`, exponential upper bound `fIRSq c T < 2 (2 c - 1) exp(-(2 c - 1) T)` whenever
     `1 ≤ (2 c - 1) T`, and concrete `O(1)` Witness-B (`T ≥ 35`, `v = v_EW / √2 = 174 GeV`, `y = 1`) certificates:
     - pure warped Dirac (`c_L = 1/2, c_{ν_R} = 13/10`): `0 < m_D < 10⁻¹⁰ GeV` (`< 0.1 eV < 1 eV`),
     - TeV-scale warped Majorana seesaw (`M_R = 5000 GeV, c_L = 7/10, c_{ν_R} = 7/10`):
       `0 < seesawLightMass m_D 5000 < warpedMajoranaSeesawMass < 10⁻¹¹ GeV` (`< 0.01 eV < 1 eV`);
   - **1D. Exact Neutrino Mass-Sum (`∑ m_ν`) Ordering Floors (NO vs. IO):**
     defines `sumMassNO m1 dm21 dm31` and `sumMassIO m3 dm21 dm32`, proves `StrictMonoOn` on
     `[0, ∞)` and exact floors at `m_min = 0`, and certifies NuFIT 6.0 rational benchmark bounds
     (`dm21 = 749/10⁷ eV²`, `dm31 = 2513/10⁶ eV²`, `dm32 = 2484/10⁶ eV²`):
     `587/10000 < sumMassNO 0 < 590/10000 < 72/1000`, `72/1000 < 985/10000 < sumMassIO 0 < 995/10000`,
     and exact ordering gap `39/1000 < sumMassIO 0 - sumMassNO 0` (`> 39 meV`). Here `0.072 eV`
     is the DESI DR1 + Planck 95% CL upper bound under **flat-`Λ`CDM with physical prior
     `∑ m_ν > 0`** (relaxing to `~0.11–0.19 eV` under `w₀ w_a CDM` or alternative priors/`τ`, so IO
     is in tension within flat-`Λ`CDM rather than model-independently ruled out).
   - **HARD BOUNDARY:** Evaluates tree-level 1-flavor and block-matrix Type-I seesaw algebra
     (with unitriangular Schur congruence `U`), continuum 5D warped zero-mode profiles `fIRSq c T`
     (under Mod 54's `e^{-3 k L}` normalization convention with `v = v_EW / √2 = 174 GeV`), and
     exact 3-neutrino mass-sum arithmetic at fixed NuFIT 6.0 central splittings (with the
     `0.072 eV` comparison benchmark valid under flat-`Λ`CDM with `∑ m_ν > 0` prior); does NOT
     compute 1-loop Weinberg-operator RG running, threshold corrections, Kaluza–Klein right-handed
     neutrino tower sums, or cosmological Boltzmann likelihoods for `∑ m_ν`.

2. **Part 2 — Exact 6-Parameter Majorana PMNS Unitarity, Leptonic Jarlskog Invariant & `0νββ`
   `|m_{ββ}|` Bounds (`root := .mathematics`, chaining Mod 54 `ckmStandard`, `jarlskogQuartet`,
   `rephaseCKM`):**
   - Defines `majoranaPhaseDiag α21 α31 := diag(1, e^{i α21 / 2}, e^{i α31 / 2})` and the exact
     standard PDG 6-parameter Majorana PMNS matrix
     `pmnsMatrix θ12 θ23 θ13 δ α21 α31 := ckmStandard θ12 θ23 θ13 δ * majoranaPhaseDiag α21 α31`;
   - Proves exact unitarity (`Uᴴ * U = 1 ∧ U * Uᴴ = 1`) for ALL real
     `(θ12, θ23, θ13, δ, α21, α31)`, exact Majorana-phase independence of EVERY quartet
     `jarlskogQuartet (pmnsMatrix ...) i j k l = jarlskogQuartet (ckmStandard ...) i j k l` via
     Mod 54's `jarlskogQuartet_rephase_invariant`, exact trigonometric closed form
     `jarlskogQuartet (pmnsMatrix ...) 0 0 1 1 = (1/8) sin(2 θ12) sin(2 θ23) sin(2 θ13) cos θ13 sin δ`
     (with explicit `+1/8` sign matching Mod 54's `Im(U_{00} U_{11} U^*_{01} U^*_{10})` convention,
     and `-1/8` on quartet `(0, 0, 1, 2)`), and universal ceiling `|J_PMNS| ≤ 1 / (6 √3)`;
   - Defines `mBetaBeta m1 m2 m3 θ12 θ13 δ α21 α31 : ℂ`, proves exact equivalence with the first
     row of `pmnsMatrix` (`∑ i, m_i U_{0 i}² = mBetaBeta`), exact upper triangle bound (saturated
     at `α21 = 0, α31 = 2 δ`), exact reverse-triangle lower bound, BOTH the fixed-window AND the
     **universal ALL-`m_3 ≥ 0` Inverted-Ordering Strict Positivity Theorem** (proved via
     Cauchy–Schwarz: `14/1000 < ‖mBetaBeta‖` for EVERY `m_3 ≥ 0` and ALL phases `(δ, α21, α31)`
     throughout the NuFIT-6.0 IO mixing box `cos²θ12 ≥ 66/100, cos²θ13 ≥ 975/1000`), AND an
     explicit **Normal-Ordering Cancellation Funnel Witness** at `(m1, m2, m3) = (3, 9, 50) meV`,
     `sin²θ12 = 3/10, sin²θ13 = 2/100` exhibiting BOTH a real sign flip across `α31 = 2 δ` vs
     `2 δ + π` AND an exact complex zero `∃ α21 α31, mBetaBeta = 0` via the Law of Cosines,
     contrasted with `mBetaBeta_dirac_limit_zero` (`m_{ββ}^{Dirac} = 0` identically for the
     lepton-number-conserving warped Dirac branch of Part 1C, making `0νββ` a direct discriminator
     between Part 1C's warped Dirac and Majorana seesaw branches).
   - **HARD BOUNDARY:** Proves exact algebraic unitarity, Jarlskog Majorana-phase invariance, and
     light-Majorana-neutrino-exchange `|m_{ββ}|` complex-plane bounds (plus the vanishing
     `ΔL = 2` Dirac limit) only; does NOT compute nuclear matrix elements `M^{0ν}`, phase-space
     factors `G_{0ν}`, short-range heavy-`N` exchange contributions, or experimental KamLAND-Zen /
     LEGEND-1000 half-life limits.

3. **Part 3 — Exact Pilaftsis–Underwood Resonant Leptogenesis, Davidson–Ibarra Hierarchical
   Ceiling & First-Principles Harvey–Turner Sphaleron `c_sph = 28/79` (`root := .mathematics`):**
   - **3A. Resonant CP-Asymmetry Regulator & Davidson–Ibarra Bypass:**
     defines `resonantReg Δ Γ := Δ * Γ / (Δ² + Γ²)` (Pilaftsis–Underwood 2004, Nucl. Phys. B 692,
     303 mapping `Δ ≡ (M₂² - M₁²) / M₁ ≃ 2 (M₂ - M₁)` and `Γ = Γ₂`, so the unique peak `Δ = Γ`
     corresponds to **`|M₂ - M₁| = Γ₂ / 2`**, or `|M₂ - M₁| = (Γ₁ + Γ₂) / 2` in the combined
     mixing+oscillation regulator) and
     `davidsonIbarraBound M1 mMax v := (3 / (16 π)) * (M1 * mMax / v²)` (for hierarchical
     `M₁ ≪ M₂,₃`, using `m₃ - m₁ ≤ m_max` and `v = v_EW / √2 ≈ 174 GeV` where `v_EW ≈ 246 GeV`).
     Proves exact `HasDerivAt` derivative `Γ (Γ² - Δ²) / (Δ² + Γ²)²`, universal ceiling
     `|resonantReg Δ Γ| ≤ 1 / 2`, unique global maximum `resonantReg Δ Γ = 1 / 2 ↔ Δ = Γ`
     (`StrictMonoOn` on `[0, Γ]`, `StrictAntiOn` on `[Γ, ∞)`), exact Witness-B hierarchical
     no-go `davidsonIbarraBound 5000 (5 / 10¹¹) 174 < 5 / 10¹³` (using `M1 = 5 TeV`,
     `mMax = 0.05 eV`, `v = v_EW / √2 = 174 GeV`), and exact `> 10⁶×` resonant enhancement at
     `Δ = Γ` with benchmark CP-violating Yukawa alignment factor
     `Im[(Y† Y)₁₂²] / ((Y† Y)₁₁ (Y† Y)₂₂) = 10⁻⁵`;
   - **3B. First-Principles Harvey–Turner (1990) Electroweak Sphaleron Chemical Equilibrium:**
     defines `SphaleronEquilibrium Ng NH` encoding the 4 symmetric-phase (`T > T_EW`, `μ_W = 0`)
     chemical equilibrium constraints (up/down/lepton Yukawas, `SU(2)_L` sphaleron
     `3 N_g μ_Q + ∑ μ_L = 0`, and hypercharge neutrality `Q_Y = 0`), explicit non-vacuity
     constructor `sphaleronEquilibriumOfMuQ`, baryon density `baryonDensity`, lepton density
     `leptonDensity`, and `cSphaleron Ng NH := (8 Ng + 4 NH) / (22 Ng + 13 NH)`.
     Derives from scratch `μ_H = -4 Ng / (2 Ng + NH) μ_Q`, `B = 4 Ng μ_Q`,
     `B - L = Ng (22 Ng + 13 NH) / (2 Ng + NH) μ_Q`, and exact conversion
     `B = cSphaleron Ng NH * (B - L)`, proves non-vacuity (`baryonDensity = 12`,
     `baryonDensity - leptonDensity = 237 / 7` at SM `Ng = 3, NH = 1, μQ = 1`), specializes to SM
     **`cSphaleron 3 1 = 28 / 79`**, and proves `4 / 13 < cSphaleron Ng NH < 4 / 11 < 1 / 2` for
     all `Ng > 0, NH > 0`;
   - **3C. Exact Baryon-to-Photon Ratio & Planck 2018 Witness:**
     defines `etaB_leptogenesis c_sph s_over_ngamma Y_eq0 eps1 kappa` with sign convention
     `eps1 ≡ ε₁^{(B-L)} = -ε₁^{(L)} = (Γ(N₁ → L̄ H̄) - Γ(N₁ → L H)) / Γ_tot > 0`
     (`Y_{B-L} = -Y_L`, `Y_B = c_sph Y_{B-L}`), relativistic equilibrium normalization
     `Y_{N₁}^{eq}(0) = 135 ζ(3) / (4 π⁴ g_{*S}) ≈ 3.902 × 10⁻³` (`g_N = 2` Majorana fermion at
     `g_{*S} = 106.75`) and `s₀ / n_{γ,0} = 7.04`, and certifies the Witness-B TeV resonant
     leptogenesis point (`c_sph = 28/79`, `s/n_γ = 7.04`, `Y_eq0 = 0.0039`, `ε_1 = 2.1 × 10⁻⁶`,
     `κ = 0.03`) inside `(60 / 10¹¹, 63 / 10¹¹)` (`≈ 6.13 × 10⁻¹⁰`, matching Planck 2018
     `(6.12 ± 0.04) × 10⁻¹⁰`).
   - **HARD BOUNDARY:** Analyzes the leading-order single-flavor resonant regulator
     `Δ Γ / (Δ² + Γ²)` (Pilaftsis–Underwood mapping `Δ ≃ 2 (M₂ - M₁)`, peak `|M₂ - M₁| = Γ₂ / 2`),
     hierarchical (`M₁ ≪ M₂,₃`, `m₃ - m₁ ≤ m_max`) Davidson–Ibarra upper bound, symmetric-phase
     (`T > T_EW`) massless relativistic chemical-potential equilibrium (Harvey–Turner 1990,
     neglecting finite top-mass / thermal-mass corrections and electroweak crossover sphaleron
     freeze-out dynamics), and the parametric efficiency formula `η_B = (s/n_γ) c_sph Y_eq0 ε_1 κ`
     (at Witness B's `T_rh = 4.85 TeV` and `M₁ = 5 TeV`, `z_rh = M₁ / T_rh ≈ 1.031` gives
     `Y_{N₁}^{eq}(z_rh) ≈ 0.832 Y_{N₁}^{eq}(0)`, i.e. `~17%` finite-mass threshold suppression
     folded into `κ`); does NOT solve flavored quantum kinetic / density-matrix Boltzmann
     equations or compute the washout factor `κ` dynamically from `M_1`-scale scatterings.

4. **Part 4 — Rooted 8-Sector Cosmology-Closure `Spine.clr` Unification Bridge (`root := .rooted`
   via `Foundation.Rung0.{capital, Spine.clr}`, `Foundation.Bessel.R0`, Mod 43, Mod 47, Mod 53,
   Mod 54, Mod 56 & Mod 58):**
   - `clr_coherence_neutrino_leptogenesis_cosmology_closure_bridge` proves:
     1. **Melted Early-Universe Phase (`0 < r ≤ 4`):** `clr η (1 / r) 0 K < 0` for all `K > 0`,
        unique equilibrium `K = 0`, `capital (R0 0) 0 = 0`, `V_GW_lead = 0`, `vacDepth = 0`,
        `critTemp = 0` (pre-crystallization symmetric black brane);
     2. **Supercritical Coherence-Ascent Throat & Neutrino-Suppression Bridge
        (`4 < r_IR < r_UV₁ < r_UV₂`):** unique strictly ordered equilibria
        `0 < K_IR < K_UV₁ < K_UV₂` with `F_Bessel = capital > 0`, positive `χ_star, vacDepth, critTemp`,
        strict UV-ascent throat growth `kL_GW(K_UV₁) < kL_GW(K_UV₂)` and
        `4 kL_GW(K_UV₁) < 4 kL_GW(K_UV₂)`, AND strict UV-ascent suppression of BOTH
        `warpedDiracNeutrinoMass` and `warpedMajoranaSeesawMass` for all `c_L, c_R > 1 / 2`;
     3. **Locked `K_UV = 10 * K_IR`, `ε = ε_half` 8-Sector Cosmology-Closure Witness:**
        simultaneously locks:
        (1) `Spine.clr = 0` & `capital = F_Bessel > 0`,
        (2) Mod 53/56 `35 < kL_GW < 38`, `140 < 4 kL_GW < 152`, and positive throat reheating
            `(E_vac / cSM)^(1/4) < reheatTemp cSM cBB E_vac T_n`,
        (3) Mod 43 gauged `U(1)_{B-L}` anomaly necessity mandating `ν_R^c` (`q_ν = 1`),
        (4) Mod 54 + Part 1 warped bulk sub-eV neutrino masses (BOTH Dirac `< 10⁻¹⁰ GeV` and TeV
            Majorana seesaw `< 10⁻¹¹ GeV`) evaluated directly on `kL_GW ε_half K_UV K_IR`,
        (5) Part 1D + Part 2 NO/IO mass-sum separation (`NO < 0.072 eV < IO` under flat-`Λ`CDM
            with `∑ m_ν > 0` prior, gap `> 39 meV`) and universal ALL-`m_3 ≥ 0` IO `0νββ` floor
            (`|m_{ββ}| > 14 meV`),
        (6) Post-crystallization active sphalerons chained directly to Sector 2's throat
            `reheatTemp` (`4850 ≤ (E_vac / cSM)^(1/4) → 159 < reheatTemp cSM cBB E_vac T_n`)
            with first-principles Harvey–Turner `c_sph = 28 / 79` and non-vacuous SM witness
            (`B = 12`, `B - L = 237 / 7`),
        (7) Part 3 resonant leptogenesis bypassing Davidson–Ibarra (`< 5 × 10⁻¹³`) at `M_1 = 5 TeV`
            to hit Planck `η_B ∈ (60 / 10¹¹, 63 / 10¹¹)`,
        (8) Mod 58 `Str[1] = 0` singlet DM thermal plateau (`σ_SI` invariant + LZ-2024 reopening
            for all `m_S ≥ 3.5 TeV`) freezing out below the exact same Sector 2 throat `reheatTemp`
            (`4850 ≤ (E_vac / cSM)^(1/4) → m_S * 1000 / 25 < reheatTemp cSM cBB E_vac T_n` for
            `3.5 ≤ m_S ≤ 22.27` TeV).
   - **HARD BOUNDARY:** Directly chains supercritical `Spine.clr` equilibria through Mod 53's GW
     throat `kL_GW ε_half K_UV K_IR` into Mod 54's `fIRSq` (yielding sub-eV Dirac and Majorana
     neutrino masses on the exact locked throat) and Mod 56's confinement/reheating `reheatTemp`
     (driving both Sector 6's `T_EW < reheatTemp` active sphaleron inequality and Sector 8's
     `T_f < reheatTemp` singlet DM freeze-out inequality whenever `(E_vac / cSM)^(1/4) ≥ 4850 GeV`),
     while bundling Mod 43's `B - L` anomaly necessity, Part 1D/2's NuFIT-6.0 mass-sum (`0.072 eV`
     flat-`Λ`CDM with `∑ m_ν > 0` prior) & `0νββ` bounds, Part 3's Harvey–Turner `c_sph = 28/79` &
     TeV resonant leptogenesis witness (`z_rh = M₁ / T_rh ≈ 1.031` giving `~17%` threshold
     suppression folded into `κ`), and Mod 58's singlet DM plateau as co-consistent sector
     certificates. Does NOT dynamically derive the bulk mass parameters `c_i`, the Majorana
     splitting `Δ / Γ`, the washout efficiency `κ`, or the UV/IR coherence resources `(r_UV, r_IR)`
     from Rung-0 microscopic oscillator dynamics.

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
import Foundation.Rung2_Matter_3D.AnomalyLedgerHoppingHexagonAndValleyObstructions
import Foundation.Rung2_Matter_3D.SimplexProjectorAndLiquidCrystalGravity
import Foundation.Rung2_Matter_3D.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy
import Foundation.Rung2_Matter_3D.WarpedFermionLocalizationFlavorHierarchyAndRsGim
import Foundation.Rung2_Matter_3D.CosmicCoherenceAscentPhaseTransitionBounceAndGwBackground
import Foundation.Rung2_Matter_3D.DarkMatterFreezeOutSupercoolingDilutionAndDirectDetection

namespace Foundation.Rung2.NeutrinoSeesawPmnsAndResonantLeptogenesis

open Foundation.Meta
open Foundation.Rung0 (capital)
open Foundation.Rung0.Spine (clr)
open Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions
  (bl_linear_15 bl_cubic_15 bl_linear_16 bl_cubic_16
   bl_anomaly_15_nonzero_and_nuR_uniqueness)
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
  (F_Bessel)
open Foundation.Rung2.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy
  (V_GW_lead u_GW kL_GW ε_half)
open Foundation.Rung2.WarpedFermionLocalizationFlavorHierarchyAndRsGim
  (fIRSq fIRSq_pos fIRSq_uv_eq fIRSq_uv_upper
   exp_fourteen_gt_ten_pow_six fIRSq_O1_six_decade_witness
   jarlskogQuartet rephaseCKM ckmStandard
   jarlskogQuartet_rephase_invariant jarlskogQuartet_unitary_transitions
   ckmStandard_unitary jarlskogQuartet_ckmStandard
   jarlskogQuartet_ckmStandard_le_universal_ceiling)
open Foundation.Rung2.CosmicCoherenceAscentPhaseTransitionBounceAndGwBackground
  (vacDepth critTemp reheatTemp
   clr_coherence_ascent_crystallization_and_cnr_window)
open Foundation.Rung2.DarkMatterFreezeOutSupercoolingDilutionAndDirectDetection
  (singletAnnih singletSigmaSI relicDensity
   clr_coherence_dark_matter_survival_and_dilution_bridge)
open scoped Matrix

noncomputable section

/-! ## Part 1 — Exact Type-I Seesaw Block Diagonalization, Warped Bulk Dirac vs. Majorana Suppression & Neutrino Mass-Sum Ordering Floors -/

section TypeISeesawWarpedLocalizationAndMassSum

/-! ### 1A. Exact `2 × 2` Symmetric Type-I Seesaw -/

/-- Exact `2 × 2` symmetric Type-I seesaw mass matrix `[[0, m_D], [m_D, M_R]]` over `ℝ`. -/
def seesawMatrix2 (mD MR : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![0, mD; mD, MR]

/-- Heavy eigenvalue `λ_+ = (M_R + √(M_R² + 4 m_D²)) / 2` of `seesawMatrix2 mD MR`. -/
def seesawEigPlus (mD MR : ℝ) : ℝ :=
  (MR + Real.sqrt (MR ^ 2 + 4 * mD ^ 2)) / 2

/-- Light signed eigenvalue `λ_- = (M_R - √(M_R² + 4 m_D²)) / 2` of `seesawMatrix2 mD MR`. -/
def seesawEigMinus (mD MR : ℝ) : ℝ :=
  (MR - Real.sqrt (MR ^ 2 + 4 * mD ^ 2)) / 2

/-- Physical positive light neutrino mass `m_ν^exact = -λ_- = (√(M_R² + 4 m_D²) - M_R) / 2`. -/
def seesawLightMass (mD MR : ℝ) : ℝ :=
  (Real.sqrt (MR ^ 2 + 4 * mD ^ 2) - MR) / 2

lemma seesawLightMass_eq_neg_eigMinus (mD MR : ℝ) :
    seesawLightMass mD MR = -seesawEigMinus mD MR := by
  unfold seesawLightMass seesawEigMinus
  ring

/-- Exact trace, determinant, and characteristic equation of `seesawMatrix2 mD MR`. -/
theorem seesaw2_exact_spectrum (mD MR : ℝ) :
    Matrix.trace (seesawMatrix2 mD MR) = MR ∧
    Matrix.det (seesawMatrix2 mD MR) = -(mD ^ 2) ∧
    seesawEigPlus mD MR + seesawEigMinus mD MR = MR ∧
    seesawEigPlus mD MR * seesawEigMinus mD MR = -(mD ^ 2) ∧
    (seesawEigPlus mD MR) ^ 2 - MR * seesawEigPlus mD MR - mD ^ 2 = 0 ∧
    (seesawEigMinus mD MR) ^ 2 - MR * seesawEigMinus mD MR - mD ^ 2 = 0 ∧
    seesawLightMass mD MR = -seesawEigMinus mD MR := by
  have hrad : 0 ≤ MR ^ 2 + 4 * mD ^ 2 := by positivity
  have hsq : (Real.sqrt (MR ^ 2 + 4 * mD ^ 2)) ^ 2 = MR ^ 2 + 4 * mD ^ 2 :=
    Real.sq_sqrt hrad
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, seesawLightMass_eq_neg_eigMinus mD MR⟩
  · simp [seesawMatrix2, Matrix.trace, Fin.sum_univ_two]
  · simp [seesawMatrix2, Matrix.det_fin_two]
    ring
  · unfold seesawEigPlus seesawEigMinus
    ring
  · unfold seesawEigPlus seesawEigMinus
    linear_combination -(1 / 4 : ℝ) * hsq
  · unfold seesawEigPlus
    linear_combination (1 / 4 : ℝ) * hsq
  · unfold seesawEigMinus
    linear_combination (1 / 4 : ℝ) * hsq

/-- Exact rationalized form, strict finite-`M_R` sandwich, and quartic error bound for
`seesawLightMass`. -/
theorem seesaw2_rationalized_sandwich_and_error {mD MR : ℝ} (hmD : 0 < mD) (hMR : 0 < MR) :
    seesawLightMass mD MR = 2 * mD ^ 2 / (MR + Real.sqrt (MR ^ 2 + 4 * mD ^ 2)) ∧
    0 < seesawLightMass mD MR ∧
    mD ^ 2 / (MR * (1 + (mD / MR) ^ 2)) < seesawLightMass mD MR ∧
    seesawLightMass mD MR < mD ^ 2 / MR ∧
    0 < mD ^ 2 / MR - seesawLightMass mD MR ∧
    mD ^ 2 / MR - seesawLightMass mD MR < mD ^ 4 / MR ^ 3 := by
  set S : ℝ := Real.sqrt (MR ^ 2 + 4 * mD ^ 2)
  have hrad : 0 ≤ MR ^ 2 + 4 * mD ^ 2 := by positivity
  have hS_sq : S ^ 2 = MR ^ 2 + 4 * mD ^ 2 := Real.sq_sqrt hrad
  have hMR_lt_S : MR < S := by
    rw [Real.lt_sqrt hMR.le]
    nlinarith
  have hS_pos : 0 < S := lt_trans hMR hMR_lt_S
  have hsum_pos : 0 < MR + S := by linarith
  have hrat : seesawLightMass mD MR = 2 * mD ^ 2 / (MR + S) := by
    unfold seesawLightMass
    rw [eq_div_iff hsum_pos.ne']
    linear_combination (1 / 2 : ℝ) * hS_sq
  have hpos : 0 < seesawLightMass mD MR := by
    rw [hrat]
    positivity
  have hlt_upper : seesawLightMass mD MR < mD ^ 2 / MR := by
    rw [hrat]
    have h2MR_lt : 2 * MR < MR + S := by linarith
    have h1 : 2 * mD ^ 2 / (MR + S) < 2 * mD ^ 2 / (2 * MR) :=
      div_lt_div_of_pos_left (by positivity) (by positivity) h2MR_lt
    have h2 : 2 * mD ^ 2 / (2 * MR) = mD ^ 2 / MR := by
      field_simp [hMR.ne']
    linarith
  have hS_lt_quad : S < MR + 2 * mD ^ 2 / MR := by
    rw [Real.sqrt_lt' (by positivity)]
    have h1 : (MR + 2 * mD ^ 2 / MR) ^ 2 - (MR ^ 2 + 4 * mD ^ 2) = 4 * (mD ^ 2 / MR) ^ 2 := by
      field_simp [hMR.ne']
      ring
    have h2 : 0 < 4 * (mD ^ 2 / MR) ^ 2 := by positivity
    linarith
  have hlt_lower : mD ^ 2 / (MR * (1 + (mD / MR) ^ 2)) < seesawLightMass mD MR := by
    rw [hrat]
    have hden_pos : 0 < MR * (1 + (mD / MR) ^ 2) := by positivity
    have hden_eq : 2 * (MR * (1 + (mD / MR) ^ 2)) = 2 * MR + 2 * mD ^ 2 / MR := by
      field_simp [hMR.ne']
    have hden_lt : MR + S < 2 * (MR * (1 + (mD / MR) ^ 2)) := by linarith
    have h1 : 2 * mD ^ 2 / (2 * (MR * (1 + (mD / MR) ^ 2))) < 2 * mD ^ 2 / (MR + S) :=
      div_lt_div_of_pos_left (by positivity) hsum_pos hden_lt
    have h2 : 2 * mD ^ 2 / (2 * (MR * (1 + (mD / MR) ^ 2))) =
        mD ^ 2 / (MR * (1 + (mD / MR) ^ 2)) := by
      field_simp [hden_pos.ne']
    linarith
  have herr_pos : 0 < mD ^ 2 / MR - seesawLightMass mD MR := by linarith
  have herr_exact : mD ^ 2 / MR - seesawLightMass mD MR = 4 * mD ^ 4 / (MR * (MR + S) ^ 2) := by
    rw [hrat]
    have hden1 : MR * (MR + S) ^ 2 ≠ 0 := by positivity
    have hdiff_eq : mD ^ 2 / MR - 2 * mD ^ 2 / (MR + S) =
        mD ^ 2 * (S - MR) / (MR * (MR + S)) := by
      field_simp [hMR.ne', hsum_pos.ne']
      ring
    rw [hdiff_eq, div_eq_div_iff (mul_ne_zero hMR.ne' hsum_pos.ne') hden1]
    calc mD ^ 2 * (S - MR) * (MR * (MR + S) ^ 2)
        = mD ^ 2 * (S ^ 2 - MR ^ 2) * (MR * (MR + S)) := by ring
      _ = mD ^ 2 * (4 * mD ^ 2) * (MR * (MR + S)) := by rw [hS_sq]; ring
      _ = 4 * mD ^ 4 * (MR * (MR + S)) := by ring
  have herr_lt : mD ^ 2 / MR - seesawLightMass mD MR < mD ^ 4 / MR ^ 3 := by
    rw [herr_exact]
    have hsq_gt : 4 * MR ^ 2 < (MR + S) ^ 2 := by nlinarith
    have hden_gt : 4 * MR ^ 3 < MR * (MR + S) ^ 2 := by nlinarith
    have h1 : 4 * mD ^ 4 / (MR * (MR + S) ^ 2) < 4 * mD ^ 4 / (4 * MR ^ 3) :=
      div_lt_div_of_pos_left (by positivity) (by positivity) hden_gt
    have h2 : 4 * mD ^ 4 / (4 * MR ^ 3) = mD ^ 4 / MR ^ 3 := by
      field_simp [hMR.ne']
    linarith
  exact ⟨hrat, hpos, hlt_lower, hlt_upper, herr_pos, herr_lt⟩

/-! ### 1B. General `n × n` Block Type-I Seesaw Schur-Complement Congruence -/

/-- Exact `n × n` block Type-I seesaw Schur-complement congruence over any commutative ring `K`:
for any symmetric invertible Majorana mass matrix `MR` (`MR * MRinv = 1`, `MRinv * MR = 1`,
`MRᵀ = MR`), `MRinv` is automatically symmetric and
`U * M * Uᵀ = blockDiag(-mD * MRinv * mDᵀ, MR)` with unitriangular
`U = fromBlocks 1 (-(mD * MRinv)) 0 1` (`det U = 1`, `U U† = 1 + O((mD M_R⁻¹)²)`, so the exact
Schur complement `-mD M_R⁻¹ mDᵀ` matches the unitary/Takagi light-neutrino mass matrix up to
`O(mD⁴ / M_R³)` as proved in 1A). -/
theorem block_seesaw_schur_congruence
    {K : Type*} [CommRing K] {n : Type*} [Fintype n] [DecidableEq n]
    (mD MR MRinv : Matrix n n K)
    (hR : MR * MRinv = 1) (hL : MRinv * MR = 1) (hsym : MRᵀ = MR) :
    MRinvᵀ = MRinv ∧
    (Matrix.fromBlocks (1 : Matrix n n K) (-(mD * MRinv)) 0 (1 : Matrix n n K))ᵀ =
      Matrix.fromBlocks (1 : Matrix n n K) 0 (-(MRinv * mDᵀ)) (1 : Matrix n n K) ∧
    Matrix.fromBlocks (1 : Matrix n n K) (-(mD * MRinv)) 0 (1 : Matrix n n K) *
      Matrix.fromBlocks 0 mD mDᵀ MR *
      Matrix.fromBlocks (1 : Matrix n n K) 0 (-(MRinv * mDᵀ)) (1 : Matrix n n K) =
      Matrix.fromBlocks (-(mD * MRinv * mDᵀ)) 0 0 MR := by
  have hinv_sym : MRinvᵀ = MRinv := by
    calc MRinvᵀ
        = MRinvᵀ * 1 := (Matrix.mul_one _).symm
      _ = MRinvᵀ * (MR * MRinv) := by rw [hR]
      _ = MRinvᵀ * (MRᵀ * MRinv) := by rw [hsym]
      _ = (MRinvᵀ * MRᵀ) * MRinv := by rw [Matrix.mul_assoc]
      _ = (MR * MRinv)ᵀ * MRinv := by rw [← Matrix.transpose_mul]
      _ = (1 : Matrix n n K)ᵀ * MRinv := by rw [hR]
      _ = MRinv := by rw [Matrix.transpose_one, Matrix.one_mul]
  have hU_trans :
      (Matrix.fromBlocks (1 : Matrix n n K) (-(mD * MRinv)) 0 (1 : Matrix n n K))ᵀ =
        Matrix.fromBlocks (1 : Matrix n n K) 0 (-(MRinv * mDᵀ)) (1 : Matrix n n K) := by
    rw [Matrix.fromBlocks_transpose, Matrix.transpose_one, Matrix.transpose_zero,
      Matrix.transpose_neg, Matrix.transpose_mul, hinv_sym]
  have hblock :
      Matrix.fromBlocks (1 : Matrix n n K) (-(mD * MRinv)) 0 (1 : Matrix n n K) *
        Matrix.fromBlocks 0 mD mDᵀ MR *
        Matrix.fromBlocks (1 : Matrix n n K) 0 (-(MRinv * mDᵀ)) (1 : Matrix n n K) =
        Matrix.fromBlocks (-(mD * MRinv * mDᵀ)) 0 0 MR := by
    rw [Matrix.fromBlocks_multiply, Matrix.fromBlocks_multiply]
    congr 1
    · simp [Matrix.mul_assoc, hL]
    · simp [Matrix.mul_assoc, hL]
    · simp [← Matrix.mul_assoc, hR]
    · simp
  exact ⟨hinv_sym, hU_trans, hblock⟩

/-! ### 1C. Warped `AdS₅` Bulk Dirac vs. TeV-Scale Majorana Seesaw Localization -/

/-- Warped `AdS₅` bulk Dirac neutrino mass `m_D = y v f_IR(c_L, T) f_IR(c_R, T)`
(reusing Mod 54's `fIRSq`). -/
def warpedDiracNeutrinoMass (y v cL cR T : ℝ) : ℝ :=
  y * v * Real.sqrt (fIRSq cL T) * Real.sqrt (fIRSq cR T)

/-- Warped `AdS₅` TeV-scale Type-I Majorana seesaw mass
`m_ν = (y v)² / M_R * f²_IR(c_L, T) * f²_IR(c_R, T)` (reusing Mod 54's `fIRSq`). -/
def warpedMajoranaSeesawMass (y v MR cL cR T : ℝ) : ℝ :=
  (y * v) ^ 2 / MR * fIRSq cL T * fIRSq cR T

lemma warpedMajoranaSeesawMass_eq_dirac_sq_div {y v MR cL cR T : ℝ} (hT : 0 < T) :
    warpedMajoranaSeesawMass y v MR cL cR T =
      (warpedDiracNeutrinoMass y v cL cR T) ^ 2 / MR := by
  unfold warpedMajoranaSeesawMass warpedDiracNeutrinoMass
  have hL : (Real.sqrt (fIRSq cL T)) ^ 2 = fIRSq cL T := Real.sq_sqrt (fIRSq_pos cL hT).le
  have hR : (Real.sqrt (fIRSq cR T)) ^ 2 = fIRSq cR T := Real.sq_sqrt (fIRSq_pos cR hT).le
  calc (y * v) ^ 2 / MR * fIRSq cL T * fIRSq cR T
      = (y * v) ^ 2 / MR * (Real.sqrt (fIRSq cL T)) ^ 2 * (Real.sqrt (fIRSq cR T)) ^ 2 := by
        rw [hL, hR]
    _ = (y * v * Real.sqrt (fIRSq cL T) * Real.sqrt (fIRSq cR T)) ^ 2 / MR := by ring

lemma fIRSq_uv_strictAnti_in_T {c : ℝ} (hc : 1 / 2 < c) :
    StrictAntiOn (fun T : ℝ => fIRSq c T) (Set.Ioi 0) := by
  intro T₁ hT₁ T₂ hT₂ hlt
  rw [Set.mem_Ioi] at hT₁ hT₂
  dsimp only
  rw [fIRSq_uv_eq hc, fIRSq_uv_eq hc]
  have ha : 0 < 2 * c - 1 := by linarith
  have hexp_lt : Real.exp ((2 * c - 1) * T₁) < Real.exp ((2 * c - 1) * T₂) :=
    Real.exp_lt_exp.mpr (mul_lt_mul_of_pos_left hlt ha)
  have hden1 : 0 < Real.exp ((2 * c - 1) * T₁) - 1 := by
    have : 1 < Real.exp ((2 * c - 1) * T₁) := Real.one_lt_exp_iff.mpr (mul_pos ha hT₁)
    linarith
  exact div_lt_div_of_pos_left ha hden1 (by linarith)

lemma exp_fifty_six_gt_ten_pow_twenty_four : (10 : ℝ) ^ 24 < Real.exp 56 := by
  have h14 : (10 : ℝ) ^ 6 < Real.exp 14 := exp_fourteen_gt_ten_pow_six
  have hpow : ((10 : ℝ) ^ 6) ^ 4 < (Real.exp 14) ^ 4 :=
    pow_lt_pow_left₀ h14 (by norm_num) (by norm_num)
  have hexp56 : (Real.exp 14) ^ 4 = Real.exp 56 := by
    rw [← Real.exp_nat_mul]
    norm_num
  have hten : ((10 : ℝ) ^ 6) ^ 4 = (10 : ℝ) ^ 24 := by norm_num
  linarith

/-- Concrete `O(1)` Witness-B (`T ≥ 35`, `v = 174 GeV`, `y = 1`) warped neutrino localization
certificates:
1. Pure warped Dirac (`c_L = 1/2, c_{ν_R} = 13/10`): `0 < m_D < 10⁻¹⁰ GeV` (`< 0.1 eV < 1 eV`);
2. TeV-scale warped Majorana seesaw (`M_R = 5000 GeV, c_L = 7/10, c_{ν_R} = 7/10`):
   `0 < seesawLightMass m_D 5000 < warpedMajoranaSeesawMass < 10⁻¹¹ GeV` (`< 0.01 eV < 1 eV`). -/
theorem warped_neutrino_witness_b_sub_ev {T : ℝ} (hT : 35 ≤ T) :
    0 < warpedDiracNeutrinoMass 1 174 (1 / 2) (13 / 10) T ∧
    warpedDiracNeutrinoMass 1 174 (1 / 2) (13 / 10) T < 1 / (10 : ℝ) ^ 10 ∧
    warpedDiracNeutrinoMass 1 174 (1 / 2) (13 / 10) T < 1 / (10 : ℝ) ^ 9 ∧
    0 < warpedMajoranaSeesawMass 1 174 5000 (7 / 10) (7 / 10) T ∧
    warpedMajoranaSeesawMass 1 174 5000 (7 / 10) (7 / 10) T < 1 / (10 : ℝ) ^ 11 ∧
    warpedMajoranaSeesawMass 1 174 5000 (7 / 10) (7 / 10) T < 1 / (10 : ℝ) ^ 9 ∧
    0 < seesawLightMass (warpedDiracNeutrinoMass 1 174 (7 / 10) (7 / 10) T) 5000 ∧
    seesawLightMass (warpedDiracNeutrinoMass 1 174 (7 / 10) (7 / 10) T) 5000 <
      warpedMajoranaSeesawMass 1 174 5000 (7 / 10) (7 / 10) T := by
  have hT_pos : 0 < T := by linarith
  -- Pure warped Dirac (`c_L = 1/2, c_R = 13/10`)
  have hD_pos : 0 < warpedDiracNeutrinoMass 1 174 (1 / 2) (13 / 10) T := by
    unfold warpedDiracNeutrinoMass
    have h1 : 0 < Real.sqrt (fIRSq (1 / 2) T) := Real.sqrt_pos.mpr (fIRSq_pos _ hT_pos)
    have h2 : 0 < Real.sqrt (fIRSq (13 / 10) T) := Real.sqrt_pos.mpr (fIRSq_pos _ hT_pos)
    positivity
  have hD_sq : (warpedDiracNeutrinoMass 1 174 (1 / 2) (13 / 10) T) ^ 2 =
      174 ^ 2 * fIRSq (1 / 2) T * fIRSq (13 / 10) T := by
    unfold warpedDiracNeutrinoMass
    have h1 : (Real.sqrt (fIRSq (1 / 2) T)) ^ 2 = fIRSq (1 / 2) T :=
      Real.sq_sqrt (fIRSq_pos _ hT_pos).le
    have h2 : (Real.sqrt (fIRSq (13 / 10) T)) ^ 2 = fIRSq (13 / 10) T :=
      Real.sq_sqrt (fIRSq_pos _ hT_pos).le
    calc (1 * 174 * Real.sqrt (fIRSq (1 / 2) T) * Real.sqrt (fIRSq (13 / 10) T)) ^ 2
        = 174 ^ 2 * (Real.sqrt (fIRSq (1 / 2) T)) ^ 2 * (Real.sqrt (fIRSq (13 / 10) T)) ^ 2 := by
          ring
      _ = 174 ^ 2 * fIRSq (1 / 2) T * fIRSq (13 / 10) T := by rw [h1, h2]
  have hf_half : fIRSq (1 / 2) T ≤ 1 / 35 := by
    unfold fIRSq
    simp only [ite_true]
    exact one_div_le_one_div_of_le (by norm_num) hT
  have hf_13 : fIRSq (13 / 10) T < (16 / 5 : ℝ) * Real.exp (-56) := by
    have hge1 : 1 ≤ (2 * ((13 : ℝ) / 10) - 1) * T := by linarith
    have hup := fIRSq_uv_upper (by norm_num : (1 : ℝ) / 2 < 13 / 10) hge1
    have hcoeff : 2 * (2 * ((13 : ℝ) / 10) - 1) = 16 / 5 := by norm_num
    rw [hcoeff] at hup
    have hexp_le : Real.exp (-((2 * ((13 : ℝ) / 10) - 1) * T)) ≤ Real.exp (-56) :=
      Real.exp_le_exp.mpr (by linarith)
    have hmul : (16 / 5 : ℝ) * Real.exp (-((2 * ((13 : ℝ) / 10) - 1) * T)) ≤
        (16 / 5 : ℝ) * Real.exp (-56) := by nlinarith
    exact lt_of_lt_of_le hup hmul
  have hexp56_inv : Real.exp (-56) < 1 / (10 : ℝ) ^ 24 := by
    rw [Real.exp_neg, inv_eq_one_div]
    exact div_lt_div_of_pos_left (by norm_num) (by norm_num) exp_fifty_six_gt_ten_pow_twenty_four
  have hD_sq_lt : (warpedDiracNeutrinoMass 1 174 (1 / 2) (13 / 10) T) ^ 2 <
      (1 / (10 : ℝ) ^ 10) ^ 2 := by
    rw [hD_sq]
    have hf13_pos : 0 < fIRSq (13 / 10) T := fIRSq_pos _ hT_pos
    have hstep1 : 174 ^ 2 * fIRSq (1 / 2) T * fIRSq (13 / 10) T ≤
        174 ^ 2 * (1 / 35) * fIRSq (13 / 10) T := by
      have : 0 ≤ 174 ^ 2 * fIRSq (13 / 10) T := by positivity
      nlinarith
    have hstep2 : 174 ^ 2 * (1 / 35) * fIRSq (13 / 10) T <
        174 ^ 2 * (1 / 35) * ((16 / 5 : ℝ) * Real.exp (-56)) :=
      mul_lt_mul_of_pos_left hf_13 (by norm_num)
    have hstep3 : 174 ^ 2 * (1 / 35) * ((16 / 5 : ℝ) * Real.exp (-56)) <
        174 ^ 2 * (1 / 35) * ((16 / 5 : ℝ) * (1 / (10 : ℝ) ^ 24)) :=
      mul_lt_mul_of_pos_left (mul_lt_mul_of_pos_left hexp56_inv (by norm_num)) (by norm_num)
    have hnum : 174 ^ 2 * (1 / 35 : ℝ) * ((16 / 5 : ℝ) * (1 / (10 : ℝ) ^ 24)) <
        (1 / (10 : ℝ) ^ 10) ^ 2 := by norm_num
    linarith
  have hD_lt10 : warpedDiracNeutrinoMass 1 174 (1 / 2) (13 / 10) T < 1 / (10 : ℝ) ^ 10 := by
    nlinarith
  have hD_lt9 : warpedDiracNeutrinoMass 1 174 (1 / 2) (13 / 10) T < 1 / (10 : ℝ) ^ 9 :=
    lt_trans hD_lt10 (by norm_num)
  -- TeV-scale warped Majorana seesaw (`M_R = 5000 GeV, c_L = c_R = 7/10`)
  have hf7_pos : 0 < fIRSq (7 / 10) T := fIRSq_pos _ hT_pos
  have hf7_lt : fIRSq (7 / 10) T < 1 / (10 : ℝ) ^ 6 := (fIRSq_O1_six_decade_witness hT).2.1
  have hM_pos : 0 < warpedMajoranaSeesawMass 1 174 5000 (7 / 10) (7 / 10) T := by
    unfold warpedMajoranaSeesawMass
    positivity
  have hM_lt11 : warpedMajoranaSeesawMass 1 174 5000 (7 / 10) (7 / 10) T < 1 / (10 : ℝ) ^ 11 := by
    unfold warpedMajoranaSeesawMass
    have hsq : fIRSq (7 / 10) T * fIRSq (7 / 10) T < (1 / (10 : ℝ) ^ 6) * (1 / (10 : ℝ) ^ 6) :=
      mul_lt_mul'' hf7_lt hf7_lt hf7_pos.le hf7_pos.le
    have h1 : (1 * 174 : ℝ) ^ 2 / 5000 * fIRSq (7 / 10) T * fIRSq (7 / 10) T =
        ((1 * 174 : ℝ) ^ 2 / 5000) * (fIRSq (7 / 10) T * fIRSq (7 / 10) T) := by ring
    rw [h1]
    have h2 : ((1 * 174 : ℝ) ^ 2 / 5000) * (fIRSq (7 / 10) T * fIRSq (7 / 10) T) <
        ((1 * 174 : ℝ) ^ 2 / 5000) * ((1 / (10 : ℝ) ^ 6) * (1 / (10 : ℝ) ^ 6)) :=
      mul_lt_mul_of_pos_left hsq (by norm_num)
    have h3 : ((1 * 174 : ℝ) ^ 2 / 5000) * ((1 / (10 : ℝ) ^ 6) * (1 / (10 : ℝ) ^ 6)) <
        1 / (10 : ℝ) ^ 11 := by norm_num
    exact lt_trans h2 h3
  have hM_lt9 : warpedMajoranaSeesawMass 1 174 5000 (7 / 10) (7 / 10) T < 1 / (10 : ℝ) ^ 9 :=
    lt_trans hM_lt11 (by norm_num)
  have hD7_pos : 0 < warpedDiracNeutrinoMass 1 174 (7 / 10) (7 / 10) T := by
    unfold warpedDiracNeutrinoMass
    have h1 : 0 < Real.sqrt (fIRSq (7 / 10) T) := Real.sqrt_pos.mpr hf7_pos
    positivity
  have hss := seesaw2_rationalized_sandwich_and_error hD7_pos (by norm_num : (0 : ℝ) < 5000)
  have hss_lt : seesawLightMass (warpedDiracNeutrinoMass 1 174 (7 / 10) (7 / 10) T) 5000 <
      warpedMajoranaSeesawMass 1 174 5000 (7 / 10) (7 / 10) T := by
    rw [warpedMajoranaSeesawMass_eq_dirac_sq_div hT_pos]
    exact hss.2.2.2.1
  exact ⟨hD_pos, hD_lt10, hD_lt9, hM_pos, hM_lt11, hM_lt9, hss.2.1, hss_lt⟩

/-! ### 1D. Exact Neutrino Mass-Sum (`∑ m_ν`) Ordering Floors (NO vs. IO) -/

/-- Exact 3-neutrino mass sum in Normal Ordering (`m_1 ≤ m_2 < m_3`):
`∑ m_ν = m_1 + √(m_1² + Δm²_{21}) + √(m_1² + Δm²_{31})`. -/
def sumMassNO (m1 dm21 dm31 : ℝ) : ℝ :=
  m1 + Real.sqrt (m1 ^ 2 + dm21) + Real.sqrt (m1 ^ 2 + dm31)

/-- Exact 3-neutrino mass sum in Inverted Ordering (`m_3 < m_1 < m_2`):
`∑ m_ν = √(m_3² + Δm²_{32} - Δm²_{21}) + √(m_3² + Δm²_{32}) + m_3`. -/
def sumMassIO (m3 dm21 dm32 : ℝ) : ℝ :=
  Real.sqrt (m3 ^ 2 + dm32 - dm21) + Real.sqrt (m3 ^ 2 + dm32) + m3

theorem sumMassNO_strictMono_and_floor {dm21 dm31 : ℝ} (h21 : 0 < dm21) (h31 : 0 < dm31) :
    StrictMonoOn (fun m : ℝ => sumMassNO m dm21 dm31) (Set.Ici 0) ∧
    (∀ m1 : ℝ, 0 ≤ m1 → sumMassNO 0 dm21 dm31 ≤ sumMassNO m1 dm21 dm31) := by
  have hmono : StrictMonoOn (fun m : ℝ => sumMassNO m dm21 dm31) (Set.Ici 0) := by
    intro x hx y hy hxy
    rw [Set.mem_Ici] at hx hy
    unfold sumMassNO
    have hsq : x ^ 2 < y ^ 2 := by nlinarith
    have h1 : Real.sqrt (x ^ 2 + dm21) < Real.sqrt (y ^ 2 + dm21) :=
      Real.sqrt_lt_sqrt (by positivity) (by linarith)
    have h2 : Real.sqrt (x ^ 2 + dm31) < Real.sqrt (y ^ 2 + dm31) :=
      Real.sqrt_lt_sqrt (by positivity) (by linarith)
    linarith
  refine ⟨hmono, fun m1 hm1 => ?_⟩
  rcases eq_or_lt_of_le hm1 with rfl | hpos
  · exact le_rfl
  · exact (hmono Set.self_mem_Ici hm1 hpos).le

theorem sumMassIO_strictMono_and_floor {dm21 dm32 : ℝ} (h21 : 0 < dm21) (h32 : dm21 < dm32) :
    StrictMonoOn (fun m : ℝ => sumMassIO m dm21 dm32) (Set.Ici 0) ∧
    (∀ m3 : ℝ, 0 ≤ m3 → sumMassIO 0 dm21 dm32 ≤ sumMassIO m3 dm21 dm32) := by
  have hmono : StrictMonoOn (fun m : ℝ => sumMassIO m dm21 dm32) (Set.Ici 0) := by
    intro x hx y hy hxy
    rw [Set.mem_Ici] at hx hy
    unfold sumMassIO
    have hsq : x ^ 2 < y ^ 2 := by nlinarith
    have h1 : Real.sqrt (x ^ 2 + dm32 - dm21) < Real.sqrt (y ^ 2 + dm32 - dm21) :=
      Real.sqrt_lt_sqrt (by nlinarith) (by linarith)
    have h2 : Real.sqrt (x ^ 2 + dm32) < Real.sqrt (y ^ 2 + dm32) :=
      Real.sqrt_lt_sqrt (by nlinarith) (by linarith)
    linarith
  refine ⟨hmono, fun m3 hm3 => ?_⟩
  rcases eq_or_lt_of_le hm3 with rfl | hpos
  · exact le_rfl
  · exact (hmono Set.self_mem_Ici hm3 hpos).le

/-- Exact NuFIT 6.0 rational benchmark bounds (in `eV` and `eV²`):
`dm21 = 749 / 10⁷ eV²`, `dm31 = 2513 / 10⁶ eV²`, `dm32 = 2484 / 10⁶ eV²`.
Note: the `72 / 1000 = 0.072 eV` comparison threshold is the DESI DR1 + Planck 95% CL upper bound
assuming **flat-`Λ`CDM with physical prior `∑ m_ν > 0`** (relaxing to `~0.11–0.19 eV` under
`w₀ w_a CDM` or alternative priors/reionization optical depth `τ`, placing IO in tension within
flat-`Λ`CDM rather than model-independently ruled out). -/
theorem nufit60_mass_sum_ordering_floors :
    let dm21 : ℝ := 749 / 10000000
    let dm31 : ℝ := 2513 / 1000000
    let dm32 : ℝ := 2484 / 1000000
    (587 / 10000 : ℝ) < sumMassNO 0 dm21 dm31 ∧
    sumMassNO 0 dm21 dm31 < 590 / 10000 ∧
    sumMassNO 0 dm21 dm31 < 72 / 1000 ∧
    (985 / 10000 : ℝ) < sumMassIO 0 dm21 dm32 ∧
    sumMassIO 0 dm21 dm32 < 995 / 10000 ∧
    (72 / 1000 : ℝ) < sumMassIO 0 dm21 dm32 ∧
    (39 / 1000 : ℝ) < sumMassIO 0 dm21 dm32 - sumMassNO 0 dm21 dm31 := by
  dsimp only
  unfold sumMassNO sumMassIO
  have h21_lo : (865 / 100000 : ℝ) < Real.sqrt (0 ^ 2 + 749 / 10000000) := by
    rw [Real.lt_sqrt (by norm_num)]
    norm_num
  have h21_hi : Real.sqrt (0 ^ 2 + 749 / 10000000) < (866 / 100000 : ℝ) := by
    rw [Real.sqrt_lt' (by norm_num)]
    norm_num
  have h31_lo : (5012 / 100000 : ℝ) < Real.sqrt (0 ^ 2 + 2513 / 1000000) := by
    rw [Real.lt_sqrt (by norm_num)]
    norm_num
  have h31_hi : Real.sqrt (0 ^ 2 + 2513 / 1000000) < (5013 / 100000 : ℝ) := by
    rw [Real.sqrt_lt' (by norm_num)]
    norm_num
  have h32m21_lo : (4908 / 100000 : ℝ) < Real.sqrt (0 ^ 2 + 2484 / 1000000 - 749 / 10000000) := by
    rw [Real.lt_sqrt (by norm_num)]
    norm_num
  have h32m21_hi : Real.sqrt (0 ^ 2 + 2484 / 1000000 - 749 / 10000000) < (4909 / 100000 : ℝ) := by
    rw [Real.sqrt_lt' (by norm_num)]
    norm_num
  have h32_lo : (4983 / 100000 : ℝ) < Real.sqrt (0 ^ 2 + 2484 / 1000000) := by
    rw [Real.lt_sqrt (by norm_num)]
    norm_num
  have h32_hi : Real.sqrt (0 ^ 2 + 2484 / 1000000) < (4984 / 100000 : ℝ) := by
    rw [Real.sqrt_lt' (by norm_num)]
    norm_num
  refine ⟨by linarith, by linarith, by linarith, by linarith, by linarith, by linarith, by linarith⟩

/-- **Part 1 Headline Theorem (Module 59, `.mathematics`):**
Exact `2 × 2` Type-I seesaw spectrum/sandwich/quartic error, general `n × n` Schur-complement
block congruence, warped `AdS₅` Dirac vs. TeV Majorana seesaw sub-eV localization certificates,
and exact NuFIT 6.0 NO vs. IO mass-sum ordering floors. -/
theorem type_i_seesaw_warped_localization_and_neutrino_mass_sum_floors :
    (∀ mD MR : ℝ,
      Matrix.trace (seesawMatrix2 mD MR) = MR ∧
      Matrix.det (seesawMatrix2 mD MR) = -(mD ^ 2) ∧
      seesawEigPlus mD MR + seesawEigMinus mD MR = MR ∧
      seesawEigPlus mD MR * seesawEigMinus mD MR = -(mD ^ 2) ∧
      (seesawEigPlus mD MR) ^ 2 - MR * seesawEigPlus mD MR - mD ^ 2 = 0 ∧
      (seesawEigMinus mD MR) ^ 2 - MR * seesawEigMinus mD MR - mD ^ 2 = 0 ∧
      seesawLightMass mD MR = -seesawEigMinus mD MR) ∧
    (∀ mD MR : ℝ, 0 < mD → 0 < MR →
      seesawLightMass mD MR = 2 * mD ^ 2 / (MR + Real.sqrt (MR ^ 2 + 4 * mD ^ 2)) ∧
      0 < seesawLightMass mD MR ∧
      mD ^ 2 / (MR * (1 + (mD / MR) ^ 2)) < seesawLightMass mD MR ∧
      seesawLightMass mD MR < mD ^ 2 / MR ∧
      0 < mD ^ 2 / MR - seesawLightMass mD MR ∧
      mD ^ 2 / MR - seesawLightMass mD MR < mD ^ 4 / MR ^ 3) ∧
    (∀ (mD MR MRinv : Matrix (Fin 3) (Fin 3) ℂ),
      MR * MRinv = 1 → MRinv * MR = 1 → MRᵀ = MR →
      MRinvᵀ = MRinv ∧
      (Matrix.fromBlocks (1 : Matrix (Fin 3) (Fin 3) ℂ) (-(mD * MRinv)) 0
          (1 : Matrix (Fin 3) (Fin 3) ℂ))ᵀ =
        Matrix.fromBlocks (1 : Matrix (Fin 3) (Fin 3) ℂ) 0 (-(MRinv * mDᵀ))
          (1 : Matrix (Fin 3) (Fin 3) ℂ) ∧
      Matrix.fromBlocks (1 : Matrix (Fin 3) (Fin 3) ℂ) (-(mD * MRinv)) 0
          (1 : Matrix (Fin 3) (Fin 3) ℂ) *
        Matrix.fromBlocks 0 mD mDᵀ MR *
        Matrix.fromBlocks (1 : Matrix (Fin 3) (Fin 3) ℂ) 0 (-(MRinv * mDᵀ))
          (1 : Matrix (Fin 3) (Fin 3) ℂ) =
        Matrix.fromBlocks (-(mD * MRinv * mDᵀ)) 0 0 MR) ∧
    (∀ y v MR cL cR T : ℝ, 0 < T →
      warpedMajoranaSeesawMass y v MR cL cR T =
        (warpedDiracNeutrinoMass y v cL cR T) ^ 2 / MR) ∧
    (∀ T : ℝ, 35 ≤ T →
      0 < warpedDiracNeutrinoMass 1 174 (1 / 2) (13 / 10) T ∧
      warpedDiracNeutrinoMass 1 174 (1 / 2) (13 / 10) T < 1 / (10 : ℝ) ^ 10 ∧
      0 < warpedMajoranaSeesawMass 1 174 5000 (7 / 10) (7 / 10) T ∧
      warpedMajoranaSeesawMass 1 174 5000 (7 / 10) (7 / 10) T < 1 / (10 : ℝ) ^ 11 ∧
      0 < seesawLightMass (warpedDiracNeutrinoMass 1 174 (7 / 10) (7 / 10) T) 5000 ∧
      seesawLightMass (warpedDiracNeutrinoMass 1 174 (7 / 10) (7 / 10) T) 5000 <
        warpedMajoranaSeesawMass 1 174 5000 (7 / 10) (7 / 10) T) ∧
    (∀ dm21 dm31 : ℝ, 0 < dm21 → 0 < dm31 →
      StrictMonoOn (fun m : ℝ => sumMassNO m dm21 dm31) (Set.Ici 0) ∧
      (∀ m1 : ℝ, 0 ≤ m1 → sumMassNO 0 dm21 dm31 ≤ sumMassNO m1 dm21 dm31)) ∧
    (∀ dm21 dm32 : ℝ, 0 < dm21 → dm21 < dm32 →
      StrictMonoOn (fun m : ℝ => sumMassIO m dm21 dm32) (Set.Ici 0) ∧
      (∀ m3 : ℝ, 0 ≤ m3 → sumMassIO 0 dm21 dm32 ≤ sumMassIO m3 dm21 dm32)) ∧
    ((587 / 10000 : ℝ) < sumMassNO 0 (749 / 10000000) (2513 / 1000000) ∧
     sumMassNO 0 (749 / 10000000) (2513 / 1000000) < 590 / 10000 ∧
     sumMassNO 0 (749 / 10000000) (2513 / 1000000) < 72 / 1000 ∧
     (985 / 10000 : ℝ) < sumMassIO 0 (749 / 10000000) (2484 / 1000000) ∧
     sumMassIO 0 (749 / 10000000) (2484 / 1000000) < 995 / 10000 ∧
     (72 / 1000 : ℝ) < sumMassIO 0 (749 / 10000000) (2484 / 1000000) ∧
     (39 / 1000 : ℝ) <
       sumMassIO 0 (749 / 10000000) (2484 / 1000000) -
       sumMassNO 0 (749 / 10000000) (2513 / 1000000)) := by
  refine ⟨seesaw2_exact_spectrum,
    fun _ _ hmD hMR => seesaw2_rationalized_sandwich_and_error hmD hMR,
    fun mD MR MRinv hR hL hsym => block_seesaw_schur_congruence mD MR MRinv hR hL hsym,
    fun _ _ _ _ _ _ hT => warpedMajoranaSeesawMass_eq_dirac_sq_div hT,
    fun _ hT => ?_,
    fun _ _ h21 h31 => sumMassNO_strictMono_and_floor h21 h31,
    fun _ _ h21 h32 => sumMassIO_strictMono_and_floor h21 h32,
    nufit60_mass_sum_ordering_floors⟩
  have hw := warped_neutrino_witness_b_sub_ev hT
  exact ⟨hw.1, hw.2.1, hw.2.2.2.1, hw.2.2.2.2.1, hw.2.2.2.2.2.2.1, hw.2.2.2.2.2.2.2⟩

end TypeISeesawWarpedLocalizationAndMassSum

/-! ## Part 2 — Exact 6-Parameter Majorana PMNS Unitarity, Leptonic Jarlskog Invariant & `0νββ` `|m_{ββ}|` Bounds -/

section MajoranaPmnsJarlskogAndNeutrinolessDoubleBeta

/-- Diagonal Majorana phase matrix `P_Maj(α21, α31) = diag(1, e^{i α21 / 2}, e^{i α31 / 2})`. -/
def majoranaPhaseDiag (α21 α31 : ℝ) : Matrix (Fin 3) (Fin 3) ℂ :=
  Matrix.diagonal
    ![(1 : ℂ), Complex.exp (Complex.I * ((α21 / 2 : ℝ) : ℂ)),
      Complex.exp (Complex.I * ((α31 / 2 : ℝ) : ℂ))]

/-- Exact standard PDG 6-parameter Majorana PMNS matrix
`U_PMNS = R_23(θ23) U_13(θ13, δ) R_12(θ12) diag(1, e^{i α21 / 2}, e^{i α31 / 2})`. -/
def pmnsMatrix (θ12 θ23 θ13 δ α21 α31 : ℝ) : Matrix (Fin 3) (Fin 3) ℂ :=
  ckmStandard θ12 θ23 θ13 δ * majoranaPhaseDiag α21 α31

lemma star_exp_I_ofReal (θ : ℝ) :
    star (Complex.exp (Complex.I * (θ : ℂ))) = Complex.exp (-(Complex.I * (θ : ℂ))) := by
  rw [Complex.star_def, ← Complex.exp_conj, map_mul, Complex.conj_I, Complex.conj_ofReal]
  congr 1
  ring

lemma exp_I_mul_exp_neg_I (θ : ℝ) :
    Complex.exp (Complex.I * (θ : ℂ)) * Complex.exp (-(Complex.I * (θ : ℂ))) = 1 := by
  rw [← Complex.exp_add, add_neg_cancel, Complex.exp_zero]

lemma exp_neg_I_mul_exp_I (θ : ℝ) :
    Complex.exp (-(Complex.I * (θ : ℂ))) * Complex.exp (Complex.I * (θ : ℂ)) = 1 := by
  rw [← Complex.exp_add, neg_add_cancel, Complex.exp_zero]

lemma majoranaPhaseDiag_unitary (α21 α31 : ℝ) :
    (majoranaPhaseDiag α21 α31)ᴴ * majoranaPhaseDiag α21 α31 = 1 ∧
    majoranaPhaseDiag α21 α31 * (majoranaPhaseDiag α21 α31)ᴴ = 1 := by
  set e1 : ℂ := Complex.exp (Complex.I * ((α21 / 2 : ℝ) : ℂ))
  set e1m : ℂ := Complex.exp (-(Complex.I * ((α21 / 2 : ℝ) : ℂ)))
  set e2 : ℂ := Complex.exp (Complex.I * ((α31 / 2 : ℝ) : ℂ))
  set e2m : ℂ := Complex.exp (-(Complex.I * ((α31 / 2 : ℝ) : ℂ)))
  have h1 : e1 * e1m = 1 := exp_I_mul_exp_neg_I (α21 / 2)
  have h1' : e1m * e1 = 1 := exp_neg_I_mul_exp_I (α21 / 2)
  have h2 : e2 * e2m = 1 := exp_I_mul_exp_neg_I (α31 / 2)
  have h2' : e2m * e2 = 1 := exp_neg_I_mul_exp_I (α31 / 2)
  have hs1 : starRingEnd ℂ e1 = e1m := star_exp_I_ofReal (α21 / 2)
  have hs2 : starRingEnd ℂ e2 = e2m := star_exp_I_ofReal (α31 / 2)
  have hP : majoranaPhaseDiag α21 α31 = Matrix.diagonal ![(1 : ℂ), e1, e2] := rfl
  rw [hP]
  constructor <;>
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_three, hs1, hs2, h1, h1', h2, h2']

/-- Exact unitarity of the 6-parameter Majorana PMNS matrix for ALL real parameters. -/
theorem pmnsMatrix_unitary (θ12 θ23 θ13 δ α21 α31 : ℝ) :
    (pmnsMatrix θ12 θ23 θ13 δ α21 α31)ᴴ * pmnsMatrix θ12 θ23 θ13 δ α21 α31 = 1 ∧
    pmnsMatrix θ12 θ23 θ13 δ α21 α31 * (pmnsMatrix θ12 θ23 θ13 δ α21 α31)ᴴ = 1 := by
  obtain ⟨hUL, hUR⟩ := ckmStandard_unitary θ12 θ23 θ13 δ
  obtain ⟨hPL, hPR⟩ := majoranaPhaseDiag_unitary α21 α31
  unfold pmnsMatrix
  constructor
  · calc (ckmStandard θ12 θ23 θ13 δ * majoranaPhaseDiag α21 α31)ᴴ *
            (ckmStandard θ12 θ23 θ13 δ * majoranaPhaseDiag α21 α31)
        = (majoranaPhaseDiag α21 α31)ᴴ *
            (((ckmStandard θ12 θ23 θ13 δ)ᴴ * ckmStandard θ12 θ23 θ13 δ) *
              majoranaPhaseDiag α21 α31) := by
          simp only [Matrix.conjTranspose_mul, Matrix.mul_assoc]
      _ = (majoranaPhaseDiag α21 α31)ᴴ * majoranaPhaseDiag α21 α31 := by
          rw [hUL, Matrix.one_mul]
      _ = 1 := hPL
  · calc (ckmStandard θ12 θ23 θ13 δ * majoranaPhaseDiag α21 α31) *
            (ckmStandard θ12 θ23 θ13 δ * majoranaPhaseDiag α21 α31)ᴴ
        = ckmStandard θ12 θ23 θ13 δ *
            ((majoranaPhaseDiag α21 α31 * (majoranaPhaseDiag α21 α31)ᴴ) *
              (ckmStandard θ12 θ23 θ13 δ)ᴴ) := by
          simp only [Matrix.conjTranspose_mul, Matrix.mul_assoc]
      _ = ckmStandard θ12 θ23 θ13 δ * (ckmStandard θ12 θ23 θ13 δ)ᴴ := by
          rw [hPR, Matrix.one_mul]
      _ = 1 := hUR

lemma pmnsMatrix_eq_rephaseCKM (θ12 θ23 θ13 δ α21 α31 : ℝ) :
    pmnsMatrix θ12 θ23 θ13 δ α21 α31 =
      rephaseCKM (fun _ => 0) ![0, -(α21 / 2), -(α31 / 2)] (ckmStandard θ12 θ23 θ13 δ) := by
  ext i j
  unfold pmnsMatrix majoranaPhaseDiag rephaseCKM
  rw [Matrix.mul_diagonal]
  fin_cases j <;> simp [Matrix.of_apply]

/-- Exact Majorana-phase independence of every Jarlskog quartet on `pmnsMatrix`, exact double-angle
trigonometric closed form (verifying exact sign `+1/8` on `(0,0,1,1)` and `-1/8` on `(0,0,1,2)`
under Mod 54's `Im(U_{00} U_{11} U^*_{01} U^*_{10})` convention), and universal ceiling
`|J_PMNS| ≤ 1 / (6 √3)`. -/
theorem pmns_jarlskog_majorana_invariance_trig_and_ceiling (θ12 θ23 θ13 δ α21 α31 : ℝ) :
    (∀ i j k l : Fin 3,
      jarlskogQuartet (pmnsMatrix θ12 θ23 θ13 δ α21 α31) i j k l =
        jarlskogQuartet (ckmStandard θ12 θ23 θ13 δ) i j k l) ∧
    jarlskogQuartet (pmnsMatrix θ12 θ23 θ13 δ α21 α31) 0 0 1 1 =
      (1 / 8) * Real.sin (2 * θ12) * Real.sin (2 * θ23) * Real.sin (2 * θ13) *
        Real.cos θ13 * Real.sin δ ∧
    jarlskogQuartet (pmnsMatrix θ12 θ23 θ13 δ α21 α31) 0 0 1 2 =
      -((1 / 8) * Real.sin (2 * θ12) * Real.sin (2 * θ23) * Real.sin (2 * θ13) *
        Real.cos θ13 * Real.sin δ) ∧
    |jarlskogQuartet (pmnsMatrix θ12 θ23 θ13 δ α21 α31) 0 0 1 1| ≤ 1 / (6 * Real.sqrt 3) := by
  have hind : ∀ i j k l : Fin 3,
      jarlskogQuartet (pmnsMatrix θ12 θ23 θ13 δ α21 α31) i j k l =
        jarlskogQuartet (ckmStandard θ12 θ23 θ13 δ) i j k l := by
    intro i j k l
    rw [pmnsMatrix_eq_rephaseCKM, jarlskogQuartet_rephase_invariant]
  have htrig : jarlskogQuartet (pmnsMatrix θ12 θ23 θ13 δ α21 α31) 0 0 1 1 =
      (1 / 8) * Real.sin (2 * θ12) * Real.sin (2 * θ23) * Real.sin (2 * θ13) *
        Real.cos θ13 * Real.sin δ := by
    rw [hind, jarlskogQuartet_ckmStandard, Real.sin_two_mul, Real.sin_two_mul, Real.sin_two_mul]
    ring
  have h0012 : jarlskogQuartet (pmnsMatrix θ12 θ23 θ13 δ α21 α31) 0 0 1 2 =
      -((1 / 8) * Real.sin (2 * θ12) * Real.sin (2 * θ23) * Real.sin (2 * θ13) *
        Real.cos θ13 * Real.sin δ) := by
    obtain ⟨hL, hR⟩ := pmnsMatrix_unitary θ12 θ23 θ13 δ α21 α31
    rw [(jarlskogQuartet_unitary_transitions hL hR).1, htrig]
  have hceil : |jarlskogQuartet (pmnsMatrix θ12 θ23 θ13 δ α21 α31) 0 0 1 1| ≤
      1 / (6 * Real.sqrt 3) := by
    rw [hind]
    exact jarlskogQuartet_ckmStandard_le_universal_ceiling θ12 θ23 θ13 δ
  exact ⟨hind, htrig, h0012, hceil⟩

/-- Complex effective Majorana neutrino mass governing neutrinoless double-beta decay (`0νββ`):
`m_{ββ} = m_1 c_{12}² c_{13}² + m_2 s_{12}² c_{13}² e^{i α21} + m_3 s_{13}² e^{i (α31 - 2 δ)}`. -/
def mBetaBeta (m1 m2 m3 θ12 θ13 δ α21 α31 : ℝ) : ℂ :=
  (m1 : ℂ) * ((Real.cos θ12 : ℂ) ^ 2 * (Real.cos θ13 : ℂ) ^ 2) +
  (m2 : ℂ) * ((Real.sin θ12 : ℂ) ^ 2 * (Real.cos θ13 : ℂ) ^ 2) *
    Complex.exp (Complex.I * (α21 : ℂ)) +
  (m3 : ℂ) * (Real.sin θ13 : ℂ) ^ 2 *
    Complex.exp (Complex.I * ((α31 - 2 * δ : ℝ) : ℂ))

/-- Exact bridge: `mBetaBeta` equals the first-row Majorana sum `∑_i m_i (U_PMNS)_{e i}²`
for ALL real masses, mixing angles, and phases (independent of `θ23`). -/
theorem mBetaBeta_eq_pmns_first_row_sum (m1 m2 m3 θ12 θ23 θ13 δ α21 α31 : ℝ) :
    ∑ i : Fin 3, ((![m1, m2, m3] i : ℝ) : ℂ) * (pmnsMatrix θ12 θ23 θ13 δ α21 α31 0 i) ^ 2 =
      mBetaBeta m1 m2 m3 θ12 θ13 δ α21 α31 := by
  have h00 : pmnsMatrix θ12 θ23 θ13 δ α21 α31 0 0 =
      (Real.cos θ12 : ℂ) * (Real.cos θ13 : ℂ) := by
    simp [pmnsMatrix, majoranaPhaseDiag, ckmStandard,
      Foundation.Rung2.WarpedFermionLocalizationFlavorHierarchyAndRsGim.rot23,
      Foundation.Rung2.WarpedFermionLocalizationFlavorHierarchyAndRsGim.phaseRot13,
      Foundation.Rung2.WarpedFermionLocalizationFlavorHierarchyAndRsGim.rot12,
      Matrix.mul_apply, Fin.sum_univ_three]
    ring
  have h01 : pmnsMatrix θ12 θ23 θ13 δ α21 α31 0 1 =
      (Real.sin θ12 : ℂ) * (Real.cos θ13 : ℂ) *
        Complex.exp (Complex.I * ((α21 / 2 : ℝ) : ℂ)) := by
    simp [pmnsMatrix, majoranaPhaseDiag, ckmStandard,
      Foundation.Rung2.WarpedFermionLocalizationFlavorHierarchyAndRsGim.rot23,
      Foundation.Rung2.WarpedFermionLocalizationFlavorHierarchyAndRsGim.phaseRot13,
      Foundation.Rung2.WarpedFermionLocalizationFlavorHierarchyAndRsGim.rot12,
      Matrix.mul_apply, Fin.sum_univ_three]
    ring
  have h02 : pmnsMatrix θ12 θ23 θ13 δ α21 α31 0 2 =
      (Real.sin θ13 : ℂ) * Complex.exp (-(Complex.I * (δ : ℂ))) *
        Complex.exp (Complex.I * ((α31 / 2 : ℝ) : ℂ)) := by
    simp [pmnsMatrix, majoranaPhaseDiag, ckmStandard,
      Foundation.Rung2.WarpedFermionLocalizationFlavorHierarchyAndRsGim.rot23,
      Foundation.Rung2.WarpedFermionLocalizationFlavorHierarchyAndRsGim.phaseRot13,
      Foundation.Rung2.WarpedFermionLocalizationFlavorHierarchyAndRsGim.rot12,
      Matrix.mul_apply, Fin.sum_univ_three]
  rw [Fin.sum_univ_three, h00, h01, h02]
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two]
  unfold mBetaBeta
  have he21 : (Complex.exp (Complex.I * ((α21 / 2 : ℝ) : ℂ))) ^ 2 =
      Complex.exp (Complex.I * (α21 : ℂ)) := by
    rw [sq, ← Complex.exp_add]
    congr 1
    push_cast
    ring
  have he31 : (Complex.exp (-(Complex.I * (δ : ℂ))) *
      Complex.exp (Complex.I * ((α31 / 2 : ℝ) : ℂ))) ^ 2 =
      Complex.exp (Complex.I * ((α31 - 2 * δ : ℝ) : ℂ)) := by
    rw [← Complex.exp_add, sq, ← Complex.exp_add]
    congr 1
    push_cast
    ring
  calc (m1 : ℂ) * ((Real.cos θ12 : ℂ) * (Real.cos θ13 : ℂ)) ^ 2 +
        (m2 : ℂ) * ((Real.sin θ12 : ℂ) * (Real.cos θ13 : ℂ) *
          Complex.exp (Complex.I * ((α21 / 2 : ℝ) : ℂ))) ^ 2 +
        (m3 : ℂ) * ((Real.sin θ13 : ℂ) * Complex.exp (-(Complex.I * (δ : ℂ))) *
          Complex.exp (Complex.I * ((α31 / 2 : ℝ) : ℂ))) ^ 2
      = (m1 : ℂ) * ((Real.cos θ12 : ℂ) ^ 2 * (Real.cos θ13 : ℂ) ^ 2) +
        (m2 : ℂ) * ((Real.sin θ12 : ℂ) ^ 2 * (Real.cos θ13 : ℂ) ^ 2) *
          (Complex.exp (Complex.I * ((α21 / 2 : ℝ) : ℂ))) ^ 2 +
        (m3 : ℂ) * (Real.sin θ13 : ℂ) ^ 2 *
          (Complex.exp (-(Complex.I * (δ : ℂ))) *
            Complex.exp (Complex.I * ((α31 / 2 : ℝ) : ℂ))) ^ 2 := by ring
    _ = _ := by rw [he21, he31]

lemma norm_exp_I_ofReal (θ : ℝ) : ‖Complex.exp (Complex.I * (θ : ℂ))‖ = 1 := by
  rw [mul_comm]
  exact Complex.norm_exp_ofReal_mul_I θ

/-- Exact upper triangle bound (saturated at `α21 = 0, α31 = 2 δ`) and reverse-triangle lower
bound on `‖mBetaBeta‖` for all non-negative neutrino masses. -/
theorem mBetaBeta_triangle_bounds {m1 m2 m3 : ℝ} (hm1 : 0 ≤ m1) (hm2 : 0 ≤ m2) (hm3 : 0 ≤ m3)
    (θ12 θ13 δ α21 α31 : ℝ) :
    ‖mBetaBeta m1 m2 m3 θ12 θ13 δ α21 α31‖ ≤
      m1 * (Real.cos θ12) ^ 2 * (Real.cos θ13) ^ 2 +
      m2 * (Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2 +
      m3 * (Real.sin θ13) ^ 2 ∧
    ‖mBetaBeta m1 m2 m3 θ12 θ13 δ 0 (2 * δ)‖ =
      m1 * (Real.cos θ12) ^ 2 * (Real.cos θ13) ^ 2 +
      m2 * (Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2 +
      m3 * (Real.sin θ13) ^ 2 ∧
    m1 * (Real.cos θ12) ^ 2 * (Real.cos θ13) ^ 2 -
      m2 * (Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2 -
      m3 * (Real.sin θ13) ^ 2 ≤
      ‖mBetaBeta m1 m2 m3 θ12 θ13 δ α21 α31‖ := by
  set A : ℂ := (m1 : ℂ) * ((Real.cos θ12 : ℂ) ^ 2 * (Real.cos θ13 : ℂ) ^ 2)
  set B : ℂ := (m2 : ℂ) * ((Real.sin θ12 : ℂ) ^ 2 * (Real.cos θ13 : ℂ) ^ 2) *
    Complex.exp (Complex.I * (α21 : ℂ))
  set C : ℂ := (m3 : ℂ) * (Real.sin θ13 : ℂ) ^ 2 *
    Complex.exp (Complex.I * ((α31 - 2 * δ : ℝ) : ℂ))
  have hA : ‖A‖ = m1 * (Real.cos θ12) ^ 2 * (Real.cos θ13) ^ 2 := by
    dsimp only [A]
    rw [norm_mul, norm_mul, norm_pow, norm_pow, Complex.norm_real, Complex.norm_real,
      Complex.norm_real, Real.norm_eq_abs, Real.norm_eq_abs, Real.norm_eq_abs,
      abs_of_nonneg hm1, sq_abs, sq_abs]
    ring
  have hB : ‖B‖ = m2 * (Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2 := by
    dsimp only [B]
    rw [norm_mul, norm_mul, norm_mul, norm_pow, norm_pow, norm_exp_I_ofReal, mul_one,
      Complex.norm_real, Complex.norm_real, Complex.norm_real,
      Real.norm_eq_abs, Real.norm_eq_abs, Real.norm_eq_abs,
      abs_of_nonneg hm2, sq_abs, sq_abs]
    ring
  have hC : ‖C‖ = m3 * (Real.sin θ13) ^ 2 := by
    dsimp only [C]
    rw [norm_mul, norm_mul, norm_pow, norm_exp_I_ofReal, mul_one,
      Complex.norm_real, Complex.norm_real, Real.norm_eq_abs, Real.norm_eq_abs,
      abs_of_nonneg hm3, sq_abs]
  have hup : ‖mBetaBeta m1 m2 m3 θ12 θ13 δ α21 α31‖ ≤
      m1 * (Real.cos θ12) ^ 2 * (Real.cos θ13) ^ 2 +
      m2 * (Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2 +
      m3 * (Real.sin θ13) ^ 2 := by
    change ‖A + B + C‖ ≤ _
    calc ‖A + B + C‖ ≤ ‖A + B‖ + ‖C‖ := norm_add_le (A + B) C
      _ ≤ ‖A‖ + ‖B‖ + ‖C‖ := by linarith [norm_add_le A B]
      _ = _ := by rw [hA, hB, hC]
  have hsat : ‖mBetaBeta m1 m2 m3 θ12 θ13 δ 0 (2 * δ)‖ =
      m1 * (Real.cos θ12) ^ 2 * (Real.cos θ13) ^ 2 +
      m2 * (Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2 +
      m3 * (Real.sin θ13) ^ 2 := by
    unfold mBetaBeta
    have hsub : (2 * δ - 2 * δ : ℝ) = 0 := by ring
    rw [hsub]
    simp only [Complex.ofReal_zero, mul_zero, Complex.exp_zero, mul_one]
    have hsum_nonneg : 0 ≤ m1 * (Real.cos θ12) ^ 2 * (Real.cos θ13) ^ 2 +
        m2 * (Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2 + m3 * (Real.sin θ13) ^ 2 := by positivity
    have heq : (m1 : ℂ) * ((Real.cos θ12 : ℂ) ^ 2 * (Real.cos θ13 : ℂ) ^ 2) +
        (m2 : ℂ) * ((Real.sin θ12 : ℂ) ^ 2 * (Real.cos θ13 : ℂ) ^ 2) +
        (m3 : ℂ) * (Real.sin θ13 : ℂ) ^ 2 =
        ((m1 * (Real.cos θ12) ^ 2 * (Real.cos θ13) ^ 2 +
          m2 * (Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2 +
          m3 * (Real.sin θ13) ^ 2 : ℝ) : ℂ) := by
      push_cast
      ring
    rw [heq, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg hsum_nonneg]
  have hlo : m1 * (Real.cos θ12) ^ 2 * (Real.cos θ13) ^ 2 -
      m2 * (Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2 -
      m3 * (Real.sin θ13) ^ 2 ≤ ‖mBetaBeta m1 m2 m3 θ12 θ13 δ α21 α31‖ := by
    change _ ≤ ‖A + B + C‖
    have htri : ‖A‖ ≤ ‖A + B + C‖ + ‖B‖ + ‖C‖ := by
      have h1 : A = (A + B + C) - (B + C) := by ring
      have h2 : ‖A‖ ≤ ‖A + B + C‖ + ‖B + C‖ := by
        conv_lhs => rw [h1]
        exact norm_sub_le (A + B + C) (B + C)
      linarith [norm_add_le B C]
    rw [hA, hB, hC] at htri
    linarith
  exact ⟨hup, hsat, hlo⟩

/-- Fixed-window Inverted-Ordering strict positivity (`|m_{ββ}| > 14 meV` for ALL phases). -/
theorem mBetaBeta_io_window_strict_pos {m1 m2 m3 θ12 θ13 δ α21 α31 : ℝ}
    (hc12 : (66 / 100 : ℝ) ≤ (Real.cos θ12) ^ 2)
    (hs12 : (Real.sin θ12) ^ 2 ≤ 34 / 100)
    (hc13 : (975 / 1000 : ℝ) ≤ (Real.cos θ13) ^ 2)
    (hs13 : (Real.sin θ13) ^ 2 ≤ 25 / 1000)
    (hm1 : (49 / 1000 : ℝ) ≤ m1)
    (hm2 : m2 ≤ 51 / 1000) (hm2_nonneg : 0 ≤ m2)
    (hm3_nonneg : 0 ≤ m3) (hm3_le : m3 ≤ 1 / 1000) :
    (14 / 1000 : ℝ) < ‖mBetaBeta m1 m2 m3 θ12 θ13 δ α21 α31‖ := by
  have hm1_nonneg : 0 ≤ m1 := by linarith
  have hlo := (mBetaBeta_triangle_bounds hm1_nonneg hm2_nonneg hm3_nonneg θ12 θ13 δ α21 α31).2.2
  have hdiff : (15 / 1000 : ℝ) ≤ m1 * (Real.cos θ12) ^ 2 - m2 * (Real.sin θ12) ^ 2 := by
    have h1 : (49 / 1000 : ℝ) * (66 / 100) ≤ m1 * (Real.cos θ12) ^ 2 :=
      mul_le_mul hm1 hc12 (by norm_num) hm1_nonneg
    have h2 : m2 * (Real.sin θ12) ^ 2 ≤ (51 / 1000 : ℝ) * (34 / 100) :=
      mul_le_mul hm2 hs12 (sq_nonneg _) (by norm_num)
    linarith
  have h13 : (975 / 1000 : ℝ) * (15 / 1000) ≤
      (Real.cos θ13) ^ 2 * (m1 * (Real.cos θ12) ^ 2 - m2 * (Real.sin θ12) ^ 2) :=
    mul_le_mul hc13 hdiff (by norm_num) (sq_nonneg _)
  have h3 : m3 * (Real.sin θ13) ^ 2 ≤ (1 / 1000 : ℝ) * (25 / 1000) :=
    mul_le_mul hm3_le hs13 (sq_nonneg _) (by norm_num)
  have hfac : m1 * (Real.cos θ12) ^ 2 * (Real.cos θ13) ^ 2 -
      m2 * (Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2 - m3 * (Real.sin θ13) ^ 2 =
      (Real.cos θ13) ^ 2 * (m1 * (Real.cos θ12) ^ 2 - m2 * (Real.sin θ12) ^ 2) -
        m3 * (Real.sin θ13) ^ 2 := by ring
  linarith

/-- **Universal ALL-`m_3 ≥ 0` Inverted-Ordering Strict Positivity Theorem (No Cancellation in IO!):**
for NuFIT 6.0 splittings (`dm21 = 749/10⁷ eV²`, `dm32 = 2484/10⁶ eV²`) and ANY mixing angles in
the NuFIT-6.0 IO box (`cos²θ12 ≥ 66/100`, `cos²θ13 ≥ 975/1000`), for **EVERY** lightest mass
`m_3 ≥ 0` AND **ALL** Dirac/Majorana phases `(δ, α21, α31 ∈ ℝ)`:
`14 / 1000 < ‖mBetaBeta m1 m2 m3 θ12 θ13 δ α21 α31‖` (`> 14 meV`, proved via Cauchy–Schwarz!). -/
theorem mBetaBeta_io_universal_all_m3_strict_pos
    {m3 θ12 θ13 δ α21 α31 : ℝ} (hm3 : 0 ≤ m3)
    (hc12 : (66 / 100 : ℝ) ≤ (Real.cos θ12) ^ 2)
    (hc13 : (975 / 1000 : ℝ) ≤ (Real.cos θ13) ^ 2) :
    let dm21 : ℝ := 749 / 10000000
    let dm32 : ℝ := 2484 / 1000000
    let m1 : ℝ := Real.sqrt (m3 ^ 2 + dm32 - dm21)
    let m2 : ℝ := Real.sqrt (m3 ^ 2 + dm32)
    (14 / 1000 : ℝ) < ‖mBetaBeta m1 m2 m3 θ12 θ13 δ α21 α31‖ := by
  dsimp only
  set dm21 : ℝ := 749 / 10000000
  set dm32 : ℝ := 2484 / 1000000
  set a : ℝ := dm32 - dm21
  set m1 : ℝ := Real.sqrt (m3 ^ 2 + dm32 - dm21)
  set m2 : ℝ := Real.sqrt (m3 ^ 2 + dm32)
  have ha_pos : 0 < a := by dsimp only [a, dm32, dm21]; norm_num
  have hm1_nonneg : 0 ≤ m1 := Real.sqrt_nonneg _
  have hm2_nonneg : 0 ≤ m2 := Real.sqrt_nonneg _
  have hlo := (mBetaBeta_triangle_bounds hm1_nonneg hm2_nonneg hm3 θ12 θ13 δ α21 α31).2.2
  have hs12 : (Real.sin θ12) ^ 2 = 1 - (Real.cos θ12) ^ 2 := Real.sin_sq θ12
  have hs13 : (Real.sin θ13) ^ 2 = 1 - (Real.cos θ13) ^ 2 := Real.sin_sq θ13
  have hc13_le1 : (Real.cos θ13) ^ 2 ≤ 1 := Real.cos_sq_le_one θ13
  have hcos2_ge : (32 / 100 : ℝ) ≤ (Real.cos θ12) ^ 2 - (Real.sin θ12) ^ 2 := by linarith
  have hA_ge : (312 / 1000 : ℝ) ≤
      ((Real.cos θ12) ^ 2 - (Real.sin θ12) ^ 2) * (Real.cos θ13) ^ 2 := by
    have := mul_le_mul hcos2_ge hc13 (by norm_num) (by linarith)
    linarith
  have hs13_le : (Real.sin θ13) ^ 2 ≤ 25 / 1000 := by linarith
  have hs12c13_le : (Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2 ≤ 34 / 100 := by
    have h1 : (Real.sin θ12) ^ 2 ≤ 34 / 100 := by linarith
    have := mul_le_mul h1 hc13_le1 (sq_nonneg _) (by norm_num)
    linarith
  -- Bound `m2 - m1 ≤ sqrt(dm32) - sqrt(a)` since `m2 - m1 = dm21 / (m2 + m1)` decreases with `m3`
  have ha_lo : (4908 / 100000 : ℝ) < Real.sqrt a := by
    rw [Real.lt_sqrt (by norm_num)]
    dsimp only [a, dm32, dm21]
    norm_num
  have hdm32_lo : (4983 / 100000 : ℝ) < Real.sqrt dm32 := by
    rw [Real.lt_sqrt (by norm_num)]
    dsimp only [dm32]
    norm_num
  have hm1_ge_a : Real.sqrt a ≤ m1 := by
    apply Real.sqrt_le_sqrt
    dsimp only [a]
    nlinarith
  have hm2_ge_32 : Real.sqrt dm32 ≤ m2 := by
    apply Real.sqrt_le_sqrt
    nlinarith
  have hm1_gt : (4908 / 100000 : ℝ) < m1 := lt_of_lt_of_le ha_lo hm1_ge_a
  have hm2_gt : (4983 / 100000 : ℝ) < m2 := lt_of_lt_of_le hdm32_lo hm2_ge_32
  have hsum_ge : (9891 / 100000 : ℝ) < m2 + m1 := by linarith only [hm1_gt, hm2_gt]
  have hm1_sq : m1 ^ 2 = m3 ^ 2 + dm32 - dm21 := Real.sq_sqrt (by dsimp only [dm32, dm21]; nlinarith)
  have hm2_sq : m2 ^ 2 = m3 ^ 2 + dm32 := Real.sq_sqrt (by dsimp only [dm32]; nlinarith)
  have hm2m1_eq : m2 - m1 = dm21 / (m2 + m1) := by
    rw [eq_div_iff (by linarith only [hsum_ge] : m2 + m1 ≠ 0)]
    linear_combination hm2_sq - hm1_sq
  have hm2m1_lt : m2 - m1 < 76 / 100000 := by
    rw [hm2m1_eq]
    have h1 : dm21 / (m2 + m1) < dm21 / (9891 / 100000) :=
      div_lt_div_of_pos_left (by dsimp only [dm21]; norm_num) (by norm_num) hsum_ge
    have h2 : dm21 / (9891 / 100000 : ℝ) < 76 / 100000 := by
      dsimp only [dm21]
      norm_num
    exact lt_trans h1 h2
  have hm2m1_nonneg : 0 ≤ m2 - m1 := by
    rw [hm2m1_eq]
    have : 0 < dm21 := by dsimp only [dm21]; norm_num
    have hsp : 0 < m2 + m1 := by linarith only [hsum_ge]
    exact div_nonneg this.le hsp.le
  -- Cauchy–Schwarz lower bound: `(312/1000) * m1 - (25/1000) * m3 ≥ (31/100) * sqrt(a)` for ALL `m3 ≥ 0`
  have hcs : (31 / 100 : ℝ) * Real.sqrt a ≤ (312 / 1000 : ℝ) * m1 - (25 / 1000 : ℝ) * m3 := by
    have hrhs : (31 / 100 : ℝ) * Real.sqrt a + (25 / 1000 : ℝ) * m3 ≤ (312 / 1000 : ℝ) * m1 := by
      have hsq_le : ((31 / 100 : ℝ) * Real.sqrt a + (25 / 1000 : ℝ) * m3) ^ 2 ≤
          ((312 / 1000 : ℝ) * m1) ^ 2 := by
        rw [mul_pow, hm1_sq]
        have hsqa : (Real.sqrt a) ^ 2 = a := Real.sq_sqrt ha_pos.le
        have hrew : m3 ^ 2 + dm32 - dm21 = m3 ^ 2 + a := by dsimp only [a]; ring
        rw [hrew]
        have h1 : ((312 / 1000 : ℝ) ^ 2 * (m3 ^ 2 + a)) -
            ((31 / 100 : ℝ) * Real.sqrt a + (25 / 1000 : ℝ) * m3) ^ 2 =
            ((31 / 100 : ℝ) * m3 - (25 / 1000 : ℝ) * Real.sqrt a) ^ 2 +
              ((312 / 1000 : ℝ) ^ 2 - (31 / 100) ^ 2 - (25 / 1000) ^ 2) * (m3 ^ 2 + a) := by
          ring_nf
          rw [hsqa]
          ring
        have hmargin : 0 ≤ (312 / 1000 : ℝ) ^ 2 - (31 / 100) ^ 2 - (25 / 1000) ^ 2 := by norm_num
        have hpos_sum : 0 ≤ m3 ^ 2 + a := add_nonneg (sq_nonneg m3) ha_pos.le
        have hsq0 : 0 ≤ ((31 / 100 : ℝ) * m3 - (25 / 1000 : ℝ) * Real.sqrt a) ^ 2 := sq_nonneg _
        have hmul0 : 0 ≤ ((312 / 1000 : ℝ) ^ 2 - (31 / 100) ^ 2 - (25 / 1000) ^ 2) * (m3 ^ 2 + a) :=
          mul_nonneg hmargin hpos_sum
        linarith only [h1, hsq0, hmul0]
      nlinarith only [hsq_le, hm1_nonneg, hm3, Real.sqrt_nonneg a]
    linarith only [hrhs]
  have hrewrite :
      m1 * (Real.cos θ12) ^ 2 * (Real.cos θ13) ^ 2 -
        m2 * (Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2 -
        m3 * (Real.sin θ13) ^ 2 =
      m1 * (((Real.cos θ12) ^ 2 - (Real.sin θ12) ^ 2) * (Real.cos θ13) ^ 2) -
        (m2 - m1) * ((Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2) -
        m3 * (Real.sin θ13) ^ 2 := by ring
  have hterm1 : (312 / 1000 : ℝ) * m1 ≤
      m1 * (((Real.cos θ12) ^ 2 - (Real.sin θ12) ^ 2) * (Real.cos θ13) ^ 2) := by
    nlinarith only [hm1_nonneg, hA_ge]
  have hterm2 : (m2 - m1) * ((Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2) ≤
      (76 / 100000 : ℝ) * (34 / 100) :=
    mul_le_mul hm2m1_lt.le hs12c13_le (by positivity) (by norm_num)
  have hterm3 : m3 * (Real.sin θ13) ^ 2 ≤ (25 / 1000 : ℝ) * m3 := by
    nlinarith only [hm3, hs13_le]
  linarith only [hlo, hrewrite, hterm1, hterm2, hterm3, hcs, ha_lo]

/-- General Law-of-Cosines exact cancellation theorem for 3 positive amplitudes forming a triangle:
if `a, b, c > 0` satisfy `a ≤ b + c`, `b ≤ a + c`, `c ≤ a + b`, then there exist phases `α, β ∈ ℝ`
with `a + b e^{i α} + c e^{i β} = 0` identically. -/
lemma three_vector_exact_cancellation {a b c : ℝ}
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (h1 : a ≤ b + c) (h2 : b ≤ a + c) (h3 : c ≤ a + b) :
    ∃ α β : ℝ,
      (a : ℂ) + (b : ℂ) * Complex.exp (Complex.I * (α : ℂ)) +
        (c : ℂ) * Complex.exp (Complex.I * (β : ℂ)) = 0 := by
  set x : ℝ := (c ^ 2 - a ^ 2 - b ^ 2) / (2 * a * b)
  set y : ℝ := (b ^ 2 - a ^ 2 - c ^ 2) / (2 * a * c)
  have hx_lo : -1 ≤ x := by
    dsimp only [x]
    rw [le_div_iff₀ (by positivity)]
    nlinarith
  have hx_hi : x ≤ 1 := by
    dsimp only [x]
    rw [div_le_iff₀ (by positivity)]
    nlinarith
  have hy_lo : -1 ≤ y := by
    dsimp only [y]
    rw [le_div_iff₀ (by positivity)]
    nlinarith
  have hy_hi : y ≤ 1 := by
    dsimp only [y]
    rw [div_le_iff₀ (by positivity)]
    nlinarith
  refine ⟨Real.arccos x, -Real.arccos y, ?_⟩
  have hre_exp : ∀ θ : ℝ, (Complex.exp (Complex.I * (θ : ℂ))).re = Real.cos θ := fun θ => by
    rw [mul_comm, Complex.exp_mul_I, Complex.add_re, ← Complex.ofReal_cos, Complex.ofReal_re,
      ← Complex.ofReal_sin, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im,
      Complex.I_re, Complex.I_im]
    ring
  have him_exp : ∀ θ : ℝ, (Complex.exp (Complex.I * (θ : ℂ))).im = Real.sin θ := fun θ => by
    rw [mul_comm, Complex.exp_mul_I, Complex.add_im, ← Complex.ofReal_cos, Complex.ofReal_im,
      ← Complex.ofReal_sin, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
      Complex.I_re, Complex.I_im]
    ring
  apply Complex.ext
  · simp only [Complex.add_re, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im,
      Complex.zero_re, zero_mul, sub_zero, hre_exp, Real.cos_neg,
      Real.cos_arccos hx_lo hx_hi, Real.cos_arccos hy_lo hy_hi]
    dsimp only [x, y]
    field_simp [ha.ne', hb.ne', hc.ne']
    ring
  · simp only [Complex.add_im, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
      Complex.zero_im, zero_mul, add_zero, him_exp, Real.sin_neg,
      Real.sin_arccos]
    have hsq_eq : (b * Real.sqrt (1 - x ^ 2)) ^ 2 = (c * Real.sqrt (1 - y ^ 2)) ^ 2 := by
      rw [mul_pow, mul_pow,
        Real.sq_sqrt (by nlinarith : 0 ≤ 1 - x ^ 2),
        Real.sq_sqrt (by nlinarith : 0 ≤ 1 - y ^ 2)]
      dsimp only [x, y]
      field_simp [ha.ne', hb.ne', hc.ne']
      ring
    have hnonneg1 : 0 ≤ b * Real.sqrt (1 - x ^ 2) := mul_nonneg hb.le (Real.sqrt_nonneg _)
    have hnonneg2 : 0 ≤ c * Real.sqrt (1 - y ^ 2) := mul_nonneg hc.le (Real.sqrt_nonneg _)
    have heq : b * Real.sqrt (1 - x ^ 2) = c * Real.sqrt (1 - y ^ 2) := by nlinarith
    linarith

/-- **Exact Normal-Ordering Cancellation Funnel Witness:**
for `m1 = 3/1000 eV`, `m2 = 9/1000 eV`, `m3 = 50/1000 eV`, `θ12 = arcsin(√(3/10))` (`s12² = 3/10`,
`c12² = 7/10`), `θ13 = arcsin(√(2/100))` (`s13² = 2/100`, `c13² = 98/100`), and any `δ : ℝ`:
1. `mBetaBeta` changes sign along the real axis between `(α21 = π, α31 = 2 δ)` (`> 0`) and
   `(α21 = π, α31 = 2 δ + π)` (`< 0`), AND
2. There exist exact Majorana phases `(α21, α31)` where `mBetaBeta = 0` identically! -/
theorem mBetaBeta_no_cancellation_funnel_witness (δ : ℝ) :
    let θ12 : ℝ := Real.arcsin (Real.sqrt (3 / 10))
    let θ13 : ℝ := Real.arcsin (Real.sqrt (2 / 100))
    (Real.sin θ12) ^ 2 = 3 / 10 ∧ (Real.cos θ12) ^ 2 = 7 / 10 ∧
    (Real.sin θ13) ^ 2 = 2 / 100 ∧ (Real.cos θ13) ^ 2 = 98 / 100 ∧
    0 < (mBetaBeta (3 / 1000) (9 / 1000) (50 / 1000) θ12 θ13 δ Real.pi (2 * δ)).re ∧
    (mBetaBeta (3 / 1000) (9 / 1000) (50 / 1000) θ12 θ13 δ Real.pi (2 * δ + Real.pi)).re < 0 ∧
    ∃ α21 α31 : ℝ, mBetaBeta (3 / 1000) (9 / 1000) (50 / 1000) θ12 θ13 δ α21 α31 = 0 := by
  dsimp only
  set θ12 : ℝ := Real.arcsin (Real.sqrt (3 / 10))
  set θ13 : ℝ := Real.arcsin (Real.sqrt (2 / 100))
  have hs12_bound : Real.sqrt (3 / 10) ≤ 1 := by
    rw [Real.sqrt_le_one]; norm_num
  have hs13_bound : Real.sqrt (2 / 100) ≤ 1 := by
    rw [Real.sqrt_le_one]; norm_num
  have hs12 : (Real.sin θ12) ^ 2 = 3 / 10 := by
    dsimp only [θ12]
    rw [Real.sin_arcsin (by linarith [Real.sqrt_nonneg (3 / 10 : ℝ)]) hs12_bound,
      Real.sq_sqrt (by norm_num)]
  have hc12 : (Real.cos θ12) ^ 2 = 7 / 10 := by
    have := Real.sin_sq_add_cos_sq θ12
    linarith
  have hs13 : (Real.sin θ13) ^ 2 = 2 / 100 := by
    dsimp only [θ13]
    rw [Real.sin_arcsin (by linarith [Real.sqrt_nonneg (2 / 100 : ℝ)]) hs13_bound,
      Real.sq_sqrt (by norm_num)]
  have hc13 : (Real.cos θ13) ^ 2 = 98 / 100 := by
    have := Real.sin_sq_add_cos_sq θ13
    linarith
  have hexp_pi : Complex.exp (Complex.I * (Real.pi : ℂ)) = -1 := by
    rw [mul_comm]
    exact Complex.exp_pi_mul_I
  have hpos_re : 0 < (mBetaBeta (3 / 1000) (9 / 1000) (50 / 1000) θ12 θ13 δ Real.pi (2 * δ)).re := by
    unfold mBetaBeta
    have h0 : (2 * δ - 2 * δ : ℝ) = 0 := by ring
    rw [h0, hexp_pi]
    simp only [Complex.ofReal_zero, mul_zero, Complex.exp_zero, mul_one, mul_neg_one]
    have hsimp :
        ((3 / 1000 : ℝ) : ℂ) * ((Real.cos θ12 : ℂ) ^ 2 * (Real.cos θ13 : ℂ) ^ 2) +
          -(((9 / 1000 : ℝ) : ℂ) * ((Real.sin θ12 : ℂ) ^ 2 * (Real.cos θ13 : ℂ) ^ 2)) +
          ((50 / 1000 : ℝ) : ℂ) * (Real.sin θ13 : ℂ) ^ 2 =
        (((3 / 1000 : ℝ) * ((Real.cos θ12) ^ 2 * (Real.cos θ13) ^ 2) -
          (9 / 1000 : ℝ) * ((Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2) +
          (50 / 1000 : ℝ) * (Real.sin θ13) ^ 2 : ℝ) : ℂ) := by
      push_cast; ring
    rw [hsimp, Complex.ofReal_re, hc12, hs12, hc13, hs13]
    norm_num
  have hneg_re :
      (mBetaBeta (3 / 1000) (9 / 1000) (50 / 1000) θ12 θ13 δ Real.pi (2 * δ + Real.pi)).re < 0 := by
    unfold mBetaBeta
    have hpi : (2 * δ + Real.pi - 2 * δ : ℝ) = Real.pi := by ring
    rw [hpi, hexp_pi]
    simp only [mul_neg_one]
    have hsimp :
        ((3 / 1000 : ℝ) : ℂ) * ((Real.cos θ12 : ℂ) ^ 2 * (Real.cos θ13 : ℂ) ^ 2) +
          -(((9 / 1000 : ℝ) : ℂ) * ((Real.sin θ12 : ℂ) ^ 2 * (Real.cos θ13 : ℂ) ^ 2)) +
          -(((50 / 1000 : ℝ) : ℂ) * (Real.sin θ13 : ℂ) ^ 2) =
        (((3 / 1000 : ℝ) * ((Real.cos θ12) ^ 2 * (Real.cos θ13) ^ 2) -
          (9 / 1000 : ℝ) * ((Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2) -
          (50 / 1000 : ℝ) * (Real.sin θ13) ^ 2 : ℝ) : ℂ) := by
      push_cast; ring
    rw [hsimp, Complex.ofReal_re, hc12, hs12, hc13, hs13]
    norm_num
  have hzero : ∃ α21 α31 : ℝ,
      mBetaBeta (3 / 1000) (9 / 1000) (50 / 1000) θ12 θ13 δ α21 α31 = 0 := by
    set a : ℝ := (3 / 1000 : ℝ) * ((Real.cos θ12) ^ 2 * (Real.cos θ13) ^ 2)
    set b : ℝ := (9 / 1000 : ℝ) * ((Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2)
    set c : ℝ := (50 / 1000 : ℝ) * (Real.sin θ13) ^ 2
    have ha_val : a = 2058 / 1000000 := by dsimp only [a]; rw [hc12, hc13]; norm_num
    have hb_val : b = 2646 / 1000000 := by dsimp only [b]; rw [hs12, hc13]; norm_num
    have hc_val : c = 1000 / 1000000 := by dsimp only [c]; rw [hs13]; norm_num
    obtain ⟨α, β, hcancel⟩ := three_vector_exact_cancellation
      (by linarith : 0 < a) (by linarith : 0 < b) (by linarith : 0 < c)
      (by linarith : a ≤ b + c) (by linarith : b ≤ a + c) (by linarith : c ≤ a + b)
    refine ⟨α, β + 2 * δ, ?_⟩
    unfold mBetaBeta
    have hsub : β + 2 * δ - 2 * δ = β := by ring
    rw [hsub]
    have heq :
        ((3 / 1000 : ℝ) : ℂ) * ((Real.cos θ12 : ℂ) ^ 2 * (Real.cos θ13 : ℂ) ^ 2) +
          ((9 / 1000 : ℝ) : ℂ) * ((Real.sin θ12 : ℂ) ^ 2 * (Real.cos θ13 : ℂ) ^ 2) *
            Complex.exp (Complex.I * (α : ℂ)) +
          ((50 / 1000 : ℝ) : ℂ) * (Real.sin θ13 : ℂ) ^ 2 *
            Complex.exp (Complex.I * (β : ℂ)) =
        (a : ℂ) + (b : ℂ) * Complex.exp (Complex.I * (α : ℂ)) +
          (c : ℂ) * Complex.exp (Complex.I * (β : ℂ)) := by
      dsimp only [a, b, c]
      push_cast
      ring
    rw [heq]
    exact hcancel
  exact ⟨hs12, hc12, hs13, hc13, hpos_re, hneg_re, hzero⟩

/-- **Pure Dirac-Branch `0νββ` Discriminator (`m_{ββ}^{Dirac} = 0`):**
for lepton-number-conserving pure warped Dirac neutrinos (Part 1C's Dirac branch), the `ΔL = 2`
Majorana mass entry vanishes identically (`m_1^{Maj} = m_2^{Maj} = m_3^{Maj} = 0`), giving
`mBetaBeta 0 0 0 θ12 θ13 δ α21 α31 = 0` for all angles and phases — cleanly contrasting with
Majorana IO where `‖mBetaBeta‖ > 14 meV` unconditionally. -/
theorem mBetaBeta_dirac_limit_zero (θ12 θ13 δ α21 α31 : ℝ) :
    mBetaBeta 0 0 0 θ12 θ13 δ α21 α31 = 0 := by
  unfold mBetaBeta
  simp

/-- **Part 2 Headline Theorem (Module 59, `.mathematics`):**
Exact 6-parameter Majorana PMNS unitarity, Majorana-phase-invariant leptonic Jarlskog invariant
with universal `1 / (6 √3)` ceiling, `mBetaBeta` PMNS first-row equivalence & triangle bounds,
universal ALL-`m_3 ≥ 0` IO strict positivity (`|m_{ββ}| > 14 meV`), exact NO cancellation
funnel witness (`mBetaBeta = 0`), and vanishing `ΔL = 2` Dirac limit (`mBetaBeta 0 0 0 = 0`). -/
theorem pmns_majorana_unitarity_jarlskog_and_neutrinoless_double_beta_bounds :
    (∀ θ12 θ23 θ13 δ α21 α31 : ℝ,
      (pmnsMatrix θ12 θ23 θ13 δ α21 α31)ᴴ * pmnsMatrix θ12 θ23 θ13 δ α21 α31 = 1 ∧
      pmnsMatrix θ12 θ23 θ13 δ α21 α31 * (pmnsMatrix θ12 θ23 θ13 δ α21 α31)ᴴ = 1 ∧
      (∀ i j k l : Fin 3,
        jarlskogQuartet (pmnsMatrix θ12 θ23 θ13 δ α21 α31) i j k l =
          jarlskogQuartet (ckmStandard θ12 θ23 θ13 δ) i j k l) ∧
      jarlskogQuartet (pmnsMatrix θ12 θ23 θ13 δ α21 α31) 0 0 1 1 =
        (1 / 8) * Real.sin (2 * θ12) * Real.sin (2 * θ23) * Real.sin (2 * θ13) *
          Real.cos θ13 * Real.sin δ ∧
      |jarlskogQuartet (pmnsMatrix θ12 θ23 θ13 δ α21 α31) 0 0 1 1| ≤ 1 / (6 * Real.sqrt 3)) ∧
    (∀ m1 m2 m3 θ12 θ23 θ13 δ α21 α31 : ℝ,
      ∑ i : Fin 3, ((![m1, m2, m3] i : ℝ) : ℂ) * (pmnsMatrix θ12 θ23 θ13 δ α21 α31 0 i) ^ 2 =
        mBetaBeta m1 m2 m3 θ12 θ13 δ α21 α31) ∧
    (∀ m1 m2 m3 θ12 θ13 δ α21 α31 : ℝ, 0 ≤ m1 → 0 ≤ m2 → 0 ≤ m3 →
      ‖mBetaBeta m1 m2 m3 θ12 θ13 δ α21 α31‖ ≤
        m1 * (Real.cos θ12) ^ 2 * (Real.cos θ13) ^ 2 +
        m2 * (Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2 +
        m3 * (Real.sin θ13) ^ 2 ∧
      ‖mBetaBeta m1 m2 m3 θ12 θ13 δ 0 (2 * δ)‖ =
        m1 * (Real.cos θ12) ^ 2 * (Real.cos θ13) ^ 2 +
        m2 * (Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2 +
        m3 * (Real.sin θ13) ^ 2 ∧
      m1 * (Real.cos θ12) ^ 2 * (Real.cos θ13) ^ 2 -
        m2 * (Real.sin θ12) ^ 2 * (Real.cos θ13) ^ 2 -
        m3 * (Real.sin θ13) ^ 2 ≤
        ‖mBetaBeta m1 m2 m3 θ12 θ13 δ α21 α31‖) ∧
    (∀ m3 θ12 θ13 δ α21 α31 : ℝ, 0 ≤ m3 →
      (66 / 100 : ℝ) ≤ (Real.cos θ12) ^ 2 →
      (975 / 1000 : ℝ) ≤ (Real.cos θ13) ^ 2 →
      (14 / 1000 : ℝ) <
        ‖mBetaBeta (Real.sqrt (m3 ^ 2 + 2484 / 1000000 - 749 / 10000000))
          (Real.sqrt (m3 ^ 2 + 2484 / 1000000)) m3 θ12 θ13 δ α21 α31‖) ∧
    (∀ δ : ℝ,
      let θ12 : ℝ := Real.arcsin (Real.sqrt (3 / 10))
      let θ13 : ℝ := Real.arcsin (Real.sqrt (2 / 100))
      0 < (mBetaBeta (3 / 1000) (9 / 1000) (50 / 1000) θ12 θ13 δ Real.pi (2 * δ)).re ∧
      (mBetaBeta (3 / 1000) (9 / 1000) (50 / 1000) θ12 θ13 δ Real.pi (2 * δ + Real.pi)).re < 0 ∧
      ∃ α21 α31 : ℝ, mBetaBeta (3 / 1000) (9 / 1000) (50 / 1000) θ12 θ13 δ α21 α31 = 0) ∧
    (∀ θ12 θ13 δ α21 α31 : ℝ, mBetaBeta 0 0 0 θ12 θ13 δ α21 α31 = 0) := by
  refine ⟨fun θ12 θ23 θ13 δ α21 α31 => ?_,
    mBetaBeta_eq_pmns_first_row_sum,
    fun _ _ _ _ _ _ _ _ hm1 hm2 hm3 => mBetaBeta_triangle_bounds hm1 hm2 hm3 _ _ _ _ _,
    fun _ _ _ _ _ _ hm3 hc12 hc13 => mBetaBeta_io_universal_all_m3_strict_pos hm3 hc12 hc13,
    fun δ => ?_,
    mBetaBeta_dirac_limit_zero⟩
  · obtain ⟨hL, hR⟩ := pmnsMatrix_unitary θ12 θ23 θ13 δ α21 α31
    obtain ⟨hind, htrig, _, hceil⟩ :=
      pmns_jarlskog_majorana_invariance_trig_and_ceiling θ12 θ23 θ13 δ α21 α31
    exact ⟨hL, hR, hind, htrig, hceil⟩
  · have hw := mBetaBeta_no_cancellation_funnel_witness δ
    exact ⟨hw.2.2.2.2.1, hw.2.2.2.2.2.1, hw.2.2.2.2.2.2⟩

end MajoranaPmnsJarlskogAndNeutrinolessDoubleBeta

/-! ## Part 3 — Exact Pilaftsis–Underwood Resonant Leptogenesis & First-Principles Harvey–Turner Sphaleron `c_sph = 28/79` -/

section ResonantLeptogenesisAndHarveyTurnerSphaleron

/-! ### 3A. Exact Resonant CP-Asymmetry Regulator & Davidson–Ibarra Hierarchical Ceiling -/

/-- Exact Pilaftsis–Underwood (2004, Nucl. Phys. B 692, 303) resonant self-energy CP-asymmetry
regulator `f_res(Δ, Γ) = Δ Γ / (Δ² + Γ²)`.
Physical dictionary: `Δ ≡ (M₂² - M₁²) / M₁ ≃ 2 (M₂ - M₁)` and `Γ = Γ₂`, so the unique positive
global peak `Δ = Γ` corresponds to `|M₂ - M₁| = Γ₂ / 2` (or `|M₂ - M₁| = (Γ₁ + Γ₂) / 2` in the
combined mixing+oscillation regulator). -/
def resonantReg (Δ Γ : ℝ) : ℝ :=
  Δ * Γ / (Δ ^ 2 + Γ ^ 2)

/-- Exact Davidson–Ibarra hierarchical (`M₁ ≪ M₂,₃`, using `m₃ - m₁ ≤ m_max`) Type-I leptogenesis
upper bound `ε₁^{DI} = (3 / (16 π)) * (M₁ m_max / v²)`, where `v = v_EW / √2 ≈ 174 GeV`
(`v_EW ≈ 246 GeV` is the SM Higgs VEV). -/
def davidsonIbarraBound (M1 mMax v : ℝ) : ℝ :=
  (3 / (16 * Real.pi)) * (M1 * mMax / v ^ 2)

theorem resonantReg_calculus_ceiling_and_unique_peak {Γ : ℝ} (hΓ : 0 < Γ) :
    (∀ Δ : ℝ, HasDerivAt (fun x : ℝ => resonantReg x Γ)
      (Γ * (Γ ^ 2 - Δ ^ 2) / (Δ ^ 2 + Γ ^ 2) ^ 2) Δ) ∧
    (∀ Δ : ℝ, |resonantReg Δ Γ| ≤ 1 / 2) ∧
    (∀ Δ : ℝ, resonantReg Δ Γ = 1 / 2 ↔ Δ = Γ) ∧
    StrictMonoOn (fun x : ℝ => resonantReg x Γ) (Set.Icc 0 Γ) ∧
    StrictAntiOn (fun x : ℝ => resonantReg x Γ) (Set.Ici Γ) := by
  have hderiv : ∀ Δ : ℝ, HasDerivAt (fun x : ℝ => resonantReg x Γ)
      (Γ * (Γ ^ 2 - Δ ^ 2) / (Δ ^ 2 + Γ ^ 2) ^ 2) Δ := by
    intro Δ
    have hden_pos : 0 < Δ ^ 2 + Γ ^ 2 := by positivity
    have hnum : HasDerivAt (fun x : ℝ => x * Γ) Γ Δ := by
      simpa using (hasDerivAt_id Δ).mul_const Γ
    have hden : HasDerivAt (fun x : ℝ => x ^ 2 + Γ ^ 2) (2 * Δ) Δ := by
      have hsq : HasDerivAt (fun x : ℝ => x ^ 2) (2 * Δ) Δ := by
        simpa using hasDerivAt_pow 2 Δ
      exact hsq.add_const (Γ ^ 2)
    have hq := hnum.fun_div hden hden_pos.ne'
    have hfun : (fun x : ℝ => x * Γ / (x ^ 2 + Γ ^ 2)) = fun x : ℝ => resonantReg x Γ := rfl
    rw [hfun] at hq
    convert hq using 1
    ring
  have hceil : ∀ Δ : ℝ, |resonantReg Δ Γ| ≤ 1 / 2 := by
    intro Δ
    unfold resonantReg
    have hden_pos : 0 < Δ ^ 2 + Γ ^ 2 := by positivity
    rw [abs_div, abs_mul, abs_of_pos hΓ, abs_of_pos hden_pos, div_le_iff₀ hden_pos]
    have hsq : 0 ≤ (|Δ| - Γ) ^ 2 := sq_nonneg _
    rw [sub_sq, sq_abs] at hsq
    linarith
  have huniq : ∀ Δ : ℝ, resonantReg Δ Γ = 1 / 2 ↔ Δ = Γ := by
    intro Δ
    unfold resonantReg
    have hden_pos : 0 < Δ ^ 2 + Γ ^ 2 := by positivity
    rw [div_eq_iff hden_pos.ne']
    constructor
    · intro h
      have hsq : (Δ - Γ) ^ 2 = 0 := by linarith
      exact sub_eq_zero.mp (sq_eq_zero_iff.mp hsq)
    · rintro rfl
      ring
  have hdiff : ∀ x y : ℝ,
      resonantReg y Γ - resonantReg x Γ =
        Γ * (y - x) * (Γ ^ 2 - x * y) / ((x ^ 2 + Γ ^ 2) * (y ^ 2 + Γ ^ 2)) := by
    intro x y
    unfold resonantReg
    have hx : x ^ 2 + Γ ^ 2 ≠ 0 := by positivity
    have hy : y ^ 2 + Γ ^ 2 ≠ 0 := by positivity
    field_simp [hx, hy]
    ring
  have hmono : StrictMonoOn (fun x : ℝ => resonantReg x Γ) (Set.Icc 0 Γ) := by
    intro x hx y hy hlt
    rw [Set.mem_Icc] at hx hy
    have hsub : 0 < resonantReg y Γ - resonantReg x Γ := by
      rw [hdiff x y]
      have hxy : x * y < Γ ^ 2 := by nlinarith
      have hnum : 0 < Γ * (y - x) * (Γ ^ 2 - x * y) :=
        mul_pos (mul_pos hΓ (sub_pos.mpr hlt)) (sub_pos.mpr hxy)
      have hden : 0 < (x ^ 2 + Γ ^ 2) * (y ^ 2 + Γ ^ 2) := by positivity
      exact div_pos hnum hden
    linarith
  have hanti : StrictAntiOn (fun x : ℝ => resonantReg x Γ) (Set.Ici Γ) := by
    intro x hx y hy hlt
    rw [Set.mem_Ici] at hx hy
    have hsub : resonantReg y Γ - resonantReg x Γ < 0 := by
      rw [hdiff x y]
      have hxy : Γ ^ 2 < x * y := by nlinarith
      have hnum : Γ * (y - x) * (Γ ^ 2 - x * y) < 0 :=
        mul_neg_of_pos_of_neg (mul_pos hΓ (sub_pos.mpr hlt)) (sub_neg.mpr hxy)
      have hden : 0 < (x ^ 2 + Γ ^ 2) * (y ^ 2 + Γ ^ 2) := by positivity
      exact div_neg_of_neg_of_pos hnum hden
    linarith
  exact ⟨hderiv, hceil, huniq, hmono, hanti⟩

/-- Exact Witness-B Davidson–Ibarra hierarchical ceiling (`M₁ = 5000 GeV`, `m_max = 0.05 eV`,
`v = v_EW / √2 = 174 GeV`, assuming `M₁ ≪ M₂,₃` and `m₃ - m₁ ≤ m_max`):
`davidsonIbarraBound < 5 × 10⁻¹³`, bypassed by `> 10⁶×` at the resonant peak
`resonantReg Γ Γ = 1 / 2` (`|M₂ - M₁| = Γ₂ / 2`) even for a small benchmark CP-violating Yukawa
alignment factor `Im[(Y† Y)₁₂²] / ((Y† Y)₁₁ (Y† Y)₂₂) = 1 / 10⁵`. -/
theorem witness_b_davidson_ibarra_nogo_and_resonant_bypass :
    davidsonIbarraBound 5000 (5 / (10 : ℝ) ^ 11) 174 < 5 / (10 : ℝ) ^ 13 ∧
    (∀ Γ : ℝ, 0 < Γ →
      resonantReg Γ Γ = 1 / 2 ∧
      (10 : ℝ) ^ 6 * davidsonIbarraBound 5000 (5 / (10 : ℝ) ^ 11) 174 <
        (1 / (10 : ℝ) ^ 5) * resonantReg Γ Γ) := by
  have hpi : (314 / 100 : ℝ) < Real.pi := by
    linarith [Real.pi_gt_d2]
  have hDI : davidsonIbarraBound 5000 (5 / (10 : ℝ) ^ 11) 174 < 5 / (10 : ℝ) ^ 13 := by
    unfold davidsonIbarraBound
    have h1 : 3 / (16 * Real.pi) < 3 / (16 * (314 / 100 : ℝ)) :=
      div_lt_div_of_pos_left (by norm_num) (by norm_num) (by linarith)
    have h2 : (3 / (16 * Real.pi)) * (5000 * (5 / (10 : ℝ) ^ 11) / 174 ^ 2) <
        (3 / (16 * (314 / 100 : ℝ))) * (5000 * (5 / (10 : ℝ) ^ 11) / 174 ^ 2) :=
      mul_lt_mul_of_pos_right h1 (by norm_num)
    have h3 : (3 / (16 * (314 / 100 : ℝ))) * (5000 * (5 / (10 : ℝ) ^ 11) / 174 ^ 2) <
        5 / (10 : ℝ) ^ 13 := by norm_num
    exact lt_trans h2 h3
  refine ⟨hDI, fun Γ hΓ => ?_⟩
  have hpeak : resonantReg Γ Γ = 1 / 2 :=
    (resonantReg_calculus_ceiling_and_unique_peak hΓ).2.2.1 Γ |>.mpr rfl
  refine ⟨hpeak, ?_⟩
  rw [hpeak]
  linarith

/-! ### 3B. First-Principles Harvey–Turner (1990) Electroweak Sphaleron Chemical Equilibrium -/

/-- Symmetric-phase (`T > T_EW`, `μ_W = 0`) relativistic chemical-potential equilibrium for `N_g`
fermion generations and `N_H` complex Higgs doublets (Harvey–Turner 1990):
- Yukawa equilibrium: `μ_{uR} = μ_Q + μ_H`, `μ_{dR} = μ_Q - μ_H`, `∑ μ_{eR} = ∑ μ_L - N_g μ_H`;
- Electroweak `SU(2)_L` sphaleron equilibrium: `3 N_g μ_Q + ∑ μ_L = 0`;
- Hypercharge neutrality `Q_Y = 0`:
  `N_g (2 μ_Q + 3 μ_H) + (-2 ∑ μ_L + N_g μ_H) + 2 N_H μ_H = 0`
  (equivalently `N_g μ_Q + 2 N_g μ_{uR} - N_g μ_{dR} - ∑ μ_L - ∑ μ_{eR} + 2 N_H μ_H = 0`). -/
structure SphaleronEquilibrium (Ng NH : ℝ) where
  μQ : ℝ
  μuR : ℝ
  μdR : ℝ
  μL_sum : ℝ
  μeR_sum : ℝ
  μH : ℝ
  yukawa_u : μuR = μQ + μH
  yukawa_d : μdR = μQ - μH
  yukawa_e : μeR_sum = μL_sum - Ng * μH
  sphaleron : 3 * Ng * μQ + μL_sum = 0
  hypercharge : Ng * (2 * μQ + 3 * μH) + (-2 * μL_sum + Ng * μH) + 2 * NH * μH = 0

/-- Baryon number density (in units of `T² / 6`): `B = N_g (2 μ_Q + μ_{uR} + μ_{dR})`. -/
def baryonDensity {Ng NH : ℝ} (eq : SphaleronEquilibrium Ng NH) : ℝ :=
  Ng * (2 * eq.μQ + eq.μuR + eq.μdR)

/-- Lepton number density (in units of `T² / 6`): `L = 2 ∑ μ_L + ∑ μ_{eR}`. -/
def leptonDensity {Ng NH : ℝ} (eq : SphaleronEquilibrium Ng NH) : ℝ :=
  2 * eq.μL_sum + eq.μeR_sum

/-- Harvey–Turner symmetric-phase sphaleron `B`-from-`(B - L)` conversion fraction
`c_sph(N_g, N_H) = (8 N_g + 4 N_H) / (22 N_g + 13 N_H)`. -/
def cSphaleron (Ng NH : ℝ) : ℝ :=
  (8 * Ng + 4 * NH) / (22 * Ng + 13 * NH)

/-- Explicit constructive non-vacuity witness for `SphaleronEquilibrium Ng NH` parameterized by
the quark-doublet chemical potential `μQ` (for any `2 * Ng + NH ≠ 0`). -/
def sphaleronEquilibriumOfMuQ (Ng NH μQ : ℝ) (hden : 2 * Ng + NH ≠ 0) :
    SphaleronEquilibrium Ng NH where
  μQ := μQ
  μH := -(4 * Ng) / (2 * Ng + NH) * μQ
  μuR := μQ + -(4 * Ng) / (2 * Ng + NH) * μQ
  μdR := μQ - -(4 * Ng) / (2 * Ng + NH) * μQ
  μL_sum := -(3 * Ng * μQ)
  μeR_sum := -(3 * Ng * μQ) - Ng * (-(4 * Ng) / (2 * Ng + NH) * μQ)
  yukawa_u := rfl
  yukawa_d := rfl
  yukawa_e := rfl
  sphaleron := by ring
  hypercharge := by
    have h : (2 * Ng + NH) * (-(4 * Ng) / (2 * Ng + NH)) = -(4 * Ng) :=
      mul_div_cancel₀ _ hden
    have hmul : (2 * Ng + NH) *
        (Ng * (2 * μQ + 3 * (-(4 * Ng) / (2 * Ng + NH) * μQ)) +
          (-2 * -(3 * Ng * μQ) + Ng * (-(4 * Ng) / (2 * Ng + NH) * μQ)) +
          2 * NH * (-(4 * Ng) / (2 * Ng + NH) * μQ)) = 0 := by
      linear_combination (4 * Ng + 2 * NH) * μQ * h
    exact (mul_eq_zero.mp hmul).resolve_left hden

/-- First-principles derivation of the Harvey–Turner (1990) sphaleron conversion factor
`B = ((8 N_g + 4 N_H) / (22 N_g + 13 N_H)) (B - L)` and SM value `c_sph(3, 1) = 28 / 79`. -/
theorem harvey_turner_sphaleron_derivation {Ng NH : ℝ}
    (hNg : 0 < Ng) (hNH : 0 ≤ NH) (eq : SphaleronEquilibrium Ng NH) :
    Ng * eq.μQ + 2 * Ng * eq.μuR - Ng * eq.μdR - eq.μL_sum - eq.μeR_sum + 2 * NH * eq.μH = 0 ∧
    eq.μH = -(4 * Ng) / (2 * Ng + NH) * eq.μQ ∧
    baryonDensity eq = 4 * Ng * eq.μQ ∧
    baryonDensity eq - leptonDensity eq = Ng * (22 * Ng + 13 * NH) / (2 * Ng + NH) * eq.μQ ∧
    baryonDensity eq = cSphaleron Ng NH * (baryonDensity eq - leptonDensity eq) := by
  have hden1 : 2 * Ng + NH ≠ 0 := by linarith
  have hden2 : 22 * Ng + 13 * NH ≠ 0 := by linarith
  have hrawY :
      Ng * eq.μQ + 2 * Ng * eq.μuR - Ng * eq.μdR - eq.μL_sum - eq.μeR_sum + 2 * NH * eq.μH = 0 := by
    linear_combination eq.hypercharge + 2 * Ng * eq.yukawa_u - Ng * eq.yukawa_d - eq.yukawa_e
  have hμL : eq.μL_sum = -(3 * Ng * eq.μQ) := by linarith [eq.sphaleron]
  have hμH_lin : (2 * Ng + NH) * eq.μH = -(4 * Ng) * eq.μQ := by
    have hY := eq.hypercharge
    rw [hμL] at hY
    linarith
  have hμH : eq.μH = -(4 * Ng) / (2 * Ng + NH) * eq.μQ := by
    field_simp [hden1]
    linarith
  have hB : baryonDensity eq = 4 * Ng * eq.μQ := by
    unfold baryonDensity
    rw [eq.yukawa_u, eq.yukawa_d]
    ring
  have hBmL : baryonDensity eq - leptonDensity eq =
      Ng * (22 * Ng + 13 * NH) / (2 * Ng + NH) * eq.μQ := by
    unfold leptonDensity
    rw [hB, eq.yukawa_e, hμL, hμH]
    field_simp [hden1]
    ring
  have hconv : baryonDensity eq = cSphaleron Ng NH * (baryonDensity eq - leptonDensity eq) := by
    rw [hBmL, hB]
    unfold cSphaleron
    field_simp [hden1, hden2]
    ring
  exact ⟨hrawY, hμH, hB, hBmL, hconv⟩

theorem cSphaleron_sm_and_bounds :
    cSphaleron 3 1 = 28 / 79 ∧
    (∀ Ng NH : ℝ, 0 < Ng → 0 < NH →
      0 < cSphaleron Ng NH ∧
      (4 / 13 : ℝ) < cSphaleron Ng NH ∧
      cSphaleron Ng NH < 4 / 11 ∧
      cSphaleron Ng NH < 1 / 2) := by
  refine ⟨by unfold cSphaleron; norm_num, fun Ng NH hNg hNH => ?_⟩
  unfold cSphaleron
  have hden : 0 < 22 * Ng + 13 * NH := by positivity
  refine ⟨div_pos (by positivity) hden, ?_, ?_, ?_⟩
  · rw [div_lt_div_iff₀ (by norm_num) hden]; linarith
  · rw [div_lt_div_iff₀ hden (by norm_num)]; linarith
  · rw [div_lt_div_iff₀ hden (by norm_num)]; linarith

/-- Non-vacuity of `SphaleronEquilibrium Ng NH`: for any `0 < Ng`, `0 ≤ NH`, `0 < μQ`, the
explicit solution `sphaleronEquilibriumOfMuQ` has strictly positive baryon density `4 Ng μQ` and
strictly positive `B - L` density, specializing at SM (`Ng = 3, NH = 1, μQ = 1`) to `B = 12` and
`B - L = 237 / 7`. -/
theorem sphaleronEquilibrium_nonvacuous :
    (∀ Ng NH μQ : ℝ, 0 < Ng → 0 ≤ NH → 0 < μQ →
      ∃ eq : SphaleronEquilibrium Ng NH,
        baryonDensity eq = 4 * Ng * μQ ∧
        0 < baryonDensity eq ∧
        0 < baryonDensity eq - leptonDensity eq) ∧
    (∃ eq : SphaleronEquilibrium 3 1,
      baryonDensity eq = 12 ∧
      baryonDensity eq - leptonDensity eq = 237 / 7 ∧
      0 < baryonDensity eq ∧
      0 < baryonDensity eq - leptonDensity eq) := by
  have hgen : ∀ Ng NH μQ : ℝ, 0 < Ng → 0 ≤ NH → 0 < μQ →
      ∃ eq : SphaleronEquilibrium Ng NH,
        baryonDensity eq = 4 * Ng * μQ ∧
        0 < baryonDensity eq ∧
        0 < baryonDensity eq - leptonDensity eq := by
    intro Ng NH μQ hNg hNH hμQ
    have hden : 2 * Ng + NH ≠ 0 := by linarith
    refine ⟨sphaleronEquilibriumOfMuQ Ng NH μQ hden, ?_⟩
    have hHT := harvey_turner_sphaleron_derivation hNg hNH (sphaleronEquilibriumOfMuQ Ng NH μQ hden)
    have hB_eq : baryonDensity (sphaleronEquilibriumOfMuQ Ng NH μQ hden) = 4 * Ng * μQ := hHT.2.2.1
    have hBmL_eq : baryonDensity (sphaleronEquilibriumOfMuQ Ng NH μQ hden) -
        leptonDensity (sphaleronEquilibriumOfMuQ Ng NH μQ hden) =
        Ng * (22 * Ng + 13 * NH) / (2 * Ng + NH) * μQ := hHT.2.2.2.1
    refine ⟨hB_eq, ?_, ?_⟩
    · rw [hB_eq]; positivity
    · rw [hBmL_eq]
      have hden_pos : 0 < 2 * Ng + NH := by linarith
      have hnum_pos : 0 < 22 * Ng + 13 * NH := by linarith
      positivity
  have hsm : ∃ eq : SphaleronEquilibrium 3 1,
      baryonDensity eq = 12 ∧
      baryonDensity eq - leptonDensity eq = 237 / 7 ∧
      0 < baryonDensity eq ∧
      0 < baryonDensity eq - leptonDensity eq := by
    let eq : SphaleronEquilibrium 3 1 := sphaleronEquilibriumOfMuQ 3 1 1 (by norm_num)
    have hμQ : eq.μQ = 1 := rfl
    have hHT := harvey_turner_sphaleron_derivation (by norm_num : (0 : ℝ) < 3)
      (by norm_num : (0 : ℝ) ≤ 1) eq
    have hB : baryonDensity eq = 12 := by
      have h1 := hHT.2.2.1
      rw [hμQ] at h1
      linarith
    have hBmL : baryonDensity eq - leptonDensity eq = 237 / 7 := by
      have h1 := hHT.2.2.2.1
      rw [hμQ] at h1
      linarith
    exact ⟨eq, hB, hBmL, by linarith, by linarith⟩
  exact ⟨hgen, hsm⟩

/-! ### 3C. Exact Baryon-to-Photon Ratio & Planck Witness -/

/-- Exact leptogenesis baryon-to-photon ratio
`η_B = (s / n_γ) * c_sph * Y_{N₁}^{eq}(0) * ε₁ * κ`.
Physical dictionary & sign convention:
- `eps1 ≡ ε₁^{(B-L)} = -ε₁^{(L)} = (Γ(N₁ → L̄ H̄) - Γ(N₁ → L H)) / Γ_tot > 0`
  (since `Y_{B-L} = -Y_L` and `Y_B = c_sph Y_{B-L}`);
- `Y_{N₁}^{eq}(0) = 135 ζ(3) / (4 π⁴ g_{*S}) ≈ 3.902 × 10⁻³` for a `g_N = 2` Majorana fermion at
  `g_{*S} = 106.75`, with `s₀ / n_{γ,0} = 7.04`;
- At Witness B's `T_rh = 4.85 TeV` and `M₁ = 5 TeV`, `z_rh = M₁ / T_rh ≈ 1.031` yields
  `Y_{N₁}^{eq}(z_rh) ≈ 0.832 Y_{N₁}^{eq}(0)` (`~17%` finite-mass threshold suppression folded into
  the washout/efficiency factor `κ`). -/
def etaB_leptogenesis (c_sph s_over_ngamma Y_eq0 eps1 kappa : ℝ) : ℝ :=
  s_over_ngamma * c_sph * Y_eq0 * eps1 * kappa

/-- Exact Witness-B TeV resonant leptogenesis Planck-2018 certificate:
`c_sph = 28/79`, `s₀ / n_{γ,0} = 7.04`, `Y_{N₁}^{eq}(0) = 0.0039`, `ε₁^{(B-L)} = 2.1 × 10⁻⁶`,
`κ = 0.03` (absorbing the `~17%` `z_rh ≈ 1.031` threshold factor) yields
`60 / 10¹¹ < η_B < 63 / 10¹¹` (`≈ 6.13 × 10⁻¹⁰`, within Planck 2018 `(6.12 ± 0.04) × 10⁻¹⁰`). -/
theorem witness_b_resonant_leptogenesis_planck_certificate :
    (60 / (10 : ℝ) ^ 11) <
      etaB_leptogenesis (cSphaleron 3 1) (704 / 100) (39 / 10000) (21 / 10000000) (3 / 100) ∧
    etaB_leptogenesis (cSphaleron 3 1) (704 / 100) (39 / 10000) (21 / 10000000) (3 / 100) <
      63 / (10 : ℝ) ^ 11 := by
  unfold etaB_leptogenesis cSphaleron
  constructor <;> norm_num

/-- **Part 3 Headline Theorem (Module 59, `.mathematics`):**
Exact Pilaftsis–Underwood resonant CP regulator calculus/ceiling/unique peak, Davidson–Ibarra
Witness-B hierarchical no-go & resonant bypass, first-principles Harvey–Turner sphaleron
derivation of `c_sph = (8 N_g + 4 N_H) / (22 N_g + 13 N_H)` and SM `28 / 79` with explicit
non-vacuous equilibrium witnesses (`B = 12`, `B - L = 237 / 7`), and Planck 2018 `η_B`
certificate. -/
theorem resonant_leptogenesis_davidson_ibarra_and_harvey_turner_sphaleron :
    (∀ Γ : ℝ, 0 < Γ →
      (∀ Δ : ℝ, HasDerivAt (fun x : ℝ => resonantReg x Γ)
        (Γ * (Γ ^ 2 - Δ ^ 2) / (Δ ^ 2 + Γ ^ 2) ^ 2) Δ) ∧
      (∀ Δ : ℝ, |resonantReg Δ Γ| ≤ 1 / 2) ∧
      (∀ Δ : ℝ, resonantReg Δ Γ = 1 / 2 ↔ Δ = Γ) ∧
      StrictMonoOn (fun x : ℝ => resonantReg x Γ) (Set.Icc 0 Γ) ∧
      StrictAntiOn (fun x : ℝ => resonantReg x Γ) (Set.Ici Γ)) ∧
    davidsonIbarraBound 5000 (5 / (10 : ℝ) ^ 11) 174 < 5 / (10 : ℝ) ^ 13 ∧
    (∀ Γ : ℝ, 0 < Γ →
      resonantReg Γ Γ = 1 / 2 ∧
      (10 : ℝ) ^ 6 * davidsonIbarraBound 5000 (5 / (10 : ℝ) ^ 11) 174 <
        (1 / (10 : ℝ) ^ 5) * resonantReg Γ Γ) ∧
    (∀ (Ng NH : ℝ), 0 < Ng → 0 ≤ NH → ∀ eq : SphaleronEquilibrium Ng NH,
      eq.μH = -(4 * Ng) / (2 * Ng + NH) * eq.μQ ∧
      baryonDensity eq = 4 * Ng * eq.μQ ∧
      baryonDensity eq - leptonDensity eq = Ng * (22 * Ng + 13 * NH) / (2 * Ng + NH) * eq.μQ ∧
      baryonDensity eq = cSphaleron Ng NH * (baryonDensity eq - leptonDensity eq)) ∧
    (∀ Ng NH μQ : ℝ, 0 < Ng → 0 ≤ NH → 0 < μQ →
      ∃ eq : SphaleronEquilibrium Ng NH,
        baryonDensity eq = 4 * Ng * μQ ∧
        0 < baryonDensity eq ∧
        0 < baryonDensity eq - leptonDensity eq) ∧
    (∃ eq : SphaleronEquilibrium 3 1,
      baryonDensity eq = 12 ∧
      baryonDensity eq - leptonDensity eq = 237 / 7 ∧
      0 < baryonDensity eq ∧
      0 < baryonDensity eq - leptonDensity eq) ∧
    cSphaleron 3 1 = 28 / 79 ∧
    (∀ Ng NH : ℝ, 0 < Ng → 0 < NH → 0 < cSphaleron Ng NH ∧ cSphaleron Ng NH < 1 / 2) ∧
    ((60 / (10 : ℝ) ^ 11) <
      etaB_leptogenesis (cSphaleron 3 1) (704 / 100) (39 / 10000) (21 / 10000000) (3 / 100) ∧
     etaB_leptogenesis (cSphaleron 3 1) (704 / 100) (39 / 10000) (21 / 10000000) (3 / 100) <
      63 / (10 : ℝ) ^ 11) := by
  refine ⟨fun _ hΓ => resonantReg_calculus_ceiling_and_unique_peak hΓ,
    witness_b_davidson_ibarra_nogo_and_resonant_bypass.1,
    witness_b_davidson_ibarra_nogo_and_resonant_bypass.2,
    fun _ _ hNg hNH eq => ?_,
    sphaleronEquilibrium_nonvacuous.1,
    sphaleronEquilibrium_nonvacuous.2,
    cSphaleron_sm_and_bounds.1,
    fun _ _ hNg hNH => ⟨(cSphaleron_sm_and_bounds.2 _ _ hNg hNH).1,
      (cSphaleron_sm_and_bounds.2 _ _ hNg hNH).2.2.2⟩,
    witness_b_resonant_leptogenesis_planck_certificate⟩
  have hHT := harvey_turner_sphaleron_derivation hNg hNH eq
  exact ⟨hHT.2.1, hHT.2.2.1, hHT.2.2.2.1, hHT.2.2.2.2⟩

end ResonantLeptogenesisAndHarveyTurnerSphaleron

/-! ## Part 4 — Rooted 8-Sector Cosmology-Closure `Spine.clr` Unification Bridge -/

section ClrCosmologyClosureBridge

/-- **Part 4 Headline Theorem (Module 59, `.rooted` via `Foundation.Rung0.{capital, Spine.clr}`,
`Foundation.Bessel.R0`, Mod 43, Mod 47, Mod 53, Mod 54, Mod 56 & Mod 58):**
1. **Melted Early-Universe Phase (`0 < r ≤ 4`):** `clr η (1 / r) 0 K < 0` for all `K > 0`, unique
   non-negative equilibrium `K = 0`, `capital (R0 0) 0 = 0`, `V_GW_lead c ε 0 0 u = 0`,
   `vacDepth κ ε 0 = 0`, and `critTemp cBB κ ε 0 = 0` (pre-crystallization symmetric black brane);
2. **Supercritical Coherence-Ascent Throat & Warped-Neutrino Suppression Bridge
   (`4 < r_IR < r_UV₁ < r_UV₂`):** unique strictly ordered equilibria `0 < K_IR < K_UV₁ < K_UV₂`
   (with explicit uniqueness clauses and `F_Bessel = capital > 0`) generate a strictly positive
   warped IR scale `χ_star > 0`, positive `vacDepth` and `critTemp`, strict UV-ascent throat growth
   `kL_GW ε K_UV₁ K_IR < kL_GW ε K_UV₂ K_IR` & `4 kL_GW(K_UV₁) < 4 kL_GW(K_UV₂)`, AND strict
   UV-ascent suppression of BOTH `warpedDiracNeutrinoMass` and `warpedMajoranaSeesawMass` for all
   UV-localized `c_L > 1 / 2, c_R > 1 / 2` and positive `(y, v, M_R)`;
3. **Locked `K_UV = 10 * K_IR`, `ε = ε_half` 8-Sector Cosmology-Closure Witness:**
   simultaneously locks ALL EIGHT sectors:
   - (1) `Spine.clr = 0` & `F_Bessel = capital > 0` (`4 < r_IR < r_UV`),
   - (2) Mod 53/56 GW throat `35 < T_GW < 38`, `140 < 4 * T_GW < 152`, and positive throat
         crystallization / reheating for all `M_UV, cSM, cBB, κ, T_n > 0`,
   - (3) Mod 43 gauged `U(1)_{B-L}` 15-vs-16 anomaly uniquely mandating right-handed `ν_R^c`
         (`q_ν = 1`),
   - (4) Mod 54 + Part 1 warped bulk sub-eV neutrino masses evaluated DIRECTLY on `T_GW` (both
         Dirac `< 10⁻¹⁰ GeV` and TeV Majorana seesaw `< 10⁻¹¹ GeV`),
   - (5) Part 1D + Part 2 NO/IO mass-sum separation (`NO < 0.072 eV < IO` under flat-`Λ`CDM with
         `∑ m_ν > 0` prior, gap `> 39 meV`) and universal ALL-`m_3 ≥ 0` IO `0νββ` floor
         (`|m_{ββ}| > 14 meV`),
   - (6) Active post-crystallization sphalerons chained directly to Sector 2's throat `reheatTemp`
         (`4850 ≤ (E_vac / cSM)^(1/4) → 159 < reheatTemp cSM cBB E_vac T_n`) with first-principles
         Harvey–Turner `c_sph = 28 / 79` and non-vacuous SM witness (`B = 12`, `B - L = 237 / 7`),
   - (7) Part 3 TeV resonant leptogenesis bypassing Davidson–Ibarra (`< 5 × 10⁻¹³`) at `M_1 = 5 TeV`
         to hit Planck `η_B ∈ (60 / 10¹¹, 63 / 10¹¹)`,
   - (8) Mod 58 `Str[1] = 0` singlet DM thermal plateau (`σ_SI` invariant + LZ-2024 reopening for
         all `m_S ≥ 7 / 2` TeV) freezing out below the exact same Sector 2 throat `reheatTemp`
         (`4850 ≤ (E_vac / cSM)^(1/4) → m_S * 1000 / 25 < reheatTemp cSM cBB E_vac T_n` for all
         `7 / 2 ≤ m_S ≤ 2227 / 100` TeV). -/
theorem clr_coherence_neutrino_leptogenesis_cosmology_closure_bridge :
    (∀ η r c ε u κ cBB : ℝ,
      0 < η → 0 < r → r ≤ 4 →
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
        0 < M_UV * u_GW ε K_UV₁ K_IR ∧
        0 < vacDepth κ ε (M_UV * u_GW ε K_UV₁ K_IR) ∧
        0 < critTemp cBB κ ε (M_UV * u_GW ε K_UV₁ K_IR) ∧
        kL_GW ε K_UV₁ K_IR < kL_GW ε K_UV₂ K_IR ∧
        4 * kL_GW ε K_UV₁ K_IR < 4 * kL_GW ε K_UV₂ K_IR ∧
        (∀ y v MR cL cR : ℝ, 0 < y → 0 < v → 0 < MR → 1 / 2 < cL → 1 / 2 < cR →
          warpedDiracNeutrinoMass y v cL cR (kL_GW ε K_UV₂ K_IR) <
            warpedDiracNeutrinoMass y v cL cR (kL_GW ε K_UV₁ K_IR) ∧
          warpedMajoranaSeesawMass y v MR cL cR (kL_GW ε K_UV₂ K_IR) <
            warpedMajoranaSeesawMass y v MR cL cR (kL_GW ε K_UV₁ K_IR))) ∧
    (∀ K_IR η : ℝ, 0 < K_IR → 0 < η →
      let K_UV : ℝ := 10 * K_IR
      let r_IR : ℝ := 2 * K_IR / Foundation.Bessel.R0 K_IR
      let r_UV : ℝ := 2 * K_UV / Foundation.Bessel.R0 K_UV
      let T_GW : ℝ := kL_GW ε_half K_UV K_IR
      -- Sector 1: Spine.clr & Coherence Capital
      4 < r_IR ∧ r_IR < r_UV ∧
      clr η (1 / r_IR) 0 K_IR = 0 ∧ clr η (1 / r_UV) 0 K_UV = 0 ∧
      F_Bessel K_IR = capital (Foundation.Bessel.R0 K_IR) K_IR ∧
      F_Bessel K_UV = capital (Foundation.Bessel.R0 K_UV) K_UV ∧
      0 < capital (Foundation.Bessel.R0 K_IR) K_IR ∧
      0 < capital (Foundation.Bessel.R0 K_UV) K_UV ∧
      -- Sector 2: Mod 53 & Mod 56 GW throat & crystallization window
      (35 : ℝ) < T_GW ∧ T_GW < 38 ∧
      (140 : ℝ) < 4 * T_GW ∧ 4 * T_GW < 152 ∧
      (∀ M_UV cSM cBB κ T_n : ℝ,
        0 < M_UV → 0 < cSM → 0 < cBB → 0 < κ → 0 < T_n →
        let χ_star : ℝ := M_UV * u_GW ε_half K_UV K_IR
        let E_vac : ℝ := vacDepth κ ε_half χ_star
        0 < χ_star ∧ 0 < E_vac ∧ 0 < critTemp cBB κ ε_half χ_star ∧
        (E_vac / cSM) ^ ((1 : ℝ) / 4) < reheatTemp cSM cBB E_vac T_n) ∧
      -- Sector 3: Mod 43 gauged U(1)_{B-L} ν_R necessity
      (bl_linear_15 = -1 ∧ bl_cubic_15 = -1 ∧
        ∀ qν : ℚ, (bl_linear_16 qν = 0 ↔ qν = 1) ∧ (bl_cubic_16 qν = 0 ↔ qν = 1)) ∧
      -- Sector 4: Mod 54 + Part 1 warped bulk sub-eV neutrino masses directly on T_GW
      (0 < warpedDiracNeutrinoMass 1 174 (1 / 2) (13 / 10) T_GW ∧
        warpedDiracNeutrinoMass 1 174 (1 / 2) (13 / 10) T_GW < 1 / (10 : ℝ) ^ 10 ∧
        0 < seesawLightMass (warpedDiracNeutrinoMass 1 174 (7 / 10) (7 / 10) T_GW) 5000 ∧
        seesawLightMass (warpedDiracNeutrinoMass 1 174 (7 / 10) (7 / 10) T_GW) 5000 <
          warpedMajoranaSeesawMass 1 174 5000 (7 / 10) (7 / 10) T_GW ∧
        warpedMajoranaSeesawMass 1 174 5000 (7 / 10) (7 / 10) T_GW < 1 / (10 : ℝ) ^ 11) ∧
      -- Sector 5: Part 1D + Part 2 NO/IO mass-sum separation & universal IO 0νββ floor
      (sumMassNO 0 (749 / 10000000) (2513 / 1000000) < 72 / 1000 ∧
        (72 / 1000 : ℝ) < sumMassIO 0 (749 / 10000000) (2484 / 1000000) ∧
        (39 / 1000 : ℝ) <
          sumMassIO 0 (749 / 10000000) (2484 / 1000000) -
          sumMassNO 0 (749 / 10000000) (2513 / 1000000) ∧
        ∀ m3 θ12 θ13 δ α21 α31 : ℝ, 0 ≤ m3 →
          (66 / 100 : ℝ) ≤ (Real.cos θ12) ^ 2 →
          (975 / 1000 : ℝ) ≤ (Real.cos θ13) ^ 2 →
          (14 / 1000 : ℝ) <
            ‖mBetaBeta (Real.sqrt (m3 ^ 2 + 2484 / 1000000 - 749 / 10000000))
              (Real.sqrt (m3 ^ 2 + 2484 / 1000000)) m3 θ12 θ13 δ α21 α31‖) ∧
      -- Sector 6: Post-crystallization active sphalerons chained to throat `reheatTemp` & non-vacuous SM `c_sph = 28/79`
      ((∀ M_UV cSM cBB κ T_n : ℝ,
          0 < M_UV → 0 < cSM → 0 < cBB → 0 < κ → 0 < T_n →
          let χ_star : ℝ := M_UV * u_GW ε_half K_UV K_IR
          let E_vac : ℝ := vacDepth κ ε_half χ_star
          (4850 : ℝ) ≤ (E_vac / cSM) ^ ((1 : ℝ) / 4) →
          (159 : ℝ) < reheatTemp cSM cBB E_vac T_n) ∧
        cSphaleron 3 1 = 28 / 79 ∧
        (∀ eq : SphaleronEquilibrium 3 1,
          baryonDensity eq = (28 / 79 : ℝ) * (baryonDensity eq - leptonDensity eq)) ∧
        (∃ eq : SphaleronEquilibrium 3 1,
          baryonDensity eq = 12 ∧
          baryonDensity eq - leptonDensity eq = 237 / 7 ∧
          0 < baryonDensity eq ∧
          0 < baryonDensity eq - leptonDensity eq)) ∧
      -- Sector 7: Part 3 resonant leptogenesis bypasses Davidson–Ibarra to hit Planck η_B
      (davidsonIbarraBound 5000 (5 / (10 : ℝ) ^ 11) 174 < 5 / (10 : ℝ) ^ 13 ∧
        (∀ Γ : ℝ, 0 < Γ → resonantReg Γ Γ = 1 / 2) ∧
        (60 / (10 : ℝ) ^ 11) <
          etaB_leptogenesis (cSphaleron 3 1) (704 / 100) (39 / 10000) (21 / 10000000) (3 / 100) ∧
        etaB_leptogenesis (cSphaleron 3 1) (704 / 100) (39 / 10000) (21 / 10000000) (3 / 100) <
          63 / (10 : ℝ) ^ 11) ∧
      -- Sector 8: Mod 58 Str[1] = 0 singlet DM thermal plateau chained to the exact same throat `reheatTemp`
      ((∀ lam fN mN mh mS c_th Ω_obs : ℝ,
          lam ≠ 0 → mS ≠ 0 → mh ≠ 0 → 0 < c_th → 0 < Ω_obs →
          relicDensity c_th (singletAnnih lam mS) = Ω_obs →
          singletSigmaSI lam fN mN mh mS =
            (4 * fN ^ 2 * mN ^ 4 / mh ^ 4) * (c_th / Ω_obs)) ∧
        (∀ mS : ℝ, 7 / 2 ≤ mS → (834 / 1000 : ℝ) < (240 / 1000) * (mS / 1)) ∧
        (∀ M_UV cSM cBB κ T_n : ℝ,
          0 < M_UV → 0 < cSM → 0 < cBB → 0 < κ → 0 < T_n →
          let χ_star : ℝ := M_UV * u_GW ε_half K_UV K_IR
          let E_vac : ℝ := vacDepth κ ε_half χ_star
          (4850 : ℝ) ≤ (E_vac / cSM) ^ ((1 : ℝ) / 4) →
          ∀ mS : ℝ, 7 / 2 ≤ mS → mS ≤ 2227 / 100 →
            mS * 1000 / 25 < reheatTemp cSM cBB E_vac T_n))) := by
  refine ⟨?_, ?_, ?_⟩
  · intro η r c ε u κ cBB hη hr_pos hr_le
    exact clr_coherence_ascent_crystallization_and_cnr_window.1 η r c ε u κ cBB hη hr_pos hr_le
  · intro η r_IR r_UV₁ r_UV₂ ε cBB κ M_UV hη hIR h1 h12 hε hcBB hκ hMUV
    obtain ⟨K_IR, K_UV₁, K_UV₂, hKIR_pos, hK1, hK12,
      hclr_IR, hclr_UV₁, hclr_UV₂, huniq_IR, huniq_UV₁, huniq_UV₂,
      hF_IR, hF_UV₁, hF_UV₂, hcap_IR, hcap_UV₁, hcap_UV₂,
      hχ_pos, hvac_pos, hTc_pos, _, _, hkL4_lt⟩ :=
      clr_coherence_ascent_crystallization_and_cnr_window.2.1
        η r_IR r_UV₁ r_UV₂ ε cBB κ M_UV hη hIR h1 h12 hε hcBB hκ hMUV
    have hkL_lt : kL_GW ε K_UV₁ K_IR < kL_GW ε K_UV₂ K_IR := by linarith
    have hkL1_pos : 0 < kL_GW ε K_UV₁ K_IR := by
      unfold kL_GW
      have hgt1 : 1 < K_UV₁ / K_IR := (one_lt_div hKIR_pos).mpr hK1
      exact mul_pos (one_div_pos.mpr hε) (Real.log_pos hgt1)
    have hkL2_pos : 0 < kL_GW ε K_UV₂ K_IR := lt_trans hkL1_pos hkL_lt
    have hnu_anti : ∀ y v MR cL cR : ℝ,
        0 < y → 0 < v → 0 < MR → 1 / 2 < cL → 1 / 2 < cR →
        warpedDiracNeutrinoMass y v cL cR (kL_GW ε K_UV₂ K_IR) <
          warpedDiracNeutrinoMass y v cL cR (kL_GW ε K_UV₁ K_IR) ∧
        warpedMajoranaSeesawMass y v MR cL cR (kL_GW ε K_UV₂ K_IR) <
          warpedMajoranaSeesawMass y v MR cL cR (kL_GW ε K_UV₁ K_IR) := by
      intro y v MR cL cR hy hv hMR hcL hcR
      have hfL_lt : fIRSq cL (kL_GW ε K_UV₂ K_IR) < fIRSq cL (kL_GW ε K_UV₁ K_IR) :=
        fIRSq_uv_strictAnti_in_T hcL hkL1_pos hkL2_pos hkL_lt
      have hfR_lt : fIRSq cR (kL_GW ε K_UV₂ K_IR) < fIRSq cR (kL_GW ε K_UV₁ K_IR) :=
        fIRSq_uv_strictAnti_in_T hcR hkL1_pos hkL2_pos hkL_lt
      have hfL2_pos : 0 < fIRSq cL (kL_GW ε K_UV₂ K_IR) := fIRSq_pos cL hkL2_pos
      have hfR2_pos : 0 < fIRSq cR (kL_GW ε K_UV₂ K_IR) := fIRSq_pos cR hkL2_pos
      have hsL_lt : Real.sqrt (fIRSq cL (kL_GW ε K_UV₂ K_IR)) <
          Real.sqrt (fIRSq cL (kL_GW ε K_UV₁ K_IR)) :=
        Real.sqrt_lt_sqrt hfL2_pos.le hfL_lt
      have hsR_lt : Real.sqrt (fIRSq cR (kL_GW ε K_UV₂ K_IR)) <
          Real.sqrt (fIRSq cR (kL_GW ε K_UV₁ K_IR)) :=
        Real.sqrt_lt_sqrt hfR2_pos.le hfR_lt
      have hD_lt : warpedDiracNeutrinoMass y v cL cR (kL_GW ε K_UV₂ K_IR) <
          warpedDiracNeutrinoMass y v cL cR (kL_GW ε K_UV₁ K_IR) := by
        unfold warpedDiracNeutrinoMass
        have hprod : Real.sqrt (fIRSq cL (kL_GW ε K_UV₂ K_IR)) *
            Real.sqrt (fIRSq cR (kL_GW ε K_UV₂ K_IR)) <
            Real.sqrt (fIRSq cL (kL_GW ε K_UV₁ K_IR)) *
            Real.sqrt (fIRSq cR (kL_GW ε K_UV₁ K_IR)) :=
          mul_lt_mul'' hsL_lt hsR_lt (Real.sqrt_nonneg _) (Real.sqrt_nonneg _)
        have h1 : y * v * Real.sqrt (fIRSq cL (kL_GW ε K_UV₂ K_IR)) *
            Real.sqrt (fIRSq cR (kL_GW ε K_UV₂ K_IR)) =
            (y * v) * (Real.sqrt (fIRSq cL (kL_GW ε K_UV₂ K_IR)) *
              Real.sqrt (fIRSq cR (kL_GW ε K_UV₂ K_IR))) := by ring
        have h2 : y * v * Real.sqrt (fIRSq cL (kL_GW ε K_UV₁ K_IR)) *
            Real.sqrt (fIRSq cR (kL_GW ε K_UV₁ K_IR)) =
            (y * v) * (Real.sqrt (fIRSq cL (kL_GW ε K_UV₁ K_IR)) *
              Real.sqrt (fIRSq cR (kL_GW ε K_UV₁ K_IR))) := by ring
        rw [h1, h2]
        exact mul_lt_mul_of_pos_left hprod (mul_pos hy hv)
      have hM_lt : warpedMajoranaSeesawMass y v MR cL cR (kL_GW ε K_UV₂ K_IR) <
          warpedMajoranaSeesawMass y v MR cL cR (kL_GW ε K_UV₁ K_IR) := by
        unfold warpedMajoranaSeesawMass
        have hprod : fIRSq cL (kL_GW ε K_UV₂ K_IR) * fIRSq cR (kL_GW ε K_UV₂ K_IR) <
            fIRSq cL (kL_GW ε K_UV₁ K_IR) * fIRSq cR (kL_GW ε K_UV₁ K_IR) :=
          mul_lt_mul'' hfL_lt hfR_lt hfL2_pos.le hfR2_pos.le
        have h1 : (y * v) ^ 2 / MR * fIRSq cL (kL_GW ε K_UV₂ K_IR) *
            fIRSq cR (kL_GW ε K_UV₂ K_IR) =
            ((y * v) ^ 2 / MR) * (fIRSq cL (kL_GW ε K_UV₂ K_IR) *
              fIRSq cR (kL_GW ε K_UV₂ K_IR)) := by ring
        have h2 : (y * v) ^ 2 / MR * fIRSq cL (kL_GW ε K_UV₁ K_IR) *
            fIRSq cR (kL_GW ε K_UV₁ K_IR) =
            ((y * v) ^ 2 / MR) * (fIRSq cL (kL_GW ε K_UV₁ K_IR) *
              fIRSq cR (kL_GW ε K_UV₁ K_IR)) := by ring
        rw [h1, h2]
        exact mul_lt_mul_of_pos_left hprod (by positivity)
      exact ⟨hD_lt, hM_lt⟩
    exact ⟨K_IR, K_UV₁, K_UV₂, hKIR_pos, hK1, hK12,
      hclr_IR, hclr_UV₁, hclr_UV₂, huniq_IR, huniq_UV₁, huniq_UV₂,
      hF_IR, hF_UV₁, hF_UV₂, hcap_IR, hcap_UV₁, hcap_UV₂,
      hχ_pos, hvac_pos, hTc_pos, hkL_lt, hkL4_lt, hnu_anti⟩
  · intro K_IR η hKIR hη
    dsimp only
    set K_UV : ℝ := 10 * K_IR
    set T_GW : ℝ := kL_GW ε_half K_UV K_IR
    have h58 := clr_coherence_dark_matter_survival_and_dilution_bridge.2.2 K_IR η hKIR hη
    dsimp only at h58
    have hT_gt35 : (35 : ℝ) < T_GW := h58.2.2.2.2.2.2.2.2.1
    have hT_lt38 : T_GW < 38 := h58.2.2.2.2.2.2.2.2.2.1
    have hT4_gt140 : (140 : ℝ) < 4 * T_GW := h58.2.2.2.2.2.2.2.2.2.2.1
    have hT4_lt152 : 4 * T_GW < 152 := h58.2.2.2.2.2.2.2.2.2.2.2.1
    have hthroat_rh : ∀ M_UV cSM cBB κ T_n : ℝ,
        0 < M_UV → 0 < cSM → 0 < cBB → 0 < κ → 0 < T_n →
        let χ_star : ℝ := M_UV * u_GW ε_half K_UV K_IR
        let E_vac : ℝ := vacDepth κ ε_half χ_star
        0 < χ_star ∧ 0 < E_vac ∧ 0 < critTemp cBB κ ε_half χ_star ∧
        (E_vac / cSM) ^ ((1 : ℝ) / 4) < reheatTemp cSM cBB E_vac T_n := by
      intro M_UV cSM cBB κ T_n hMUV hcSM hcBB hκ hTn
      dsimp only
      have hth := h58.2.2.2.2.2.2.2.2.2.2.2.2.1 M_UV cSM cBB κ T_n hMUV hcSM hcBB hκ hTn
      have hrh : (vacDepth κ ε_half (M_UV * u_GW ε_half K_UV K_IR) / cSM) ^ ((1 : ℝ) / 4) <
          reheatTemp cSM cBB (vacDepth κ ε_half (M_UV * u_GW ε_half K_UV K_IR)) T_n := by
        unfold reheatTemp
        apply Real.rpow_lt_rpow (div_nonneg hth.2.1.le hcSM.le) _ (by norm_num)
        exact div_lt_div_of_pos_right (by linarith [show (0 : ℝ) < 3 * cBB * T_n ^ 4 by positivity])
          hcSM
      exact ⟨hth.1, hth.2.1, hth.2.2.1, hrh⟩
    have h43 := bl_anomaly_15_nonzero_and_nuR_uniqueness
    have hnu := warped_neutrino_witness_b_sub_ev hT_gt35.le
    have hms := nufit60_mass_sum_ordering_floors
    have hsph_sm : ∀ eq : SphaleronEquilibrium 3 1,
        baryonDensity eq = (28 / 79 : ℝ) * (baryonDensity eq - leptonDensity eq) := by
      intro eq
      have h := (harvey_turner_sphaleron_derivation (by norm_num : (0 : ℝ) < 3)
        (by norm_num : (0 : ℝ) ≤ 1) eq).2.2.2.2
      rw [cSphaleron_sm_and_bounds.1] at h
      exact h
    exact ⟨h58.1, h58.2.1, h58.2.2.1, h58.2.2.2.1,
      h58.2.2.2.2.1, h58.2.2.2.2.2.1,
      h58.2.2.2.2.2.2.1, h58.2.2.2.2.2.2.2.1,
      hT_gt35, hT_lt38, hT4_gt140, hT4_lt152,
      hthroat_rh,
      ⟨h43.1, h43.2.2.1, fun qν => ⟨h43.2.2.2.2.2.1 qν, h43.2.2.2.2.2.2 qν⟩⟩,
      ⟨hnu.1, hnu.2.1, hnu.2.2.2.2.2.2.1, hnu.2.2.2.2.2.2.2, hnu.2.2.2.2.1⟩,
      ⟨hms.2.2.1, hms.2.2.2.2.2.1, hms.2.2.2.2.2.2,
        fun _ _ _ _ _ _ hm3 hc12 hc13 => mBetaBeta_io_universal_all_m3_strict_pos hm3 hc12 hc13⟩,
      ⟨fun M_UV cSM cBB κ T_n hMUV hcSM hcBB hκ hTn hfloor => by
          have hrh := (hthroat_rh M_UV cSM cBB κ T_n hMUV hcSM hcBB hκ hTn).2.2.2
          linarith,
        cSphaleron_sm_and_bounds.1, hsph_sm, sphaleronEquilibrium_nonvacuous.2⟩,
      ⟨witness_b_davidson_ibarra_nogo_and_resonant_bypass.1,
        fun Γ hΓ => (witness_b_davidson_ibarra_nogo_and_resonant_bypass.2 Γ hΓ).1,
        witness_b_resonant_leptogenesis_planck_certificate.1,
        witness_b_resonant_leptogenesis_planck_certificate.2⟩,
      ⟨h58.2.2.2.2.2.2.2.2.2.2.2.2.2.1,
        h58.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1,
        fun M_UV cSM cBB κ T_n hMUV hcSM hcBB hκ hTn hfloor mS _ hmS_le => by
          have hrh := (hthroat_rh M_UV cSM cBB κ T_n hMUV hcSM hcBB hκ hTn).2.2.2
          linarith⟩⟩

end ClrCosmologyClosureBridge

/-! ## Registered Rung-2 `NodeMeta` Entries (4 Parts) -/

section RegisteredNodes

def node_type_i_seesaw_warped_localization_and_neutrino_mass_sum_floors : NodeMeta :=
  { decl := ``type_i_seesaw_warped_localization_and_neutrino_mass_sum_floors,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod54.{fIRSq, fIRSq_pos, fIRSq_uv_eq, fIRSq_uv_upper, exp_fourteen_gt_ten_pow_six, fIRSq_O1_six_decade_witness}",
      "MODEL: 2×2 symmetric Type-I seesaw matrix seesawMatrix2 mD MR = [[0, mD], [mD, MR]] with exact eigenvalues seesawEigPlus/seesawEigMinus and light mass seesawLightMass = (√(MR² + 4 mD²) - MR)/2; general n×n block Type-I seesaw Schur-complement congruence over any commutative ring K; warped AdS₅ Dirac neutrino mass warpedDiracNeutrinoMass y v cL cR T = y v √(fIRSq cL T) √(fIRSq cR T) and TeV Majorana seesaw mass warpedMajoranaSeesawMass y v MR cL cR T = (y v)² / MR * fIRSq cL T * fIRSq cR T; and exact 3-neutrino mass sums sumMassNO and sumMassIO",
      "SCOPE: proves exact 2×2 seesaw trace, determinant, characteristic equation, rationalized light mass 2 mD² / (MR + √(MR² + 4 mD²)) > 0, exact strict finite-MR sandwich mD² / (MR (1 + (mD/MR)²)) < seesawLightMass < mD² / MR, and quartic error bound 0 < mD²/MR - seesawLightMass < mD⁴/MR³ for all mD, MR > 0; proves general n×n (and 3×3 complex) block Schur-complement congruence U M Uᵀ = blockDiag(-mD MR⁻¹ mDᵀ, MR) deriving MRinvᵀ = MRinv from MRᵀ = MR (with unitriangular U, det U = 1, U U† = 1 + O((mD M_R⁻¹)²), so the exact Schur complement matches the unitary/Takagi light-neutrino mass matrix up to O(mD⁴/M_R³) as proved in 1A); proves warpedMajoranaSeesawMass = (warpedDiracNeutrinoMass)² / MR and concrete O(1) Witness-B (T ≥ 35, v = v_EW / √2 = 174 GeV, y = 1) sub-eV certificates for BOTH pure warped Dirac (c_L = 1/2, c_R = 13/10 ⇒ m_D < 10⁻¹⁰ GeV = 0.1 eV) and TeV warped Majorana seesaw (MR = 5000 GeV, c_L = c_R = 7/10 ⇒ seesawLightMass < warpedMajoranaSeesawMass < 10⁻¹¹ GeV = 0.01 eV); proves StrictMonoOn and exact m_min = 0 floors for sumMassNO and sumMassIO with NuFIT 6.0 bounds (587/10000 < sumMassNO 0 < 590/10000 < 72/1000 eV, 72/1000 < 985/10000 < sumMassIO 0 < 995/10000 eV, ordering gap > 39 meV, where the 0.072 eV DESI DR1 + Planck 95% CL benchmark assumes flat-ΛCDM with physical prior ∑ m_ν > 0 and relaxes to ~0.11–0.19 eV under w₀ w_a CDM or alternative priors/τ, placing IO in tension within flat-ΛCDM rather than model-independently ruled out). HARD BOUNDARY: tree-level 1-flavor and unitriangular block-matrix Type-I seesaw algebra, continuum 5D warped zero-mode profile fIRSq under Mod 54's e^{-3 k L} normalization convention (v = v_EW / √2 = 174 GeV), and exact 3-neutrino mass-sum arithmetic at fixed NuFIT 6.0 splittings; does NOT compute 1-loop Weinberg-operator RG running, KK right-handed neutrino tower sums, or cosmological ∑ m_ν likelihoods"
    ],
    title := "PART 1 (MOD 59) — EXACT TYPE-I SEESAW BLOCK DIAGONALIZATION, WARPED BULK DIRAC VS. MAJORANA SUPPRESSION & NEUTRINO MASS-SUM ORDERING FLOORS: proves strict 2×2 seesaw sandwich & quartic error, general n×n unitriangular Schur congruence, Witness-B sub-eV Dirac & TeV Majorana certificates, and NuFIT 6.0 NO/IO mass-sum floors",
    paper := "Foundation/Rung2_Matter_3D/NeutrinoSeesawPmnsAndResonantLeptogenesis.lean (Module 59, Part 1)" }

def node_pmns_majorana_unitarity_jarlskog_and_neutrinoless_double_beta_bounds : NodeMeta :=
  { decl := ``pmns_majorana_unitarity_jarlskog_and_neutrinoless_double_beta_bounds,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod54.{ckmStandard, jarlskogQuartet, rephaseCKM, jarlskogQuartet_rephase_invariant, jarlskogQuartet_unitary_transitions, ckmStandard_unitary, jarlskogQuartet_ckmStandard, jarlskogQuartet_ckmStandard_le_universal_ceiling}",
      "MODEL: exact PDG 6-parameter Majorana PMNS matrix pmnsMatrix θ12 θ23 θ13 δ α21 α31 = ckmStandard θ12 θ23 θ13 δ * diag(1, e^{i α21 / 2}, e^{i α31 / 2}) and complex 0νββ effective Majorana mass mBetaBeta m1 m2 m3 θ12 θ13 δ α21 α31 = m1 c12² c13² + m2 s12² c13² e^{i α21} + m3 s13² e^{i (α31 - 2 δ)}",
      "SCOPE: proves exact unitarity (Uᴴ U = 1 ∧ U Uᴴ = 1) for all real 6-parameter PMNS inputs, exact Majorana-phase independence of every Jarlskog quartet (via Mod 54 rephasing invariance), exact double-angle closed form jarlskogQuartet pmnsMatrix 0 0 1 1 = +(1/8) sin(2 θ12) sin(2 θ23) sin(2 θ13) cos θ13 sin δ (and -1/8 on quartet 0 0 1 2, verified against Mod 54's Im(U_{00} U_{11} U^*_{01} U^*_{10}) convention), and universal ceiling |J_PMNS| ≤ 1 / (6 √3); proves exact equivalence mBetaBeta = ∑_i m_i (pmnsMatrix 0 i)², upper triangle bound (saturated at α21 = 0, α31 = 2 δ), reverse-triangle lower bound, universal ALL-m_3 ≥ 0 Inverted-Ordering strict positivity |m_{ββ}| > 14 meV (proved via Cauchy–Schwarz throughout cos²θ12 ≥ 66/100, cos²θ13 ≥ 975/1000 for NuFIT 6.0 splittings and ALL phases), explicit Normal-Ordering cancellation funnel witness at (3, 9, 50) meV, sin²θ12 = 3/10, sin²θ13 = 2/100 exhibiting both a real sign flip and an exact Law-of-Cosines zero mBetaBeta = 0, and the pure lepton-number-conserving warped Dirac limit mBetaBeta 0 0 0 = 0 (making 0νββ a direct discriminator between Part 1C's warped Dirac and Majorana seesaw branches). HARD BOUNDARY: algebraic PMNS unitarity, Jarlskog Majorana-phase invariance, and light-Majorana-exchange |m_{ββ}| complex-plane bounds (plus the vanishing ΔL = 2 Dirac limit) only; does NOT compute nuclear matrix elements M^{0ν}, phase-space factors G_{0ν}, short-range heavy-N exchange, or experimental 0νββ half-life limits"
    ],
    title := "PART 2 (MOD 59) — EXACT 6-PARAMETER MAJORANA PMNS UNITARITY, LEPTONIC JARLSKOG INVARIANT & 0νββ |m_{ββ}| BOUNDS: proves PMNS unitarity, Majorana-phase-invariant Jarlskog ceiling 1/(6√3), universal ALL-m_3 ≥ 0 IO floor |m_{ββ}| > 14 meV, exact NO cancellation funnel m_{ββ} = 0, and Dirac m_{ββ} = 0 discriminator",
    paper := "Foundation/Rung2_Matter_3D/NeutrinoSeesawPmnsAndResonantLeptogenesis.lean (Module 59, Part 2)" }

def node_resonant_leptogenesis_davidson_ibarra_and_harvey_turner_sphaleron : NodeMeta :=
  { decl := ``resonant_leptogenesis_davidson_ibarra_and_harvey_turner_sphaleron,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: Pilaftsis–Underwood (2004, Nucl. Phys. B 692, 303) resonant CP-asymmetry regulator resonantReg Δ Γ = Δ Γ / (Δ² + Γ²) with physical dictionary Δ ≡ (M₂² - M₁²) / M₁ ≃ 2 (M₂ - M₁) and Γ = Γ₂ (so peak Δ = Γ corresponds to |M₂ - M₁| = Γ₂ / 2, or (Γ₁ + Γ₂) / 2 in the combined mixing+oscillation regulator), hierarchical (M₁ ≪ M₂,₃, m₃ - m₁ ≤ m_max) Davidson–Ibarra ceiling davidsonIbarraBound M1 mMax v = (3 / (16 π)) (M1 mMax / v²) with v = v_EW / √2 ≈ 174 GeV (v_EW ≈ 246 GeV), Harvey–Turner (1990) symmetric-phase (T > T_EW, μ_W = 0) chemical equilibrium SphaleronEquilibrium Ng NH with constructive witness sphaleronEquilibriumOfMuQ, baryonDensity, leptonDensity, and cSphaleron Ng NH = (8 Ng + 4 NH) / (22 Ng + 13 NH), and leptogenesis baryon-to-photon ratio etaB_leptogenesis c_sph s_over_ngamma Y_eq0 eps1 kappa with sign convention eps1 ≡ ε₁^{(B-L)} = -ε₁^{(L)} = (Γ(N₁ → L̄ H̄) - Γ(N₁ → L H)) / Γ_tot > 0, Y_{N₁}^{eq}(0) = 135 ζ(3) / (4 π⁴ g_{*S}) ≈ 3.902 × 10⁻³ (g_N = 2 Majorana fermion, g_{*S} = 106.75), and s₀ / n_{γ,0} = 7.04",
      "SCOPE: proves exact HasDerivAt derivative Γ (Γ² - Δ²) / (Δ² + Γ²)², universal ceiling |resonantReg Δ Γ| ≤ 1/2, unique positive global maximum resonantReg Δ Γ = 1/2 ↔ Δ = Γ (|M₂ - M₁| = Γ₂ / 2) with StrictMonoOn on [0, Γ] and StrictAntiOn on [Γ, ∞); proves Witness-B Davidson–Ibarra hierarchical no-go davidsonIbarraBound 5000 (5/10¹¹) 174 < 5/10¹³ (M_1 = 5 TeV, m_max = 0.05 eV, v = v_EW / √2 = 174 GeV) contrasted with >10⁶× resonant enhancement at Δ = Γ for benchmark CP-violating Yukawa alignment factor Im[(Y† Y)₁₂²]/((Y† Y)₁₁ (Y† Y)₂₂) = 10⁻⁵; derives from scratch in SphaleronEquilibrium that μ_H = -4 Ng / (2 Ng + NH) μ_Q, B = 4 Ng μ_Q, B - L = Ng (22 Ng + 13 NH) / (2 Ng + NH) μ_Q, and B = cSphaleron Ng NH * (B - L), proves constructive non-vacuity via sphaleronEquilibriumOfMuQ (SM Ng = 3, NH = 1, μQ = 1 witness B = 12, B - L = 237/7), specializes to SM cSphaleron 3 1 = 28/79 with 0 < cSphaleron < 1/2 (in fact 4/13 < cSphaleron < 4/11); and certifies the Witness-B TeV resonant leptogenesis Planck-2018 witness 60/10¹¹ < etaB_leptogenesis < 63/10¹¹ (≈ 6.13 × 10⁻¹⁰ at ε₁^{(B-L)} = 2.1 × 10⁻⁶, κ = 0.03). HARD BOUNDARY: leading-order single-flavor resonant regulator, hierarchical Davidson–Ibarra bound, massless relativistic symmetric-phase (T > T_EW) chemical equilibrium (neglecting thermal mass corrections and electroweak crossover freeze-out dynamics), and parametric efficiency formula η_B = (s/n_γ) c_sph Y_eq0 ε_1 κ (at Witness B's T_rh = 4.85 TeV and M₁ = 5 TeV, z_rh = M₁ / T_rh ≈ 1.031 yields Y_{N₁}^{eq}(z_rh) ≈ 0.832 Y_{N₁}^{eq}(0), i.e. ~17% finite-mass threshold suppression folded into κ); does NOT solve flavored quantum kinetic Boltzmann equations or dynamically compute washout κ"
    ],
    title := "PART 3 (MOD 59) — EXACT PILAFTSIS–UNDERWOOD RESONANT LEPTOGENESIS, DAVIDSON–IBARRA NO-GO & FIRST-PRINCIPLES HARVEY–TURNER SPHALERON c_sph = 28/79: proves resonant peak at |M₂ - M₁| = Γ₂/2, >10⁶× Davidson–Ibarra bypass at M_1 = 5 TeV, non-vacuous first-principles c_sph = 28/79, and Planck η_B certificate",
    paper := "Foundation/Rung2_Matter_3D/NeutrinoSeesawPmnsAndResonantLeptogenesis.lean (Module 59, Part 3)" }

def node_clr_coherence_neutrino_leptogenesis_cosmology_closure_bridge : NodeMeta :=
  { decl := ``clr_coherence_neutrino_leptogenesis_cosmology_closure_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.{capital, Spine.clr}, Foundation.Bessel.R0, Mod43.{bl_linear_15, bl_cubic_15, bl_linear_16, bl_cubic_16, bl_anomaly_15_nonzero_and_nuR_uniqueness}, Mod47.{F_Bessel}, Mod53.{V_GW_lead, u_GW, kL_GW, ε_half}, Mod54.{fIRSq, fIRSq_pos, fIRSq_uv_eq, fIRSq_O1_six_decade_witness}, Mod56.{vacDepth, critTemp, reheatTemp, clr_coherence_ascent_crystallization_and_cnr_window}, Mod58.{singletAnnih, singletSigmaSI, relicDensity, clr_coherence_dark_matter_survival_and_dilution_bridge}, and Parts 1–3",
      "MODEL: Rung-0 Spine.clr subcritical/supercritical boundary couplings (K_UV, K_IR) with Coherence Capital capital (R0 K) K = F_Bessel K chained through Mod 53's Goldberger–Wise throat (u_GW, kL_GW), Mod 54's warped bulk localization fIRSq, Mod 56's crystallization/reheating transition reheatTemp, Mod 43's gauged U(1)_{B-L} anomaly cancellation, Mod 58's Str[1] = 0 singlet DM plateau, and Parts 1–3's neutrino seesaw, 0νββ, Harvey–Turner sphaleron, and TeV resonant leptogenesis",
      "SCOPE: proves melted early-universe phase (0 < r ≤ 4 ⇒ clr < 0 on K > 0, unique K = 0, capital = 0, V_GW_lead = 0, vacDepth = 0, critTemp = 0); proves supercritical coherence-ascent bridge for 4 < r_IR < r_UV₁ < r_UV₂ (unique ordered equilibria 0 < K_IR < K_UV₁ < K_UV₂ with F_Bessel = capital > 0, positive χ_star, vacDepth, critTemp, strict UV-ascent throat growth kL_GW(K_UV₁) < kL_GW(K_UV₂) and 4 kL_GW(K_UV₁) < 4 kL_GW(K_UV₂), and strict UV-ascent suppression of both warpedDiracNeutrinoMass and warpedMajoranaSeesawMass for c_L, c_R > 1/2); and proves locked K_UV = 10 K_IR, ε = ε_half 8-sector cosmology-closure witness simultaneously locking (1) Spine.clr = 0 & capital = F_Bessel > 0, (2) 35 < kL_GW < 38, 140 < 4 kL_GW < 152 & positive throat reheating (E_vac / cSM)^(1/4) < reheatTemp, (3) Mod 43 gauged U(1)_{B-L} ν_R necessity (q_ν = 1), (4) sub-eV warped Dirac (< 10⁻¹⁰ GeV) and TeV Majorana seesaw (< 10⁻¹¹ GeV) neutrino masses evaluated directly on kL_GW, (5) NuFIT 6.0 NO < 0.072 eV < IO (gap > 39 meV, with 0.072 eV DESI DR1 + Planck 95% CL assuming flat-ΛCDM with physical prior ∑ m_ν > 0, relaxing to ~0.11–0.19 eV under w₀ w_a CDM or alternative priors/τ) & universal ALL-m_3 ≥ 0 IO 0νββ floor |m_{ββ}| > 14 meV, (6) active sphalerons chained directly to Sector 2's throat reheatTemp (4850 ≤ (E_vac / cSM)^(1/4) ⇒ 159 < reheatTemp cSM cBB E_vac T_n) with non-vacuous SM Harvey–Turner c_sph = 28/79 (B = 12, B - L = 237/7), (7) TeV resonant leptogenesis bypassing Davidson–Ibarra (< 5×10⁻¹³) at M_1 = 5 TeV to hit Planck η_B ∈ (60/10¹¹, 63/10¹¹) (z_rh = M₁ / T_rh ≈ 1.031 giving ~17% finite-mass threshold suppression folded into κ), and (8) Mod 58 Str[1] = 0 singlet DM σ_SI invariant + LZ-2024 reopening (m_S ≥ 3.5 TeV) freezing out below the exact same Sector 2 throat reheatTemp (4850 ≤ (E_vac / cSM)^(1/4) ⇒ m_S * 1000 / 25 < reheatTemp cSM cBB E_vac T_n for 3.5 ≤ m_S ≤ 22.27 TeV). HARD BOUNDARY: directly chains supercritical Spine.clr equilibria through Mod 53's kL_GW into Mod 54's fIRSq and Mod 56's throat reheatTemp (driving both Sector 6's T_EW < reheatTemp active-sphaleron inequality and Sector 8's T_f < reheatTemp singlet-DM freeze-out inequality under (E_vac / cSM)^(1/4) ≥ 4850 GeV) while bundling Mod 43's B-L anomaly necessity, Part 1D/2's NuFIT-6.0 mass-sum (flat-ΛCDM ∑ m_ν > 0 prior) & 0νββ bounds, Part 3's Harvey–Turner c_sph = 28/79 & TeV resonant leptogenesis witness (with ~17% z_rh threshold factor in κ), and Mod 58's singlet DM plateau as co-consistent sector certificates; does NOT dynamically derive bulk mass parameters c_i, Majorana splitting Δ/Γ, washout κ, or UV/IR coherence resources (r_UV, r_IR) from Rung-0 microscopic oscillator dynamics"
    ],
    title := "PART 4 (MOD 59) — ROOTED 8-SECTOR COSMOLOGY-CLOSURE SPINE.CLR UNIFICATION BRIDGE (ROOTED): proves melted collapse, supercritical coherence-ascent warped-neutrino suppression, and locked K_UV = 10 K_IR 8-sector closure uniting Spine.clr, GW throat reheatTemp, U(1)_{B-L} ν_R, sub-eV seesaw, NO/IO & 0νββ floor, non-vacuous c_sph = 28/79, Planck resonant leptogenesis & singlet DM",
    paper := "Foundation/Rung2_Matter_3D/NeutrinoSeesawPmnsAndResonantLeptogenesis.lean (Module 59, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.NeutrinoSeesawPmnsAndResonantLeptogenesis
