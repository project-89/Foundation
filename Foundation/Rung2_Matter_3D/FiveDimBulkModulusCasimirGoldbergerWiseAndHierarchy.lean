/-
Rung 2 (matter / 3D) — EXACT FLAT-5D CASIMIR POWER-LAW TUNING OBSTRUCTION, FIRST-PRINCIPLES 5D
WARPED AdS₅ GOLDBERGER–WISE BULK ODE & EXACT ON-SHELL POTENTIAL, EXPONENTIAL ROUTE D′
COUPLING–HIERARCHY UNIFICATION, AND NO-FINE-TUNING / O(1)-INPUT `Spine.clr` & `COHERENCE CAPITAL`
BULK-MODULUS BRIDGE (Module 53).

Formalizes four substantive, non-tautological pillars of 5D bulk-modulus stabilization, the
Goldberger–Wise exponential hierarchy mechanism, Route D′ induced-coupling unification, and the
Rung-0 `Spine.clr` / `Coherence Capital` UV–IR boundary bridge resolving Module 49's exponential
dilution ratio `δ / γ ~ 10⁻¹⁶`:

1. **Part 1 — Exact Flat-5D Casimir + Bulk-Tension Stabilization & Honest Power-Law Tuning No-Go
   (`root := .mathematics`):**
   - Flat-5D Casimir + bulk-tension potential `V_casimir5 Λ₅ C₅ L := Λ₅ * L + C₅ / L ^ 4` and
     unique equilibrium thickness `L_cas Λ₅ C₅ := (4 * C₅ / Λ₅) ^ ((1 : ℝ) / 5)`;
   - `casimir_5d_flat_unique_min`: for ALL `Λ₅ > 0, C₅ > 0`, proves:
     1. Exact 1st and 2nd derivatives via `HasDerivAt` for every `L > 0`:
        `HasDerivAt (V_casimir5 Λ₅ C₅) (Λ₅ - 4 * C₅ / L ^ 5) L` and
        `HasDerivAt (fun x => Λ₅ - 4 * C₅ / x ^ 5) (20 * C₅ / L ^ 6) L` with strictly positive
        curvature `20 * C₅ / L ^ 6 > 0` on `(0, ∞)`;
     2. `0 < L_cas Λ₅ C₅`, exact stationarity `deriv (V_casimir5 Λ₅ C₅) (L_cas Λ₅ C₅) = 0`, and
        exact minimum energy `V_casimir5 Λ₅ C₅ (L_cas Λ₅ C₅) = (5 / 4) * Λ₅ * L_cas Λ₅ C₅`;
     3. **Strict Unique Global Minimum on `(0, ∞)`:**
        `∀ L > 0, L ≠ L_cas Λ₅ C₅ → V_casimir5 Λ₅ C₅ (L_cas Λ₅ C₅) < V_casimir5 Λ₅ C₅ L`;
   - `flat_casimir_hierarchy_tuning_nogo`: for ALL `Λ₅ > 0, C₅ > 0` and ANY `N_target > 0`, proves
     `N_target ≤ L_cas Λ₅ C₅ ↔ N_target ^ 5 ≤ 4 * C₅ / Λ₅`, specializing at `N_target = 35` to
     **`35 ≤ L_cas Λ₅ C₅ ↔ 52521875 ≤ 4 * C₅ / Λ₅`** (proving flat-5D power-law Casimir
     stabilization requires a `> 5.25 × 10⁷` tuning of `4 C₅ / Λ₅` to reach `N₅ ≥ 35`).
   - **HARD BOUNDARY:** Analyzes classical continuum 1D minimization of the flat-5D power-law
     Casimir + bulk-tension potential `Λ₅ L + C₅ / L⁴` only; does NOT compute 1-loop 5D Casimir
     zeta-regularized mode sums from a microscopic lattice spectrum, include 5D gravitational
     backreaction, or model discrete integer-`N₅` finite-size corrections.

2. **Part 2 — First-Principles 5D Warped `AdS₅` Goldberger–Wise Bulk ODE, Exact On-Shell Potential
   & `O(1) → N₅ ∈ (35, 38)` Exponential Hierarchy (`root := .mathematics`):**
   - Exact 5D warped-bulk amplitudes `gwA k ε L v₀ v_L`, `gwB k ε L v₀ v_L`, exact bulk profile
     `gwPhi k ε L v₀ v_L y := gwA * exp((4 + ε) k y) + gwB * exp(-(ε k y))`, derivatives
     `gwPhi'`, `gwPhi''`, and exact on-shell potential
     `V_GW_exact k ε v₀ v_L u := k ε v₀² + k ((4 + 2 ε) u⁴ (v_L - v₀ u^ε)²) / (1 - u^(4 + 2 ε)) - k ε u⁴ v_L²`;
   - `gw_5d_bulk_ode_and_exact_potential`: for ALL `k > 0, ε > 0, L > 0` and `v₀, v_L : ℝ`, proves
     from first principles:
     1. Exact 5D Euler–Lagrange ODE for ALL `y : ℝ`: `HasDerivAt (gwPhi ...) (gwPhi' ... y) y`,
        `HasDerivAt (gwPhi' ...) (gwPhi'' ... y) y`, and
        `gwPhi'' y - 4 * k * gwPhi' y - (k ^ 2 * ε * (4 + ε)) * gwPhi y = 0`;
     2. Exact Dirichlet boundary conditions `gwPhi 0 = v₀` and `gwPhi L = v_L`;
     3. **Exact Integration-by-Parts FTC Theorem:**
        `HasDerivAt (fun y => exp(-(4 k y)) * gwPhi y * gwPhi' y) (exp(-(4 k y)) * ((gwPhi' y)² + (k² ε (4 + ε)) (gwPhi y)²)) y`
        and therefore
        `∫ y in (0 : ℝ)..L, exp(-(4 k y)) * ((gwPhi' y)² + (k² ε (4 + ε)) (gwPhi y)²) = V_GW_exact k ε v₀ v_L (exp(-(k L)))`;
   - `gw_leading_unique_global_min`: for leading GW potential
     `V_GW_lead c ε v₀ v_L u := c * u ^ 4 * (v_L - v₀ * u ^ ε) ^ 2`, warp factor
     `u_GW ε v₀ v_L := (v_L / v₀) ^ (1 / ε)`, and dimensionless thickness
     `kL_GW ε v₀ v_L := (1 / ε) * Real.log (v₀ / v_L)` (`c > 0, ε > 0, 0 < v_L < v₀`), proves:
     1. `0 < u_GW < 1`, `exp(-kL_GW) = u_GW`, and `0 < kL_GW`;
     2. **Strict Unique Global Minimum on `(0, 1)`:** `V_GW_lead u_GW = 0` and
        `∀ u ∈ Set.Ioo 0 1, u ≠ u_GW → 0 < V_GW_lead u`;
     3. **Exact Stationarity & Strictly Positive Radion Mass-Squared:**
        `HasDerivAt (V_GW_lead c ε v₀ v_L) 0 u_GW` and
        `HasDerivAt (deriv (V_GW_lead c ε v₀ v_L)) (2 c ε² v_L² u_GW²) u_GW` with
        `0 < 2 c ε² v_L² u_GW²`;
   - `gw_O1_hits_N5_35_to_38`: concrete kernel-certified `O(1)` witness at `m / k = 1 / 2`
     (`ε_half := (√17 - 4) / 2`, certifying `ε_half * (4 + ε_half) = 1 / 4` and
     `61 / 1000 < ε_half < 62 / 1000`) and `v₀ / v_L = 10` (certifying
     `23 / 10 < log 10 < 231 / 100`), proving
     **`35 < kL_GW ε_half 10 1 < 38`** and
     **`exp(-38) < u_GW ε_half 10 1 < exp(-35)`**.
   - **HARD BOUNDARY:** Solves the classical 5D warped `AdS₅` probe-scalar Euler–Lagrange ODE with
     rigid Dirichlet boundary VEVs `v₀, v_L` and analyzes the leading Goldberger–Wise potential
     `V_GW_lead` — dropping from `V_GW_exact` the `u`-independent UV shift `+k ε v₀²`, the
     `(1 - u^(4 + 2 ε))⁻¹` denominator correction, and the IR term `-k ε u⁴ v_L²` (which shifts the
     uncompensated minimum of `V_GW_exact` unless cancelled by an RS1 IR brane-tension counterterm
     `+k ε v_L² u⁴`) — while ignoring 5D Einstein–scalar metric backreaction and quantum radion loop
     corrections.

3. **Part 3 — Exact Exponential Route D′ Coupling–Hierarchy Unification Law
   (`root := .mathematics`, chaining Mod 49):**
   - Chains `N₅ = kL_GW ε v₀ v_L = (1 / ε) * log (v₀ / v_L)` as an effective flat-stack-to-warped-`AdS₅`
     bulk-thickness algebraic bridge directly into Module 49 `route_dprime_unified_cutoff_elimination`
     (`1 / α_U = (2 / π) c_F N₅`, `α_em_inv = (8 / 3) (1 / α_U)`, `M_Pl_sq * a_sq = (4 / π) c_R N₅`,
     in the unreduced Planck-mass convention `M_Pl_sq = 1 / G` matching Mod 49 `.2` & Mod 51,
     differing by `8 π` from reduced `M_Pl_red_sq = 1 / (8 π G)`);
   - `gw_fixes_route_dprime_alpha_and_ew_hierarchy` proves:
     1. Exact logarithmic coupling formulas
        `1 / α_U = (2 c_F / (π ε)) * log (v₀ / v_L)` and
        `α_em_inv = (16 c_F / (3 π ε)) * log (v₀ / v_L)`;
     2. **Exact Exponential Alpha–Hierarchy Bridge:**
        `exp(-N₅) = (v_L / v₀) ^ (1 / ε) = u_GW ε v₀ v_L`,
        `u_GW ε v₀ v_L = exp(-(π / (2 c_F α_U)))`, and
        `u_GW ε v₀ v_L = exp(-(3 π / (16 c_F (1 / α_em_inv))))`;
     3. **Cutoff Independence Preserved (via Mod 49):**
        `M_Pl_sq * a_sq * α_U = 2 (c_R / c_F)`,
        `M_Pl_sq * a_sq * ((3 / 8) α_U) = (3 / 4) (c_R / c_F)`, and
        `1 / (M_Pl_sq * a_sq) = (1 / 2) (c_F / c_R) α_U` hold identically, completely independent
        of `(ε, v₀, v_L, N₅)`.
   - **HARD BOUNDARY:** Uses the unreduced Planck-mass convention `M_Pl_sq = 1 / G` (matching Mod 49
     `.2` & Mod 51, differing by `8 π` from reduced `M_Pl_red_sq = 1 / (8 π G)`). Identifying
     `N₅ = kL_GW` inside Module 49's flat-stack Route D′ relations is an effective
     flat-stack-to-warped-`AdS₅` bulk-thickness algebraic bridge, NOT a curved-`AdS₅` 5D propagator
     loop calculation of `(c_F, c_R)` — in warped `AdS₅` the classical Einstein–Hilbert integral
     `∫₀ᴸ e^(-2 k y) dy = (1 - e^(-2 k L)) / (2 k)` saturates rather than scaling linearly in
     `k L*` (whereas the bulk gauge coupling scales linearly in `L*`). Also does NOT remove
     integer-`N₅` lattice discretization or include 4D RG running between the Planck/GUT cutoff and
     `M_Z`.

4. **Part 4 — No-Fine-Tuning / `O(1)`-Input `Spine.clr` & `Coherence Capital` Bulk-Modulus Bridge
   Resolving Module 49's `δ / γ ~ 10⁻¹⁶` Hierarchy (`root := .rooted` via
   `Foundation.Rung0.Spine.clr`, `Foundation.Rung0.capital`, `WeylDenominator`, Mod 47, Mod 48 &
   Mod 49):**
   - Defines the exact `stackCapitalExp` dilution ratio induced by an `O(1)` UV/IR coherence
     boundary pair `(K_UV, K_IR)` and bulk exponent `ε`:
     `inducedDilutionRatio ε K_UV K_IR := u_GW ε K_UV K_IR / (1 - u_GW ε K_UV K_IR)`;
   - `clr_coherence_boundary_goldberger_wise_hierarchy` proves:
     1. **Subcritical Melt Collapse (`0 < r ≤ 4`):** for any `η > 0`, every `K > 0` has
        `clr η (1 / r) 0 K < 0`, unique non-negative equilibrium `K = 0` with
        `capital (R0 0) 0 = 0`, and `V_GW_lead c ε 0 0 u = 0` identically (a melted vacuum cannot
        stabilize the 5th dimension);
     2. **Supercritical `Spine.clr` UV/IR Equilibrium Existence, Uniqueness & Strict Ordering
        (`4 < r_IR < r_UV`):** via Mod 48 `clr_supercritical_positive_capital` (built on Mod 47
        `clr_supercritical_ordered_equilibrium_exists`), Mod 47 `F_Bessel_eq_capital`, and
        `WeylDenominator.gS1_strictAnti`, proves unique
        positive equilibria `0 < K_IR < K_UV` (`K_IR < r_IR / 2`, `K_UV < r_UV / 2`) with
        `clr η (1 / r_IR) 0 K_IR = 0`, `clr η (1 / r_UV) 0 K_UV = 0`, and strictly positive
        Coherence Capital `F_Bessel K_IR = capital (R0 K_IR) K_IR > 0`,
        `F_Bessel K_UV = capital (R0 K_UV) K_UV > 0`;
     3. **Exact Goldberger–Wise Stabilization & Resolution of Module 49's `stackCapitalExp`
        Dilution Ratio:** for any ordered supercritical equilibria `0 < K_IR < K_UV`, setting
        `v₀ = K_UV, v_L = K_IR` gives unique positive GW thickness `kL_GW ε K_UV K_IR > 0`,
        positive radion curvature `2 c ε² K_IR² (u_GW ε K_UV K_IR)² > 0`, AND setting
        `δ := γ * inducedDilutionRatio ε K_UV K_IR > 0` (`γ > 0`), Mod 49's
        `stackCapitalExp γ δ` attains its **unique strict global maximum** at
        `L_exp* = (1 / γ) * kL_GW ε K_UV K_IR = (1 / γ) * log (1 + γ / δ)` with exact residual
        chiral overlap
        **`exp(-(γ * L_exp*)) = u_GW ε K_UV K_IR = (K_IR / K_UV) ^ (1 / ε)`**;
     4. **Explicit `O(1)` `Spine.clr` Ratio Witness (`K_UV = 10 * K_IR`, `ε = ε_half`):** for ANY
        `K_IR > 0, η > 0, γ > 0`, the supercritical radii `r_IR = 2 K_IR / R0 K_IR` and
        `r_UV = 2 (10 K_IR) / R0 (10 K_IR)` satisfy `4 < r_IR < r_UV`, solve
        `clr η (1 / r_IR) 0 K_IR = 0` and `clr η (1 / r_UV) 0 (10 K_IR) = 0`, and produce
        `35 < kL_GW ε_half (10 K_IR) K_IR < 38` and
        `exp(-38) < exp(-(γ * L_exp*)) < exp(-35)` in `stackCapitalExp γ δ`.
   - **HARD BOUNDARY:** Couples supercritical `Spine.clr` boundary couplings `(K_UV, K_IR)` into
     the classical Goldberger–Wise potential and algebraically matches the resulting warp factor
     `u_GW` to Module 49's `stackCapitalExp` dilution ratio `δ / γ = u_GW / (1 - u_GW)` only; does
     NOT dynamically derive the bulk-mass exponent `ε` satisfying `ε (4 + ε) = m² / k²` (small-`m/k`
     approximation `ε ≈ m² / (4 k²)`), the `AdS₅` curvature scale `k`, or the UV/IR resource
     parameters `(r_UV, r_IR)` from Rung-0 dynamics.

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
import Foundation.Rung2_Matter_3D.SupertraceCancellationSu5BRatioAndInducedAlphaAlgebra

