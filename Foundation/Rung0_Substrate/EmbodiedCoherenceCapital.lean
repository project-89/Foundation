/-
Rung 0 (substrate) — EMBODIED COHERENCE CAPITAL, BURG LOG-DET FREE ENERGY &
SHARED-POOL CAPITAL COMPETITION
(bridging `SpatialConductanceNavigation`, `HermitianLandmarkPhaseLock`, and
`CausalSequenceChaining` into `Capital`, `CoherenceCapitalThermodynamics`, and
`BudgetRule` / `CLR`).

WHAT THIS MODULE PROVES (6 kernel-checked `NodeMeta` theorems; zero `sorry`, zero custom axioms;
Mathlib + `Primitives` + `Capital` + `CoherenceCapitalThermodynamics` + `BudgetRule` + `CLR` +
`Spine` + `SpineStuartLandau` + `SpatialConductanceNavigation` + `HermitianLandmarkPhaseLock` +
`CausalSequenceChaining`):

1. **Embodied Planning Capital Ascent (`embodied_product_graph_capital_ascent`, `.rooted`):**
   On the `(K + 1)`-floor coupled product graph `G := productCoupling g keyOf γ` on
   `ι × Fin (K + 1)` with diffusivity `D > 0`, screening `κ > 0` (`κ ≤ κ_max`), intra-stage degree
   cap `d_max`, portal cap `γ_max ≥ 0`, fixed richness `ρ > 0`, and reference energy `E_ref`,
   define `planAlignment G D κ S E_ref ψ := E_ref − screenedEnergy G D κ S ψ` and
   `embodiedPlanCapital G D κ S E_ref ρ ψ := capital (planAlignment G D κ S E_ref ψ) ρ`.
   - Every explicit Euler step with `0 ≤ dt` and `dt * (2 * D * (d_max + 2 * γ_max) + κ_max) ≤ 2`
     yields nonnegative capital growth `ΔC_plan = ρ * (E(ψ) − E(ψ_next)) ≥ 0` (preserving
     `0 ≤ embodiedPlanCapital` whenever `E(ψ) ≤ E_ref`), and strictly `0 < ΔC_plan` whenever
     `0 < dt`, `dt * (2 * D * (d_max + 2 * γ_max) + κ_max) < 2`, and `energyGrad G D κ S ψ ≠ 0`.
   - Bounded above by the unique global equilibrium capital `C_plan(ψ*)`, with exact canonical
     equilibrium identity `planAlignment G D κ S 0 ψ* = (1 / 2) * ∑ x, S x * ψ* x`.

2. **SLAM Phase-Lock Coherence Capital Ascent (`slam_phase_lock_coherence_capital_ascent`, `.rooted`):**
   With `slamAlignment δφ := 1 + cos δφ ∈ [0, 2]` and `slamCapital δφ ρ := capital (slamAlignment δφ) ρ`
   (`ρ > 0`):
   - **Explicit Spine identification:** proves BOTH `slamAlignment (φ − φ*) = 2 − phaseLockLyapunov φ φ*`
     AND `slamAlignment (φ − φ*) = 1 − Spine.energy unitLandmarkCoupling (Spine.unitState ![φ, φ*])`.
   - **(a) Continuous Polar Kuramoto & Mother-Spine `Spine.phaseDrift` Flow:** exact capital
     production rate `d/dt C_SLAM = ρ * α(t) * sin²(δφ(t)) ≥ 0` (`> 0` when `sin(δφ(t)) ≠ 0`);
     specializes to `Spine.phaseDrift K_γ (polarState ![r t, 1] ![φ t, φ*]) 0 / r(t)²`; and proves
     exponential deficit closure `2ρ − C_SLAM(t) ≤ (2ρ − C_SLAM(0)) * exp(−2 * (γ / r_max) * c₀ * t)`
     directly for the `Spine.phaseDrift` trajectory on `[0, t]` inside basin `|φ 0 − φ*| ≤ θ₀ < π`
     with radius bound `0 < r s ≤ r_max` (lifting `phase_lock_contraction_of_spine_polar_drift`).
   - **(b) Discrete Finite-Step Euler + Radial Normalization:** with explicit live Landau gain
     `0 < 1 + dt * SpineStuartLandau.landauGain 1 (-1) 0 (r ^ 2)` (`= 1 + dt * (1 − r²)`), `r > 0`,
     `dt > 0`, `γ > 0`, and `sin(φ_t − φ*) ≠ 0`, proves strict discrete capital ascent
     `slamCapital (φ_t − φ*) ρ < slamCapital δφ_next ρ ≤ 2 * ρ` where
     `δφ_next = Complex.arg (conj z* · z_norm)`.

3. **Portal Carving Cross-Stage Coherence Jump & Exact Screened-Mass Redistribution
   (`portal_carving_cross_stage_coherence_jump`, `.rooted`):**
   On a 2-stage locked-door maze (`g : Fin 2 → Coupling ι`, symmetric, `A` cut on `g 0`, `start ∈ A`,
   `goal ∉ A`, `start →* k` on `g 0`, `k →* goal` on `g 1`, `D > 0`, `κ > 0`, positive source ONLY
   at `(goal, 1)`):
   - Existence/uniqueness of locked single-stage `ψ_lock` (`ψ_lock start = 0`), uncarved 2-sheet
     `ψ₀` (`γ = 0`), and carved 2-sheet `ψ₁` (`γ > 0`).
   - Uncarved `γ = 0` gives `∀ u, ψ₀ (u, 0) = 0`, hence `capital (ψ₀ (start, 0)) ρ₀ = 0` for any
     `ρ₀ : ℝ`; carved `γ > 0` gives `0 < ψ₁ (start, 0)`, strict forward portal ascent
     `ψ₁ (k, 0) < ψ₁ (k, 1)`, a forward-causal ascending trajectory crossing `(k, 0) → (k, 1)`, and
     for any `ρ₁ > 0` (in particular any richness increase `0 ≤ ρ₀ < ρ₁`), strict cross-stage
     capital jump `0 = capital (ψ₀ (start, 0)) ρ₀ < capital (ψ₁ (start, 0)) ρ₁`.
   - **Exact Screened-Mass Conservation & Goal-Sheet Drain:** proves BOTH the exact conservation
     identity `∑ u, κ (u, 1) * (ψ₀ (u, 1) − ψ₁ (u, 1)) = ∑ u, κ (u, 0) * ψ₁ (u, 0)` AND pointwise
     drain `∀ u, ψ₁ (u, 1) ≤ ψ₀ (u, 1)` with strict goal drain `ψ₁ (goal, 1) < ψ₀ (goal, 1)`.

4. **Abstract Scalar Burg Free Energy ↔ Coherence Capital Isomorphism & Log-Capital Balance
   (`burg_logdet_free_energy_capital_isomorphism`, `.mathematics`):**
   - For abstract real alignment `Iφ`, exponent `α : ℝ`, and positive scalar `V > 0`:
     `burgCapital Iφ α V = exp (−burgFreeEnergy Iφ α V) > 0`, exact order reversal (`≤` and `<`),
     and for `α > 0`, collapse limit `V → 0⁺ ⇒ burgCapital Iφ α V → 0`.
   - For differentiable positive scalar trajectories `I(t) > 0, P(t) > 0` and any `p : ℝ`:
     `d/dt log (capital (I t) ((P t) ^ p)) = I' / I t + p * (P' / P t)`, stationary balance
     `I' / I t + p * (P' / P t) = 0 ↔ I' * P t = −p * I t * P'` (`↔ −I' / P' = p * (I t / P t)`
     when `P' ≠ 0`), exact constant log-shift under positive rescaling `(I, P) ↦ (a I, b P)`, and
     invariance of the log-capital derivative.

5. **Matrix Determinant Lemma Log-Det Information Gain, Burg-Capital Bridge & Thermodynamic Ledger
   (`sherman_morrison_info_gain_thermodynamic_ledger`, `.mathematics`):**
   - `smInfoGain q := Real.log (1 + q)` (`q ≥ 0`): nonnegativity, `smInfoGain q = 0 ↔ q = 0`,
     `0 < smInfoGain q ↔ 0 < q`, `smInfoGain q ≤ q`, and finite telescoping
     `∑ t : Fin T, smInfoGain (q t) = Real.log (∏ t : Fin T, (1 + q t))`.
   - Full arbitrary-dimension `Matrix.PosDef` sequential Matrix Determinant Lemma telescoping:
     for any SPD `S₀ : Matrix (Fin n) (Fin n) ℝ` and stream `z : ℕ → Fin n → ℝ` updating
     `S_{t+1} = S_t + vecMulVec (z t) (z t)` with innovation `q_t = z_t ⬝ᵥ (S_t⁻¹ *ᵥ z_t)`:
     every `S_t` stays `PosDef`, `0 ≤ q_t`, `q_t = 0 ↔ z t = 0`,
     `det S_T = det S₀ * ∏ t : Fin T, (1 + q_t)`,
     `log (det S_T) − log (det S₀) = ∑ t : Fin T, smInfoGain q_t = log (∏ t : Fin T, (1 + q_t))`,
     AND direct **Burg Free Energy / Capital bridge**:
     `burgFreeEnergy Iφ α (det S_T) = burgFreeEnergy Iφ α (det S₀) − α * ∑ t, smInfoGain q_t` and
     `burgCapital Iφ α (det S_T) = burgCapital Iφ α (det S₀) * (∏ t, (1 + q_t)) ^ α`.
   - Direct instantiation of `CoherenceCapitalThermodynamics` on the ACTUAL SPD matrix stream
     with `informationInput := log (det S_T) − log (det S₀)`: zero work + zero arrivals (`∀ t < T, z t = 0`)
     forbid `ΔC > 0`; general steps satisfy `scale * ΔC ≤ beta * workInput + ∑ smInfoGain q_t`;
     and whenever `0 < scale`, `0 ≤ beta * workInput`, and `∃ t : Fin T, z t ≠ 0`, the open-system
     budget is strictly positive and admits an explicit joint witness `ΔC > 0, ΔN`.

6. **Shared-Pool Sphere Capital Competition vs. Isolated Per-Bank Conservation
   (`shared_pool_capital_competition_vs_isolated_bank_clip`, `.rooted` via `BudgetRule` & `clrDrift`):**
   Comparing two real-valued coupling banks `C₁ : ℝ → Fin n₁ → ℝ`, `C₂ : ℝ → Fin n₂ → ℝ`
   (`‖C₁ t‖² > 0`, `‖C₂ t‖² > 0`, `η > 0`) with obsolete Bank 2 receiving zero gain (`g₂ = 0`):
   - **(a) Isolated per-bank `BudgetRule` spheres:** Bank 2 has `sqPrice 0 (C₂ t) = 0` and
     `sqDrift 0 (C₂ t) = 0`; both `d/dt ‖C₁‖² = 0` and `d/dt ‖C₂‖² = 0` (zero reallocation).
   - **(b) Single shared global `BudgetRule` sphere (`‖C₁‖² + ‖C₂‖² = const`):** whenever
     `⟨C₁ t, g₁⟩ > 0`, the shared multiplier `λ = ⟨C₁ t, g₁⟩ / (2 (‖C₁ t‖² + ‖C₂ t‖²)) > 0`
     conserves total squared norm while strictly draining Bank 2 and growing Bank 1 at exact rates
     `∓ 2 * η * ⟨C₁ t, g₁⟩ * ‖C₂ t‖² / (‖C₁ t‖² + ‖C₂ t‖²)`.
   - **(c) Spine bulk CLR specialization (`BudgetRule.sqDrift_eq_clrDrift` / `clrDrift`):**
     whenever `0 < align_clr := ∑ e, c₁ e * Bessel.R0 (C₁ t e) * C₁ t e`, the shared multiplier
     `lam_clr > 0` (so `1 / lam_clr > 0`, never touching `1 / 0 = 0`), every bond matches
     `Foundation.Rung0.clrDrift 1 (1 / lam_clr)` at the state-dependent price `lam_clr`, Bank 2
     decays at `−2 * lam_clr * C₂ t e`, and the shared sphere strictly reallocates squared norm
     from Bank 2 to Bank 1 at exact rate `rate_clr > 0` (with a kernel-checked `Bessel.R0 1 > 0`
     witness).

SCOPE (honest; do not round up):
- **Three distinct "capital" quantities:** this file uses (i) `Foundation.Rung0.capital (I_φ) ρ = I_φ * ρ`
  (Theorems 1–4, plus the Burg-capital bridge in Theorem 5), (ii) the abstract `capitalChange`
  scalar of `CoherenceCapitalThermodynamics` (Theorem 5(c)), and (iii) the squared coupling norm
  `bankSqCapital C = ∑ C e ^ 2` (Theorem 6). No theorem equates `bankSqCapital` with `Capital.capital`
  or with `capitalChange`.
- **Constant `ρ` lift in Theorems 1–2:** in Theorems 1 and 2, `ρ > 0` is a fixed constant scalar
  parameter (not derived from a spectral-graph formula) and alignment is defined as `const − Lyapunov`;
  capital ascent is therefore an exact linear lift of upstream Lyapunov descent
  (`SpatialConductanceNavigation.explicit_euler_lyapunov_descent` and
  `HermitianLandmarkPhaseLock.phase_lock_lyapunov_exponential_contraction` /
  `discrete_euler_phase_lock_contraction`).
- **Theorem 1 reference gauge `E_ref`:** `planAlignment E_ref ψ = E_ref − E(ψ)` depends on the
  additive reference `E_ref`; differences `ΔC_plan` are `E_ref`-independent, and `E_ref = 0` is
  canonical (`planAlignment 0 ψ* = (1 / 2) ∑ S ψ*`).
- **Theorem 2 fixed landmark & ODE existence:** continuous ODE theorems assume differentiable
  trajectories solving the stated ODE; global ODE existence is not re-proved here. In BOTH
  continuous (a2)/(a3) AND discrete (b), the landmark anchor `φ*` (at unit radius `1`) is clamped/fixed.
- **Theorem 3 role of locked cut `A` and richness `ρ₁`:** `A`, `hstart`, `hgoal`, `hcut` are used
  solely to prove the locked single-sheet baseline `ψ_lock start = 0` (establishing that Floor 0
  alone cannot reach `goal`). On the 2-sheet product graph, `ψ₀ (·, 0) = 0` follows purely from
  `γ = 0` and zero source on Floor 0, and the strict capital jump `0 = capital (ψ₀ (start, 0)) ρ₀ <
  capital (ψ₁ (start, 0)) ρ₁` requires only `0 < ρ₁` (for arbitrary `ρ₀ : ℝ`, including `0 ≤ ρ₀ < ρ₁`).
- **Theorem 4 abstract scalars:** `V` and `P` in Theorem 4 are abstract positive real scalars
  modeling spectral volume (`det S`) and participation ratio (`PR`); no matrix spectrum or
  participation-ratio functional is defined in Theorem 4. The link `V = det S_T` for sequential
  rank-1 SPD updates is proved in Theorem 5.
- **Theorem 5 modeling premises:** `matrix_det_add_vecMulVec` proves the Matrix Determinant Lemma
  `det(S + u vᵀ) = det S * (1 + vᵀ S⁻¹ u)` (not the explicit Sherman–Morrison inverse-matrix
  update formula). Setting `informationInput := smInfoGain q = log(1 + q)` (or cumulative
  `log det S_T − log det S₀`) in `CoherenceCapitalThermodynamics` is an explicit modeling choice
  (note: for Gaussian covariance updates, Shannon mutual information is `(1 / 2) log(1 + q)`,
  half of `smInfoGain q`). The calibration (`IsCapitalNegentropyConversion`) and reservoir ledger
  (`IsOpenSystemResourceLedger`) remain external premises; the existential `ΔC > 0, ΔN` proves joint
  satisfiability of the open-system predicates, not a dynamical mechanism achieving that bound.
- **Theorem 6 equality-sphere & pointwise CLR scope:** banks are real-valued vectors `Fin n_b → ℝ`
  (not `Coupling` matrices) analyzed instantaneously (`HasDerivAt` at instant `t`) on equality
  spheres `‖C‖² = const` (modeling saturated inequality caps). In Part (c), `r = 1 / lam_clr` is
  state-dependent (evaluated at `K t`), so this is pointwise identification with `clrDrift` at the
  emergent shared price, not a fixed-`r` CLR trajectory. Empirical `d421 C6` / `d424` mappings,
  noise, and discrete projection steps are outside kernel scope.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Primitives
import Foundation.Rung0_Substrate.Capital
import Foundation.Rung0_Substrate.CoherenceCapitalThermodynamics
import Foundation.Rung0_Substrate.BudgetRule
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineStuartLandau
import Foundation.Rung0_Substrate.SpatialConductanceNavigation
import Foundation.Rung0_Substrate.HermitianLandmarkPhaseLock
import Foundation.Rung0_Substrate.CausalSequenceChaining

namespace Foundation.Rung0.EmbodiedCoherenceCapital

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.SpatialConductanceNavigation
open Foundation.Rung0.HermitianLandmarkPhaseLock
open Foundation.Rung0.CausalSequenceChaining
open Foundation.Rung0.CoherenceCapitalThermodynamics
open Foundation.Rung0.BudgetRule
open scoped BigOperators Matrix

/-! ============================================================================
    SECTION 1 — EMBODIED PRODUCT-GRAPH PLANNING COHERENCE CAPITAL ASCENT
    ============================================================================ -/

section ProductGraphCapital

/-- Relative planning free-energy alignment on a conductance lattice `g : Coupling ι`:
`planAlignment g D κ S E_ref ψ = E_ref − screenedEnergy g D κ S ψ`. -/
noncomputable def planAlignment {ι : Type*} [Fintype ι]
    (g : Coupling ι) (D : ℝ) (κ S : ι → ℝ) (E_ref : ℝ) (ψ : ι → ℝ) : ℝ :=
  E_ref - screenedEnergy g D κ S ψ

/-- Embodied planning Coherence Capital:
`embodiedPlanCapital g D κ S E_ref ρ ψ = capital (planAlignment g D κ S E_ref ψ) ρ`. -/
noncomputable def embodiedPlanCapital {ι : Type*} [Fintype ι]
    (g : Coupling ι) (D : ℝ) (κ S : ι → ℝ) (E_ref ρ : ℝ) (ψ : ι → ℝ) : ℝ :=
  Foundation.Rung0.capital (planAlignment g D κ S E_ref ψ) ρ

lemma screenedEnergy_zero_field {ι : Type*} [Fintype ι]
    (g : Coupling ι) (D : ℝ) (κ S : ι → ℝ) :
    screenedEnergy g D κ S 0 = 0 := by
  unfold screenedEnergy dirichletEnergy
  simp

lemma screenedEnergy_at_equilibrium {ι : Type*} [Fintype ι]
    (g : Coupling ι) (hg : ∀ u v, g u v = g v u) (D : ℝ) (κ S ψ_star : ι → ℝ)
    (hsol : screenedLaplacian g D κ ψ_star = S) :
    screenedEnergy g D κ S ψ_star = -(1 / 2 : ℝ) * ∑ u : ι, S u * ψ_star u := by
  have hquad := screenedLaplacian_quadform_eq g hg D κ ψ_star
  have hsum_eq : ∑ u : ι, ψ_star u * screenedLaplacian g D κ ψ_star u
      = ∑ u : ι, S u * ψ_star u := by
    refine Finset.sum_congr rfl fun u _ => ?_
    rw [congrFun hsol u]
    ring
  unfold screenedEnergy dirichletEnergy
  linarith

