/-
Rung 0 scratch root — FINITE-TIME LANGEVIN ESTIMATOR REFINEMENT AND CONDITIONAL
BARRIER-TO-ESCAPE BUDGETS.

This file proves the bookkeeping that a physical stochastic-gradient receipt needs.  It does
not prove that a Langevin integrator mixes, that a basin-conditioned law equals the global Gibbs
law, or that an energy barrier determines an escape rate.  Those three physical facts are kept
as explicit, typed bridge receipts.

The estimator path is deliberately staged:

  exact target -> post-burn-in mean -> finite sample -> discretized estimate
               -> finite-nudge estimate -> settled readout -> device observation.

Each edge has its own nonnegative error allowance.  The capstone proves that the observed error
is bounded by their sum.  A tolerance gate accepts only when that entire sum fits; otherwise it
returns a rejected constructor carrying no certified estimate.

Target semantics are part of the receipt type.  A basin-conditioned receipt is not a global
Langevin receipt and neither is a finite-Gibbs receipt.  The finite-temperature EP theorem is
reached directly only by a finite-Gibbs receipt, or conditionally through explicit target-
comparison bridges.

The escape section proves exact finite-horizon consequences of a supplied constant-hazard rate.
An Arrhenius/Kramers barrier-to-rate inequality is a field of an external receipt, never derived
here.  Consequently the final barrier/escape theorem composes:

  certified geometric barrier + externally verified barrier-to-rate bridge
                              + verified constant-hazard law.

No proof escape or unchecked declaration is used.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CycleBarrier
import Foundation.Rung0_Substrate.FiniteTempEP

namespace Foundation.Rung0.LangevinEstimatorRefinement

open Foundation.Rung0
open Foundation.Meta

/-! ## Typed estimator scope -/

/-- What quantity the stochastic estimator targets.  In particular, conditioning on a basin is
remembered in the type and cannot silently be promoted to a global equilibrium claim. -/
inductive ThermalTargetScope (State : Type*) where
  | finiteGibbs
  | globalLangevin
  | basinConditioned (basin : Set State)

/-- The six independently auditable pieces of a finite-time physical estimator error budget. -/
structure EstimatorErrorBudget where
  burnInBias : ℝ
  samplingError : ℝ
  discretizationError : ℝ
  nudgeError : ℝ
  settleError : ℝ
  deviceError : ℝ
  burnInBias_nonnegative : 0 ≤ burnInBias
  samplingError_nonnegative : 0 ≤ samplingError
  discretizationError_nonnegative : 0 ≤ discretizationError
  nudgeError_nonnegative : 0 ≤ nudgeError
  settleError_nonnegative : 0 ≤ settleError
  deviceError_nonnegative : 0 ≤ deviceError

/-- Total certified estimator error. -/
def EstimatorErrorBudget.total (budget : EstimatorErrorBudget) : ℝ :=
  budget.burnInBias + budget.samplingError + budget.discretizationError +
    budget.nudgeError + budget.settleError + budget.deviceError

theorem EstimatorErrorBudget.total_nonnegative (budget : EstimatorErrorBudget) :
    0 ≤ budget.total := by
  unfold EstimatorErrorBudget.total
  linarith [budget.burnInBias_nonnegative, budget.samplingError_nonnegative,
    budget.discretizationError_nonnegative, budget.nudgeError_nonnegative,
    budget.settleError_nonnegative, budget.deviceError_nonnegative]

/-- A staged physical-estimator receipt.  The scope is intentionally a type parameter: the same
numerical chain does not erase whether its target was finite Gibbs, global Langevin, or a basin-
conditioned law. -/
structure StagedEstimatorReceipt
    {State : Type*} (scope : ThermalTargetScope State) (target observed : ℝ) where
  budget : EstimatorErrorBudget
  afterBurnIn : ℝ
  afterSampling : ℝ
  afterDiscretization : ℝ
  afterNudge : ℝ
  afterSettle : ℝ
  burnInBound : |afterBurnIn - target| ≤ budget.burnInBias
  samplingBound : |afterSampling - afterBurnIn| ≤ budget.samplingError
  discretizationBound :
    |afterDiscretization - afterSampling| ≤ budget.discretizationError
  nudgeBound : |afterNudge - afterDiscretization| ≤ budget.nudgeError
  settleBound : |afterSettle - afterNudge| ≤ budget.settleError
  deviceBound : |observed - afterSettle| ≤ budget.deviceError

/-- Absolute error obeys a triangle inequality through an explicitly named intermediate state. -/
private theorem abs_sub_le_via (a b c : ℝ) : |a - c| ≤ |a - b| + |b - c| := by
  calc
    |a - c| = |(a - b) + (b - c)| := by congr 1; ring
    _ ≤ |a - b| + |b - c| := abs_add_le _ _

/-- The load-bearing estimator refinement theorem: the device observation is within the sum of
all six independently supplied error allowances of the exact target named by the receipt. -/
theorem StagedEstimatorReceipt.observed_error_le_total
    {State : Type*} {scope : ThermalTargetScope State} {target observed : ℝ}
    (receipt : StagedEstimatorReceipt scope target observed) :
    |observed - target| ≤ receipt.budget.total := by
  have h0 := abs_sub_le_via observed receipt.afterSettle target
  have h1 := abs_sub_le_via receipt.afterSettle receipt.afterNudge target
  have h2 := abs_sub_le_via receipt.afterNudge receipt.afterDiscretization target
  have h3 := abs_sub_le_via receipt.afterDiscretization receipt.afterSampling target
  have h4 := abs_sub_le_via receipt.afterSampling receipt.afterBurnIn target
  unfold EstimatorErrorBudget.total
  linarith [receipt.deviceBound, receipt.settleBound, receipt.nudgeBound,
    receipt.discretizationBound, receipt.samplingBound, receipt.burnInBound]

abbrev FiniteGibbsEstimatorReceipt (State : Type*) (target observed : ℝ) :=
  StagedEstimatorReceipt (ThermalTargetScope.finiteGibbs : ThermalTargetScope State)
    target observed

abbrev GlobalLangevinEstimatorReceipt (State : Type*) (target observed : ℝ) :=
  StagedEstimatorReceipt (ThermalTargetScope.globalLangevin : ThermalTargetScope State)
    target observed

abbrev BasinConditionedEstimatorReceipt
    (State : Type*) (basin : Set State) (target observed : ℝ) :=
  StagedEstimatorReceipt (ThermalTargetScope.basinConditioned basin) target observed

/-! ## Fail-closed tolerance gate -/

/-- A primitive gate verdict.  Acceptance carries both the complete receipt and its tolerance
proof.  Rejection carries no certified estimate, so downstream code cannot extract one. -/
inductive EstimatorGateVerdict
    {State : Type*} (scope : ThermalTargetScope State)
    (target observed tolerance : ℝ) where
  | accepted
      (receipt : StagedEstimatorReceipt scope target observed)
      (withinTolerance : receipt.budget.total ≤ tolerance)
  | rejected

/-- Exact-real reference gate.  A deployed checker should use an independently specified finite
representation and conservative interval comparison, then refine to this predicate. -/
noncomputable def checkEstimatorTolerance
    {State : Type*} {scope : ThermalTargetScope State} {target observed : ℝ}
    (receipt : StagedEstimatorReceipt scope target observed) (tolerance : ℝ) :
    EstimatorGateVerdict scope target observed tolerance :=
  if h : receipt.budget.total ≤ tolerance then
    .accepted receipt h
  else
    .rejected

/-- Every accepted estimator certificate satisfies its advertised tolerance. -/
theorem acceptedEstimator_error_le
    {State : Type*} {scope : ThermalTargetScope State} {target observed tolerance : ℝ}
    (receipt : StagedEstimatorReceipt scope target observed)
    (withinTolerance : receipt.budget.total ≤ tolerance) :
    |observed - target| ≤ tolerance :=
  receipt.observed_error_le_total.trans withinTolerance

/-- The reference gate rejects whenever the composed error budget exceeds tolerance. -/
theorem checkEstimatorTolerance_rejects_of_excess
    {State : Type*} {scope : ThermalTargetScope State} {target observed tolerance : ℝ}
    (receipt : StagedEstimatorReceipt scope target observed)
    (excess : tolerance < receipt.budget.total) :
    checkEstimatorTolerance receipt tolerance = EstimatorGateVerdict.rejected := by
  simp [checkEstimatorTolerance, not_le.mpr excess]

/-- The reference gate accepts whenever the full budget fits.  The existential proof field keeps
the statement independent of proof terms. -/
theorem checkEstimatorTolerance_accepts_of_within
    {State : Type*} {scope : ThermalTargetScope State} {target observed tolerance : ℝ}
    (receipt : StagedEstimatorReceipt scope target observed)
    (withinTolerance : receipt.budget.total ≤ tolerance) :
    ∃ h : receipt.budget.total ≤ tolerance,
      checkEstimatorTolerance receipt tolerance =
        EstimatorGateVerdict.accepted receipt h := by
  refine ⟨withinTolerance, ?_⟩
  simp [checkEstimatorTolerance, withinTolerance]

/-! ## Conditional bridges to finite-temperature EP -/

/-- An externally verified comparison between a global Langevin target and the exact finite-Gibbs
target.  This file proves no mixing, invariant-measure, state-space discretization, or continuum-
to-finite theorem that could manufacture this receipt. -/
structure GlobalLangevinFiniteGibbsBridge
    (langevinTarget finiteGibbsTarget : ℝ) where
  comparisonError : ℝ
  comparisonError_nonnegative : 0 ≤ comparisonError
  targetComparison : |langevinTarget - finiteGibbsTarget| ≤ comparisonError

/-- A second explicit bridge is required to leave a conditioned basin.  Without this receipt a
basin estimator remains a basin estimator, even when its local diagnostics look excellent. -/
structure BasinGlobalTargetBridge (basinTarget globalTarget : ℝ) where
  comparisonError : ℝ
  comparisonError_nonnegative : 0 ≤ comparisonError
  targetComparison : |basinTarget - globalTarget| ≤ comparisonError

