/-
Rung 0 -- staged physical receipts for the nonorthogonal CLR witness.

On the four-site ring-plus-comparison-chord carrier, the two phase proposals
are evaluated under two separately frozen sparse
reversible laws.  The first law uses the primitive field; the second uses the
field produced by the first CLR write.  A fixed mismatch penalty assigns
strict energy descent to both already-validated phase proposals.

The positive product below is deliberately only a staged product of rates.
It is not a cylinder probability for one adaptive phase/coupling process.
-/
import Foundation.Rung0_Substrate.NonorthogonalCLRCouplingLearningWitness
import Foundation.Rung0_Substrate.DyadicKuramotoGeneratorDynkinBinding

namespace Foundation.Rung0

open Foundation.Meta
open SparseNoisyOscillatorThermodynamics
open FiniteNoisyOscillatorThermodynamics
open FiniteNonequilibriumFreeEnergy
open FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding
open CLRCouplingFieldDynamics

namespace NonorthogonalCLRCouplingLearningPhysics

open NonorthogonalCLRCouplingLearningWitness

noncomputable section

instance phaseStateNonempty : Nonempty PhaseState := ⟨initialPhase⟩

/-! ## Fixed phase-mismatch nudge -/

def alignment01 (phase : PhaseState) : ℝ :=
  Real.cos (cyclicPhaseValue 4 (phase 0) - cyclicPhaseValue 4 (phase 1))

def alignment12 (phase : PhaseState) : ℝ :=
  Real.cos (cyclicPhaseValue 4 (phase 1) - cyclicPhaseValue 4 (phase 2))

def alignment23 (phase : PhaseState) : ℝ :=
  Real.cos (cyclicPhaseValue 4 (phase 2) - cyclicPhaseValue 4 (phase 3))

/-- Engineered empirical bridge from the fixed mask tasks to a phase-energy
penalty: the first mask requests alignments `(1,1)` and the second `(0,0)`.
The shared `12` coordinate therefore participates in both terms.  This law
is not derived from the numeric represented targets. -/
def phaseMismatchLoss (phase : PhaseState) : ℝ :=
  (alignment01 phase - 1) ^ 2 + (alignment12 phase - 1) ^ 2 +
    alignment12 phase ^ 2 + alignment23 phase ^ 2

/-- Fixed primitive nudge strength.  It is engineered data, not learned. -/
def nudgeStrength : ℝ := 16

def nudgedEnergy (field : CouplingField 4) (phase : PhaseState) : ℝ :=
  finiteKuramotoEnergy field (cyclicPhaseValue 4) phase +
    nudgeStrength * phaseMismatchLoss phase

theorem phaseMismatchLoss_nonnegative (phase : PhaseState) :
    0 ≤ phaseMismatchLoss phase := by
  unfold phaseMismatchLoss
  positivity

@[simp] theorem initial_alignment01 : alignment01 initialPhase = 0 := by
  simp [alignment01, initialPhase, Real.cos_pi_div_two]

@[simp] theorem initial_alignment12 : alignment12 initialPhase = 0 := by
  simp [alignment12, initialPhase, Real.cos_pi_div_two]

@[simp] theorem initial_alignment23 : alignment23 initialPhase = 1 := by
  simp [alignment23, initialPhase]

@[simp] theorem first_alignment01 : alignment01 firstState.phase = 1 := by
  rw [first_phase_exact]
  simp [alignment01]

@[simp] theorem first_alignment12 : alignment12 firstState.phase = 1 := by
  rw [first_phase_exact]
  simp [alignment12]

@[simp] theorem first_alignment23 : alignment23 firstState.phase = 1 := by
  rw [first_phase_exact]
  simp [alignment23]

@[simp] theorem second_alignment01 : alignment01 secondState.phase = 1 := by
  rw [second_phase_exact]
  simp [alignment01]

@[simp] theorem second_alignment12 : alignment12 secondState.phase = 0 := by
  rw [second_phase_exact]
  simp [alignment12, Real.cos_pi_div_two]

@[simp] theorem second_alignment23 : alignment23 secondState.phase = 0 := by
  rw [second_phase_exact]
  simp [alignment23, Real.cos_pi_div_two]

theorem initial_phaseMismatchLoss_exact : phaseMismatchLoss initialPhase = 3 := by
  simp [phaseMismatchLoss]
  norm_num

theorem first_phaseMismatchLoss_exact : phaseMismatchLoss firstState.phase = 2 := by
  simp [phaseMismatchLoss]
  norm_num

theorem second_phaseMismatchLoss_exact : phaseMismatchLoss secondState.phase = 1 := by
  simp [phaseMismatchLoss]

/-! ## Exact field-sensitive energy ledger -/

theorem initialField_initialPhase_energy_exact :
    finiteKuramotoEnergy initialCoupling (cyclicPhaseValue 4) initialPhase = -11 := by
  unfold finiteKuramotoEnergy kuramotoEnergy
  simp_rw [Fin.sum_univ_four]
  simp [finitePhaseVector, initialCoupling, initialPhase,
    Real.cos_pi_div_two, Real.cos_neg]
  ring

theorem initialField_firstPhase_energy_exact :
    finiteKuramotoEnergy initialCoupling (cyclicPhaseValue 4) firstState.phase = -19 := by
  rw [first_phase_exact]
  unfold finiteKuramotoEnergy kuramotoEnergy
  simp_rw [Fin.sum_univ_four]
  simp [finitePhaseVector, initialCoupling]
  ring

theorem initialField_secondPhase_energy_exact :
    finiteKuramotoEnergy initialCoupling (cyclicPhaseValue 4) secondState.phase = -6 := by
  rw [second_phase_exact]
  unfold finiteKuramotoEnergy kuramotoEnergy
  simp_rw [Fin.sum_univ_four]
  simp [finitePhaseVector, initialCoupling, Real.cos_pi_div_two, Real.cos_neg]
  ring

theorem firstField_firstPhase_energy_exact :
    finiteKuramotoEnergy firstState.coupling (cyclicPhaseValue 4)
      firstState.phase = -21 := by
  rw [first_coupling_exact, first_phase_exact]
  unfold finiteKuramotoEnergy kuramotoEnergy
  simp_rw [Fin.sum_univ_four]
  simp [finitePhaseVector, firstCoupling]
  ring

theorem firstField_secondPhase_energy_exact :
    finiteKuramotoEnergy firstState.coupling (cyclicPhaseValue 4)
      secondState.phase = -7 := by
  rw [first_coupling_exact, second_phase_exact]
  unfold finiteKuramotoEnergy kuramotoEnergy
  simp_rw [Fin.sum_univ_four]
  simp [finitePhaseVector, firstCoupling, Real.cos_pi_div_two, Real.cos_neg]
  ring

theorem stageOne_source_nudgedEnergy_exact :
    nudgedEnergy initialCoupling initialPhase = 37 := by
  rw [nudgedEnergy, initialField_initialPhase_energy_exact,
    initial_phaseMismatchLoss_exact]
  norm_num [nudgeStrength]

theorem stageOne_observed_nudgedEnergy_exact :
    nudgedEnergy initialCoupling firstState.phase = 13 := by
  rw [nudgedEnergy, initialField_firstPhase_energy_exact,
    first_phaseMismatchLoss_exact]
  norm_num [nudgeStrength]

theorem stageTwo_source_nudgedEnergy_exact :
    nudgedEnergy firstState.coupling firstState.phase = 11 := by
  rw [nudgedEnergy, firstField_firstPhase_energy_exact,
    first_phaseMismatchLoss_exact]
  norm_num [nudgeStrength]

theorem stageTwo_observed_nudgedEnergy_exact :
    nudgedEnergy firstState.coupling secondState.phase = 9 := by
  rw [nudgedEnergy, firstField_secondPhase_energy_exact,
    second_phaseMismatchLoss_exact]
  norm_num [nudgeStrength]

theorem stageTwo_source_under_initialField_nudgedEnergy_exact :
    nudgedEnergy initialCoupling firstState.phase = 13 :=
  stageOne_observed_nudgedEnergy_exact

theorem stageTwo_observed_under_initialField_nudgedEnergy_exact :
    nudgedEnergy initialCoupling secondState.phase = 10 := by
  rw [nudgedEnergy, initialField_secondPhase_energy_exact,
    second_phaseMismatchLoss_exact]
  norm_num [nudgeStrength]

theorem stageOne_nudgedEnergy_strictly_descends :
    nudgedEnergy initialCoupling firstState.phase <
      nudgedEnergy initialCoupling initialPhase := by
  rw [stageOne_observed_nudgedEnergy_exact, stageOne_source_nudgedEnergy_exact]
  norm_num

theorem stageTwo_nudgedEnergy_strictly_descends :
    nudgedEnergy firstState.coupling secondState.phase <
      nudgedEnergy firstState.coupling firstState.phase := by
  rw [stageTwo_observed_nudgedEnergy_exact, stageTwo_source_nudgedEnergy_exact]
  norm_num

