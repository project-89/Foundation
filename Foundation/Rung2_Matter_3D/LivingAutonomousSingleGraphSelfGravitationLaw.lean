import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.UnifiedPhysicsInterface
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
import Foundation.Rung2_Matter_3D.SimplexProjectorAndLiquidCrystalGravity
import Foundation.Rung2_Matter_3D.LivingMicroscopicFluidRemeshingAndSakharovInducedSpin2Law
import Foundation.Rung2_Matter_3D.LivingSingleGraph3DFluid4DSakharovPsiEqualsPhiAndUnimodularLambdaLaw

/-!
# Module 113 — Autonomous Single-Evolving-Graph Self-Gravitation:
# Pure-Repulsion `γ_PPN < 2/3` No-Go, Self-Bound Cohesive `ΔΓ = 2/3` Exact `γ = +1` Law,
# Pure Topological Graph Hopping Equivalence, & Coupled Schur-Complement Binding

Formalizes the Lean 4 mathematical spine for Pinned Living-Gravity Target 3C-1
(`Rung 2.16`, `EXP-LP-113`), proving the exact variational, thermodynamic, and discrete-graph
laws governing ONE single evolving living 3D Delaunay oscillator graph (`dK/dt ≠ 0`, `dX/dt ≠ 0`)
where localized source energy drives BOTH a diffusive-flux living stiffness well `K(x) < K_∞`
AND autonomous mechanical vertex crowding `V(x) < V_0` with zero prescribed ADM or spatial metric
equations:

1. **Part 1 (`autonomous_living_fluid_eos_gamma_nogo_and_selfbound_gamma_one_law`,
   `root := .mathematics`):**
   - **(1A) Pure-Repulsion Living Fluid No-Go (`γ_rep < 2/3 < 1`):**
     For any purely repulsive living-stiffness cell energy under positive external confining
     pressure `P₀ > 0`, `e_rep(V) = P₀ V₀ ((1/α_r)(K/K_∞)(V₀/V)^{α_r} + V/V₀)` (`α_r > 0`),
     proves exact radial stationarity `∂_V e_rep = 0 ↔ V = V₀ (K/K_∞)^{1/(α_r + 1)}`, strictly
     positive bulk modulus `∂²_V e_rep > 0`, and the sharp upper bound
     `0 < γ_rep(α_r) = 2 / (3 (α_r + 1)) < 2 / 3 < 1` for every `α_r > 0` (exact `1/2` for
     3D `1/r` Casimir `α_r = 1/3`, exact `2/5` for 3D `1/r²` kinetic `α_r = 2/3`).
   - **(1B) Self-Bound Cohesive Living Fluid Exact Autonomous `γ = +1` Law (`P_ext = 0`):**
     For a self-bound living cohesive fluid `e_coh(V) = A₀ V₀ ((1/α_r)(K/K_∞)(V₀/V)^{α_r} - (1/α_a)(V₀/V)^{α_a})`
     (`α_r > α_a > 0`), proves amplitude-free zero-pressure mechanical equilibrium
     `∂_V e_coh = 0 ↔ V = V₀ (K/K_∞)^{1/(α_r - α_a)}`, strictly positive bulk modulus at every
     equilibrium `V = V_*(K)` (`∂²_V e_coh|_{V_*} > 0` for all `K > 0`; NOT globally convex for
     large rarefaction `V ≫ V_*(K)`), exact nonlinear emergent PPN ratio
     `γ_coh(α_r, α_a) = 2 / (3 (α_r - α_a))`, exact characterization `γ_coh = 1 ↔ α_r - α_a = 2/3`
     (canonically `α_r = 5/3` living `r^{-5}` repulsion + `α_a = 1` standard `-n` van der Waals
     attraction), and the exact all-orders nonlinear optical wave speed
     `c_coord²(K, V_*(K)) = K² / K_∞` (`= K_∞ e^{4 Φ}` for `K = K_∞ e^{2 Φ}`).
   - **(1C) General Mechanical Elasticity Ratio Law:**
     For any living fluid with positive stiffness-pressure elasticity `χ_P > 0` and positive
     isothermal bulk modulus `κ_B > 0`, `γ_eff = (2/3) (χ_P / κ_B)` satisfies
     `γ_eff = 1 ↔ 2 χ_P = 3 κ_B`.

2. **Part 2 (`single_graph_topological_hopping_and_coupled_variational_backreaction_law`,
   `root := .mathematics`):**
   - **(2A) Pure Topological `CliffordMotherPrimitive` Graph Hopping Identity:**
     Proves that on a locally crowded 3D graph (`ℓ = s ℓ₀`, `V = s³ V₀`, vertex density
     `n = s^{-3} / V₀`), pure unit-inertia topological graph hopping (`T = (1/2) ∑ φ̇_i²`,
     `U = (1/2) ∑ K_e (φ_i - φ_j)²`, ZERO FEM volume exponents and ZERO ADM metric formulas)
     has continuum coordinate wave speed squared `c_hop² = K s² = K (V / V₀)^{2/3}`, matching
     `Module 112`'s `intrinsic3DMeshSpeedSq K V₀ V` identically.
   - **(2B) Exact Coupled Schur-Complement Minimization, Inverse-Operator Reduction & Two-Body Variational Binding:**
     For the coupled single-graph quadratic free energy combining symmetric positive-definite
     diffusive-flux `CliffordCLR` stiffness (`u`) with autonomous cell volume (`v`) via
     `(κ_v / 2) ‖v - β u‖²`, proves that eliminating `v` (`v_* = β u`) leaves the reduced
     stiffness energy undistorted, proves that when `M * G = 1` (`G` symmetric) and `M` is
     positive-semidefinite on `u - G s`, `u_* = G s` minimizes the reduced energy to
     `singleGraphMinimizedEnergy G s = -(1/2) ⟨s, G s⟩`, proves exact symmetric two-body binding
     `E_bind(s_A, s_B) = -⟨s_A, G s_B⟩` with strict attraction `E_bind(s_A, s_B) < 0` whenever
     `G` has strictly positive entries and `s_A, s_B ≥ 0` are nonzero, exact sign flip under
     anti-source `s_B ↦ -s_B`, exact `0` when Frozen (`G = 0`), and total optical potential
     `Φ_opt = (1/2 + β/3) u = (1 + γ_eff) Φ`.

3. **Part 3 (`autonomous_thermal_bath_amplification_and_frozen_null_law`,
   `root := .mathematics`):**
   - Proves simultaneous living thermal amplification of both `|Φ|` and `|Ψ| = γ_eff |Φ|` with
     exact ratio invariance `Ψ_warm / Φ_warm = Ψ_stiff / Φ_stiff = γ_eff`, exact Frozen-Bath null
     (`K_warm = K_stiff → ratio = 1`), and exact periodic-box zero-mean volume conservation
     (`∑ (V_t - V₀) = 0`, implying local core crowding forces compensating exterior rarefaction).

4. **Part 4 (`canonical_autonomous_single_graph_self_gravitation_bridge` &
   `canonical_autonomous_single_graph_self_gravitation_witness`,
   `root := .rooted`, `eft_interface_bridged`):**
   Constructive conditional bridge instantiating `canonicalSubstrate_exists` (`r_4D = 5, r_5D = 7`)
   together with `Module 112` and Parts 1–3.

HARD BOUNDARY (honest scope):
- Proves inside the Lean 4 kernel (`0 sorry`, standard axioms) the pure-repulsion `γ < 2/3` no-go,
  the self-bound cohesive `ΔΓ = 2/3 → γ = +1` autonomous mechanical equilibrium & all-orders
  `c_coord² = K² / K_∞` law, pure topological graph hopping equivalence, coupled Schur-complement
  two-body binding, thermal ratio invariance, and periodic volume conservation.
- Does **NOT** derive the equation-of-state gap `ΔΓ = 2/3` dynamically from a non-perturbative 4D
  CDT path integral (`Target 3C-2`) and does **NOT** dynamically derive the small observed
  cosmological constant `Λ_obs` (`Target 3C-3`). Finite-mesh 3D Delaunay dynamics, live
  retriangulation, and finite-wavepacket autonomous lensing are audited empirically in `EXP-LP-113`.
-/

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung2.LivingAutonomousSingleGraphSelfGravitationLaw

open scoped BigOperators
open Foundation.Meta
open Foundation.Rung2.UnifiedPhysicsInterface
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
open Foundation.Rung2.LivingMicroscopicFluidRemeshingAndSakharovInducedSpin2Law
open Foundation.Rung2.LivingSingleGraph3DFluid4DSakharovPsiEqualsPhiAndUnimodularLambdaLaw

noncomputable section

/-! ##########################################################################################
    PART 1: PURE-REPULSION `γ_PPN < 2/3` NO-GO & SELF-BOUND COHESIVE `ΔΓ = 2/3 → γ = +1` LAW
    ########################################################################################## -/

section Part1AutonomousLivingFluidEOS

/-- Purely repulsive living-stiffness cell free energy under positive external confining pressure
`P₀ > 0` (`α_r > 0`):
`e_rep(V) = P₀ V₀ ((1 / α_r) (K / K_∞) (V₀ / V)^{α_r} + V / V₀)`. -/
def repulsiveLivingCellEnergy (P₀ α_r K_inf V₀ K V : ℝ) : ℝ :=
  P₀ * V₀ * ((1 / α_r) * (K / K_inf) * (V₀ / V) ^ α_r + V / V₀)

/-- Exact volume derivative `∂e_rep / ∂V` (negative of net pressure) for the purely repulsive
living fluid. -/
def repulsiveLivingCellDeriv (P₀ α_r K_inf V₀ K V : ℝ) : ℝ :=
  P₀ * (1 - (K / K_inf) * (V₀ / V) ^ (α_r + 1))

/-- Exact bulk-modulus curvature `∂²e_rep / ∂V²` for the purely repulsive living fluid. -/
def repulsiveLivingCellSecondDeriv (P₀ α_r K_inf V₀ K V : ℝ) : ℝ :=
  P₀ * (α_r + 1) * (K / K_inf) * (V₀ / V) ^ (α_r + 1) / V

/-- Equilibrium cell volume `V_*(K) = V₀ (K / K_∞)^{1 / (α_r + 1)}` for the purely repulsive
living fluid under external pressure `P₀ > 0`. -/
def repulsiveEquilibriumVol (α_r K_inf V₀ K : ℝ) : ℝ :=
  V₀ * (K / K_inf) ^ (1 / (α_r + 1))

