/-
Rung 2 (matter / 3D) — 5D WARPED AdS₅ BULK GAUGE STURM–LIOUVILLE GREEN'S FUNCTIONS & EXACT
UNIVERSAL BPRS NON-CUSTODIAL PESKIN–TAKEUCHI (S, T) OBLIQUE BOUNDS, WARPED PNGB HIGGS POTENTIAL,
EWSB & COUPLING SHIFTS, BARBIERI–GIUDICE TUNING & UNIVERSAL OBLIQUE–LITTLE-HIERARCHY INVARIANT,
AND ROOTED `Spine.clr` / `COHERENCE CAPITAL` ELECTROWEAK–OBLIQUE BRIDGE (Module 55).

Formalizes four substantive, non-tautological pillars of warped 5D electroweak precision tests,
pseudo-Nambu–Goldstone boson (PNGB) Higgs physics, the little hierarchy problem, and the Rung-0
`Spine.clr` / `Coherence Capital` bridge extending Module 53's Goldberger–Wise throat:

1. **Part 1 — First-Principles 5D Warped `AdS₅` Bulk Gauge Sturm–Liouville Green's Functions &
   Exact Universal BPRS Non-Custodial Peskin–Takeuchi `(S, T)` Oblique Bounds (`root := .mathematics`):**
   - Exact closed-form 5D Neumann bulk-gauge Sturm–Liouville Green's functions under the
     dimensionless KK mode normalization `(1 / L) ∫₀ᴸ f_n(y) f_m(y) dy = δ_{nm}` (so the flat
     zero mode satisfies `f_0(y) = 1`, with dimensionless KK masses `x_n = m_n / Λ_IR`),
     normalized by `T e^{-2 T}` so they equal the exact infinite Kaluza–Klein sums
     `∑_{n ≥ 1} f_n(y) f_n(y') / x_n²` evaluated at `y, y' ∈ {0, L}` for dimensionless warped
     throat thickness `T = k L > 0`:
     - `greenIR T := T / 2 - 1 / 2 + (1 - Real.exp (-(2 * T))) / (4 * T)`,
     - `greenUVIR T := -(1 / 4) + (1 - Real.exp (-(2 * T))) / (4 * T) - (1 / 4) * Real.exp (-(2 * T))`,
     - `greenUVUV T := (1 - Real.exp (-(2 * T))) / (4 * T) - ((T + 1) / 2) * Real.exp (-(2 * T))`;
   - Exact non-custodial RS1 tree-level universal Barbieri–Pomarol–Rattazzi–Strumia (BPRS 2004)
     Peskin–Takeuchi oblique parameters for UV-localized light fermions (`y = 0`) and an
     IR-brane-localized Higgs (`y = L`), where integrating out the bulk `(0, L]` yields
     `W = Y = (m_W² / Λ_IR²) * greenUVUV T` alongside:
     - `obliqueS_RS T v_EW Λ_IR := (8 * Real.pi * v_EW ^ 2 / Λ_IR ^ 2) * (greenUVUV T - greenUVIR T)`
       (exact closed form `(2 * Real.pi * v_EW ^ 2 / Λ_IR ^ 2) * (1 - (2 * T + 1) * Real.exp (-(2 * T)))`),
     - `obliqueT_RS T cWsq v_EW Λ_IR := (Real.pi * v_EW ^ 2 / (cWsq * Λ_IR ^ 2)) * (greenIR T - 2 * greenUVIR T + greenUVUV T)`
       (exact closed form `(Real.pi * v_EW ^ 2 / (2 * cWsq * Λ_IR ^ 2)) * T * (1 - Real.exp (-(2 * T)))`),
     together with the explicit comparison definitions `obliqueS_LEP1 T v_EW Λ_IR := (8 * Real.pi * v_EW ^ 2 / Λ_IR ^ 2) * (-greenUVIR T)`
     (the LEP1 `ϵ_3`-shifted combination `Ŝ - W - Y`, with `S_RS - S_LEP1 = (8 π v_EW² / Λ_IR²) greenUVUV T`)
     and `obliqueT_flat T cWsq v_EW Λ_IR := (Real.pi * v_EW ^ 2 / (cWsq * Λ_IR ^ 2)) * greenIR T`
     (the flat-fermion `c = 1/2` bare IR pole shift);
   - `warped_ads5_gauge_greens_functions_and_oblique_bounds` proves from first principles:
     1. Exact FTC interval integrals via `HasDerivAt` for ALL `T > 0`:
        - `∫ y in (0 : ℝ)..T, T * Real.exp (2 * (y - T)) * (y / T) ^ 2 = greenIR T`,
        - `∫ y in (0 : ℝ)..T, T * Real.exp (2 * (y - T)) * (y / T) * (y / T - 1) = greenUVIR T`,
        - `∫ y in (0 : ℝ)..T, T * Real.exp (2 * (y - T)) * (y / T - 1) ^ 2 = greenUVUV T`;
     2. Exact Green's-function identities for ALL `T : ℝ`:
        - `greenIR T - 2 * greenUVIR T + greenUVUV T = (T / 2) * (1 - Real.exp (-(2 * T)))`,
        - `greenUVUV T - greenUVIR T = (1 / 4) * (1 - (2 * T + 1) * Real.exp (-(2 * T)))`;
     3. Strict sign & sharp bounds for ALL `T > 0`:
        - `0 < greenIR T`, `(T - 1) / 2 < greenIR T`, and `1 ≤ T → greenIR T < T / 2`,
        - `-(1 / 4) < greenUVIR T` and `greenUVIR T < 0`,
        - `0 < greenUVUV T`;
     4. Exact closed forms, strict positivity, sharp upper bounds for ALL `T > 0`, strict
        BPRS-vs-LEP1/flat comparison inequalities (`obliqueS_LEP1 < obliqueS_RS` and
        `obliqueT_flat < obliqueT_RS`), and exact `(Λ₂ / Λ₁)²` scaling:
        - `obliqueS_RS T v_EW Λ_IR = (2 * Real.pi * v_EW ^ 2 / Λ_IR ^ 2) * (1 - (2 * T + 1) * Real.exp (-(2 * T)))`,
        - `obliqueT_RS T cWsq v_EW Λ_IR = (Real.pi * v_EW ^ 2 / (2 * cWsq * Λ_IR ^ 2)) * T * (1 - Real.exp (-(2 * T)))`,
        - `0 < obliqueS_RS T v_EW Λ_IR ∧ obliqueS_RS T v_EW Λ_IR < 2 * Real.pi * v_EW ^ 2 / Λ_IR ^ 2`,
        - `0 < obliqueT_RS T cWsq v_EW Λ_IR ∧ obliqueT_RS T cWsq v_EW Λ_IR < Real.pi * T * v_EW ^ 2 / (2 * cWsq * Λ_IR ^ 2)`,
        - `obliqueS_LEP1 T v_EW Λ_IR < obliqueS_RS T v_EW Λ_IR` and
          `obliqueT_flat T cWsq v_EW Λ_IR < obliqueT_RS T cWsq v_EW Λ_IR`,
        - `obliqueS_RS T v_EW Λ₁ / obliqueS_RS T v_EW Λ₂ = (Λ₂ / Λ₁) ^ 2` and
          `obliqueT_RS T cWsq v_EW Λ₁ / obliqueT_RS T cWsq v_EW Λ₂ = (Λ₂ / Λ₁) ^ 2`;
     5. Concrete Witness-B vs. Naive-RS oblique survival certificate at `cWsq = 77 / 100`,
        `v_EW = 24622 / 100000` (TeV), for ALL `T ∈ [34, 38]`:
        - Naive `3 TeV` KK gluon (`Λ_IR = 122 / 100` TeV):
          `2 < obliqueT_RS T (77 / 100) (24622 / 100000) (122 / 100)` (massively excluded),
        - Witness B (`Λ_IR = 2227 / 100` TeV, `m_{g^(1)} ≈ 54.6 TeV`):
          `obliqueS_RS T (24622 / 100000) (2227 / 100) < 1 / 1000` AND
          `obliqueT_RS T (77 / 100) (24622 / 100000) (2227 / 100) < 1 / 100` (clearing PDG oblique
          bounds even without custodial `SU(2)_R` symmetry),
        - Exact suppression ratio:
          `obliqueT_RS T (77 / 100) (24622 / 100000) (122 / 100) / obliqueT_RS T (77 / 100) (24622 / 100000) (2227 / 100) = (2227 / 122) ^ 2`
          and `333 < (2227 / 122) ^ 2`.
   - **HARD BOUNDARY:** Analyzes the classical tree-level 5D warped `AdS₅` Neumann bulk-gauge
     Sturm–Liouville Green's functions on `[0, L]` (under dimensionless KK mode normalization
     `(1 / L) ∫₀ᴸ f_n f_m dy = δ_{nm}`, `f_0 = 1`, `x_n = m_n / Λ_IR`) with an IR-brane-localized
     Higgs (`y = L`) and UV-localized light fermions (`y = 0`) in the non-custodial
     `SU(2)_L × U(1)_Y` bulk gauge setup (universal BPRS `(Ŝ, T̂, W, Y)` pairing, with
     `W = Y = (m_W² / Λ_IR²) greenUVUV T` and explicit comparison against LEP1 `obliqueS_LEP1` and
     flat-fermion `obliqueT_flat`); does NOT include custodial `SU(2)_L × SU(2)_R × P_LR`
     protection, brane-localized kinetic terms, bulk Higgs delocalization, or 1-loop fermionic/KK
     oblique corrections (`ΔT_loop`, `δg_{b_L}`).

2. **Part 2 — Exact Warped Gauge–Higgs / Composite-Higgs PNGB Potential, Spontaneous EWSB
   Misalignment, Physical Higgs Mass `m_h` & Coupling Shifts `κ_V = √(1 - ξ)` (`root := .mathematics`):**
   - Defines:
     - `pngbPotential αH βH θ := -(αH * (Real.sin θ) ^ 2) + βH * (Real.sin θ) ^ 4`,
     - `misalignmentXi αH βH := αH / (2 * βH)`,
     - `kappaV ξ := Real.sqrt (1 - ξ)`;
   - Physical identification: in canonical PNGB normalization `h = f_H θ` with electroweak VEV
     `v_EW = f_H sin θ₀ = f_H √ξ` (so `f_H² ξ = v_EW²`), the physical Higgs mass-squared is
     `m_h² = (1 / f_H²) V''(θ₀) = (1 / f_H²)(8 β_H ξ (1 - ξ)) = 8 (β_H / f_H⁴)(f_H² ξ)(1 - ξ)`;
   - `pngb_higgs_potential_ewsb_mass_and_coupling_shifts` proves from first principles:
     1. Exact 1st derivative via `HasDerivAt` for ALL `αH βH θ : ℝ`:
        `HasDerivAt (pngbPotential αH βH) (2 * Real.sin θ * Real.cos θ * (2 * βH * (Real.sin θ) ^ 2 - αH)) θ`,
        and exact 2nd derivative at any `θ₀` with `(Real.sin θ₀) ^ 2 = misalignmentXi αH βH` (`βH ≠ 0`):
        `HasDerivAt (fun t => 2 * Real.sin t * Real.cos t * (2 * βH * (Real.sin t) ^ 2 - αH)) (8 * βH * misalignmentXi αH βH * (1 - misalignmentXi αH βH)) θ₀`;
     2. Exact EWSB phase-transition dichotomy (`βH > 0`):
        - Unbroken phase (`αH ≤ 0`): `∀ θ, 0 ≤ pngbPotential αH βH θ` and `pngbPotential αH βH 0 = 0`;
        - Broken EWSB phase (`0 < αH < 2 * βH`, `fH > 0`): with `ξ := misalignmentXi αH βH`,
          proves `ξ ∈ Set.Ioo 0 1`, existence of `θ₀ ∈ Set.Ioo 0 (Real.pi / 2)` with
          `(Real.sin θ₀) ^ 2 = ξ`, exact completing-the-square global minimum
          `pngbPotential αH βH θ - (-(αH ^ 2 / (4 * βH))) = βH * ((Real.sin θ) ^ 2 - ξ) ^ 2`
          and `-(αH ^ 2 / (4 * βH)) ≤ pngbPotential αH βH θ` for all `θ`,
          strict negativity `pngbPotential αH βH θ₀ = -(αH ^ 2 / (4 * βH)) < 0`,
          exact stationarity `deriv (pngbPotential αH βH) θ₀ = 0`, and exact physical Higgs
          mass-squared (under `v_EW = f_H sin θ₀ = f_H √ξ`, `f_H² ξ = v_EW²`)
          `(1 / fH ^ 2) * (8 * βH * ξ * (1 - ξ)) = 8 * (βH / fH ^ 4) * (fH ^ 2 * ξ) * (1 - ξ) > 0`;
     3. Exact universal coupling deviation `κ_V(ξ) = √(1 - ξ)` for ALL `ξ ∈ Set.Ioo 0 1`:
        - `0 < kappaV ξ` and `kappaV ξ < 1`,
        - exact rationalization `1 - kappaV ξ = ξ / (1 + kappaV ξ)`,
        - sharp two-sided envelope `ξ / 2 < 1 - kappaV ξ ∧ 1 - kappaV ξ < ξ`,
        - conservative coupling benchmark bound: `0 < ξ → ξ ≤ 1 / 400 → 1 - kappaV ξ < 1 / 400`
          (`f_H ≥ 20 v_EW ≈ 4.92 TeV`, amply satisfied by Witness B, which at Part 3's
          `f_H = Λ_IR / 2 ≈ 11.1 TeV` has `f_H ≈ 45 v_EW`, `ξ ≈ 1 / 2045 ≪ 1 / 400`).
   - **HARD BOUNDARY:** Analyzes the minimal two-harmonic `SO(5)/SO(4)` / Gauge–Higgs PNGB
     potential `V(θ) = -α_H sin² θ + β_H sin⁴ θ` (with `v_EW = f_H sin θ₀ = f_H √ξ`,
     `f_H² ξ = v_EW²`) and tree-level universal gauge-boson coupling shift `κ_V = √(1 - ξ)` for
     fixed real parameters `(α_H, β_H, f_H)` only; does NOT compute the 1-loop Coleman–Weinberg
     integrals that determine `(α_H, β_H)` from top-partner and gauge KK spectra or model
     fermion-sector Yukawa coupling modifications `κ_f`.

3. **Part 3 — Exact Barbieri–Giudice Fine-Tuning & The Universal Non-Custodial `T · Δ_IR`
   Oblique–Little-Hierarchy Invariant Theorem (`root := .mathematics`):**
   - Defines:
     - `deltaIR Λ_IR v_EW := Λ_IR ^ 2 / v_EW ^ 2`,
     - `deltaElem Λ_IR m_h := Λ_IR ^ 2 / m_h ^ 2`,
     - `deltaPNGB f_H v_EW := f_H ^ 2 / v_EW ^ 2`,
     - `bgSensitivityTop α_top α_gauge := α_top / (α_top - α_gauge)`
       (adopting the original Barbieri–Giudice (1988) quadratic-scale convention
       `∂ ln M_Z² / ∂ ln α_top = ∂ ln v_EW² / ∂ ln α_top = ∂ ln ξ / ∂ ln α_top` at fixed
       `(f_H, g, g')`, differing by a factor of `2` from linear-scale `∂ ln M_Z / ∂ ln p`);
   - `barbieri_giudice_tuning_and_oblique_little_hierarchy_invariant` proves:
     1. Exact Barbieri–Giudice logarithmic derivative via `HasDerivAt`: for
        `xiOfTop α_top := (α_top - α_gauge) / (2 * βH)` (`βH > 0, α_gauge < α_top`),
        `HasDerivAt xiOfTop (1 / (2 * βH)) α_top`,
        `(α_top / xiOfTop α_top) * deriv xiOfTop α_top = bgSensitivityTop α_top α_gauge`,
        and when `α_top = 2 * βH`, `bgSensitivityTop (2 * βH) α_gauge = 1 / xiOfTop (2 * βH)`;
     2. Exact elementary-vs-PNGB little-hierarchy improvement identity for `Λ_IR, m_h, f_H, v_EW > 0`:
        `deltaElem Λ_IR m_h / deltaPNGB f_H v_EW = (Λ_IR / f_H) ^ 2 * (v_EW / m_h) ^ 2`,
        and at the standard RS1 Gauge–Higgs decay constant `f_H = Λ_IR / 2` (`v_EW = 246`,
        `m_h = 125`), `15 < deltaElem Λ_IR 125 / deltaPNGB (Λ_IR / 2) 246`;
     3. **Universal Non-Custodial BPRS Oblique–Little-Hierarchy Invariants** for ALL
        `T > 0, cWsq > 0, v_EW > 0, Λ_IR > 0`:
        - `obliqueT_RS T cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW = (Real.pi / (2 * cWsq)) * T * (1 - Real.exp (-(2 * T)))`
          (`= (Real.pi / cWsq) * (greenIR T - 2 * greenUVIR T + greenUVUV T)`, strictly independent
          of both `Λ_IR` and `v_EW`),
        - `obliqueS_RS T v_EW Λ_IR * deltaIR Λ_IR v_EW = 2 * Real.pi * (1 - (2 * T + 1) * Real.exp (-(2 * T)))`
          (`= 8 * Real.pi * (greenUVUV T - greenUVIR T)`, strictly independent of both `Λ_IR` and `v_EW`),
        - Exact non-custodial lower bound on little-hierarchy tuning for any `T_max > 0`:
          `obliqueT_RS T cWsq v_EW Λ_IR ≤ T_max ↔ (Real.pi / (2 * cWsq)) * T * (1 - Real.exp (-(2 * T))) / T_max ≤ deltaIR Λ_IR v_EW`,
        - Concrete sharp certificate: for `34 ≤ T`, `cWsq = 77 / 100`, `v_EW > 0`, `Λ_IR > 0`,
          `obliqueT_RS T (77 / 100) v_EW Λ_IR ≤ 6 / 100 → (1100 : ℝ) < deltaIR Λ_IR v_EW`.
   - **HARD BOUNDARY:** Analyzes the algebraic Barbieri–Giudice sensitivity (quadratic-scale
     `∂ ln M_Z² / ∂ ln α_top = ∂ ln v_EW² / ∂ ln α_top = ∂ ln ξ / ∂ ln α_top` convention at fixed
     `(f_H, g, g')`, differing by a factor of `2` from linear-scale `∂ ln M_Z / ∂ ln p`) of the
     minimal two-parameter misalignment `ξ = (α_top - α_gauge) / (2 β_H)`, the tree-level quadratic
     tuning proxies `Δ_IR`, `Δ_elem`, `Δ_PNGB`, and the non-custodial tree-level BPRS
     `T · Δ_IR` / `S · Δ_IR` invariants only; does NOT include double-tuning from `β_H`
     cancellation, custodial `SU(2)_R` relaxation of `T`, or radiative RG sensitivity measures.