theorem first_withoutNudge_energy_descends :
    finiteKuramotoEnergy initialCoupling (cyclicPhaseValue 4) firstState.phase <
      finiteKuramotoEnergy initialCoupling (cyclicPhaseValue 4) initialPhase := by
  rw [initialField_firstPhase_energy_exact, initialField_initialPhase_energy_exact]
  norm_num

theorem second_withoutNudge_energy_increases :
    finiteKuramotoEnergy firstState.coupling (cyclicPhaseValue 4) firstState.phase <
      finiteKuramotoEnergy firstState.coupling (cyclicPhaseValue 4) secondState.phase := by
  rw [firstField_firstPhase_energy_exact, firstField_secondPhase_energy_exact]
  norm_num

/-! ## Two frozen reversible sparse laws -/

noncomputable def nudgedRates (field : CouplingField 4) :
    ReversibleSparseMarkovRates PhaseState :=
  (diffusionScaledSupportedAttempts
    (cyclicNearestNeighborMove_symmetric (dyadicResolution_positive 0))
    (cyclicNearestNeighborMove_irrefl (dyadicResolution_positive 0))
    1 1 (cyclicPhaseMesh (dyadicResolution 0))
    (nudgedEnergy field)
    (by norm_num) (by norm_num)
    (cyclicPhaseMesh_positive (dyadicResolution_positive 0))).boltzmannRates
      1 (nudgedEnergy field)

theorem nudgedRates_rate_eq_thermalEdgeRate (field : CouplingField 4)
    {before after : PhaseState}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      before after) :
    (nudgedRates field).rate before after =
      thermalEdgeRate 1 1 (cyclicPhaseMesh (dyadicResolution 0))
        (nudgedEnergy field) before after := by
  exact diffusionScaled_boltzmannRate_eq_thermalEdgeRate
    (cyclicNearestNeighborMove_symmetric (dyadicResolution_positive 0))
    (cyclicNearestNeighborMove_irrefl (dyadicResolution_positive 0))
    1 1 (cyclicPhaseMesh (dyadicResolution 0)) (nudgedEnergy field)
    (by norm_num) (by norm_num)
    (cyclicPhaseMesh_positive (dyadicResolution_positive 0)) hmove

theorem nudgedRates_detailedBalance (field : CouplingField 4) :
    (nudgedRates field).DetailedBalance (gibbsEquilibrium 1 (nudgedEnergy field)) := by
  exact SymmetricSupportedAttempts.boltzmannRates_detailedBalance _ 1
    (nudgedEnergy field)

theorem nudgedRate_positive_of_move (field : CouplingField 4)
    {before after : PhaseState}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      before after) :
    0 < (nudgedRates field).rate before after := by
  rw [nudgedRates_rate_eq_thermalEdgeRate field hmove]
  exact thermalEdgeRate_positive 1 1
    (cyclicPhaseMesh (dyadicResolution 0)) (nudgedEnergy field) before after
    (by norm_num) (by norm_num)
    (cyclicPhaseMesh_positive (dyadicResolution_positive 0))

theorem first_physical_rate_positive :
    0 < (nudgedRates initialCoupling).rate initialPhase firstState.phase :=
  nudgedRate_positive_of_move initialCoupling (by
    simpa [initialState] using first_phase_move_supported)

theorem second_physical_rate_positive :
    0 < (nudgedRates firstState.coupling).rate
      firstState.phase secondState.phase :=
  nudgedRate_positive_of_move firstState.coupling second_phase_move_supported

theorem first_rates_detailedBalance :
    (nudgedRates initialCoupling).DetailedBalance
      (gibbsEquilibrium 1 (nudgedEnergy initialCoupling)) :=
  nudgedRates_detailedBalance initialCoupling

theorem second_rates_detailedBalance :
    (nudgedRates firstState.coupling).DetailedBalance
      (gibbsEquilibrium 1 (nudgedEnergy firstState.coupling)) :=
  nudgedRates_detailedBalance firstState.coupling

theorem dyadicLevelZero_mesh_exact :
    cyclicPhaseMesh (dyadicResolution 0) = Real.pi / 2 := by
  unfold cyclicPhaseMesh dyadicResolution
  ring_nf

