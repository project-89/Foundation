/-
THERMAL EPOCH CAPITAL LEGALITY

This module wires the universal cross-sector compensation law into the certified coherence
execution layer and gives hot exploration a fail-closed transaction boundary.

There are two deliberately different routes:

1. A continuously certified thermal flow may earn flow credit only when its exact product-rule
   compensation inequality holds at every instant.
2. An uncertified hot exploration remains speculative.  It earns no capital or protected-memory
   credit until a calibrated cold reconsolidation receipt proves endpoint capital legality,
   protected retention, estimator accuracy, energy and entropy accounting, escape-risk budget,
   and a committed transaction disposition.

Rejected hot branches roll the durable logical state back.  Physical release requires an exact
restore receipt; otherwise the observation is quarantined.  The file does not prove Langevin
mixing, a barrier-to-rate law, total-entropy metrology, calibration truth, or any device bridge.
-/

import Foundation.Rung0_Substrate.CalibratedDeviceLearningBridge
import Foundation.Rung0_Substrate.LangevinEstimatorRefinement
import Foundation.Rung0_Substrate.PersistenceQualifiedRichness

namespace Foundation.Rung0.ThermalEpochCapitalLegality

open Foundation.Rung0
open Foundation.Rung0.CertifiedCoherenceGrowth
open Foundation.Rung0.LangevinEstimatorRefinement
open Foundation.Rung0.PersistenceQualifiedRichness
open Foundation.Rung0.PhysicalNursery
open Foundation.Rung0.PhysicalNurseryDeviceBridge
open Foundation.Rung0.TransactionalGrowthSemantics

noncomputable section

/-! ## Continuous compensation-aware flow -/

/-- A two-sector flow law that permits either sector derivative to be negative, provided the
structural sector pays the exact instantaneous phase-sector debt. -/
structure CompensatedTwoSectorFlowLaw
    {S : Type*} (phaseAlignment structuralRichness : S → ℝ)
    (flow : ℝ → S) : Prop where
  phaseDifferentiable : Differentiable ℝ (fun t => phaseAlignment (flow t))
  richnessDifferentiable : Differentiable ℝ (fun t => structuralRichness (flow t))
  phaseNonnegative : ∀ t, 0 ≤ phaseAlignment (flow t)
  richnessNonnegative : ∀ t, 0 ≤ structuralRichness (flow t)
  compensation : ∀ t,
    -(deriv (fun s => phaseAlignment (flow s)) t * structuralRichness (flow t)) ≤
      phaseAlignment (flow t) *
        deriv (fun s => structuralRichness (flow s)) t

theorem CompensatedTwoSectorFlowLaw.capitalDerivativeNonnegative
    {S : Type*} {phaseAlignment structuralRichness : S → ℝ} {flow : ℝ → S}
    (law : CompensatedTwoSectorFlowLaw phaseAlignment structuralRichness flow)
    (t : ℝ) :
    0 ≤ deriv
      (fun s => stateCapital phaseAlignment structuralRichness (flow s)) t := by
  exact UniversalCoherence.capital_deriv_nonneg_of_structural_compensation
    (fun s => phaseAlignment (flow s))
    (fun s => structuralRichness (flow s)) t
    (law.phaseDifferentiable t) (law.richnessDifferentiable t)
    (law.compensation t)

theorem CompensatedTwoSectorFlowLaw.capitalMonotone
    {S : Type*} {phaseAlignment structuralRichness : S → ℝ} {flow : ℝ → S}
    (law : CompensatedTwoSectorFlowLaw phaseAlignment structuralRichness flow) :
    Monotone (fun t => stateCapital phaseAlignment structuralRichness (flow t)) := by
  apply monotone_of_deriv_nonneg
  · change Differentiable ℝ
      ((fun t => phaseAlignment (flow t)) *
        (fun t => structuralRichness (flow t)))
    exact law.phaseDifferentiable.mul law.richnessDifferentiable
  · exact law.capitalDerivativeNonnegative

theorem CompensatedTwoSectorFlowLaw.segmentHybridStep
    {S : Type*} {phaseAlignment structuralRichness : S → ℝ} {flow : ℝ → S}
    (law : CompensatedTwoSectorFlowLaw phaseAlignment structuralRichness flow)
    {startTime stopTime : ℝ} (htime : startTime ≤ stopTime) :
    HybridStep (stateCapital phaseAlignment structuralRichness)
      (flow startTime) (flow stopTime) := by
  apply HybridStep.flow
  exact law.capitalMonotone htime

/-- Compensation-aware analogue of `CertifiedCoherenceEpoch`.  The boundary remains a canonical
`HybridStep`; only the continuous-flow premise is weakened from sectorwise ascent to exact
product compensation. -/
structure CompensatedCoherenceEpoch
    {S : Type*} (phaseAlignment structuralRichness : S → ℝ) where
  flow : ℝ → S
  startTime : ℝ
  stopTime : ℝ
  timeOrder : startTime ≤ stopTime
  flowLaw : CompensatedTwoSectorFlowLaw phaseAlignment structuralRichness flow
  afterBoundary : S
  boundary : HybridStep (stateCapital phaseAlignment structuralRichness)
    (flow stopTime) afterBoundary

theorem CompensatedCoherenceEpoch.capitalLegal
    {S : Type*} {phaseAlignment structuralRichness : S → ℝ}
    (epoch : CompensatedCoherenceEpoch phaseAlignment structuralRichness) :
    CapitalLegal (stateCapital phaseAlignment structuralRichness)
      (epoch.flow epoch.startTime) epoch.afterBoundary := by
  exact le_trans (epoch.flowLaw.capitalMonotone epoch.timeOrder)
    epoch.boundary.capitalLegal

theorem CompensatedCoherenceEpoch.asCertifiedStep
    {S : Type*} {phaseAlignment structuralRichness : S → ℝ}
    (epoch : CompensatedCoherenceEpoch phaseAlignment structuralRichness) :
    CertifiedStep (stateCapital phaseAlignment structuralRichness)
      (epoch.flow epoch.startTime) epoch.afterBoundary :=
  CertifiedStep.commit epoch.capitalLegal

/-! ## Speculative hot branch and cold reconsolidation receipts -/

/-- A declared energy ledger tied to the actual before/after states through explicit energy-change
and work observables.  The observables and inequalities remain measured bridge facts; this
structure does not identify them with heat, free energy, or Landauer work. -/
structure StateBoundedEnergyReceipt {S : Type*} (before after : S) where
  accounted : EnergyAccountedStep
  deviceEnergy : S → ℝ
  workCost : S → S → ℝ
  energyChange_le :
    deviceEnergy after - deviceEnergy before ≤ accounted.ledger.total
  workCost_le : workCost before after ≤ accounted.ledger.total

/-- A hot exploratory observation.  There is intentionally no capital-legality or learning-credit
field.  Calibration, energy and total-entropy signs are externally supplied accounting facts. -/
structure HotExplorationRecord {S : Type*} (before observed : S) where
  calibration : ValidCalibration
  accounting : StateBoundedEnergyReceipt before observed
  totalEntropyProduction : ℝ
  totalEntropyProduction_nonnegative : 0 ≤ totalEntropyProduction

/-- Cold endpoint evidence required before speculative thermal work can be committed. -/
structure ColdReconsolidationReceipt
    {S EstimatorState : Type*}
    (phaseAlignment structuralRichness protectedMeasure : S → ℝ)
    (before after : S)
    (scope : ThermalTargetScope EstimatorState)
    (target observed tolerance : ℝ) where
  calibration : ValidCalibration
  estimator : StagedEstimatorReceipt scope target observed
  estimatorWithinTolerance : estimator.budget.total ≤ tolerance
  accounting : StateBoundedEnergyReceipt before after
  totalEntropyProduction : ℝ
  totalEntropyProduction_nonnegative : 0 ≤ totalEntropyProduction
  protectedRetention : protectedMeasure before ≤ protectedMeasure after
  alignmentAfter_nonnegative : 0 ≤ phaseAlignment after
  richnessBefore_nonnegative : 0 ≤ structuralRichness before
  endpointCompensation : CapitalCompensates
    (phaseAlignment before) (phaseAlignment after)
    (structuralRichness before) (structuralRichness after)
  beforeCapitalMeasurement : CalibratedScalarMeasurement calibration
    (stateCapital phaseAlignment structuralRichness before)
  afterCapitalMeasurement : CalibratedScalarMeasurement calibration
    (stateCapital phaseAlignment structuralRichness after)
  capitalIntervalMargin :
    beforeCapitalMeasurement.raw + beforeCapitalMeasurement.totalError ≤
      afterCapitalMeasurement.raw - afterCapitalMeasurement.totalError
  survivalProbability : ℝ
  escapeBudget : ℝ
  hazard : ConstantHazardRateReceipt survivalProbability
  rateTimeWithinEscapeBudget : hazard.rate * hazard.horizon ≤ escapeBudget