namespace Foundation.Rung2.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy

open Foundation.Meta
open Foundation.Rung0 (capital gS1_strictAnti)
open Foundation.Rung0.Spine (clr)
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
  (F_Bessel F_Bessel_eq_capital)
open Foundation.Rung2.FourDimPachnerInvariantsAndCapitalAntiCollapse
  (R0_lt_half clr_subcritical_melted_unique clr_supercritical_positive_capital)
open Foundation.Rung2.SupertraceCancellationSu5BRatioAndInducedAlphaAlgebra
  (route_dprime_unified_cutoff_elimination stackCapitalExp kaplan_stack_hierarchy_theorem)

noncomputable section

/-! ## Part 1 — Exact Flat-5D Casimir + Bulk-Tension Stabilization & Honest Power-Law Tuning No-Go -/

section FlatCasimirFiveDimStabilization

/-- Flat-5D bulk-tension + Casimir effective potential `V_casimir5 Λ₅ C₅ L = Λ₅ L + C₅ / L⁴`. -/
def V_casimir5 (Λ₅ C₅ L : ℝ) : ℝ :=
  Λ₅ * L + C₅ / L ^ 4

/-- Exact equilibrium thickness `L_cas Λ₅ C₅ = (4 C₅ / Λ₅)^(1/5)` minimizing `V_casimir5`. -/
def L_cas (Λ₅ C₅ : ℝ) : ℝ :=
  (4 * C₅ / Λ₅) ^ ((1 : ℝ) / 5)

lemma V_casimir5_hasDerivAt (Λ₅ C₅ L : ℝ) (hL : L ≠ 0) :
    HasDerivAt (V_casimir5 Λ₅ C₅) (Λ₅ - 4 * C₅ / L ^ 5) L := by
  have h1 : HasDerivAt (fun x : ℝ => Λ₅ * x) Λ₅ L := by
    simpa using (hasDerivAt_id L).const_mul Λ₅
  have h2 : HasDerivAt (fun x : ℝ => C₅ / x ^ 4) (-(4 * C₅ / L ^ 5)) L := by
    have hd := (hasDerivAt_const L C₅).fun_div (hasDerivAt_pow 4 L) (pow_ne_zero 4 hL)
    convert hd using 1
    field_simp [hL]
    ring
  have hsum := h1.fun_add h2
  have hfun : (fun x : ℝ => Λ₅ * x + C₅ / x ^ 4) = V_casimir5 Λ₅ C₅ := by
    funext x; rfl
  rw [hfun] at hsum
  convert hsum using 1

lemma V_casimir5_deriv_hasDerivAt (Λ₅ C₅ L : ℝ) (hL : L ≠ 0) :
    HasDerivAt (fun x : ℝ => Λ₅ - 4 * C₅ / x ^ 5) (20 * C₅ / L ^ 6) L := by
  have h1 : HasDerivAt (fun _ : ℝ => Λ₅) 0 L := hasDerivAt_const L Λ₅
  have h2 : HasDerivAt (fun x : ℝ => 4 * C₅ / x ^ 5) (-(20 * C₅ / L ^ 6)) L := by
    have hd := (hasDerivAt_const L (4 * C₅)).fun_div (hasDerivAt_pow 5 L) (pow_ne_zero 5 hL)
    convert hd using 1
    field_simp [hL]
    ring
  convert h1.sub h2 using 1
  ring

lemma L_cas_pos {Λ₅ C₅ : ℝ} (hΛ : 0 < Λ₅) (hC : 0 < C₅) :
    0 < L_cas Λ₅ C₅ :=
  Real.rpow_pos_of_pos (by positivity) _

lemma L_cas_pow_five {Λ₅ C₅ : ℝ} (hΛ : 0 < Λ₅) (hC : 0 < C₅) :
    (L_cas Λ₅ C₅) ^ 5 = 4 * C₅ / Λ₅ := by
  unfold L_cas
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by positivity)]
  norm_num

/-- **Exact Flat-5D Casimir + Bulk-Tension Unique Global Minimum (`casimir_5d_flat_unique_min`):**
for ANY bulk tension `Λ₅ > 0` and repulsive 5D Casimir coefficient `C₅ > 0`:
1. Exact 1st and 2nd derivatives via `HasDerivAt` for every `L > 0` with strictly positive
   curvature `20 * C₅ / L ^ 6 > 0`;
2. `0 < L_cas Λ₅ C₅`, exact stationarity `deriv (V_casimir5 Λ₅ C₅) (L_cas Λ₅ C₅) = 0`, and
   minimum potential value `V_casimir5 Λ₅ C₅ (L_cas Λ₅ C₅) = (5 / 4) * Λ₅ * L_cas Λ₅ C₅`;
3. **Strict Unique Global Minimum on `(0, ∞)`:**
   `∀ L > 0, L ≠ L_cas Λ₅ C₅ → V_casimir5 Λ₅ C₅ (L_cas Λ₅ C₅) < V_casimir5 Λ₅ C₅ L`. -/