theorem first_physical_rate_exact :
    (nudgedRates initialCoupling).rate initialPhase firstState.phase =
      4 * Real.exp 12 / Real.pi ^ 2 := by
  have hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      initialPhase firstState.phase := by
    simpa [initialState] using first_phase_move_supported
  rw [nudgedRates_rate_eq_thermalEdgeRate initialCoupling hmove]
  rw [thermalEdgeRate, dyadicLevelZero_mesh_exact,
    stageOne_source_nudgedEnergy_exact, stageOne_observed_nudgedEnergy_exact]
  have hpi : Real.pi ≠ 0 := ne_of_gt Real.pi_pos
  field_simp [hpi]
  ring_nf

theorem second_physical_rate_exact :
    (nudgedRates firstState.coupling).rate firstState.phase secondState.phase =
      4 * Real.exp 1 / Real.pi ^ 2 := by
  rw [nudgedRates_rate_eq_thermalEdgeRate firstState.coupling
    second_phase_move_supported]
  rw [thermalEdgeRate, dyadicLevelZero_mesh_exact,
    stageTwo_source_nudgedEnergy_exact, stageTwo_observed_nudgedEnergy_exact]
  have hpi : Real.pi ≠ 0 := ne_of_gt Real.pi_pos
  field_simp [hpi]
  ring_nf

theorem second_physical_rate_under_initialField_exact :
    (nudgedRates initialCoupling).rate firstState.phase secondState.phase =
      4 * Real.exp ((3 : ℝ) / 2) / Real.pi ^ 2 := by
  rw [nudgedRates_rate_eq_thermalEdgeRate initialCoupling
    second_phase_move_supported]
  rw [thermalEdgeRate, dyadicLevelZero_mesh_exact,
    stageTwo_source_under_initialField_nudgedEnergy_exact,
    stageTwo_observed_under_initialField_nudgedEnergy_exact]
  have hpi : Real.pi ≠ 0 := ne_of_gt Real.pi_pos
  field_simp [hpi]
  ring_nf

theorem firstCLRWrite_strictly_changes_secondEdgeRate :
    (nudgedRates firstState.coupling).rate firstState.phase secondState.phase <
      (nudgedRates initialCoupling).rate firstState.phase secondState.phase := by
  rw [second_physical_rate_exact, second_physical_rate_under_initialField_exact]
  have hscale : 0 < 4 / Real.pi ^ 2 := by
    exact div_pos (by norm_num) (sq_pos_of_pos Real.pi_pos)
  have hexp : Real.exp 1 < Real.exp ((3 : ℝ) / 2) :=
    Real.exp_lt_exp.mpr (by norm_num)
  calc
    4 * Real.exp 1 / Real.pi ^ 2 =
        (4 / Real.pi ^ 2) * Real.exp 1 := by ring
    _ < (4 / Real.pi ^ 2) * Real.exp ((3 : ℝ) / 2) :=
      mul_lt_mul_of_pos_left hexp hscale
    _ = 4 * Real.exp ((3 : ℝ) / 2) / Real.pi ^ 2 := by ring

def stagedPhysicalRateProduct : ℝ :=
  (nudgedRates initialCoupling).rate initialPhase firstState.phase *
    (nudgedRates firstState.coupling).rate firstState.phase secondState.phase

theorem stagedPhysicalRateProduct_positive : 0 < stagedPhysicalRateProduct :=
  mul_pos first_physical_rate_positive second_physical_rate_positive

theorem staged_preFields_distinct : initialCoupling ≠ firstState.coupling := by
  intro h
  have h01 := congrFun (congrFun h 0) 1
  rw [first_coupling_exact] at h01
  norm_num [initialCoupling, firstCoupling] at h01

theorem staged_energy_functions_distinct :
    nudgedEnergy initialCoupling ≠ nudgedEnergy firstState.coupling := by
  intro h
  have hatFirst := congrFun h firstState.phase
  rw [stageOne_observed_nudgedEnergy_exact,
    stageTwo_source_nudgedEnergy_exact] at hatFirst
  norm_num at hatFirst

theorem second_reverse_physical_rate_positive :
    0 < (nudgedRates firstState.coupling).rate
      secondState.phase firstState.phase := by
  apply nudgedRate_positive_of_move
  exact (cyclicNearestNeighborMove_symmetric (dyadicResolution_positive 0)
    firstState.phase secondState.phase).mp second_phase_move_supported

