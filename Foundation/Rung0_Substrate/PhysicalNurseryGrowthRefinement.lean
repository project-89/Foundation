import Foundation.Meta
import Foundation.Rung0_Substrate.NurseryGrowthCertificate
import Foundation.Rung0_Substrate.ProtectedSubspaceGrowth
import Foundation.Rung0_Substrate.ApproximateProtectedRetention
import Foundation.Rung0_Substrate.MarginStablePhysicalSelection
import Foundation.Rung0_Substrate.BoundedPhysicalUpdateRefinement
import Foundation.Rung0_Substrate.EnergyAccountedLearningStep
import Foundation.Rung0_Substrate.TransactionalGrowthSemantics

/-
# Conditional physical Nursery growth refinement

This module is a composition layer over the seven preceding Physical Nursery modules. It adds no
parallel score, update, retention, protected-rank, energy, or transaction receipt vocabulary. Its
only new data type is a primitive certificate-gate verdict: acceptance stores every green-light
proof as canonical leaf receipts or primitive premises, while rejection stores only canonical
restore evidence and does not require any failed check.

Every result is conditional on the stated mathematical receipts. Nothing here proves that a
particular material device realizes the bridge, that a checker can produce truthful receipts, that
phase alignment and structural richness exhaust physical coherence, that the energy ledger is
heat, entropy, free energy, or Landauer work, or that finite-horizon bounds imply infinite-horizon
learning or convergence. Exact restoration is concluded only from an equality-bearing receipt;
otherwise the physical branch is quarantined. The exact recursive stream is a finite supplied
novel-prefix construction, not an unbounded-capacity claim.
-/

namespace Foundation.Rung0.PhysicalNurseryGrowthRefinement

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.CertifiedCoherenceGrowth
open Foundation.Rung0.PhysicalNursery
open Foundation.Rung0.ProtectedSubspaceGrowth
open Foundation.Rung0.TransactionalGrowthSemantics

/-! ## Heterogeneous one-step bridge and certificate gate -/

section HeterogeneousSingleStep

theorem committedOutcome_certifiedStep
    {Learned DeviceState Identity Metadata Owner : Type*}
    (learnedCapital : Learned → ℝ) (physicalCapital : DeviceState → ℝ)
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (physicalBefore physicalAfter : DeviceState) (learnedAfter : Learned)
    (hreflectBefore :
      learnedCapital base.checkpoint.learnedState = physicalCapital physicalBefore)
    (hreflectAfter : learnedCapital learnedAfter = physicalCapital physicalAfter)
    (hlegal : CapitalLegal physicalCapital physicalBefore physicalAfter) :
    CertifiedStep
      (nurseryLearnedCapital learnedCapital) base
      (TransactionalGrowthSemantics.commitOutcome base owner hfree learnedAfter
        physicalBefore physicalAfter).logicalState := by
  apply CertifiedStep.commit
  unfold CapitalLegal nurseryLearnedCapital
  change learnedCapital base.checkpoint.learnedState ≤ learnedCapital learnedAfter
  rw [hreflectBefore, hreflectAfter]
  exact hlegal

variable {n : ℕ}
  {DynamicState Candidate V DeviceState Identity Metadata Owner : Type*}
  [NormedAddCommGroup V] [InnerProductSpace ℝ V] [FiniteDimensional ℝ V]

/-- Primitive certificate-gate verdict.  Every proof needed to authorize a commit lives in the
accepted constructor.  Consequently, a rejected verdict can be formed and settled without
supplying any failed check.  The constructors store only canonical leaf receipts and primitive
premises, never a capstone conclusion. -/
inductive PhysicalNurseryCertificateVerdict
    (learningRequest : PhysicalNursery.LearningRequest (Fin n) V)
    (bridge : PhysicalNursery.PhysicalLearningBridge
      DynamicState V DeviceState Candidate)
    (select : (Candidate → ℝ) → Candidate)
    (base : NurseryTxnState Identity V Metadata Owner)
    (physicalBefore : DeviceState)
    (idealNative idealPath physicalPath : Candidate → ℝ)
    (nativeWinner pathWinner : Candidate) (nativeError pathError : ℝ)
    (idealResidual physicalResidual residualErrorBound : ℝ)
    (stateProtected : DeviceState → Submodule ℝ V)
    (richnessBase richnessBeta : ℝ)
    (deviceEnergy : DeviceState → ℝ) (learnedCapital : V → ℝ)
    (observedBefore observedAfter : Fin n → ℝ)
    (observationErrorBefore observationErrorAfter : Fin n → ℝ)
    (observedTargetError targetObservationError : ℝ) : Type _ where
  | accepted
      (hselect : ∀ score, IsTopOne score (select score))
      (hlearnedBefore :
        bridge.learnedState physicalBefore = base.checkpoint.learnedState)
      (hnativeMargin : HasWinnerMargin idealNative nativeWinner nativeError)
      (hnativeError : UniformScorePerturbation
        idealNative (bridge.score physicalBefore) nativeError)
      (hpathMargin : HasWinnerMargin idealPath pathWinner pathError)
      (hpathError : UniformScorePerturbation idealPath physicalPath pathError)
      (hresidualChannel : |physicalResidual - idealResidual| ≤ residualErrorBound)
      (hresidualMargin : residualErrorBound < |idealResidual|)
      (refinement : PhysicalNursery.UpdateRefinementReceipt bridge
        (select (bridge.score physicalBefore)) physicalBefore
        (learningRequest.idealAfter base.checkpoint.learnedState))
      (hnovel : learningRequest.newCue ∉
        ProtectedSubspaceGrowth.protectedSpan learningRequest.cue)
      (rankBridge : ProtectedSubspaceGrowth.ProtectedRankRichnessBridge
        DeviceState stateProtected bridge.structuralRichness richnessBase richnessBeta)
      (hprotectedBefore : stateProtected physicalBefore =
        ProtectedSubspaceGrowth.protectedSpan learningRequest.cue)
      (hprotectedAfter :
        stateProtected
            (bridge.execute (select (bridge.score physicalBefore)) physicalBefore) =
          ProtectedSubspaceGrowth.protectedSpan
            (ProtectedSubspaceGrowth.extendedProtectedCue
              learningRequest.cue learningRequest.newCue))
      (halignmentBefore : 0 ≤ bridge.phaseAlignment physicalBefore)
      (halignment : bridge.phaseAlignment physicalBefore ≤
        bridge.phaseAlignment
          (bridge.execute (select (bridge.score physicalBefore)) physicalBefore))
      (hrichnessBase : 0 ≤ richnessBase)
      (hrichnessBeta : 0 ≤ richnessBeta)
      (accounted : PhysicalNursery.EnergyAccountedStep)
      (energyBound :
        deviceEnergy
            (bridge.execute (select (bridge.score physicalBefore)) physicalBefore) -
            deviceEnergy physicalBefore ≤ accounted.ledger.total)
      (workBound :
        bridge.workCost (select (bridge.score physicalBefore)) physicalBefore ≤
          accounted.ledger.total)
      (hreflectBefore : learnedCapital base.checkpoint.learnedState =
        stateCapital bridge.phaseAlignment bridge.structuralRichness physicalBefore)
      (hreflectAfter :
        learnedCapital
            (bridge.learnedState
              (bridge.execute (select (bridge.score physicalBefore)) physicalBefore)) =
          stateCapital bridge.phaseAlignment bridge.structuralRichness
            (bridge.execute (select (bridge.score physicalBefore)) physicalBefore))
      (hobserveBefore : ∀ address,
        |observedBefore address -
          priorReadout base.checkpoint.learnedState (learningRequest.cue address)| ≤
            observationErrorBefore address)
      (hobserveAfter : ∀ address,
        |observedAfter address -
          priorReadout
            (bridge.learnedState
              (bridge.execute (select (bridge.score physicalBefore)) physicalBefore))
            (learningRequest.cue address)| ≤ observationErrorAfter address)
      (hobserveTarget :
        |observedTargetError -
          addressedTargetError learningRequest.target
            (bridge.learnedState
              (bridge.execute (select (bridge.score physicalBefore)) physicalBefore))
            learningRequest.newCue| ≤ targetObservationError)
      (strictTargetMargin :
        refinement.writeError * ‖learningRequest.newCue‖ <
          (1 - learningRequest.lambda /
            (‖protectedInnovation learningRequest.cue learningRequest.newCue‖ ^ 2 +
              learningRequest.lambda)) *
            |addressedTargetError learningRequest.target
              base.checkpoint.learnedState learningRequest.newCue|)
  | rejected
      (restore : TransactionalGrowthSemantics.PhysicalRestoreEvidence
        physicalBefore
        (bridge.execute (select (bridge.score physicalBefore)) physicalBefore))

