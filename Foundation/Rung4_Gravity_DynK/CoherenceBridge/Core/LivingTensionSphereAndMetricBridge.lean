/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4.CoherenceBridge.Core.LivingTensionSphereAndMetricBridge`
- Milestone: `CB-015` (Filled WEC+DEC tension sphere, critical threshold dichotomy, living-modulated Laue closure, hollow-shell null, discrete virial, Yukawa vs 1/r bound, and separated GR potentials)
- Track / Clearinghouse Tier: `Core` (Coherence Bridge Rung-4 trunk module)
- Source Provenance: `experiments/coherence_bridge/LivingTensionSphereAndMetricBridge.lean` (sha256 `9f9b67d6a07c5e883a586e9b01ad41af6f71f17f20605a97207cc89de80fbd91`)
- Verification: `0 sorry`, standard Lean axioms `[propext, Classical.choice, Quot.sound]` only
-/
/-
CB-015 Formal Companion: Closed Living-Lattice Stress-Energy, Vilenkin–Tolman
Tension-Sphere Benchmark, & True 1/r Fluidized Metric Coupling.

Compiled with `-DwarningAsError=true` against pinned Foundation worktree
`wt-foundation-coherence-bridge-unified` (commit `91182a9608e71e4e5f6417e0141caaf6c70080bb`).
Zero `sorry`, zero custom axioms (strictly `[propext, Classical.choice, Quot.sound]`).

Scope disclosure: every theorem below states the exact mathematical hypotheses it
consumes (calculus, hydrostatic, variational, finite-sum, and algebraic identities —
NOT finite-temperature 3D Wood Gibbs baths or real-time 3D wavepacket PDEs, which
are audited numerically in `tension_metric_engine.py` and `tension_metric_study.py`).
  1. Theorem 1 (`filled_tension_sphere_wec_dec_and_exact_active_mass`):
     For the 1-parameter filled tension-sphere family `ρ = 1`, `p_r(s) = -α (1 - s²)²`,
     `p_t(s) = -α (1 - s²)(1 - 3 s²)` (`0 ≤ α ≤ 1`, `s ∈ [0, 1]`): proves exact
     hydrostatic equilibrium, pointwise WEC AND Dominant Energy Condition (DEC),
     exact enclosed active mass `∫₀ˢ r² (ρ + p_r + 2 p_t) dr = s³ (1/3 - α (1 - s²)²)`,
     exact positive exterior mass `+1/3` at `s = 1` (independent of `α`), and the
     exact Blueprint benchmark value `-11/384` at `α = 1, s = 1/2`.
  2. Theorem 2 (`tension_sphere_critical_threshold_dichotomy`):
     Proves the exact phase transition at `α_c = 1/3`: for `0 ≤ α ≤ 1/3`, enclosed
     active mass is nonnegative on all of `[0, 1]` (zero interior repulsion); for
     `1/3 < α ≤ 1`, the turning radius `s★(α) = √(1 - 1/√(3α)) ∈ (0, 1)` separates
     strict interior repulsion `(0, s★)` from strict attraction `(s★, 1]`, and
     `s★(α)` is strictly increasing in `α`.
  3. Theorem 3 (`living_modulated_tension_sphere_exact_laue_closure`):
     For ANY continuously differentiable radial living-stiffness modulation `f : ℝ → ℝ`,
     setting `p_r(s) = -α₀ f(s) (1 - s²)²` and `p_t(s) = p_r(s) + (1/2) s p_r'(s)`
     automatically satisfies `p_r(1) = 0`, `p_t(1) = 0`, exact hydrostatic balance,
     exact Tolman–Laue exterior cancellation `∫₀¹ r² (p_r + 2 p_t) dr = 0`, and
     exact interior active mass `s³ (1/3 - α₀ f(s) (1 - s²)²)`.
  4. Theorem 4 (`hollow_spherical_shell_zero_interior_active_source`):
     Proves `bridge-audit.md:182`'s hollow-core null: a vacuum core `[0, R_in]` inside
     a self-balanced shell `[R_in, R_out]` with `p_r(R_in) = p_r(R_out) = 0` has
     identically zero enclosed active source for all `s ∈ [0, R_in]`, while the shell's
     active-mass integral over `[R_in, R_out]` equals its rest-mass integral
     `∫_{R_in}^{R_out} r² ρ dr`.
  5. Theorem 5 (`discrete_laue_support_cancellation_and_derrick_virial`):
     Exact finite-sum bookkeeping equivalence for conditional support-stress cancellation
     (`∑ Tr P_sup = -∑ Tr P_lat ↔ ∑ Tr(P_lat + P_sup) = 0`) AND exact continuum 3D
     Skyrmion scaling derivative (`d/dλ E(λ)|₁ = E₂ - E₄ + 3 E₀`, noting discrete
     lattice configurations retain nonzero discretization virial residual).
  6. Theorem 6 (`fluidized_metric_ppn_gamma_and_solid_shear_obstruction`):
     For `E(Φ, Ψ) = κ k² (2 Ψ² - 4 Φ Ψ + m_s² (Φ + Ψ)²) + ρ Φ` (`κ > 0, k ≠ 0, m_s² ≥ 0`),
     proves exact unique minimization in `Ψ` at fixed `Φ` (`Ψ* = ((2 - m_s²)/(2 + m_s²)) Φ`),
     exact reduced functional `E(Φ, Ψ*) = -2 κ k² ((2 - 3 m_s²)/(2 + m_s²)) Φ² + ρ Φ`
     (showing explicitly why holding `Φ` fixed at `m_s² > 0` is a fixed-lapse diagnostic
     rather than joint `(Φ, Ψ)` stationarity), `γ_PPN(m_s²) = 1 ↔ m_s² = 0`, and exact
     massless `1/r` Poisson law `4 κ k² Φ = ρ` at `m_s² = 0`.
  7. Theorem 7 (`yukawa_screening_vs_massless_1overr_ratio_bound`):
     Exact analytical ratio bookkeeping for any Yukawa mass `m > 0` and `ε > 0`:
     `(e^{-m r} / r) / (1 / r) = e^{-m r}` is strictly below `1`, strictly decreasing,
     and falls strictly below `ε` for all `r > max(0, -log(ε)/m)`.
  8. Theorem 8 (`thermal_cavity_second_law_and_tension_gap_bookkeeping`):
     Exact algebraic bookkeeping for both 2-bath Carnot reversible work equivalents —
     refrigeration form `(T_h / T_c - 1) J_Q > 0` AND warm-core heat-pump form
     `(1 - T_c / T_h) J_Q > 0` (`T_h > T_c > 0, J_Q > 0`) — and the dimensionless
     relativistic tension ratio `χ_tens = |p_r| / (ρ_bar / 3)`:
     `ρ_bar + 3 p_r < 0 ↔ p_r < 0 ∧ χ_tens > 1`.
  9. Theorem 9 (`linearized_gr_separated_potentials_optical_vs_timelike`):
     Under true linearized GR separated potentials (`∇²Φ = 4πG(ρ + p_r + 2 p_t)` for
     timelike particles vs. `∇²Ψ = 4πG ρ`, optical source `2ρ + p_r + 2 p_t` for null
     rays): proves exact enclosed optical integral `s³ (2/3 - α (1 - s²)²)`, exterior
     Einstein doubling `2/3 = 2 · (1/3)`, pointwise NEC nonnegativity `ρ + p_r c² + p_t s² ≥ 0`
     under WEC for every null ray direction (integrated full-transit inward focusing is
     audited numerically in `G0`), strict positivity of the optical integral on all `(0, 1]`
     for `α ≤ 2/3` even while timelike repulsion is already open for `α ∈ (1/3, 2/3]`, and
     at our `α = 4/5, s = 1/2` benchmark exact opposite signs: timelike `-7/480 < 0` vs.
     optical `+13/480 > 0`.