theorem ColdReconsolidationReceipt.estimatorError_le
    {S EstimatorState : Type*}
    {phaseAlignment structuralRichness protectedMeasure : S → ℝ}
    {before after : S} {scope : ThermalTargetScope EstimatorState}
    {target observed tolerance : ℝ}
    (receipt : ColdReconsolidationReceipt phaseAlignment structuralRichness
      protectedMeasure before after scope target observed tolerance) :
    |observed - target| ≤ tolerance :=
  acceptedEstimator_error_le receipt.estimator receipt.estimatorWithinTolerance

theorem ColdReconsolidationReceipt.capitalLegal
    {S EstimatorState : Type*}
    {phaseAlignment structuralRichness protectedMeasure : S → ℝ}
    {before after : S} {scope : ThermalTargetScope EstimatorState}
    {target observed tolerance : ℝ}
    (receipt : ColdReconsolidationReceipt phaseAlignment structuralRichness
      protectedMeasure before after scope target observed tolerance) :
    CapitalLegal (stateCapital phaseAlignment structuralRichness) before after := by
  exact capitalLegal_of_calibratedIntervalMargin
    (stateCapital phaseAlignment structuralRichness) before after
    receipt.calibration receipt.beforeCapitalMeasurement
    receipt.afterCapitalMeasurement receipt.capitalIntervalMargin

/-- The same endpoint is also legal by the independent mechanistic compensation receipt. -/
theorem ColdReconsolidationReceipt.capitalLegal_of_compensation
    {S EstimatorState : Type*}
    {phaseAlignment structuralRichness protectedMeasure : S → ℝ}
    {before after : S} {scope : ThermalTargetScope EstimatorState}
    {target observed tolerance : ℝ}
    (receipt : ColdReconsolidationReceipt phaseAlignment structuralRichness
      protectedMeasure before after scope target observed tolerance) :
    CapitalLegal (stateCapital phaseAlignment structuralRichness) before after := by
  unfold CapitalLegal stateCapital
  exact capital_mono_of_compensation receipt.endpointCompensation

theorem ColdReconsolidationReceipt.escapeProbability_le
    {S EstimatorState : Type*}
    {phaseAlignment structuralRichness protectedMeasure : S → ℝ}
    {before after : S} {scope : ThermalTargetScope EstimatorState}
    {target observed tolerance : ℝ}
    (receipt : ColdReconsolidationReceipt phaseAlignment structuralRichness
      protectedMeasure before after scope target observed tolerance) :
    1 - receipt.survivalProbability ≤ receipt.escapeBudget :=
  receipt.hazard.escapeProbability_le_budget receipt.rateTimeWithinEscapeBudget

/-! ## Fail-closed thermal transaction gate -/

/-- A commit carries both hot accounting and the complete cold reconsolidation receipt.  A
rejection carries only the hot record and canonical physical-restore evidence. -/
inductive ThermalEpochGateResult
    {S EstimatorState : Type*}
    (phaseAlignment structuralRichness protectedMeasure : S → ℝ)
    (before hotObserved after : S)
    (scope : ThermalTargetScope EstimatorState)
    (target observed tolerance : ℝ) where
  | committed
      (hot : HotExplorationRecord before hotObserved)
      (cold : ColdReconsolidationReceipt phaseAlignment structuralRichness
        protectedMeasure before after scope target observed tolerance)
  | rejected
      (hot : HotExplorationRecord before hotObserved)
      (restore : PhysicalRestoreEvidence before hotObserved)

