/-
Rung 2 (matter / 3D) — REPULSIVE GRAVITY ENERGY MONOTONICITY, VILENKIN & TOLMAN–LAUE
CANCELLATION, 3D DIAMOND QUARTIC DISPERSION LIMIT, BOUNDED STATIC SU(2) DENSITY CEILING,
HORIZON REDSHIFT-QUENCH & PHOTON-SPHERE CRITERION, & COHERENCE-BUDGET SEQUESTERING (Module 34).

Formalizes the exact analytical, calculus, and geometric theorems underlying the
experimental falsification and strong-field gravity suite (`EXP-LP-020` through `EXP-LP-023`
in the companion repository):

1. **Over-Locked Vacuum Energy Monotonicity (`T1` Sign Theorem), Vilenkin Tension-Wall
   Repulsion, & Closed-Bubble Tolman–Laue Cancellation
   (`repulsive_gravity_energy_monotonicity_vilenkin_and_tolman_cancellation`,
   `rung := 2, root := .mathematics`):**
   - **(1a) Microscopic Bessel CLR Mean Internal Bond Energy Monotonicity (`U(K) = -K R₀(K)`):**
     Using the actual continuous Bessel order parameter `Foundation.Bessel.R0 K = I1 K / I0 K`
     (`Foundation.Rung0_Substrate.Bessel`, `BesselDeriv`, `R0Monotone`, `EntropySpectrum`):
     1. Exact derivative for EVERY `K : ℝ` (including `K = 0`, via `hasDerivAt_I1_second_moment`):
        `HasDerivAt clrBondEnergy (-(K * (1 - R0 K ^ 2))) K`;
     2. Strictly negative derivative for all `K > 0`: `-(K * (1 - R0 K ^ 2)) < 0`;
     3. Strict antitonicity on `[0, ∞)`: `StrictAntiOn clrBondEnergy (Set.Ici 0)`;
     4. **`T1` Depletion Is Energy Excess:** `0 ≤ K_dep < K_vac → 0 < U(K_dep) - U(K_vac)`;
     5. **Over-Locking Is Casimir-Like Negative Vacuum Energy:**
        `0 ≤ K_vac < K_over → U(K_over) - U(K_vac) < 0`.
   - **(1b) Vilenkin Planar Coherent Tension Wall Under Weak Energy Condition (WEC):**
     With `tolmanActiveDensity ρ px py pz := ρ + px + py + pz` and
     `satisfiesWEC ρ px py pz := 0 ≤ ρ ∧ 0 ≤ ρ + px ∧ 0 ≤ ρ + py ∧ 0 ≤ ρ + pz`:
     For any tension `σ > 0`, the planar membrane `(σ, -σ, -σ, 0)` has strictly positive
     energy density `0 < σ`, satisfies `satisfiesWEC`, yet has strictly negative active
     gravitational density `tolmanActiveDensity σ (-σ) (-σ) 0 = -σ < 0` (opposite in sign to
     a matched pressureless dust wall `tolmanActiveDensity σ 0 0 0 = σ > 0`).
   - **(1c) Closed Hydrostatic Spherical Tension Bubble (Tolman–Laue Integral Cancellation):**
     For any `R_max : ℝ` and any `(p_r, p_r', p_t)` with pointwise `HasDerivAt p_r (p_r' r) r`
     and exact spherical hydrostatic balance `r * p_r'(r) + 2 * (p_r(r) - p_t(r)) = 0` on
     `Set.uIcc 0 R_max`, interval-integrable `r² (p_r + 2 p_t)`, and boundary `p_r(R_max) = 0`:
     1. Exact radial divergence identity:
        `HasDerivAt (fun r => r ^ 3 * p_r r) (r ^ 2 * (p_r r + 2 * p_t r)) r`;
     2. Exact spherical pressure-trace cancellation via the Fundamental Theorem of Calculus:
        `∫ r in (0 : ℝ)..R_max, r ^ 2 * (p_r r + 2 * p_t r) = 0`;
     3. Exact active-mass reduction for any interval-integrable rest density `ρ`:
        `∫ r in (0 : ℝ)..R_max, r ^ 2 * tolmanActiveDensity (ρ r) (p_r r) (p_t r) (p_t r)`
          `= ∫ r in (0 : ℝ)..R_max, r ^ 2 * ρ r` (hence nonnegative whenever `0 ≤ R_max` and `0 ≤ ρ`).
   - **(1d) Concrete WEC-Compliant Polynomial Hydrostatic Tension-Bubble Witness:**
     Verified explicitly on `p_r(r) = (1 - r²)²`, `p_t(r) = (1 - r²)(1 - 3 r²)`,
     `ρ(r) = 2 / 5` on `[0, 1]`: satisfies exact spherical hydrostatic equilibrium everywhere,
     satisfies the Weak Energy Condition GLOBALLY (`∀ r : ℝ, satisfiesWEC (2/5) (p_r r) (p_t r) (p_t r)`),
     `p_r(1) = 0`, strictly negative tangential shell tension `p_t(3/4) = -77/256 < 0`,
     strictly negative local active density `tolmanActiveDensity (2/5) (p_r (4/5)) (p_t (4/5)) (p_t (4/5)) = -83/625 < 0`,
     exact zero pressure-trace integral `= 0`, and strictly positive total exterior active mass `= 2/15 > 0`.

2. **3D Diamond Exact `O(k⁴)` Quartic Dispersion Limit, Bounded Static `SU(2)` Site Density
   Ceiling, Horizon Redshift-Quench & Photon-Sphere Criterion, & Coherence-Budget Sequestering
   (`diamond_quartic_anisotropy_su2_ceiling_and_budget_sequestering`,
   `rung := 2, root := .mathematics`):**
   - **(2a) Exact 3D Diamond Quartic Dispersion Limit & `7/3` Sky-Anisotropy Bounds (`EXP-LP-020` Gate 1):**
     Coupled DIRECTLY to Module 29B's `diamondStructFactorNormSq`, `diamondAcousticOmegaSq`,
     and `diamondAcousticPhaseSpeed`:
     1. Exact closed-form `[100]` structure factor and acoustic dispersion:
        `diamondStructFactorNormSq a_lat ![q, 0, 0] = 16 * Real.cos (a_lat * q) ^ 2` and
        `diamondAcousticOmegaSq I₀ K₀ a_lat ![q, 0, 0] = (4 * K₀ / I₀) * (1 - |Real.cos (a_lat * q)|)`;
     2. Exact algebraic FCC 6-pair second- and fourth-moment identities for EVERY `k : Fin 3 → ℝ`:
        `∑ p : Fin 6, fccHalfPairDot p k ^ 2 = 4 * normSq3 k` and
        `∑ p : Fin 6, fccHalfPairDot p k ^ 4 = 4 * normSq3 k ^ 2 + 4 * cubicH4 k`;
     3. **Exact `Tendsto` Quartic Limit Bridge on ALL of `S²`:** For EVERY `I₀ > 0, K₀ > 0, a_lat > 0`
        and EVERY unit wavevector `k ∈ S²` (`normSq3 k = 1`), proves directly from Module 29B's
        `diamondAcousticOmegaSq` that
        `Tendsto (fun t => (c_◇² * t² - diamondAcousticOmegaSq I₀ K₀ a_lat (fun μ => t * k μ)) / (c_◇² * a_lat² * t⁴))`
          `(𝓝[≠] 0) (𝓝 (diamondQuarticCoeff k))`,
        where `diamondQuarticCoeff k = 1 / 12 + (1 / 3) * cubicH4 k`;
     4. Exact universal sphere bounds for EVERY unit vector `k ∈ S²` (`normSq3 k = 1`):
        `1 / 12 ≤ diamondQuarticCoeff k ∧ diamondQuarticCoeff k ≤ 7 / 36` (zero blind direction
        on `S²` where rigid-diamond `O(k⁴)` acoustic dispersion vanishes);
     5. Exact principal-axis evaluations `[100] ↦ 1/12`, `[110] ↦ 1/6`, `[111] ↦ 7/36`,
        and exact anisotropy ratio `(7 / 36) / (1 / 12) = 7 / 3`.
   - **(2b) Bounded Flat-Metric Static `SU(2)` Site Exchange + Pion Density Ceiling (`EXP-LP-022`):**
     For unit quaternions `u, v : Fin 4 → ℝ` (`dot4 u u = 1`, `dot4 v v = 1`), proves
     `-1 ≤ dot4 u v ≤ 1`. Hence on any degree-4 diamond site with `0 ≤ K₀` and `0 ≤ m_pi2`,
     the flat-metric static NN-exchange + pion potential energy density
     `diamondSU2SiteRho K₀ m_pi2 u nbrs` satisfies `0 ≤ diamondSU2SiteRho ... ≤ 16 * K₀ + 2 * m_pi2`,
     attaining `17` at `(K₀ = 1, m_pi2 = 1/2)` with antipodal witness `u = ![-1, 0, 0, 0]`,
     `nbrs _ = ![1, 0, 0, 0]`.
   - **(2c) Global Coherence-Budget Vacuum-Energy Sequestering & Dust-Era `(3/4) ρ_m0` Integral Scale
     (`EXP-LP-023`):**
     1. On any finite set `Fin n` with nonzero total volume weight `(∑ i, w i) ≠ 0`, the
        global-budget sequestered source `budgetSequestered w ρ i := ρ i - weightedAvg w ρ`
        has exact zero weighted mean (`∑ i, w i * budgetSequestered w ρ i = 0`), annihilates
        pure constants identically (`budgetSequestered w (fun _ => C) i = 0`), and is
        **identically invariant under ANY uniform vacuum shift `C : ℝ`**:
        `budgetSequestered w (fun j => ρ j + C) i = budgetSequestered w ρ i` (plus a concrete
        non-vacuous numerical witness on `Fin 2`);
     2. In continuum dust-era FLRW cosmology (`a(t)³ = (t / t₀)²`, `a(t)³ ρ_m(t) = ρ_m0`
        on `[0, t₀]` for any `0 < t₀`), exact `intervalIntegral` evaluation proves
        `∫ t in (0 : ℝ)..t₀, (t / t₀) ^ 2 = t₀ / 3` and
        `(1 / 4) * ((∫ _t in (0 : ℝ)..t₀, ρ_m0) / (∫ t in (0 : ℝ)..t₀, (t / t₀) ^ 2)) = (3 / 4) * ρ_m0`.
        (Note on sign: this equals the magnitude scale `O(ρ_m0)` evaluated in `EXP-LP-023`; in exact
        Kaloper–Padilla `⟨R⟩_{4V} = 0` sequestering, pure dust `p_m = 0` yields the negative value
        `Λ_eff = -(1/4)⟨ρ_m⟩_{4V} = -(3/4) ρ_m0 < 0`, so positive late-time dark energy requires an
        additional rolling potential `V(φ) - ⟨V⟩ > 0` or local flux constant.)
   - **(2d) Exponential Horizon Light-Speed Quench, Self-Regulating Source Cushion & Optical
     Photon-Sphere Criterion (`EXP-LP-022` Horizon Physics):**
     1. In the exponential isotropic lapse metric `c_loc(Φ) = c_◇ * exp(2 Φ)` (`c_◇ > 0`),
        local light speed remains strictly positive everywhere (`0 < c_loc Φ`), stays subluminal
        (`c_loc Φ ≤ c_◇`) for all `Φ ≤ 0`, is strictly monotone (`StrictMono`), and tends to `0`
        as `Φ → -∞` (`Tendsto ... atBot (𝓝 0)`, asymptotic coordinate-time freezing with no sign flip);
     2. For `α_g > 0`, the redshift-quenched effective source `exp(α_g Φ) * ρ` (`ρ ≥ 0`) stays
        bounded by `ρ` for `Φ ≤ 0` and strictly decreases as the gravitational well deepens
        (`Φ₂ < Φ₁ ≤ 0, 0 < ρ → exp(α_g Φ₂) * ρ < exp(α_g Φ₁) * ρ`);
     3. For the isotropic Schwarzschild optical index `n(r) = exp(-2 Φ(r))`, the circular
        photon-orbit potential `r ↦ r * exp(-2 Φ(r))` has exact derivative
        `exp(-2 Φ(r)) * (1 - 2 * r * Φ'(r))`, vanishing if and only if `2 * r * Φ'(r) = 1`
        (the exact photon-sphere / ultra-compactness threshold `2 r Φ' ≥ 1` tracked in `EXP-LP-022`).

HARD BOUNDARY (do not round up):
- **Linearized / Fluid-Level Tolman & Vilenkin Formalization (Part 1b–1d):** Formalizes the
  pointwise Weak Energy Condition, Tolman active density `ρ + p_x + p_y + p_z`, and exact
  spherical hydrostatic equilibrium integral cancellation (`r p_r' + 2(p_r - p_t) = 0`). It does
  NOT formalize the full nonlinear 4D Einstein field equations `G_μν = 8πG T_μν`, ADM mass
  asymptotics, quantum energy inequalities (Ford–Roman), or 3D PDE Skyrmion/photon dynamics.
- **Quartic Dispersion Limit Scope (Part 2a):** Proves the exact `t → 0` (`𝓝[≠] 0`) fourth-order
  asymptotic coefficient `diamondQuarticCoeff k = 1/12 + (1/3) H₄(k)` directly from Module 29B's
  posited conservative harmonic Bloch dispersion `diamondAcousticOmegaSq` for every `k ∈ S²`.
  Astrophysical gamma-ray bounds (LHAASO, Cassini, GW170817) and Symanzik/elastic grid fixes
  remain numerical in `EXP-LP-020`.
- **Static `SU(2)` Site Density & Horizon Scope (Part 2b & 2d):** `diamondSU2SiteRho` bounds ONLY
  the flat-metric (`Φ = 0`) static NN-exchange + pion potential energy density on a degree-4 `S³`
  site; it explicitly omits the dynamical kinetic energy `|P_i|² / (2 I_U)` (which is bounded only
  by total conserved energy `H₀`, not by `S³` compactness alone), the chair-hexagon Skyrme term
  `E_hex`, and metric redshift factors. Part 2d formalizes the 1D exponential lapse-quench,
  source-cushion monotonicity, and optical photon-sphere derivative criterion `2 r Φ' = 1`; it does
  NOT formalize 3+1D dynamical gravitational collapse PDEs, Regge–Wheeler potential barriers,
  tortoise-coordinate scattering, or gravitational-wave echoes (all of which remain numerical in
  `EXP-LP-022` and empirical in `EXP-LP-024`).