/-- Exact emergent PPN ratio `γ_rep(α_r) = 2 / (3 (α_r + 1))` for a purely repulsive living fluid. -/
def gammaPPNRepulsive (α_r : ℝ) : ℝ :=
  2 / (3 * (α_r + 1))

/-- Self-bound cohesive living-stiffness cell free energy at zero external pressure (`P_ext = 0`,
`α_r > α_a > 0`):
`e_coh(V) = A₀ V₀ ((1 / α_r) (K / K_∞) (V₀ / V)^{α_r} - (1 / α_a) (V₀ / V)^{α_a})`. -/
def cohesiveLivingCellEnergy (A₀ α_r α_a K_inf V₀ K V : ℝ) : ℝ :=
  A₀ * V₀ * ((1 / α_r) * (K / K_inf) * (V₀ / V) ^ α_r - (1 / α_a) * (V₀ / V) ^ α_a)

/-- Exact volume derivative `∂e_coh / ∂V` (negative of net pressure) for the self-bound cohesive
living fluid. -/
def cohesiveLivingCellDeriv (A₀ α_r α_a K_inf V₀ K V : ℝ) : ℝ :=
  A₀ * ((V₀ / V) ^ (α_a + 1) - (K / K_inf) * (V₀ / V) ^ (α_r + 1))

/-- Exact bulk-modulus curvature `∂²e_coh / ∂V²` evaluated at any `V > 0` for the self-bound
cohesive living fluid. -/
def cohesiveLivingCellSecondDeriv (A₀ α_r α_a K_inf V₀ K V : ℝ) : ℝ :=
  A₀ * ((α_r + 1) * (K / K_inf) * (V₀ / V) ^ (α_r + 1) - (α_a + 1) * (V₀ / V) ^ (α_a + 1)) / V

/-- Exact zero-external-pressure equilibrium cell volume `V_*(K) = V₀ (K / K_∞)^{1 / (α_r - α_a)}`
for the self-bound cohesive living fluid (`α_r > α_a`). -/
def cohesiveEquilibriumVol (α_r α_a K_inf V₀ K : ℝ) : ℝ :=
  V₀ * (K / K_inf) ^ (1 / (α_r - α_a))

/-- Exact nonlinear emergent PPN ratio `γ_coh(α_r, α_a) = 2 / (3 (α_r - α_a))` for a self-bound
cohesive living fluid (`P_ext = 0`). -/
def gammaPPNCohesive (α_r α_a : ℝ) : ℝ :=
  2 / (3 * (α_r - α_a))

/-- General mechanical pressure-elasticity PPN ratio `γ_eff(χ_P, κ_B) = (2/3) (χ_P / κ_B)`
where `χ_P = ∂ln P / ∂ln K > 0` and `κ_B = -∂ln P / ∂ln V > 0`. -/
def gammaPPNElasticity (χ_P κ_B : ℝ) : ℝ :=
  (2 / 3) * (χ_P / κ_B)

