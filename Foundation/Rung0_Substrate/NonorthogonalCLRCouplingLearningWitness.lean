/-
Rung 0 -- an explicit two-step CLR witness with load-bearing interference.

The four-site carrier is a reciprocal ring plus a comparison chord

  0 -- 1
  |  / |
  3 -- 2

with plastic masks `01+12` and `12+23`.  They overlap on the actual
reciprocal coupling coordinate `12`; their Frobenius inner product is two.
The `30` bond is a nonzero protected channel.

Both post-fields are definitionally composed from the existing scalar CLR
Euler law.  Their addressed-update forms, the collateral residual, selector
switch, order defect, contractions, and ablations are theorem conclusions.
No adaptive path law or runtime receipt is claimed here.
-/
import Foundation.Rung0_Substrate.MaskedCLRCouplingFieldDynamics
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

namespace NonorthogonalCLRCouplingLearningWitness

noncomputable section

abbrev CouplingRepresentation := EuclideanSpace ℝ (Fin 4 × Fin 4)

inductive PlasticMask where
  | left
  | right
deriving DecidableEq, Repr

/-- The two overlapping plastic cues. -/
def maskCue : PlasticMask → CouplingRepresentation
  | .left => adjacentPairCue 0 1 2
  | .right => adjacentPairCue 1 2 3

def leftCue : CouplingRepresentation := maskCue .left
def rightCue : CouplingRepresentation := maskCue .right

/-- Reciprocal bond `30`, disjoint from both plastic masks. -/
def protectedCue : CouplingRepresentation := reciprocalBondCue 3 0

/-- Fixed rational represented targets, declared before either CLR field. -/
def targetReadout : PlasticMask → ℝ
  | .left => 12
  | .right => 29 / 4

/-- Reciprocal ring with the right private bond prospectively equalized to
the left mask's intended post-write scalar value. -/
def initialCoupling : CouplingField 4 :=
  ![![0, 2, 2, 1],
    ![2, 0, 2, 0],
    ![2, 2, 0, 5 / 2],
    ![1, 0, 5 / 2, 0]]

@[simp] theorem initialCoupling_01 : initialCoupling 0 1 = 2 := rfl
@[simp] theorem initialCoupling_12 : initialCoupling 1 2 = 2 := rfl
@[simp] theorem initialCoupling_23 : initialCoupling 2 3 = 5 / 2 := rfl
@[simp] theorem initialCoupling_30 : initialCoupling 3 0 = 1 := rfl
@[simp] theorem initialCoupling_02 : initialCoupling 0 2 = 2 := rfl

theorem initialCoupling_symmetric (i j : Fin 4) :
    initialCoupling i j = initialCoupling j i := by
  fin_cases i <;> fin_cases j <;> rfl

abbrev Phase := Fin (dyadicResolution 0)
abbrev PhaseState := CyclicPhaseConfiguration 4 (dyadicResolution 0)

def phase0 : Phase := ⟨0, by norm_num [dyadicResolution]⟩
def phase1 : Phase := ⟨1, by norm_num [dyadicResolution]⟩

@[simp] theorem cyclicPhaseValue_phase0 : cyclicPhaseValue 4 phase0 = 0 := by
  simp [cyclicPhaseValue, phase0, dyadicResolution]

@[simp] theorem cyclicPhaseValue_phase1 :
    cyclicPhaseValue 4 phase1 = Real.pi / 2 := by
  simp [cyclicPhaseValue, phase1, dyadicResolution]
  ring

/-- Initial source and the two intended observed phase states. -/
def initialPhase : PhaseState := ![phase0, phase1, phase0, phase0]

def phaseNudge (mask : PlasticMask) (phase : PhaseState) : PhaseState :=
  match mask with
  | .left => Function.update phase 1 phase0
  | .right => Function.update phase 2 phase1

/-- Prospective represented residual.  The selector sees only the fixed
targets and the current coupling field. -/
def maskResidual (field : CouplingField 4) (mask : PlasticMask) : ℝ :=
  |addressedTargetError (targetReadout mask) (couplingVec field) (maskCue mask)|

/-- Maximum residual with a fixed left tie-break. -/
def selectMask (field : CouplingField 4) : PlasticMask :=
  if maskResidual field .right ≤ maskResidual field .left then .left else .right

structure AdaptiveState where
  phase : PhaseState
  coupling : CouplingField 4

def initialState : AdaptiveState where
  phase := initialPhase
  coupling := initialCoupling

/-- Fixed Bessel response at the common pre-write coupling `K=2`. -/
def rho : ℝ := R0 2

/-- Radius chosen once so the fully aligned `K=2` drift is exactly `1/2`.
It depends only on the fixed Bessel response, never on a post-field or target
error. -/
def matchedRadius : ℝ := 8 / (2 * rho - 1)

def leftGain : ℝ := 1 / 8

/-- Magnitude of the second zero-alignment CLR decrement at `K=5/2`. -/
def rightDrop : ℝ := 5 * (2 * rho - 1) / 8

/-- Positive mask-specific represented calibration.  Its `4/11` factor is
chosen from the fixed post-interference task error `11/4`, while `rightDrop`
comes from CLR.  It is therefore a derived CLR/error bridge, not primitive
task data or a common learning law. -/
def rightGain : ℝ := 4 * rightDrop / 11

def phaseVector (phase : PhaseState) : EuclideanSpace ℝ (Fin 4) :=
  finitePhaseVector (cyclicPhaseValue 4) phase

/-- One proposed adaptive step.  Selection precedes the phase action, and the
coupling field is then definitionally the appropriate adjacent-pair CLR
Euler composition. -/
def proposedStep (state : AdaptiveState) : AdaptiveState :=
  let selected := selectMask state.coupling
  let observed := phaseNudge selected state.phase
  { phase := observed
    coupling := match selected with
      | .left => selectedAdjacentPairCLREuler 1 matchedRadius 1
          (phaseVector observed) state.coupling 0 1 2
      | .right => selectedAdjacentPairCLREuler 1 matchedRadius 1
          (phaseVector observed) state.coupling 1 2 3 }

/-- Fail-closed executor: a diagonal or unsupported proposal cannot write. -/
def lawfulStep (state : AdaptiveState) : Option AdaptiveState := by
  classical
  let proposed := proposedStep state
  exact if CyclicNearestNeighborMove (dyadicResolution_positive 0)
    state.phase proposed.phase then some proposed else none

def firstState : AdaptiveState := proposedStep initialState
def secondState : AdaptiveState := proposedStep firstState

/-! ## Bessel calibration and cue geometry -/

theorem rho_positive : 0 < rho := by
  unfold rho R0
  exact div_pos (I1_pos 2 (by norm_num)) (I0_pos 2)

theorem rho_lt_one : rho < 1 := R0_lt_one 2

theorem rho_gt_half : (1 : ℝ) / 2 < rho := by
  have hsharp : 2 * (1 - rho ^ 2) < 2 * rho := by
    simpa [rho] using scha_sharp 2 (by norm_num)
  by_contra h
  have hle : rho ≤ 1 / 2 := le_of_not_gt h
  have hsum : 0 ≤ (1 : ℝ) / 2 + rho := by
    linarith [rho_positive]
  have hproduct : 0 ≤ ((1 : ℝ) / 2 - rho) * ((1 : ℝ) / 2 + rho) :=
    mul_nonneg (sub_nonneg.mpr hle) hsum
  nlinarith