structure NonorthogonalTwoStagePhysicalGuarantees : Prop where
  firstSupported : CyclicNearestNeighborMove (dyadicResolution_positive 0)
    initialPhase firstState.phase
  secondSupported : CyclicNearestNeighborMove (dyadicResolution_positive 0)
    firstState.phase secondState.phase
  firstEnergyDescent : nudgedEnergy initialCoupling firstState.phase <
    nudgedEnergy initialCoupling initialPhase
  secondEnergyDescent : nudgedEnergy firstState.coupling secondState.phase <
    nudgedEnergy firstState.coupling firstState.phase
  firstRateExact : (nudgedRates initialCoupling).rate initialPhase firstState.phase =
    4 * Real.exp 12 / Real.pi ^ 2
  secondRateExact : (nudgedRates firstState.coupling).rate
    firstState.phase secondState.phase = 4 * Real.exp 1 / Real.pi ^ 2
  stagedProductPositive : 0 < stagedPhysicalRateProduct
  firstDetailedBalance : (nudgedRates initialCoupling).DetailedBalance
    (gibbsEquilibrium 1 (nudgedEnergy initialCoupling))
  secondDetailedBalance : (nudgedRates firstState.coupling).DetailedBalance
    (gibbsEquilibrium 1 (nudgedEnergy firstState.coupling))
  firstWriteChangesSecondRate :
    (nudgedRates firstState.coupling).rate firstState.phase secondState.phase <
      (nudgedRates initialCoupling).rate firstState.phase secondState.phase
  secondBareMoveUphill :
    finiteKuramotoEnergy firstState.coupling (cyclicPhaseValue 4) firstState.phase <
      finiteKuramotoEnergy firstState.coupling (cyclicPhaseValue 4) secondState.phase
  reverseSupported : 0 < (nudgedRates firstState.coupling).rate
    secondState.phase firstState.phase

theorem nonorthogonalTwoStagePhysicalGuarantees :
    NonorthogonalTwoStagePhysicalGuarantees where
  firstSupported := by simpa [initialState] using first_phase_move_supported
  secondSupported := second_phase_move_supported
  firstEnergyDescent := stageOne_nudgedEnergy_strictly_descends
  secondEnergyDescent := stageTwo_nudgedEnergy_strictly_descends
  firstRateExact := first_physical_rate_exact
  secondRateExact := second_physical_rate_exact
  stagedProductPositive := stagedPhysicalRateProduct_positive
  firstDetailedBalance := first_rates_detailedBalance
  secondDetailedBalance := second_rates_detailedBalance
  firstWriteChangesSecondRate := firstCLRWrite_strictly_changes_secondEdgeRate
  secondBareMoveUphill := second_withoutNudge_energy_increases
  reverseSupported := second_reverse_physical_rate_positive

structure NonorthogonalTwoStepCompositeGuarantees : Prop where
  causalInterference : NonorthogonalTwoStepGuarantees
  stagedPhysics : NonorthogonalTwoStagePhysicalGuarantees

theorem nonorthogonalTwoStepCompositeGuarantees :
    NonorthogonalTwoStepCompositeGuarantees where
  causalInterference := nonorthogonalTwoStepGuarantees
  stagedPhysics := nonorthogonalTwoStagePhysicalGuarantees

def node_nonorthogonalTwoStepCompositeGuarantees : NodeMeta :=
  { decl := ``nonorthogonalTwoStepCompositeGuarantees, rung := 0, kind := .proven, root := .unrooted,
    title := "NONORTHOGONAL CLR WITH STAGED PHYSICS: an overlapping first CLR field write creates the residual cross-term that switches the next address and also changes the selected second edge's exact frozen-law rate; both validated phase proposals descend one explicit mismatch-nudged energy, while reverse thermal support remains positive",
    paper := "OSCILLATORY_SYSTEM_REALIZATION_2026-08-28 Phase 39 composite receipt; explicitly not one adaptive CTMC cylinder" }

def nonorthogonalTwoStagePhysicalScope : String :=
  "four-site reciprocal ring plus comparison chord at dyadic level zero; the chord is outside both main plastic masks but remains energy-active; fixed engineered phase-mismatch penalty of strength 16 is an empirical task-to-energy bridge rather than a consequence of numeric targetReadout; first sparse rate is frozen at initialCoupling and second at the CLR-derived firstState.coupling; exact positive rates and detailed balance hold separately; their product is staged support evidence only, not a path probability or cylinder of one adaptive process; the first CLR write changes both the selector and the numerical second-edge rate, the second move is bare-energy uphill, and reverse support remains positive; no joint adaptive generator, runtime receipt, relaxation theorem, or size-parametric claim"

end

end NonorthogonalCLRCouplingLearningPhysics
end Foundation.Rung0