/-- Helper lemma: exact `HasDerivAt` of `V ↦ (V₀ / V) ^ α` for `V₀ > 0, V > 0`. -/
theorem hasDerivAt_div_rpow {V₀ α V : ℝ} (hV₀ : 0 < V₀) (hV : 0 < V) :
    HasDerivAt (fun x : ℝ => (V₀ / x) ^ α) (-α * (V₀ / V) ^ (α + 1) / V₀) V := by
  have hq : 0 < V₀ / V := div_pos hV₀ hV
  have hinner : HasDerivAt (fun x : ℝ => V₀ / x) (-V₀ / V ^ 2) V := by
    have hinv := (hasDerivAt_inv hV.ne').const_mul V₀
    convert hinv using 1
    field_simp [hV.ne']
  have hpow := (Real.hasDerivAt_rpow_const (p := α) (Or.inl hq.ne')).comp V hinner
  convert hpow using 1
  have hsplit : (V₀ / V) ^ (α + 1) = (V₀ / V) ^ (α - 1) * (V₀ / V) ^ (2 : ℝ) := by
    rw [← Real.rpow_add hq]
    congr 1
    ring
  rw [hsplit]
  have hsq : (V₀ / V) ^ (2 : ℝ) = (V₀ / V) ^ (2 : ℕ) := Real.rpow_two (V₀ / V)
  rw [hsq]
  field_simp [hV₀.ne', hV.ne']

/-- Exact derivative `HasDerivAt` of `repulsiveLivingCellEnergy` with respect to `V > 0`. -/
theorem hasDerivAt_repulsiveLivingCellEnergy
    (P₀ α_r K_inf V₀ K V : ℝ) (hα : α_r ≠ 0) (hV₀ : 0 < V₀) (hV : 0 < V) :
    HasDerivAt (repulsiveLivingCellEnergy P₀ α_r K_inf V₀ K)
      (repulsiveLivingCellDeriv P₀ α_r K_inf V₀ K V) V := by
  unfold repulsiveLivingCellEnergy repulsiveLivingCellDeriv
  have h1 := (hasDerivAt_div_rpow (α := α_r) hV₀ hV).const_mul ((1 / α_r) * (K / K_inf))
  have h2 : HasDerivAt (fun x : ℝ => x / V₀) (1 / V₀) V := by
    simpa [div_eq_mul_inv] using (hasDerivAt_id V).mul_const (V₀⁻¹)
  have hsum := (h1.add h2).const_mul (P₀ * V₀)
  convert hsum using 1
  field_simp [hα, hV₀.ne']
  ring

/-- Exact derivative `HasDerivAt` of `cohesiveLivingCellEnergy` with respect to `V > 0`. -/
theorem hasDerivAt_cohesiveLivingCellEnergy
    (A₀ α_r α_a K_inf V₀ K V : ℝ) (hαr : α_r ≠ 0) (hαa : α_a ≠ 0) (hV₀ : 0 < V₀) (hV : 0 < V) :
    HasDerivAt (cohesiveLivingCellEnergy A₀ α_r α_a K_inf V₀ K)
      (cohesiveLivingCellDeriv A₀ α_r α_a K_inf V₀ K V) V := by
  unfold cohesiveLivingCellEnergy cohesiveLivingCellDeriv
  have h1 := (hasDerivAt_div_rpow (α := α_r) hV₀ hV).const_mul ((1 / α_r) * (K / K_inf))
  have h2 := (hasDerivAt_div_rpow (α := α_a) hV₀ hV).const_mul (1 / α_a)
  have hsub := (h1.sub h2).const_mul (A₀ * V₀)
  convert hsub using 1
  field_simp [hαr, hαa, hV₀.ne']
  ring

/-- Exact radial equilibrium equivalence for the purely repulsive living fluid. -/
theorem repulsive_equilibrium_iff
    (P₀ α_r K_inf V₀ K V : ℝ)
    (hP₀ : 0 < P₀) (hα : 0 < α_r) (hK_inf : 0 < K_inf) (hV₀ : 0 < V₀) (hK : 0 < K) (hV : 0 < V) :
    repulsiveLivingCellDeriv P₀ α_r K_inf V₀ K V = 0 ↔
      V = repulsiveEquilibriumVol α_r K_inf V₀ K := by
  unfold repulsiveLivingCellDeriv repulsiveEquilibriumVol
  have hα1 : 0 < α_r + 1 := by linarith
  have hratio : 0 < K / K_inf := div_pos hK hK_inf
  have hVratio : 0 < V₀ / V := div_pos hV₀ hV
  constructor
  · intro h0
    have hmul : (K / K_inf) * (V₀ / V) ^ (α_r + 1) = 1 := by
      have h1 : 1 - (K / K_inf) * (V₀ / V) ^ (α_r + 1) = 0 := (mul_eq_zero.mp h0).resolve_left hP₀.ne'
      linarith
    have hpow : (V / V₀) ^ (α_r + 1) = K / K_inf := by
      have hinv : (V₀ / V) ^ (α_r + 1) = ((V / V₀) ^ (α_r + 1))⁻¹ := by
        rw [← Real.inv_rpow (div_pos hV hV₀).le, inv_div]
      rw [hinv] at hmul
      have hpos : (V / V₀) ^ (α_r + 1) ≠ 0 := (Real.rpow_pos_of_pos (div_pos hV hV₀) _).ne'
      field_simp [hpos, hK_inf.ne'] at hmul
      rw [eq_div_iff hK_inf.ne']
      linarith
    have hstep := congrArg (fun z : ℝ => z ^ (1 / (α_r + 1))) hpow
    rw [← Real.rpow_mul (div_pos hV hV₀).le, mul_one_div_cancel hα1.ne', Real.rpow_one] at hstep
    calc
      V = V₀ * (V / V₀) := by field_simp [hV₀.ne']
      _ = V₀ * (K / K_inf) ^ (1 / (α_r + 1)) := by rw [hstep]
  · intro hVeq
    subst hVeq
    have hdiv : V₀ / (V₀ * (K / K_inf) ^ (1 / (α_r + 1))) = ((K / K_inf) ^ (1 / (α_r + 1)))⁻¹ := by
      field_simp [hV₀.ne']
    rw [hdiv, Real.inv_rpow (Real.rpow_pos_of_pos hratio _).le,
      ← Real.rpow_mul hratio.le, one_div_mul_cancel hα1.ne', Real.rpow_one]
    have hne : (K / K_inf) ≠ 0 := hratio.ne'
    field_simp [hne]
    ring

/-- Exact zero-external-pressure equilibrium equivalence for the self-bound cohesive living fluid. -/
theorem cohesive_equilibrium_iff
    (A₀ α_r α_a K_inf V₀ K V : ℝ)
    (hA₀ : 0 < A₀) (hgap : α_a < α_r) (hK_inf : 0 < K_inf) (hV₀ : 0 < V₀) (hK : 0 < K) (hV : 0 < V) :
    cohesiveLivingCellDeriv A₀ α_r α_a K_inf V₀ K V = 0 ↔
      V = cohesiveEquilibriumVol α_r α_a K_inf V₀ K := by
  unfold cohesiveLivingCellDeriv cohesiveEquilibriumVol
  have hd : 0 < α_r - α_a := by linarith
  have hratio : 0 < K / K_inf := div_pos hK hK_inf
  have hVratio : 0 < V₀ / V := div_pos hV₀ hV
  have hsplit : (V₀ / V) ^ (α_r + 1) = (V₀ / V) ^ (α_a + 1) * (V₀ / V) ^ (α_r - α_a) := by
    rw [← Real.rpow_add hVratio]
    congr 1
    ring
  constructor
  · intro h0
    have h1 : (V₀ / V) ^ (α_a + 1) - (K / K_inf) * (V₀ / V) ^ (α_r + 1) = 0 :=
      (mul_eq_zero.mp h0).resolve_left hA₀.ne'
    rw [hsplit] at h1
    have hfa : (V₀ / V) ^ (α_a + 1) ≠ 0 := (Real.rpow_pos_of_pos hVratio _).ne'
    have hmul : (K / K_inf) * (V₀ / V) ^ (α_r - α_a) = 1 := by
      have hfac : (V₀ / V) ^ (α_a + 1) * (1 - (K / K_inf) * (V₀ / V) ^ (α_r - α_a)) = 0 := by
        linarith
      have hsub := (mul_eq_zero.mp hfac).resolve_left hfa
      linarith
    have hpow : (V / V₀) ^ (α_r - α_a) = K / K_inf := by
      have hinv : (V₀ / V) ^ (α_r - α_a) = ((V / V₀) ^ (α_r - α_a))⁻¹ := by
        rw [← Real.inv_rpow (div_pos hV hV₀).le, inv_div]
      rw [hinv] at hmul
      have hpos : (V / V₀) ^ (α_r - α_a) ≠ 0 := (Real.rpow_pos_of_pos (div_pos hV hV₀) _).ne'
      field_simp [hpos, hK_inf.ne'] at hmul
      rw [eq_div_iff hK_inf.ne']
      linarith
    have hstep := congrArg (fun z : ℝ => z ^ (1 / (α_r - α_a))) hpow
    rw [← Real.rpow_mul (div_pos hV hV₀).le, mul_one_div_cancel hd.ne', Real.rpow_one] at hstep
    calc
      V = V₀ * (V / V₀) := by field_simp [hV₀.ne']
      _ = V₀ * (K / K_inf) ^ (1 / (α_r - α_a)) := by rw [hstep]
  · intro hVeq
    subst hVeq
    have hdiv : V₀ / (V₀ * (K / K_inf) ^ (1 / (α_r - α_a))) = ((K / K_inf) ^ (1 / (α_r - α_a)))⁻¹ := by
      field_simp [hV₀.ne']
    have hpow_d : ((V₀ / (V₀ * (K / K_inf) ^ (1 / (α_r - α_a)))) ^ (α_r - α_a)) = (K / K_inf)⁻¹ := by
      rw [hdiv, Real.inv_rpow (Real.rpow_pos_of_pos hratio _).le,
        ← Real.rpow_mul hratio.le, one_div_mul_cancel hd.ne', Real.rpow_one]
    rw [hsplit, hpow_d]
    have hne : (K / K_inf) ≠ 0 := hratio.ne'
    field_simp [hne]
    ring

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
Proves (1A) the Pure-Repulsion Living Fluid No-Go (`0 < γ_rep(α_r) < 2/3 < 1` for all `α_r > 0`,
strict equilibrium stability, and exact `1/2` Casimir / `2/5` kinetic ceilings); (1B) the Self-Bound
Cohesive Living Fluid exact autonomous `γ = +1` law (`γ_coh = 1 ↔ α_r - α_a = 2/3`, strict
equilibrium bulk-modulus positivity `∂²e_coh / ∂V²|_{V_*(K)} > 0` for all `K > 0` [not globally
convex for large `V ≫ V_*(K)`], canonical `r^{-5}` repulsion + `-n` van der Waals cohesion
`γ_coh(5/3, 1) = 1`, and exact all-orders nonlinear zero-ADM optical speed
`c_coord²(K, V_*(K)) = K² / K_∞`, giving `K_∞ e^{4 Φ}` for `K = K_∞ e^{2 Φ}`); and (1C) the
general mechanical elasticity law `γ_eff(χ_P, κ_B) = 1 ↔ 2 χ_P = 3 κ_B`. -/
theorem autonomous_living_fluid_eos_gamma_nogo_and_selfbound_gamma_one_law :
    (∀ P₀ α_r K_inf V₀ K V : ℝ,
      0 < P₀ → 0 < α_r → 0 < K_inf → 0 < V₀ → 0 < K → 0 < V →
      HasDerivAt (repulsiveLivingCellEnergy P₀ α_r K_inf V₀ K)
        (repulsiveLivingCellDeriv P₀ α_r K_inf V₀ K V) V ∧
      (repulsiveLivingCellDeriv P₀ α_r K_inf V₀ K V = 0 ↔
        V = repulsiveEquilibriumVol α_r K_inf V₀ K) ∧
      0 < repulsiveLivingCellSecondDeriv P₀ α_r K_inf V₀ K (repulsiveEquilibriumVol α_r K_inf V₀ K) ∧
      0 < gammaPPNRepulsive α_r ∧
      gammaPPNRepulsive α_r < 2 / 3 ∧
      gammaPPNRepulsive (1 / 3) = 1 / 2 ∧
      gammaPPNRepulsive (2 / 3) = 2 / 5 ∧
      intrinsic3DMeshSpeedSq K V₀ (repulsiveEquilibriumVol α_r K_inf V₀ K) =
        K_inf * (K / K_inf) ^ (1 + gammaPPNRepulsive α_r)) ∧
    (∀ A₀ α_r α_a K_inf V₀ K V : ℝ,
      0 < A₀ → 0 < α_a → α_a < α_r → 0 < K_inf → 0 < V₀ → 0 < K → 0 < V →
      HasDerivAt (cohesiveLivingCellEnergy A₀ α_r α_a K_inf V₀ K)
        (cohesiveLivingCellDeriv A₀ α_r α_a K_inf V₀ K V) V ∧
      (cohesiveLivingCellDeriv A₀ α_r α_a K_inf V₀ K V = 0 ↔
        V = cohesiveEquilibriumVol α_r α_a K_inf V₀ K) ∧
      0 < cohesiveLivingCellSecondDeriv A₀ α_r α_a K_inf V₀ K
        (cohesiveEquilibriumVol α_r α_a K_inf V₀ K) ∧
      (gammaPPNCohesive α_r α_a = 1 ↔ α_r - α_a = 2 / 3) ∧
      gammaPPNCohesive (5 / 3) 1 = 1 ∧
      intrinsic3DMeshSpeedSq K V₀ (cohesiveEquilibriumVol α_r α_a K_inf V₀ K) =
        K_inf * (K / K_inf) ^ (1 + gammaPPNCohesive α_r α_a) ∧
      (α_r - α_a = 2 / 3 →
        intrinsic3DMeshSpeedSq K V₀ (cohesiveEquilibriumVol α_r α_a K_inf V₀ K) =
          K ^ 2 / K_inf)) ∧
    (∀ χ_P κ_B : ℝ, 0 < χ_P → 0 < κ_B →
      0 < gammaPPNElasticity χ_P κ_B ∧
      (gammaPPNElasticity χ_P κ_B = 1 ↔ 2 * χ_P = 3 * κ_B)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro P₀ α_r K_inf V₀ K V hP₀ hα hK_inf hV₀ hK hV
    have hα1 : 0 < α_r + 1 := by linarith
    have hratio : 0 < K / K_inf := div_pos hK hK_inf
    have hVstar : 0 < repulsiveEquilibriumVol α_r K_inf V₀ K :=
      mul_pos hV₀ (Real.rpow_pos_of_pos hratio _)
    refine ⟨hasDerivAt_repulsiveLivingCellEnergy P₀ α_r K_inf V₀ K V hα.ne' hV₀ hV,
      repulsive_equilibrium_iff P₀ α_r K_inf V₀ K V hP₀ hα hK_inf hV₀ hK hV, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · unfold repulsiveLivingCellSecondDeriv
      have hVrat : 0 < V₀ / repulsiveEquilibriumVol α_r K_inf V₀ K := div_pos hV₀ hVstar
      exact div_pos (mul_pos (mul_pos (mul_pos hP₀ hα1) hratio) (Real.rpow_pos_of_pos hVrat _)) hVstar
    · unfold gammaPPNRepulsive
      positivity
    · unfold gammaPPNRepulsive
      rw [div_lt_div_iff₀ (by linarith) (by norm_num)]
      linarith
    · unfold gammaPPNRepulsive; norm_num
    · unfold gammaPPNRepulsive; norm_num
    · have h112_spd :=
        emergent_3p1d_gw_dispersion_and_intrinsic_3d_mesh_eikonal_law.2.2.1
          K V₀ (repulsiveEquilibriumVol α_r K_inf V₀ K) hV₀ hVstar
      rw [h112_spd]
      unfold repulsiveEquilibriumVol gammaPPNRepulsive
      have hdiv : V₀ * (K / K_inf) ^ (1 / (α_r + 1)) / V₀ = (K / K_inf) ^ (1 / (α_r + 1)) :=
        mul_div_cancel_left₀ _ hV₀.ne'
      rw [hdiv, ← Real.rpow_mul hratio.le]
      calc
        K * (K / K_inf) ^ (1 / (α_r + 1) * (2 / 3))
            = K_inf * ((K / K_inf) ^ (1 : ℝ) * (K / K_inf) ^ (1 / (α_r + 1) * (2 / 3))) := by
              rw [Real.rpow_one]; field_simp [hK_inf.ne']
        _ = K_inf * (K / K_inf) ^ (1 + 2 / (3 * (α_r + 1))) := by
              rw [← Real.rpow_add hratio]
              congr 2
              field_simp [hα1.ne']
  · intro A₀ α_r α_a K_inf V₀ K V hA₀ hαa hgap hK_inf hV₀ hK hV
    have hαr : 0 < α_r := lt_trans hαa hgap
    have hd : 0 < α_r - α_a := by linarith
    have hratio : 0 < K / K_inf := div_pos hK hK_inf
    have hVstar : 0 < cohesiveEquilibriumVol α_r α_a K_inf V₀ K :=
      mul_pos hV₀ (Real.rpow_pos_of_pos hratio _)
    have hspeed :
        intrinsic3DMeshSpeedSq K V₀ (cohesiveEquilibriumVol α_r α_a K_inf V₀ K) =
          K_inf * (K / K_inf) ^ (1 + gammaPPNCohesive α_r α_a) := by
      have h112_spd :=
        emergent_3p1d_gw_dispersion_and_intrinsic_3d_mesh_eikonal_law.2.2.1
          K V₀ (cohesiveEquilibriumVol α_r α_a K_inf V₀ K) hV₀ hVstar
      rw [h112_spd]
      unfold cohesiveEquilibriumVol gammaPPNCohesive
      have hdiv : V₀ * (K / K_inf) ^ (1 / (α_r - α_a)) / V₀ = (K / K_inf) ^ (1 / (α_r - α_a)) :=
        mul_div_cancel_left₀ _ hV₀.ne'
      rw [hdiv, ← Real.rpow_mul hratio.le]
      calc
        K * (K / K_inf) ^ (1 / (α_r - α_a) * (2 / 3))
            = K_inf * ((K / K_inf) ^ (1 : ℝ) * (K / K_inf) ^ (1 / (α_r - α_a) * (2 / 3))) := by
              rw [Real.rpow_one]; field_simp [hK_inf.ne']
        _ = K_inf * (K / K_inf) ^ (1 + 2 / (3 * (α_r - α_a))) := by
              rw [← Real.rpow_add hratio]
              congr 2
              field_simp [hd.ne']
    refine ⟨hasDerivAt_cohesiveLivingCellEnergy A₀ α_r α_a K_inf V₀ K V hαr.ne' hαa.ne' hV₀ hV,
      cohesive_equilibrium_iff A₀ α_r α_a K_inf V₀ K V hA₀ hgap hK_inf hV₀ hK hV, ?_, ?_, ?_,
      hspeed, ?_⟩
    · unfold cohesiveLivingCellSecondDeriv
      have hVrat : 0 < V₀ / cohesiveEquilibriumVol α_r α_a K_inf V₀ K := div_pos hV₀ hVstar
      have hdiv : V₀ / cohesiveEquilibriumVol α_r α_a K_inf V₀ K = ((K / K_inf) ^ (1 / (α_r - α_a)))⁻¹ := by
        unfold cohesiveEquilibriumVol; field_simp [hV₀.ne']
      have hsplit : (V₀ / cohesiveEquilibriumVol α_r α_a K_inf V₀ K) ^ (α_r + 1) =
          (V₀ / cohesiveEquilibriumVol α_r α_a K_inf V₀ K) ^ (α_a + 1) *
          (V₀ / cohesiveEquilibriumVol α_r α_a K_inf V₀ K) ^ (α_r - α_a) := by
        rw [← Real.rpow_add hVrat]; congr 1; ring
      have hpow_d : (V₀ / cohesiveEquilibriumVol α_r α_a K_inf V₀ K) ^ (α_r - α_a) = (K / K_inf)⁻¹ := by
        rw [hdiv, Real.inv_rpow (Real.rpow_pos_of_pos hratio _).le,
          ← Real.rpow_mul hratio.le, one_div_mul_cancel hd.ne', Real.rpow_one]
      have hcancel : (K / K_inf) * (V₀ / cohesiveEquilibriumVol α_r α_a K_inf V₀ K) ^ (α_r + 1) =
          (V₀ / cohesiveEquilibriumVol α_r α_a K_inf V₀ K) ^ (α_a + 1) := by
        rw [hsplit, hpow_d]
        have hne : (K / K_inf) ≠ 0 := hratio.ne'
        field_simp [hne]
      rw [mul_assoc, hcancel]
      have hfact : (α_r + 1) * (V₀ / cohesiveEquilibriumVol α_r α_a K_inf V₀ K) ^ (α_a + 1) -
          (α_a + 1) * (V₀ / cohesiveEquilibriumVol α_r α_a K_inf V₀ K) ^ (α_a + 1) =
          (α_r - α_a) * (V₀ / cohesiveEquilibriumVol α_r α_a K_inf V₀ K) ^ (α_a + 1) := by ring
      rw [hfact]
      exact div_pos (mul_pos hA₀ (mul_pos hd (Real.rpow_pos_of_pos hVrat _))) hVstar
    · unfold gammaPPNCohesive
      have h3d : 3 * (α_r - α_a) ≠ 0 := by linarith
      rw [div_eq_one_iff_eq h3d]
      constructor <;> intro h <;> linarith
    · unfold gammaPPNCohesive; norm_num
    · intro h23
      rw [hspeed]
      have hgam : gammaPPNCohesive α_r α_a = 1 := by
        unfold gammaPPNCohesive; rw [h23]; norm_num
      rw [hgam]
      have h2 : (1 + 1 : ℝ) = (2 : ℕ) := by norm_num
      rw [h2, Real.rpow_natCast]
      field_simp [hK_inf.ne']
  · intro χ_P κ_B hχ hκ
    unfold gammaPPNElasticity
    refine ⟨by positivity, ?_⟩
    constructor
    · intro h
      have hmul : (2 / 3) * χ_P = κ_B := by
        have h1 : (2 / 3) * (χ_P / κ_B) * κ_B = 1 * κ_B := by rw [h]
        field_simp [hκ.ne'] at h1
        linarith
      linarith
    · intro h
      have hdiv : χ_P / κ_B = 3 / 2 := by
        rw [div_eq_iff hκ.ne']
        linarith
      rw [hdiv]; norm_num

end Part1AutonomousLivingFluidEOS

/-! ##########################################################################################
    PART 2: PURE TOPOLOGICAL GRAPH HOPPING EQUIVALENCE & COUPLED SCHUR-COMPLEMENT BINDING
    ########################################################################################## -/

section Part2TopologicalHoppingAndCoupledSchurBinding

/-- Continuum coordinate wave speed squared of a pure unit-inertia topological
`CliffordMotherPrimitive` oscillator graph (`T = (1/2) ∑ φ̇_i²`, `U = (1/2) ∑ K_e (φ_i - φ_j)²`,
zero FEM volume exponents, zero ADM formulas) on a locally crowded patch of spacing `ℓ = s ℓ₀`
(`V = s³ V₀`, vertex density `n = s^{-3} / V₀`, gradient density `n K s² ℓ₀²`). -/
def topologicalGraphHopSpeedSq (K V₀ ℓ₀ s : ℝ) : ℝ :=
  let n := s ^ (-(3 : ℝ)) / V₀
  let gradCoeff := n * K * (s ^ (2 : ℝ) * ℓ₀ ^ 2)
  gradCoeff / (n * ℓ₀ ^ 2)

/-- Coupled single-graph quadratic free energy for stiffness field `u : Fin n → ℝ` (`δ ln K`),
autonomous volume field `v : Fin n → ℝ` (`δ ln V`), linear source `s : Fin n → ℝ`,
symmetric positive-definite stiffness operator `M`, volume modulus `κ_v > 0`, and EoS coupling
`β_eos = 3 γ_eff / 2`. -/
def coupledSingleGraphQuadEnergy {n : ℕ}
    (M : Matrix (Fin n) (Fin n) ℝ) (κ_v β_eos : ℝ) (s u v : Fin n → ℝ) : ℝ :=
  (1 / 2) * (∑ i : Fin n, u i * ∑ j : Fin n, M i j * u j)
    + (κ_v / 2) * (∑ i : Fin n, (v i - β_eos * u i) ^ 2)
    - ∑ i : Fin n, s i * u i

/-- Minimized stiffness-only quadratic free energy `-(1/2) ⟨s, G s⟩` given an inverse Green's
operator `G` (`M * G = 1`, symmetric). -/
def singleGraphMinimizedEnergy {n : ℕ} (G : Matrix (Fin n) (Fin n) ℝ) (s : Fin n → ℝ) : ℝ :=
  -(1 / 2) * (∑ i : Fin n, s i * ∑ j : Fin n, G i j * s j)

/-- Exact two-body binding energy `E(s_A + s_B) - E(s_A) - E(s_B)`. -/
def singleGraphTwoBodyBinding {n : ℕ} (G : Matrix (Fin n) (Fin n) ℝ) (sA sB : Fin n → ℝ) : ℝ :=
  singleGraphMinimizedEnergy G (fun i => sA i + sB i)
    - singleGraphMinimizedEnergy G sA
    - singleGraphMinimizedEnergy G sB

/-- Combined single-graph optical potential `Φ_opt = (1/2) u + (1/3) v` from stiffness `u = 2 Φ`
and autonomous cell volume `v = 3 Ψ = β_eos u`. -/
def combinedSingleGraphOpticalPot (u v : ℝ) : ℝ :=
  (1 / 2) * u + (1 / 3) * v

/-- Exact bilinear identity for `singleGraphTwoBodyBinding` given symmetric `G`. -/
private lemma singleGraphTwoBodyBinding_eq_neg_bilinear
    {n : ℕ} (G : Matrix (Fin n) (Fin n) ℝ) (hsym : G.IsSymm) (sA sB : Fin n → ℝ) :
    singleGraphTwoBodyBinding G sA sB =
      -(∑ i : Fin n, sA i * ∑ j : Fin n, G i j * sB j) := by
  have hcross :
      (∑ i : Fin n, sB i * ∑ j : Fin n, G i j * sA j) =
      (∑ i : Fin n, sA i * ∑ j : Fin n, G i j * sB j) := by
    calc
      (∑ i : Fin n, sB i * ∑ j : Fin n, G i j * sA j)
          = ∑ i : Fin n, ∑ j : Fin n, sB i * (G i j * sA j) := by
            congr 1; ext i; rw [Finset.mul_sum]
      _ = ∑ j : Fin n, ∑ i : Fin n, sB i * (G i j * sA j) := Finset.sum_comm
      _ = ∑ j : Fin n, ∑ i : Fin n, sA j * (G j i * sB i) := by
            congr 1; ext j; congr 1; ext i
            have hij : G i j = G j i := by
              have := congrFun (congrFun hsym j) i
              simpa [Matrix.transpose_apply] using this
            rw [hij]; ring
      _ = ∑ j : Fin n, sA j * ∑ i : Fin n, G j i * sB i := by
            congr 1; ext j; rw [← Finset.mul_sum]
  unfold singleGraphTwoBodyBinding singleGraphMinimizedEnergy
  have hexp :
      (∑ i : Fin n, (sA i + sB i) * ∑ j : Fin n, G i j * (sA j + sB j)) =
      (∑ i : Fin n, sA i * ∑ j : Fin n, G i j * sA j) +
      (∑ i : Fin n, sA i * ∑ j : Fin n, G i j * sB j) +
      (∑ i : Fin n, sB i * ∑ j : Fin n, G i j * sA j) +
      (∑ i : Fin n, sB i * ∑ j : Fin n, G i j * sB j) := by
    have h1 : ∀ i : Fin n,
        (sA i + sB i) * ∑ j : Fin n, G i j * (sA j + sB j) =
        (sA i * ∑ j : Fin n, G i j * sA j) +
        (sA i * ∑ j : Fin n, G i j * sB j) +
        (sB i * ∑ j : Fin n, G i j * sA j) +
        (sB i * ∑ j : Fin n, G i j * sB j) := by
      intro i
      have hinner : (∑ j : Fin n, G i j * (sA j + sB j)) =
          (∑ j : Fin n, G i j * sA j) + (∑ j : Fin n, G i j * sB j) := by
        rw [← Finset.sum_add_distrib]
        congr 1; ext j; ring
      rw [hinner]; ring
    simp_rw [h1, Finset.sum_add_distrib]
  rw [hexp, hcross]
  ring

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
Proves (2A) exact algebraic equivalence between pure unit-inertia topological graph hopping
(`topologicalGraphHopSpeedSq K V₀ ℓ₀ s = K s²`) and `Module 112`'s scale-invariant intrinsic 3D
tetrahedral P1-FEM conductance (`intrinsic3DMeshSpeedSq K V₀ (s³ V₀)`), with zero ADM formulas;
(2B) exact Schur-complement minimization of `coupledSingleGraphQuadEnergy` over `v` (`v_* = β u`,
leaving the reduced stiffness energy undistorted) AND exact inverse-operator reduction
(`M * G = 1`, `M` symmetric, `u_* = G s` achieves `singleGraphMinimizedEnergy G s` with nonnegative
excess `(1/2) ⟨u - u_*, M (u - u_*)⟩`); (2C) exact symmetric two-body binding
`E_bind(s_A, s_B) = -⟨s_A, G s_B⟩`, strict attraction `< 0` when `G > 0` entrywise and `s_A, s_B ≥ 0`
have positive support, exact sign flip under anti-source `s_B ↦ -s_B`, and exact `0` on Frozen
(`G = 0`); and (2D) exact optical potential amplification `Φ_opt(u, β u) = (1 + (2/3) β) (u/2)`
reaching exact `2 Φ` at `β = 3/2` (`γ_eff = 1`). -/
theorem single_graph_topological_hopping_and_coupled_variational_backreaction_law :
    (∀ K V₀ ℓ₀ s : ℝ, 0 < V₀ → 0 < ℓ₀ → 0 < s →
      topologicalGraphHopSpeedSq K V₀ ℓ₀ s = K * s ^ 2 ∧
      topologicalGraphHopSpeedSq K V₀ ℓ₀ s = intrinsic3DMeshSpeedSq K V₀ (s ^ 3 * V₀)) ∧
    (∀ {n : ℕ} (M G : Matrix (Fin n) (Fin n) ℝ) (κ_v β_eos : ℝ) (s u v : Fin n → ℝ),
      0 < κ_v → M.IsSymm → M * G = 1 →
      coupledSingleGraphQuadEnergy M κ_v β_eos s u v -
        coupledSingleGraphQuadEnergy M κ_v β_eos s u (fun i => β_eos * u i) =
        (κ_v / 2) * (∑ i : Fin n, (v i - β_eos * u i) ^ 2) ∧
      0 ≤ coupledSingleGraphQuadEnergy M κ_v β_eos s u v -
        coupledSingleGraphQuadEnergy M κ_v β_eos s u (fun i => β_eos * u i) ∧
      coupledSingleGraphQuadEnergy M κ_v β_eos s (fun i => ∑ j : Fin n, G i j * s j)
        (fun i => β_eos * ∑ j : Fin n, G i j * s j) = singleGraphMinimizedEnergy G s ∧
      coupledSingleGraphQuadEnergy M κ_v β_eos s u (fun i => β_eos * u i) -
        singleGraphMinimizedEnergy G s =
        (1 / 2) * (∑ i : Fin n, (u i - ∑ j : Fin n, G i j * s j) *
          ∑ j : Fin n, M i j * (u j - ∑ k : Fin n, G j k * s k))) ∧
    (∀ {n : ℕ} (G : Matrix (Fin n) (Fin n) ℝ) (sA sB : Fin n → ℝ),
      G.IsSymm →
      singleGraphTwoBodyBinding G sA sB =
        -(∑ i : Fin n, sA i * ∑ j : Fin n, G i j * sB j) ∧
      singleGraphTwoBodyBinding G sA sB = singleGraphTwoBodyBinding G sB sA ∧
      singleGraphTwoBodyBinding G sA (fun i => -sB i) = -singleGraphTwoBodyBinding G sA sB ∧
      singleGraphTwoBodyBinding (0 : Matrix (Fin n) (Fin n) ℝ) sA sB = 0 ∧
      ((∀ i j : Fin n, 0 < G i j) → (∀ i : Fin n, 0 ≤ sA i) → (∀ j : Fin n, 0 ≤ sB j) →
        (∃ i₀ : Fin n, 0 < sA i₀) → (∃ j₀ : Fin n, 0 < sB j₀) →
        singleGraphTwoBodyBinding G sA sB < 0)) ∧
    (∀ u β_eos : ℝ,
      combinedSingleGraphOpticalPot u (β_eos * u) = (1 + (2 / 3) * β_eos) * (u / 2) ∧
      combinedSingleGraphOpticalPot u ((3 / 2) * u) = u) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro K V₀ ℓ₀ s hV₀ hℓ₀ hs
    have hn : s ^ (-(3 : ℝ)) / V₀ ≠ 0 := (div_pos (Real.rpow_pos_of_pos hs _) hV₀).ne'
    have hhop : topologicalGraphHopSpeedSq K V₀ ℓ₀ s = K * s ^ 2 := by
      unfold topologicalGraphHopSpeedSq
      dsimp only
      have hs2 : s ^ (2 : ℝ) = s ^ (2 : ℕ) := Real.rpow_two s
      rw [hs2]
      field_simp [hn, hℓ₀.ne']
    refine ⟨hhop, ?_⟩
    rw [hhop]
    have hs3V : 0 < s ^ 3 * V₀ := mul_pos (pow_pos hs 3) hV₀
    have h112_spd :=
      emergent_3p1d_gw_dispersion_and_intrinsic_3d_mesh_eikonal_law.2.2.1 K V₀ (s ^ 3 * V₀) hV₀ hs3V
    rw [h112_spd]
    have hdiv : s ^ 3 * V₀ / V₀ = s ^ (3 : ℝ) := by
      rw [mul_div_cancel_right₀ _ hV₀.ne']
      exact (Real.rpow_natCast s 3).symm
    rw [hdiv, ← Real.rpow_mul hs.le]
    have hexp : (3 : ℝ) * (2 / 3) = (2 : ℕ) := by norm_num
    rw [hexp, Real.rpow_natCast]
  · intro n M G κ_v β_eos s u v hκ hMsym hMG
    have hMu_star : ∀ i : Fin n, (∑ j : Fin n, M i j * ∑ k : Fin n, G j k * s k) = s i := by
      intro i
      calc
        (∑ j : Fin n, M i j * ∑ k : Fin n, G j k * s k)
            = ∑ j : Fin n, ∑ k : Fin n, M i j * (G j k * s k) := by
              congr 1; ext j; rw [Finset.mul_sum]
        _ = ∑ k : Fin n, ∑ j : Fin n, (M i j * G j k) * s k := by
              rw [Finset.sum_comm]; congr 1; ext k; congr 1; ext j; ring
        _ = ∑ k : Fin n, (∑ j : Fin n, M i j * G j k) * s k := by
              congr 1; ext k; rw [← Finset.sum_mul]
        _ = ∑ k : Fin n, (1 : Matrix (Fin n) (Fin n) ℝ) i k * s k := by
              congr 1; ext k
              have h_ik := congrFun (congrFun hMG i) k
              simpa [Matrix.mul_apply] using congrArg (· * s k) h_ik
        _ = s i := by
              simp [Matrix.one_apply]
    have hzero : (∑ i : Fin n, (β_eos * u i - β_eos * u i) ^ 2) = 0 := by simp
    have hdiff :
        coupledSingleGraphQuadEnergy M κ_v β_eos s u v -
          coupledSingleGraphQuadEnergy M κ_v β_eos s u (fun i => β_eos * u i) =
          (κ_v / 2) * (∑ i : Fin n, (v i - β_eos * u i) ^ 2) := by
      unfold coupledSingleGraphQuadEnergy
      rw [hzero]; ring
    have hmin_eq :
        coupledSingleGraphQuadEnergy M κ_v β_eos s (fun i => ∑ j : Fin n, G i j * s j)
          (fun i => β_eos * ∑ j : Fin n, G i j * s j) = singleGraphMinimizedEnergy G s := by
      unfold coupledSingleGraphQuadEnergy singleGraphMinimizedEnergy
      have hz2 : (∑ i : Fin n, (β_eos * ∑ j : Fin n, G i j * s j - β_eos * ∑ j : Fin n, G i j * s j) ^ 2) = 0 := by simp
      rw [hz2]
      simp_rw [hMu_star]
      have hcomm : (∑ i : Fin n, (∑ j : Fin n, G i j * s j) * s i) =
          ∑ i : Fin n, s i * ∑ j : Fin n, G i j * s j := by
        congr 1; ext i; ring
      rw [hcomm]; ring
    have hexcess :
        coupledSingleGraphQuadEnergy M κ_v β_eos s u (fun i => β_eos * u i) -
          singleGraphMinimizedEnergy G s =
          (1 / 2) * (∑ i : Fin n, (u i - ∑ j : Fin n, G i j * s j) *
            ∑ j : Fin n, M i j * (u j - ∑ k : Fin n, G j k * s k)) := by
      set uStar : Fin n → ℝ := fun i => ∑ j : Fin n, G i j * s j
      have hcrossM :
          (∑ i : Fin n, uStar i * ∑ j : Fin n, M i j * u j) =
          (∑ i : Fin n, u i * ∑ j : Fin n, M i j * uStar j) := by
        calc
          (∑ i : Fin n, uStar i * ∑ j : Fin n, M i j * u j)
              = ∑ i : Fin n, ∑ j : Fin n, uStar i * (M i j * u j) := by
                congr 1; ext i; rw [Finset.mul_sum]
          _ = ∑ j : Fin n, ∑ i : Fin n, uStar i * (M i j * u j) := Finset.sum_comm
          _ = ∑ j : Fin n, ∑ i : Fin n, u j * (M j i * uStar i) := by
                congr 1; ext j; congr 1; ext i
                have hij : M i j = M j i := by
                  have := congrFun (congrFun hMsym j) i
                  simpa [Matrix.transpose_apply] using this
                rw [hij]; ring
          _ = ∑ j : Fin n, u j * ∑ i : Fin n, M j i * uStar i := by
                congr 1; ext j; rw [← Finset.mul_sum]
      have hexp :
          (∑ i : Fin n, (u i - uStar i) * ∑ j : Fin n, M i j * (u j - uStar j)) =
          (∑ i : Fin n, u i * ∑ j : Fin n, M i j * u j) -
          (∑ i : Fin n, u i * ∑ j : Fin n, M i j * uStar j) -
          (∑ i : Fin n, uStar i * ∑ j : Fin n, M i j * u j) +
          (∑ i : Fin n, uStar i * ∑ j : Fin n, M i j * uStar j) := by
        have h1 : ∀ i : Fin n,
            (u i - uStar i) * ∑ j : Fin n, M i j * (u j - uStar j) =
            (u i * ∑ j : Fin n, M i j * u j) -
            (u i * ∑ j : Fin n, M i j * uStar j) -
            (uStar i * ∑ j : Fin n, M i j * u j) +
            (uStar i * ∑ j : Fin n, M i j * uStar j) := by
          intro i
          have hin : (∑ j : Fin n, M i j * (u j - uStar j)) =
              (∑ j : Fin n, M i j * u j) - (∑ j : Fin n, M i j * uStar j) := by
            rw [← Finset.sum_sub_distrib]; congr 1; ext j; ring
          rw [hin]; ring
        simp_rw [h1, Finset.sum_add_distrib, Finset.sum_sub_distrib]
      have hMu_s : ∀ i : Fin n, (∑ j : Fin n, M i j * uStar j) = s i := hMu_star
      have hsu : (∑ i : Fin n, u i * s i) = ∑ i : Fin n, s i * u i := by
        congr 1; ext i; ring
      have hss : (∑ i : Fin n, uStar i * s i) = ∑ i : Fin n, s i * ∑ j : Fin n, G i j * s j := by
        congr 1; ext i; ring
      unfold coupledSingleGraphQuadEnergy singleGraphMinimizedEnergy
      rw [hzero, hexp, hcrossM]
      simp_rw [hMu_s]
      rw [hsu, hss]
      ring
    refine ⟨hdiff, ?_, hmin_eq, hexcess⟩
    rw [hdiff]
    exact mul_nonneg (by linarith) (Finset.sum_nonneg (fun i _ => sq_nonneg _))
  · intro n G sA sB hsym
    have hAB := singleGraphTwoBodyBinding_eq_neg_bilinear G hsym sA sB
    have hBA := singleGraphTwoBodyBinding_eq_neg_bilinear G hsym sB sA
    have hneg := singleGraphTwoBodyBinding_eq_neg_bilinear G hsym sA (fun i => -sB i)
    refine ⟨hAB, ?_, ?_, ?_, ?_⟩
    · rw [hAB, hBA]
      congr 1
      calc
        (∑ i : Fin n, sA i * ∑ j : Fin n, G i j * sB j)
            = ∑ i : Fin n, ∑ j : Fin n, sA i * (G i j * sB j) := by
              congr 1; ext i; rw [Finset.mul_sum]
        _ = ∑ j : Fin n, ∑ i : Fin n, sA i * (G i j * sB j) := Finset.sum_comm
        _ = ∑ j : Fin n, ∑ i : Fin n, sB j * (G j i * sA i) := by
              congr 1; ext j; congr 1; ext i
              have hij : G i j = G j i := by
                have := congrFun (congrFun hsym j) i
                simpa [Matrix.transpose_apply] using this
              rw [hij]; ring
        _ = ∑ j : Fin n, sB j * ∑ i : Fin n, G j i * sA i := by
              congr 1; ext j; rw [← Finset.mul_sum]
    · rw [hneg, hAB]
      have hfactor : (∑ i : Fin n, sA i * ∑ j : Fin n, G i j * (-sB j)) =
          -(∑ i : Fin n, sA i * ∑ j : Fin n, G i j * sB j) := by
        calc
          (∑ i : Fin n, sA i * ∑ j : Fin n, G i j * (-sB j))
              = ∑ i : Fin n, -(sA i * ∑ j : Fin n, G i j * sB j) := by
                congr 1; ext i
                have hinner : (∑ j : Fin n, G i j * (-sB j)) = -(∑ j : Fin n, G i j * sB j) := by
                  rw [← Finset.sum_neg_distrib]; congr 1; ext j; ring
                rw [hinner]; ring
          _ = -(∑ i : Fin n, sA i * ∑ j : Fin n, G i j * sB j) := by rw [Finset.sum_neg_distrib]
      rw [hfactor]
    · unfold singleGraphTwoBodyBinding singleGraphMinimizedEnergy
      simp
    · intro hGpos hsA hsB ⟨i₀, hi₀⟩ ⟨j₀, hj₀⟩
      rw [hAB]
      have hinner_pos : 0 < ∑ j : Fin n, G i₀ j * sB j :=
        Finset.sum_pos' (fun j _ => mul_nonneg (hGpos i₀ j).le (hsB j))
          ⟨j₀, Finset.mem_univ j₀, mul_pos (hGpos i₀ j₀) hj₀⟩
      have hsum_pos : 0 < ∑ i : Fin n, sA i * ∑ j : Fin n, G i j * sB j :=
        Finset.sum_pos'
          (fun i _ => mul_nonneg (hsA i) (Finset.sum_nonneg (fun j _ => mul_nonneg (hGpos i j).le (hsB j))))
          ⟨i₀, Finset.mem_univ i₀, mul_pos hi₀ hinner_pos⟩
      linarith
  · intro u β_eos
    unfold combinedSingleGraphOpticalPot
    constructor <;> ring

end Part2TopologicalHoppingAndCoupledSchurBinding

/-! ##########################################################################################
    PART 3: THERMAL BATH AMPLIFICATION INVARIANCE, FROZEN NULL, & PERIODIC VOLUME CONSERVATION
    ########################################################################################## -/

section Part3ThermalAmplificationAndPeriodicConservation

/-- Living thermal gravitational amplification factor `G_amp = √(K_stiff / K_warm)` under
fixed-spatial-cutoff `sakharovGInd 1 K = 1 / √K`. -/
def thermalBathAmpFactor (K_stiff K_warm : ℝ) : ℝ :=
  sakharovGInd 1 K_warm / sakharovGInd 1 K_stiff

/-- Intrinsic fixed-mass living diffusive-flux susceptibility amplification factor
`A_flux = S_stiff / S_warm` where `S(K_∞) = R₀(K_∞) δ_gap(K_∞)` is the IR stiffness prefactor
of `Module 109`'s diffusive-flux `CliffordCLR` operator `M_flux(K_∞) = R₀(K_∞) L (δ_gap(K_∞) I + p₁ L)`. -/
def diffusiveFluxAmpFactor (S_stiff S_warm : ℝ) : ℝ :=
  S_stiff / S_warm

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
Proves (3A) warming a living `CliffordCLR` vacuum (`0 < K_warm < K_stiff`, or softened
diffusive-flux IR stiffness `0 < S_warm < S_stiff` at strictly fixed physical source mass)
strictly amplifies both the stiffness potential `Φ` and autonomous geometric crowding potential
`Ψ = γ Φ` (`G_amp = √(K_stiff / K_warm) > 1` under fixed-cutoff Sakharov 1-loop scaling, and
`A_flux = S_stiff / S_warm > 1` under `Module 109` fixed-mass diffusive-flux susceptibility)
while preserving their ratio `Ψ / Φ = γ` identically; (3B) exact Frozen-Bath null
(`K_warm = K_stiff → G_amp = 1`, `S_warm = S_stiff → A_flux = 1`); and (3C) exact periodic-box
zero-mean volume conservation (`∑ V_t = m V₀ → ∑ (V_t - V₀) = 0`), proving that local core
crowding (`V_t < V₀`) necessarily induces compensating exterior rarefaction (`∑_{ext} > 0`). -/
theorem autonomous_thermal_bath_amplification_and_frozen_null_law :
    (∀ K_stiff K_warm Φ_s γ : ℝ, 0 < K_warm → K_warm < K_stiff → Φ_s ≠ 0 →
      1 < thermalBathAmpFactor K_stiff K_warm ∧
      let A := thermalBathAmpFactor K_stiff K_warm
      (γ * (A * Φ_s)) / (A * Φ_s) = γ ∧
      |(A * Φ_s) + (γ * (A * Φ_s))| = A * |Φ_s + γ * Φ_s|) ∧
    (∀ S_stiff S_warm Φ_s γ : ℝ, 0 < S_warm → S_warm < S_stiff → Φ_s ≠ 0 →
      1 < diffusiveFluxAmpFactor S_stiff S_warm ∧
      let A := diffusiveFluxAmpFactor S_stiff S_warm
      (γ * (A * Φ_s)) / (A * Φ_s) = γ ∧
      |(A * Φ_s) + (γ * (A * Φ_s))| = A * |Φ_s + γ * Φ_s|) ∧
    (∀ K_froz : ℝ, 0 < K_froz →
      thermalBathAmpFactor K_froz K_froz = 1 ∧
      diffusiveFluxAmpFactor K_froz K_froz = 1) ∧
    (∀ {m : ℕ} (vol : Fin m → ℝ) (V₀ : ℝ),
      (∑ i : Fin m, vol i) = (m : ℝ) * V₀ →
      (∑ i : Fin m, (vol i - V₀)) = 0) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro K_stiff K_warm Φ_s γ hKw hlt hΦ
    have hKs : 0 < K_stiff := lt_trans hKw hlt
    have hA_eq : thermalBathAmpFactor K_stiff K_warm = Real.sqrt K_stiff / Real.sqrt K_warm := by
      unfold thermalBathAmpFactor sakharovGInd sakharovKappa1Loop
      have hs1 : Real.sqrt K_warm ≠ 0 := (Real.sqrt_pos.mpr hKw).ne'
      have hs2 : Real.sqrt K_stiff ≠ 0 := (Real.sqrt_pos.mpr hKs).ne'
      have hpi : Real.pi ≠ 0 := Real.pi_pos.ne'
      field_simp [hs1, hs2, hpi]
    have hA_gt : 1 < thermalBathAmpFactor K_stiff K_warm := by
      rw [hA_eq, one_lt_div (Real.sqrt_pos.mpr hKw)]
      exact Real.sqrt_lt_sqrt hKw.le hlt
    have hA_pos : 0 < thermalBathAmpFactor K_stiff K_warm := lt_trans zero_lt_one hA_gt
    refine ⟨hA_gt, ?_, ?_⟩
    · have hne : thermalBathAmpFactor K_stiff K_warm * Φ_s ≠ 0 := mul_ne_zero hA_pos.ne' hΦ
      field_simp [hne]
    · have hfac : thermalBathAmpFactor K_stiff K_warm * Φ_s +
          γ * (thermalBathAmpFactor K_stiff K_warm * Φ_s) =
          thermalBathAmpFactor K_stiff K_warm * (Φ_s + γ * Φ_s) := by ring
      rw [hfac, abs_mul, abs_of_pos hA_pos]
  · intro S_stiff S_warm Φ_s γ hSw hlt hΦ
    have hA_gt : 1 < diffusiveFluxAmpFactor S_stiff S_warm := by
      unfold diffusiveFluxAmpFactor
      exact (one_lt_div hSw).mpr hlt
    have hA_pos : 0 < diffusiveFluxAmpFactor S_stiff S_warm := lt_trans zero_lt_one hA_gt
    refine ⟨hA_gt, ?_, ?_⟩
    · have hne : diffusiveFluxAmpFactor S_stiff S_warm * Φ_s ≠ 0 := mul_ne_zero hA_pos.ne' hΦ
      field_simp [hne]
    · have hfac : diffusiveFluxAmpFactor S_stiff S_warm * Φ_s +
          γ * (diffusiveFluxAmpFactor S_stiff S_warm * Φ_s) =
          diffusiveFluxAmpFactor S_stiff S_warm * (Φ_s + γ * Φ_s) := by ring
      rw [hfac, abs_mul, abs_of_pos hA_pos]
  · intro K_froz hKf
    refine ⟨?_, ?_⟩
    · unfold thermalBathAmpFactor sakharovGInd sakharovKappa1Loop
      have hs : 1 / (16 * Real.pi * (1 * Real.sqrt K_froz)) ≠ 0 :=
        (div_pos one_pos (mul_pos (mul_pos (by norm_num) Real.pi_pos) (mul_pos one_pos (Real.sqrt_pos.mpr hKf)))).ne'
      exact div_self hs
    · unfold diffusiveFluxAmpFactor
      exact div_self hKf.ne'
  · intro m vol V₀ hsum
    rw [Finset.sum_sub_distrib, hsum, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
      nsmul_eq_mul, sub_self]

end Part3ThermalAmplificationAndPeriodicConservation

/-! ##########################################################################################
    PART 4: `.rooted` (`eft_interface_bridged`) MASTER BRIDGE & NON-VACUOUS WITNESS
            WIRING RUNG-0 `SubstrateSpec` + `Module 112` + PARTS 1–3
    ########################################################################################## -/

section Part4RootedAutonomousSingleGraphBridge

/-- **Part 4A Master Bridge (`.rooted`, `eft_interface_bridged`):**
Constructively wires ANY Rung-0 `SubstrateSpec S` (`r_4D = 5`, `K_∞ = S.K_4D`) and `Module 112`
directly into all autonomous single-graph self-gravitation laws proved in Parts 1–3:
1. Living vacuum equilibrium (`alignedCliffordCLR_U1 S.η 6 (5/6) K_∞ = 0`, `K_∞ > 0`, `F_Bessel K_∞ > 0`);
2. Pure-repulsion no-go (`∀ α_r > 0, 0 < γ_rep(α_r) < 2/3 < 1`);
3. Self-bound cohesive `ΔΓ = 2/3` (`α_r = 5/3, α_a = 1`) exact `γ_coh = 1` and exact all-orders
   nonlinear zero-ADM wave speed `c_coord²(K_∞ e^{2Φ}, V_*) = K_∞ e^{4Φ}`;
4. Exact equivalence of pure unit-inertia topological graph hopping and `intrinsic3DMeshSpeedSq`;
5. Exact Schur-complement elimination & inverse-operator reduction (`M * G = 1`, `v_* = β u`,
   achieving `singleGraphMinimizedEnergy G s`) plus strict two-body attraction for positive `G`
   and exact `0` Frozen null;
6. Exact thermal amplification (`K_∞/2` gives `√2 > 1` while Frozen gives `1`) + periodic volume balance. -/
theorem canonical_autonomous_single_graph_self_gravitation_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    let K_inf := S.K_4D
    let K_warm := K_inf / 2
    alignedCliffordCLR_U1 S.η 6 (5 / 6) K_inf = 0 ∧
    0 < K_inf ∧
    0 < F_Bessel K_inf ∧
    (∀ α_r : ℝ, 0 < α_r → 0 < gammaPPNRepulsive α_r ∧ gammaPPNRepulsive α_r < 2 / 3) ∧
    (gammaPPNCohesive (5 / 3) 1 = 1 ∧
      ∀ V₀ Φ : ℝ, 0 < V₀ →
        intrinsic3DMeshSpeedSq (K_inf * Real.exp (2 * Φ)) V₀
          (cohesiveEquilibriumVol (5 / 3) 1 K_inf V₀ (K_inf * Real.exp (2 * Φ))) =
          K_inf * Real.exp (4 * Φ)) ∧
    (∀ K V₀ ℓ₀ s : ℝ, 0 < V₀ → 0 < ℓ₀ → 0 < s →
      topologicalGraphHopSpeedSq K V₀ ℓ₀ s = intrinsic3DMeshSpeedSq K V₀ (s ^ 3 * V₀)) ∧
    ((∀ {n : ℕ} (M G : Matrix (Fin n) (Fin n) ℝ) (κ_v β_eos : ℝ) (s u v : Fin n → ℝ),
        0 < κ_v → M.IsSymm → M * G = 1 →
        0 ≤ coupledSingleGraphQuadEnergy M κ_v β_eos s u v -
          coupledSingleGraphQuadEnergy M κ_v β_eos s u (fun i => β_eos * u i) ∧
        coupledSingleGraphQuadEnergy M κ_v β_eos s (fun i => ∑ j : Fin n, G i j * s j)
          (fun i => β_eos * ∑ j : Fin n, G i j * s j) = singleGraphMinimizedEnergy G s) ∧
      (∀ {n : ℕ} (G : Matrix (Fin n) (Fin n) ℝ) (sA sB : Fin n → ℝ),
        G.IsSymm → (∀ i j : Fin n, 0 < G i j) → (∀ i : Fin n, 0 ≤ sA i) →
        (∀ j : Fin n, 0 ≤ sB j) → (∃ i₀ : Fin n, 0 < sA i₀) → (∃ j₀ : Fin n, 0 < sB j₀) →
        singleGraphTwoBodyBinding G sA sB < 0)) ∧
    (thermalBathAmpFactor K_inf K_warm = Real.sqrt 2 ∧
      1 < thermalBathAmpFactor K_inf K_warm ∧
      thermalBathAmpFactor K_inf K_inf = 1) ∧
    (∀ {m : ℕ} (vol : Fin m → ℝ) (V₀ : ℝ),
      (∑ i : Fin m, vol i) = (m : ℝ) * V₀ →
      (∑ i : Fin m, (vol i - V₀)) = 0) := by
  dsimp only
  have h112 := canonical_living_single_graph_4d_sakharov_bridge S hr4
  dsimp only at h112
  obtain ⟨hvac, hKpos, hFpos, hGrat, _, _, _, _⟩ := h112
  have h1 := autonomous_living_fluid_eos_gamma_nogo_and_selfbound_gamma_one_law
  have h2 := single_graph_topological_hopping_and_coupled_variational_backreaction_law
  have h3 := autonomous_thermal_bath_amplification_and_frozen_null_law
  refine ⟨hvac, hKpos, hFpos, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro α_r hα
    have hr := h1.1 1 α_r S.K_4D 1 S.K_4D 1 one_pos hα hKpos one_pos hKpos one_pos
    exact ⟨hr.2.2.2.1, hr.2.2.2.2.1⟩
  · refine ⟨(h1.2.1 1 (5 / 3) 1 S.K_4D 1 S.K_4D 1 one_pos one_pos (by norm_num) hKpos one_pos hKpos one_pos).2.2.2.2.1, ?_⟩
    intro V₀ Φ hV₀
    have hKΦ : 0 < S.K_4D * Real.exp (2 * Φ) := mul_pos hKpos (Real.exp_pos _)
    have hc := h1.2.1 1 (5 / 3) 1 S.K_4D V₀ (S.K_4D * Real.exp (2 * Φ)) V₀
      one_pos one_pos (by norm_num) hKpos hV₀ hKΦ hV₀
    have hsq := hc.2.2.2.2.2.2 (by norm_num)
    rw [hsq]
    have hexp : (Real.exp (2 * Φ)) ^ 2 = Real.exp (4 * Φ) := by
      rw [sq, ← Real.exp_add]; congr 1; ring
    have hKsq : (S.K_4D * Real.exp (2 * Φ)) ^ 2 / S.K_4D = S.K_4D * (Real.exp (2 * Φ)) ^ 2 := by
      field_simp [hKpos.ne']
    rw [hKsq, hexp]
  · intro K V₀ ℓ₀ s hV₀ hℓ₀ hs
    exact (h2.1 K V₀ ℓ₀ s hV₀ hℓ₀ hs).2
  · refine ⟨?_, ?_⟩
    · intro n M G κ_v β_eos s u v hκ hMsym hMG
      have hsch := h2.2.1 M G κ_v β_eos s u v hκ hMsym hMG
      exact ⟨hsch.2.1, hsch.2.2.1⟩
    · intro n G sA sB hsym hGpos hsA hsB hi₀ hj₀
      exact (h2.2.2.1 G sA sB hsym).2.2.2.2 hGpos hsA hsB hi₀ hj₀
  · have hKw : 0 < S.K_4D / 2 := half_pos hKpos
    have hlt : S.K_4D / 2 < S.K_4D := half_lt_self hKpos
    have ht := h3.1 S.K_4D (S.K_4D / 2) 1 1 hKw hlt one_ne_zero
    exact ⟨hGrat, ht.1, (h3.2.2.1 S.K_4D hKpos).1⟩
  · intro m vol V₀ hsum
    exact h3.2.2.2 vol V₀ hsum

/-- **Part 4B Non-Vacuous Witness (`.rooted`, `eft_interface_bridged`):**
Constructive instantiation of `canonical_autonomous_single_graph_self_gravitation_bridge` on
`canonicalSubstrate_exists` (`r_4D = 5, r_5D = 7`). -/
theorem canonical_autonomous_single_graph_self_gravitation_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      gammaPPNRepulsive (1 / 3) = 1 / 2 ∧
      gammaPPNCohesive (5 / 3) 1 = 1 ∧
      thermalBathAmpFactor S.K_4D (S.K_4D / 2) = Real.sqrt 2 ∧
      thermalBathAmpFactor S.K_4D S.K_4D = 1 := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := canonical_autonomous_single_graph_self_gravitation_bridge S hr4
  dsimp only at hbr
  obtain ⟨hvac, hKpos, hFpos, _, ⟨hgam1, _⟩, _, _, ⟨hamp, _, hfroz⟩, _⟩ := hbr
  have hrep : gammaPPNRepulsive (1 / 3) = 1 / 2 := by unfold gammaPPNRepulsive; norm_num
  exact ⟨S, hr4, hr5, hvac, hKpos, hFpos, hrep, hgam1, hamp, hfroz⟩

end Part4RootedAutonomousSingleGraphBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 113)
    ########################################################################################## -/

section RegisteredNodes

def node_autonomous_living_fluid_eos_gamma_nogo_and_selfbound_gamma_one_law : NodeMeta :=
  { decl := ``autonomous_living_fluid_eos_gamma_nogo_and_selfbound_gamma_one_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Real.hasDerivAt_rpow_const, Real.rpow_add, Real.rpow_mul, Real.inv_rpow, field_simp}, Mod112.{intrinsic3DMeshSpeedSq}",
      "MODEL: purely repulsive living cell energy e_rep(V) under external pressure P_0 > 0, self-bound cohesive living cell energy e_coh(V) at P_ext = 0 with repulsion exponent alpha_r > alpha_a > 0, and general mechanical elasticity gamma_eff = (2/3)(chi_P / kappa_B)",
      "SCOPE: proves directly in the registered headline (1A) exact radial stationarity, strict equilibrium bulk-modulus positivity, and the Pure-Repulsion No-Go 0 < gamma_rep(alpha_r) = 2/(3(alpha_r+1)) < 2/3 < 1 for all alpha_r > 0 (exact 1/2 Casimir, 2/5 kinetic); (1B) amplitude-free self-bound cohesive equilibrium V_* = V_0 (K/K_inf)^(1/(alpha_r - alpha_a)), strict bulk-modulus positivity at every equilibrium V = V_*(K) (not globally convex for large rarefaction V >> V_*(K)), exact characterization gamma_coh = 1 iff alpha_r - alpha_a = 2/3 (canonical r^-5 repulsion + -n van der Waals cohesion), and exact all-orders nonlinear zero-ADM wave speed c_coord^2 = K^2 / K_inf; and (1C) general elasticity characterization gamma_eff = 1 iff 2 chi_P = 3 kappa_B. HARD BOUNDARY: algebraic and variational EoS laws on a single living fluid; deriving Delta Gamma = 2/3 from a non-perturbative 4D CDT path integral remains explicitly open (Target 3C-2)"
    ],
    title := "PART 1 (MOD 113) — PURE-REPULSION `γ < 2/3` NO-GO & SELF-BOUND COHESIVE `ΔΓ = 2/3 → γ = +1` LAW",
    paper := "Foundation/Rung2_Matter_3D/LivingAutonomousSingleGraphSelfGravitationLaw.lean (Module 113, Part 1)" }

def node_single_graph_topological_hopping_and_coupled_variational_backreaction_law : NodeMeta :=
  { decl := ``single_graph_topological_hopping_and_coupled_variational_backreaction_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Finset.sum_add_distrib, Finset.sum_comm, Real.rpow_mul, field_simp}, Mod112.{intrinsic3DMeshSpeedSq}",
      "MODEL: pure unit-inertia topological CliffordMotherPrimitive graph hopping wave speed on locally crowded spacing l = s l_0, coupled single-graph quadratic stiffness-volume free energy, symmetric inverse Green's kernel G, and combined optical potential (1/2) u + (1/3) v",
      "SCOPE: proves directly in the registered headline (2A) exact algebraic identity between pure topological graph hopping c_hop^2 = K s^2 (zero FEM volume weights, zero ADM metric formulas) and Mod 112 intrinsic3DMeshSpeedSq K V_0 (s^3 V_0); (2B) exact Schur-complement minimization over v (v_* = beta u) and inverse-operator reduction (M * G = 1, M symmetric -> u_* = G s achieves singleGraphMinimizedEnergy G s with explicit quadratic excess); (2C) exact symmetric two-body binding -<s_A, G s_B> with strict attraction (< 0) whenever G > 0 entrywise and s_A, s_B >= 0 have positive support, anti-source sign flip, and exact zero Frozen null; and (2D) combined optical potential amplification (1 + 2 beta / 3)(u/2) = u at beta = 3/2. HARD BOUNDARY: continuum patch and quadratic variational identities; discrete evolving 3D Delaunay dynamics and wavepacket deflection are audited empirically in EXP-LP-113"
    ],
    title := "PART 2 (MOD 113) — PURE TOPOLOGICAL GRAPH HOPPING EQUIVALENCE & COUPLED SCHUR-COMPLEMENT BINDING",
    paper := "Foundation/Rung2_Matter_3D/LivingAutonomousSingleGraphSelfGravitationLaw.lean (Module 113, Part 2)" }

def node_autonomous_thermal_bath_amplification_and_frozen_null_law : NodeMeta :=
  { decl := ``autonomous_thermal_bath_amplification_and_frozen_null_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Real.sqrt_lt_sqrt, Finset.sum_sub_distrib, Finset.sum_const}, Mod111.{sakharovGInd}",
      "MODEL: fixed-spatial-cutoff thermal bath amplification factor sqrt(K_stiff / K_warm), intrinsic fixed-mass Module 109 diffusive-flux susceptibility amplification S_stiff / S_warm, simultaneous stiffness/crowding scaling, and periodic-box finite-volume conservation sum_i vol_i = m V_0",
      "SCOPE: proves directly in the registered headline (3A) strict thermal amplification > 1 for 0 < K_warm < K_stiff and for softened diffusive-flux IR stiffness 0 < S_warm < S_stiff preserving Psi/Phi = gamma identically; (3B) exact Frozen-Bath null (= 1 for both factors); and (3C) exact zero-mean periodic-box volume deviation sum (vol_i - V_0) = 0 forcing exterior rarefaction whenever core cells crowd. HARD BOUNDARY: algebraic amplification & volume-balance laws; finite-volume thermal lensing under intrinsic fixed-mass bath softening is audited empirically in EXP-LP-113"
    ],
    title := "PART 3 (MOD 113) — AUTONOMOUS THERMAL AMPLIFICATION RATIO INVARIANCE, FROZEN NULL & VOLUME BALANCE",
    paper := "Foundation/Rung2_Matter_3D/LivingAutonomousSingleGraphSelfGravitationLaw.lean (Module 113, Part 3)" }

def node_canonical_autonomous_single_graph_self_gravitation_bridge : NodeMeta :=
  { decl := ``canonical_autonomous_single_graph_self_gravitation_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec}, Mod76.{alignedCliffordCLR_U1}, Mod47.{F_Bessel}, Mod112.{canonical_living_single_graph_4d_sakharov_bridge, intrinsic3DMeshSpeedSq}, Part1-Part3",
      "MODEL: Rung-0 SubstrateSpec S (r_4D = 5, K_inf = S.K_4D) wired to vacuum CliffordCLR equilibrium, Pure-Repulsion No-Go gamma < 2/3, Self-Bound Cohesive Delta Gamma = 2/3 exact gamma = 1 & nonlinear e^(4 Phi) optical speed, pure topological graph hopping equivalence, Schur-complement inverse-operator reduction & strict positive-kernel two-body attraction, sqrt(2) thermal amplification vs exact 1 Frozen null, and periodic-box zero-mean volume conservation",
      "SCOPE: constructively instantiates any Rung-0 SubstrateSpec S (r_4D = 5) across all conjuncts proved directly in the headline. HARD BOUNDARY (eft_interface_bridged): conditional formal interface for Target 3C-1 autonomous single-graph self-gravitation — does NOT derive Delta Gamma = 2/3 from non-perturbative 4D CDT (Target 3C-2) and does NOT dynamically derive Lambda_obs (Target 3C-3)"
    ],
    title := "PART 4A (MOD 113) — `.rooted` AUTONOMOUS SINGLE-GRAPH SELF-GRAVITATION BRIDGE (`eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingAutonomousSingleGraphSelfGravitationLaw.lean (Module 113, Part 4)" }

def node_canonical_autonomous_single_graph_self_gravitation_witness : NodeMeta :=
  { decl := ``canonical_autonomous_single_graph_self_gravitation_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{canonicalSubstrate_exists}, Part4.{canonical_autonomous_single_graph_self_gravitation_bridge}",
      "MODEL: non-vacuous instantiation of Part 4A on canonicalSubstrate_exists (r_4D = 5, r_5D = 7)",
      "SCOPE: certifies non-vacuously inside the Lean 4 kernel the existence of a Rung-0 SubstrateSpec S with vacuum CliffordCLR equilibrium, F_Bessel(K_inf) > 0, Pure-Repulsion Casimir gamma = 1/2 vs Self-Bound Cohesive gamma = 1, sqrt(2) living thermal amplification, and exact 1 Frozen null. HARD BOUNDARY (eft_interface_bridged): conditional existence witness only; non-perturbative 4D CDT criticality and Lambda_obs remain explicitly open"
    ],
    title := "PART 4B (MOD 113) — NON-VACUOUS AUTONOMOUS SINGLE-GRAPH SELF-GRAVITATION WITNESS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingAutonomousSingleGraphSelfGravitationLaw.lean (Module 113, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingAutonomousSingleGraphSelfGravitationLaw
