/-
# Calibrated device-to-Nursery bridge

This module is the measurement-facing underside of the physical Nursery theorem.  It does not
claim that any particular device satisfies a bound.  Instead it turns independently established
calibration, actuation, observation, metering, and restoration bounds into the exact canonical
leaf receipts consumed by `PhysicalNurseryGrowthRefinement`.

The calibration header has a decidable rational gate.  Expired or over-drift calibration fails
closed into quarantine.  Exact physical restoration requires both decoded equality and an
injective decoder; decoded equality alone is never promoted to device equality.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.PhysicalNurseryGrowthRefinement

namespace Foundation.Rung0.PhysicalNurseryDeviceBridge

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.CertifiedCoherenceGrowth
open Foundation.Rung0.PhysicalNursery
open Foundation.Rung0.TransactionalGrowthSemantics

/-! ## Executable calibration validity -/

/-- Frozen, machine-checkable calibration metadata.  Time and drift quantities are rational so
the acceptance test is executable rather than a classical decision over arbitrary real data. -/
structure CalibrationHeader where
  calibratedAt : ℕ
  observedAt : ℕ
  expiresAt : ℕ
  sentinelDrift : ℚ
  driftLimit : ℚ
  deriving DecidableEq, Repr

def CalibrationHeader.Valid (header : CalibrationHeader) : Prop :=
  header.calibratedAt ≤ header.observedAt ∧
    header.observedAt ≤ header.expiresAt ∧
    0 ≤ header.sentinelDrift ∧
    header.sentinelDrift ≤ header.driftLimit

instance (header : CalibrationHeader) : Decidable header.Valid := by
  unfold CalibrationHeader.Valid
  infer_instance

/-- Boolean admission bit stored beside an experimental receipt. -/
def CalibrationHeader.accepts (header : CalibrationHeader) : Bool :=
  decide header.Valid

theorem CalibrationHeader.accepts_eq_true_iff (header : CalibrationHeader) :
    header.accepts = true ↔ header.Valid := by
  simp [CalibrationHeader.accepts]

theorem CalibrationHeader.accepts_eq_false_iff (header : CalibrationHeader) :
    header.accepts = false ↔ ¬ header.Valid := by
  simp [CalibrationHeader.accepts]

/-- Evidence that the frozen rational admission test passed.  This proves freshness and sentinel
containment only; it does not manufacture the scientific accuracy of any channel bound. -/
structure ValidCalibration where
  header : CalibrationHeader
  accepted : header.accepts = true

theorem ValidCalibration.time_and_drift (calibration : ValidCalibration) :
    calibration.header.calibratedAt ≤ calibration.header.observedAt ∧
      calibration.header.observedAt ≤ calibration.header.expiresAt ∧
      0 ≤ calibration.header.sentinelDrift ∧
      calibration.header.sentinelDrift ≤ calibration.header.driftLimit := by
  exact (CalibrationHeader.accepts_eq_true_iff calibration.header).mp calibration.accepted

/-! ## Logical checkpoint synchronization -/

/-- Synchronize only the logical learned-state field to a freshly decoded device observation.
Identity, causal metadata, ownership, and transaction version remain untouched.  Requiring a
`ValidCalibration` makes stale decoding unavailable through this constructor; correctness of the
decoder itself remains a separate channel obligation. -/
def synchronizeCheckpointFromDevice
    {DynamicState LearnedState DeviceState Candidate Identity Metadata Owner : Type*}
    (_calibration : ValidCalibration)
    (bridge : PhysicalLearningBridge DynamicState LearnedState DeviceState Candidate)
    (device : DeviceState)
    (base : NurseryTxnState Identity LearnedState Metadata Owner) :
    NurseryTxnState Identity LearnedState Metadata Owner :=
  { checkpoint :=
      { base.checkpoint with learnedState := bridge.learnedState device }
    version := base.version }