/-- **THEOREM 1 (EMBODIED PRODUCT-GRAPH COHERENCE CAPITAL ASCENT).**
For the `(K + 1)`-floor coupled product graph `G := productCoupling g keyOf γ` on
`ι × Fin (K + 1)` with symmetric intra-stage conductances `g`, diffusivity `D > 0`, strictly
positive screening `κ > 0` capped by `κ_max`, intra-stage degrees capped by `d_max`, portal
weights bounded by `γ_max ≥ 0`, fixed structural richness `ρ > 0`, and reference energy `E_ref`:
1. A unique standing-wave equilibrium `ψ*` exists solving `screenedLaplacian G D κ ψ* = S`;
2. Every explicit Euler step `ψ_next := eulerStep G D κ S dt ψ` (`dt ≥ 0`) obeys:
   - exact identity `ΔC_plan = ρ * (E(ψ) − E(ψ_next))`,
   - quantitative lower bound
     `ρ * dt * (1 − (dt / 2) * (2 * D * (d_max + 2 * γ_max) + κ_max)) * ‖∇E(ψ)‖² ≤ ΔC_plan`,
   - nonnegative capital growth `0 ≤ ΔC_plan` (and preservation of `0 ≤ embodiedPlanCapital`
     whenever `E(ψ) ≤ E_ref`) under `dt * (2 * D * (d_max + 2 * γ_max) + κ_max) ≤ 2`,
   - strict capital growth `0 < ΔC_plan` whenever `0 < dt`,
     `dt * (2 * D * (d_max + 2 * γ_max) + κ_max) < 2`, and `energyGrad G D κ S ψ ≠ 0`;
3. Exact global equilibrium capital ceiling: at `ψ*` (`screenedLaplacian G D κ ψ* = S`),
   - canonical `E_ref = 0` identity `planAlignment G D κ S 0 ψ* = (1 / 2) * ∑ x, S x * ψ* x`,
   - exact deficit `C_plan(ψ*) − C_plan(ψ) = (ρ / 2) * ∑ x, (ψ x − ψ* x) * (L_κ (ψ − ψ*)) x`,
   - global ceiling `C_plan(ψ) ≤ C_plan(ψ*)` (strict `<` whenever `ψ ≠ ψ*`),
   - in particular every Euler iterate satisfies `C_plan(ψ_next) ≤ C_plan(ψ*)`,
   - and `0 ≤ E_ref → 0 ≤ C_plan(ψ*)`. -/
theorem embodied_product_graph_capital_ascent {ι : Type*} [Fintype ι] [DecidableEq ι]
    {K : ℕ} (g : Fin (K + 1) → Coupling ι) (hg : ∀ s u v, g s u v = g s v u)
    (keyOf : Fin K → ι) (γ : Fin K → NNReal)
    {D d_max γ_max κ_max E_ref ρ : ℝ}
    (hD : 0 < D) (hγ_nn : 0 ≤ γ_max) (hρ : 0 < ρ)
    (hd : ∀ s u, vertexDeg (g s) u ≤ d_max) (hγ_le : ∀ k : Fin K, (γ k : ℝ) ≤ γ_max)
    (κ S : ι × Fin (K + 1) → ℝ) (hκ : ∀ x, 0 < κ x) (hκ_max : ∀ x, κ x ≤ κ_max) :
    let G := productCoupling g keyOf γ
    (∃! ψ_star : ι × Fin (K + 1) → ℝ, screenedLaplacian G D κ ψ_star = S) ∧
    (∀ (ψ : ι × Fin (K + 1) → ℝ) (dt : ℝ), 0 ≤ dt →
      let ψ_next := eulerStep G D κ S dt ψ
      let ΔC := embodiedPlanCapital G D κ S E_ref ρ ψ_next - embodiedPlanCapital G D κ S E_ref ρ ψ
      ΔC = ρ * (screenedEnergy G D κ S ψ - screenedEnergy G D κ S ψ_next) ∧
      ρ * dt * (1 - (dt / 2) * (2 * D * (d_max + 2 * γ_max) + κ_max)) *
          ∑ x : ι × Fin (K + 1), (energyGrad G D κ S ψ x) ^ 2 ≤ ΔC ∧
      (dt * (2 * D * (d_max + 2 * γ_max) + κ_max) ≤ 2 →
        0 ≤ ΔC ∧
        (screenedEnergy G D κ S ψ ≤ E_ref → 0 ≤ embodiedPlanCapital G D κ S E_ref ρ ψ_next)) ∧
      (0 < dt → dt * (2 * D * (d_max + 2 * γ_max) + κ_max) < 2 →
        energyGrad G D κ S ψ ≠ 0 → 0 < ΔC)) ∧
    (∀ ψ_star : ι × Fin (K + 1) → ℝ, screenedLaplacian G D κ ψ_star = S →
      planAlignment G D κ S 0 ψ_star = (1 / 2 : ℝ) * ∑ x : ι × Fin (K + 1), S x * ψ_star x ∧
      (∀ ψ : ι × Fin (K + 1) → ℝ,
        embodiedPlanCapital G D κ S E_ref ρ ψ_star - embodiedPlanCapital G D κ S E_ref ρ ψ
          = (ρ / 2) * ∑ x : ι × Fin (K + 1),
              (ψ x - ψ_star x) * screenedLaplacian G D κ (ψ - ψ_star) x) ∧
      (∀ ψ : ι × Fin (K + 1) → ℝ,
        embodiedPlanCapital G D κ S E_ref ρ ψ ≤ embodiedPlanCapital G D κ S E_ref ρ ψ_star) ∧
      (∀ ψ : ι × Fin (K + 1) → ℝ, ψ ≠ ψ_star →
        embodiedPlanCapital G D κ S E_ref ρ ψ < embodiedPlanCapital G D κ S E_ref ρ ψ_star) ∧
      (∀ (ψ : ι × Fin (K + 1) → ℝ) (dt : ℝ),
        embodiedPlanCapital G D κ S E_ref ρ (eulerStep G D κ S dt ψ)
          ≤ embodiedPlanCapital G D κ S E_ref ρ ψ_star) ∧
      (0 ≤ E_ref → 0 ≤ embodiedPlanCapital G D κ S E_ref ρ ψ_star)) := by
  dsimp only
  set G := productCoupling g keyOf γ
  have hwell := coupled_multisheet_causal_laplacian_wellposed g hg keyOf γ
    (le_of_lt hD) hγ_nn hd hγ_le κ hκ hκ_max
  have hG_symm : ∀ x y, G x y = G y x := hwell.1
  have hdeg : ∀ x, vertexDeg G x ≤ d_max + 2 * γ_max := hwell.2.2.2.2.2.2.1
  have huniq : ∃! ψ_star : ι × Fin (K + 1) → ℝ, screenedLaplacian G D κ ψ_star = S :=
    hwell.2.2.2.1.2 S
  have hdiff_id : ∀ ψ₁ ψ₂ : ι × Fin (K + 1) → ℝ,
      embodiedPlanCapital G D κ S E_ref ρ ψ₂ - embodiedPlanCapital G D κ S E_ref ρ ψ₁
        = ρ * (screenedEnergy G D κ S ψ₁ - screenedEnergy G D κ S ψ₂) := by
    intro ψ₁ ψ₂
    unfold embodiedPlanCapital planAlignment Foundation.Rung0.capital
    ring
  refine ⟨huniq, fun ψ dt hdt => ?_, fun ψ_star hsol => ?_⟩
  · have heuler := explicit_euler_lyapunov_descent G hG_symm (le_of_lt hD) hdt κ S ψ hdeg hκ_max
    have hid := hdiff_id ψ (eulerStep G D κ S dt ψ)
    have hquant : ρ * dt * (1 - (dt / 2) * (2 * D * (d_max + 2 * γ_max) + κ_max)) *
        ∑ x : ι × Fin (K + 1), (energyGrad G D κ S ψ x) ^ 2
        ≤ embodiedPlanCapital G D κ S E_ref ρ (eulerStep G D κ S dt ψ)
          - embodiedPlanCapital G D κ S E_ref ρ ψ := by
      rw [hid]
      have hneg : dt * (1 - (dt / 2) * (2 * D * (d_max + 2 * γ_max) + κ_max)) *
          ∑ x : ι × Fin (K + 1), (energyGrad G D κ S ψ x) ^ 2
          ≤ screenedEnergy G D κ S ψ - screenedEnergy G D κ S (eulerStep G D κ S dt ψ) := by
        linarith [heuler.1]
      have hmul := mul_le_mul_of_nonneg_left hneg (le_of_lt hρ)
      linarith
    refine ⟨hid, hquant, fun hcfl => ?_, fun hdt_pos hcfl_lt hgrad_ne => ?_⟩
    · have hE_le := heuler.2.1 hcfl
      have hΔ_nn : 0 ≤ embodiedPlanCapital G D κ S E_ref ρ (eulerStep G D κ S dt ψ)
          - embodiedPlanCapital G D κ S E_ref ρ ψ := by
        rw [hid]
        exact mul_nonneg (le_of_lt hρ) (sub_nonneg.mpr hE_le)
      refine ⟨hΔ_nn, fun hEref => ?_⟩
      unfold embodiedPlanCapital planAlignment Foundation.Rung0.capital
      exact mul_nonneg (by linarith) (le_of_lt hρ)
    · rw [hid]
      exact mul_pos hρ (sub_pos.mpr (heuler.2.2.1 hdt_pos hcfl_lt hgrad_ne))
  · have hmin := screenedPoisson_unique_global_min G hG_symm (le_of_lt hD) κ S ψ_star hκ hsol
    have hcanon : planAlignment G D κ S 0 ψ_star
        = (1 / 2 : ℝ) * ∑ x : ι × Fin (K + 1), S x * ψ_star x := by
      unfold planAlignment
      rw [screenedEnergy_at_equilibrium G hG_symm D κ S ψ_star hsol]
      ring
    have hdeficit : ∀ ψ : ι × Fin (K + 1) → ℝ,
        embodiedPlanCapital G D κ S E_ref ρ ψ_star - embodiedPlanCapital G D κ S E_ref ρ ψ
          = (ρ / 2) * ∑ x : ι × Fin (K + 1),
              (ψ x - ψ_star x) * screenedLaplacian G D κ (ψ - ψ_star) x := by
      intro ψ
      rw [hdiff_id ψ ψ_star]
      have hex := hmin.1 (ψ - ψ_star)
      rw [add_sub_cancel] at hex
      rw [hex]
      have hsub_apply : ∀ x, (ψ - ψ_star) x = ψ x - ψ_star x := fun _ => rfl
      simp_rw [hsub_apply]
      ring
    have hstrict : ∀ ψ : ι × Fin (K + 1) → ℝ, ψ ≠ ψ_star →
        embodiedPlanCapital G D κ S E_ref ρ ψ < embodiedPlanCapital G D κ S E_ref ρ ψ_star := by
      intro ψ hne
      have hlt := hmin.2.1 ψ hne
      have hd := hdiff_id ψ ψ_star
      have hpos : 0 < ρ * (screenedEnergy G D κ S ψ - screenedEnergy G D κ S ψ_star) :=
        mul_pos hρ (sub_pos.mpr hlt)
      linarith
    have hle : ∀ ψ : ι × Fin (K + 1) → ℝ,
        embodiedPlanCapital G D κ S E_ref ρ ψ ≤ embodiedPlanCapital G D κ S E_ref ρ ψ_star := by
      intro ψ
      by_cases h : ψ = ψ_star
      · rw [h]
      · exact le_of_lt (hstrict ψ h)
    refine ⟨hcanon, hdeficit, hle, hstrict, fun ψ dt => hle (eulerStep G D κ S dt ψ), fun hEref => ?_⟩
    have hE_le0 : screenedEnergy G D κ S ψ_star ≤ 0 := by
      have h0 := (hmin.2.2 ψ_star).mpr rfl 0
      rwa [screenedEnergy_zero_field] at h0
    unfold embodiedPlanCapital planAlignment Foundation.Rung0.capital
    exact mul_nonneg (by linarith) (le_of_lt hρ)

end ProductGraphCapital

/-! ============================================================================
    SECTION 2 — SLAM PHASE-LOCK COHERENCE CAPITAL ASCENT
    ============================================================================ -/

section SlamPhaseLockCapital

/-- Nonnegative landmark phase-alignment factor `slamAlignment δφ = 1 + cos δφ ∈ [0, 2]`.
Equals `2 − phaseLockLyapunov φ φ* = 1 − Spine.energy unitLandmarkCoupling (unitState ![φ, φ*])`
at `δφ = φ − φ*`. -/
noncomputable def slamAlignment (δφ : ℝ) : ℝ :=
  1 + Real.cos δφ

/-- SLAM Coherence Capital `C_SLAM(δφ, ρ) = capital (slamAlignment δφ) ρ`. -/
noncomputable def slamCapital (δφ ρ : ℝ) : ℝ :=
  Foundation.Rung0.capital (slamAlignment δφ) ρ

lemma slamAlignment_eq_two_sub_lyapunov (φ φ_star : ℝ) :
    slamAlignment (φ - φ_star) = 2 - phaseLockLyapunov φ φ_star := by
  unfold slamAlignment
  rw [phaseLockLyapunov_eq]
  ring

lemma slamAlignment_eq_one_sub_spineEnergy (φ φ_star : ℝ) :
    slamAlignment (φ - φ_star)
      = 1 - Spine.energy unitLandmarkCoupling (Spine.unitState ![φ, φ_star]) := by
  rw [slamAlignment_eq_two_sub_lyapunov]
  unfold phaseLockLyapunov
  ring

lemma slamAlignment_bounds (δφ : ℝ) :
    0 ≤ slamAlignment δφ ∧ slamAlignment δφ ≤ 2 := by
  unfold slamAlignment
  exact ⟨by linarith [Real.neg_one_le_cos δφ], by linarith [Real.cos_le_one δφ]⟩

/-- **THEOREM 2 (SLAM PHASE-LOCK COHERENCE CAPITAL ASCENT — CONTINUOUS & DISCRETE).**
For nonnegative landmark phase-alignment `slamAlignment δφ = 1 + cos δφ ∈ [0, 2]` and SLAM
coherence capital `slamCapital δφ ρ = capital (slamAlignment δφ) ρ` with fixed richness `ρ > 0`
and clamped landmark anchor `φ*` (at unit radius `1`):
1. **Bounds & explicit Spine energy identification:** `0 ≤ slamAlignment δφ ≤ 2`,
   `slamAlignment (φ − φ*) = 2 − phaseLockLyapunov φ φ*`,
   `slamAlignment (φ − φ*) = 1 − Spine.energy unitLandmarkCoupling (Spine.unitState ![φ, φ*])`,
   and `0 ≤ slamCapital δφ ρ ≤ 2 * ρ`;
2. **(a1) Continuous polar Kuramoto capital production:** along any differentiable phase-error
   trajectory solving `δφ'(t) = −α(t) sin(δφ(t))` (`α(t) > 0`),
   `HasDerivAt (fun s => slamCapital (δφ s) ρ) (ρ * α t * (Real.sin (δφ t)) ^ 2) t`,
   with nonnegative production rate (strictly `> 0` whenever `Real.sin (δφ t) ≠ 0`);
3. **(a2) Mother-Spine `Spine.phaseDrift` polar lock law:** along any polar trajectory (`r t > 0`,
   `γ > 0`) solving `φ'(t) = Spine.phaseDrift K_γ (polarState ![r t, 1] ![φ t, φ*]) 0 / r(t)²`,
   `HasDerivAt (fun s => slamCapital (φ s − φ*) ρ) (ρ * (γ / r t) * (Real.sin (φ t − φ*)) ^ 2) t`,
   strictly positive whenever `Real.sin (φ t − φ*) ≠ 0`;
4. **(a3) Exponential capital-deficit closure (abstract gain floor AND actual Spine polar flow):**
   - For any `α_fn(s) ≥ α_min > 0` on `[0, t]` inside basin `|φ 0 − φ*| ≤ θ₀ < π` (`0 ≤ θ₀`, `0 ≤ t`):
     `2 * ρ − slamCapital (φ t − φ*) ρ ≤ (2 * ρ − slamCapital (φ 0 − φ*) ρ) * exp(−2 α_min c₀ t)`
     with `c₀ = (1 + cos θ₀) / 2 > 0`;
   - Directly for the 2-site `Spine.phaseDrift` polar trajectory with `γ > 0` and radius bound
     `∀ s ∈ Set.Icc 0 t, 0 < r s ∧ r s ≤ r_max` (`r_max > 0`), the same exponential deficit closure
     holds with `α_min = γ / r_max` (lifting `phase_lock_contraction_of_spine_polar_drift`);
5. **(b) Discrete finite-step Euler + radial normalization ascent:** for arbitrary radius `r > 0`,
   `dt > 0`, `γ > 0`, explicit live Landau gain
   `0 < 1 + dt * SpineStuartLandau.landauGain 1 (-1) 0 (r ^ 2)` (`= 1 + dt * (1 − r²)`), and
   `Real.sin (φ_t − φ*) ≠ 0`, letting `z_next = z_t + dt * landmarkSLDrift γ z* z_t`,
   `z_norm = z_next / ‖z_next‖`, and `δφ_next = Complex.arg (conj z* · z_norm)`:
   `0 < ‖z_next‖`, `‖z_norm‖ = 1`, `slamAlignment δφ_next = 1 + Re(conj z* · z_norm)`, and
   strict discrete capital ascent `slamCapital (φ_t − φ*) ρ < slamCapital δφ_next ρ ≤ 2 * ρ`. -/