-/
import Mathlib
import Foundation.Rung2_Matter_3D.RepulsiveGravitySequesteringAndHorizons
import Foundation.Meta

noncomputable section
open scoped BigOperators
open MeasureTheory
open Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons

namespace Foundation.Rung4.CoherenceBridge.Core.LivingTensionSphereAndMetricBridge

/-! ## Section 1: Filled Tension-Sphere Family (WEC, DEC, Exact Active Mass & Threshold) -/

/-- Dominant Energy Condition (DEC) for diagonal `(ρ, p_r, p_t, p_t)`:
nonnegative energy density and `|p_i| ≤ ρ` along every axis (strictly stronger than WEC). -/
def satisfiesDEC (ρ pr pt : ℝ) : Prop :=
  0 ≤ ρ ∧ |pr| ≤ ρ ∧ |pt| ≤ ρ

/-- One-parameter filled unit-ball tension-sphere radial pressure `p_r(α, s) = -α (1 - s²)²`. -/
def tensionPr (α s : ℝ) : ℝ := -(α * (1 - s ^ 2) ^ 2)

/-- Exact derivative of `tensionPr α` with respect to `s`. -/
def tensionPr' (α s : ℝ) : ℝ := 4 * α * s * (1 - s ^ 2)

/-- Matching hydrostatic tangential pressure `p_t(α, s) = -α (1 - s²)(1 - 3 s²)`. -/
def tensionPt (α s : ℝ) : ℝ := -(α * (1 - s ^ 2) * (1 - 3 * s ^ 2))

/-- Analytic enclosed active mass (omitting `4π`) for `ρ ≡ 1` and amplitude `α`. -/
def enclosedActiveMass (α s : ℝ) : ℝ := s ^ 3 * (1 / 3 - α * (1 - s ^ 2) ^ 2)