theorem synchronizeCheckpointFromDevice_learnedState
    {DynamicState LearnedState DeviceState Candidate Identity Metadata Owner : Type*}
    (calibration : ValidCalibration)
    (bridge : PhysicalLearningBridge DynamicState LearnedState DeviceState Candidate)
    (device : DeviceState)
    (base : NurseryTxnState Identity LearnedState Metadata Owner) :
    (synchronizeCheckpointFromDevice calibration bridge device base).checkpoint.learnedState =
      bridge.learnedState device := rfl

theorem synchronizeCheckpointFromDevice_preserves_durable_control
    {DynamicState LearnedState DeviceState Candidate Identity Metadata Owner : Type*}
    (calibration : ValidCalibration)
    (bridge : PhysicalLearningBridge DynamicState LearnedState DeviceState Candidate)
    (device : DeviceState)
    (base : NurseryTxnState Identity LearnedState Metadata Owner) :
    (synchronizeCheckpointFromDevice calibration bridge device base).checkpoint.immutableIdentity =
        base.checkpoint.immutableIdentity ∧
      (synchronizeCheckpointFromDevice calibration bridge device base).checkpoint.causalMetadata =
        base.checkpoint.causalMetadata ∧
      (synchronizeCheckpointFromDevice calibration bridge device base).checkpoint.consequenceOwner =
        base.checkpoint.consequenceOwner ∧
      (synchronizeCheckpointFromDevice calibration bridge device base).version = base.version := by
  exact ⟨rfl, rfl, rfl, rfl⟩

/-! ## Calibrated scalar channels -/

/-- A raw scalar channel is split into sensor error and calibration-drift error.  The two bounds
are primitive experimental facts; their sum is derived here. -/
structure CalibratedScalarMeasurement
    (calibration : ValidCalibration) (actual : ℝ) where
  raw : ℝ
  calibrated : ℝ
  sensorError : ℝ
  driftError : ℝ
  sensorError_nonnegative : 0 ≤ sensorError
  driftError_nonnegative : 0 ≤ driftError
  raw_to_calibrated : |raw - calibrated| ≤ sensorError
  calibrated_to_actual : |calibrated - actual| ≤ driftError

def CalibratedScalarMeasurement.totalError
    {calibration : ValidCalibration} {actual : ℝ}
    (measurement : CalibratedScalarMeasurement calibration actual) : ℝ :=
  measurement.sensorError + measurement.driftError

theorem CalibratedScalarMeasurement.totalError_nonnegative
    {calibration : ValidCalibration} {actual : ℝ}
    (measurement : CalibratedScalarMeasurement calibration actual) :
    0 ≤ measurement.totalError := by
  exact add_nonneg measurement.sensorError_nonnegative measurement.driftError_nonnegative

theorem CalibratedScalarMeasurement.abs_raw_sub_actual_le
    {calibration : ValidCalibration} {actual : ℝ}
    (measurement : CalibratedScalarMeasurement calibration actual) :
    |measurement.raw - actual| ≤ measurement.totalError := by
  have hdecomp : measurement.raw - actual =
      (measurement.raw - measurement.calibrated) +
        (measurement.calibrated - actual) := by ring
  rw [hdecomp]
  exact (abs_add_le _ _).trans
    (add_le_add measurement.raw_to_calibrated measurement.calibrated_to_actual)

theorem CalibratedScalarMeasurement.actual_le_raw_add_totalError
    {calibration : ValidCalibration} {actual : ℝ}
    (measurement : CalibratedScalarMeasurement calibration actual) :
    actual ≤ measurement.raw + measurement.totalError := by
  have h := (abs_le.mp measurement.abs_raw_sub_actual_le).1
  linarith

theorem CalibratedScalarMeasurement.raw_sub_totalError_le_actual
    {calibration : ValidCalibration} {actual : ℝ}
    (measurement : CalibratedScalarMeasurement calibration actual) :
    measurement.raw - measurement.totalError ≤ actual := by
  have h := (abs_le.mp measurement.abs_raw_sub_actual_le).2
  linarith

