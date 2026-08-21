/-
Rung 0 scratch candidate — CENTERED EP CONDITIONAL RESIDUAL DECOMPOSITION FOR A
PROTECTED TWO-SLOT UPDATE.

This file closes one precise algebraic seam and leaves the physical seams named.  A scalar
parameter moves a learned readout only along a supplied protected innovation.  Its previous/live
carrier is reciprocal because the forward functional is paired with its adjoint.  Exact
finite-ensemble equilibrium propagation supplies the loss derivative along that supplied path.

That derivative is NOT silently identified with the ridge-protected correction gain.  Their
gradient-descent mismatch is `epProtectedAlignmentResidual`.  The observed centered contrast is
also split, exactly, into finite-nudge, finite-settle, sampling, calibration, and observation
defects.  A projected physical direction adds a projection residual, and the final device write
adds a device residual.  The capstone is a conditional equality decomposition and a quantitative
norm bound.  It is not an unconditional physical-refinement theorem.  Exact equality with the
regularized update follows only from separately supplied zero-residual hypotheses.

SCOPE: finite Gibbs ensemble, supplied protected orthonormal family, supplied telemetry stages,
and a supplied physical write.  No theorem below proves settling, sampling concentration,
calibration, projection hardware, write conformance, nonzero innovation, protected-rank growth,
task success, delay acquisition, sequence discovery, continuum Langevin EP, or a deployed Nursery
event.  The retention/error corollary is conditional on the actual residual budget; it does not
turn that budget into a device certificate.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.ApproximateProtectedRetention
import Foundation.Rung0_Substrate.EngineRuntimeBridge
import Foundation.Rung0_Substrate.ReciprocalTwoSlotSuccessorRepresentation
import Foundation.Rung0_Substrate.RegularizedProtectedInnovation

namespace Foundation.Rung0

open Foundation.Meta

/-! ## 1. The protected scalar parameter inside a reciprocal two-slot carrier -/

section ProtectedTwoSlotPath

variable {ι V : Type*} [Fintype ι]
  [NormedAddCommGroup V] [InnerProductSpace ℝ V] [FiniteDimensional ℝ V]

/-- The learned vector `state` as a scalar readout functional. -/
noncomputable def learnedReadoutFunctional (state : V) : V →ₗ[ℝ] ℝ where
  toFun query := priorReadout state query
  map_add' x y := by simp [priorReadout, inner_add_right]
  map_smul' c x := by simp [priorReadout, real_inner_smul_right]

omit [FiniteDimensional ℝ V] in
@[simp]
theorem learnedReadoutFunctional_apply (state query : V) :
    learnedReadoutFunctional state query = priorReadout state query :=
  rfl

/-- An affine parameter path that writes only along the protected innovation. -/
noncomputable def protectedReadoutPath
    (cue : ι → V) (state newCue : V) (K : ℝ) : V :=
  protectedInnovationUpdate cue state newCue K

/-- The corresponding reciprocal previous/live carrier. -/
noncomputable def protectedTwoSlotCarrier
    (cue : ι → V) (state newCue : V) (K : ℝ) :
    (V × ℝ) →ₗ[ℝ] (V × ℝ) :=
  reciprocalTwoSlotBlock
    (learnedReadoutFunctional (protectedReadoutPath cue state newCue K))

/-- Every point of the scalar parameter path remains a reciprocal carrier. -/
theorem protectedTwoSlotCarrier_reciprocal
    (cue : ι → V) (state newCue : V) (K : ℝ) :
    TwoSlotReciprocal (protectedTwoSlotCarrier cue state newCue K) :=
  reciprocalTwoSlotBlock_reciprocal _

omit [FiniteDimensional ℝ V] in
/-- Moving the scalar parameter cannot change any old protected readout. -/
theorem protectedReadoutPath_preserves
    (cue : ι → V) (state newCue : V) (K : ℝ)
    (hcue : Orthonormal ℝ cue) (address : ι) :
    priorReadout (protectedReadoutPath cue state newCue K) (cue address) =
      priorReadout state (cue address) :=
  protectedInnovationUpdate_preserves_readout cue state newCue K hcue address

omit [FiniteDimensional ℝ V] in
/-- Pointwise affine form of the cross-slot coherence along the protected parameter. -/
theorem protectedTwoSlotCrossCoherence_apply
    (cue : ι → V) (state newCue : V) (K : ℝ) (x : V × ℝ) :
    twoSlotCrossCoherence
        (learnedReadoutFunctional (protectedReadoutPath cue state newCue K)) x =
      (priorReadout state x.1 +
          K * priorReadout (protectedInnovation cue newCue) x.1) * x.2 := by
  simp [twoSlotCrossCoherence, protectedReadoutPath, protectedInnovationUpdate,
    learnedReadoutFunctional, priorReadout, RCLike.inner_apply]
  rw [inner_add_left, real_inner_smul_left]
  ring

omit [FiniteDimensional ℝ V] in
/-- Exact derivative of one finite-ensemble cross-slot observable with respect to the protected
scalar parameter. -/
theorem protectedTwoSlotCrossCoherence_hasDerivAt
    (cue : ι → V) (state newCue : V) (x : V × ℝ) (K₀ : ℝ) :
    HasDerivAt
      (fun K => twoSlotCrossCoherence
        (learnedReadoutFunctional (protectedReadoutPath cue state newCue K)) x)
      (priorReadout (protectedInnovation cue newCue) x.1 * x.2) K₀ := by
  simp only [protectedTwoSlotCrossCoherence_apply]
  convert
    (((hasDerivAt_const K₀ (priorReadout state x.1)).add
      ((hasDerivAt_id K₀).mul_const
        (priorReadout (protectedInnovation cue newCue) x.1))).mul_const x.2) using 1
  all_goals ring

variable {κ : Type*} [Fintype κ] [Nonempty κ]

