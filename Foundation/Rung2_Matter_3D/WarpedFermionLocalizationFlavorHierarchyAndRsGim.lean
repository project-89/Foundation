/-
Rung 2 (matter / 3D) — 5D WARPED AdS₅ BULK FERMION ZERO-MODE LOCALIZATION & FLAVOR HIERARCHY,
EXACT 3×3 CKM UNITARITY & JARLSKOG CP INVARIANT, WARPED RS-GIM FCNC CANCELLATION & WITNESS-B
SCALING, AND ROOTED `Spine.clr` / `COHERENCE CAPITAL` FLAVOR-HIERARCHY BRIDGE (Module 54).

Formalizes four substantive, non-tautological pillars of warped 5D fermion localization, flavor
hierarchies, CKM CP violation, RS-GIM FCNC suppression, and the Rung-0 `Spine.clr` /
`Coherence Capital` bridge extending Module 53's Goldberger–Wise throat:

1. **Part 1 — First-Principles 5D Warped `AdS₅` Bulk Fermion Zero-Mode ODE, Exact FTC Canonical
   Normalization & Universal IR-Brane Profile `fIRSq c T` (`root := .mathematics`):**
   - Bulk zero-mode profile `warpedZeroMode k c y := Real.exp ((2 - c) * k * y)` and universal
     canonical IR-brane squared profile
     `fIRSq c T := if c = 1 / 2 then 1 / T else (1 - 2 * c) / (1 - Real.exp (-(1 - 2 * c) * T))`
     with amplitude `fIR c T := Real.sqrt (fIRSq c T)` (`(fIR c T) ^ 2 = fIRSq c T` for `T > 0`).
     Convention: the IR-brane weight `e^{-3 k L}` combines `√(-g_IR) = e^{-4 k L}` with canonical
     IR-brane Higgs rescaling `H_0 = e^{+k L} H`, yielding 4D Yukawa coupling
     `y_f = Y_* f_IR(c_L, T) f_IR(c_R, T)` under the standard chirality sign convention
     `c_L = +m_L / k`, `c_R = -m_R / k`;
   - `warped_ads5_fermion_zero_mode_and_flavor_hierarchy` proves from first principles:
     1. Exact 5D warped Dirac zero-mode ODE via `HasDerivAt`:
        `HasDerivAt (warpedZeroMode k c) ((2 - c) * k * warpedZeroMode k c y) y` for ALL `k c y : ℝ`;
     2. Exact FTC canonical normalization integral for ALL `k > 0, L > 0`:
        - for `c ≠ 1 / 2`:
          `∫ y in (0 : ℝ)..L, Real.exp (-(3 * k * y)) * (warpedZeroMode k c y) ^ 2 = (Real.exp ((1 - 2 * c) * k * L) - 1) / ((1 - 2 * c) * k)`,
        - for `c = 1 / 2`:
          `∫ y in (0 : ℝ)..L, Real.exp (-(3 * k * y)) * (warpedZeroMode k (1 / 2) y) ^ 2 = L`,
        - and for ALL `c : ℝ, k > 0, L > 0`, the exact canonical normalization bridge
          `(Real.exp (-(3 * k * L)) * (warpedZeroMode k c L) ^ 2) / (k * ∫ y in (0 : ℝ)..L, Real.exp (-(3 * k * y)) * (warpedZeroMode k c y) ^ 2) = fIRSq c (k * L)`;
     3. Exact universal properties of `fIRSq c T` for ALL `T > 0`:
        - strict positivity `0 < fIRSq c T`, `0 < fIR c T`, and `(fIR c T) ^ 2 = fIRSq c T` for ALL `c : ℝ`;
        - exact continuity across the conformal point `c = 1 / 2`:
          `Filter.Tendsto (fun c => fIRSq c T) (nhds (1 / 2)) (nhds (1 / T))`;
        - exact UV–IR reflection identity:
          `fIRSq (1 - c) T = Real.exp (-(1 - 2 * c) * T) * fIRSq c T` for ALL `c : ℝ`;
        - strict antitonicity in bulk mass parameter `c`:
          `∀ c₁ c₂ : ℝ, c₁ < c₂ → fIRSq c₂ T < fIRSq c₁ T`;
        - exact sharp localization bounds:
          - IR-localized (`c < 1 / 2`): `1 - 2 * c < fIRSq c T`,
          - UV-localized (`c > 1 / 2`):
            `fIRSq c T = (2 * c - 1) / (Real.exp ((2 * c - 1) * T) - 1)`,
            `(2 * c - 1) * Real.exp (-((2 * c - 1) * T)) < fIRSq c T`, and whenever
            `1 ≤ (2 * c - 1) * T`, `fIRSq c T < 2 * (2 * c - 1) * Real.exp (-((2 * c - 1) * T))`;
     4. Concrete kernel-certified `O(1)` 6-decade mass-ladder witness for ALL `T ≥ 35`:
        at `c_IR = 0` vs `c_UV = 7 / 10` (`Δc = 7 / 10`), `1 < fIRSq 0 T`,
        `fIRSq (7 / 10) T < 1 / 10 ^ 6`, and **`(10 : ℝ) ^ 6 < fIRSq 0 T / fIRSq (7 / 10) T`**
        (a `> 10⁶` Yukawa/mass hierarchy under symmetric left–right localization `c_L = c_R = c`,
        where `y_f / Y_* = f_IR(c, T)^2 = fIRSq c T`; a single chiral profile ratio
        `fIR 0 T / fIR (7 / 10) T` is `> 10³`).
   - **HARD BOUNDARY:** Analyzes the classical 5D warped `AdS₅` chiral zero-mode ODE and continuum
     interval normalization on `[0, L]` with a fixed bulk-mass parameter `c` (using the IR-brane
     weight `e^{-3 k L}` from `√(-g_IR) = e^{-4 k L}` plus canonical Higgs rescaling
     `H_0 = e^{+k L} H`, with `c_L = +m_L / k`, `c_R = -m_R / k`); does NOT include bulk Higgs
     delocalization, Kaluza–Klein fermion mixing, 1-loop Yukawa RG running, or a microscopic
     derivation of the individual SM flavor bulk parameters `c_i`.

2. **Part 2 — Exact `3 × 3` CKM Unitarity, Rephasing-Invariant Jarlskog CP Invariant, Standard
   Parameterization & Universal `1 / (6 √3)` Ceiling (`root := .mathematics`):**
   - Defines the Jarlskog quartet `jarlskogQuartet V i j k l := (V i j * V k l * star (V i l) * star (V k j)).im`,
     quark phase redefinition `rephaseCKM φu φd V`, and exact standard PDG parameterization
     `ckmStandard θ₁₂ θ₂₃ θ₁₃ δ := rot23 θ₂₃ * phaseRot13 θ₁₃ δ * rot12 θ₁₂`;
   - `ckm_unitarity_jarlskog_invariance_and_cp_hierarchy` proves:
     1. Exact rephasing invariance:
        `jarlskogQuartet (rephaseCKM φu φd V) i j k l = jarlskogQuartet V i j k l` for ALL
        `V, φu, φd, i, j, k, l`;
     2. Exact real-matrix CP-conservation vanishing:
        `(∀ i j, (V i j).im = 0) → jarlskogQuartet V i j k l = 0`;
     3. Exact unitarity-triangle quartet equality for ANY unitary `3 × 3` matrix (`Vᴴ * V = 1`
        and `V * Vᴴ = 1`):
        - `jarlskogQuartet V 0 0 1 2 = -jarlskogQuartet V 0 0 1 1`,
        - `jarlskogQuartet V 0 1 1 2 = jarlskogQuartet V 0 0 1 1`,
        - `jarlskogQuartet V 1 1 2 2 = jarlskogQuartet V 0 0 1 1`,
        - `jarlskogQuartet V 0 0 2 2 = jarlskogQuartet V 0 0 1 1`,
        - `jarlskogQuartet V 0 0 2 1 = -jarlskogQuartet V 0 0 1 1`,
        together with exact row/column swap antisymmetry;
     4. Exact standard PDG `3 × 3` CKM unitarity (`Vᴴ * V = 1 ∧ V * Vᴴ = 1`), exact textbook
        Jarlskog closed form
        `jarlskogQuartet (ckmStandard θ₁₂ θ₂₃ θ₁₃ δ) 0 0 1 1 = Real.sin θ₁₂ * Real.cos θ₁₂ * Real.sin θ₂₃ * Real.cos θ₂₃ * Real.sin θ₁₃ * (Real.cos θ₁₃) ^ 2 * Real.sin δ`,
        **Universal Jarlskog Ceiling**
        `|jarlskogQuartet (ckmStandard θ₁₂ θ₂₃ θ₁₃ δ) 0 0 1 1| ≤ 1 / (6 * Real.sqrt 3)`,
        and concrete hierarchical warped mixing witness (`λ = 1 / 5`, `θ₁₂ = arcsin (1/5)`,
        `θ₂₃ = arcsin (1/25)`, `θ₁₃ = arcsin (1/125)`, `δ = π / 2`) satisfying strict non-zero
        CP violation inside `(1 / 20000, 1 / 15000)`.
   - **HARD BOUNDARY:** Proves exact algebraic unitarity, rephasing invariance, quartet
     universality, standard PDG closed form, universal `1 / (6 √3)` bound, and hierarchical
     angle witness for `3 × 3` complex matrices only; does NOT compute the 5D anarchic Yukawa
     diagonalization integrals or fit experimental CKM angles to flavor observables.

3. **Part 3 — Exact Warped RS-GIM FCNC Universal-Piece Cancellation, Double-GIM Kaon `C₄`
   Parametric Scaling & Witness-B Spin-1 KK-Gluon `331×` Suppression Theorem (`root := .mathematics`):**
   - Defines the parametric scaling magnitudes
     `rsC4FromProfiles g_s T M_KK fQ1 fQ2 fd1 fd2 := (g_s ^ 2 * T / M_KK ^ 2) * (fQ1 * fQ2 * fd1 * fd2)`
     and `rsC4FromMasses g_s T M_KK m_d m_s v_EW Y_star := (g_s ^ 2 * T / M_KK ^ 2) * (2 * m_d * m_s / (v_EW ^ 2 * Y_star ^ 2))`
     (adopting `v_EW ≈ 246 GeV`, `⟨H⟩ = v_EW / √2`, giving the factor `2` in
     `2 m_d m_s / (v_EW^2 Y_*^2)`);
   - `warped_rs_gim_fcnc_cancellation_and_witness_b_scaling` proves:
     1. Exact GIM universal-piece cancellation for ANY unitary `3 × 3` matrix `U` (`Uᴴ * U = 1`),
        any flavor-universal `α : ℂ`, and any diagonal `D = Matrix.diagonal d`:
        `Uᴴ * (α • 1 + D) * U = α • 1 + Uᴴ * D * U` and for all `i ≠ j`,
        `(Uᴴ * (α • 1 + D) * U) i j = (Uᴴ * D * U) i j`;
     2. Exact double-GIM kaon `Q₄` Wilson coefficient cancellation of all four bulk profiles:
        whenever `m_d * m_s = (v_EW ^ 2 / 2) * Y_star ^ 2 * (fQ1 * fQ2 * fd1 * fd2)` (`v_EW ≠ 0, Y_star ≠ 0`),
        `rsC4FromProfiles g_s T M_KK fQ1 fQ2 fd1 fd2 = rsC4FromMasses g_s T M_KK m_d m_s v_EW Y_star`;
     3. Exact `1 / M_KK²` suppression ratio law (`(M₁ / M₂)²`), with spin-1 KK-gluon
        (`m_{g^(1)} ≈ 2.45 Λ_IR`, distinct from the spin-2 KK-graviton scale
        `m_{G^(1)} ≈ 3.83 Λ_IR`, which gives `85.3 TeV` / `25.2 TeV`) suppression certificates
        against a `3 TeV` KK gluon:
        - **Witness B KK gluon (`Λ_IR = 22.27 TeV → m_{g^(1)} ≈ 54.6 TeV = 273 / 5`):**
          exact ratio `8281 / 25 > 331` (`331.24×` suppression);
        - **Top `+grav` KK gluon (`Λ_IR = 6.575 TeV → m_{g^(1)} ≈ 16.1 TeV = 161 / 10`):**
          exact ratio `25921 / 900 > 28` (`28.80×` suppression);
     4. Exact perturbativity-vs-FCNC tradeoff biconditional:
        `rsC4FromMasses g_s T M_KK m_d m_s v_EW Y_star ≤ C_max ↔ (2 * g_s ^ 2 * T * m_d * m_s) / (v_EW ^ 2 * C_max) ≤ M_KK ^ 2 * Y_star ^ 2`.
   - **HARD BOUNDARY:** Captures tree-level KK-gluon flavor-universal GIM cancellation, the
     **parametric scaling magnitude** of the tree-level `Q₄` Wilson coefficient (omitting the
     negative sign / complex CP phase — `ε_K` depends on `Im C₄` — as well as `O(1)` color-Fierz,
     KK-tower-sum, and `c`-dependent overlap prefactors, using `v_EW ≈ 246 GeV`, `⟨H⟩ = v_EW / √2`),
     and its exact `1 / (M_KK² Y_star²)` suppression ratio only; `rsC4_double_gim_profile_cancellation`
     takes the post-rotation profile product `fQ1 * fQ2 * fd1 * fd2` and mass-product relation
     `hmass` as algebraic inputs rather than deriving `(fQ1 / fQ2) fQ2² = fQ1 fQ2` from `2 × 2`
     Yukawa diagonalization. Also does NOT include NLO QCD RG running from `M_KK` to `μ = 2 GeV`,
     hadronic bag parameters `B_4`, or loop-level dipole operators (`b → s γ`, `μ → e γ`).

4. **Part 4 — Rooted `Spine.clr` & `Coherence Capital` Warped Flavor Hierarchy Bridge
   (`root := .rooted` via `Foundation.Rung0.{capital, gS1_strictAnti, Spine.clr}`,
   `Foundation.Bessel.R0`, Mod 47, Mod 48 & Mod 53):**
   - `clr_coherence_warped_flavor_hierarchy_bridge` proves:
     1. **Subcritical Melt Collapse (`0 < r ≤ 4`):** `clr η (1 / r) 0 K < 0` for all `K > 0`,
        unique non-negative equilibrium `K = 0` with `capital (R0 0) 0 = 0`, and
        `V_GW_lead c ε 0 0 u = 0` identically (no warped throat, no flavor hierarchy);
     2. **Exact Closed-Form `Spine.clr` Power-Law Flavor Profile:** for ANY `ε > 0`,
        `0 < K_IR < K_UV`, and `c ≠ 1 / 2`,
        `fIRSq c (kL_GW ε K_UV K_IR) = (1 - 2 * c) / (1 - (K_IR / K_UV) ^ ((1 - 2 * c) / ε))`,
        and for UV-localized `c > 1 / 2`,
        `fIRSq c (kL_GW ε K_UV K_IR) = (2 * c - 1) / ((K_UV / K_IR) ^ ((2 * c - 1) / ε) - 1)`;
     3. **Strict Hierarchy Amplification Under Coherence Ascent:**
        - for ALL `0 < T₁ < T₂`, ALL `c_IR < 1 / 2`, and ALL `c_UV > 1 / 2`:
          `fIRSq c_IR T₁ / fIRSq c_UV T₁ < fIRSq c_IR T₂ / fIRSq c_UV T₂`;
        - for ALL `ε > 0`, `0 < K_IR < K_UV₁ < K_UV₂`, `c_IR < 1 / 2`, `c_UV > 1 / 2`:
          `kL_GW ε K_UV₁ K_IR < kL_GW ε K_UV₂ K_IR`,
          `fIRSq c_UV (kL_GW ε K_UV₂ K_IR) < fIRSq c_UV (kL_GW ε K_UV₁ K_IR)`, and
          `fIRSq c_IR (kL_GW ε K_UV₁ K_IR) / fIRSq c_UV (kL_GW ε K_UV₁ K_IR) < fIRSq c_IR (kL_GW ε K_UV₂ K_IR) / fIRSq c_UV (kL_GW ε K_UV₂ K_IR)`;
        - for ANY `η > 0`, `4 < r_IR < r_UV₁ < r_UV₂`, unique strictly ordered supercritical
          `Spine.clr` equilibria `0 < K_IR < K_UV₁ < K_UV₂` (with explicit uniqueness clauses and
          positive `Coherence Capital`) strictly amplify the warped IR/UV flavor hierarchy as
          `r_UV` ascends;
     4. **Explicit Joint `O(1)` `Spine.clr` Hierarchy Witness (`K_UV = 10 * K_IR`, `ε = ε_half`):**
        for ANY `K_IR > 0, η > 0`, ONE single `O(1)` supercritical `Spine.clr` pair
        (`4 < r_IR < r_UV`, `K_UV = 10 * K_IR`, `m / k = 1 / 2`) simultaneously achieves:
        - `35 < kL_GW ε_half K_UV K_IR < 38` and `exp(-38) < u_GW ε_half K_UV K_IR < exp(-35)`
          (Module 53's `10⁻¹⁶` electroweak hierarchy), AND
        - `(10 : ℝ) ^ 6 < fIRSq 0 (kL_GW ε_half K_UV K_IR) / fIRSq (7 / 10) (kL_GW ε_half K_UV K_IR)`
          (a `> 10⁶` warped fermion Yukawa/mass hierarchy under symmetric left–right localization
          `c_L = c_R = c`, where `y_f / Y_* = f_IR(c, T)^2 = fIRSq c T` with `c_L = +m_L / k`,
          `c_R = -m_R / k`, from pure `O(1)` bulk parameters `Δc = 7 / 10`; single chiral profile
          ratio `fIR 0 / fIR (7 / 10) > 10³`).
   - **HARD BOUNDARY:** Chains supercritical `Spine.clr` boundary couplings `(K_UV, K_IR)` through
     Module 53's Goldberger–Wise throat thickness `kL_GW ε K_UV K_IR` into the continuum 5D warped
     fermion zero-mode profile `fIRSq c T` only (under the Part 1 conventions `e^{-3 k L}` from
     `√(-g_IR) = e^{-4 k L}` plus `H_0 = e^{+k L} H`, `c_L = +m_L / k`, `c_R = -m_R / k`, and
     symmetric `c_L = c_R = c` for the `> 10⁶` mass-ladder interpretation); does NOT dynamically
     derive the bulk-mass exponents `(ε, c_i)`, the `AdS₅` curvature scale `k`, or the UV/IR
     coherence resources `(r_UV, r_IR)` from Rung-0 microscopic dynamics.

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

namespace Foundation.Rung2.WarpedFermionLocalizationFlavorHierarchyAndRsGim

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

/-! ## Part 1 — First-Principles 5D Warped `AdS₅` Bulk Fermion Zero-Mode ODE, Exact FTC Canonical Normalization & Universal IR-Brane Profile `fIRSq c T` -/

section WarpedFermionZeroMode

/-- Classical 5D warped `AdS₅` bulk chiral fermion zero-mode profile
`ψ₀(y) = exp((2 - c) k y)`. -/
def warpedZeroMode (k c y : ℝ) : ℝ :=
  Real.exp ((2 - c) * k * y)

/-- Universal canonical IR-brane squared zero-mode profile
`f²(c, T) = (1 - 2 c) / (1 - exp(-(1 - 2 c) T))` with exact conformal limit `1 / T` at `c = 1/2`. -/
def fIRSq (c T : ℝ) : ℝ :=
  if c = 1 / 2 then 1 / T else (1 - 2 * c) / (1 - Real.exp (-(1 - 2 * c) * T))

/-- Canonical IR-brane zero-mode amplitude `f(c, T) = √(f²(c, T))`. -/
def fIR (c T : ℝ) : ℝ :=
  Real.sqrt (fIRSq c T)

/-- Auxiliary Todd-type function `toddAux x = x / (1 - exp(-x))` with `toddAux 0 = 1`. -/
def toddAux (x : ℝ) : ℝ :=
  if x = 0 then 1 else x / (1 - Real.exp (-x))

/-- Exact 5D warped Dirac zero-mode first-order ODE via `HasDerivAt`:
`d/dy warpedZeroMode k c y = (2 - c) * k * warpedZeroMode k c y`. -/
theorem warpedZeroMode_hasDerivAt (k c y : ℝ) :
    HasDerivAt (warpedZeroMode k c) ((2 - c) * k * warpedZeroMode k c y) y := by
  have hlin : HasDerivAt (fun t : ℝ => (2 - c) * k * t) ((2 - c) * k) y := by
    simpa using (hasDerivAt_id y).const_mul ((2 - c) * k)
  have hexp := hlin.exp
  have hfun : (fun t : ℝ => Real.exp ((2 - c) * k * t)) = warpedZeroMode k c := rfl
  rw [hfun] at hexp
  convert hexp using 1
  unfold warpedZeroMode
  ring

lemma warpedZeroMode_integrand_eq (k c y : ℝ) :
    Real.exp (-(3 * k * y)) * (warpedZeroMode k c y) ^ 2 =
      Real.exp ((1 - 2 * c) * k * y) := by
  unfold warpedZeroMode
  rw [sq, ← Real.exp_add, ← Real.exp_add]
  congr 1
  ring

/-- Exact FTC canonical normalization integral for `c ≠ 1 / 2`. -/
theorem warpedZeroMode_norm_integral_ne_half {k c L : ℝ} (hk : 0 < k) (hc : c ≠ 1 / 2) :
    ∫ y in (0 : ℝ)..L, Real.exp (-(3 * k * y)) * (warpedZeroMode k c y) ^ 2 =
      (Real.exp ((1 - 2 * c) * k * L) - 1) / ((1 - 2 * c) * k) := by
  have h12c : 1 - 2 * c ≠ 0 := by
    intro h0
    apply hc
    linarith
  have hrew : (fun y : ℝ => Real.exp (-(3 * k * y)) * (warpedZeroMode k c y) ^ 2) =
      fun y : ℝ => Real.exp ((1 - 2 * c) * k * y) := by
    funext y
    exact warpedZeroMode_integrand_eq k c y
  rw [hrew]
  let F : ℝ → ℝ := fun y => Real.exp ((1 - 2 * c) * k * y) / ((1 - 2 * c) * k)
  have hderiv : ∀ y ∈ Set.uIcc (0 : ℝ) L,
      HasDerivAt F (Real.exp ((1 - 2 * c) * k * y)) y := by
    intro y _
    have hlin : HasDerivAt (fun t : ℝ => (1 - 2 * c) * k * t) ((1 - 2 * c) * k) y := by
      simpa using (hasDerivAt_id y).const_mul ((1 - 2 * c) * k)
    have hF := hlin.exp.div_const ((1 - 2 * c) * k)
    convert hF using 1
    field_simp [h12c, hk.ne']
  have hint : IntervalIntegrable (fun y : ℝ => Real.exp ((1 - 2 * c) * k * y))
      MeasureTheory.volume 0 L :=
    (Real.continuous_exp.comp (continuous_const.mul continuous_id)).intervalIntegrable 0 L
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint]
  dsimp only [F]
  simp only [mul_zero, Real.exp_zero]
  ring

/-- Exact FTC canonical normalization integral at the conformal point `c = 1 / 2`. -/
theorem warpedZeroMode_norm_integral_half (k L : ℝ) :
    ∫ y in (0 : ℝ)..L, Real.exp (-(3 * k * y)) * (warpedZeroMode k (1 / 2) y) ^ 2 = L := by
  have hrew : (fun y : ℝ => Real.exp (-(3 * k * y)) * (warpedZeroMode k (1 / 2) y) ^ 2) =
      fun _ : ℝ => (1 : ℝ) := by
    funext y
    rw [warpedZeroMode_integrand_eq]
    have h0 : (1 - 2 * ((1 : ℝ) / 2)) * k * y = 0 := by ring
    rw [h0, Real.exp_zero]
  rw [hrew]
  simp

/-- Exact canonical normalization bridge connecting the 5D FTC normalization integral to
`fIRSq c (k * L)` for ALL `c : ℝ, k > 0, L > 0`. -/
theorem warpedZeroMode_canonical_ir_bridge (c : ℝ) {k L : ℝ} (hk : 0 < k) (hL : 0 < L) :
    (Real.exp (-(3 * k * L)) * (warpedZeroMode k c L) ^ 2) /
      (k * ∫ y in (0 : ℝ)..L, Real.exp (-(3 * k * y)) * (warpedZeroMode k c y) ^ 2) =
      fIRSq c (k * L) := by
  by_cases hc : c = 1 / 2
  · subst hc
    rw [warpedZeroMode_norm_integral_half, warpedZeroMode_integrand_eq]
    have h0 : (1 - 2 * ((1 : ℝ) / 2)) * k * L = 0 := by ring
    rw [h0, Real.exp_zero]
    simp [fIRSq]
  · rw [warpedZeroMode_norm_integral_ne_half hk hc, warpedZeroMode_integrand_eq]
    unfold fIRSq
    rw [if_neg hc]
    set a : ℝ := (1 - 2 * c) * k * L
    have ha_ne : a ≠ 0 := by
      dsimp only [a]
      apply mul_ne_zero (mul_ne_zero _ hk.ne') hL.ne'
      intro h0; apply hc; linarith
    have h12c : 1 - 2 * c ≠ 0 := by intro h0; apply hc; linarith
    have hexp_ne1 : Real.exp a - 1 ≠ 0 := by
      intro h0
      exact ha_ne (Real.exp_injective (by linarith [Real.exp_zero]))
    have hneg_eq : -(1 - 2 * c) * (k * L) = -a := by dsimp only [a]; ring
    rw [hneg_eq]
    have hden_ne : 1 - Real.exp (-a) ≠ 0 := by
      intro h0
      have h2 : -a = 0 := Real.exp_injective (by linarith [Real.exp_zero])
      exact ha_ne (neg_eq_zero.mp h2)
    have hmul_cancel : Real.exp a * (1 - Real.exp (-a)) = Real.exp a - 1 := by
      rw [mul_sub, mul_one, ← Real.exp_add, add_neg_cancel, Real.exp_zero]
    have hsimp : k * ((Real.exp a - 1) / ((1 - 2 * c) * k)) = (Real.exp a - 1) / (1 - 2 * c) := by
      field_simp [hk.ne', h12c]
    rw [hsimp, div_div_eq_mul_div, div_eq_div_iff hexp_ne1 hden_ne]
    calc Real.exp a * (1 - 2 * c) * (1 - Real.exp (-a))
        = (1 - 2 * c) * (Real.exp a * (1 - Real.exp (-a))) := by ring
      _ = (1 - 2 * c) * (Real.exp a - 1) := by rw [hmul_cancel]

lemma fIRSq_eq_toddAux (c : ℝ) {T : ℝ} (hT : 0 < T) :
    fIRSq c T = (1 / T) * toddAux ((1 - 2 * c) * T) := by
  by_cases hc : c = 1 / 2
  · subst hc
    simp [fIRSq, toddAux]
  · have h12c : 1 - 2 * c ≠ 0 := by intro h0; apply hc; linarith
    have hmul : (1 - 2 * c) * T ≠ 0 := mul_ne_zero h12c hT.ne'
    unfold fIRSq toddAux
    rw [if_neg hc, if_neg hmul]
    have hneg : -((1 - 2 * c) * T) = -(1 - 2 * c) * T := by ring
    rw [hneg]
    field_simp [hT.ne']

lemma toddAux_pos (x : ℝ) : 0 < toddAux x := by
  unfold toddAux
  by_cases hx : x = 0
  · simp [hx]
  · rw [if_neg hx]
    rcases lt_or_gt_of_ne hx with hlt | hgt
    · have hden : 1 - Real.exp (-x) < 0 := by
        have : 1 < Real.exp (-x) := Real.one_lt_exp_iff.mpr (by linarith)
        linarith
      exact div_pos_of_neg_of_neg hlt hden
    · have hden : 0 < 1 - Real.exp (-x) := by
        have : Real.exp (-x) < 1 := Real.exp_lt_one_iff.mpr (by linarith)
        linarith
      exact div_pos hgt hden

lemma toddAux_continuousAt_zero : ContinuousAt toddAux 0 := by
  have hderiv : HasDerivAt (fun x : ℝ => 1 - Real.exp (-x)) 1 0 := by
    have hneg : HasDerivAt (fun x : ℝ => -x) (-1) 0 := (hasDerivAt_id (0 : ℝ)).neg
    have hexp : HasDerivAt (fun x : ℝ => Real.exp (-x)) (-1) 0 := by
      simpa using hneg.exp
    convert (hasDerivAt_const (0 : ℝ) (1 : ℝ)).sub hexp using 1
    ring
  have hslope : Filter.Tendsto (fun x : ℝ => (1 - Real.exp (-x)) / x)
      (nhdsWithin 0 {(0 : ℝ)}ᶜ) (nhds 1) := by
    have h := (hasDerivAt_iff_tendsto_slope_zero).mp hderiv
    refine h.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with x _
    simp [smul_eq_mul, div_eq_inv_mul]
  have hinv : Filter.Tendsto (fun x : ℝ => x / (1 - Real.exp (-x)))
      (nhdsWithin 0 {(0 : ℝ)}ᶜ) (nhds 1) := by
    have h := hslope.inv₀ (by norm_num : (1 : ℝ) ≠ 0)
    simp only [inv_one] at h
    refine h.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with x _
    rw [inv_div]
  have htodd_within : Filter.Tendsto toddAux (nhdsWithin 0 {(0 : ℝ)}ᶜ) (nhds (toddAux 0)) := by
    have h0 : toddAux 0 = 1 := by simp [toddAux]
    rw [h0]
    refine hinv.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with x hx
    have hx' : x ≠ 0 := Set.mem_compl_singleton_iff.mp hx
    simp [toddAux, hx']
  exact continuousAt_iff_continuous_left'_right'.mpr
    ⟨htodd_within.mono_left (nhdsWithin_mono 0 (fun x hx => ne_of_lt hx)),
     htodd_within.mono_left (nhdsWithin_mono 0 (fun x hx => ne_of_gt hx))⟩

lemma toddAux_hasDerivAt_ne_zero {x : ℝ} (hx : x ≠ 0) :
    HasDerivAt toddAux ((1 - (1 + x) * Real.exp (-x)) / (1 - Real.exp (-x)) ^ 2) x := by
  have hden_ne : 1 - Real.exp (-x) ≠ 0 := by
    intro h0
    have h2 : -x = 0 := Real.exp_injective (by linarith [Real.exp_zero])
    exact hx (neg_eq_zero.mp h2)
  have hev : toddAux =ᶠ[nhds x] fun t : ℝ => t / (1 - Real.exp (-t)) := by
    filter_upwards [isOpen_ne.mem_nhds hx] with t ht
    simp [toddAux, ht]
  refine HasDerivAt.congr_of_eventuallyEq ?_ hev
  have hden : HasDerivAt (fun t : ℝ => 1 - Real.exp (-t)) (Real.exp (-x)) x := by
    have hneg : HasDerivAt (fun t : ℝ => -t) (-1) x := (hasDerivAt_id x).neg
    have hexp : HasDerivAt (fun t : ℝ => Real.exp (-t)) (Real.exp (-x) * (-1)) x := hneg.exp
    convert (hasDerivAt_const x (1 : ℝ)).sub hexp using 1
    ring
  have hq := (hasDerivAt_id x).fun_div hden hden_ne
  convert hq using 1
  simp only [id_eq]
  ring

lemma toddAux_deriv_pos_ne_zero {x : ℝ} (hx : x ≠ 0) :
    0 < (1 - (1 + x) * Real.exp (-x)) / (1 - Real.exp (-x)) ^ 2 := by
  have hden_ne : 1 - Real.exp (-x) ≠ 0 := by
    intro h0
    have h2 : -x = 0 := Real.exp_injective (by linarith [Real.exp_zero])
    exact hx (neg_eq_zero.mp h2)
  have hnum_pos : 0 < 1 - (1 + x) * Real.exp (-x) := by
    have hexp_gt : x + 1 < Real.exp x := Real.add_one_lt_exp hx
    have hmul : (1 + x) * Real.exp (-x) < Real.exp x * Real.exp (-x) := by
      have := mul_lt_mul_of_pos_right hexp_gt (Real.exp_pos (-x))
      linarith
    rw [← Real.exp_add, add_neg_cancel, Real.exp_zero] at hmul
    linarith
  exact div_pos hnum_pos (sq_pos_of_ne_zero hden_ne)

lemma toddAux_continuous : Continuous toddAux := by
  rw [continuous_iff_continuousAt]
  intro x
  by_cases hx : x = 0
  · subst hx; exact toddAux_continuousAt_zero
  · exact (toddAux_hasDerivAt_ne_zero hx).continuousAt

lemma toddAux_strictMono : StrictMono toddAux := by
  have hpos_mono : StrictMonoOn toddAux (Set.Ici 0) := by
    apply strictMonoOn_of_deriv_pos (convex_Ici (0 : ℝ))
    · exact toddAux_continuous.continuousOn
    · intro x hx
      rw [interior_Ici] at hx
      have hne : x ≠ 0 := ne_of_gt hx
      rw [(toddAux_hasDerivAt_ne_zero hne).deriv]
      exact toddAux_deriv_pos_ne_zero hne
  have hneg_mono : StrictMonoOn toddAux (Set.Iic 0) := by
    apply strictMonoOn_of_deriv_pos (convex_Iic (0 : ℝ))
    · exact toddAux_continuous.continuousOn
    · intro x hx
      rw [interior_Iic] at hx
      have hne : x ≠ 0 := ne_of_lt hx
      rw [(toddAux_hasDerivAt_ne_zero hne).deriv]
      exact toddAux_deriv_pos_ne_zero hne
  intro x y hxy
  rcases le_total x 0 with hx0 | hx0 <;> rcases le_total y 0 with hy0 | hy0
  · exact hneg_mono hx0 hy0 hxy
  · rcases eq_or_lt_of_le hx0 with rfl | hxlt
    · exact hpos_mono Set.self_mem_Ici hy0 hxy
    · exact lt_of_lt_of_le (hneg_mono hx0 Set.self_mem_Iic hxlt)
        (hpos_mono.monotoneOn Set.self_mem_Ici hy0 hy0)
  · linarith
  · exact hpos_mono hx0 hy0 hxy

lemma toddAux_neg (x : ℝ) : toddAux (-x) = Real.exp (-x) * toddAux x := by
  by_cases hx : x = 0
  · subst hx; simp [toddAux]
  · have hnx : -x ≠ 0 := neg_ne_zero.mpr hx
    unfold toddAux
    rw [if_neg hnx, if_neg hx, neg_neg]
    have hden1 : 1 - Real.exp x ≠ 0 := by
      intro h0
      exact hx (Real.exp_injective (by linarith [Real.exp_zero]))
    have hden2 : 1 - Real.exp (-x) ≠ 0 := by
      intro h0
      exact hnx (Real.exp_injective (by linarith [Real.exp_zero]))
    rw [mul_div_assoc', div_eq_div_iff hden1 hden2]
    have hprod : Real.exp (-x) * (1 - Real.exp x) = -(1 - Real.exp (-x)) := by
      rw [mul_sub, mul_one, ← Real.exp_add, neg_add_cancel, Real.exp_zero]
      ring
    calc (-x) * (1 - Real.exp (-x))
        = x * (-(1 - Real.exp (-x))) := by ring
      _ = x * (Real.exp (-x) * (1 - Real.exp x)) := by rw [← hprod]
      _ = Real.exp (-x) * x * (1 - Real.exp x) := by ring

lemma fIRSq_pos (c : ℝ) {T : ℝ} (hT : 0 < T) : 0 < fIRSq c T := by
  rw [fIRSq_eq_toddAux c hT]
  exact mul_pos (one_div_pos.mpr hT) (toddAux_pos _)

lemma fIR_pos (c : ℝ) {T : ℝ} (hT : 0 < T) : 0 < fIR c T :=
  Real.sqrt_pos.mpr (fIRSq_pos c hT)

lemma fIR_sq (c T : ℝ) (hT : 0 < T) : (fIR c T) ^ 2 = fIRSq c T :=
  Real.sq_sqrt (fIRSq_pos c hT).le

lemma fIRSq_tendsto_half {T : ℝ} (hT : 0 < T) :
    Filter.Tendsto (fun c : ℝ => fIRSq c T) (nhds (1 / 2 : ℝ)) (nhds (1 / T)) := by
  have hfun : (fun c : ℝ => fIRSq c T) = fun c : ℝ => (1 / T) * toddAux ((1 - 2 * c) * T) := by
    funext c
    exact fIRSq_eq_toddAux c hT
  rw [hfun]
  have hcont_inner : Continuous (fun c : ℝ => (1 - 2 * c) * T) :=
    (continuous_const.sub (continuous_const.mul continuous_id)).mul continuous_const
  have hzero : (1 - 2 * ((1 : ℝ) / 2)) * T = 0 := by ring
  have hcomp : Filter.Tendsto (fun c : ℝ => toddAux ((1 - 2 * c) * T))
      (nhds (1 / 2 : ℝ)) (nhds (toddAux 0)) :=
    (toddAux_continuousAt_zero.tendsto).comp (by rw [← hzero]; exact hcont_inner.continuousAt)
  have hmul := hcomp.const_mul (1 / T)
  simpa [toddAux] using hmul

lemma fIRSq_reflection (c : ℝ) {T : ℝ} (hT : 0 < T) :
    fIRSq (1 - c) T = Real.exp (-(1 - 2 * c) * T) * fIRSq c T := by
  rw [fIRSq_eq_toddAux (1 - c) hT, fIRSq_eq_toddAux c hT]
  have harg : (1 - 2 * (1 - c)) * T = -((1 - 2 * c) * T) := by ring
  rw [harg, toddAux_neg]
  have hneg : -((1 - 2 * c) * T) = -(1 - 2 * c) * T := by ring
  rw [hneg]
  ring

lemma fIRSq_strictAnti {T : ℝ} (hT : 0 < T) {c₁ c₂ : ℝ} (hc : c₁ < c₂) :
    fIRSq c₂ T < fIRSq c₁ T := by
  rw [fIRSq_eq_toddAux c₂ hT, fIRSq_eq_toddAux c₁ hT]
  have harg : (1 - 2 * c₂) * T < (1 - 2 * c₁) * T := by nlinarith
  exact mul_lt_mul_of_pos_left (toddAux_strictMono harg) (one_div_pos.mpr hT)

lemma fIRSq_ir_gt {c T : ℝ} (hc : c < 1 / 2) (hT : 0 < T) :
    1 - 2 * c < fIRSq c T := by
  have hne : c ≠ 1 / 2 := ne_of_lt hc
  unfold fIRSq
  rw [if_neg hne]
  have h12c : 0 < 1 - 2 * c := by linarith
  have hexp_pos : 0 < Real.exp (-(1 - 2 * c) * T) := Real.exp_pos _
  have hexp_lt1 : Real.exp (-(1 - 2 * c) * T) < 1 :=
    Real.exp_lt_one_iff.mpr (by nlinarith)
  have hden_pos : 0 < 1 - Real.exp (-(1 - 2 * c) * T) := by linarith
  rw [lt_div_iff₀ hden_pos]
  nlinarith

lemma fIRSq_uv_eq {c T : ℝ} (hc : 1 / 2 < c) :
    fIRSq c T = (2 * c - 1) / (Real.exp ((2 * c - 1) * T) - 1) := by
  have hne : c ≠ 1 / 2 := ne_of_gt hc
  unfold fIRSq
  rw [if_neg hne]
  have hneg : -(1 - 2 * c) * T = (2 * c - 1) * T := by ring
  rw [hneg]
  have hnum : 1 - 2 * c = -(2 * c - 1) := by ring
  have hden : 1 - Real.exp ((2 * c - 1) * T) = -(Real.exp ((2 * c - 1) * T) - 1) := by ring
  rw [hnum, hden, neg_div_neg_eq]

lemma fIRSq_uv_lower {c T : ℝ} (hc : 1 / 2 < c) (hT : 0 < T) :
    (2 * c - 1) * Real.exp (-((2 * c - 1) * T)) < fIRSq c T := by
  rw [fIRSq_uv_eq hc]
  have ha : 0 < 2 * c - 1 := by linarith
  have haT : 0 < (2 * c - 1) * T := mul_pos ha hT
  have hden_pos : 0 < Real.exp ((2 * c - 1) * T) - 1 := by
    have : 1 < Real.exp ((2 * c - 1) * T) := Real.one_lt_exp_iff.mpr haT
    linarith
  rw [Real.exp_neg, ← div_eq_mul_inv]
  exact div_lt_div_of_pos_left ha hden_pos (by linarith)

lemma fIRSq_uv_upper {c T : ℝ} (hc : 1 / 2 < c) (hge : 1 ≤ (2 * c - 1) * T) :
    fIRSq c T < 2 * (2 * c - 1) * Real.exp (-((2 * c - 1) * T)) := by
  rw [fIRSq_uv_eq hc]
  have ha : 0 < 2 * c - 1 := by linarith
  have he2 : (2 : ℝ) < Real.exp 1 := lt_trans (by norm_num) Real.exp_one_gt_d9
  have hexp_ge : Real.exp 1 ≤ Real.exp ((2 * c - 1) * T) := Real.exp_le_exp.mpr hge
  have hexp_gt2 : (2 : ℝ) < Real.exp ((2 * c - 1) * T) := lt_of_lt_of_le he2 hexp_ge
  have hden_pos : 0 < Real.exp ((2 * c - 1) * T) - 1 := by linarith
  rw [div_lt_iff₀ hden_pos]
  have hcancel : Real.exp (-((2 * c - 1) * T)) * (Real.exp ((2 * c - 1) * T) - 1) =
      1 - Real.exp (-((2 * c - 1) * T)) := by
    rw [mul_sub, mul_one, ← Real.exp_add, neg_add_cancel, Real.exp_zero]
  have hinv_lt : Real.exp (-((2 * c - 1) * T)) < 1 / 2 := by
    rw [Real.exp_neg, inv_eq_one_div]
    exact div_lt_div_of_pos_left (by norm_num) (by norm_num) hexp_gt2
  have hmul : 2 * (2 * c - 1) * Real.exp (-((2 * c - 1) * T)) *
      (Real.exp ((2 * c - 1) * T) - 1) =
      2 * (2 * c - 1) * (1 - Real.exp (-((2 * c - 1) * T))) := by
    rw [mul_assoc (2 * (2 * c - 1)), hcancel]
  rw [hmul]
  nlinarith

lemma exp_fourteen_gt_ten_pow_six : (10 : ℝ) ^ 6 < Real.exp 14 := by
  have he : (27 / 10 : ℝ) < Real.exp 1 := lt_trans (by norm_num) Real.exp_one_gt_d9
  have hpow : (27 / 10 : ℝ) ^ 14 < (Real.exp 1) ^ 14 :=
    pow_lt_pow_left₀ he (by norm_num) (by norm_num)
  have hexp14 : (Real.exp 1) ^ 14 = Real.exp 14 := by
    rw [← Real.exp_nat_mul]
    norm_num
  rw [hexp14] at hpow
  have hnum : (10 : ℝ) ^ 6 < (27 / 10 : ℝ) ^ 14 := by norm_num
  exact lt_trans hnum hpow

lemma fIRSq_O1_six_decade_witness {T : ℝ} (hT : 35 ≤ T) :
    1 < fIRSq 0 T ∧
    fIRSq (7 / 10) T < 1 / (10 : ℝ) ^ 6 ∧
    (10 : ℝ) ^ 6 < fIRSq 0 T / fIRSq (7 / 10) T := by
  have hTpos : 0 < T := by linarith
  have hIR : 1 < fIRSq 0 T := by
    simpa using fIRSq_ir_gt (by norm_num : (0 : ℝ) < 1 / 2) hTpos
  have hge1 : 1 ≤ (2 * ((7 : ℝ) / 10) - 1) * T := by linarith
  have hUV_up : fIRSq (7 / 10) T <
      2 * (2 * ((7 : ℝ) / 10) - 1) * Real.exp (-((2 * ((7 : ℝ) / 10) - 1) * T)) :=
    fIRSq_uv_upper (by norm_num : (1 : ℝ) / 2 < 7 / 10) hge1
  have hge14 : (14 : ℝ) ≤ (2 * ((7 : ℝ) / 10) - 1) * T := by linarith
  have hexp_le : Real.exp (-((2 * ((7 : ℝ) / 10) - 1) * T)) ≤ Real.exp (-14) :=
    Real.exp_le_exp.mpr (by linarith)
  have hexp_inv : Real.exp (-14) < 1 / (10 : ℝ) ^ 6 := by
    rw [Real.exp_neg, inv_eq_one_div]
    exact div_lt_div_of_pos_left (by norm_num) (by norm_num) exp_fourteen_gt_ten_pow_six
  have hUV : fIRSq (7 / 10) T < 1 / (10 : ℝ) ^ 6 := by
    have hcoeff : 2 * (2 * ((7 : ℝ) / 10) - 1) = 4 / 5 := by norm_num
    rw [hcoeff] at hUV_up
    have h1 : (4 / 5 : ℝ) * Real.exp (-((2 * ((7 : ℝ) / 10) - 1) * T)) ≤
        (4 / 5 : ℝ) * Real.exp (-14) := by nlinarith
    have h2 : (4 / 5 : ℝ) * Real.exp (-14) < 1 / (10 : ℝ) ^ 6 := by
      have : (0 : ℝ) < Real.exp (-14) := Real.exp_pos _
      linarith
    exact lt_trans hUV_up (lt_of_le_of_lt h1 h2)
  have hUV_pos : 0 < fIRSq (7 / 10) T := fIRSq_pos (7 / 10) hTpos
  have hratio : (10 : ℝ) ^ 6 < fIRSq 0 T / fIRSq (7 / 10) T := by
    rw [lt_div_iff₀ hUV_pos]
    have hmul : (10 : ℝ) ^ 6 * fIRSq (7 / 10) T < (10 : ℝ) ^ 6 * (1 / (10 : ℝ) ^ 6) :=
      mul_lt_mul_of_pos_left hUV (by norm_num)
    have hone : (10 : ℝ) ^ 6 * (1 / (10 : ℝ) ^ 6) = 1 := by norm_num
    linarith
  exact ⟨hIR, hUV, hratio⟩

/-- **Part 1 Headline Theorem (Module 54, `.mathematics`):**
First-principles 5D warped `AdS₅` bulk fermion zero-mode ODE, exact FTC canonical normalization
integral & universal IR-brane profile `fIRSq c T`:
1. Exact 5D warped Dirac zero-mode ODE `HasDerivAt (warpedZeroMode k c) ((2 - c) * k * warpedZeroMode k c y) y`;
2. Exact FTC canonical normalization integrals for `c ≠ 1 / 2` and `c = 1 / 2`, and exact bridge
   `(exp(-(3 k L)) (warpedZeroMode k c L)²) / (k ∫₀ᴸ exp(-(3 k y)) (warpedZeroMode k c y)² dy) = fIRSq c (k * L)`
   for ALL `c : ℝ, k > 0, L > 0`;
3. Exact universal properties of `fIRSq c T` for ALL `T > 0`: positivity (`0 < fIRSq c T`,
   `0 < fIR c T`, `(fIR c T) ^ 2 = fIRSq c T`), continuity at `c = 1 / 2` (`Tendsto → 1 / T`),
   UV–IR reflection `fIRSq (1 - c) T = exp(-(1 - 2 c) T) fIRSq c T`, strict antitonicity in `c`,
   and sharp IR/UV localization bounds;
4. Concrete `O(1)` 6-decade mass-ladder witness: for ALL `T ≥ 35`,
   `1 < fIRSq 0 T`, `fIRSq (7 / 10) T < 1 / 10⁶`, and `10⁶ < fIRSq 0 T / fIRSq (7 / 10) T`
   (symmetric left–right Yukawa/mass ratio `y_f / Y_* = fIR(c, T)^2 = fIRSq c T`; single chiral
   profile ratio `fIR 0 T / fIR (7 / 10) T > 10³`). -/
theorem warped_ads5_fermion_zero_mode_and_flavor_hierarchy :
    (∀ k c y : ℝ, HasDerivAt (warpedZeroMode k c) ((2 - c) * k * warpedZeroMode k c y) y) ∧
    (∀ k c L : ℝ, 0 < k → c ≠ 1 / 2 →
      ∫ y in (0 : ℝ)..L, Real.exp (-(3 * k * y)) * (warpedZeroMode k c y) ^ 2 =
        (Real.exp ((1 - 2 * c) * k * L) - 1) / ((1 - 2 * c) * k)) ∧
    (∀ k L : ℝ,
      ∫ y in (0 : ℝ)..L, Real.exp (-(3 * k * y)) * (warpedZeroMode k (1 / 2) y) ^ 2 = L) ∧
    (∀ c k L : ℝ, 0 < k → 0 < L →
      (Real.exp (-(3 * k * L)) * (warpedZeroMode k c L) ^ 2) /
        (k * ∫ y in (0 : ℝ)..L, Real.exp (-(3 * k * y)) * (warpedZeroMode k c y) ^ 2) =
        fIRSq c (k * L)) ∧
    (∀ T : ℝ, 0 < T →
      (∀ c : ℝ, 0 < fIRSq c T ∧ 0 < fIR c T ∧ (fIR c T) ^ 2 = fIRSq c T) ∧
      Filter.Tendsto (fun c : ℝ => fIRSq c T) (nhds (1 / 2 : ℝ)) (nhds (1 / T)) ∧
      (∀ c : ℝ, fIRSq (1 - c) T = Real.exp (-(1 - 2 * c) * T) * fIRSq c T) ∧
      (∀ c₁ c₂ : ℝ, c₁ < c₂ → fIRSq c₂ T < fIRSq c₁ T) ∧
      (∀ c : ℝ, c < 1 / 2 → 1 - 2 * c < fIRSq c T) ∧
      (∀ c : ℝ, 1 / 2 < c →
        fIRSq c T = (2 * c - 1) / (Real.exp ((2 * c - 1) * T) - 1) ∧
        (2 * c - 1) * Real.exp (-((2 * c - 1) * T)) < fIRSq c T ∧
        (1 ≤ (2 * c - 1) * T → fIRSq c T < 2 * (2 * c - 1) * Real.exp (-((2 * c - 1) * T))))) ∧
    (∀ T : ℝ, 35 ≤ T →
      1 < fIRSq 0 T ∧
      fIRSq (7 / 10) T < 1 / (10 : ℝ) ^ 6 ∧
      (10 : ℝ) ^ 6 < fIRSq 0 T / fIRSq (7 / 10) T) := by
  refine ⟨warpedZeroMode_hasDerivAt,
    fun k c L hk hc => warpedZeroMode_norm_integral_ne_half hk hc,
    warpedZeroMode_norm_integral_half,
    fun c k L hk hL => warpedZeroMode_canonical_ir_bridge c hk hL,
    ?_,
    fun T hT => fIRSq_O1_six_decade_witness hT⟩
  intro T hT
  exact ⟨fun c => ⟨fIRSq_pos c hT, fIR_pos c hT, fIR_sq c T hT⟩,
    fIRSq_tendsto_half hT,
    fun c => fIRSq_reflection c hT,
    fun _ _ hc => fIRSq_strictAnti hT hc,
    fun _ hc => fIRSq_ir_gt hc hT,
    fun _ hc => ⟨fIRSq_uv_eq hc, fIRSq_uv_lower hc hT, fun hge => fIRSq_uv_upper hc hge⟩⟩

end WarpedFermionZeroMode

/-! ## Part 2 — Exact `3 × 3` CKM Unitarity, Rephasing-Invariant Jarlskog CP Invariant, Standard Parameterization & Universal `1 / (6 √3)` Ceiling -/

section CkmJarlskogCpViolation

open Matrix

/-- Rephasing-invariant Jarlskog quartet `Im(V_{i j} V_{k l} V^*_{i l} V^*_{k j})`. -/
def jarlskogQuartet (V : Matrix (Fin 3) (Fin 3) ℂ) (i j k l : Fin 3) : ℝ :=
  (V i j * V k l * star (V i l) * star (V k j)).im

/-- Up-type and down-type quark phase redefinition `V_{i j} ↦ e^{i φ_u(i)} V_{i j} e^{-i φ_d(j)}`. -/
def rephaseCKM (φu φd : Fin 3 → ℝ) (V : Matrix (Fin 3) (Fin 3) ℂ) : Matrix (Fin 3) (Fin 3) ℂ :=
  Matrix.of fun i j =>
    Complex.exp (Complex.I * φu i) * V i j * Complex.exp (-(Complex.I * φd j))

lemma star_exp_I_mul_real (θ : ℝ) :
    star (Complex.exp (Complex.I * (θ : ℂ))) = Complex.exp (-(Complex.I * (θ : ℂ))) := by
  rw [Complex.star_def, ← Complex.exp_conj, map_mul, Complex.conj_I, Complex.conj_ofReal]
  congr 1
  ring

lemma star_exp_neg_I_mul_real (θ : ℝ) :
    star (Complex.exp (-(Complex.I * (θ : ℂ)))) = Complex.exp (Complex.I * (θ : ℂ)) := by
  rw [Complex.star_def, ← Complex.exp_conj, map_neg, map_mul, Complex.conj_I, Complex.conj_ofReal]
  congr 1
  ring

lemma exp_I_mul_cancel (θ : ℝ) :
    Complex.exp (Complex.I * (θ : ℂ)) * Complex.exp (-(Complex.I * (θ : ℂ))) = 1 := by
  rw [← Complex.exp_add, add_neg_cancel, Complex.exp_zero]

/-- Exact rephasing invariance of every Jarlskog quartet under arbitrary quark phase shifts. -/
theorem jarlskogQuartet_rephase_invariant (φu φd : Fin 3 → ℝ) (V : Matrix (Fin 3) (Fin 3) ℂ)
    (i j k l : Fin 3) :
    jarlskogQuartet (rephaseCKM φu φd V) i j k l = jarlskogQuartet V i j k l := by
  unfold jarlskogQuartet rephaseCKM
  congr 1
  simp only [Matrix.of_apply, star_mul, star_exp_I_mul_real, star_exp_neg_I_mul_real]
  have h1 := exp_I_mul_cancel (φu i)
  have h2 := exp_I_mul_cancel (φu k)
  have h3 := exp_I_mul_cancel (φd j)
  have h4 := exp_I_mul_cancel (φd l)
  calc _ = (Complex.exp (Complex.I * φu i) * Complex.exp (-(Complex.I * φu i))) *
            (Complex.exp (Complex.I * φu k) * Complex.exp (-(Complex.I * φu k))) *
            (Complex.exp (Complex.I * φd j) * Complex.exp (-(Complex.I * φd j))) *
            (Complex.exp (Complex.I * φd l) * Complex.exp (-(Complex.I * φd l))) *
            (V i j * V k l * star (V i l) * star (V k j)) := by ring
    _ = V i j * V k l * star (V i l) * star (V k j) := by rw [h1, h2, h3, h4]; ring

/-- Exact real-matrix CP-conservation vanishing of every Jarlskog quartet. -/
theorem jarlskogQuartet_eq_zero_of_real (V : Matrix (Fin 3) (Fin 3) ℂ)
    (hreal : ∀ i j, (V i j).im = 0) (i j k l : Fin 3) :
    jarlskogQuartet V i j k l = 0 := by
  unfold jarlskogQuartet
  have hof : ∀ a b, V a b = ((V a b).re : ℂ) := fun a b => by
    apply Complex.ext
    · simp
    · simp [hreal a b]
  rw [hof i j, hof k l, hof i l, hof k j]
  simp only [Complex.star_def, Complex.conj_ofReal]
  norm_cast

lemma jarlskogQuartet_swap_rows (V : Matrix (Fin 3) (Fin 3) ℂ) (i j k l : Fin 3) :
    jarlskogQuartet V k j i l = -jarlskogQuartet V i j k l := by
  unfold jarlskogQuartet
  have hstar :
      V k j * V i l * star (V k l) * star (V i j) =
        star (V i j * V k l * star (V i l) * star (V k j)) := by
    simp only [star_mul', star_star]
    ring
  rw [hstar, Complex.star_def, Complex.conj_im]

lemma jarlskogQuartet_swap_cols (V : Matrix (Fin 3) (Fin 3) ℂ) (i j k l : Fin 3) :
    jarlskogQuartet V i l k j = -jarlskogQuartet V i j k l := by
  unfold jarlskogQuartet
  have hstar :
      V i l * V k j * star (V i j) * star (V k l) =
        star (V i j * V k l * star (V i l) * star (V k j)) := by
    simp only [star_mul', star_star]
    ring
  rw [hstar, Complex.star_def, Complex.conj_im]

lemma complex_mul_star_im_zero (z w : ℂ) :
    (z * star z * (w * star w)).im = 0 := by
  simp [Complex.mul_im]
  ring

lemma row_orthog_im_sum {V : Matrix (Fin 3) (Fin 3) ℂ} (hright : V * Vᴴ = 1)
    {i k : Fin 3} (hik : i ≠ k) (j : Fin 3) :
    ∑ m : Fin 3, jarlskogQuartet V i j k m = 0 := by
  have horth : (V * Vᴴ) k i = 0 := by
    rw [hright, Matrix.one_apply_ne (Ne.symm hik)]
  have hsum_zero : V i j * star (V k j) * (V * Vᴴ) k i = 0 := by
    rw [horth, mul_zero]
  have hexpand : V i j * star (V k j) * (V * Vᴴ) k i =
      ∑ m : Fin 3, V i j * V k m * star (V i m) * star (V k j) := by
    rw [Matrix.mul_apply, Finset.mul_sum]
    refine Finset.sum_congr rfl fun m _ => ?_
    simp only [Matrix.conjTranspose_apply]
    ring
  rw [hexpand] at hsum_zero
  have him := congrArg Complex.im hsum_zero
  simp only [Complex.zero_im, Complex.im_sum] at him
  exact him

lemma col_orthog_im_sum {V : Matrix (Fin 3) (Fin 3) ℂ} (hleft : Vᴴ * V = 1)
    {j l : Fin 3} (hjl : j ≠ l) (i : Fin 3) :
    ∑ m : Fin 3, jarlskogQuartet V i j m l = 0 := by
  have horth : (Vᴴ * V) j l = 0 := by
    rw [hleft, Matrix.one_apply_ne hjl]
  have hsum_zero : V i j * star (V i l) * (Vᴴ * V) j l = 0 := by
    rw [horth, mul_zero]
  have hexpand : V i j * star (V i l) * (Vᴴ * V) j l =
      ∑ m : Fin 3, V i j * V m l * star (V i l) * star (V m j) := by
    rw [Matrix.mul_apply, Finset.mul_sum]
    refine Finset.sum_congr rfl fun m _ => ?_
    simp only [Matrix.conjTranspose_apply]
    ring
  rw [hexpand] at hsum_zero
  have him := congrArg Complex.im hsum_zero
  simp only [Complex.zero_im, Complex.im_sum] at him
  exact him

lemma jarlskogQuartet_diag_col (V : Matrix (Fin 3) (Fin 3) ℂ) (i j k : Fin 3) :
    jarlskogQuartet V i j k j = 0 := by
  unfold jarlskogQuartet
  have hrew : V i j * V k j * star (V i j) * star (V k j) =
      V i j * star (V i j) * (V k j * star (V k j)) := by ring
  rw [hrew]
  exact complex_mul_star_im_zero (V i j) (V k j)

lemma jarlskogQuartet_diag_row (V : Matrix (Fin 3) (Fin 3) ℂ) (i j l : Fin 3) :
    jarlskogQuartet V i j i l = 0 := by
  unfold jarlskogQuartet
  have hrew : V i j * V i l * star (V i l) * star (V i j) =
      V i j * star (V i j) * (V i l * star (V i l)) := by ring
  rw [hrew]
  exact complex_mul_star_im_zero (V i j) (V i l)

/-- Exact unitarity-triangle quartet equality for ANY unitary `3 × 3` complex matrix. -/
theorem jarlskogQuartet_unitary_transitions {V : Matrix (Fin 3) (Fin 3) ℂ}
    (hleft : Vᴴ * V = 1) (hright : V * Vᴴ = 1) :
    jarlskogQuartet V 0 0 1 2 = -jarlskogQuartet V 0 0 1 1 ∧
    jarlskogQuartet V 0 1 1 2 = jarlskogQuartet V 0 0 1 1 ∧
    jarlskogQuartet V 1 1 2 2 = jarlskogQuartet V 0 0 1 1 ∧
    jarlskogQuartet V 0 0 2 2 = jarlskogQuartet V 0 0 1 1 ∧
    jarlskogQuartet V 0 0 2 1 = -jarlskogQuartet V 0 0 1 1 := by
  have hr01_0 := row_orthog_im_sum hright (by decide : (0 : Fin 3) ≠ 1) 0
  rw [Fin.sum_univ_three, jarlskogQuartet_diag_col] at hr01_0
  have h0012 : jarlskogQuartet V 0 0 1 2 = -jarlskogQuartet V 0 0 1 1 := by linarith
  have hr01_1 := row_orthog_im_sum hright (by decide : (0 : Fin 3) ≠ 1) 1
  rw [Fin.sum_univ_three, jarlskogQuartet_diag_col, jarlskogQuartet_swap_cols V 0 0 1 1] at hr01_1
  have h0112 : jarlskogQuartet V 0 1 1 2 = jarlskogQuartet V 0 0 1 1 := by linarith
  have hc12_1 := col_orthog_im_sum hleft (by decide : (1 : Fin 3) ≠ 2) 1
  rw [Fin.sum_univ_three, jarlskogQuartet_diag_row, jarlskogQuartet_swap_rows V 0 1 1 2] at hc12_1
  have h1122 : jarlskogQuartet V 1 1 2 2 = jarlskogQuartet V 0 0 1 1 := by linarith
  have hc02_0 := col_orthog_im_sum hleft (by decide : (0 : Fin 3) ≠ 2) 0
  rw [Fin.sum_univ_three, jarlskogQuartet_diag_row] at hc02_0
  have h0022 : jarlskogQuartet V 0 0 2 2 = jarlskogQuartet V 0 0 1 1 := by linarith
  have hc01_0 := col_orthog_im_sum hleft (by decide : (0 : Fin 3) ≠ 1) 0
  rw [Fin.sum_univ_three, jarlskogQuartet_diag_row] at hc01_0
  have h0021 : jarlskogQuartet V 0 0 2 1 = -jarlskogQuartet V 0 0 1 1 := by linarith
  exact ⟨h0012, h0112, h1122, h0022, h0021⟩

/-- `2-3` real rotation factor of the standard PDG CKM matrix. -/
def rot23 (θ₂₃ : ℝ) : Matrix (Fin 3) (Fin 3) ℂ :=
  !![1, 0, 0;
     0, (Real.cos θ₂₃ : ℂ), (Real.sin θ₂₃ : ℂ);
     0, -(Real.sin θ₂₃ : ℂ), (Real.cos θ₂₃ : ℂ)]

/-- `1-3` complex CP-phase rotation factor of the standard PDG CKM matrix. -/
def phaseRot13 (θ₁₃ δ : ℝ) : Matrix (Fin 3) (Fin 3) ℂ :=
  !![(Real.cos θ₁₃ : ℂ), 0, (Real.sin θ₁₃ : ℂ) * Complex.exp (-(Complex.I * δ));
     0, 1, 0;
     -(Real.sin θ₁₃ : ℂ) * Complex.exp (Complex.I * δ), 0, (Real.cos θ₁₃ : ℂ)]

/-- `1-2` real rotation factor of the standard PDG CKM matrix. -/
def rot12 (θ₁₂ : ℝ) : Matrix (Fin 3) (Fin 3) ℂ :=
  !![(Real.cos θ₁₂ : ℂ), (Real.sin θ₁₂ : ℂ), 0;
     -(Real.sin θ₁₂ : ℂ), (Real.cos θ₁₂ : ℂ), 0;
     0, 0, 1]

/-- Exact standard PDG `3 × 3` CKM matrix `V = R₂₃(θ₂₃) U₁₃(θ₁₃, δ) R₁₂(θ₁₂)`. -/
def ckmStandard (θ₁₂ θ₂₃ θ₁₃ δ : ℝ) : Matrix (Fin 3) (Fin 3) ℂ :=
  rot23 θ₂₃ * phaseRot13 θ₁₃ δ * rot12 θ₁₂

lemma complex_cos_sq_add_sin_sq (θ : ℝ) :
    (Real.cos θ : ℂ) ^ 2 + (Real.sin θ : ℂ) ^ 2 = 1 := by
  exact_mod_cast Real.cos_sq_add_sin_sq θ

lemma rot23_unitary (θ : ℝ) :
    (rot23 θ)ᴴ * rot23 θ = 1 ∧ rot23 θ * (rot23 θ)ᴴ = 1 := by
  have hcs := complex_cos_sq_add_sin_sq θ
  set c : ℝ := Real.cos θ
  set s : ℝ := Real.sin θ
  have hrot : rot23 θ = !![(1 : ℂ), 0, 0; 0, (c : ℂ), (s : ℂ); 0, -(s : ℂ), (c : ℂ)] := rfl
  rw [hrot]
  constructor <;>
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_three] <;>
      first | ring1 | linear_combination hcs

lemma rot12_unitary (θ : ℝ) :
    (rot12 θ)ᴴ * rot12 θ = 1 ∧ rot12 θ * (rot12 θ)ᴴ = 1 := by
  have hcs := complex_cos_sq_add_sin_sq θ
  set c : ℝ := Real.cos θ
  set s : ℝ := Real.sin θ
  have hrot : rot12 θ = !![(c : ℂ), (s : ℂ), 0; -(s : ℂ), (c : ℂ), 0; 0, 0, (1 : ℂ)] := rfl
  rw [hrot]
  constructor <;>
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_three] <;>
      first | ring1 | linear_combination hcs

lemma phaseRot13_unitary (θ δ : ℝ) :
    (phaseRot13 θ δ)ᴴ * phaseRot13 θ δ = 1 ∧ phaseRot13 θ δ * (phaseRot13 θ δ)ᴴ = 1 := by
  have hcs := complex_cos_sq_add_sin_sq θ
  have he := exp_I_mul_cancel δ
  set c : ℝ := Real.cos θ
  set s : ℝ := Real.sin θ
  set e : ℂ := Complex.exp (Complex.I * (δ : ℂ))
  set em : ℂ := Complex.exp (-(Complex.I * (δ : ℂ)))
  have hse : starRingEnd ℂ e = em := star_exp_I_mul_real δ
  have hsem : starRingEnd ℂ em = e := star_exp_neg_I_mul_real δ
  have hrot : phaseRot13 θ δ =
      !![(c : ℂ), 0, (s : ℂ) * em; 0, (1 : ℂ), 0; -(s : ℂ) * e, 0, (c : ℂ)] := rfl
  rw [hrot]
  constructor <;>
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_three, hse, hsem] <;>
      first | ring1 | linear_combination hcs + (s : ℂ) ^ 2 * he

/-- Exact unitarity of `ckmStandard θ₁₂ θ₂₃ θ₁₃ δ` for ALL real mixing angles and CP phase. -/
theorem ckmStandard_unitary (θ₁₂ θ₂₃ θ₁₃ δ : ℝ) :
    (ckmStandard θ₁₂ θ₂₃ θ₁₃ δ)ᴴ * ckmStandard θ₁₂ θ₂₃ θ₁₃ δ = 1 ∧
    ckmStandard θ₁₂ θ₂₃ θ₁₃ δ * (ckmStandard θ₁₂ θ₂₃ θ₁₃ δ)ᴴ = 1 := by
  obtain ⟨h23L, h23R⟩ := rot23_unitary θ₂₃
  obtain ⟨h13L, h13R⟩ := phaseRot13_unitary θ₁₃ δ
  obtain ⟨h12L, h12R⟩ := rot12_unitary θ₁₂
  unfold ckmStandard
  constructor
  · calc (rot23 θ₂₃ * phaseRot13 θ₁₃ δ * rot12 θ₁₂)ᴴ * (rot23 θ₂₃ * phaseRot13 θ₁₃ δ * rot12 θ₁₂)
        = (rot12 θ₁₂)ᴴ * ((phaseRot13 θ₁₃ δ)ᴴ * (((rot23 θ₂₃)ᴴ * rot23 θ₂₃) *
            phaseRot13 θ₁₃ δ)) * rot12 θ₁₂ := by
          simp only [Matrix.conjTranspose_mul, Matrix.mul_assoc]
      _ = (rot12 θ₁₂)ᴴ * ((phaseRot13 θ₁₃ δ)ᴴ * phaseRot13 θ₁₃ δ) * rot12 θ₁₂ := by
          rw [h23L, Matrix.one_mul]
      _ = (rot12 θ₁₂)ᴴ * rot12 θ₁₂ := by rw [h13L, Matrix.mul_one]
      _ = 1 := h12L
  · calc (rot23 θ₂₃ * phaseRot13 θ₁₃ δ * rot12 θ₁₂) * (rot23 θ₂₃ * phaseRot13 θ₁₃ δ * rot12 θ₁₂)ᴴ
        = rot23 θ₂₃ * (phaseRot13 θ₁₃ δ * ((rot12 θ₁₂ * (rot12 θ₁₂)ᴴ) *
            (phaseRot13 θ₁₃ δ)ᴴ)) * (rot23 θ₂₃)ᴴ := by
          simp only [Matrix.conjTranspose_mul, Matrix.mul_assoc]
      _ = rot23 θ₂₃ * (phaseRot13 θ₁₃ δ * (phaseRot13 θ₁₃ δ)ᴴ) * (rot23 θ₂₃)ᴴ := by
          rw [h12R, Matrix.one_mul]
      _ = rot23 θ₂₃ * (rot23 θ₂₃)ᴴ := by rw [h13R, Matrix.mul_one]
      _ = 1 := h23R

/-- Exact textbook PDG Jarlskog closed form for `ckmStandard`. -/
theorem jarlskogQuartet_ckmStandard (θ₁₂ θ₂₃ θ₁₃ δ : ℝ) :
    jarlskogQuartet (ckmStandard θ₁₂ θ₂₃ θ₁₃ δ) 0 0 1 1 =
      Real.sin θ₁₂ * Real.cos θ₁₂ * Real.sin θ₂₃ * Real.cos θ₂₃ *
        Real.sin θ₁₃ * (Real.cos θ₁₃) ^ 2 * Real.sin δ := by
  obtain ⟨hL, hR⟩ := ckmStandard_unitary θ₁₂ θ₂₃ θ₁₃ δ
  have htrans := (jarlskogQuartet_unitary_transitions hL hR).2.1
  rw [← htrans]
  unfold jarlskogQuartet
  have h01 : ckmStandard θ₁₂ θ₂₃ θ₁₃ δ 0 1 = (Real.sin θ₁₂ : ℂ) * (Real.cos θ₁₃ : ℂ) := by
    simp [ckmStandard, rot23, phaseRot13, rot12, Matrix.mul_apply, Fin.sum_univ_three]
    ring
  have h12 : ckmStandard θ₁₂ θ₂₃ θ₁₃ δ 1 2 = (Real.sin θ₂₃ : ℂ) * (Real.cos θ₁₃ : ℂ) := by
    simp [ckmStandard, rot23, phaseRot13, rot12, Matrix.mul_apply, Fin.sum_univ_three]
  have h02 : ckmStandard θ₁₂ θ₂₃ θ₁₃ δ 0 2 =
      (Real.sin θ₁₃ : ℂ) * Complex.exp (-(Complex.I * (δ : ℂ))) := by
    simp [ckmStandard, rot23, phaseRot13, rot12, Matrix.mul_apply, Fin.sum_univ_three]
  have h11 : ckmStandard θ₁₂ θ₂₃ θ₁₃ δ 1 1 =
      (Real.cos θ₁₂ : ℂ) * (Real.cos θ₂₃ : ℂ) -
        (Real.sin θ₁₂ : ℂ) * (Real.sin θ₂₃ : ℂ) * (Real.sin θ₁₃ : ℂ) *
          Complex.exp (Complex.I * (δ : ℂ)) := by
    simp [ckmStandard, rot23, phaseRot13, rot12, Matrix.mul_apply, Fin.sum_univ_three]
    ring
  rw [h01, h12, h02, h11]
  have he := exp_I_mul_cancel δ
  have hval :
      (Real.sin θ₁₂ : ℂ) * (Real.cos θ₁₃ : ℂ) * ((Real.sin θ₂₃ : ℂ) * (Real.cos θ₁₃ : ℂ)) *
        star ((Real.sin θ₁₃ : ℂ) * Complex.exp (-(Complex.I * (δ : ℂ)))) *
        star ((Real.cos θ₁₂ : ℂ) * (Real.cos θ₂₃ : ℂ) -
          (Real.sin θ₁₂ : ℂ) * (Real.sin θ₂₃ : ℂ) * (Real.sin θ₁₃ : ℂ) *
            Complex.exp (Complex.I * (δ : ℂ))) =
      ((Real.sin θ₁₂ * Real.cos θ₁₂ * Real.sin θ₂₃ * Real.cos θ₂₃ *
          Real.sin θ₁₃ * (Real.cos θ₁₃) ^ 2 : ℝ) : ℂ) * Complex.exp (Complex.I * (δ : ℂ)) -
        ((Real.sin θ₁₂ ^ 2 * Real.sin θ₂₃ ^ 2 * Real.sin θ₁₃ ^ 2 * Real.cos θ₁₃ ^ 2 : ℝ) : ℂ) := by
    simp only [star_sub, star_mul, star_exp_I_mul_real, star_exp_neg_I_mul_real,
      Complex.star_def, Complex.conj_ofReal, Complex.ofReal_mul, Complex.ofReal_pow]
    linear_combination
      -((Real.sin θ₁₂ : ℂ) ^ 2 * (Real.sin θ₂₃ : ℂ) ^ 2 *
        (Real.sin θ₁₃ : ℂ) ^ 2 * (Real.cos θ₁₃ : ℂ) ^ 2) * he
  rw [hval]
  have him_exp : (Complex.exp (Complex.I * (δ : ℂ))).im = Real.sin δ := by
    rw [mul_comm, Complex.exp_mul_I, Complex.add_im, ← Complex.ofReal_cos, Complex.ofReal_im,
      zero_add, ← Complex.ofReal_sin, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
      Complex.I_re, Complex.I_im]
    ring
  rw [Complex.sub_im, Complex.ofReal_im, sub_zero, Complex.mul_im, Complex.ofReal_re,
    Complex.ofReal_im, him_exp]
  ring

lemma abs_sin_mul_cos_le_half (θ : ℝ) : |Real.sin θ * Real.cos θ| ≤ 1 / 2 := by
  rw [abs_mul]
  have hsq : (|Real.sin θ| - |Real.cos θ|) ^ 2 ≥ 0 := sq_nonneg _
  have hsc : |Real.sin θ| ^ 2 + |Real.cos θ| ^ 2 = 1 := by
    rw [sq_abs, sq_abs]
    exact Real.sin_sq_add_cos_sq θ
  nlinarith

lemma abs_sin_mul_cos_sq_le (θ : ℝ) :
    |Real.sin θ * (Real.cos θ) ^ 2| ≤ 2 / (3 * Real.sqrt 3) := by
  have hsqrt3_pos : 0 < Real.sqrt 3 := Real.sqrt_pos.mpr (by norm_num)
  have hrhs_nonneg : 0 ≤ 2 / (3 * Real.sqrt 3) := by positivity
  have hcs : (Real.cos θ) ^ 2 = 1 - (Real.sin θ) ^ 2 := Real.cos_sq' θ
  have hs_le : (Real.sin θ) ^ 2 ≤ 1 := Real.sin_sq_le_one θ
  have hsq_bound : (|Real.sin θ * (Real.cos θ) ^ 2|) ^ 2 ≤ (2 / (3 * Real.sqrt 3)) ^ 2 := by
    rw [sq_abs, mul_pow, hcs]
    have hrhs_sq : (2 / (3 * Real.sqrt 3)) ^ 2 = 4 / 27 := by
      rw [div_pow, mul_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 3)]
      norm_num
    rw [hrhs_sq]
    have hdiff : (4 : ℝ) / 27 - (Real.sin θ) ^ 2 * (1 - (Real.sin θ) ^ 2) ^ 2 =
        ((3 * (Real.sin θ) ^ 2 - 1) ^ 2 * (4 - 3 * (Real.sin θ) ^ 2)) / 27 := by ring
    have hnonneg : 0 ≤ ((3 * (Real.sin θ) ^ 2 - 1) ^ 2 * (4 - 3 * (Real.sin θ) ^ 2)) / 27 := by
      apply div_nonneg (mul_nonneg (sq_nonneg _) (by linarith)) (by norm_num)
    linarith
  nlinarith [abs_nonneg (Real.sin θ * (Real.cos θ) ^ 2)]

/-- **Universal Jarlskog Ceiling:** `|J| ≤ 1 / (6 √3)` for ALL real mixing angles and CP phase. -/
theorem jarlskogQuartet_ckmStandard_le_universal_ceiling (θ₁₂ θ₂₃ θ₁₃ δ : ℝ) :
    |jarlskogQuartet (ckmStandard θ₁₂ θ₂₃ θ₁₃ δ) 0 0 1 1| ≤ 1 / (6 * Real.sqrt 3) := by
  rw [jarlskogQuartet_ckmStandard]
  have hrew : Real.sin θ₁₂ * Real.cos θ₁₂ * Real.sin θ₂₃ * Real.cos θ₂₃ *
      Real.sin θ₁₃ * (Real.cos θ₁₃) ^ 2 * Real.sin δ =
      (Real.sin θ₁₂ * Real.cos θ₁₂) * (Real.sin θ₂₃ * Real.cos θ₂₃) *
        (Real.sin θ₁₃ * (Real.cos θ₁₃) ^ 2) * Real.sin δ := by ring
  rw [hrew, abs_mul, abs_mul, abs_mul]
  have h1 := abs_sin_mul_cos_le_half θ₁₂
  have h2 := abs_sin_mul_cos_le_half θ₂₃
  have h3 := abs_sin_mul_cos_sq_le θ₁₃
  have h4 : |Real.sin δ| ≤ 1 := Real.abs_sin_le_one δ
  have h12 : |Real.sin θ₁₂ * Real.cos θ₁₂| * |Real.sin θ₂₃ * Real.cos θ₂₃| ≤ (1 / 2) * (1 / 2) :=
    mul_le_mul h1 h2 (abs_nonneg _) (by norm_num)
  have h123 : |Real.sin θ₁₂ * Real.cos θ₁₂| * |Real.sin θ₂₃ * Real.cos θ₂₃| *
      |Real.sin θ₁₃ * (Real.cos θ₁₃) ^ 2| ≤ ((1 / 2) * (1 / 2)) * (2 / (3 * Real.sqrt 3)) :=
    mul_le_mul h12 h3 (abs_nonneg _) (by norm_num)
  have h1234 : |Real.sin θ₁₂ * Real.cos θ₁₂| * |Real.sin θ₂₃ * Real.cos θ₂₃| *
      |Real.sin θ₁₃ * (Real.cos θ₁₃) ^ 2| * |Real.sin δ| ≤
      (((1 / 2) * (1 / 2)) * (2 / (3 * Real.sqrt 3))) * 1 :=
    mul_le_mul h123 h4 (abs_nonneg _) (by positivity)
  have hsimp : (((1 / 2 : ℝ) * (1 / 2)) * (2 / (3 * Real.sqrt 3))) * 1 =
      1 / (6 * Real.sqrt 3) := by
    have hsqrt3 : Real.sqrt 3 ≠ 0 := (Real.sqrt_pos.mpr (by norm_num)).ne'
    field_simp [hsqrt3]
    ring
  linarith

/-- Concrete hierarchical warped mixing witness (`λ = 1 / 5`, `δ = π / 2`):
`1 / 20000 < J < 1 / 15000`. -/
theorem jarlskogQuartet_hierarchical_witness :
    let J := jarlskogQuartet (ckmStandard (Real.arcsin (1 / 5)) (Real.arcsin (1 / 25))
      (Real.arcsin (1 / 125)) (Real.pi / 2)) 0 0 1 1
    (1 / 20000 : ℝ) < J ∧ J < 1 / 15000 := by
  dsimp only
  rw [jarlskogQuartet_ckmStandard,
    Real.sin_arcsin (by norm_num) (by norm_num),
    Real.sin_arcsin (by norm_num) (by norm_num),
    Real.sin_arcsin (by norm_num) (by norm_num),
    Real.cos_arcsin, Real.cos_arcsin, Real.cos_arcsin,
    Real.sin_pi_div_two, mul_one]
  rw [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 1 - (1 / 125 : ℝ) ^ 2)]
  have h24_lo : (48 / 50 : ℝ) < Real.sqrt (1 - (1 / 5 : ℝ) ^ 2) := by
    rw [Real.lt_sqrt (by norm_num)]
    norm_num
  have h24_hi : Real.sqrt (1 - (1 / 5 : ℝ) ^ 2) < (49 / 50 : ℝ) := by
    rw [Real.sqrt_lt' (by norm_num)]
    norm_num
  have h624_lo : (249 / 250 : ℝ) < Real.sqrt (1 - (1 / 25 : ℝ) ^ 2) := by
    rw [Real.lt_sqrt (by norm_num)]
    norm_num
  have h624_hi : Real.sqrt (1 - (1 / 25 : ℝ) ^ 2) < 1 := by
    rw [Real.sqrt_lt' (by norm_num)]
    norm_num
  have hprod_lo : (48 / 50 : ℝ) * (249 / 250) <
      Real.sqrt (1 - (1 / 5 : ℝ) ^ 2) * Real.sqrt (1 - (1 / 25 : ℝ) ^ 2) :=
    mul_lt_mul'' h24_lo h624_lo (by norm_num) (by norm_num)
  have hprod_hi : Real.sqrt (1 - (1 / 5 : ℝ) ^ 2) * Real.sqrt (1 - (1 / 25 : ℝ) ^ 2) <
      (49 / 50 : ℝ) * 1 :=
    mul_lt_mul'' h24_hi h624_hi (Real.sqrt_nonneg _) (Real.sqrt_nonneg _)
  have hrew : (1 / 5 : ℝ) * Real.sqrt (1 - (1 / 5 : ℝ) ^ 2) * (1 / 25) *
      Real.sqrt (1 - (1 / 25 : ℝ) ^ 2) * (1 / 125) * (1 - (1 / 125 : ℝ) ^ 2) =
      ((1 / 5 : ℝ) * (1 / 25) * (1 / 125) * (1 - (1 / 125 : ℝ) ^ 2)) *
        (Real.sqrt (1 - (1 / 5 : ℝ) ^ 2) * Real.sqrt (1 - (1 / 25 : ℝ) ^ 2)) := by ring
  rw [hrew]
  constructor <;> nlinarith

/-- **Part 2 Headline Theorem (Module 54, `.mathematics`):**
Exact `3 × 3` CKM unitarity, rephasing-invariant Jarlskog CP invariant, row/column swap
antisymmetry, unitarity-triangle quartet equality, standard PDG closed form, universal
`1 / (6 √3)` ceiling, and hierarchical warped mixing CP-violation witness (`λ = 1 / 5`). -/
theorem ckm_unitarity_jarlskog_invariance_and_cp_hierarchy :
    (∀ φu φd V i j k l,
      jarlskogQuartet (rephaseCKM φu φd V) i j k l = jarlskogQuartet V i j k l) ∧
    (∀ V, (∀ i j, (V i j).im = 0) → ∀ i j k l, jarlskogQuartet V i j k l = 0) ∧
    (∀ V i j k l,
      jarlskogQuartet V k j i l = -jarlskogQuartet V i j k l ∧
      jarlskogQuartet V i l k j = -jarlskogQuartet V i j k l) ∧
    (∀ V : Matrix (Fin 3) (Fin 3) ℂ, Vᴴ * V = 1 → V * Vᴴ = 1 →
      jarlskogQuartet V 0 0 1 2 = -jarlskogQuartet V 0 0 1 1 ∧
      jarlskogQuartet V 0 1 1 2 = jarlskogQuartet V 0 0 1 1 ∧
      jarlskogQuartet V 1 1 2 2 = jarlskogQuartet V 0 0 1 1 ∧
      jarlskogQuartet V 0 0 2 2 = jarlskogQuartet V 0 0 1 1 ∧
      jarlskogQuartet V 0 0 2 1 = -jarlskogQuartet V 0 0 1 1) ∧
    (∀ θ₁₂ θ₂₃ θ₁₃ δ : ℝ,
      (ckmStandard θ₁₂ θ₂₃ θ₁₃ δ)ᴴ * ckmStandard θ₁₂ θ₂₃ θ₁₃ δ = 1 ∧
      ckmStandard θ₁₂ θ₂₃ θ₁₃ δ * (ckmStandard θ₁₂ θ₂₃ θ₁₃ δ)ᴴ = 1 ∧
      jarlskogQuartet (ckmStandard θ₁₂ θ₂₃ θ₁₃ δ) 0 0 1 1 =
        Real.sin θ₁₂ * Real.cos θ₁₂ * Real.sin θ₂₃ * Real.cos θ₂₃ *
          Real.sin θ₁₃ * (Real.cos θ₁₃) ^ 2 * Real.sin δ ∧
      |jarlskogQuartet (ckmStandard θ₁₂ θ₂₃ θ₁₃ δ) 0 0 1 1| ≤ 1 / (6 * Real.sqrt 3)) ∧
    ((1 / 20000 : ℝ) < jarlskogQuartet (ckmStandard (Real.arcsin (1 / 5)) (Real.arcsin (1 / 25))
        (Real.arcsin (1 / 125)) (Real.pi / 2)) 0 0 1 1 ∧
      jarlskogQuartet (ckmStandard (Real.arcsin (1 / 5)) (Real.arcsin (1 / 25))
        (Real.arcsin (1 / 125)) (Real.pi / 2)) 0 0 1 1 < 1 / 15000) := by
  refine ⟨jarlskogQuartet_rephase_invariant,
    jarlskogQuartet_eq_zero_of_real,
    fun V i j k l => ⟨jarlskogQuartet_swap_rows V i j k l, jarlskogQuartet_swap_cols V i j k l⟩,
    fun _ hL hR => jarlskogQuartet_unitary_transitions hL hR,
    fun θ₁₂ θ₂₃ θ₁₃ δ =>
      ⟨(ckmStandard_unitary θ₁₂ θ₂₃ θ₁₃ δ).1,
       (ckmStandard_unitary θ₁₂ θ₂₃ θ₁₃ δ).2,
       jarlskogQuartet_ckmStandard θ₁₂ θ₂₃ θ₁₃ δ,
       jarlskogQuartet_ckmStandard_le_universal_ceiling θ₁₂ θ₂₃ θ₁₃ δ⟩,
    jarlskogQuartet_hierarchical_witness⟩

end CkmJarlskogCpViolation

/-! ## Part 3 — Exact Warped RS-GIM FCNC Universal-Piece Cancellation, Double-GIM Kaon `C₄` Parametric Scaling & Witness-B Spin-1 KK-Gluon `331×` Suppression Theorem -/

section WarpedRsGimFcnc

open Matrix

/-- Parametric scaling magnitude of the tree-level warped KK-gluon `Q₄` Wilson coefficient
expressed in terms of the four 1st/2nd generation IR-brane quark profiles `(fQ1, fQ2, fd1, fd2)`
(omitting sign, complex CP phase, and `O(1)` color-Fierz / KK-tower-sum / overlap prefactors). -/
def rsC4FromProfiles (g_s T M_KK fQ1 fQ2 fd1 fd2 : ℝ) : ℝ :=
  (g_s ^ 2 * T / M_KK ^ 2) * (fQ1 * fQ2 * fd1 * fd2)

/-- Double-GIM profile-independent parametric scaling magnitude of `C₄` expressed purely in terms
of the light quark masses `(m_d, m_s)`, EW VEV `v_EW ≈ 246 GeV` (`⟨H⟩ = v_EW / √2`, giving the
factor `2`), and 5D Yukawa scale `Y_star`. -/
def rsC4FromMasses (g_s T M_KK m_d m_s v_EW Y_star : ℝ) : ℝ :=
  (g_s ^ 2 * T / M_KK ^ 2) * (2 * m_d * m_s / (v_EW ^ 2 * Y_star ^ 2))

/-- Exact GIM universal-piece cancellation under arbitrary unitary flavor rotation `U`. -/
theorem gim_universal_piece_cancellation {U : Matrix (Fin 3) (Fin 3) ℂ} (hU : Uᴴ * U = 1)
    (α : ℂ) (d : Fin 3 → ℂ) :
    Uᴴ * (α • (1 : Matrix (Fin 3) (Fin 3) ℂ) + Matrix.diagonal d) * U =
      α • (1 : Matrix (Fin 3) (Fin 3) ℂ) + Uᴴ * Matrix.diagonal d * U ∧
    (∀ i j : Fin 3, i ≠ j →
      (Uᴴ * (α • (1 : Matrix (Fin 3) (Fin 3) ℂ) + Matrix.diagonal d) * U) i j =
        (Uᴴ * Matrix.diagonal d * U) i j) := by
  have hmat : Uᴴ * (α • (1 : Matrix (Fin 3) (Fin 3) ℂ) + Matrix.diagonal d) * U =
      α • (1 : Matrix (Fin 3) (Fin 3) ℂ) + Uᴴ * Matrix.diagonal d * U := by
    rw [Matrix.mul_add, Matrix.add_mul, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_one, hU]
  refine ⟨hmat, ?_⟩
  intro i j hij
  rw [hmat, Matrix.add_apply, Matrix.smul_apply, Matrix.one_apply_ne hij, smul_zero, zero_add]

/-- Exact double-GIM cancellation of all four bulk profiles `(fQ1, fQ2, fd1, fd2)` in `C₄`. -/
theorem rsC4_double_gim_profile_cancellation {g_s T M_KK fQ1 fQ2 fd1 fd2 m_d m_s v_EW Y_star : ℝ}
    (hv : v_EW ≠ 0) (hY : Y_star ≠ 0)
    (hmass : m_d * m_s = (v_EW ^ 2 / 2) * Y_star ^ 2 * (fQ1 * fQ2 * fd1 * fd2)) :
    rsC4FromProfiles g_s T M_KK fQ1 fQ2 fd1 fd2 =
      rsC4FromMasses g_s T M_KK m_d m_s v_EW Y_star := by
  unfold rsC4FromProfiles rsC4FromMasses
  congr 1
  have hmul : 2 * m_d * m_s = 2 * (m_d * m_s) := by ring
  rw [hmul, hmass]
  field_simp [hv, hY]

/-- Exact `1 / M_KK²` scaling ratio for `rsC4FromMasses`. -/
theorem rsC4FromMasses_scale_ratio {g_s T M₁ M₂ m_d m_s v_EW Y_star : ℝ}
    (hg : 0 < g_s) (hT : 0 < T) (hM₁ : 0 < M₁) (hM₂ : 0 < M₂)
    (hmd : 0 < m_d) (hms : 0 < m_s) (hv : 0 < v_EW) (hY : 0 < Y_star) :
    rsC4FromMasses g_s T M₂ m_d m_s v_EW Y_star /
      rsC4FromMasses g_s T M₁ m_d m_s v_EW Y_star = (M₁ / M₂) ^ 2 := by
  unfold rsC4FromMasses
  field_simp [hg.ne', hT.ne', hM₁.ne', hM₂.ne', hmd.ne', hms.ne', hv.ne', hY.ne']

/-- Exact perturbativity-vs-FCNC bound relating `M_KK` and `Y_star`. -/
theorem rsC4FromMasses_le_iff {g_s T M_KK m_d m_s v_EW Y_star C_max : ℝ}
    (hM : 0 < M_KK) (hv : 0 < v_EW) (hY : 0 < Y_star) (hC : 0 < C_max) :
    rsC4FromMasses g_s T M_KK m_d m_s v_EW Y_star ≤ C_max ↔
      (2 * g_s ^ 2 * T * m_d * m_s) / (v_EW ^ 2 * C_max) ≤ M_KK ^ 2 * Y_star ^ 2 := by
  unfold rsC4FromMasses
  have hM2 : 0 < M_KK ^ 2 := sq_pos_of_pos hM
  have hv2 : 0 < v_EW ^ 2 := sq_pos_of_pos hv
  have hY2 : 0 < Y_star ^ 2 := sq_pos_of_pos hY
  have hden1 : 0 < M_KK ^ 2 * (v_EW ^ 2 * Y_star ^ 2) := by positivity
  have hden2 : 0 < v_EW ^ 2 * C_max := by positivity
  have hrew : (g_s ^ 2 * T / M_KK ^ 2) * (2 * m_d * m_s / (v_EW ^ 2 * Y_star ^ 2)) =
      (2 * g_s ^ 2 * T * m_d * m_s) / (M_KK ^ 2 * (v_EW ^ 2 * Y_star ^ 2)) := by
    field_simp [hM.ne', hv.ne', hY.ne']
  rw [hrew, div_le_iff₀ hden1, div_le_iff₀ hden2]
  constructor <;> intro h <;> nlinarith

/-- **Part 3 Headline Theorem (Module 54, `.mathematics`):**
Exact warped RS-GIM FCNC universal-piece cancellation, double-GIM profile cancellation in the
parametric kaon `C₄` magnitude, exact `1 / M_KK²` scaling with spin-1 KK-gluon
(`m_{g^(1)} ≈ 2.45 Λ_IR`, distinct from the spin-2 KK-graviton scale `m_{G^(1)} ≈ 3.83 Λ_IR`
giving `85.3 TeV` / `25.2 TeV`) benchmarks against a `3 TeV` KK gluon — Witness B
(`Λ_IR = 22.27 TeV → m_{g^(1)} ≈ 54.6 TeV = 273 / 5`: `8281 / 25 > 331`) and Top `+grav`
(`Λ_IR = 6.575 TeV → m_{g^(1)} ≈ 16.1 TeV = 161 / 10`: `25921 / 900 > 28`) — and exact
perturbativity-vs-FCNC tradeoff bound. -/
theorem warped_rs_gim_fcnc_cancellation_and_witness_b_scaling :
    (∀ (U : Matrix (Fin 3) (Fin 3) ℂ) (α : ℂ) (d : Fin 3 → ℂ), Uᴴ * U = 1 →
      Uᴴ * (α • (1 : Matrix (Fin 3) (Fin 3) ℂ) + Matrix.diagonal d) * U =
        α • (1 : Matrix (Fin 3) (Fin 3) ℂ) + Uᴴ * Matrix.diagonal d * U ∧
      (∀ i j : Fin 3, i ≠ j →
        (Uᴴ * (α • (1 : Matrix (Fin 3) (Fin 3) ℂ) + Matrix.diagonal d) * U) i j =
          (Uᴴ * Matrix.diagonal d * U) i j)) ∧
    (∀ g_s T M_KK fQ1 fQ2 fd1 fd2 m_d m_s v_EW Y_star : ℝ,
      v_EW ≠ 0 → Y_star ≠ 0 →
      m_d * m_s = (v_EW ^ 2 / 2) * Y_star ^ 2 * (fQ1 * fQ2 * fd1 * fd2) →
      rsC4FromProfiles g_s T M_KK fQ1 fQ2 fd1 fd2 =
        rsC4FromMasses g_s T M_KK m_d m_s v_EW Y_star) ∧
    (∀ g_s T M₁ M₂ m_d m_s v_EW Y_star : ℝ,
      0 < g_s → 0 < T → 0 < M₁ → 0 < M₂ → 0 < m_d → 0 < m_s → 0 < v_EW → 0 < Y_star →
      rsC4FromMasses g_s T M₂ m_d m_s v_EW Y_star /
        rsC4FromMasses g_s T M₁ m_d m_s v_EW Y_star = (M₁ / M₂) ^ 2) ∧
    (∀ g_s T m_d m_s v_EW Y_star : ℝ,
      0 < g_s → 0 < T → 0 < m_d → 0 < m_s → 0 < v_EW → 0 < Y_star →
      rsC4FromMasses g_s T 3 m_d m_s v_EW Y_star /
        rsC4FromMasses g_s T (273 / 5) m_d m_s v_EW Y_star = 8281 / 25 ∧
      (331 : ℝ) < rsC4FromMasses g_s T 3 m_d m_s v_EW Y_star /
        rsC4FromMasses g_s T (273 / 5) m_d m_s v_EW Y_star ∧
      rsC4FromMasses g_s T 3 m_d m_s v_EW Y_star /
        rsC4FromMasses g_s T (161 / 10) m_d m_s v_EW Y_star = 25921 / 900 ∧
      (28 : ℝ) < rsC4FromMasses g_s T 3 m_d m_s v_EW Y_star /
        rsC4FromMasses g_s T (161 / 10) m_d m_s v_EW Y_star) ∧
    (∀ g_s T M_KK m_d m_s v_EW Y_star C_max : ℝ,
      0 < M_KK → 0 < v_EW → 0 < Y_star → 0 < C_max →
      (rsC4FromMasses g_s T M_KK m_d m_s v_EW Y_star ≤ C_max ↔
        (2 * g_s ^ 2 * T * m_d * m_s) / (v_EW ^ 2 * C_max) ≤ M_KK ^ 2 * Y_star ^ 2)) := by
  refine ⟨fun _ α d hU => gim_universal_piece_cancellation hU α d,
    fun _ _ _ _ _ _ _ _ _ _ _ hv hY hmass => rsC4_double_gim_profile_cancellation hv hY hmass,
    fun _ _ _ _ _ _ _ _ hg hT hM1 hM2 hmd hms hv hY =>
      rsC4FromMasses_scale_ratio hg hT hM1 hM2 hmd hms hv hY,
    ?_,
    fun _ _ _ _ _ _ _ _ hM hv hY hC => rsC4FromMasses_le_iff hM hv hY hC⟩
  intro g_s T m_d m_s v_EW Y_star hg hT hmd hms hv hY
  have hB := rsC4FromMasses_scale_ratio hg hT (by norm_num : (0 : ℝ) < 273 / 5)
    (by norm_num : (0 : ℝ) < 3) hmd hms hv hY
  have hTgrav := rsC4FromMasses_scale_ratio hg hT (by norm_num : (0 : ℝ) < 161 / 10)
    (by norm_num : (0 : ℝ) < 3) hmd hms hv hY
  rw [hB, hTgrav]
  exact ⟨by norm_num, by norm_num, by norm_num, by norm_num⟩

end WarpedRsGimFcnc

/-! ## Part 4 — Rooted `Spine.clr` & `Coherence Capital` Warped Flavor Hierarchy Bridge -/

section ClrWarpedFlavorHierarchyBridge

/-- Exact closed-form power-law flavor profile evaluated at Module 53's Goldberger–Wise throat
thickness `kL_GW ε K_UV K_IR` for any `c ≠ 1 / 2`. -/
theorem fIRSq_at_kL_GW_ne_half {ε K_UV K_IR c : ℝ}
    (hε : 0 < ε) (hIR : 0 < K_IR) (hord : K_IR < K_UV) (hc : c ≠ 1 / 2) :
    fIRSq c (kL_GW ε K_UV K_IR) =
      (1 - 2 * c) / (1 - (K_IR / K_UV) ^ ((1 - 2 * c) / ε)) := by
  have hUV : 0 < K_UV := lt_trans hIR hord
  unfold fIRSq
  rw [if_neg hc]
  congr 2
  rw [Real.rpow_def_of_pos (div_pos hIR hUV)]
  congr 1
  unfold kL_GW
  rw [Real.log_div hIR.ne' hUV.ne', Real.log_div hUV.ne' hIR.ne']
  field_simp [hε.ne']
  ring

/-- Exact closed-form UV-localized power-law profile at `kL_GW ε K_UV K_IR` (`c > 1 / 2`). -/
theorem fIRSq_at_kL_GW_uv {ε K_UV K_IR c : ℝ}
    (hε : 0 < ε) (hIR : 0 < K_IR) (hord : K_IR < K_UV) (hc : 1 / 2 < c) :
    fIRSq c (kL_GW ε K_UV K_IR) =
      (2 * c - 1) / ((K_UV / K_IR) ^ ((2 * c - 1) / ε) - 1) := by
  have hUV : 0 < K_UV := lt_trans hIR hord
  rw [fIRSq_uv_eq hc]
  congr 2
  rw [Real.rpow_def_of_pos (div_pos hUV hIR)]
  congr 1
  unfold kL_GW
  field_simp [hε.ne']

lemma exp_ratio_hasDerivAt_pos {a b T : ℝ} (ha : 0 < a) (hb : 0 < b) (hT : 0 < T) :
    HasDerivAt (fun t : ℝ => (Real.exp (a * t) - 1) / (1 - Real.exp (-(b * t))))
      ((Real.exp ((a - b) * T) * (a * Real.exp (b * T) + b * Real.exp (-(a * T)) - (a + b))) /
        (1 - Real.exp (-(b * T))) ^ 2) T ∧
    0 < (Real.exp ((a - b) * T) * (a * Real.exp (b * T) + b * Real.exp (-(a * T)) - (a + b))) /
      (1 - Real.exp (-(b * T))) ^ 2 := by
  have hden_pos : 0 < 1 - Real.exp (-(b * T)) := by
    have : Real.exp (-(b * T)) < 1 := Real.exp_lt_one_iff.mpr (by nlinarith)
    linarith
  have hnum : HasDerivAt (fun t : ℝ => Real.exp (a * t) - 1) (a * Real.exp (a * T)) T := by
    have hlin : HasDerivAt (fun t : ℝ => a * t) a T := by
      simpa using (hasDerivAt_id T).const_mul a
    convert hlin.exp.sub_const 1 using 1
    ring
  have hden : HasDerivAt (fun t : ℝ => 1 - Real.exp (-(b * t)))
      (b * Real.exp (-(b * T))) T := by
    have hlin : HasDerivAt (fun t : ℝ => -(b * t)) (-b) T := by
      simpa using ((hasDerivAt_id T).const_mul b).fun_neg
    convert (hasDerivAt_const T (1 : ℝ)).sub hlin.exp using 1
    ring
  have hq := hnum.fun_div hden hden_pos.ne'
  have hnum_eq :
      a * Real.exp (a * T) * (1 - Real.exp (-(b * T))) -
        (Real.exp (a * T) - 1) * (b * Real.exp (-(b * T))) =
      Real.exp ((a - b) * T) *
        (a * Real.exp (b * T) + b * Real.exp (-(a * T)) - (a + b)) := by
    have h1 : Real.exp ((a - b) * T) * Real.exp (b * T) = Real.exp (a * T) := by
      rw [← Real.exp_add]; congr 1; ring
    have h2 : Real.exp ((a - b) * T) * Real.exp (-(a * T)) = Real.exp (-(b * T)) := by
      rw [← Real.exp_add]; congr 1; ring
    have h3 : Real.exp (a * T) * Real.exp (-(b * T)) = Real.exp ((a - b) * T) := by
      rw [← Real.exp_add]; congr 1; ring
    calc a * Real.exp (a * T) * (1 - Real.exp (-(b * T))) -
          (Real.exp (a * T) - 1) * (b * Real.exp (-(b * T)))
        = a * Real.exp (a * T) + b * Real.exp (-(b * T)) -
          (a + b) * (Real.exp (a * T) * Real.exp (-(b * T))) := by ring
      _ = a * (Real.exp ((a - b) * T) * Real.exp (b * T)) +
          b * (Real.exp ((a - b) * T) * Real.exp (-(a * T))) -
          (a + b) * Real.exp ((a - b) * T) := by rw [h1, h2, h3]
      _ = Real.exp ((a - b) * T) *
          (a * Real.exp (b * T) + b * Real.exp (-(a * T)) - (a + b)) := by ring
  have hderiv : HasDerivAt (fun t : ℝ => (Real.exp (a * t) - 1) / (1 - Real.exp (-(b * t))))
      ((Real.exp ((a - b) * T) * (a * Real.exp (b * T) + b * Real.exp (-(a * T)) - (a + b))) /
        (1 - Real.exp (-(b * T))) ^ 2) T := by
    convert hq using 1
    rw [hnum_eq]
  have hbrack_pos : 0 < a * Real.exp (b * T) + b * Real.exp (-(a * T)) - (a + b) := by
    have hbT : b * T ≠ 0 := (mul_pos hb hT).ne'
    have haT : -(a * T) ≠ 0 := neg_ne_zero.mpr (mul_pos ha hT).ne'
    have h1 : b * T + 1 < Real.exp (b * T) := Real.add_one_lt_exp hbT
    have h2 : -(a * T) + 1 < Real.exp (-(a * T)) := Real.add_one_lt_exp haT
    have hm1 : a * (b * T + 1) < a * Real.exp (b * T) := mul_lt_mul_of_pos_left h1 ha
    have hm2 : b * (-(a * T) + 1) < b * Real.exp (-(a * T)) := mul_lt_mul_of_pos_left h2 hb
    linarith
  have hpos : 0 < (Real.exp ((a - b) * T) *
      (a * Real.exp (b * T) + b * Real.exp (-(a * T)) - (a + b))) /
      (1 - Real.exp (-(b * T))) ^ 2 :=
    div_pos (mul_pos (Real.exp_pos _) hbrack_pos) (sq_pos_of_pos hden_pos)
  exact ⟨hderiv, hpos⟩

/-- Exact strict monotonicity of the warped IR/UV flavor hierarchy ratio `fIRSq c_IR T / fIRSq c_UV T`
in throat thickness `T > 0` for ALL `c_IR < 1 / 2` and `c_UV > 1 / 2`. -/
theorem fIRSq_hierarchy_ratio_strictMono {c_IR c_UV T₁ T₂ : ℝ}
    (hcIR : c_IR < 1 / 2) (hcUV : 1 / 2 < c_UV) (hT₁ : 0 < T₁) (hT : T₁ < T₂) :
    fIRSq c_IR T₁ / fIRSq c_UV T₁ < fIRSq c_IR T₂ / fIRSq c_UV T₂ := by
  set a : ℝ := 2 * c_UV - 1
  set b : ℝ := 1 - 2 * c_IR
  have ha : 0 < a := by dsimp only [a]; linarith
  have hb : 0 < b := by dsimp only [b]; linarith
  have hratio_eq : ∀ T : ℝ, 0 < T →
      fIRSq c_IR T / fIRSq c_UV T =
        (b / a) * ((Real.exp (a * T) - 1) / (1 - Real.exp (-(b * T)))) := by
    intro T hTpos
    have hIR_eq : fIRSq c_IR T = b / (1 - Real.exp (-(b * T))) := by
      unfold fIRSq
      rw [if_neg (ne_of_lt hcIR)]
      have hneg : -(1 - 2 * c_IR) * T = -(b * T) := by dsimp only [b]; ring
      rw [hneg]
    have hUV_eq : fIRSq c_UV T = a / (Real.exp (a * T) - 1) := fIRSq_uv_eq hcUV
    rw [hIR_eq, hUV_eq]
    have hden1 : 1 - Real.exp (-(b * T)) ≠ 0 := by
      have : Real.exp (-(b * T)) < 1 := Real.exp_lt_one_iff.mpr (by nlinarith)
      linarith
    have hden2 : Real.exp (a * T) - 1 ≠ 0 := by
      have : 1 < Real.exp (a * T) := Real.one_lt_exp_iff.mpr (by nlinarith)
      linarith
    field_simp [ha.ne', hb.ne', hden1, hden2]
  rw [hratio_eq T₁ hT₁, hratio_eq T₂ (lt_trans hT₁ hT)]
  have hmono : StrictMonoOn
      (fun t : ℝ => (Real.exp (a * t) - 1) / (1 - Real.exp (-(b * t)))) (Set.Ioi 0) := by
    apply strictMonoOn_of_deriv_pos (convex_Ioi (0 : ℝ))
    · intro t ht
      exact (exp_ratio_hasDerivAt_pos ha hb ht).1.continuousAt.continuousWithinAt
    · intro t ht
      rw [interior_Ioi] at ht
      have h := exp_ratio_hasDerivAt_pos ha hb ht
      rw [h.1.deriv]
      exact h.2
  exact mul_lt_mul_of_pos_left (hmono hT₁ (lt_trans hT₁ hT) hT) (div_pos hb ha)

lemma fIRSq_uv_strictAnti_T {c_UV T₁ T₂ : ℝ} (hcUV : 1 / 2 < c_UV) (hT₁ : 0 < T₁) (hT : T₁ < T₂) :
    fIRSq c_UV T₂ < fIRSq c_UV T₁ := by
  rw [fIRSq_uv_eq hcUV, fIRSq_uv_eq hcUV]
  have ha : 0 < 2 * c_UV - 1 := by linarith
  have hden1_pos : 0 < Real.exp ((2 * c_UV - 1) * T₁) - 1 := by
    have : 1 < Real.exp ((2 * c_UV - 1) * T₁) := Real.one_lt_exp_iff.mpr (mul_pos ha hT₁)
    linarith
  have hden_lt : Real.exp ((2 * c_UV - 1) * T₁) - 1 < Real.exp ((2 * c_UV - 1) * T₂) - 1 := by
    have : Real.exp ((2 * c_UV - 1) * T₁) < Real.exp ((2 * c_UV - 1) * T₂) :=
      Real.exp_lt_exp.mpr (mul_lt_mul_of_pos_left hT ha)
    linarith
  exact div_lt_div_of_pos_left ha hden1_pos hden_lt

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

/-- **Part 4 Headline Theorem (Module 54, `.rooted` via `Foundation.Rung0.{capital, gS1_strictAnti,
Spine.clr}`, `Foundation.Bessel.R0`, Mod 47, Mod 48 & Mod 53):**
1. **Subcritical Melt Collapse (`0 < r ≤ 4`):** `clr η (1 / r) 0 K < 0` for all `K > 0`, unique
   non-negative equilibrium `K = 0` (`capital (R0 0) 0 = 0`), and `V_GW_lead c ε 0 0 u = 0`
   (melted vacuum produces no warped throat and no flavor hierarchy);
2. **Exact Closed-Form `Spine.clr` Power-Law Flavor Profile:** for ANY `ε > 0`, `0 < K_IR < K_UV`,
   and `c ≠ 1 / 2`,
   `fIRSq c (kL_GW ε K_UV K_IR) = (1 - 2 * c) / (1 - (K_IR / K_UV) ^ ((1 - 2 * c) / ε))`, and for
   `c > 1 / 2`, `fIRSq c (kL_GW ε K_UV K_IR) = (2 * c - 1) / ((K_UV / K_IR) ^ ((2 * c - 1) / ε) - 1)`;
3. **Strict Hierarchy Amplification Under Coherence Ascent:**
   - for ALL `0 < T₁ < T₂`, `c_IR < 1 / 2`, `c_UV > 1 / 2`:
     `fIRSq c_IR T₁ / fIRSq c_UV T₁ < fIRSq c_IR T₂ / fIRSq c_UV T₂`;
   - for ALL `ε > 0`, `0 < K_IR < K_UV₁ < K_UV₂`, `c_IR < 1 / 2`, `c_UV > 1 / 2`:
     `kL_GW ε K_UV₁ K_IR < kL_GW ε K_UV₂ K_IR`,
     `fIRSq c_UV (kL_GW ε K_UV₂ K_IR) < fIRSq c_UV (kL_GW ε K_UV₁ K_IR)`, and
     `fIRSq c_IR (kL_GW ε K_UV₁ K_IR) / fIRSq c_UV (kL_GW ε K_UV₁ K_IR) < fIRSq c_IR (kL_GW ε K_UV₂ K_IR) / fIRSq c_UV (kL_GW ε K_UV₂ K_IR)`;
   - for ANY supercritical `Spine.clr` ordering `4 < r_IR < r_UV₁ < r_UV₂` (`η > 0`), there exist
     unique strictly ordered positive equilibria `0 < K_IR < K_UV₁ < K_UV₂` with positive
     `Coherence Capital` (`F_Bessel = capital > 0`) that strictly amplify the warped flavor ratio
     as `r_UV` ascends;
4. **Explicit Joint `O(1)` `Spine.clr` Hierarchy Witness (`K_UV = 10 * K_IR`, `ε = ε_half`):**
   for ANY `K_IR > 0, η > 0`, ONE single `O(1)` supercritical `Spine.clr` equilibrium pair
   (`4 < r_IR < r_UV`, `K_UV = 10 * K_IR`, `m / k = 1 / 2`) simultaneously yields:
   - `35 < kL_GW ε_half K_UV K_IR < 38` and `exp(-38) < u_GW ε_half K_UV K_IR < exp(-35)`
     (the `10⁻¹⁶` EW hierarchy from Mod 53), AND
   - `10⁶ < fIRSq 0 (kL_GW ε_half K_UV K_IR) / fIRSq (7 / 10) (kL_GW ε_half K_UV K_IR)`
     (a `> 10⁶` warped fermion Yukawa/mass hierarchy under symmetric left–right localization
     `c_L = c_R = c`, `y_f / Y_* = fIR(c, T)^2 = fIRSq c T`, from `O(1)` `Δc = 7 / 10`; single
     chiral profile ratio `fIR 0 / fIR (7 / 10) > 10³`). -/
theorem clr_coherence_warped_flavor_hierarchy_bridge :
    (∀ η r c ε u : ℝ, 0 < η → 0 < r → r ≤ 4 →
      (∀ K : ℝ, 0 < K → clr η (1 / r) 0 K < 0) ∧
      (∀ K : ℝ, 0 ≤ K → (clr η (1 / r) 0 K = 0 ↔ K = 0)) ∧
      capital (Foundation.Bessel.R0 0) 0 = 0 ∧
      V_GW_lead c ε 0 0 u = 0) ∧
    (∀ ε K_UV K_IR c : ℝ, 0 < ε → 0 < K_IR → K_IR < K_UV → c ≠ 1 / 2 →
      fIRSq c (kL_GW ε K_UV K_IR) =
        (1 - 2 * c) / (1 - (K_IR / K_UV) ^ ((1 - 2 * c) / ε)) ∧
      (1 / 2 < c → fIRSq c (kL_GW ε K_UV K_IR) =
        (2 * c - 1) / ((K_UV / K_IR) ^ ((2 * c - 1) / ε) - 1))) ∧
    (∀ c_IR c_UV T₁ T₂ : ℝ, c_IR < 1 / 2 → 1 / 2 < c_UV → 0 < T₁ → T₁ < T₂ →
      fIRSq c_IR T₁ / fIRSq c_UV T₁ < fIRSq c_IR T₂ / fIRSq c_UV T₂) ∧
    (∀ ε K_IR K_UV₁ K_UV₂ c_IR c_UV : ℝ,
      0 < ε → 0 < K_IR → K_IR < K_UV₁ → K_UV₁ < K_UV₂ → c_IR < 1 / 2 → 1 / 2 < c_UV →
      kL_GW ε K_UV₁ K_IR < kL_GW ε K_UV₂ K_IR ∧
      fIRSq c_UV (kL_GW ε K_UV₂ K_IR) < fIRSq c_UV (kL_GW ε K_UV₁ K_IR) ∧
      fIRSq c_IR (kL_GW ε K_UV₁ K_IR) / fIRSq c_UV (kL_GW ε K_UV₁ K_IR) <
        fIRSq c_IR (kL_GW ε K_UV₂ K_IR) / fIRSq c_UV (kL_GW ε K_UV₂ K_IR)) ∧
    (∀ η r_IR r_UV₁ r_UV₂ ε c_IR c_UV : ℝ,
      0 < η → 4 < r_IR → r_IR < r_UV₁ → r_UV₁ < r_UV₂ → 0 < ε → c_IR < 1 / 2 → 1 / 2 < c_UV →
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
        fIRSq c_IR (kL_GW ε K_UV₁ K_IR) / fIRSq c_UV (kL_GW ε K_UV₁ K_IR) <
          fIRSq c_IR (kL_GW ε K_UV₂ K_IR) / fIRSq c_UV (kL_GW ε K_UV₂ K_IR)) ∧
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
      (10 : ℝ) ^ 6 < fIRSq 0 (kL_GW ε_half K_UV K_IR) /
        fIRSq (7 / 10) (kL_GW ε_half K_UV K_IR)) := by
  refine ⟨clr_coherence_boundary_goldberger_wise_hierarchy.1,
    fun _ _ _ _ hε hIR hord hc =>
      ⟨fIRSq_at_kL_GW_ne_half hε hIR hord hc,
       fun hgt => fIRSq_at_kL_GW_uv hε hIR hord hgt⟩,
    fun _ _ _ _ hcIR hcUV hT1 hT => fIRSq_hierarchy_ratio_strictMono hcIR hcUV hT1 hT,
    ?_, ?_, ?_⟩
  · intro ε K_IR K_UV₁ K_UV₂ c_IR c_UV hε hIR h1 h12 hcIR hcUV
    obtain ⟨hT1_pos, hTlt⟩ := kL_GW_strictMono_UV hε hIR h1 h12
    exact ⟨hTlt,
      fIRSq_uv_strictAnti_T hcUV hT1_pos hTlt,
      fIRSq_hierarchy_ratio_strictMono hcIR hcUV hT1_pos hTlt⟩
  · intro η r_IR r_UV₁ r_UV₂ ε c_IR c_UV hη hIR h1 h12 hε hcIR hcUV
    obtain ⟨K_IR, K_UV₁, hKIR_pos, hK1, _, _, hclr_IR, hclr_UV₁, huniq_IR, huniq_UV₁,
      hF_IR, hF_UV₁, hcap_IR, hcap_UV₁⟩ :=
      clr_supercritical_ordered_pair_exists hη hIR h1
    obtain ⟨K_UV₁', K_UV₂, hKUV1'_pos, hK12', _, _, hclr_UV₁', hclr_UV₂, _, huniq_UV₂,
      _, hF_UV₂, _, hcap_UV₂⟩ :=
      clr_supercritical_ordered_pair_exists hη (lt_trans hIR h1) h12
    have hKUV1_eq : K_UV₁' = K_UV₁ := huniq_UV₁ K_UV₁' hKUV1'_pos hclr_UV₁'
    rw [hKUV1_eq] at hK12'
    obtain ⟨hT1_pos, hTlt⟩ := kL_GW_strictMono_UV hε hKIR_pos hK1 hK12'
    exact ⟨K_IR, K_UV₁, K_UV₂, hKIR_pos, hK1, hK12', hclr_IR, hclr_UV₁, hclr_UV₂,
      huniq_IR, huniq_UV₁, huniq_UV₂,
      hF_IR, hF_UV₁, hF_UV₂, hcap_IR, hcap_UV₁, hcap_UV₂, hTlt,
      fIRSq_hierarchy_ratio_strictMono hcIR hcUV hT1_pos hTlt⟩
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
    have h6dec := (fIRSq_O1_six_decade_witness hkL_lo.le).2.2
    exact ⟨hr_IR_gt4, hr_ord, hclr_IR, hclr_UV, hcap_IR, hcap_UV,
      hkL_lo, hkL_hi, hu_lo, hu_hi, h6dec⟩

end ClrWarpedFlavorHierarchyBridge

/-! ## Registered Rung-2 `NodeMeta` Entries (4 Parts) -/

section RegisteredNodes

def node_warped_ads5_fermion_zero_mode_and_flavor_hierarchy : NodeMeta :=
  { decl := ``warped_ads5_fermion_zero_mode_and_flavor_hierarchy,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 5D warped AdS₅ bulk fermion zero-mode warpedZeroMode k c y = exp((2 - c) k y), universal canonical IR-brane squared profile fIRSq c T = (1 - 2 c) / (1 - exp(-(1 - 2 c) T)) (with exact conformal limit 1 / T at c = 1/2), and amplitude fIR c T = √(fIRSq c T) ((fIR c T)² = fIRSq c T); IR-brane weight e^{-3 k L} combines √(-g_IR) = e^{-4 k L} with canonical IR-brane Higgs rescaling H_0 = e^{+k L} H, giving 4D Yukawa coupling y_f = Y_* f_IR(c_L, T) f_IR(c_R, T) under chirality sign convention c_L = +m_L / k, c_R = -m_R / k",
      "SCOPE: proves from first principles the exact 5D warped Dirac zero-mode ODE HasDerivAt (warpedZeroMode k c) ((2 - c) k warpedZeroMode k c y) y, exact FTC canonical normalization integrals for c ≠ 1/2 and c = 1/2, exact canonical normalization bridge (exp(-(3 k L)) (warpedZeroMode k c L)²) / (k ∫₀ᴸ exp(-(3 k y)) (warpedZeroMode k c y)² dy) = fIRSq c (k L), strict positivity 0 < fIRSq c T, 0 < fIR c T, and (fIR c T)² = fIRSq c T, exact continuity Tendsto (fIRSq · T) (nhds (1/2)) (nhds (1/T)), exact UV–IR reflection fIRSq (1 - c) T = exp(-(1 - 2 c) T) fIRSq c T, strict antitonicity in c, sharp IR/UV localization bounds, and concrete O(1) 6-decade mass-ladder witness 1 < fIRSq 0 T, fIRSq (7/10) T < 1/10⁶, 10⁶ < fIRSq 0 T / fIRSq (7/10) T for all T ≥ 35 (a > 10⁶ Yukawa/mass hierarchy under symmetric left–right localization c_L = c_R = c where y_f / Y_* = fIR(c, T)² = fIRSq c T; a single chiral profile ratio fIR 0 T / fIR (7/10) T is > 10³). HARD BOUNDARY: classical 5D warped AdS₅ chiral zero-mode ODE and continuum interval normalization on [0, L] at fixed bulk mass parameter c (with IR-brane weight e^{-3 k L} from √(-g_IR) = e^{-4 k L} plus H_0 = e^{+k L} H and sign convention c_L = +m_L / k, c_R = -m_R / k) only; does NOT include bulk Higgs delocalization, KK fermion mixing, 1-loop Yukawa RG running, or a microscopic derivation of individual SM flavor parameters c_i"
    ],
    title := "PART 1 (MOD 54) — FIRST-PRINCIPLES 5D WARPED AdS₅ BULK FERMION ZERO-MODE ODE, EXACT FTC NORMALIZATION & UNIVERSAL IR PROFILE fIRSq c T: proves exact ODE, FTC integral bridge, positivity & (fIR c T)² = fIRSq c T, continuity at c = 1/2, UV–IR reflection, strict antitonicity, sharp bounds, and symmetric O(1) 6-decade ladder 10⁶ < fIRSq 0 T / fIRSq (7/10) T for all T ≥ 35",
    paper := "Foundation/Rung2_Matter_3D/WarpedFermionLocalizationFlavorHierarchyAndRsGim.lean (Module 54, Part 1)" }

def node_ckm_unitarity_jarlskog_invariance_and_cp_hierarchy : NodeMeta :=
  { decl := ``ckm_unitarity_jarlskog_invariance_and_cp_hierarchy,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 3 × 3 complex CKM matrices, Jarlskog quartet jarlskogQuartet V i j k l = Im(V i j * V k l * star (V i l) * star (V k j)), quark phase redefinition rephaseCKM φu φd V, and standard PDG parameterization ckmStandard θ₁₂ θ₂₃ θ₁₃ δ = rot23 θ₂₃ * phaseRot13 θ₁₃ δ * rot12 θ₁₂",
      "SCOPE: proves exact rephasing invariance jarlskogQuartet (rephaseCKM φu φd V) = jarlskogQuartet V, exact real-matrix CP-conservation vanishing, exact row/column swap antisymmetry jarlskogQuartet V k j i l = -jarlskogQuartet V i j k l and jarlskogQuartet V i l k j = -jarlskogQuartet V i j k l, exact unitarity-triangle quartet equality across rows and columns for any unitary 3 × 3 matrix (Vᴴ V = 1 ∧ V Vᴴ = 1), exact unitarity and textbook closed form jarlskogQuartet (ckmStandard θ₁₂ θ₂₃ θ₁₃ δ) 0 0 1 1 = sin θ₁₂ cos θ₁₂ sin θ₂₃ cos θ₂₃ sin θ₁₃ cos² θ₁₃ sin δ, universal Jarlskog ceiling |J| ≤ 1 / (6 √3), and hierarchical warped mixing witness (λ = 1/5, δ = π/2) achieving J ∈ (1/20000, 1/15000). HARD BOUNDARY: exact algebraic 3 × 3 unitary matrix identities and angle-parameterization bounds only; does NOT compute 5D anarchic Yukawa diagonalization integrals or fit experimental CKM observables"
    ],
    title := "PART 2 (MOD 54) — EXACT 3 × 3 CKM UNITARITY, REPHASING-INVARIANT JARLSKOG CP INVARIANT, STANDARD PDG FORM & UNIVERSAL 1 / (6 √3) CEILING: proves rephasing invariance, real-matrix vanishing, row/column swap antisymmetry, unitarity-triangle quartet equality, PDG closed form, universal ceiling |J| ≤ 1 / (6 √3), and λ = 1/5 witness in (1/20000, 1/15000)",
    paper := "Foundation/Rung2_Matter_3D/WarpedFermionLocalizationFlavorHierarchyAndRsGim.lean (Module 54, Part 2)" }

def node_warped_rs_gim_fcnc_cancellation_and_witness_b_scaling : NodeMeta :=
  { decl := ``warped_rs_gim_fcnc_cancellation_and_witness_b_scaling,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 3 × 3 unitary GIM flavor rotations Uᴴ (α • 1 + D) U, parametric scaling magnitude of the tree-level warped KK-gluon kaon Q₄ Wilson coefficient rsC4FromProfiles g_s T M_KK fQ1 fQ2 fd1 fd2 = (g_s² T / M_KK²) (fQ1 fQ2 fd1 fd2), and double-GIM mass-parameterized form rsC4FromMasses g_s T M_KK m_d m_s v_EW Y_star = (g_s² T / M_KK²) (2 m_d m_s / (v_EW² Y_star²)) (adopting v_EW ≈ 246 GeV, ⟨H⟩ = v_EW / √2, giving the factor 2); spin-1 KK-gluon mass scale m_{g^(1)} ≈ 2.45 Λ_IR (54.6 TeV / 16.1 TeV), distinct from the spin-2 KK-graviton scale m_{G^(1)} ≈ 3.83 Λ_IR (85.3 TeV / 25.2 TeV)",
      "SCOPE: proves exact GIM universal-piece cancellation (Uᴴ (α • 1 + D) U) i j = (Uᴴ D U) i j for all i ≠ j, exact double-GIM cancellation of all four bulk profiles (fQ1, fQ2, fd1, fd2) under m_d m_s = (v_EW² / 2) Y_star² fQ1 fQ2 fd1 fd2, exact (M₁ / M₂)² scaling law, concrete spin-1 KK-gluon suppression certificates vs 3 TeV KK gluon for Witness B (Λ_IR = 22.27 TeV → m_{g^(1)} ≈ 54.6 TeV = 273/5: 8281/25 > 331) and Top +grav (Λ_IR = 6.575 TeV → m_{g^(1)} ≈ 16.1 TeV = 161/10: 25921/900 > 28), and exact perturbativity-vs-FCNC bound rsC4FromMasses ≤ C_max ↔ (2 g_s² T m_d m_s) / (v_EW² C_max) ≤ M_KK² Y_star². HARD BOUNDARY: captures tree-level KK-gluon GIM universal-piece cancellation and the parametric scaling magnitude of Q₄ only — omitting the negative sign and complex CP phase (ε_K depends on Im C₄), O(1) color-Fierz / KK-tower-sum / c-dependent overlap prefactors, NLO QCD RG running from M_KK to 2 GeV, hadronic bag parameters B_4, and loop-level dipole FCNCs; rsC4_double_gim_profile_cancellation takes the post-rotation profile product fQ1 * fQ2 * fd1 * fd2 and mass-product relation hmass as algebraic inputs rather than deriving (fQ1 / fQ2) fQ2² = fQ1 fQ2 from 2 × 2 Yukawa diagonalization"
    ],
    title := "PART 3 (MOD 54) — EXACT WARPED RS-GIM FCNC UNIVERSAL-PIECE CANCELLATION, DOUBLE-GIM KAON C₄ PARAMETRIC SCALING & WITNESS-B SPIN-1 KK-GLUON 331× SUPPRESSION: proves exact GIM cancellation, double-GIM elimination of (fQ1, fQ2, fd1, fd2), exact 1 / M_KK² scaling for spin-1 KK gluon m_{g^(1)} ≈ 2.45 Λ_IR (54.6 TeV / 3 TeV = 8281/25 > 331; 16.1 TeV / 3 TeV = 25921/900 > 28, distinct from spin-2 graviton 3.83 Λ_IR), and exact M_KK² Y_star² FCNC tradeoff",
    paper := "Foundation/Rung2_Matter_3D/WarpedFermionLocalizationFlavorHierarchyAndRsGim.lean (Module 54, Part 3)" }

def node_clr_coherence_warped_flavor_hierarchy_bridge : NodeMeta :=
  { decl := ``clr_coherence_warped_flavor_hierarchy_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.{capital, gS1_strictAnti, Spine.clr}, Foundation.Bessel.R0, Mod47.F_Bessel, Mod48.clr_supercritical_positive_capital, Mod53.{V_GW_lead, u_GW, kL_GW, ε_half, exp_neg_kL_GW, clr_eq_zero_iff_R0_div, clr_supercritical_ordered_pair_exists, clr_coherence_boundary_goldberger_wise_hierarchy}, and Part 1 {fIRSq, fIRSq_O1_six_decade_witness}",
      "MODEL: Rung-0 Spine.clr subcritical/supercritical boundary couplings (K_UV, K_IR) with Coherence Capital capital (R0 K) K = F_Bessel K chained through Mod 53's Goldberger–Wise thickness kL_GW ε K_UV K_IR into Part 1's warped fermion IR-brane profile fIRSq c (kL_GW ε K_UV K_IR) (under Part 1 conventions: IR-brane weight e^{-3 k L} from √(-g_IR) = e^{-4 k L} plus H_0 = e^{+k L} H, c_L = +m_L / k, c_R = -m_R / k, symmetric c_L = c_R = c giving y_f / Y_* = fIR(c, T)² = fIRSq c T)",
      "SCOPE: proves subcritical melt collapse (0 < r ≤ 4 ⟹ unique K = 0, capital = 0, V_GW_lead = 0), exact closed-form power-law flavor profile fIRSq c (kL_GW ε K_UV K_IR) = (1 - 2 c) / (1 - (K_IR / K_UV)^((1 - 2 c) / ε)) (and UV form (2 c - 1) / ((K_UV / K_IR)^((2 c - 1) / ε) - 1) for c > 1/2), exact strict monotonicity of the warped IR/UV flavor hierarchy ratio fIRSq c_IR T / fIRSq c_UV T in T > 0 and under UV coherence ascent 4 < r_IR < r_UV₁ < r_UV₂ (with explicit uniqueness clauses for 0 < K_IR < K_UV₁ < K_UV₂), plus explicit joint O(1) Spine.clr witness (K_UV = 10 K_IR, ε = ε_half) simultaneously achieving 35 < kL_GW < 38, u_GW ∈ (exp(-38), exp(-35)), and 10⁶ < fIRSq 0 (kL_GW) / fIRSq (7/10) (kL_GW) (a > 10⁶ symmetric left–right Yukawa/mass hierarchy; single chiral profile ratio fIR 0 / fIR (7/10) > 10³). HARD BOUNDARY: chains supercritical Spine.clr boundary equilibria through Mod 53's classical Goldberger–Wise thickness kL_GW into the continuum 5D warped fermion profile fIRSq c T only (under the Part 1 localization/rescaling conventions); does NOT dynamically derive bulk-mass exponents (ε, c_i), AdS₅ curvature scale k, or UV/IR coherence resources (r_UV, r_IR) from Rung-0 dynamics"
    ],
    title := "PART 4 (MOD 54) — ROOTED SPINE.CLR & COHERENCE CAPITAL WARPED FLAVOR-HIERARCHY BRIDGE (ROOTED): proves subcritical melt collapse, exact closed-form power-law profile at kL_GW, strict flavor-hierarchy amplification with equilibrium uniqueness under UV coherence ascent, and joint O(1) K_UV = 10 K_IR witness hitting both 10⁻¹⁶ EW warp and > 10⁶ symmetric fermion mass hierarchy",
    paper := "Foundation/Rung2_Matter_3D/WarpedFermionLocalizationFlavorHierarchyAndRsGim.lean (Module 54, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.WarpedFermionLocalizationFlavorHierarchyAndRsGim