/-- Two calibrated endpoint enclosures certify physical capital legality when their conservative
intervals are ordered.  No rank, PAS, energy, or device law is inferred by this theorem. -/
theorem capitalLegal_of_calibratedIntervalMargin
    {DeviceState : Type*}
    (capital : DeviceState → ℝ) (before after : DeviceState)
    (calibration : ValidCalibration)
    (beforeMeasurement : CalibratedScalarMeasurement calibration (capital before))
    (afterMeasurement : CalibratedScalarMeasurement calibration (capital after))
    (hmargin :
      beforeMeasurement.raw + beforeMeasurement.totalError ≤
        afterMeasurement.raw - afterMeasurement.totalError) :
    CapitalLegal capital before after := by
  unfold CapitalLegal
  exact beforeMeasurement.actual_le_raw_add_totalError.trans
    (hmargin.trans afterMeasurement.raw_sub_totalError_le_actual)

/-- A calibrated residual channel preserves its ideal sign when the total enclosure radius stays
strictly inside the supplied ideal residual margin. -/
theorem residualSign_preserved_of_calibratedMeasurement
    {calibration : ValidCalibration} {idealResidual : ℝ}
    (measurement : CalibratedScalarMeasurement calibration idealResidual)
    (hmargin : measurement.totalError < |idealResidual|) :
    (0 < idealResidual → 0 < measurement.raw) ∧
      (idealResidual < 0 → measurement.raw < 0) := by
  exact PhysicalNursery.physicalResidualSign_preserved
    measurement.abs_raw_sub_actual_le hmargin

/-! ## Delivered-write closure -/

/-- Separates commanded/delivered control error from decoder error at the post-write state. -/
structure DeliveredWriteCalibration
    {DynamicState LearnedState DeviceState Candidate : Type*}
    [PseudoMetricSpace LearnedState]
    (calibration : ValidCalibration)
    (bridge : PhysicalLearningBridge DynamicState LearnedState DeviceState Candidate)
    (request : Candidate) (before : DeviceState) (idealAfter : LearnedState) where
  deliveredState : LearnedState
  controlError : ℝ
  decodeError : ℝ
  controlError_nonnegative : 0 ≤ controlError
  decodeError_nonnegative : 0 ≤ decodeError
  delivered_to_ideal : dist deliveredState idealAfter ≤ controlError
  decoded_to_delivered :
    dist (bridge.learnedState (bridge.execute request before)) deliveredState ≤ decodeError

def DeliveredWriteCalibration.totalError
    {DynamicState LearnedState DeviceState Candidate : Type*}
    [PseudoMetricSpace LearnedState]
    {calibration : ValidCalibration}
    {bridge : PhysicalLearningBridge DynamicState LearnedState DeviceState Candidate}
    {request : Candidate} {before : DeviceState} {idealAfter : LearnedState}
    (receipt : DeliveredWriteCalibration calibration bridge request before idealAfter) : ℝ :=
  receipt.decodeError + receipt.controlError

/-- Calibration plus delivered-control closure constructs the canonical physical-update receipt. -/
def DeliveredWriteCalibration.toUpdateRefinementReceipt
    {DynamicState LearnedState DeviceState Candidate : Type*}
    [PseudoMetricSpace LearnedState]
    {calibration : ValidCalibration}
    {bridge : PhysicalLearningBridge DynamicState LearnedState DeviceState Candidate}
    {request : Candidate} {before : DeviceState} {idealAfter : LearnedState}
    (receipt : DeliveredWriteCalibration calibration bridge request before idealAfter) :
    UpdateRefinementReceipt bridge request before idealAfter where
  writeError := receipt.totalError
  writeError_nonnegative :=
    add_nonneg receipt.decodeError_nonnegative receipt.controlError_nonnegative
  learnedStateError := by
    calc
      dist (bridge.learnedState (bridge.execute request before)) idealAfter ≤
          dist (bridge.learnedState (bridge.execute request before)) receipt.deliveredState +
            dist receipt.deliveredState idealAfter := dist_triangle _ _ _
      _ ≤ receipt.decodeError + receipt.controlError :=
        add_le_add receipt.decoded_to_delivered receipt.delivered_to_ideal