theorem two_rho_sub_one_positive : 0 < 2 * rho - 1 := by
  linarith [rho_gt_half]

theorem matchedRadius_positive : 0 < matchedRadius := by
  exact div_pos (by norm_num) two_rho_sub_one_positive

theorem rightDrop_positive : 0 < rightDrop := by
  unfold rightDrop
  exact div_pos (mul_pos (by norm_num) two_rho_sub_one_positive) (by norm_num)

theorem rightDrop_lt_one : rightDrop < 1 := by
  unfold rightDrop
  linarith [rho_lt_one]

theorem rightDrop_lt_five_eighths : rightDrop < (5 : ℝ) / 8 := by
  unfold rightDrop
  linarith [rho_lt_one]

theorem rightGain_positive : 0 < rightGain := by
  unfold rightGain
  exact div_pos (mul_pos (by norm_num) rightDrop_positive) (by norm_num)

theorem leftCue_normSq : inner ℝ leftCue leftCue = 4 := by
  unfold leftCue maskCue adjacentPairCue reciprocalBondCue
  simp only [inner_add_left, inner_add_right]
  simp [EuclideanSpace.inner_single_left]
  norm_num

theorem rightCue_normSq : inner ℝ rightCue rightCue = 4 := by
  unfold rightCue maskCue adjacentPairCue reciprocalBondCue
  simp only [inner_add_left, inner_add_right]
  simp [EuclideanSpace.inner_single_left]
  norm_num

theorem cueOverlap_exact : inner ℝ leftCue rightCue = 2 := by
  simp [leftCue, rightCue, maskCue, adjacentPairCue, reciprocalBondCue,
    inner_add_left, inner_add_right,
    EuclideanSpace.inner_single_right]
  norm_num

theorem cueOverlap_nonzero : inner ℝ leftCue rightCue ≠ 0 := by
  rw [cueOverlap_exact]
  norm_num

theorem protectedCue_left_orthogonal : inner ℝ leftCue protectedCue = 0 := by
  simp [leftCue, protectedCue, maskCue, adjacentPairCue, reciprocalBondCue,
    inner_add_left, inner_add_right,
    EuclideanSpace.inner_single_right]

theorem protectedCue_right_orthogonal : inner ℝ rightCue protectedCue = 0 := by
  simp [rightCue, protectedCue, maskCue, adjacentPairCue, reciprocalBondCue,
    inner_add_left, inner_add_right,
    EuclideanSpace.inner_single_right]

/-! ## Initial residual selection -/

def initialRepresentation : CouplingRepresentation := couplingVec initialCoupling

theorem initial_left_readout : priorReadout initialRepresentation leftCue = 8 := by
  simp [initialRepresentation, leftCue, maskCue, adjacentPairCue,
    priorReadout, reciprocalBondCue, inner_add_right,
    EuclideanSpace.inner_single_right, initialCoupling]
  norm_num

theorem initial_right_readout : priorReadout initialRepresentation rightCue = 9 := by
  simp [initialRepresentation, rightCue, maskCue, adjacentPairCue,
    priorReadout, reciprocalBondCue, inner_add_right,
    EuclideanSpace.inner_single_right, initialCoupling]
  norm_num

theorem initial_left_error :
    addressedTargetError (targetReadout .left) initialRepresentation leftCue = 4 := by
  rw [addressedTargetError, initial_left_readout]
  norm_num [targetReadout]

theorem initial_right_error :
    addressedTargetError (targetReadout .right) initialRepresentation rightCue =
      -(7 / 4) := by
  rw [addressedTargetError, initial_right_readout]
  norm_num [targetReadout]

theorem initial_left_residual : maskResidual initialCoupling .left = 4 := by
  change |addressedTargetError (targetReadout .left) initialRepresentation leftCue| = 4
  rw [initial_left_error]
  norm_num

theorem initial_right_residual : maskResidual initialCoupling .right = 7 / 4 := by
  change |addressedTargetError (targetReadout .right) initialRepresentation rightCue| = 7 / 4
  rw [initial_right_error]
  norm_num

theorem first_selection : selectMask initialCoupling = .left := by
  simp [selectMask, initial_left_residual, initial_right_residual]
  norm_num

/-! ## First CLR-derived overlapping write -/

theorem first_phase_exact :
    firstState.phase = ![phase0, phase0, phase0, phase0] := by
  funext i
  fin_cases i <;>
    simp [firstState, proposedStep, initialState, first_selection,
      phaseNudge, initialPhase, phase0, phase1]

theorem first_phase_def : firstState.phase = phaseNudge .left initialPhase := by
  simp [firstState, proposedStep, initialState, first_selection]

theorem first_alignment_01 :
    Real.cos (phaseVector firstState.phase 0 - phaseVector firstState.phase 1) = 1 := by
  rw [first_phase_exact]
  simp [phaseVector, finitePhaseVector]

theorem first_alignment_12 :
    Real.cos (phaseVector firstState.phase 1 - phaseVector firstState.phase 2) = 1 := by
  rw [first_phase_exact]
  simp [phaseVector, finitePhaseVector]

theorem aligned_two_drift_exact : clrDrift 1 matchedRadius 1 2 = 1 / 2 := by
  unfold clrDrift matchedRadius rho
  have hne : 2 * R0 2 - 1 ≠ 0 := by
    simpa [rho] using two_rho_sub_one_positive.ne'
  field_simp [hne]
  ring

def firstCoupling : CouplingField 4 :=
  ![![0, 5 / 2, 2, 1],
    ![5 / 2, 0, 5 / 2, 0],
    ![2, 5 / 2, 0, 5 / 2],
    ![1, 0, 5 / 2, 0]]

theorem first_coupling_def :
    firstState.coupling = selectedAdjacentPairCLREuler 1 matchedRadius 1
      (phaseVector firstState.phase) initialCoupling 0 1 2 := by
  simp [firstState, proposedStep, initialState, first_selection]

theorem first_coupling_exact : firstState.coupling = firstCoupling := by
  rw [first_coupling_def]
  funext i j
  fin_cases i <;> fin_cases j <;>
    simp [selectedAdjacentPairCLREuler, selectedReciprocalCLREuler,
      setReciprocalBond, initialCoupling, firstCoupling,
      first_alignment_01, first_alignment_12, aligned_two_drift_exact]
  <;> ring

theorem firstCoupling_symmetric (i j : Fin 4) :
    firstState.coupling i j = firstState.coupling j i := by
  rw [first_coupling_def]
  exact selectedAdjacentPairCLREuler_symmetric 1 matchedRadius 1
    (phaseVector firstState.phase) initialCoupling 0 1 2
    initialCoupling_symmetric i j

def firstRepresentation : CouplingRepresentation := couplingVec firstState.coupling

theorem first_representation_eq_addressedUpdate :
    firstRepresentation = addressedDeltaUpdate leftGain (targetReadout .left)
      initialRepresentation leftCue := by
  rw [firstRepresentation, first_coupling_exact, addressedDeltaUpdate,
    initial_left_error]
  ext p
  rcases p with ⟨i, j⟩
  fin_cases i <;> fin_cases j <;>
    simp [firstCoupling, initialRepresentation, initialCoupling,
      leftGain, leftCue, maskCue, adjacentPairCue, reciprocalBondCue]
  <;> norm_num

theorem first_left_error :
    addressedTargetError (targetReadout .left) firstRepresentation leftCue = 2 := by
  rw [first_representation_eq_addressedUpdate,
    addressedTargetError_after_delta, leftCue_normSq, initial_left_error]
  norm_num [leftGain]

theorem first_right_error :
    addressedTargetError (targetReadout .right) firstRepresentation rightCue =
      -(11 / 4) := by
  rw [first_representation_eq_addressedUpdate,
    addressedTargetError_after_other_delta, initial_right_error,
    initial_left_error, cueOverlap_exact]
  norm_num [leftGain]

theorem first_interference_exact :
    addressedTargetError (targetReadout .right) firstRepresentation rightCue -
        addressedTargetError (targetReadout .right) initialRepresentation rightCue = -1 := by
  rw [first_right_error, initial_right_error]
  norm_num

theorem first_left_residual_after : maskResidual firstState.coupling .left = 2 := by
  rw [maskResidual]
  change |addressedTargetError (targetReadout .left) firstRepresentation leftCue| = 2
  rw [first_left_error]
  norm_num

theorem first_right_residual_after : maskResidual firstState.coupling .right = 11 / 4 := by
  rw [maskResidual]
  change |addressedTargetError (targetReadout .right) firstRepresentation rightCue| = 11 / 4
  rw [first_right_error]
  norm_num

theorem selector_switches_right : selectMask firstState.coupling = .right := by
  simp [selectMask, first_left_residual_after, first_right_residual_after]
  norm_num

/-! ## Second CLR-derived overlapping write -/

theorem second_phase_exact :
    secondState.phase = ![phase0, phase0, phase1, phase0] := by
  funext i
  fin_cases i <;>
    simp [secondState, proposedStep, selector_switches_right,
      phaseNudge, first_phase_exact, phase0, phase1]

theorem second_phase_def : secondState.phase = phaseNudge .right firstState.phase := by
  simp [secondState, proposedStep, selector_switches_right]

theorem second_alignment_12 :
    Real.cos (phaseVector secondState.phase 1 - phaseVector secondState.phase 2) = 0 := by
  rw [second_phase_exact]
  simp [phaseVector, finitePhaseVector, Real.cos_pi_div_two]

theorem second_alignment_23 :
    Real.cos (phaseVector secondState.phase 2 - phaseVector secondState.phase 3) = 0 := by
  rw [second_phase_exact]
  simp [phaseVector, finitePhaseVector, Real.cos_pi_div_two]

theorem zero_aligned_five_halves_drift_exact :
    clrDrift 1 matchedRadius 0 (5 / 2) = -rightDrop := by
  unfold clrDrift matchedRadius rightDrop rho
  have hne : 2 * R0 2 - 1 ≠ 0 := by
    simpa [rho] using two_rho_sub_one_positive.ne'
  field_simp [hne]
  ring

def secondCoupling : CouplingField 4 :=
  ![![0, 5 / 2, 2, 1],
    ![5 / 2, 0, 5 / 2 - rightDrop, 0],
    ![2, 5 / 2 - rightDrop, 0, 5 / 2 - rightDrop],
    ![1, 0, 5 / 2 - rightDrop, 0]]

theorem second_coupling_def :
    secondState.coupling = selectedAdjacentPairCLREuler 1 matchedRadius 1
      (phaseVector secondState.phase) firstState.coupling 1 2 3 := by
  simp [secondState, proposedStep, selector_switches_right]

theorem second_coupling_exact : secondState.coupling = secondCoupling := by
  rw [second_coupling_def, first_coupling_exact]
  funext i j
  fin_cases i <;> fin_cases j <;>
    simp [selectedAdjacentPairCLREuler, selectedReciprocalCLREuler,
      setReciprocalBond, firstCoupling, secondCoupling,
      second_alignment_12, second_alignment_23,
      zero_aligned_five_halves_drift_exact]
  <;> ring

theorem secondCoupling_symmetric (i j : Fin 4) :
    secondState.coupling i j = secondState.coupling j i := by
  rw [second_coupling_def]
  exact selectedAdjacentPairCLREuler_symmetric 1 matchedRadius 1
    (phaseVector secondState.phase) firstState.coupling 1 2 3
    firstCoupling_symmetric i j

def secondRepresentation : CouplingRepresentation := couplingVec secondState.coupling

theorem second_representation_eq_addressedUpdate :
    secondRepresentation = addressedDeltaUpdate rightGain (targetReadout .right)
      firstRepresentation rightCue := by
  rw [secondRepresentation, second_coupling_exact,
    addressedDeltaUpdate, first_right_error,
    firstRepresentation, first_coupling_exact]
  ext p
  rcases p with ⟨i, j⟩
  fin_cases i <;> fin_cases j <;>
    simp [secondCoupling, firstCoupling,
      rightGain, rightCue, maskCue,
      adjacentPairCue, reciprocalBondCue]
  <;> ring

theorem two_step_representation_eq_nestedAddressedUpdates :
    secondRepresentation =
      addressedDeltaUpdate rightGain (targetReadout .right)
        (addressedDeltaUpdate leftGain (targetReadout .left)
          initialRepresentation leftCue) rightCue := by
  rw [second_representation_eq_addressedUpdate,
    first_representation_eq_addressedUpdate]

/-! ## Guarded execution and exact task ledger -/

theorem first_phase_is_backward :
    firstState.phase = cyclicBackwardConfiguration
      (dyadicResolution_positive 0) initialPhase 1 := by
  rw [first_phase_exact]
  funext i
  fin_cases i <;>
    simp [cyclicBackwardConfiguration, cyclicPred, initialPhase, phase0,
      phase1, dyadicResolution]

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
      (dyadicResolution_positive 0) firstState.phase 2 := by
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
    (by norm_num [dyadicResolution] : 2 ≤ dyadicResolution 0) firstState.phase 2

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

theorem second_left_error :
    addressedTargetError (targetReadout .left) secondRepresentation leftCue =
      2 + 2 * rightDrop := by
  rw [second_representation_eq_addressedUpdate,
    addressedTargetError_after_other_delta, first_left_error,
    first_right_error]
  rw [show inner ℝ rightCue leftCue = 2 by
    simpa [real_inner_comm] using cueOverlap_exact]
  simp [rightGain]
  ring

theorem second_right_error :
    addressedTargetError (targetReadout .right) secondRepresentation rightCue =
      -(11 / 4 - 4 * rightDrop) := by
  rw [second_representation_eq_addressedUpdate,
    addressedTargetError_after_delta, rightCue_normSq, first_right_error]
  simp [rightGain]
  ring

theorem first_selected_error_strictly_contracts :
    |addressedTargetError (targetReadout .left) firstRepresentation leftCue| <
      |addressedTargetError (targetReadout .left) initialRepresentation leftCue| := by
  rw [first_left_error, initial_left_error]
  norm_num

theorem second_selected_error_strictly_contracts :
    |addressedTargetError (targetReadout .right) secondRepresentation rightCue| <
      |addressedTargetError (targetReadout .right) firstRepresentation rightCue| := by
  rw [second_right_error, first_right_error]
  have hremaining : 0 < (11 : ℝ) / 4 - 4 * rightDrop := by
    linarith [rightDrop_lt_five_eighths]
  rw [abs_neg, abs_of_pos hremaining]
  norm_num
  linarith [rightDrop_positive]

theorem first_task_survives_second_interference :
    |addressedTargetError (targetReadout .left) secondRepresentation leftCue| <
      |addressedTargetError (targetReadout .left) initialRepresentation leftCue| := by
  rw [second_left_error, initial_left_error]
  have hpositive : 0 < 2 + 2 * rightDrop := by linarith [rightDrop_positive]
  rw [abs_of_pos hpositive]
  norm_num
  linarith [rightDrop_lt_one]

theorem second_write_has_strict_collateral_cost :
    |addressedTargetError (targetReadout .left) firstRepresentation leftCue| <
      |addressedTargetError (targetReadout .left) secondRepresentation leftCue| := by
  rw [first_left_error, second_left_error]
  have hpositive : 0 < 2 + 2 * rightDrop := by linarith [rightDrop_positive]
  rw [abs_of_pos hpositive]
  norm_num
  linarith [rightDrop_positive]

def aggregateTaskLoss (representation : CouplingRepresentation) : ℝ :=
  (addressedTargetError (targetReadout .left) representation leftCue) ^ 2 +
    (addressedTargetError (targetReadout .right) representation rightCue) ^ 2

theorem initial_aggregateTaskLoss :
    aggregateTaskLoss initialRepresentation = 305 / 16 := by
  rw [aggregateTaskLoss, initial_left_error, initial_right_error]
  norm_num

theorem first_aggregateTaskLoss :
    aggregateTaskLoss firstRepresentation = 185 / 16 := by
  rw [aggregateTaskLoss, first_left_error, first_right_error]
  norm_num

theorem second_aggregateTaskLoss :
    aggregateTaskLoss secondRepresentation =
      185 / 16 - 14 * rightDrop + 20 * rightDrop ^ 2 := by
  rw [aggregateTaskLoss, second_left_error, second_right_error]
  ring

theorem second_write_strictly_decreases_aggregateTaskLoss :
    aggregateTaskLoss secondRepresentation < aggregateTaskLoss firstRepresentation := by
  rw [second_aggregateTaskLoss, first_aggregateTaskLoss]
  have hproduct : 0 < rightDrop * ((7 : ℝ) / 10 - rightDrop) :=
    mul_pos rightDrop_positive (by linarith [rightDrop_lt_five_eighths])
  nlinarith

theorem two_step_aggregateTaskLoss_strictly_decreases :
    aggregateTaskLoss secondRepresentation < aggregateTaskLoss initialRepresentation := by
  calc
    aggregateTaskLoss secondRepresentation < aggregateTaskLoss firstRepresentation :=
      second_write_strictly_decreases_aggregateTaskLoss
    _ = 185 / 16 := first_aggregateTaskLoss
    _ < 305 / 16 := by norm_num
    _ = aggregateTaskLoss initialRepresentation := initial_aggregateTaskLoss.symm

/-! ## Protected and overlapping readouts -/

theorem protected_readout_initial :
    priorReadout initialRepresentation protectedCue = 2 := by
  unfold initialRepresentation protectedCue
  rw [priorReadout_couplingVec_reciprocalBondCue initialCoupling (by decide)
    (initialCoupling_symmetric 0 3)]
  rw [initialCoupling_30]
  norm_num

theorem protected_readout_after_two :
    priorReadout secondRepresentation protectedCue = 2 := by
  rw [second_representation_eq_addressedUpdate]
  rw [addressedDelta_preserves_orthogonal_readout _ _ _ _ _
    protectedCue_right_orthogonal]
  rw [first_representation_eq_addressedUpdate]
  rw [addressedDelta_preserves_orthogonal_readout _ _ _ _ _
    protectedCue_left_orthogonal]
  exact protected_readout_initial

theorem protected_readout_preserved :
    priorReadout secondRepresentation protectedCue =
      priorReadout initialRepresentation protectedCue := by
  rw [protected_readout_after_two, protected_readout_initial]

def sharedCue : CouplingRepresentation := reciprocalBondCue 1 2

theorem shared_readout_initial : priorReadout initialRepresentation sharedCue = 4 := by
  unfold initialRepresentation sharedCue
  rw [priorReadout_couplingVec_reciprocalBondCue initialCoupling (by decide)
    (initialCoupling_symmetric 2 1)]
  rw [initialCoupling_12]
  norm_num

theorem shared_readout_after_first : priorReadout firstRepresentation sharedCue = 5 := by
  rw [firstRepresentation, first_coupling_exact]
  unfold sharedCue
  rw [priorReadout_couplingVec_reciprocalBondCue firstCoupling (by decide)
    (by simp [firstCoupling])]
  simp [firstCoupling]
  norm_num

theorem shared_readout_after_two :
    priorReadout secondRepresentation sharedCue = 5 - 2 * rightDrop := by
  rw [secondRepresentation, second_coupling_exact]
  unfold sharedCue
  rw [priorReadout_couplingVec_reciprocalBondCue secondCoupling (by decide)
    (by simp [secondCoupling])]
  simp [secondCoupling]
  ring

theorem overlapping_channel_is_not_protected :
    priorReadout firstRepresentation sharedCue ≠
      priorReadout initialRepresentation sharedCue := by
  rw [shared_readout_after_first, shared_readout_initial]
  norm_num

/-! ## Same-input controls: delete the shared write or erase its error -/

/-- The first physical phase is retained, but the first CLR mask is ablated
to its private `01` bond.  All targets, gains, and the downstream selector
are unchanged. -/
def sharedDeletedFirstCoupling : CouplingField 4 :=
  selectedReciprocalCLREuler 1 matchedRadius 1
    (phaseVector firstState.phase) initialCoupling 0 1

/-- Closed form used only as a comparison target for the actual single-bond
CLR ablation above. -/
def sharedDeletedFirstCouplingClosed : CouplingField 4 :=
  ![![0, 5 / 2, 2, 1],
    ![5 / 2, 0, 2, 0],
    ![2, 2, 0, 5 / 2],
    ![1, 0, 5 / 2, 0]]

theorem sharedDeletedFirstCoupling_exact :
    sharedDeletedFirstCoupling = sharedDeletedFirstCouplingClosed := by
  funext i j
  fin_cases i <;> fin_cases j <;>
    simp [sharedDeletedFirstCoupling, selectedReciprocalCLREuler,
      setReciprocalBond, initialCoupling, sharedDeletedFirstCouplingClosed,
      first_alignment_01, aligned_two_drift_exact]
  <;> ring

def sharedDeletedFirstState : AdaptiveState where
  phase := firstState.phase
  coupling := sharedDeletedFirstCoupling

def sharedDeletedFirstRepresentation : CouplingRepresentation :=
  couplingVec sharedDeletedFirstCoupling

theorem sharedDeletion_left_error :
    addressedTargetError (targetReadout .left)
      sharedDeletedFirstRepresentation leftCue = 3 := by
  rw [sharedDeletedFirstRepresentation, sharedDeletedFirstCoupling_exact]
  simp [addressedTargetError, targetReadout,
    priorReadout, leftCue, maskCue, adjacentPairCue, reciprocalBondCue,
    inner_add_right, EuclideanSpace.inner_single_right,
    sharedDeletedFirstCouplingClosed]
  norm_num

theorem sharedDeletion_right_error :
    addressedTargetError (targetReadout .right)
      sharedDeletedFirstRepresentation rightCue = -(7 / 4) := by
  rw [sharedDeletedFirstRepresentation, sharedDeletedFirstCoupling_exact]
  simp [addressedTargetError, targetReadout,
    priorReadout, rightCue, maskCue, adjacentPairCue, reciprocalBondCue,
    inner_add_right, EuclideanSpace.inner_single_right,
    sharedDeletedFirstCouplingClosed]
  norm_num

theorem sharedDeletion_kills_collateral :
    addressedTargetError (targetReadout .right)
        sharedDeletedFirstRepresentation rightCue =
      addressedTargetError (targetReadout .right)
        initialRepresentation rightCue := by
  rw [sharedDeletion_right_error, initial_right_error]

theorem sharedDeletion_selector_repeats_left :
    selectMask sharedDeletedFirstCoupling = .left := by
  have hleft : maskResidual sharedDeletedFirstCoupling .left = 3 := by
    change |addressedTargetError (targetReadout .left)
      sharedDeletedFirstRepresentation leftCue| = 3
    rw [sharedDeletion_left_error]
    norm_num
  have hright : maskResidual sharedDeletedFirstCoupling .right = 7 / 4 := by
    change |addressedTargetError (targetReadout .right)
      sharedDeletedFirstRepresentation rightCue| = 7 / 4
    rw [sharedDeletion_right_error]
    norm_num
  simp [selectMask, hleft, hright]
  norm_num

theorem sharedDeletion_repeated_phase_is_diagonal :
    phaseNudge (selectMask sharedDeletedFirstState.coupling)
        sharedDeletedFirstState.phase = sharedDeletedFirstState.phase := by
  rw [show selectMask sharedDeletedFirstState.coupling = .left by
    exact sharedDeletion_selector_repeats_left]
  rw [sharedDeletedFirstState, first_phase_exact]
  funext i
  fin_cases i <;> simp [phaseNudge, phase0]

theorem sharedDeletion_lawful_second_rejected :
    lawfulStep sharedDeletedFirstState = none := by
  classical
  simp only [lawfulStep]
  change (if CyclicNearestNeighborMove (dyadicResolution_positive 0)
      sharedDeletedFirstState.phase (proposedStep sharedDeletedFirstState).phase
    then some (proposedStep sharedDeletedFirstState) else none) = none
  rw [if_neg]
  · rw [show (proposedStep sharedDeletedFirstState).phase =
        phaseNudge (selectMask sharedDeletedFirstState.coupling)
          sharedDeletedFirstState.phase by
      simp [proposedStep]]
    rw [sharedDeletion_repeated_phase_is_diagonal]
    exact cyclicNearestNeighborMove_irrefl _ _

/-- Overlap alone is insufficient: if the first target error is erased, the
first write and its collateral effect both disappear. -/
theorem zero_first_error_overlap_has_no_effect :
    addressedTargetError (targetReadout .right)
        (addressedDeltaUpdate leftGain 8 initialRepresentation leftCue) rightCue =
      addressedTargetError (targetReadout .right) initialRepresentation rightCue := by
  apply addressedTargetError_after_other_delta_of_first_error_zero
  rw [addressedTargetError, initial_left_readout]
  norm_num

theorem zero_first_gain_overlap_has_no_effect :
    addressedTargetError (targetReadout .right)
        (addressedDeltaUpdate 0 (targetReadout .left)
          initialRepresentation leftCue) rightCue =
      addressedTargetError (targetReadout .right) initialRepresentation rightCue :=
  addressedTargetError_after_other_delta_zero_rate _ _ _ _ _

/-! ## Norm-matched orthogonal control and exact order defect -/

def orthogonalControlCue : CouplingRepresentation :=
  adjacentPairCue 1 0 2

theorem orthogonalControlCue_normSq :
    inner ℝ orthogonalControlCue orthogonalControlCue = 4 := by
  unfold orthogonalControlCue adjacentPairCue reciprocalBondCue
  simp only [inner_add_left, inner_add_right]
  simp [EuclideanSpace.inner_single_left]
  norm_num

theorem orthogonalControlCue_right :
    inner ℝ orthogonalControlCue rightCue = 0 := by
  simp [orthogonalControlCue, rightCue, maskCue, adjacentPairCue,
    reciprocalBondCue, inner_add_left, inner_add_right,
    EuclideanSpace.inner_single_right]

theorem orthogonalControl_initial_error :
    addressedTargetError (targetReadout .left)
      initialRepresentation orthogonalControlCue = 4 := by
  simp [addressedTargetError, targetReadout, initialRepresentation, orthogonalControlCue,
    adjacentPairCue,
    priorReadout, reciprocalBondCue, inner_add_right,
    EuclideanSpace.inner_single_right, initialCoupling]
  norm_num

def orthogonalControlInitialResidual (mask : PlasticMask) : ℝ :=
  match mask with
  | .left => |addressedTargetError (targetReadout .left)
      initialRepresentation orthogonalControlCue|
  | .right => |addressedTargetError (targetReadout .right)
      initialRepresentation rightCue|

def orthogonalControlInitialSelection : PlasticMask :=
  if orthogonalControlInitialResidual .right ≤
      orthogonalControlInitialResidual .left then .left else .right

theorem orthogonalControl_initial_selection :
    orthogonalControlInitialSelection = .left := by
  have hleft : orthogonalControlInitialResidual .left = 4 := by
    simp [orthogonalControlInitialResidual, orthogonalControl_initial_error]
  have hright : orthogonalControlInitialResidual .right = 7 / 4 := by
    change |addressedTargetError (targetReadout .right)
      initialRepresentation rightCue| = 7 / 4
    rw [initial_right_error]
    norm_num
  simp [orthogonalControlInitialSelection, hleft, hright]
  norm_num

def orthogonalControlPhase : PhaseState :=
  phaseNudge orthogonalControlInitialSelection initialPhase

theorem orthogonalControlPhase_eq_firstPhase :
    orthogonalControlPhase = firstState.phase := by
  rw [orthogonalControlPhase, orthogonalControl_initial_selection,
    first_phase_def]

def orthogonalControlCoupling : CouplingField 4 :=
  selectedAdjacentPairCLREuler 1 matchedRadius 1
    (phaseVector orthogonalControlPhase) initialCoupling 1 0 2

def orthogonalControlCouplingClosed : CouplingField 4 :=
  ![![0, 5 / 2, 5 / 2, 1],
    ![5 / 2, 0, 2, 0],
    ![5 / 2, 2, 0, 5 / 2],
    ![1, 0, 5 / 2, 0]]

theorem orthogonalControlCoupling_exact :
    orthogonalControlCoupling = orthogonalControlCouplingClosed := by
  funext i j
  fin_cases i <;> fin_cases j <;>
    simp [orthogonalControlCoupling, selectedAdjacentPairCLREuler,
      selectedReciprocalCLREuler, setReciprocalBond, initialCoupling,
      orthogonalControlCouplingClosed, orthogonalControlPhase_eq_firstPhase,
      first_phase_exact, phaseVector,
      finitePhaseVector, aligned_two_drift_exact]
  <;> ring

def orthogonalControlRepresentation : CouplingRepresentation :=
  couplingVec orthogonalControlCoupling

theorem orthogonalControl_representation_eq_addressedUpdate :
    orthogonalControlRepresentation = addressedDeltaUpdate leftGain
      (targetReadout .left) initialRepresentation orthogonalControlCue := by
  rw [orthogonalControlRepresentation, orthogonalControlCoupling_exact,
    addressedDeltaUpdate, orthogonalControl_initial_error]
  ext p
  rcases p with ⟨i, j⟩
  fin_cases i <;> fin_cases j <;>
    simp [orthogonalControlCouplingClosed, initialRepresentation,
      initialCoupling, leftGain, orthogonalControlCue, adjacentPairCue,
      reciprocalBondCue]
  <;> norm_num

theorem normMatchedOrthogonalControl_self_contracts :
    addressedTargetError (targetReadout .left)
        orthogonalControlRepresentation
        orthogonalControlCue = 2 := by
  rw [orthogonalControl_representation_eq_addressedUpdate,
    addressedTargetError_after_delta, orthogonalControlCue_normSq,
    orthogonalControl_initial_error]
  norm_num [leftGain]

theorem normMatchedOrthogonalControl_has_no_collateral :
    addressedTargetError (targetReadout .right)
        orthogonalControlRepresentation
        rightCue =
      addressedTargetError (targetReadout .right) initialRepresentation rightCue := by
  rw [orthogonalControl_representation_eq_addressedUpdate,
    addressedTargetError_after_other_delta, orthogonalControl_initial_error,
    orthogonalControlCue_right]
  ring

def residualWithLeftCue (candidate : CouplingRepresentation)
    (field : CouplingField 4) (mask : PlasticMask) : ℝ :=
  match mask with
  | .left => |addressedTargetError (targetReadout .left)
      (couplingVec field) candidate|
  | .right => |addressedTargetError (targetReadout .right)
      (couplingVec field) rightCue|

def selectWithLeftCue (candidate : CouplingRepresentation)
    (field : CouplingField 4) : PlasticMask :=
  if residualWithLeftCue candidate field .right ≤
      residualWithLeftCue candidate field .left then .left else .right

theorem selectWithLeftCue_main_eq_selectMask (field : CouplingField 4) :
    selectWithLeftCue leftCue field = selectMask field := by
  rfl

theorem orthogonalControl_selector_initially_left :
    selectWithLeftCue orthogonalControlCue initialCoupling = .left := by
  change orthogonalControlInitialSelection = .left
  exact orthogonalControl_initial_selection

theorem orthogonalControl_left_residual :
    residualWithLeftCue orthogonalControlCue orthogonalControlCoupling .left = 2 := by
  change |addressedTargetError (targetReadout .left)
    orthogonalControlRepresentation orthogonalControlCue| = 2
  rw [normMatchedOrthogonalControl_self_contracts]
  norm_num

theorem orthogonalControl_right_residual :
    residualWithLeftCue orthogonalControlCue orthogonalControlCoupling .right = 7 / 4 := by
  change |addressedTargetError (targetReadout .right)
    orthogonalControlRepresentation rightCue| = 7 / 4
  rw [normMatchedOrthogonalControl_has_no_collateral, initial_right_error]
  norm_num

theorem normMatchedOrthogonalControl_selector_stays_left :
    selectWithLeftCue orthogonalControlCue orthogonalControlCoupling = .left := by
  simp [selectWithLeftCue, orthogonalControl_left_residual,
    orthogonalControl_right_residual]
  norm_num

/-! ## Target, decoder, and frozen-write controls -/

def residualForTargets (targets : PlasticMask → ℝ) (field : CouplingField 4)
    (mask : PlasticMask) : ℝ :=
  |addressedTargetError (targets mask) (couplingVec field) (maskCue mask)|

def selectForTargets (targets : PlasticMask → ℝ)
    (field : CouplingField 4) : PlasticMask :=
  if residualForTargets targets field .right ≤
      residualForTargets targets field .left then .left else .right

theorem selectForTargets_current_eq_selectMask (field : CouplingField 4) :
    selectForTargets targetReadout field = selectMask field := by
  rfl

def swappedTargetReadout : PlasticMask → ℝ
  | .left => 29 / 4
  | .right => 12

theorem swappedTarget_selects_right_initially :
    selectForTargets swappedTargetReadout initialCoupling = .right := by
  have hleft : residualForTargets swappedTargetReadout initialCoupling .left = 3 / 4 := by
    change |addressedTargetError (29 / 4) initialRepresentation leftCue| = 3 / 4
    rw [addressedTargetError, initial_left_readout]
    norm_num
  have hright : residualForTargets swappedTargetReadout initialCoupling .right = 3 := by
    change |addressedTargetError 12 initialRepresentation rightCue| = 3
    rw [addressedTargetError, initial_right_readout]
    norm_num
  simp [selectForTargets, hleft, hright]
  norm_num

theorem targetSwap_changes_first_address :
    selectForTargets swappedTargetReadout initialCoupling ≠
      selectForTargets targetReadout initialCoupling := by
  rw [swappedTarget_selects_right_initially,
    selectForTargets_current_eq_selectMask, first_selection]
  decide

def overlapInsensitiveRightCue : CouplingRepresentation := reciprocalBondCue 2 3

theorem leftCue_overlapInsensitiveRightCue_orthogonal :
    inner ℝ leftCue overlapInsensitiveRightCue = 0 := by
  simp [leftCue, overlapInsensitiveRightCue, maskCue, adjacentPairCue,
    reciprocalBondCue, inner_add_left, inner_add_right,
    EuclideanSpace.inner_single_right]

theorem decoderWithoutSharedCoordinate_sees_no_interference :
    addressedTargetError (targetReadout .right) firstRepresentation
        overlapInsensitiveRightCue =
      addressedTargetError (targetReadout .right) initialRepresentation
        overlapInsensitiveRightCue := by
  rw [first_representation_eq_addressedUpdate,
    addressedTargetError_after_other_delta, initial_left_error,
    leftCue_overlapInsensitiveRightCue_orthogonal]
  ring

def frozenFirstState : AdaptiveState where
  phase := firstState.phase
  coupling := initialCoupling

theorem frozenFirst_selector_repeats_left :
    selectMask frozenFirstState.coupling = .left := first_selection

theorem frozenFirst_repeated_phase_is_diagonal :
    phaseNudge (selectMask frozenFirstState.coupling) frozenFirstState.phase =
      frozenFirstState.phase := by
  rw [frozenFirst_selector_repeats_left, frozenFirstState, first_phase_exact]
  funext i
  fin_cases i <;> simp [phaseNudge, phase0]

theorem frozenFirst_lawful_second_rejected : lawfulStep frozenFirstState = none := by
  classical
  simp only [lawfulStep]
  change (if CyclicNearestNeighborMove (dyadicResolution_positive 0)
      frozenFirstState.phase (proposedStep frozenFirstState).phase
    then some (proposedStep frozenFirstState) else none) = none
  rw [if_neg]
  · rw [show (proposedStep frozenFirstState).phase =
        phaseNudge (selectMask frozenFirstState.coupling) frozenFirstState.phase by
      simp [proposedStep]]
    rw [frozenFirst_repeated_phase_is_diagonal]
    exact cyclicNearestNeighborMove_irrefl _ _

/-! ## Forced reverse CLR order: an honesty control -/

/-- This counterfactual forces the right phase action before consulting the
adaptive selector. -/
def rightFirstPhase : PhaseState := phaseNudge .right initialPhase

def rightFirstCoupling : CouplingField 4 :=
  selectedAdjacentPairCLREuler 1 matchedRadius 1
    (phaseVector rightFirstPhase) initialCoupling 1 2 3

def rightThenLeftPhase : PhaseState := phaseNudge .left rightFirstPhase

def rightThenLeftCoupling : CouplingField 4 :=
  selectedAdjacentPairCLREuler 1 matchedRadius 1
    (phaseVector rightThenLeftPhase) rightFirstCoupling 0 1 2

theorem rightFirstPhase_exact :
    rightFirstPhase = ![phase0, phase1, phase1, phase0] := by
  funext i
  fin_cases i <;> simp [rightFirstPhase, phaseNudge, initialPhase, phase0, phase1]

theorem rightThenLeftPhase_exact : rightThenLeftPhase = secondState.phase := by
  unfold rightThenLeftPhase
  rw [second_phase_exact, rightFirstPhase_exact]
  funext i
  fin_cases i <;> simp [phaseNudge, phase0, phase1]

theorem rightFirst_alignment_12 :
    Real.cos (phaseVector rightFirstPhase 1 - phaseVector rightFirstPhase 2) = 1 := by
  rw [rightFirstPhase_exact]
  simp [phaseVector, finitePhaseVector]

theorem rightFirst_alignment_23 :
    Real.cos (phaseVector rightFirstPhase 2 - phaseVector rightFirstPhase 3) = 0 := by
  rw [rightFirstPhase_exact]
  simp [phaseVector, finitePhaseVector, Real.cos_pi_div_two]

def rightFirstCouplingClosed : CouplingField 4 :=
  ![![0, 2, 2, 1],
    ![2, 0, 5 / 2, 0],
    ![2, 5 / 2, 0, 5 / 2 - rightDrop],
    ![1, 0, 5 / 2 - rightDrop, 0]]

theorem rightFirstCoupling_exact : rightFirstCoupling = rightFirstCouplingClosed := by
  funext i j
  fin_cases i <;> fin_cases j <;>
    simp [rightFirstCoupling, selectedAdjacentPairCLREuler,
      selectedReciprocalCLREuler, setReciprocalBond, initialCoupling,
      rightFirstCouplingClosed, rightFirst_alignment_12,
      rightFirst_alignment_23, aligned_two_drift_exact,
      zero_aligned_five_halves_drift_exact]
  <;> ring

theorem rightThenLeft_alignment_01 :
    Real.cos (phaseVector rightThenLeftPhase 0 - phaseVector rightThenLeftPhase 1) = 1 := by
  rw [rightThenLeftPhase_exact, second_phase_exact]
  simp [phaseVector, finitePhaseVector]

theorem rightThenLeft_alignment_12 :
    Real.cos (phaseVector rightThenLeftPhase 1 - phaseVector rightThenLeftPhase 2) = 0 := by
  rw [rightThenLeftPhase_exact]
  exact second_alignment_12

theorem forced_reverse_CLR_order_commutes :
    rightThenLeftCoupling = secondState.coupling := by
  unfold rightThenLeftCoupling
  rw [second_coupling_exact, rightFirstCoupling_exact]
  funext i j
  fin_cases i <;> fin_cases j <;>
    simp [selectedAdjacentPairCLREuler,
      selectedReciprocalCLREuler, setReciprocalBond, rightFirstCouplingClosed,
      secondCoupling, rightThenLeft_alignment_01, rightThenLeft_alignment_12,
      aligned_two_drift_exact, zero_aligned_five_halves_drift_exact]
  <;> ring

def reverseAddressedRepresentation : CouplingRepresentation :=
  addressedDeltaUpdate leftGain (targetReadout .left)
    (addressedDeltaUpdate rightGain (targetReadout .right)
      initialRepresentation rightCue) leftCue

theorem addressed_order_defect_exact :
    secondRepresentation - reverseAddressedRepresentation =
      ((leftGain * rightGain * inner ℝ leftCue rightCue) *
          addressedTargetError (targetReadout .right)
            initialRepresentation rightCue) • leftCue -
        ((leftGain * rightGain * inner ℝ leftCue rightCue) *
          addressedTargetError (targetReadout .left)
            initialRepresentation leftCue) • rightCue := by
  rw [two_step_representation_eq_nestedAddressedUpdates,
    reverseAddressedRepresentation]
  exact addressedDeltaUpdate_order_defect _ _ _ _ _ _ _

theorem addressed_order_defect_coordinate_01 :
    (secondRepresentation - reverseAddressedRepresentation) (0, 1) =
      -(7 * rightDrop / 44) := by
  rw [addressed_order_defect_exact, initial_left_error, initial_right_error,
    cueOverlap_exact]
  simp [leftGain, rightGain, leftCue, rightCue, maskCue, adjacentPairCue,
    reciprocalBondCue]
  ring

theorem addressed_updates_do_not_commute :
    secondRepresentation ≠ reverseAddressedRepresentation := by
  intro h
  have hcoordinate := congrArg (fun w : CouplingRepresentation => w (0, 1)) h
  have hzero :
      (secondRepresentation - reverseAddressedRepresentation) (0, 1) = 0 := by
    simp [hcoordinate]
  rw [addressed_order_defect_coordinate_01] at hzero
  have : 0 < 7 * rightDrop / 44 :=
    div_pos (mul_pos (by norm_num) rightDrop_positive) (by norm_num)
  linarith

/-! ## Field invariants and compact headline receipt -/

theorem secondCoupling_nonnegative (i j : Fin 4) :
    0 ≤ secondState.coupling i j := by
  rw [second_coupling_exact]
  fin_cases i <;> fin_cases j <;>
    simp [secondCoupling] <;> linarith [rightDrop_lt_one]

def positiveSupportGraph (field : CouplingField 4) : SimpleGraph (Fin 4) where
  Adj i j := i ≠ j ∧ 0 < field i j ∧ 0 < field j i
  symm := by
    rintro i j ⟨hne, hij, hji⟩
    exact ⟨hne.symm, hji, hij⟩
  loopless := ⟨fun _ h ↦ h.1 rfl⟩

theorem pathGraph_le_second_positiveSupportGraph :
    SimpleGraph.pathGraph 4 ≤ positiveSupportGraph secondState.coupling := by
  intro i j hij
  rw [SimpleGraph.pathGraph_adj] at hij
  rw [second_coupling_exact]
  fin_cases i <;> fin_cases j <;>
    simp_all [positiveSupportGraph, secondCoupling] <;>
    linarith [rightDrop_lt_one]

theorem second_positiveSupportGraph_connected :
    (positiveSupportGraph secondState.coupling).Connected := by
  exact (SimpleGraph.pathGraph_connected 3).mono
    pathGraph_le_second_positiveSupportGraph

structure NonorthogonalTwoStepGuarantees : Prop where
  cuesOverlap : inner ℝ leftCue rightCue = 2
  cuesHaveNormFour : inner ℝ leftCue leftCue = 4 ∧ inner ℝ rightCue rightCue = 4
  firstLawful : lawfulStep initialState = some firstState
  secondLawful : lawfulStep firstState = some secondState
  firstDerived : firstRepresentation = addressedDeltaUpdate leftGain
    (targetReadout .left) initialRepresentation leftCue
  secondDerived : secondRepresentation = addressedDeltaUpdate rightGain
    (targetReadout .right) firstRepresentation rightCue
  selectorInteraction : selectMask initialCoupling = .left ∧
    selectMask firstState.coupling = .right
  collateralExact : addressedTargetError (targetReadout .right)
      firstRepresentation rightCue - addressedTargetError (targetReadout .right)
      initialRepresentation rightCue = -1
  firstContracts : |addressedTargetError (targetReadout .left)
      firstRepresentation leftCue| < |addressedTargetError (targetReadout .left)
      initialRepresentation leftCue|
  secondContracts : |addressedTargetError (targetReadout .right)
      secondRepresentation rightCue| < |addressedTargetError (targetReadout .right)
      firstRepresentation rightCue|
  firstTaskSurvivesInterference : |addressedTargetError (targetReadout .left)
      secondRepresentation leftCue| < |addressedTargetError (targetReadout .left)
      initialRepresentation leftCue|
  collateralHasStrictCost : |addressedTargetError (targetReadout .left)
      firstRepresentation leftCue| < |addressedTargetError (targetReadout .left)
      secondRepresentation leftCue|
  totalLossDescends : aggregateTaskLoss secondRepresentation <
    aggregateTaskLoss initialRepresentation
  secondStepLossDescends : aggregateTaskLoss secondRepresentation <
    aggregateTaskLoss firstRepresentation
  protectedPreserved : priorReadout secondRepresentation protectedCue =
    priorReadout initialRepresentation protectedCue
  protectedNonzero : priorReadout initialRepresentation protectedCue = 2
  orderDefectNonzero : secondRepresentation ≠ reverseAddressedRepresentation
  forcedCLRReverseCommutes : rightThenLeftCoupling = secondState.coupling
  sharedDeletionIsCLRDerived : sharedDeletedFirstCoupling =
    selectedReciprocalCLREuler 1 matchedRadius 1
      (phaseVector firstState.phase) initialCoupling 0 1
  sharedDeletionKillsSwitch : selectMask sharedDeletedFirstCoupling = .left
  sharedDeletionRejectsSecond : lawfulStep sharedDeletedFirstState = none
  orthogonalControlIsCLRDerived : orthogonalControlCoupling =
    selectedAdjacentPairCLREuler 1 matchedRadius 1
      (phaseVector orthogonalControlPhase) initialCoupling 1 0 2
  orthogonalControlSelectsLeftInitially :
    selectWithLeftCue orthogonalControlCue initialCoupling = .left
  orthogonalControlUsesSameObservedPhase : orthogonalControlPhase = firstState.phase
  orthogonalControlNormMatched :
    inner ℝ orthogonalControlCue orthogonalControlCue = inner ℝ leftCue leftCue
  orthogonalControlInitialErrorMatched :
    addressedTargetError (targetReadout .left) initialRepresentation
        orthogonalControlCue =
      addressedTargetError (targetReadout .left) initialRepresentation leftCue
  normMatchedOrthogonalControlDoesNotSwitch :
    selectWithLeftCue orthogonalControlCue orthogonalControlCoupling = .left
  frozenWriteRejectsSecond : lawfulStep frozenFirstState = none
  targetSwapChangesAddress : selectForTargets swappedTargetReadout initialCoupling ≠
    selectForTargets targetReadout initialCoupling
  decoderWithoutSharedCoordinateSeesNoInterference :
    addressedTargetError (targetReadout .right) firstRepresentation
        overlapInsensitiveRightCue =
      addressedTargetError (targetReadout .right) initialRepresentation
        overlapInsensitiveRightCue
  overlapAloneInsufficient : addressedTargetError (targetReadout .right)
      (addressedDeltaUpdate leftGain 8 initialRepresentation leftCue) rightCue =
    addressedTargetError (targetReadout .right) initialRepresentation rightCue
  postFieldSymmetric : ∀ i j, secondState.coupling i j = secondState.coupling j i
  postFieldNonnegative : ∀ i j, 0 ≤ secondState.coupling i j
  postSupportConnected : (positiveSupportGraph secondState.coupling).Connected

theorem nonorthogonalTwoStepGuarantees : NonorthogonalTwoStepGuarantees where
  cuesOverlap := cueOverlap_exact
  cuesHaveNormFour := ⟨leftCue_normSq, rightCue_normSq⟩
  firstLawful := lawful_first_step
  secondLawful := lawful_second_step
  firstDerived := first_representation_eq_addressedUpdate
  secondDerived := second_representation_eq_addressedUpdate
  selectorInteraction := ⟨first_selection, selector_switches_right⟩
  collateralExact := first_interference_exact
  firstContracts := first_selected_error_strictly_contracts
  secondContracts := second_selected_error_strictly_contracts
  firstTaskSurvivesInterference := first_task_survives_second_interference
  collateralHasStrictCost := second_write_has_strict_collateral_cost
  totalLossDescends := two_step_aggregateTaskLoss_strictly_decreases
  secondStepLossDescends := second_write_strictly_decreases_aggregateTaskLoss
  protectedPreserved := protected_readout_preserved
  protectedNonzero := protected_readout_initial
  orderDefectNonzero := addressed_updates_do_not_commute
  forcedCLRReverseCommutes := forced_reverse_CLR_order_commutes
  sharedDeletionIsCLRDerived := rfl
  sharedDeletionKillsSwitch := sharedDeletion_selector_repeats_left
  sharedDeletionRejectsSecond := sharedDeletion_lawful_second_rejected
  orthogonalControlIsCLRDerived := rfl
  orthogonalControlSelectsLeftInitially := orthogonalControl_selector_initially_left
  orthogonalControlUsesSameObservedPhase := orthogonalControlPhase_eq_firstPhase
  orthogonalControlNormMatched := by
    rw [orthogonalControlCue_normSq, leftCue_normSq]
  orthogonalControlInitialErrorMatched := by
    rw [orthogonalControl_initial_error, initial_left_error]
  normMatchedOrthogonalControlDoesNotSwitch :=
    normMatchedOrthogonalControl_selector_stays_left
  frozenWriteRejectsSecond := frozenFirst_lawful_second_rejected
  targetSwapChangesAddress := targetSwap_changes_first_address
  decoderWithoutSharedCoordinateSeesNoInterference :=
    decoderWithoutSharedCoordinate_sees_no_interference
  overlapAloneInsufficient := zero_first_error_overlap_has_no_effect
  postFieldSymmetric := secondCoupling_symmetric
  postFieldNonnegative := secondCoupling_nonnegative
  postSupportConnected := second_positiveSupportGraph_connected

def node_nonorthogonalTwoStepGuarantees : NodeMeta :=
  { decl := ``nonorthogonalTwoStepGuarantees, rung := 0, kind := .proven, root := .unrooted,
    title := "NONORTHOGONAL TWO-STEP CLR WITNESS: two actual reciprocal masks overlap on one coupling coordinate; the first lawful CLR write creates the cross-term required to switch the same selector, a same-source norm-matched orthogonal CLR control provably does not switch, and the second lawful write contracts its task while imposing a bounded collateral cost and decreasing aggregate loss",
    paper := "OSCILLATORY_SYSTEM_REALIZATION_2026-08-28 Phase 39; RSCH-3682144572b6bcbaf7f6 nonorthogonal continuation" }

def nonorthogonalTwoStepScope : String :=
  "four-site reciprocal ring plus one comparison chord that is dormant for the main plastic masks but energy-active in the physical ledger; two overlapping two-bond masks; fixed rational targets and a rational first represented gain, while the positive second represented gain is explicitly a derived CLR/error calibration rather than a common primitive learning rate; phase proposals are guarded nearest-neighbour moves; both full fields are definitionally composed from scalar CLR and only theorem-decoded as addressed updates; a same-source same-target same-strength orthogonal CLR mask removes collateral and strictly prevents the switch; shared-write deletion and frozen-first-write controls make the repeated clamp fail closed; target swap is only an address-selection ablation, not a full swapped learning trajectory; reversing the two decoded fixed addressed operators has a nonzero algebraic defect, but the separately forced reverse CLR phase schedule is proved to reach the same final field, so no physical CLR noncommutativity is claimed; no joint adaptive CTMC, runtime construction, arbitrary topology, arbitrary target, or size-parametric claim"

end

end NonorthogonalCLRCouplingLearningWitness
end Foundation.Rung0
