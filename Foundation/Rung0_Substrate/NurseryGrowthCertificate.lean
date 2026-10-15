/-
Rung 0 scratch — data carried by a proof-carrying physical Nursery event.

The certificate is deliberately finite and quantitative.  It does not claim that any device can
produce the required bounds.  A later bridge must bind each field to measurements and dynamics.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CertifiedCoherenceGrowth

namespace Foundation.Rung0.PhysicalNursery

open Foundation.Meta CertifiedCoherenceGrowth

/-! ## Ideal protected-learning request and certificate -/

variable {Iota V : Type*} [Fintype Iota]
  [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- A finite protected-learning request.  The protected bank and positive ridge are supplied. -/
structure LearningRequest (Iota V : Type*) [Fintype Iota]
    [NormedAddCommGroup V] [InnerProductSpace ℝ V] where
  cue : Iota → V
  cueOrthonormal : Orthonormal ℝ cue
  newCue : V
  target : ℝ
  lambda : ℝ
  lambdaPositive : 0 < lambda

noncomputable def LearningRequest.idealAfter
    (request : LearningRequest Iota V) (before : V) : V :=
  regularizedProtectedInnovationUpdate request.cue before request.newCue
    request.target request.lambda

/-- Proof object for the exact ideal ridge step.  Strict progress is conditional on both a
nonzero innovation and a nonzero current target error. -/
structure IdealGrowthCertificate
    (request : LearningRequest Iota V) (before after : V) : Prop where
  realizesIdealUpdate : after = request.idealAfter before
  preservesProtected : ∀ address,
    priorReadout after (request.cue address) =
      priorReadout before (request.cue address)
  exactResidualLaw :
    addressedTargetError request.target after request.newCue =
      (request.lambda /
        (‖protectedInnovation request.cue request.newCue‖ ^ 2 + request.lambda)) *
      addressedTargetError request.target before request.newCue
  boundedDisplacement :
    ‖after - before‖ ≤
      (|addressedTargetError request.target before request.newCue| / request.lambda) *
        ‖protectedInnovation request.cue request.newCue‖
  taskFitNondecreasing :
    taskFitScore request.target request.newCue before ≤
      taskFitScore request.target request.newCue after
  taskFitStrictOfNovelError :
    protectedInnovation request.cue request.newCue ≠ 0 →
      addressedTargetError request.target before request.newCue ≠ 0 →
      taskFitScore request.target request.newCue before <
        taskFitScore request.target request.newCue after

/-- The already-landed protected-innovation theorems construct the ideal certificate. -/
theorem idealGrowthCertificate
    (request : LearningRequest Iota V) (before : V) :
    IdealGrowthCertificate request before (request.idealAfter before) := by
  constructor
  · rfl
  · intro address
    exact regularizedProtectedInnovationUpdate_preserves_readout
      request.cue before request.newCue request.target request.lambda
      request.cueOrthonormal address
  · exact addressedTargetError_after_regularizedProtectedInnovation
      request.cue before request.newCue request.target request.lambda
      request.cueOrthonormal request.lambdaPositive
  · exact norm_regularizedProtectedInnovationUpdate_sub_le
      request.cue before request.newCue request.target request.lambda
      request.lambdaPositive
  · exact regularizedProtectedInnovation_taskFitScore_nondec
      request.cue before request.newCue request.target request.lambda
      request.cueOrthonormal request.lambdaPositive
  · intro hinnovation herror
    exact regularizedProtectedInnovation_taskFitScore_strict
      request.cue before request.newCue request.target request.lambda
      request.cueOrthonormal request.lambdaPositive hinnovation herror

/-! ## Exact ideal-limit correction under a novelty margin -/

/-- A positive innovation-norm margin bounds the inverse-energy gain used by the exact protected
correction. -/
theorem abs_protectedInnovationCorrectionGain_le
    (cue : Iota → V) (state newCue : V) (target delta : ℝ)
    (hdelta : 0 < delta)
    (hmargin : delta ≤ ‖protectedInnovation cue newCue‖) :
    |protectedInnovationCorrectionGain cue state newCue target| ≤
      |addressedTargetError target state newCue| / delta ^ 2 := by
  have hdeltasq : 0 < delta ^ 2 := sq_pos_of_pos hdelta
  have hsquares : delta ^ 2 ≤ ‖protectedInnovation cue newCue‖ ^ 2 := by
    nlinarith [norm_nonneg (protectedInnovation cue newCue)]
  have hsqabs : |‖protectedInnovation cue newCue‖ ^ 2| =
      ‖protectedInnovation cue newCue‖ ^ 2 :=
    abs_of_nonneg (sq_nonneg _)
  rw [protectedInnovationCorrectionGain, abs_div, hsqabs]
  exact div_le_div_of_nonneg_left (abs_nonneg _) hdeltasq hsquares

/-- The same novelty margin bounds exact-correction displacement by `|error| / delta`. -/
theorem norm_protectedInnovationCorrection_sub_le
    (cue : Iota → V) (state newCue : V) (target delta : ℝ)
    (hdelta : 0 < delta)
    (hmargin : delta ≤ ‖protectedInnovation cue newCue‖) :
    ‖protectedInnovationCorrection cue state newCue target - state‖ ≤
      |addressedTargetError target state newCue| / delta := by
  have hnorm : 0 < ‖protectedInnovation cue newCue‖ := hdelta.trans_le hmargin
  have hnormne : ‖protectedInnovation cue newCue‖ ≠ 0 := ne_of_gt hnorm
  rw [protectedInnovationCorrection, protectedInnovationUpdate]
  calc
    ‖state + protectedInnovationCorrectionGain cue state newCue target •
          protectedInnovation cue newCue - state‖ =
        |protectedInnovationCorrectionGain cue state newCue target| *
          ‖protectedInnovation cue newCue‖ := by
      rw [add_sub_cancel_left, norm_smul, Real.norm_eq_abs]
    _ = |addressedTargetError target state newCue| /
          ‖protectedInnovation cue newCue‖ := by
      have hsqabs : |‖protectedInnovation cue newCue‖ ^ 2| =
          ‖protectedInnovation cue newCue‖ ^ 2 :=
        abs_of_nonneg (sq_nonneg _)
      rw [protectedInnovationCorrectionGain, abs_div, hsqabs]
      field_simp
      simp only [addressedTargetError]
    _ ≤ |addressedTargetError target state newCue| / delta :=
      div_le_div_of_nonneg_left (abs_nonneg _) hdelta hmargin

/-- Exact protected one-step learning is available in the zero-device-error idealization when a
strict novelty margin keeps the inverse-energy write bounded. -/
theorem exactIdealGrowth_of_innovationMargin
    (cue : Iota → V) (state newCue : V) (target delta : ℝ)
    (hcue : Orthonormal ℝ cue)
    (hdelta : 0 < delta)
    (hmargin : delta ≤ ‖protectedInnovation cue newCue‖) :
    (∀ address,
      priorReadout (protectedInnovationCorrection cue state newCue target) (cue address) =
        priorReadout state (cue address)) ∧
      priorReadout (protectedInnovationCorrection cue state newCue target) newCue = target ∧
      ‖protectedInnovationCorrection cue state newCue target - state‖ ≤
        |addressedTargetError target state newCue| / delta := by
  have hinnovation : protectedInnovation cue newCue ≠ 0 := by
    exact norm_ne_zero_iff.mp (ne_of_gt (hdelta.trans_le hmargin))
  rcases protectedInnovationCorrection_two_phase
    cue state newCue target hcue hinnovation with ⟨hprotect, hexact⟩
  exact ⟨hprotect, hexact,
    norm_protectedInnovationCorrection_sub_le
      cue state newCue target delta hdelta hmargin⟩

/-- A robust interval certificate for the two physical coherence sectors.

`phase*` and `richness*` are measured centers.  The epsilons bound absolute observation error.
The robust product margin compares the worst permitted old capital to the worst permitted new
capital. -/
structure CoherenceIntervalCertificate where
  phaseBefore : ℝ
  richnessBefore : ℝ
  phaseAfter : ℝ
  richnessAfter : ℝ
  phaseErrorBefore : ℝ
  richnessErrorBefore : ℝ
  phaseErrorAfter : ℝ
  richnessErrorAfter : ℝ
  errors_nonnegative :
    0 ≤ phaseErrorBefore ∧ 0 ≤ richnessErrorBefore ∧
      0 ≤ phaseErrorAfter ∧ 0 ≤ richnessErrorAfter
  lowerAfter_nonnegative :
    0 ≤ phaseAfter - phaseErrorAfter ∧
      0 ≤ richnessAfter - richnessErrorAfter
  robustCapitalMargin :
    (phaseBefore + phaseErrorBefore) * (richnessBefore + richnessErrorBefore) ≤
      (phaseAfter - phaseErrorAfter) * (richnessAfter - richnessErrorAfter)

/-- Absolute observation-error receipts place a true scalar inside its measured interval. -/
theorem mem_measurementInterval {actual measured epsilon : ℝ}
    (herror : |measured - actual| ≤ epsilon) :
    measured - epsilon ≤ actual ∧ actual ≤ measured + epsilon := by
  constructor
  · have h := (abs_le.mp herror).2
    linarith
  · have h := (abs_le.mp herror).1
    linarith

/-- Scalar form of the robust interval theorem, kept separate so physical bridges can instantiate
their own state and observation maps without changing the arithmetic proof. -/
theorem robustMeasuredCapital_nondec
    (Ibefore rBefore Iafter rAfter : ℝ)
    (certificate : CoherenceIntervalCertificate)
    (hIbefore : |certificate.phaseBefore - Ibefore| ≤ certificate.phaseErrorBefore)
    (hrBefore : |certificate.richnessBefore - rBefore| ≤ certificate.richnessErrorBefore)
    (hIafter : |certificate.phaseAfter - Iafter| ≤ certificate.phaseErrorAfter)
    (hrAfter : |certificate.richnessAfter - rAfter| ≤ certificate.richnessErrorAfter)
    (hsectorBefore : 0 ≤ Ibefore ∧ 0 ≤ rBefore) :
    Ibefore * rBefore ≤ Iafter * rAfter := by
  have hIbounds := mem_measurementInterval hIbefore
  have hrBounds := mem_measurementInterval hrBefore
  have hIaBounds := mem_measurementInterval hIafter
  have hraBounds := mem_measurementInterval hrAfter
  have hUpperI : 0 ≤ certificate.phaseBefore + certificate.phaseErrorBefore :=
    hsectorBefore.1.trans hIbounds.2
  have hLowerI : 0 ≤ certificate.phaseAfter - certificate.phaseErrorAfter :=
    certificate.lowerAfter_nonnegative.1
  have hLowerR : 0 ≤ certificate.richnessAfter - certificate.richnessErrorAfter :=
    certificate.lowerAfter_nonnegative.2
  have hBefore :
      Ibefore * rBefore ≤
        (certificate.phaseBefore + certificate.phaseErrorBefore) *
          (certificate.richnessBefore + certificate.richnessErrorBefore) := by
    exact mul_le_mul hIbounds.2 hrBounds.2 hsectorBefore.2 hUpperI
  have hAfter :
      (certificate.phaseAfter - certificate.phaseErrorAfter) *
          (certificate.richnessAfter - certificate.richnessErrorAfter) ≤
        Iafter * rAfter := by
    exact mul_le_mul hIaBounds.1 hraBounds.1 hLowerR (hLowerI.trans hIaBounds.1)
  exact hBefore.trans (certificate.robustCapitalMargin.trans hAfter)

/-- State-valued wrapper: a robust interval receipt produces a canonical certified coherence
step for arbitrary substrate states. -/
theorem coherenceIntervalCertificate_certifiedStep
    {S : Type*} (phaseAlignment structuralRichness : S → ℝ)
    (before after : S) (certificate : CoherenceIntervalCertificate)
    (hIbefore : |certificate.phaseBefore - phaseAlignment before| ≤
      certificate.phaseErrorBefore)
    (hrBefore : |certificate.richnessBefore - structuralRichness before| ≤
      certificate.richnessErrorBefore)
    (hIafter : |certificate.phaseAfter - phaseAlignment after| ≤
      certificate.phaseErrorAfter)
    (hrAfter : |certificate.richnessAfter - structuralRichness after| ≤
      certificate.richnessErrorAfter)
    (hsectorBefore : 0 ≤ phaseAlignment before ∧ 0 ≤ structuralRichness before) :
    CertifiedStep (stateCapital phaseAlignment structuralRichness) before after := by
  apply CertifiedStep.commit
  exact robustMeasuredCapital_nondec
    (phaseAlignment before) (structuralRichness before)
    (phaseAlignment after) (structuralRichness after)
    certificate hIbefore hrBefore hIafter hrAfter hsectorBefore

/-! ## Bounded theorem-graph surface -/

def node_coherenceIntervalCertificate_certifiedStep : NodeMeta :=
  { decl := ``coherenceIntervalCertificate_certifiedStep
    rung := 0
    kind := .proven
    root := .controller
    imports := ["receipt: PhysicalNursery.CoherenceIntervalCertificate"]
    title := "ROBUST MEASURED CAPITAL CERTIFICATE: supplied interval-error bounds and a robust product margin produce a capital-legal state step; no device, measurement calibration, or universal physical monotonicity is inferred"
    paper := "NurseryGrowthCertificate.lean; conditional physical Nursery bridge" }

end Foundation.Rung0.PhysicalNursery