theorem heterogeneousSingleStep
    (learningRequest : PhysicalNursery.LearningRequest (Fin n) V)
    (bridge : PhysicalNursery.PhysicalLearningBridge
      DynamicState V DeviceState Candidate)
    (select : (Candidate → ℝ) → Candidate)
    (hselect : ∀ score, IsTopOne score (select score))
    (base : NurseryTxnState Identity V Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (physicalBefore : DeviceState)
    (hlearnedBefore :
      bridge.learnedState physicalBefore = base.checkpoint.learnedState)
    (idealNative idealPath physicalPath : Candidate → ℝ)
    (nativeWinner pathWinner : Candidate) (nativeError pathError : ℝ)
    (hnativeMargin : HasWinnerMargin idealNative nativeWinner nativeError)
    (hnativeError : UniformScorePerturbation
      idealNative (bridge.score physicalBefore) nativeError)
    (hpathMargin : HasWinnerMargin idealPath pathWinner pathError)
    (hpathError : UniformScorePerturbation idealPath physicalPath pathError)
    (idealResidual physicalResidual residualErrorBound : ℝ)
    (hresidualChannel : |physicalResidual - idealResidual| ≤ residualErrorBound)
    (hresidualMargin : residualErrorBound < |idealResidual|)
    (refinement : PhysicalNursery.UpdateRefinementReceipt bridge
      (select (bridge.score physicalBefore)) physicalBefore
      (learningRequest.idealAfter base.checkpoint.learnedState))
    (hnovel : learningRequest.newCue ∉
      ProtectedSubspaceGrowth.protectedSpan learningRequest.cue)
    (stateProtected : DeviceState → Submodule ℝ V)
    (richnessBase richnessBeta : ℝ)
    (rankBridge : ProtectedSubspaceGrowth.ProtectedRankRichnessBridge
      DeviceState stateProtected bridge.structuralRichness richnessBase richnessBeta)
    (hprotectedBefore : stateProtected physicalBefore =
      ProtectedSubspaceGrowth.protectedSpan learningRequest.cue)
    (hprotectedAfter :
      stateProtected
          (bridge.execute (select (bridge.score physicalBefore)) physicalBefore) =
        ProtectedSubspaceGrowth.protectedSpan
          (ProtectedSubspaceGrowth.extendedProtectedCue
            learningRequest.cue learningRequest.newCue))
    (halignmentBefore : 0 ≤ bridge.phaseAlignment physicalBefore)
    (halignment : bridge.phaseAlignment physicalBefore ≤
      bridge.phaseAlignment
        (bridge.execute (select (bridge.score physicalBefore)) physicalBefore))
    (hrichnessBase : 0 ≤ richnessBase) (hrichnessBeta : 0 ≤ richnessBeta)
    (deviceEnergy : DeviceState → ℝ)
    (accounted : PhysicalNursery.EnergyAccountedStep)
    (henergyLedger :
      deviceEnergy
          (bridge.execute (select (bridge.score physicalBefore)) physicalBefore) -
          deviceEnergy physicalBefore ≤ accounted.ledger.total)
    (hworkLedger :
      bridge.workCost (select (bridge.score physicalBefore)) physicalBefore ≤
        accounted.ledger.total)
    (learnedCapital : V → ℝ)
    (hreflectBefore : learnedCapital base.checkpoint.learnedState =
      stateCapital bridge.phaseAlignment bridge.structuralRichness physicalBefore)
    (hreflectAfter :
      learnedCapital
          (bridge.learnedState
            (bridge.execute (select (bridge.score physicalBefore)) physicalBefore)) =
        stateCapital bridge.phaseAlignment bridge.structuralRichness
          (bridge.execute (select (bridge.score physicalBefore)) physicalBefore))
    (observedBefore observedAfter : Fin n → ℝ)
    (observationErrorBefore observationErrorAfter : Fin n → ℝ)
    (hobserveBefore : ∀ address,
      |observedBefore address -
        priorReadout base.checkpoint.learnedState (learningRequest.cue address)| ≤
          observationErrorBefore address)
    (hobserveAfter : ∀ address,
      |observedAfter address -
        priorReadout
          (bridge.learnedState
            (bridge.execute (select (bridge.score physicalBefore)) physicalBefore))
          (learningRequest.cue address)| ≤ observationErrorAfter address)
    (observedTargetError targetObservationError : ℝ)
    (hobserveTarget :
      |observedTargetError -
        addressedTargetError learningRequest.target
          (bridge.learnedState
            (bridge.execute (select (bridge.score physicalBefore)) physicalBefore))
          learningRequest.newCue| ≤ targetObservationError)
    (hstrictTargetMargin :
      refinement.writeError * ‖learningRequest.newCue‖ <
        (1 - learningRequest.lambda /
          (‖protectedInnovation learningRequest.cue learningRequest.newCue‖ ^ 2 +
            learningRequest.lambda)) *
          |addressedTargetError learningRequest.target
            base.checkpoint.learnedState learningRequest.newCue|) :
    let before := base.checkpoint.learnedState
    let chosen := select (bridge.score physicalBefore)
    let physicalAfter := bridge.execute chosen physicalBefore
    let learnedAfter := bridge.learnedState physicalAfter
    let physicalCapital := stateCapital bridge.phaseAlignment bridge.structuralRichness
    PhysicalNursery.IdealGrowthCertificate learningRequest before
        (learningRequest.idealAfter before) ∧
      bridge.learnedState physicalBefore = before ∧
      CandidatePair.mk chosen (select physicalPath) =
        CandidatePair.mk (select idealNative) (select idealPath) ∧
      ((0 < idealResidual → 0 < physicalResidual) ∧
        (idealResidual < 0 → physicalResidual < 0)) ∧
      ‖learnedAfter - learningRequest.idealAfter before‖ ≤ refinement.writeError ∧
      (∀ address,
        |priorReadout learnedAfter (learningRequest.cue address) -
            priorReadout before (learningRequest.cue address)| ≤
          refinement.writeError * ‖learningRequest.cue address‖) ∧
      (∀ address,
        |observedAfter address - observedBefore address| ≤
          observationErrorAfter address +
            refinement.writeError * ‖learningRequest.cue address‖ +
              observationErrorBefore address) ∧
      |addressedTargetError learningRequest.target learnedAfter learningRequest.newCue| ≤
        (learningRequest.lambda /
          (‖protectedInnovation learningRequest.cue learningRequest.newCue‖ ^ 2 +
            learningRequest.lambda)) *
            |addressedTargetError learningRequest.target before learningRequest.newCue| +
          refinement.writeError * ‖learningRequest.newCue‖ ∧
      |observedTargetError| ≤
        (learningRequest.lambda /
          (‖protectedInnovation learningRequest.cue learningRequest.newCue‖ ^ 2 +
            learningRequest.lambda)) *
            |addressedTargetError learningRequest.target before learningRequest.newCue| +
          refinement.writeError * ‖learningRequest.newCue‖ + targetObservationError ∧
      |addressedTargetError learningRequest.target learnedAfter learningRequest.newCue| <
        |addressedTargetError learningRequest.target before learningRequest.newCue| ∧
      stateProtected physicalBefore < stateProtected physicalAfter ∧
      Module.finrank ℝ (stateProtected physicalAfter) =
        Module.finrank ℝ (stateProtected physicalBefore) + 1 ∧
      bridge.structuralRichness physicalBefore ≤
        bridge.structuralRichness physicalAfter ∧
      CapitalLegal physicalCapital physicalBefore physicalAfter ∧
      deviceEnergy physicalAfter - deviceEnergy physicalBefore ≤ accounted.budget ∧
      bridge.workCost chosen physicalBefore ≤ accounted.budget ∧
      0 ≤ accounted.ledger.total ∧
      CertifiedStep (nurseryLearnedCapital learnedCapital) base
        (TransactionalGrowthSemantics.commitOutcome
          base owner hfree learnedAfter physicalBefore physicalAfter).logicalState ∧
      (∀ evidence : TransactionalGrowthSemantics.PhysicalRestoreEvidence
          physicalBefore physicalAfter,
        let outcome := TransactionalGrowthSemantics.settleAbort
          base owner hfree physicalBefore physicalAfter evidence
        outcome.logicalState = base ∧
          CertifiedStep (nurseryLearnedCapital learnedCapital)
            base outcome.logicalState) ∧
      (TransactionalGrowthSemantics.settleAbort
        base owner hfree physicalBefore physicalAfter (.unavailable)).kind = .quarantined ∧
      (∀ receipt : TransactionalGrowthSemantics.ExactPhysicalRestoreReceipt
          physicalBefore physicalAfter,
        (TransactionalGrowthSemantics.settleAbort
          base owner hfree physicalBefore physicalAfter (.exact receipt)).kind = .restored ∧
        physicalAfter = physicalBefore) := by
  dsimp only
  let before := base.checkpoint.learnedState
  let chosen := select (bridge.score physicalBefore)
  let physicalAfter := bridge.execute chosen physicalBefore
  let learnedAfter := bridge.learnedState physicalAfter
  let physicalCapital := stateCapital bridge.phaseAlignment bridge.structuralRichness
  have hideal : PhysicalNursery.IdealGrowthCertificate learningRequest before
      (learningRequest.idealAfter before) :=
    PhysicalNursery.idealGrowthCertificate learningRequest before
  have hpair : CandidatePair.mk chosen (select physicalPath) =
      CandidatePair.mk (select idealNative) (select idealPath) := by
    exact PhysicalNursery.physicalCandidatePair_eq_ideal_of_scoreError
      select hselect idealNative (bridge.score physicalBefore) idealPath physicalPath
      nativeWinner pathWinner nativeError pathError
      hnativeMargin hnativeError hpathMargin hpathError
  have hresidual :
      (0 < idealResidual → 0 < physicalResidual) ∧
        (idealResidual < 0 → physicalResidual < 0) :=
    PhysicalNursery.physicalResidualSign_preserved
      hresidualChannel hresidualMargin
  have hrefine :
      ‖learnedAfter - learningRequest.idealAfter before‖ ≤ refinement.writeError := by
    simpa [before, chosen, physicalAfter, learnedAfter, dist_eq_norm] using
      refinement.learnedStateError
  have hrefineRegularized :
      ‖learnedAfter - regularizedProtectedInnovationUpdate
        learningRequest.cue before learningRequest.newCue
          learningRequest.target learningRequest.lambda‖ ≤ refinement.writeError := by
    simpa [PhysicalNursery.LearningRequest.idealAfter] using hrefine
  have hretention : ∀ address,
      |priorReadout learnedAfter (learningRequest.cue address) -
          priorReadout before (learningRequest.cue address)| ≤
        refinement.writeError * ‖learningRequest.cue address‖ := by
    intro address
    exact PhysicalNursery.approximateProtectedRetention
      learningRequest.cue before learningRequest.newCue learnedAfter
      learningRequest.target learningRequest.lambda refinement.writeError
      learningRequest.cueOrthonormal hrefineRegularized address
  have hobservedRetention : ∀ address,
      |observedAfter address - observedBefore address| ≤
        observationErrorAfter address +
          refinement.writeError * ‖learningRequest.cue address‖ +
            observationErrorBefore address := by
    intro address
    exact PhysicalNursery.observedProtectedForgetting_le
      learningRequest.cue before learningRequest.newCue learnedAfter
      learningRequest.target learningRequest.lambda refinement.writeError
      (observedBefore address) (observedAfter address)
      (observationErrorBefore address) (observationErrorAfter address)
      learningRequest.cueOrthonormal hrefineRegularized address
      (hobserveBefore address) (hobserveAfter address)
  have htarget :
      |addressedTargetError learningRequest.target learnedAfter learningRequest.newCue| ≤
        (learningRequest.lambda /
          (‖protectedInnovation learningRequest.cue learningRequest.newCue‖ ^ 2 +
            learningRequest.lambda)) *
            |addressedTargetError learningRequest.target before learningRequest.newCue| +
          refinement.writeError * ‖learningRequest.newCue‖ := by
    exact PhysicalNursery.physicalTargetError_le_regularizedFactor_add
      learningRequest.cue before learningRequest.newCue learnedAfter
      learningRequest.target learningRequest.lambda refinement.writeError
      learningRequest.cueOrthonormal learningRequest.lambdaPositive hrefineRegularized
  have hobservedTarget : |observedTargetError| ≤
      (learningRequest.lambda /
        (‖protectedInnovation learningRequest.cue learningRequest.newCue‖ ^ 2 +
          learningRequest.lambda)) *
          |addressedTargetError learningRequest.target before learningRequest.newCue| +
        refinement.writeError * ‖learningRequest.newCue‖ + targetObservationError := by
    exact PhysicalNursery.observedTargetError_le_regularizedFactor_add
      learningRequest.cue before learningRequest.newCue learnedAfter
      learningRequest.target learningRequest.lambda refinement.writeError
      observedTargetError targetObservationError
      learningRequest.cueOrthonormal learningRequest.lambdaPositive
      hrefineRegularized hobserveTarget
  have hstrictMargin :
      refinement.writeError * ‖learningRequest.newCue‖ <
        (1 - learningRequest.lambda /
          (‖protectedInnovation learningRequest.cue learningRequest.newCue‖ ^ 2 +
            learningRequest.lambda)) *
          |addressedTargetError learningRequest.target before learningRequest.newCue| := by
    simpa [before] using hstrictTargetMargin
  have hstrictBound :
      (learningRequest.lambda /
        (‖protectedInnovation learningRequest.cue learningRequest.newCue‖ ^ 2 +
          learningRequest.lambda)) *
          |addressedTargetError learningRequest.target before learningRequest.newCue| +
        refinement.writeError * ‖learningRequest.newCue‖ <
      |addressedTargetError learningRequest.target before learningRequest.newCue| := by
    nlinarith [hstrictMargin]
  have hstrictTarget := htarget.trans_lt hstrictBound
  have hprotectedStrict : stateProtected physicalBefore < stateProtected physicalAfter := by
    rw [show stateProtected physicalBefore =
        ProtectedSubspaceGrowth.protectedSpan learningRequest.cue by
          exact hprotectedBefore,
      show stateProtected physicalAfter =
        ProtectedSubspaceGrowth.protectedSpan
          (ProtectedSubspaceGrowth.extendedProtectedCue
            learningRequest.cue learningRequest.newCue) by
          simpa [chosen, physicalAfter] using hprotectedAfter]
    exact ProtectedSubspaceGrowth.protectedSpan_lt_extendedProtectedSpan_of_not_mem
      learningRequest.cue learningRequest.newCue learningRequest.cueOrthonormal hnovel
  have hrank : Module.finrank ℝ (stateProtected physicalAfter) =
      Module.finrank ℝ (stateProtected physicalBefore) + 1 := by
    rw [show stateProtected physicalBefore =
        ProtectedSubspaceGrowth.protectedSpan learningRequest.cue by exact hprotectedBefore,
      show stateProtected physicalAfter =
        ProtectedSubspaceGrowth.protectedSpan
          (ProtectedSubspaceGrowth.extendedProtectedCue
            learningRequest.cue learningRequest.newCue) by
          simpa [chosen, physicalAfter] using hprotectedAfter]
    exact ProtectedSubspaceGrowth.extendedProtectedSpan_finrank_eq_succ_of_not_mem
      learningRequest.cue learningRequest.newCue learningRequest.cueOrthonormal hnovel
  have hrichness : bridge.structuralRichness physicalBefore ≤
      bridge.structuralRichness physicalAfter :=
    ProtectedSubspaceGrowth.physicalRichness_mono_of_rankBridge
      rankBridge hrichnessBase hrichnessBeta hprotectedStrict.le
  have hcapital : CapitalLegal physicalCapital physicalBefore physicalAfter := by
    exact ProtectedSubspaceGrowth.physicalCapital_mono_of_rankBridge
      rankBridge halignmentBefore halignment hrichnessBase hrichnessBeta hprotectedStrict.le
  have henergy :
      deviceEnergy physicalAfter - deviceEnergy physicalBefore ≤ accounted.budget :=
    henergyLedger.trans accounted.withinBudget
  have hwork : bridge.workCost chosen physicalBefore ≤ accounted.budget :=
    hworkLedger.trans accounted.withinBudget
  have hledger : 0 ≤ accounted.ledger.total :=
    PhysicalNursery.LearningEnergyLedger.total_nonnegative accounted.ledger
  have hcommit : CertifiedStep (nurseryLearnedCapital learnedCapital) base
      (TransactionalGrowthSemantics.commitOutcome
        base owner hfree learnedAfter physicalBefore physicalAfter).logicalState := by
    exact committedOutcome_certifiedStep learnedCapital physicalCapital
      base owner hfree physicalBefore physicalAfter learnedAfter
      hreflectBefore hreflectAfter hcapital
  have habort : ∀ evidence : TransactionalGrowthSemantics.PhysicalRestoreEvidence
      physicalBefore physicalAfter,
      let outcome := TransactionalGrowthSemantics.settleAbort
        base owner hfree physicalBefore physicalAfter evidence
      outcome.logicalState = base ∧
        CertifiedStep (nurseryLearnedCapital learnedCapital) base outcome.logicalState := by
    intro evidence
    exact ⟨
      TransactionalGrowthSemantics.settleAbort_logicalState_eq_base
        base owner hfree physicalBefore physicalAfter evidence,
      TransactionalGrowthSemantics.settleAbort_certifiedRollback
        learnedCapital base owner hfree physicalBefore physicalAfter evidence⟩
  have hunavailable := TransactionalGrowthSemantics.settleAbort_unavailable_kind
    base owner hfree physicalBefore physicalAfter
  have hexact : ∀ receipt : TransactionalGrowthSemantics.ExactPhysicalRestoreReceipt
      physicalBefore physicalAfter,
      (TransactionalGrowthSemantics.settleAbort
        base owner hfree physicalBefore physicalAfter (.exact receipt)).kind = .restored ∧
      physicalAfter = physicalBefore := by
    intro receipt
    exact ⟨
      TransactionalGrowthSemantics.settleAbort_exact_kind
        base owner hfree physicalBefore physicalAfter receipt,
      TransactionalGrowthSemantics.physical_eq_before_of_exactRestore receipt⟩
  exact ⟨hideal, hlearnedBefore, hpair, hresidual, hrefine, hretention,
    hobservedRetention, htarget, hobservedTarget, hstrictTarget, hprotectedStrict,
    hrank, hrichness, hcapital, henergy, hwork, hledger, hcommit, habort,
    hunavailable, hexact⟩

/-- A genuine certificate gate over primitive evidence.  Acceptance exposes a committed
transaction together with the derived physical guarantees.  Rejection performs exact logical
rollback and can only report physical restoration when supplied an exact restore receipt;
otherwise the physical branch is quarantined. -/
theorem physicalNurseryCertificateGate
    (learningRequest : PhysicalNursery.LearningRequest (Fin n) V)
    (bridge : PhysicalNursery.PhysicalLearningBridge
      DynamicState V DeviceState Candidate)
    (select : (Candidate → ℝ) → Candidate)
    (base : NurseryTxnState Identity V Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (physicalBefore : DeviceState)
    (idealNative idealPath physicalPath : Candidate → ℝ)
    (nativeWinner pathWinner : Candidate) (nativeError pathError : ℝ)
    (idealResidual physicalResidual residualErrorBound : ℝ)
    (stateProtected : DeviceState → Submodule ℝ V)
    (richnessBase richnessBeta : ℝ)
    (deviceEnergy : DeviceState → ℝ)
    (learnedCapital : V → ℝ)
    (observedBefore observedAfter : Fin n → ℝ)
    (observationErrorBefore observationErrorAfter : Fin n → ℝ)
    (observedTargetError targetObservationError : ℝ)
    (verdict : PhysicalNurseryCertificateVerdict
      learningRequest bridge select base physicalBefore
      idealNative idealPath physicalPath nativeWinner pathWinner nativeError pathError
      idealResidual physicalResidual residualErrorBound stateProtected richnessBase richnessBeta
      deviceEnergy learnedCapital observedBefore observedAfter observationErrorBefore
      observationErrorAfter observedTargetError targetObservationError) :
    match verdict with
    | .accepted _ _ _ _ _ _ _ _ refinement _ _ _ _ _ _ _ _ accounted _ _ _ _ _ _ _ _ =>
        let before := base.checkpoint.learnedState
        let chosen := select (bridge.score physicalBefore)
        let physicalAfter := bridge.execute chosen physicalBefore
        let learnedAfter := bridge.learnedState physicalAfter
        let physicalCapital := stateCapital bridge.phaseAlignment bridge.structuralRichness
        let outcome := TransactionalGrowthSemantics.commitOutcome
          base owner hfree learnedAfter physicalBefore physicalAfter
        outcome.kind = .committed ∧
          CandidatePair.mk chosen (select physicalPath) =
            CandidatePair.mk (select idealNative) (select idealPath) ∧
          ((0 < idealResidual → 0 < physicalResidual) ∧
            (idealResidual < 0 → physicalResidual < 0)) ∧
          (∀ address,
            |observedAfter address - observedBefore address| ≤
              observationErrorAfter address +
                refinement.writeError * ‖learningRequest.cue address‖ +
                  observationErrorBefore address) ∧
          |observedTargetError| ≤
            (learningRequest.lambda /
              (‖protectedInnovation learningRequest.cue learningRequest.newCue‖ ^ 2 +
                learningRequest.lambda)) *
                |addressedTargetError learningRequest.target before
                  learningRequest.newCue| +
              refinement.writeError * ‖learningRequest.newCue‖ +
                targetObservationError ∧
          |addressedTargetError learningRequest.target learnedAfter
              learningRequest.newCue| <
            |addressedTargetError learningRequest.target before learningRequest.newCue| ∧
          stateProtected physicalBefore < stateProtected physicalAfter ∧
          Module.finrank ℝ (stateProtected physicalAfter) =
            Module.finrank ℝ (stateProtected physicalBefore) + 1 ∧
          bridge.structuralRichness physicalBefore ≤
            bridge.structuralRichness physicalAfter ∧
          CapitalLegal physicalCapital physicalBefore physicalAfter ∧
          deviceEnergy physicalAfter - deviceEnergy physicalBefore ≤ accounted.budget ∧
          bridge.workCost chosen physicalBefore ≤ accounted.budget ∧
          CertifiedStep (nurseryLearnedCapital learnedCapital) base outcome.logicalState
    | .rejected restore =>
        let chosen := select (bridge.score physicalBefore)
        let physicalAfter := bridge.execute chosen physicalBefore
        let outcome := TransactionalGrowthSemantics.settleAbort
          base owner hfree physicalBefore physicalAfter restore
        outcome.logicalState = base ∧
          CertifiedStep (nurseryLearnedCapital learnedCapital) base outcome.logicalState ∧
          match restore with
          | .exact _ => outcome.kind = .restored ∧ physicalAfter = physicalBefore
          | .unavailable => outcome.kind = .quarantined := by
  cases verdict with
  | accepted hselect hlearnedBefore hnativeMargin hnativeError hpathMargin hpathError
      hresidualChannel hresidualMargin refinement hnovel rankBridge hprotectedBefore
      hprotectedAfter halignmentBefore halignment hrichnessBase hrichnessBeta accounted
      henergyLedger hworkLedger hreflectBefore hreflectAfter hobserveBefore hobserveAfter
      hobserveTarget hstrictTargetMargin =>
      dsimp only
      rcases heterogeneousSingleStep learningRequest bridge select hselect base owner hfree
          physicalBefore hlearnedBefore idealNative idealPath physicalPath nativeWinner
          pathWinner nativeError pathError hnativeMargin hnativeError hpathMargin hpathError
          idealResidual physicalResidual residualErrorBound hresidualChannel hresidualMargin
          refinement hnovel stateProtected richnessBase richnessBeta rankBridge
          hprotectedBefore hprotectedAfter halignmentBefore halignment hrichnessBase
          hrichnessBeta deviceEnergy accounted henergyLedger hworkLedger learnedCapital
          hreflectBefore hreflectAfter observedBefore observedAfter observationErrorBefore
          observationErrorAfter hobserveBefore hobserveAfter observedTargetError
          targetObservationError hobserveTarget hstrictTargetMargin with
        ⟨_hideal, _hlearnedBefore, hpair, hresidual, _hrefine, _hretention,
          hobservedRetention, _htarget, hobservedTarget, hstrictTarget, hprotectedStrict,
          hrank, hrichness, hcapital, henergy, hwork, _hledger, hcommit, _habort,
          _hunavailable, _hexact⟩
      exact ⟨
        TransactionalGrowthSemantics.commitOutcome_kind
          base owner hfree
          (bridge.learnedState
            (bridge.execute (select (bridge.score physicalBefore)) physicalBefore))
          physicalBefore
          (bridge.execute (select (bridge.score physicalBefore)) physicalBefore),
        hpair, hresidual, hobservedRetention, hobservedTarget, hstrictTarget,
        hprotectedStrict, hrank, hrichness, hcapital, henergy, hwork, hcommit⟩
  | rejected restore =>
      dsimp only
      constructor
      · exact TransactionalGrowthSemantics.settleAbort_logicalState_eq_base
          base owner hfree physicalBefore
          (bridge.execute (select (bridge.score physicalBefore)) physicalBefore) restore
      constructor
      · exact TransactionalGrowthSemantics.settleAbort_certifiedRollback
          learnedCapital base owner hfree physicalBefore
          (bridge.execute (select (bridge.score physicalBefore)) physicalBefore) restore
      · cases restore with
        | exact receipt =>
            exact ⟨
              TransactionalGrowthSemantics.settleAbort_exact_kind
                base owner hfree physicalBefore
                (bridge.execute (select (bridge.score physicalBefore)) physicalBefore)
                receipt,
              TransactionalGrowthSemantics.physical_eq_before_of_exactRestore receipt⟩
        | unavailable =>
            exact TransactionalGrowthSemantics.settleAbort_unavailable_kind
              base owner hfree physicalBefore
              (bridge.execute (select (bridge.score physicalBefore)) physicalBefore)

end HeterogeneousSingleStep

/-! ## Finite-horizon quantitative envelopes -/

section FiniteBudgets

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- Per-step protected-readout drift budgets add over a finite horizon. -/
theorem protectedForgetting_endpoint_le_accumulated
    (run : ℕ → V) (protectedQuery : V) (forgettingBudget : ℕ → ℝ) (N : ℕ)
    (hstep : ∀ n < N,
      |priorReadout (run (n + 1)) protectedQuery -
        priorReadout (run n) protectedQuery| ≤ forgettingBudget n) :
    |priorReadout (run N) protectedQuery - priorReadout (run 0) protectedQuery| ≤
      ∑ n ∈ Finset.range N, forgettingBudget n := by
  induction N with
  | zero => simp
  | succ N ih =>
      have hprefix : ∀ n < N,
          |priorReadout (run (n + 1)) protectedQuery -
            priorReadout (run n) protectedQuery| ≤ forgettingBudget n := by
        intro n hn
        exact hstep n (Nat.lt_trans hn (Nat.lt_succ_self N))
      have hlast := hstep N (Nat.lt_succ_self N)
      have htriangle :
          |priorReadout (run (N + 1)) protectedQuery -
              priorReadout (run 0) protectedQuery| ≤
            |priorReadout (run (N + 1)) protectedQuery -
              priorReadout (run N) protectedQuery| +
            |priorReadout (run N) protectedQuery -
              priorReadout (run 0) protectedQuery| := by
        calc
          |priorReadout (run (N + 1)) protectedQuery -
              priorReadout (run 0) protectedQuery| =
              |(priorReadout (run (N + 1)) protectedQuery -
                priorReadout (run N) protectedQuery) +
               (priorReadout (run N) protectedQuery -
                priorReadout (run 0) protectedQuery)| := by ring_nf
          _ ≤ _ := abs_add_le _ _
      simpa [Finset.sum_range_succ, add_comm] using
        htriangle.trans (add_le_add hlast (ih hprefix))

/-- Recursive error envelope for nonuniform ridge factors and nonuniform physical defects. -/
def targetErrorEnvelope (initial : ℝ) (factor defect : ℕ → ℝ) : ℕ → ℝ
  | 0 => initial
  | n + 1 => factor n * targetErrorEnvelope initial factor defect n + defect n

/-- Every finite sequence satisfying the one-step affine contraction law lies below the recursive
envelope.  Nonnegative factors are the only order-theoretic premise required for composition. -/
theorem targetError_le_envelope
    (error factor defect : ℕ → ℝ) (N : ℕ)
    (hfactor : ∀ n < N, 0 ≤ factor n)
    (hstep : ∀ n < N, error (n + 1) ≤ factor n * error n + defect n) :
    error N ≤ targetErrorEnvelope (error 0) factor defect N := by
  induction N with
  | zero => exact le_rfl
  | succ N ih =>
      rw [targetErrorEnvelope]
      exact (hstep N (Nat.lt_succ_self N)).trans
        (add_le_add
          (mul_le_mul_of_nonneg_left
            (ih
              (fun n hn => hfactor n (Nat.lt_trans hn (Nat.lt_succ_self N)))
              (fun n hn => hstep n (Nat.lt_trans hn (Nat.lt_succ_self N))))
            (hfactor N (Nat.lt_succ_self N)))
          (le_refl (defect N)))

/-- Concrete leaf-API composition: repeated imperfect regularized writes against a fixed protected
bank accumulate no more forgetting of any protected unit cue than the sum of their write errors. -/
theorem repeatedPhysicalWrites_protectedForgetting_le
    {Iota : Type*} [Fintype Iota]
    (cue : Iota → V) (run : ℕ → V) (newCue : ℕ → V)
    (target lambda writeError : ℕ → ℝ) (N : ℕ)
    (hcue : Orthonormal ℝ cue)
    (hrefine : ∀ n < N,
      ‖run (n + 1) - regularizedProtectedInnovationUpdate
        cue (run n) (newCue n) (target n) (lambda n)‖ ≤ writeError n)
    (address : Iota) :
    |priorReadout (run N) (cue address) - priorReadout (run 0) (cue address)| ≤
      ∑ n ∈ Finset.range N, writeError n := by
  apply protectedForgetting_endpoint_le_accumulated run (cue address) writeError N
  intro n hn
  exact approximateProtectedRetention_unit
    cue (run n) (newCue n) (run (n + 1)) (target n) (lambda n) (writeError n)
    hcue (hrefine n hn) address

/-- Concrete leaf-API composition for repeated refinement of one target channel.  The recursive
envelope retains every nonuniform physical write defect instead of hiding it in big-O notation. -/
theorem repeatedPhysicalWrites_targetError_le_envelope
    {Iota : Type*} [Fintype Iota]
    (cue : Iota → V) (run : ℕ → V) (newCue : V)
    (target lambda : ℝ) (writeError : ℕ → ℝ) (N : ℕ)
    (hcue : Orthonormal ℝ cue) (hlambda : 0 < lambda)
    (hrefine : ∀ n < N,
      ‖run (n + 1) - regularizedProtectedInnovationUpdate
        cue (run n) newCue target lambda‖ ≤ writeError n) :
    let factor := fun _ : ℕ =>
      lambda / (‖protectedInnovation cue newCue‖ ^ 2 + lambda)
    let defect := fun n : ℕ => writeError n * ‖newCue‖
    |addressedTargetError target (run N) newCue| ≤
      targetErrorEnvelope
        |addressedTargetError target (run 0) newCue| factor defect N := by
  dsimp only
  apply targetError_le_envelope
    (fun n => |addressedTargetError target (run n) newCue|)
    (fun _ => lambda / (‖protectedInnovation cue newCue‖ ^ 2 + lambda))
    (fun n => writeError n * ‖newCue‖) N
  · intro n hn
    have hdenom : 0 < ‖protectedInnovation cue newCue‖ ^ 2 + lambda := by
      nlinarith [sq_nonneg ‖protectedInnovation cue newCue‖]
    exact (div_pos hlambda hdenom).le
  · intro n hn
    exact physicalTargetError_le_regularizedFactor_add
      cue (run n) newCue (run (n + 1)) target lambda (writeError n)
      hcue hlambda (hrefine n hn)

end FiniteBudgets

/-! ## Certified finite physical trace core -/

section CertifiedFiniteTrace

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

omit [NormedAddCommGroup V] [InnerProductSpace ℝ V] in
/-- Canonical certified steps compose to endpoint capital legality over a finite prefix. -/
theorem finiteCertifiedTrace_capitalLegal
    (capitalMeasure : V → ℝ) (run : ℕ → V) (N : ℕ)
    (steps : ∀ n < N,
      CertifiedStep capitalMeasure (run n) (run (n + 1))) :
    CapitalLegal capitalMeasure (run 0) (run N) := by
  unfold CapitalLegal
  induction N with
  | zero => exact le_rfl
  | succ N ih =>
      exact le_trans
        (ih (fun n hn => steps n (Nat.lt_trans hn (Nat.lt_succ_self N))))
        ((steps N (Nat.lt_succ_self N)).capitalLegal)

/-- The reusable finite physical lane.  Canonical certified capital steps, canonical energy
receipts, the canonical work-overhead law, the landed discrete-Grönwall shadow theorem, cumulative
protected-query forgetting, and a nonuniform target-error recurrence are composed without a new
receipt wrapper. -/
theorem physicalNursery_finiteTrace_core
    (capitalMeasure energy : V → ℝ)
    (idealStep physicalStep : ℕ → V → V)
    (idealRun physicalRun : ℕ → V)
    (protectedQuery : V)
    (accounted : ℕ → PhysicalNursery.EnergyAccountedStep)
    (physicalWork idealWork bridgeWork forgettingBudget : ℕ → ℝ)
    (targetError factor defect : ℕ → ℝ)
    (h L localDefect : ℝ) (N : ℕ)
    (steps : ∀ n < N,
      CertifiedStep capitalMeasure (physicalRun n) (physicalRun (n + 1)))
    (henergy : ∀ n < N,
      energy (physicalRun (n + 1)) - energy (physicalRun n) ≤
        (accounted n).ledger.total)
    (hwork : ∀ n < N, physicalWork n ≤ idealWork n + bridgeWork n)
    (hforgetting : ∀ n < N,
      |priorReadout (physicalRun (n + 1)) protectedQuery -
        priorReadout (physicalRun n) protectedQuery| ≤ forgettingBudget n)
    (hinitial : physicalRun 0 = idealRun 0)
    (hidealRun : ∀ n, idealRun (n + 1) = idealStep n (idealRun n))
    (hphysicalRun : ∀ n, physicalRun (n + 1) = physicalStep n (physicalRun n))
    (himplementation : ∀ n,
      dist (physicalStep n (physicalRun n)) (idealStep n (physicalRun n)) ≤
        localDefect * h ^ 2)
    (hidealStable : ∀ n,
      dist (idealStep n (physicalRun n)) (idealStep n (idealRun n)) ≤
        (1 + h * L) * dist (physicalRun n) (idealRun n))
    (hh : 0 ≤ h) (hL : 0 ≤ L) (hlocalDefect : 0 ≤ localDefect)
    (hfactor : ∀ n < N, 0 ≤ factor n)
    (htarget : ∀ n < N,
      targetError (n + 1) ≤ factor n * targetError n + defect n) :
    CapitalLegal capitalMeasure (physicalRun 0) (physicalRun N) ∧
      energy (physicalRun N) - energy (physicalRun 0) ≤
        PhysicalNursery.accumulatedWork (fun n => (accounted n).budget) N ∧
      PhysicalNursery.accumulatedWork physicalWork N ≤
        PhysicalNursery.accumulatedWork idealWork N +
          PhysicalNursery.accumulatedWork bridgeWork N ∧
      dist (physicalRun N) (idealRun N) ≤
        ((N : ℝ) * localDefect * h ^ 2) * Real.exp ((N : ℝ) * (h * L)) ∧
      |priorReadout (physicalRun N) protectedQuery -
        priorReadout (physicalRun 0) protectedQuery| ≤
          ∑ n ∈ Finset.range N, forgettingBudget n ∧
      targetError N ≤ targetErrorEnvelope (targetError 0) factor defect N := by
  have henergyLedger := PhysicalNursery.energyChange_le_accumulatedLedger
    energy physicalRun (fun n => (accounted n).ledger) N henergy
  have hledgerBudget := PhysicalNursery.accumulatedLedger_le_accumulatedBudget accounted N
  exact ⟨
    finiteCertifiedTrace_capitalLegal capitalMeasure physicalRun N steps,
    henergyLedger.trans hledgerBudget,
    PhysicalNursery.accumulatedPhysicalWork_le_ideal_add_bridge
      idealWork physicalWork bridgeWork N hwork,
    PhysicalNursery.finiteTrace_shadowing_le
      idealStep physicalStep idealRun physicalRun h L localDefect N hinitial hidealRun
      hphysicalRun himplementation hidealStable hh hL hlocalDefect,
    protectedForgetting_endpoint_le_accumulated
      physicalRun protectedQuery forgettingBudget N hforgetting,
    targetError_le_envelope targetError factor defect N hfactor htarget⟩

end CertifiedFiniteTrace

/-! ## Strict physical decrease below the ridge gap -/

section StrictDecrease

variable {Iota V : Type*} [Fintype Iota]
  [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- The observed post-write target error is strictly smaller than the true pre-write error when
the entire write-plus-observation defect lies below the ideal ridge contraction gap. -/
theorem observedPhysicalTargetError_strictly_decreases_of_error_lt_gap
    (cue : Iota → V) (before newCue physicalAfter : V)
    (target lambda writeError observedAfter observationErrorAfter : ℝ)
    (hcue : Orthonormal ℝ cue) (hlambda : 0 < lambda)
    (hinnovation : protectedInnovation cue newCue ≠ 0)
    (hrefine :
      ‖physicalAfter -
        regularizedProtectedInnovationUpdate cue before newCue target lambda‖ ≤ writeError)
    (hobserveAfter :
      |observedAfter - addressedTargetError target physicalAfter newCue| ≤
        observationErrorAfter)
    (hdefectGap :
      writeError * ‖newCue‖ + observationErrorAfter <
        (1 - lambda / (‖protectedInnovation cue newCue‖ ^ 2 + lambda)) *
          |addressedTargetError target before newCue|) :
    |observedAfter| < |addressedTargetError target before newCue| := by
  have hbound := observedTargetError_le_regularizedFactor_add
    cue before newCue physicalAfter target lambda writeError observedAfter observationErrorAfter
    hcue hlambda hrefine hobserveAfter
  have hnorm : 0 < ‖protectedInnovation cue newCue‖ := norm_pos_iff.mpr hinnovation
  have henergy : 0 < ‖protectedInnovation cue newCue‖ ^ 2 := sq_pos_of_pos hnorm
  have hdenom : 0 < ‖protectedInnovation cue newCue‖ ^ 2 + lambda := by linarith
  have hfactorlt : lambda / (‖protectedInnovation cue newCue‖ ^ 2 + lambda) < 1 := by
    rw [div_lt_one hdenom]
    linarith
  linarith

/-- Fully measured strict decrease.  The pre-write observation error is discounted by the ridge
factor; the post-write observation error and physical write error are paid in full. -/
theorem observedTargetError_strictly_decreases_measured_of_error_lt_gap
    (cue : Iota → V) (before newCue physicalAfter : V)
    (target lambda writeError observedBefore observedAfter
      observationErrorBefore observationErrorAfter : ℝ)
    (hcue : Orthonormal ℝ cue) (hlambda : 0 < lambda)
    (hinnovation : protectedInnovation cue newCue ≠ 0)
    (hrefine :
      ‖physicalAfter -
        regularizedProtectedInnovationUpdate cue before newCue target lambda‖ ≤ writeError)
    (hobserveBefore :
      |observedBefore - addressedTargetError target before newCue| ≤
        observationErrorBefore)
    (hobserveAfter :
      |observedAfter - addressedTargetError target physicalAfter newCue| ≤
        observationErrorAfter)
    (hdefectGap :
      (lambda / (‖protectedInnovation cue newCue‖ ^ 2 + lambda)) *
          observationErrorBefore +
        writeError * ‖newCue‖ + observationErrorAfter <
      (1 - lambda / (‖protectedInnovation cue newCue‖ ^ 2 + lambda)) *
        |observedBefore|) :
    |observedAfter| < |observedBefore| := by
  let q := lambda / (‖protectedInnovation cue newCue‖ ^ 2 + lambda)
  have hafter := observedTargetError_le_regularizedFactor_add
    cue before newCue physicalAfter target lambda writeError observedAfter observationErrorAfter
    hcue hlambda hrefine hobserveAfter
  have hbefore :
      |addressedTargetError target before newCue| ≤
        |observedBefore| + observationErrorBefore := by
    have hobs :
        |addressedTargetError target before newCue - observedBefore| ≤
          observationErrorBefore := by
      simpa [abs_sub_comm] using hobserveBefore
    calc
      |addressedTargetError target before newCue| ≤
          |observedBefore| +
            |addressedTargetError target before newCue - observedBefore| := by
              simpa [add_comm] using
                (abs_add_le observedBefore
                  (addressedTargetError target before newCue - observedBefore))
      _ ≤ |observedBefore| + observationErrorBefore :=
        add_le_add (le_refl _) hobs
  have hnorm : 0 < ‖protectedInnovation cue newCue‖ := norm_pos_iff.mpr hinnovation
  have henergy : 0 < ‖protectedInnovation cue newCue‖ ^ 2 := sq_pos_of_pos hnorm
  have hdenom : 0 < ‖protectedInnovation cue newCue‖ ^ 2 + lambda := by linarith
  have hqnonneg : 0 ≤ q := (div_pos hlambda hdenom).le
  have hscaled := mul_le_mul_of_nonneg_left hbefore hqnonneg
  dsimp [q] at hscaled
  linarith

end StrictDecrease

/-! ## An actual recursive exact finite stream -/

section ExactRecursiveStream

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- The protected bank generated by repeatedly adjoining the normalized innovation of the supplied
cue stream.  Address zero is the newest innovation and `succ` embeds the prior bank. -/
noncomputable def exactPrefixBank (newCue : ℕ → V) : (n : ℕ) → Fin n → V
  | 0 => fun i => Fin.elim0 i
  | n + 1 => extendedProtectedCue (exactPrefixBank newCue n) (newCue n)

/-- The ideal exact learned-state trace paired with `exactPrefixBank`. -/
noncomputable def exactPrefixRun
    (newCue : ℕ → V) (target : ℕ → ℝ) (initial : V) : ℕ → V
  | 0 => initial
  | n + 1 => protectedInnovationCorrection
      (exactPrefixBank newCue n) (exactPrefixRun newCue target initial n)
      (newCue n) (target n)

@[simp] theorem exactPrefixBank_zero (newCue : ℕ → V) :
    exactPrefixBank newCue 0 = fun i => Fin.elim0 i := rfl

@[simp] theorem exactPrefixBank_succ (newCue : ℕ → V) (n : ℕ) :
    exactPrefixBank newCue (n + 1) =
      extendedProtectedCue (exactPrefixBank newCue n) (newCue n) := rfl

@[simp] theorem exactPrefixRun_zero
    (newCue : ℕ → V) (target : ℕ → ℝ) (initial : V) :
    exactPrefixRun newCue target initial 0 = initial := rfl

@[simp] theorem exactPrefixRun_succ
    (newCue : ℕ → V) (target : ℕ → ℝ) (initial : V) (n : ℕ) :
    exactPrefixRun newCue target initial (n + 1) =
      protectedInnovationCorrection
        (exactPrefixBank newCue n) (exactPrefixRun newCue target initial n)
        (newCue n) (target n) := rfl

/-- Orthogonality against every bank generator extends to the entire protected span. -/
theorem protectedInnovation_orthogonal_mem_protectedSpan
    {n : ℕ} (cue : Fin n → V) (newCue query : V)
    (hcue : Orthonormal ℝ cue)
    (hquery : query ∈ protectedSpan cue) :
    inner ℝ (protectedInnovation cue newCue) query = 0 := by
  rw [protectedSpan] at hquery
  induction hquery using Submodule.span_induction with
  | mem x hx =>
      rcases hx with ⟨i, rfl⟩
      exact protectedInnovation_orthogonal cue newCue hcue i
  | zero => simp
  | add x y hx hy ihx ihy => simp [inner_add_right, ihx, ihy]
  | smul a x hx ih => simp [inner_smul_right, ih]

/-- Exact protected correction preserves the readout of every vector in the protected span, not
only the chosen orthonormal coordinates. -/
theorem protectedInnovationCorrection_preserves_mem_protectedSpan
    {n : ℕ} (cue : Fin n → V) (state newCue query : V) (target : ℝ)
    (hcue : Orthonormal ℝ cue)
    (hquery : query ∈ protectedSpan cue) :
    priorReadout (protectedInnovationCorrection cue state newCue target) query =
      priorReadout state query := by
  simp [protectedInnovationCorrection, protectedInnovationUpdate, priorReadout,
    inner_add_left, real_inner_smul_left,
    protectedInnovation_orthogonal_mem_protectedSpan cue newCue query hcue hquery]

/-- The recursively generated protected spans are nested. -/
theorem exactPrefixBank_span_monotone (newCue : ℕ → V) :
    Monotone (fun n => protectedSpan (exactPrefixBank newCue n)) := by
  apply monotone_nat_of_le_succ
  intro n
  rw [exactPrefixBank_succ]
  exact protectedSpan_le_extendedProtectedSpan (exactPrefixBank newCue n) (newCue n)

/-- Once supplied, a cue belongs to every later recursive protected span. -/
theorem newCue_mem_later_exactPrefixBank
    (newCue : ℕ → V) {k n : ℕ} (hkn : k + 1 ≤ n) :
    newCue k ∈ protectedSpan (exactPrefixBank newCue n) := by
  have hbase : newCue k ∈ protectedSpan (exactPrefixBank newCue (k + 1)) := by
    change newCue k ∈
      protectedSpan (extendedProtectedCue (exactPrefixBank newCue k) (newCue k))
    exact newCue_mem_extendedProtectedSpan (exactPrefixBank newCue k) (newCue k)
  exact (exactPrefixBank_span_monotone newCue hkn) hbase

/-- Nonzero innovation at every active prefix recursively produces an orthonormal protected bank.
This is the explicit per-prefix novelty receipt required by the exact stream theorem. -/
theorem exactPrefixBank_orthonormal_of_nonzeroInnovations
    (newCue : ℕ → V) (N : ℕ)
    (hinnovation : ∀ n < N,
      protectedInnovation (exactPrefixBank newCue n) (newCue n) ≠ 0) :
    ∀ n ≤ N, Orthonormal ℝ (exactPrefixBank newCue n) := by
  intro n hn
  induction n with
  | zero =>
      rw [orthonormal_iff_ite]
      intro i
      exact Fin.elim0 i
  | succ n ih =>
      rw [exactPrefixBank_succ]
      exact extendedProtectedCue_orthonormal
        (exactPrefixBank newCue n) (newCue n)
        (ih (Nat.le_trans (Nat.le_succ n) hn))
        (hinnovation n (Nat.lt_of_succ_le hn))

/-- Every active exact step learns its supplied target in one correction. -/
theorem exactPrefixRun_step_recovers
    (newCue : ℕ → V) (target : ℕ → ℝ) (initial : V) (N : ℕ)
    (hinnovation : ∀ n < N,
      protectedInnovation (exactPrefixBank newCue n) (newCue n) ≠ 0)
    {n : ℕ} (hn : n < N) :
    priorReadout (exactPrefixRun newCue target initial (n + 1)) (newCue n) = target n := by
  rw [exactPrefixRun_succ]
  exact protectedInnovationCorrection_exact_newCue
    (exactPrefixBank newCue n) (exactPrefixRun newCue target initial n)
    (newCue n) (target n)
    (exactPrefixBank_orthonormal_of_nonzeroInnovations newCue N hinnovation n hn.le)
    (hinnovation n hn)

/-- Rank grows by exactly one at every active prefix. -/
theorem exactPrefixBank_rank_succ
    (newCue : ℕ → V) (N : ℕ)
    (hinnovation : ∀ n < N,
      protectedInnovation (exactPrefixBank newCue n) (newCue n) ≠ 0)
    {n : ℕ} (hn : n < N) :
    Module.finrank ℝ (protectedSpan (exactPrefixBank newCue (n + 1))) =
      Module.finrank ℝ (protectedSpan (exactPrefixBank newCue n)) + 1 := by
  rw [exactPrefixBank_succ]
  exact extendedProtectedSpan_finrank_eq_succ
    (exactPrefixBank newCue n) (newCue n)
    (exactPrefixBank_orthonormal_of_nonzeroInnovations newCue N hinnovation n hn.le)
    (hinnovation n hn)

/-- Every accepted prefix pays the finite-dimensional capacity bill. -/
theorem exactPrefixBank_capacity
    [FiniteDimensional ℝ V]
    (newCue : ℕ → V) (N : ℕ)
    (hinnovation : ∀ n < N,
      protectedInnovation (exactPrefixBank newCue n) (newCue n) ≠ 0)
    {n : ℕ} (hn : n < N) :
    n + 1 ≤ Module.finrank ℝ V := by
  exact extendedProtectedCue_card_le_finrank
    (exactPrefixBank newCue n) (newCue n)
    (exactPrefixBank_orthonormal_of_nonzeroInnovations newCue N hinnovation n hn.le)
    (hinnovation n hn)

/-- Honestly scoped exact finite-stream theorem.  For the recursively supplied prefix banks and
exact unregularized corrections, every earlier target remains exact at every later prefix, every
accepted step grows protected rank by one, and finite-dimensional capacity bounds every prefix.

The theorem assumes nonzero innovation at each active prefix.  It does not claim that a finite
substrate can accept an unbounded stream, nor that ridge-regularized/noisy physical writes are exact.
-/
theorem exactFiniteSuppliedNovelPrefixStream
    [FiniteDimensional ℝ V]
    (newCue : ℕ → V) (target : ℕ → ℝ) (initial : V) (N : ℕ)
    (hinnovation : ∀ n < N,
      protectedInnovation (exactPrefixBank newCue n) (newCue n) ≠ 0) :
    (∀ k n, k < n → n ≤ N →
      priorReadout (exactPrefixRun newCue target initial n) (newCue k) = target k) ∧
    (∀ n < N,
      Module.finrank ℝ (protectedSpan (exactPrefixBank newCue (n + 1))) =
        Module.finrank ℝ (protectedSpan (exactPrefixBank newCue n)) + 1) ∧
    (∀ n < N, n + 1 ≤ Module.finrank ℝ V) := by
  constructor
  · intro k n hkn hn
    induction n with
    | zero => omega
    | succ n ih =>
        by_cases hlast : k = n
        · subst k
          exact exactPrefixRun_step_recovers newCue target initial N hinnovation
            (Nat.lt_of_succ_le hn)
        · have hklt : k < n := by omega
          rw [exactPrefixRun_succ]
          calc
            priorReadout
                (protectedInnovationCorrection
                  (exactPrefixBank newCue n) (exactPrefixRun newCue target initial n)
                  (newCue n) (target n))
                (newCue k) =
              priorReadout (exactPrefixRun newCue target initial n) (newCue k) := by
                exact protectedInnovationCorrection_preserves_mem_protectedSpan
                  (exactPrefixBank newCue n) (exactPrefixRun newCue target initial n)
                  (newCue n) (newCue k) (target n)
                  (exactPrefixBank_orthonormal_of_nonzeroInnovations
                    newCue N hinnovation n (Nat.le_trans (Nat.le_succ n) hn))
                  (newCue_mem_later_exactPrefixBank newCue (Nat.succ_le_of_lt hklt))
            _ = target k :=
              ih hklt (Nat.le_trans (Nat.le_succ n) hn)
  · constructor
    · intro n hn
      exact exactPrefixBank_rank_succ newCue N hinnovation hn
    · intro n hn
      exact exactPrefixBank_capacity newCue N hinnovation hn

/-- The bounded-local-write strengthening of `exactFiniteSuppliedNovelPrefixStream`.

Each supplied active prefix carries a positive innovation margin `delta n`.  That receipt both
implies the nonzero innovation required by exact correction and turns the inverse-energy formula
into explicit gain and state-displacement bounds.  Exact target recovery, exact retention, rank
growth, and capacity are inherited from the recursive finite-stream theorem above.
-/
theorem exactFiniteSuppliedNovelPrefixStream_boundedLocalWrites
    [FiniteDimensional ℝ V]
    (newCue : ℕ → V) (target delta : ℕ → ℝ) (initial : V) (N : ℕ)
    (hdelta : ∀ n < N, 0 < delta n)
    (hmargin : ∀ n < N,
      delta n ≤ ‖protectedInnovation (exactPrefixBank newCue n) (newCue n)‖) :
    ((∀ k n, k < n → n ≤ N →
        priorReadout (exactPrefixRun newCue target initial n) (newCue k) = target k) ∧
      (∀ n < N,
        Module.finrank ℝ (protectedSpan (exactPrefixBank newCue (n + 1))) =
          Module.finrank ℝ (protectedSpan (exactPrefixBank newCue n)) + 1) ∧
      (∀ n < N, n + 1 ≤ Module.finrank ℝ V)) ∧
    (∀ n < N,
      |protectedInnovationCorrectionGain
          (exactPrefixBank newCue n) (exactPrefixRun newCue target initial n)
          (newCue n) (target n)| ≤
        |addressedTargetError (target n) (exactPrefixRun newCue target initial n)
          (newCue n)| / (delta n) ^ 2) ∧
    (∀ n < N,
      ‖exactPrefixRun newCue target initial (n + 1) -
          exactPrefixRun newCue target initial n‖ ≤
        |addressedTargetError (target n) (exactPrefixRun newCue target initial n)
          (newCue n)| / delta n) := by
  have hinnovation : ∀ n < N,
      protectedInnovation (exactPrefixBank newCue n) (newCue n) ≠ 0 := by
    intro n hn
    exact norm_pos_iff.mp ((hdelta n hn).trans_le (hmargin n hn))
  constructor
  · exact exactFiniteSuppliedNovelPrefixStream
      newCue target initial N hinnovation
  · constructor
    · intro n hn
      exact abs_protectedInnovationCorrectionGain_le
        (exactPrefixBank newCue n) (exactPrefixRun newCue target initial n)
        (newCue n) (target n) (delta n) (hdelta n hn) (hmargin n hn)
    · intro n hn
      rw [exactPrefixRun_succ]
      exact norm_protectedInnovationCorrection_sub_le
        (exactPrefixBank newCue n) (exactPrefixRun newCue target initial n)
        (newCue n) (target n) (delta n) (hdelta n hn) (hmargin n hn)

end ExactRecursiveStream

/-! ## Finite transaction dispositions from the existing receipt library -/

section FiniteTransactions

variable {Identity Learned Metadata Owner Physical : Type*}

/-- A restored disposition of the canonical transaction outcome contains the exact physical
equality receipt by construction. -/
theorem physical_eq_before_of_restored_kind
    {physicalBefore physicalObserved : Physical}
    (outcome : TransactionalGrowthOutcome
      (NurseryTxnState Identity Learned Metadata Owner) Physical
      physicalBefore physicalObserved)
    (hkind : outcome.kind = .restored) :
    physicalObserved = physicalBefore := by
  cases outcome with
  | committed logicalAfter => simp [TransactionalGrowthOutcome.kind] at hkind
  | restored logicalAfter receipt => exact receipt.exactRestore
  | quarantined logicalAfter => simp [TransactionalGrowthOutcome.kind] at hkind

/-- Over any finite family of canonical outcomes, the three dispositions are exhaustive, and the
restored branch alone carries enough evidence to derive physical equality. -/
theorem finiteTransactionalOutcomes_dispositions
    (physicalBefore physicalObserved : ℕ → Physical)
    (outcome : ∀ n, TransactionalGrowthOutcome
      (NurseryTxnState Identity Learned Metadata Owner) Physical
      (physicalBefore n) (physicalObserved n))
    (N : ℕ) :
    (∀ n < N,
      (outcome n).kind = .committed ∨
      (outcome n).kind = .restored ∨
      (outcome n).kind = .quarantined) ∧
    (∀ n < N, (outcome n).kind = .restored →
      physicalObserved n = physicalBefore n) := by
  constructor
  · intro n hn
    cases outcome n with
    | committed logicalAfter => exact Or.inl rfl
    | restored logicalAfter receipt => exact Or.inr (Or.inl rfl)
    | quarantined logicalAfter => exact Or.inr (Or.inr rfl)
  · intro n hn hkind
    exact physical_eq_before_of_restored_kind (outcome n) hkind

/-- A finite family of canonical abort settlements has exact logical rollback at every step; each
physical disposition is restored or quarantined, and restored implies the supplied physical states
are equal. -/
theorem finiteAbortSettlements_dispositions
    (base : ℕ → NurseryTxnState Identity Learned Metadata Owner)
    (owner : ℕ → Owner)
    (hfree : ∀ n, (base n).checkpoint.consequenceOwner = none)
    (physicalBefore physicalObserved : ℕ → Physical)
    (evidence : ∀ n, PhysicalRestoreEvidence (physicalBefore n) (physicalObserved n))
    (N : ℕ) :
    (∀ n < N,
      (settleAbort (base n) (owner n) (hfree n)
        (physicalBefore n) (physicalObserved n) (evidence n)).logicalState = base n) ∧
    (∀ n < N,
      let kind := (settleAbort (base n) (owner n) (hfree n)
        (physicalBefore n) (physicalObserved n) (evidence n)).kind
      kind = .restored ∨ kind = .quarantined) ∧
    (∀ n < N,
      (settleAbort (base n) (owner n) (hfree n)
        (physicalBefore n) (physicalObserved n) (evidence n)).kind = .restored →
      physicalObserved n = physicalBefore n) := by
  constructor
  · intro n hn
    exact settleAbort_logicalState_eq_base
      (base n) (owner n) (hfree n) (physicalBefore n) (physicalObserved n) (evidence n)
  · constructor
    · intro n hn
      cases evidence n with
      | exact receipt => exact Or.inl rfl
      | unavailable => exact Or.inr rfl
    · intro n hn hkind
      exact physical_eq_before_of_restored_kind
        (settleAbort (base n) (owner n) (hfree n)
          (physicalBefore n) (physicalObserved n) (evidence n)) hkind

end FiniteTransactions

/-! ## Unified finite-trace headline -/

section UnifiedFiniteTrace

variable {V Identity Metadata Owner : Type*}
  [NormedAddCommGroup V] [InnerProductSpace ℝ V] [FiniteDimensional ℝ V]

/-- End-to-end finite conditional composition for an accepted, durably committed trace.

The physical lane is a canonical certified-capital trace with accumulated energy budgets,
physical-versus-ideal work, a discrete-Grönwall endpoint shadow, cumulative forgetting, and a
nonuniform target envelope.  A supplied exact-prefix adapter identifies the ideal learned trace
and the physical protected-subspace observable with the recursive protected bank; from that
adapter, positive novelty margins derive retained targets, actual physical rank growth, capacity,
and bounded local exact writes.  Every indexed transaction is explicitly required to be
`committed`; mixed traces containing restored or quarantined steps are handled separately by
`finiteTransactionalOutcomes_dispositions` and do not earn unconditional rank-growth credit.

All adapters and per-step receipts remain premises.  This theorem neither manufactures them nor
turns a finite bound into an infinite-horizon convergence or hardware-conformance claim.  Unlike
the heterogeneous one-step gate, this finite headline deliberately specializes the ideal and
physical traces to one Hilbert carrier so that a metric shadow bound and recursive rank adapter can
be composed without postulating an unproved cross-substrate metric. -/
theorem physicalNursery_committedFiniteTrace
    (capitalMeasure energy : V → ℝ)
    (idealStep physicalStep : ℕ → V → V)
    (idealRun physicalRun : ℕ → V)
    (protectedQuery : V)
    (accounted : ℕ → PhysicalNursery.EnergyAccountedStep)
    (physicalWork idealWork bridgeWork forgettingBudget : ℕ → ℝ)
    (targetError factor defect : ℕ → ℝ)
    (h L localDefect : ℝ) (N : ℕ)
    (steps : ∀ n < N,
      CertifiedStep capitalMeasure (physicalRun n) (physicalRun (n + 1)))
    (henergy : ∀ n < N,
      energy (physicalRun (n + 1)) - energy (physicalRun n) ≤
        (accounted n).ledger.total)
    (hwork : ∀ n < N, physicalWork n ≤ idealWork n + bridgeWork n)
    (hforgetting : ∀ n < N,
      |priorReadout (physicalRun (n + 1)) protectedQuery -
        priorReadout (physicalRun n) protectedQuery| ≤ forgettingBudget n)
    (hinitial : physicalRun 0 = idealRun 0)
    (hidealRun : ∀ n, idealRun (n + 1) = idealStep n (idealRun n))
    (hphysicalRun : ∀ n, physicalRun (n + 1) = physicalStep n (physicalRun n))
    (himplementation : ∀ n,
      dist (physicalStep n (physicalRun n)) (idealStep n (physicalRun n)) ≤
        localDefect * h ^ 2)
    (hidealStable : ∀ n,
      dist (idealStep n (physicalRun n)) (idealStep n (idealRun n)) ≤
        (1 + h * L) * dist (physicalRun n) (idealRun n))
    (hh : 0 ≤ h) (hL : 0 ≤ L) (hlocalDefect : 0 ≤ localDefect)
    (hfactor : ∀ n < N, 0 ≤ factor n)
    (htarget : ∀ n < N,
      targetError (n + 1) ≤ factor n * targetError n + defect n)
    (newCue : ℕ → V) (target delta : ℕ → ℝ) (exactInitial : V)
    (hidealExact : ∀ n ≤ N,
      idealRun n = exactPrefixRun newCue target exactInitial n)
    (hdelta : ∀ n < N, 0 < delta n)
    (hmargin : ∀ n < N,
      delta n ≤ ‖protectedInnovation (exactPrefixBank newCue n) (newCue n)‖)
    (stateProtected : V → Submodule ℝ V)
    (hprotectedModel : ∀ n ≤ N,
      stateProtected (physicalRun n) = protectedSpan (exactPrefixBank newCue n))
    (outcome : ∀ n, TransactionalGrowthOutcome
      (NurseryTxnState Identity V Metadata Owner) V
      (physicalRun n) (physicalRun (n + 1)))
    (hcommitted : ∀ n < N, (outcome n).kind = .committed) :
    CapitalLegal capitalMeasure (physicalRun 0) (physicalRun N) ∧
      energy (physicalRun N) - energy (physicalRun 0) ≤
        PhysicalNursery.accumulatedWork (fun n => (accounted n).budget) N ∧
      PhysicalNursery.accumulatedWork physicalWork N ≤
        PhysicalNursery.accumulatedWork idealWork N +
          PhysicalNursery.accumulatedWork bridgeWork N ∧
      dist (physicalRun N) (idealRun N) ≤
        ((N : ℝ) * localDefect * h ^ 2) * Real.exp ((N : ℝ) * (h * L)) ∧
      |priorReadout (physicalRun N) protectedQuery -
        priorReadout (physicalRun 0) protectedQuery| ≤
          ∑ n ∈ Finset.range N, forgettingBudget n ∧
      targetError N ≤ targetErrorEnvelope (targetError 0) factor defect N ∧
      (∀ k n, k < n → n ≤ N →
        priorReadout (idealRun n) (newCue k) = target k) ∧
      (∀ n < N,
        Module.finrank ℝ (stateProtected (physicalRun (n + 1))) =
          Module.finrank ℝ (stateProtected (physicalRun n)) + 1) ∧
      (∀ n < N, n + 1 ≤ Module.finrank ℝ V) ∧
      (∀ n < N,
        |protectedInnovationCorrectionGain
            (exactPrefixBank newCue n) (exactPrefixRun newCue target exactInitial n)
            (newCue n) (target n)| ≤
          |addressedTargetError (target n) (exactPrefixRun newCue target exactInitial n)
            (newCue n)| / (delta n) ^ 2) ∧
      (∀ n < N,
        ‖exactPrefixRun newCue target exactInitial (n + 1) -
            exactPrefixRun newCue target exactInitial n‖ ≤
          |addressedTargetError (target n) (exactPrefixRun newCue target exactInitial n)
            (newCue n)| / delta n) ∧
      (∀ n < N, (outcome n).kind = .committed) := by
  have hcore := physicalNursery_finiteTrace_core
    capitalMeasure energy idealStep physicalStep idealRun physicalRun protectedQuery accounted
    physicalWork idealWork bridgeWork forgettingBudget targetError factor defect h L localDefect N
    steps henergy hwork hforgetting hinitial hidealRun hphysicalRun himplementation hidealStable
    hh hL hlocalDefect hfactor htarget
  have hexact := exactFiniteSuppliedNovelPrefixStream_boundedLocalWrites
    newCue target delta exactInitial N hdelta hmargin
  have hretention : ∀ k n, k < n → n ≤ N →
      priorReadout (idealRun n) (newCue k) = target k := by
    intro k n hkn hn
    rw [hidealExact n hn]
    exact hexact.1.1 k n hkn hn
  have hrank : ∀ n < N,
      Module.finrank ℝ (stateProtected (physicalRun (n + 1))) =
        Module.finrank ℝ (stateProtected (physicalRun n)) + 1 := by
    intro n hn
    rw [hprotectedModel (n + 1) (Nat.succ_le_of_lt hn),
      hprotectedModel n (Nat.le_of_lt hn)]
    exact hexact.1.2.1 n hn
  exact ⟨hcore.1, hcore.2.1, hcore.2.2.1, hcore.2.2.2.1,
    hcore.2.2.2.2.1, hcore.2.2.2.2.2, hretention, hrank,
    hexact.1.2.2, hexact.2.1, hexact.2.2, hcommitted⟩

end UnifiedFiniteTrace

/-! ## Bounded theorem-graph surface -/

/-- One registry row for the true composition capstone. The finite-horizon theorems remain
compiled and exported without multiplying headline nodes. -/
def node_physicalNurseryCertificateGate : NodeMeta :=
  { decl := ``physicalNurseryCertificateGate
    rung := 0
    kind := .proven
    root := .scaffold
    title := "PHYSICAL NURSERY CERTIFICATE GATE: primitive accepted evidence derives heterogeneous commit, stable native/path selection and residual sign, observed retention and strict target progress, actual protected-rank/richness/capital growth, and bounded energy/work; rejection rolls logical state back and requires an exact receipt for physical restoration, otherwise quarantine"
    paper := "PhysicalNurseryGrowthRefinement.lean; conditional composition over seven proved leaf APIs" }

end Foundation.Rung0.PhysicalNurseryGrowthRefinement