/-! ## Calibrated candidate-score channels -/

/-- Splits physical score error into measurement and model-calibration contributions. -/
structure CalibratedScoreChannel
    {Candidate : Type*}
    (calibration : ValidCalibration)
    (idealScore measuredScore : Candidate → ℝ) where
  calibratedScore : Candidate → ℝ
  sensorError : ℝ
  modelError : ℝ
  sensorError_nonnegative : 0 ≤ sensorError
  modelError_nonnegative : 0 ≤ modelError
  measured_to_calibrated : ∀ candidate,
    |measuredScore candidate - calibratedScore candidate| ≤ sensorError
  calibrated_to_ideal : ∀ candidate,
    |calibratedScore candidate - idealScore candidate| ≤ modelError

def CalibratedScoreChannel.totalError
    {Candidate : Type*} {calibration : ValidCalibration}
    {idealScore measuredScore : Candidate → ℝ}
    (receipt : CalibratedScoreChannel calibration idealScore measuredScore) : ℝ :=
  receipt.sensorError + receipt.modelError

/-- The decomposed channel bounds compile to the exact R28 uniform perturbation premise. -/
theorem CalibratedScoreChannel.toUniformScorePerturbation
    {Candidate : Type*} {calibration : ValidCalibration}
    {idealScore measuredScore : Candidate → ℝ}
    (receipt : CalibratedScoreChannel calibration idealScore measuredScore) :
    UniformScorePerturbation idealScore measuredScore receipt.totalError := by
  intro candidate
  have hdecomp : measuredScore candidate - idealScore candidate =
      (measuredScore candidate - receipt.calibratedScore candidate) +
        (receipt.calibratedScore candidate - idealScore candidate) := by ring
  rw [hdecomp]
  exact (abs_add_le _ _).trans
    (add_le_add (receipt.measured_to_calibrated candidate)
      (receipt.calibrated_to_ideal candidate))

/-! ## Conservative energy metering -/

/-- Componentwise upper bounds at one frozen accounting boundary. -/
structure MeteredEnergyBounds (calibration : ValidCalibration) where
  actual : LearningEnergyLedger
  conservative : LearningEnergyLedger
  actuation_le : actual.actuation ≤ conservative.actuation
  sensing_le : actual.sensing ≤ conservative.sensing
  computation_le : actual.computation ≤ conservative.computation
  storage_le : actual.storage ≤ conservative.storage
  dissipation_le : actual.dissipation ≤ conservative.dissipation
  calibration_le : actual.calibration ≤ conservative.calibration
  rollback_le : actual.rollback ≤ conservative.rollback
  recovery_le : actual.recovery ≤ conservative.recovery

theorem MeteredEnergyBounds.actualTotal_le_conservativeTotal
    {calibration : ValidCalibration} (receipt : MeteredEnergyBounds calibration) :
    receipt.actual.total ≤ receipt.conservative.total := by
  unfold LearningEnergyLedger.total
  linarith [receipt.actuation_le, receipt.sensing_le, receipt.computation_le,
    receipt.storage_le, receipt.dissipation_le, receipt.calibration_le,
    receipt.rollback_le, receipt.recovery_le]

/-- Conservative metering plus a wall-boundary budget constructs the canonical energy step. -/
def MeteredEnergyBounds.toEnergyAccountedStep
    {calibration : ValidCalibration} (receipt : MeteredEnergyBounds calibration)
    (budget : ℝ) (hbudget_nonnegative : 0 ≤ budget)
    (hwithin : receipt.conservative.total ≤ budget) : EnergyAccountedStep where
  ledger := receipt.conservative
  budget := budget
  budget_nonnegative := hbudget_nonnegative
  withinBudget := hwithin

theorem MeteredEnergyBounds.actualTotal_le_budget
    {calibration : ValidCalibration} (receipt : MeteredEnergyBounds calibration)
    (budget : ℝ) (hwithin : receipt.conservative.total ≤ budget) :
    receipt.actual.total ≤ budget :=
  receipt.actualTotal_le_conservativeTotal.trans hwithin

/-! ## Restoration and fail-closed calibration -/

/-- Semantic restore evidence at the decoded learned-state boundary. -/
structure DecodedRestoreReceipt
    {DynamicState LearnedState DeviceState Candidate : Type*}
    (calibration : ValidCalibration)
    (bridge : PhysicalLearningBridge DynamicState LearnedState DeviceState Candidate)
    (before observed : DeviceState) : Prop where
  decodedRestore : bridge.learnedState observed = bridge.learnedState before

/-- Decoded equality becomes physical equality only when the decoder is injective. -/
def DecodedRestoreReceipt.toExactPhysicalRestoreReceipt
    {DynamicState LearnedState DeviceState Candidate : Type*}
    {calibration : ValidCalibration}
    {bridge : PhysicalLearningBridge DynamicState LearnedState DeviceState Candidate}
    {before observed : DeviceState}
    (receipt : DecodedRestoreReceipt calibration bridge before observed)
    (hinjective : Function.Injective bridge.learnedState) :
    ExactPhysicalRestoreReceipt before observed where
  exactRestore := hinjective receipt.decodedRestore

def DecodedRestoreReceipt.toPhysicalRestoreEvidence
    {DynamicState LearnedState DeviceState Candidate : Type*}
    {calibration : ValidCalibration}
    {bridge : PhysicalLearningBridge DynamicState LearnedState DeviceState Candidate}
    {before observed : DeviceState}
    (receipt : DecodedRestoreReceipt calibration bridge before observed)
    (hinjective : Function.Injective bridge.learnedState) :
    PhysicalRestoreEvidence before observed :=
  .exact (receipt.toExactPhysicalRestoreReceipt hinjective)

/-- Calibration guards physical abort settlement.  An invalid header discards even nominal restore
evidence and routes the observation to the canonical quarantine branch. -/
def settleAbortWithCalibration
    {Identity Learned Metadata Owner Physical : Type*}
    (header : CalibrationHeader)
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (physicalBefore physicalObserved : Physical)
    (evidence : PhysicalRestoreEvidence physicalBefore physicalObserved) :
    TransactionalGrowthOutcome
      (NurseryTxnState Identity Learned Metadata Owner) Physical
      physicalBefore physicalObserved :=
  if header.accepts then
    settleAbort base owner hfree physicalBefore physicalObserved evidence
  else
    settleAbort base owner hfree physicalBefore physicalObserved (.unavailable)

theorem settleAbortWithCalibration_logicalState_eq_base
    {Identity Learned Metadata Owner Physical : Type*}
    (header : CalibrationHeader)
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (physicalBefore physicalObserved : Physical)
    (evidence : PhysicalRestoreEvidence physicalBefore physicalObserved) :
    (settleAbortWithCalibration header base owner hfree
      physicalBefore physicalObserved evidence).logicalState = base := by
  unfold settleAbortWithCalibration
  split <;>
    exact settleAbort_logicalState_eq_base
      base owner hfree physicalBefore physicalObserved _

/-- Expired or over-drift calibration cannot release a physical state as restored. -/
theorem settleAbortWithCalibration_invalid_kind
    {Identity Learned Metadata Owner Physical : Type*}
    (header : CalibrationHeader)
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (physicalBefore physicalObserved : Physical)
    (evidence : PhysicalRestoreEvidence physicalBefore physicalObserved)
    (hinvalid : header.accepts = false) :
    (settleAbortWithCalibration header base owner hfree
      physicalBefore physicalObserved evidence).kind = OutcomeKind.quarantined := by
  simp [settleAbortWithCalibration, hinvalid, settleAbort_unavailable_kind]

/-- A valid header preserves an independently established exact-restore disposition. -/
theorem settleAbortWithCalibration_exact_kind
    {Identity Learned Metadata Owner Physical : Type*}
    (calibration : ValidCalibration)
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (physicalBefore physicalObserved : Physical)
    (receipt : ExactPhysicalRestoreReceipt physicalBefore physicalObserved) :
    (settleAbortWithCalibration calibration.header base owner hfree
      physicalBefore physicalObserved (.exact receipt)).kind = OutcomeKind.restored := by
  simp [settleAbortWithCalibration, calibration.accepted, settleAbort_exact_kind]

/-! ## Canonical leaf-receipt closure -/

/-- The load-bearing bridge theorem.  Valid calibration plus decomposed physical channel receipts
constructs the canonical write receipt, R28 score perturbation, residual-sign guarantee,
conservative energy step, and robust physical-capital legality used by the Nursery gate.  The
scientific truth of the primitive enclosures remains an experimental obligation. -/
theorem calibratedDeviceBridge_closesCanonicalLeaves
    {DynamicState LearnedState DeviceState Candidate : Type*}
    [PseudoMetricSpace LearnedState]
    (calibration : ValidCalibration)
    (bridge : PhysicalLearningBridge DynamicState LearnedState DeviceState Candidate)
    (request : Candidate) (before : DeviceState) (idealAfter : LearnedState)
    (write : DeliveredWriteCalibration calibration bridge request before idealAfter)
    (idealScore measuredScore : Candidate → ℝ)
    (score : CalibratedScoreChannel calibration idealScore measuredScore)
    (idealResidual : ℝ)
    (residual : CalibratedScalarMeasurement calibration idealResidual)
    (hresidualMargin : residual.totalError < |idealResidual|)
    (meter : MeteredEnergyBounds calibration)
    (budget : ℝ) (hbudget_nonnegative : 0 ≤ budget)
    (hbudget : meter.conservative.total ≤ budget)
    (capital : DeviceState → ℝ) (after : DeviceState)
    (beforeCapital : CalibratedScalarMeasurement calibration (capital before))
    (afterCapital : CalibratedScalarMeasurement calibration (capital after))
    (hcapitalMargin :
      beforeCapital.raw + beforeCapital.totalError ≤
        afterCapital.raw - afterCapital.totalError) :
    let update := write.toUpdateRefinementReceipt
    let energy := meter.toEnergyAccountedStep budget hbudget_nonnegative hbudget
    update.writeError = write.totalError ∧
      UniformScorePerturbation idealScore measuredScore score.totalError ∧
      ((0 < idealResidual → 0 < residual.raw) ∧
        (idealResidual < 0 → residual.raw < 0)) ∧
      meter.actual.total ≤ energy.budget ∧
      CapitalLegal capital before after := by
  dsimp only
  exact ⟨rfl, score.toUniformScorePerturbation,
    residualSign_preserved_of_calibratedMeasurement residual hresidualMargin,
    meter.actualTotal_le_budget budget hbudget,
    capitalLegal_of_calibratedIntervalMargin capital before after calibration
      beforeCapital afterCapital hcapitalMargin⟩

/-! ## Bounded theorem-graph surface -/

def node_calibratedDeviceBridge_closesCanonicalLeaves : NodeMeta :=
  { decl := ``calibratedDeviceBridge_closesCanonicalLeaves
    rung := 0
    kind := .proven
    root := .controller
    imports := ["receipt: PhysicalNurseryDeviceBridge.ValidCalibration", "receipt: PhysicalNurseryDeviceBridge.DeliveredWriteCalibration", "receipt: PhysicalNurseryDeviceBridge.CalibratedScoreChannel", "receipt: PhysicalNurseryDeviceBridge.CalibratedScalarMeasurement"]
    title := "CALIBRATED DEVICE BRIDGE: a fresh rational calibration gate plus decomposed write, score, residual, energy, and capital enclosures compile to the canonical Physical Nursery leaf receipts; invalid calibration quarantines, and empirical conformance remains external"
    paper := "CalibratedDeviceLearningBridge.lean; EXPERIMENTAL_HARDWARE_BRIDGE_2026-08-19; SKYRMION_NATIVE_SUBSTRATE_V2" }

end Foundation.Rung0.PhysicalNurseryDeviceBridge