- **Cosmological Sequestering Scope (Part 2c):** Proves the exact algebraic invariance of the
  global weighted-mean subtraction and the exact continuum dust-era 4-volume integral
  `(1/4) ⟨ρ_m⟩_{4V} = (3/4) ρ_m0`. It does NOT formalize the full Kaloper–Padilla 4D
  diffeomorphism-invariant action or prove that the physical universe has a finite total spacetime
  4-volume; as noted above, exact `⟨R⟩_{4V} = 0` sequestering for pure dust gives `-(3/4) ρ_m0 < 0`.
- **Rooting classification:** Both master theorems are honestly marked `root := .mathematics`
  (building on `Foundation.Bessel`, `Foundation.Rung2.δ`, and Module 29B's `.mathematics` Bloch
  dispersion, none of which are Rung-0 Spine empirical constants).

HONEST STATUS: `proven` (kernel-certified, no axioms beyond `[propext, Classical.choice, Quot.sound]`,
zero `sorry`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.BesselDeriv
import Foundation.Rung0_Substrate.EntropySpectrum
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung2_Matter_3D.DiamondEmergentMetricAndSpin2

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons

open Real intervalIntegral MeasureTheory Filter Topology BigOperators
open Foundation.Meta Foundation.Bessel Foundation.Rung2.DiamondEmergentMetric

noncomputable section

/-! ## Part 1: Over-Locked Vacuum Energy Monotonicity, Vilenkin Repulsion & Tolman–Laue Cancellation -/

section RepulsiveGravityAndTolman

/-- Microscopic Bessel CLR mean internal bond energy `U(K) = -K * R₀(K) = ⟨-K cos θ⟩`, where
`R₀(K) = I₁(K) / I₀(K)` is the continuous von Mises order parameter from `Foundation.Bessel`. -/
def clrBondEnergy (K : ℝ) : ℝ := -(K * R0 K)

/-- `I₁(0) = 0` (immediate from `∫₀^π cos θ dθ = sin π - sin 0 = 0`). -/
lemma I1_zero : I1 0 = 0 := by
  unfold I1
  have hcos : ∫ θ in (0 : ℝ)..π, Real.exp (0 * Real.cos θ) * Real.cos θ = 0 := by
    have hrew : (fun θ : ℝ => Real.exp (0 * Real.cos θ) * Real.cos θ) = Real.cos := by
      ext θ; simp
    rw [hrew, integral_cos]
    simp [Real.sin_pi, Real.sin_zero]
  rw [hcos, mul_zero]

/-- `R₀(0) = 0`. -/
lemma R0_zero : R0 0 = 0 := by
  unfold R0
  rw [I1_zero, zero_div]

/-- `R₀(K) > 0` for all `K > 0` (immediate from `I1_pos` and `I0_pos`). -/
lemma R0_pos_of_pos (K : ℝ) (hK : 0 < K) : 0 < R0 K :=
  div_pos (I1_pos K hK) (I0_pos K)

/-- `0 < 1 - R₀(K)²` for all `K > 0`, directly from `R0_deriv_pos` (`0 < 1 - R₀² - R₀/K`)
and `R₀(K) / K > 0`. -/
lemma one_sub_R0_sq_pos (K : ℝ) (hK : 0 < K) : 0 < 1 - R0 K ^ 2 := by
  have h1 : 0 < 1 - R0 K ^ 2 - R0 K / K := R0_deriv_pos K hK
  have h2 : 0 < R0 K / K := div_pos (R0_pos_of_pos K hK) hK
  linarith

/-- Exact derivative of the microscopic CLR mean internal bond energy `U(K) = -K R₀(K)` for
EVERY `K : ℝ` (including `K = 0` via `hasDerivAt_I1_second_moment`):
`U'(K) = -K (1 - R₀(K)²)`. -/
theorem clrBondEnergy_hasDerivAt (K : ℝ) :
    HasDerivAt clrBondEnergy (-(K * (1 - R0 K ^ 2))) K := by
  by_cases hK : K = 0
  · subst hK
    have hR0_deriv : HasDerivAt R0 ((I2c 0 * I0 0 - I1 0 * I1 0) / I0 0 ^ 2) 0 := by
      unfold R0
      exact (hasDerivAt_I1_second_moment 0).div (hasDerivAt_I0 0) (I0_pos 0).ne'
    have hprod := (hasDerivAt_id (0 : ℝ)).mul hR0_deriv
    have hneg := hprod.neg
    convert hneg using 1
    simp [R0_zero]
  · have hprod : HasDerivAt (fun x => x * R0 x) (1 * R0 K + K * (1 - R0 K ^ 2 - R0 K / K)) K :=
      (hasDerivAt_id K).mul (hasDerivAt_R0 K hK)
    have hneg : HasDerivAt (fun x => -(x * R0 x)) (-(1 * R0 K + K * (1 - R0 K ^ 2 - R0 K / K))) K :=
      hprod.neg
    convert hneg using 1
    field_simp [hK]
    ring

/-- Strictly negative derivative of `U(K) = -K R₀(K)` for every `K > 0`. -/
theorem clrBondEnergy_deriv_neg (K : ℝ) (hK : 0 < K) :
    -(K * (1 - R0 K ^ 2)) < 0 := by
  have hpos : 0 < K * (1 - R0 K ^ 2) := mul_pos hK (one_sub_R0_sq_pos K hK)
  linarith

/-- `U(K) = -K R₀(K)` is continuous everywhere on `ℝ`. -/
theorem continuous_clrBondEnergy : Continuous clrBondEnergy := by
  unfold clrBondEnergy
  exact (continuous_id.mul continuous_R0).neg

/-- `U(K) = -K R₀(K)` is STRICTLY DECREASING (`StrictAntiOn`) on `[0, ∞)`. -/
theorem clrBondEnergy_strictAntiOn : StrictAntiOn clrBondEnergy (Set.Ici (0 : ℝ)) := by
  refine strictAntiOn_of_deriv_neg (convex_Ici 0) continuous_clrBondEnergy.continuousOn ?_
  intro x hx
  rw [interior_Ici] at hx
  rw [(clrBondEnergy_hasDerivAt x).deriv]
  exact clrBondEnergy_deriv_neg x hx

/-- **`T1` Depletion Is an Energy Excess:** Weakening coherence (`0 ≤ K_dep < K_vac`)
strictly *raises* stored mean bond energy (`U(K_dep) - U(K_vac) > 0`), refuting naive
"depletion mass-deficit" intuition. -/
theorem t1_depletion_is_energy_excess {K_dep K_vac : ℝ}
    (hdep : 0 ≤ K_dep) (hlt : K_dep < K_vac) :
    0 < clrBondEnergy K_dep - clrBondEnergy K_vac := by
  have hvac : 0 ≤ K_vac := le_of_lt (lt_of_le_of_lt hdep hlt)
  have hanti : clrBondEnergy K_vac < clrBondEnergy K_dep :=
    clrBondEnergy_strictAntiOn hdep hvac hlt
  linarith

/-- **Over-Locking Is Casimir-Like Negative Vacuum Energy:** Stiffening coherence above
the ambient lock level (`0 ≤ K_vac < K_over`) strictly *lowers* mean bond energy below vacuum
(`U(K_over) - U(K_vac) < 0`). -/
theorem overlocked_is_negative_vacuum_energy {K_vac K_over : ℝ}
    (hvac : 0 ≤ K_vac) (hlt : K_vac < K_over) :
    clrBondEnergy K_over - clrBondEnergy K_vac < 0 := by
  have hover : 0 ≤ K_over := le_of_lt (lt_of_le_of_lt hvac hlt)
  have hanti : clrBondEnergy K_over < clrBondEnergy K_vac :=
    clrBondEnergy_strictAntiOn hvac hover hlt
  linarith

/-- Tolman active gravitational mass density `ρ_active = ρ + p_x + p_y + p_z` (in `c = 1` units). -/
def tolmanActiveDensity (ρ px py pz : ℝ) : ℝ := ρ + px + py + pz

/-- Weak Energy Condition (WEC) for a diagonal stress-energy tensor `(ρ, p_x, p_y, p_z)`:
nonnegative energy density and nonnegative `ρ + p_i` along every principal axis. -/
def satisfiesWEC (ρ px py pz : ℝ) : Prop :=
  0 ≤ ρ ∧ 0 ≤ ρ + px ∧ 0 ≤ ρ + py ∧ 0 ≤ ρ + pz

/-- **Vilenkin / Ipser–Sikivie Planar Coherent Tension Wall:** For any positive surface
tension `σ > 0`, a stretched 2D membrane `(ρ, p_x, p_y, p_z) = (σ, -σ, -σ, 0)` has strictly
positive energy density and satisfies the Weak Energy Condition, YET has strictly negative
Tolman active gravitational density `-σ < 0` (local repulsion with zero exotic negative mass),
opposite in sign to a matched pressureless dust wall `(σ, 0, 0, 0)`. -/
theorem vilenkin_wall_wec_and_negative_active_density {σ : ℝ} (hσ : 0 < σ) :
    satisfiesWEC σ (-σ) (-σ) 0 ∧
    tolmanActiveDensity σ (-σ) (-σ) 0 = -σ ∧
    tolmanActiveDensity σ (-σ) (-σ) 0 < 0 ∧
    tolmanActiveDensity σ 0 0 0 = σ ∧
    0 < tolmanActiveDensity σ 0 0 0 := by
  unfold satisfiesWEC tolmanActiveDensity
  refine ⟨⟨le_of_lt hσ, by linarith, by linarith, by linarith⟩, by ring, by linarith, by ring, by linarith⟩

/-- **Exact Spherical Hydrostatic Divergence Identity:** Whenever radial and tangential pressures
obey `r * p_r'(r) + 2 * (p_r(r) - p_t(r)) = 0` at `r` with `HasDerivAt p_r (p_r' r) r`,
the spherical pressure-trace density `r² (p_r(r) + 2 p_t(r))` is the exact derivative of
`r³ p_r(r)`. -/
theorem spherical_hydrostatic_pressure_trace_hasDerivAt
    (p_r p_r' p_t : ℝ → ℝ) (r : ℝ)
    (hderiv : HasDerivAt p_r (p_r' r) r)
    (heq : r * p_r' r + 2 * (p_r r - p_t r) = 0) :
    HasDerivAt (fun x => x ^ 3 * p_r x) (r ^ 2 * (p_r r + 2 * p_t r)) r := by
  have hcube : HasDerivAt (fun x : ℝ => x ^ 3) (3 * r ^ 2) r := by
    simpa using hasDerivAt_pow 3 r
  have hprod : HasDerivAt (fun x => x ^ 3 * p_r x) (3 * r ^ 2 * p_r r + r ^ 3 * p_r' r) r :=
    hcube.mul hderiv
  convert hprod using 1
  nlinarith [heq]

/-- **Tolman–Laue Closed Spherical Bubble Cancellation Theorem:** For any closed static
spherical shell on `Set.uIcc 0 R_max` with pointwise `HasDerivAt p_r (p_r' r) r`, exact
hydrostatic equilibrium `r * p_r'(r) + 2 * (p_r(r) - p_t(r)) = 0`, interval-integrable
`r² (p_r + 2 p_t)`, and vanishing exterior radial pressure `p_r(R_max) = 0`, the total spherical
volume integral of the pressure trace vanishes IDENTICALLY (`∫₀^{R_max} r² (p_r + 2 p_t) dr = 0`). -/
theorem tolman_laue_spherical_pressure_integral_zero
    (p_r p_r' p_t : ℝ → ℝ) (R_max : ℝ)
    (hderiv : ∀ r ∈ Set.uIcc (0 : ℝ) R_max, HasDerivAt p_r (p_r' r) r)
    (heq : ∀ r ∈ Set.uIcc (0 : ℝ) R_max, r * p_r' r + 2 * (p_r r - p_t r) = 0)
    (hint : IntervalIntegrable (fun r => r ^ 2 * (p_r r + 2 * p_t r)) volume 0 R_max)
    (hbc : p_r R_max = 0) :
    ∫ r in (0 : ℝ)..R_max, r ^ 2 * (p_r r + 2 * p_t r) = 0 := by
  have hF : ∀ r ∈ Set.uIcc (0 : ℝ) R_max,
      HasDerivAt (fun x => x ^ 3 * p_r x) (r ^ 2 * (p_r r + 2 * p_t r)) r :=
    fun r hr => spherical_hydrostatic_pressure_trace_hasDerivAt p_r p_r' p_t r (hderiv r hr) (heq r hr)
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hF hint]
  simp [hbc]

/-- **Tolman Active-Mass Reduction for Closed Hydrostatic Bubbles:** Under the hypotheses of
`tolman_laue_spherical_pressure_integral_zero`, the total spherical active gravitational mass
integral equals strictly the bare rest-mass integral `∫₀^{R_max} r² ρ(r) dr` (hence is
nonnegative whenever `0 ≤ R_max` and `0 ≤ ρ` on `[0, R_max]`, proving that locally negative
shell tension CANNOT make the far-field mass of a closed static bubble negative). -/
theorem tolman_closed_bubble_active_mass_eq_rest_mass
    (ρ p_r p_r' p_t : ℝ → ℝ) (R_max : ℝ)
    (hderiv : ∀ r ∈ Set.uIcc (0 : ℝ) R_max, HasDerivAt p_r (p_r' r) r)
    (heq : ∀ r ∈ Set.uIcc (0 : ℝ) R_max, r * p_r' r + 2 * (p_r r - p_t r) = 0)
    (hint_rho : IntervalIntegrable (fun r => r ^ 2 * ρ r) volume 0 R_max)
    (hint_p : IntervalIntegrable (fun r => r ^ 2 * (p_r r + 2 * p_t r)) volume 0 R_max)
    (hbc : p_r R_max = 0) :
    ∫ r in (0 : ℝ)..R_max, r ^ 2 * tolmanActiveDensity (ρ r) (p_r r) (p_t r) (p_t r)
      = ∫ r in (0 : ℝ)..R_max, r ^ 2 * ρ r := by
  have hrew : (fun r => r ^ 2 * tolmanActiveDensity (ρ r) (p_r r) (p_t r) (p_t r))
      = fun r => r ^ 2 * ρ r + r ^ 2 * (p_r r + 2 * p_t r) := by
    ext r
    unfold tolmanActiveDensity
    ring
  rw [hrew, intervalIntegral.integral_add hint_rho hint_p,
      tolman_laue_spherical_pressure_integral_zero p_r p_r' p_t R_max hderiv heq hint_p hbc,
      add_zero]

/-- Nonnegativity corollary: when `0 ≤ R_max` and `0 ≤ ρ` on `[0, R_max]`, the total exterior
active gravitational mass of any closed static hydrostatic bubble is nonnegative. -/
theorem tolman_closed_bubble_active_mass_nonneg
    (ρ p_r p_r' p_t : ℝ → ℝ) (R_max : ℝ) (hR : 0 ≤ R_max)
    (hρ : ∀ r ∈ Set.Icc (0 : ℝ) R_max, 0 ≤ ρ r)
    (hderiv : ∀ r ∈ Set.uIcc (0 : ℝ) R_max, HasDerivAt p_r (p_r' r) r)
    (heq : ∀ r ∈ Set.uIcc (0 : ℝ) R_max, r * p_r' r + 2 * (p_r r - p_t r) = 0)
    (hint_rho : IntervalIntegrable (fun r => r ^ 2 * ρ r) volume 0 R_max)
    (hint_p : IntervalIntegrable (fun r => r ^ 2 * (p_r r + 2 * p_t r)) volume 0 R_max)
    (hbc : p_r R_max = 0) :
    0 ≤ ∫ r in (0 : ℝ)..R_max, r ^ 2 * tolmanActiveDensity (ρ r) (p_r r) (p_t r) (p_t r) := by
  rw [tolman_closed_bubble_active_mass_eq_rest_mass ρ p_r p_r' p_t R_max hderiv heq hint_rho hint_p hbc]
  exact intervalIntegral.integral_nonneg hR (fun r hr => mul_nonneg (sq_nonneg r) (hρ r hr))

/-- Concrete smooth WEC-compliant polynomial hydrostatic tension bubble on `[0, 1]`:
`p_r(r) = (1 - r²)²`, `p_r'(r) = -4r(1 - r²)`, `p_t(r) = (1 - r²)(1 - 3r²)`, `ρ(r) = 2/5`.
Notice `min_r p_t(r) = -1/3`, so `ρ + p_t(r) = 3 (r² - 2/3)² + 1/15 ≥ 1/15 > 0` EVERYWHERE. -/
def bubblePr (r : ℝ) : ℝ := (1 - r ^ 2) ^ 2
def bubblePr' (r : ℝ) : ℝ := -(4 * r * (1 - r ^ 2))
def bubblePt (r : ℝ) : ℝ := (1 - r ^ 2) * (1 - 3 * r ^ 2)

lemma bubblePr_hasDerivAt (r : ℝ) : HasDerivAt bubblePr (bubblePr' r) r := by
  unfold bubblePr bubblePr'
  have hp : HasDerivAt (fun x : ℝ => x ^ 2) (2 * r) r := by simpa using hasDerivAt_pow 2 r
  have h1 : HasDerivAt (fun x : ℝ => (1 : ℝ) - x ^ 2) (0 - 2 * r) r :=
    (hasDerivAt_const r (1 : ℝ)).sub hp
  have h2 : HasDerivAt (fun x : ℝ => (1 - x ^ 2) ^ 2) (2 * (1 - r ^ 2) ^ 1 * (0 - 2 * r)) r :=
    h1.pow 2
  convert h2 using 1
  ring

lemma bubble_hydrostatic_eq (r : ℝ) : r * bubblePr' r + 2 * (bubblePr r - bubblePt r) = 0 := by
  unfold bubblePr bubblePr' bubblePt
  ring

lemma bubble_satisfiesWEC_everywhere (r : ℝ) :
    satisfiesWEC (2 / 5) (bubblePr r) (bubblePt r) (bubblePt r) := by
  unfold satisfiesWEC bubblePr bubblePt
  have hpt : (0 : ℝ) ≤ 2 / 5 + (1 - r ^ 2) * (1 - 3 * r ^ 2) := by
    nlinarith [sq_nonneg (r ^ 2 - 2 / 3)]
  exact ⟨by norm_num, by nlinarith [sq_nonneg (1 - r ^ 2)], hpt, hpt⟩

/-- Concrete non-vacuity WEC-compliant witness for the Tolman–Laue Closed Bubble Theorem on `[0, 1]`:
- Exact hydrostatic equilibrium everywhere and `p_r(1) = 0`;
- Global Weak Energy Condition (`∀ r : ℝ, satisfiesWEC (2/5) (p_r r) (p_t r) (p_t r)`) matching
  `EXP-LP-021` Part 2B;
- Strictly negative shell tension `p_t(3/4) = -77/256 < 0`;
- Strictly negative local active gravitational density at `r = 4/5` (`-83/625 < 0`) despite
  strictly positive rest mass `ρ = 2/5 > 0` and global WEC compliance;
- Exact zero spherical pressure-trace integral `= 0`;
- Strictly positive total exterior active gravitational mass `= 2/15 > 0`. -/
theorem concrete_hydrostatic_bubble_witness :
    (∀ r : ℝ, r * bubblePr' r + 2 * (bubblePr r - bubblePt r) = 0) ∧
    (∀ r : ℝ, satisfiesWEC (2 / 5) (bubblePr r) (bubblePt r) (bubblePt r)) ∧
    bubblePr 1 = 0 ∧
    bubblePt (3 / 4) = -(77 / 256) ∧
    tolmanActiveDensity (2 / 5) (bubblePr (4 / 5)) (bubblePt (4 / 5)) (bubblePt (4 / 5)) = -(83 / 625) ∧
    (∫ r in (0 : ℝ)..(1 : ℝ), r ^ 2 * (bubblePr r + 2 * bubblePt r)) = 0 ∧
    (∫ r in (0 : ℝ)..(1 : ℝ), r ^ 2 * tolmanActiveDensity (2 / 5) (bubblePr r) (bubblePt r) (bubblePt r)) = 2 / 15 := by
  have hint_p : IntervalIntegrable (fun r : ℝ => r ^ 2 * (bubblePr r + 2 * bubblePt r)) volume 0 1 :=
    (by unfold bubblePr bubblePt; fun_prop :
      Continuous fun r : ℝ => r ^ 2 * (bubblePr r + 2 * bubblePt r)).intervalIntegrable _ _
  have hint_rho : IntervalIntegrable (fun r : ℝ => r ^ 2 * ((2 : ℝ) / 5)) volume 0 1 :=
    (by fun_prop : Continuous fun r : ℝ => r ^ 2 * ((2 : ℝ) / 5)).intervalIntegrable _ _
  have hp_zero : ∫ r in (0 : ℝ)..(1 : ℝ), r ^ 2 * (bubblePr r + 2 * bubblePt r) = 0 :=
    tolman_laue_spherical_pressure_integral_zero bubblePr bubblePr' bubblePt 1
      (fun r _ => bubblePr_hasDerivAt r) (fun r _ => bubble_hydrostatic_eq r) hint_p
      (by unfold bubblePr; norm_num)
  have hact_eq : ∫ r in (0 : ℝ)..(1 : ℝ), r ^ 2 * tolmanActiveDensity (2 / 5) (bubblePr r) (bubblePt r) (bubblePt r)
      = ∫ r in (0 : ℝ)..(1 : ℝ), r ^ 2 * ((2 : ℝ) / 5) :=
    tolman_closed_bubble_active_mass_eq_rest_mass (fun _ => 2 / 5) bubblePr bubblePr' bubblePt 1
      (fun r _ => bubblePr_hasDerivAt r) (fun r _ => bubble_hydrostatic_eq r) hint_rho hint_p
      (by unfold bubblePr; norm_num)
  have hrho_val : ∫ r in (0 : ℝ)..(1 : ℝ), r ^ 2 * ((2 : ℝ) / 5) = 2 / 15 := by
    have hF : ∀ r ∈ Set.uIcc (0 : ℝ) 1,
        HasDerivAt (fun x : ℝ => 2 * x ^ 3 / 15) (r ^ 2 * ((2 : ℝ) / 5)) r := by
      intro r _
      have hp : HasDerivAt (fun x : ℝ => x ^ 3) (3 * r ^ 2) r := by simpa using hasDerivAt_pow 3 r
      convert (hp.const_mul (2 : ℝ)).div_const (15 : ℝ) using 1
      ring
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hF hint_rho]
    norm_num
  refine ⟨bubble_hydrostatic_eq, bubble_satisfiesWEC_everywhere, ?_, ?_, ?_, hp_zero, by rw [hact_eq, hrho_val]⟩
  · unfold bubblePr; norm_num
  · unfold bubblePt; norm_num
  · unfold tolmanActiveDensity bubblePr bubblePt; norm_num

/-- **Master Packaged Theorem 1 (Module 34):** Unifies exact Bessel CLR mean internal bond energy
monotonicity (`T1` depletion energy excess vs. over-locked negative vacuum energy),
Vilenkin planar tension-wall repulsion under WEC, closed spherical hydrostatic Tolman–Laue
cancellation (plus active-mass nonnegativity for `ρ ≥ 0`), and the concrete WEC-compliant
polynomial bubble witness. -/
theorem repulsive_gravity_energy_monotonicity_vilenkin_and_tolman_cancellation :
    -- (1a) Microscopic Bessel CLR mean internal bond energy U(K) = -K R₀(K)
    ((∀ K : ℝ, HasDerivAt clrBondEnergy (-(K * (1 - R0 K ^ 2))) K) ∧
     (∀ K : ℝ, 0 < K → -(K * (1 - R0 K ^ 2)) < 0) ∧
     StrictAntiOn clrBondEnergy (Set.Ici (0 : ℝ)) ∧
     (∀ {K_dep K_vac : ℝ}, 0 ≤ K_dep → K_dep < K_vac →
        0 < clrBondEnergy K_dep - clrBondEnergy K_vac) ∧
     (∀ {K_vac K_over : ℝ}, 0 ≤ K_vac → K_vac < K_over →
        clrBondEnergy K_over - clrBondEnergy K_vac < 0)) ∧
    -- (1b) Vilenkin planar tension wall under WEC
    (∀ {σ : ℝ}, 0 < σ →
      satisfiesWEC σ (-σ) (-σ) 0 ∧
      tolmanActiveDensity σ (-σ) (-σ) 0 = -σ ∧
      tolmanActiveDensity σ (-σ) (-σ) 0 < 0 ∧
      tolmanActiveDensity σ 0 0 0 = σ ∧
      0 < tolmanActiveDensity σ 0 0 0) ∧
    -- (1c) Closed hydrostatic spherical bubble Tolman–Laue cancellation & nonnegativity
    (∀ (ρ p_r p_r' p_t : ℝ → ℝ) (R_max : ℝ),
      (∀ r ∈ Set.uIcc (0 : ℝ) R_max, HasDerivAt p_r (p_r' r) r) →
      (∀ r ∈ Set.uIcc (0 : ℝ) R_max, r * p_r' r + 2 * (p_r r - p_t r) = 0) →
      IntervalIntegrable (fun r => r ^ 2 * ρ r) volume 0 R_max →
      IntervalIntegrable (fun r => r ^ 2 * (p_r r + 2 * p_t r)) volume 0 R_max →
      p_r R_max = 0 →
      (∫ r in (0 : ℝ)..R_max, r ^ 2 * (p_r r + 2 * p_t r)) = 0 ∧
      (∫ r in (0 : ℝ)..R_max, r ^ 2 * tolmanActiveDensity (ρ r) (p_r r) (p_t r) (p_t r))
        = ∫ r in (0 : ℝ)..R_max, r ^ 2 * ρ r ∧
      (0 ≤ R_max → (∀ r ∈ Set.Icc (0 : ℝ) R_max, 0 ≤ ρ r) →
        0 ≤ ∫ r in (0 : ℝ)..R_max, r ^ 2 * tolmanActiveDensity (ρ r) (p_r r) (p_t r) (p_t r))) ∧
    -- (1d) Concrete WEC-compliant smooth hydrostatic bubble witness
    ((∀ r : ℝ, r * bubblePr' r + 2 * (bubblePr r - bubblePt r) = 0) ∧
      (∀ r : ℝ, satisfiesWEC (2 / 5) (bubblePr r) (bubblePt r) (bubblePt r)) ∧
      bubblePr 1 = 0 ∧
      bubblePt (3 / 4) = -(77 / 256) ∧
      tolmanActiveDensity (2 / 5) (bubblePr (4 / 5)) (bubblePt (4 / 5)) (bubblePt (4 / 5)) = -(83 / 625) ∧
      (∫ r in (0 : ℝ)..(1 : ℝ), r ^ 2 * (bubblePr r + 2 * bubblePt r)) = 0 ∧
      (∫ r in (0 : ℝ)..(1 : ℝ), r ^ 2 * tolmanActiveDensity (2 / 5) (bubblePr r) (bubblePt r) (bubblePt r)) = 2 / 15) := by
  refine ⟨?_, ?_, ?_, concrete_hydrostatic_bubble_witness⟩
  · exact ⟨clrBondEnergy_hasDerivAt, clrBondEnergy_deriv_neg, clrBondEnergy_strictAntiOn,
      fun hdep hlt => t1_depletion_is_energy_excess hdep hlt,
      fun hvac hlt => overlocked_is_negative_vacuum_energy hvac hlt⟩
  · intro σ hσ
    exact vilenkin_wall_wec_and_negative_active_density hσ
  · intro ρ p_r p_r' p_t R_max hderiv heq hint_rho hint_p hbc
    exact ⟨tolman_laue_spherical_pressure_integral_zero p_r p_r' p_t R_max hderiv heq hint_p hbc,
      tolman_closed_bubble_active_mass_eq_rest_mass ρ p_r p_r' p_t R_max hderiv heq hint_rho hint_p hbc,
      fun hR hρ => tolman_closed_bubble_active_mass_nonneg ρ p_r p_r' p_t R_max hR hρ hderiv heq hint_rho hint_p hbc⟩

end RepulsiveGravityAndTolman

/-! ## Part 2: 3D Diamond Exact Quartic Dispersion Limit, Static SU(2) Ceiling,
    Horizon Quench / Photon-Sphere Criterion & Coherence-Budget Sequestering -/

section AnisotropyCeilingHorizonsAndSequestering

/-! ### Elementary 5th-Order Sine Taylor Bounds & Quartic Trig Limits (For Exact `O(k⁴)` Bridge) -/

private lemma nonneg_of_hasDerivAt_nonneg {f f' : ℝ → ℝ}
    (hf : ∀ t, HasDerivAt f (f' t) t) (h0 : f 0 = 0)
    (hpos : ∀ t, 0 ≤ t → 0 ≤ f' t) {x : ℝ} (hx : 0 ≤ x) : 0 ≤ f x := by
  have hmono : MonotoneOn f (Set.Ici 0) :=
    monotoneOn_of_deriv_nonneg (convex_Ici 0)
      (fun t _ => (hf t).continuousAt.continuousWithinAt)
      (fun t _ => (hf t).differentiableAt.differentiableWithinAt)
      (fun t ht => by
        rw [(hf t).deriv]
        exact hpos t (le_of_lt (by simpa [interior_Ici] using ht)))
  have := hmono Set.self_mem_Ici hx hx
  linarith

private lemma sin_ge_cube_nonneg {x : ℝ} (hx : 0 ≤ x) : x - x ^ 3 / 6 ≤ Real.sin x := by
  have h : 0 ≤ (fun t => Real.sin t - (t - t ^ 3 / 6)) x :=
    nonneg_of_hasDerivAt_nonneg
      (f := fun t => Real.sin t - (t - t ^ 3 / 6)) (f' := fun t => Real.cos t - (1 - t ^ 2 / 2))
      (fun t => by
        have hp : HasDerivAt (fun s : ℝ => s ^ 3 / 6) (t ^ 2 / 2) t := by
          convert ((hasDerivAt_pow 3 t).div_const 6) using 1; ring
        exact (Real.hasDerivAt_sin t).fun_sub ((hasDerivAt_id t).fun_sub hp))
      (by simp) (fun t _ => by linarith [Real.one_sub_sq_div_two_le_cos (x := t)]) hx
  linarith

private lemma cos_le_quartic_nonneg {x : ℝ} (hx : 0 ≤ x) :
    Real.cos x ≤ 1 - x ^ 2 / 2 + x ^ 4 / 24 := by
  have h : 0 ≤ (fun t => (1 - t ^ 2 / 2 + t ^ 4 / 24) - Real.cos t) x :=
    nonneg_of_hasDerivAt_nonneg
      (f := fun t => (1 - t ^ 2 / 2 + t ^ 4 / 24) - Real.cos t)
      (f' := fun t => Real.sin t - (t - t ^ 3 / 6))
      (fun t => by
        have hp2 : HasDerivAt (fun s : ℝ => s ^ 2 / 2) t t := by
          convert ((hasDerivAt_pow 2 t).div_const 2) using 1; ring
        have hp4 : HasDerivAt (fun s : ℝ => s ^ 4 / 24) (t ^ 3 / 6) t := by
          convert ((hasDerivAt_pow 4 t).div_const 24) using 1; ring
        convert (((hasDerivAt_const t (1 : ℝ)).fun_sub hp2).fun_add hp4).fun_sub
          (Real.hasDerivAt_cos t) using 1
        ring)
      (by simp) (fun t ht => by linarith [sin_ge_cube_nonneg ht]) hx
  linarith

private lemma sin_le_quintic_nonneg {x : ℝ} (hx : 0 ≤ x) :
    Real.sin x ≤ x - x ^ 3 / 6 + x ^ 5 / 120 := by
  have h : 0 ≤ (fun t => (t - t ^ 3 / 6 + t ^ 5 / 120) - Real.sin t) x :=
    nonneg_of_hasDerivAt_nonneg
      (f := fun t => (t - t ^ 3 / 6 + t ^ 5 / 120) - Real.sin t)
      (f' := fun t => (1 - t ^ 2 / 2 + t ^ 4 / 24) - Real.cos t)
      (fun t => by
        have hp3 : HasDerivAt (fun s : ℝ => s ^ 3 / 6) (t ^ 2 / 2) t := by
          convert ((hasDerivAt_pow 3 t).div_const 6) using 1; ring
        have hp5 : HasDerivAt (fun s : ℝ => s ^ 5 / 120) (t ^ 4 / 24) t := by
          convert ((hasDerivAt_pow 5 t).div_const 120) using 1; ring
        convert (((hasDerivAt_id t).fun_sub hp3).fun_add hp5).fun_sub
          (Real.hasDerivAt_sin t) using 1)
      (by simp) (fun t ht => by linarith [cos_le_quartic_nonneg ht]) hx
  linarith

private lemma sin_div_x_bounds {x : ℝ} (hx : x ≠ 0) :
    1 - x ^ 2 / 6 ≤ Real.sin x / x ∧ Real.sin x / x ≤ 1 := by
  rcases lt_or_gt_of_ne hx with hlt | hgt
  · have hpos : 0 < -x := neg_pos.mpr hlt
    have hlo := sin_ge_cube_nonneg hpos.le
    have hhi : Real.sin (-x) ≤ -x := Real.sin_le hpos.le
    rw [Real.sin_neg] at hlo hhi
    have heq : Real.sin x / x = (-Real.sin x) / (-x) := by field_simp [hx]
    rw [heq]
    constructor
    · rw [le_div_iff₀ hpos]; nlinarith
    · rw [div_le_iff₀ hpos]; linarith
  · have hlo := sin_ge_cube_nonneg hgt.le
    have hhi : Real.sin x ≤ x := Real.sin_le hgt.le
    constructor
    · rw [le_div_iff₀ hgt]; nlinarith
    · rw [div_le_iff₀ hgt]; linarith

private lemma sub_sin_div_cube_bounds {x : ℝ} (hx : x ≠ 0) :
    1 / 6 - x ^ 2 / 120 ≤ (x - Real.sin x) / x ^ 3 ∧ (x - Real.sin x) / x ^ 3 ≤ 1 / 6 := by
  rcases lt_or_gt_of_ne hx with hlt | hgt
  · have hpos : 0 < -x := neg_pos.mpr hlt
    have hpos3 : 0 < (-x) ^ 3 := pow_pos hpos 3
    have hlo := sin_ge_cube_nonneg hpos.le
    have hhi := sin_le_quintic_nonneg hpos.le
    rw [Real.sin_neg] at hlo hhi
    have heq : (x - Real.sin x) / x ^ 3 = ((-x) - (-Real.sin x)) / (-x) ^ 3 := by
      field_simp [hx]; ring
    rw [heq]
    constructor
    · rw [le_div_iff₀ hpos3]
      have h5 : (-x) ^ 5 = (-x) ^ 3 * x ^ 2 := by ring
      nlinarith [h5]
    · rw [div_le_iff₀ hpos3]; nlinarith
  · have hpos3 : 0 < x ^ 3 := pow_pos hgt 3
    have hlo := sin_ge_cube_nonneg hgt.le
    have hhi := sin_le_quintic_nonneg hgt.le
    constructor
    · rw [le_div_iff₀ hpos3]
      have h5 : x ^ 5 = x ^ 3 * x ^ 2 := by ring
      nlinarith [h5]
    · rw [div_le_iff₀ hpos3]; nlinarith

private lemma tendsto_sin_div_x :
    Tendsto (fun x : ℝ => Real.sin x / x) (𝓝[≠] (0 : ℝ)) (𝓝 (1 : ℝ)) := by
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le'
    (g := fun x : ℝ => (1 : ℝ) - x ^ 2 / 6) (h := fun _ : ℝ => (1 : ℝ)) ?_ tendsto_const_nhds ?_ ?_
  · have hc : Continuous fun x : ℝ => (1 : ℝ) - x ^ 2 / 6 := by fun_prop
    have h0 : Tendsto (fun x : ℝ => (1 : ℝ) - x ^ 2 / 6) (𝓝 (0 : ℝ)) (𝓝 ((1 : ℝ) - 0 ^ 2 / 6)) :=
      hc.tendsto 0
    norm_num at h0
    exact h0.mono_left nhdsWithin_le_nhds
  · filter_upwards [self_mem_nhdsWithin] with x hx
    exact (sin_div_x_bounds hx).1
  · filter_upwards [self_mem_nhdsWithin] with x hx
    exact (sin_div_x_bounds hx).2

private lemma tendsto_sub_sin_div_cube :
    Tendsto (fun x : ℝ => (x - Real.sin x) / x ^ 3) (𝓝[≠] (0 : ℝ)) (𝓝 ((1 : ℝ) / 6)) := by
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le'
    (g := fun x : ℝ => (1 : ℝ) / 6 - x ^ 2 / 120) (h := fun _ : ℝ => (1 : ℝ) / 6)
    ?_ tendsto_const_nhds ?_ ?_
  · have hc : Continuous fun x : ℝ => (1 : ℝ) / 6 - x ^ 2 / 120 := by fun_prop
    have h0 : Tendsto (fun x : ℝ => (1 : ℝ) / 6 - x ^ 2 / 120) (𝓝 (0 : ℝ))
        (𝓝 ((1 : ℝ) / 6 - 0 ^ 2 / 120)) := hc.tendsto 0
    norm_num at h0
    exact h0.mono_left nhdsWithin_le_nhds
  · filter_upwards [self_mem_nhdsWithin] with x hx
    exact (sub_sin_div_cube_bounds hx).1
  · filter_upwards [self_mem_nhdsWithin] with x hx
    exact (sub_sin_div_cube_bounds hx).2

private lemma tendsto_sq_sub_sin_sq_div_pow_four :
    Tendsto (fun x : ℝ => (x ^ 2 - Real.sin x ^ 2) / x ^ 4) (𝓝[≠] (0 : ℝ)) (𝓝 ((1 : ℝ) / 3)) := by
  have hmul : Tendsto (fun x : ℝ => ((x - Real.sin x) / x ^ 3) * (1 + Real.sin x / x))
      (𝓝[≠] (0 : ℝ)) (𝓝 (((1 : ℝ) / 6) * (1 + 1))) :=
    tendsto_sub_sin_div_cube.mul (tendsto_const_nhds.add tendsto_sin_div_x)
  have heq : (fun x : ℝ => ((x - Real.sin x) / x ^ 3) * (1 + Real.sin x / x))
      =ᶠ[𝓝[≠] (0 : ℝ)] (fun x : ℝ => (x ^ 2 - Real.sin x ^ 2) / x ^ 4) := by
    filter_upwards [self_mem_nhdsWithin] with x hx
    have hx' : x ≠ 0 := hx
    field_simp [hx']
    ring
  have hlim : (((1 : ℝ) / 6) * (1 + 1)) = (1 : ℝ) / 3 := by norm_num
  rw [hlim] at hmul
  exact hmul.congr' heq

private lemma tendsto_scaled_sin_sq_div_sq (u : ℝ) :
    Tendsto (fun t : ℝ => Real.sin (t * u) ^ 2 / t ^ 2) (𝓝[≠] (0 : ℝ)) (𝓝 (u ^ 2)) := by
  by_cases hu : u = 0
  · subst hu
    simp
  · have hcomp : Tendsto (fun t : ℝ => t * u) (𝓝[≠] (0 : ℝ)) (𝓝[≠] (0 : ℝ)) := by
      rw [tendsto_nhdsWithin_iff]
      refine ⟨?_, ?_⟩
      · have hc : Continuous fun t : ℝ => t * u := by fun_prop
        have h0 : Tendsto (fun t : ℝ => t * u) (𝓝 (0 : ℝ)) (𝓝 ((0 : ℝ) * u)) := hc.tendsto 0
        rw [zero_mul] at h0
        exact h0.mono_left nhdsWithin_le_nhds
      · filter_upwards [self_mem_nhdsWithin] with t ht
        exact mul_ne_zero ht hu
    have hsq : Tendsto (fun t : ℝ => u ^ 2 * (Real.sin (t * u) / (t * u)) ^ 2)
        (𝓝[≠] (0 : ℝ)) (𝓝 (u ^ 2 * 1 ^ 2)) :=
      tendsto_const_nhds.mul ((tendsto_sin_div_x.comp hcomp).pow 2)
    have heq : (fun t : ℝ => u ^ 2 * (Real.sin (t * u) / (t * u)) ^ 2)
        =ᶠ[𝓝[≠] (0 : ℝ)] (fun t : ℝ => Real.sin (t * u) ^ 2 / t ^ 2) := by
      filter_upwards [self_mem_nhdsWithin] with t ht
      have ht' : t ≠ 0 := ht
      field_simp [ht', hu]
    simpa using hsq.congr' heq

private lemma tendsto_scaled_sq_sub_sin_sq_div_pow_four (u : ℝ) :
    Tendsto (fun t : ℝ => ((t * u) ^ 2 - Real.sin (t * u) ^ 2) / t ^ 4)
      (𝓝[≠] (0 : ℝ)) (𝓝 (u ^ 4 / 3)) := by
  by_cases hu : u = 0
  · subst hu
    simp
  · have hcomp : Tendsto (fun t : ℝ => t * u) (𝓝[≠] (0 : ℝ)) (𝓝[≠] (0 : ℝ)) := by
      rw [tendsto_nhdsWithin_iff]
      refine ⟨?_, ?_⟩
      · have hc : Continuous fun t : ℝ => t * u := by fun_prop
        have h0 : Tendsto (fun t : ℝ => t * u) (𝓝 (0 : ℝ)) (𝓝 ((0 : ℝ) * u)) := hc.tendsto 0
        rw [zero_mul] at h0
        exact h0.mono_left nhdsWithin_le_nhds
      · filter_upwards [self_mem_nhdsWithin] with t ht
        exact mul_ne_zero ht hu
    have hlim : Tendsto (fun t : ℝ => u ^ 4 * (((t * u) ^ 2 - Real.sin (t * u) ^ 2) / (t * u) ^ 4))
        (𝓝[≠] (0 : ℝ)) (𝓝 (u ^ 4 * ((1 : ℝ) / 3))) :=
      tendsto_const_nhds.mul (tendsto_sq_sub_sin_sq_div_pow_four.comp hcomp)
    have heq : (fun t : ℝ => u ^ 4 * (((t * u) ^ 2 - Real.sin (t * u) ^ 2) / (t * u) ^ 4))
        =ᶠ[𝓝[≠] (0 : ℝ)] (fun t : ℝ => ((t * u) ^ 2 - Real.sin (t * u) ^ 2) / t ^ 4) := by
      filter_upwards [self_mem_nhdsWithin] with t ht
      have ht' : t ≠ 0 := ht
      field_simp [ht', hu]
    have hrhs : u ^ 4 * ((1 : ℝ) / 3) = u ^ 4 / 3 := by ring
    rw [hrhs] at hlim
    exact hlim.congr' heq

/-- Euclidean squared norm of `k : Fin 3 → ℝ`. -/
def normSq3 (k : Fin 3 → ℝ) : ℝ := k 0 ^ 2 + k 1 ^ 2 + k 2 ^ 2

/-- Cubic-harmonic quartic anisotropy invariant `H₄(k) = k_x² k_y² + k_y² k_z² + k_z² k_x²`. -/
def cubicH4 (k : Fin 3 → ℝ) : ℝ :=
  k 0 ^ 2 * k 1 ^ 2 + k 1 ^ 2 * k 2 ^ 2 + k 2 ^ 2 * k 0 ^ 2

/-- Exact 3D diamond quartic acoustic dispersion coefficient
`ξ₄(k) = 1/12 + (1/3)(k_x² k_y² + k_y² k_z² + k_z² k_x²)` (`EXP-LP-020` Gate 1). -/
def diamondQuarticCoeff (k : Fin 3 → ℝ) : ℝ :=
  (1 : ℝ) / 12 + (1 : ℝ) / 3 * cubicH4 k

/-- Half the FCC nearest-neighbor pair difference `(δ_a - δ_b) / 2` for the 6 pairs of
Module 29B (`diamondFccPair`). -/
def fccHalfPairDot (p : Fin 6) (k : Fin 3 → ℝ) : ℝ :=
  ((1 : ℝ) / 2) * ∑ μ : Fin 3,
    (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ

/-- **Exact FCC 6-Pair Second-Moment Identity:**
`∑ p : Fin 6, fccHalfPairDot p k ^ 2 = 4 * normSq3 k` for EVERY `k ∈ ℝ³`. -/
theorem diamond_fcc_second_moment_identity (k : Fin 3 → ℝ) :
    ∑ p : Fin 6, fccHalfPairDot p k ^ 2 = 4 * normSq3 k := by
  simp only [Fin.sum_univ_six, Fin.sum_univ_three, fccHalfPairDot, diamondFccPair,
    diamondBondVec, Foundation.Rung2.δ, normSq3,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two]
  norm_num
  ring

/-- **Exact FCC 6-Pair Fourth-Moment Identity (Bridge to Module 29B):**
Summing `((δ_a - δ_b) · k / 2)⁴` over all 6 tetrahedral bond pairs `diamondFccPair` yields
identically `4 ‖k‖⁴ + 4 H₄(k)` for EVERY `k ∈ ℝ³`. -/
theorem diamond_fcc_fourth_moment_identity (k : Fin 3 → ℝ) :
    ∑ p : Fin 6, fccHalfPairDot p k ^ 4 = 4 * normSq3 k ^ 2 + 4 * cubicH4 k := by
  simp only [Fin.sum_univ_six, Fin.sum_univ_three, fccHalfPairDot, diamondFccPair,
    diamondBondVec, Foundation.Rung2.δ, normSq3, cubicH4,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two]
  norm_num
  ring

/-- **Exact `[100]` Closed-Form Structure Factor & Acoustic Dispersion on Module 29B:**
Along `k = ![q, 0, 0]`, `diamondStructFactorNormSq a_lat k = 16 cos²(a_lat q)` and
`diamondAcousticOmegaSq I₀ K₀ a_lat k = (4 K₀ / I₀) (1 - |cos(a_lat q)|)`. -/
theorem diamond_100_closed_form (I₀ K₀ a_lat q : ℝ) :
    diamondStructFactorNormSq a_lat ![q, 0, 0] = 16 * Real.cos (a_lat * q) ^ 2 ∧
    diamondAcousticOmegaSq I₀ K₀ a_lat ![q, 0, 0]
      = (4 * K₀ / I₀) * (1 - |Real.cos (a_lat * q)|) := by
  have hre : diamondStructFactorRe a_lat ![q, 0, 0] = 4 * Real.cos (a_lat * q) := by
    simp only [diamondStructFactorRe, Fin.sum_univ_four, Fin.sum_univ_three,
      diamondBondVec, Foundation.Rung2.δ,
      Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two]
    norm_num
    ring
  have him : diamondStructFactorIm a_lat ![q, 0, 0] = 0 := by
    simp only [diamondStructFactorIm, Fin.sum_univ_four, Fin.sum_univ_three,
      diamondBondVec, Foundation.Rung2.δ,
      Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two]
    norm_num
  have hns : diamondStructFactorNormSq a_lat ![q, 0, 0] = 16 * Real.cos (a_lat * q) ^ 2 := by
    rw [diamondStructFactorNormSq, hre, him]
    ring
  refine ⟨hns, ?_⟩
  have habs : diamondStructFactorAbs a_lat ![q, 0, 0] = 4 * |Real.cos (a_lat * q)| := by
    rw [diamondStructFactorAbs, hns]
    have hsq : 16 * Real.cos (a_lat * q) ^ 2 = (4 * Real.cos (a_lat * q)) ^ 2 := by ring
    rw [hsq, Real.sqrt_sq_eq_abs, abs_mul, abs_of_pos (by norm_num : (0 : ℝ) < 4)]
  rw [diamondAcousticOmegaSq, habs]
  ring

/-- **Exact Universal `O(k⁴)` Quartic Dispersion Limit Bridge on ALL of `S²`:**
Directly from Module 29B's `diamondAcousticOmegaSq` and `diamondAcousticPhaseSpeed`, for EVERY
`I₀ > 0, K₀ > 0, a_lat > 0` and EVERY unit wavevector `k ∈ S²` (`normSq3 k = 1`), the exact
normalized fourth-order dispersion defect `(c_◇² t² - ω_-²(t k)) / (c_◇² a_lat² t⁴)` converges
as `t → 0` (`𝓝[≠] 0`) to `diamondQuarticCoeff k = 1/12 + (1/3) H₄(k)`. -/
theorem diamond_acoustic_quartic_dispersion_limit
    (I₀ K₀ a_lat : ℝ) (hI : 0 < I₀) (hK : 0 < K₀) (ha : 0 < a_lat)
    (k : Fin 3 → ℝ) (hk : normSq3 k = 1) :
    let c := diamondAcousticPhaseSpeed I₀ K₀ a_lat
    Tendsto
      (fun t : ℝ =>
        (c ^ 2 * t ^ 2 - diamondAcousticOmegaSq I₀ K₀ a_lat (fun μ => t * k μ)) /
          (c ^ 2 * a_lat ^ 2 * t ^ 4))
      (𝓝[≠] (0 : ℝ)) (𝓝 (diamondQuarticCoeff k)) := by
  dsimp only
  set c := diamondAcousticPhaseSpeed I₀ K₀ a_lat
  have hc_sq : c ^ 2 = 2 * K₀ * a_lat ^ 2 / I₀ := by
    change (diamondAcousticPhaseSpeed I₀ K₀ a_lat) ^ 2 = _
    unfold diamondAcousticPhaseSpeed
    rw [mul_pow, Real.sq_sqrt (by positivity : (0 : ℝ) ≤ 2 * K₀ / I₀)]
    field_simp [hI.ne']
  -- Define S(t) = |f(a_lat, t k)|, A(t) = 4 - S(t), X(t) = 4 ∑ sin²(a_lat t u_p)
  let S : ℝ → ℝ := fun t => diamondStructFactorAbs a_lat (fun μ => t * k μ)
  let A : ℝ → ℝ := fun t => 4 - S t
  let X : ℝ → ℝ := fun t => 4 * ∑ p : Fin 6, Real.sin (t * (a_lat * fccHalfPairDot p k)) ^ 2
  have hS_props : ∀ t : ℝ,
      diamondStructFactorNormSq a_lat (fun μ => t * k μ) = 16 - X t ∧
      0 ≤ S t ∧ S t ≤ 4 := by
    intro t
    have h29 := diamond_bipartite_bloch_dispersion_relaxed_metric_limit_and_minkowski_instantiation.1.2.2.1 a_lat (fun μ => t * k μ)
    refine ⟨?_, h29.2.2.1, h29.2.2.2⟩
    rw [h29.2.1]
    congr 1; congr 1
    refine Finset.sum_congr rfl fun p _ => ?_
    congr 1; congr 1
    unfold fccHalfPairDot
    rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, Finset.sum_div, Finset.mul_sum]
    refine Finset.sum_congr rfl fun μ _ => by ring
  have hS_sq : ∀ t : ℝ, S t ^ 2 = 16 - X t := by
    intro t
    have hnn : 0 ≤ diamondStructFactorNormSq a_lat (fun μ => t * k μ) := by
      unfold diamondStructFactorNormSq; positivity
    have hsq : S t ^ 2 = diamondStructFactorNormSq a_lat (fun μ => t * k μ) := Real.sq_sqrt hnn
    rw [hsq, (hS_props t).1]
  have hA_eq : ∀ t : ℝ, A t = X t / (4 + S t) := by
    intro t
    have hpos : 0 < 4 + S t := by linarith [(hS_props t).2.1]
    rw [eq_div_iff hpos.ne']
    have hsq := hS_sq t
    change (4 - S t) * (4 + S t) = X t
    nlinarith
  -- Continuity of S(t) and S(t) → 4 as t → 0
  have hS_cont : Continuous S := by
    change Continuous (fun t => Real.sqrt ((∑ a : Fin 4, Real.cos (a_lat * ∑ μ : Fin 3, diamondBondVec a μ * (t * k μ))) ^ 2 +
      (∑ a : Fin 4, Real.sin (a_lat * ∑ μ : Fin 3, diamondBondVec a μ * (t * k μ))) ^ 2))
    fun_prop
  have hS_zero : S 0 = 4 := by
    have h0 := (diamond_bipartite_bloch_dispersion_relaxed_metric_limit_and_minkowski_instantiation.1.2.2.2.1 I₀ K₀ a_lat hI hK).1
    have hfun : (fun μ : Fin 3 => (0 : ℝ) * k μ) = (0 : Fin 3 → ℝ) := by ext μ; simp
    change diamondStructFactorAbs a_lat (fun μ => (0 : ℝ) * k μ) = 4
    rw [hfun, h0]
  have hS_lim : Tendsto S (𝓝[≠] (0 : ℝ)) (𝓝 4) := by
    have h0 : Tendsto S (𝓝 (0 : ℝ)) (𝓝 (S 0)) := hS_cont.tendsto 0
    rw [hS_zero] at h0
    exact h0.mono_left nhdsWithin_le_nhds
  -- Limit of X(t) / t² → 16 a_lat²
  have hsum2 : ∑ p : Fin 6, (a_lat * fccHalfPairDot p k) ^ 2 = 4 * a_lat ^ 2 := by
    have hrew : (∑ p : Fin 6, (a_lat * fccHalfPairDot p k) ^ 2)
        = a_lat ^ 2 * ∑ p : Fin 6, fccHalfPairDot p k ^ 2 := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun p _ => by ring
    rw [hrew, diamond_fcc_second_moment_identity k, hk]
    ring
  have hX_div2 : Tendsto (fun t : ℝ => X t / t ^ 2) (𝓝[≠] (0 : ℝ)) (𝓝 (16 * a_lat ^ 2)) := by
    have hsum_lim : Tendsto (fun t : ℝ => 4 * ∑ p : Fin 6, Real.sin (t * (a_lat * fccHalfPairDot p k)) ^ 2 / t ^ 2)
        (𝓝[≠] (0 : ℝ)) (𝓝 (4 * ∑ p : Fin 6, (a_lat * fccHalfPairDot p k) ^ 2)) :=
      tendsto_const_nhds.mul (tendsto_finsetSum Finset.univ fun p _ =>
        tendsto_scaled_sin_sq_div_sq (a_lat * fccHalfPairDot p k))
    have heq : (fun t : ℝ => 4 * ∑ p : Fin 6, Real.sin (t * (a_lat * fccHalfPairDot p k)) ^ 2 / t ^ 2)
        =ᶠ[𝓝[≠] (0 : ℝ)] (fun t : ℝ => X t / t ^ 2) := by
      filter_upwards [self_mem_nhdsWithin] with t _ht
      simp only [X, ← Finset.sum_div]
      ring
    rw [hsum2, show 4 * (4 * a_lat ^ 2) = 16 * a_lat ^ 2 by ring] at hsum_lim
    exact hsum_lim.congr' heq
  -- Limit of A(t) / t² → 2 a_lat²
  have hA_div2 : Tendsto (fun t : ℝ => A t / t ^ 2) (𝓝[≠] (0 : ℝ)) (𝓝 (2 * a_lat ^ 2)) := by
    have hdiv : Tendsto (fun t : ℝ => (X t / t ^ 2) / (4 + S t))
        (𝓝[≠] (0 : ℝ)) (𝓝 ((16 * a_lat ^ 2) / (4 + 4))) :=
      hX_div2.div (tendsto_const_nhds.add hS_lim) (by norm_num)
    have heq : (fun t : ℝ => (X t / t ^ 2) / (4 + S t))
        =ᶠ[𝓝[≠] (0 : ℝ)] (fun t : ℝ => A t / t ^ 2) := by
      filter_upwards [self_mem_nhdsWithin] with t _ht
      rw [hA_eq t, div_right_comm]
    rw [show (16 * a_lat ^ 2) / (4 + 4) = 2 * a_lat ^ 2 by ring] at hdiv
    exact hdiv.congr' heq
  -- Limit of (16 a_lat² t² - X(t)) / t⁴ → (16/3) a_lat⁴ (1 + H₄(k))
  have hsum4 : ∑ p : Fin 6, (a_lat * fccHalfPairDot p k) ^ 4 / 3
      = (4 / 3) * a_lat ^ 4 * (1 + cubicH4 k) := by
    have hrew : (∑ p : Fin 6, (a_lat * fccHalfPairDot p k) ^ 4 / 3)
        = (a_lat ^ 4 / 3) * ∑ p : Fin 6, fccHalfPairDot p k ^ 4 := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun p _ => by ring
    rw [hrew, diamond_fcc_fourth_moment_identity k, hk]
    ring
  have hX_div4 : Tendsto (fun t : ℝ => (16 * a_lat ^ 2 * t ^ 2 - X t) / t ^ 4)
      (𝓝[≠] (0 : ℝ)) (𝓝 ((16 / 3) * a_lat ^ 4 * (1 + cubicH4 k))) := by
    have hsum_lim : Tendsto
        (fun t : ℝ => 4 * ∑ p : Fin 6, ((t * (a_lat * fccHalfPairDot p k)) ^ 2 -
            Real.sin (t * (a_lat * fccHalfPairDot p k)) ^ 2) / t ^ 4)
        (𝓝[≠] (0 : ℝ)) (𝓝 (4 * ∑ p : Fin 6, (a_lat * fccHalfPairDot p k) ^ 4 / 3)) :=
      tendsto_const_nhds.mul (tendsto_finsetSum Finset.univ fun p _ =>
        tendsto_scaled_sq_sub_sin_sq_div_pow_four (a_lat * fccHalfPairDot p k))
    have heq : (fun t : ℝ => 4 * ∑ p : Fin 6, ((t * (a_lat * fccHalfPairDot p k)) ^ 2 -
            Real.sin (t * (a_lat * fccHalfPairDot p k)) ^ 2) / t ^ 4)
        =ᶠ[𝓝[≠] (0 : ℝ)] (fun t : ℝ => (16 * a_lat ^ 2 * t ^ 2 - X t) / t ^ 4) := by
      filter_upwards [self_mem_nhdsWithin] with t _ht
      simp only [X, ← Finset.sum_div, Finset.sum_sub_distrib]
      have hquad : ∑ p : Fin 6, (t * (a_lat * fccHalfPairDot p k)) ^ 2 = 4 * a_lat ^ 2 * t ^ 2 := by
        have h1 : ∑ p : Fin 6, (t * (a_lat * fccHalfPairDot p k)) ^ 2
            = t ^ 2 * ∑ p : Fin 6, (a_lat * fccHalfPairDot p k) ^ 2 := by
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun p _ => by ring
        rw [h1, hsum2]; ring
      rw [hquad]
      ring
    rw [hsum4, show 4 * ((4 / 3) * a_lat ^ 4 * (1 + cubicH4 k)) = (16 / 3) * a_lat ^ 4 * (1 + cubicH4 k) by ring] at hsum_lim
    exact hsum_lim.congr' heq
  -- Combine via exact algebraic factorization:
  -- (c² t² - ω_-²(tk)) / (c² a_lat² t⁴) = ((16 a_lat² t² - X)/t⁴ - 2 a_lat² (A/t²)) / (2 a_lat⁴ (4 + S))
  have hcomb : Tendsto
      (fun t : ℝ => ((16 * a_lat ^ 2 * t ^ 2 - X t) / t ^ 4 - 2 * a_lat ^ 2 * (A t / t ^ 2)) /
        (2 * a_lat ^ 4 * (4 + S t)))
      (𝓝[≠] (0 : ℝ))
      (𝓝 (((16 / 3) * a_lat ^ 4 * (1 + cubicH4 k) - 2 * a_lat ^ 2 * (2 * a_lat ^ 2)) /
        (2 * a_lat ^ 4 * (4 + 4)))) := by
    refine (hX_div4.sub (tendsto_const_nhds.mul hA_div2)).div
      (tendsto_const_nhds.mul (tendsto_const_nhds.add hS_lim)) ?_
    positivity
  have hlim_val :
      ((16 / 3) * a_lat ^ 4 * (1 + cubicH4 k) - 2 * a_lat ^ 2 * (2 * a_lat ^ 2)) /
        (2 * a_lat ^ 4 * (4 + 4)) = diamondQuarticCoeff k := by
    unfold diamondQuarticCoeff
    field_simp [ha.ne']
    ring
  rw [hlim_val] at hcomb
  refine hcomb.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with t ht
  have ht' : t ≠ 0 := ht
  have h4S : 0 < 4 + S t := by linarith [(hS_props t).2.1]
  have hA_t := hA_eq t
  have hX_t : X t = A t * (4 + S t) := by
    rw [hA_t]; field_simp [h4S.ne']
  have hS_from_A : S t = 4 - A t := by change S t = 4 - (4 - S t); ring
  have hom : diamondAcousticOmegaSq I₀ K₀ a_lat (fun μ => t * k μ) = (K₀ / I₀) * A t := rfl
  rw [hom, hc_sq, hX_t]
  field_simp [hI.ne', hK.ne', ha.ne', ht', h4S.ne']
  nlinarith [hS_from_A]

/-- **Universal `S²` Bounds on 3D Diamond Quartic Dispersion:** For EVERY unit wavevector
`k ∈ S²` (`k₀² + k₁² + k₂² = 1`), `1/12 ≤ ξ₄(k) ≤ 7/36` strictly everywhere — proving (together
with `diamond_acoustic_quartic_dispersion_limit`) that there is NO blind direction on the
celestial sphere where rigid-diamond `O(k⁴)` acoustic dispersion vanishes. -/
theorem diamondQuarticCoeff_bounds_on_S2 (k : Fin 3 → ℝ) (hk : normSq3 k = 1) :
    (1 : ℝ) / 12 ≤ diamondQuarticCoeff k ∧ diamondQuarticCoeff k ≤ 7 / 36 := by
  unfold diamondQuarticCoeff cubicH4
  unfold normSq3 at hk
  have hnonneg : 0 ≤ k 0 ^ 2 * k 1 ^ 2 + k 1 ^ 2 * k 2 ^ 2 + k 2 ^ 2 * k 0 ^ 2 := by
    positivity
  have hupper : k 0 ^ 2 * k 1 ^ 2 + k 1 ^ 2 * k 2 ^ 2 + k 2 ^ 2 * k 0 ^ 2 ≤ 1 / 3 := by
    have hsq : 0 ≤ (k 0 ^ 2 - k 1 ^ 2) ^ 2 + (k 1 ^ 2 - k 2 ^ 2) ^ 2 + (k 2 ^ 2 - k 0 ^ 2) ^ 2 := by
      positivity
    nlinarith [hk, hsq]
  constructor <;> linarith

/-- Exact principal-axis evaluations of `diamondQuarticCoeff` and `7/3` `[111]`/`[100]`
sky-anisotropy ratio. -/
theorem diamondQuarticCoeff_principal_axes :
    diamondQuarticCoeff ![1, 0, 0] = 1 / 12 ∧
    diamondQuarticCoeff ![1 / Real.sqrt 2, 1 / Real.sqrt 2, 0] = 1 / 6 ∧
    diamondQuarticCoeff ![1 / Real.sqrt 3, 1 / Real.sqrt 3, 1 / Real.sqrt 3] = 7 / 36 ∧
    diamondQuarticCoeff ![1 / Real.sqrt 3, 1 / Real.sqrt 3, 1 / Real.sqrt 3] /
      diamondQuarticCoeff ![1, 0, 0] = 7 / 3 := by
  have h2 : (1 / Real.sqrt 2) ^ 2 = (1 : ℝ) / 2 := by
    rw [div_pow, one_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
  have h3 : (1 / Real.sqrt 3) ^ 2 = (1 : ℝ) / 3 := by
    rw [div_pow, one_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 3)]
  have h100 : diamondQuarticCoeff ![1, 0, 0] = 1 / 12 := by
    unfold diamondQuarticCoeff cubicH4
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two]
    norm_num
  have h110 : diamondQuarticCoeff ![1 / Real.sqrt 2, 1 / Real.sqrt 2, 0] = 1 / 6 := by
    unfold diamondQuarticCoeff cubicH4
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two]
    rw [h2]; norm_num
  have h111 : diamondQuarticCoeff ![1 / Real.sqrt 3, 1 / Real.sqrt 3, 1 / Real.sqrt 3] = 7 / 36 := by
    unfold diamondQuarticCoeff cubicH4
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two]
    rw [h3]; norm_num
  refine ⟨h100, h110, h111, ?_⟩
  rw [h111, h100]; norm_num

/-- Euclidean inner product on `ℝ⁴` (ambient space of `SU(2) ≅ S³`). -/
def dot4 (u v : Fin 4 → ℝ) : ℝ :=
  u 0 * v 0 + u 1 * v 1 + u 2 * v 2 + u 3 * v 3

/-- Unit-quaternion inner-product bounds `-1 ≤ u · v ≤ 1` for all `u, v ∈ S³`. -/
lemma dot4_bounds_on_S3 {u v : Fin 4 → ℝ} (hu : dot4 u u = 1) (hv : dot4 v v = 1) :
    -1 ≤ dot4 u v ∧ dot4 u v ≤ 1 := by
  unfold dot4 at hu hv ⊢
  have hdiff : 0 ≤ (u 0 - v 0) ^ 2 + (u 1 - v 1) ^ 2 + (u 2 - v 2) ^ 2 + (u 3 - v 3) ^ 2 := by
    positivity
  have hsum : 0 ≤ (u 0 + v 0) ^ 2 + (u 1 + v 1) ^ 2 + (u 2 + v 2) ^ 2 + (u 3 + v 3) ^ 2 := by
    positivity
  exact ⟨by nlinarith [hsum], by nlinarith [hdiff]⟩

/-- Flat-metric (`Φ = 0`) static degree-4 diamond site NN-exchange + pion potential energy density
(`EXP-LP-022` `compute_site_energy_density` static core):
`ρ_i = m_π² (1 - u₀) + (1/2) ∑_{a=0}^3 4 K₀ (1 - u · v_a)`. -/
def diamondSU2SiteRho (K₀ m_pi2 : ℝ) (u : Fin 4 → ℝ) (nbrs : Fin 4 → Fin 4 → ℝ) : ℝ :=
  m_pi2 * (1 - u 0) + ((1 : ℝ) / 2) * ∑ a : Fin 4, 4 * K₀ * (1 - dot4 u (nbrs a))

/-- **Bounded Flat-Metric Static `SU(2)` Site Exchange + Pion Density Ceiling (`EXP-LP-022`):**
On a degree-4 diamond site with unit-quaternion fields `u, nbrs a ∈ S³` and `K₀, m_π² ≥ 0`,
the static NN-exchange + pion potential energy density is strictly bounded both below (`0`) and
above (`16 K₀ + 2 m_π²`). (Kinetic energy `|P_i|²/(2 I_U)`, chair-hexagon `E_hex`, and metric
redshift factors are outside this static site-potential bound; see `HARD BOUNDARY`.) -/
theorem su2_diamond_energy_density_ceiling
    {K₀ m_pi2 : ℝ} (hK : 0 ≤ K₀) (hm : 0 ≤ m_pi2)
    (u : Fin 4 → ℝ) (nbrs : Fin 4 → Fin 4 → ℝ)
    (hu : dot4 u u = 1) (hn : ∀ a : Fin 4, dot4 (nbrs a) (nbrs a) = 1) :
    0 ≤ diamondSU2SiteRho K₀ m_pi2 u nbrs ∧
    diamondSU2SiteRho K₀ m_pi2 u nbrs ≤ 16 * K₀ + 2 * m_pi2 := by
  have hu0 : -1 ≤ u 0 ∧ u 0 ≤ 1 := by
    unfold dot4 at hu
    have hsq : u 0 ^ 2 ≤ 1 := by nlinarith [sq_nonneg (u 1), sq_nonneg (u 2), sq_nonneg (u 3)]
    exact ⟨by nlinarith [hsq], by nlinarith [hsq]⟩
  have hpi_lo : 0 ≤ m_pi2 * (1 - u 0) := mul_nonneg hm (by linarith)
  have hpi_hi : m_pi2 * (1 - u 0) ≤ 2 * m_pi2 := by nlinarith
  have hterm_lo : ∀ a : Fin 4, 0 ≤ 4 * K₀ * (1 - dot4 u (nbrs a)) := by
    intro a
    have hb := dot4_bounds_on_S3 hu (hn a)
    exact mul_nonneg (by linarith) (by linarith)
  have hterm_hi : ∀ a : Fin 4, 4 * K₀ * (1 - dot4 u (nbrs a)) ≤ 8 * K₀ := by
    intro a
    have hb := dot4_bounds_on_S3 hu (hn a)
    nlinarith
  have hsum_lo : 0 ≤ ∑ a : Fin 4, 4 * K₀ * (1 - dot4 u (nbrs a)) :=
    Finset.sum_nonneg (fun a _ => hterm_lo a)
  have hsum_hi : ∑ a : Fin 4, 4 * K₀ * (1 - dot4 u (nbrs a)) ≤ 32 * K₀ := by
    calc ∑ a : Fin 4, 4 * K₀ * (1 - dot4 u (nbrs a))
        ≤ ∑ _a : Fin 4, (8 * K₀) := Finset.sum_le_sum (fun a _ => hterm_hi a)
      _ = 32 * K₀ := by simp; ring
  unfold diamondSU2SiteRho
  constructor <;> linarith

/-- Concrete attainment of the `EXP-LP-022` static NN+pion ceiling `ρ_max = 17` at
`(K₀ = 1, m_π² = 1/2)`. -/
theorem su2_diamond_ceiling_witness :
    let u0 : Fin 4 → ℝ := ![-1, 0, 0, 0]
    let v0 : Fin 4 → ℝ := ![1, 0, 0, 0]
    dot4 u0 u0 = 1 ∧ dot4 v0 v0 = 1 ∧
    diamondSU2SiteRho 1 (1 / 2) u0 (fun _ => v0) = 17 := by
  dsimp only
  have hu0 : dot4 ![-1, 0, 0, 0] ![-1, 0, 0, 0] = 1 := by
    unfold dot4
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.cons_val_three]
    norm_num
  have hv0 : dot4 ![1, 0, 0, 0] ![1, 0, 0, 0] = 1 := by
    unfold dot4
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.cons_val_three]
    norm_num
  have hrho : diamondSU2SiteRho 1 (1 / 2) ![-1, 0, 0, 0] (fun _ => ![1, 0, 0, 0]) = 17 := by
    unfold diamondSU2SiteRho dot4
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
      Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.cons_val_three]
    norm_num
  exact ⟨hu0, hv0, hrho⟩

/-- Volume-weighted global average on a finite lattice / spacetime discretization `Fin n`. -/
def weightedAvg {n : ℕ} (w f : Fin n → ℝ) : ℝ :=
  (∑ i : Fin n, w i * f i) / (∑ i : Fin n, w i)

/-- Global coherence-budget sequestered energy density (`EXP-LP-023` global Lagrange-multiplier
subtraction): `ρ̃_i = ρ_i - ⟨ρ⟩_w`. -/
def budgetSequestered {n : ℕ} (w ρ : Fin n → ℝ) (i : Fin n) : ℝ :=
  ρ i - weightedAvg w ρ

/-- **Exact Global Coherence-Budget Vacuum-Energy Sequestering (`EXP-LP-023`):**
For ANY finite volume weights `w` with `(∑ i, w i) ≠ 0`, ANY matter profile `ρ`, and ANY uniform
vacuum shift `C : ℝ`:
1. Weighted mean vanishes identically (`∑ w_i ρ̃_i = 0`);
2. Any pure constant vacuum energy `C` is annihilated identically (`ρ̃_i = 0`);
3. Adding `+C` everywhere leaves the sequestered gravitational source **identically invariant**. -/
theorem coherence_budget_sequestering_exact {n : ℕ} (w ρ : Fin n → ℝ)
    (hw : (∑ i : Fin n, w i) ≠ 0) (C : ℝ) :
    (∑ i : Fin n, w i * budgetSequestered w ρ i) = 0 ∧
    (∀ i : Fin n, budgetSequestered w (fun _ => C) i = 0) ∧
    (∀ i : Fin n, budgetSequestered w (fun j => ρ j + C) i = budgetSequestered w ρ i) := by
  have havg_const : weightedAvg w (fun _ => C) = C := by
    unfold weightedAvg
    rw [show (∑ i : Fin n, w i * C) = (∑ i : Fin n, w i) * C by rw [Finset.sum_mul]]
    field_simp [hw]
  have havg_shift : weightedAvg w (fun j => ρ j + C) = weightedAvg w ρ + C := by
    unfold weightedAvg
    have hsum : ∑ i : Fin n, w i * (ρ i + C) = (∑ i : Fin n, w i * ρ i) + (∑ i : Fin n, w i) * C := by
      simp_rw [mul_add, Finset.sum_add_distrib, ← Finset.sum_mul]
    rw [hsum]
    field_simp [hw]
  refine ⟨?_, ?_, ?_⟩
  · unfold budgetSequestered weightedAvg
    simp_rw [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul]
    field_simp [hw]
    ring
  · intro i
    unfold budgetSequestered
    rw [havg_const, sub_self]
  · intro i
    unfold budgetSequestered
    rw [havg_shift]
    ring

/-- Concrete non-vacuous numerical witness for `coherence_budget_sequestering_exact` on `Fin 2`
with weights `![1, 3]`, matter `![10, 2]` (mean `4`), and uniform UV shift `+1000000`. -/
theorem coherence_budget_sequestering_witness :
    let w : Fin 2 → ℝ := ![1, 3]
    let ρ : Fin 2 → ℝ := ![10, 2]
    (∑ i : Fin 2, w i) = 4 ∧
    budgetSequestered w ρ 0 = 6 ∧
    budgetSequestered w ρ 1 = -2 ∧
    budgetSequestered w (fun j => ρ j + 1000000) 0 = 6 ∧
    budgetSequestered w (fun j => ρ j + 1000000) 1 = -2 := by
  dsimp only
  have hsum : (∑ i : Fin 2, (![1, 3] : Fin 2 → ℝ) i) = 4 := by
    simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one]; norm_num
  have h0 : budgetSequestered ![1, 3] ![10, 2] 0 = 6 := by
    unfold budgetSequestered weightedAvg
    simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one]; norm_num
  have h1 : budgetSequestered ![1, 3] ![10, 2] 1 = -2 := by
    unfold budgetSequestered weightedAvg
    simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one]; norm_num
  have hshift := (coherence_budget_sequestering_exact ![1, 3] ![10, 2] (by rw [hsum]; norm_num) 1000000).2.2
  exact ⟨hsum, h0, h1, by rw [hshift 0, h0], by rw [hshift 1, h1]⟩

/-- **Exact Continuum Dust-Era 4-Volume Integral Scale (`(3/4) ρ_m0`, `EXP-LP-023` Part 3):**
For a dust-dominated FLRW cosmos with `a(t)³ = (t / t₀)²` and `a(t)³ ρ_m(t) = ρ_m0` on `[0, t₀]`
(`0 < t₀`), the 4-volume integral is `t₀ / 3` and `(1/4) ⟨ρ_m⟩_{4V}` equals strictly `(3 / 4) * ρ_m0`
(within `2.9×` in magnitude of Planck 2018's `2.17 ρ_m0`).
*Sign caveat:* in exact Kaloper–Padilla `⟨R⟩_{4V} = 0` sequestering, pure dust (`p_m = 0`)
yields the opposite sign `Λ_eff = -(1/4) ⟨ρ_m⟩_{4V} = -(3/4) ρ_m0 < 0`; positive dark energy
requires an additional rolling potential `V(φ) - ⟨V⟩ > 0` or local flux constant. -/
theorem dust_era_sequestered_residual_eq_three_quarters {t₀ ρ_m0 : ℝ} (ht₀ : 0 < t₀) :
    (∫ t in (0 : ℝ)..t₀, (t / t₀) ^ 2) = t₀ / 3 ∧
    ((1 : ℝ) / 4) * ((∫ _t in (0 : ℝ)..t₀, ρ_m0) / (∫ t in (0 : ℝ)..t₀, (t / t₀) ^ 2))
      = (3 / 4) * ρ_m0 := by
  have hint_vol : IntervalIntegrable (fun t : ℝ => (t / t₀) ^ 2) volume 0 t₀ :=
    (by fun_prop : Continuous fun t : ℝ => (t / t₀) ^ 2).intervalIntegrable _ _
  have hF : ∀ t ∈ Set.uIcc (0 : ℝ) t₀,
      HasDerivAt (fun x : ℝ => x ^ 3 / (3 * t₀ ^ 2)) ((t / t₀) ^ 2) t := by
    intro t _
    have hp : HasDerivAt (fun x : ℝ => x ^ 3) (3 * t ^ 2) t := by simpa using hasDerivAt_pow 3 t
    convert hp.div_const (3 * t₀ ^ 2) using 1
    field_simp [ht₀.ne']
  have hvol : ∫ t in (0 : ℝ)..t₀, (t / t₀) ^ 2 = t₀ / 3 := by
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hF hint_vol]
    field_simp [ht₀.ne']
    ring
  have hnum : ∫ _t in (0 : ℝ)..t₀, ρ_m0 = t₀ * ρ_m0 := by
    simp [intervalIntegral.integral_const, smul_eq_mul]
  refine ⟨hvol, ?_⟩
  rw [hnum, hvol]
  field_simp [ht₀.ne']

/-- Local exponential isotropic light speed `c_loc(Φ) = c0 * exp(2 Φ)` (`EXP-LP-022`). -/
def horizonLightSpeed (c0 Φ : ℝ) : ℝ := c0 * Real.exp (2 * Φ)

/-- Exponential redshift-quenched effective gravitational source density
`ρ_eff(α_g, Φ, ρ) = exp(α_g Φ) * ρ` (`EXP-LP-022` collapse self-regulation). -/
def redshiftQuenchedSource (α_g Φ ρ : ℝ) : ℝ := Real.exp (α_g * Φ) * ρ

/-- **Horizon Lapse-Quench & Self-Regulating Source Cushion (`EXP-LP-022`):**
In the exponential isotropic lapse metric (`c0 > 0`):
1. `horizonLightSpeed c0 Φ` is strictly positive everywhere (no ghost sign-flip), stays
   subluminal (`≤ c0`) for all `Φ ≤ 0`, is strictly increasing in `Φ`, and freezes
   asymptotically (`→ 0`) as `Φ → -∞`;
2. For `α_g > 0`, `redshiftQuenchedSource α_g Φ ρ` stays in `[0, ρ]` for `Φ ≤ 0, ρ ≥ 0`
   and strictly decreases as the potential well deepens (`Φ₂ < Φ₁ → ρ_eff(Φ₂) < ρ_eff(Φ₁)`). -/
theorem horizon_lapse_quench_and_source_cushion
    {c0 α_g : ℝ} (hc : 0 < c0) (hα : 0 < α_g) :
    (∀ Φ : ℝ, 0 < horizonLightSpeed c0 Φ) ∧
    (∀ Φ : ℝ, Φ ≤ 0 → horizonLightSpeed c0 Φ ≤ c0) ∧
    StrictMono (horizonLightSpeed c0) ∧
    Tendsto (horizonLightSpeed c0) atBot (𝓝 0) ∧
    (∀ Φ ρ : ℝ, Φ ≤ 0 → 0 ≤ ρ →
      0 ≤ redshiftQuenchedSource α_g Φ ρ ∧ redshiftQuenchedSource α_g Φ ρ ≤ ρ) ∧
    (∀ Φ₁ Φ₂ ρ : ℝ, Φ₂ < Φ₁ → 0 < ρ →
      redshiftQuenchedSource α_g Φ₂ ρ < redshiftQuenchedSource α_g Φ₁ ρ) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro Φ; exact mul_pos hc (Real.exp_pos _)
  · intro Φ hΦ
    unfold horizonLightSpeed
    have hexp : Real.exp (2 * Φ) ≤ 1 := by
      simpa using Real.exp_le_exp.mpr (by linarith : 2 * Φ ≤ 0)
    nlinarith
  · intro a b hab
    unfold horizonLightSpeed
    exact mul_lt_mul_of_pos_left (Real.exp_lt_exp.mpr (by linarith)) hc
  · unfold horizonLightSpeed
    have h2 : Tendsto (fun Φ : ℝ => 2 * Φ) atBot atBot :=
      Tendsto.const_mul_atBot (by norm_num : (0 : ℝ) < 2) tendsto_id
    have hexp : Tendsto (fun Φ : ℝ => Real.exp (2 * Φ)) atBot (𝓝 0) :=
      Real.tendsto_exp_atBot.comp h2
    simpa using hexp.const_mul c0
  · intro Φ ρ hΦ hρ
    unfold redshiftQuenchedSource
    have hexp_pos : 0 ≤ Real.exp (α_g * Φ) := (Real.exp_pos _).le
    have hexp_le : Real.exp (α_g * Φ) ≤ 1 := by
      have hnonpos : α_g * Φ ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hα.le hΦ
      simpa using Real.exp_le_exp.mpr hnonpos
    exact ⟨mul_nonneg hexp_pos hρ, by nlinarith⟩
  · intro Φ₁ Φ₂ ρ hlt hρ
    unfold redshiftQuenchedSource
    exact mul_lt_mul_of_pos_right (Real.exp_lt_exp.mpr (mul_lt_mul_of_pos_left hlt hα)) hρ

/-- **Exact Optical Photon-Sphere Circular-Orbit Criterion (`EXP-LP-022` `2 r Φ' = 1`):**
For the isotropic optical refractive index `n(r) = exp(-2 Φ(r))`, the effective circular-orbit
impact-parameter function `r ↦ r * exp(-2 Φ(r))` has exact derivative
`exp(-2 Φ(r)) * (1 - 2 * r * Φ'(r))`, which vanishes if and only if `2 * r * Φ'(r) = 1`. -/
theorem photon_sphere_circular_orbit_criterion
    (Φ Φ' : ℝ → ℝ) (r : ℝ) (hΦ : HasDerivAt Φ (Φ' r) r) :
    HasDerivAt (fun x => x * Real.exp (-(2 * Φ x)))
      (Real.exp (-(2 * Φ r)) * (1 - 2 * r * Φ' r)) r ∧
    (Real.exp (-(2 * Φ r)) * (1 - 2 * r * Φ' r) = 0 ↔ 2 * r * Φ' r = 1) := by
  have hexp : HasDerivAt (fun x => Real.exp (-(2 * Φ x)))
      (Real.exp (-(2 * Φ r)) * (-(2 * Φ' r))) r :=
    ((hΦ.const_mul 2).neg).exp
  have hprod : HasDerivAt (fun x => x * Real.exp (-(2 * Φ x)))
      (1 * Real.exp (-(2 * Φ r)) + r * (Real.exp (-(2 * Φ r)) * (-(2 * Φ' r)))) r :=
    (hasDerivAt_id r).mul hexp
  have hd : HasDerivAt (fun x => x * Real.exp (-(2 * Φ x)))
      (Real.exp (-(2 * Φ r)) * (1 - 2 * r * Φ' r)) r := by
    convert hprod using 1
    ring
  refine ⟨hd, ?_⟩
  have hpos : Real.exp (-(2 * Φ r)) ≠ 0 := (Real.exp_pos _).ne'
  constructor
  · intro h0
    have hfac : 1 - 2 * r * Φ' r = 0 := (mul_eq_zero.mp h0).resolve_left hpos
    linarith
  · intro h1
    have hfac : 1 - 2 * r * Φ' r = 0 := by linarith
    rw [hfac, mul_zero]

/-- **Master Packaged Theorem 2 (Module 34):** Unifies Module 29B's exact `[100]` closed form,
FCC 6-pair second- and fourth-moment identities, the **exact universal `O(k⁴)` `Tendsto`
quartic dispersion limit on all of `S²`**, universal `S²` bounds `1/12 ≤ ξ₄(k) ≤ 7/36` and
`7/3` sky-anisotropy ratio, the bounded flat-metric static `SU(2)` degree-4 site exchange +
pion density ceiling (`16 K₀ + 2 m_π²`, witness `17`), exact discrete + continuum dust-era
coherence-budget sequestering (`(3/4) ρ_m0` integral scale + `Fin 2` witness), and the
exponential horizon light-speed quench, source-cushion monotonicity, and optical photon-sphere
criterion `2 r Φ' = 1`. -/
theorem diamond_quartic_anisotropy_su2_ceiling_and_budget_sequestering :
    -- (2a) Exact 3D diamond quartic dispersion limit & 7/3 anisotropy bounds on S²
    ((∀ I₀ K₀ a_lat q : ℝ,
        diamondStructFactorNormSq a_lat ![q, 0, 0] = 16 * Real.cos (a_lat * q) ^ 2 ∧
        diamondAcousticOmegaSq I₀ K₀ a_lat ![q, 0, 0]
          = (4 * K₀ / I₀) * (1 - |Real.cos (a_lat * q)|)) ∧
     (∀ k : Fin 3 → ℝ, ∑ p : Fin 6, fccHalfPairDot p k ^ 2 = 4 * normSq3 k) ∧
     (∀ k : Fin 3 → ℝ, ∑ p : Fin 6, fccHalfPairDot p k ^ 4 = 4 * normSq3 k ^ 2 + 4 * cubicH4 k) ∧
     (∀ (I₀ K₀ a_lat : ℝ), 0 < I₀ → 0 < K₀ → 0 < a_lat →
        ∀ k : Fin 3 → ℝ, normSq3 k = 1 →
          let c := diamondAcousticPhaseSpeed I₀ K₀ a_lat
          Tendsto
            (fun t : ℝ =>
              (c ^ 2 * t ^ 2 - diamondAcousticOmegaSq I₀ K₀ a_lat (fun μ => t * k μ)) /
                (c ^ 2 * a_lat ^ 2 * t ^ 4))
            (𝓝[≠] (0 : ℝ)) (𝓝 (diamondQuarticCoeff k))) ∧
     (∀ k : Fin 3 → ℝ, normSq3 k = 1 →
        (1 : ℝ) / 12 ≤ diamondQuarticCoeff k ∧ diamondQuarticCoeff k ≤ 7 / 36) ∧
     (diamondQuarticCoeff ![1, 0, 0] = 1 / 12 ∧
      diamondQuarticCoeff ![1 / Real.sqrt 2, 1 / Real.sqrt 2, 0] = 1 / 6 ∧
      diamondQuarticCoeff ![1 / Real.sqrt 3, 1 / Real.sqrt 3, 1 / Real.sqrt 3] = 7 / 36 ∧
      diamondQuarticCoeff ![1 / Real.sqrt 3, 1 / Real.sqrt 3, 1 / Real.sqrt 3] /
        diamondQuarticCoeff ![1, 0, 0] = 7 / 3)) ∧
    -- (2b) Bounded flat-metric static SU(2) site exchange + pion density ceiling & witness
    ((∀ {K₀ m_pi2 : ℝ}, 0 ≤ K₀ → 0 ≤ m_pi2 →
      ∀ (u : Fin 4 → ℝ) (nbrs : Fin 4 → Fin 4 → ℝ),
        dot4 u u = 1 → (∀ a : Fin 4, dot4 (nbrs a) (nbrs a) = 1) →
        0 ≤ diamondSU2SiteRho K₀ m_pi2 u nbrs ∧
        diamondSU2SiteRho K₀ m_pi2 u nbrs ≤ 16 * K₀ + 2 * m_pi2) ∧
     (let u0 : Fin 4 → ℝ := ![-1, 0, 0, 0]
      let v0 : Fin 4 → ℝ := ![1, 0, 0, 0]
      dot4 u0 u0 = 1 ∧ dot4 v0 v0 = 1 ∧
      diamondSU2SiteRho 1 (1 / 2) u0 (fun _ => v0) = 17)) ∧
    -- (2c) Global coherence-budget vacuum-energy sequestering, witness, & dust-era (3/4) ρ_m0 scale
    ((∀ {n : ℕ} (w ρ : Fin n → ℝ), (∑ i : Fin n, w i) ≠ 0 → ∀ C : ℝ,
      (∑ i : Fin n, w i * budgetSequestered w ρ i) = 0 ∧
      (∀ i : Fin n, budgetSequestered w (fun _ => C) i = 0) ∧
      (∀ i : Fin n, budgetSequestered w (fun j => ρ j + C) i = budgetSequestered w ρ i)) ∧
     (let w : Fin 2 → ℝ := ![1, 3]
      let ρ : Fin 2 → ℝ := ![10, 2]
      (∑ i : Fin 2, w i) = 4 ∧
      budgetSequestered w ρ 0 = 6 ∧
      budgetSequestered w ρ 1 = -2 ∧
      budgetSequestered w (fun j => ρ j + 1000000) 0 = 6 ∧
      budgetSequestered w (fun j => ρ j + 1000000) 1 = -2) ∧
     (∀ {t₀ ρ_m0 : ℝ}, 0 < t₀ →
      (∫ t in (0 : ℝ)..t₀, (t / t₀) ^ 2) = t₀ / 3 ∧
      ((1 : ℝ) / 4) * ((∫ _t in (0 : ℝ)..t₀, ρ_m0) / (∫ t in (0 : ℝ)..t₀, (t / t₀) ^ 2))
        = (3 / 4) * ρ_m0)) ∧
    -- (2d) Exponential horizon light-speed quench, source cushion, & photon-sphere 2 r Φ' = 1 criterion
    ((∀ {c0 α_g : ℝ}, 0 < c0 → 0 < α_g →
      (∀ Φ : ℝ, 0 < horizonLightSpeed c0 Φ) ∧
      (∀ Φ : ℝ, Φ ≤ 0 → horizonLightSpeed c0 Φ ≤ c0) ∧
      StrictMono (horizonLightSpeed c0) ∧
      Tendsto (horizonLightSpeed c0) atBot (𝓝 0) ∧
      (∀ Φ ρ : ℝ, Φ ≤ 0 → 0 ≤ ρ →
        0 ≤ redshiftQuenchedSource α_g Φ ρ ∧ redshiftQuenchedSource α_g Φ ρ ≤ ρ) ∧
      (∀ Φ₁ Φ₂ ρ : ℝ, Φ₂ < Φ₁ → 0 < ρ →
        redshiftQuenchedSource α_g Φ₂ ρ < redshiftQuenchedSource α_g Φ₁ ρ)) ∧
     (∀ (Φ Φ' : ℝ → ℝ) (r : ℝ), HasDerivAt Φ (Φ' r) r →
      HasDerivAt (fun x => x * Real.exp (-(2 * Φ x)))
        (Real.exp (-(2 * Φ r)) * (1 - 2 * r * Φ' r)) r ∧
      (Real.exp (-(2 * Φ r)) * (1 - 2 * r * Φ' r) = 0 ↔ 2 * r * Φ' r = 1))) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · exact ⟨diamond_100_closed_form, diamond_fcc_second_moment_identity,
      diamond_fcc_fourth_moment_identity,
      fun I₀ K₀ a_lat hI hK ha k hk => diamond_acoustic_quartic_dispersion_limit I₀ K₀ a_lat hI hK ha k hk,
      diamondQuarticCoeff_bounds_on_S2, diamondQuarticCoeff_principal_axes⟩
  · exact ⟨fun hK hm u nbrs hu hn => su2_diamond_energy_density_ceiling hK hm u nbrs hu hn,
      su2_diamond_ceiling_witness⟩
  · exact ⟨fun w ρ hw C => coherence_budget_sequestering_exact w ρ hw C,
      coherence_budget_sequestering_witness,
      fun ht₀ => dust_era_sequestered_residual_eq_three_quarters ht₀⟩
  · exact ⟨fun hc hα => horizon_lapse_quench_and_source_cushion hc hα,
      fun Φ Φ' r hΦ => photon_sphere_circular_orbit_criterion Φ Φ' r hΦ⟩

end AnisotropyCeilingHorizonsAndSequestering

/-! ## Registered Rung-2 NodeMeta Entries -/

section RegisteredNodes

def node_repulsive_gravity_energy_monotonicity_vilenkin_and_tolman_cancellation : NodeMeta :=
  { decl := ``repulsive_gravity_energy_monotonicity_vilenkin_and_tolman_cancellation,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: continuous Bessel CLR mean internal bond energy U(K) = -K R₀(K) (R₀ = I₁/I₀ from Foundation.Bessel), diagonal Tolman active density ρ_active = ρ + p_x + p_y + p_z with Weak Energy Condition, and pointwise-differentiable spherical hydrostatic equilibrium r p_r' + 2(p_r - p_t) = 0 with interval-integrable trace and boundary p_r(R_max) = 0",
      "SCOPE: exact real analysis (including K = 0 via hasDerivAt_I1_second_moment), FTC spherical integration, and concrete WEC-compliant polynomial bubble witness on [0, 1] (ρ = 2/5); does NOT formalize nonlinear 4D Einstein field equations, ADM mass asymptotics, Ford-Roman quantum interest bounds, or 3D PDE Skyrmion/photon dynamics"
    ],
    title := "OVER-LOCKED VACUUM ENERGY MONOTONICITY, VILENKIN TENSION-WALL REPULSION, & CLOSED-BUBBLE TOLMAN–LAUE CANCELLATION: proves exact HasDerivAt U'(K) = -K(1 - R₀(K)²) for all K : ℝ (< 0 for K > 0) and StrictAntiOn U [0, ∞), certifying both T1 depletion energy excess (ΔU > 0) and over-locked Casimir-like negative vacuum energy (ΔU < 0); proves planar Vilenkin tension walls satisfy WEC yet have ρ_active = -σ < 0; proves exact spherical hydrostatic FTC cancellation ∫ r²(p_r + 2 p_t) dr = 0 and active-mass reduction to bare rest mass (≥ 0 for ρ ≥ 0), verified on a concrete globally WEC-compliant polynomial bubble with negative shell tension and local ρ_active = -83/625 < 0",
    paper := "Foundation/Rung2_Matter_3D/RepulsiveGravitySequesteringAndHorizons.lean (Module 34, Part 1)" }

def node_diamond_quartic_anisotropy_su2_ceiling_and_budget_sequestering : NodeMeta :=
  { decl := ``diamond_quartic_anisotropy_su2_ceiling_and_budget_sequestering,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: Module 29B diamondStructFactorNormSq, diamondAcousticOmegaSq, and diamondAcousticPhaseSpeed with exact Tendsto O(k⁴) quartic dispersion limit on all of S², flat-metric static degree-4 diamond site NN-exchange + pion potential energy density on unit quaternions S³, discrete volume-weighted global coherence-budget subtraction (∑ w_i ≠ 0), continuum dust-era FLRW 4-volume integral a(t)³ = (t/t₀)², exponential lapse light-speed quench c_◇ exp(2 Φ), and isotropic optical photon-sphere index n(r) = exp(-2 Φ(r))",
      "SCOPE: exact O(k⁴) Tendsto limit directly from Module 29B's posited conservative harmonic Bloch dispersion on S²; flat-metric static SU(2) site NN+pion ceiling (omitting kinetic |P|²/(2I_U), E_hex, and metric factors); algebraic global-mean shift invariance and dust-era integral scale (3/4) ρ_m0 (noting exact ⟨R⟩_{4V} = 0 Kaloper-Padilla dust sign is -(3/4) ρ_m0); 1D lapse-quench and photon-sphere criterion 2 r Φ' = 1 (omitting 3+1D collapse PDEs, Regge-Wheeler barriers, and GW echoes)"
    ],
    title := "3D DIAMOND EXACT O(k⁴) QUARTIC DISPERSION LIMIT, BOUNDED STATIC SU(2) SITE CEILING, HORIZON QUENCH & PHOTON-SPHERE CRITERION, & COHERENCE-BUDGET SEQUESTERING: proves directly from Module 29B's diamondAcousticOmegaSq the exact universal Tendsto O(k⁴) limit ξ₄(k) = 1/12 + (1/3) H₄(k) on all of S² with 1/12 ≤ ξ₄(k) ≤ 7/36 (zero blind spot) and exact 7/3 [111]/[100] anisotropy ratio; proves flat-metric static degree-4 SU(2) site density bounds 0 ≤ ρ ≤ 16 K₀ + 2 m_π² (attaining 17); proves exact global weighted-mean vacuum shift invariance (with Fin 2 witness) and continuum dust-era 4-volume scale (3/4) ρ_m0; proves exponential horizon light-speed quench (→ 0 as Φ → -∞), source-cushion monotonicity, and exact optical photon-sphere criterion 2 r Φ' = 1",
    paper := "Foundation/Rung2_Matter_3D/RepulsiveGravitySequesteringAndHorizons.lean (Module 34, Part 2)" }

end RegisteredNodes

end

end Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons
