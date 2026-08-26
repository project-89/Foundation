/-
Rung 0 (substrate) -- cue pulse, basin entry, and autonomous recall after withdrawal.

The cue and recall stages are kept type-theoretically distinct.  A driven or hard-clamped pulse may
live in a pulse state space `P`; its endpoint enters the autonomous state space `E` only through an
explicit `release : P -> E`.  For a hard clamp this map is `clampEmbed eCue L`.  Once the cue is
withdrawn, the base flow starts from that full/restricted autonomous state.  No clamped-flow theorem
is silently reused as a theorem about the released system.

The dynamical theorem begins from a separately supplied `CueEntryReceipt`, whose scientific content
is exactly that the released endpoint lies in an already-certified `StrongPLMBasin`.  It does not
claim that an arbitrary pulse enters the basin.  Readout convergence is then composition.  A
wrong-code rejection statement is available only under an explicit decoder separation margin; the
file does not prove that a wrong cue fails to enter this basin or enters a different one.
-/
import Mathlib
import Foundation.Rung0_Substrate.StrongPLMBasin

namespace Foundation.Rung0

open Set Filter Topology

/-- Evidence handed from the driven-pulse stage to the autonomous-recall stage.  `P` and `E` may be
different: `pulseEndpoint` is the last clamped/driven state, while `release pulseEndpoint` is the
initial state of the cue-free autonomous flow. -/
structure CueEntryReceipt (P E : Type*) (C : Set E) where
  duration : ℝ
  duration_nonneg : 0 ≤ duration
  pulseEndpoint : P
  release : P → E
  released_mem : release pulseEndpoint ∈ C

/-- The autonomous initial condition recorded by a cue-entry receipt. -/
def CueEntryReceipt.withdrawalInitial
    {P E : Type*} {C : Set E} (entry : CueEntryReceipt P E C) : E :=
  entry.release entry.pulseEndpoint

/-- Explicit hard-clamp release into the full phase state.  During the pulse, `y` contains only the
free coordinates; after withdrawal, `clampEmbed eCue L y` is a full state from which the base flow
may evolve every coordinate. -/
def hardClampRelease
    {P E : Type*}
    [NormedAddCommGroup P] [InnerProductSpace ℝ P] [CompleteSpace P]
    [NormedAddCommGroup E] [InnerProductSpace ℝ E] [CompleteSpace E]
    (eCue : E) (L : P →L[ℝ] E) : P → E :=
  fun y ↦ clampEmbed eCue L y

@[simp]
theorem hardClampRelease_apply
    {P E : Type*}
    [NormedAddCommGroup P] [InnerProductSpace ℝ P] [CompleteSpace P]
    [NormedAddCommGroup E] [InnerProductSpace ℝ E] [CompleteSpace E]
    (eCue : E) (L : P →L[ℝ] E) (y : P) :
    hardClampRelease eCue L y = clampEmbed eCue L y := rfl

/-- The cue-free trajectory: there is no cue term after time zero of this stage. -/
def withdrawnTrajectory
    {P E : Type*} [TopologicalSpace E]
    (baseFlow : Flow ℝ E) {C : Set E} (entry : CueEntryReceipt P E C) : ℝ → E :=
  fun t ↦ baseFlow t entry.withdrawalInitial

variable {P E : Type*}
  [NormedAddCommGroup E] [InnerProductSpace ℝ E] [CompleteSpace E]

/-- Once a pulse endpoint has entered the certified basin, recall after cue withdrawal obeys the
same exponential distance bound as the autonomous basin. -/
theorem cueWithdrawal_dist_to_plm_le_exp
    {baseFlow : Flow ℝ E} {g : E → E} {C : Set E} {center : E} {mu : ℝ}
    (B : StrongPLMBasin baseFlow g C center mu)
    (entry : CueEntryReceipt P E C) {t : ℝ} (ht : 0 ≤ t) :
    dist (withdrawnTrajectory baseFlow entry t) center ≤
      Real.exp (-mu * t) * dist entry.withdrawalInitial center := by
  exact B.dist_to_center_le_exp entry.released_mem ht

/-- Cue withdrawal does not erase recall: after separately certified basin entry, the cue-free
trajectory converges to the basin's PLM center. -/
theorem cueWithdrawal_tendsto_plm
    {baseFlow : Flow ℝ E} {g : E → E} {C : Set E} {center : E} {mu : ℝ}
    (B : StrongPLMBasin baseFlow g C center mu)
    (entry : CueEntryReceipt P E C) :
    Tendsto (withdrawnTrajectory baseFlow entry) atTop (𝓝 center) :=
  B.tendsto_center entry.released_mem