theorem slam_phase_lock_coherence_capital_ascent :
    (∀ (δφ φ φ_star ρ : ℝ), 0 < ρ →
      0 ≤ slamAlignment δφ ∧ slamAlignment δφ ≤ 2 ∧
      slamAlignment (φ - φ_star) = 2 - phaseLockLyapunov φ φ_star ∧
      slamAlignment (φ - φ_star)
        = 1 - Spine.energy unitLandmarkCoupling (Spine.unitState ![φ, φ_star]) ∧
      0 ≤ slamCapital δφ ρ ∧ slamCapital δφ ρ ≤ 2 * ρ) ∧
    (∀ (δφ α : ℝ → ℝ) (ρ t : ℝ), 0 < ρ → 0 < α t →
      HasDerivAt δφ (-(α t) * Real.sin (δφ t)) t →
      HasDerivAt (fun s => slamCapital (δφ s) ρ) (ρ * α t * (Real.sin (δφ t)) ^ 2) t ∧
      0 ≤ ρ * α t * (Real.sin (δφ t)) ^ 2 ∧
      (Real.sin (δφ t) ≠ 0 → 0 < ρ * α t * (Real.sin (δφ t)) ^ 2)) ∧
    (∀ (r φ : ℝ → ℝ) (φ_star γ ρ t : ℝ) (hγ : 0 < γ), 0 < ρ → 0 < r t →
      let K_γ : Coupling (Fin 2) := ![![0, ⟨γ / 2, by linarith⟩], ![⟨γ / 2, by linarith⟩, 0]]
      HasDerivAt φ
        (Spine.phaseDrift K_γ (SpineStuartLandau.polarState ![r t, 1] ![φ t, φ_star]) 0 / (r t) ^ 2) t →
      HasDerivAt (fun s => slamCapital (φ s - φ_star) ρ)
        (ρ * (γ / r t) * (Real.sin (φ t - φ_star)) ^ 2) t ∧
      0 ≤ ρ * (γ / r t) * (Real.sin (φ t - φ_star)) ^ 2 ∧
      (Real.sin (φ t - φ_star) ≠ 0 → 0 < ρ * (γ / r t) * (Real.sin (φ t - φ_star)) ^ 2)) ∧
    ((∀ (φ α_fn : ℝ → ℝ) (φ_star α_min θ₀ ρ t : ℝ),
        0 < ρ → 0 < α_min → (∀ s ∈ Set.Icc 0 t, α_min ≤ α_fn s) →
        0 ≤ θ₀ → θ₀ < Real.pi → 0 ≤ t →
        (∀ s ∈ Set.Icc 0 t, HasDerivAt φ (-(α_fn s) * Real.sin (φ s - φ_star)) s) →
        |φ 0 - φ_star| ≤ θ₀ →
        2 * ρ - slamCapital (φ t - φ_star) ρ
          ≤ (2 * ρ - slamCapital (φ 0 - φ_star) ρ) *
              Real.exp (-(2 * α_min * ((1 + Real.cos θ₀) / 2) * t))) ∧
     (∀ (r φ : ℝ → ℝ) (φ_star γ r_max θ₀ ρ t : ℝ) (hγ : 0 < γ),
        0 < ρ → 0 < r_max → 0 ≤ θ₀ → θ₀ < Real.pi → 0 ≤ t →
        (∀ s ∈ Set.Icc 0 t, 0 < r s ∧ r s ≤ r_max) →
        (∀ s ∈ Set.Icc 0 t,
          let K_γ : Coupling (Fin 2) := ![![0, ⟨γ / 2, by linarith⟩], ![⟨γ / 2, by linarith⟩, 0]]
          HasDerivAt φ
            (Spine.phaseDrift K_γ (SpineStuartLandau.polarState ![r s, 1] ![φ s, φ_star]) 0 / (r s) ^ 2) s) →
        |φ 0 - φ_star| ≤ θ₀ →
        2 * ρ - slamCapital (φ t - φ_star) ρ
          ≤ (2 * ρ - slamCapital (φ 0 - φ_star) ρ) *
              Real.exp (-(2 * (γ / r_max) * ((1 + Real.cos θ₀) / 2) * t)))) ∧
    (∀ (r φ_t φ_star dt γ ρ : ℝ),
      0 < r → 0 < dt → 0 < γ → 0 < ρ →
      0 < 1 + dt * SpineStuartLandau.landauGain 1 (-1) 0 (r ^ 2) →
      Real.sin (φ_t - φ_star) ≠ 0 →
      let z_t := (r : ℂ) * unitPhasor φ_t
      let z_star := unitPhasor φ_star
      let z_next := z_t + (dt : ℂ) * landmarkSLDrift γ z_star z_t
      let z_norm := z_next / (‖z_next‖ : ℂ)
      let δφ_next := Complex.arg ((starRingEnd ℂ) z_star * z_norm)
      0 < ‖z_next‖ ∧
      ‖z_norm‖ = 1 ∧
      slamAlignment δφ_next = 1 + ((starRingEnd ℂ) z_star * z_norm).re ∧
      slamCapital (φ_t - φ_star) ρ < slamCapital δφ_next ρ ∧
      slamCapital δφ_next ρ ≤ 2 * ρ) := by
  have hcont : ∀ (δφ α : ℝ → ℝ) (ρ t : ℝ), 0 < ρ → 0 < α t →
      HasDerivAt δφ (-(α t) * Real.sin (δφ t)) t →
      HasDerivAt (fun s => slamCapital (δφ s) ρ) (ρ * α t * (Real.sin (δφ t)) ^ 2) t ∧
      0 ≤ ρ * α t * (Real.sin (δφ t)) ^ 2 ∧
      (Real.sin (δφ t) ≠ 0 → 0 < ρ * α t * (Real.sin (δφ t)) ^ 2) := by
    intro δφ α ρ t hρ hα hδ
    have hd : HasDerivAt (fun s => slamCapital (δφ s) ρ) (ρ * α t * (Real.sin (δφ t)) ^ 2) t := by
      have h1 : HasDerivAt (fun s => 1 + Real.cos (δφ s))
          (-Real.sin (δφ t) * (-(α t) * Real.sin (δφ t))) t :=
        (hδ.cos).const_add 1
      have h2 := h1.mul_const ρ
      unfold slamCapital slamAlignment Foundation.Rung0.capital
      convert h2 using 1
      ring
    refine ⟨hd, mul_nonneg (mul_nonneg (le_of_lt hρ) (le_of_lt hα)) (sq_nonneg _), fun hsin => ?_⟩
    exact mul_pos (mul_pos hρ hα) (sq_pos_of_ne_zero hsin)
  refine ⟨?_, hcont, ?_, ⟨?_, ?_⟩, ?_⟩
  · intro δφ φ φ_star ρ hρ
    obtain ⟨hlo, hhi⟩ := slamAlignment_bounds δφ
    refine ⟨hlo, hhi, slamAlignment_eq_two_sub_lyapunov φ φ_star,
      slamAlignment_eq_one_sub_spineEnergy φ φ_star, ?_, ?_⟩
    · unfold slamCapital Foundation.Rung0.capital
      exact mul_nonneg hlo (le_of_lt hρ)
    · exact Foundation.Rung0.capital_le_of_le hlo (le_of_lt hρ) hhi le_rfl
  · intro r φ φ_star γ ρ t hγ hρ hr
    dsimp only
    intro hode
    have heq : Spine.phaseDrift ![![0, ⟨γ / 2, by linarith⟩], ![⟨γ / 2, by linarith⟩, 0]]
        (SpineStuartLandau.polarState ![r t, 1] ![φ t, φ_star]) 0 / (r t) ^ 2
        = -(γ / r t) * Real.sin (φ t - φ_star) := by
      unfold Spine.phaseDrift SpineStuartLandau.polarState Spine.Kr
      simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one,
        NNReal.coe_zero, zero_add, add_zero, zero_mul,
        Real.coe_toNNReal _ hr.le, Real.coe_toNNReal _ zero_le_one,
        ← Real.Angle.coe_sub, Real.Angle.sin_coe]
      field_simp [hr.ne']
      change -((γ / 2) * (1 + 1) * Real.sin (φ t - φ_star)) = -(γ * Real.sin (φ t - φ_star))
      ring
    rw [heq] at hode
    exact hcont (fun s => φ s - φ_star) (fun s => γ / r s) ρ t hρ (div_pos hγ hr)
      (hode.sub_const φ_star)
  · intro φ α_fn φ_star α_min θ₀ ρ t hρ hα hα_ge hθ0 hθlt ht hode hinit
    have hlyap := (phase_lock_lyapunov_exponential_contraction φ α_fn φ_star α_min θ₀ t
      hα hα_ge hθ0 hθlt ht hode hinit).2.2.2
    have hdef : ∀ x : ℝ, 2 * ρ - slamCapital (x - φ_star) ρ = ρ * phaseLockLyapunov x φ_star := by
      intro x
      unfold slamCapital Foundation.Rung0.capital
      rw [slamAlignment_eq_two_sub_lyapunov]
      ring
    rw [hdef (φ t), hdef (φ 0)]
    have hmul := mul_le_mul_of_nonneg_left hlyap (le_of_lt hρ)
    linarith
  · intro r φ φ_star γ r_max θ₀ ρ t hγ hρ hrmax hθ0 hθlt ht hr_bnd hode hinit
    have hlyap := phase_lock_contraction_of_spine_polar_drift r φ φ_star γ r_max θ₀ t
      hγ hrmax hθ0 hθlt ht (fun s hs => (hr_bnd s hs).1) (fun s hs => (hr_bnd s hs).2) hode hinit
    have hdef : ∀ x : ℝ, 2 * ρ - slamCapital (x - φ_star) ρ = ρ * phaseLockLyapunov x φ_star := by
      intro x
      unfold slamCapital Foundation.Rung0.capital
      rw [slamAlignment_eq_two_sub_lyapunov]
      ring
    rw [hdef (φ t), hdef (φ 0)]
    have hmul := mul_le_mul_of_nonneg_left hlyap (le_of_lt hρ)
    linarith
  · intro r φ_t φ_star dt γ ρ hr hdt hγ hρ hstab_lg hsin
    dsimp only
    have hstab : 0 < 1 + dt * (1 - r ^ 2) := by
      unfold SpineStuartLandau.landauGain at hstab_lg
      linarith
    have hdisc := discrete_euler_phase_lock_contraction r φ_t φ_star dt γ hr hdt hγ hstab hsin
    dsimp only at hdisc
    obtain ⟨hnorm_pos, hnorm_one, hcos_lt, _⟩ := hdisc
    set z_t := (r : ℂ) * unitPhasor φ_t
    set z_star := unitPhasor φ_star
    set z_next := z_t + (dt : ℂ) * landmarkSLDrift γ z_star z_t
    set z_norm := z_next / (‖z_next‖ : ℂ)
    set u : ℂ := (starRingEnd ℂ) z_star * z_norm
    have hu_norm : ‖u‖ = 1 := by
      simp only [u, norm_mul, Complex.norm_conj, z_star, norm_unitPhasor, one_mul, hnorm_one]
    have hu_ne : u ≠ 0 := by
      intro h0
      rw [h0, norm_zero] at hu_norm
      norm_num at hu_norm
    have hcos_arg : Real.cos (Complex.arg u) = u.re := by
      rw [Complex.cos_arg hu_ne, hu_norm, div_one]
    have halign : slamAlignment (Complex.arg u) = 1 + u.re := by
      unfold slamAlignment
      rw [hcos_arg]
    have hcap_lt : slamCapital (φ_t - φ_star) ρ < slamCapital (Complex.arg u) ρ := by
      unfold slamCapital Foundation.Rung0.capital
      rw [halign]
      unfold slamAlignment
      exact mul_lt_mul_of_pos_right (by linarith) hρ
    have hcap_le : slamCapital (Complex.arg u) ρ ≤ 2 * ρ := by
      obtain ⟨hlo, hhi⟩ := slamAlignment_bounds (Complex.arg u)
      exact Foundation.Rung0.capital_le_of_le hlo (le_of_lt hρ) hhi le_rfl
    exact ⟨hnorm_pos, hnorm_one, halign, hcap_lt, hcap_le⟩

end SlamPhaseLockCapital

/-! ============================================================================
    SECTION 3 — PORTAL CARVING CROSS-STAGE COHERENCE CAPITAL JUMP &
                EXACT SCREENED-MASS CONSERVATION
    ============================================================================ -/

section PortalCarvingJump

/-- Exact screened-mass conservation on any symmetric conductance lattice `G : Coupling β`:
summing `(L_κ ψ) x = S x` cancels the symmetric Laplacian differences identically, giving
`∑ x, κ x * ψ x = ∑ x, S x`. -/
theorem screenedLaplacian_mass_conservation {β : Type*} [Fintype β]
    (G : Coupling β) (hG : ∀ x y, G x y = G y x) (D : ℝ) (κ S ψ : β → ℝ)
    (hsol : screenedLaplacian G D κ ψ = S) :
    ∑ x : β, κ x * ψ x = ∑ x : β, S x := by
  have hlap_zero : ∑ x : β, ∑ y : β, (G x y : ℝ) * (ψ x - ψ y) = 0 := by
    have hswap : (∑ x : β, ∑ y : β, (G x y : ℝ) * (ψ x - ψ y))
        = -(∑ x : β, ∑ y : β, (G x y : ℝ) * (ψ x - ψ y)) := by
      conv_lhs => rw [Finset.sum_comm]
      rw [← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl fun x _ => ?_
      rw [← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl fun y _ => ?_
      rw [hG y x]
      ring
    linarith
  have hsum : ∑ x : β, screenedLaplacian G D κ ψ x = ∑ x : β, S x :=
    Finset.sum_congr rfl fun x _ => congrFun hsol x
  unfold screenedLaplacian at hsum
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, hlap_zero, mul_zero, zero_add] at hsum
  exact hsum

/-- **THEOREM 3 (PORTAL CARVING CROSS-STAGE COHERENCE CAPITAL JUMP & EXACT MASS REDISTRIBUTION).**
On a 2-stage locked-door maze (`g : Fin 2 → Coupling ι`, symmetric, where `A` is cut off from `Aᶜ`
on `g 0`, `start ∈ A`, `goal ∉ A`, `start` reaches `k` on `g 0`, `k` reaches `goal` on `g 1`,
`D > 0`, `κ > 0`, and positive source sits ONLY at `(goal, 1)`):
1. Unique equilibria exist for the locked single-sheet `g 0` (`ψ_lock`), the uncarved 2-sheet
   `G₀` (`γ = 0`), and the carved 2-sheet `G₁` (`γ > 0`);
2. Single-stage locked-door baseline: `ψ_lock start = 0` and `capital (ψ_lock start) ρ₀ = 0`
   (and `start →* k` inside `A` forces `k ∈ A`);
3. For the uncarved equilibrium `ψ₀` (`γ = 0`, any richness `ρ₀ : ℝ`) and carved equilibrium `ψ₁`
   (`γ > 0`, any positive richness `ρ₁ > 0`, in particular any increase `0 ≤ ρ₀ < ρ₁`):
   - **(a) Uncarved zero cross-stage transfer:** `∀ u, ψ₀ (u, 0) = 0`, hence `ψ₀ (start, 0) = 0`
     and `capital (ψ₀ (start, 0)) ρ₀ = 0` (via `capital_both_required`);
   - **(b) Carved strict cross-stage capital jump:** `0 < ψ₁ (start, 0)`, `0 < ψ₁ (k, 0)`,
     `ψ₁ (k, 0) < ψ₁ (k, 1)`, and strictly positive cross-stage capital jump
     `capital (ψ₀ (start, 0)) ρ₀ = 0 < capital (ψ₁ (start, 0)) ρ₁`;
   - **(c) Exact screened-mass conservation & goal-sheet drain:**
     `∑ u, κ (u, 1) * (ψ₀ (u, 1) − ψ₁ (u, 1)) = ∑ u, κ (u, 0) * ψ₁ (u, 0)` (every unit of
     screened mass drained from Sheet 1 illuminates Sheet 0 identically), with pointwise drain
     `∀ u, ψ₁ (u, 1) ≤ ψ₀ (u, 1)` and strict goal-site drain `ψ₁ (goal, 1) < ψ₀ (goal, 1)`;
   - **(d) Forward-causal path:** there exists a finite strictly increasing causal trajectory from
     `(start, 0)` to `(goal, 1)` crossing the zero-reward carved portal `(k, 0) → (k, 1)`. -/
theorem portal_carving_cross_stage_coherence_jump {ι : Type*} [Fintype ι] [DecidableEq ι]
    (g : Fin 2 → Coupling ι) (hg : ∀ s u v, g s u v = g s v u)
    (A : Finset ι) (start k goal : ι)
    (hstart : start ∈ A) (hgoal : goal ∉ A)
    (hcut : ∀ u ∈ A, ∀ v, v ∉ A → g 0 u v = 0)
    (hreach0 : Relation.ReflTransGen (bondStep (g 0)) start k)
    (hreach1 : Relation.ReflTransGen (bondStep (g 1)) k goal)
    {D ρ₀ ρ₁ : ℝ} (hD : 0 < D) (hρ₁ : 0 < ρ₁)
    (γ : Fin 1 → NNReal) (hγ : 0 < (γ 0 : ℝ))
    (κ S : ι × Fin 2 → ℝ) (hκ : ∀ x, 0 < κ x)
    (hS_goal : 0 < S (goal, 1)) (hS_zero : ∀ x : ι × Fin 2, x ≠ (goal, 1) → S x = 0) :
    let G₀ := productCoupling g (fun _ : Fin 1 => k) (fun _ : Fin 1 => (0 : NNReal))
    let G₁ := productCoupling g (fun _ : Fin 1 => k) γ
    k ∈ A ∧
    (∃! ψ_lock : ι → ℝ,
      screenedLaplacian (g 0) D (fun u => κ (u, 0)) ψ_lock
        = (fun u => if u = goal then S (goal, 1) else 0)) ∧
    (∃! ψ₀ : ι × Fin 2 → ℝ, screenedLaplacian G₀ D κ ψ₀ = S) ∧
    (∃! ψ₁ : ι × Fin 2 → ℝ, screenedLaplacian G₁ D κ ψ₁ = S) ∧
    (∀ ψ_lock : ι → ℝ,
      screenedLaplacian (g 0) D (fun u => κ (u, 0)) ψ_lock
        = (fun u => if u = goal then S (goal, 1) else 0) →
      ψ_lock start = 0 ∧ Foundation.Rung0.capital (ψ_lock start) ρ₀ = 0) ∧
    (∀ ψ₀ ψ₁ : ι × Fin 2 → ℝ,
      screenedLaplacian G₀ D κ ψ₀ = S →
      screenedLaplacian G₁ D κ ψ₁ = S →
      (∀ u : ι, ψ₀ (u, 0) = 0) ∧
      ψ₀ (start, 0) = 0 ∧
      Foundation.Rung0.capital (ψ₀ (start, 0)) ρ₀ = 0 ∧
      0 < ψ₁ (start, 0) ∧
      0 < ψ₁ (k, 0) ∧
      ψ₁ (k, 0) < ψ₁ (k, 1) ∧
      0 < Foundation.Rung0.capital (ψ₁ (start, 0)) ρ₁ ∧
      Foundation.Rung0.capital (ψ₀ (start, 0)) ρ₀ < Foundation.Rung0.capital (ψ₁ (start, 0)) ρ₁ ∧
      (∑ u : ι, κ (u, 1) * (ψ₀ (u, 1) - ψ₁ (u, 1)) = ∑ u : ι, κ (u, 0) * ψ₁ (u, 0)) ∧
      (∀ u : ι, ψ₁ (u, 1) ≤ ψ₀ (u, 1)) ∧
      ψ₁ (goal, 1) < ψ₀ (goal, 1) ∧
      (∃ (m : ℕ) (path : Fin (m + 1) → ι × Fin 2) (cross : Fin 1 → Fin m),
        path 0 = (start, 0) ∧
        path (Fin.last m) = (goal, 1) ∧
        (∀ i : Fin m, causalAscentStep g (fun _ : Fin 1 => k) ψ₁ (path i.castSucc) (path i.succ)) ∧
        path (cross 0).castSucc = (k, 0) ∧
        path (cross 0).succ = (k, 1))) := by
  dsimp only
  set G₀ := productCoupling g (fun _ : Fin 1 => k) (fun _ : Fin 1 => (0 : NNReal))
  set G₁ := productCoupling g (fun _ : Fin 1 => k) γ
  have hG₀_symm : ∀ x y, G₀ x y = G₀ y x := productCoupling_symm g hg _ _
  have hG₁_symm : ∀ x y, G₁ x y = G₁ y x := productCoupling_symm g hg _ _
  have hk_in_A : k ∈ A := by
    have hstep_A : ∀ {u v : ι}, u ∈ A → bondStep (g 0) u v → v ∈ A := by
      intro u v hu huv
      by_contra hv
      have h0 : g 0 u v = 0 := hcut u hu v hv
      unfold bondStep at huv
      rw [h0] at huv
      exact lt_irrefl 0 huv
    have hreach_A : ∀ {y : ι}, Relation.ReflTransGen (bondStep (g 0)) start y → y ∈ A := by
      intro y hy
      induction hy with
      | refl => exact hstart
      | tail _ hab ih => exact hstep_A ih hab
    exact hreach_A hreach0
  have huniq_lock := (screenedLaplacian_bijective (g 0) (hg 0) (le_of_lt hD)
    (fun u => κ (u, 0)) (fun u => hκ (u, 0))).2 (fun u => if u = goal then S (goal, 1) else 0)
  have huniq₀ := (screenedLaplacian_bijective G₀ hG₀_symm (le_of_lt hD) κ hκ).2 S
  have huniq₁ := (screenedLaplacian_bijective G₁ hG₁_symm (le_of_lt hD) κ hκ).2 S
  have hlock : ∀ ψ_lock : ι → ℝ,
      screenedLaplacian (g 0) D (fun u => κ (u, 0)) ψ_lock
        = (fun u => if u = goal then S (goal, 1) else 0) →
      ψ_lock start = 0 ∧ Foundation.Rung0.capital (ψ_lock start) ρ₀ = 0 := by
    intro ψ_lock hsol_lock
    have hdec := zero_flux_and_component_decoupling_across_cut (g 0) (hg 0) (le_of_lt hD)
      (fun u => κ (u, 0)) (fun u => if u = goal then S (goal, 1) else 0) ψ_lock
      (fun u => hκ (u, 0)) A hcut
    have hSA : ∀ u ∈ A, (if u = goal then S (goal, 1) else 0) = 0 := by
      intro u hu
      have hne : u ≠ goal := fun heq => hgoal (heq ▸ hu)
      simp [hne]
    have h0 : ψ_lock start = 0 := hdec.2.2.1 hsol_lock hSA start hstart
    exact ⟨h0, Foundation.Rung0.capital_both_required (Or.inl h0)⟩
  refine ⟨hk_in_A, huniq_lock, huniq₀, huniq₁, hlock, fun ψ₀ ψ₁ hsol₀ hsol₁ => ?_⟩
  -- Part (a): On G₀ (γ = 0), Sheet 0 is completely cut off from Sheet 1 with zero source
  let B₀ : Finset (ι × Fin 2) := Finset.univ.filter (fun x => x.2 = 0)
  have hcut_G₀ : ∀ x ∈ B₀, ∀ y, y ∉ B₀ → G₀ x y = 0 := by
    intro x hx y hy
    have hx0 : x.2 = 0 := (Finset.mem_filter.mp hx).2
    have hy0 : y.2 ≠ 0 := by
      simp only [B₀, Finset.mem_filter, Finset.mem_univ, true_and] at hy
      exact hy
    have hne : x.2 ≠ y.2 := fun h => hy0 (h.symm.trans hx0)
    unfold G₀ productCoupling portalWeight
    simp only [hne, ↓reduceIte]
    split_ifs <;> rfl
  have hSB₀ : ∀ x ∈ B₀, S x = 0 := by
    intro x hx
    have hx0 : x.2 = 0 := (Finset.mem_filter.mp hx).2
    refine hS_zero x ?_
    intro heq
    have h2 : x.2 = (1 : Fin 2) := congrArg Prod.snd heq
    rw [hx0] at h2
    exact absurd h2 (by decide)
  have hdec₀ := zero_flux_and_component_decoupling_across_cut G₀ hG₀_symm (le_of_lt hD)
    κ S ψ₀ hκ B₀ hcut_G₀
  have hψ₀_zero : ∀ u : ι, ψ₀ (u, 0) = 0 := fun u =>
    hdec₀.2.2.1 hsol₀ hSB₀ (u, 0) (Finset.mem_filter.mpr ⟨Finset.mem_univ _, rfl⟩)
  have hψ₀_start : ψ₀ (start, 0) = 0 := hψ₀_zero start
  have hC₀_zero : Foundation.Rung0.capital (ψ₀ (start, 0)) ρ₀ = 0 :=
    Foundation.Rung0.capital_both_required (Or.inl hψ₀_start)
  -- Part (b) & (d): Lift CausalSequenceChaining Theorem 6 for K = 1
  have hreach_all : ∀ s : Fin 2,
      Relation.ReflTransGen (bondStep (g s))
        (stageEntry start (fun _ : Fin 1 => k) s)
        (stageExit (fun _ : Fin 1 => k) goal s) := by
    intro s
    rcases Fin.eq_zero_or_eq_succ s with rfl | ⟨j, rfl⟩
    · have h1 : stageEntry start (fun _ : Fin 1 => k) 0 = start := by
        unfold stageEntry; exact Fin.cases_zero
      have h2 : stageExit (fun _ : Fin 1 => k) goal (0 : Fin 1).castSucc = k := by
        unfold stageExit; exact Fin.lastCases_castSucc 0
      change Relation.ReflTransGen (bondStep (g 0))
        (stageEntry start (fun _ : Fin 1 => k) 0)
        (stageExit (fun _ : Fin 1 => k) goal (0 : Fin 1).castSucc)
      rw [h1, h2]
      exact hreach0
    · have hj : j = 0 := Subsingleton.elim j 0
      subst hj
      have h1 : stageEntry start (fun _ : Fin 1 => k) (0 : Fin 1).succ = k := by
        unfold stageEntry; exact Fin.cases_succ 0
      have h2 : stageExit (fun _ : Fin 1 => k) goal (Fin.last 1) = goal := by
        unfold stageExit; exact Fin.lastCases_last
      change Relation.ReflTransGen (bondStep (g 1))
        (stageEntry start (fun _ : Fin 1 => k) (0 : Fin 1).succ)
        (stageExit (fun _ : Fin 1 => k) goal (Fin.last 1))
      rw [h1, h2]
      exact hreach1
  have hγ_all : ∀ j : Fin 1, 0 < (γ j : ℝ) := fun j => by
    rw [Subsingleton.elim j 0]; exact hγ
  have hnav := coupled_multisheet_multistage_monotone_navigation (K := 1) g hg
    (fun _ : Fin 1 => k) γ hγ_all hD κ S ψ₁ hκ start goal hS_goal hS_zero hreach_all hsol₁
  have hψ₁_start : 0 < ψ₁ (start, 0) := hnav.1
  have hψ₁_key0 : 0 < ψ₁ (k, 0) := (hnav.2.1 0).1
  have hψ₁_portal : ψ₁ (k, 0) < ψ₁ (k, 1) := (hnav.2.1 0).2.1
  have hC₁_pos : 0 < Foundation.Rung0.capital (ψ₁ (start, 0)) ρ₁ := by
    unfold Foundation.Rung0.capital
    exact mul_pos hψ₁_start hρ₁
  have hC_jump : Foundation.Rung0.capital (ψ₀ (start, 0)) ρ₀
      < Foundation.Rung0.capital (ψ₁ (start, 0)) ρ₁ := by
    rw [hC₀_zero]; exact hC₁_pos
  -- Part (c1): Exact screened-mass conservation identity across sheets
  have hmass_cons : ∑ u : ι, κ (u, 1) * (ψ₀ (u, 1) - ψ₁ (u, 1))
      = ∑ u : ι, κ (u, 0) * ψ₁ (u, 0) := by
    have hm0 := screenedLaplacian_mass_conservation G₀ hG₀_symm D κ S ψ₀ hsol₀
    have hm1 := screenedLaplacian_mass_conservation G₁ hG₁_symm D κ S ψ₁ hsol₁
    rw [Fintype.sum_prod_type_right, Fin.sum_univ_two] at hm0 hm1
    have hm0_s0 : ∑ u : ι, κ (u, 0) * ψ₀ (u, 0) = 0 :=
      Finset.sum_eq_zero fun u _ => by rw [hψ₀_zero u, mul_zero]
    rw [hm0_s0, zero_add] at hm0
    have hdiff : ∑ u : ι, κ (u, 1) * (ψ₀ (u, 1) - ψ₁ (u, 1))
        = (∑ u : ι, κ (u, 1) * ψ₀ (u, 1)) - ∑ u : ι, κ (u, 1) * ψ₁ (u, 1) := by
      rw [← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun u _ => by ring
    linarith
  -- Part (c2): Pointwise & strict goal-site drain on Sheet 1
  let δ : ι → ℝ := fun u => ψ₀ (u, 1) - ψ₁ (u, 1)
  let κ₁ : ι → ℝ := fun u => κ (u, 1)
  let R : ι → ℝ := fun u => if u = k then D * (γ 0 : ℝ) * (ψ₁ (k, 1) - ψ₁ (k, 0)) else 0
  have hδ_sol : screenedLaplacian (g 1) D κ₁ δ = R := by
    ext u
    have h0 := congrFun hsol₀ (u, 1)
    have h1 := congrFun hsol₁ (u, 1)
    unfold screenedLaplacian at h0 h1
    rw [Fintype.sum_prod_type_right, Fin.sum_univ_two] at h0 h1
    have h0_s0 : ∑ v : ι, (G₀ (u, 1) (v, 0) : ℝ) * (ψ₀ (u, 1) - ψ₀ (v, 0)) = 0 := by
      refine Finset.sum_eq_zero fun v _ => ?_
      have hG0 : G₀ (u, 1) (v, 0) = 0 := by
        unfold G₀ productCoupling portalWeight
        simp only [show (1 : Fin 2) ≠ (0 : Fin 2) by decide, ↓reduceIte]
        split_ifs <;> rfl
      rw [hG0]; simp
    have h0_s1 : ∑ v : ι, (G₀ (u, 1) (v, 1) : ℝ) * (ψ₀ (u, 1) - ψ₀ (v, 1))
        = ∑ v : ι, (g 1 u v : ℝ) * (ψ₀ (u, 1) - ψ₀ (v, 1)) := by
      refine Finset.sum_congr rfl fun v _ => ?_
      dsimp only [G₀]
      rw [productCoupling_same_sheet]
    have h1_s0 : ∑ v : ι, (G₁ (u, 1) (v, 0) : ℝ) * (ψ₁ (u, 1) - ψ₁ (v, 0))
        = if u = k then (γ 0 : ℝ) * (ψ₁ (k, 1) - ψ₁ (k, 0)) else 0 := by
      by_cases huk : u = k
      · subst huk
        rw [Finset.sum_eq_single u]
        · have hp : G₁ (u, 1) (u, 0) = γ 0 := by
            change productCoupling g (fun _ : Fin 1 => u) γ (u, (0 : Fin 1).succ) (u, (0 : Fin 1).castSucc) = γ 0
            exact productCoupling_portal_rev g (fun _ : Fin 1 => u) γ 0
          rw [hp]; simp
        · intro v _ hvu
          have hG0 : G₁ (u, 1) (v, 0) = 0 := by
            unfold G₁ productCoupling
            simp [show (1 : Fin 2) ≠ (0 : Fin 2) by decide, Ne.symm hvu]
          rw [hG0]; simp
        · intro hm; exact absurd (Finset.mem_univ u) hm
      · rw [if_neg huk]
        refine Finset.sum_eq_zero fun v _ => ?_
        have hG0 : G₁ (u, 1) (v, 0) = 0 := by
          unfold G₁ productCoupling portalWeight
          simp [show (1 : Fin 2) ≠ (0 : Fin 2) by decide, huk]
        rw [hG0]; simp
    have h1_s1 : ∑ v : ι, (G₁ (u, 1) (v, 1) : ℝ) * (ψ₁ (u, 1) - ψ₁ (v, 1))
        = ∑ v : ι, (g 1 u v : ℝ) * (ψ₁ (u, 1) - ψ₁ (v, 1)) := by
      refine Finset.sum_congr rfl fun v _ => ?_
      dsimp only [G₁]
      rw [productCoupling_same_sheet]
    rw [h0_s0, zero_add, h0_s1] at h0
    rw [h1_s0, h1_s1] at h1
    have hsub_sum : ∑ v : ι, (g 1 u v : ℝ) * (δ u - δ v)
        = (∑ v : ι, (g 1 u v : ℝ) * (ψ₀ (u, 1) - ψ₀ (v, 1)))
          - (∑ v : ι, (g 1 u v : ℝ) * (ψ₁ (u, 1) - ψ₁ (v, 1))) := by
      rw [← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun v _ => ?_
      dsimp only [δ]; ring
    unfold screenedLaplacian
    rw [hsub_sum]
    dsimp only [δ, κ₁, R]
    split_ifs at h1 ⊢ <;> linarith
  have hR_pos : 0 < R k := by
    dsimp only [R]; rw [if_pos rfl]
    exact mul_pos (mul_pos hD hγ) (sub_pos.mpr hψ₁_portal)
  have hR_nn : ∀ u : ι, 0 ≤ R u := by
    intro u; dsimp only [R]
    split_ifs with h
    · exact le_of_lt (mul_pos (mul_pos hD hγ) (sub_pos.mpr hψ₁_portal))
    · exact le_rfl
  have hδ_nn : ∀ u : ι, 0 ≤ δ u :=
    m_matrix_nonneg_of_source_nonneg (g 1) (le_of_lt hD) κ₁ R δ (fun u => hκ (u, 1)) hR_nn hδ_sol
  have hδ_goal : 0 < δ goal :=
    strict_positivity_on_connected_component (g 1) (hg 1) hD κ₁ R δ (fun u => hκ (u, 1))
      hR_nn hδ_sol hR_pos hreach1
  obtain ⟨m, path, cross, hp0, hplast, hsteps, _, hcross⟩ := hnav.2.2.2.2
  refine ⟨hψ₀_zero, hψ₀_start, hC₀_zero, hψ₁_start, hψ₁_key0, hψ₁_portal, hC₁_pos, hC_jump,
    hmass_cons, fun u => by linarith [hδ_nn u], by linarith [hδ_goal],
    ⟨m, path, cross, hp0, hplast, hsteps, (hcross 0).1, (hcross 0).2⟩⟩

end PortalCarvingJump

/-! ============================================================================
    SECTION 4 — ABSTRACT SCALAR BURG FREE ENERGY ↔ COHERENCE CAPITAL ISOMORPHISM
                & SCALE-INVARIANT LOG-CAPITAL BALANCE
    ============================================================================ -/

section BurgFreeEnergyIsomorphism

/-- Abstract scalar Burg free energy `F_Burg(I_φ, α, V) = −I_φ − α * log V`
for real alignment `I_φ`, exponent `α : ℝ`, and positive scalar volume `V > 0`.
(Linked to `V = det S_T` for sequential rank-1 SPD covariance updates in Section 5.) -/
noncomputable def burgFreeEnergy (Iφ α V : ℝ) : ℝ :=
  -Iφ - α * Real.log V

/-- Multiplicative Coherence Capital dual to `burgFreeEnergy`:
`burgCapital(I_φ, α, V) = capital (exp I_φ) (V ^ α)`. -/
noncomputable def burgCapital (Iφ α V : ℝ) : ℝ :=
  Foundation.Rung0.capital (Real.exp Iφ) (V ^ α)

lemma burgCapital_eq_exp_neg_burgFreeEnergy (Iφ α : ℝ) {V : ℝ} (hV : 0 < V) :
    burgCapital Iφ α V = Real.exp (-burgFreeEnergy Iφ α V) := by
  unfold burgCapital burgFreeEnergy Foundation.Rung0.capital
  rw [Real.rpow_def_of_pos hV, ← Real.exp_add]
  congr 1
  ring

/-- **THEOREM 4 (ABSTRACT SCALAR BURG FREE ENERGY ↔ COHERENCE CAPITAL ISOMORPHISM & LOG-CAPITAL BALANCE).**
1. **(a) Exact order-reversing isomorphism & volume-collapse law (abstract scalars):**
   - For any `Iφ α : ℝ` and `V > 0`:
     `burgCapital Iφ α V = exp (−burgFreeEnergy Iφ α V)` and `0 < burgCapital Iφ α V`;
   - Exact order reversal (`≤` and `<`) for arbitrary `I₁, I₂, α₁, α₂ : ℝ` and `V₁, V₂ > 0`:
     `burgFreeEnergy I₂ α₂ V₂ ≤ burgFreeEnergy I₁ α₁ V₁ ↔ burgCapital I₁ α₁ V₁ ≤ burgCapital I₂ α₂ V₂`
     and `burgFreeEnergy I₂ α₂ V₂ < burgFreeEnergy I₁ α₁ V₁ ↔ burgCapital I₁ α₁ V₁ < burgCapital I₂ α₂ V₂`;
   - Volume collapse limit: for any fixed `Iφ` and `α > 0`,
     `∀ ε > 0, ∃ δ > 0, ∀ V, 0 < V → V < δ → burgCapital Iφ α V < ε`.
2. **(b) Scale-invariant log-capital production & stationary balance (`C = I · P^p`):**
   for differentiable positive scalar trajectories `I(t) > 0, P(t) > 0` (`HasDerivAt I I' t`,
   `HasDerivAt P P' t`) and any exponent `p : ℝ`:
   - Exact log-capital derivative:
     `HasDerivAt (fun s => Real.log (capital (I s) ((P s) ^ p))) (I' / I t + p * (P' / P t)) t`;
   - Exact stationary balance:
     `I' / I t + p * (P' / P t) = 0 ↔ I' * P t = -p * I t * P'`, and when `P' ≠ 0`,
     `I' / I t + p * (P' / P t) = 0 ↔ -I' / P' = p * (I t / P t)`;
   - Exact constant log-shift and derivative invariance under positive multiplicative rescaling
     `(I, P) ↦ (a * I, b * P)` (`a > 0, b > 0`). -/
theorem burg_logdet_free_energy_capital_isomorphism :
    (∀ (Iφ α V : ℝ), 0 < V →
      burgCapital Iφ α V = Real.exp (-burgFreeEnergy Iφ α V) ∧
      0 < burgCapital Iφ α V) ∧
    (∀ (I₁ I₂ α₁ α₂ V₁ V₂ : ℝ), 0 < V₁ → 0 < V₂ →
      (burgFreeEnergy I₂ α₂ V₂ ≤ burgFreeEnergy I₁ α₁ V₁ ↔
        burgCapital I₁ α₁ V₁ ≤ burgCapital I₂ α₂ V₂) ∧
      (burgFreeEnergy I₂ α₂ V₂ < burgFreeEnergy I₁ α₁ V₁ ↔
        burgCapital I₁ α₁ V₁ < burgCapital I₂ α₂ V₂)) ∧
    (∀ (Iφ α : ℝ), 0 < α → ∀ ε : ℝ, 0 < ε →
      ∃ δ : ℝ, 0 < δ ∧ ∀ V : ℝ, 0 < V → V < δ → burgCapital Iφ α V < ε) ∧
    (∀ (I P : ℝ → ℝ) (I' P' p t : ℝ),
      0 < I t → 0 < P t →
      HasDerivAt I I' t → HasDerivAt P P' t →
      HasDerivAt (fun s => Real.log (Foundation.Rung0.capital (I s) ((P s) ^ p)))
        (I' / I t + p * (P' / P t)) t ∧
      (I' / I t + p * (P' / P t) = 0 ↔ I' * P t = -p * I t * P') ∧
      (P' ≠ 0 → (I' / I t + p * (P' / P t) = 0 ↔ -I' / P' = p * (I t / P t))) ∧
      (∀ a b : ℝ, 0 < a → 0 < b →
        Real.log (Foundation.Rung0.capital (a * I t) ((b * P t) ^ p))
          = Real.log (Foundation.Rung0.capital (I t) ((P t) ^ p)) + (Real.log a + p * Real.log b) ∧
        HasDerivAt (fun s => Real.log (Foundation.Rung0.capital (a * I s) ((b * P s) ^ p)))
          (I' / I t + p * (P' / P t)) t)) := by
  have hlog_deriv : ∀ (I P : ℝ → ℝ) (I' P' p t : ℝ),
      0 < I t → 0 < P t →
      HasDerivAt I I' t → HasDerivAt P P' t →
      HasDerivAt (fun s => Real.log (Foundation.Rung0.capital (I s) ((P s) ^ p)))
        (I' / I t + p * (P' / P t)) t := by
    intro I P I' P' p t hIt hPt hI hP
    have hI_pos : ∀ᶠ s in nhds t, 0 < I s := hI.continuousAt.eventually (lt_mem_nhds hIt)
    have hP_pos : ∀ᶠ s in nhds t, 0 < P s := hP.continuousAt.eventually (lt_mem_nhds hPt)
    have heq : (fun s => Real.log (Foundation.Rung0.capital (I s) ((P s) ^ p)))
        =ᶠ[nhds t] (fun s => Real.log (I s) + p * Real.log (P s)) := by
      filter_upwards [hI_pos, hP_pos] with s hIs hPs
      unfold Foundation.Rung0.capital
      rw [Real.log_mul hIs.ne' (Real.rpow_pos_of_pos hPs p).ne', Real.log_rpow hPs]
    have hd : HasDerivAt (fun s => Real.log (I s) + p * Real.log (P s))
        (I' / I t + p * (P' / P t)) t :=
      (hI.log hIt.ne').add ((hP.log hPt.ne').const_mul p)
    exact hd.congr_of_eventuallyEq heq
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro Iφ α V hV
    rw [burgCapital_eq_exp_neg_burgFreeEnergy Iφ α hV]
    exact ⟨rfl, Real.exp_pos _⟩
  · intro I₁ I₂ α₁ α₂ V₁ V₂ hV₁ hV₂
    rw [burgCapital_eq_exp_neg_burgFreeEnergy I₁ α₁ hV₁,
      burgCapital_eq_exp_neg_burgFreeEnergy I₂ α₂ hV₂,
      Real.exp_le_exp, Real.exp_lt_exp]
    exact ⟨by constructor <;> intro h <;> linarith, by constructor <;> intro h <;> linarith⟩
  · intro Iφ α hα ε hε
    let c : ℝ := ε * Real.exp (-Iφ)
    have hc : 0 < c := mul_pos hε (Real.exp_pos _)
    let δ : ℝ := c ^ (1 / α)
    have hδ : 0 < δ := Real.rpow_pos_of_pos hc (1 / α)
    refine ⟨δ, hδ, fun V hV hVlt => ?_⟩
    have hpow : V ^ α < δ ^ α := Real.rpow_lt_rpow (le_of_lt hV) hVlt hα
    have hδα : δ ^ α = c := by
      dsimp only [δ]
      rw [← Real.rpow_mul (le_of_lt hc), one_div_mul_cancel hα.ne', Real.rpow_one]
    rw [hδα] at hpow
    unfold burgCapital Foundation.Rung0.capital
    calc Real.exp Iφ * V ^ α
        < Real.exp Iφ * c := mul_lt_mul_of_pos_left hpow (Real.exp_pos _)
      _ = ε := by
          dsimp only [c]
          rw [← mul_assoc, mul_comm (Real.exp Iφ) ε, mul_assoc, ← Real.exp_add, add_neg_cancel,
            Real.exp_zero, mul_one]
  · intro I P I' P' p t hIt hPt hI hP
    have hd := hlog_deriv I P I' P' p t hIt hPt hI hP
    have hstat : I' / I t + p * (P' / P t) = 0 ↔ I' * P t = -p * I t * P' := by
      constructor
      · intro h
        have hmul : (I' / I t + p * (P' / P t)) * (I t * P t) = 0 * (I t * P t) :=
          congrArg (fun x => x * (I t * P t)) h
        field_simp [hIt.ne', hPt.ne'] at hmul
        linarith
      · intro h
        field_simp [hIt.ne', hPt.ne']
        linarith
    have hratio : P' ≠ 0 → (I' / I t + p * (P' / P t) = 0 ↔ -I' / P' = p * (I t / P t)) := by
      intro hP'
      rw [hstat]
      constructor
      · intro h
        field_simp [hP', hPt.ne']
        linarith
      · intro h
        field_simp [hP', hPt.ne'] at h
        linarith
    have hscale : ∀ a b : ℝ, 0 < a → 0 < b →
        Real.log (Foundation.Rung0.capital (a * I t) ((b * P t) ^ p))
          = Real.log (Foundation.Rung0.capital (I t) ((P t) ^ p)) + (Real.log a + p * Real.log b) ∧
        HasDerivAt (fun s => Real.log (Foundation.Rung0.capital (a * I s) ((b * P s) ^ p)))
          (I' / I t + p * (P' / P t)) t := by
      intro a b ha hb
      refine ⟨?_, ?_⟩
      · unfold Foundation.Rung0.capital
        rw [Real.log_mul (mul_pos ha hIt).ne' (Real.rpow_pos_of_pos (mul_pos hb hPt) p).ne',
          Real.log_mul ha.ne' hIt.ne',
          Real.log_rpow (mul_pos hb hPt),
          Real.log_mul hb.ne' hPt.ne',
          Real.log_mul hIt.ne' (Real.rpow_pos_of_pos hPt p).ne',
          Real.log_rpow hPt]
        ring
      · have hd' := hlog_deriv (fun s => a * I s) (fun s => b * P s) (a * I') (b * P') p t
          (mul_pos ha hIt) (mul_pos hb hPt) (hI.const_mul a) (hP.const_mul b)
        convert hd' using 1
        field_simp [ha.ne', hb.ne', hIt.ne', hPt.ne']
    exact ⟨hd, hstat, hratio, hscale⟩

end BurgFreeEnergyIsomorphism

/-! ============================================================================
    SECTION 5 — MATRIX DETERMINANT LEMMA LOG-DET INFORMATION GAIN,
                BURG-CAPITAL BRIDGE & THERMODYNAMIC LEDGER
    ============================================================================ -/

section ShermanMorrisonThermodynamicLedger

/-- Rank-1 log-det novelty / information-gain functional:
`smInfoGain q = log (1 + q)` for quadratic innovation `q = zᵀ S⁻¹ z ≥ 0`. -/
noncomputable def smInfoGain (q : ℝ) : ℝ :=
  Real.log (1 + q)

/-- Sequential rank-1 covariance/precision update:
`S₀`, `S_{t+1} = S_t + z_t z_tᵀ`. -/
def rankOneCovStep {n : ℕ} (S₀ : Matrix (Fin n) (Fin n) ℝ) (z : ℕ → Fin n → ℝ) :
    ℕ → Matrix (Fin n) (Fin n) ℝ
  | 0 => S₀
  | t + 1 => rankOneCovStep S₀ z t + Matrix.vecMulVec (z t) (z t)

/-- Instantaneous quadratic innovation `q_t = z_tᵀ S_t⁻¹ z_t` along `rankOneCovStep`. -/
noncomputable def rankOneInnovation {n : ℕ} (S₀ : Matrix (Fin n) (Fin n) ℝ)
    (z : ℕ → Fin n → ℝ) (t : ℕ) : ℝ :=
  dotProduct (z t) ((rankOneCovStep S₀ z t)⁻¹.mulVec (z t))

/-- General real rank-1 **Matrix Determinant Lemma**:
`det (S + u vᵀ) = det S * (1 + vᵀ S⁻¹ u)` for any invertible `S : Matrix (Fin n) (Fin n) ℝ`. -/
theorem matrix_det_add_vecMulVec {n : ℕ} (S : Matrix (Fin n) (Fin n) ℝ) (hS : S.det ≠ 0)
    (u v : Fin n → ℝ) :
    (S + Matrix.vecMulVec u v).det = S.det * (1 + dotProduct v (S⁻¹.mulVec u)) := by
  let w : Fin n → ℝ := S⁻¹.mulVec u
  have hSw : S.mulVec w = u := by
    dsimp only [w]
    rw [Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv S (isUnit_iff_ne_zero.mpr hS), Matrix.one_mulVec]
  have hfact : S + Matrix.vecMulVec u v = S * (1 + Matrix.vecMulVec w v) := by
    rw [Matrix.mul_add, Matrix.mul_one]
    congr 1
    ext i j
    simp only [Matrix.mul_apply, Matrix.vecMulVec_apply]
    have hrow : ∑ k : Fin n, S i k * (w k * v j) = (∑ k : Fin n, S i k * w k) * v j := by
      rw [Finset.sum_mul]
      exact Finset.sum_congr rfl fun k _ => by ring
    rw [hrow]
    have hi : ∑ k : Fin n, S i k * w k = u i := congrFun hSw i
    rw [hi]
  rw [hfact, Matrix.det_mul]
  congr 1
  let A : Matrix (Fin n) (Fin 1) ℝ := fun i _ => w i
  let B : Matrix (Fin 1) (Fin n) ℝ := fun _ j => v j
  have hAB : A * B = Matrix.vecMulVec w v := by
    ext i j
    simp [A, B, Matrix.mul_apply, Matrix.vecMulVec_apply]
  have hBA : (1 + B * A : Matrix (Fin 1) (Fin 1) ℝ) 0 0 = 1 + dotProduct v w := by
    simp [A, B, Matrix.mul_apply, dotProduct]
  rw [← hAB, Matrix.det_one_add_mul_comm A B, Matrix.det_fin_one, hBA]

lemma rankOneCovStep_posDef {n : ℕ} {S₀ : Matrix (Fin n) (Fin n) ℝ} (hS₀ : S₀.PosDef)
    (z : ℕ → Fin n → ℝ) (t : ℕ) :
    (rankOneCovStep S₀ z t).PosDef := by
  induction t with
  | zero => exact hS₀
  | succ t ih =>
    unfold rankOneCovStep
    have hpsd : (Matrix.vecMulVec (z t) (z t)).PosSemidef := by
      simpa using Matrix.posSemidef_vecMulVec_self_star (z t)
    exact ih.add_posSemidef hpsd

lemma rankOneInnovation_nonneg_and_zero_iff {n : ℕ} {S₀ : Matrix (Fin n) (Fin n) ℝ}
    (hS₀ : S₀.PosDef) (z : ℕ → Fin n → ℝ) (t : ℕ) :
    0 ≤ rankOneInnovation S₀ z t ∧ (rankOneInnovation S₀ z t = 0 ↔ z t = 0) := by
  have hinv : (rankOneCovStep S₀ z t)⁻¹.PosDef := (rankOneCovStep_posDef hS₀ z t).inv
  have hpos_ne : ∀ x : Fin n → ℝ, x ≠ 0 → 0 < dotProduct x ((rankOneCovStep S₀ z t)⁻¹.mulVec x) := by
    intro x hx
    have h := (Matrix.posDef_iff_dotProduct_mulVec.mp hinv).2 hx
    simpa using h
  by_cases hz : z t = 0
  · unfold rankOneInnovation
    rw [hz]
    simp
  · have hpos := hpos_ne (z t) hz
    exact ⟨le_of_lt hpos, ⟨fun h0 => absurd h0 hpos.ne', fun h0 => absurd h0 hz⟩⟩

/-- **THEOREM 5 (MATRIX DETERMINANT LEMMA LOG-DET INFORMATION GAIN, BURG-CAPITAL BRIDGE & THERMODYNAMIC LEDGER).**
For the rank-1 log-det novelty functional `smInfoGain q := Real.log (1 + q)`:
1. **(a) Nonnegativity & strict novelty criterion:** for every `q ≥ 0`,
   `0 ≤ smInfoGain q`, `smInfoGain q = 0 ↔ q = 0`, `0 < smInfoGain q ↔ 0 < q`, and
   `smInfoGain q ≤ q`;
2. **(b1) Exact finite telescoping:** for every finite sequence `q : Fin T → ℝ` (`∀ t, 0 ≤ q t`),
   `0 < ∏ t : Fin T, (1 + q t)` and `∑ t : Fin T, smInfoGain (q t) = Real.log (∏ t : Fin T, (1 + q t))`;
3. **(b2) Arbitrary-dimension SPD Matrix Determinant Lemma telescoping & Burg-Capital bridge:**
   for ANY SPD `S₀ : Matrix (Fin n) (Fin n) ℝ` (`S₀.PosDef`) and arrival stream `z : ℕ → Fin n → ℝ`
   updating `S_{t+1} = S_t + z_t z_tᵀ` with quadratic innovation `q_t = z_tᵀ S_t⁻¹ z_t`:
   - every `S_t` remains `PosDef` with `0 < det S_t`, `0 ≤ q_t`, `q_t = 0 ↔ z t = 0`,
     `det S_{t+1} = det S_t * (1 + q_t)`, and `log (det S_{t+1}) − log (det S_t) = smInfoGain q_t`;
   - across any horizon `T : ℕ`, `det S_T = det S₀ * ∏ t : Fin T, (1 + q_t)` and
     `log (det S_T) − log (det S₀) = ∑ t : Fin T, smInfoGain q_t = log (∏ t : Fin T, (1 + q_t))`;
   - **Exact bridge to Section 4's `burgFreeEnergy` & `burgCapital` (`V = det S_T`):**
     for every `Iφ α : ℝ`,
     `burgFreeEnergy Iφ α (det S_T) = burgFreeEnergy Iφ α (det S₀) − α * ∑ t : Fin T, smInfoGain q_t`
     and `burgCapital Iφ α (det S_T) = burgCapital Iφ α (det S₀) * (∏ t : Fin T, (1 + q_t)) ^ α`;
4. **(c) Direct instantiation of `CoherenceCapitalThermodynamics` on the ACTUAL SPD matrix stream**
   setting `I_T := Real.log (rankOneCovStep S₀ z T).det − Real.log S₀.det` (explicit modeling choice;
   for Gaussian covariance updates, Shannon mutual information is `(1 / 2) log(1 + q)`):
   - **Closed, unpowered, zero-arrival obstruction:** when `workInput = 0` and `∀ t : Fin T, z t = 0`,
     `I_T = 0` and calibrated capital cannot increase (`capitalChange ≤ 0`);
   - **Open-system geometric novelty budget law:** under `IsCapitalNegentropyConversion` and
     `IsOpenSystemResourceLedger beta workInput I_T negentropyChange`,
     `scale * capitalChange ≤ beta * workInput + ∑ t : Fin T, smInfoGain q_t` and
     `0 ≤ generalizedCapitalEntropyProduction scale beta workInput I_T capitalChange`;
   - **Explicit joint-satisfiability witness under nonzero innovation or positive work:**
     whenever `0 < scale` and either `(0 ≤ beta * workInput ∧ ∃ t : Fin T, z t ≠ 0)` or
     `0 < beta * workInput`, we have `0 < suppliedResource beta workInput I_T` and an explicit
     `ΔC > 0, ΔN` jointly satisfying `IsCapitalNegentropyConversion scale ΔC ΔN` and
     `IsOpenSystemResourceLedger beta workInput I_T ΔN`. -/
theorem sherman_morrison_info_gain_thermodynamic_ledger :
    (∀ q : ℝ, 0 ≤ q →
      0 ≤ smInfoGain q ∧
      (smInfoGain q = 0 ↔ q = 0) ∧
      (0 < smInfoGain q ↔ 0 < q) ∧
      smInfoGain q ≤ q) ∧
    (∀ (T : ℕ) (q : Fin T → ℝ), (∀ t : Fin T, 0 ≤ q t) →
      0 < ∏ t : Fin T, (1 + q t) ∧
      ∑ t : Fin T, smInfoGain (q t) = Real.log (∏ t : Fin T, (1 + q t))) ∧
    (∀ (n T : ℕ) (S₀ : Matrix (Fin n) (Fin n) ℝ) (z : ℕ → Fin n → ℝ), S₀.PosDef →
      let I_T := Real.log (rankOneCovStep S₀ z T).det - Real.log S₀.det
      (∀ t : ℕ,
        (rankOneCovStep S₀ z t).PosDef ∧
        0 < (rankOneCovStep S₀ z t).det ∧
        0 ≤ rankOneInnovation S₀ z t ∧
        (rankOneInnovation S₀ z t = 0 ↔ z t = 0) ∧
        (rankOneCovStep S₀ z (t + 1)).det
          = (rankOneCovStep S₀ z t).det * (1 + rankOneInnovation S₀ z t) ∧
        Real.log (rankOneCovStep S₀ z (t + 1)).det - Real.log (rankOneCovStep S₀ z t).det
          = smInfoGain (rankOneInnovation S₀ z t)) ∧
      (rankOneCovStep S₀ z T).det
        = S₀.det * ∏ t : Fin T, (1 + rankOneInnovation S₀ z t.1) ∧
      I_T = ∑ t : Fin T, smInfoGain (rankOneInnovation S₀ z t.1) ∧
      I_T = Real.log (∏ t : Fin T, (1 + rankOneInnovation S₀ z t.1)) ∧
      (∀ Iφ α : ℝ,
        burgFreeEnergy Iφ α (rankOneCovStep S₀ z T).det
          = burgFreeEnergy Iφ α S₀.det - α * ∑ t : Fin T, smInfoGain (rankOneInnovation S₀ z t.1) ∧
        burgCapital Iφ α (rankOneCovStep S₀ z T).det
          = burgCapital Iφ α S₀.det * (∏ t : Fin T, (1 + rankOneInnovation S₀ z t.1)) ^ α) ∧
      ((∀ t : Fin T, z t.1 = 0) →
        I_T = 0 ∧
        ∀ (beta scale capitalChange negentropyChange : ℝ),
          IsCapitalNegentropyConversion scale capitalChange negentropyChange →
          IsOpenSystemResourceLedger beta 0 I_T negentropyChange →
          capitalChange ≤ 0) ∧
      (∀ (beta workInput scale capitalChange negentropyChange : ℝ),
        IsCapitalNegentropyConversion scale capitalChange negentropyChange →
        IsOpenSystemResourceLedger beta workInput I_T negentropyChange →
        scale * capitalChange ≤ beta * workInput + ∑ t : Fin T, smInfoGain (rankOneInnovation S₀ z t.1) ∧
        0 ≤ generalizedCapitalEntropyProduction scale beta workInput I_T capitalChange) ∧
      (∀ (beta workInput scale : ℝ), 0 < scale →
        ((0 ≤ beta * workInput ∧ ∃ t : Fin T, z t.1 ≠ 0) ∨ 0 < beta * workInput) →
        0 < suppliedResource beta workInput I_T ∧
        ∃ ΔC ΔN : ℝ,
          0 < ΔC ∧
          IsCapitalNegentropyConversion scale ΔC ΔN ∧
          IsOpenSystemResourceLedger beta workInput I_T ΔN)) := by
  have hbasic : ∀ q : ℝ, 0 ≤ q →
      0 ≤ smInfoGain q ∧
      (smInfoGain q = 0 ↔ q = 0) ∧
      (0 < smInfoGain q ↔ 0 < q) ∧
      smInfoGain q ≤ q := by
    intro q hq
    have h1q : 0 < 1 + q := by linarith
    have hnn : 0 ≤ smInfoGain q := Real.log_nonneg (by linarith)
    have hzero : smInfoGain q = 0 ↔ q = 0 := by
      unfold smInfoGain
      rw [Real.log_eq_zero]
      constructor
      · rintro (h | h | h) <;> linarith
      · intro h; right; left; linarith
    have hpos : 0 < smInfoGain q ↔ 0 < q := by
      unfold smInfoGain
      rw [Real.log_pos_iff (le_of_lt h1q)]
      constructor <;> intro h <;> linarith
    have hle : smInfoGain q ≤ q := by
      unfold smInfoGain
      have := Real.log_le_sub_one_of_pos h1q
      linarith
    exact ⟨hnn, hzero, hpos, hle⟩
  have htel : ∀ (T : ℕ) (q : Fin T → ℝ), (∀ t : Fin T, 0 ≤ q t) →
      0 < ∏ t : Fin T, (1 + q t) ∧
      ∑ t : Fin T, smInfoGain (q t) = Real.log (∏ t : Fin T, (1 + q t)) := by
    intro T q hq
    have hpos_each : ∀ t ∈ (Finset.univ : Finset (Fin T)), 0 < 1 + q t := fun t _ => by linarith [hq t]
    have hne_each : ∀ t ∈ (Finset.univ : Finset (Fin T)), 1 + q t ≠ 0 := fun t ht => (hpos_each t ht).ne'
    exact ⟨Finset.prod_pos hpos_each, (Real.log_prod hne_each).symm⟩
  refine ⟨hbasic, htel, ?_⟩
  intro n T S₀ z hS₀
  dsimp only
  set I_T := Real.log (rankOneCovStep S₀ z T).det - Real.log S₀.det
  have hstep : ∀ t : ℕ,
      (rankOneCovStep S₀ z t).PosDef ∧
      0 < (rankOneCovStep S₀ z t).det ∧
      0 ≤ rankOneInnovation S₀ z t ∧
      (rankOneInnovation S₀ z t = 0 ↔ z t = 0) ∧
      (rankOneCovStep S₀ z (t + 1)).det
        = (rankOneCovStep S₀ z t).det * (1 + rankOneInnovation S₀ z t) ∧
      Real.log (rankOneCovStep S₀ z (t + 1)).det - Real.log (rankOneCovStep S₀ z t).det
        = smInfoGain (rankOneInnovation S₀ z t) := by
    intro t
    have hpd : (rankOneCovStep S₀ z t).PosDef := rankOneCovStep_posDef hS₀ z t
    have hdet : 0 < (rankOneCovStep S₀ z t).det := hpd.det_pos
    obtain ⟨hq_nn, hq_zero⟩ := rankOneInnovation_nonneg_and_zero_iff hS₀ z t
    have hdet_next : (rankOneCovStep S₀ z (t + 1)).det
        = (rankOneCovStep S₀ z t).det * (1 + rankOneInnovation S₀ z t) := by
      change (rankOneCovStep S₀ z t + Matrix.vecMulVec (z t) (z t)).det =
        (rankOneCovStep S₀ z t).det * (1 + dotProduct (z t) ((rankOneCovStep S₀ z t)⁻¹.mulVec (z t)))
      exact matrix_det_add_vecMulVec (rankOneCovStep S₀ z t) hdet.ne' (z t) (z t)
    have hlog_next : Real.log (rankOneCovStep S₀ z (t + 1)).det
          - Real.log (rankOneCovStep S₀ z t).det
        = smInfoGain (rankOneInnovation S₀ z t) := by
      rw [hdet_next, Real.log_mul hdet.ne' (by linarith : 1 + rankOneInnovation S₀ z t ≠ 0)]
      unfold smInfoGain
      ring
    exact ⟨hpd, hdet, hq_nn, hq_zero, hdet_next, hlog_next⟩
  have hdet_prod : ∀ k : ℕ,
      (rankOneCovStep S₀ z k).det
        = S₀.det * ∏ t : Fin k, (1 + rankOneInnovation S₀ z t.1) := by
    intro k
    induction k with
    | zero => simp [rankOneCovStep]
    | succ k ih =>
      rw [(hstep k).2.2.2.2.1, ih, Fin.prod_univ_castSucc]
      simp only [Fin.val_castSucc, Fin.val_last]
      ring
  have hdet_T := hdet_prod T
  have hT := htel T (fun t : Fin T => rankOneInnovation S₀ z t.1) (fun t => (hstep t.1).2.2.1)
  have hIT_sum : I_T = ∑ t : Fin T, smInfoGain (rankOneInnovation S₀ z t.1) := by
    dsimp only [I_T]
    rw [hdet_T, Real.log_mul hS₀.det_pos.ne' hT.1.ne', ← hT.2]
    ring
  have hIT_logprod : I_T = Real.log (∏ t : Fin T, (1 + rankOneInnovation S₀ z t.1)) := by
    rw [hIT_sum, hT.2]
  have hIT_nn : 0 ≤ I_T := by
    rw [hIT_sum]
    exact Finset.sum_nonneg fun t _ => (hbasic _ (hstep t.1).2.2.1).1
  have hburg : ∀ Iφ α : ℝ,
      burgFreeEnergy Iφ α (rankOneCovStep S₀ z T).det
        = burgFreeEnergy Iφ α S₀.det - α * ∑ t : Fin T, smInfoGain (rankOneInnovation S₀ z t.1) ∧
      burgCapital Iφ α (rankOneCovStep S₀ z T).det
        = burgCapital Iφ α S₀.det * (∏ t : Fin T, (1 + rankOneInnovation S₀ z t.1)) ^ α := by
    intro Iφ α
    constructor
    · unfold burgFreeEnergy
      have hlog_eq : Real.log (rankOneCovStep S₀ z T).det
          = Real.log S₀.det + ∑ t : Fin T, smInfoGain (rankOneInnovation S₀ z t.1) := by
        linarith [hIT_sum]
      rw [hlog_eq]
      ring
    · unfold burgCapital Foundation.Rung0.capital
      rw [hdet_T, Real.mul_rpow (le_of_lt hS₀.det_pos) (le_of_lt hT.1)]
      ring
  have hzero_block : (∀ t : Fin T, z t.1 = 0) →
      I_T = 0 ∧
      ∀ (beta scale capitalChange negentropyChange : ℝ),
        IsCapitalNegentropyConversion scale capitalChange negentropyChange →
        IsOpenSystemResourceLedger beta 0 I_T negentropyChange →
        capitalChange ≤ 0 := by
    intro hz0
    have hIT0 : I_T = 0 := by
      rw [hIT_sum]
      refine Finset.sum_eq_zero fun t _ => ?_
      have hq0 : rankOneInnovation S₀ z t.1 = 0 := (hstep t.1).2.2.2.1.mpr (hz0 t)
      exact (hbasic _ (hstep t.1).2.2.1).2.1.mpr hq0
    refine ⟨hIT0, fun beta scale capitalChange negentropyChange hconv hled => ?_⟩
    have hled0 : IsOpenSystemResourceLedger 0 0 0 negentropyChange := by
      unfold IsOpenSystemResourceLedger thermodynamicWaste suppliedResource at hled ⊢
      rw [hIT0] at hled
      linarith
    exact noInput_capitalChange_nonpositive hconv hled0
  have hbudget : ∀ (beta workInput scale capitalChange negentropyChange : ℝ),
      IsCapitalNegentropyConversion scale capitalChange negentropyChange →
      IsOpenSystemResourceLedger beta workInput I_T negentropyChange →
      scale * capitalChange ≤ beta * workInput + ∑ t : Fin T, smInfoGain (rankOneInnovation S₀ z t.1) ∧
      0 ≤ generalizedCapitalEntropyProduction scale beta workInput I_T capitalChange := by
    intro beta workInput scale capitalChange negentropyChange hconv hled
    have hle := scaledCapitalChange_le_suppliedResource hconv hled
    unfold suppliedResource at hle
    rw [hIT_sum] at hle
    exact ⟨hle, generalizedCapitalEntropyProduction_nonnegative hconv hled⟩
  have hfund : ∀ (beta workInput scale : ℝ), 0 < scale →
      ((0 ≤ beta * workInput ∧ ∃ t : Fin T, z t.1 ≠ 0) ∨ 0 < beta * workInput) →
      0 < suppliedResource beta workInput I_T ∧
      ∃ ΔC ΔN : ℝ,
        0 < ΔC ∧
        IsCapitalNegentropyConversion scale ΔC ΔN ∧
        IsOpenSystemResourceLedger beta workInput I_T ΔN := by
    intro beta workInput scale hscale hpos
    have hres_pos : 0 < suppliedResource beta workInput I_T := by
      unfold suppliedResource
      rcases hpos with ⟨hW, ⟨t₀, ht₀⟩⟩ | hW
      · have hq_pos : 0 < rankOneInnovation S₀ z t₀.1 := by
          have hnn := (hstep t₀.1).2.2.1
          have hne : rankOneInnovation S₀ z t₀.1 ≠ 0 := fun h0 =>
            ht₀ ((hstep t₀.1).2.2.2.1.mp h0)
          exact lt_of_le_of_ne hnn hne.symm
        have hsm_pos : 0 < smInfoGain (rankOneInnovation S₀ z t₀.1) :=
          (hbasic _ (le_of_lt hq_pos)).2.2.1.mpr hq_pos
        have hIT_pos : 0 < I_T := by
          rw [hIT_sum]
          have hlt := Finset.sum_lt_sum (s := Finset.univ)
            (f := fun _ : Fin T => (0 : ℝ))
            (g := fun t : Fin T => smInfoGain (rankOneInnovation S₀ z t.1))
            (fun t _ => (hbasic _ (hstep t.1).2.2.1).1)
            ⟨t₀, Finset.mem_univ t₀, hsm_pos⟩
          simpa using hlt
        linarith
      · linarith
    let ΔN : ℝ := suppliedResource beta workInput I_T
    let ΔC : ℝ := ΔN / scale
    refine ⟨hres_pos, ΔC, ΔN, div_pos hres_pos hscale, ?_, ?_⟩
    · refine ⟨hscale, ?_⟩
      dsimp only [ΔC]
      rw [mul_div_cancel₀ _ hscale.ne']
    · unfold IsOpenSystemResourceLedger thermodynamicWaste
      dsimp only [ΔN]
      linarith
  exact ⟨hstep, hdet_T, hIT_sum, hIT_logprod, hburg, hzero_block, hbudget, hfund⟩

end ShermanMorrisonThermodynamicLedger

/-! ============================================================================
    SECTION 6 — SHARED-POOL SPHERE CAPITAL COMPETITION VS. ISOLATED BANK SPHERES
                (ROOTED ON `BudgetRule` & SPINE `clrDrift`)
    ============================================================================ -/

section SharedPoolCapitalCompetition

/-- Squared coupling norm (`L²` budget) of a finite real coupling bank `C : ι → ℝ`. -/
def bankSqCapital {ι : Type*} [Fintype ι] (C : ι → ℝ) : ℝ :=
  ∑ e : ι, C e ^ 2

/-- Coupling-gradient alignment inner product `⟨C, g⟩ = ∑ e, g e * C e`. -/
def bankGainAlign {ι : Type*} [Fintype ι] (g C : ι → ℝ) : ℝ :=
  ∑ e : ι, g e * C e

lemma bankSqCapital_sum_elim {n₁ n₂ : ℕ} (C₁ : Fin n₁ → ℝ) (C₂ : Fin n₂ → ℝ) :
    (∑ x : Fin n₁ ⊕ Fin n₂, Sum.elim C₁ C₂ x ^ 2)
      = bankSqCapital C₁ + bankSqCapital C₂ := by
  rw [Fintype.sum_sum_type]
  rfl

lemma bankGainAlign_sum_elim_zero {n₁ n₂ : ℕ} (g₁ C₁ : Fin n₁ → ℝ) (C₂ : Fin n₂ → ℝ) :
    (∑ x : Fin n₁ ⊕ Fin n₂, Sum.elim g₁ (fun _ : Fin n₂ => (0 : ℝ)) x * Sum.elim C₁ C₂ x)
      = bankGainAlign g₁ C₁ := by
  rw [Fintype.sum_sum_type]
  simp [bankGainAlign]

/-- **THEOREM 6 (SHARED-POOL SPHERE CAPITAL COMPETITION VS. ISOLATED PER-BANK CONSERVATION — ROOTED ON `BudgetRule` & `clrDrift`).**
Compare two finite real coupling banks `C₁ : ℝ → Fin n₁ → ℝ` and `C₂ : ℝ → Fin n₂ → ℝ`
(`‖C₁ t‖² > 0`, `‖C₂ t‖² > 0`) at learning rate `η > 0`, with obsolete Bank 2 receiving zero gain:
1. **(a) Obstruction under isolated per-bank `BudgetRule` spheres:**
   For ANY Bank-1 gain `g₁ : Fin n₁ → ℝ`, under separate per-bank `BudgetRule.sqDrift g₁ (C₁ t)`
   and `BudgetRule.sqDrift 0 (C₂ t)`:
   - Bank 2 has `sqPrice 0 (C₂ t) = 0` and identically zero drift `∀ e, sqDrift 0 (C₂ t) e = 0`;
   - `HasDerivAt (fun s => bankSqCapital (C₁ s)) 0 t` AND
     `HasDerivAt (fun s => bankSqCapital (C₂ s)) 0 t` — **exact zero reallocation**.
2. **(b) Resolution under ONE shared global `BudgetRule` sphere `‖C₁‖² + ‖C₂‖² = const`:**
   For ANY active Bank-1 gain `g₁ : Fin n₁ → ℝ` with `0 < bankGainAlign g₁ (C₁ t)`, combining both
   banks on `Fin n₁ ⊕ Fin n₂` (`K s := Sum.elim (C₁ s) (C₂ s)`, `g := Sum.elim g₁ (fun _ => 0)`):
   - The single shared multiplier is `λ = ⟨C₁ t, g₁⟩ / (2 * (‖C₁ t‖² + ‖C₂ t‖²)) > 0`;
   - Total squared norm is conserved: `HasDerivAt (fun s => bankSqCapital (C₁ s) + bankSqCapital (C₂ s)) 0 t`;
   - Letting `rate := 2 * η * ⟨C₁ t, g₁⟩ * ‖C₂ t‖² / (‖C₁ t‖² + ‖C₂ t‖²) > 0`,
     obsolete Bank 2 is strictly drained (`HasDerivAt (fun s => bankSqCapital (C₂ s)) (-rate) t`),
     and active Bank 1 strictly grows by the exact matching amount
     (`HasDerivAt (fun s => bankSqCapital (C₁ s)) rate t`).
3. **(c) Spine bulk CLR specialization (`BudgetRule.sqDrift_eq_clrDrift` / `Foundation.Rung0.clrDrift`):**
   For any alignment `c₁ : Fin n₁ → ℝ` on Bank 1 and zero alignment on obsolete Bank 2 with
   strictly positive CLR alignment `0 < align_clr := ∑ e, c₁ e * Bessel.R0 (C₁ t e) * C₁ t e`:
   - The emergent shared price `lam_clr = sqPrice g_clr (K t)` satisfies `0 < lam_clr` and
     `0 < 1 / lam_clr` (strictly positive effective `r = 1 / lam_clr`, never dividing by zero);
   - Every bond `x : Fin n₁ ⊕ Fin n₂` obeys the exact spine bulk CLR form
     `sqDrift g_clr (K t) x = Foundation.Rung0.clrDrift 1 (1 / lam_clr) (c_all x) (K t x)`;
   - On obsolete Bank 2, `clrDrift 1 (1 / lam_clr) 0 (C₂ t e) = −2 * lam_clr * C₂ t e`;
   - Along the shared-sphere spine CLR flow `η * clrDrift 1 (1 / lam_clr)`, total squared norm is
     conserved, obsolete Bank 2 drains at `−rate_clr < 0`, and active Bank 1 grows at `+rate_clr > 0`. -/
theorem shared_pool_capital_competition_vs_isolated_bank_clip {n₁ n₂ : ℕ}
    (C₁ : ℝ → Fin n₁ → ℝ) (C₂ : ℝ → Fin n₂ → ℝ) (η t : ℝ)
    (hη : 0 < η)
    (hC₁ : 0 < bankSqCapital (C₁ t)) (hC₂ : 0 < bankSqCapital (C₂ t)) :
    let K : ℝ → Fin n₁ ⊕ Fin n₂ → ℝ := fun s => Sum.elim (C₁ s) (C₂ s)
    -- (a) Isolated per-bank spheres: zero drift on Bank 2 and exact zero reallocation
    (BudgetRule.sqPrice (0 : Fin n₂ → ℝ) (C₂ t) = 0 ∧
      (∀ e : Fin n₂, BudgetRule.sqDrift (0 : Fin n₂ → ℝ) (C₂ t) e = 0) ∧
      (∀ g₁ : Fin n₁ → ℝ,
        (∀ e : Fin n₁, HasDerivAt (fun s => C₁ s e) (η * BudgetRule.sqDrift g₁ (C₁ t) e) t) →
        (∀ e : Fin n₂, HasDerivAt (fun s => C₂ s e) (η * BudgetRule.sqDrift (0 : Fin n₂ → ℝ) (C₂ t) e) t) →
        HasDerivAt (fun s => bankSqCapital (C₁ s)) 0 t ∧
        HasDerivAt (fun s => bankSqCapital (C₂ s)) 0 t)) ∧
    -- (b) Shared global BudgetRule sphere: conserved total, strict drain of Bank 2, matching growth of Bank 1
    (∀ g₁ : Fin n₁ → ℝ, 0 < bankGainAlign g₁ (C₁ t) →
      let g : Fin n₁ ⊕ Fin n₂ → ℝ := Sum.elim g₁ (fun _ => 0)
      let rate := 2 * η * bankGainAlign g₁ (C₁ t) * bankSqCapital (C₂ t) /
        (bankSqCapital (C₁ t) + bankSqCapital (C₂ t))
      BudgetRule.sqPrice g (K t) =
        bankGainAlign g₁ (C₁ t) / (2 * (bankSqCapital (C₁ t) + bankSqCapital (C₂ t))) ∧
      0 < BudgetRule.sqPrice g (K t) ∧
      0 < rate ∧
      ((∀ e : Fin n₁, HasDerivAt (fun s => C₁ s e) (η * BudgetRule.sqDrift g (K t) (Sum.inl e)) t) →
       (∀ e : Fin n₂, HasDerivAt (fun s => C₂ s e) (η * BudgetRule.sqDrift g (K t) (Sum.inr e)) t) →
        HasDerivAt (fun s => bankSqCapital (C₁ s) + bankSqCapital (C₂ s)) 0 t ∧
        HasDerivAt (fun s => bankSqCapital (C₂ s)) (-rate) t ∧
        HasDerivAt (fun s => bankSqCapital (C₁ s)) rate t)) ∧
    -- (c) Spine bulk CLR specialization (guarded by 0 < align_clr so lam_clr > 0 and 1/lam_clr > 0)
    (∀ c₁ : Fin n₁ → ℝ,
      let c_all : Fin n₁ ⊕ Fin n₂ → ℝ := Sum.elim c₁ (fun _ => 0)
      let g_clr : Fin n₁ ⊕ Fin n₂ → ℝ := fun x => c_all x * Bessel.R0 (K t x)
      let lam_clr := BudgetRule.sqPrice g_clr (K t)
      let align_clr := bankGainAlign (fun e => c₁ e * Bessel.R0 (C₁ t e)) (C₁ t)
      let rate_clr := 2 * η * align_clr * bankSqCapital (C₂ t) /
        (bankSqCapital (C₁ t) + bankSqCapital (C₂ t))
      0 < align_clr →
      0 < lam_clr ∧
      0 < 1 / lam_clr ∧
      0 < rate_clr ∧
      (∀ x : Fin n₁ ⊕ Fin n₂,
        BudgetRule.sqDrift g_clr (K t) x =
          Foundation.Rung0.clrDrift 1 (1 / lam_clr) (c_all x) (K t x)) ∧
      (∀ e : Fin n₂,
        Foundation.Rung0.clrDrift 1 (1 / lam_clr) 0 (C₂ t e) = -2 * lam_clr * C₂ t e) ∧
      ((∀ e : Fin n₁, HasDerivAt (fun s => C₁ s e)
          (η * Foundation.Rung0.clrDrift 1 (1 / lam_clr) (c₁ e) (C₁ t e)) t) →
       (∀ e : Fin n₂, HasDerivAt (fun s => C₂ s e)
          (η * Foundation.Rung0.clrDrift 1 (1 / lam_clr) 0 (C₂ t e)) t) →
        HasDerivAt (fun s => bankSqCapital (C₁ s) + bankSqCapital (C₂ s)) 0 t ∧
        HasDerivAt (fun s => bankSqCapital (C₂ s)) (-rate_clr) t ∧
        HasDerivAt (fun s => bankSqCapital (C₁ s)) rate_clr t)) := by
  dsimp only
  have hshared_core : ∀ (h₁ : Fin n₁ → ℝ), 0 < bankGainAlign h₁ (C₁ t) →
      let K : ℝ → Fin n₁ ⊕ Fin n₂ → ℝ := fun s => Sum.elim (C₁ s) (C₂ s)
      let gh : Fin n₁ ⊕ Fin n₂ → ℝ := Sum.elim h₁ (fun _ => 0)
      let r := 2 * η * bankGainAlign h₁ (C₁ t) * bankSqCapital (C₂ t) /
        (bankSqCapital (C₁ t) + bankSqCapital (C₂ t))
      BudgetRule.sqPrice gh (K t) =
        bankGainAlign h₁ (C₁ t) / (2 * (bankSqCapital (C₁ t) + bankSqCapital (C₂ t))) ∧
      0 < BudgetRule.sqPrice gh (K t) ∧
      0 < r ∧
      ((∀ e : Fin n₁, HasDerivAt (fun s => C₁ s e) (η * BudgetRule.sqDrift gh (K t) (Sum.inl e)) t) →
       (∀ e : Fin n₂, HasDerivAt (fun s => C₂ s e) (η * BudgetRule.sqDrift gh (K t) (Sum.inr e)) t) →
        HasDerivAt (fun s => bankSqCapital (C₁ s) + bankSqCapital (C₂ s)) 0 t ∧
        HasDerivAt (fun s => bankSqCapital (C₂ s)) (-r) t ∧
        HasDerivAt (fun s => bankSqCapital (C₁ s)) r t) := by
    intro h₁ hh₁
    dsimp only
    let K : ℝ → Fin n₁ ⊕ Fin n₂ → ℝ := fun s => Sum.elim (C₁ s) (C₂ s)
    let gh : Fin n₁ ⊕ Fin n₂ → ℝ := Sum.elim h₁ (fun _ => 0)
    have htot_pos : 0 < bankSqCapital (C₁ t) + bankSqCapital (C₂ t) := add_pos hC₁ hC₂
    have hprice : BudgetRule.sqPrice gh (K t)
        = bankGainAlign h₁ (C₁ t) / (2 * (bankSqCapital (C₁ t) + bankSqCapital (C₂ t))) := by
      unfold BudgetRule.sqPrice
      dsimp only [K, gh]
      rw [bankGainAlign_sum_elim_zero, bankSqCapital_sum_elim]
    have hprice_pos : 0 < BudgetRule.sqPrice gh (K t) := by
      rw [hprice]; exact div_pos hh₁ (by linarith)
    have hr_pos : 0 < 2 * η * bankGainAlign h₁ (C₁ t) * bankSqCapital (C₂ t) /
        (bankSqCapital (C₁ t) + bankSqCapital (C₂ t)) :=
      div_pos (mul_pos (mul_pos (mul_pos two_pos hη) hh₁) hC₂) htot_pos
    refine ⟨hprice, hprice_pos, hr_pos, fun hd₁ hd₂ => ?_⟩
    have hdK : ∀ x : Fin n₁ ⊕ Fin n₂,
        HasDerivAt (fun s => K s x) (η * BudgetRule.sqDrift gh (K t) x) t := by
      intro x
      cases x with
      | inl e => exact hd₁ e
      | inr e => exact hd₂ e
    have hK_ne : ∑ x : Fin n₁ ⊕ Fin n₂, K t x ^ 2 ≠ 0 := by
      dsimp only [K]
      rw [bankSqCapital_sum_elim]
      exact htot_pos.ne'
    have hcons_raw := BudgetRule.sq_budget_conserved K gh η t hK_ne hdK
    have hcons : HasDerivAt (fun s => bankSqCapital (C₁ s) + bankSqCapital (C₂ s)) 0 t := by
      convert hcons_raw using 1
      funext s
      exact (bankSqCapital_sum_elim (C₁ s) (C₂ s)).symm
    have hd₂_sq : ∀ e : Fin n₂, HasDerivAt (fun s => C₂ s e ^ 2)
        (2 * C₂ t e * (η * BudgetRule.sqDrift gh (K t) (Sum.inr e))) t := by
      intro e
      have h := (hd₂ e).mul (hd₂ e)
      convert h using 1
      · funext s; simp [pow_two]
      · ring
    have hd₂_sum : HasDerivAt (fun s => bankSqCapital (C₂ s))
        (∑ e : Fin n₂, 2 * C₂ t e * (η * BudgetRule.sqDrift gh (K t) (Sum.inr e))) t := by
      have h := HasDerivAt.sum (u := Finset.univ) (fun e _ => hd₂_sq e)
      convert h using 1
      funext s
      simp [bankSqCapital]
    have hd₂_val : (∑ e : Fin n₂, 2 * C₂ t e * (η * BudgetRule.sqDrift gh (K t) (Sum.inr e)))
        = -(2 * η * bankGainAlign h₁ (C₁ t) * bankSqCapital (C₂ t) /
            (bankSqCapital (C₁ t) + bankSqCapital (C₂ t))) := by
      have hterm : ∀ e : Fin n₂,
          2 * C₂ t e * (η * BudgetRule.sqDrift gh (K t) (Sum.inr e))
            = -(4 * η * BudgetRule.sqPrice gh (K t)) * C₂ t e ^ 2 := by
        intro e
        unfold BudgetRule.sqDrift
        simp only [gh, K, Sum.elim_inr]
        ring
      rw [Finset.sum_congr rfl fun e _ => hterm e, ← Finset.mul_sum]
      change -(4 * η * BudgetRule.sqPrice gh (K t)) * bankSqCapital (C₂ t) = _
      rw [hprice]
      field_simp [htot_pos.ne']
      ring
    have hdrain : HasDerivAt (fun s => bankSqCapital (C₂ s))
        (-(2 * η * bankGainAlign h₁ (C₁ t) * bankSqCapital (C₂ t) /
          (bankSqCapital (C₁ t) + bankSqCapital (C₂ t)))) t :=
      hd₂_sum.congr_deriv hd₂_val
    have hgrow : HasDerivAt (fun s => bankSqCapital (C₁ s))
        (2 * η * bankGainAlign h₁ (C₁ t) * bankSqCapital (C₂ t) /
          (bankSqCapital (C₁ t) + bankSqCapital (C₂ t))) t := by
      have hsub := hcons.sub hdrain
      convert hsub using 1
      · funext s; simp only [Pi.sub_apply]; ring
      · ring
    exact ⟨hcons, hdrain, hgrow⟩
  refine ⟨?_, hshared_core, ?_⟩
  · -- (a) Isolated per-bank spheres
    have hp0 : BudgetRule.sqPrice (0 : Fin n₂ → ℝ) (C₂ t) = 0 := by
      unfold BudgetRule.sqPrice
      simp
    have hd0 : ∀ e : Fin n₂, BudgetRule.sqDrift (0 : Fin n₂ → ℝ) (C₂ t) e = 0 := by
      intro e
      unfold BudgetRule.sqDrift
      rw [hp0]
      simp
    refine ⟨hp0, hd0, fun g₁ hd₁ hd₂ => ?_⟩
    exact ⟨BudgetRule.sq_budget_conserved C₁ g₁ η t hC₁.ne' hd₁,
      BudgetRule.sq_budget_conserved C₂ (0 : Fin n₂ → ℝ) η t hC₂.ne' hd₂⟩
  · -- (c) Spine CLR specialization
    intro c₁ halign_pos
    let K : ℝ → Fin n₁ ⊕ Fin n₂ → ℝ := fun s => Sum.elim (C₁ s) (C₂ s)
    let c_all : Fin n₁ ⊕ Fin n₂ → ℝ := Sum.elim c₁ (fun _ => 0)
    let g_clr : Fin n₁ ⊕ Fin n₂ → ℝ := fun x => c_all x * Bessel.R0 (K t x)
    let lam_clr := BudgetRule.sqPrice g_clr (K t)
    have hg_clr_eq : g_clr = Sum.elim (fun e => c₁ e * Bessel.R0 (C₁ t e)) (fun _ => 0) := by
      funext x
      cases x with
      | inl e => simp [g_clr, c_all, K]
      | inr e => simp [g_clr, c_all, K]
    have hcore := hshared_core (fun e => c₁ e * Bessel.R0 (C₁ t e)) halign_pos
    have hlam_pos : 0 < lam_clr := by
      dsimp only [lam_clr]
      rw [hg_clr_eq]
      exact hcore.2.1
    have hinv_lam_pos : 0 < 1 / lam_clr := div_pos one_pos hlam_pos
    have hroot : ∀ x : Fin n₁ ⊕ Fin n₂,
        BudgetRule.sqDrift g_clr (K t) x =
          Foundation.Rung0.clrDrift 1 (1 / lam_clr) (c_all x) (K t x) := fun x =>
      BudgetRule.sqDrift_eq_clrDrift c_all (K t) x
    have hbank2_clr : ∀ e : Fin n₂,
        Foundation.Rung0.clrDrift 1 (1 / lam_clr) 0 (C₂ t e) = -2 * lam_clr * C₂ t e := by
      intro e
      rw [BudgetRule.clrDrift_one_div]
      ring
    refine ⟨hlam_pos, hinv_lam_pos, hcore.2.2.1, hroot, hbank2_clr, fun hd₁ hd₂ => ?_⟩
    have hd₁' : ∀ e : Fin n₁, HasDerivAt (fun s => C₁ s e)
        (η * BudgetRule.sqDrift (Sum.elim (fun e => c₁ e * Bessel.R0 (C₁ t e)) (fun _ => 0))
          (K t) (Sum.inl e)) t := by
      intro e
      rw [← hg_clr_eq, hroot (Sum.inl e)]
      simpa [c_all, K] using hd₁ e
    have hd₂' : ∀ e : Fin n₂, HasDerivAt (fun s => C₂ s e)
        (η * BudgetRule.sqDrift (Sum.elim (fun e => c₁ e * Bessel.R0 (C₁ t e)) (fun _ => 0))
          (K t) (Sum.inr e)) t := by
      intro e
      rw [← hg_clr_eq, hroot (Sum.inr e)]
      simpa [c_all, K] using hd₂ e
    exact hcore.2.2.2 hd₁' hd₂'

end SharedPoolCapitalCompetition

/-! ============================================================================
    NON-VACUITY WITNESSES (KERNEL-CHECKED INSTANTIATIONS FOR ALL 6 THEOREMS)
    ============================================================================ -/

section NonVacuityExamples

/-- Non-vacuity witness for Theorem 1: on the 2-wing locked-door product graph `WingSite 2 × Fin 2`
starting from `ψ = 0`, one CFL-valid Euler step (`dt = 1/10`) strictly increases embodied planning
Coherence Capital (`0 < ΔC_plan`) while remaining bounded above by equilibrium capital `C_plan(ψ*)`. -/
example :
    let g : Fin 2 → Coupling (WingSite 2) :=
      fun s => if s = 0 then wingLockedCoupling 2 else wingUnlockedCoupling 2
    let keyOf : Fin 1 → WingSite 2 := fun _ => .tip 0
    let γ : Fin 1 → NNReal := fun _ => 1
    let G := productCoupling g keyOf γ
    let S : WingSite 2 × Fin 2 → ℝ := wingTwoSheetSource 1
    ∃ ψ_star : WingSite 2 × Fin 2 → ℝ,
      screenedLaplacian G 1 (fun _ => 1) ψ_star = S ∧
      0 < embodiedPlanCapital G 1 (fun _ => 1) S 1 1 (eulerStep G 1 (fun _ => 1) S (1 / 10) 0)
          - embodiedPlanCapital G 1 (fun _ => 1) S 1 1 0 ∧
      embodiedPlanCapital G 1 (fun _ => 1) S 1 1 (eulerStep G 1 (fun _ => 1) S (1 / 10) 0)
        ≤ embodiedPlanCapital G 1 (fun _ => 1) S 1 1 ψ_star := by
  dsimp only
  let g : Fin 2 → Coupling (WingSite 2) :=
    fun s => if s = 0 then wingLockedCoupling 2 else wingUnlockedCoupling 2
  let keyOf : Fin 1 → WingSite 2 := fun _ => .tip 0
  let γ : Fin 1 → NNReal := fun _ => 1
  let G := productCoupling g keyOf γ
  let S : WingSite 2 × Fin 2 → ℝ := wingTwoSheetSource 1
  have hg : ∀ s u v, g s u v = g s v u := by
    intro s u v; fin_cases s
    · exact wingLockedCoupling_symm 2 u v
    · exact wingUnlockedCoupling_symm 2 u v
  have hd : ∀ s u, vertexDeg (g s) u ≤ 4 := by
    intro s u
    unfold vertexDeg
    have hsum_le : ∀ (f : WingSite 2 → ℝ),
        (∑ v : WingSite 2, f v) =
          f .hub + f (.entry 0) + f (.entry 1) + f (.tip 0) + f (.tip 1) + f .goal := by
      intro f
      have huniv : (Finset.univ : Finset (WingSite 2)) =
          {.hub, .entry 0, .entry 1, .tip 0, .tip 1, .goal} := by
        ext x; cases x with
        | hub => simp
        | entry w => fin_cases w <;> simp
        | tip w => fin_cases w <;> simp
        | goal => simp
      rw [huniv]
      simp only [Finset.sum_insert, Finset.mem_insert, Finset.mem_singleton, Finset.sum_singleton,
        reduceCtorEq, or_self, not_false_eq_true, WingSite.entry.injEq, WingSite.tip.injEq,
        Fin.zero_ne_one]
      ring
    rw [hsum_le]
    fin_cases s
    · cases u with
      | hub => simp [g, wingLockedCoupling]; norm_num
      | entry w => fin_cases w <;> simp [g, wingLockedCoupling] <;> norm_num
      | tip w => fin_cases w <;> simp [g, wingLockedCoupling]
      | goal => simp [g, wingLockedCoupling]
    · cases u with
      | hub => simp [g, wingUnlockedCoupling, wingLockedCoupling]; norm_num
      | entry w => fin_cases w <;> simp [g, wingUnlockedCoupling, wingLockedCoupling] <;> norm_num
      | tip w => fin_cases w <;> simp [g, wingUnlockedCoupling, wingLockedCoupling]
      | goal => simp [g, wingUnlockedCoupling, wingLockedCoupling]
  have hthm := embodied_product_graph_capital_ascent (D := 1) (d_max := 4) (γ_max := 1) (κ_max := 1)
    (E_ref := 1) (ρ := 1) g hg keyOf γ (by norm_num) (by norm_num) (by norm_num)
    hd (fun _ => le_rfl) (fun _ => 1) S (fun _ => by norm_num) (fun _ => le_rfl)
  obtain ⟨ψ_star, hsol, _⟩ := hthm.1
  have hgrad_ne : energyGrad G 1 (fun _ => 1) S 0 ≠ 0 := by
    intro h0
    have hval := congrFun h0 (.goal, 1)
    simp [energyGrad, screenedLaplacian, S, wingTwoSheetSource] at hval
  have hstep := (hthm.2.1 0 (1 / 10) (by norm_num)).2.2.2 (by norm_num) (by norm_num) hgrad_ne
  have hcap := (hthm.2.2 ψ_star hsol).2.2.2.2.1 0 (1 / 10)
  exact ⟨ψ_star, hsol, hstep, hcap⟩

/-- Non-vacuity witness for Theorem 2: concrete discrete Euler+normalize SLAM step at
`r = 1`, `φ_t = π / 2`, `φ* = 0`, `dt = 1 / 2`, `γ = 1`, `ρ = 1` strictly ascends `slamCapital`. -/
example :
    let z_t := (1 : ℂ) * unitPhasor (Real.pi / 2)
    let z_star := unitPhasor 0
    let z_next := z_t + ((1 / 2 : ℝ) : ℂ) * landmarkSLDrift 1 z_star z_t
    let z_norm := z_next / (‖z_next‖ : ℂ)
    slamCapital (Real.pi / 2 - 0) 1 < slamCapital (Complex.arg ((starRingEnd ℂ) z_star * z_norm)) 1 := by
  have hlg : (0 : ℝ) < 1 + (1 / 2 : ℝ) * SpineStuartLandau.landauGain 1 (-1) 0 ((1 : ℝ) ^ 2) := by
    unfold SpineStuartLandau.landauGain; norm_num
  have hsin : Real.sin (Real.pi / 2 - 0) ≠ 0 := by simp [Real.sin_pi_div_two]
  exact (slam_phase_lock_coherence_capital_ascent.2.2.2.2 1 (Real.pi / 2) 0 (1 / 2) 1 1
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) hlg hsin).2.2.2.1

/-- Non-vacuity witness for Theorem 3: instantiates `portal_carving_cross_stage_coherence_jump`
on the 2-wing locked-door maze `WingSite 2` with `ρ₀ = 1 < ρ₁ = 2`, verifying strict cross-stage
capital jump from `0` to `> 0`, exact screened-mass conservation across sheets, and strict
goal-site drain `ψ₁ (.goal, 1) < ψ₀ (.goal, 1)`. -/
example :
    let g : Fin 2 → Coupling (WingSite 2) :=
      fun s => if s = 0 then wingLockedCoupling 2 else wingUnlockedCoupling 2
    let S : WingSite 2 × Fin 2 → ℝ := wingTwoSheetSource 1
    let G₀ := productCoupling g (fun _ : Fin 1 => .tip 0) (fun _ : Fin 1 => (0 : NNReal))
    let G₁ := productCoupling g (fun _ : Fin 1 => .tip 0) (fun _ : Fin 1 => (1 : NNReal))
    ∃ ψ₀ ψ₁ : WingSite 2 × Fin 2 → ℝ,
      screenedLaplacian G₀ 1 (fun _ => 1) ψ₀ = S ∧
      screenedLaplacian G₁ 1 (fun _ => 1) ψ₁ = S ∧
      Foundation.Rung0.capital (ψ₀ (.hub, 0)) 1 = 0 ∧
      0 < Foundation.Rung0.capital (ψ₁ (.hub, 0)) 2 ∧
      (∑ u : WingSite 2, (ψ₀ (u, 1) - ψ₁ (u, 1)) = ∑ u : WingSite 2, ψ₁ (u, 0)) ∧
      ψ₁ (.goal, 1) < ψ₀ (.goal, 1) := by
  dsimp only
  let g : Fin 2 → Coupling (WingSite 2) :=
    fun s => if s = 0 then wingLockedCoupling 2 else wingUnlockedCoupling 2
  let S : WingSite 2 × Fin 2 → ℝ := wingTwoSheetSource 1
  let A : Finset (WingSite 2) := Finset.univ.erase .goal
  have hg : ∀ s u v, g s u v = g s v u := by
    intro s u v; fin_cases s
    · exact wingLockedCoupling_symm 2 u v
    · exact wingUnlockedCoupling_symm 2 u v
  have hcut : ∀ u ∈ A, ∀ v, v ∉ A → g 0 u v = 0 := by
    intro u _ v hv
    have hv' : v = .goal := by
      simp only [A, Finset.mem_erase, Finset.mem_univ, and_true, not_not] at hv; exact hv
    subst hv'; cases u <;> simp [g, wingLockedCoupling]
  have hreach0 : Relation.ReflTransGen (bondStep (g 0)) .hub (.tip 0) := by
    have h1 : bondStep (g 0) .hub (.entry 0) := by simp [bondStep, g, wingLockedCoupling]
    have h2 : bondStep (g 0) (.entry 0) (.tip 0) := by simp [bondStep, g, wingLockedCoupling]
    exact (Relation.ReflTransGen.refl.tail h1).tail h2
  have hreach1 : Relation.ReflTransGen (bondStep (g 1)) (.tip 0) .goal := by
    have h1 : bondStep (g 1) (.tip 0) (.entry 0) := by
      simp [bondStep, g, wingUnlockedCoupling, wingLockedCoupling]
    have h2 : bondStep (g 1) (.entry 0) .hub := by
      simp [bondStep, g, wingUnlockedCoupling, wingLockedCoupling]
    have h3 : bondStep (g 1) .hub .goal := by
      simp [bondStep, g, wingUnlockedCoupling]
    exact ((Relation.ReflTransGen.refl.tail h1).tail h2).tail h3
  have hthm := portal_carving_cross_stage_coherence_jump (ρ₀ := 1) (ρ₁ := 2) g hg A .hub (.tip 0) .goal
    (by simp [A]) (by simp [A]) hcut hreach0 hreach1
    (by norm_num : (0 : ℝ) < 1) (by norm_num : (0 : ℝ) < 2)
    (fun _ => 1) (by norm_num) (fun _ => 1) S (fun _ => by norm_num)
    (by simp [S, wingTwoSheetSource])
    (fun x hx => by simp [S, wingTwoSheetSource, hx])
  obtain ⟨ψ₀, hsol₀, _⟩ := hthm.2.2.1
  obtain ⟨ψ₁, hsol₁, _⟩ := hthm.2.2.2.1
  have hres := hthm.2.2.2.2.2 ψ₀ ψ₁ hsol₀ hsol₁
  have hcons : ∑ u : WingSite 2, (ψ₀ (u, 1) - ψ₁ (u, 1)) = ∑ u : WingSite 2, ψ₁ (u, 0) := by
    simpa using hres.2.2.2.2.2.2.2.2.1
  exact ⟨ψ₀, ψ₁, hsol₀, hsol₁, hres.2.2.1, hres.2.2.2.2.2.2.1, hcons,
    hres.2.2.2.2.2.2.2.2.2.2.1⟩

/-- Non-vacuity witness for Theorem 4: stationary log-capital balance along
`I(s) = 1 + 2s`, `P(s) = 1 - s`, `p = 2` at `t = 0`. -/
example :
    HasDerivAt (fun s => Real.log (Foundation.Rung0.capital (1 + 2 * s) ((1 - s) ^ (2 : ℝ)))) 0 0 := by
  have hI : HasDerivAt (fun s : ℝ => 1 + 2 * s) 2 0 := by
    simpa using ((hasDerivAt_id (0 : ℝ)).const_mul (2 : ℝ)).const_add (1 : ℝ)
  have hP : HasDerivAt (fun s : ℝ => 1 - s) (-1) 0 := by
    simpa using (hasDerivAt_id (0 : ℝ)).const_sub (1 : ℝ)
  have hd := (burg_logdet_free_energy_capital_isomorphism.2.2.2 (fun s => 1 + 2 * s)
    (fun s => 1 - s) 2 (-1) 2 0 (by norm_num) (by norm_num) hI hP).1
  convert hd using 1
  norm_num

/-- Non-vacuity witness for Theorem 5: 2×2 identity covariance `S₀ = 1` receiving unit basis
arrival `z 0 = ![1, 0]` produces exact innovation `q₀ = 1`, exact log-det gain
`Real.log (det S₁) − Real.log (det S₀) = smInfoGain 1 = Real.log 2`, exact Burg free-energy drop
`burgFreeEnergy 0 1 (det S₁) = −smInfoGain 1`, and legally funds a strictly positive calibrated
capital gain `ΔC > 0` at zero metabolic work (`workInput = 0`). -/
example :
    let S₀ : Matrix (Fin 2) (Fin 2) ℝ := 1
    let z : ℕ → Fin 2 → ℝ := fun _ => ![1, 0]
    (rankOneCovStep S₀ z 1).det = 2 ∧
    Real.log (rankOneCovStep S₀ z 1).det - Real.log S₀.det = smInfoGain 1 ∧
    burgFreeEnergy 0 1 (rankOneCovStep S₀ z 1).det = -smInfoGain 1 ∧
    ∃ ΔC ΔN : ℝ,
      0 < ΔC ∧
      IsCapitalNegentropyConversion 1 ΔC ΔN ∧
      IsOpenSystemResourceLedger 1 0 (Real.log (rankOneCovStep S₀ z 1).det - Real.log S₀.det) ΔN := by
  dsimp only
  let S₀ : Matrix (Fin 2) (Fin 2) ℝ := 1
  let z : ℕ → Fin 2 → ℝ := fun _ => ![1, 0]
  have hS₀ : S₀.PosDef := Matrix.PosDef.one
  have hmat := sherman_morrison_info_gain_thermodynamic_ledger.2.2 2 1 S₀ z hS₀
  have hq0 : rankOneInnovation S₀ z 0 = 1 := by
    unfold rankOneInnovation rankOneCovStep
    simp [S₀, z, dotProduct, Matrix.one_mulVec]
  have hstep0 := hmat.1 0
  have hdet1 : (rankOneCovStep S₀ z 1).det = 2 := by
    rw [hstep0.2.2.2.2.1, hq0]
    simp [rankOneCovStep, S₀]
    norm_num
  have hlog1 : Real.log (rankOneCovStep S₀ z 1).det - Real.log S₀.det = smInfoGain 1 := by
    have hl := hstep0.2.2.2.2.2
    rw [hq0] at hl
    simpa [rankOneCovStep] using hl
  have hburg1 : burgFreeEnergy 0 1 (rankOneCovStep S₀ z 1).det = -smInfoGain 1 := by
    rw [(hmat.2.2.2.2.1 0 1).1]
    simp [hq0, burgFreeEnergy, S₀]
  have hz_ne : ∃ t : Fin 1, z t.1 ≠ 0 := ⟨0, by intro h; have := congrFun h 0; simp [z] at this⟩
  obtain ⟨_, ΔC, ΔN, hCpos, hconv, hled⟩ :=
    hmat.2.2.2.2.2.2.2 1 0 1 (by norm_num) (Or.inl ⟨by norm_num, hz_ne⟩)
  exact ⟨hdet1, hlog1, hburg1, ΔC, ΔN, hCpos, hconv, hled⟩

/-- Non-vacuity witness for Theorem 6 (ALL THREE PARTS (a), (b), AND Spine CLR (c)!):
on two 1-element banks `C₁(0) = 1, C₂(0) = 1` (`η = 1`):
- **(a) Isolated per-bank spheres:** constant trajectories satisfy `HasDerivAt (bankSqCapital) 0 0`
  on both banks;
- **(b) Shared global `BudgetRule` sphere (`g₁ = 2`):** exact conservation `0`, drain `-2`, growth `+2`;
- **(c) Spine bulk CLR specialization (`c₁ = 1`, using `0 < Bessel.R0 1`):** strictly positive
  shared price `lam_clr > 0`, exact conservation `0`, strict drain `-Bessel.R0 1 < 0` on Bank 2,
  and strict growth `+Bessel.R0 1 > 0` on Bank 1. -/
example :
    -- (a) Isolated per-bank spheres
    (let C₁a : ℝ → Fin 1 → ℝ := fun _ _ => 1
     let C₂a : ℝ → Fin 1 → ℝ := fun _ _ => 1
     HasDerivAt (fun s => bankSqCapital (C₁a s)) 0 0 ∧
     HasDerivAt (fun s => bankSqCapital (C₂a s)) 0 0) ∧
    -- (b) Shared global sphere (g₁ = 2)
    (let C₁b : ℝ → Fin 1 → ℝ := fun s _ => 1 + s
     let C₂b : ℝ → Fin 1 → ℝ := fun s _ => 1 - s
     HasDerivAt (fun s => bankSqCapital (C₁b s) + bankSqCapital (C₂b s)) 0 0 ∧
     HasDerivAt (fun s => bankSqCapital (C₂b s)) (-2) 0 ∧
     HasDerivAt (fun s => bankSqCapital (C₁b s)) 2 0) ∧
    -- (c) Spine CLR specialization (c₁ = 1, rate = Bessel.R0 1 > 0)
    (let R1 := Bessel.R0 1
     let C₁c : ℝ → Fin 1 → ℝ := fun s _ => 1 + (R1 / 2) * s
     let C₂c : ℝ → Fin 1 → ℝ := fun s _ => 1 - (R1 / 2) * s
     0 < R1 ∧
     HasDerivAt (fun s => bankSqCapital (C₁c s) + bankSqCapital (C₂c s)) 0 0 ∧
     HasDerivAt (fun s => bankSqCapital (C₂c s)) (-R1) 0 ∧
     HasDerivAt (fun s => bankSqCapital (C₁c s)) R1 0) := by
  refine ⟨?_, ?_, ?_⟩
  · -- (a)
    let C₁a : ℝ → Fin 1 → ℝ := fun _ _ => 1
    let C₂a : ℝ → Fin 1 → ℝ := fun _ _ => 1
    let g₁ : Fin 1 → ℝ := fun _ => 2
    have hthm := shared_pool_capital_competition_vs_isolated_bank_clip C₁a C₂a 1 0
      (by norm_num) (by simp [bankSqCapital, C₁a]) (by simp [bankSqCapital, C₂a])
    have hd₁ : ∀ e : Fin 1, HasDerivAt (fun s => C₁a s e)
        (1 * BudgetRule.sqDrift g₁ (C₁a 0) e) 0 := by
      intro e
      have hv : 1 * BudgetRule.sqDrift g₁ (C₁a 0) e = 0 := by
        unfold BudgetRule.sqDrift BudgetRule.sqPrice
        simp [g₁, C₁a]
      rw [hv]
      exact hasDerivAt_const (0 : ℝ) (1 : ℝ)
    have hd₂ : ∀ e : Fin 1, HasDerivAt (fun s => C₂a s e)
        (1 * BudgetRule.sqDrift (0 : Fin 1 → ℝ) (C₂a 0) e) 0 := by
      intro e
      rw [hthm.1.2.1 e, mul_zero]
      exact hasDerivAt_const (0 : ℝ) (1 : ℝ)
    exact hthm.1.2.2 g₁ hd₁ hd₂
  · -- (b)
    let C₁b : ℝ → Fin 1 → ℝ := fun s _ => 1 + s
    let C₂b : ℝ → Fin 1 → ℝ := fun s _ => 1 - s
    let g₁ : Fin 1 → ℝ := fun _ => 2
    have hthm := (shared_pool_capital_competition_vs_isolated_bank_clip C₁b C₂b 1 0
      (by norm_num) (by simp [bankSqCapital, C₁b]) (by simp [bankSqCapital, C₂b])).2.1
      g₁ (by simp [bankGainAlign, g₁, C₁b])
    have hrate : 2 * (1 : ℝ) * bankGainAlign g₁ (C₁b 0) * bankSqCapital (C₂b 0) /
        (bankSqCapital (C₁b 0) + bankSqCapital (C₂b 0)) = 2 := by
      simp [bankGainAlign, bankSqCapital, g₁, C₁b, C₂b]; norm_num
    have hprice : BudgetRule.sqPrice (Sum.elim g₁ (fun _ : Fin 1 => (0 : ℝ)))
        (Sum.elim (C₁b 0) (C₂b 0)) = 1 / 2 := by
      rw [hthm.1]; simp [bankGainAlign, bankSqCapital, g₁, C₁b, C₂b]; norm_num
    have hd₁ : ∀ e : Fin 1, HasDerivAt (fun s => C₁b s e)
        (1 * BudgetRule.sqDrift (Sum.elim g₁ (fun _ : Fin 1 => (0 : ℝ)))
          (Sum.elim (C₁b 0) (C₂b 0)) (Sum.inl e)) 0 := by
      intro e
      have hv : 1 * BudgetRule.sqDrift (Sum.elim g₁ (fun _ : Fin 1 => (0 : ℝ)))
          (Sum.elim (C₁b 0) (C₂b 0)) (Sum.inl e) = 1 := by
        unfold BudgetRule.sqDrift; rw [hprice]; simp [g₁, C₁b]; norm_num
      rw [hv]
      simpa [C₁b] using (hasDerivAt_id (0 : ℝ)).const_add (1 : ℝ)
    have hd₂ : ∀ e : Fin 1, HasDerivAt (fun s => C₂b s e)
        (1 * BudgetRule.sqDrift (Sum.elim g₁ (fun _ : Fin 1 => (0 : ℝ)))
          (Sum.elim (C₁b 0) (C₂b 0)) (Sum.inr e)) 0 := by
      intro e
      have hv : 1 * BudgetRule.sqDrift (Sum.elim g₁ (fun _ : Fin 1 => (0 : ℝ)))
          (Sum.elim (C₁b 0) (C₂b 0)) (Sum.inr e) = -1 := by
        unfold BudgetRule.sqDrift; rw [hprice]; simp [C₂b]
      rw [hv]
      simpa [C₂b] using (hasDerivAt_id (0 : ℝ)).const_sub (1 : ℝ)
    have hres := hthm.2.2.2 hd₁ hd₂
    rw [hrate] at hres
    exact hres
  · -- (c) Spine CLR with actual Bessel.R0 1 > 0
    set R1 := Bessel.R0 1
    have hR1 : 0 < R1 := div_pos (Bessel.I1_pos 1 (by norm_num)) (Bessel.I0_pos 1)
    let C₁c : ℝ → Fin 1 → ℝ := fun s _ => 1 + (R1 / 2) * s
    let C₂c : ℝ → Fin 1 → ℝ := fun s _ => 1 - (R1 / 2) * s
    let c₁ : Fin 1 → ℝ := fun _ => 1
    have halign : 0 < bankGainAlign (fun e => c₁ e * Bessel.R0 (C₁c 0 e)) (C₁c 0) := by
      simpa [bankGainAlign, c₁, C₁c, R1] using hR1
    have hthm := (shared_pool_capital_competition_vs_isolated_bank_clip C₁c C₂c 1 0
      (by norm_num) (by simp [bankSqCapital, C₁c]) (by simp [bankSqCapital, C₂c])).2.2
      c₁ halign
    have hlam : BudgetRule.sqPrice
        (fun x : Fin 1 ⊕ Fin 1 => Sum.elim c₁ (fun _ => 0) x * Bessel.R0 (Sum.elim (C₁c 0) (C₂c 0) x))
        (Sum.elim (C₁c 0) (C₂c 0)) = R1 / 4 := by
      unfold BudgetRule.sqPrice
      rw [Fintype.sum_sum_type, Fintype.sum_sum_type]
      simp [c₁, C₁c, C₂c, R1]
      ring
    have hrate : 2 * (1 : ℝ) * bankGainAlign (fun e => c₁ e * Bessel.R0 (C₁c 0 e)) (C₁c 0) *
        bankSqCapital (C₂c 0) / (bankSqCapital (C₁c 0) + bankSqCapital (C₂c 0)) = R1 := by
      simp [bankGainAlign, bankSqCapital, c₁, C₁c, C₂c, R1]
      ring
    have hd₁ : ∀ e : Fin 1, HasDerivAt (fun s => C₁c s e)
        (1 * Foundation.Rung0.clrDrift 1
          (1 / BudgetRule.sqPrice
            (fun x : Fin 1 ⊕ Fin 1 => Sum.elim c₁ (fun _ => 0) x * Bessel.R0 (Sum.elim (C₁c 0) (C₂c 0) x))
            (Sum.elim (C₁c 0) (C₂c 0)))
          (c₁ e) (C₁c 0 e)) 0 := by
      intro e
      rw [hlam, BudgetRule.clrDrift_one_div]
      have hv : 1 * (1 * (c₁ e * Bessel.R0 (C₁c 0 e) - 2 * (R1 / 4) * C₁c 0 e)) = R1 / 2 := by
        simp [c₁, C₁c, R1]; ring
      rw [hv]
      simpa [C₁c] using ((hasDerivAt_id (0 : ℝ)).const_mul (R1 / 2)).const_add (1 : ℝ)
    have hd₂ : ∀ e : Fin 1, HasDerivAt (fun s => C₂c s e)
        (1 * Foundation.Rung0.clrDrift 1
          (1 / BudgetRule.sqPrice
            (fun x : Fin 1 ⊕ Fin 1 => Sum.elim c₁ (fun _ => 0) x * Bessel.R0 (Sum.elim (C₁c 0) (C₂c 0) x))
            (Sum.elim (C₁c 0) (C₂c 0)))
          0 (C₂c 0 e)) 0 := by
      intro e
      rw [hlam, BudgetRule.clrDrift_one_div]
      have hv : 1 * (1 * (0 * Bessel.R0 (C₂c 0 e) - 2 * (R1 / 4) * C₂c 0 e)) = -(R1 / 2) := by
        simp [C₂c]; ring
      rw [hv]
      simpa [C₂c] using ((hasDerivAt_id (0 : ℝ)).const_mul (R1 / 2)).const_sub (1 : ℝ)
    have hres := hthm.2.2.2.2.2 hd₁ hd₂
    rw [hrate] at hres
    exact ⟨hR1, hres⟩

end NonVacuityExamples

/-! ============================================================================
    REGISTERED RUNG-0 NODES (6 KERNEL-CHECKED `NodeMeta` THEOREMS)
    ============================================================================ -/

def node_embodied_product_graph_capital_ascent : NodeMeta :=
  { decl := ``embodied_product_graph_capital_ascent, rung := 0, kind := .proven, root := .rooted,
    title := "EMBODIED PRODUCT-GRAPH COHERENCE CAPITAL ASCENT: on G = productCoupling g keyOf gamma (rho > 0), Euler relaxation with dt >= 0 and dt*(2*D*(d_max+2*gamma_max)+kappa_max) <= 2 yields nonnegative capital growth rho*(E(psi)-E(psi_next)) >= 0, strictly > 0 whenever dt > 0, dt*(2*D*(d_max+2*gamma_max)+kappa_max) < 2, and grad E(psi) != 0, bounded above by unique equilibrium capital C_plan(psi*)",
    paper := "EmbodiedCoherenceCapital.lean; SpatialConductanceNavigation.lean; CausalSequenceChaining.lean; Capital.lean" }

def node_slam_phase_lock_coherence_capital_ascent : NodeMeta :=
  { decl := ``slam_phase_lock_coherence_capital_ascent, rung := 0, kind := .proven, root := .rooted,
    title := "SLAM PHASE-LOCK COHERENCE CAPITAL ASCENT (CONTINUOUS & DISCRETE): for C_SLAM = capital (1 + cos delta_phi) rho = capital (1 - Spine.energy) rho (clamped anchor), polar Kuramoto / Spine.phaseDrift flow has rate rho*alpha*sin^2(delta_phi) >= 0 with exponential deficit closure inside basin |delta_phi(0)| <= theta_0 < pi under gain floor / 0 < r(s) <= r_max, and discrete normalized Euler steps with 0 < 1 + dt*landauGain strictly ascend C_SLAM when sin(delta_phi) != 0",
    paper := "EmbodiedCoherenceCapital.lean; HermitianLandmarkPhaseLock.lean; Capital.lean" }

def node_portal_carving_cross_stage_coherence_jump : NodeMeta :=
  { decl := ``portal_carving_cross_stage_coherence_jump, rung := 0, kind := .proven, root := .rooted,
    title := "PORTAL CARVING CROSS-STAGE COHERENCE CAPITAL JUMP & EXACT MASS REDISTRIBUTION: on a 2-stage locked-door maze sourced only at (goal,1), uncarved gamma=0 gives psi0(start,0)=0 and zero capital while carving gamma>0 gives 0 < capital(psi1(start,0)) rho1 (for any rho1 > 0), exact screened-mass conservation sum kappa_1*(psi0_1-psi1_1) = sum kappa_0*psi1_0, and strict goal-sheet drain psi1(goal,1) < psi0(goal,1)",
    paper := "EmbodiedCoherenceCapital.lean; CausalSequenceChaining.lean; SpatialConductanceNavigation.lean; Capital.lean" }

def node_burg_logdet_free_energy_capital_isomorphism : NodeMeta :=
  { decl := ``burg_logdet_free_energy_capital_isomorphism, rung := 0, kind := .proven,
    root := .mathematics,
    title := "ABSTRACT SCALAR BURG FREE ENERGY <-> COHERENCE CAPITAL ISOMORPHISM & LOG-CAPITAL BALANCE: for abstract scalars V > 0, burgCapital(I,alpha,V) = exp(-burgFreeEnergy(I,alpha,V)) gives an exact order-reversing isomorphism with collapse V->0+ => C->0 (alpha > 0), and log(capital I (P^p)) obeys d/dt log C = I'/I + p*P'/P with scale-invariant stationary balance I'*P = -p*I*P'",
    paper := "EmbodiedCoherenceCapital.lean; Capital.lean" }

def node_sherman_morrison_info_gain_thermodynamic_ledger : NodeMeta :=
  { decl := ``sherman_morrison_info_gain_thermodynamic_ledger, rung := 0, kind := .proven,
    root := .mathematics,
    title := "MATRIX DETERMINANT LEMMA LOG-DET INFORMATION GAIN, BURG-CAPITAL BRIDGE & THERMODYNAMIC LEDGER: smInfoGain q = log(1+q) telescopes exactly along arbitrary-dimension SPD rank-1 updates (bridging directly into burgFreeEnergy/burgCapital at V = det S_T) and instantiates CoherenceCapitalThermodynamics showing zero-work zero-arrival steps forbid Delta C > 0 while nonzero arrivals (with 0 <= beta*W) open a positive open-system budget",
    paper := "EmbodiedCoherenceCapital.lean; CoherenceCapitalThermodynamics.lean" }

def node_shared_pool_capital_competition_vs_isolated_bank_clip : NodeMeta :=
  { decl := ``shared_pool_capital_competition_vs_isolated_bank_clip, rung := 0, kind := .proven,
    root := .rooted,
    title := "SHARED-POOL SPHERE CAPITAL COMPETITION VS ISOLATED BANK CONSERVATION (BUDGETRULE & SPINE CLR): isolated per-bank BudgetRule spheres freeze obsolete Bank 2 with exact zero reallocation, whereas one shared BudgetRule sphere (and pointwise Spine clrDrift at positive emergent price lam_clr > 0) conserves total squared norm while draining Bank 2 and growing Bank 1 by +-2*eta*<C1,g1>*||C2||^2/(||C1||^2+||C2||^2)",
    paper := "EmbodiedCoherenceCapital.lean; BudgetRule.lean; CLR.lean" }

end Foundation.Rung0.EmbodiedCoherenceCapital