/-- A finite-Gibbs estimator receipt directly refines the exact finite-temperature EP derivative.
The EP identity is kernel-proved; the finite-time observation remains bounded, not exact. -/
theorem finiteGibbsEstimator_refines_finiteTempEP
    {State ι : Type*} [Fintype ι] [Nonempty ι]
    (β : ℝ) (u : ℝ → ι → ℝ) (u' L : ι → ℝ) (K₀ observed : ℝ)
    (hu : ∀ i, HasDerivAt (fun K => u K i) (u' i) K₀)
    (receipt : FiniteGibbsEstimatorReceipt State
      (-(deriv (fun lam =>
        gibbsMeanOf β (fun i => u K₀ i - lam * L i) u') 0)) observed) :
    HasDerivAt (fun K => gibbsMeanOf β (u K) L)
        (-(deriv (fun lam =>
          gibbsMeanOf β (fun i => u K₀ i - lam * L i) u') 0)) K₀ ∧
      |observed - (-(deriv (fun lam =>
        gibbsMeanOf β (fun i => u K₀ i - lam * L i) u') 0))| ≤
        receipt.budget.total := by
  exact ⟨finiteTempEP β u u' L K₀ hu, receipt.observed_error_le_total⟩

/-- A global Langevin estimate reaches the finite-Gibbs EP target only through an explicit
global-Langevin/finite-Gibbs comparison receipt. -/
theorem globalLangevinEstimator_conditionally_refines_finiteTempEP
    {State ι : Type*} [Fintype ι] [Nonempty ι]
    (β : ℝ) (u : ℝ → ι → ℝ) (u' L : ι → ℝ) (K₀ : ℝ)
    (langevinTarget observed : ℝ)
    (hu : ∀ i, HasDerivAt (fun K => u K i) (u' i) K₀)
    (receipt : GlobalLangevinEstimatorReceipt State langevinTarget observed)
    (bridge : GlobalLangevinFiniteGibbsBridge langevinTarget
      (-(deriv (fun lam =>
        gibbsMeanOf β (fun i => u K₀ i - lam * L i) u') 0))) :
    HasDerivAt (fun K => gibbsMeanOf β (u K) L)
        (-(deriv (fun lam =>
          gibbsMeanOf β (fun i => u K₀ i - lam * L i) u') 0)) K₀ ∧
      |observed - (-(deriv (fun lam =>
        gibbsMeanOf β (fun i => u K₀ i - lam * L i) u') 0))| ≤
        receipt.budget.total + bridge.comparisonError := by
  constructor
  · exact finiteTempEP β u u' L K₀ hu
  · have htriangle := abs_sub_le_via observed langevinTarget
        (-(deriv (fun lam =>
          gibbsMeanOf β (fun i => u K₀ i - lam * L i) u') 0))
    linarith [receipt.observed_error_le_total, bridge.targetComparison]

/-- A basin-conditioned estimate requires two bridges: basin-to-global and global-to-finite-Gibbs.
The bound exposes both debts and therefore forbids a silent conditioned/global substitution. -/
theorem basinEstimator_conditionally_refines_finiteTempEP
    {State ι : Type*} [Fintype ι] [Nonempty ι]
    (basin : Set State)
    (β : ℝ) (u : ℝ → ι → ℝ) (u' L : ι → ℝ) (K₀ : ℝ)
    (basinTarget globalTarget observed : ℝ)
    (hu : ∀ i, HasDerivAt (fun K => u K i) (u' i) K₀)
    (receipt : BasinConditionedEstimatorReceipt State basin basinTarget observed)
    (basinBridge : BasinGlobalTargetBridge basinTarget globalTarget)
    (globalBridge : GlobalLangevinFiniteGibbsBridge globalTarget
      (-(deriv (fun lam =>
        gibbsMeanOf β (fun i => u K₀ i - lam * L i) u') 0))) :
    HasDerivAt (fun K => gibbsMeanOf β (u K) L)
        (-(deriv (fun lam =>
          gibbsMeanOf β (fun i => u K₀ i - lam * L i) u') 0)) K₀ ∧
      |observed - (-(deriv (fun lam =>
        gibbsMeanOf β (fun i => u K₀ i - lam * L i) u') 0))| ≤
        receipt.budget.total + basinBridge.comparisonError +
          globalBridge.comparisonError := by
  constructor
  · exact finiteTempEP β u u' L K₀ hu
  · have h0 := abs_sub_le_via observed basinTarget
        (-(deriv (fun lam =>
          gibbsMeanOf β (fun i => u K₀ i - lam * L i) u') 0))
    have h1 := abs_sub_le_via basinTarget globalTarget
        (-(deriv (fun lam =>
          gibbsMeanOf β (fun i => u K₀ i - lam * L i) u') 0))
    linarith [receipt.observed_error_le_total, basinBridge.targetComparison,
      globalBridge.targetComparison]

/-! ## Finite-horizon constant-hazard escape -/

/-- A verified constant-hazard law for one finite observation horizon.  The receipt binds the
reported survival probability to the supplied rate; it does not infer the rate from a barrier. -/
structure ConstantHazardRateReceipt (survivalProbability : ℝ) where
  rate : ℝ
  horizon : ℝ
  rate_nonnegative : 0 ≤ rate
  horizon_nonnegative : 0 ≤ horizon
  survivalLaw : survivalProbability = Real.exp (-(rate * horizon))

/-- Under a verified nonnegative constant-hazard law, survival is a probability in `(0, 1]` and
finite-horizon escape is in `[0, 1)`. -/
theorem ConstantHazardRateReceipt.probability_bounds
    {survivalProbability : ℝ}
    (receipt : ConstantHazardRateReceipt survivalProbability) :
    0 < survivalProbability ∧ survivalProbability ≤ 1 ∧
      0 ≤ 1 - survivalProbability ∧ 1 - survivalProbability < 1 := by
  have hrt : 0 ≤ receipt.rate * receipt.horizon :=
    mul_nonneg receipt.rate_nonnegative receipt.horizon_nonnegative
  have hexpPos : 0 < Real.exp (-(receipt.rate * receipt.horizon)) := Real.exp_pos _
  have hexpLe : Real.exp (-(receipt.rate * receipt.horizon)) ≤ 1 := by
    rw [Real.exp_le_one_iff]
    linarith
  rw [receipt.survivalLaw]
  constructor
  · exact hexpPos
  constructor
  · exact hexpLe
  constructor <;> linarith

/-- Non-tautological finite-horizon escape budget: constant-hazard escape is at most rate times
horizon.  This is the exponential inequality `1 - exp(-x) ≤ x`. -/
theorem ConstantHazardRateReceipt.escapeProbability_le_rate_mul_horizon
    {survivalProbability : ℝ}
    (receipt : ConstantHazardRateReceipt survivalProbability) :
    1 - survivalProbability ≤ receipt.rate * receipt.horizon := by
  have hexp := Real.add_one_le_exp (-(receipt.rate * receipt.horizon))
  calc
    1 - survivalProbability =
        1 - Real.exp (-(receipt.rate * receipt.horizon)) := by
      exact congrArg (fun probability : ℝ => 1 - probability) receipt.survivalLaw
    _ ≤ receipt.rate * receipt.horizon := by linarith

/-- A rate-time budget therefore certifies a finite-horizon escape-probability budget. -/
theorem ConstantHazardRateReceipt.escapeProbability_le_budget
    {survivalProbability escapeBudget : ℝ}
    (receipt : ConstantHazardRateReceipt survivalProbability)
    (rateTimeBudget : receipt.rate * receipt.horizon ≤ escapeBudget) :
    1 - survivalProbability ≤ escapeBudget :=
  receipt.escapeProbability_le_rate_mul_horizon.trans rateTimeBudget

/-- External Arrhenius/Kramers-style bridge receipt.  Its `rate_le_arrhenius` field is precisely
the barrier-to-rate law that remains UNPROVED here; no theorem in this module constructs it. -/
structure BarrierToRateBridgeReceipt
    (barrier temperature prefactor rate : ℝ) where
  barrier_nonnegative : 0 ≤ barrier
  temperature_positive : 0 < temperature
  prefactor_nonnegative : 0 ≤ prefactor
  rate_le_arrhenius : rate ≤ prefactor * Real.exp (-barrier / temperature)

/-- Given—not deriving—the external barrier-to-rate inequality, finite-horizon escape is bounded
by the corresponding Arrhenius budget. -/
theorem escapeProbability_le_arrheniusBudget
    {survivalProbability barrier temperature prefactor : ℝ}
    (rateReceipt : ConstantHazardRateReceipt survivalProbability)
    (barrierBridge : BarrierToRateBridgeReceipt barrier temperature prefactor
      rateReceipt.rate) :
    1 - survivalProbability ≤
      prefactor * Real.exp (-barrier / temperature) * rateReceipt.horizon := by
  calc
    1 - survivalProbability ≤ rateReceipt.rate * rateReceipt.horizon :=
      rateReceipt.escapeProbability_le_rate_mul_horizon
    _ ≤ prefactor * Real.exp (-barrier / temperature) * rateReceipt.horizon :=
      mul_le_mul_of_nonneg_right barrierBridge.rate_le_arrhenius
        rateReceipt.horizon_nonnegative

/-- Full conditional composition with `CycleBarrier`: a positive quadratic enclosure forces a
geometric energy barrier on every escape path, and an independently verified barrier-to-rate
receipt plus a constant-hazard law yields the finite-horizon escape budget.  The conclusion does
not confuse the path theorem with a rate theorem. -/
theorem quadraticBarrier_conditionally_bounds_escape
    {E : Type*} [PseudoMetricSpace E]
    (H : E → ℝ) {x0 y : E} (gamma : Path x0 y)
    (m r temperature prefactor survivalProbability : ℝ)
    (hm : 0 < m) (hr : 0 < r) (hy : r ≤ dist y x0)
    (hquad : ∀ x, dist x x0 ≤ r →
      H x0 + m * dist x x0 ^ 2 / 2 ≤ H x)
    (rateReceipt : ConstantHazardRateReceipt survivalProbability)
    (barrierBridge : BarrierToRateBridgeReceipt
      (m * r ^ 2 / 2) temperature prefactor rateReceipt.rate) :
    0 < m * r ^ 2 / 2 ∧
      (∃ t : unitInterval, m * r ^ 2 / 2 ≤ H (gamma t) - H x0) ∧
      1 - survivalProbability ≤
        prefactor * Real.exp (-(m * r ^ 2 / 2) / temperature) *
          rateReceipt.horizon := by
  obtain ⟨hpositive, hpath⟩ :=
    positiveLowerEscapeBarrier_of_ballQuadraticLower H gamma m r hm hr hy hquad
  exact ⟨hpositive, hpath,
    escapeProbability_le_arrheniusBudget rateReceipt barrierBridge⟩

/-! ## Theorem-graph registration -/

def node_stagedEstimatorReceipt_observed_error_le_total : NodeMeta :=
  { decl := ``StagedEstimatorReceipt.observed_error_le_total
    rung := 0
    kind := .proven
    root := .controller
    imports := ["receipt: LangevinEstimatorRefinement.StagedEstimatorReceipt"]
    title := "STAGED THERMAL ESTIMATOR BUDGET: device error from its typed target is bounded by six supplied burn-in, sampling, discretization, nudge, settling, and device allowances; no mixing theorem"
    paper := "LangevinEstimatorRefinement.lean; FiniteTempEP.lean" }

end Foundation.Rung0.LangevinEstimatorRefinement