theorem casimir_5d_flat_unique_min {Λ₅ C₅ : ℝ} (hΛ : 0 < Λ₅) (hC : 0 < C₅) :
    (∀ L : ℝ, 0 < L → HasDerivAt (V_casimir5 Λ₅ C₅) (Λ₅ - 4 * C₅ / L ^ 5) L) ∧
    (∀ L : ℝ, 0 < L →
      HasDerivAt (fun x : ℝ => Λ₅ - 4 * C₅ / x ^ 5) (20 * C₅ / L ^ 6) L ∧
      0 < 20 * C₅ / L ^ 6) ∧
    0 < L_cas Λ₅ C₅ ∧
    deriv (V_casimir5 Λ₅ C₅) (L_cas Λ₅ C₅) = 0 ∧
    V_casimir5 Λ₅ C₅ (L_cas Λ₅ C₅) = (5 / 4 : ℝ) * Λ₅ * L_cas Λ₅ C₅ ∧
    (∀ L : ℝ, 0 < L → L ≠ L_cas Λ₅ C₅ →
      V_casimir5 Λ₅ C₅ (L_cas Λ₅ C₅) < V_casimir5 Λ₅ C₅ L) := by
  set L0 : ℝ := L_cas Λ₅ C₅
  have hL0_pos : 0 < L0 := L_cas_pos hΛ hC
  have hL0_pow5 : L0 ^ 5 = 4 * C₅ / Λ₅ := L_cas_pow_five hΛ hC
  have hderiv_zero : deriv (V_casimir5 Λ₅ C₅) L0 = 0 := by
    rw [(V_casimir5_hasDerivAt Λ₅ C₅ L0 hL0_pos.ne').deriv, hL0_pow5]
    field_simp [hΛ.ne', hC.ne']
    ring
  have hV_val : V_casimir5 Λ₅ C₅ L0 = (5 / 4 : ℝ) * Λ₅ * L0 := by
    unfold V_casimir5
    have hC_div : C₅ / L0 ^ 4 = (1 / 4 : ℝ) * Λ₅ * L0 := by
      have hL0_4_ne : L0 ^ 4 ≠ 0 := pow_ne_zero 4 hL0_pos.ne'
      rw [div_eq_iff hL0_4_ne]
      have h5 : Λ₅ * L0 ^ 5 = 4 * C₅ := by
        rw [hL0_pow5]
        field_simp [hΛ.ne']
      linarith [show (1 / 4 : ℝ) * Λ₅ * L0 * L0 ^ 4 = (1 / 4 : ℝ) * (Λ₅ * L0 ^ 5) by ring]
    linarith
  have hcontOn : ContinuousOn (V_casimir5 Λ₅ C₅) (Set.Ioi (0 : ℝ)) := fun L hL =>
    (V_casimir5_hasDerivAt Λ₅ C₅ L (ne_of_gt hL)).continuousAt.continuousWithinAt
  have hanti : StrictAntiOn (V_casimir5 Λ₅ C₅) (Set.Ioc (0 : ℝ) L0) := by
    refine strictAntiOn_of_deriv_neg (convex_Ioc 0 L0)
      (hcontOn.mono Set.Ioc_subset_Ioi_self) ?_
    intro L hL
    rw [interior_Ioc] at hL
    rw [(V_casimir5_hasDerivAt Λ₅ C₅ L hL.1.ne').deriv]
    have hpow : L ^ 5 < 4 * C₅ / Λ₅ := by
      rw [← hL0_pow5]
      exact pow_lt_pow_left₀ hL.2 hL.1.le (by norm_num)
    have hmul : Λ₅ * L ^ 5 < 4 * C₅ := by
      have := mul_lt_mul_of_pos_left hpow hΛ
      have hcancel : Λ₅ * (4 * C₅ / Λ₅) = 4 * C₅ := mul_div_cancel₀ (4 * C₅) hΛ.ne'
      linarith
    have hdiv : Λ₅ < 4 * C₅ / L ^ 5 := (lt_div_iff₀ (pow_pos hL.1 5)).mpr (by linarith)
    linarith
  have hmono : StrictMonoOn (V_casimir5 Λ₅ C₅) (Set.Ici L0) := by
    refine strictMonoOn_of_deriv_pos (convex_Ici L0)
      (hcontOn.mono fun L hL => lt_of_lt_of_le hL0_pos hL) ?_
    intro L hL
    rw [interior_Ici] at hL
    have hL_pos : 0 < L := lt_trans hL0_pos hL
    rw [(V_casimir5_hasDerivAt Λ₅ C₅ L hL_pos.ne').deriv]
    have hpow : 4 * C₅ / Λ₅ < L ^ 5 := by
      rw [← hL0_pow5]
      exact pow_lt_pow_left₀ hL hL0_pos.le (by norm_num)
    have hmul : 4 * C₅ < Λ₅ * L ^ 5 := by
      have := mul_lt_mul_of_pos_left hpow hΛ
      have hcancel : Λ₅ * (4 * C₅ / Λ₅) = 4 * C₅ := mul_div_cancel₀ (4 * C₅) hΛ.ne'
      linarith
    have hdiv : 4 * C₅ / L ^ 5 < Λ₅ := (div_lt_iff₀ (pow_pos hL_pos 5)).mpr (by linarith)
    linarith
  refine ⟨fun L hL => V_casimir5_hasDerivAt Λ₅ C₅ L hL.ne',
    fun L hL => ⟨V_casimir5_deriv_hasDerivAt Λ₅ C₅ L hL.ne', by positivity⟩,
    hL0_pos, hderiv_zero, hV_val, ?_⟩
  intro L hL hne
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · exact hanti ⟨hL, hlt.le⟩ ⟨hL0_pos, le_refl _⟩ hlt
  · exact hmono Set.self_mem_Ici hgt.le hgt

/-- **Honest Flat-5D Power-Law Tuning Obstruction (`flat_casimir_hierarchy_tuning_nogo`):**
for ANY `Λ₅ > 0, C₅ > 0`:
1. For every target thickness `N_target > 0`, `N_target ≤ L_cas Λ₅ C₅ ↔ N_target ^ 5 ≤ 4 * C₅ / Λ₅`;
2. Specializing at `N_target = 35`: **`35 ≤ L_cas Λ₅ C₅ ↔ 52521875 ≤ 4 * C₅ / Λ₅`**,
   proving flat-5D power-law Casimir stabilization requires a `> 5.25 × 10⁷` tuning of
   `4 C₅ / Λ₅` to reach `N₅ ≥ 35`. -/
theorem flat_casimir_hierarchy_tuning_nogo {Λ₅ C₅ : ℝ} (hΛ : 0 < Λ₅) (hC : 0 < C₅) :
    (∀ N_target : ℝ, 0 < N_target →
      (N_target ≤ L_cas Λ₅ C₅ ↔ N_target ^ 5 ≤ 4 * C₅ / Λ₅)) ∧
    ((35 : ℝ) ≤ L_cas Λ₅ C₅ ↔ (52521875 : ℝ) ≤ 4 * C₅ / Λ₅) := by
  have hgen : ∀ N_target : ℝ, 0 < N_target →
      (N_target ≤ L_cas Λ₅ C₅ ↔ N_target ^ 5 ≤ 4 * C₅ / Λ₅) := by
    intro N_target hN
    rw [← L_cas_pow_five hΛ hC]
    exact (pow_le_pow_iff_left₀ hN.le (L_cas_pos hΛ hC).le (by norm_num : 5 ≠ 0)).symm
  refine ⟨hgen, ?_⟩
  have h35 := hgen 35 (by norm_num)
  norm_num at h35
  exact h35

/-- **Part 1 Headline Theorem (Module 53, `.mathematics`):**
exact flat-5D Casimir + bulk-tension strict convex stabilization at `L_cas = (4 C₅ / Λ₅)^(1/5)`
paired with the honest 5th-power hierarchy tuning no-go `35 ≤ L_cas ↔ 52521875 ≤ 4 C₅ / Λ₅`. -/
theorem flat_casimir_5d_stabilization_and_power_law_tuning_nogo :
    (∀ Λ₅ C₅ : ℝ, 0 < Λ₅ → 0 < C₅ →
      (∀ L : ℝ, 0 < L → HasDerivAt (V_casimir5 Λ₅ C₅) (Λ₅ - 4 * C₅ / L ^ 5) L) ∧
      (∀ L : ℝ, 0 < L →
        HasDerivAt (fun x : ℝ => Λ₅ - 4 * C₅ / x ^ 5) (20 * C₅ / L ^ 6) L ∧
        0 < 20 * C₅ / L ^ 6) ∧
      0 < L_cas Λ₅ C₅ ∧
      deriv (V_casimir5 Λ₅ C₅) (L_cas Λ₅ C₅) = 0 ∧
      V_casimir5 Λ₅ C₅ (L_cas Λ₅ C₅) = (5 / 4 : ℝ) * Λ₅ * L_cas Λ₅ C₅ ∧
      (∀ L : ℝ, 0 < L → L ≠ L_cas Λ₅ C₅ →
        V_casimir5 Λ₅ C₅ (L_cas Λ₅ C₅) < V_casimir5 Λ₅ C₅ L)) ∧
    (∀ Λ₅ C₅ : ℝ, 0 < Λ₅ → 0 < C₅ →
      (∀ N_target : ℝ, 0 < N_target →
        (N_target ≤ L_cas Λ₅ C₅ ↔ N_target ^ 5 ≤ 4 * C₅ / Λ₅)) ∧
      ((35 : ℝ) ≤ L_cas Λ₅ C₅ ↔ (52521875 : ℝ) ≤ 4 * C₅ / Λ₅)) :=
  ⟨fun _ _ hΛ hC => casimir_5d_flat_unique_min hΛ hC,
   fun _ _ hΛ hC => flat_casimir_hierarchy_tuning_nogo hΛ hC⟩

end FlatCasimirFiveDimStabilization

/-! ## Part 2 — First-Principles 5D Warped `AdS₅` Goldberger–Wise Bulk ODE, Exact On-Shell Potential & `O(1) → N₅ ∈ (35, 38)` Exponential Hierarchy -/

section WarpedAdS5GoldbergerWise

/-- Exact growing-mode amplitude `A` of the 5D warped `AdS₅` Goldberger–Wise bulk scalar. -/
def gwA (k ε L v₀ v_L : ℝ) : ℝ :=
  (Real.exp (-(k * L))) ^ (4 + ε) * (v_L - v₀ * (Real.exp (-(k * L))) ^ ε) /
    (1 - (Real.exp (-(k * L))) ^ (4 + 2 * ε))

/-- Exact decaying-mode amplitude `B` of the 5D warped `AdS₅` Goldberger–Wise bulk scalar. -/
def gwB (k ε L v₀ v_L : ℝ) : ℝ :=
  (v₀ - v_L * (Real.exp (-(k * L))) ^ (4 + ε)) /
    (1 - (Real.exp (-(k * L))) ^ (4 + 2 * ε))

/-- Exact 5D warped `AdS₅` Goldberger–Wise bulk scalar profile
`φ(y) = A exp((4 + ε) k y) + B exp(-(ε k y))`. -/
def gwPhi (k ε L v₀ v_L y : ℝ) : ℝ :=
  gwA k ε L v₀ v_L * Real.exp ((4 + ε) * k * y) +
    gwB k ε L v₀ v_L * Real.exp (-(ε * k * y))

/-- Exact first bulk derivative `φ'(y)` of `gwPhi`. -/
def gwPhi' (k ε L v₀ v_L y : ℝ) : ℝ :=
  gwA k ε L v₀ v_L * ((4 + ε) * k) * Real.exp ((4 + ε) * k * y) -
    gwB k ε L v₀ v_L * (ε * k) * Real.exp (-(ε * k * y))

/-- Exact second bulk derivative `φ''(y)` of `gwPhi`. -/
def gwPhi'' (k ε L v₀ v_L y : ℝ) : ℝ :=
  gwA k ε L v₀ v_L * ((4 + ε) * k) ^ 2 * Real.exp ((4 + ε) * k * y) +
    gwB k ε L v₀ v_L * (ε * k) ^ 2 * Real.exp (-(ε * k * y))

/-- Exact on-shell 5D Goldberger–Wise potential evaluated as a function of warp factor
`u = exp(-(k L))`. -/
def V_GW_exact (k ε v₀ v_L u : ℝ) : ℝ :=
  k * ε * v₀ ^ 2 +
    k * ((4 + 2 * ε) * u ^ 4 * (v_L - v₀ * u ^ ε) ^ 2) / (1 - u ^ (4 + 2 * ε)) -
    k * ε * u ^ 4 * v_L ^ 2

lemma gwPhi_hasDerivAt (k ε L v₀ v_L y : ℝ) :
    HasDerivAt (gwPhi k ε L v₀ v_L) (gwPhi' k ε L v₀ v_L y) y := by
  have h1 : HasDerivAt (fun t : ℝ => Real.exp ((4 + ε) * k * t))
      (((4 + ε) * k) * Real.exp ((4 + ε) * k * y)) y := by
    have hlin : HasDerivAt (fun t : ℝ => (4 + ε) * k * t) ((4 + ε) * k) y := by
      simpa using (hasDerivAt_id y).const_mul ((4 + ε) * k)
    convert hlin.exp using 1
    ring
  have h2 : HasDerivAt (fun t : ℝ => Real.exp (-(ε * k * t)))
      (-(ε * k) * Real.exp (-(ε * k * y))) y := by
    have hlin : HasDerivAt (fun t : ℝ => -(ε * k * t)) (-(ε * k)) y := by
      have hm : HasDerivAt (fun t : ℝ => ε * k * t) (ε * k) y := by
        simpa using (hasDerivAt_id y).const_mul (ε * k)
      exact hm.fun_neg
    convert hlin.exp using 1
    ring
  have hsum := (h1.const_mul (gwA k ε L v₀ v_L)).fun_add (h2.const_mul (gwB k ε L v₀ v_L))
  have hfun : (fun t : ℝ => gwA k ε L v₀ v_L * Real.exp ((4 + ε) * k * t) +
      gwB k ε L v₀ v_L * Real.exp (-(ε * k * t))) = gwPhi k ε L v₀ v_L := by
    funext t; rfl
  rw [hfun] at hsum
  convert hsum using 1
  unfold gwPhi'
  ring

lemma gwPhi'_hasDerivAt (k ε L v₀ v_L y : ℝ) :
    HasDerivAt (gwPhi' k ε L v₀ v_L) (gwPhi'' k ε L v₀ v_L y) y := by
  have h1 : HasDerivAt (fun t : ℝ => Real.exp ((4 + ε) * k * t))
      (((4 + ε) * k) * Real.exp ((4 + ε) * k * y)) y := by
    have hlin : HasDerivAt (fun t : ℝ => (4 + ε) * k * t) ((4 + ε) * k) y := by
      simpa using (hasDerivAt_id y).const_mul ((4 + ε) * k)
    convert hlin.exp using 1
    ring
  have h2 : HasDerivAt (fun t : ℝ => Real.exp (-(ε * k * t)))
      (-(ε * k) * Real.exp (-(ε * k * y))) y := by
    have hlin : HasDerivAt (fun t : ℝ => -(ε * k * t)) (-(ε * k)) y := by
      have hm : HasDerivAt (fun t : ℝ => ε * k * t) (ε * k) y := by
        simpa using (hasDerivAt_id y).const_mul (ε * k)
      exact hm.fun_neg
    convert hlin.exp using 1
    ring
  have hdiff :=
    (h1.const_mul (gwA k ε L v₀ v_L * ((4 + ε) * k))).fun_sub
      (h2.const_mul (gwB k ε L v₀ v_L * (ε * k)))
  have hfun : (fun t : ℝ => gwA k ε L v₀ v_L * ((4 + ε) * k) * Real.exp ((4 + ε) * k * t) -
      gwB k ε L v₀ v_L * (ε * k) * Real.exp (-(ε * k * t))) = gwPhi' k ε L v₀ v_L := by
    funext t; rfl
  rw [hfun] at hdiff
  convert hdiff using 1
  unfold gwPhi''
  ring

lemma gwPhi_ode (k ε L v₀ v_L y : ℝ) :
    gwPhi'' k ε L v₀ v_L y - 4 * k * gwPhi' k ε L v₀ v_L y -
      (k ^ 2 * ε * (4 + ε)) * gwPhi k ε L v₀ v_L y = 0 := by
  unfold gwPhi gwPhi' gwPhi''
  ring

lemma gwPhi_ibp_hasDerivAt (k ε L v₀ v_L y : ℝ) :
    HasDerivAt
      (fun t : ℝ => Real.exp (-(4 * k * t)) * gwPhi k ε L v₀ v_L t * gwPhi' k ε L v₀ v_L t)
      (Real.exp (-(4 * k * y)) *
        ((gwPhi' k ε L v₀ v_L y) ^ 2 + (k ^ 2 * ε * (4 + ε)) * (gwPhi k ε L v₀ v_L y) ^ 2)) y := by
  have he : HasDerivAt (fun t : ℝ => Real.exp (-(4 * k * t)))
      (-(4 * k) * Real.exp (-(4 * k * y))) y := by
    have hlin : HasDerivAt (fun t : ℝ => -(4 * k * t)) (-(4 * k)) y := by
      have hm : HasDerivAt (fun t : ℝ => 4 * k * t) (4 * k) y := by
        simpa using (hasDerivAt_id y).const_mul (4 * k)
      exact hm.fun_neg
    convert hlin.exp using 1
    ring
  have hprod := (he.mul (gwPhi_hasDerivAt k ε L v₀ v_L y)).mul (gwPhi'_hasDerivAt k ε L v₀ v_L y)
  have hode := gwPhi_ode k ε L v₀ v_L y
  convert hprod using 1
  have hsub : gwPhi'' k ε L v₀ v_L y - 4 * k * gwPhi' k ε L v₀ v_L y =
      (k ^ 2 * ε * (4 + ε)) * gwPhi k ε L v₀ v_L y := by linarith
  calc
    Real.exp (-(4 * k * y)) *
        ((gwPhi' k ε L v₀ v_L y) ^ 2 + (k ^ 2 * ε * (4 + ε)) * (gwPhi k ε L v₀ v_L y) ^ 2)
      = Real.exp (-(4 * k * y)) *
          ((gwPhi' k ε L v₀ v_L y) ^ 2 +
            gwPhi k ε L v₀ v_L y * (gwPhi'' k ε L v₀ v_L y - 4 * k * gwPhi' k ε L v₀ v_L y)) := by
          rw [hsub]; ring
    _ = (-(4 * k) * Real.exp (-(4 * k * y)) * gwPhi k ε L v₀ v_L y +
          Real.exp (-(4 * k * y)) * gwPhi' k ε L v₀ v_L y) * gwPhi' k ε L v₀ v_L y +
          Real.exp (-(4 * k * y)) * gwPhi k ε L v₀ v_L y * gwPhi'' k ε L v₀ v_L y := by
          ring

/-- **First-Principles 5D Warped `AdS₅` Goldberger–Wise Bulk ODE & Exact On-Shell Potential
(`gw_5d_bulk_ode_and_exact_potential`):**
for ANY curvature `k > 0`, bulk-mass exponent `ε > 0`, thickness `L > 0`, and boundary values
`v₀, v_L : ℝ`:
1. Exact 5D Euler–Lagrange ODE for ALL `y : ℝ`: `HasDerivAt (gwPhi ...) (gwPhi' ... y) y`,
   `HasDerivAt (gwPhi' ...) (gwPhi'' ... y) y`, and
   `gwPhi'' y - 4 k gwPhi' y - (k² ε (4 + ε)) gwPhi y = 0`;
2. Exact Dirichlet boundary conditions `gwPhi 0 = v₀` and `gwPhi L = v_L`;
3. **Exact Integration-by-Parts FTC Theorem:**
   `HasDerivAt (fun y => exp(-(4 k y)) * gwPhi y * gwPhi' y) (exp(-(4 k y)) * ((gwPhi' y)² + (k² ε (4 + ε)) (gwPhi y)²)) y`
   and exact on-shell bulk action integral
   `∫ y in (0 : ℝ)..L, exp(-(4 k y)) * ((gwPhi' y)² + (k² ε (4 + ε)) (gwPhi y)²) = V_GW_exact k ε v₀ v_L (exp(-(k L)))`. -/
theorem gw_5d_bulk_ode_and_exact_potential {k ε L : ℝ} (hk : 0 < k) (hε : 0 < ε) (hL : 0 < L)
    (v₀ v_L : ℝ) :
    (∀ y : ℝ,
      HasDerivAt (gwPhi k ε L v₀ v_L) (gwPhi' k ε L v₀ v_L y) y ∧
      HasDerivAt (gwPhi' k ε L v₀ v_L) (gwPhi'' k ε L v₀ v_L y) y ∧
      gwPhi'' k ε L v₀ v_L y - 4 * k * gwPhi' k ε L v₀ v_L y -
        (k ^ 2 * ε * (4 + ε)) * gwPhi k ε L v₀ v_L y = 0) ∧
    gwPhi k ε L v₀ v_L 0 = v₀ ∧
    gwPhi k ε L v₀ v_L L = v_L ∧
    (∀ y : ℝ,
      HasDerivAt
        (fun t : ℝ => Real.exp (-(4 * k * t)) * gwPhi k ε L v₀ v_L t * gwPhi' k ε L v₀ v_L t)
        (Real.exp (-(4 * k * y)) *
          ((gwPhi' k ε L v₀ v_L y) ^ 2 + (k ^ 2 * ε * (4 + ε)) * (gwPhi k ε L v₀ v_L y) ^ 2)) y) ∧
    (∫ y in (0 : ℝ)..L,
      Real.exp (-(4 * k * y)) *
        ((gwPhi' k ε L v₀ v_L y) ^ 2 + (k ^ 2 * ε * (4 + ε)) * (gwPhi k ε L v₀ v_L y) ^ 2)) =
      V_GW_exact k ε v₀ v_L (Real.exp (-(k * L))) := by
  set u : ℝ := Real.exp (-(k * L))
  have hu_pos : 0 < u := Real.exp_pos _
  have hu_lt1 : u < 1 := Real.exp_lt_one_iff.mpr (neg_lt_zero.mpr (mul_pos hk hL))
  have hden_pos : 0 < 1 - u ^ (4 + 2 * ε) := by
    have : u ^ (4 + 2 * ε) < 1 := Real.rpow_lt_one hu_pos.le hu_lt1 (by linarith)
    linarith
  have hden_ne : 1 - u ^ (4 + 2 * ε) ≠ 0 := hden_pos.ne'
  have hu_rpow_mul : u ^ (4 + ε) * u ^ ε = u ^ (4 + 2 * ε) := by
    rw [← Real.rpow_add hu_pos]
    congr 1; ring
  have hu_4_mul : u ^ 4 * u ^ ε = u ^ (4 + ε) := by
    have h4 : u ^ (4 : ℕ) = u ^ (4 : ℝ) := (Real.rpow_natCast u 4).symm
    rw [h4, ← Real.rpow_add hu_pos]
  have hexp_pos_cancel : u ^ (4 + ε) * Real.exp ((4 + ε) * k * L) = 1 := by
    dsimp only [u]
    rw [← Real.exp_mul, ← Real.exp_add]
    have h0 : -(k * L) * (4 + ε) + (4 + ε) * k * L = 0 := by ring
    rw [h0, Real.exp_zero]
  have hexp_neg_eq : Real.exp (-(ε * k * L)) = u ^ ε := by
    dsimp only [u]
    rw [← Real.exp_mul]
    congr 1; ring
  have hexp_4_eq : Real.exp (-(4 * k * L)) = u ^ 4 := by
    dsimp only [u]
    rw [← Real.exp_nat_mul]
    congr 1; ring
  have hbc0 : gwPhi k ε L v₀ v_L 0 = v₀ := by
    unfold gwPhi gwA gwB
    simp only [mul_zero, neg_zero, Real.exp_zero, mul_one]
    change u ^ (4 + ε) * (v_L - v₀ * u ^ ε) / (1 - u ^ (4 + 2 * ε)) +
      (v₀ - v_L * u ^ (4 + ε)) / (1 - u ^ (4 + 2 * ε)) = v₀
    rw [← add_div, div_eq_iff hden_ne]
    calc u ^ (4 + ε) * (v_L - v₀ * u ^ ε) + (v₀ - v_L * u ^ (4 + ε))
        = v₀ - v₀ * (u ^ (4 + ε) * u ^ ε) := by ring
      _ = v₀ - v₀ * u ^ (4 + 2 * ε) := by rw [hu_rpow_mul]
      _ = v₀ * (1 - u ^ (4 + 2 * ε)) := by ring
  have hbcL : gwPhi k ε L v₀ v_L L = v_L := by
    unfold gwPhi gwA gwB
    rw [hexp_neg_eq]
    change (u ^ (4 + ε) * (v_L - v₀ * u ^ ε) / (1 - u ^ (4 + 2 * ε))) *
        Real.exp ((4 + ε) * k * L) +
      ((v₀ - v_L * u ^ (4 + ε)) / (1 - u ^ (4 + 2 * ε))) * u ^ ε = v_L
    have hterm1 : (u ^ (4 + ε) * (v_L - v₀ * u ^ ε) / (1 - u ^ (4 + 2 * ε))) *
        Real.exp ((4 + ε) * k * L) = (v_L - v₀ * u ^ ε) / (1 - u ^ (4 + 2 * ε)) := by
      rw [div_mul_eq_mul_div,
        show u ^ (4 + ε) * (v_L - v₀ * u ^ ε) * Real.exp ((4 + ε) * k * L) =
          (u ^ (4 + ε) * Real.exp ((4 + ε) * k * L)) * (v_L - v₀ * u ^ ε) by ring,
        hexp_pos_cancel, one_mul]
    rw [hterm1, div_mul_eq_mul_div, ← add_div, div_eq_iff hden_ne]
    calc (v_L - v₀ * u ^ ε) + (v₀ - v_L * u ^ (4 + ε)) * u ^ ε
        = v_L - v_L * (u ^ (4 + ε) * u ^ ε) := by ring
      _ = v_L - v_L * u ^ (4 + 2 * ε) := by rw [hu_rpow_mul]
      _ = v_L * (1 - u ^ (4 + 2 * ε)) := by ring
  have hint :
      (∫ y in (0 : ℝ)..L,
        Real.exp (-(4 * k * y)) *
          ((gwPhi' k ε L v₀ v_L y) ^ 2 + (k ^ 2 * ε * (4 + ε)) * (gwPhi k ε L v₀ v_L y) ^ 2)) =
        V_GW_exact k ε v₀ v_L u := by
    have hcont : Continuous fun y : ℝ =>
        Real.exp (-(4 * k * y)) *
          ((gwPhi' k ε L v₀ v_L y) ^ 2 + (k ^ 2 * ε * (4 + ε)) * (gwPhi k ε L v₀ v_L y) ^ 2) := by
      unfold gwPhi gwPhi'
      fun_prop
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt
      (fun y _ => gwPhi_ibp_hasDerivAt k ε L v₀ v_L y) (hcont.intervalIntegrable 0 L)]
    rw [hbcL, hbc0, hexp_4_eq]
    simp only [mul_zero, neg_zero, Real.exp_zero, one_mul]
    have hphi'0 : gwPhi' k ε L v₀ v_L 0 =
        k * (4 + 2 * ε) * gwA k ε L v₀ v_L - k * ε * v₀ := by
      have hAB : gwA k ε L v₀ v_L + gwB k ε L v₀ v_L = v₀ := by
        simpa [gwPhi, mul_zero, neg_zero, Real.exp_zero, mul_one] using hbc0
      unfold gwPhi'
      simp only [mul_zero, neg_zero, Real.exp_zero, mul_one]
      have hmul : k * ε * v₀ = k * ε * (gwA k ε L v₀ v_L + gwB k ε L v₀ v_L) :=
        congrArg (k * ε * ·) hAB.symm
      rw [hmul]
      ring
    have hphi'L : gwPhi' k ε L v₀ v_L L =
        k * (4 + 2 * ε) * (gwA k ε L v₀ v_L * Real.exp ((4 + ε) * k * L)) - k * ε * v_L := by
      have hAB : gwA k ε L v₀ v_L * Real.exp ((4 + ε) * k * L) +
          gwB k ε L v₀ v_L * Real.exp (-(ε * k * L)) = v_L := hbcL
      unfold gwPhi'
      have hmul : k * ε * v_L = k * ε * (gwA k ε L v₀ v_L * Real.exp ((4 + ε) * k * L) +
          gwB k ε L v₀ v_L * Real.exp (-(ε * k * L))) :=
        congrArg (k * ε * ·) hAB.symm
      rw [hmul]
      ring
    rw [hphi'L, hphi'0]
    have hA_exp : gwA k ε L v₀ v_L * Real.exp ((4 + ε) * k * L) =
        (v_L - v₀ * u ^ ε) / (1 - u ^ (4 + 2 * ε)) := by
      unfold gwA
      change (u ^ (4 + ε) * (v_L - v₀ * u ^ ε) / (1 - u ^ (4 + 2 * ε))) *
          Real.exp ((4 + ε) * k * L) = (v_L - v₀ * u ^ ε) / (1 - u ^ (4 + 2 * ε))
      rw [div_mul_eq_mul_div,
        show u ^ (4 + ε) * (v_L - v₀ * u ^ ε) * Real.exp ((4 + ε) * k * L) =
          (u ^ (4 + ε) * Real.exp ((4 + ε) * k * L)) * (v_L - v₀ * u ^ ε) by ring,
        hexp_pos_cancel, one_mul]
    have hA_eq : gwA k ε L v₀ v_L =
        u ^ 4 * u ^ ε * (v_L - v₀ * u ^ ε) / (1 - u ^ (4 + 2 * ε)) := by
      unfold gwA
      change u ^ (4 + ε) * (v_L - v₀ * u ^ ε) / (1 - u ^ (4 + 2 * ε)) =
        u ^ 4 * u ^ ε * (v_L - v₀ * u ^ ε) / (1 - u ^ (4 + 2 * ε))
      rw [hu_4_mul]
    rw [hA_exp, hA_eq]
    unfold V_GW_exact
    field_simp [hden_ne]
    ring
  exact ⟨fun y => ⟨gwPhi_hasDerivAt k ε L v₀ v_L y, gwPhi'_hasDerivAt k ε L v₀ v_L y,
    gwPhi_ode k ε L v₀ v_L y⟩, hbc0, hbcL, fun y => gwPhi_ibp_hasDerivAt k ε L v₀ v_L y, hint⟩

/-- Leading Goldberger–Wise radion potential `V_GW_lead c ε v₀ v_L u = c u⁴ (v_L - v₀ u^ε)²`. -/
def V_GW_lead (c ε v₀ v_L u : ℝ) : ℝ :=
  c * u ^ 4 * (v_L - v₀ * u ^ ε) ^ 2

/-- Goldberger–Wise equilibrium warp factor `u_GW ε v₀ v_L = (v_L / v₀)^(1/ε)`. -/
def u_GW (ε v₀ v_L : ℝ) : ℝ :=
  (v_L / v₀) ^ (1 / ε)

/-- Goldberger–Wise equilibrium dimensionless bulk thickness `kL_GW ε v₀ v_L = (1/ε) log(v₀ / v_L)`. -/
def kL_GW (ε v₀ v_L : ℝ) : ℝ :=
  (1 / ε) * Real.log (v₀ / v_L)

lemma u_GW_pow_eps {ε v₀ v_L : ℝ} (hε : 0 < ε) (hvL : 0 < v_L) (hv₀ : 0 < v₀) :
    (u_GW ε v₀ v_L) ^ ε = v_L / v₀ := by
  unfold u_GW
  rw [← Real.rpow_mul (div_nonneg hvL.le hv₀.le)]
  have h1 : 1 / ε * ε = 1 := one_div_mul_cancel hε.ne'
  rw [h1, Real.rpow_one]

lemma exp_neg_kL_GW {ε v₀ v_L : ℝ} (hvL : 0 < v_L) (hv₀ : 0 < v₀) :
    Real.exp (-(kL_GW ε v₀ v_L)) = u_GW ε v₀ v_L := by
  unfold kL_GW u_GW
  rw [Real.rpow_def_of_pos (div_pos hvL hv₀)]
  congr 1
  rw [Real.log_div hv₀.ne' hvL.ne', Real.log_div hvL.ne' hv₀.ne']
  ring

lemma V_GW_lead_hasDerivAt (c ε v₀ v_L u : ℝ) (hu : 0 < u) :
    HasDerivAt (V_GW_lead c ε v₀ v_L)
      (4 * c * u ^ 3 * (v_L - v₀ * u ^ ε) ^ 2 -
        2 * c * ε * v₀ * u ^ (3 + ε) * (v_L - v₀ * u ^ ε)) u := by
  have hu_pow4 : HasDerivAt (fun x : ℝ => c * x ^ 4) (4 * c * u ^ 3) u := by
    convert (hasDerivAt_pow 4 u).const_mul c using 1
    ring
  have hu_eps : HasDerivAt (fun x : ℝ => x ^ ε) (ε * u ^ (ε - 1)) u :=
    Real.hasDerivAt_rpow_const (Or.inl hu.ne')
  have hg : HasDerivAt (fun x : ℝ => v_L - v₀ * x ^ ε) (-(v₀ * (ε * u ^ (ε - 1)))) u := by
    convert (hasDerivAt_const u v_L).sub (hu_eps.const_mul v₀) using 1
    ring
  have hg2 : HasDerivAt (fun x : ℝ => (v_L - v₀ * x ^ ε) ^ 2)
      (2 * (v_L - v₀ * u ^ ε) * (-(v₀ * (ε * u ^ (ε - 1))))) u := by
    simpa [pow_one] using hg.fun_pow 2
  have hprod := hu_pow4.fun_mul hg2
  have hfun : (fun x : ℝ => c * x ^ 4 * (v_L - v₀ * x ^ ε) ^ 2) = V_GW_lead c ε v₀ v_L := by
    funext x; rfl
  rw [hfun] at hprod
  convert hprod using 1
  have hpow : u ^ (4 : ℕ) * u ^ (ε - 1) = u ^ (3 + ε) := by
    rw [← Real.rpow_natCast u 4, ← Real.rpow_add hu]
    congr 1; ring
  calc 4 * c * u ^ 3 * (v_L - v₀ * u ^ ε) ^ 2 -
        2 * c * ε * v₀ * u ^ (3 + ε) * (v_L - v₀ * u ^ ε)
      = 4 * c * u ^ 3 * (v_L - v₀ * u ^ ε) ^ 2 -
        2 * c * ε * v₀ * (u ^ (4 : ℕ) * u ^ (ε - 1)) * (v_L - v₀ * u ^ ε) := by rw [hpow]
    _ = 4 * c * u ^ 3 * (v_L - v₀ * u ^ ε) ^ 2 +
        c * u ^ 4 * (2 * (v_L - v₀ * u ^ ε) * -(v₀ * (ε * u ^ (ε - 1)))) := by ring

/-- **Exact Leading Goldberger–Wise Unique Global Minimum & Positive Radion Curvature
(`gw_leading_unique_global_min`):**
for ALL `c > 0, ε > 0, 0 < v_L < v₀`:
1. `0 < u_GW ε v₀ v_L ∧ u_GW ε v₀ v_L < 1`, `Real.exp (-(kL_GW ε v₀ v_L)) = u_GW ε v₀ v_L`,
   and `0 < kL_GW ε v₀ v_L`;
2. **Strict Unique Global Minimum on `(0, 1)`:** `V_GW_lead c ε v₀ v_L (u_GW ε v₀ v_L) = 0` and
   `∀ u ∈ Set.Ioo 0 1, u ≠ u_GW ε v₀ v_L → 0 < V_GW_lead c ε v₀ v_L u`;
3. **Exact Stationarity & Strictly Positive Radion Mass-Squared (`HasDerivAt` 1st & 2nd deriv):**
   `HasDerivAt (V_GW_lead c ε v₀ v_L) 0 (u_GW ε v₀ v_L)` and
   `HasDerivAt (deriv (V_GW_lead c ε v₀ v_L)) (2 * c * ε ^ 2 * v_L ^ 2 * (u_GW ε v₀ v_L) ^ 2) (u_GW ε v₀ v_L)`
   with `0 < 2 * c * ε ^ 2 * v_L ^ 2 * (u_GW ε v₀ v_L) ^ 2`. -/
theorem gw_leading_unique_global_min {c ε v₀ v_L : ℝ}
    (hc : 0 < c) (hε : 0 < ε) (hvL : 0 < v_L) (hord : v_L < v₀) :
    0 < u_GW ε v₀ v_L ∧ u_GW ε v₀ v_L < 1 ∧
    Real.exp (-(kL_GW ε v₀ v_L)) = u_GW ε v₀ v_L ∧
    0 < kL_GW ε v₀ v_L ∧
    V_GW_lead c ε v₀ v_L (u_GW ε v₀ v_L) = 0 ∧
    (∀ u ∈ Set.Ioo (0 : ℝ) 1, u ≠ u_GW ε v₀ v_L → 0 < V_GW_lead c ε v₀ v_L u) ∧
    HasDerivAt (V_GW_lead c ε v₀ v_L) 0 (u_GW ε v₀ v_L) ∧
    HasDerivAt (deriv (V_GW_lead c ε v₀ v_L))
      (2 * c * ε ^ 2 * v_L ^ 2 * (u_GW ε v₀ v_L) ^ 2) (u_GW ε v₀ v_L) ∧
    0 < 2 * c * ε ^ 2 * v_L ^ 2 * (u_GW ε v₀ v_L) ^ 2 := by
  have hv₀ : 0 < v₀ := lt_trans hvL hord
  set ustar : ℝ := u_GW ε v₀ v_L
  have hratio_pos : 0 < v_L / v₀ := div_pos hvL hv₀
  have hratio_lt1 : v_L / v₀ < 1 := (div_lt_one hv₀).mpr hord
  have hu_pos : 0 < ustar := Real.rpow_pos_of_pos hratio_pos _
  have hu_lt1 : ustar < 1 := Real.rpow_lt_one hratio_pos.le hratio_lt1 (one_div_pos.mpr hε)
  have hexp_eq : Real.exp (-(kL_GW ε v₀ v_L)) = ustar := exp_neg_kL_GW hvL hv₀
  have hkL_pos : 0 < kL_GW ε v₀ v_L :=
    mul_pos (one_div_pos.mpr hε) (Real.log_pos ((one_lt_div hvL).mpr hord))
  have hg_zero : v_L - v₀ * ustar ^ ε = 0 := by
    rw [u_GW_pow_eps hε hvL hv₀]
    field_simp [hv₀.ne']
    ring
  have hV_zero : V_GW_lead c ε v₀ v_L ustar = 0 := by
    unfold V_GW_lead
    rw [hg_zero]
    ring
  have hV_strict : ∀ u ∈ Set.Ioo (0 : ℝ) 1, u ≠ ustar → 0 < V_GW_lead c ε v₀ v_L u := by
    intro u hu hne
    unfold V_GW_lead
    have hg_ne : v_L - v₀ * u ^ ε ≠ 0 := by
      intro h0
      have hpow : u ^ ε = v_L / v₀ := by
        rw [eq_div_iff hv₀.ne']
        linarith
      have heq : u = ustar := by
        calc u = u ^ (1 : ℝ) := (Real.rpow_one u).symm
          _ = u ^ (ε * (1 / ε)) := by rw [mul_one_div_cancel hε.ne']
          _ = (u ^ ε) ^ (1 / ε) := Real.rpow_mul hu.1.le ε (1 / ε)
          _ = ustar := by rw [hpow]; rfl
      exact hne heq
    exact mul_pos (mul_pos hc (pow_pos hu.1 4)) (sq_pos_of_ne_zero hg_ne)
  have hderiv1 : HasDerivAt (V_GW_lead c ε v₀ v_L) 0 ustar := by
    have hd := V_GW_lead_hasDerivAt c ε v₀ v_L ustar hu_pos
    rw [hg_zero] at hd
    simpa using hd
  have hderiv2 : HasDerivAt (deriv (V_GW_lead c ε v₀ v_L))
      (2 * c * ε ^ 2 * v_L ^ 2 * ustar ^ 2) ustar := by
    let f1 : ℝ → ℝ := fun x =>
      4 * c * x ^ 3 * (v_L - v₀ * x ^ ε) ^ 2 -
        2 * c * ε * v₀ * x ^ (3 + ε) * (v_L - v₀ * x ^ ε)
    have hev : deriv (V_GW_lead c ε v₀ v_L) =ᶠ[nhds ustar] f1 := by
      filter_upwards [Ioi_mem_nhds hu_pos] with x hx
      exact (V_GW_lead_hasDerivAt c ε v₀ v_L x hx).deriv
    refine HasDerivAt.congr_of_eventuallyEq ?_ hev
    have hu_eps : HasDerivAt (fun x : ℝ => x ^ ε) (ε * ustar ^ (ε - 1)) ustar :=
      Real.hasDerivAt_rpow_const (Or.inl hu_pos.ne')
    have hg : HasDerivAt (fun x : ℝ => v_L - v₀ * x ^ ε)
        (-(v₀ * (ε * ustar ^ (ε - 1)))) ustar := by
      convert (hasDerivAt_const ustar v_L).sub (hu_eps.const_mul v₀) using 1
      ring
    have hg2 : HasDerivAt (fun x : ℝ => (v_L - v₀ * x ^ ε) ^ 2) 0 ustar := by
      have hsq := hg.fun_pow 2
      rw [hg_zero] at hsq
      simpa using hsq
    have hterm1 : HasDerivAt (fun x : ℝ => 4 * c * x ^ 3 * (v_L - v₀ * x ^ ε) ^ 2) 0 ustar := by
      have hp3 : HasDerivAt (fun x : ℝ => 4 * c * x ^ 3) (12 * c * ustar ^ 2) ustar := by
        convert (hasDerivAt_pow 3 ustar).const_mul (4 * c) using 1
        ring
      have hm := hp3.fun_mul hg2
      rw [hg_zero] at hm
      simpa using hm
    have hterm2 : HasDerivAt
        (fun x : ℝ => 2 * c * ε * v₀ * x ^ (3 + ε) * (v_L - v₀ * x ^ ε))
        (-(2 * c * ε ^ 2 * v_L ^ 2 * ustar ^ 2)) ustar := by
      have hp : HasDerivAt (fun x : ℝ => 2 * c * ε * v₀ * x ^ (3 + ε))
          (2 * c * ε * v₀ * ((3 + ε) * ustar ^ (3 + ε - 1))) ustar :=
        (Real.hasDerivAt_rpow_const (Or.inl hu_pos.ne')).const_mul (2 * c * ε * v₀)
      have hm := hp.mul hg
      rw [hg_zero] at hm
      convert hm using 1
      have hpow_combine : ustar ^ (3 + ε) * ustar ^ (ε - 1) = (ustar ^ ε) ^ 2 * ustar ^ 2 := by
        rw [← Real.rpow_add hu_pos, ← Real.rpow_natCast (ustar ^ ε) 2,
          ← Real.rpow_mul hu_pos.le, ← Real.rpow_natCast ustar 2, ← Real.rpow_add hu_pos]
        congr 1; ring
      have hv_sq : v₀ ^ 2 * (ustar ^ ε) ^ 2 = v_L ^ 2 := by
        have h1 : v₀ * ustar ^ ε = v_L := by linarith
        nlinarith
      calc -(2 * c * ε ^ 2 * v_L ^ 2 * ustar ^ 2)
          = -(2 * c * ε ^ 2 * (v₀ ^ 2 * (ustar ^ ε) ^ 2) * ustar ^ 2) := by rw [hv_sq]
        _ = -(2 * c * ε ^ 2 * v₀ ^ 2 * ((ustar ^ ε) ^ 2 * ustar ^ 2)) := by ring
        _ = -(2 * c * ε ^ 2 * v₀ ^ 2 * (ustar ^ (3 + ε) * ustar ^ (ε - 1))) := by
              rw [hpow_combine]
        _ = 2 * c * ε * v₀ * ((3 + ε) * ustar ^ (3 + ε - 1)) * 0 +
              2 * c * ε * v₀ * ustar ^ (3 + ε) * -(v₀ * (ε * ustar ^ (ε - 1))) := by ring
    convert hterm1.sub hterm2 using 1
    ring
  exact ⟨hu_pos, hu_lt1, hexp_eq, hkL_pos, hV_zero, hV_strict, hderiv1, hderiv2, by positivity⟩

/-- Exact `O(1)` bulk-mass exponent `ε_half = (√17 - 4) / 2` corresponding to `m / k = 1 / 2`
(`ε_half (4 + ε_half) = 1 / 4`). -/
def ε_half : ℝ :=
  (Real.sqrt 17 - 4) / 2

lemma ε_half_bounds :
    ε_half * (4 + ε_half) = 1 / 4 ∧
    (61 / 1000 : ℝ) < ε_half ∧ ε_half < 62 / 1000 := by
  have hsq : Real.sqrt 17 ^ 2 = 17 := Real.sq_sqrt (by norm_num)
  have hquad : ε_half * (4 + ε_half) = 1 / 4 := by
    unfold ε_half
    nlinarith [hsq]
  have hlo : (4122 / 1000 : ℝ) < Real.sqrt 17 := by
    rw [Real.lt_sqrt (by norm_num)]
    norm_num
  have hhi : Real.sqrt 17 < (4124 / 1000 : ℝ) := by
    rw [Real.sqrt_lt' (by norm_num)]
    norm_num
  refine ⟨hquad, ?_, ?_⟩ <;> (unfold ε_half; linarith)

lemma log_ten_bounds :
    (23 / 10 : ℝ) < Real.log 10 ∧ Real.log 10 < 231 / 100 := by
  have hlo : Real.exp (23 / 10 : ℝ) < 10 := by
    have he : Real.exp 1 < 68 / 25 := lt_trans Real.exp_one_lt_d9 (by norm_num)
    have hpow10 : (Real.exp (23 / 10 : ℝ)) ^ 10 = (Real.exp 1) ^ 23 := by
      rw [← Real.exp_nat_mul, ← Real.exp_nat_mul]
      congr 1; norm_num
    have hlt10 : (Real.exp (23 / 10 : ℝ)) ^ 10 < (10 : ℝ) ^ 10 := by
      rw [hpow10]
      exact lt_trans (pow_lt_pow_left₀ he (Real.exp_pos 1).le (by norm_num)) (by norm_num)
    by_contra hge
    push Not at hge
    have : (10 : ℝ) ^ 10 ≤ (Real.exp (23 / 10 : ℝ)) ^ 10 :=
      pow_le_pow_left₀ (by norm_num) hge 10
    linarith
  have hhi : (10 : ℝ) < Real.exp (231 / 100 : ℝ) := by
    have hsum := Real.sum_le_exp_of_nonneg (show (0 : ℝ) ≤ 231 / 100 by norm_num) 8
    have hval : (10 : ℝ) < ∑ i ∈ Finset.range 8, (231 / 100 : ℝ) ^ i / (i.factorial : ℝ) := by
      simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, Nat.factorial]
      norm_num
    linarith
  exact ⟨(Real.lt_log_iff_exp_lt (by norm_num)).mpr hlo,
    (Real.log_lt_iff_lt_exp (by norm_num)).mpr hhi⟩

/-- **Exact Kernel-Certified `O(1) → N₅ ∈ (35, 38)` Goldberger–Wise Witness
(`gw_O1_hits_N5_35_to_38`):**
instantiated at pure `O(1)` inputs `m / k = 1 / 2` (`ε_half * (4 + ε_half) = 1 / 4`,
`61/1000 < ε_half < 62/1000`) and `v₀ / v_L = 10` (`23/10 < log 10 < 231/100`), proves:
**`35 < kL_GW ε_half 10 1 < 38`** and
**`Real.exp (-38) < u_GW ε_half 10 1 < Real.exp (-35)`**. -/
theorem gw_O1_hits_N5_35_to_38 :
    ε_half * (4 + ε_half) = 1 / 4 ∧
    (61 / 1000 : ℝ) < ε_half ∧ ε_half < 62 / 1000 ∧
    (23 / 10 : ℝ) < Real.log 10 ∧ Real.log 10 < 231 / 100 ∧
    (35 : ℝ) < kL_GW ε_half 10 1 ∧ kL_GW ε_half 10 1 < 38 ∧
    Real.exp (-38) < u_GW ε_half 10 1 ∧ u_GW ε_half 10 1 < Real.exp (-35) := by
  obtain ⟨hquad, hε_lo, hε_hi⟩ := ε_half_bounds
  obtain ⟨hlog_lo, hlog_hi⟩ := log_ten_bounds
  have hε_pos : 0 < ε_half := by linarith
  have hkL_eq : kL_GW ε_half 10 1 = Real.log 10 / ε_half := by
    unfold kL_GW
    simp only [div_one, one_div]
    ring
  have hkL_lo : (35 : ℝ) < kL_GW ε_half 10 1 := by
    rw [hkL_eq, lt_div_iff₀ hε_pos]
    nlinarith
  have hkL_hi : kL_GW ε_half 10 1 < 38 := by
    rw [hkL_eq, div_lt_iff₀ hε_pos]
    nlinarith
  have hexp_eq : u_GW ε_half 10 1 = Real.exp (-(kL_GW ε_half 10 1)) :=
    (exp_neg_kL_GW (by norm_num) (by norm_num)).symm
  have hu_lo : Real.exp (-38) < u_GW ε_half 10 1 := by
    rw [hexp_eq]
    exact Real.exp_lt_exp.mpr (by linarith)
  have hu_hi : u_GW ε_half 10 1 < Real.exp (-35) := by
    rw [hexp_eq]
    exact Real.exp_lt_exp.mpr (by linarith)
  exact ⟨hquad, hε_lo, hε_hi, hlog_lo, hlog_hi, hkL_lo, hkL_hi, hu_lo, hu_hi⟩

/-- **Part 2 Headline Theorem (Module 53, `.mathematics`):**
combines the first-principles 5D warped `AdS₅` Goldberger–Wise bulk scalar ODE & exact FTC
on-shell potential integral, the leading-potential strict unique global minimum & strictly positive
radion mass-squared on `(0, 1)`, and the kernel-certified `O(1) → N₅ ∈ (35, 38)` witness. -/
theorem warped_ads5_goldberger_wise_ode_potential_and_hierarchy :
    (∀ {k ε L : ℝ} (v₀ v_L : ℝ), 0 < k → 0 < ε → 0 < L →
      (∀ y : ℝ,
        HasDerivAt (gwPhi k ε L v₀ v_L) (gwPhi' k ε L v₀ v_L y) y ∧
        HasDerivAt (gwPhi' k ε L v₀ v_L) (gwPhi'' k ε L v₀ v_L y) y ∧
        gwPhi'' k ε L v₀ v_L y - 4 * k * gwPhi' k ε L v₀ v_L y -
          (k ^ 2 * ε * (4 + ε)) * gwPhi k ε L v₀ v_L y = 0) ∧
      gwPhi k ε L v₀ v_L 0 = v₀ ∧
      gwPhi k ε L v₀ v_L L = v_L ∧
      (∀ y : ℝ,
        HasDerivAt
          (fun t : ℝ => Real.exp (-(4 * k * t)) * gwPhi k ε L v₀ v_L t * gwPhi' k ε L v₀ v_L t)
          (Real.exp (-(4 * k * y)) *
            ((gwPhi' k ε L v₀ v_L y) ^ 2 + (k ^ 2 * ε * (4 + ε)) * (gwPhi k ε L v₀ v_L y) ^ 2)) y) ∧
      (∫ y in (0 : ℝ)..L,
        Real.exp (-(4 * k * y)) *
          ((gwPhi' k ε L v₀ v_L y) ^ 2 + (k ^ 2 * ε * (4 + ε)) * (gwPhi k ε L v₀ v_L y) ^ 2)) =
        V_GW_exact k ε v₀ v_L (Real.exp (-(k * L)))) ∧
    (∀ {c ε v₀ v_L : ℝ}, 0 < c → 0 < ε → 0 < v_L → v_L < v₀ →
      0 < u_GW ε v₀ v_L ∧ u_GW ε v₀ v_L < 1 ∧
      Real.exp (-(kL_GW ε v₀ v_L)) = u_GW ε v₀ v_L ∧
      0 < kL_GW ε v₀ v_L ∧
      V_GW_lead c ε v₀ v_L (u_GW ε v₀ v_L) = 0 ∧
      (∀ u ∈ Set.Ioo (0 : ℝ) 1, u ≠ u_GW ε v₀ v_L → 0 < V_GW_lead c ε v₀ v_L u) ∧
      HasDerivAt (V_GW_lead c ε v₀ v_L) 0 (u_GW ε v₀ v_L) ∧
      HasDerivAt (deriv (V_GW_lead c ε v₀ v_L))
        (2 * c * ε ^ 2 * v_L ^ 2 * (u_GW ε v₀ v_L) ^ 2) (u_GW ε v₀ v_L) ∧
      0 < 2 * c * ε ^ 2 * v_L ^ 2 * (u_GW ε v₀ v_L) ^ 2) ∧
    (ε_half * (4 + ε_half) = 1 / 4 ∧
      (61 / 1000 : ℝ) < ε_half ∧ ε_half < 62 / 1000 ∧
      (23 / 10 : ℝ) < Real.log 10 ∧ Real.log 10 < 231 / 100 ∧
      (35 : ℝ) < kL_GW ε_half 10 1 ∧ kL_GW ε_half 10 1 < 38 ∧
      Real.exp (-38) < u_GW ε_half 10 1 ∧ u_GW ε_half 10 1 < Real.exp (-35)) :=
  ⟨fun v₀ v_L hk hε hL => gw_5d_bulk_ode_and_exact_potential hk hε hL v₀ v_L,
   fun hc hε hvL hord => gw_leading_unique_global_min hc hε hvL hord,
   gw_O1_hits_N5_35_to_38⟩

end WarpedAdS5GoldbergerWise

/-! ## Part 3 — Exact Exponential Route D′ Coupling–Hierarchy Unification Law -/

section RouteDPrimeCouplingHierarchyUnification

/-- **Part 3 Headline Theorem (Module 53, `.mathematics`, chaining Mod 49):**
substituting the Goldberger–Wise thickness `N₅ = kL_GW ε v₀ v_L = (1 / ε) log (v₀ / v_L)` as an
effective flat-stack-to-warped-`AdS₅` bulk-thickness algebraic bridge into Module 49's flat-stack
Route D′ equations (`1 / α_U = (2 / π) c_F N₅`, `α_em_inv = (8 / 3) (1 / α_U)`,
`M_Pl_sq * a_sq = (4 / π) c_R N₅`, using the unreduced Planck-mass convention `M_Pl_sq = 1 / G`
matching Mod 49 `.2` & Mod 51, differing by `8 π` from reduced `M_Pl_red_sq = 1 / (8 π G)`) yields:
1. Exact logarithmic coupling formulas
   `1 / α_U = (2 c_F / (π ε)) log (v₀ / v_L)` and
   `α_em_inv = (16 c_F / (3 π ε)) log (v₀ / v_L)`;
2. **Exact Exponential Alpha–Hierarchy Bridge:**
   `exp(-N₅) = (v_L / v₀)^(1/ε) = u_GW ε v₀ v_L`,
   `u_GW ε v₀ v_L = exp(-(π / (2 c_F α_U)))`, and
   `u_GW ε v₀ v_L = exp(-(3 π / (16 c_F (1 / α_em_inv))))`;
3. **Cutoff Independence Preserved (via Mod 49 `.2`):**
   `M_Pl_sq * a_sq * α_U = 2 (c_R / c_F)`,
   `M_Pl_sq * a_sq * ((3 / 8) α_U) = (3 / 4) (c_R / c_F)`, and
   `1 / (M_Pl_sq * a_sq) = (1 / 2) (c_F / c_R) α_U`, completely independent of `(ε, v₀, v_L, N₅)`.
Note: this is an effective flat-stack-to-warped-`AdS₅` algebraic bridge rather than a curved-`AdS₅`
5D propagator loop calculation of `(c_F, c_R)` — in warped `AdS₅` the classical Einstein–Hilbert
integral `∫₀ᴸ e^(-2 k y) dy = (1 - e^(-2 k L)) / (2 k)` saturates rather than scaling linearly in
`k L*` (whereas the bulk gauge coupling scales linearly in `L*`). -/
theorem gw_fixes_route_dprime_alpha_and_ew_hierarchy :
    (∀ {ε v₀ v_L c_F c_R M_Pl_sq a_sq α_U : ℝ},
      0 < ε → 0 < v_L → v_L < v₀ →
      0 < c_F → 0 < c_R → 0 < M_Pl_sq → 0 < a_sq →
      let N_5 : ℝ := kL_GW ε v₀ v_L
      let α_em_inv : ℝ := (8 / 3 : ℝ) * (1 / α_U)
      1 / α_U = (2 / Real.pi) * c_F * N_5 →
      M_Pl_sq * a_sq = (4 / Real.pi) * c_R * N_5 →
      0 < N_5 ∧ 0 < α_U ∧ 0 < α_em_inv ∧
      1 / α_U = (2 * c_F / (Real.pi * ε)) * Real.log (v₀ / v_L) ∧
      α_em_inv = (16 * c_F / (3 * Real.pi * ε)) * Real.log (v₀ / v_L) ∧
      Real.exp (-N_5) = (v_L / v₀) ^ (1 / ε) ∧
      Real.exp (-N_5) = u_GW ε v₀ v_L ∧
      u_GW ε v₀ v_L = Real.exp (-(Real.pi / (2 * c_F * α_U))) ∧
      u_GW ε v₀ v_L = Real.exp (-(3 * Real.pi / (16 * c_F * (1 / α_em_inv)))) ∧
      M_Pl_sq * a_sq * ((3 / 8 : ℝ) * α_U) = (3 / 4 : ℝ) * (c_R / c_F) ∧
      M_Pl_sq * a_sq * α_U = 2 * (c_R / c_F) ∧
      1 / (M_Pl_sq * a_sq) = (1 / 2 : ℝ) * (c_F / c_R) * α_U) ∧
    (∀ {c_F c_R M_Pl_sq a_sq α_U : ℝ},
      0 < c_F → 0 < c_R → 0 < M_Pl_sq → 0 < a_sq →
      1 / α_U = (2 / Real.pi) * c_F * kL_GW ε_half 10 1 →
      M_Pl_sq * a_sq = (4 / Real.pi) * c_R * kL_GW ε_half 10 1 →
      35 * ((2 / Real.pi) * c_F) < 1 / α_U ∧
      1 / α_U < 38 * ((2 / Real.pi) * c_F) ∧
      Real.exp (-38) < Real.exp (-(Real.pi / (2 * c_F * α_U))) ∧
      Real.exp (-(Real.pi / (2 * c_F * α_U))) < Real.exp (-35) ∧
      M_Pl_sq * a_sq * α_U = 2 * (c_R / c_F)) := by
  have hgen : ∀ {ε v₀ v_L c_F c_R M_Pl_sq a_sq α_U : ℝ},
      0 < ε → 0 < v_L → v_L < v₀ →
      0 < c_F → 0 < c_R → 0 < M_Pl_sq → 0 < a_sq →
      let N_5 : ℝ := kL_GW ε v₀ v_L
      let α_em_inv : ℝ := (8 / 3 : ℝ) * (1 / α_U)
      1 / α_U = (2 / Real.pi) * c_F * N_5 →
      M_Pl_sq * a_sq = (4 / Real.pi) * c_R * N_5 →
      0 < N_5 ∧ 0 < α_U ∧ 0 < α_em_inv ∧
      1 / α_U = (2 * c_F / (Real.pi * ε)) * Real.log (v₀ / v_L) ∧
      α_em_inv = (16 * c_F / (3 * Real.pi * ε)) * Real.log (v₀ / v_L) ∧
      Real.exp (-N_5) = (v_L / v₀) ^ (1 / ε) ∧
      Real.exp (-N_5) = u_GW ε v₀ v_L ∧
      u_GW ε v₀ v_L = Real.exp (-(Real.pi / (2 * c_F * α_U))) ∧
      u_GW ε v₀ v_L = Real.exp (-(3 * Real.pi / (16 * c_F * (1 / α_em_inv)))) ∧
      M_Pl_sq * a_sq * ((3 / 8 : ℝ) * α_U) = (3 / 4 : ℝ) * (c_R / c_F) ∧
      M_Pl_sq * a_sq * α_U = 2 * (c_R / c_F) ∧
      1 / (M_Pl_sq * a_sq) = (1 / 2 : ℝ) * (c_F / c_R) * α_U := by
    intro ε v₀ v_L c_F c_R M_Pl_sq a_sq α_U hε hvL hord hcF hcR hM ha
    dsimp only
    intro hαU hMa
    have hv₀ : 0 < v₀ := lt_trans hvL hord
    have hpi : 0 < Real.pi := Real.pi_pos
    have hN5_pos : 0 < kL_GW ε v₀ v_L :=
      mul_pos (one_div_pos.mpr hε) (Real.log_pos ((one_lt_div hvL).mpr hord))
    have hαU_inv_pos : 0 < 1 / α_U := by rw [hαU]; positivity
    have hαU_pos : 0 < α_U := one_div_pos.mp hαU_inv_pos
    have hαem_inv_pos : 0 < (8 / 3 : ℝ) * (1 / α_U) := by positivity
    have hαU_log : 1 / α_U = (2 * c_F / (Real.pi * ε)) * Real.log (v₀ / v_L) := by
      rw [hαU]
      unfold kL_GW
      field_simp [hpi.ne', hε.ne']
    have hαem_log : (8 / 3 : ℝ) * (1 / α_U) =
        (16 * c_F / (3 * Real.pi * ε)) * Real.log (v₀ / v_L) := by
      rw [hαU_log]
      field_simp [hpi.ne', hε.ne']
      ring
    have hexp_u : Real.exp (-(kL_GW ε v₀ v_L)) = u_GW ε v₀ v_L := exp_neg_kL_GW hvL hv₀
    have hN5_from_αU : kL_GW ε v₀ v_L = Real.pi / (2 * c_F * α_U) := by
      have h1 : α_U * (1 / α_U) = 1 := mul_one_div_cancel hαU_pos.ne'
      rw [hαU] at h1
      have hden : 2 * c_F * α_U ≠ 0 := by positivity
      rw [eq_div_iff hden]
      have h2 : Real.pi * (α_U * ((2 / Real.pi) * c_F * kL_GW ε v₀ v_L)) = Real.pi * 1 :=
        congrArg (Real.pi * ·) h1
      field_simp [hpi.ne'] at h2
      linarith
    have hN5_from_αem :
        kL_GW ε v₀ v_L = 3 * Real.pi / (16 * c_F * (1 / ((8 / 3 : ℝ) * (1 / α_U)))) := by
      rw [hN5_from_αU]
      field_simp [hcF.ne', hαU_pos.ne']
      ring
    have hu_αU : u_GW ε v₀ v_L = Real.exp (-(Real.pi / (2 * c_F * α_U))) := by
      rw [← hN5_from_αU, hexp_u]
    have hu_αem : u_GW ε v₀ v_L =
        Real.exp (-(3 * Real.pi / (16 * c_F * (1 / ((8 / 3 : ℝ) * (1 / α_U)))))) := by
      rw [← hN5_from_αem, hexp_u]
    have h49 := route_dprime_unified_cutoff_elimination.2 hN5_pos hcF hcR hM ha hαU hMa
    exact ⟨hN5_pos, hαU_pos, hαem_inv_pos, hαU_log, hαem_log, hexp_u, hexp_u, hu_αU, hu_αem,
      h49.2.1, h49.2.2.1, h49.2.2.2⟩
  refine ⟨hgen, ?_⟩
  intro c_F c_R M_Pl_sq a_sq α_U hcF hcR hM ha hαU hMa
  have hw := gw_O1_hits_N5_35_to_38
  have hε_pos : 0 < ε_half := by linarith [hw.2.1]
  have hr := hgen hε_pos (by norm_num : (0 : ℝ) < 1) (by norm_num : (1 : ℝ) < 10)
    hcF hcR hM ha hαU hMa
  have hfac_pos : 0 < (2 / Real.pi) * c_F := by positivity
  have hα_lo : 35 * ((2 / Real.pi) * c_F) < 1 / α_U := by
    rw [hαU]
    have := mul_lt_mul_of_pos_left hw.2.2.2.2.2.1 hfac_pos
    linarith
  have hα_hi : 1 / α_U < 38 * ((2 / Real.pi) * c_F) := by
    rw [hαU]
    have := mul_lt_mul_of_pos_left hw.2.2.2.2.2.2.1 hfac_pos
    linarith
  have hu_eq : Real.exp (-(Real.pi / (2 * c_F * α_U))) = u_GW ε_half 10 1 :=
    hr.2.2.2.2.2.2.2.1.symm
  rw [hu_eq]
  exact ⟨hα_lo, hα_hi, hw.2.2.2.2.2.2.2.1, hw.2.2.2.2.2.2.2.2, hr.2.2.2.2.2.2.2.2.2.2.1⟩

end RouteDPrimeCouplingHierarchyUnification

/-! ## Part 4 — No-Fine-Tuning / `O(1)`-Input `Spine.clr` & `Coherence Capital` Bulk-Modulus Bridge Resolving Module 49's `δ / γ ~ 10⁻¹⁶` Hierarchy -/

section CLRCoherenceBoundaryGoldbergerWiseBridge

/-- Exact `stackCapitalExp` dilution ratio `δ / γ = u* / (1 - u*)` induced by an `O(1)` UV/IR
coherence boundary pair `(K_UV, K_IR)` and bulk-mass exponent `ε`. -/
def inducedDilutionRatio (ε K_UV K_IR : ℝ) : ℝ :=
  u_GW ε K_UV K_IR / (1 - u_GW ε K_UV K_IR)

lemma clr_eq_zero_iff_R0_div {η r K : ℝ} (hη : 0 < η) (hK : 0 < K) :
    clr η (1 / r) 0 K = 0 ↔ Foundation.Bessel.R0 K / K = 2 / r := by
  unfold clr
  rw [Real.cos_zero, mul_one, mul_eq_zero]
  constructor
  · rintro (h0 | hsub)
    · exact absurd h0 hη.ne'
    · rw [div_eq_iff hK.ne']
      linarith [show 2 * (1 / r) * K = 2 / r * K by ring]
  · intro hdiv
    right
    have hmul := (div_eq_iff hK.ne').mp hdiv
    linarith [show 2 * (1 / r) * K = 2 / r * K by ring]

lemma clr_supercritical_ordered_pair_exists {η r_IR r_UV : ℝ}
    (hη : 0 < η) (hIR : 4 < r_IR) (hord : r_IR < r_UV) :
    ∃ K_IR K_UV : ℝ,
      0 < K_IR ∧ K_IR < K_UV ∧ K_IR < r_IR / 2 ∧ K_UV < r_UV / 2 ∧
      clr η (1 / r_IR) 0 K_IR = 0 ∧ clr η (1 / r_UV) 0 K_UV = 0 ∧
      (∀ K : ℝ, 0 < K → clr η (1 / r_IR) 0 K = 0 → K = K_IR) ∧
      (∀ K : ℝ, 0 < K → clr η (1 / r_UV) 0 K = 0 → K = K_UV) ∧
      F_Bessel K_IR = capital (Foundation.Bessel.R0 K_IR) K_IR ∧
      F_Bessel K_UV = capital (Foundation.Bessel.R0 K_UV) K_UV ∧
      0 < capital (Foundation.Bessel.R0 K_IR) K_IR ∧
      0 < capital (Foundation.Bessel.R0 K_UV) K_UV := by
  have hUV : 4 < r_UV := lt_trans hIR hord
  obtain ⟨K_IR, hKIR_pos, hKIR_lt, hclr_IR, _, _, _, hcap_IR⟩ :=
    clr_supercritical_positive_capital hη hIR
  obtain ⟨K_UV, hKUV_pos, hKUV_lt, hclr_UV, _, _, _, hcap_UV⟩ :=
    clr_supercritical_positive_capital hη hUV
  have hratio_IR : Foundation.Bessel.R0 K_IR / K_IR = 2 / r_IR :=
    (clr_eq_zero_iff_R0_div hη hKIR_pos).mp hclr_IR
  have hratio_UV : Foundation.Bessel.R0 K_UV / K_UV = 2 / r_UV :=
    (clr_eq_zero_iff_R0_div hη hKUV_pos).mp hclr_UV
  have hKIR_lt_KUV : K_IR < K_UV := by
    by_contra hle
    push Not at hle
    have hdiv_lt : 2 / r_UV < 2 / r_IR :=
      div_lt_div_of_pos_left (by norm_num) (by linarith) hord
    have hanti_le : Foundation.Bessel.R0 K_IR / K_IR ≤ Foundation.Bessel.R0 K_UV / K_UV :=
      gS1_strictAnti.antitoneOn hKUV_pos hKIR_pos hle
    linarith
  have huniq_IR : ∀ K : ℝ, 0 < K → clr η (1 / r_IR) 0 K = 0 → K = K_IR := by
    intro K hK hclrK
    have h1 : Foundation.Bessel.R0 K / K = Foundation.Bessel.R0 K_IR / K_IR := by
      rw [(clr_eq_zero_iff_R0_div hη hK).mp hclrK, hratio_IR]
    exact gS1_strictAnti.injOn hK hKIR_pos h1
  have huniq_UV : ∀ K : ℝ, 0 < K → clr η (1 / r_UV) 0 K = 0 → K = K_UV := by
    intro K hK hclrK
    have h1 : Foundation.Bessel.R0 K / K = Foundation.Bessel.R0 K_UV / K_UV := by
      rw [(clr_eq_zero_iff_R0_div hη hK).mp hclrK, hratio_UV]
    exact gS1_strictAnti.injOn hK hKUV_pos h1
  exact ⟨K_IR, K_UV, hKIR_pos, hKIR_lt_KUV, hKIR_lt, hKUV_lt, hclr_IR, hclr_UV,
    huniq_IR, huniq_UV, F_Bessel_eq_capital K_IR, F_Bessel_eq_capital K_UV, hcap_IR, hcap_UV⟩

lemma inducedDilutionRatio_resolves_stackCapitalExp {ε K_UV K_IR γ : ℝ}
    (hε : 0 < ε) (hIR : 0 < K_IR) (hord : K_IR < K_UV) (hγ : 0 < γ) :
    let δ : ℝ := γ * inducedDilutionRatio ε K_UV K_IR
    let L_exp : ℝ := (1 / γ) * kL_GW ε K_UV K_IR
    0 < δ ∧ 0 < L_exp ∧
    L_exp = (1 / γ) * Real.log (1 + γ / δ) ∧
    (∀ L : ℝ, L ≠ L_exp → stackCapitalExp γ δ L < stackCapitalExp γ δ L_exp) ∧
    Real.exp (-(γ * L_exp)) = u_GW ε K_UV K_IR ∧
    Real.exp (-(γ * L_exp)) = (K_IR / K_UV) ^ (1 / ε) := by
  dsimp only
  have hgw := gw_leading_unique_global_min (by norm_num : (0 : ℝ) < 1) hε hIR hord
  set ustar : ℝ := u_GW ε K_UV K_IR
  have hu_pos : 0 < ustar := hgw.1
  have hu_lt1 : ustar < 1 := hgw.2.1
  have h1mu_pos : 0 < 1 - ustar := by linarith
  have hrat_pos : 0 < inducedDilutionRatio ε K_UV K_IR := div_pos hu_pos h1mu_pos
  set δ : ℝ := γ * inducedDilutionRatio ε K_UV K_IR
  have hδ_pos : 0 < δ := mul_pos hγ hrat_pos
  have h1_add : 1 + γ / δ = Real.exp (kL_GW ε K_UV K_IR) := by
    have hinv : 1 + γ / δ = ustar⁻¹ := by
      dsimp only [δ]
      unfold inducedDilutionRatio
      change 1 + γ / (γ * (ustar / (1 - ustar))) = ustar⁻¹
      field_simp [hγ.ne', hu_pos.ne', h1mu_pos.ne']
      ring
    rw [hinv, ← hgw.2.2.1, Real.exp_neg, inv_inv]
  have hL_eq : (1 / γ) * kL_GW ε K_UV K_IR = (1 / γ) * Real.log (1 + γ / δ) := by
    rw [h1_add, Real.log_exp]
  have hkap := kaplan_stack_hierarchy_theorem γ δ hγ hδ_pos
  have hoverlap : Real.exp (-(γ * ((1 / γ) * kL_GW ε K_UV K_IR))) = ustar := by
    have hmul : γ * ((1 / γ) * kL_GW ε K_UV K_IR) = kL_GW ε K_UV K_IR := by
      field_simp [hγ.ne']
    rw [hmul]
    exact hgw.2.2.1
  refine ⟨hδ_pos, by rw [hL_eq]; exact hkap.1, hL_eq, ?_, hoverlap, hoverlap⟩
  intro L hne
  rw [hL_eq] at hne ⊢
  exact hkap.2.2.1 L hne

/-- **Part 4 Headline Theorem (Module 53, `.rooted` via `Foundation.Rung0.Spine.clr`,
`Foundation.Rung0.capital`, `WeylDenominator`, Mod 47, Mod 48 & Mod 49):**
1. **Subcritical Melt Collapse (`0 < r ≤ 4`):** for any `η > 0`, every `K > 0` has
   `Spine.clr η (1 / r) 0 K < 0`, unique non-negative equilibrium `K = 0` (`capital (R0 0) 0 = 0`),
   and `V_GW_lead c ε 0 0 u = 0` identically (a melted vacuum cannot stabilize the 5th dimension);
2. **Supercritical `Spine.clr` UV/IR Equilibrium Existence, Uniqueness & Exact Resolution of
   Module 49's `stackCapitalExp` Dilution Ratio (`4 < r_IR < r_UV`):**
   for ANY `η > 0, 4 < r_IR < r_UV, c > 0, ε > 0, γ > 0`, there exist unique strictly ordered
   positive `Spine.clr` equilibria `0 < K_IR < K_UV` (`capital > 0`, `F_Bessel = capital`) such
   that setting `v₀ = K_UV, v_L = K_IR`:
   - stabilizes `V_GW_lead c ε K_UV K_IR` at its strict unique global minimum `u_GW ε K_UV K_IR ∈ (0, 1)`
     with positive thickness `kL_GW ε K_UV K_IR > 0` and positive radion curvature
     `2 c ε² K_IR² (u_GW ε K_UV K_IR)² > 0`;
   - AND setting `δ := γ * inducedDilutionRatio ε K_UV K_IR > 0`, Mod 49's `stackCapitalExp γ δ`
     attains its **unique strict global maximum** at
     `L_exp* = (1 / γ) * kL_GW ε K_UV K_IR = (1 / γ) * log (1 + γ / δ)` with exact residual
     chiral overlap `exp(-(γ * L_exp*)) = u_GW ε K_UV K_IR = (K_IR / K_UV) ^ (1 / ε)`;
3. **Explicit `O(1)` `Spine.clr` Ratio Witness (`K_UV = 10 * K_IR`, `ε = ε_half`):** for ANY
   `K_IR > 0, η > 0, γ > 0`, `r_IR := 2 K_IR / R0 K_IR` and `r_UV := 2 (10 K_IR) / R0 (10 K_IR)`
   satisfy `4 < r_IR < r_UV`, solve `clr η (1 / r_IR) 0 K_IR = 0` and
   `clr η (1 / r_UV) 0 (10 K_IR) = 0`, and generate `35 < kL_GW ε_half (10 K_IR) K_IR < 38` and
   `exp(-38) < exp(-(γ * L_exp*)) < exp(-35)` in Mod 49's `stackCapitalExp γ δ`. -/
theorem clr_coherence_boundary_goldberger_wise_hierarchy :
    (∀ η r c ε u : ℝ, 0 < η → 0 < r → r ≤ 4 →
      (∀ K : ℝ, 0 < K → clr η (1 / r) 0 K < 0) ∧
      (∀ K : ℝ, 0 ≤ K → (clr η (1 / r) 0 K = 0 ↔ K = 0)) ∧
      capital (Foundation.Bessel.R0 0) 0 = 0 ∧
      V_GW_lead c ε 0 0 u = 0) ∧
    (∀ η r_IR r_UV c ε γ : ℝ, 0 < η → 4 < r_IR → r_IR < r_UV → 0 < c → 0 < ε → 0 < γ →
      ∃ K_IR K_UV : ℝ,
        0 < K_IR ∧ K_IR < K_UV ∧ K_IR < r_IR / 2 ∧ K_UV < r_UV / 2 ∧
        clr η (1 / r_IR) 0 K_IR = 0 ∧ clr η (1 / r_UV) 0 K_UV = 0 ∧
        (∀ K : ℝ, 0 < K → clr η (1 / r_IR) 0 K = 0 → K = K_IR) ∧
        (∀ K : ℝ, 0 < K → clr η (1 / r_UV) 0 K = 0 → K = K_UV) ∧
        F_Bessel K_IR = capital (Foundation.Bessel.R0 K_IR) K_IR ∧
        F_Bessel K_UV = capital (Foundation.Bessel.R0 K_UV) K_UV ∧
        0 < capital (Foundation.Bessel.R0 K_IR) K_IR ∧
        0 < capital (Foundation.Bessel.R0 K_UV) K_UV ∧
        0 < kL_GW ε K_UV K_IR ∧
        0 < u_GW ε K_UV K_IR ∧ u_GW ε K_UV K_IR < 1 ∧
        V_GW_lead c ε K_UV K_IR (u_GW ε K_UV K_IR) = 0 ∧
        (∀ u ∈ Set.Ioo (0 : ℝ) 1, u ≠ u_GW ε K_UV K_IR → 0 < V_GW_lead c ε K_UV K_IR u) ∧
        HasDerivAt (V_GW_lead c ε K_UV K_IR) 0 (u_GW ε K_UV K_IR) ∧
        HasDerivAt (deriv (V_GW_lead c ε K_UV K_IR))
          (2 * c * ε ^ 2 * K_IR ^ 2 * (u_GW ε K_UV K_IR) ^ 2) (u_GW ε K_UV K_IR) ∧
        0 < 2 * c * ε ^ 2 * K_IR ^ 2 * (u_GW ε K_UV K_IR) ^ 2 ∧
        let δ : ℝ := γ * inducedDilutionRatio ε K_UV K_IR
        let L_exp : ℝ := (1 / γ) * kL_GW ε K_UV K_IR
        0 < δ ∧ 0 < L_exp ∧
        L_exp = (1 / γ) * Real.log (1 + γ / δ) ∧
        (∀ L : ℝ, L ≠ L_exp → stackCapitalExp γ δ L < stackCapitalExp γ δ L_exp) ∧
        Real.exp (-(γ * L_exp)) = u_GW ε K_UV K_IR ∧
        Real.exp (-(γ * L_exp)) = (K_IR / K_UV) ^ (1 / ε)) ∧
    (∀ K_IR η γ : ℝ, 0 < K_IR → 0 < η → 0 < γ →
      let K_UV : ℝ := 10 * K_IR
      let r_IR : ℝ := 2 * K_IR / Foundation.Bessel.R0 K_IR
      let r_UV : ℝ := 2 * K_UV / Foundation.Bessel.R0 K_UV
      let δ : ℝ := γ * inducedDilutionRatio ε_half K_UV K_IR
      let L_exp : ℝ := (1 / γ) * kL_GW ε_half K_UV K_IR
      4 < r_IR ∧ r_IR < r_UV ∧
      clr η (1 / r_IR) 0 K_IR = 0 ∧ clr η (1 / r_UV) 0 K_UV = 0 ∧
      (35 : ℝ) < kL_GW ε_half K_UV K_IR ∧ kL_GW ε_half K_UV K_IR < 38 ∧
      (∀ L : ℝ, L ≠ L_exp → stackCapitalExp γ δ L < stackCapitalExp γ δ L_exp) ∧
      Real.exp (-38) < Real.exp (-(γ * L_exp)) ∧
      Real.exp (-(γ * L_exp)) < Real.exp (-35)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro η r c ε u hη hr_pos hr_le
    have h48 := clr_subcritical_melted_unique hη hr_pos hr_le
    refine ⟨h48.1, h48.2.1, h48.2.2, ?_⟩
    unfold V_GW_lead
    ring
  · intro η r_IR r_UV c ε γ hη hIR hord hc hε hγ
    obtain ⟨K_IR, K_UV, hKIR_pos, hKord, hKIR_lt, hKUV_lt, hclr_IR, hclr_UV,
      huniq_IR, huniq_UV, hF_IR, hF_UV, hcap_IR, hcap_UV⟩ :=
      clr_supercritical_ordered_pair_exists hη hIR hord
    have hgw := gw_leading_unique_global_min hc hε hKIR_pos hKord
    have hres := inducedDilutionRatio_resolves_stackCapitalExp hε hKIR_pos hKord hγ
    exact ⟨K_IR, K_UV, hKIR_pos, hKord, hKIR_lt, hKUV_lt, hclr_IR, hclr_UV,
      huniq_IR, huniq_UV, hF_IR, hF_UV, hcap_IR, hcap_UV,
      hgw.2.2.2.1, hgw.1, hgw.2.1, hgw.2.2.2.2.1, hgw.2.2.2.2.2.1,
      hgw.2.2.2.2.2.2.1, hgw.2.2.2.2.2.2.2.1, hgw.2.2.2.2.2.2.2.2,
      hres.1, hres.2.1, hres.2.2.1, hres.2.2.2.1, hres.2.2.2.2.1, hres.2.2.2.2.2⟩
  · intro K_IR η γ hKIR hη hγ
    dsimp only
    set K_UV : ℝ := 10 * K_IR
    have hKUV_pos : 0 < K_UV := by positivity
    have hKord : K_IR < K_UV := by dsimp only [K_UV]; linarith
    have hR0_IR_pos : 0 < Foundation.Bessel.R0 K_IR :=
      div_pos (Foundation.Bessel.I1_pos K_IR hKIR) (Foundation.Bessel.I0_pos K_IR)
    have hR0_UV_pos : 0 < Foundation.Bessel.R0 K_UV :=
      div_pos (Foundation.Bessel.I1_pos K_UV hKUV_pos) (Foundation.Bessel.I0_pos K_UV)
    have hr_IR_gt4 : 4 < 2 * K_IR / Foundation.Bessel.R0 K_IR := by
      rw [lt_div_iff₀ hR0_IR_pos]
      linarith [R0_lt_half hKIR]
    have hr_ord : 2 * K_IR / Foundation.Bessel.R0 K_IR <
        2 * K_UV / Foundation.Bessel.R0 K_UV := by
      have hanti := gS1_strictAnti hKIR hKUV_pos hKord
      have h1 : 2 * K_IR / Foundation.Bessel.R0 K_IR =
          2 / (Foundation.Bessel.R0 K_IR / K_IR) := by
        field_simp [hKIR.ne', hR0_IR_pos.ne']
      have h2 : 2 * K_UV / Foundation.Bessel.R0 K_UV =
          2 / (Foundation.Bessel.R0 K_UV / K_UV) := by
        field_simp [hKUV_pos.ne', hR0_UV_pos.ne']
      rw [h1, h2]
      exact div_lt_div_of_pos_left (by norm_num) (div_pos hR0_UV_pos hKUV_pos) hanti
    have hclr_IR : clr η (1 / (2 * K_IR / Foundation.Bessel.R0 K_IR)) 0 K_IR = 0 := by
      rw [clr_eq_zero_iff_R0_div hη hKIR]
      field_simp [hKIR.ne', hR0_IR_pos.ne']
    have hclr_UV : clr η (1 / (2 * K_UV / Foundation.Bessel.R0 K_UV)) 0 K_UV = 0 := by
      rw [clr_eq_zero_iff_R0_div hη hKUV_pos]
      field_simp [hKUV_pos.ne', hR0_UV_pos.ne']
    have hratio_eq : K_UV / K_IR = 10 := by
      dsimp only [K_UV]
      field_simp [hKIR.ne']
    have hratio_inv : K_IR / K_UV = 1 / 10 := by
      dsimp only [K_UV]
      field_simp [hKIR.ne']
    have hkL_same : kL_GW ε_half K_UV K_IR = kL_GW ε_half 10 1 := by
      unfold kL_GW
      rw [hratio_eq, div_one]
    have hu_same : u_GW ε_half K_UV K_IR = u_GW ε_half 10 1 := by
      unfold u_GW
      rw [hratio_inv]
    have hw := gw_O1_hits_N5_35_to_38
    have hε_pos : 0 < ε_half := by linarith [hw.2.1]
    have hres := inducedDilutionRatio_resolves_stackCapitalExp hε_pos hKIR hKord hγ
    refine ⟨hr_IR_gt4, hr_ord, hclr_IR, hclr_UV,
      by rw [hkL_same]; exact hw.2.2.2.2.2.1,
      by rw [hkL_same]; exact hw.2.2.2.2.2.2.1,
      hres.2.2.2.1, ?_, ?_⟩
    · rw [hres.2.2.2.2.1, hu_same]
      exact hw.2.2.2.2.2.2.2.1
    · rw [hres.2.2.2.2.1, hu_same]
      exact hw.2.2.2.2.2.2.2.2

end CLRCoherenceBoundaryGoldbergerWiseBridge

/-! ## Registered Rung-2 `NodeMeta` Entries (4 Parts) -/

section RegisteredNodes

def node_flat_casimir_5d_stabilization_and_power_law_tuning_nogo : NodeMeta :=
  { decl := ``flat_casimir_5d_stabilization_and_power_law_tuning_nogo,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: flat-5D bulk-tension + Casimir potential V_casimir5 Λ₅ C₅ L = Λ₅ L + C₅ / L⁴ and equilibrium thickness L_cas Λ₅ C₅ = (4 C₅ / Λ₅)^(1/5)",
      "SCOPE: proves exact 1st and 2nd HasDerivAt derivatives (Λ₅ - 4 C₅ / L⁵ and 20 C₅ / L⁶ > 0), 0 < L_cas, stationarity deriv (V_casimir5 Λ₅ C₅) (L_cas Λ₅ C₅) = 0, exact minimum value (5/4) Λ₅ L_cas, strict unique global minimum on (0, ∞), general 5th-power tuning biconditional N_target ≤ L_cas ↔ N_target⁵ ≤ 4 C₅ / Λ₅, and specialization 35 ≤ L_cas ↔ 52521875 ≤ 4 C₅ / Λ₅. HARD BOUNDARY: classical continuum 1D minimization of the flat-5D power-law potential Λ₅ L + C₅ / L⁴ only; does NOT compute 1-loop 5D Casimir zeta-regularized mode sums from a microscopic lattice spectrum, include 5D gravitational backreaction, or model discrete integer-N₅ finite-size corrections"
    ],
    title := "PART 1 (MOD 53) — EXACT FLAT-5D CASIMIR + BULK-TENSION STABILIZATION & HONEST POWER-LAW TUNING NO-GO: proves strict convexity & unique global minimum of Λ₅ L + C₅ / L⁴ at L_cas = (4 C₅ / Λ₅)^(1/5) and exact 5th-power tuning obstruction 35 ≤ L_cas ↔ 52521875 ≤ 4 C₅ / Λ₅",
    paper := "Foundation/Rung2_Matter_3D/FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy.lean (Module 53, Part 1)" }

def node_warped_ads5_goldberger_wise_ode_potential_and_hierarchy : NodeMeta :=
  { decl := ``warped_ads5_goldberger_wise_ode_potential_and_hierarchy,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 5D warped AdS₅ Goldberger–Wise probe-scalar profile gwPhi k ε L v₀ v_L y = gwA exp((4 + ε) k y) + gwB exp(-(ε k y)), exact on-shell potential V_GW_exact k ε v₀ v_L u, leading radion potential V_GW_lead c ε v₀ v_L u = c u⁴ (v_L - v₀ u^ε)², equilibrium warp factor u_GW = (v_L / v₀)^(1/ε), dimensionless thickness kL_GW = (1/ε) log(v₀ / v_L), and O(1) witness ε_half = (√17 - 4)/2 (m/k = 1/2)",
      "SCOPE: proves from first principles the exact 5D Euler–Lagrange ODE gwPhi'' - 4 k gwPhi' - k² ε (4 + ε) gwPhi = 0 via HasDerivAt, exact Dirichlet boundary conditions gwPhi 0 = v₀ and gwPhi L = v_L, exact integration-by-parts FTC identity ∫₀ᴸ exp(-(4 k y)) ((gwPhi')² + k² ε (4 + ε) gwPhi²) dy = V_GW_exact k ε v₀ v_L (exp(-(k L))), strict unique global minimum of V_GW_lead on (0, 1) at u_GW with stationarity and positive radion curvature HasDerivAt (deriv V_GW_lead) (2 c ε² v_L² u_GW²) u_GW > 0, and exact O(1) kernel witness ε_half ∈ (61/1000, 62/1000), log 10 ∈ (23/10, 231/100) giving 35 < kL_GW ε_half 10 1 < 38 and exp(-38) < u_GW ε_half 10 1 < exp(-35). HARD BOUNDARY: classical 5D warped AdS₅ probe-scalar ODE with rigid boundary VEVs ignoring 5D Einstein–scalar metric backreaction, and leading-potential stabilization V_GW_lead dropping from V_GW_exact the u-independent UV shift +k ε v₀², the (1 - u^(4 + 2 ε))⁻¹ denominator correction, and the IR term -k ε u⁴ v_L² (which shifts the uncompensated minimum of V_GW_exact unless cancelled by an RS1 IR brane-tension counterterm +k ε v_L² u⁴)"
    ],
    title := "PART 2 (MOD 53) — FIRST-PRINCIPLES 5D WARPED AdS₅ GOLDBERGER–WISE BULK ODE, EXACT FTC ON-SHELL POTENTIAL & O(1) → N₅ ∈ (35, 38) EXPONENTIAL HIERARCHY: proves exact 5D ODE, boundary values, FTC on-shell integral = V_GW_exact, strict unique global min & positive radion curvature of V_GW_lead, and kernel-certified O(1) witness (m/k = 1/2, v₀/v_L = 10) hitting 35 < kL_GW < 38",
    paper := "Foundation/Rung2_Matter_3D/FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy.lean (Module 53, Part 2)" }

def node_gw_fixes_route_dprime_alpha_and_ew_hierarchy : NodeMeta :=
  { decl := ``gw_fixes_route_dprime_alpha_and_ew_hierarchy,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod49.route_dprime_unified_cutoff_elimination and Part 2 {u_GW, kL_GW, ε_half, gw_O1_hits_N5_35_to_38}",
      "MODEL: continuum flat-stack Route D′ induced coupling and unreduced Planck-cutoff relations 1/α_U = (2/π) c_F N₅, α_em_inv = (8/3)(1/α_U), M_Pl_sq a_sq = (4/π) c_R N₅ (unreduced convention M_Pl_sq = 1 / G matching Mod 49 .2 & Mod 51, differing by 8 π from reduced M_Pl_red_sq = 1 / (8 π G)) evaluated at Goldberger–Wise thickness N₅ = kL_GW ε v₀ v_L",
      "SCOPE: proves exact logarithmic coupling formulas 1/α_U = (2 c_F / (π ε)) log(v₀ / v_L) and α_em_inv = (16 c_F / (3 π ε)) log(v₀ / v_L), exact exponential alpha–hierarchy bridge u_GW = exp(-N₅) = exp(-(π / (2 c_F α_U))) = exp(-(3 π / (16 c_F (1 / α_em_inv)))), preservation of N₅-independent Mod 49 cutoff ratio M_Pl_sq a_sq α_U = 2 c_R / c_F, and concrete O(1) instantiation at (ε_half, 10, 1). HARD BOUNDARY: uses the unreduced Planck-mass convention M_Pl_sq = 1 / G (matching Mod 49 .2 & Mod 51, differing by 8 π from reduced M_Pl_red_sq = 1 / (8 π G)); identifying N₅ = kL_GW inside Mod 49's flat-stack Route D′ relations is an effective flat-stack-to-warped-AdS₅ bulk-thickness algebraic bridge, NOT a curved-AdS₅ 5D propagator loop calculation of (c_F, c_R) — in warped AdS₅ the classical Einstein–Hilbert integral ∫₀ᴸ e^(-2 k y) dy = (1 - e^(-2 k L)) / (2 k) saturates rather than scaling linearly in k L* (whereas the bulk gauge coupling scales linearly in L*); also does NOT remove integer-N₅ discretization or add 4D RG running below the cutoff"
    ],
    title := "PART 3 (MOD 53) — EXACT EXPONENTIAL ROUTE D′ COUPLING–HIERARCHY UNIFICATION LAW: chains N₅ = kL_GW into Mod 49 flat-stack Route D′ (unreduced M_Pl_sq = 1/G) to prove u_GW = exp(-(π / (2 c_F α_U))) = exp(-(3 π / (16 c_F (1 / α_em_inv)))) while preserving N₅-independent cutoff identity M_Pl² a² α_U = 2 c_R / c_F",
    paper := "Foundation/Rung2_Matter_3D/FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy.lean (Module 53, Part 3)" }

def node_clr_coherence_boundary_goldberger_wise_hierarchy : NodeMeta :=
  { decl := ``clr_coherence_boundary_goldberger_wise_hierarchy,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Foundation.Rung0.{capital, gS1_strictAnti, Spine.clr}, Foundation.Bessel.{R0, I0_pos, I1_pos}, Mod47.{F_Bessel, F_Bessel_eq_capital}, Mod48.{R0_lt_half, clr_subcritical_melted_unique, clr_supercritical_positive_capital}, and Mod49.{stackCapitalExp, kaplan_stack_hierarchy_theorem}",
      "MODEL: Rung-0 Spine.clr subcritical/supercritical equilibria K_IR, K_UV with Coherence Capital capital (R0 K) K = F_Bessel K coupled as Goldberger–Wise boundary VEVs (v₀ = K_UV, v_L = K_IR), and induced Mod 49 stackCapitalExp dilution ratio inducedDilutionRatio ε K_UV K_IR = u_GW ε K_UV K_IR / (1 - u_GW ε K_UV K_IR)",
      "SCOPE: proves subcritical melt collapse (0 < r ≤ 4 ⟹ unique K = 0, capital = 0, V_GW_lead c ε 0 0 u = 0), existence/uniqueness/strict ordering 0 < K_IR < K_UV of supercritical Spine.clr equilibria for all 4 < r_IR < r_UV via Mod 48 + WeylDenominator.gS1_strictAnti with positive Coherence Capital, positive GW thickness & radion curvature at (v₀ = K_UV, v_L = K_IR), exact resolution of Mod 49 stackCapitalExp γ δ at δ = γ * inducedDilutionRatio giving unique strict global maximum L_exp* = (1/γ) kL_GW ε K_UV K_IR and residual chiral overlap exp(-(γ L_exp*)) = u_GW ε K_UV K_IR = (K_IR / K_UV)^(1/ε), plus explicit O(1) Spine.clr ratio witness (K_UV = 10 K_IR, ε = ε_half) achieving 35 < kL_GW < 38 and exp(-38) < exp(-(γ L_exp*)) < exp(-35). HARD BOUNDARY: couples supercritical Spine.clr boundary values into the GW potential and matches u_GW algebraically to Mod 49's stackCapitalExp dilution ratio δ / γ without dynamically deriving the bulk-mass exponent ε satisfying ε (4 + ε) = m² / k² (small-m/k approximation ε ≈ m² / (4 k²)), the AdS₅ curvature scale k, or the UV/IR radii (r_UV, r_IR) from Rung-0 dynamics"
    ],
    title := "PART 4 (MOD 53) — NO-FINE-TUNING / O(1)-INPUT SPINE.CLR & COHERENCE CAPITAL BULK-MODULUS BRIDGE RESOLVING MOD 49 δ / γ ~ 10⁻¹⁶ HIERARCHY (ROOTED): proves subcritical melt collapse of V_GW_lead, unique strictly ordered supercritical Spine.clr UV/IR equilibria 0 < K_IR < K_UV with positive Coherence Capital, exact Mod 49 stackCapitalExp maximum at L_exp* = (1/γ) kL_GW with overlap (K_IR / K_UV)^(1/ε), and explicit O(1) K_UV = 10 K_IR witness hitting exp(-(γ L_exp*)) ∈ (exp(-38), exp(-35))",
    paper := "Foundation/Rung2_Matter_3D/FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy.lean (Module 53, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy
