/-
Rung 0 -- an eight-site, three-stage CLR witness on a connected tree.

The plastic support is the seven-edge tree

  0 -- 1 -- 3 -- 5 -- 6
       |    |    |
       2    4    7

and the three addresses are the consecutive three-bond stars centred at
1, 3, and 5.  Consecutive masks overlap on one reciprocal bond, while the
first and last masks are orthogonal.  Every site and every support edge is
used by at least one mask: this is not an inert embedding of a smaller
witness.

The targets and a unique-hot threshold select an address from the current
coupling field.  Selection fixes a one-site phase nudge, and the post-field
is definitionally three applications of the scalar CLR Euler law.  The
addressed-update equations, residual trace, contractions, and ablations are
theorem conclusions.  Closed matrices below are comparison targets only.

This is a finite operator-split trajectory, not a joint adaptive CTMC or a
runtime construction.
-/
import Foundation.Rung0_Substrate.ThreeBondStarCLRCouplingFieldDynamics
import Foundation.Rung0_Substrate.BesselTuran
import Foundation.Rung0_Substrate.DyadicKuramotoGeneratorDynkinBinding

namespace Foundation.Rung0

open Foundation.Meta InnerProductSpace
open Foundation.Bessel
open FiniteNoisyOscillatorThermodynamics
open FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding
open CLRCouplingFieldDynamics
open MaskedCLRCouplingFieldDynamics
open ThreeBondStarCLRCouplingFieldDynamics

namespace EightSiteThreeStarCLRWitness

noncomputable section

abbrev CouplingRepresentation := EuclideanSpace ℝ (Fin 8 × Fin 8)

inductive StarMask where
  | first
  | middle
  | last
deriving DecidableEq, Repr

/-! ## One prospective substrate calibration -/

def a : ℝ := 2
def rho : ℝ := R0 2
def b : ℝ := (rho + Real.sqrt (rho ^ 2 + 16)) / 2
def d : ℝ := b - a
def cycleRadius : ℝ := 2 * b / d
def commonGain : ℝ := 1 / 8

theorem rho_positive : 0 < rho := by
  unfold rho R0
  exact div_pos (I1_pos 2 (by norm_num)) (I0_pos 2)

theorem discriminant_nonnegative : 0 ≤ rho ^ 2 + 16 := by positivity

theorem sqrt_discriminant_sq :
    Real.sqrt (rho ^ 2 + 16) ^ 2 = rho ^ 2 + 16 := by
  exact Real.sq_sqrt discriminant_nonnegative

theorem b_quadratic : b ^ 2 - rho * b - 4 = 0 := by
  unfold b
  nlinarith [sqrt_discriminant_sq]

theorem b_gt_a : a < b := by
  have hrho_sq : 0 < rho ^ 2 := sq_pos_of_pos rho_positive
  have hsqrt_nonneg : 0 ≤ Real.sqrt (rho ^ 2 + 16) := Real.sqrt_nonneg _
  have hsqrt_gt_four : 4 < Real.sqrt (rho ^ 2 + 16) := by
    nlinarith [sqrt_discriminant_sq]
  unfold a b
  nlinarith [rho_positive]

theorem d_positive : 0 < d := by
  exact sub_pos.mpr b_gt_a

@[simp] theorem abs_neg_two_d : |(-2 : ℝ) * d| = 2 * d := by
  rw [abs_of_neg (mul_neg_of_neg_of_pos (by norm_num) d_positive)]
  ring

@[simp] theorem abs_neg_four_d : |(-4 : ℝ) * d| = 4 * d := by
  rw [abs_of_neg (mul_neg_of_neg_of_pos (by norm_num) d_positive)]
  ring

@[simp] theorem abs_neg_six_d : |(-6 : ℝ) * d| = 6 * d := by
  rw [abs_of_neg (mul_neg_of_neg_of_pos (by norm_num) d_positive)]
  ring

@[simp] theorem abs_neg_eight_d : |(-8 : ℝ) * d| = 8 * d := by
  rw [abs_of_neg (mul_neg_of_neg_of_pos (by norm_num) d_positive)]
  ring

theorem b_positive : 0 < b := lt_trans (by norm_num [a]) b_gt_a

theorem cycleRadius_positive : 0 < cycleRadius := by
  exact div_pos (mul_pos (by norm_num) b_positive) d_positive

theorem aligned_a_drift_exact : clrDrift 1 cycleRadius 1 a = d := by
  have hb : b ≠ 0 := b_positive.ne'
  have hd : d ≠ 0 := d_positive.ne'
  have hquad : b ^ 2 - R0 2 * b - 4 = 0 := by
    simpa [rho] using b_quadratic
  unfold clrDrift cycleRadius d a
  field_simp [hb, hd]
  nlinarith [hquad]

theorem zero_aligned_b_drift_exact : clrDrift 1 cycleRadius 0 b = -d := by
  have hb : b ≠ 0 := b_positive.ne'
  have hd : d ≠ 0 := d_positive.ne'
  unfold clrDrift cycleRadius
  field_simp [hb, hd]
  ring

theorem aligned_a_euler_exact : a + clrDrift 1 cycleRadius 1 a = b := by
  rw [aligned_a_drift_exact]
  simp [d]

theorem zero_aligned_b_euler_exact : b + clrDrift 1 cycleRadius 0 b = a := by
  rw [zero_aligned_b_drift_exact]
  simp [d]

/-! ## Three interacting masks and substrate-calibrated task law -/

def maskCue : StarMask → CouplingRepresentation
  | .first => threeBondStarCue 1 0 2 3
  | .middle => threeBondStarCue 3 1 4 5
  | .last => threeBondStarCue 5 3 6 7

def firstCue : CouplingRepresentation := maskCue .first
def middleCue : CouplingRepresentation := maskCue .middle
def lastCue : CouplingRepresentation := maskCue .last

/-- Prospective protected observable, declared before targets, source field,
selector, and every post-state.  It uses only active support bonds. -/
def protectedCue : CouplingRepresentation :=
  reciprocalBondCue 0 1 - reciprocalBondCue 1 3 + reciprocalBondCue 3 4 +
    reciprocalBondCue 5 6 - reciprocalBondCue 5 7

/-- Two-colour task calibration declared before any post-field. -/
def targetReadout : StarMask → ℝ
  | .first => 8 * b - 4
  | .middle => 16 - 2 * b
  | .last => 8 * b - 4

theorem firstCue_normSq : inner ℝ firstCue firstCue = 6 := by
  unfold firstCue maskCue threeBondStarCue reciprocalBondCue
  simp only [inner_add_left, inner_add_right]
  simp [EuclideanSpace.inner_single_left]
  norm_num

theorem middleCue_normSq : inner ℝ middleCue middleCue = 6 := by
  unfold middleCue maskCue threeBondStarCue reciprocalBondCue
  simp only [inner_add_left, inner_add_right]
  simp [EuclideanSpace.inner_single_left]
  norm_num

theorem lastCue_normSq : inner ℝ lastCue lastCue = 6 := by
  unfold lastCue maskCue threeBondStarCue reciprocalBondCue
  simp only [inner_add_left, inner_add_right]
  simp [EuclideanSpace.inner_single_left]
  norm_num

theorem first_middle_overlap : inner ℝ firstCue middleCue = 2 := by
  simp [firstCue, middleCue, maskCue, threeBondStarCue, reciprocalBondCue,
    inner_add_left, inner_add_right, EuclideanSpace.inner_single_right]
  norm_num

theorem middle_last_overlap : inner ℝ middleCue lastCue = 2 := by
  simp [middleCue, lastCue, maskCue, threeBondStarCue, reciprocalBondCue,
    inner_add_left, inner_add_right, EuclideanSpace.inner_single_right]
  norm_num

theorem first_last_orthogonal : inner ℝ firstCue lastCue = 0 := by
  simp [firstCue, lastCue, maskCue, threeBondStarCue, reciprocalBondCue,
    inner_add_left, inner_add_right, EuclideanSpace.inner_single_right]

/-! ## Initial connected tree field and phase source -/

def initialCoupling : CouplingField 8 :=
  ![![0, a, 0, 0, 0, 0, 0, 0],
    ![a, 0, a, a, 0, 0, 0, 0],
    ![0, a, 0, 0, 0, 0, 0, 0],
    ![0, a, 0, 0, b, b, 0, 0],
    ![0, 0, 0, b, 0, 0, 0, 0],
    ![0, 0, 0, b, 0, 0, a, a],
    ![0, 0, 0, 0, 0, a, 0, 0],
    ![0, 0, 0, 0, 0, a, 0, 0]]

theorem initialCoupling_symmetric (i j : Fin 8) :
    initialCoupling i j = initialCoupling j i := by
  fin_cases i <;> fin_cases j <;> rfl

abbrev Phase := Fin (dyadicResolution 0)
abbrev PhaseState := CyclicPhaseConfiguration 8 (dyadicResolution 0)

def phase0 : Phase := ⟨0, by norm_num [dyadicResolution]⟩
def phase1 : Phase := ⟨1, by norm_num [dyadicResolution]⟩

@[simp] theorem cyclicPhaseValue_phase0 : cyclicPhaseValue 4 phase0 = 0 := by
  simp [cyclicPhaseValue, phase0, dyadicResolution]

@[simp] theorem cyclicPhaseValue_phase1 :
    cyclicPhaseValue 4 phase1 = Real.pi / 2 := by
  simp [cyclicPhaseValue, phase1, dyadicResolution]
  ring

def initialPhase : PhaseState :=
  ![phase0, phase1, phase0, phase0, phase0, phase0, phase1, phase1]

def phaseNudge (mask : StarMask) (phase : PhaseState) : PhaseState :=
  match mask with
  | .first => Function.update phase 1 phase0
  | .middle => Function.update phase 3 phase1
  | .last => Function.update phase 5 phase1

def phaseVector (phase : PhaseState) : EuclideanSpace ℝ (Fin 8) :=
  finitePhaseVector (cyclicPhaseValue 4) phase

def maskResidual (field : CouplingField 8) (mask : StarMask) : ℝ :=
  |addressedTargetError (targetReadout mask) (couplingVec field) (maskCue mask)|

def hotThreshold : ℝ := 7 * d

def isHot (field : CouplingField 8) (mask : StarMask) : Prop :=
  hotThreshold < maskResidual field mask

noncomputable instance instDecidableIsHot (field : CouplingField 8) (mask : StarMask) :
    Decidable (isHot field mask) := Classical.propDecidable _

/-- Fail-closed unique-hot selector.  Ties and multiple hot addresses return
`none`; there is no hidden priority fallback. -/
def selectHot (field : CouplingField 8) : Option StarMask :=
  if isHot field .first then
    if isHot field .middle ∨ isHot field .last then none else some .first
  else if isHot field .middle then
    if isHot field .last then none else some .middle
  else if isHot field .last then some .last else none

structure AdaptiveState where
  phase : PhaseState
  coupling : CouplingField 8

def initialState : AdaptiveState where
  phase := initialPhase
  coupling := initialCoupling

def writeSelected (mask : StarMask) (phase : PhaseState)
    (field : CouplingField 8) : CouplingField 8 :=
  match mask with
  | .first => selectedThreeBondStarCLREuler 1 cycleRadius 1
      (phaseVector phase) field 1 0 2 3
  | .middle => selectedThreeBondStarCLREuler 1 cycleRadius 1
      (phaseVector phase) field 3 1 4 5
  | .last => selectedThreeBondStarCLREuler 1 cycleRadius 1
      (phaseVector phase) field 5 3 6 7

/-- Selection is upstream of the phase action and the actual CLR write. -/
def proposedStep (state : AdaptiveState) : AdaptiveState :=
  match selectHot state.coupling with
  | none => state
  | some selected =>
      let observed := phaseNudge selected state.phase
      { phase := observed
        coupling := writeSelected selected observed state.coupling }

/-- A diagonal or unsupported phase proposal cannot write. -/
def lawfulStep (state : AdaptiveState) : Option AdaptiveState := by
  classical
  let proposed := proposedStep state
  exact if CyclicNearestNeighborMove (dyadicResolution_positive 0)
    state.phase proposed.phase then some proposed else none

def firstState : AdaptiveState := proposedStep initialState
def secondState : AdaptiveState := proposedStep firstState
def thirdState : AdaptiveState := proposedStep secondState

def initialRepresentation : CouplingRepresentation := couplingVec initialCoupling
def firstRepresentation : CouplingRepresentation := couplingVec firstState.coupling
def secondRepresentation : CouplingRepresentation := couplingVec secondState.coupling
def thirdRepresentation : CouplingRepresentation := couplingVec thirdState.coupling

/-! ## Initial exact residuals and first selection -/

theorem initial_first_readout :
    priorReadout initialRepresentation firstCue = 12 := by
  simp [initialRepresentation, firstCue, maskCue, threeBondStarCue,
    reciprocalBondCue, priorReadout, inner_add_right,
    EuclideanSpace.inner_single_right, initialCoupling, a]
  norm_num

theorem initial_middle_readout :
    priorReadout initialRepresentation middleCue = 4 + 4 * b := by
  simp [initialRepresentation, middleCue, maskCue, threeBondStarCue,
    reciprocalBondCue, priorReadout, inner_add_right,
    EuclideanSpace.inner_single_right, initialCoupling, a]
  ring

theorem initial_last_readout :
    priorReadout initialRepresentation lastCue = 8 + 2 * b := by
  simp [initialRepresentation, lastCue, maskCue, threeBondStarCue,
    reciprocalBondCue, priorReadout, inner_add_right,
    EuclideanSpace.inner_single_right, initialCoupling, a]
  ring

theorem initial_first_error :
    addressedTargetError (targetReadout .first) initialRepresentation firstCue =
      8 * d := by
  rw [addressedTargetError, initial_first_readout]
  simp [targetReadout, d, a]
  ring

theorem initial_middle_error :
    addressedTargetError (targetReadout .middle) initialRepresentation middleCue =
      -6 * d := by
  rw [addressedTargetError, initial_middle_readout]
  simp [targetReadout, d, a]
  ring

theorem initial_last_error :
    addressedTargetError (targetReadout .last) initialRepresentation lastCue =
      6 * d := by
  rw [addressedTargetError, initial_last_readout]
  simp [targetReadout, d, a]
  ring

theorem initial_first_residual : maskResidual initialCoupling .first = 8 * d := by
  change |addressedTargetError (targetReadout .first)
    initialRepresentation firstCue| = 8 * d
  rw [initial_first_error, abs_of_pos (mul_pos (by norm_num) d_positive)]

theorem initial_middle_residual : maskResidual initialCoupling .middle = 6 * d := by
  change |addressedTargetError (targetReadout .middle)
    initialRepresentation middleCue| = 6 * d
  rw [initial_middle_error, abs_neg_six_d]

theorem initial_last_residual : maskResidual initialCoupling .last = 6 * d := by
  change |addressedTargetError (targetReadout .last)
    initialRepresentation lastCue| = 6 * d
  rw [initial_last_error, abs_of_pos (mul_pos (by norm_num) d_positive)]

theorem first_selection : selectHot initialCoupling = some .first := by
  have hfirst : isHot initialCoupling .first := by
    rw [isHot, hotThreshold, initial_first_residual]
    linarith [d_positive]
  have hmiddle : ¬ isHot initialCoupling .middle := by
    rw [isHot, hotThreshold, initial_middle_residual]
    linarith [d_positive]
  have hlast : ¬ isHot initialCoupling .last := by
    rw [isHot, hotThreshold, initial_last_residual]
    linarith [d_positive]
  simp [selectHot, hfirst, hmiddle, hlast]

/-! ## First selected phase action and CLR-derived field -/

theorem first_phase_exact :
    firstState.phase =
      ![phase0, phase0, phase0, phase0, phase0, phase0, phase1, phase1] := by
  funext i
  fin_cases i <;>
    simp [firstState, proposedStep, initialState, first_selection,
      phaseNudge, initialPhase, phase0, phase1]

theorem first_alignment_10 :
    Real.cos (phaseVector firstState.phase 1 - phaseVector firstState.phase 0) = 1 := by
  rw [first_phase_exact]
  simp [phaseVector, finitePhaseVector]

theorem first_alignment_12 :
    Real.cos (phaseVector firstState.phase 1 - phaseVector firstState.phase 2) = 1 := by
  rw [first_phase_exact]
  simp [phaseVector, finitePhaseVector]

theorem first_alignment_13 :
    Real.cos (phaseVector firstState.phase 1 - phaseVector firstState.phase 3) = 1 := by
  rw [first_phase_exact]
  simp [phaseVector, finitePhaseVector]

/-- Comparison target only; `firstState.coupling` is produced by CLR. -/
def firstCouplingClosed : CouplingField 8 :=
  ![![0, b, 0, 0, 0, 0, 0, 0],
    ![b, 0, b, b, 0, 0, 0, 0],
    ![0, b, 0, 0, 0, 0, 0, 0],
    ![0, b, 0, 0, b, b, 0, 0],
    ![0, 0, 0, b, 0, 0, 0, 0],
    ![0, 0, 0, b, 0, 0, a, a],
    ![0, 0, 0, 0, 0, a, 0, 0],
    ![0, 0, 0, 0, 0, a, 0, 0]]

theorem first_coupling_def :
    firstState.coupling = selectedThreeBondStarCLREuler 1 cycleRadius 1
      (phaseVector firstState.phase) initialCoupling 1 0 2 3 := by
  simp [firstState, proposedStep, initialState, first_selection, writeSelected]

theorem first_coupling_exact : firstState.coupling = firstCouplingClosed := by
  rw [first_coupling_def]
  funext i j
  fin_cases i <;> fin_cases j <;>
    simp [selectedThreeBondStarCLREuler, selectedReciprocalCLREuler,
      setReciprocalBond, initialCoupling, firstCouplingClosed,
      first_alignment_10, first_alignment_12, first_alignment_13,
      aligned_a_euler_exact]

theorem first_coupling_symmetric (i j : Fin 8) :
    firstState.coupling i j = firstState.coupling j i := by
  rw [first_coupling_def]
  exact selectedThreeBondStarCLREuler_symmetric 1 cycleRadius 1
    (phaseVector firstState.phase) initialCoupling 1 0 2 3
    initialCoupling_symmetric i j

theorem first_representation_eq_addressedUpdate :
    firstRepresentation = addressedDeltaUpdate commonGain
      (targetReadout .first) initialRepresentation firstCue := by
  rw [firstRepresentation, first_coupling_exact, addressedDeltaUpdate,
    initial_first_error]
  ext p
  rcases p with ⟨i, j⟩
  fin_cases i <;> fin_cases j <;>
    simp [firstCouplingClosed, initialRepresentation, initialCoupling,
      commonGain, firstCue, maskCue, threeBondStarCue, reciprocalBondCue, d]

theorem first_first_error :
    addressedTargetError (targetReadout .first) firstRepresentation firstCue =
      2 * d := by
  rw [first_representation_eq_addressedUpdate,
    addressedTargetError_after_delta, firstCue_normSq, initial_first_error]
  norm_num [commonGain]
  ring

theorem first_middle_error :
    addressedTargetError (targetReadout .middle) firstRepresentation middleCue =
      -8 * d := by
  rw [first_representation_eq_addressedUpdate,
    addressedTargetError_after_other_delta, initial_middle_error,
    initial_first_error, first_middle_overlap]
  norm_num [commonGain]
  ring

theorem first_last_error :
    addressedTargetError (targetReadout .last) firstRepresentation lastCue =
      6 * d := by
  rw [first_representation_eq_addressedUpdate,
    addressedTargetError_after_other_delta, initial_last_error,
    initial_first_error, first_last_orthogonal]
  ring

theorem first_first_residual : maskResidual firstState.coupling .first = 2 * d := by
  change |addressedTargetError (targetReadout .first)
    firstRepresentation firstCue| = 2 * d
  rw [first_first_error, abs_of_pos (mul_pos (by norm_num) d_positive)]

theorem first_middle_residual : maskResidual firstState.coupling .middle = 8 * d := by
  change |addressedTargetError (targetReadout .middle)
    firstRepresentation middleCue| = 8 * d
  rw [first_middle_error, abs_neg_eight_d]

theorem first_last_residual : maskResidual firstState.coupling .last = 6 * d := by
  change |addressedTargetError (targetReadout .last)
    firstRepresentation lastCue| = 6 * d
  rw [first_last_error, abs_of_pos (mul_pos (by norm_num) d_positive)]

theorem second_selection : selectHot firstState.coupling = some .middle := by
  have hfirst : ¬ isHot firstState.coupling .first := by
    rw [isHot, hotThreshold, first_first_residual]
    linarith [d_positive]
  have hmiddle : isHot firstState.coupling .middle := by
    rw [isHot, hotThreshold, first_middle_residual]
    linarith [d_positive]
  have hlast : ¬ isHot firstState.coupling .last := by
    rw [isHot, hotThreshold, first_last_residual]
    linarith [d_positive]
  simp [selectHot, hfirst, hmiddle, hlast]

/-! ## Second selected phase action and CLR-derived field -/

theorem second_phase_exact :
    secondState.phase =
      ![phase0, phase0, phase0, phase1, phase0, phase0, phase1, phase1] := by
  funext i
  fin_cases i <;>
    simp [secondState, proposedStep, second_selection,
      phaseNudge, first_phase_exact, phase0, phase1]

theorem second_alignment_31 :
    Real.cos (phaseVector secondState.phase 3 - phaseVector secondState.phase 1) = 0 := by
  rw [second_phase_exact]
  simp [phaseVector, finitePhaseVector, Real.cos_pi_div_two]

theorem second_alignment_34 :
    Real.cos (phaseVector secondState.phase 3 - phaseVector secondState.phase 4) = 0 := by
  rw [second_phase_exact]
  simp [phaseVector, finitePhaseVector, Real.cos_pi_div_two]

theorem second_alignment_35 :
    Real.cos (phaseVector secondState.phase 3 - phaseVector secondState.phase 5) = 0 := by
  rw [second_phase_exact]
  simp [phaseVector, finitePhaseVector, Real.cos_pi_div_two]

/-- Comparison target only; the executor computes the actual field. -/
def secondCouplingClosed : CouplingField 8 :=
  ![![0, b, 0, 0, 0, 0, 0, 0],
    ![b, 0, b, a, 0, 0, 0, 0],
    ![0, b, 0, 0, 0, 0, 0, 0],
    ![0, a, 0, 0, a, a, 0, 0],
    ![0, 0, 0, a, 0, 0, 0, 0],
    ![0, 0, 0, a, 0, 0, a, a],
    ![0, 0, 0, 0, 0, a, 0, 0],
    ![0, 0, 0, 0, 0, a, 0, 0]]

theorem second_coupling_def :
    secondState.coupling = selectedThreeBondStarCLREuler 1 cycleRadius 1
      (phaseVector secondState.phase) firstState.coupling 3 1 4 5 := by
  simp [secondState, proposedStep, second_selection, writeSelected]

theorem second_coupling_exact : secondState.coupling = secondCouplingClosed := by
  rw [second_coupling_def, first_coupling_exact]
  funext i j
  fin_cases i <;> fin_cases j <;>
    simp [selectedThreeBondStarCLREuler, selectedReciprocalCLREuler,
      setReciprocalBond, firstCouplingClosed, secondCouplingClosed,
      second_alignment_31, second_alignment_34, second_alignment_35,
      zero_aligned_b_euler_exact]

theorem second_coupling_symmetric (i j : Fin 8) :
    secondState.coupling i j = secondState.coupling j i := by
  rw [second_coupling_def]
  exact selectedThreeBondStarCLREuler_symmetric 1 cycleRadius 1
    (phaseVector secondState.phase) firstState.coupling 3 1 4 5
    first_coupling_symmetric i j

theorem second_representation_eq_addressedUpdate :
    secondRepresentation = addressedDeltaUpdate commonGain
      (targetReadout .middle) firstRepresentation middleCue := by
  rw [secondRepresentation, second_coupling_exact, addressedDeltaUpdate,
    first_middle_error, firstRepresentation, first_coupling_exact]
  ext p
  rcases p with ⟨i, j⟩
  fin_cases i <;> fin_cases j <;>
    simp [secondCouplingClosed, firstCouplingClosed, commonGain,
      middleCue, maskCue, threeBondStarCue, reciprocalBondCue, d]

theorem second_first_error :
    addressedTargetError (targetReadout .first) secondRepresentation firstCue =
      4 * d := by
  rw [second_representation_eq_addressedUpdate,
    addressedTargetError_after_other_delta, first_first_error,
    first_middle_error]
  rw [show inner ℝ middleCue firstCue = 2 by
    simpa [real_inner_comm] using first_middle_overlap]
  norm_num [commonGain]
  ring

theorem second_middle_error :
    addressedTargetError (targetReadout .middle) secondRepresentation middleCue =
      -2 * d := by
  rw [second_representation_eq_addressedUpdate,
    addressedTargetError_after_delta, middleCue_normSq, first_middle_error]
  norm_num [commonGain]
  ring

theorem second_last_error :
    addressedTargetError (targetReadout .last) secondRepresentation lastCue =
      8 * d := by
  rw [second_representation_eq_addressedUpdate,
    addressedTargetError_after_other_delta, first_last_error,
    first_middle_error, middle_last_overlap]
  norm_num [commonGain]
  ring

theorem second_first_residual : maskResidual secondState.coupling .first = 4 * d := by
  change |addressedTargetError (targetReadout .first)
    secondRepresentation firstCue| = 4 * d
  rw [second_first_error, abs_of_pos (mul_pos (by norm_num) d_positive)]

theorem second_middle_residual : maskResidual secondState.coupling .middle = 2 * d := by
  change |addressedTargetError (targetReadout .middle)
    secondRepresentation middleCue| = 2 * d
  rw [second_middle_error, abs_neg_two_d]

theorem second_last_residual : maskResidual secondState.coupling .last = 8 * d := by
  change |addressedTargetError (targetReadout .last)
    secondRepresentation lastCue| = 8 * d
  rw [second_last_error, abs_of_pos (mul_pos (by norm_num) d_positive)]

theorem third_selection : selectHot secondState.coupling = some .last := by
  have hfirst : ¬ isHot secondState.coupling .first := by
    rw [isHot, hotThreshold, second_first_residual]
    linarith [d_positive]
  have hmiddle : ¬ isHot secondState.coupling .middle := by
    rw [isHot, hotThreshold, second_middle_residual]
    linarith [d_positive]
  have hlast : isHot secondState.coupling .last := by
    rw [isHot, hotThreshold, second_last_residual]
    linarith [d_positive]
  simp [selectHot, hfirst, hmiddle, hlast]

/-! ## Third selected phase action and CLR-derived field -/

theorem third_phase_exact :
    thirdState.phase =
      ![phase0, phase0, phase0, phase1, phase0, phase1, phase1, phase1] := by
  funext i
  fin_cases i <;>
    simp [thirdState, proposedStep, third_selection,
      phaseNudge, second_phase_exact, phase0, phase1]

theorem third_alignment_53 :
    Real.cos (phaseVector thirdState.phase 5 - phaseVector thirdState.phase 3) = 1 := by
  rw [third_phase_exact]
  simp [phaseVector, finitePhaseVector]

theorem third_alignment_56 :
    Real.cos (phaseVector thirdState.phase 5 - phaseVector thirdState.phase 6) = 1 := by
  rw [third_phase_exact]
  simp [phaseVector, finitePhaseVector]

theorem third_alignment_57 :
    Real.cos (phaseVector thirdState.phase 5 - phaseVector thirdState.phase 7) = 1 := by
  rw [third_phase_exact]
  simp [phaseVector, finitePhaseVector]

/-- Comparison target only; the executor computes the actual field. -/
def thirdCouplingClosed : CouplingField 8 :=
  ![![0, b, 0, 0, 0, 0, 0, 0],
    ![b, 0, b, a, 0, 0, 0, 0],
    ![0, b, 0, 0, 0, 0, 0, 0],
    ![0, a, 0, 0, a, b, 0, 0],
    ![0, 0, 0, a, 0, 0, 0, 0],
    ![0, 0, 0, b, 0, 0, b, b],
    ![0, 0, 0, 0, 0, b, 0, 0],
    ![0, 0, 0, 0, 0, b, 0, 0]]

theorem third_coupling_def :
    thirdState.coupling = selectedThreeBondStarCLREuler 1 cycleRadius 1
      (phaseVector thirdState.phase) secondState.coupling 5 3 6 7 := by
  simp [thirdState, proposedStep, third_selection, writeSelected]

theorem third_coupling_exact : thirdState.coupling = thirdCouplingClosed := by
  rw [third_coupling_def, second_coupling_exact]
  funext i j
  fin_cases i <;> fin_cases j <;>
    simp [selectedThreeBondStarCLREuler, selectedReciprocalCLREuler,
      setReciprocalBond, secondCouplingClosed, thirdCouplingClosed,
      third_alignment_53, third_alignment_56, third_alignment_57,
      aligned_a_euler_exact]

theorem third_coupling_symmetric (i j : Fin 8) :
    thirdState.coupling i j = thirdState.coupling j i := by
  rw [third_coupling_def]
  exact selectedThreeBondStarCLREuler_symmetric 1 cycleRadius 1
    (phaseVector thirdState.phase) secondState.coupling 5 3 6 7
    second_coupling_symmetric i j

theorem third_representation_eq_addressedUpdate :
    thirdRepresentation = addressedDeltaUpdate commonGain
      (targetReadout .last) secondRepresentation lastCue := by
  rw [thirdRepresentation, third_coupling_exact, addressedDeltaUpdate,
    second_last_error, secondRepresentation, second_coupling_exact]
  ext p
  rcases p with ⟨i, j⟩
  fin_cases i <;> fin_cases j <;>
    simp [thirdCouplingClosed, secondCouplingClosed, commonGain,
      lastCue, maskCue, threeBondStarCue, reciprocalBondCue, d]

theorem three_step_representation_eq_nestedAddressedUpdates :
    thirdRepresentation =
      addressedDeltaUpdate commonGain (targetReadout .last)
        (addressedDeltaUpdate commonGain (targetReadout .middle)
          (addressedDeltaUpdate commonGain (targetReadout .first)
            initialRepresentation firstCue) middleCue) lastCue := by
  rw [third_representation_eq_addressedUpdate,
    second_representation_eq_addressedUpdate,
    first_representation_eq_addressedUpdate]

theorem third_first_error :
    addressedTargetError (targetReadout .first) thirdRepresentation firstCue =
      4 * d := by
  rw [third_representation_eq_addressedUpdate,
    addressedTargetError_after_other_delta, second_first_error,
    second_last_error]
  rw [show inner ℝ lastCue firstCue = 0 by
    simpa [real_inner_comm] using first_last_orthogonal]
  ring

theorem third_middle_error :
    addressedTargetError (targetReadout .middle) thirdRepresentation middleCue =
      -4 * d := by
  rw [third_representation_eq_addressedUpdate,
    addressedTargetError_after_other_delta, second_middle_error,
    second_last_error]
  rw [show inner ℝ lastCue middleCue = 2 by
    simpa [real_inner_comm] using middle_last_overlap]
  norm_num [commonGain]
  ring

theorem third_last_error :
    addressedTargetError (targetReadout .last) thirdRepresentation lastCue =
      2 * d := by
  rw [third_representation_eq_addressedUpdate,
    addressedTargetError_after_delta, lastCue_normSq, second_last_error]
  norm_num [commonGain]
  ring

theorem third_first_residual : maskResidual thirdState.coupling .first = 4 * d := by
  change |addressedTargetError (targetReadout .first)
    thirdRepresentation firstCue| = 4 * d
  rw [third_first_error, abs_of_pos (mul_pos (by norm_num) d_positive)]

theorem third_middle_residual : maskResidual thirdState.coupling .middle = 4 * d := by
  change |addressedTargetError (targetReadout .middle)
    thirdRepresentation middleCue| = 4 * d
  rw [third_middle_error, abs_neg_four_d]

theorem third_last_residual : maskResidual thirdState.coupling .last = 2 * d := by
  change |addressedTargetError (targetReadout .last)
    thirdRepresentation lastCue| = 2 * d
  rw [third_last_error, abs_of_pos (mul_pos (by norm_num) d_positive)]

theorem terminal_selection_none : selectHot thirdState.coupling = none := by
  have hfirst : ¬ isHot thirdState.coupling .first := by
    rw [isHot, hotThreshold, third_first_residual]
    linarith [d_positive]
  have hmiddle : ¬ isHot thirdState.coupling .middle := by
    rw [isHot, hotThreshold, third_middle_residual]
    linarith [d_positive]
  have hlast : ¬ isHot thirdState.coupling .last := by
    rw [isHot, hotThreshold, third_last_residual]
    linarith [d_positive]
  simp [selectHot, hfirst, hmiddle, hlast]

/-! ## Guarded execution -/

theorem first_phase_is_backward :
    firstState.phase = cyclicBackwardConfiguration
      (dyadicResolution_positive 0) initialPhase 1 := by
  rw [first_phase_exact]
  funext i
  fin_cases i <;>
    simp [cyclicBackwardConfiguration, cyclicPred, initialPhase,
      phase0, phase1, dyadicResolution]

theorem first_phase_move_supported :
    CyclicNearestNeighborMove (dyadicResolution_positive 0)
      initialState.phase firstState.phase := by
  change CyclicNearestNeighborMove (dyadicResolution_positive 0)
    initialPhase firstState.phase
  rw [first_phase_is_backward]
  exact cyclicBackwardConfiguration_allowed
    (by norm_num [dyadicResolution] : 2 ≤ dyadicResolution 0) initialPhase 1

theorem second_phase_is_forward :
    secondState.phase = cyclicForwardConfiguration
      (dyadicResolution_positive 0) firstState.phase 3 := by
  rw [second_phase_exact, first_phase_exact]
  funext i
  fin_cases i <;>
    simp [cyclicForwardConfiguration, cyclicSucc, phase0, phase1,
      dyadicResolution]

theorem second_phase_move_supported :
    CyclicNearestNeighborMove (dyadicResolution_positive 0)
      firstState.phase secondState.phase := by
  rw [second_phase_is_forward]
  exact cyclicForwardConfiguration_allowed
    (by norm_num [dyadicResolution] : 2 ≤ dyadicResolution 0) firstState.phase 3

theorem third_phase_is_forward :
    thirdState.phase = cyclicForwardConfiguration
      (dyadicResolution_positive 0) secondState.phase 5 := by
  rw [third_phase_exact, second_phase_exact]
  funext i
  fin_cases i <;>
    simp [cyclicForwardConfiguration, cyclicSucc, phase0, phase1,
      dyadicResolution]

theorem third_phase_move_supported :
    CyclicNearestNeighborMove (dyadicResolution_positive 0)
      secondState.phase thirdState.phase := by
  rw [third_phase_is_forward]
  exact cyclicForwardConfiguration_allowed
    (by norm_num [dyadicResolution] : 2 ≤ dyadicResolution 0) secondState.phase 5

theorem lawful_first_step : lawfulStep initialState = some firstState := by
  classical
  simp only [lawfulStep]
  change (if CyclicNearestNeighborMove (dyadicResolution_positive 0)
      initialState.phase firstState.phase then some firstState else none) =
    some firstState
  rw [if_pos first_phase_move_supported]

theorem lawful_second_step : lawfulStep firstState = some secondState := by
  classical
  simp only [lawfulStep]
  change (if CyclicNearestNeighborMove (dyadicResolution_positive 0)
      firstState.phase secondState.phase then some secondState else none) =
    some secondState
  rw [if_pos second_phase_move_supported]

theorem lawful_third_step : lawfulStep secondState = some thirdState := by
  classical
  simp only [lawfulStep]
  change (if CyclicNearestNeighborMove (dyadicResolution_positive 0)
      secondState.phase thirdState.phase then some thirdState else none) =
    some thirdState
  rw [if_pos third_phase_move_supported]

theorem terminal_proposal_is_diagonal : proposedStep thirdState = thirdState := by
  simp [proposedStep, terminal_selection_none]

theorem lawful_terminal_rejected : lawfulStep thirdState = none := by
  classical
  simp only [lawfulStep]
  change (if CyclicNearestNeighborMove (dyadicResolution_positive 0)
      thirdState.phase (proposedStep thirdState).phase
    then some (proposedStep thirdState) else none) = none
  rw [terminal_proposal_is_diagonal, if_neg]
  exact cyclicNearestNeighborMove_irrefl _ _

/-! ## Exact task ledger -/

def aggregateTaskLoss (representation : CouplingRepresentation) : ℝ :=
  (addressedTargetError (targetReadout .first) representation firstCue) ^ 2 +
    (addressedTargetError (targetReadout .middle) representation middleCue) ^ 2 +
    (addressedTargetError (targetReadout .last) representation lastCue) ^ 2

theorem initial_aggregateTaskLoss :
    aggregateTaskLoss initialRepresentation = 136 * d ^ 2 := by
  rw [aggregateTaskLoss, initial_first_error, initial_middle_error,
    initial_last_error]
  ring

theorem first_aggregateTaskLoss :
    aggregateTaskLoss firstRepresentation = 104 * d ^ 2 := by
  rw [aggregateTaskLoss, first_first_error, first_middle_error, first_last_error]
  ring

theorem second_aggregateTaskLoss :
    aggregateTaskLoss secondRepresentation = 84 * d ^ 2 := by
  rw [aggregateTaskLoss, second_first_error, second_middle_error, second_last_error]
  ring

theorem third_aggregateTaskLoss :
    aggregateTaskLoss thirdRepresentation = 36 * d ^ 2 := by
  rw [aggregateTaskLoss, third_first_error, third_middle_error, third_last_error]
  ring

theorem first_step_loss_strictly_descends :
    aggregateTaskLoss firstRepresentation < aggregateTaskLoss initialRepresentation := by
  rw [first_aggregateTaskLoss, initial_aggregateTaskLoss]
  nlinarith [sq_pos_of_pos d_positive]

theorem second_step_loss_strictly_descends :
    aggregateTaskLoss secondRepresentation < aggregateTaskLoss firstRepresentation := by
  rw [second_aggregateTaskLoss, first_aggregateTaskLoss]
  nlinarith [sq_pos_of_pos d_positive]

theorem third_step_loss_strictly_descends :
    aggregateTaskLoss thirdRepresentation < aggregateTaskLoss secondRepresentation := by
  rw [third_aggregateTaskLoss, second_aggregateTaskLoss]
  nlinarith [sq_pos_of_pos d_positive]

theorem first_selected_error_strictly_contracts :
    |addressedTargetError (targetReadout .first) firstRepresentation firstCue| <
      |addressedTargetError (targetReadout .first) initialRepresentation firstCue| := by
  rw [first_first_error, initial_first_error,
    abs_of_pos (mul_pos (by norm_num) d_positive),
    abs_of_pos (mul_pos (by norm_num) d_positive)]
  linarith [d_positive]

theorem middle_selected_error_strictly_contracts :
    |addressedTargetError (targetReadout .middle) secondRepresentation middleCue| <
      |addressedTargetError (targetReadout .middle) firstRepresentation middleCue| := by
  rw [second_middle_error, first_middle_error, abs_neg_two_d, abs_neg_eight_d]
  linarith [d_positive]

theorem last_selected_error_strictly_contracts :
    |addressedTargetError (targetReadout .last) thirdRepresentation lastCue| <
      |addressedTargetError (targetReadout .last) secondRepresentation lastCue| := by
  rw [third_last_error, second_last_error,
    abs_of_pos (mul_pos (by norm_num) d_positive),
    abs_of_pos (mul_pos (by norm_num) d_positive)]
  linarith [d_positive]

/-- The orthogonal first mask cannot skip the middle mediator and activate
the last address. -/
theorem first_write_leaves_last_task_exactly_unchanged :
    addressedTargetError (targetReadout .last) firstRepresentation lastCue =
      addressedTargetError (targetReadout .last) initialRepresentation lastCue := by
  rw [first_last_error, initial_last_error]

/-- Only the middle connector write raises the last residual from `6d` to
`8d`, making the final address hot. -/
theorem middle_write_strictly_activates_last_task :
    |addressedTargetError (targetReadout .last) firstRepresentation lastCue| <
      |addressedTargetError (targetReadout .last) secondRepresentation lastCue| := by
  rw [first_last_error, second_last_error,
    abs_of_pos (mul_pos (by norm_num) d_positive),
    abs_of_pos (mul_pos (by norm_num) d_positive)]
  linarith [d_positive]

theorem all_terminal_tasks_strictly_contract :
    |addressedTargetError (targetReadout .first) thirdRepresentation firstCue| <
        |addressedTargetError (targetReadout .first) initialRepresentation firstCue| ∧
      |addressedTargetError (targetReadout .middle) thirdRepresentation middleCue| <
        |addressedTargetError (targetReadout .middle) initialRepresentation middleCue| ∧
      |addressedTargetError (targetReadout .last) thirdRepresentation lastCue| <
        |addressedTargetError (targetReadout .last) initialRepresentation lastCue| := by
  rw [third_first_error, initial_first_error,
    third_middle_error, initial_middle_error,
    third_last_error, initial_last_error]
  have htwo : 0 < 2 * d := mul_pos (by norm_num) d_positive
  have hfour : 0 < 4 * d := mul_pos (by norm_num) d_positive
  have hsix : 0 < 6 * d := mul_pos (by norm_num) d_positive
  have height : 0 < 8 * d := mul_pos (by norm_num) d_positive
  rw [abs_of_pos hfour, abs_of_pos height, abs_neg_four_d,
    abs_neg_six_d, abs_of_pos htwo, abs_of_pos hsix]
  constructor
  · linarith
  · constructor <;> linarith

/-! ## A protected channel assembled prospectively from active bonds -/

theorem firstCue_protected_orthogonal : inner ℝ firstCue protectedCue = 0 := by
  simp [firstCue, protectedCue, maskCue, threeBondStarCue, reciprocalBondCue,
    inner_add_left, inner_add_right, inner_sub_right,
    EuclideanSpace.inner_single_right]

theorem middleCue_protected_orthogonal : inner ℝ middleCue protectedCue = 0 := by
  simp [middleCue, protectedCue, maskCue, threeBondStarCue, reciprocalBondCue,
    inner_add_left, inner_add_right, inner_sub_right,
    EuclideanSpace.inner_single_right]

theorem lastCue_protected_orthogonal : inner ℝ lastCue protectedCue = 0 := by
  simp [lastCue, protectedCue, maskCue, threeBondStarCue, reciprocalBondCue,
    inner_add_left, inner_add_right, inner_sub_right,
    EuclideanSpace.inner_single_right]

theorem protected_readout_initial :
    priorReadout initialRepresentation protectedCue = 2 * b := by
  simp [initialRepresentation, protectedCue, priorReadout, reciprocalBondCue,
    inner_add_right, inner_sub_right, EuclideanSpace.inner_single_right,
    initialCoupling]
  ring

theorem protected_readout_nonzero :
    priorReadout initialRepresentation protectedCue ≠ 0 := by
  rw [protected_readout_initial]
  exact (mul_pos (by norm_num) b_positive).ne'

theorem protected_readout_preserved :
    priorReadout thirdRepresentation protectedCue =
      priorReadout initialRepresentation protectedCue := by
  rw [third_representation_eq_addressedUpdate]
  rw [addressedDelta_preserves_orthogonal_readout _ _ _ _ _
    lastCue_protected_orthogonal]
  rw [second_representation_eq_addressedUpdate]
  rw [addressedDelta_preserves_orthogonal_readout _ _ _ _ _
    middleCue_protected_orthogonal]
  rw [first_representation_eq_addressedUpdate]
  rw [addressedDelta_preserves_orthogonal_readout _ _ _ _ _
    firstCue_protected_orthogonal]

/-- Every one of the eight sites occurs in a nonzero coordinate of a plastic
mask.  Thus the carrier has no inert padded site. -/
theorem every_site_is_plastic (i : Fin 8) :
    ∃ mask j, maskCue mask (i, j) ≠ 0 := by
  fin_cases i
  · exact ⟨.first, 1, by
      simp [maskCue, threeBondStarCue, reciprocalBondCue]⟩
  · exact ⟨.first, 0, by
      simp [maskCue, threeBondStarCue, reciprocalBondCue]⟩
  · exact ⟨.first, 1, by
      simp [maskCue, threeBondStarCue, reciprocalBondCue]⟩
  · exact ⟨.middle, 4, by
      simp [maskCue, threeBondStarCue, reciprocalBondCue]⟩
  · exact ⟨.middle, 3, by
      simp [maskCue, threeBondStarCue, reciprocalBondCue]⟩
  · exact ⟨.last, 6, by
      simp [maskCue, threeBondStarCue, reciprocalBondCue]⟩
  · exact ⟨.last, 5, by
      simp [maskCue, threeBondStarCue, reciprocalBondCue]⟩
  · exact ⟨.last, 5, by
      simp [maskCue, threeBondStarCue, reciprocalBondCue]⟩

/-! ## Exact support and non-inert carrier certificate -/

/-- The fourteen directed presentations of the seven undirected tree edges. -/
def isSevenEdgeTreeBond (i j : Fin 8) : Prop :=
  (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) ∨
  (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) ∨
  (i = 1 ∧ j = 3) ∨ (i = 3 ∧ j = 1) ∨
  (i = 3 ∧ j = 4) ∨ (i = 4 ∧ j = 3) ∨
  (i = 3 ∧ j = 5) ∨ (i = 5 ∧ j = 3) ∨
  (i = 5 ∧ j = 6) ∨ (i = 6 ∧ j = 5) ∨
  (i = 5 ∧ j = 7) ∨ (i = 7 ∧ j = 5)

theorem isSevenEdgeTreeBond_symmetric (i j : Fin 8) :
    isSevenEdgeTreeBond i j ↔ isSevenEdgeTreeBond j i := by
  fin_cases i <;> fin_cases j <;> simp [isSevenEdgeTreeBond]

def belongsToPlasticMaskUnion (i j : Fin 8) : Prop :=
  maskCue .first (i, j) ≠ 0 ∨ maskCue .middle (i, j) ≠ 0 ∨
    maskCue .last (i, j) ≠ 0

/-- The support-edge list is exactly the union of the three decoder/actuator
masks, so no positive support edge is decorative. -/
theorem treeBond_iff_belongsToPlasticMaskUnion (i j : Fin 8) :
    isSevenEdgeTreeBond i j ↔ belongsToPlasticMaskUnion i j := by
  fin_cases i <;> fin_cases j <;>
    simp [isSevenEdgeTreeBond, belongsToPlasticMaskUnion, maskCue,
      threeBondStarCue, reciprocalBondCue]

def positiveSupportGraph (field : CouplingField 8) : SimpleGraph (Fin 8) where
  Adj i j := i ≠ j ∧ 0 < field i j ∧ 0 < field j i
  symm := by
    rintro i j ⟨hne, hij, hji⟩
    exact ⟨hne.symm, hji, hij⟩
  loopless := ⟨fun _ h ↦ h.1 rfl⟩

def sevenEdgeTreeGraph : SimpleGraph (Fin 8) where
  Adj := isSevenEdgeTreeBond
  symm := by
    intro i j
    exact (isSevenEdgeTreeBond_symmetric i j).mp
  loopless := ⟨by
    intro i h
    fin_cases i <;> simp [isSevenEdgeTreeBond] at h⟩

theorem sevenEdgeTreeGraph_connected : sevenEdgeTreeGraph.Connected := by
  rw [SimpleGraph.connected_iff_exists_forall_reachable]
  refine ⟨1, ?_⟩
  intro w
  have h10 : sevenEdgeTreeGraph.Adj 1 0 := by
    simp [sevenEdgeTreeGraph, isSevenEdgeTreeBond]
  have h12 : sevenEdgeTreeGraph.Adj 1 2 := by
    simp [sevenEdgeTreeGraph, isSevenEdgeTreeBond]
  have h13 : sevenEdgeTreeGraph.Adj 1 3 := by
    simp [sevenEdgeTreeGraph, isSevenEdgeTreeBond]
  have h34 : sevenEdgeTreeGraph.Adj 3 4 := by
    simp [sevenEdgeTreeGraph, isSevenEdgeTreeBond]
  have h35 : sevenEdgeTreeGraph.Adj 3 5 := by
    simp [sevenEdgeTreeGraph, isSevenEdgeTreeBond]
  have h56 : sevenEdgeTreeGraph.Adj 5 6 := by
    simp [sevenEdgeTreeGraph, isSevenEdgeTreeBond]
  have h57 : sevenEdgeTreeGraph.Adj 5 7 := by
    simp [sevenEdgeTreeGraph, isSevenEdgeTreeBond]
  fin_cases w
  · exact h10.reachable
  · exact .rfl
  · exact h12.reachable
  · exact h13.reachable
  · exact h13.reachable.trans h34.reachable
  · exact h13.reachable.trans h35.reachable
  · exact (h13.reachable.trans h35.reachable).trans h56.reachable
  · exact (h13.reachable.trans h35.reachable).trans h57.reachable

/-- The positive support is exactly `01,12,13,34,35,56,57`: no dormant
comparison edge and no hidden extra support. -/
theorem initial_positiveSupportGraph_exact :
    positiveSupportGraph initialCoupling = sevenEdgeTreeGraph := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [positiveSupportGraph, sevenEdgeTreeGraph, isSevenEdgeTreeBond,
      initialCoupling, a, b_positive]

theorem first_positiveSupportGraph_exact :
    positiveSupportGraph firstState.coupling = sevenEdgeTreeGraph := by
  rw [first_coupling_exact]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [positiveSupportGraph, sevenEdgeTreeGraph, isSevenEdgeTreeBond,
      firstCouplingClosed, a, b_positive]

theorem second_positiveSupportGraph_exact :
    positiveSupportGraph secondState.coupling = sevenEdgeTreeGraph := by
  rw [second_coupling_exact]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [positiveSupportGraph, sevenEdgeTreeGraph, isSevenEdgeTreeBond,
      secondCouplingClosed, a, b_positive]

theorem third_positiveSupportGraph_exact :
    positiveSupportGraph thirdState.coupling = sevenEdgeTreeGraph := by
  rw [third_coupling_exact]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [positiveSupportGraph, sevenEdgeTreeGraph, isSevenEdgeTreeBond,
      thirdCouplingClosed, a, b_positive]

theorem initialCoupling_nonnegative (i j : Fin 8) :
    0 ≤ initialCoupling i j := by
  fin_cases i <;> fin_cases j <;>
    simp [initialCoupling, a, b_positive.le]

theorem firstCoupling_nonnegative (i j : Fin 8) :
    0 ≤ firstState.coupling i j := by
  rw [first_coupling_exact]
  fin_cases i <;> fin_cases j <;>
    simp [firstCouplingClosed, a, b_positive.le]

theorem secondCoupling_nonnegative (i j : Fin 8) :
    0 ≤ secondState.coupling i j := by
  rw [second_coupling_exact]
  fin_cases i <;> fin_cases j <;>
    simp [secondCouplingClosed, a, b_positive.le]

theorem thirdCoupling_nonnegative (i j : Fin 8) :
    0 ≤ thirdState.coupling i j := by
  rw [third_coupling_exact]
  fin_cases i <;> fin_cases j <;>
    simp [thirdCouplingClosed, a, b_positive.le]

def stageBefore : StarMask → CouplingField 8
  | .first => initialCoupling
  | .middle => firstState.coupling
  | .last => secondState.coupling

def stageAfter : StarMask → CouplingField 8
  | .first => firstState.coupling
  | .middle => secondState.coupling
  | .last => thirdState.coupling

def stageDisplacement : StarMask → ℝ
  | .first => d
  | .middle => -d
  | .last => d

theorem stageDisplacement_nonzero (mask : StarMask) :
    stageDisplacement mask ≠ 0 := by
  cases mask <;> simp [stageDisplacement, d_positive.ne']

/-- Strong non-padding statement: every site is incident to a support edge
that changes by the nonzero signed displacement of an actual selected CLR
stage. -/
theorem every_site_incident_to_actual_nonzero_CLR_change (i : Fin 8) :
    ∃ mask j,
      isSevenEdgeTreeBond i j ∧
      stageAfter mask i j - stageBefore mask i j = stageDisplacement mask ∧
      stageDisplacement mask ≠ 0 := by
  fin_cases i
  · exact ⟨.first, 1, by simp [isSevenEdgeTreeBond], by
      simp [stageAfter, stageBefore, stageDisplacement,
        first_coupling_exact, firstCouplingClosed, initialCoupling, d],
      stageDisplacement_nonzero .first⟩
  · exact ⟨.first, 0, by simp [isSevenEdgeTreeBond], by
      simp [stageAfter, stageBefore, stageDisplacement,
        first_coupling_exact, firstCouplingClosed, initialCoupling, d],
      stageDisplacement_nonzero .first⟩
  · exact ⟨.first, 1, by simp [isSevenEdgeTreeBond], by
      simp [stageAfter, stageBefore, stageDisplacement,
        first_coupling_exact, firstCouplingClosed, initialCoupling, d],
      stageDisplacement_nonzero .first⟩
  · exact ⟨.middle, 4, by simp [isSevenEdgeTreeBond], by
      simp [stageAfter, stageBefore, stageDisplacement,
        second_coupling_exact, first_coupling_exact,
        secondCouplingClosed, firstCouplingClosed, d],
      stageDisplacement_nonzero .middle⟩
  · exact ⟨.middle, 3, by simp [isSevenEdgeTreeBond], by
      simp [stageAfter, stageBefore, stageDisplacement,
        second_coupling_exact, first_coupling_exact,
        secondCouplingClosed, firstCouplingClosed, d],
      stageDisplacement_nonzero .middle⟩
  · exact ⟨.last, 6, by simp [isSevenEdgeTreeBond], by
      simp [stageAfter, stageBefore, stageDisplacement,
        third_coupling_exact, second_coupling_exact,
        thirdCouplingClosed, secondCouplingClosed, d],
      stageDisplacement_nonzero .last⟩
  · exact ⟨.last, 5, by simp [isSevenEdgeTreeBond], by
      simp [stageAfter, stageBefore, stageDisplacement,
        third_coupling_exact, second_coupling_exact,
        thirdCouplingClosed, secondCouplingClosed, d],
      stageDisplacement_nonzero .last⟩
  · exact ⟨.last, 5, by simp [isSevenEdgeTreeBond], by
      simp [stageAfter, stageBefore, stageDisplacement,
        third_coupling_exact, second_coupling_exact,
        thirdCouplingClosed, secondCouplingClosed, d],
      stageDisplacement_nonzero .last⟩

theorem edge01_actual_change :
    firstState.coupling 0 1 - initialCoupling 0 1 = d ∧ d ≠ 0 := by
  constructor
  · rw [first_coupling_exact]
    simp [firstCouplingClosed, initialCoupling, d]
  · exact d_positive.ne'

theorem edge12_actual_change :
    firstState.coupling 1 2 - initialCoupling 1 2 = d ∧ d ≠ 0 := by
  constructor
  · rw [first_coupling_exact]
    simp [firstCouplingClosed, initialCoupling, d]
  · exact d_positive.ne'

theorem edge13_actual_change :
    firstState.coupling 1 3 - initialCoupling 1 3 = d ∧ d ≠ 0 := by
  constructor
  · rw [first_coupling_exact]
    simp [firstCouplingClosed, initialCoupling, d]
  · exact d_positive.ne'

theorem edge34_actual_change :
    secondState.coupling 3 4 - firstState.coupling 3 4 = -d ∧ -d ≠ 0 := by
  constructor
  · rw [second_coupling_exact, first_coupling_exact]
    simp [secondCouplingClosed, firstCouplingClosed, d]
  · exact neg_ne_zero.mpr d_positive.ne'

theorem edge35_actual_change :
    secondState.coupling 3 5 - firstState.coupling 3 5 = -d ∧ -d ≠ 0 := by
  constructor
  · rw [second_coupling_exact, first_coupling_exact]
    simp [secondCouplingClosed, firstCouplingClosed, d]
  · exact neg_ne_zero.mpr d_positive.ne'

theorem edge56_actual_change :
    thirdState.coupling 5 6 - secondState.coupling 5 6 = d ∧ d ≠ 0 := by
  constructor
  · rw [third_coupling_exact, second_coupling_exact]
    simp [thirdCouplingClosed, secondCouplingClosed, d]
  · exact d_positive.ne'

theorem edge57_actual_change :
    thirdState.coupling 5 7 - secondState.coupling 5 7 = d ∧ d ≠ 0 := by
  constructor
  · rw [third_coupling_exact, second_coupling_exact]
    simp [thirdCouplingClosed, secondCouplingClosed, d]
  · exact d_positive.ne'

theorem all_seven_support_edges_actually_change :
    (firstState.coupling 0 1 - initialCoupling 0 1 = d ∧ d ≠ 0) ∧
    (firstState.coupling 1 2 - initialCoupling 1 2 = d ∧ d ≠ 0) ∧
    (firstState.coupling 1 3 - initialCoupling 1 3 = d ∧ d ≠ 0) ∧
    (secondState.coupling 3 4 - firstState.coupling 3 4 = -d ∧ -d ≠ 0) ∧
    (secondState.coupling 3 5 - firstState.coupling 3 5 = -d ∧ -d ≠ 0) ∧
    (thirdState.coupling 5 6 - secondState.coupling 5 6 = d ∧ d ≠ 0) ∧
    (thirdState.coupling 5 7 - secondState.coupling 5 7 = d ∧ d ≠ 0) := by
  exact ⟨edge01_actual_change, edge12_actual_change, edge13_actual_change,
    edge34_actual_change, edge35_actual_change, edge56_actual_change,
    edge57_actual_change⟩

/-! ## Connector-write ablation: remove the first overlap transmission -/

/-- Same source, selected phase, CLR constants, task law, and threshold as the
main trajectory, but the first actuator omits connector bond `13`. -/
def connectorDeletedFirstCoupling : CouplingField 8 :=
  selectedAdjacentPairCLREuler 1 cycleRadius 1
    (phaseVector firstState.phase) initialCoupling 0 1 2

def connectorDeletedFirstCouplingClosed : CouplingField 8 :=
  ![![0, b, 0, 0, 0, 0, 0, 0],
    ![b, 0, b, a, 0, 0, 0, 0],
    ![0, b, 0, 0, 0, 0, 0, 0],
    ![0, a, 0, 0, b, b, 0, 0],
    ![0, 0, 0, b, 0, 0, 0, 0],
    ![0, 0, 0, b, 0, 0, a, a],
    ![0, 0, 0, 0, 0, a, 0, 0],
    ![0, 0, 0, 0, 0, a, 0, 0]]

theorem connectorDeletedFirstCoupling_exact :
    connectorDeletedFirstCoupling = connectorDeletedFirstCouplingClosed := by
  funext i j
  fin_cases i <;> fin_cases j <;>
    simp [connectorDeletedFirstCoupling, selectedAdjacentPairCLREuler,
      selectedReciprocalCLREuler, setReciprocalBond, initialCoupling,
      connectorDeletedFirstCouplingClosed, first_phase_exact,
      phaseVector, finitePhaseVector, aligned_a_euler_exact]

def connectorDeletedFirstRepresentation : CouplingRepresentation :=
  couplingVec connectorDeletedFirstCoupling

def connectorDeletedFirstState : AdaptiveState where
  phase := firstState.phase
  coupling := connectorDeletedFirstCoupling

theorem connectorDeletion_phase_move_supported :
    CyclicNearestNeighborMove (dyadicResolution_positive 0)
      initialState.phase connectorDeletedFirstState.phase := by
  change CyclicNearestNeighborMove (dyadicResolution_positive 0)
    initialState.phase firstState.phase
  exact first_phase_move_supported

theorem connectorDeletion_first_error :
    addressedTargetError (targetReadout .first)
      connectorDeletedFirstRepresentation firstCue = 4 * d := by
  rw [connectorDeletedFirstRepresentation, connectorDeletedFirstCoupling_exact]
  simp [addressedTargetError, targetReadout, priorReadout, firstCue, maskCue,
    threeBondStarCue, reciprocalBondCue, inner_add_right,
    EuclideanSpace.inner_single_right, connectorDeletedFirstCouplingClosed,
    d, a]
  ring

theorem connectorDeletion_middle_error :
    addressedTargetError (targetReadout .middle)
      connectorDeletedFirstRepresentation middleCue = -6 * d := by
  rw [connectorDeletedFirstRepresentation, connectorDeletedFirstCoupling_exact]
  simp [addressedTargetError, targetReadout, priorReadout, middleCue, maskCue,
    threeBondStarCue, reciprocalBondCue, inner_add_right,
    EuclideanSpace.inner_single_right, connectorDeletedFirstCouplingClosed,
    d, a]
  ring

theorem connectorDeletion_last_error :
    addressedTargetError (targetReadout .last)
      connectorDeletedFirstRepresentation lastCue = 6 * d := by
  rw [connectorDeletedFirstRepresentation, connectorDeletedFirstCoupling_exact]
  simp [addressedTargetError, targetReadout, priorReadout, lastCue, maskCue,
    threeBondStarCue, reciprocalBondCue, inner_add_right,
    EuclideanSpace.inner_single_right, connectorDeletedFirstCouplingClosed,
    d, a]
  ring

theorem connectorDeletion_self_strictly_contracts :
    |addressedTargetError (targetReadout .first)
        connectorDeletedFirstRepresentation firstCue| <
      |addressedTargetError (targetReadout .first)
        initialRepresentation firstCue| := by
  rw [connectorDeletion_first_error, initial_first_error,
    abs_of_pos (mul_pos (by norm_num) d_positive),
    abs_of_pos (mul_pos (by norm_num) d_positive)]
  linarith [d_positive]

theorem connectorDeletion_has_zero_middle_collateral :
    addressedTargetError (targetReadout .middle)
        connectorDeletedFirstRepresentation middleCue =
      addressedTargetError (targetReadout .middle)
        initialRepresentation middleCue := by
  rw [connectorDeletion_middle_error, initial_middle_error]

theorem connectorDeletion_selector_halts :
    selectHot connectorDeletedFirstCoupling = none := by
  have hfirstResidual : maskResidual connectorDeletedFirstCoupling .first = 4 * d := by
    change |addressedTargetError (targetReadout .first)
      connectorDeletedFirstRepresentation firstCue| = 4 * d
    rw [connectorDeletion_first_error,
      abs_of_pos (mul_pos (by norm_num) d_positive)]
  have hmiddleResidual : maskResidual connectorDeletedFirstCoupling .middle = 6 * d := by
    change |addressedTargetError (targetReadout .middle)
      connectorDeletedFirstRepresentation middleCue| = 6 * d
    rw [connectorDeletion_middle_error, abs_neg_six_d]
  have hlastResidual : maskResidual connectorDeletedFirstCoupling .last = 6 * d := by
    change |addressedTargetError (targetReadout .last)
      connectorDeletedFirstRepresentation lastCue| = 6 * d
    rw [connectorDeletion_last_error,
      abs_of_pos (mul_pos (by norm_num) d_positive)]
  have hfirst : ¬ isHot connectorDeletedFirstCoupling .first := by
    rw [isHot, hotThreshold, hfirstResidual]
    linarith [d_positive]
  have hmiddle : ¬ isHot connectorDeletedFirstCoupling .middle := by
    rw [isHot, hotThreshold, hmiddleResidual]
    linarith [d_positive]
  have hlast : ¬ isHot connectorDeletedFirstCoupling .last := by
    rw [isHot, hotThreshold, hlastResidual]
    linarith [d_positive]
  simp [selectHot, hfirst, hmiddle, hlast]

theorem connectorDeletion_proposal_is_diagonal :
    proposedStep connectorDeletedFirstState = connectorDeletedFirstState := by
  simp [proposedStep, connectorDeletedFirstState, connectorDeletion_selector_halts]

theorem connectorDeletion_lawful_continuation_rejected :
    lawfulStep connectorDeletedFirstState = none := by
  classical
  simp only [lawfulStep]
  change (if CyclicNearestNeighborMove (dyadicResolution_positive 0)
      connectorDeletedFirstState.phase
        (proposedStep connectorDeletedFirstState).phase
    then some (proposedStep connectorDeletedFirstState) else none) = none
  rw [connectorDeletion_proposal_is_diagonal, if_neg]
  exact cyclicNearestNeighborMove_irrefl _ _

/-! ## Second connector-write ablation: remove transmission to the last mask -/

/-- Starting from the genuine first state, perform the same middle phase
action and CLR law but omit only connector write `35`, retaining `13` and
private write `34`. -/
def secondConnectorDeletedMiddleCoupling : CouplingField 8 :=
  selectedAdjacentPairCLREuler 1 cycleRadius 1
    (phaseVector secondState.phase) firstState.coupling 1 3 4

def secondConnectorDeletedMiddleCouplingClosed : CouplingField 8 :=
  ![![0, b, 0, 0, 0, 0, 0, 0],
    ![b, 0, b, a, 0, 0, 0, 0],
    ![0, b, 0, 0, 0, 0, 0, 0],
    ![0, a, 0, 0, a, b, 0, 0],
    ![0, 0, 0, a, 0, 0, 0, 0],
    ![0, 0, 0, b, 0, 0, a, a],
    ![0, 0, 0, 0, 0, a, 0, 0],
    ![0, 0, 0, 0, 0, a, 0, 0]]

theorem secondConnectorDeletedMiddleCoupling_exact :
    secondConnectorDeletedMiddleCoupling =
      secondConnectorDeletedMiddleCouplingClosed := by
  rw [secondConnectorDeletedMiddleCoupling, first_coupling_exact]
  funext i j
  fin_cases i <;> fin_cases j <;>
    simp [selectedAdjacentPairCLREuler, selectedReciprocalCLREuler,
      setReciprocalBond, firstCouplingClosed,
      secondConnectorDeletedMiddleCouplingClosed, second_phase_exact,
      phaseVector, finitePhaseVector, Real.cos_pi_div_two,
      zero_aligned_b_euler_exact]

def secondConnectorDeletedMiddleRepresentation : CouplingRepresentation :=
  couplingVec secondConnectorDeletedMiddleCoupling

def secondConnectorDeletedMiddleState : AdaptiveState where
  phase := secondState.phase
  coupling := secondConnectorDeletedMiddleCoupling

theorem secondConnectorDeletion_phase_move_supported :
    CyclicNearestNeighborMove (dyadicResolution_positive 0)
      firstState.phase secondConnectorDeletedMiddleState.phase := by
  change CyclicNearestNeighborMove (dyadicResolution_positive 0)
    firstState.phase secondState.phase
  exact second_phase_move_supported

theorem secondConnectorDeletion_first_error :
    addressedTargetError (targetReadout .first)
      secondConnectorDeletedMiddleRepresentation firstCue = 4 * d := by
  rw [secondConnectorDeletedMiddleRepresentation,
    secondConnectorDeletedMiddleCoupling_exact]
  simp [addressedTargetError, targetReadout, priorReadout, firstCue, maskCue,
    threeBondStarCue, reciprocalBondCue, inner_add_right,
    EuclideanSpace.inner_single_right,
    secondConnectorDeletedMiddleCouplingClosed, d, a]
  ring

theorem secondConnectorDeletion_middle_error :
    addressedTargetError (targetReadout .middle)
      secondConnectorDeletedMiddleRepresentation middleCue = -4 * d := by
  rw [secondConnectorDeletedMiddleRepresentation,
    secondConnectorDeletedMiddleCoupling_exact]
  simp [addressedTargetError, targetReadout, priorReadout, middleCue, maskCue,
    threeBondStarCue, reciprocalBondCue, inner_add_right,
    EuclideanSpace.inner_single_right,
    secondConnectorDeletedMiddleCouplingClosed, d, a]
  ring

theorem secondConnectorDeletion_last_error :
    addressedTargetError (targetReadout .last)
      secondConnectorDeletedMiddleRepresentation lastCue = 6 * d := by
  rw [secondConnectorDeletedMiddleRepresentation,
    secondConnectorDeletedMiddleCoupling_exact]
  simp [addressedTargetError, targetReadout, priorReadout, lastCue, maskCue,
    threeBondStarCue, reciprocalBondCue, inner_add_right,
    EuclideanSpace.inner_single_right,
    secondConnectorDeletedMiddleCouplingClosed, d, a]
  ring

theorem secondConnectorDeletion_self_strictly_contracts :
    |addressedTargetError (targetReadout .middle)
        secondConnectorDeletedMiddleRepresentation middleCue| <
      |addressedTargetError (targetReadout .middle)
        firstRepresentation middleCue| := by
  rw [secondConnectorDeletion_middle_error, first_middle_error,
    abs_neg_four_d, abs_neg_eight_d]
  linarith [d_positive]

theorem secondConnectorDeletion_has_zero_last_collateral :
    addressedTargetError (targetReadout .last)
        secondConnectorDeletedMiddleRepresentation lastCue =
      addressedTargetError (targetReadout .last)
        firstRepresentation lastCue := by
  rw [secondConnectorDeletion_last_error, first_last_error]

theorem secondConnectorDeletion_selector_halts :
    selectHot secondConnectorDeletedMiddleCoupling = none := by
  have hfirstResidual :
      maskResidual secondConnectorDeletedMiddleCoupling .first = 4 * d := by
    change |addressedTargetError (targetReadout .first)
      secondConnectorDeletedMiddleRepresentation firstCue| = 4 * d
    rw [secondConnectorDeletion_first_error,
      abs_of_pos (mul_pos (by norm_num) d_positive)]
  have hmiddleResidual :
      maskResidual secondConnectorDeletedMiddleCoupling .middle = 4 * d := by
    change |addressedTargetError (targetReadout .middle)
      secondConnectorDeletedMiddleRepresentation middleCue| = 4 * d
    rw [secondConnectorDeletion_middle_error, abs_neg_four_d]
  have hlastResidual :
      maskResidual secondConnectorDeletedMiddleCoupling .last = 6 * d := by
    change |addressedTargetError (targetReadout .last)
      secondConnectorDeletedMiddleRepresentation lastCue| = 6 * d
    rw [secondConnectorDeletion_last_error,
      abs_of_pos (mul_pos (by norm_num) d_positive)]
  have hfirst : ¬ isHot secondConnectorDeletedMiddleCoupling .first := by
    rw [isHot, hotThreshold, hfirstResidual]
    linarith [d_positive]
  have hmiddle : ¬ isHot secondConnectorDeletedMiddleCoupling .middle := by
    rw [isHot, hotThreshold, hmiddleResidual]
    linarith [d_positive]
  have hlast : ¬ isHot secondConnectorDeletedMiddleCoupling .last := by
    rw [isHot, hotThreshold, hlastResidual]
    linarith [d_positive]
  simp [selectHot, hfirst, hmiddle, hlast]

theorem secondConnectorDeletion_proposal_is_diagonal :
    proposedStep secondConnectorDeletedMiddleState =
      secondConnectorDeletedMiddleState := by
  simp [proposedStep, secondConnectorDeletedMiddleState,
    secondConnectorDeletion_selector_halts]

theorem secondConnectorDeletion_lawful_continuation_rejected :
    lawfulStep secondConnectorDeletedMiddleState = none := by
  classical
  simp only [lawfulStep]
  change (if CyclicNearestNeighborMove (dyadicResolution_positive 0)
      secondConnectorDeletedMiddleState.phase
        (proposedStep secondConnectorDeletedMiddleState).phase
    then some (proposedStep secondConnectorDeletedMiddleState) else none) = none
  rw [secondConnectorDeletion_proposal_is_diagonal, if_neg]
  exact cyclicNearestNeighborMove_irrefl _ _

/-! ## Interior-private-write ablation: routing survives, retention dies -/

/-- The middle action keeps both connector writes `13` and `35` but omits
its private bond `34`.  It is still an actual two-bond CLR field write. -/
def privateDeletedMiddleCoupling : CouplingField 8 :=
  selectedAdjacentPairCLREuler 1 cycleRadius 1
    (phaseVector secondState.phase) firstState.coupling 1 3 5

def privateDeletedMiddleCouplingClosed : CouplingField 8 :=
  ![![0, b, 0, 0, 0, 0, 0, 0],
    ![b, 0, b, a, 0, 0, 0, 0],
    ![0, b, 0, 0, 0, 0, 0, 0],
    ![0, a, 0, 0, b, a, 0, 0],
    ![0, 0, 0, b, 0, 0, 0, 0],
    ![0, 0, 0, a, 0, 0, a, a],
    ![0, 0, 0, 0, 0, a, 0, 0],
    ![0, 0, 0, 0, 0, a, 0, 0]]

theorem privateDeletedMiddleCoupling_exact :
    privateDeletedMiddleCoupling = privateDeletedMiddleCouplingClosed := by
  rw [privateDeletedMiddleCoupling, first_coupling_exact]
  funext i j
  fin_cases i <;> fin_cases j <;>
    simp [selectedAdjacentPairCLREuler, selectedReciprocalCLREuler,
      setReciprocalBond, firstCouplingClosed,
      privateDeletedMiddleCouplingClosed, second_phase_exact,
      phaseVector, finitePhaseVector, Real.cos_pi_div_two,
      zero_aligned_b_euler_exact]

def privateDeletedMiddleRepresentation : CouplingRepresentation :=
  couplingVec privateDeletedMiddleCoupling

def privateDeletedMiddleState : AdaptiveState where
  phase := secondState.phase
  coupling := privateDeletedMiddleCoupling

theorem privateDeletion_middle_phase_move_supported :
    CyclicNearestNeighborMove (dyadicResolution_positive 0)
      firstState.phase privateDeletedMiddleState.phase := by
  change CyclicNearestNeighborMove (dyadicResolution_positive 0)
    firstState.phase secondState.phase
  exact second_phase_move_supported

theorem privateDeletion_first_error :
    addressedTargetError (targetReadout .first)
      privateDeletedMiddleRepresentation firstCue = 4 * d := by
  rw [privateDeletedMiddleRepresentation, privateDeletedMiddleCoupling_exact]
  simp [addressedTargetError, targetReadout, priorReadout, firstCue, maskCue,
    threeBondStarCue, reciprocalBondCue, inner_add_right,
    EuclideanSpace.inner_single_right, privateDeletedMiddleCouplingClosed,
    d, a]
  ring

theorem privateDeletion_middle_error :
    addressedTargetError (targetReadout .middle)
      privateDeletedMiddleRepresentation middleCue = -4 * d := by
  rw [privateDeletedMiddleRepresentation, privateDeletedMiddleCoupling_exact]
  simp [addressedTargetError, targetReadout, priorReadout, middleCue, maskCue,
    threeBondStarCue, reciprocalBondCue, inner_add_right,
    EuclideanSpace.inner_single_right, privateDeletedMiddleCouplingClosed,
    d, a]
  ring

theorem privateDeletion_last_error :
    addressedTargetError (targetReadout .last)
      privateDeletedMiddleRepresentation lastCue = 8 * d := by
  rw [privateDeletedMiddleRepresentation, privateDeletedMiddleCoupling_exact]
  simp [addressedTargetError, targetReadout, priorReadout, lastCue, maskCue,
    threeBondStarCue, reciprocalBondCue, inner_add_right,
    EuclideanSpace.inner_single_right, privateDeletedMiddleCouplingClosed,
    d, a]
  ring

theorem privateDeletion_selector_still_routes_last :
    selectHot privateDeletedMiddleCoupling = some .last := by
  have hfirstResidual : maskResidual privateDeletedMiddleCoupling .first = 4 * d := by
    change |addressedTargetError (targetReadout .first)
      privateDeletedMiddleRepresentation firstCue| = 4 * d
    rw [privateDeletion_first_error,
      abs_of_pos (mul_pos (by norm_num) d_positive)]
  have hmiddleResidual : maskResidual privateDeletedMiddleCoupling .middle = 4 * d := by
    change |addressedTargetError (targetReadout .middle)
      privateDeletedMiddleRepresentation middleCue| = 4 * d
    rw [privateDeletion_middle_error, abs_neg_four_d]
  have hlastResidual : maskResidual privateDeletedMiddleCoupling .last = 8 * d := by
    change |addressedTargetError (targetReadout .last)
      privateDeletedMiddleRepresentation lastCue| = 8 * d
    rw [privateDeletion_last_error,
      abs_of_pos (mul_pos (by norm_num) d_positive)]
  have hfirst : ¬ isHot privateDeletedMiddleCoupling .first := by
    rw [isHot, hotThreshold, hfirstResidual]
    linarith [d_positive]
  have hmiddle : ¬ isHot privateDeletedMiddleCoupling .middle := by
    rw [isHot, hotThreshold, hmiddleResidual]
    linarith [d_positive]
  have hlast : isHot privateDeletedMiddleCoupling .last := by
    rw [isHot, hotThreshold, hlastResidual]
    linarith [d_positive]
  simp [selectHot, hfirst, hmiddle, hlast]

def privateDeletionTerminalState : AdaptiveState :=
  proposedStep privateDeletedMiddleState

theorem privateDeletion_terminal_phase_exact :
    privateDeletionTerminalState.phase = thirdState.phase := by
  rw [privateDeletionTerminalState]
  simp only [proposedStep, privateDeletedMiddleState,
    privateDeletion_selector_still_routes_last]
  rw [third_phase_exact, second_phase_exact]
  funext i
  fin_cases i <;> simp [phaseNudge, phase0, phase1]

theorem privateDeletion_terminal_phase_move_supported :
    CyclicNearestNeighborMove (dyadicResolution_positive 0)
      privateDeletedMiddleState.phase privateDeletionTerminalState.phase := by
  rw [privateDeletion_terminal_phase_exact]
  change CyclicNearestNeighborMove (dyadicResolution_positive 0)
    secondState.phase thirdState.phase
  exact third_phase_move_supported

theorem privateDeletion_lawful_third_step :
    lawfulStep privateDeletedMiddleState = some privateDeletionTerminalState := by
  classical
  simp only [lawfulStep]
  change (if CyclicNearestNeighborMove (dyadicResolution_positive 0)
      privateDeletedMiddleState.phase privateDeletionTerminalState.phase
    then some privateDeletionTerminalState else none) =
      some privateDeletionTerminalState
  rw [if_pos privateDeletion_terminal_phase_move_supported]

def privateDeletionTerminalCouplingClosed : CouplingField 8 :=
  ![![0, b, 0, 0, 0, 0, 0, 0],
    ![b, 0, b, a, 0, 0, 0, 0],
    ![0, b, 0, 0, 0, 0, 0, 0],
    ![0, a, 0, 0, b, b, 0, 0],
    ![0, 0, 0, b, 0, 0, 0, 0],
    ![0, 0, 0, b, 0, 0, b, b],
    ![0, 0, 0, 0, 0, b, 0, 0],
    ![0, 0, 0, 0, 0, b, 0, 0]]

theorem privateDeletion_terminal_coupling_exact :
    privateDeletionTerminalState.coupling =
      privateDeletionTerminalCouplingClosed := by
  rw [privateDeletionTerminalState]
  simp only [proposedStep, privateDeletedMiddleState,
    privateDeletion_selector_still_routes_last, writeSelected]
  rw [privateDeletedMiddleCoupling_exact]
  funext i j
  fin_cases i <;> fin_cases j <;>
    simp [selectedThreeBondStarCLREuler, selectedReciprocalCLREuler,
      setReciprocalBond, privateDeletedMiddleCouplingClosed,
      privateDeletionTerminalCouplingClosed, second_phase_exact,
      phaseNudge, phaseVector, finitePhaseVector,
      aligned_a_euler_exact]

def privateDeletionTerminalRepresentation : CouplingRepresentation :=
  couplingVec privateDeletionTerminalState.coupling

theorem privateDeletion_terminal_middle_error :
    addressedTargetError (targetReadout .middle)
      privateDeletionTerminalRepresentation middleCue = -6 * d := by
  rw [privateDeletionTerminalRepresentation,
    privateDeletion_terminal_coupling_exact]
  simp [addressedTargetError, targetReadout, priorReadout, middleCue, maskCue,
    threeBondStarCue, reciprocalBondCue, inner_add_right,
    EuclideanSpace.inner_single_right, privateDeletionTerminalCouplingClosed,
    d, a]
  ring

theorem private_edge_deletion_kills_middle_retention :
    |addressedTargetError (targetReadout .middle)
        privateDeletionTerminalRepresentation middleCue| =
      |addressedTargetError (targetReadout .middle)
        initialRepresentation middleCue| := by
  rw [privateDeletion_terminal_middle_error, initial_middle_error]

theorem full_middle_retention_is_strict :
    |addressedTargetError (targetReadout .middle)
        thirdRepresentation middleCue| <
      |addressedTargetError (targetReadout .middle)
        initialRepresentation middleCue| := by
  exact all_terminal_tasks_strictly_contract.2.1

/-! ## Compact guarantee bundle and honest scope -/

structure EightSiteThreeStarGuarantees : Prop where
  commonProspectiveGain : commonGain = 1 / 8
  allMasksNormSix : inner ℝ firstCue firstCue = 6 ∧
    inner ℝ middleCue middleCue = 6 ∧ inner ℝ lastCue lastCue = 6
  overlapChain : inner ℝ firstCue middleCue = 2 ∧
    inner ℝ middleCue lastCue = 2 ∧ inner ℝ firstCue lastCue = 0
  exactPositiveSupport :
    positiveSupportGraph initialCoupling = sevenEdgeTreeGraph ∧
    positiveSupportGraph firstState.coupling = sevenEdgeTreeGraph ∧
    positiveSupportGraph secondState.coupling = sevenEdgeTreeGraph ∧
    positiveSupportGraph thirdState.coupling = sevenEdgeTreeGraph
  supportConnected : sevenEdgeTreeGraph.Connected
  supportEqualsMaskUnion : ∀ i j,
    isSevenEdgeTreeBond i j ↔ belongsToPlasticMaskUnion i j
  allSevenEdgesChange :
    (firstState.coupling 0 1 - initialCoupling 0 1 = d ∧ d ≠ 0) ∧
    (firstState.coupling 1 2 - initialCoupling 1 2 = d ∧ d ≠ 0) ∧
    (firstState.coupling 1 3 - initialCoupling 1 3 = d ∧ d ≠ 0) ∧
    (secondState.coupling 3 4 - firstState.coupling 3 4 = -d ∧ -d ≠ 0) ∧
    (secondState.coupling 3 5 - firstState.coupling 3 5 = -d ∧ -d ≠ 0) ∧
    (thirdState.coupling 5 6 - secondState.coupling 5 6 = d ∧ d ≠ 0) ∧
    (thirdState.coupling 5 7 - secondState.coupling 5 7 = d ∧ d ≠ 0)
  everySitePlastic : ∀ i, ∃ mask j, maskCue mask (i, j) ≠ 0
  everySiteActuallyChanges : ∀ i, ∃ mask j,
    isSevenEdgeTreeBond i j ∧
    stageAfter mask i j - stageBefore mask i j = stageDisplacement mask ∧
    stageDisplacement mask ≠ 0
  selectorTrace : selectHot initialCoupling = some .first ∧
    selectHot firstState.coupling = some .middle ∧
    selectHot secondState.coupling = some .last ∧
    selectHot thirdState.coupling = none
  allThreeLawful : lawfulStep initialState = some firstState ∧
    lawfulStep firstState = some secondState ∧
    lawfulStep secondState = some thirdState
  terminalFailClosed : lawfulStep thirdState = none
  firstFieldDerived : firstRepresentation = addressedDeltaUpdate commonGain
    (targetReadout .first) initialRepresentation firstCue
  middleFieldDerived : secondRepresentation = addressedDeltaUpdate commonGain
    (targetReadout .middle) firstRepresentation middleCue
  lastFieldDerived : thirdRepresentation = addressedDeltaUpdate commonGain
    (targetReadout .last) secondRepresentation lastCue
  residualTrace :
    addressedTargetError (targetReadout .first) initialRepresentation firstCue = 8 * d ∧
    addressedTargetError (targetReadout .middle) initialRepresentation middleCue = -6 * d ∧
    addressedTargetError (targetReadout .last) initialRepresentation lastCue = 6 * d ∧
    addressedTargetError (targetReadout .first) firstRepresentation firstCue = 2 * d ∧
    addressedTargetError (targetReadout .middle) firstRepresentation middleCue = -8 * d ∧
    addressedTargetError (targetReadout .last) firstRepresentation lastCue = 6 * d ∧
    addressedTargetError (targetReadout .first) secondRepresentation firstCue = 4 * d ∧
    addressedTargetError (targetReadout .middle) secondRepresentation middleCue = -2 * d ∧
    addressedTargetError (targetReadout .last) secondRepresentation lastCue = 8 * d ∧
    addressedTargetError (targetReadout .first) thirdRepresentation firstCue = 4 * d ∧
    addressedTargetError (targetReadout .middle) thirdRepresentation middleCue = -4 * d ∧
    addressedTargetError (targetReadout .last) thirdRepresentation lastCue = 2 * d
  lossTrace : aggregateTaskLoss initialRepresentation = 136 * d ^ 2 ∧
    aggregateTaskLoss firstRepresentation = 104 * d ^ 2 ∧
    aggregateTaskLoss secondRepresentation = 84 * d ^ 2 ∧
    aggregateTaskLoss thirdRepresentation = 36 * d ^ 2
  lossStrictEachStep : aggregateTaskLoss firstRepresentation <
      aggregateTaskLoss initialRepresentation ∧
    aggregateTaskLoss secondRepresentation < aggregateTaskLoss firstRepresentation ∧
    aggregateTaskLoss thirdRepresentation < aggregateTaskLoss secondRepresentation
  selectedContractsAtEveryStage :
    |addressedTargetError (targetReadout .first) firstRepresentation firstCue| <
        |addressedTargetError (targetReadout .first) initialRepresentation firstCue| ∧
      |addressedTargetError (targetReadout .middle) secondRepresentation middleCue| <
        |addressedTargetError (targetReadout .middle) firstRepresentation middleCue| ∧
      |addressedTargetError (targetReadout .last) thirdRepresentation lastCue| <
        |addressedTargetError (targetReadout .last) secondRepresentation lastCue|
  noSkipMediation :
    addressedTargetError (targetReadout .last) firstRepresentation lastCue =
        addressedTargetError (targetReadout .last) initialRepresentation lastCue ∧
      |addressedTargetError (targetReadout .last) firstRepresentation lastCue| <
        |addressedTargetError (targetReadout .last) secondRepresentation lastCue|
  allTasksRetained :
    |addressedTargetError (targetReadout .first) thirdRepresentation firstCue| <
        |addressedTargetError (targetReadout .first) initialRepresentation firstCue| ∧
      |addressedTargetError (targetReadout .middle) thirdRepresentation middleCue| <
        |addressedTargetError (targetReadout .middle) initialRepresentation middleCue| ∧
      |addressedTargetError (targetReadout .last) thirdRepresentation lastCue| <
        |addressedTargetError (targetReadout .last) initialRepresentation lastCue|
  protectedNonzero : priorReadout initialRepresentation protectedCue ≠ 0
  protectedPreserved : priorReadout thirdRepresentation protectedCue =
    priorReadout initialRepresentation protectedCue
  connectorDeletionIsCLRDerived : connectorDeletedFirstCoupling =
    selectedAdjacentPairCLREuler 1 cycleRadius 1
      (phaseVector firstState.phase) initialCoupling 0 1 2
  connectorDeletionPhaseSupported :
    CyclicNearestNeighborMove (dyadicResolution_positive 0)
      initialState.phase connectorDeletedFirstState.phase
  connectorDeletionKillsRouting : selectHot connectorDeletedFirstCoupling = none
  connectorDeletionRejectsContinuation : lawfulStep connectorDeletedFirstState = none
  connectorDeletionStillContractsSelf :
    |addressedTargetError (targetReadout .first)
        connectorDeletedFirstRepresentation firstCue| <
      |addressedTargetError (targetReadout .first)
        initialRepresentation firstCue|
  connectorDeletionHasZeroMiddleCollateral :
    addressedTargetError (targetReadout .middle)
        connectorDeletedFirstRepresentation middleCue =
      addressedTargetError (targetReadout .middle) initialRepresentation middleCue
  secondConnectorDeletionIsCLRDerived : secondConnectorDeletedMiddleCoupling =
    selectedAdjacentPairCLREuler 1 cycleRadius 1
      (phaseVector secondState.phase) firstState.coupling 1 3 4
  secondConnectorDeletionPhaseSupported :
    CyclicNearestNeighborMove (dyadicResolution_positive 0)
      firstState.phase secondConnectorDeletedMiddleState.phase
  secondConnectorDeletionStillContractsSelf :
    |addressedTargetError (targetReadout .middle)
        secondConnectorDeletedMiddleRepresentation middleCue| <
      |addressedTargetError (targetReadout .middle) firstRepresentation middleCue|
  secondConnectorDeletionHasZeroLastCollateral :
    addressedTargetError (targetReadout .last)
        secondConnectorDeletedMiddleRepresentation lastCue =
      addressedTargetError (targetReadout .last) firstRepresentation lastCue
  secondConnectorDeletionKillsRouting :
    selectHot secondConnectorDeletedMiddleCoupling = none
  secondConnectorDeletionRejectsContinuation :
    lawfulStep secondConnectorDeletedMiddleState = none
  privateDeletionIsCLRDerived : privateDeletedMiddleCoupling =
    selectedAdjacentPairCLREuler 1 cycleRadius 1
      (phaseVector secondState.phase) firstState.coupling 1 3 5
  privateDeletionMiddlePhaseSupported :
    CyclicNearestNeighborMove (dyadicResolution_positive 0)
      firstState.phase privateDeletedMiddleState.phase
  privateDeletionKeepsRouting : selectHot privateDeletedMiddleCoupling = some .last
  privateDeletionThirdStepLawful :
    lawfulStep privateDeletedMiddleState = some privateDeletionTerminalState
  privateDeletionKillsRetention :
    |addressedTargetError (targetReadout .middle)
        privateDeletionTerminalRepresentation middleCue| =
      |addressedTargetError (targetReadout .middle)
        initialRepresentation middleCue|
  postFieldSymmetric : ∀ i j, thirdState.coupling i j = thirdState.coupling j i
  everyFieldNonnegative :
    (∀ i j, 0 ≤ initialCoupling i j) ∧
    (∀ i j, 0 ≤ firstState.coupling i j) ∧
    (∀ i j, 0 ≤ secondState.coupling i j) ∧
    (∀ i j, 0 ≤ thirdState.coupling i j)

theorem eightSiteThreeStarGuarantees : EightSiteThreeStarGuarantees where
  commonProspectiveGain := rfl
  allMasksNormSix := ⟨firstCue_normSq, middleCue_normSq, lastCue_normSq⟩
  overlapChain := ⟨first_middle_overlap, middle_last_overlap,
    first_last_orthogonal⟩
  exactPositiveSupport := ⟨initial_positiveSupportGraph_exact,
    first_positiveSupportGraph_exact, second_positiveSupportGraph_exact,
    third_positiveSupportGraph_exact⟩
  supportConnected := sevenEdgeTreeGraph_connected
  supportEqualsMaskUnion := treeBond_iff_belongsToPlasticMaskUnion
  allSevenEdgesChange := all_seven_support_edges_actually_change
  everySitePlastic := every_site_is_plastic
  everySiteActuallyChanges := every_site_incident_to_actual_nonzero_CLR_change
  selectorTrace := ⟨first_selection, second_selection, third_selection,
    terminal_selection_none⟩
  allThreeLawful := ⟨lawful_first_step, lawful_second_step, lawful_third_step⟩
  terminalFailClosed := lawful_terminal_rejected
  firstFieldDerived := first_representation_eq_addressedUpdate
  middleFieldDerived := second_representation_eq_addressedUpdate
  lastFieldDerived := third_representation_eq_addressedUpdate
  residualTrace := ⟨initial_first_error, initial_middle_error, initial_last_error,
    first_first_error, first_middle_error, first_last_error,
    second_first_error, second_middle_error, second_last_error,
    third_first_error, third_middle_error, third_last_error⟩
  lossTrace := ⟨initial_aggregateTaskLoss, first_aggregateTaskLoss,
    second_aggregateTaskLoss, third_aggregateTaskLoss⟩
  lossStrictEachStep := ⟨first_step_loss_strictly_descends,
    second_step_loss_strictly_descends, third_step_loss_strictly_descends⟩
  selectedContractsAtEveryStage := ⟨first_selected_error_strictly_contracts,
    middle_selected_error_strictly_contracts,
    last_selected_error_strictly_contracts⟩
  noSkipMediation := ⟨first_write_leaves_last_task_exactly_unchanged,
    middle_write_strictly_activates_last_task⟩
  allTasksRetained := all_terminal_tasks_strictly_contract
  protectedNonzero := protected_readout_nonzero
  protectedPreserved := protected_readout_preserved
  connectorDeletionIsCLRDerived := rfl
  connectorDeletionPhaseSupported := connectorDeletion_phase_move_supported
  connectorDeletionKillsRouting := connectorDeletion_selector_halts
  connectorDeletionRejectsContinuation :=
    connectorDeletion_lawful_continuation_rejected
  connectorDeletionStillContractsSelf := connectorDeletion_self_strictly_contracts
  connectorDeletionHasZeroMiddleCollateral :=
    connectorDeletion_has_zero_middle_collateral
  secondConnectorDeletionIsCLRDerived := rfl
  secondConnectorDeletionPhaseSupported :=
    secondConnectorDeletion_phase_move_supported
  secondConnectorDeletionStillContractsSelf :=
    secondConnectorDeletion_self_strictly_contracts
  secondConnectorDeletionHasZeroLastCollateral :=
    secondConnectorDeletion_has_zero_last_collateral
  secondConnectorDeletionKillsRouting := secondConnectorDeletion_selector_halts
  secondConnectorDeletionRejectsContinuation :=
    secondConnectorDeletion_lawful_continuation_rejected
  privateDeletionIsCLRDerived := rfl
  privateDeletionMiddlePhaseSupported :=
    privateDeletion_middle_phase_move_supported
  privateDeletionKeepsRouting := privateDeletion_selector_still_routes_last
  privateDeletionThirdStepLawful := privateDeletion_lawful_third_step
  privateDeletionKillsRetention := private_edge_deletion_kills_middle_retention
  postFieldSymmetric := third_coupling_symmetric
  everyFieldNonnegative := ⟨initialCoupling_nonnegative,
    firstCoupling_nonnegative, secondCoupling_nonnegative,
    thirdCoupling_nonnegative⟩

def node_eightSiteThreeStarGuarantees : NodeMeta :=
  { decl := ``eightSiteThreeStarGuarantees, rung := 0, kind := .proven, root := .unrooted,
    title := "EIGHT-SITE THREE-STAR CLR WITNESS: a unique-hot target residual selects three lawful dyadic phase actions on a connected seven-edge plastic tree; one common prospective gain decodes all three actual CLR fields, aggregate loss strictly descends at every stage, all tasks remain contracted, and connector/private-write ablations separately destroy routing and retention",
    paper := "OSCILLATORY_SYSTEM_REALIZATION Phase 40; non-inert n=8 continuation of the Phase 39 overlap witness" }

def eightSiteThreeStarScope : String :=
  "one explicit eight-site seven-edge tree whose three overlapping three-bond star masks use every site and every support edge; targetReadout and the threshold 7*d are prospectively co-calibrated to the CLR-derived substrate scalars b and d, so the single common gain 1/8 is genuinely fixed across all three writes but this is not arbitrary-target or universal-common-law sufficiency; the mask-to-phase clamp is exogenous selection/action structure, not a target-derived relaxation law or an output of bare CLR; all three complete coupling fields are definitionally composed from scalar CLR before theorem-level addressed decoding, and closed matrices are proof comparison targets only; the connector controls omit one actuator bond and therefore are not norm-matched, while holding the relevant genuine source field, observed phase action, CLR constants, targets, gain, and threshold fixed; their exact zero-collateral theorems locate the failed routing transmission; connector-write deletion is not deletion of the underlying physical bond; the interior-private-write ablation preserves downstream routing but removes strict retention of the middle task; protected readout is a nonzero linear combination of active bonds, not a dormant channel; this is one n=8 construction, not a size-parametric family, and it claims no joint adaptive CTMC, runtime witness construction, arbitrary topology, arbitrary targets, or thermodynamic preference for the selected learning orientation"

end

end EightSiteThreeStarCLRWitness
end Foundation.Rung0