namespace ThermalEpochGateResult

def kind
    {S EstimatorState : Type*}
    {phaseAlignment structuralRichness protectedMeasure : S → ℝ}
    {before hotObserved after : S}
    {scope : ThermalTargetScope EstimatorState}
    {target observed tolerance : ℝ} :
    ThermalEpochGateResult phaseAlignment structuralRichness protectedMeasure
      before hotObserved after scope target observed tolerance → OutcomeKind
  | .committed _ _ => .committed
  | .rejected _ (.exact _) => .restored
  | .rejected _ .unavailable => .quarantined

/-- Only the committed constructor can expose capital, retention, estimator, energy, entropy, and
escape-budget credit.  No property of the speculative hot endpoint is used as growth evidence. -/
theorem certifiedCredit_of_committed
    {S EstimatorState : Type*}
    {phaseAlignment structuralRichness protectedMeasure : S → ℝ}
    {before hotObserved after : S}
    {scope : ThermalTargetScope EstimatorState}
    {target observed tolerance : ℝ}
    (result : ThermalEpochGateResult phaseAlignment structuralRichness protectedMeasure
      before hotObserved after scope target observed tolerance)
    (hcommitted : result.kind = .committed) :
    CapitalLegal (stateCapital phaseAlignment structuralRichness) before after ∧
      CertifiedStep (stateCapital phaseAlignment structuralRichness) before after ∧
      |observed - target| ≤ tolerance ∧
      protectedMeasure before ≤ protectedMeasure after ∧
      (∃ hotAccounting : StateBoundedEnergyReceipt before hotObserved,
        ∃ coldAccounting : StateBoundedEnergyReceipt before after,
          hotAccounting.accounted.ledger.total ≤ hotAccounting.accounted.budget ∧
          coldAccounting.accounted.ledger.total ≤ coldAccounting.accounted.budget) ∧
      (∃ hotEntropy coldEntropy : ℝ, 0 ≤ hotEntropy ∧ 0 ≤ coldEntropy) ∧
      (∃ survival escapeBudget : ℝ,
        1 - survival ≤ escapeBudget) := by
  cases result with
  | committed hot cold =>
      refine ⟨cold.capitalLegal, CertifiedStep.commit cold.capitalLegal,
        cold.estimatorError_le, cold.protectedRetention, ?_, ?_, ?_⟩
      · exact ⟨hot.accounting, cold.accounting,
          hot.accounting.accounted.withinBudget,
          cold.accounting.accounted.withinBudget⟩
      · exact ⟨hot.totalEntropyProduction, cold.totalEntropyProduction,
          hot.totalEntropyProduction_nonnegative,
          cold.totalEntropyProduction_nonnegative⟩
      · exact ⟨cold.survivalProbability, cold.escapeBudget,
          cold.escapeProbability_le⟩
  | rejected hot restore =>
      cases restore <;> simp [kind] at hcommitted

/-- A committed thermal gate can be installed through the canonical Nursery transaction
constructor once the learned-state capital reflects the certified physical endpoint capital.
The commit is derived; it is not a proof field of the thermal verdict. -/
theorem committed_settles_canonical_transaction
    {S EstimatorState Learned Identity Metadata Owner : Type*}
    {phaseAlignment structuralRichness protectedMeasure : S → ℝ}
    {before hotObserved after : S}
    {scope : ThermalTargetScope EstimatorState}
    {target observed tolerance : ℝ}
    (result : ThermalEpochGateResult phaseAlignment structuralRichness protectedMeasure
      before hotObserved after scope target observed tolerance)
    (hcommitted : result.kind = .committed)
    (learnedCapital : Learned → ℝ)
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (learnedAfter : Learned)
    (hreflectBefore :
      learnedCapital base.checkpoint.learnedState =
        stateCapital phaseAlignment structuralRichness before)
    (hreflectAfter :
      learnedCapital learnedAfter =
        stateCapital phaseAlignment structuralRichness after) :
    let outcome := commitOutcome base owner hfree learnedAfter before after
    outcome.kind = .committed ∧
      CertifiedStep (nurseryLearnedCapital learnedCapital)
        base outcome.logicalState := by
  dsimp
  constructor
  · exact commitOutcome_kind base owner hfree learnedAfter before after
  · exact PhysicalNurseryGrowthRefinement.committedOutcome_certifiedStep
      learnedCapital (stateCapital phaseAlignment structuralRichness)
      base owner hfree before after learnedAfter hreflectBefore hreflectAfter
      (certifiedCredit_of_committed result hcommitted).1

theorem rejected_kind_ne_committed
    {S EstimatorState : Type*}
    {phaseAlignment structuralRichness protectedMeasure : S → ℝ}
    {before hotObserved after : S}
    {scope : ThermalTargetScope EstimatorState}
    {target observed tolerance : ℝ}
    (hot : HotExplorationRecord before hotObserved)
    (restore : PhysicalRestoreEvidence before hotObserved) :
    (ThermalEpochGateResult.rejected
      (phaseAlignment := phaseAlignment)
      (structuralRichness := structuralRichness)
      (protectedMeasure := protectedMeasure)
      (after := after) (scope := scope)
      (target := target) (observed := observed) (tolerance := tolerance)
      hot restore).kind ≠ .committed := by
  cases restore <;> simp [kind]

/-- Rejection always gives exact durable logical rollback.  Physical restoration is released only
by an equality-bearing receipt; missing evidence produces quarantine. -/
theorem rejected_settles_transaction
    {S Learned Identity Metadata Owner : Type*}
    (capitalMeasure : Learned → ℝ)
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (before hotObserved : S)
    (restore : PhysicalRestoreEvidence before hotObserved) :
    let outcome := settleAbort base owner hfree before hotObserved restore
    CertifiedStep (nurseryLearnedCapital capitalMeasure) base outcome.logicalState ∧
      (match restore with
      | .exact _ => outcome.kind = .restored ∧ hotObserved = before
      | .unavailable => outcome.kind = .quarantined) := by
  dsimp
  constructor
  · exact settleAbort_certifiedRollback capitalMeasure base owner hfree
      before hotObserved restore
  · cases restore with
    | exact receipt =>
        exact ⟨settleAbort_exact_kind base owner hfree before hotObserved receipt,
          receipt.exactRestore⟩
    | unavailable =>
        exact settleAbort_unavailable_kind base owner hfree before hotObserved

end ThermalEpochGateResult

/-! ## Hostile controls -/

/-- Raw richness growth cannot authorize a transition whose total capital fell. -/
theorem richness_increase_cannot_authorize_capital_drop
    {alignmentBefore alignmentAfter richnessBefore richnessAfter : ℝ}
    (hrichness : richnessBefore ≤ richnessAfter)
    (hcapitalDrop :
      capital alignmentAfter richnessAfter < capital alignmentBefore richnessBefore) :
    richnessBefore ≤ richnessAfter ∧
      ¬ capital alignmentBefore richnessBefore ≤
        capital alignmentAfter richnessAfter :=
  ⟨hrichness, not_le_of_gt hcapitalDrop⟩

/-- A PAS drop is permitted by the discrete gate exactly through the explicit compensation
receipt; neither PAS monotonicity nor raw richness monotonicity is assumed. -/
theorem pas_drop_legal_of_exact_compensation
    {alignmentBefore alignmentAfter richnessBefore richnessAfter : ℝ}
    (hpasDrop : alignmentAfter ≤ alignmentBefore)
    (hcomp : CapitalCompensates alignmentBefore alignmentAfter
      richnessBefore richnessAfter) :
    alignmentAfter ≤ alignmentBefore ∧
      capital alignmentBefore richnessBefore ≤
        capital alignmentAfter richnessAfter :=
  ⟨hpasDrop, capital_mono_of_compensation hcomp⟩

end
end Foundation.Rung0.ThermalEpochCapitalLegality
