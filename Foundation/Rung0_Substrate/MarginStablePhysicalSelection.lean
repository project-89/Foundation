/-
Rung 0 scratch — physical score-error receipts routed through the R28 winner-margin laws.

Margins and Lipschitz/error bounds are supplied before selection.  No threshold is learned from
R27/R28, and lack of a margin remains an abstention condition.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.SelectionFlowCommutation

namespace Foundation.Rung0.PhysicalNursery

open Foundation.Meta

variable {Candidate DeviceState : Type*} [PseudoMetricSpace DeviceState]

/-- A score sensitivity bound plus a state-shadowing receipt yields the uniform score perturbation
consumed by the canonical top-one theorem. -/
theorem uniformScorePerturbation_of_stateError
    (score : DeviceState → Candidate → ℝ)
    (ideal physical : DeviceState) (scoreLipschitz stateError : ℝ)
    (hscoreLipschitz : ∀ candidate,
      |score physical candidate - score ideal candidate| ≤
        scoreLipschitz * dist physical ideal)
    (hstate : dist physical ideal ≤ stateError)
    (hL : 0 ≤ scoreLipschitz) :
    UniformScorePerturbation (score ideal) (score physical)
      (scoreLipschitz * stateError) := by
  intro candidate
  exact (hscoreLipschitz candidate).trans
    (mul_le_mul_of_nonneg_left hstate hL)

/-- Physical and ideal selectors agree whenever the ideal winner has the explicit twice-error
margin required by `TopOneMarginStability`. -/
theorem physicalSelector_eq_ideal_of_stateError
    (select : (Candidate → ℝ) → Candidate)
    (hselect : ∀ s, IsTopOne s (select s))
    (score : DeviceState → Candidate → ℝ)
    (ideal physical : DeviceState) (winner : Candidate)
    (scoreLipschitz stateError : ℝ)
    (hmargin : HasWinnerMargin (score ideal) winner (scoreLipschitz * stateError))
    (hscoreLipschitz : ∀ candidate,
      |score physical candidate - score ideal candidate| ≤
        scoreLipschitz * dist physical ideal)
    (hstate : dist physical ideal ≤ stateError)
    (hL : 0 ≤ scoreLipschitz) :
    select (score physical) = select (score ideal) := by
  exact (topOneSelector_invariant select hselect
    (score ideal) (score physical) winner (scoreLipschitz * stateError)
    hmargin
    (uniformScorePerturbation_of_stateError score ideal physical
      scoreLipschitz stateError hscoreLipschitz hstate hL)).symm

/-- Direct score-channel form used when the device receipt already exposes a uniform error. -/
theorem physicalSelector_eq_ideal_of_scoreError
    (select : (Candidate → ℝ) → Candidate)
    (hselect : ∀ score, IsTopOne score (select score))
    (idealScore physicalScore : Candidate → ℝ)
    (winner : Candidate) (scoreError : ℝ)
    (hmargin : HasWinnerMargin idealScore winner scoreError)
    (hscoreError : UniformScorePerturbation idealScore physicalScore scoreError) :
    select physicalScore = select idealScore := by
  exact (topOneSelector_invariant select hselect idealScore physicalScore winner scoreError
    hmargin hscoreError).symm

/-- Independent native/path margin receipts preserve the entire selected candidate pair. -/
theorem physicalCandidatePair_eq_ideal_of_scoreError
    (select : (Candidate → ℝ) → Candidate)
    (hselect : ∀ score, IsTopOne score (select score))
    (idealNative physicalNative idealPath physicalPath : Candidate → ℝ)
    (nativeWinner pathWinner : Candidate) (nativeError pathError : ℝ)
    (hnativeMargin : HasWinnerMargin idealNative nativeWinner nativeError)
    (hnativeError : UniformScorePerturbation idealNative physicalNative nativeError)
    (hpathMargin : HasWinnerMargin idealPath pathWinner pathError)
    (hpathError : UniformScorePerturbation idealPath physicalPath pathError) :
    CandidatePair.mk (select physicalNative) (select physicalPath) =
      CandidatePair.mk (select idealNative) (select idealPath) := by
  exact pairedTopOneSelector_invariant select hselect
    idealNative physicalNative idealPath physicalPath
    nativeWinner pathWinner nativeError pathError
    hnativeMargin hnativeError hpathMargin hpathError

/-- A fixed residual channel keeps its sign when its total perturbation remains below the supplied
nonzero residual margin. -/
theorem physicalResidualSign_preserved
    {idealResidual physicalResidual errorBound : ℝ}
    (hchannel : |physicalResidual - idealResidual| ≤ errorBound)
    (hmargin : errorBound < |idealResidual|) :
    (0 < idealResidual → 0 < physicalResidual) ∧
      (idealResidual < 0 → physicalResidual < 0) := by
  exact residualSign_preserved_of_error_lt_abs (hchannel.trans_lt hmargin)

/-! ## Bounded theorem-graph surface -/

def node_physicalCandidatePair_eq_ideal_of_scoreError : NodeMeta :=
  { decl := ``physicalCandidatePair_eq_ideal_of_scoreError
    rung := 0
    kind := .proven
    root := .controller
    title := "MARGIN-STABLE PHYSICAL PAIR SELECTION: supplied native/path winner margins and uniform score-error receipts preserve both ideal top-one candidates; no threshold fitting or device score calibration is inferred"
    paper := "MarginStablePhysicalSelection.lean; R28 TopOneMarginStability and SelectionFlowCommutation" }

end Foundation.Rung0.PhysicalNursery
