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
import Foundation.Meta
import Foundation.Rung0_Substrate.LangevinEstimatorRefinement
import Foundation.Rung0_Substrate.PersistenceQualifiedRichness

namespace Foundation.Rung0.ThermalEpochCapitalLegality

open Foundation.Rung0
open Foundation.Meta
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

/-- Frozen accounting channels shared by every leg of one thermal epoch.  Keeping the channels
outside the receipts prevents each leg from choosing a convenient energy, work, or entropy
observable after seeing its endpoint. -/
structure ThermalEpochChannels (S : Type*) where
  deviceEnergy : S → ℝ
  workCost : S → S → ℝ
  entropyProduction : S → S → ℝ

/-- A declared energy ledger tied to fixed before/after states and the epoch's frozen accounting
channels.  The inequalities remain measured bridge facts; this structure does not identify them
with heat, free energy, or Landauer work. -/
structure StateBoundedEnergyReceipt {S : Type*}
    (channels : ThermalEpochChannels S) (before after : S) where
  accounted : EnergyAccountedStep
  workCost_nonnegative : 0 ≤ channels.workCost before after
  energyChange_le :
    channels.deviceEnergy after - channels.deviceEnergy before ≤ accounted.ledger.total
  workCost_le : channels.workCost before after ≤ accounted.ledger.total

/-- A hot exploratory observation.  There is intentionally no capital-legality or learning-credit
field.  Calibration, energy and total-entropy signs are externally supplied accounting facts. -/
structure HotExplorationRecord {S : Type*}
    (channels : ThermalEpochChannels S) (before observed : S) where
  calibration : ValidCalibration
  accounting : StateBoundedEnergyReceipt channels before observed
  entropyProduction_nonnegative : 0 ≤ channels.entropyProduction before observed

/-- Cold endpoint evidence required before speculative thermal work can be committed. -/
structure ColdReconsolidationReceipt
    {S EstimatorState : Type*}
    (channels : ThermalEpochChannels S)
    (phaseAlignment structuralRichness protectedMeasure : S → ℝ)
    (before hotObserved after : S)
    (scope : ThermalTargetScope EstimatorState)
    (target observed tolerance : ℝ) where
  calibration : ValidCalibration
  estimator : StagedEstimatorReceipt scope target observed
  estimatorWithinTolerance : estimator.budget.total ≤ tolerance
  accounting : StateBoundedEnergyReceipt channels hotObserved after
  entropyProduction_nonnegative : 0 ≤ channels.entropyProduction hotObserved after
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
    {channels : ThermalEpochChannels S}
    {phaseAlignment structuralRichness protectedMeasure : S → ℝ}
    {before hotObserved after : S} {scope : ThermalTargetScope EstimatorState}
    {target observed tolerance : ℝ}
    (receipt : ColdReconsolidationReceipt channels phaseAlignment structuralRichness
      protectedMeasure before hotObserved after scope target observed tolerance) :
    |observed - target| ≤ tolerance :=
  acceptedEstimator_error_le receipt.estimator receipt.estimatorWithinTolerance

theorem ColdReconsolidationReceipt.capitalLegal
    {S EstimatorState : Type*}
    {channels : ThermalEpochChannels S}
    {phaseAlignment structuralRichness protectedMeasure : S → ℝ}
    {before hotObserved after : S} {scope : ThermalTargetScope EstimatorState}
    {target observed tolerance : ℝ}
    (receipt : ColdReconsolidationReceipt channels phaseAlignment structuralRichness
      protectedMeasure before hotObserved after scope target observed tolerance) :
    CapitalLegal (stateCapital phaseAlignment structuralRichness) before after := by
  exact capitalLegal_of_calibratedIntervalMargin
    (stateCapital phaseAlignment structuralRichness) before after
    receipt.calibration receipt.beforeCapitalMeasurement
    receipt.afterCapitalMeasurement receipt.capitalIntervalMargin

/-- The same endpoint is also legal by the independent mechanistic compensation receipt. -/
theorem ColdReconsolidationReceipt.capitalLegal_of_compensation
    {S EstimatorState : Type*}
    {channels : ThermalEpochChannels S}
    {phaseAlignment structuralRichness protectedMeasure : S → ℝ}
    {before hotObserved after : S} {scope : ThermalTargetScope EstimatorState}
    {target observed tolerance : ℝ}
    (receipt : ColdReconsolidationReceipt channels phaseAlignment structuralRichness
      protectedMeasure before hotObserved after scope target observed tolerance) :
    CapitalLegal (stateCapital phaseAlignment structuralRichness) before after := by
  unfold CapitalLegal stateCapital
  exact capital_mono_of_compensation receipt.endpointCompensation

theorem ColdReconsolidationReceipt.escapeProbability_le
    {S EstimatorState : Type*}
    {channels : ThermalEpochChannels S}
    {phaseAlignment structuralRichness protectedMeasure : S → ℝ}
    {before hotObserved after : S} {scope : ThermalTargetScope EstimatorState}
    {target observed tolerance : ℝ}
    (receipt : ColdReconsolidationReceipt channels phaseAlignment structuralRichness
      protectedMeasure before hotObserved after scope target observed tolerance) :
    1 - receipt.survivalProbability ≤ receipt.escapeBudget :=
  receipt.hazard.escapeProbability_le_budget receipt.rateTimeWithinEscapeBudget

/-! ## Fail-closed thermal transaction gate -/

/-- A fixed decoder and two reflected observables connect physical endpoints to the learned state
installed by the canonical Nursery transaction.  The adapter is explicit data; neither
injectivity nor device truth is inferred. -/
structure ThermalLearnedStateAdapter
    (S Learned : Type*)
    (phaseAlignment structuralRichness protectedMeasure : S → ℝ) where
  decode : S → Learned
  learnedCapital : Learned → ℝ
  learnedProtected : Learned → ℝ
  capital_reflects : ∀ state,
    learnedCapital (decode state) =
      stateCapital phaseAlignment structuralRichness state
  protected_reflects : ∀ state,
    learnedProtected (decode state) = protectedMeasure state

/-- Accepted evidence carries a causally chained hot leg `before → hotObserved` and cold leg
`hotObserved → after`.  Rejection carries only the hot leg and canonical physical-restore
evidence.  This is a certificate verdict, not a second transaction outcome. -/
inductive ThermalEpochCertificateVerdict
    {S EstimatorState : Type*}
    (channels : ThermalEpochChannels S)
    (phaseAlignment structuralRichness protectedMeasure : S → ℝ)
    (before hotObserved after : S)
    (scope : ThermalTargetScope EstimatorState)
    (target observed tolerance : ℝ) where
  | accepted
      (hot : HotExplorationRecord channels before hotObserved)
      (cold : ColdReconsolidationReceipt channels phaseAlignment structuralRichness
        protectedMeasure before hotObserved after scope target observed tolerance)
  | rejected
      (hot : HotExplorationRecord channels before hotObserved)
      (restore : PhysicalRestoreEvidence before hotObserved)

namespace ThermalEpochCertificateVerdict

/-- Equality-bound evidence that a verdict is the accepted constructor. -/
structure AcceptedEvidence
    {S EstimatorState : Type*}
    {channels : ThermalEpochChannels S}
    {phaseAlignment structuralRichness protectedMeasure : S → ℝ}
    {before hotObserved after : S}
    {scope : ThermalTargetScope EstimatorState}
    {target observed tolerance : ℝ}
    (result : ThermalEpochCertificateVerdict channels phaseAlignment structuralRichness
      protectedMeasure before hotObserved after scope target observed tolerance) where
  hot : HotExplorationRecord channels before hotObserved
  cold : ColdReconsolidationReceipt channels phaseAlignment structuralRichness
    protectedMeasure before hotObserved after scope target observed tolerance
  result_eq : result = .accepted hot cold

/-- Equality-bound evidence that a verdict is the rejected constructor. -/
structure RejectedEvidence
    {S EstimatorState : Type*}
    {channels : ThermalEpochChannels S}
    {phaseAlignment structuralRichness protectedMeasure : S → ℝ}
    {before hotObserved after : S}
    {scope : ThermalTargetScope EstimatorState}
    {target observed tolerance : ℝ}
    (result : ThermalEpochCertificateVerdict channels phaseAlignment structuralRichness
      protectedMeasure before hotObserved after scope target observed tolerance) where
  hot : HotExplorationRecord channels before hotObserved
  restore : PhysicalRestoreEvidence before hotObserved
  result_eq : result = .rejected hot restore