4. **Part 4 — Rooted `Spine.clr` & `Coherence Capital` Electroweak–Oblique Bridge
   (`root := .rooted` via `Foundation.Rung0.{capital, gS1_strictAnti, Spine.clr}`,
   `Foundation.Bessel.R0`, Mod 47, Mod 48 & Mod 53):**
   - `clr_coherence_electroweak_oblique_bridge` proves:
     1. **Subcritical Melt Collapse (`0 < r ≤ 4`):** `clr η (1 / r) 0 K < 0` for all `K > 0`,
        unique non-negative equilibrium `K = 0` with `capital (R0 0) 0 = 0`, and
        `V_GW_lead c ε 0 0 u = 0` identically (no warped throat, no IR brane, no electroweak sector);
     2. **Strict Monotonicity of the Universal BPRS Oblique Profile:**
        `StrictMonoOn (fun T : ℝ => (T / 2) * (1 - Real.exp (-(2 * T)))) (Set.Ioi 0)`;
     3. **Exact `Spine.clr` Universal BPRS `T · Δ_IR` Law:** for any `ε > 0`, `0 < K_IR < K_UV`,
        `cWsq > 0`, `v_EW > 0`, `Λ_IR > 0`,
        `obliqueT_RS (kL_GW ε K_UV K_IR) cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW = (Real.pi / (2 * cWsq)) * kL_GW ε K_UV K_IR * (1 - Real.exp (-(2 * kL_GW ε K_UV K_IR)))`;
     4. **UV Coherence Ascent (`4 < r_IR < r_UV₁ < r_UV₂`):** for ANY `η > 0`,
        `4 < r_IR < r_UV₁ < r_UV₂`, `ε > 0`, `cWsq > 0`, `v_EW > 0`, `Λ_IR > 0`, there exist unique
        strictly ordered positive supercritical `Spine.clr` equilibria `0 < K_IR < K_UV₁ < K_UV₂`
        (with explicit uniqueness clauses, `F_Bessel = capital`, and positive `Coherence Capital`)
        such that `kL_GW ε K_UV₁ K_IR < kL_GW ε K_UV₂ K_IR` and
        `obliqueT_RS (kL_GW ε K_UV₁ K_IR) cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW < obliqueT_RS (kL_GW ε K_UV₂ K_IR) cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW`;
     5. **Explicit Joint `O(1)` `Spine.clr` Witness (`K_UV = 10 * K_IR`, `ε = ε_half`):**
        for ANY `K_IR > 0, η > 0`, ONE single `O(1)` supercritical `Spine.clr` pair
        (`4 < r_IR < r_UV`, `K_UV = 10 * K_IR`, `m / k = 1 / 2`) simultaneously certifies:
        - `35 < kL_GW ε_half K_UV K_IR < 38` and `exp(-38) < u_GW ε_half K_UV K_IR < exp(-35)`
          (Module 53's `10⁻¹⁶` electroweak hierarchy),
        - universal non-custodial BPRS oblique–tuning invariant strictly inside `(70, 78)`:
          `∀ v Λ : ℝ, 0 < v → 0 < Λ → 70 < obliqueT_RS (kL_GW ε_half K_UV K_IR) (77 / 100) v Λ * deltaIR Λ v ∧ obliqueT_RS (kL_GW ε_half K_UV K_IR) (77 / 100) v Λ * deltaIR Λ v < 78`,
        - AND at Witness B (`Λ_IR = 2227 / 100`, `v_EW = 24622 / 100000`):
          `obliqueS_RS (kL_GW ε_half K_UV K_IR) (24622 / 100000) (2227 / 100) < 1 / 1000` AND
          `obliqueT_RS (kL_GW ε_half K_UV K_IR) (77 / 100) (24622 / 100000) (2227 / 100) < 1 / 100`.
   - **HARD BOUNDARY:** Chains supercritical `Spine.clr` boundary couplings `(K_UV, K_IR)` through
     Module 53's classical Goldberger–Wise throat thickness `kL_GW ε K_UV K_IR` into Part 1's
     non-custodial BPRS oblique functions `obliqueS_RS`, `obliqueT_RS` and Part 3's universal
     `T · Δ_IR` invariant only; does NOT dynamically derive the bulk-mass exponent `ε`, the `AdS₅`
     curvature scale `k`, the IR scale `Λ_IR`, the Weinberg angle `cWsq`, or the UV/IR coherence
     resources `(r_UV, r_IR)` from Rung-0 microscopic dynamics.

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
import Foundation.Rung0_Substrate.WeylDenominator
import Foundation.Rung2_Matter_3D.SimplexProjectorAndLiquidCrystalGravity
import Foundation.Rung2_Matter_3D.FourDimPachnerInvariantsAndCapitalAntiCollapse
import Foundation.Rung2_Matter_3D.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy

namespace Foundation.Rung2.ElectroweakPrecisionHiggsPngbAndLittleHierarchy

open Foundation.Meta
open Foundation.Rung0 (capital gS1_strictAnti)
open Foundation.Rung0.Spine (clr)
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
  (F_Bessel)
open Foundation.Rung2.FourDimPachnerInvariantsAndCapitalAntiCollapse
  (clr_supercritical_positive_capital)
open Foundation.Rung2.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy
  (V_GW_lead u_GW kL_GW ε_half exp_neg_kL_GW
   clr_eq_zero_iff_R0_div clr_supercritical_ordered_pair_exists
   clr_coherence_boundary_goldberger_wise_hierarchy)

noncomputable section

/-! ## Part 1 — First-Principles 5D Warped `AdS₅` Bulk Gauge Sturm–Liouville Green's Functions & Exact Universal BPRS Non-Custodial Peskin–Takeuchi `(S, T)` Oblique Bounds -/

section WarpedGaugeGreensAndOblique

/-- Exact 5D Neumann bulk-gauge Sturm–Liouville IR–IR Green's function (under dimensionless KK mode
normalization `(1 / L) ∫₀ᴸ f_n(y) f_m(y) dy = δ_{nm}`, `f_0 = 1`, `x_n = m_n / Λ_IR`, normalized by
`T e^{-2 T}` so it equals the exact infinite Kaluza–Klein sum `∑_{n ≥ 1} f_n(L)² / x_n²`) as a
function of dimensionless warped throat thickness `T = k L`. -/
def greenIR (T : ℝ) : ℝ :=
  T / 2 - 1 / 2 + (1 - Real.exp (-(2 * T))) / (4 * T)

/-- Exact 5D Neumann bulk-gauge Sturm–Liouville UV–IR Green's function (normalized by `T e^{-2 T}`
so it equals `∑_{n ≥ 1} f_n(0) f_n(L) / x_n²`). -/
def greenUVIR (T : ℝ) : ℝ :=
  -(1 / 4) + (1 - Real.exp (-(2 * T))) / (4 * T) - (1 / 4) * Real.exp (-(2 * T))

/-- Exact 5D Neumann bulk-gauge Sturm–Liouville UV–UV Green's function (normalized by `T e^{-2 T}`
so it equals `∑_{n ≥ 1} f_n(0)² / x_n²`; determines BPRS `W = Y = (m_W² / Λ_IR²) * greenUVUV T`). -/
def greenUVUV (T : ℝ) : ℝ :=
  (1 - Real.exp (-(2 * T))) / (4 * T) - ((T + 1) / 2) * Real.exp (-(2 * T))

/-- Exact non-custodial RS1 tree-level universal BPRS Peskin–Takeuchi oblique `S` parameter for
UV-localized light fermions (`y = 0`) and an IR-brane-localized Higgs (`y = L`):
`S = (8 π v_EW² / Λ_IR²) (greenUVUV T - greenUVIR T)`. -/
def obliqueS_RS (T v_EW Λ_IR : ℝ) : ℝ :=
  (8 * Real.pi * v_EW ^ 2 / Λ_IR ^ 2) * (greenUVUV T - greenUVIR T)

/-- Exact non-custodial RS1 tree-level universal BPRS Peskin–Takeuchi oblique `T` parameter for
UV-localized light fermions (`y = 0`) and an IR-brane-localized Higgs (`y = L`), Weinberg angle
`cWsq = cos² θ_W`, electroweak VEV `v_EW`, and IR brane scale `Λ_IR`:
`T = (π v_EW² / (cWsq Λ_IR²)) (greenIR T - 2 greenUVIR T + greenUVUV T)`. -/
def obliqueT_RS (T cWsq v_EW Λ_IR : ℝ) : ℝ :=
  (Real.pi * v_EW ^ 2 / (cWsq * Λ_IR ^ 2)) * (greenIR T - 2 * greenUVIR T + greenUVUV T)

/-- LEP1 `ϵ_3`-shifted oblique `S` combination (`Ŝ - W - Y`), omitting the UV–UV contact shift
`greenUVUV T` relative to the universal BPRS `obliqueS_RS`. -/
def obliqueS_LEP1 (T v_EW Λ_IR : ℝ) : ℝ :=
  (8 * Real.pi * v_EW ^ 2 / Λ_IR ^ 2) * (-greenUVIR T)

/-- Flat-fermion (`c = 1 / 2`) bare IR pole-shift oblique `T` parameter, omitting the UV-brane
Fermi-constant renormalization `greenUVUV T - 2 greenUVIR T` relative to universal BPRS
`obliqueT_RS`. -/
def obliqueT_flat (T cWsq v_EW Λ_IR : ℝ) : ℝ :=
  (Real.pi * v_EW ^ 2 / (cWsq * Λ_IR ^ 2)) * greenIR T