/-- Exact finite-temperature EP on the protected scalar path, paired with its two carrier facts.
The derivative is a thermal expected-loss derivative.  No equality to the regularized correction
gain is claimed here. -/
theorem protectedTwoSlot_finiteTempEP
    (β : ℝ) (cue : ι → V) (state newCue : V)
    (ensemble : κ → V × ℝ) (loss : κ → ℝ) (K₀ : ℝ)
    (hcue : Orthonormal ℝ cue) :
    let u := fun K i => twoSlotCrossCoherence
      (learnedReadoutFunctional (protectedReadoutPath cue state newCue K)) (ensemble i)
    let u' := fun i =>
      priorReadout (protectedInnovation cue newCue) (ensemble i).1 * (ensemble i).2
    (∀ K, TwoSlotReciprocal (protectedTwoSlotCarrier cue state newCue K)) ∧
      (∀ K address,
        priorReadout (protectedReadoutPath cue state newCue K) (cue address) =
          priorReadout state (cue address)) ∧
      HasDerivAt (fun K => gibbsMeanOf β (u K) loss)
        (-(deriv (fun nudge => gibbsMeanOf β
          (fun i => u K₀ i - nudge * loss i) u') 0)) K₀ := by
  dsimp only
  refine ⟨fun K => protectedTwoSlotCarrier_reciprocal cue state newCue K,
    fun K address => protectedReadoutPath_preserves cue state newCue K hcue address, ?_⟩
  exact finiteTempEP β
    (fun K i => twoSlotCrossCoherence
      (learnedReadoutFunctional (protectedReadoutPath cue state newCue K)) (ensemble i))
    (fun i => priorReadout (protectedInnovation cue newCue) (ensemble i).1 * (ensemble i).2)
    loss K₀
    (fun i => protectedTwoSlotCrossCoherence_hasDerivAt cue state newCue (ensemble i) K₀)

end ProtectedTwoSlotPath

/-! ## 2. Exact centered-contrast error ledger -/

section CenteredContrastLedger

variable {E : Type*}

/-- Difference between two centered contrasts.  Specialized names below record which physical
boundary the same algebraic difference represents. -/
noncomputable def centeredContrastDefect (nudge : ℝ)
    (upstreamMinus upstreamPlus downstreamMinus downstreamPlus : E → ℝ) (e : E) : ℝ :=
  centeredEPContrast nudge upstreamMinus upstreamPlus e -
    centeredEPContrast nudge downstreamMinus downstreamPlus e

noncomputable def centeredObservationError (nudge : ℝ)
    (measuredMinus measuredPlus calibratedMinus calibratedPlus : E → ℝ) (e : E) : ℝ :=
  centeredContrastDefect nudge measuredMinus measuredPlus calibratedMinus calibratedPlus e

noncomputable def centeredCalibrationError (nudge : ℝ)
    (calibratedMinus calibratedPlus sampledMinus sampledPlus : E → ℝ) (e : E) : ℝ :=
  centeredContrastDefect nudge calibratedMinus calibratedPlus sampledMinus sampledPlus e

noncomputable def centeredSamplingError (nudge : ℝ)
    (sampledMinus sampledPlus settledMinus settledPlus : E → ℝ) (e : E) : ℝ :=
  centeredContrastDefect nudge sampledMinus sampledPlus settledMinus settledPlus e

/-- Six-stage exact ledger.  `settled*` may be a finite-time population observable;
`equilibrium*` is the nominated exact finite-Gibbs observable. -/
theorem centeredEPContrast_full_decomposition (nudge : ℝ)
    (measuredMinus measuredPlus calibratedMinus calibratedPlus
      sampledMinus sampledPlus settledMinus settledPlus
      equilibriumMinus equilibriumPlus exactGradient : E → ℝ) (e : E) :
    centeredEPContrast nudge measuredMinus measuredPlus e =
      exactGradient e +
        centeredNudgeError nudge equilibriumMinus equilibriumPlus exactGradient e +
        centeredSettleError nudge settledMinus settledPlus equilibriumMinus equilibriumPlus e +
        centeredSamplingError nudge sampledMinus sampledPlus settledMinus settledPlus e +
        centeredCalibrationError nudge calibratedMinus calibratedPlus sampledMinus sampledPlus e +
        centeredObservationError nudge measuredMinus measuredPlus calibratedMinus calibratedPlus e := by
  simp only [centeredNudgeError, centeredSettleError, centeredSamplingError,
    centeredCalibrationError, centeredObservationError, centeredContrastDefect]
  ring

end CenteredContrastLedger

/-! A scalar telemetry record for the one-parameter protected path. -/

/-- Each pair is the minus/plus observable after one more physical correction stage.  Exact Gibbs
equilibria are derived from the finite ensemble and therefore are not supplied by this record. -/
structure CenteredEPScalarTelemetry where
  measuredMinus : ℝ
  measuredPlus : ℝ
  calibratedMinus : ℝ
  calibratedPlus : ℝ
  sampledMinus : ℝ
  sampledPlus : ℝ
  settledMinus : ℝ
  settledPlus : ℝ

noncomputable def scalarCenteredEPContrast (nudge minus plus : ℝ) : ℝ :=
  (minus - plus) / (2 * nudge)

noncomputable def scalarObservationError (nudge : ℝ)
    (trace : CenteredEPScalarTelemetry) : ℝ :=
  scalarCenteredEPContrast nudge trace.measuredMinus trace.measuredPlus -
    scalarCenteredEPContrast nudge trace.calibratedMinus trace.calibratedPlus

noncomputable def scalarCalibrationError (nudge : ℝ)
    (trace : CenteredEPScalarTelemetry) : ℝ :=
  scalarCenteredEPContrast nudge trace.calibratedMinus trace.calibratedPlus -
    scalarCenteredEPContrast nudge trace.sampledMinus trace.sampledPlus

noncomputable def scalarSamplingError (nudge : ℝ)
    (trace : CenteredEPScalarTelemetry) : ℝ :=
  scalarCenteredEPContrast nudge trace.sampledMinus trace.sampledPlus -
    scalarCenteredEPContrast nudge trace.settledMinus trace.settledPlus

noncomputable def scalarSettleError (nudge equilibriumMinus equilibriumPlus : ℝ)
    (trace : CenteredEPScalarTelemetry) : ℝ :=
  scalarCenteredEPContrast nudge trace.settledMinus trace.settledPlus -
    scalarCenteredEPContrast nudge equilibriumMinus equilibriumPlus

noncomputable def scalarNudgeError
    (nudge equilibriumMinus equilibriumPlus exactGradient : ℝ) : ℝ :=
  scalarCenteredEPContrast nudge equilibriumMinus equilibriumPlus - exactGradient

/-- Scalar specialization of the full telemetry ledger. -/
theorem scalarCenteredEPContrast_full_decomposition
    (nudge equilibriumMinus equilibriumPlus exactGradient : ℝ)
    (trace : CenteredEPScalarTelemetry) :
    scalarCenteredEPContrast nudge trace.measuredMinus trace.measuredPlus =
      exactGradient +
        scalarNudgeError nudge equilibriumMinus equilibriumPlus exactGradient +
        scalarSettleError nudge equilibriumMinus equilibriumPlus trace +
        scalarSamplingError nudge trace +
        scalarCalibrationError nudge trace +
        scalarObservationError nudge trace := by
  simp only [scalarNudgeError, scalarSettleError, scalarSamplingError,
    scalarCalibrationError, scalarObservationError]
  ring

/-! ## 3. From the scalar EP estimator to the protected vector write -/

section ProtectedUpdateRefinement

variable {ι V : Type*} [Fintype ι]
  [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- Mismatch between the exact gradient-descent gain and the ridge-protected correction gain.
This is the principal obstruction: finite-temperature EP minimizes its supplied expected loss,
whereas the protected update implements a supplied local target correction. -/
noncomputable def epProtectedAlignmentResidual
    (stepSize exactGradient idealGain : ℝ) : ℝ :=
  -stepSize * exactGradient - idealGain

/-- Vector error caused by applying the observed EP gain along an implemented direction rather
than the exact protected innovation. -/
noncomputable def epProjectionResidual
    (stepSize observedContrast : ℝ) (implementedDirection idealInnovation : V) : V :=
  (-stepSize * observedContrast) • (implementedDirection - idealInnovation)

/-- Difference between the actual device result and the nominal projected EP write. -/
noncomputable def epDeviceWriteResidual
    (before physicalAfter : V) (stepSize observedContrast : ℝ)
    (implementedDirection : V) : V :=
  physicalAfter - (before + (-stepSize * observedContrast) • implementedDirection)

/-- **Exact obstruction/refinement decomposition.**  The physical write differs from the ideal
regularized protected update by exactly seven named debts: device write, projection, EP-to-local
gain alignment, finite nudge, finite settling, finite sampling, calibration, and observation.

The five scalar estimator errors are passed separately rather than collapsed into an unexplained
epsilon.  Their asserted sum is the measured centered contrast identity; the previous theorem
constructs exactly such an identity from the physical telemetry stages. -/
theorem centeredEP_physicalUpdate_sub_regularizedProtectedUpdate
    (cue : ι → V) (before newCue physicalAfter implementedDirection : V)
    (target lambda stepSize measuredContrast exactGradient
      nudgeError settleError samplingError calibrationError observationError : ℝ)
    (hcontrast : measuredContrast = exactGradient + nudgeError + settleError +
      samplingError + calibrationError + observationError) :
    physicalAfter -
        regularizedProtectedInnovationUpdate cue before newCue target lambda =
      epDeviceWriteResidual before physicalAfter stepSize measuredContrast implementedDirection +
      epProjectionResidual stepSize measuredContrast implementedDirection
        (protectedInnovation cue newCue) +
      epProtectedAlignmentResidual stepSize exactGradient
          (regularizedProtectedInnovationGain cue before newCue target lambda) •
        protectedInnovation cue newCue +
      (-stepSize * nudgeError) • protectedInnovation cue newCue +
      (-stepSize * settleError) • protectedInnovation cue newCue +
      (-stepSize * samplingError) • protectedInnovation cue newCue +
      (-stepSize * calibrationError) • protectedInnovation cue newCue +
      (-stepSize * observationError) • protectedInnovation cue newCue := by
  rw [hcontrast]
  simp only [epDeviceWriteResidual, epProjectionResidual, epProtectedAlignmentResidual,
    regularizedProtectedInnovationUpdate, protectedInnovationUpdate]
  module

omit [InnerProductSpace ℝ V] in
/-- Eight-term triangle inequality in the association used by the refinement ledger. -/
theorem norm_eight_add_le (a b c d e f g h : V) :
    ‖a + b + c + d + e + f + g + h‖ ≤
      ‖a‖ + ‖b‖ + ‖c‖ + ‖d‖ + ‖e‖ + ‖f‖ + ‖g‖ + ‖h‖ := by
  calc
    ‖a + b + c + d + e + f + g + h‖ ≤
        ‖a + b + c + d + e + f + g‖ + ‖h‖ := norm_add_le _ _
    _ ≤ (‖a + b + c + d + e + f‖ + ‖g‖) + ‖h‖ := by
      gcongr
      exact norm_add_le _ _
    _ ≤ ((‖a + b + c + d + e‖ + ‖f‖) + ‖g‖) + ‖h‖ := by
      gcongr
      exact norm_add_le _ _
    _ ≤ (((‖a + b + c + d‖ + ‖e‖) + ‖f‖) + ‖g‖) + ‖h‖ := by
      gcongr
      exact norm_add_le _ _
    _ ≤ ((((‖a + b + c‖ + ‖d‖) + ‖e‖) + ‖f‖) + ‖g‖) + ‖h‖ := by
      gcongr
      exact norm_add_le _ _
    _ ≤ (((((‖a + b‖ + ‖c‖) + ‖d‖) + ‖e‖) + ‖f‖) + ‖g‖) + ‖h‖ := by
      gcongr
      exact norm_add_le _ _
    _ ≤ ‖a‖ + ‖b‖ + ‖c‖ + ‖d‖ + ‖e‖ + ‖f‖ + ‖g‖ + ‖h‖ := by
      gcongr
      exact norm_add_le _ _

/-- Quantitative form of the exact decomposition.  Each physical debt keeps its own coefficient. -/
theorem norm_centeredEP_physicalUpdate_sub_regularizedProtectedUpdate_le
    (cue : ι → V) (before newCue physicalAfter implementedDirection : V)
    (target lambda stepSize measuredContrast exactGradient
      nudgeError settleError samplingError calibrationError observationError : ℝ)
    (hcontrast : measuredContrast = exactGradient + nudgeError + settleError +
      samplingError + calibrationError + observationError) :
    ‖physicalAfter -
        regularizedProtectedInnovationUpdate cue before newCue target lambda‖ ≤
      ‖epDeviceWriteResidual before physicalAfter stepSize measuredContrast
          implementedDirection‖ +
      |stepSize * measuredContrast| *
        ‖implementedDirection - protectedInnovation cue newCue‖ +
      |epProtectedAlignmentResidual stepSize exactGradient
          (regularizedProtectedInnovationGain cue before newCue target lambda)| *
        ‖protectedInnovation cue newCue‖ +
      |stepSize| *
        (|nudgeError| + |settleError| + |samplingError| +
          |calibrationError| + |observationError|) *
        ‖protectedInnovation cue newCue‖ := by
  rw [centeredEP_physicalUpdate_sub_regularizedProtectedUpdate cue before newCue
    physicalAfter implementedDirection target lambda stepSize measuredContrast exactGradient
    nudgeError settleError samplingError calibrationError observationError hcontrast]
  refine (norm_eight_add_le
    (epDeviceWriteResidual before physicalAfter stepSize measuredContrast implementedDirection)
    (epProjectionResidual stepSize measuredContrast implementedDirection
      (protectedInnovation cue newCue))
    (epProtectedAlignmentResidual stepSize exactGradient
        (regularizedProtectedInnovationGain cue before newCue target lambda) •
      protectedInnovation cue newCue)
    ((-stepSize * nudgeError) • protectedInnovation cue newCue)
    ((-stepSize * settleError) • protectedInnovation cue newCue)
    ((-stepSize * samplingError) • protectedInnovation cue newCue)
    ((-stepSize * calibrationError) • protectedInnovation cue newCue)
    ((-stepSize * observationError) • protectedInnovation cue newCue)).trans_eq ?_
  simp only [epProjectionResidual, norm_smul, Real.norm_eq_abs, abs_neg, abs_mul]
  ring

/-- The total state-refinement budget exposed by the centered-EP ledger. -/
noncomputable def centeredEPRefinementBudget
    (cue : ι → V) (before newCue physicalAfter implementedDirection : V)
    (target lambda stepSize measuredContrast exactGradient
      nudgeError settleError samplingError calibrationError observationError : ℝ) : ℝ :=
  ‖epDeviceWriteResidual before physicalAfter stepSize measuredContrast
      implementedDirection‖ +
  |stepSize * measuredContrast| *
    ‖implementedDirection - protectedInnovation cue newCue‖ +
  |epProtectedAlignmentResidual stepSize exactGradient
      (regularizedProtectedInnovationGain cue before newCue target lambda)| *
    ‖protectedInnovation cue newCue‖ +
  |stepSize| *
    (|nudgeError| + |settleError| + |samplingError| +
      |calibrationError| + |observationError|) *
    ‖protectedInnovation cue newCue‖

/-- Once the residual budget is established, the existing physical-Nursery leaf laws convert it
into protected-memory retention and the ridge target-error envelope. -/
theorem centeredEP_protectedRetention_and_targetError_le
    (cue : ι → V) (before newCue physicalAfter implementedDirection : V)
    (target lambda stepSize measuredContrast exactGradient
      nudgeError settleError samplingError calibrationError observationError : ℝ)
    (hcue : Orthonormal ℝ cue) (hlambda : 0 < lambda)
    (hcontrast : measuredContrast = exactGradient + nudgeError + settleError +
      samplingError + calibrationError + observationError) :
    (∀ address,
      |priorReadout physicalAfter (cue address) - priorReadout before (cue address)| ≤
        centeredEPRefinementBudget cue before newCue physicalAfter implementedDirection
          target lambda stepSize measuredContrast exactGradient nudgeError settleError
          samplingError calibrationError observationError * ‖cue address‖) ∧
    |addressedTargetError target physicalAfter newCue| ≤
      (lambda / (‖protectedInnovation cue newCue‖ ^ 2 + lambda)) *
          |addressedTargetError target before newCue| +
        centeredEPRefinementBudget cue before newCue physicalAfter implementedDirection
          target lambda stepSize measuredContrast exactGradient nudgeError settleError
          samplingError calibrationError observationError * ‖newCue‖ := by
  have hrefine :=
    norm_centeredEP_physicalUpdate_sub_regularizedProtectedUpdate_le
      cue before newCue physicalAfter implementedDirection target lambda stepSize
      measuredContrast exactGradient nudgeError settleError samplingError calibrationError
      observationError hcontrast
  change ‖physicalAfter -
      regularizedProtectedInnovationUpdate cue before newCue target lambda‖ ≤
    centeredEPRefinementBudget cue before newCue physicalAfter implementedDirection
      target lambda stepSize measuredContrast exactGradient nudgeError settleError samplingError
      calibrationError observationError at hrefine
  constructor
  · intro address
    exact PhysicalNursery.approximateProtectedRetention
      cue before newCue physicalAfter target lambda
      (centeredEPRefinementBudget cue before newCue physicalAfter implementedDirection
        target lambda stepSize measuredContrast exactGradient nudgeError settleError samplingError
        calibrationError observationError)
      hcue hrefine address
  · exact PhysicalNursery.physicalTargetError_le_regularizedFactor_add
      cue before newCue physicalAfter target lambda
      (centeredEPRefinementBudget cue before newCue physicalAfter implementedDirection
        target lambda stepSize measuredContrast exactGradient nudgeError settleError samplingError
        calibrationError observationError)
      hcue hlambda hrefine

/-- Conditional zero-residual corollary.  Equality is earned only when the observed contrast is the
exact gradient, the exact gradient has the separately supplied ridge-gain alignment, and the
physical write follows the exact protected direction. -/
theorem centeredEP_exactRefinement_of_zeroResiduals
    (cue : ι → V) (before newCue physicalAfter : V)
    (target lambda stepSize measuredContrast exactGradient : ℝ)
    (hcontrast : measuredContrast = exactGradient)
    (halign : -stepSize * exactGradient =
      regularizedProtectedInnovationGain cue before newCue target lambda)
    (hwrite : physicalAfter =
      before + (-stepSize * measuredContrast) • protectedInnovation cue newCue) :
    physicalAfter =
      regularizedProtectedInnovationUpdate cue before newCue target lambda := by
  rw [hwrite, hcontrast, halign]
  rfl

variable {κ : Type*} [Fintype κ] [Nonempty κ] [FiniteDimensional ℝ V]

/-- **Centered finite-temperature EP conditional residual decomposition.**

For the reciprocal two-slot energy parameterized along the protected innovation, exact finite-Gibbs
EP identifies the zero-nudge expected-loss gradient.  Supplied physical telemetry then gives the
exact residual equation and quantitative bound below relative to the ridge-protected addressed
update.  The `epProtectedAlignmentResidual` remains unless a separate receipt shows that gradient
descent on the supplied thermal loss implements the desired ridge correction.  Nothing in this
statement supplies or bounds any physical residual, establishes nonzero novelty, grows protected
rank, or proves task success. -/
theorem centeredFiniteTempEP_conditionalResidualDecomposition
    (β nudge : ℝ) (cue : ι → V) (before newCue : V)
    (ensemble : κ → V × ℝ) (loss : κ → ℝ) (K₀ : ℝ)
    (trace : CenteredEPScalarTelemetry)
    (physicalAfter implementedDirection : V)
    (target lambda stepSize : ℝ) (hcue : Orthonormal ℝ cue) :
    let u := fun K i => twoSlotCrossCoherence
      (learnedReadoutFunctional (protectedReadoutPath cue before newCue K)) (ensemble i)
    let u' := fun i =>
      priorReadout (protectedInnovation cue newCue) (ensemble i).1 * (ensemble i).2
    let exactGradient :=
      -(deriv (fun signedNudge =>
        gibbsMeanOf β (fun i => u K₀ i - signedNudge * loss i) u') 0)
    let equilibriumMinus :=
      gibbsMeanOf β (fun i => u K₀ i + nudge * loss i) u'
    let equilibriumPlus :=
      gibbsMeanOf β (fun i => u K₀ i - nudge * loss i) u'
    let measuredContrast :=
      scalarCenteredEPContrast nudge trace.measuredMinus trace.measuredPlus
    let nudgeError :=
      scalarNudgeError nudge equilibriumMinus equilibriumPlus exactGradient
    let settleError :=
      scalarSettleError nudge equilibriumMinus equilibriumPlus trace
    let samplingError := scalarSamplingError nudge trace
    let calibrationError := scalarCalibrationError nudge trace
    let observationError := scalarObservationError nudge trace
    (∀ K, TwoSlotReciprocal (protectedTwoSlotCarrier cue before newCue K)) ∧
    (∀ K address,
      priorReadout (protectedReadoutPath cue before newCue K) (cue address) =
        priorReadout before (cue address)) ∧
    HasDerivAt (fun K => gibbsMeanOf β (u K) loss) exactGradient K₀ ∧
    physicalAfter -
        regularizedProtectedInnovationUpdate cue before newCue target lambda =
      epDeviceWriteResidual before physicalAfter stepSize measuredContrast
          implementedDirection +
      epProjectionResidual stepSize measuredContrast implementedDirection
        (protectedInnovation cue newCue) +
      epProtectedAlignmentResidual stepSize exactGradient
          (regularizedProtectedInnovationGain cue before newCue target lambda) •
        protectedInnovation cue newCue +
      (-stepSize * nudgeError) • protectedInnovation cue newCue +
      (-stepSize * settleError) • protectedInnovation cue newCue +
      (-stepSize * samplingError) • protectedInnovation cue newCue +
      (-stepSize * calibrationError) • protectedInnovation cue newCue +
      (-stepSize * observationError) • protectedInnovation cue newCue ∧
    ‖physicalAfter -
        regularizedProtectedInnovationUpdate cue before newCue target lambda‖ ≤
      ‖epDeviceWriteResidual before physicalAfter stepSize measuredContrast
          implementedDirection‖ +
      |stepSize * measuredContrast| *
        ‖implementedDirection - protectedInnovation cue newCue‖ +
      |epProtectedAlignmentResidual stepSize exactGradient
          (regularizedProtectedInnovationGain cue before newCue target lambda)| *
        ‖protectedInnovation cue newCue‖ +
      |stepSize| *
        (|nudgeError| + |settleError| + |samplingError| +
          |calibrationError| + |observationError|) *
        ‖protectedInnovation cue newCue‖ := by
  dsimp only
  have hep := protectedTwoSlot_finiteTempEP
    β cue before newCue ensemble loss K₀ hcue
  refine ⟨hep.1, hep.2.1, hep.2.2, ?_, ?_⟩
  · apply centeredEP_physicalUpdate_sub_regularizedProtectedUpdate
    exact scalarCenteredEPContrast_full_decomposition
      nudge
      (gibbsMeanOf β
        (fun i =>
          twoSlotCrossCoherence
              (learnedReadoutFunctional
                (protectedReadoutPath cue before newCue K₀)) (ensemble i) +
            nudge * loss i)
        (fun i =>
          priorReadout (protectedInnovation cue newCue) (ensemble i).1 * (ensemble i).2))
      (gibbsMeanOf β
        (fun i =>
          twoSlotCrossCoherence
              (learnedReadoutFunctional
                (protectedReadoutPath cue before newCue K₀)) (ensemble i) -
            nudge * loss i)
        (fun i =>
          priorReadout (protectedInnovation cue newCue) (ensemble i).1 * (ensemble i).2))
      (-(deriv (fun signedNudge =>
        gibbsMeanOf β
          (fun i =>
            twoSlotCrossCoherence
                (learnedReadoutFunctional
                  (protectedReadoutPath cue before newCue K₀)) (ensemble i) -
              signedNudge * loss i)
          (fun i =>
            priorReadout (protectedInnovation cue newCue) (ensemble i).1 * (ensemble i).2)) 0))
      trace
  · apply norm_centeredEP_physicalUpdate_sub_regularizedProtectedUpdate_le
    exact scalarCenteredEPContrast_full_decomposition
      nudge
      (gibbsMeanOf β
        (fun i =>
          twoSlotCrossCoherence
              (learnedReadoutFunctional
                (protectedReadoutPath cue before newCue K₀)) (ensemble i) +
            nudge * loss i)
        (fun i =>
          priorReadout (protectedInnovation cue newCue) (ensemble i).1 * (ensemble i).2))
      (gibbsMeanOf β
        (fun i =>
          twoSlotCrossCoherence
              (learnedReadoutFunctional
                (protectedReadoutPath cue before newCue K₀)) (ensemble i) -
            nudge * loss i)
        (fun i =>
          priorReadout (protectedInnovation cue newCue) (ensemble i).1 * (ensemble i).2))
      (-(deriv (fun signedNudge =>
        gibbsMeanOf β
          (fun i =>
            twoSlotCrossCoherence
                (learnedReadoutFunctional
                  (protectedReadoutPath cue before newCue K₀)) (ensemble i) -
              signedNudge * loss i)
          (fun i =>
            priorReadout (protectedInnovation cue newCue) (ensemble i).1 * (ensemble i).2)) 0))
      trace

end ProtectedUpdateRefinement

/-! ### Scratch theorem-graph records — no registration or credit -/

def node_protectedTwoSlot_finiteTempEP : NodeMeta :=
  { decl := ``protectedTwoSlot_finiteTempEP
    rung := 0
    kind := .proven
    title := "PROTECTED RECIPROCAL EP PATH: exact finite-Gibbs EP differentiates a scalar path along protected innovation while every carrier remains reciprocal and every supplied old readout is fixed; no physical settle or gain-alignment claim"
    paper := "CenteredEPRefinesTwoSlotProtectedUpdate.lean; FiniteTempEP.lean; ReciprocalTwoSlotSuccessorRepresentation.lean" }

def node_centeredFiniteTempEP_conditionalResidualDecomposition : NodeMeta :=
  { decl := ``centeredFiniteTempEP_conditionalResidualDecomposition
    rung := 0
    kind := .proven
    title := "CENTERED EP CONDITIONAL RESIDUAL DECOMPOSITION: exact finite-Gibbs derivative plus supplied telemetry gives an exact identity and norm budget with separate alignment, nudge, settle, sampling, calibration, observation, projection, and device-write debts; no residual bound, novelty, rank-growth, or task theorem"
    paper := "CenteredEPRefinesTwoSlotProtectedUpdate.lean; EngineRuntimeBridge.lean; ApproximateProtectedRetention.lean" }

end Foundation.Rung0