/-- Total translation from the thermal certificate verdict into the canonical transaction
semantics.  The dependent physical endpoint is `after` for acceptance and `hotObserved` for
rejection. -/
def settleCanonical
    {S EstimatorState Learned Identity Metadata Owner : Type*}
    {channels : ThermalEpochChannels S}
    {phaseAlignment structuralRichness protectedMeasure : S → ℝ}
    {before hotObserved after : S}
    {scope : ThermalTargetScope EstimatorState}
    {target observed tolerance : ℝ}
    (adapter : ThermalLearnedStateAdapter S Learned
      phaseAlignment structuralRichness protectedMeasure)
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (result : ThermalEpochCertificateVerdict channels phaseAlignment structuralRichness
      protectedMeasure before hotObserved after scope target observed tolerance) :
    Σ observedPhysical : S,
      TransactionalGrowthOutcome
        (NurseryTxnState Identity Learned Metadata Owner) S before observedPhysical :=
  match result with
  | .accepted _ _ =>
      ⟨after, commitOutcome base owner hfree (adapter.decode after) before after⟩
  | .rejected _ restore =>
      ⟨hotObserved, settleAbort base owner hfree before hotObserved restore⟩

/-- Only equality-bound accepted evidence exposes capital, retention, estimator, fixed-channel
energy/work, entropy, and constant-hazard credit.  No property of the speculative hot endpoint is
used as learning or capital evidence. -/
theorem certifiedCredit_of_accepted
    {S EstimatorState : Type*}
    {channels : ThermalEpochChannels S}
    {phaseAlignment structuralRichness protectedMeasure : S → ℝ}
    {before hotObserved after : S}
    {scope : ThermalTargetScope EstimatorState}
    {target observed tolerance : ℝ}
    {result : ThermalEpochCertificateVerdict channels phaseAlignment structuralRichness
      protectedMeasure before hotObserved after scope target observed tolerance}
    (evidence : AcceptedEvidence result) :
    CapitalLegal (stateCapital phaseAlignment structuralRichness) before after ∧
      CertifiedStep (stateCapital phaseAlignment structuralRichness) before after ∧
      |observed - target| ≤ tolerance ∧
      protectedMeasure before ≤ protectedMeasure after ∧
      channels.deviceEnergy after - channels.deviceEnergy before ≤
        evidence.hot.accounting.accounted.ledger.total +
          evidence.cold.accounting.accounted.ledger.total ∧
      channels.workCost before hotObserved + channels.workCost hotObserved after ≤
        evidence.hot.accounting.accounted.ledger.total +
          evidence.cold.accounting.accounted.ledger.total ∧
      evidence.hot.accounting.accounted.ledger.total ≤
        evidence.hot.accounting.accounted.budget ∧
      evidence.cold.accounting.accounted.ledger.total ≤
        evidence.cold.accounting.accounted.budget ∧
      0 ≤ channels.entropyProduction before hotObserved ∧
      0 ≤ channels.entropyProduction hotObserved after ∧
      1 - evidence.cold.survivalProbability ≤
        evidence.cold.hazard.rate * evidence.cold.hazard.horizon ∧
      evidence.cold.hazard.rate * evidence.cold.hazard.horizon ≤
        evidence.cold.escapeBudget := by
  refine ⟨evidence.cold.capitalLegal,
    CertifiedStep.commit evidence.cold.capitalLegal,
    evidence.cold.estimatorError_le, evidence.cold.protectedRetention, ?_, ?_,
    evidence.hot.accounting.accounted.withinBudget,
    evidence.cold.accounting.accounted.withinBudget,
    evidence.hot.entropyProduction_nonnegative,
    evidence.cold.entropyProduction_nonnegative,
    evidence.cold.hazard.escapeProbability_le_rate_mul_horizon,
    evidence.cold.rateTimeWithinEscapeBudget⟩
  · have hhot := evidence.hot.accounting.energyChange_le
    have hcold := evidence.cold.accounting.energyChange_le
    linarith
  · exact add_le_add evidence.hot.accounting.workCost_le
      evidence.cold.accounting.workCost_le

/-- An accepted thermal certificate settles through the total canonical translation.  The
installed learned state is exactly the adapter's decoding of `after`, and protected retention is
reflected into the learned state rather than left solely on the physical carrier. -/
theorem accepted_settles_canonical_transaction
    {S EstimatorState Learned Identity Metadata Owner : Type*}
    {channels : ThermalEpochChannels S}
    {phaseAlignment structuralRichness protectedMeasure : S → ℝ}
    {before hotObserved after : S}
    {scope : ThermalTargetScope EstimatorState}
    {target observed tolerance : ℝ}
    {result : ThermalEpochCertificateVerdict channels phaseAlignment structuralRichness
      protectedMeasure before hotObserved after scope target observed tolerance}
    (evidence : AcceptedEvidence result)
    (adapter : ThermalLearnedStateAdapter S Learned
      phaseAlignment structuralRichness protectedMeasure)
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (hbase : base.checkpoint.learnedState = adapter.decode before) :
    let settled := settleCanonical adapter base owner hfree result
    settled.1 = after ∧
      settled.2.kind = .committed ∧
      CertifiedStep (nurseryLearnedCapital adapter.learnedCapital)
        base settled.2.logicalState ∧
      adapter.learnedProtected base.checkpoint.learnedState ≤
        adapter.learnedProtected settled.2.logicalState.checkpoint.learnedState := by
  rw [evidence.result_eq]
  dsimp [settleCanonical]
  refine ⟨rfl, commitOutcome_kind base owner hfree (adapter.decode after) before after,
    ?_, ?_⟩
  · exact PhysicalNurseryGrowthRefinement.committedOutcome_certifiedStep
      adapter.learnedCapital (stateCapital phaseAlignment structuralRichness)
      base owner hfree before after (adapter.decode after)
      (by rw [hbase, adapter.capital_reflects])
      (adapter.capital_reflects after)
      evidence.cold.capitalLegal
  · change adapter.learnedProtected base.checkpoint.learnedState ≤
      adapter.learnedProtected (adapter.decode after)
    rw [hbase, adapter.protected_reflects, adapter.protected_reflects]
    exact evidence.cold.protectedRetention

/-- A rejected verdict is also settled through the same total canonical translation.  Rejection
always rolls the durable logical state back exactly; physical release still requires the indexed
restore equality, otherwise the observation is quarantined. -/
theorem rejected_settles_canonical_transaction
    {S Learned Identity Metadata Owner : Type*}
    {EstimatorState : Type*}
    {channels : ThermalEpochChannels S}
    {phaseAlignment structuralRichness protectedMeasure : S → ℝ}
    {before hotObserved after : S}
    {scope : ThermalTargetScope EstimatorState}
    {target observed tolerance : ℝ}
    {result : ThermalEpochCertificateVerdict channels phaseAlignment structuralRichness
      protectedMeasure before hotObserved after scope target observed tolerance}
    (evidence : RejectedEvidence result)
    (adapter : ThermalLearnedStateAdapter S Learned
      phaseAlignment structuralRichness protectedMeasure)
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    : let settled := settleCanonical adapter base owner hfree result
      settled.1 = hotObserved ∧
      settled.2.logicalState = base ∧
      CertifiedStep (nurseryLearnedCapital adapter.learnedCapital)
        base settled.2.logicalState ∧
      (match evidence.restore with
      | .exact _ => settled.2.kind = .restored ∧ hotObserved = before
      | .unavailable => settled.2.kind = .quarantined) := by
  cases evidence with
  | mk hot restore hresult =>
      subst result
      dsimp [settleCanonical]
      refine ⟨rfl,
        settleAbort_logicalState_eq_base base owner hfree before hotObserved restore,
        settleAbort_certifiedRollback adapter.learnedCapital base owner hfree
          before hotObserved restore, ?_⟩
      cases restore with
      | exact receipt =>
          exact ⟨settleAbort_exact_kind base owner hfree before hotObserved receipt,
            receipt.exactRestore⟩
      | unavailable =>
          exact settleAbort_unavailable_kind base owner hfree before hotObserved

end ThermalEpochCertificateVerdict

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

/-! ## Theorem-graph registration -/

def node_accepted_settles_canonical_transaction : NodeMeta :=
  { decl := ``ThermalEpochCertificateVerdict.accepted_settles_canonical_transaction
    rung := 0
    kind := .proven
    root := .controller
    title := "ACCEPTED THERMAL EPOCH SETTLES CANONICAL NURSERY: a fully supplied accepted certificate and decoder produce a canonical commit with protected retention; no device-conformance, mixing, or Kramers theorem"
    paper := "ThermalEpochCapitalLegality.lean; CalibratedDeviceLearningBridge.lean" }

end
end Foundation.Rung0.ThermalEpochCapitalLegality