/-- Any readout continuous at the PLM center inherits cue-free convergence. -/
theorem cueWithdrawal_readout_tendsto
    {baseFlow : Flow ℝ E} {g : E → E} {C : Set E} {center : E} {mu : ℝ}
    (B : StrongPLMBasin baseFlow g C center mu)
    (entry : CueEntryReceipt P E C)
    {R : Type*} [TopologicalSpace R] (readout : E → R)
    (hreadout : ContinuousAt readout center) :
    Tendsto (fun t ↦ readout (withdrawnTrajectory baseFlow entry t))
      atTop (𝓝 (readout center)) :=
  Filter.Tendsto.comp hreadout (cueWithdrawal_tendsto_plm B entry)

/-- A Lipschitz readout inherits the explicit exponential recall error bound. -/
theorem cueWithdrawal_readout_dist_le_exp
    {baseFlow : Flow ℝ E} {g : E → E} {C : Set E} {center : E} {mu : ℝ}
    (B : StrongPLMBasin baseFlow g C center mu)
    (entry : CueEntryReceipt P E C)
    {R : Type*} [PseudoMetricSpace R] (readout : E → R)
    (kappa : NNReal) (hreadout : LipschitzWith kappa readout)
    {t : ℝ} (ht : 0 ≤ t) :
    dist (readout (withdrawnTrajectory baseFlow entry t)) (readout center) ≤
      (kappa : ℝ) *
        (Real.exp (-mu * t) * dist entry.withdrawalInitial center) := by
  calc
    dist (readout (withdrawnTrajectory baseFlow entry t)) (readout center)
        ≤ (kappa : ℝ) * dist (withdrawnTrajectory baseFlow entry t) center :=
          hreadout.dist_le_mul _ _
    _ ≤ (kappa : ℝ) *
          (Real.exp (-mu * t) * dist entry.withdrawalInitial center) :=
      mul_le_mul_of_nonneg_left (cueWithdrawal_dist_to_plm_le_exp B entry ht) kappa.coe_nonneg

/-- Codewords outside the target are separated by at least `margin`.  This is an explicit decoder
premise; contraction of the substrate does not create it. -/
def HasDecoderMargin
    {R : Type*} [PseudoMetricSpace R]
    (target : R) (wrongCodewords : Set R) (margin : ℝ) : Prop :=
  ∀ wrong ∈ wrongCodewords, margin ≤ dist target wrong

/-- Metric decoder kernel: an observation inside an error ball of radius `error` is strictly closer
to the target than a wrong codeword separated by more than twice that error. -/
theorem closer_to_target_of_error_lt_half_margin
    {R : Type*} [PseudoMetricSpace R]
    {observed target wrong : R} {error margin : ℝ}
    (herror : dist observed target ≤ error)
    (hmargin : 2 * error < margin)
    (hseparated : margin ≤ dist target wrong) :
    dist observed target < dist observed wrong := by
  by_contra hnot
  have hwrong : dist observed wrong ≤ dist observed target := le_of_not_gt hnot
  have htriangle : dist target wrong ≤
      dist observed target + dist observed wrong := by
    calc
      dist target wrong ≤ dist target observed + dist observed wrong :=
        dist_triangle target observed wrong
      _ = dist observed target + dist observed wrong := by rw [dist_comm target observed]
  linarith

/-- Explicit wrong-code rejection after withdrawal.  The conclusion is decoder-relative and spends
the named codeword margin; it is not a theorem that a wrong cue cannot enter the target basin. -/
theorem cueWithdrawal_readout_closer_than_wrong
    {baseFlow : Flow ℝ E} {g : E → E} {C : Set E} {center : E} {mu : ℝ}
    (B : StrongPLMBasin baseFlow g C center mu)
    (entry : CueEntryReceipt P E C)
    {R : Type*} [PseudoMetricSpace R] (readout : E → R)
    (kappa : NNReal) (hreadout : LipschitzWith kappa readout)
    (wrongCodewords : Set R) (margin : ℝ)
    (hdecoder : HasDecoderMargin (readout center) wrongCodewords margin)
    {wrong : R} (hwrong : wrong ∈ wrongCodewords)
    {t : ℝ} (ht : 0 ≤ t)
    (hmargin :
      2 * ((kappa : ℝ) *
        (Real.exp (-mu * t) * dist entry.withdrawalInitial center)) < margin) :
    dist (readout (withdrawnTrajectory baseFlow entry t)) (readout center) <
      dist (readout (withdrawnTrajectory baseFlow entry t)) wrong := by
  exact closer_to_target_of_error_lt_half_margin
    (cueWithdrawal_readout_dist_le_exp B entry readout kappa hreadout ht)
    hmargin (hdecoder wrong hwrong)

end Foundation.Rung0