/-- Exact FTC integral representation of `greenIR T` for all `T > 0`. -/
theorem greenIR_integral_eq {T : ℝ} (hT : 0 < T) :
    ∫ y in (0 : ℝ)..T, T * Real.exp (2 * (y - T)) * (y / T) ^ 2 = greenIR T := by
  let F : ℝ → ℝ := fun y => Real.exp (2 * (y - T)) * (y ^ 2 / 2 - y / 2 + 1 / 4) / T
  have hderiv : ∀ y ∈ Set.uIcc (0 : ℝ) T,
      HasDerivAt F (T * Real.exp (2 * (y - T)) * (y / T) ^ 2) y := by
    intro y _
    have hexp : HasDerivAt (fun t : ℝ => Real.exp (2 * (t - T)))
        (Real.exp (2 * (y - T)) * 2) y := by
      have hlin : HasDerivAt (fun t : ℝ => 2 * (t - T)) 2 y := by
        simpa using ((hasDerivAt_id y).sub_const T).const_mul 2
      exact hlin.exp
    have hpoly : HasDerivAt (fun t : ℝ => t ^ 2 / 2 - t / 2 + 1 / 4) (y - 1 / 2) y := by
      have h1 : HasDerivAt (fun t : ℝ => t ^ 2 / 2) y y := by
        convert ((hasDerivAt_pow 2 y).div_const 2) using 1
        ring
      have h2 : HasDerivAt (fun t : ℝ => t / 2) (1 / 2) y := by
        simpa using (hasDerivAt_id y).div_const 2
      simpa using (h1.sub h2).add_const (1 / 4)
    have hF := (hexp.mul hpoly).div_const T
    convert hF using 1
    field_simp [hT.ne']
    ring
  have hcont : Continuous (fun y : ℝ => T * Real.exp (2 * (y - T)) * (y / T) ^ 2) := by
    continuity
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv (hcont.intervalIntegrable 0 T)]
  dsimp only [F, greenIR]
  have hsub0 : (2 : ℝ) * (T - T) = 0 := by ring
  have hneg : (2 : ℝ) * (0 - T) = -(2 * T) := by ring
  rw [hsub0, Real.exp_zero, hneg]
  field_simp [hT.ne']
  ring

/-- Exact FTC integral representation of `greenUVIR T` for all `T > 0`. -/
theorem greenUVIR_integral_eq {T : ℝ} (hT : 0 < T) :
    ∫ y in (0 : ℝ)..T, T * Real.exp (2 * (y - T)) * (y / T) * (y / T - 1) = greenUVIR T := by
  let F : ℝ → ℝ := fun y =>
    Real.exp (2 * (y - T)) * (y ^ 2 / (2 * T) - y / (2 * T) + 1 / (4 * T) - y / 2 + 1 / 4)
  have hderiv : ∀ y ∈ Set.uIcc (0 : ℝ) T,
      HasDerivAt F (T * Real.exp (2 * (y - T)) * (y / T) * (y / T - 1)) y := by
    intro y _
    have hexp : HasDerivAt (fun t : ℝ => Real.exp (2 * (t - T)))
        (Real.exp (2 * (y - T)) * 2) y := by
      have hlin : HasDerivAt (fun t : ℝ => 2 * (t - T)) 2 y := by
        simpa using ((hasDerivAt_id y).sub_const T).const_mul 2
      exact hlin.exp
    have hpoly : HasDerivAt
        (fun t : ℝ => t ^ 2 / (2 * T) - t / (2 * T) + 1 / (4 * T) - t / 2 + 1 / 4)
        (y / T - 1 / (2 * T) - 1 / 2) y := by
      have h1 : HasDerivAt (fun t : ℝ => t ^ 2 / (2 * T)) (y / T) y := by
        convert ((hasDerivAt_pow 2 y).div_const (2 * T)) using 1
        field_simp [hT.ne']
        ring
      have h2 : HasDerivAt (fun t : ℝ => t / (2 * T)) (1 / (2 * T)) y := by
        simpa using (hasDerivAt_id y).div_const (2 * T)
      have h3 : HasDerivAt (fun t : ℝ => t / 2) (1 / 2) y := by
        simpa using (hasDerivAt_id y).div_const 2
      simpa using (((h1.sub h2).add_const (1 / (4 * T))).sub h3).add_const (1 / 4)
    have hF := hexp.mul hpoly
    convert hF using 1
    field_simp [hT.ne']
    ring
  have hcont : Continuous (fun y : ℝ => T * Real.exp (2 * (y - T)) * (y / T) * (y / T - 1)) := by
    continuity
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv (hcont.intervalIntegrable 0 T)]
  dsimp only [F, greenUVIR]
  have hsub0 : (2 : ℝ) * (T - T) = 0 := by ring
  have hneg : (2 : ℝ) * (0 - T) = -(2 * T) := by ring
  rw [hsub0, Real.exp_zero, hneg]
  field_simp [hT.ne']
  ring

/-- Exact FTC integral representation of `greenUVUV T` for all `T > 0`. -/
theorem greenUVUV_integral_eq {T : ℝ} (hT : 0 < T) :
    ∫ y in (0 : ℝ)..T, T * Real.exp (2 * (y - T)) * (y / T - 1) ^ 2 = greenUVUV T := by
  let F : ℝ → ℝ := fun y =>
    Real.exp (2 * (y - T)) * (y ^ 2 / (2 * T) - y / (2 * T) + 1 / (4 * T) - y + 1 / 2 + T / 2)
  have hderiv : ∀ y ∈ Set.uIcc (0 : ℝ) T,
      HasDerivAt F (T * Real.exp (2 * (y - T)) * (y / T - 1) ^ 2) y := by
    intro y _
    have hexp : HasDerivAt (fun t : ℝ => Real.exp (2 * (t - T)))
        (Real.exp (2 * (y - T)) * 2) y := by
      have hlin : HasDerivAt (fun t : ℝ => 2 * (t - T)) 2 y := by
        simpa using ((hasDerivAt_id y).sub_const T).const_mul 2
      exact hlin.exp
    have hpoly : HasDerivAt
        (fun t : ℝ => t ^ 2 / (2 * T) - t / (2 * T) + 1 / (4 * T) - t + 1 / 2 + T / 2)
        (y / T - 1 / (2 * T) - 1) y := by
      have h1 : HasDerivAt (fun t : ℝ => t ^ 2 / (2 * T)) (y / T) y := by
        convert ((hasDerivAt_pow 2 y).div_const (2 * T)) using 1
        field_simp [hT.ne']
        ring
      have h2 : HasDerivAt (fun t : ℝ => t / (2 * T)) (1 / (2 * T)) y := by
        simpa using (hasDerivAt_id y).div_const (2 * T)
      simpa using ((((h1.sub h2).add_const (1 / (4 * T))).sub (hasDerivAt_id y)).add_const (1 / 2)).add_const (T / 2)
    have hF := hexp.mul hpoly
    convert hF using 1
    field_simp [hT.ne']
    ring
  have hcont : Continuous (fun y : ℝ => T * Real.exp (2 * (y - T)) * (y / T - 1) ^ 2) := by
    continuity
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv (hcont.intervalIntegrable 0 T)]
  dsimp only [F, greenUVUV]
  have hsub0 : (2 : ℝ) * (T - T) = 0 := by ring
  have hneg : (2 : ℝ) * (0 - T) = -(2 * T) := by ring
  rw [hsub0, Real.exp_zero, hneg]
  field_simp [hT.ne']
  ring

/-- Exact Sturm–Liouville Green's-function sum identity for all `T : ℝ`:
`greenIR T - 2 * greenUVIR T + greenUVUV T = (T / 2) * (1 - exp(-2 T))`. -/
theorem green_sum_identity (T : ℝ) :
    greenIR T - 2 * greenUVIR T + greenUVUV T = (T / 2) * (1 - Real.exp (-(2 * T))) := by
  unfold greenIR greenUVIR greenUVUV
  ring

/-- Exact Sturm–Liouville Green's-function difference identity for all `T : ℝ`:
`greenUVUV T - greenUVIR T = (1 / 4) * (1 - (2 * T + 1) * exp(-2 T))`. -/
theorem green_diff_identity (T : ℝ) :
    greenUVUV T - greenUVIR T = (1 / 4) * (1 - (2 * T + 1) * Real.exp (-(2 * T))) := by
  unfold greenUVUV greenUVIR
  ring

/-- Strict positivity `0 < greenIR T` for all `T > 0`. -/
theorem greenIR_pos {T : ℝ} (hT : 0 < T) : 0 < greenIR T := by
  let N : ℝ → ℝ := fun t => 2 * t ^ 2 - 2 * t + 1 - Real.exp (-(2 * t))
  have hN_deriv : ∀ t : ℝ, HasDerivAt N (4 * t - 2 + 2 * Real.exp (-(2 * t))) t := by
    intro t
    have h1 : HasDerivAt (fun s : ℝ => 2 * s ^ 2 - 2 * s + 1) (4 * t - 2) t := by
      have ha : HasDerivAt (fun s : ℝ => 2 * s ^ 2) (4 * t) t := by
        convert (hasDerivAt_pow 2 t).const_mul 2 using 1
        ring
      have hb : HasDerivAt (fun s : ℝ => 2 * s) 2 t := by
        simpa using (hasDerivAt_id t).const_mul 2
      simpa using (ha.sub hb).add_const 1
    have h2 : HasDerivAt (fun s : ℝ => Real.exp (-(2 * s))) (-2 * Real.exp (-(2 * t))) t := by
      have hlin : HasDerivAt (fun s : ℝ => -(2 * s)) (-2) t := by
        simpa using ((hasDerivAt_id t).const_mul 2).fun_neg
      convert hlin.exp using 1
      ring
    convert h1.sub h2 using 1
    ring
  have hN_mono : StrictMonoOn N (Set.Ici 0) := by
    apply strictMonoOn_of_deriv_pos (convex_Ici (0 : ℝ))
    · intro t _
      exact (hN_deriv t).continuousAt.continuousWithinAt
    · intro t ht
      rw [interior_Ici, Set.mem_Ioi] at ht
      rw [(hN_deriv t).deriv]
      have hne : -(2 * t) ≠ 0 := by linarith
      have hexp := Real.add_one_lt_exp hne
      linarith
  have hN_pos : 0 < N T := by
    have h0 : N 0 = 0 := by simp [N]
    rw [← h0]
    exact hN_mono Set.self_mem_Ici (le_of_lt hT) hT
  have heq : greenIR T = N T / (4 * T) := by
    dsimp only [greenIR, N]
    field_simp [hT.ne']
    ring
  rw [heq]
  exact div_pos hN_pos (by positivity)

/-- Sharp lower bound `(T - 1) / 2 < greenIR T` for all `T > 0`. -/
theorem greenIR_gt_half_sub_one {T : ℝ} (hT : 0 < T) : (T - 1) / 2 < greenIR T := by
  unfold greenIR
  have hexp : Real.exp (-(2 * T)) < 1 := Real.exp_lt_one_iff.mpr (by linarith)
  have hpos : 0 < (1 - Real.exp (-(2 * T))) / (4 * T) :=
    div_pos (by linarith) (by positivity)
  linarith

/-- Sharp upper bound `greenIR T < T / 2` for all `T ≥ 1`. -/
theorem greenIR_lt_half {T : ℝ} (hT : 1 ≤ T) : greenIR T < T / 2 := by
  unfold greenIR
  have hTpos : 0 < T := by linarith
  have hexp : 0 < Real.exp (-(2 * T)) := Real.exp_pos _
  have hquot : (1 - Real.exp (-(2 * T))) / (4 * T) < 1 / 2 := by
    rw [div_lt_div_iff₀ (by positivity) (by norm_num : (0 : ℝ) < 2)]
    linarith
  linarith

/-- Strict negativity `greenUVIR T < 0` for all `T > 0`. -/
theorem greenUVIR_neg {T : ℝ} (hT : 0 < T) : greenUVIR T < 0 := by
  let g : ℝ → ℝ := fun t => Real.exp (2 * t) * (t - 1) + t + 1
  let dg : ℝ → ℝ := fun t => Real.exp (2 * t) * (2 * t - 1) + 1
  have hdg_deriv : ∀ t : ℝ, HasDerivAt dg (4 * t * Real.exp (2 * t)) t := by
    intro t
    have hexp : HasDerivAt (fun s : ℝ => Real.exp (2 * s)) (Real.exp (2 * t) * 2) t := by
      have hlin : HasDerivAt (fun s : ℝ => 2 * s) 2 t := by
        simpa using (hasDerivAt_id t).const_mul 2
      exact hlin.exp
    have hlin : HasDerivAt (fun s : ℝ => 2 * s - 1) 2 t := by
      simpa using ((hasDerivAt_id t).const_mul 2).sub_const 1
    convert (hexp.mul hlin).add_const 1 using 1
    ring
  have hdg_mono : StrictMonoOn dg (Set.Ici 0) := by
    apply strictMonoOn_of_deriv_pos (convex_Ici (0 : ℝ))
    · intro t _
      exact (hdg_deriv t).continuousAt.continuousWithinAt
    · intro t ht
      rw [interior_Ici, Set.mem_Ioi] at ht
      rw [(hdg_deriv t).deriv]
      exact mul_pos (mul_pos (by norm_num) ht) (Real.exp_pos _)
  have hg_deriv : ∀ t : ℝ, HasDerivAt g (dg t) t := by
    intro t
    have hexp : HasDerivAt (fun s : ℝ => Real.exp (2 * s)) (Real.exp (2 * t) * 2) t := by
      have hlin : HasDerivAt (fun s : ℝ => 2 * s) 2 t := by
        simpa using (hasDerivAt_id t).const_mul 2
      exact hlin.exp
    have hlin : HasDerivAt (fun s : ℝ => s - 1) 1 t := by
      simpa using (hasDerivAt_id t).sub_const 1
    convert ((hexp.mul hlin).add (hasDerivAt_id t)).add_const 1 using 1
    dsimp only [dg]
    ring
  have hg_mono : StrictMonoOn g (Set.Ici 0) := by
    apply strictMonoOn_of_deriv_pos (convex_Ici (0 : ℝ))
    · intro t _
      exact (hg_deriv t).continuousAt.continuousWithinAt
    · intro t ht
      rw [interior_Ici, Set.mem_Ioi] at ht
      rw [(hg_deriv t).deriv]
      have h0 : dg 0 = 0 := by simp [dg]
      rw [← h0]
      exact hdg_mono Set.self_mem_Ici (le_of_lt ht) ht
  have hg_pos : 0 < g T := by
    have h0 : g 0 = 0 := by simp [g]
    rw [← h0]
    exact hg_mono Set.self_mem_Ici (le_of_lt hT) hT
  have heq : greenUVIR T = -(Real.exp (-(2 * T)) * g T) / (4 * T) := by
    dsimp only [greenUVIR, g]
    have hmul : Real.exp (-(2 * T)) * Real.exp (2 * T) = 1 := by
      rw [← Real.exp_add]
      simp
    field_simp [hT.ne']
    nlinarith
  rw [heq]
  exact div_neg_of_neg_of_pos (neg_neg_of_pos (mul_pos (Real.exp_pos _) hg_pos)) (by positivity)

/-- Sharp lower bound `-(1 / 4) < greenUVIR T` for all `T > 0`. -/
theorem greenUVIR_gt_neg_quarter {T : ℝ} (hT : 0 < T) : -(1 / 4) < greenUVIR T := by
  have h1 : 2 * T + 1 < Real.exp (2 * T) := Real.add_one_lt_exp (by linarith)
  have h2 : T + 1 < Real.exp (2 * T) := by linarith
  have h3 : (T + 1) * Real.exp (-(2 * T)) < 1 := by
    have hm := mul_lt_mul_of_pos_right h2 (Real.exp_pos (-(2 * T)))
    have hmul : Real.exp (2 * T) * Real.exp (-(2 * T)) = 1 := by
      rw [← Real.exp_add]
      simp
    linarith
  have heq : greenUVIR T - (-(1 / 4)) = (1 - (T + 1) * Real.exp (-(2 * T))) / (4 * T) := by
    unfold greenUVIR
    field_simp [hT.ne']
    ring
  have hpos : 0 < greenUVIR T - (-(1 / 4)) := by
    rw [heq]
    exact div_pos (by linarith) (by positivity)
  linarith

/-- Strict positivity `0 < greenUVUV T` for all `T > 0`. -/
theorem greenUVUV_pos {T : ℝ} (hT : 0 < T) : 0 < greenUVUV T := by
  let g : ℝ → ℝ := fun t => Real.exp (2 * t) - (1 + 2 * t + 2 * t ^ 2)
  have hg_deriv : ∀ t : ℝ, HasDerivAt g (2 * (Real.exp (2 * t) - (2 * t + 1))) t := by
    intro t
    have hexp : HasDerivAt (fun s : ℝ => Real.exp (2 * s)) (Real.exp (2 * t) * 2) t := by
      have hlin : HasDerivAt (fun s : ℝ => 2 * s) 2 t := by
        simpa using (hasDerivAt_id t).const_mul 2
      exact hlin.exp
    have hpoly : HasDerivAt (fun s : ℝ => 1 + 2 * s + 2 * s ^ 2) (2 + 4 * t) t := by
      have h1 : HasDerivAt (fun s : ℝ => 2 * s) 2 t := by
        simpa using (hasDerivAt_id t).const_mul 2
      have h2 : HasDerivAt (fun s : ℝ => 2 * s ^ 2) (4 * t) t := by
        convert (hasDerivAt_pow 2 t).const_mul 2 using 1
        ring
      simpa using ((hasDerivAt_const t (1 : ℝ)).fun_add h1).fun_add h2
    convert hexp.sub hpoly using 1
    ring
  have hg_mono : StrictMonoOn g (Set.Ici 0) := by
    apply strictMonoOn_of_deriv_pos (convex_Ici (0 : ℝ))
    · intro t _
      exact (hg_deriv t).continuousAt.continuousWithinAt
    · intro t ht
      rw [interior_Ici, Set.mem_Ioi] at ht
      rw [(hg_deriv t).deriv]
      have hexp : 2 * t + 1 < Real.exp (2 * t) := Real.add_one_lt_exp (by linarith)
      linarith
  have hg_pos : 0 < g T := by
    have h0 : g 0 = 0 := by simp [g]
    rw [← h0]
    exact hg_mono Set.self_mem_Ici (le_of_lt hT) hT
  have heq : greenUVUV T = Real.exp (-(2 * T)) * g T / (4 * T) := by
    dsimp only [greenUVUV, g]
    have hmul : Real.exp (-(2 * T)) * Real.exp (2 * T) = 1 := by
      rw [← Real.exp_add]
      simp
    field_simp [hT.ne']
    nlinarith
  rw [heq]
  exact div_pos (mul_pos (Real.exp_pos _) hg_pos) (by positivity)

/-- Exact closed form for universal BPRS `obliqueS_RS`. -/
theorem obliqueS_RS_eq (T v_EW Λ_IR : ℝ) :
    obliqueS_RS T v_EW Λ_IR =
      (2 * Real.pi * v_EW ^ 2 / Λ_IR ^ 2) * (1 - (2 * T + 1) * Real.exp (-(2 * T))) := by
  unfold obliqueS_RS
  rw [green_diff_identity]
  ring

/-- Exact closed form for universal BPRS `obliqueT_RS`. -/
theorem obliqueT_RS_eq (T cWsq v_EW Λ_IR : ℝ) :
    obliqueT_RS T cWsq v_EW Λ_IR =
      (Real.pi * v_EW ^ 2 / (2 * cWsq * Λ_IR ^ 2)) * T * (1 - Real.exp (-(2 * T))) := by
  unfold obliqueT_RS
  rw [green_sum_identity]
  ring

/-- Strict positivity, sharp upper bound, and comparison against `obliqueS_LEP1` for `obliqueS_RS`
for all `T > 0, v_EW > 0, Λ_IR > 0`. -/
theorem obliqueS_RS_bounds {T v_EW Λ_IR : ℝ} (hT : 0 < T) (hv : 0 < v_EW) (hΛ : 0 < Λ_IR) :
    0 < obliqueS_RS T v_EW Λ_IR ∧
      obliqueS_RS T v_EW Λ_IR < 2 * Real.pi * v_EW ^ 2 / Λ_IR ^ 2 ∧
      obliqueS_LEP1 T v_EW Λ_IR < obliqueS_RS T v_EW Λ_IR := by
  have hpref2 : 0 < 2 * Real.pi * v_EW ^ 2 / Λ_IR ^ 2 :=
    div_pos (mul_pos (mul_pos (by norm_num) Real.pi_pos) (sq_pos_of_pos hv))
      (sq_pos_of_pos hΛ)
  have hpref8 : 0 < 8 * Real.pi * v_EW ^ 2 / Λ_IR ^ 2 :=
    div_pos (mul_pos (mul_pos (by norm_num) Real.pi_pos) (sq_pos_of_pos hv))
      (sq_pos_of_pos hΛ)
  have hexp_gt : 2 * T + 1 < Real.exp (2 * T) := Real.add_one_lt_exp (by linarith)
  have hprod_lt1 : (2 * T + 1) * Real.exp (-(2 * T)) < 1 := by
    have hm := mul_lt_mul_of_pos_right hexp_gt (Real.exp_pos (-(2 * T)))
    have hmul : Real.exp (2 * T) * Real.exp (-(2 * T)) = 1 := by
      rw [← Real.exp_add]
      simp
    linarith
  have hprod_pos : 0 < (2 * T + 1) * Real.exp (-(2 * T)) :=
    mul_pos (by linarith) (Real.exp_pos _)
  refine ⟨?_, ?_, ?_⟩
  · rw [obliqueS_RS_eq]
    exact mul_pos hpref2 (by linarith)
  · rw [obliqueS_RS_eq]
    have hfac : 1 - (2 * T + 1) * Real.exp (-(2 * T)) < 1 := by linarith
    have hm := mul_lt_mul_of_pos_left hfac hpref2
    linarith
  · unfold obliqueS_LEP1 obliqueS_RS
    have hlt : -greenUVIR T < greenUVUV T - greenUVIR T := by
      linarith [greenUVUV_pos hT]
    exact mul_lt_mul_of_pos_left hlt hpref8

/-- Strict positivity, sharp upper bound for ALL `T > 0`, and comparison against `obliqueT_flat`
for `obliqueT_RS`. -/
theorem obliqueT_RS_bounds {T cWsq v_EW Λ_IR : ℝ}
    (hT : 0 < T) (hcW : 0 < cWsq) (hv : 0 < v_EW) (hΛ : 0 < Λ_IR) :
    0 < obliqueT_RS T cWsq v_EW Λ_IR ∧
      obliqueT_RS T cWsq v_EW Λ_IR < Real.pi * T * v_EW ^ 2 / (2 * cWsq * Λ_IR ^ 2) ∧
      obliqueT_flat T cWsq v_EW Λ_IR < obliqueT_RS T cWsq v_EW Λ_IR := by
  have hpref : 0 < Real.pi * v_EW ^ 2 / (cWsq * Λ_IR ^ 2) :=
    div_pos (mul_pos Real.pi_pos (sq_pos_of_pos hv)) (mul_pos hcW (sq_pos_of_pos hΛ))
  have hpref2 : 0 < Real.pi * v_EW ^ 2 / (2 * cWsq * Λ_IR ^ 2) * T :=
    mul_pos (div_pos (mul_pos Real.pi_pos (sq_pos_of_pos hv))
      (mul_pos (mul_pos (by norm_num) hcW) (sq_pos_of_pos hΛ))) hT
  have hexp_pos : 0 < Real.exp (-(2 * T)) := Real.exp_pos _
  have hexp_lt1 : Real.exp (-(2 * T)) < 1 := Real.exp_lt_one_iff.mpr (by linarith)
  refine ⟨?_, ?_, ?_⟩
  · rw [obliqueT_RS_eq]
    exact mul_pos hpref2 (by linarith)
  · rw [obliqueT_RS_eq]
    have hfac : 1 - Real.exp (-(2 * T)) < 1 := by linarith
    have hm := mul_lt_mul_of_pos_left hfac hpref2
    have hsimp : Real.pi * v_EW ^ 2 / (2 * cWsq * Λ_IR ^ 2) * T * 1 =
        Real.pi * T * v_EW ^ 2 / (2 * cWsq * Λ_IR ^ 2) := by ring
    linarith
  · unfold obliqueT_flat obliqueT_RS
    have hlt : greenIR T < greenIR T - 2 * greenUVIR T + greenUVUV T := by
      linarith [greenUVIR_neg hT, greenUVUV_pos hT]
    exact mul_lt_mul_of_pos_left hlt hpref

/-- Exact `1 / Λ_IR²` scaling ratio for both universal BPRS `obliqueS_RS` and `obliqueT_RS`. -/
theorem oblique_scale_ratios {T cWsq v_EW Λ₁ Λ₂ : ℝ}
    (hT : 0 < T) (hcW : 0 < cWsq) (hv : 0 < v_EW) (hΛ₁ : 0 < Λ₁) (hΛ₂ : 0 < Λ₂) :
    obliqueS_RS T v_EW Λ₁ / obliqueS_RS T v_EW Λ₂ = (Λ₂ / Λ₁) ^ 2 ∧
      obliqueT_RS T cWsq v_EW Λ₁ / obliqueT_RS T cWsq v_EW Λ₂ = (Λ₂ / Λ₁) ^ 2 := by
  have hpi : Real.pi ≠ 0 := Real.pi_pos.ne'
  have hdiff : 1 - (2 * T + 1) * Real.exp (-(2 * T)) ≠ 0 := by
    have hexp_gt : 2 * T + 1 < Real.exp (2 * T) := Real.add_one_lt_exp (by linarith)
    have hm := mul_lt_mul_of_pos_right hexp_gt (Real.exp_pos (-(2 * T)))
    have hmul : Real.exp (2 * T) * Real.exp (-(2 * T)) = 1 := by
      rw [← Real.exp_add]
      simp
    linarith
  have h1m : 1 - Real.exp (-(2 * T)) ≠ 0 := by
    have : Real.exp (-(2 * T)) < 1 := Real.exp_lt_one_iff.mpr (by linarith)
    linarith
  constructor
  · rw [obliqueS_RS_eq, obliqueS_RS_eq]
    field_simp [hpi, hv.ne', hΛ₁.ne', hΛ₂.ne', hdiff]
  · rw [obliqueT_RS_eq, obliqueT_RS_eq]
    field_simp [hpi, hcW.ne', hv.ne', hΛ₁.ne', hΛ₂.ne', hT.ne', h1m]

/-- Concrete Witness-B vs. Naive-RS universal BPRS non-custodial oblique survival certificate for
all `T ∈ [34, 38]` at `cWsq = 77 / 100`, `v_EW = 24622 / 100000` (TeV). -/
theorem oblique_witness_b_vs_naive_certificate {T : ℝ} (hTlo : 34 ≤ T) (hThi : T ≤ 38) :
    (2 : ℝ) < obliqueT_RS T (77 / 100) (24622 / 100000) (122 / 100) ∧
      obliqueS_RS T (24622 / 100000) (2227 / 100) < 1 / 1000 ∧
      obliqueT_RS T (77 / 100) (24622 / 100000) (2227 / 100) < 1 / 100 ∧
      obliqueT_RS T (77 / 100) (24622 / 100000) (122 / 100) /
        obliqueT_RS T (77 / 100) (24622 / 100000) (2227 / 100) = (2227 / 122) ^ 2 ∧
      (333 : ℝ) < obliqueT_RS T (77 / 100) (24622 / 100000) (122 / 100) /
        obliqueT_RS T (77 / 100) (24622 / 100000) (2227 / 100) := by
  have hTpos : 0 < T := by linarith
  have hpi_lo : (3.14 : ℝ) < Real.pi := Real.pi_gt_d2
  have hpi_hi : Real.pi < (3.15 : ℝ) := Real.pi_lt_d2
  have hnaive : (2 : ℝ) < obliqueT_RS T (77 / 100) (24622 / 100000) (122 / 100) := by
    have hflat_lt := (obliqueT_RS_bounds hTpos (by norm_num : (0 : ℝ) < 77 / 100)
      (by norm_num : (0 : ℝ) < 24622 / 100000) (by norm_num : (0 : ℝ) < 122 / 100)).2.2
    have hflat_gt : (2 : ℝ) < obliqueT_flat T (77 / 100) (24622 / 100000) (122 / 100) := by
      unfold obliqueT_flat
      have hgir : (33 / 2 : ℝ) < greenIR T := by
        have := greenIR_gt_half_sub_one hTpos
        linarith
      have hpref_lo : (3.14 : ℝ) * (24622 / 100000) ^ 2 / ((77 / 100) * (122 / 100) ^ 2) <
          Real.pi * (24622 / 100000) ^ 2 / ((77 / 100) * (122 / 100) ^ 2) := by
        apply div_lt_div_of_pos_right _ (by norm_num)
        exact mul_lt_mul_of_pos_right hpi_lo (by norm_num)
      have hpref_pos : 0 < (3.14 : ℝ) * (24622 / 100000) ^ 2 / ((77 / 100) * (122 / 100) ^ 2) := by
        norm_num
      have hprod := mul_lt_mul'' hpref_lo hgir hpref_pos.le (by norm_num)
      have hnum : (2 : ℝ) <
          (3.14 : ℝ) * (24622 / 100000) ^ 2 / ((77 / 100) * (122 / 100) ^ 2) * (33 / 2) := by
        norm_num
      linarith
    linarith
  have hSwit : obliqueS_RS T (24622 / 100000) (2227 / 100) < 1 / 1000 := by
    have hup := (obliqueS_RS_bounds hTpos (by norm_num : (0 : ℝ) < 24622 / 100000)
      (by norm_num : (0 : ℝ) < 2227 / 100)).2.1
    have hbound : 2 * Real.pi * (24622 / 100000) ^ 2 / (2227 / 100) ^ 2 < 1 / 1000 := by
      have h1 : 2 * Real.pi * (24622 / 100000) ^ 2 / (2227 / 100) ^ 2 <
          2 * (3.15 : ℝ) * (24622 / 100000) ^ 2 / (2227 / 100) ^ 2 := by
        apply div_lt_div_of_pos_right _ (by norm_num)
        nlinarith
      have h2 : 2 * (3.15 : ℝ) * (24622 / 100000) ^ 2 / (2227 / 100) ^ 2 < 1 / 1000 := by
        norm_num
      linarith
    linarith
  have hTwit : obliqueT_RS T (77 / 100) (24622 / 100000) (2227 / 100) < 1 / 100 := by
    have hup := (obliqueT_RS_bounds hTpos (by norm_num : (0 : ℝ) < 77 / 100)
      (by norm_num : (0 : ℝ) < 24622 / 100000) (by norm_num : (0 : ℝ) < 2227 / 100)).2.1
    have hbound : Real.pi * T * (24622 / 100000) ^ 2 / (2 * (77 / 100) * (2227 / 100) ^ 2) <
        1 / 100 := by
      have hpiT : Real.pi * T < (3.15 : ℝ) * 38 := by
        nlinarith [Real.pi_pos]
      have h1 : Real.pi * T * (24622 / 100000) ^ 2 / (2 * (77 / 100) * (2227 / 100) ^ 2) <
          (3.15 : ℝ) * 38 * (24622 / 100000) ^ 2 / (2 * (77 / 100) * (2227 / 100) ^ 2) := by
        apply div_lt_div_of_pos_right _ (by norm_num)
        exact mul_lt_mul_of_pos_right hpiT (by norm_num)
      have h2 : (3.15 : ℝ) * 38 * (24622 / 100000) ^ 2 / (2 * (77 / 100) * (2227 / 100) ^ 2) <
          1 / 100 := by
        norm_num
      linarith
    linarith
  have hrat := (oblique_scale_ratios hTpos (by norm_num : (0 : ℝ) < 77 / 100)
    (by norm_num : (0 : ℝ) < 24622 / 100000) (by norm_num : (0 : ℝ) < 122 / 100)
    (by norm_num : (0 : ℝ) < 2227 / 100)).2
  have hrat_eq : ((2227 / 100 : ℝ) / (122 / 100)) ^ 2 = (2227 / 122) ^ 2 := by norm_num
  rw [hrat_eq] at hrat
  have hrat_gt : (333 : ℝ) < (2227 / 122) ^ 2 := by norm_num
  exact ⟨hnaive, hSwit, hTwit, hrat, by linarith⟩

/-- **Part 1 Headline Theorem (Module 55, `.mathematics`):**
First-principles 5D warped `AdS₅` bulk-gauge Sturm–Liouville Green's functions & exact universal
BPRS non-custodial Peskin–Takeuchi `(S, T)` oblique bounds:
1. Exact FTC integrals for `greenIR T`, `greenUVIR T`, and `greenUVUV T` for all `T > 0`;
2. Exact Green's-function sum and difference identities for all `T : ℝ`;
3. Strict signs and sharp bounds for all `T > 0` (and `greenIR T < T / 2` for `T ≥ 1`);
4. Exact BPRS closed forms, strict positivity, sharp upper bounds for ALL `T > 0`, strict
   comparison inequalities `obliqueS_LEP1 < obliqueS_RS` and `obliqueT_flat < obliqueT_RS`, and
   exact `(Λ₂ / Λ₁)²` scaling;
5. Concrete Witness-B vs. Naive-RS non-custodial oblique survival certificate for all `T ∈ [34, 38]`
   at `cWsq = 77 / 100`, `v_EW = 24622 / 100000`: naive `Λ_IR = 1.22 TeV` gives `T > 2`, while
   Witness B (`Λ_IR = 22.27 TeV`) gives `S < 1 / 1000`, `T < 1 / 100`, and exact suppression ratio
   `(2227 / 122)² > 333`. -/
theorem warped_ads5_gauge_greens_functions_and_oblique_bounds :
    (∀ T : ℝ, 0 < T →
      (∫ y in (0 : ℝ)..T, T * Real.exp (2 * (y - T)) * (y / T) ^ 2 = greenIR T) ∧
      (∫ y in (0 : ℝ)..T, T * Real.exp (2 * (y - T)) * (y / T) * (y / T - 1) = greenUVIR T) ∧
      (∫ y in (0 : ℝ)..T, T * Real.exp (2 * (y - T)) * (y / T - 1) ^ 2 = greenUVUV T)) ∧
    (∀ T : ℝ,
      greenIR T - 2 * greenUVIR T + greenUVUV T = (T / 2) * (1 - Real.exp (-(2 * T))) ∧
      greenUVUV T - greenUVIR T = (1 / 4) * (1 - (2 * T + 1) * Real.exp (-(2 * T)))) ∧
    (∀ T : ℝ, 0 < T →
      0 < greenIR T ∧ (T - 1) / 2 < greenIR T ∧ (1 ≤ T → greenIR T < T / 2) ∧
      -(1 / 4) < greenUVIR T ∧ greenUVIR T < 0 ∧ 0 < greenUVUV T) ∧
    (∀ T cWsq v_EW Λ_IR : ℝ, 0 < T → 0 < cWsq → 0 < v_EW → 0 < Λ_IR →
      obliqueS_RS T v_EW Λ_IR =
        (2 * Real.pi * v_EW ^ 2 / Λ_IR ^ 2) * (1 - (2 * T + 1) * Real.exp (-(2 * T))) ∧
      obliqueT_RS T cWsq v_EW Λ_IR =
        (Real.pi * v_EW ^ 2 / (2 * cWsq * Λ_IR ^ 2)) * T * (1 - Real.exp (-(2 * T))) ∧
      0 < obliqueS_RS T v_EW Λ_IR ∧
      obliqueS_RS T v_EW Λ_IR < 2 * Real.pi * v_EW ^ 2 / Λ_IR ^ 2 ∧
      obliqueS_LEP1 T v_EW Λ_IR < obliqueS_RS T v_EW Λ_IR ∧
      0 < obliqueT_RS T cWsq v_EW Λ_IR ∧
      obliqueT_RS T cWsq v_EW Λ_IR < Real.pi * T * v_EW ^ 2 / (2 * cWsq * Λ_IR ^ 2) ∧
      obliqueT_flat T cWsq v_EW Λ_IR < obliqueT_RS T cWsq v_EW Λ_IR) ∧
    (∀ T cWsq v_EW Λ₁ Λ₂ : ℝ, 0 < T → 0 < cWsq → 0 < v_EW → 0 < Λ₁ → 0 < Λ₂ →
      obliqueS_RS T v_EW Λ₁ / obliqueS_RS T v_EW Λ₂ = (Λ₂ / Λ₁) ^ 2 ∧
      obliqueT_RS T cWsq v_EW Λ₁ / obliqueT_RS T cWsq v_EW Λ₂ = (Λ₂ / Λ₁) ^ 2) ∧
    (∀ T : ℝ, 34 ≤ T → T ≤ 38 →
      (2 : ℝ) < obliqueT_RS T (77 / 100) (24622 / 100000) (122 / 100) ∧
      obliqueS_RS T (24622 / 100000) (2227 / 100) < 1 / 1000 ∧
      obliqueT_RS T (77 / 100) (24622 / 100000) (2227 / 100) < 1 / 100 ∧
      obliqueT_RS T (77 / 100) (24622 / 100000) (122 / 100) /
        obliqueT_RS T (77 / 100) (24622 / 100000) (2227 / 100) = (2227 / 122) ^ 2 ∧
      (333 : ℝ) < obliqueT_RS T (77 / 100) (24622 / 100000) (122 / 100) /
        obliqueT_RS T (77 / 100) (24622 / 100000) (2227 / 100)) := by
  refine ⟨fun _ hT => ⟨greenIR_integral_eq hT, greenUVIR_integral_eq hT, greenUVUV_integral_eq hT⟩,
    fun T => ⟨green_sum_identity T, green_diff_identity T⟩,
    fun _ hT => ⟨greenIR_pos hT, greenIR_gt_half_sub_one hT, greenIR_lt_half,
      greenUVIR_gt_neg_quarter hT, greenUVIR_neg hT, greenUVUV_pos hT⟩,
    fun T cWsq v_EW Λ_IR hT hcW hv hΛ =>
      let hS := obliqueS_RS_bounds hT hv hΛ
      let hTb := obliqueT_RS_bounds hT hcW hv hΛ
      ⟨obliqueS_RS_eq T v_EW Λ_IR, obliqueT_RS_eq T cWsq v_EW Λ_IR,
       hS.1, hS.2.1, hS.2.2, hTb.1, hTb.2.1, hTb.2.2⟩,
    fun _ _ _ _ _ hT hcW hv hΛ₁ hΛ₂ => oblique_scale_ratios hT hcW hv hΛ₁ hΛ₂,
    fun _ hlo hhi => oblique_witness_b_vs_naive_certificate hlo hhi⟩

end WarpedGaugeGreensAndOblique

/-! ## Part 2 — Exact Warped Gauge–Higgs / Composite-Higgs PNGB Potential, Spontaneous EWSB Misalignment, Physical Higgs Mass `m_h` & Coupling Shifts `κ_V = √(1 - ξ)` -/

section PngbHiggsPotentialEwsb

/-- Minimal two-harmonic Gauge–Higgs / composite-Higgs PNGB potential
`V(θ) = -α_H sin² θ + β_H sin⁴ θ`. -/
def pngbPotential (αH βH θ : ℝ) : ℝ :=
  -(αH * (Real.sin θ) ^ 2) + βH * (Real.sin θ) ^ 4

/-- Vacuum misalignment parameter `ξ = sin² θ₀ = α_H / (2 β_H)`, related to the electroweak VEV
via `v_EW = f_H sin θ₀ = f_H √ξ` (`f_H² ξ = v_EW²`). -/
def misalignmentXi (αH βH : ℝ) : ℝ :=
  αH / (2 * βH)

/-- Universal tree-level PNGB Higgs-to-vector-boson coupling modifier `κ_V(ξ) = √(1 - ξ)`. -/
def kappaV (ξ : ℝ) : ℝ :=
  Real.sqrt (1 - ξ)

/-- Exact first derivative of `pngbPotential αH βH` via `HasDerivAt`. -/
theorem pngbPotential_hasDerivAt (αH βH θ : ℝ) :
    HasDerivAt (pngbPotential αH βH)
      (2 * Real.sin θ * Real.cos θ * (2 * βH * (Real.sin θ) ^ 2 - αH)) θ := by
  have hs := Real.hasDerivAt_sin θ
  have hs2 : HasDerivAt (fun t : ℝ => (Real.sin t) ^ 2) (2 * Real.sin θ * Real.cos θ) θ := by
    convert hs.pow 2 using 1
    ring
  have hs4 : HasDerivAt (fun t : ℝ => (Real.sin t) ^ 4) (4 * (Real.sin θ) ^ 3 * Real.cos θ) θ := by
    convert hs.pow 4 using 1
  have h1 := (hs2.const_mul αH).fun_neg
  have h2 := hs4.const_mul βH
  have hsum := h1.fun_add h2
  have hfun : (fun t : ℝ => -(αH * (Real.sin t) ^ 2) + βH * (Real.sin t) ^ 4) =
      pngbPotential αH βH := rfl
  rw [hfun] at hsum
  convert hsum using 1
  ring

/-- Exact second derivative of `pngbPotential αH βH` evaluated at any vacuum angle `θ₀` satisfying
`(Real.sin θ₀) ^ 2 = misalignmentXi αH βH`. -/
theorem pngbPotential_second_hasDerivAt_at_min {αH βH θ₀ : ℝ}
    (hβ : βH ≠ 0) (hmin : (Real.sin θ₀) ^ 2 = misalignmentXi αH βH) :
    HasDerivAt
      (fun t : ℝ => 2 * Real.sin t * Real.cos t * (2 * βH * (Real.sin t) ^ 2 - αH))
      (8 * βH * misalignmentXi αH βH * (1 - misalignmentXi αH βH)) θ₀ := by
  have hs := Real.hasDerivAt_sin θ₀
  have hc := Real.hasDerivAt_cos θ₀
  have hprod : HasDerivAt (fun t : ℝ => 2 * Real.sin t * Real.cos t)
      (2 * ((Real.cos θ₀) ^ 2 - (Real.sin θ₀) ^ 2)) θ₀ := by
    convert ((hs.const_mul 2).mul hc) using 1
    ring
  have hfac : HasDerivAt (fun t : ℝ => 2 * βH * (Real.sin t) ^ 2 - αH)
      (4 * βH * Real.sin θ₀ * Real.cos θ₀) θ₀ := by
    convert (((hs.pow 2).const_mul (2 * βH)).sub_const αH) using 1
    ring
  have hfull := hprod.mul hfac
  convert hfull using 1
  have hzero : 2 * βH * (Real.sin θ₀) ^ 2 - αH = 0 := by
    rw [hmin]
    unfold misalignmentXi
    field_simp [hβ]
    ring
  have hcos2 : (Real.cos θ₀) ^ 2 = 1 - misalignmentXi αH βH := by
    have hpyth := Real.sin_sq_add_cos_sq θ₀
    linarith
  symm
  calc 2 * ((Real.cos θ₀) ^ 2 - (Real.sin θ₀) ^ 2) * (2 * βH * (Real.sin θ₀) ^ 2 - αH) +
        2 * Real.sin θ₀ * Real.cos θ₀ * (4 * βH * Real.sin θ₀ * Real.cos θ₀)
      = 8 * βH * (Real.sin θ₀) ^ 2 * (Real.cos θ₀) ^ 2 := by rw [hzero]; ring
    _ = 8 * βH * misalignmentXi αH βH * (1 - misalignmentXi αH βH) := by rw [hmin, hcos2]

/-- Exact completing-the-square identity for `pngbPotential αH βH`. -/
theorem pngbPotential_complete_square {αH βH : ℝ} (hβ : βH ≠ 0) (θ : ℝ) :
    pngbPotential αH βH θ - (-(αH ^ 2 / (4 * βH))) =
      βH * ((Real.sin θ) ^ 2 - misalignmentXi αH βH) ^ 2 := by
  unfold pngbPotential misalignmentXi
  field_simp [hβ]
  ring

/-- Unbroken electroweak phase (`αH ≤ 0, βH > 0`): `V(θ) ≥ 0` everywhere with `V(0) = 0`. -/
theorem pngbPotential_unbroken {αH βH : ℝ} (hβ : 0 < βH) (hα : αH ≤ 0) :
    (∀ θ : ℝ, 0 ≤ pngbPotential αH βH θ) ∧ pngbPotential αH βH 0 = 0 := by
  refine ⟨?_, by simp [pngbPotential]⟩
  intro θ
  unfold pngbPotential
  have h1 : 0 ≤ -(αH * (Real.sin θ) ^ 2) := by
    have : αH * (Real.sin θ) ^ 2 ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hα (sq_nonneg _)
    linarith
  have h2 : 0 ≤ βH * (Real.sin θ) ^ 4 := mul_nonneg hβ.le (by positivity)
  linarith

/-- Spontaneous EWSB broken phase (`0 < αH < 2 * βH`, `βH > 0`, `fH > 0`):
proves `ξ ∈ (0, 1)`, existence of `θ₀ ∈ (0, π / 2)` with `sin² θ₀ = ξ`, exact global minimum
via completing the square, strict negativity `V(θ₀) < 0`, exact stationarity `V'(θ₀) = 0`,
exact 2nd derivative `V''(θ₀) = 8 β_H ξ (1 - ξ)`, and exact physical Higgs mass-squared
(under `v_EW = f_H sin θ₀ = f_H √ξ`, `f_H² ξ = v_EW²`):
`(1 / fH²) V''(θ₀) = 8 (β_H / fH⁴) (fH² ξ) (1 - ξ) > 0`. -/
theorem pngbPotential_broken_ewsb {αH βH fH : ℝ}
    (hβ : 0 < βH) (hα0 : 0 < αH) (hα2β : αH < 2 * βH) (hfH : 0 < fH) :
    let ξ := misalignmentXi αH βH
    ξ ∈ Set.Ioo 0 1 ∧
      ∃ θ₀ ∈ Set.Ioo 0 (Real.pi / 2),
        (Real.sin θ₀) ^ 2 = ξ ∧
        (∀ θ : ℝ,
          pngbPotential αH βH θ - (-(αH ^ 2 / (4 * βH))) = βH * ((Real.sin θ) ^ 2 - ξ) ^ 2 ∧
          -(αH ^ 2 / (4 * βH)) ≤ pngbPotential αH βH θ) ∧
        pngbPotential αH βH θ₀ = -(αH ^ 2 / (4 * βH)) ∧
        pngbPotential αH βH θ₀ < 0 ∧
        deriv (pngbPotential αH βH) θ₀ = 0 ∧
        HasDerivAt
          (fun t : ℝ => 2 * Real.sin t * Real.cos t * (2 * βH * (Real.sin t) ^ 2 - αH))
          (8 * βH * ξ * (1 - ξ)) θ₀ ∧
        (1 / fH ^ 2) * (8 * βH * ξ * (1 - ξ)) =
          8 * (βH / fH ^ 4) * (fH ^ 2 * ξ) * (1 - ξ) ∧
        0 < (1 / fH ^ 2) * (8 * βH * ξ * (1 - ξ)) := by
  dsimp only
  set ξ : ℝ := misalignmentXi αH βH
  have hξ0 : 0 < ξ := div_pos hα0 (by positivity)
  have hξ1 : ξ < 1 := (div_lt_one (by positivity)).mpr hα2β
  have hsqrt_pos : 0 < Real.sqrt ξ := Real.sqrt_pos.mpr hξ0
  have hsqrt_lt1 : Real.sqrt ξ < 1 := by
    calc Real.sqrt ξ < Real.sqrt 1 := Real.sqrt_lt_sqrt hξ0.le hξ1
      _ = 1 := Real.sqrt_one
  refine ⟨⟨hξ0, hξ1⟩, Real.arcsin (Real.sqrt ξ), ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · constructor
    · rw [← Real.arcsin_zero]
      exact Real.arcsin_lt_arcsin (by norm_num) hsqrt_pos hsqrt_lt1.le
    · rw [← Real.arcsin_one]
      exact Real.arcsin_lt_arcsin (by linarith) hsqrt_lt1 (le_refl 1)
  · rw [Real.sin_arcsin (by linarith) hsqrt_lt1.le, Real.sq_sqrt hξ0.le]
  · intro θ
    have hsq := pngbPotential_complete_square (αH := αH) hβ.ne' θ
    refine ⟨hsq, ?_⟩
    have hnn : 0 ≤ βH * ((Real.sin θ) ^ 2 - ξ) ^ 2 := mul_nonneg hβ.le (sq_nonneg _)
    linarith
  · have hmin : (Real.sin (Real.arcsin (Real.sqrt ξ))) ^ 2 = ξ := by
      rw [Real.sin_arcsin (by linarith) hsqrt_lt1.le, Real.sq_sqrt hξ0.le]
    have hsq := pngbPotential_complete_square (αH := αH) hβ.ne' (Real.arcsin (Real.sqrt ξ))
    rw [hmin, sub_self] at hsq
    have hz : βH * (0 : ℝ) ^ 2 = 0 := by norm_num
    linarith
  · have hmin : (Real.sin (Real.arcsin (Real.sqrt ξ))) ^ 2 = ξ := by
      rw [Real.sin_arcsin (by linarith) hsqrt_lt1.le, Real.sq_sqrt hξ0.le]
    have hsq := pngbPotential_complete_square (αH := αH) hβ.ne' (Real.arcsin (Real.sqrt ξ))
    rw [hmin, sub_self] at hsq
    have hz : βH * (0 : ℝ) ^ 2 = 0 := by norm_num
    have hpos : 0 < αH ^ 2 / (4 * βH) := div_pos (sq_pos_of_pos hα0) (by positivity)
    linarith
  · rw [(pngbPotential_hasDerivAt αH βH (Real.arcsin (Real.sqrt ξ))).deriv]
    have hmin : (Real.sin (Real.arcsin (Real.sqrt ξ))) ^ 2 = ξ := by
      rw [Real.sin_arcsin (by linarith) hsqrt_lt1.le, Real.sq_sqrt hξ0.le]
    rw [hmin]
    have hzero : 2 * βH * ξ - αH = 0 := by
      dsimp only [ξ, misalignmentXi]
      field_simp [hβ.ne']
      ring
    rw [hzero, mul_zero]
  · have hmin : (Real.sin (Real.arcsin (Real.sqrt ξ))) ^ 2 = ξ := by
      rw [Real.sin_arcsin (by linarith) hsqrt_lt1.le, Real.sq_sqrt hξ0.le]
    exact pngbPotential_second_hasDerivAt_at_min hβ.ne' hmin
  · field_simp [hfH.ne']
  · exact mul_pos (one_div_pos.mpr (sq_pos_of_pos hfH))
      (mul_pos (mul_pos (mul_pos (by norm_num) hβ) hξ0) (by linarith))

/-- Exact universal coupling deviation `κ_V(ξ) = √(1 - ξ)` identities and sharp two-sided envelope
for all `ξ ∈ (0, 1)`. -/
theorem kappaV_bounds {ξ : ℝ} (hξ0 : 0 < ξ) (hξ1 : ξ < 1) :
    0 < kappaV ξ ∧ kappaV ξ < 1 ∧
      1 - kappaV ξ = ξ / (1 + kappaV ξ) ∧
      ξ / 2 < 1 - kappaV ξ ∧ 1 - kappaV ξ < ξ := by
  unfold kappaV
  have h1mξ_pos : 0 < 1 - ξ := by linarith
  have hk_pos : 0 < Real.sqrt (1 - ξ) := Real.sqrt_pos.mpr h1mξ_pos
  have hk_lt1 : Real.sqrt (1 - ξ) < 1 := by
    calc Real.sqrt (1 - ξ) < Real.sqrt 1 := Real.sqrt_lt_sqrt h1mξ_pos.le (by linarith)
      _ = 1 := Real.sqrt_one
  have hrat : 1 - Real.sqrt (1 - ξ) = ξ / (1 + Real.sqrt (1 - ξ)) := by
    have hden : (1 + Real.sqrt (1 - ξ)) ≠ 0 := by linarith
    rw [eq_div_iff hden]
    have hsq : (Real.sqrt (1 - ξ)) ^ 2 = 1 - ξ := Real.sq_sqrt h1mξ_pos.le
    nlinarith
  have hlo : ξ / 2 < 1 - Real.sqrt (1 - ξ) := by
    rw [hrat]
    exact div_lt_div_of_pos_left hξ0 (by linarith) (by linarith)
  have hhi : 1 - Real.sqrt (1 - ξ) < ξ := by
    rw [hrat, div_lt_iff₀ (by linarith)]
    nlinarith
  exact ⟨hk_pos, hk_lt1, hrat, hlo, hhi⟩

/-- Conservative Higgs-coupling benchmark bound (`ξ ≤ 1 / 400`, i.e., `f_H ≥ 20 v_EW ≈ 4.92 TeV`):
`1 - kappaV ξ < 1 / 400` (`< 0.25%` deviation from the Standard Model; amply satisfied by Witness B,
which at `f_H = Λ_IR / 2 ≈ 11.1 TeV` has `f_H ≈ 45 v_EW`, `ξ ≈ 1 / 2045 ≪ 1 / 400`). -/
theorem kappaV_witness_b_bound {ξ : ℝ} (hξ0 : 0 < ξ) (hξ : ξ ≤ 1 / 400) :
    1 - kappaV ξ < 1 / 400 := by
  have hlt := (kappaV_bounds hξ0 (by linarith)).2.2.2.2
  linarith

/-- **Part 2 Headline Theorem (Module 55, `.mathematics`):**
Exact warped Gauge–Higgs / composite-Higgs PNGB potential, spontaneous EWSB misalignment,
physical Higgs mass `m_h` (under `v_EW = f_H sin θ₀ = f_H √ξ`, `f_H² ξ = v_EW²`), and universal
coupling shifts `κ_V = √(1 - ξ)`:
1. Exact 1st derivative for all `(αH, βH, θ)` and exact 2nd derivative `8 β_H ξ (1 - ξ)` at any
   vacuum `θ₀` with `sin² θ₀ = ξ`;
2. Unbroken phase (`αH ≤ 0, βH > 0`): `V(θ) ≥ 0` everywhere with `V(0) = 0`;
3. Broken EWSB phase (`0 < αH < 2 βH, βH > 0, fH > 0`): `ξ ∈ (0, 1)`, existence of
   `θ₀ ∈ (0, π / 2)` with `sin² θ₀ = ξ`, exact completing-the-square global minimum, strict
   negativity `V(θ₀) < 0`, exact stationarity `V'(θ₀) = 0`, exact 2nd derivative, and exact
   physical Higgs mass-squared `(1 / fH²) (8 β_H ξ (1 - ξ)) = 8 (β_H / fH⁴) (fH² ξ) (1 - ξ) > 0`;
4. Universal coupling deviation `κ_V(ξ) = √(1 - ξ)`: `0 < κ_V < 1`, exact rationalization
   `1 - κ_V = ξ / (1 + κ_V)`, sharp two-sided envelope `ξ / 2 < 1 - κ_V < ξ`, and conservative
   benchmark bound `0 < ξ ≤ 1 / 400 → 1 - κ_V < 1 / 400` (amply satisfied by Witness B). -/
theorem pngb_higgs_potential_ewsb_mass_and_coupling_shifts :
    (∀ αH βH θ : ℝ,
      HasDerivAt (pngbPotential αH βH)
        (2 * Real.sin θ * Real.cos θ * (2 * βH * (Real.sin θ) ^ 2 - αH)) θ) ∧
    (∀ αH βH θ₀ : ℝ, βH ≠ 0 → (Real.sin θ₀) ^ 2 = misalignmentXi αH βH →
      HasDerivAt
        (fun t : ℝ => 2 * Real.sin t * Real.cos t * (2 * βH * (Real.sin t) ^ 2 - αH))
        (8 * βH * misalignmentXi αH βH * (1 - misalignmentXi αH βH)) θ₀) ∧
    (∀ αH βH : ℝ, 0 < βH → αH ≤ 0 →
      (∀ θ : ℝ, 0 ≤ pngbPotential αH βH θ) ∧ pngbPotential αH βH 0 = 0) ∧
    (∀ αH βH fH : ℝ, 0 < βH → 0 < αH → αH < 2 * βH → 0 < fH →
      let ξ := misalignmentXi αH βH
      ξ ∈ Set.Ioo 0 1 ∧
        ∃ θ₀ ∈ Set.Ioo 0 (Real.pi / 2),
          (Real.sin θ₀) ^ 2 = ξ ∧
          (∀ θ : ℝ,
            pngbPotential αH βH θ - (-(αH ^ 2 / (4 * βH))) = βH * ((Real.sin θ) ^ 2 - ξ) ^ 2 ∧
            -(αH ^ 2 / (4 * βH)) ≤ pngbPotential αH βH θ) ∧
          pngbPotential αH βH θ₀ = -(αH ^ 2 / (4 * βH)) ∧
          pngbPotential αH βH θ₀ < 0 ∧
          deriv (pngbPotential αH βH) θ₀ = 0 ∧
          HasDerivAt
            (fun t : ℝ => 2 * Real.sin t * Real.cos t * (2 * βH * (Real.sin t) ^ 2 - αH))
            (8 * βH * ξ * (1 - ξ)) θ₀ ∧
          (1 / fH ^ 2) * (8 * βH * ξ * (1 - ξ)) =
            8 * (βH / fH ^ 4) * (fH ^ 2 * ξ) * (1 - ξ) ∧
          0 < (1 / fH ^ 2) * (8 * βH * ξ * (1 - ξ))) ∧
    (∀ ξ : ℝ, 0 < ξ → ξ < 1 →
      0 < kappaV ξ ∧ kappaV ξ < 1 ∧
      1 - kappaV ξ = ξ / (1 + kappaV ξ) ∧
      ξ / 2 < 1 - kappaV ξ ∧ 1 - kappaV ξ < ξ) ∧
    (∀ ξ : ℝ, 0 < ξ → ξ ≤ 1 / 400 → 1 - kappaV ξ < 1 / 400) :=
  ⟨pngbPotential_hasDerivAt,
   fun _ _ _ hβ hmin => pngbPotential_second_hasDerivAt_at_min hβ hmin,
   fun _ _ hβ hα => pngbPotential_unbroken hβ hα,
   fun _ _ _ hβ hα0 hα2β hfH => pngbPotential_broken_ewsb hβ hα0 hα2β hfH,
   fun _ hξ0 hξ1 => kappaV_bounds hξ0 hξ1,
   fun _ hξ0 hξ => kappaV_witness_b_bound hξ0 hξ⟩

end PngbHiggsPotentialEwsb

/-! ## Part 3 — Exact Barbieri–Giudice Fine-Tuning & The Universal Non-Custodial `T · Δ_IR` Oblique–Little-Hierarchy Invariant Theorem -/

section BarbieriGiudiceAndObliqueInvariant

/-- Dimensionless IR-to-electroweak little-hierarchy ratio `Δ_IR = Λ_IR² / v_EW²`. -/
def deltaIR (Λ_IR v_EW : ℝ) : ℝ :=
  Λ_IR ^ 2 / v_EW ^ 2

/-- Elementary IR-localized Higgs quadratic fine-tuning proxy `Δ_elem = Λ_IR² / m_h²`. -/
def deltaElem (Λ_IR m_h : ℝ) : ℝ :=
  Λ_IR ^ 2 / m_h ^ 2

/-- Minimal PNGB Higgs misalignment tuning proxy `Δ_PNGB = f_H² / v_EW² = 1 / ξ`. -/
def deltaPNGB (f_H v_EW : ℝ) : ℝ :=
  f_H ^ 2 / v_EW ^ 2

/-- Barbieri–Giudice top-sector logarithmic sensitivity `α_top / (α_top - α_gauge)` under the
original Barbieri–Giudice (1988) quadratic-scale convention
`∂ ln M_Z² / ∂ ln α_top = ∂ ln v_EW² / ∂ ln α_top = ∂ ln ξ / ∂ ln α_top` at fixed `(f_H, g, g')`
(differing by a factor of `2` from linear-scale `∂ ln M_Z / ∂ ln p`). -/
def bgSensitivityTop (α_top α_gauge : ℝ) : ℝ :=
  α_top / (α_top - α_gauge)

/-- Exact Barbieri–Giudice logarithmic derivative for `xiOfTop α_top = (α_top - α_gauge) / (2 β_H)`,
including exact reduction to `1 / ξ` at `α_top = 2 β_H`. -/
theorem bg_xiOfTop_deriv_and_sensitivity {βH α_gauge α_top : ℝ}
    (hβ : 0 < βH) (hgt : α_gauge < α_top) :
    let xiOfTop : ℝ → ℝ := fun a => (a - α_gauge) / (2 * βH)
    HasDerivAt xiOfTop (1 / (2 * βH)) α_top ∧
      (α_top / xiOfTop α_top) * deriv xiOfTop α_top = bgSensitivityTop α_top α_gauge ∧
      (α_top = 2 * βH → bgSensitivityTop (2 * βH) α_gauge = 1 / xiOfTop (2 * βH)) := by
  dsimp only
  let xiOfTop : ℝ → ℝ := fun a => (a - α_gauge) / (2 * βH)
  have hderiv : HasDerivAt xiOfTop (1 / (2 * βH)) α_top := by
    simpa [xiOfTop] using ((hasDerivAt_id α_top).sub_const α_gauge).div_const (2 * βH)
  have hdiff : α_top - α_gauge ≠ 0 := by linarith
  refine ⟨hderiv, ?_, ?_⟩
  · rw [hderiv.deriv]
    dsimp only [xiOfTop, bgSensitivityTop]
    field_simp [hβ.ne', hdiff]
  · intro heq
    have hdiff2 : 2 * βH - α_gauge ≠ 0 := by linarith
    dsimp only [xiOfTop, bgSensitivityTop]
    field_simp [hβ.ne', hdiff2]

/-- Exact elementary-vs-PNGB little-hierarchy improvement identity. -/
theorem deltaElem_div_deltaPNGB {Λ_IR m_h f_H v_EW : ℝ}
    (hΛ : 0 < Λ_IR) (hm : 0 < m_h) (hf : 0 < f_H) (hv : 0 < v_EW) :
    deltaElem Λ_IR m_h / deltaPNGB f_H v_EW = (Λ_IR / f_H) ^ 2 * (v_EW / m_h) ^ 2 := by
  unfold deltaElem deltaPNGB
  field_simp [hΛ.ne', hm.ne', hf.ne', hv.ne']

/-- Concrete RS1 Gauge–Higgs improvement factor (`f_H = Λ_IR / 2`, `v_EW = 246`, `m_h = 125`):
exact `> 15×` reduction in little-hierarchy tuning relative to an unprotected elementary scalar. -/
theorem deltaElem_div_deltaPNGB_half_witness {Λ_IR : ℝ} (hΛ : 0 < Λ_IR) :
    (15 : ℝ) < deltaElem Λ_IR 125 / deltaPNGB (Λ_IR / 2) 246 := by
  rw [deltaElem_div_deltaPNGB hΛ (by norm_num) (by positivity) (by norm_num)]
  have hrat : Λ_IR / (Λ_IR / 2) = 2 := by
    field_simp [hΛ.ne']
  rw [hrat]
  norm_num

/-- **Universal Non-Custodial BPRS `T · Δ_IR` Oblique–Little-Hierarchy Invariant:**
`obliqueT_RS T cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW = (π / (2 cWsq)) * T * (1 - exp(-2 T))`
(`= (π / cWsq) * (greenIR T - 2 greenUVIR T + greenUVUV T)`), strictly independent of both
`Λ_IR` and `v_EW`. -/
theorem obliqueT_RS_mul_deltaIR {T cWsq v_EW Λ_IR : ℝ} (hv : v_EW ≠ 0) (hΛ : Λ_IR ≠ 0) :
    obliqueT_RS T cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW =
      (Real.pi / (2 * cWsq)) * T * (1 - Real.exp (-(2 * T))) ∧
    obliqueT_RS T cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW =
      (Real.pi / cWsq) * (greenIR T - 2 * greenUVIR T + greenUVUV T) := by
  constructor
  · rw [obliqueT_RS_eq]
    unfold deltaIR
    field_simp [hv, hΛ]
  · unfold obliqueT_RS deltaIR
    field_simp [hv, hΛ]

/-- **Universal Non-Custodial BPRS `S · Δ_IR` Oblique–Little-Hierarchy Invariant:**
`obliqueS_RS T v_EW Λ_IR * deltaIR Λ_IR v_EW = 2 π (1 - (2 T + 1) exp(-2 T))`
(`= 8 π (greenUVUV T - greenUVIR T)`), strictly independent of both `Λ_IR` and `v_EW`. -/
theorem obliqueS_RS_mul_deltaIR {T v_EW Λ_IR : ℝ} (hv : v_EW ≠ 0) (hΛ : Λ_IR ≠ 0) :
    obliqueS_RS T v_EW Λ_IR * deltaIR Λ_IR v_EW =
      2 * Real.pi * (1 - (2 * T + 1) * Real.exp (-(2 * T))) ∧
    obliqueS_RS T v_EW Λ_IR * deltaIR Λ_IR v_EW =
      8 * Real.pi * (greenUVUV T - greenUVIR T) := by
  constructor
  · rw [obliqueS_RS_eq]
    unfold deltaIR
    field_simp [hv, hΛ]
  · unfold obliqueS_RS deltaIR
    field_simp [hv, hΛ]

/-- Exact non-custodial lower bound on little-hierarchy tuning from an experimental oblique ceiling
`T ≤ T_max`. -/
theorem obliqueT_RS_le_iff_deltaIR_ge {T cWsq v_EW Λ_IR T_max : ℝ}
    (hv : 0 < v_EW) (hΛ : 0 < Λ_IR) (hTmax : 0 < T_max) :
    obliqueT_RS T cWsq v_EW Λ_IR ≤ T_max ↔
      (Real.pi / (2 * cWsq)) * T * (1 - Real.exp (-(2 * T))) / T_max ≤ deltaIR Λ_IR v_EW := by
  have hΔpos : 0 < deltaIR Λ_IR v_EW := div_pos (sq_pos_of_pos hΛ) (sq_pos_of_pos hv)
  have hinv := (obliqueT_RS_mul_deltaIR (T := T) (cWsq := cWsq) hv.ne' hΛ.ne').1
  constructor
  · intro hle
    rw [div_le_iff₀ hTmax, ← hinv]
    nlinarith
  · intro hge
    rw [div_le_iff₀ hTmax, ← hinv] at hge
    have hmul : obliqueT_RS T cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW ≤ T_max * deltaIR Λ_IR v_EW := by
      linarith
    exact le_of_mul_le_mul_right hmul hΔpos

/-- Concrete sharp non-custodial little-hierarchy certificate: for any warped throat with `T ≥ 34`
and `cWsq = 77 / 100`, clearing `obliqueT_RS ≤ 6 / 100` forces `1100 < deltaIR Λ_IR v_EW`. -/
theorem obliqueT_RS_pdg_ceiling_forces_little_hierarchy {T v_EW Λ_IR : ℝ}
    (hT : 34 ≤ T) (hv : 0 < v_EW) (hΛ : 0 < Λ_IR)
    (hbound : obliqueT_RS T (77 / 100) v_EW Λ_IR ≤ 6 / 100) :
    (1100 : ℝ) < deltaIR Λ_IR v_EW := by
  have hge := (obliqueT_RS_le_iff_deltaIR_ge hv hΛ (by norm_num : (0 : ℝ) < 6 / 100)).mp hbound
  have hTpos : 0 < T := by linarith
  have hsum_gt : (33 / 2 : ℝ) < (T / 2) * (1 - Real.exp (-(2 * T))) := by
    rw [← green_sum_identity]
    linarith [greenIR_gt_half_sub_one hTpos, greenUVIR_neg hTpos, greenUVUV_pos hTpos]
  have hpi : (3.14 : ℝ) < Real.pi := Real.pi_gt_d2
  have hrew : (Real.pi / (2 * (77 / 100))) * T * (1 - Real.exp (-(2 * T))) =
      (Real.pi / (77 / 100)) * ((T / 2) * (1 - Real.exp (-(2 * T)))) := by ring
  rw [hrew] at hge
  have hnum : (1100 : ℝ) <
      (Real.pi / (77 / 100)) * ((T / 2) * (1 - Real.exp (-(2 * T)))) / (6 / 100) := by
    have h1 : (3.14 : ℝ) / (77 / 100) * (33 / 2) <
        (Real.pi / (77 / 100)) * ((T / 2) * (1 - Real.exp (-(2 * T)))) := by
      have hdiv : (3.14 : ℝ) / (77 / 100) < Real.pi / (77 / 100) :=
        div_lt_div_of_pos_right hpi (by norm_num)
      exact mul_lt_mul'' hdiv hsum_gt (by norm_num) (by norm_num)
    have h2 : (3.14 : ℝ) / (77 / 100) * (33 / 2) / (6 / 100) <
        (Real.pi / (77 / 100)) * ((T / 2) * (1 - Real.exp (-(2 * T)))) / (6 / 100) :=
      div_lt_div_of_pos_right h1 (by norm_num)
    have h3 : (1100 : ℝ) < (3.14 : ℝ) / (77 / 100) * (33 / 2) / (6 / 100) := by norm_num
    linarith
  linarith

/-- **Part 3 Headline Theorem (Module 55, `.mathematics`):**
Exact Barbieri–Giudice fine-tuning (quadratic-scale `∂ ln M_Z² / ∂ ln α_top` convention) and the
universal non-custodial BPRS `T · Δ_IR` oblique–little-hierarchy invariant theorem:
1. Exact Barbieri–Giudice logarithmic derivative for `xiOfTop α_top = (α_top - α_gauge) / (2 β_H)`
   and exact reduction to `1 / ξ` at `α_top = 2 β_H`;
2. Exact elementary-vs-PNGB tuning improvement ratio `(Λ_IR / f_H)² (v_EW / m_h)²` and concrete
   `> 15×` improvement certificate at `f_H = Λ_IR / 2`, `v_EW = 246`, `m_h = 125`;
3. Exact scale-independent universal BPRS invariants
   `obliqueT_RS * deltaIR = (π / (2 cWsq)) * T * (1 - exp(-2 T)) = (π / cWsq) (greenIR - 2 greenUVIR + greenUVUV)`
   and
   `obliqueS_RS * deltaIR = 2 π (1 - (2 T + 1) exp(-2 T)) = 8 π (greenUVUV - greenUVIR)`;
4. Exact oblique-ceiling biconditional
   `obliqueT_RS ≤ T_max ↔ (π / (2 cWsq)) * T * (1 - exp(-2 T)) / T_max ≤ deltaIR Λ_IR v_EW` and
   concrete non-custodial PDG ceiling certificate `T ≥ 34 ∧ obliqueT_RS ≤ 6 / 100 → 1100 < deltaIR Λ_IR v_EW`. -/
theorem barbieri_giudice_tuning_and_oblique_little_hierarchy_invariant :
    (∀ βH α_gauge α_top : ℝ, 0 < βH → α_gauge < α_top →
      let xiOfTop : ℝ → ℝ := fun a => (a - α_gauge) / (2 * βH)
      HasDerivAt xiOfTop (1 / (2 * βH)) α_top ∧
      (α_top / xiOfTop α_top) * deriv xiOfTop α_top = bgSensitivityTop α_top α_gauge ∧
      (α_top = 2 * βH → bgSensitivityTop (2 * βH) α_gauge = 1 / xiOfTop (2 * βH))) ∧
    (∀ Λ_IR m_h f_H v_EW : ℝ, 0 < Λ_IR → 0 < m_h → 0 < f_H → 0 < v_EW →
      deltaElem Λ_IR m_h / deltaPNGB f_H v_EW = (Λ_IR / f_H) ^ 2 * (v_EW / m_h) ^ 2) ∧
    (∀ Λ_IR : ℝ, 0 < Λ_IR → (15 : ℝ) < deltaElem Λ_IR 125 / deltaPNGB (Λ_IR / 2) 246) ∧
    (∀ T cWsq v_EW Λ_IR : ℝ, 0 < T → 0 < cWsq → 0 < v_EW → 0 < Λ_IR →
      obliqueT_RS T cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW =
        (Real.pi / (2 * cWsq)) * T * (1 - Real.exp (-(2 * T))) ∧
      obliqueT_RS T cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW =
        (Real.pi / cWsq) * (greenIR T - 2 * greenUVIR T + greenUVUV T) ∧
      obliqueS_RS T v_EW Λ_IR * deltaIR Λ_IR v_EW =
        2 * Real.pi * (1 - (2 * T + 1) * Real.exp (-(2 * T))) ∧
      obliqueS_RS T v_EW Λ_IR * deltaIR Λ_IR v_EW =
        8 * Real.pi * (greenUVUV T - greenUVIR T)) ∧
    (∀ T cWsq v_EW Λ_IR T_max : ℝ, 0 < T → 0 < cWsq → 0 < v_EW → 0 < Λ_IR → 0 < T_max →
      (obliqueT_RS T cWsq v_EW Λ_IR ≤ T_max ↔
        (Real.pi / (2 * cWsq)) * T * (1 - Real.exp (-(2 * T))) / T_max ≤ deltaIR Λ_IR v_EW)) ∧
    (∀ T v_EW Λ_IR : ℝ, 34 ≤ T → 0 < v_EW → 0 < Λ_IR →
      obliqueT_RS T (77 / 100) v_EW Λ_IR ≤ 6 / 100 → (1100 : ℝ) < deltaIR Λ_IR v_EW) :=
  ⟨fun _ _ _ hβ hgt => bg_xiOfTop_deriv_and_sensitivity hβ hgt,
   fun _ _ _ _ hΛ hm hf hv => deltaElem_div_deltaPNGB hΛ hm hf hv,
   fun _ hΛ => deltaElem_div_deltaPNGB_half_witness hΛ,
   fun _ _ _ _ _ _ hv hΛ =>
     let hT := obliqueT_RS_mul_deltaIR hv.ne' hΛ.ne'
     let hS := obliqueS_RS_mul_deltaIR hv.ne' hΛ.ne'
     ⟨hT.1, hT.2, hS.1, hS.2⟩,
   fun _ _ _ _ _ _ _ hv hΛ hTmax => obliqueT_RS_le_iff_deltaIR_ge hv hΛ hTmax,
   fun _ _ _ hT hv hΛ hbound => obliqueT_RS_pdg_ceiling_forces_little_hierarchy hT hv hΛ hbound⟩

end BarbieriGiudiceAndObliqueInvariant

/-! ## Part 4 — Rooted `Spine.clr` & `Coherence Capital` Electroweak–Oblique Bridge -/

section ClrElectroweakObliqueBridge

/-- Exact strict monotonicity of the universal BPRS oblique profile
`T ↦ (T / 2) * (1 - exp(-2 T))` on `(0, ∞)` as the product of two positive strictly increasing
functions. -/
theorem greenSum_strictMonoOn :
    StrictMonoOn (fun T : ℝ => (T / 2) * (1 - Real.exp (-(2 * T)))) (Set.Ioi 0) := by
  intro T₁ hT₁ T₂ hT₂ hlt
  rw [Set.mem_Ioi] at hT₁ hT₂
  have h1 : T₁ / 2 < T₂ / 2 := by linarith
  have h2 : 1 - Real.exp (-(2 * T₁)) < 1 - Real.exp (-(2 * T₂)) := by
    have : Real.exp (-(2 * T₂)) < Real.exp (-(2 * T₁)) := Real.exp_lt_exp.mpr (by linarith)
    linarith
  have hpos1 : 0 ≤ T₁ / 2 := by linarith
  have hpos2 : 0 ≤ 1 - Real.exp (-(2 * T₁)) := by
    have : Real.exp (-(2 * T₁)) < 1 := Real.exp_lt_one_iff.mpr (by linarith)
    linarith
  exact mul_lt_mul'' h1 h2 hpos1 hpos2

lemma kL_GW_strictMono_UV {ε K_IR K_UV₁ K_UV₂ : ℝ}
    (hε : 0 < ε) (hIR : 0 < K_IR) (h1 : K_IR < K_UV₁) (h12 : K_UV₁ < K_UV₂) :
    0 < kL_GW ε K_UV₁ K_IR ∧ kL_GW ε K_UV₁ K_IR < kL_GW ε K_UV₂ K_IR := by
  have hpos1 : 0 < kL_GW ε K_UV₁ K_IR := by
    unfold kL_GW
    exact mul_pos (one_div_pos.mpr hε) (Real.log_pos ((one_lt_div hIR).mpr h1))
  have hlt : kL_GW ε K_UV₁ K_IR < kL_GW ε K_UV₂ K_IR := by
    unfold kL_GW
    apply mul_lt_mul_of_pos_left _ (one_div_pos.mpr hε)
    exact Real.log_lt_log (div_pos (lt_trans hIR h1) hIR) (div_lt_div_of_pos_right h12 hIR)
  exact ⟨hpos1, hlt⟩

/-- **Part 4 Headline Theorem (Module 55, `.rooted` via `Foundation.Rung0.{capital, gS1_strictAnti,
Spine.clr}`, `Foundation.Bessel.R0`, Mod 47, Mod 48 & Mod 53):**
1. **Subcritical Melt Collapse (`0 < r ≤ 4`):** `clr η (1 / r) 0 K < 0` for all `K > 0`, unique
   non-negative equilibrium `K = 0` (`capital (R0 0) 0 = 0`), and `V_GW_lead c ε 0 0 u = 0`
   (melted vacuum produces no warped throat, no IR brane, and no electroweak sector);
2. **Strict Monotonicity of the Universal BPRS Oblique Profile:**
   `StrictMonoOn (fun T => (T / 2) * (1 - exp(-2 T))) (Set.Ioi 0)`;
3. **Exact `Spine.clr` Universal BPRS `T · Δ_IR` Law:** for any `ε > 0`, `0 < K_IR < K_UV`,
   `cWsq > 0`, `v_EW > 0`, `Λ_IR > 0`,
   `obliqueT_RS (kL_GW ε K_UV K_IR) cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW = (π / (2 cWsq)) * kL_GW ε K_UV K_IR * (1 - exp(-2 kL_GW ε K_UV K_IR))`;
4. **UV Coherence Ascent (`4 < r_IR < r_UV₁ < r_UV₂`):** for ANY `η > 0`,
   `4 < r_IR < r_UV₁ < r_UV₂`, `ε > 0`, `cWsq > 0`, `v_EW > 0`, `Λ_IR > 0`, unique strictly ordered
   positive supercritical `Spine.clr` equilibria `0 < K_IR < K_UV₁ < K_UV₂` (with full uniqueness
   clauses, `F_Bessel = capital`, and positive `Coherence Capital`) strictly increase both `kL_GW`
   and the universal BPRS `T · Δ_IR` oblique–little-hierarchy invariant;
5. **Explicit Joint `O(1)` `Spine.clr` Witness (`K_UV = 10 * K_IR`, `ε = ε_half`):** for ANY
   `K_IR > 0, η > 0`, ONE single `O(1)` supercritical `Spine.clr` pair (`4 < r_IR < r_UV`,
   `K_UV = 10 * K_IR`, `m / k = 1 / 2`) simultaneously certifies:
   - `35 < kL_GW ε_half K_UV K_IR < 38` and `exp(-38) < u_GW ε_half K_UV K_IR < exp(-35)`,
   - universal non-custodial BPRS oblique–tuning invariant strictly inside `(70, 78)` for all
     `v > 0, Λ > 0`,
   - AND at Witness B (`Λ_IR = 2227 / 100`, `v_EW = 24622 / 100000`):
     `obliqueS_RS < 1 / 1000` AND `obliqueT_RS < 1 / 100`. -/
theorem clr_coherence_electroweak_oblique_bridge :
    (∀ η r c ε u : ℝ, 0 < η → 0 < r → r ≤ 4 →
      (∀ K : ℝ, 0 < K → clr η (1 / r) 0 K < 0) ∧
      (∀ K : ℝ, 0 ≤ K → (clr η (1 / r) 0 K = 0 ↔ K = 0)) ∧
      capital (Foundation.Bessel.R0 0) 0 = 0 ∧
      V_GW_lead c ε 0 0 u = 0) ∧
    StrictMonoOn (fun T : ℝ => (T / 2) * (1 - Real.exp (-(2 * T)))) (Set.Ioi 0) ∧
    (∀ ε K_IR K_UV cWsq v_EW Λ_IR : ℝ,
      0 < ε → 0 < K_IR → K_IR < K_UV → 0 < cWsq → 0 < v_EW → 0 < Λ_IR →
      obliqueT_RS (kL_GW ε K_UV K_IR) cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW =
        (Real.pi / (2 * cWsq)) * kL_GW ε K_UV K_IR *
          (1 - Real.exp (-(2 * kL_GW ε K_UV K_IR)))) ∧
    (∀ η r_IR r_UV₁ r_UV₂ ε cWsq v_EW Λ_IR : ℝ,
      0 < η → 4 < r_IR → r_IR < r_UV₁ → r_UV₁ < r_UV₂ →
      0 < ε → 0 < cWsq → 0 < v_EW → 0 < Λ_IR →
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
        kL_GW ε K_UV₁ K_IR < kL_GW ε K_UV₂ K_IR ∧
        obliqueT_RS (kL_GW ε K_UV₁ K_IR) cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW <
          obliqueT_RS (kL_GW ε K_UV₂ K_IR) cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW) ∧
    (∀ K_IR η : ℝ, 0 < K_IR → 0 < η →
      let K_UV : ℝ := 10 * K_IR
      let r_IR : ℝ := 2 * K_IR / Foundation.Bessel.R0 K_IR
      let r_UV : ℝ := 2 * K_UV / Foundation.Bessel.R0 K_UV
      4 < r_IR ∧ r_IR < r_UV ∧
      clr η (1 / r_IR) 0 K_IR = 0 ∧ clr η (1 / r_UV) 0 K_UV = 0 ∧
      0 < capital (Foundation.Bessel.R0 K_IR) K_IR ∧
      0 < capital (Foundation.Bessel.R0 K_UV) K_UV ∧
      (35 : ℝ) < kL_GW ε_half K_UV K_IR ∧ kL_GW ε_half K_UV K_IR < 38 ∧
      Real.exp (-38) < u_GW ε_half K_UV K_IR ∧ u_GW ε_half K_UV K_IR < Real.exp (-35) ∧
      (∀ v Λ : ℝ, 0 < v → 0 < Λ →
        (70 : ℝ) < obliqueT_RS (kL_GW ε_half K_UV K_IR) (77 / 100) v Λ * deltaIR Λ v ∧
        obliqueT_RS (kL_GW ε_half K_UV K_IR) (77 / 100) v Λ * deltaIR Λ v < 78) ∧
      obliqueS_RS (kL_GW ε_half K_UV K_IR) (24622 / 100000) (2227 / 100) < 1 / 1000 ∧
      obliqueT_RS (kL_GW ε_half K_UV K_IR) (77 / 100) (24622 / 100000) (2227 / 100) < 1 / 100) := by
  refine ⟨clr_coherence_boundary_goldberger_wise_hierarchy.1,
    greenSum_strictMonoOn,
    fun _ _ _ _ _ _ _ _ _ _ hv hΛ => (obliqueT_RS_mul_deltaIR hv.ne' hΛ.ne').1,
    ?_, ?_⟩
  · intro η r_IR r_UV₁ r_UV₂ ε cWsq v_EW Λ_IR hη hIR h1 h12 hε hcW hv hΛ
    obtain ⟨K_IR, K_UV₁, hKIR_pos, hK1, _, _, hclr_IR, hclr_UV₁, huniq_IR, huniq_UV₁,
      hF_IR, hF_UV₁, hcap_IR, hcap_UV₁⟩ :=
      clr_supercritical_ordered_pair_exists hη hIR h1
    obtain ⟨K_UV₁', K_UV₂, hKUV1'_pos, hK12', _, _, hclr_UV₁', hclr_UV₂, _, huniq_UV₂,
      _, hF_UV₂, _, hcap_UV₂⟩ :=
      clr_supercritical_ordered_pair_exists hη (lt_trans hIR h1) h12
    have hKUV1_eq : K_UV₁' = K_UV₁ := huniq_UV₁ K_UV₁' hKUV1'_pos hclr_UV₁'
    rw [hKUV1_eq] at hK12'
    obtain ⟨hT1_pos, hTlt⟩ := kL_GW_strictMono_UV hε hKIR_pos hK1 hK12'
    have hinv_lt :
        obliqueT_RS (kL_GW ε K_UV₁ K_IR) cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW <
          obliqueT_RS (kL_GW ε K_UV₂ K_IR) cWsq v_EW Λ_IR * deltaIR Λ_IR v_EW := by
      rw [(obliqueT_RS_mul_deltaIR hv.ne' hΛ.ne').1,
        (obliqueT_RS_mul_deltaIR hv.ne' hΛ.ne').1]
      have hrew1 : (Real.pi / (2 * cWsq)) * kL_GW ε K_UV₁ K_IR *
            (1 - Real.exp (-(2 * kL_GW ε K_UV₁ K_IR))) =
          (Real.pi / cWsq) * ((kL_GW ε K_UV₁ K_IR / 2) *
            (1 - Real.exp (-(2 * kL_GW ε K_UV₁ K_IR)))) := by ring
      have hrew2 : (Real.pi / (2 * cWsq)) * kL_GW ε K_UV₂ K_IR *
            (1 - Real.exp (-(2 * kL_GW ε K_UV₂ K_IR))) =
          (Real.pi / cWsq) * ((kL_GW ε K_UV₂ K_IR / 2) *
            (1 - Real.exp (-(2 * kL_GW ε K_UV₂ K_IR)))) := by ring
      rw [hrew1, hrew2]
      exact mul_lt_mul_of_pos_left
        (greenSum_strictMonoOn hT1_pos (lt_trans hT1_pos hTlt) hTlt)
        (div_pos Real.pi_pos hcW)
    exact ⟨K_IR, K_UV₁, K_UV₂, hKIR_pos, hK1, hK12', hclr_IR, hclr_UV₁, hclr_UV₂,
      huniq_IR, huniq_UV₁, huniq_UV₂,
      hF_IR, hF_UV₁, hF_UV₂, hcap_IR, hcap_UV₁, hcap_UV₂, hTlt, hinv_lt⟩
  · intro K_IR η hKIR hη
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
    have hcap_IR : 0 < capital (Foundation.Bessel.R0 K_IR) K_IR := by
      obtain ⟨K', hK'_pos, _, hclr', _, _, _, hcap'⟩ :=
        clr_supercritical_positive_capital hη hr_IR_gt4
      have hratio1 := (clr_eq_zero_iff_R0_div hη hK'_pos).mp hclr'
      have hratio2 := (clr_eq_zero_iff_R0_div hη hKIR).mp hclr_IR
      have heq : K' = K_IR := gS1_strictAnti.injOn hK'_pos hKIR (hratio1.trans hratio2.symm)
      simpa [heq] using hcap'
    have hcap_UV : 0 < capital (Foundation.Bessel.R0 K_UV) K_UV := by
      obtain ⟨K', hK'_pos, _, hclr', _, _, _, hcap'⟩ :=
        clr_supercritical_positive_capital hη (lt_trans hr_IR_gt4 hr_ord)
      have hratio1 := (clr_eq_zero_iff_R0_div hη hK'_pos).mp hclr'
      have hratio2 := (clr_eq_zero_iff_R0_div hη hKUV_pos).mp hclr_UV
      have heq : K' = K_UV := gS1_strictAnti.injOn hK'_pos hKUV_pos (hratio1.trans hratio2.symm)
      simpa [heq] using hcap'
    have hkL_lo : (35 : ℝ) < kL_GW ε_half K_UV K_IR := h53.2.2.2.2.1
    have hkL_hi : kL_GW ε_half K_UV K_IR < 38 := h53.2.2.2.2.2.1
    have hu_eq : u_GW ε_half K_UV K_IR = Real.exp (-(kL_GW ε_half K_UV K_IR)) :=
      (exp_neg_kL_GW hKIR hKUV_pos).symm
    have hu_lo : Real.exp (-38) < u_GW ε_half K_UV K_IR := by
      rw [hu_eq]
      exact Real.exp_lt_exp.mpr (by linarith)
    have hu_hi : u_GW ε_half K_UV K_IR < Real.exp (-35) := by
      rw [hu_eq]
      exact Real.exp_lt_exp.mpr (by linarith)
    have hinv_band : ∀ v Λ : ℝ, 0 < v → 0 < Λ →
        (70 : ℝ) < obliqueT_RS (kL_GW ε_half K_UV K_IR) (77 / 100) v Λ * deltaIR Λ v ∧
        obliqueT_RS (kL_GW ε_half K_UV K_IR) (77 / 100) v Λ * deltaIR Λ v < 78 := by
      intro v Λ hv hΛ
      rw [(obliqueT_RS_mul_deltaIR hv.ne' hΛ.ne').1]
      set T := kL_GW ε_half K_UV K_IR
      have hTpos : 0 < T := by linarith
      have hexp_pos : 0 < Real.exp (-(2 * T)) := Real.exp_pos _
      have hexp_lt : Real.exp (-(2 * T)) < 1 / 71 := by
        have hgt : (71 : ℝ) < Real.exp (2 * T) := by
          have := Real.add_one_lt_exp (by linarith : 2 * T ≠ 0)
          linarith
        have hm := mul_lt_mul_of_pos_right hgt hexp_pos
        have hmul : Real.exp (2 * T) * Real.exp (-(2 * T)) = 1 := by
          rw [← Real.exp_add]
          simp
        linarith
      have hsum_lo : (1225 / 71 : ℝ) < (T / 2) * (1 - Real.exp (-(2 * T))) := by
        have h1 : (35 / 2 : ℝ) < T / 2 := by linarith
        have h2 : (70 / 71 : ℝ) < 1 - Real.exp (-(2 * T)) := by linarith
        have hm := mul_lt_mul'' h1 h2 (by norm_num) (by norm_num)
        linarith
      have hsum_hi : (T / 2) * (1 - Real.exp (-(2 * T))) < 19 := by
        have h1 : T / 2 < 19 := by linarith
        have h2 : 1 - Real.exp (-(2 * T)) < 1 := by linarith
        have hm := mul_lt_mul'' h1 h2 (by linarith) (by linarith)
        linarith
      have hrew : (Real.pi / (2 * (77 / 100))) * T * (1 - Real.exp (-(2 * T))) =
          (Real.pi / (77 / 100)) * ((T / 2) * (1 - Real.exp (-(2 * T)))) := by ring
      rw [hrew]
      have hpi_lo : (3.14 : ℝ) < Real.pi := Real.pi_gt_d2
      have hpi_hi : Real.pi < (3.15 : ℝ) := Real.pi_lt_d2
      constructor
      · have h1 : (3.14 : ℝ) / (77 / 100) * (1225 / 71) <
            (Real.pi / (77 / 100)) * ((T / 2) * (1 - Real.exp (-(2 * T)))) := by
          have hdiv : (3.14 : ℝ) / (77 / 100) < Real.pi / (77 / 100) :=
            div_lt_div_of_pos_right hpi_lo (by norm_num)
          exact mul_lt_mul'' hdiv hsum_lo (by norm_num) (by norm_num)
        have h2 : (70 : ℝ) < (3.14 : ℝ) / (77 / 100) * (1225 / 71) := by norm_num
        linarith
      · have h1 : (Real.pi / (77 / 100)) * ((T / 2) * (1 - Real.exp (-(2 * T)))) <
            (3.15 : ℝ) / (77 / 100) * 19 := by
          have hdiv : Real.pi / (77 / 100) < (3.15 : ℝ) / (77 / 100) :=
            div_lt_div_of_pos_right hpi_hi (by norm_num)
          exact mul_lt_mul'' hdiv hsum_hi (div_nonneg Real.pi_pos.le (by norm_num))
            (by nlinarith)
        have h2 : (3.15 : ℝ) / (77 / 100) * 19 < 78 := by norm_num
        linarith
    have hwit := oblique_witness_b_vs_naive_certificate
      (by linarith : (34 : ℝ) ≤ kL_GW ε_half K_UV K_IR) hkL_hi.le
    exact ⟨hr_IR_gt4, hr_ord, hclr_IR, hclr_UV, hcap_IR, hcap_UV,
      hkL_lo, hkL_hi, hu_lo, hu_hi, hinv_band, hwit.2.1, hwit.2.2.1⟩

end ClrElectroweakObliqueBridge

/-! ## Registered Rung-2 `NodeMeta` Entries (4 Parts) -/

section RegisteredNodes

def node_warped_ads5_gauge_greens_functions_and_oblique_bounds : NodeMeta :=
  { decl := ``warped_ads5_gauge_greens_functions_and_oblique_bounds,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 5D warped AdS₅ Neumann bulk-gauge Sturm–Liouville Green's functions greenIR T = T/2 - 1/2 + (1 - exp(-2 T))/(4 T), greenUVIR T = -1/4 + (1 - exp(-2 T))/(4 T) - (1/4) exp(-2 T), greenUVUV T = (1 - exp(-2 T))/(4 T) - ((T + 1)/2) exp(-2 T) (under dimensionless KK normalization (1/L) ∫₀ᴸ f_n(y) f_m(y) dy = δ_{nm}, f_0 = 1, x_n = m_n / Λ_IR, normalized by T e^{-2 T} so they equal ∑_{n ≥ 1} f_n(y) f_n(y') / x_n² at y, y' ∈ {0, L}; BPRS W = Y = (m_W² / Λ_IR²) greenUVUV T); exact universal BPRS non-custodial RS1 oblique parameters obliqueS_RS T v_EW Λ_IR = (8 π v_EW² / Λ_IR²)(greenUVUV T - greenUVIR T) and obliqueT_RS T cWsq v_EW Λ_IR = (π v_EW² / (cWsq Λ_IR²))(greenIR T - 2 greenUVIR T + greenUVUV T), alongside LEP1 obliqueS_LEP1 = (8 π v_EW² / Λ_IR²)(-greenUVIR T) and flat-fermion obliqueT_flat = (π v_EW² / (cWsq Λ_IR²)) greenIR T",
      "SCOPE: proves from first principles via HasDerivAt and FTC the exact integral representations of greenIR T, greenUVIR T, and greenUVUV T for all T > 0, exact identities greenIR - 2 greenUVIR + greenUVUV = (T/2)(1 - exp(-2 T)) and greenUVUV - greenUVIR = (1/4)(1 - (2 T + 1) exp(-2 T)), strict signs and sharp bounds (0 < greenIR T, (T - 1)/2 < greenIR T, 1 ≤ T → greenIR T < T/2, -1/4 < greenUVIR T < 0, 0 < greenUVUV T), exact BPRS closed forms, strict positivity, sharp upper bounds for ALL T > 0 (obliqueS_RS < 2 π v_EW² / Λ_IR², obliqueT_RS < π T v_EW² / (2 cWsq Λ_IR²)), strict comparison inequalities obliqueS_LEP1 < obliqueS_RS and obliqueT_flat < obliqueT_RS, exact (Λ₂ / Λ₁)² scaling, and concrete Witness-B vs Naive-RS oblique survival certificate at cWsq = 77/100, v_EW = 24622/100000 for all T ∈ [34, 38] (naive Λ_IR = 122/100 gives T > 2; Witness B Λ_IR = 2227/100 gives S < 1/1000, T < 1/100, and exact ratio (2227/122)² > 333). HARD BOUNDARY: classical tree-level 5D AdS₅ Neumann bulk-gauge Sturm–Liouville Green's functions (under (1/L) ∫₀ᴸ f_n f_m dy = δ_{nm}, f_0 = 1, x_n = m_n / Λ_IR) with an IR-localized Higgs (y = L) and UV-localized light fermions (y = 0) in the non-custodial SU(2)_L × U(1)_Y bulk setup (universal BPRS (Ŝ, T̂, W, Y) pairing, with W = Y = (m_W² / Λ_IR²) greenUVUV T) only; does NOT include custodial SU(2)_R protection, brane kinetic terms, bulk Higgs delocalization, or 1-loop oblique corrections"
    ],
    title := "PART 1 (MOD 55) — FIRST-PRINCIPLES 5D WARPED AdS₅ BULK GAUGE STURM–LIOUVILLE GREEN'S FUNCTIONS & EXACT UNIVERSAL BPRS NON-CUSTODIAL (S, T) OBLIQUE BOUNDS: proves exact FTC integrals, sum/difference identities, BPRS closed forms and sharp bounds for all T > 0, obliqueS_LEP1 < obliqueS_RS & obliqueT_flat < obliqueT_RS comparisons, exact 1/Λ_IR² scaling, and Witness-B survival (S < 1/1000, T < 1/100, ratio > 333 vs naive T > 2)",
    paper := "Foundation/Rung2_Matter_3D/ElectroweakPrecisionHiggsPngbAndLittleHierarchy.lean (Module 55, Part 1)" }

def node_pngb_higgs_potential_ewsb_mass_and_coupling_shifts : NodeMeta :=
  { decl := ``pngb_higgs_potential_ewsb_mass_and_coupling_shifts,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: minimal two-harmonic warped Gauge–Higgs / composite-Higgs PNGB potential pngbPotential αH βH θ = -αH sin² θ + βH sin⁴ θ, vacuum misalignment parameter misalignmentXi αH βH = αH / (2 βH) with electroweak VEV v_EW = f_H sin θ₀ = f_H √ξ (f_H² ξ = v_EW², identifying m_h² = (1/f_H²) V''(θ₀) = 8 (β_H / f_H⁴)(f_H² ξ)(1 - ξ)), and universal tree-level Higgs-to-vector-boson coupling modifier kappaV ξ = √(1 - ξ)",
      "SCOPE: proves via HasDerivAt the exact 1st derivative 2 sin θ cos θ (2 βH sin² θ - αH) and exact 2nd derivative 8 βH ξ (1 - ξ) at any vacuum θ₀ with sin² θ₀ = ξ (βH ≠ 0), exact EWSB phase-transition dichotomy for βH > 0 (unbroken αH ≤ 0: V ≥ 0, V(0) = 0; broken 0 < αH < 2 βH: ξ ∈ (0, 1), existence of θ₀ ∈ (0, π/2) with sin² θ₀ = ξ, exact completing-the-square global minimum V(θ) - (-αH²/(4 βH)) = βH (sin² θ - ξ)² ≥ 0, V(θ₀) < 0, deriv V θ₀ = 0, and exact physical Higgs mass-squared (1/fH²)(8 βH ξ (1 - ξ)) = 8 (βH/fH⁴)(fH² ξ)(1 - ξ) > 0 under v_EW = f_H sin θ₀ = f_H √ξ), exact universal coupling deviation identities for ξ ∈ (0, 1) (0 < κ_V < 1, 1 - κ_V = ξ/(1 + κ_V), ξ/2 < 1 - κ_V < ξ), and conservative coupling benchmark 0 < ξ ≤ 1/400 → 1 - κ_V < 1/400 (f_H ≥ 20 v_EW ≈ 4.92 TeV, amply satisfied by Witness B which at f_H = Λ_IR/2 ≈ 11.1 TeV has f_H ≈ 45 v_EW, ξ ≈ 1/2045 ≪ 1/400). HARD BOUNDARY: minimal two-harmonic PNGB potential (with v_EW = f_H sin θ₀ = f_H √ξ, f_H² ξ = v_EW²) and tree-level universal gauge-boson coupling shift κ_V = √(1 - ξ) for fixed real parameters (αH, βH, fH) only; does NOT compute 1-loop Coleman–Weinberg integrals from top-partner/KK spectra or fermion Yukawa shifts κ_f"
    ],
    title := "PART 2 (MOD 55) — EXACT WARPED PNGB HIGGS POTENTIAL, SPONTANEOUS EWSB MISALIGNMENT, PHYSICAL HIGGS MASS m_h & COUPLING SHIFTS κ_V = √(1 - ξ): proves exact 1st/2nd derivatives, unbroken/broken EWSB dichotomy, completing-the-square global minimum, physical mass-squared under v_EW = f_H √ξ, sharp envelope ξ/2 < 1 - κ_V < ξ, and conservative benchmark 1 - κ_V < 1/400",
    paper := "Foundation/Rung2_Matter_3D/ElectroweakPrecisionHiggsPngbAndLittleHierarchy.lean (Module 55, Part 2)" }

def node_barbieri_giudice_tuning_and_oblique_little_hierarchy_invariant : NodeMeta :=
  { decl := ``barbieri_giudice_tuning_and_oblique_little_hierarchy_invariant,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: little-hierarchy tuning ratios deltaIR Λ_IR v_EW = Λ_IR² / v_EW², deltaElem Λ_IR m_h = Λ_IR² / m_h², deltaPNGB f_H v_EW = f_H² / v_EW², Barbieri–Giudice top-sector sensitivity bgSensitivityTop α_top α_gauge = α_top / (α_top - α_gauge) under the original Barbieri–Giudice (1988) quadratic-scale convention ∂ ln M_Z² / ∂ ln α_top = ∂ ln v_EW² / ∂ ln α_top = ∂ ln ξ / ∂ ln α_top at fixed (f_H, g, g') (differing by a factor of 2 from linear-scale ∂ ln M_Z / ∂ ln p), and Part 1 universal BPRS non-custodial oblique parameters obliqueS_RS, obliqueT_RS",
      "SCOPE: proves via HasDerivAt the exact Barbieri–Giudice logarithmic derivative for xiOfTop α_top = (α_top - α_gauge)/(2 βH) and its exact reduction to 1/ξ at α_top = 2 βH, exact elementary-vs-PNGB tuning improvement ratio deltaElem / deltaPNGB = (Λ_IR / f_H)² (v_EW / m_h)² with > 15× witness at f_H = Λ_IR/2, v_EW = 246, m_h = 125, exact scale-independent universal BPRS invariants obliqueT_RS * deltaIR = (π / (2 cWsq)) T (1 - exp(-2 T)) = (π / cWsq)(greenIR - 2 greenUVIR + greenUVUV) and obliqueS_RS * deltaIR = 2 π (1 - (2 T + 1) exp(-2 T)) = 8 π (greenUVUV - greenUVIR), exact ceiling biconditional obliqueT_RS ≤ T_max ↔ (π / (2 cWsq)) T (1 - exp(-2 T)) / T_max ≤ deltaIR, and concrete sharp certificate T ≥ 34 ∧ obliqueT_RS ≤ 6/100 → 1100 < deltaIR Λ_IR v_EW. HARD BOUNDARY: algebraic Barbieri–Giudice sensitivity (quadratic-scale ∂ ln M_Z² / ∂ ln α_top convention at fixed (f_H, g, g'), differing by a factor of 2 from linear-scale ∂ ln M_Z / ∂ ln p) of minimal two-parameter misalignment ξ = (α_top - α_gauge)/(2 βH), tree-level quadratic tuning proxies, and non-custodial tree-level BPRS T · Δ_IR / S · Δ_IR invariants only; does NOT include double-tuning from βH, custodial SU(2)_R relaxation of T, or radiative RG tuning measures"
    ],
    title := "PART 3 (MOD 55) — BARBIERI–GIUDICE TUNING & UNIVERSAL NON-CUSTODIAL BPRS T · Δ_IR OBLIQUE–LITTLE-HIERARCHY INVARIANT: proves exact BG logarithmic derivative, > 15× PNGB-vs-elementary tuning improvement, exact scale-independent BPRS T · Δ_IR and S · Δ_IR invariants, and non-custodial PDG ceiling certificate forcing Δ_IR > 1100",
    paper := "Foundation/Rung2_Matter_3D/ElectroweakPrecisionHiggsPngbAndLittleHierarchy.lean (Module 55, Part 3)" }

def node_clr_coherence_electroweak_oblique_bridge : NodeMeta :=
  { decl := ``clr_coherence_electroweak_oblique_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.{capital, gS1_strictAnti, Spine.clr}, Foundation.Bessel.R0, Mod47.F_Bessel, Mod48.clr_supercritical_positive_capital, Mod53.{V_GW_lead, u_GW, kL_GW, ε_half, exp_neg_kL_GW, clr_eq_zero_iff_R0_div, clr_supercritical_ordered_pair_exists, clr_coherence_boundary_goldberger_wise_hierarchy}, Part 1 {obliqueS_RS, obliqueT_RS, oblique_witness_b_vs_naive_certificate}, and Part 3 {deltaIR, obliqueT_RS_mul_deltaIR}",
      "MODEL: Rung-0 Spine.clr subcritical/supercritical boundary couplings (K_UV, K_IR) with Coherence Capital capital (R0 K) K = F_Bessel K chained through Mod 53's Goldberger–Wise throat thickness kL_GW ε K_UV K_IR into Part 1's universal BPRS oblique parameters (obliqueS_RS, obliqueT_RS) and Part 3's universal T · Δ_IR invariant",
      "SCOPE: proves subcritical melt collapse (0 < r ≤ 4 ⟹ unique K = 0, capital = 0, V_GW_lead = 0), strict monotonicity StrictMonoOn (fun T => (T/2)(1 - exp(-2 T))) (Set.Ioi 0), exact Spine.clr universal BPRS T · Δ_IR law obliqueT_RS (kL_GW) * deltaIR = (π / (2 cWsq)) kL_GW (1 - exp(-2 kL_GW)), strict amplification of kL_GW and the universal T · Δ_IR invariant under UV coherence ascent 4 < r_IR < r_UV₁ < r_UV₂ (with explicit equilibrium uniqueness and positive Coherence Capital), and explicit joint O(1) Spine.clr witness (K_UV = 10 K_IR, ε = ε_half) simultaneously certifying 35 < kL_GW < 38, u_GW ∈ (exp(-38), exp(-35)), universal BPRS invariant strictly inside (70, 78) for all v, Λ > 0, and Witness-B non-custodial survival obliqueS_RS < 1/1000 ∧ obliqueT_RS < 1/100. HARD BOUNDARY: chains supercritical Spine.clr boundary equilibria through Mod 53's classical Goldberger–Wise thickness kL_GW into Part 1's non-custodial BPRS oblique functions and Part 3's T · Δ_IR invariant only; does NOT dynamically derive ε, AdS₅ curvature scale k, Λ_IR, cWsq, or UV/IR coherence resources (r_UV, r_IR) from Rung-0 microscopic dynamics"
    ],
    title := "PART 4 (MOD 55) — ROOTED SPINE.CLR & COHERENCE CAPITAL ELECTROWEAK–OBLIQUE BRIDGE (ROOTED): proves subcritical melt collapse, StrictMonoOn (T/2)(1 - exp(-2 T)), exact Spine.clr BPRS T · Δ_IR law, strict oblique-invariant growth with equilibrium uniqueness under UV coherence ascent, and joint O(1) K_UV = 10 K_IR witness certifying 10⁻¹⁶ warp, T · Δ_IR ∈ (70, 78), and Witness-B S < 1/1000, T < 1/100",
    paper := "Foundation/Rung2_Matter_3D/ElectroweakPrecisionHiggsPngbAndLittleHierarchy.lean (Module 55, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.ElectroweakPrecisionHiggsPngbAndLittleHierarchy