lemma tensionPr_hasDerivAt (α s : ℝ) :
    HasDerivAt (tensionPr α) (tensionPr' α s) s := by
  unfold tensionPr tensionPr'
  have hp : HasDerivAt (fun x : ℝ => x ^ 2) (2 * s) s := by
    simpa using hasDerivAt_pow 2 s
  have h1 : HasDerivAt (fun x : ℝ => (1 : ℝ) - x ^ 2) (0 - 2 * s) s :=
    (hasDerivAt_const s (1 : ℝ)).sub hp
  have h2 : HasDerivAt (fun x : ℝ => (1 - x ^ 2) ^ 2) (2 * (1 - s ^ 2) ^ 1 * (0 - 2 * s)) s :=
    h1.pow 2
  have h3 : HasDerivAt (fun x : ℝ => -(α * (1 - x ^ 2) ^ 2))
      (-(α * (2 * (1 - s ^ 2) ^ 1 * (0 - 2 * s)))) s :=
    (h2.const_mul α).neg
  convert h3 using 1
  ring

lemma tension_hydrostatic_eq (α s : ℝ) :
    s * tensionPr' α s + 2 * (tensionPr α s - tensionPt α s) = 0 := by
  unfold tensionPr tensionPr' tensionPt
  ring

/-- **Theorem 1:** Exact WEC + DEC compliance, hydrostatic balance, enclosed Tolman active mass
integral, boundary positive-mass lock (`+1/3`), and exact `-11/384` benchmark at `α = 1, s = 1/2`. -/
theorem filled_tension_sphere_wec_dec_and_exact_active_mass
    {α s : ℝ} (hα0 : 0 ≤ α) (hα1 : α ≤ 1) :
    (∀ r ∈ Set.Icc (0 : ℝ) 1,
      satisfiesWEC 1 (tensionPr α r) (tensionPt α r) (tensionPt α r) ∧
      satisfiesDEC 1 (tensionPr α r) (tensionPt α r)) ∧
    (∀ r : ℝ, r * tensionPr' α r + 2 * (tensionPr α r - tensionPt α r) = 0) ∧
    (∫ r in (0 : ℝ)..s,
      r ^ 2 * tolmanActiveDensity 1 (tensionPr α r) (tensionPt α r) (tensionPt α r))
      = enclosedActiveMass α s ∧
    enclosedActiveMass α 1 = 1 / 3 ∧
    enclosedActiveMass 1 (1 / 2) = -(11 / 384) := by
  refine ⟨?_, tension_hydrostatic_eq α, ?_, ?_, ?_⟩
  · intro r ⟨hr0, hr1⟩
    have hr2_0 : 0 ≤ r ^ 2 := sq_nonneg r
    have hr2_1 : r ^ 2 ≤ 1 := by nlinarith
    have h1mr2_0 : 0 ≤ 1 - r ^ 2 := by linarith
    have h1mr2_1 : 1 - r ^ 2 ≤ 1 := by linarith
    have hsq_0 : 0 ≤ (1 - r ^ 2) ^ 2 := sq_nonneg (1 - r ^ 2)
    have hsq_1 : (1 - r ^ 2) ^ 2 ≤ 1 := by nlinarith
    have hpr_le0 : tensionPr α r ≤ 0 := by
      unfold tensionPr; nlinarith
    have hpr_ge : -1 ≤ tensionPr α r := by
      unfold tensionPr; nlinarith
    -- For r² ∈ [0, 1], f(u) = (1 - u)(1 - 3 u) = 3(u - 2/3)² - 1/3 ∈ [-1/3, 1].
    have hpoly_lo : -(1 / 3 : ℝ) ≤ (1 - r ^ 2) * (1 - 3 * r ^ 2) := by
      have : (1 - r ^ 2) * (1 - 3 * r ^ 2) + 1 / 3 = 3 * (r ^ 2 - 2 / 3) ^ 2 := by ring
      nlinarith [sq_nonneg (r ^ 2 - 2 / 3)]
    have hpoly_hi : (1 - r ^ 2) * (1 - 3 * r ^ 2) ≤ 1 := by
      have : 1 - (1 - r ^ 2) * (1 - 3 * r ^ 2) = r ^ 2 * (4 - 3 * r ^ 2) := by ring
      nlinarith
    have hpt_lo : -1 ≤ tensionPt α r := by
      unfold tensionPt; nlinarith
    have hpt_hi : tensionPt α r ≤ 1 := by
      unfold tensionPt; nlinarith
    constructor
    · unfold satisfiesWEC
      exact ⟨by norm_num, by linarith, by linarith, by linarith⟩
    · unfold satisfiesDEC
      exact ⟨by norm_num, abs_le.mpr ⟨hpr_ge, by linarith⟩, abs_le.mpr ⟨hpt_lo, hpt_hi⟩⟩
  · have hderiv : ∀ r ∈ Set.uIcc (0 : ℝ) s,
        HasDerivAt (fun x => x ^ 3 / 3 + x ^ 3 * tensionPr α x)
          (r ^ 2 * tolmanActiveDensity 1 (tensionPr α r) (tensionPt α r) (tensionPt α r)) r := by
      intro r _
      have h1 : HasDerivAt (fun x : ℝ => x ^ 3 / 3) (r ^ 2) r := by
        have hp := hasDerivAt_pow 3 r
        convert hp.div_const 3 using 1
        ring
      have h2 := spherical_hydrostatic_pressure_trace_hasDerivAt
        (tensionPr α) (tensionPr' α) (tensionPt α) r
        (tensionPr_hasDerivAt α r) (tension_hydrostatic_eq α r)
      convert h1.add h2 using 1
      unfold tolmanActiveDensity
      ring
    have hint : IntervalIntegrable
        (fun r => r ^ 2 * tolmanActiveDensity 1 (tensionPr α r) (tensionPt α r) (tensionPt α r))
        volume 0 s := by
      unfold tolmanActiveDensity tensionPr tensionPt
      exact (Continuous.intervalIntegrable (by fun_prop) 0 s)
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint]
    unfold enclosedActiveMass tensionPr
    ring
  · unfold enclosedActiveMass; ring
  · unfold enclosedActiveMass; norm_num

/-- Critical interior turning radius `s★(α) = √(1 - 1/√(3 α))` for `α > 1/3`. -/
def turningRadius (α : ℝ) : ℝ := Real.sqrt (1 - 1 / Real.sqrt (3 * α))

/-- **Theorem 2:** Sharp phase-transition dichotomy at `α_c = 1/3` and strict monotonicity of
the interior repulsion turning radius `s★(α)`. -/
theorem tension_sphere_critical_threshold_dichotomy :
    (∀ α s : ℝ, 0 ≤ α → α ≤ 1 / 3 → 0 ≤ s → s ≤ 1 → 0 ≤ enclosedActiveMass α s) ∧
    (∀ α : ℝ, 1 / 3 < α → α ≤ 1 →
      0 < turningRadius α ∧ turningRadius α < 1 ∧
      enclosedActiveMass α (turningRadius α) = 0 ∧
      (∀ s : ℝ, 0 < s → s < turningRadius α → enclosedActiveMass α s < 0) ∧
      (∀ s : ℝ, turningRadius α < s → s ≤ 1 → 0 < enclosedActiveMass α s)) ∧
    (∀ α₁ α₂ : ℝ, 1 / 3 < α₁ → α₁ < α₂ → α₂ ≤ 1 →
      turningRadius α₁ < turningRadius α₂) := by
  refine ⟨?_, ?_, ?_⟩
  · intro α s hα0 hα1 hs0 hs1
    unfold enclosedActiveMass
    have hs3 : 0 ≤ s ^ 3 := pow_nonneg hs0 3
    have hsq : (1 - s ^ 2) ^ 2 ≤ 1 := by
      have h1 : 0 ≤ 1 - s ^ 2 := by nlinarith
      have h2 : 1 - s ^ 2 ≤ 1 := by nlinarith
      nlinarith
    have hfac : 0 ≤ 1 / 3 - α * (1 - s ^ 2) ^ 2 := by nlinarith
    exact mul_nonneg hs3 hfac
  · intro α hαlo hαhi
    have h3α_gt1 : 1 < 3 * α := by linarith
    have h3α_pos : 0 < 3 * α := by linarith
    have hsq3α_gt1 : 1 < Real.sqrt (3 * α) := by
      rw [← Real.sqrt_one]
      exact Real.sqrt_lt_sqrt (by norm_num) h3α_gt1
    have hinv_pos : 0 < 1 / Real.sqrt (3 * α) := div_pos one_pos (by linarith)
    have hinv_lt1 : 1 / Real.sqrt (3 * α) < 1 := (div_lt_one (by linarith)).mpr hsq3α_gt1
    have harg_pos : 0 < 1 - 1 / Real.sqrt (3 * α) := by linarith
    have harg_lt1 : 1 - 1 / Real.sqrt (3 * α) < 1 := by linarith
    have hsstar_pos : 0 < turningRadius α := Real.sqrt_pos.mpr harg_pos
    have hsstar_lt1 : turningRadius α < 1 := by
      calc turningRadius α = Real.sqrt (1 - 1 / Real.sqrt (3 * α)) := rfl
        _ < Real.sqrt 1 := Real.sqrt_lt_sqrt (le_of_lt harg_pos) harg_lt1
        _ = 1 := Real.sqrt_one
    have hsstar_sq : (turningRadius α) ^ 2 = 1 - 1 / Real.sqrt (3 * α) :=
      Real.sq_sqrt (le_of_lt harg_pos)
    have h1msstar_sq : 1 - (turningRadius α) ^ 2 = 1 / Real.sqrt (3 * α) := by linarith
    have hsq_eq : (1 - (turningRadius α) ^ 2) ^ 2 = 1 / (3 * α) := by
      rw [h1msstar_sq, div_pow, one_pow, Real.sq_sqrt (le_of_lt h3α_pos)]
    have hzero : enclosedActiveMass α (turningRadius α) = 0 := by
      unfold enclosedActiveMass
      rw [hsq_eq]
      have hαne : α ≠ 0 := by linarith
      field_simp [hαne]
      ring
    refine ⟨hsstar_pos, hsstar_lt1, hzero, ?_, ?_⟩
    · intro s hs0 hlt
      unfold enclosedActiveMass
      have hs2_lt : s ^ 2 < (turningRadius α) ^ 2 := by nlinarith
      have h1ms_gt : 1 - (turningRadius α) ^ 2 < 1 - s ^ 2 := by linarith
      have h1msstar_pos : 0 < 1 - (turningRadius α) ^ 2 := by linarith
      have hsq_gt : (1 - (turningRadius α) ^ 2) ^ 2 < (1 - s ^ 2) ^ 2 := by nlinarith
      have hfac_neg : 1 / 3 - α * (1 - s ^ 2) ^ 2 < 0 := by
        have h1 : α * (1 - (turningRadius α) ^ 2) ^ 2 = 1 / 3 := by
          rw [hsq_eq]
          have hαne : α ≠ 0 := by linarith
          field_simp [hαne]
        nlinarith
      exact mul_neg_of_pos_of_neg (pow_pos hs0 3) hfac_neg
    · intro s hgt hs1
      unfold enclosedActiveMass
      have hs0 : 0 < s := lt_trans hsstar_pos hgt
      have hs2_gt : (turningRadius α) ^ 2 < s ^ 2 := by nlinarith
      have h1ms_nonneg : 0 ≤ 1 - s ^ 2 := by nlinarith
      have h1ms_lt : 1 - s ^ 2 < 1 - (turningRadius α) ^ 2 := by linarith
      have hsq_lt : (1 - s ^ 2) ^ 2 < (1 - (turningRadius α) ^ 2) ^ 2 := by nlinarith
      have hfac_pos : 0 < 1 / 3 - α * (1 - s ^ 2) ^ 2 := by
        have h1 : α * (1 - (turningRadius α) ^ 2) ^ 2 = 1 / 3 := by
          rw [hsq_eq]
          have hαne : α ≠ 0 := by linarith
          field_simp [hαne]
        nlinarith
      exact mul_pos (pow_pos hs0 3) hfac_pos
  · intro α₁ α₂ h1 h12 _h2
    unfold turningRadius
    have h3α1_pos : 0 < 3 * α₁ := by linarith
    have h3α1_lt : 3 * α₁ < 3 * α₂ := by linarith
    have hsq_lt : Real.sqrt (3 * α₁) < Real.sqrt (3 * α₂) :=
      Real.sqrt_lt_sqrt (le_of_lt h3α1_pos) h3α1_lt
    have hsq1_gt1 : 1 < Real.sqrt (3 * α₁) := by
      rw [← Real.sqrt_one]; exact Real.sqrt_lt_sqrt (by norm_num) (by linarith)
    have hinv_lt : 1 / Real.sqrt (3 * α₂) < 1 / Real.sqrt (3 * α₁) :=
      one_div_lt_one_div_of_lt (by linarith) hsq_lt
    have harg1_nonneg : 0 ≤ 1 - 1 / Real.sqrt (3 * α₁) := by
      have : 1 / Real.sqrt (3 * α₁) < 1 := (div_lt_one (by linarith)).mpr hsq1_gt1
      linarith
    exact Real.sqrt_lt_sqrt harg1_nonneg (by linarith)

/-! ## Section 2: Living-Modulated Tension Sphere & Hollow-Core Null -/

/-- Radial pressure of a tension sphere modulated by any smooth radial living-stiffness field `f`. -/
def modPr (α₀ : ℝ) (f : ℝ → ℝ) (s : ℝ) : ℝ := -(α₀ * f s * (1 - s ^ 2) ^ 2)

/-- Exact derivative of `modPr α₀ f` given `HasDerivAt f (f' s) s`. -/
def modPr' (α₀ : ℝ) (f f' : ℝ → ℝ) (s : ℝ) : ℝ :=
  -(α₀ * (f' s * (1 - s ^ 2) ^ 2 - 4 * s * f s * (1 - s ^ 2)))

/-- Hydrostatically balanced tangential pressure `p_t = p_r + (1/2) s p_r'`. -/
def modPt (α₀ : ℝ) (f f' : ℝ → ℝ) (s : ℝ) : ℝ :=
  modPr α₀ f s + (1 / 2) * s * modPr' α₀ f f' s

lemma modPr_hasDerivAt (α₀ : ℝ) (f f' : ℝ → ℝ) (s : ℝ) (hf : HasDerivAt f (f' s) s) :
    HasDerivAt (modPr α₀ f) (modPr' α₀ f f' s) s := by
  unfold modPr modPr'
  have hp : HasDerivAt (fun x : ℝ => x ^ 2) (2 * s) s := by
    simpa using hasDerivAt_pow 2 s
  have h1 : HasDerivAt (fun x : ℝ => (1 : ℝ) - x ^ 2) (0 - 2 * s) s :=
    (hasDerivAt_const s (1 : ℝ)).sub hp
  have hsq : HasDerivAt (fun x : ℝ => (1 - x ^ 2) ^ 2) (2 * (1 - s ^ 2) ^ 1 * (0 - 2 * s)) s :=
    h1.pow 2
  have hmul : HasDerivAt (fun x => α₀ * f x * (1 - x ^ 2) ^ 2)
      ((α₀ * f' s) * (1 - s ^ 2) ^ 2 + (α₀ * f s) * (2 * (1 - s ^ 2) ^ 1 * (0 - 2 * s))) s :=
    (hf.const_mul α₀).mul hsq
  convert hmul.neg using 1
  ring

/-- **Theorem 3:** Automatic boundary vanishing (`p_r(1) = p_t(1) = 0`), exact hydrostatic
balance, exact Tolman–Laue exterior cancellation, and exact enclosed interior active mass
for ANY smooth radial living-stiffness modulation `f`. -/
theorem living_modulated_tension_sphere_exact_laue_closure
    (α₀ : ℝ) (f f' : ℝ → ℝ)
    (hf : ∀ r ∈ Set.uIcc (0 : ℝ) 1, HasDerivAt f (f' r) r)
    (hint : IntervalIntegrable (fun r => r ^ 2 * (modPr α₀ f r + 2 * modPt α₀ f f' r)) volume 0 1) :
    modPr α₀ f 1 = 0 ∧
    modPt α₀ f f' 1 = 0 ∧
    (∀ r : ℝ, r * modPr' α₀ f f' r + 2 * (modPr α₀ f r - modPt α₀ f f' r) = 0) ∧
    (∫ r in (0 : ℝ)..1, r ^ 2 * (modPr α₀ f r + 2 * modPt α₀ f f' r)) = 0 ∧
    (∀ s ∈ Set.Icc (0 : ℝ) 1,
      (∫ r in (0 : ℝ)..s,
        r ^ 2 * tolmanActiveDensity 1 (modPr α₀ f r) (modPt α₀ f f' r) (modPt α₀ f f' r))
        = s ^ 3 * (1 / 3 - α₀ * f s * (1 - s ^ 2) ^ 2)) := by
  have heq : ∀ r : ℝ, r * modPr' α₀ f f' r + 2 * (modPr α₀ f r - modPt α₀ f f' r) = 0 := by
    intro r; unfold modPt; ring
  have hbc : modPr α₀ f 1 = 0 := by unfold modPr; ring
  have hbc_pt : modPt α₀ f f' 1 = 0 := by unfold modPt modPr modPr'; ring
  have hderiv_all : ∀ r ∈ Set.uIcc (0 : ℝ) 1, HasDerivAt (modPr α₀ f) (modPr' α₀ f f' r) r :=
    fun r hr => modPr_hasDerivAt α₀ f f' r (hf r hr)
  refine ⟨hbc, hbc_pt, heq,
    tolman_laue_spherical_pressure_integral_zero (modPr α₀ f) (modPr' α₀ f f') (modPt α₀ f f') 1
      hderiv_all (fun r _ => heq r) hint hbc, ?_⟩
  intro s ⟨hs0, hs1⟩
  have hsub : Set.uIcc (0 : ℝ) s ⊆ Set.uIcc (0 : ℝ) 1 := by
    rw [Set.uIcc_of_le hs0, Set.uIcc_of_le (by norm_num)]
    exact Set.Icc_subset_Icc_right hs1
  have hF : ∀ r ∈ Set.uIcc (0 : ℝ) s,
      HasDerivAt (fun x => x ^ 3 / 3 + x ^ 3 * modPr α₀ f x)
        (r ^ 2 * tolmanActiveDensity 1 (modPr α₀ f r) (modPt α₀ f f' r) (modPt α₀ f f' r)) r := by
    intro r hr
    have h1 : HasDerivAt (fun x : ℝ => x ^ 3 / 3) (r ^ 2) r := by
      convert (hasDerivAt_pow 3 r).div_const 3 using 1; ring
    have h2 := spherical_hydrostatic_pressure_trace_hasDerivAt
      (modPr α₀ f) (modPr' α₀ f f') (modPt α₀ f f') r (hderiv_all r (hsub hr)) (heq r)
    convert h1.add h2 using 1
    unfold tolmanActiveDensity; ring
  have hint_p_s : IntervalIntegrable (fun r => r ^ 2 * (modPr α₀ f r + 2 * modPt α₀ f f' r)) volume 0 s :=
    hint.mono_set hsub
  have hint_1_s : IntervalIntegrable (fun r : ℝ => r ^ 2) volume 0 s :=
    (continuous_pow 2).intervalIntegrable 0 s
  have hint_tot : IntervalIntegrable
      (fun r => r ^ 2 * tolmanActiveDensity 1 (modPr α₀ f r) (modPt α₀ f f' r) (modPt α₀ f f' r))
      volume 0 s := by
    have hrew : (fun r => r ^ 2 * tolmanActiveDensity 1 (modPr α₀ f r) (modPt α₀ f f' r) (modPt α₀ f f' r))
        = fun r => r ^ 2 + r ^ 2 * (modPr α₀ f r + 2 * modPt α₀ f f' r) := by
      ext r; unfold tolmanActiveDensity; ring
    rw [hrew]; exact hint_1_s.add hint_p_s
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hF hint_tot]
  unfold modPr; ring

/-- **Theorem 4:** Hollow spherical vacuum core null (`bridge-audit.md:182`): inside a vacuum
cavity `[0, R_in]` bounded by a self-balanced shell `[R_in, R_out]` with `p_r(R_in) = p_r(R_out) = 0`,
the enclosed active source is identically zero throughout `[0, R_in]`, while exterior active mass
at `R_out` equals the shell's rest mass. -/
theorem hollow_spherical_shell_zero_interior_active_source
    (ρ p_r p_r' p_t : ℝ → ℝ) (R_in R_out : ℝ)
    (hvac : ∀ r ∈ Set.Icc (0 : ℝ) R_in, ρ r = 0 ∧ p_r r = 0 ∧ p_t r = 0)
    (hderiv : ∀ r ∈ Set.uIcc R_in R_out, HasDerivAt p_r (p_r' r) r)
    (heq : ∀ r ∈ Set.uIcc R_in R_out, r * p_r' r + 2 * (p_r r - p_t r) = 0)
    (hint_rho : IntervalIntegrable (fun r => r ^ 2 * ρ r) volume R_in R_out)
    (hint_p : IntervalIntegrable (fun r => r ^ 2 * (p_r r + 2 * p_t r)) volume R_in R_out)
    (hbc_in : p_r R_in = 0) (hbc_out : p_r R_out = 0) :
    (∀ s ∈ Set.Icc (0 : ℝ) R_in,
      (∫ r in (0 : ℝ)..s, r ^ 2 * tolmanActiveDensity (ρ r) (p_r r) (p_t r) (p_t r)) = 0) ∧
    (∫ r in R_in..R_out, r ^ 2 * tolmanActiveDensity (ρ r) (p_r r) (p_t r) (p_t r))
      = ∫ r in R_in..R_out, r ^ 2 * ρ r := by
  constructor
  · intro s ⟨hs0, hs1⟩
    have hzero : ∀ r ∈ Set.uIcc (0 : ℝ) s,
        r ^ 2 * tolmanActiveDensity (ρ r) (p_r r) (p_t r) (p_t r) = 0 := by
      intro r hr
      rw [Set.uIcc_of_le hs0] at hr
      obtain ⟨h1, h2, h3⟩ := hvac r ⟨hr.1, le_trans hr.2 hs1⟩
      unfold tolmanActiveDensity; rw [h1, h2, h3]; ring
    rw [intervalIntegral.integral_congr hzero, intervalIntegral.integral_zero]
  · have hrew : (fun r => r ^ 2 * tolmanActiveDensity (ρ r) (p_r r) (p_t r) (p_t r))
        = fun r => r ^ 2 * ρ r + r ^ 2 * (p_r r + 2 * p_t r) := by
      ext r; unfold tolmanActiveDensity; ring
    have hF : ∀ r ∈ Set.uIcc R_in R_out,
        HasDerivAt (fun x => x ^ 3 * p_r x) (r ^ 2 * (p_r r + 2 * p_t r)) r :=
      fun r hr => spherical_hydrostatic_pressure_trace_hasDerivAt p_r p_r' p_t r
        (hderiv r hr) (heq r hr)
    have hp0 : ∫ r in R_in..R_out, r ^ 2 * (p_r r + 2 * p_t r) = 0 := by
      rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hF hint_p, hbc_in, hbc_out]
      ring
    rw [hrew, intervalIntegral.integral_add hint_rho hint_p, hp0, add_zero]

/-! ## Section 3: Discrete Open-vs-Closed Support Laue Cancellation & Skyrmion Derrick Virial -/

/-- **Theorem 5:** Exact discrete finite-lattice open-vs-closed support cancellation AND exact
3D Skyrmion Hilbert scaling trace (`E(λ) = λ E₂ + λ⁻¹ E₄ + λ³ E₀`, `Tr P = -(E₂ - E₄ + 3 E₀)`). -/
theorem discrete_laue_support_cancellation_and_derrick_virial
    {ι : Type*} [Fintype ι] (ρ_lat trP_lat trP_sup : ι → ℝ) (E₂ E₄ E₀ : ℝ) :
    ((∑ x : ι, trP_sup x = -(∑ x : ι, trP_lat x)) ↔
      (∑ x : ι, (trP_lat x + trP_sup x) = 0)) ∧
    ((∑ x : ι, (trP_lat x + trP_sup x) = 0) →
      (∑ x : ι, (ρ_lat x + (trP_lat x + trP_sup x)) = ∑ x : ι, ρ_lat x)) ∧
    HasDerivAt (fun lam : ℝ => lam * E₂ + lam⁻¹ * E₄ + lam ^ 3 * E₀)
      (E₂ - E₄ + 3 * E₀) 1 ∧
    ((E₂ + E₄ + E₀) + (-(E₂ - E₄ + 3 * E₀)) = 2 * E₄ - 2 * E₀) ∧
    (E₂ - E₄ + 3 * E₀ = 0 → (E₂ + E₄ + E₀) + (-(E₂ - E₄ + 3 * E₀)) = E₂ + E₄ + E₀) := by
  refine ⟨?_, ?_, ?_, by ring, fun h => by linarith⟩
  · rw [Finset.sum_add_distrib]
    constructor <;> intro h <;> linarith
  · intro h0
    have hsplit : ∑ x : ι, (ρ_lat x + (trP_lat x + trP_sup x))
        = (∑ x : ι, ρ_lat x) + ∑ x : ι, (trP_lat x + trP_sup x) := Finset.sum_add_distrib
    rw [hsplit, h0, add_zero]
  · have h1 : HasDerivAt (fun lam : ℝ => lam * E₂) E₂ 1 := by
      simpa using (hasDerivAt_id (1 : ℝ)).mul_const E₂
    have h2 : HasDerivAt (fun lam : ℝ => lam⁻¹ * E₄) (-E₄) 1 := by
      have hi : HasDerivAt (fun lam : ℝ => lam⁻¹) (-((1 : ℝ) ^ 2)⁻¹) 1 :=
        hasDerivAt_inv (x := (1 : ℝ)) (by norm_num)
      convert hi.mul_const E₄ using 1; ring
    have h3 : HasDerivAt (fun lam : ℝ => lam ^ 3 * E₀) (3 * E₀) 1 := by
      have hp3 : HasDerivAt (fun lam : ℝ => lam ^ 3) (3 * (1 : ℝ) ^ 2) 1 := by
        simpa using hasDerivAt_pow 3 (1 : ℝ)
      convert hp3.mul_const E₀ using 1; ring
    convert (h1.add h2).add h3 using 1

/-! ## Section 4: Fluidized 4D Metric PPN-γ = +1, Solid-Shear Obstruction & Yukawa Ratio -/

/-- Effective 4D metric potential energy with solid-mesh shear penalty `m_s² ≥ 0`. -/
def metricEnergy4D (κ k2 ms2 ρ Φ Ψ : ℝ) : ℝ :=
  κ * k2 * (2 * Ψ ^ 2 - 4 * Φ * Ψ + ms2 * (Φ + Ψ) ^ 2) + ρ * Φ

/-- Stationary PPN ratio `γ_PPN(m_s²) = (2 - m_s²) / (2 + m_s²)`. -/
def ppnGamma (ms2 : ℝ) : ℝ := (2 - ms2) / (2 + ms2)

/-- **Theorem 6:** Exact fluidized-metric PPN `γ = +1` iff solid shear rigidity `m_s² = 0`,
strict global minimization in `Ψ` at fixed `Φ` (`Ψ* = γ_PPN(m_s²) Φ`), exact reduced functional
`E(Φ, Ψ*) = -2 κ k² ((2 - 3 m_s²)/(2 + m_s²)) Φ² + ρ Φ` (proving that holding `Φ` fixed at
`m_s² > 0` is a fixed-lapse diagnostic rather than joint `(Φ, Ψ)` stationarity), strict
degradation for `m_s² > 0`, and exact massless `1/r` Poisson law `4 κ k² Φ = ρ` at `m_s² = 0`. -/
theorem fluidized_metric_ppn_gamma_and_solid_shear_obstruction
    {κ k2 ms2 ρ Φ Ψ : ℝ} (hκ : 0 < κ) (hk2 : 0 < k2) (hms : 0 ≤ ms2) :
    let Ψs := ppnGamma ms2 * Φ
    metricEnergy4D κ k2 ms2 ρ Φ Ψ - metricEnergy4D κ k2 ms2 ρ Φ Ψs
      = κ * k2 * (2 + ms2) * (Ψ - Ψs) ^ 2 ∧
    0 ≤ metricEnergy4D κ k2 ms2 ρ Φ Ψ - metricEnergy4D κ k2 ms2 ρ Φ Ψs ∧
    metricEnergy4D κ k2 ms2 ρ Φ Ψs
      = -2 * κ * k2 * ((2 - 3 * ms2) / (2 + ms2)) * Φ ^ 2 + ρ * Φ ∧
    (ppnGamma ms2 = 1 ↔ ms2 = 0) ∧
    (0 < ms2 → ppnGamma ms2 < 1) ∧
    (ms2 = 0 →
      (HasDerivAt (fun φ => metricEnergy4D κ k2 0 ρ φ φ) (-4 * κ * k2 * Φ + ρ) Φ ∧
       (-4 * κ * k2 * Φ + ρ = 0 ↔ 4 * κ * k2 * Φ = ρ))) := by
  dsimp only
  have hden : 2 + ms2 ≠ 0 := by linarith
  have hdiff : metricEnergy4D κ k2 ms2 ρ Φ Ψ - metricEnergy4D κ k2 ms2 ρ Φ (ppnGamma ms2 * Φ)
      = κ * k2 * (2 + ms2) * (Ψ - ppnGamma ms2 * Φ) ^ 2 := by
    unfold metricEnergy4D ppnGamma
    field_simp [hden]
    ring
  have hred : metricEnergy4D κ k2 ms2 ρ Φ (ppnGamma ms2 * Φ)
      = -2 * κ * k2 * ((2 - 3 * ms2) / (2 + ms2)) * Φ ^ 2 + ρ * Φ := by
    unfold metricEnergy4D ppnGamma
    field_simp [hden]
    ring
  refine ⟨hdiff, ?_, hred, ?_, ?_, ?_⟩
  · rw [hdiff]
    exact mul_nonneg (mul_nonneg (mul_nonneg (le_of_lt hκ) (le_of_lt hk2)) (by linarith))
      (sq_nonneg _)
  · unfold ppnGamma
    rw [div_eq_one_iff_eq hden]
    constructor <;> intro h <;> linarith
  · intro hpos
    unfold ppnGamma
    rw [div_lt_one (by linarith)]
    linarith
  · intro h0
    subst h0
    constructor
    · have hsimp : (fun φ : ℝ => metricEnergy4D κ k2 0 ρ φ φ)
          = fun φ => (-2 * κ * k2) * φ ^ 2 + ρ * φ := by
        ext φ; unfold metricEnergy4D; ring
      rw [hsimp]
      have hp : HasDerivAt (fun φ : ℝ => φ ^ 2) (2 * Φ) Φ := by
        simpa using hasDerivAt_pow 2 Φ
      have h1 : HasDerivAt (fun φ : ℝ => (-2 * κ * k2) * φ ^ 2) ((-2 * κ * k2) * (2 * Φ)) Φ :=
        hp.const_mul (-2 * κ * k2)
      have h2 : HasDerivAt (fun φ : ℝ => ρ * φ) ρ Φ := by
        simpa using (hasDerivAt_id Φ).const_mul ρ
      convert h1.add h2 using 1; ring
    · constructor <;> intro h <;> linarith

/-- **Theorem 7:** Exact analytical separation between Yukawa-screened scalar `K` (`e^{-m r}/r`)
and massless `1/r` fluidized metric potential (`1/r`): strictly `< 1`, strictly decreasing,
and strictly below any target threshold `ε > 0` beyond `r > max(0, -log(ε)/m)`. -/
theorem yukawa_screening_vs_massless_1overr_ratio_bound
    {m : ℝ} (hm : 0 < m) :
    (∀ r : ℝ, 0 < r → (Real.exp (-(m * r)) / r) / (1 / r) = Real.exp (-(m * r))) ∧
    (∀ r : ℝ, 0 < r → Real.exp (-(m * r)) < 1) ∧
    (∀ r₁ r₂ : ℝ, r₁ < r₂ → Real.exp (-(m * r₂)) < Real.exp (-(m * r₁))) ∧
    (∀ ε : ℝ, 0 < ε → ∀ r : ℝ, (-Real.log ε) / m < r → Real.exp (-(m * r)) < ε) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro r hr; have hr0 : r ≠ 0 := ne_of_gt hr; field_simp [hr0]
  · intro r hr; exact Real.exp_lt_one_iff.mpr (by nlinarith)
  · intro r₁ r₂ h12; exact Real.exp_lt_exp.mpr (by nlinarith)
  · intro ε hε r hr
    have h1 : -Real.log ε < m * r := by
      have := mul_lt_mul_of_pos_left hr hm
      have hm0 : m ≠ 0 := ne_of_gt hm
      have hmul : m * (-Real.log ε / m) = -Real.log ε := by field_simp [hm0]
      linarith
    have h2 : -(m * r) < Real.log ε := by linarith
    calc Real.exp (-(m * r)) < Real.exp (Real.log ε) := Real.exp_lt_exp.mpr h2
      _ = ε := Real.exp_log hε

/-! ## Section 5: Thermal Living Cavity Second-Law & Relativistic Tension-Gap Bookkeeping -/

/-- **Theorem 8:** Exact 2-bath Carnot reversible work-equivalent positivity in both refrigerator
form `(T_h / T_c - 1) J_Q > 0` and warm-core heat-pump form `(1 - T_c / T_h) J_Q > 0`
(`T_h > T_c > 0, J_Q > 0`), and exact dimensionless relativistic tension-threshold equivalence
(`χ_tens = |p_r| / (ρ_bar / 3)`). -/
theorem thermal_cavity_second_law_and_tension_gap_bookkeeping
    {T_c T_h J_Q ρ_bar p_r : ℝ} (hTc : 0 < T_c) (hTh : T_c < T_h) (hJQ : 0 < J_Q)
    (hρ : 0 < ρ_bar) :
    0 < (T_h / T_c - 1) * J_Q ∧
    0 < (1 - T_c / T_h) * J_Q ∧
    (ρ_bar + 3 * p_r < 0 ↔ p_r < 0 ∧ 1 < |p_r| / (ρ_bar / 3)) ∧
    (|p_r| / (ρ_bar / 3) < 1 → 0 < ρ_bar + 3 * p_r) := by
  have hcarnot_ref : 0 < (T_h / T_c - 1) * J_Q := by
    have hgt1 : 1 < T_h / T_c := (one_lt_div hTc).mpr hTh
    exact mul_pos (by linarith) hJQ
  have hTh_pos : 0 < T_h := lt_trans hTc hTh
  have hcarnot_hp : 0 < (1 - T_c / T_h) * J_Q := by
    have hlt1 : T_c / T_h < 1 := (div_lt_one hTh_pos).mpr hTh
    exact mul_pos (by linarith) hJQ
  have hρ3 : 0 < ρ_bar / 3 := by linarith
  refine ⟨hcarnot_ref, hcarnot_hp, ?_, ?_⟩
  · constructor
    · intro hneg
      have hpr_neg : p_r < 0 := by linarith
      refine ⟨hpr_neg, ?_⟩
      rw [one_lt_div hρ3, abs_of_neg hpr_neg]
      linarith
    · rintro ⟨hpr_neg, hgt⟩
      rw [one_lt_div hρ3, abs_of_neg hpr_neg] at hgt
      linarith
  · intro hlt
    rw [div_lt_one hρ3] at hlt
    have hlo : -(ρ_bar / 3) < p_r := (abs_lt.mp hlt).1
    linarith

/-! ## Section 6: Linearized GR Separated Potentials (Timelike Repulsion vs. Null Focusing) -/

/-- Enclosed linearized-GR optical source `∫₀ˢ r² (2ρ + p_r + 2 p_t) dr` for `ρ ≡ 1` and amplitude `α`. -/
def enclosedOpticalSource (α s : ℝ) : ℝ := s ^ 3 * (2 / 3 - α * (1 - s ^ 2) ^ 2)

/-- **Theorem 9:** Exact separation between timelike gravity (`Φ`, sourced by `ρ + p_r + 2 p_t`)
and null-ray / optical gravity (`Φ + Ψ`, sourced by `2ρ + p_r + 2 p_t` because `∇²Ψ = 4πG ρ`
in linearized GR):
  1. Exact enclosed optical source integral equals `s³ (2/3 - α (1 - s²)²)`,
  2. Exterior optical source at `s = 1` equals `+2/3 = 2 · (1/3)` (exact Einstein doubling),
  3. Under WEC, every null ray direction `(cos²θ, sin²θ)` satisfies pointwise NEC
     `ρ + p_r c² + p_t s² ≥ 0` (consistent with inward integrated focusing audited in `G0`),
  4. For `1/3 < α ≤ 2/3`, timelike repulsion is already open (`m_act < 0` on `(0, s★)`)
     while the optical source integral stays strictly positive on all of `(0, 1]`,
  5. At our Pillar 3 benchmark `α = 4/5, s = 1/2`, timelike active mass is strictly negative
     (`-7/480`) while optical enclosed source is strictly positive (`+13/480`). -/
theorem linearized_gr_separated_potentials_optical_vs_timelike
    (α s : ℝ) :
    (∫ r in (0 : ℝ)..s,
      r ^ 2 * (2 * (1 : ℝ) + tensionPr α r + 2 * tensionPt α r))
      = enclosedOpticalSource α s ∧
    enclosedOpticalSource α 1 = 2 / 3 ∧
    (∀ ρ pr pt c2 s2 : ℝ,
      satisfiesWEC ρ pr pt pt → 0 ≤ c2 → 0 ≤ s2 → c2 + s2 = 1 →
      0 ≤ ρ + pr * c2 + pt * s2) ∧
    (∀ α' s' : ℝ, 0 ≤ α' → α' ≤ 2 / 3 → 0 < s' → s' ≤ 1 →
      0 < enclosedOpticalSource α' s') ∧
    (enclosedActiveMass (4 / 5) (1 / 2) = -(7 / 480) ∧
      enclosedOpticalSource (4 / 5) (1 / 2) = 13 / 480) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · have hderiv : ∀ r ∈ Set.uIcc (0 : ℝ) s,
        HasDerivAt (fun x => (2 / 3 : ℝ) * x ^ 3 + x ^ 3 * tensionPr α x)
          (r ^ 2 * (2 * (1 : ℝ) + tensionPr α r + 2 * tensionPt α r)) r := by
      intro r _
      have h1 : HasDerivAt (fun x : ℝ => (2 / 3 : ℝ) * x ^ 3) (2 * r ^ 2) r := by
        convert (hasDerivAt_pow 3 r).const_mul (2 / 3 : ℝ) using 1
        ring
      have h2 := spherical_hydrostatic_pressure_trace_hasDerivAt
        (tensionPr α) (tensionPr' α) (tensionPt α) r
        (tensionPr_hasDerivAt α r) (tension_hydrostatic_eq α r)
      convert h1.add h2 using 1
      ring
    have hint : IntervalIntegrable
        (fun r => r ^ 2 * (2 * (1 : ℝ) + tensionPr α r + 2 * tensionPt α r)) volume 0 s := by
      unfold tensionPr tensionPt
      exact (Continuous.intervalIntegrable (by fun_prop) 0 s)
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint]
    unfold enclosedOpticalSource tensionPr
    ring
  · unfold enclosedOpticalSource; ring
  · intro ρ pr pt c2 s2 hwec hc2 hs2 hsum
    obtain ⟨_, h1, h2, _⟩ := hwec
    have hcomb : ρ + pr * c2 + pt * s2 = c2 * (ρ + pr) + s2 * (ρ + pt) := by
      have : ρ = (c2 + s2) * ρ := by rw [hsum, one_mul]
      linarith
    rw [hcomb]
    exact add_nonneg (mul_nonneg hc2 h1) (mul_nonneg hs2 h2)
  · intro α' s' hα0 hα1 hs0 hs1
    unfold enclosedOpticalSource
    have hs2_pos : 0 < s' ^ 2 := sq_pos_of_pos hs0
    have hs2_le1 : s' ^ 2 ≤ 1 := by nlinarith
    have h1ms_nonneg : 0 ≤ 1 - s' ^ 2 := by linarith
    have h1ms_lt1 : 1 - s' ^ 2 < 1 := by linarith
    have hsq_lt1 : (1 - s' ^ 2) ^ 2 < 1 := by nlinarith
    have hfac : 0 < 2 / 3 - α' * (1 - s' ^ 2) ^ 2 := by nlinarith
    exact mul_pos (pow_pos hs0 3) hfac
  · exact ⟨by unfold enclosedActiveMass; norm_num, by unfold enclosedOpticalSource; norm_num⟩


/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_filled_tension_sphere_wec_dec_and_exact_active_mass : NodeMeta :=
  { decl := ``filled_tension_sphere_wec_dec_and_exact_active_mass,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["IMPORTED: RepulsiveGravitySequesteringAndHorizons; SCOPE: prescribed filled tension sphere satisfies WEC+DEC with exact m_act(1/2)=-11/384", "PROVENANCE: lock-introduced (CB-015, sha256=9f9b67d6a07c5e88)"],
    title := "CB-015 — Filled tension-sphere WEC+DEC satisfaction and exact active mass",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/LivingTensionSphereAndMetricBridge.lean" }

def node_tension_sphere_critical_threshold_dichotomy : NodeMeta :=
  { decl := ``tension_sphere_critical_threshold_dichotomy,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: 1-parameter anisotropic tension sphere; SCOPE: exact critical threshold dichotomy for negative interior active mass", "PROVENANCE: lock-introduced (CB-015, sha256=9f9b67d6a07c5e88)"],
    title := "CB-015 — Tension-sphere critical threshold dichotomy",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/LivingTensionSphereAndMetricBridge.lean" }

def node_living_modulated_tension_sphere_exact_laue_closure : NodeMeta :=
  { decl := ``living_modulated_tension_sphere_exact_laue_closure,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: living-modulated anisotropic stress profile; SCOPE: exact static hydrostatic and Laue closure", "PROVENANCE: lock-introduced (CB-015, sha256=9f9b67d6a07c5e88)"],
    title := "CB-015 — Living-modulated tension-sphere exact Laue closure",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/LivingTensionSphereAndMetricBridge.lean" }

def node_hollow_spherical_shell_zero_interior_active_source : NodeMeta :=
  { decl := ``hollow_spherical_shell_zero_interior_active_source,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: hollow WEC+DEC spherical shell; SCOPE: exact zero interior active gravitational source", "PROVENANCE: lock-introduced (CB-015, sha256=9f9b67d6a07c5e88)"],
    title := "CB-015 — Hollow spherical shell zero interior active source",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/LivingTensionSphereAndMetricBridge.lean" }

def node_discrete_laue_support_cancellation_and_derrick_virial : NodeMeta :=
  { decl := ``discrete_laue_support_cancellation_and_derrick_virial,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: discrete lattice Hilbert stress; SCOPE: static support Laue cancellation and Derrick virial identity", "PROVENANCE: lock-introduced (CB-015, sha256=9f9b67d6a07c5e88)"],
    title := "CB-015 — Discrete Laue support cancellation and Derrick virial",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/LivingTensionSphereAndMetricBridge.lean" }

def node_fluidized_metric_ppn_gamma_and_solid_shear_obstruction : NodeMeta :=
  { decl := ``fluidized_metric_ppn_gamma_and_solid_shear_obstruction,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: fluidized vs solid metric kernel; SCOPE: PPN gamma selection and solid-shear obstruction", "PROVENANCE: lock-introduced (CB-015, sha256=9f9b67d6a07c5e88)"],
    title := "CB-015 — Fluidized metric PPN gamma and solid-shear obstruction",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/LivingTensionSphereAndMetricBridge.lean" }

def node_yukawa_screening_vs_massless_1overr_ratio_bound : NodeMeta :=
  { decl := ``yukawa_screening_vs_massless_1overr_ratio_bound,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: massive Yukawa vs massless 1/r kernel; SCOPE: strict monotonic decay and eventual upper bound exp(-m*r) < eps on screened-to-1/r ratio", "PROVENANCE: lock-introduced (CB-015, sha256=9f9b67d6a07c5e88)"],
    title := "CB-015 — Yukawa-to-1/r ratio monotonic decay and eventual upper bound",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/LivingTensionSphereAndMetricBridge.lean" }

def node_thermal_cavity_second_law_and_tension_gap_bookkeeping : NodeMeta :=
  { decl := ``thermal_cavity_second_law_and_tension_gap_bookkeeping,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: finite-temperature cavity heat budget; SCOPE: Second-Law and sub-relativistic tension-gap bookkeeping", "PROVENANCE: lock-introduced (CB-015, sha256=9f9b67d6a07c5e88)"],
    title := "CB-015 — Thermal cavity Second Law and sub-relativistic tension-gap bookkeeping",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/LivingTensionSphereAndMetricBridge.lean" }

def node_linearized_gr_separated_potentials_optical_vs_timelike : NodeMeta :=
  { decl := ``linearized_gr_separated_potentials_optical_vs_timelike,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: linearized GR potentials (Phi, Psi) for filled tension sphere; SCOPE: outward timelike push alongside inward optical bending", "PROVENANCE: lock-introduced (CB-015, sha256=9f9b67d6a07c5e88)"],
    title := "CB-015 — Linearized GR separated optical vs timelike potentials",
    paper := "Paper 07I / Foundation:experiments/coherence_bridge/LivingTensionSphereAndMetricBridge.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.LivingTensionSphereAndMetricBridge

#print axioms Foundation.Rung4.CoherenceBridge.Core.LivingTensionSphereAndMetricBridge.filled_tension_sphere_wec_dec_and_exact_active_mass
#print axioms Foundation.Rung4.CoherenceBridge.Core.LivingTensionSphereAndMetricBridge.tension_sphere_critical_threshold_dichotomy
#print axioms Foundation.Rung4.CoherenceBridge.Core.LivingTensionSphereAndMetricBridge.living_modulated_tension_sphere_exact_laue_closure
#print axioms Foundation.Rung4.CoherenceBridge.Core.LivingTensionSphereAndMetricBridge.hollow_spherical_shell_zero_interior_active_source
#print axioms Foundation.Rung4.CoherenceBridge.Core.LivingTensionSphereAndMetricBridge.discrete_laue_support_cancellation_and_derrick_virial
#print axioms Foundation.Rung4.CoherenceBridge.Core.LivingTensionSphereAndMetricBridge.fluidized_metric_ppn_gamma_and_solid_shear_obstruction
#print axioms Foundation.Rung4.CoherenceBridge.Core.LivingTensionSphereAndMetricBridge.yukawa_screening_vs_massless_1overr_ratio_bound
#print axioms Foundation.Rung4.CoherenceBridge.Core.LivingTensionSphereAndMetricBridge.thermal_cavity_second_law_and_tension_gap_bookkeeping
#print axioms Foundation.Rung4.CoherenceBridge.Core.LivingTensionSphereAndMetricBridge.linearized_gr_separated_potentials_optical_vs_timelike
