/-
Rung 0 -- physical receipts for the target-causal two-step CLR witness.

The logical two-step core deliberately separates phase proposal, support
validation, and coupling write.  This module supplies the missing physical
law for the two validated phase proposals.  A fixed target table contributes
an explicit squared alignment-mismatch penalty to the actual Kuramoto energy.
The first proposal is evaluated with the initial coupling field; the second
is evaluated with the CLR-derived first field.

Consequently the final positive product is a staged product of rates from two
separately frozen generator instances.  It is not a cylinder probability for
one adaptive CTMC, and no such path-law claim is made here.
-/
import Foundation.Rung0_Substrate.TargetCausalTwoStepCLRWitness
import Foundation.Rung0_Substrate.DyadicKuramotoGeneratorDynkinBinding

namespace Foundation.Rung0

open Foundation.Meta
open SparseNoisyOscillatorThermodynamics
open FiniteNoisyOscillatorThermodynamics
open FiniteNonequilibriumFreeEnergy
open FinitePhaseGridGeneratorConsistency
open FiniteFourierGeneratorAlgebra
open DyadicKuramotoGeneratorDynkinBinding
open CLRCouplingFieldDynamics

namespace TargetCausalTwoStepCLRPhysics

open TargetCausalTwoStepCLRWitness

noncomputable section

instance phaseStateNonempty : Nonempty PhaseState := ⟨initialPhase⟩

/-! ## Target-conditioned alignment mismatch and energy -/

/-- Actual cosine alignment at one prospective endpoint bond. -/
def phaseBondAlignment (phase : PhaseState) (bond : EndpointBond) : ℝ :=
  Real.cos
    (cyclicPhaseValue 8 (phase (bondMoving bond)) -
      cyclicPhaseValue 8 (phase (bondAnchor bond)))

/-- The target is an input to the physical phase law.  Both prospective
endpoint mismatches are charged, including the one not selected at the
current stage. -/
def phaseMismatchLoss (targets : TargetTable) (phase : PhaseState) : ℝ :=
  (phaseBondAlignment phase .left - targetAlignment (targets .left)) ^ 2 +
    (phaseBondAlignment phase .right - targetAlignment (targets .right)) ^ 2

/-- One fixed loss-penalty strength, shared by both stages. -/
def nudgeStrength : ℝ := 8

/-- Frozen-field target-conditioned physical energy.  This is the energy
counterpart of the loss-penalizing finite-temperature nudge sign `E + λL`. -/
def targetNudgedEnergy (targets : TargetTable) (field : CouplingField 4)
    (phase : PhaseState) : ℝ :=
  finiteKuramotoEnergy field (cyclicPhaseValue 8) phase +
    nudgeStrength * phaseMismatchLoss targets phase

theorem phaseMismatchLoss_nonnegative (targets : TargetTable)
    (phase : PhaseState) : 0 ≤ phaseMismatchLoss targets phase := by
  unfold phaseMismatchLoss
  positivity

theorem initial_left_alignment :
    phaseBondAlignment initialPhase .left = Real.sqrt 2 / 2 := by
  simp [phaseBondAlignment, initialPhase, bondMoving, bondAnchor,
    Real.cos_pi_div_four]

theorem initial_right_alignment :
    phaseBondAlignment initialPhase .right = Real.sqrt 2 / 2 := by
  simp [phaseBondAlignment, initialPhase, bondMoving, bondAnchor,
    Real.cos_pi_div_four]

theorem first_left_alignment :
    phaseBondAlignment firstState.phase .left = 1 := by
  rw [first_phase_exact]
  simp [phaseBondAlignment, bondMoving, bondAnchor]

theorem first_right_alignment :
    phaseBondAlignment firstState.phase .right = Real.sqrt 2 / 2 := by
  rw [first_phase_exact]
  simp [phaseBondAlignment, bondMoving, bondAnchor, Real.cos_pi_div_four]

theorem second_left_alignment :
    phaseBondAlignment secondState.phase .left = 1 := by
  rw [second_phase_exact]
  simp [phaseBondAlignment, bondMoving, bondAnchor]

theorem second_right_alignment :
    phaseBondAlignment secondState.phase .right = 0 := by
  rw [second_phase_exact]
  simp [phaseBondAlignment, bondMoving, bondAnchor, Real.cos_pi_div_two]

theorem initial_phaseMismatchLoss_exact :
    phaseMismatchLoss mixedTarget initialPhase = 2 - Real.sqrt 2 := by
  rw [phaseMismatchLoss, initial_left_alignment, initial_right_alignment]
  simp [mixedTarget]
  have hsqrt : (Real.sqrt 2) ^ 2 = (2 : ℝ) :=
    Real.sq_sqrt (by norm_num)
  nlinarith

theorem first_phaseMismatchLoss_exact :
    phaseMismatchLoss mixedTarget firstState.phase = 1 / 2 := by
  rw [phaseMismatchLoss, first_left_alignment, first_right_alignment]
  simp [mixedTarget]
  have hsqrt : (Real.sqrt 2) ^ 2 = (2 : ℝ) :=
    Real.sq_sqrt (by norm_num)
  nlinarith

theorem second_phaseMismatchLoss_exact :
    phaseMismatchLoss mixedTarget secondState.phase = 0 := by
  rw [phaseMismatchLoss, second_left_alignment, second_right_alignment]
  norm_num [mixedTarget]

/-! ## Exact frozen-field energy accounting -/

theorem initialField_initialPhase_energy_exact :
    finiteKuramotoEnergy initialCoupling (cyclicPhaseValue 8) initialPhase =
      -2 - 4 * Real.sqrt 2 := by
  unfold finiteKuramotoEnergy kuramotoEnergy
  simp_rw [Fin.sum_univ_four]
  simp [finitePhaseVector, initialCoupling, initialPhase,
    Real.cos_pi_div_four, Real.cos_neg]
  ring

theorem initialField_firstPhase_energy_exact :
    finiteKuramotoEnergy initialCoupling (cyclicPhaseValue 8) firstState.phase =
      -6 - 2 * Real.sqrt 2 := by
  rw [first_phase_exact]
  unfold finiteKuramotoEnergy kuramotoEnergy
  simp_rw [Fin.sum_univ_four]
  simp [finitePhaseVector, initialCoupling, Real.cos_pi_div_four, Real.cos_neg]
  ring

theorem initialField_secondPhase_energy_exact :
    finiteKuramotoEnergy initialCoupling (cyclicPhaseValue 8)
      secondState.phase = -6 := by
  rw [second_phase_exact]
  unfold finiteKuramotoEnergy kuramotoEnergy
  simp_rw [Fin.sum_univ_four]
  simp [finitePhaseVector, initialCoupling, Real.cos_pi_div_two,
    Real.cos_neg]
  ring

theorem firstField_firstPhase_energy_exact :
    finiteKuramotoEnergy firstState.coupling (cyclicPhaseValue 8)
      firstState.phase = -6 - rho - 2 * Real.sqrt 2 := by
  rw [first_coupling_eq_setReciprocalBond, first_phase_exact]
  unfold finiteKuramotoEnergy kuramotoEnergy
  simp_rw [Fin.sum_univ_four]
  simp [finitePhaseVector, setReciprocalBond, initialCoupling,
    Real.cos_pi_div_four, Real.cos_neg]
  ring

theorem firstField_secondPhase_energy_exact :
    finiteKuramotoEnergy firstState.coupling (cyclicPhaseValue 8)
      secondState.phase = -6 - rho := by
  rw [first_coupling_eq_setReciprocalBond, second_phase_exact]
  unfold finiteKuramotoEnergy kuramotoEnergy
  simp_rw [Fin.sum_univ_four]
  simp [finitePhaseVector, setReciprocalBond, initialCoupling,
    Real.cos_pi_div_two, Real.cos_neg]
  ring

theorem stageOne_source_nudgedEnergy_exact :
    targetNudgedEnergy mixedTarget initialCoupling initialPhase =
      14 - 12 * Real.sqrt 2 := by
  rw [targetNudgedEnergy, initialField_initialPhase_energy_exact,
    initial_phaseMismatchLoss_exact]
  norm_num [nudgeStrength]
  ring

theorem stageOne_observed_nudgedEnergy_exact :
    targetNudgedEnergy mixedTarget initialCoupling firstState.phase =
      -2 - 2 * Real.sqrt 2 := by
  rw [targetNudgedEnergy, initialField_firstPhase_energy_exact,
    first_phaseMismatchLoss_exact]
  norm_num [nudgeStrength]
  ring

theorem initialField_second_nudgedEnergy_exact :
    targetNudgedEnergy mixedTarget initialCoupling secondState.phase = -6 := by
  rw [targetNudgedEnergy, initialField_secondPhase_energy_exact,
    second_phaseMismatchLoss_exact]
  norm_num [nudgeStrength]

theorem stageTwo_source_nudgedEnergy_exact :
    targetNudgedEnergy mixedTarget firstState.coupling firstState.phase =
      -2 - rho - 2 * Real.sqrt 2 := by
  rw [targetNudgedEnergy, firstField_firstPhase_energy_exact,
    first_phaseMismatchLoss_exact]
  norm_num [nudgeStrength]
  ring

theorem stageTwo_observed_nudgedEnergy_exact :
    targetNudgedEnergy mixedTarget firstState.coupling secondState.phase =
      -6 - rho := by
  rw [targetNudgedEnergy, firstField_secondPhase_energy_exact,
    second_phaseMismatchLoss_exact]
  norm_num [nudgeStrength]

theorem sqrt_two_lt_three_halves : Real.sqrt 2 < (3 : ℝ) / 2 := by
  have hsqrt_nonnegative : 0 ≤ Real.sqrt 2 := Real.sqrt_nonneg 2
  have hsqrt_sq : (Real.sqrt 2) ^ 2 = (2 : ℝ) :=
    Real.sq_sqrt (by norm_num)
  nlinarith

theorem stageOne_nudgedEnergy_strictly_descends :
    targetNudgedEnergy mixedTarget initialCoupling firstState.phase <
      targetNudgedEnergy mixedTarget initialCoupling initialPhase := by
  rw [stageOne_observed_nudgedEnergy_exact,
    stageOne_source_nudgedEnergy_exact]
  linarith [sqrt_two_lt_three_halves]

theorem stageTwo_nudgedEnergy_strictly_descends :
    targetNudgedEnergy mixedTarget firstState.coupling secondState.phase <
      targetNudgedEnergy mixedTarget firstState.coupling firstState.phase := by
  rw [stageTwo_observed_nudgedEnergy_exact,
    stageTwo_source_nudgedEnergy_exact]
  linarith [sqrt_two_lt_three_halves]

/-! ## Actual sparse cyclic rates, one frozen generator per stage -/

/-- Actual reversible sparse nearest-neighbour law for one fixed target table
and one frozen coupling field. -/
noncomputable def targetNudgedRates (targets : TargetTable)
    (field : CouplingField 4) : ReversibleSparseMarkovRates PhaseState :=
  (diffusionScaledSupportedAttempts
    (cyclicNearestNeighborMove_symmetric (dyadicResolution_positive 1))
    (cyclicNearestNeighborMove_irrefl (dyadicResolution_positive 1))
    1 1 (cyclicPhaseMesh (dyadicResolution 1))
    (targetNudgedEnergy targets field)
    (by norm_num) (by norm_num)
    (cyclicPhaseMesh_positive (dyadicResolution_positive 1))).boltzmannRates
      1 (targetNudgedEnergy targets field)

theorem targetNudgedRates_rate_eq_thermalEdgeRate
    (targets : TargetTable) (field : CouplingField 4)
    {before after : PhaseState}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 1)
      before after) :
    (targetNudgedRates targets field).rate before after =
      thermalEdgeRate 1 1 (cyclicPhaseMesh (dyadicResolution 1))
        (targetNudgedEnergy targets field) before after := by
  exact diffusionScaled_boltzmannRate_eq_thermalEdgeRate
    (cyclicNearestNeighborMove_symmetric (dyadicResolution_positive 1))
    (cyclicNearestNeighborMove_irrefl (dyadicResolution_positive 1))
    1 1 (cyclicPhaseMesh (dyadicResolution 1))
    (targetNudgedEnergy targets field)
    (by norm_num) (by norm_num)
    (cyclicPhaseMesh_positive (dyadicResolution_positive 1)) hmove

theorem targetNudgedRates_detailedBalance (targets : TargetTable)
    (field : CouplingField 4) :
    (targetNudgedRates targets field).DetailedBalance
      (gibbsEquilibrium 1 (targetNudgedEnergy targets field)) := by
  exact SymmetricSupportedAttempts.boltzmannRates_detailedBalance _ 1
    (targetNudgedEnergy targets field)

theorem targetNudgedRate_positive_of_move (targets : TargetTable)
    (field : CouplingField 4) {before after : PhaseState}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 1)
      before after) :
    0 < (targetNudgedRates targets field).rate before after := by
  rw [targetNudgedRates_rate_eq_thermalEdgeRate targets field hmove]
  exact thermalEdgeRate_positive 1 1
    (cyclicPhaseMesh (dyadicResolution 1))
    (targetNudgedEnergy targets field) before after
    (by norm_num) (by norm_num)
    (cyclicPhaseMesh_positive (dyadicResolution_positive 1))

theorem first_physical_rate_positive :
    0 < (targetNudgedRates mixedTarget initialCoupling).rate
      initialPhase firstState.phase :=
  targetNudgedRate_positive_of_move mixedTarget initialCoupling
    first_phase_move_supported

theorem second_physical_rate_positive :
    0 < (targetNudgedRates mixedTarget firstState.coupling).rate
      firstState.phase secondState.phase :=
  targetNudgedRate_positive_of_move mixedTarget firstState.coupling
    second_phase_move_supported

theorem first_physical_rates_detailedBalance :
    (targetNudgedRates mixedTarget initialCoupling).DetailedBalance
      (gibbsEquilibrium 1
        (targetNudgedEnergy mixedTarget initialCoupling)) :=
  targetNudgedRates_detailedBalance mixedTarget initialCoupling

theorem second_physical_rates_detailedBalance :
    (targetNudgedRates mixedTarget firstState.coupling).DetailedBalance
      (gibbsEquilibrium 1
        (targetNudgedEnergy mixedTarget firstState.coupling)) :=
  targetNudgedRates_detailedBalance mixedTarget firstState.coupling

theorem dyadicLevelOne_mesh_exact :
    cyclicPhaseMesh (dyadicResolution 1) = Real.pi / 4 := by
  unfold cyclicPhaseMesh dyadicResolution
  ring_nf

theorem first_physical_rate_exact :
    (targetNudgedRates mixedTarget initialCoupling).rate
        initialPhase firstState.phase =
      16 * Real.exp (8 - 5 * Real.sqrt 2) / Real.pi ^ 2 := by
  have hmove : CyclicNearestNeighborMove (dyadicResolution_positive 1)
      initialPhase firstState.phase := by
    simpa [initialState] using first_phase_move_supported
  rw [targetNudgedRates_rate_eq_thermalEdgeRate mixedTarget initialCoupling
    hmove]
  rw [thermalEdgeRate, dyadicLevelOne_mesh_exact,
    stageOne_source_nudgedEnergy_exact,
    stageOne_observed_nudgedEnergy_exact]
  have hpi : Real.pi ≠ 0 := ne_of_gt Real.pi_pos
  field_simp [hpi]
  ring_nf

theorem second_physical_rate_exact :
    (targetNudgedRates mixedTarget firstState.coupling).rate
        firstState.phase secondState.phase =
      16 * Real.exp (2 - Real.sqrt 2) / Real.pi ^ 2 := by
  rw [targetNudgedRates_rate_eq_thermalEdgeRate mixedTarget
    firstState.coupling second_phase_move_supported]
  rw [thermalEdgeRate, dyadicLevelOne_mesh_exact,
    stageTwo_source_nudgedEnergy_exact,
    stageTwo_observed_nudgedEnergy_exact]
  have hpi : Real.pi ≠ 0 := ne_of_gt Real.pi_pos
  field_simp [hpi]
  ring_nf

/-- Counterfactual receipt: on this particular second edge, the first CLR
write changes only the left-bond energy contribution, which is identical at
both edge endpoints.  The selected right-edge rate is therefore numerically
unchanged by the first coupling write even though the frozen energy functions
are distinct. -/
theorem second_physical_rate_under_initialField_exact :
    (targetNudgedRates mixedTarget initialCoupling).rate
        firstState.phase secondState.phase =
      16 * Real.exp (2 - Real.sqrt 2) / Real.pi ^ 2 := by
  rw [targetNudgedRates_rate_eq_thermalEdgeRate mixedTarget initialCoupling
    second_phase_move_supported]
  rw [thermalEdgeRate, dyadicLevelOne_mesh_exact,
    stageOne_observed_nudgedEnergy_exact,
    initialField_second_nudgedEnergy_exact]
  have hpi : Real.pi ≠ 0 := ne_of_gt Real.pi_pos
  field_simp [hpi]
  ring_nf

theorem second_selectedEdge_rate_invariant_under_firstWrite :
    (targetNudgedRates mixedTarget initialCoupling).rate
        firstState.phase secondState.phase =
      (targetNudgedRates mixedTarget firstState.coupling).rate
        firstState.phase secondState.phase := by
  rw [second_physical_rate_under_initialField_exact,
    second_physical_rate_exact]

/-! ## Staged product and its mandatory non-cylinder fence -/

/-- Product of the two positive rates, each read from its own frozen physical
generator.  This quantity is intentionally not named a path probability. -/
def stagedPhysicalRateProduct : ℝ :=
  (targetNudgedRates mixedTarget initialCoupling).rate
      initialPhase firstState.phase *
    (targetNudgedRates mixedTarget firstState.coupling).rate
      firstState.phase secondState.phase

theorem stagedPhysicalRateProduct_positive : 0 < stagedPhysicalRateProduct := by
  exact mul_pos first_physical_rate_positive second_physical_rate_positive

theorem staged_preFields_distinct : initialCoupling ≠ firstState.coupling := by
  intro h
  have hleft := congrFun (congrFun h 0) 1
  rw [initialCoupling_left, first_coupling_left_exact] at hleft
  linarith [rho_positive]

theorem staged_nudgedEnergy_functions_distinct :
    targetNudgedEnergy mixedTarget initialCoupling ≠
      targetNudgedEnergy mixedTarget firstState.coupling := by
  intro h
  have hatFirst := congrFun h firstState.phase
  rw [stageOne_observed_nudgedEnergy_exact,
    stageTwo_source_nudgedEnergy_exact] at hatFirst
  linarith [rho_positive]

/-- The first write changes the selector even though it does not change the
numerical rate of the ultimately selected second edge.  This separates the
adaptive selection mechanism from an accidental local rate invariance. -/
theorem firstWrite_loadBearing_for_selector_not_secondEdgeRate :
    selectBond mixedTarget initialCoupling = .left ∧
      selectBond mixedTarget firstState.coupling = .right ∧
      (targetNudgedRates mixedTarget initialCoupling).rate
          firstState.phase secondState.phase =
        (targetNudgedRates mixedTarget firstState.coupling).rate
          firstState.phase secondState.phase :=
  ⟨first_selection, selector_switches_right,
    second_selectedEdge_rate_invariant_under_firstWrite⟩

/-! ## Honest ablations and reverse orientation -/

/-- The first phase move already descends the bare initial Kuramoto energy;
the nudge reinforces it but is not necessary for its orientation. -/
theorem first_withoutNudge_energy_descends :
    finiteKuramotoEnergy initialCoupling (cyclicPhaseValue 8) firstState.phase <
      finiteKuramotoEnergy initialCoupling (cyclicPhaseValue 8) initialPhase := by
  rw [initialField_firstPhase_energy_exact,
    initialField_initialPhase_energy_exact]
  linarith [sqrt_two_lt_three_halves]

/-- The second desired target move is uphill in the bare CLR-updated Kuramoto
field.  Its target-mismatch nudge is therefore load-bearing for the selected
energy orientation. -/
theorem second_withoutNudge_energy_increases :
    finiteKuramotoEnergy firstState.coupling (cyclicPhaseValue 8)
        firstState.phase <
      finiteKuramotoEnergy firstState.coupling (cyclicPhaseValue 8)
        secondState.phase := by
  rw [firstField_firstPhase_energy_exact,
    firstField_secondPhase_energy_exact]
  have hsqrt_positive : 0 < Real.sqrt 2 := Real.sqrt_pos.2 (by norm_num)
  linarith

/-- Reversibility preserves support in the reverse direction, while the
target-conditioned energy ordering reverses.  The learning orientation is an
extra selection law, not one-way thermal support. -/
theorem second_reverse_physical_rate_positive :
    0 < (targetNudgedRates mixedTarget firstState.coupling).rate
      secondState.phase firstState.phase := by
  apply targetNudgedRate_positive_of_move
  exact (cyclicNearestNeighborMove_symmetric (dyadicResolution_positive 1)
    firstState.phase secondState.phase).mp second_phase_move_supported

theorem second_reverse_nudgedEnergy_increases :
    targetNudgedEnergy mixedTarget firstState.coupling secondState.phase <
      targetNudgedEnergy mixedTarget firstState.coupling firstState.phase :=
  stageTwo_nudgedEnergy_strictly_descends

/-! ## One constructed physical receipt -/

structure TargetCausalTwoStepPhysicalGuarantees : Prop where
  firstSupported : CyclicNearestNeighborMove (dyadicResolution_positive 1)
    initialPhase firstState.phase
  secondSupported : CyclicNearestNeighborMove (dyadicResolution_positive 1)
    firstState.phase secondState.phase
  firstNudgedEnergyDescent :
    targetNudgedEnergy mixedTarget initialCoupling firstState.phase <
      targetNudgedEnergy mixedTarget initialCoupling initialPhase
  secondNudgedEnergyDescent :
    targetNudgedEnergy mixedTarget firstState.coupling secondState.phase <
      targetNudgedEnergy mixedTarget firstState.coupling firstState.phase
  firstRatePositive :
    0 < (targetNudgedRates mixedTarget initialCoupling).rate
      initialPhase firstState.phase
  secondRatePositive :
    0 < (targetNudgedRates mixedTarget firstState.coupling).rate
      firstState.phase secondState.phase
  firstDetailedBalance :
    (targetNudgedRates mixedTarget initialCoupling).DetailedBalance
      (gibbsEquilibrium 1
        (targetNudgedEnergy mixedTarget initialCoupling))
  secondDetailedBalance :
    (targetNudgedRates mixedTarget firstState.coupling).DetailedBalance
      (gibbsEquilibrium 1
        (targetNudgedEnergy mixedTarget firstState.coupling))
  firstRateExact :
    (targetNudgedRates mixedTarget initialCoupling).rate
        initialPhase firstState.phase =
      16 * Real.exp (8 - 5 * Real.sqrt 2) / Real.pi ^ 2
  secondRateExact :
    (targetNudgedRates mixedTarget firstState.coupling).rate
        firstState.phase secondState.phase =
      16 * Real.exp (2 - Real.sqrt 2) / Real.pi ^ 2
  stagedProductPositive : 0 < stagedPhysicalRateProduct
  preFieldsDistinct : initialCoupling ≠ firstState.coupling
  physicalEnergyLawsDistinct :
    targetNudgedEnergy mixedTarget initialCoupling ≠
      targetNudgedEnergy mixedTarget firstState.coupling
  secondSelectedRateInvariant :
    (targetNudgedRates mixedTarget initialCoupling).rate
        firstState.phase secondState.phase =
      (targetNudgedRates mixedTarget firstState.coupling).rate
        firstState.phase secondState.phase
  secondBareMoveUphill :
    finiteKuramotoEnergy firstState.coupling (cyclicPhaseValue 8)
        firstState.phase <
      finiteKuramotoEnergy firstState.coupling (cyclicPhaseValue 8)
        secondState.phase
  reverseRatePositive :
    0 < (targetNudgedRates mixedTarget firstState.coupling).rate
      secondState.phase firstState.phase

theorem targetCausalTwoStepPhysicalGuarantees :
    TargetCausalTwoStepPhysicalGuarantees where
  firstSupported := first_phase_move_supported
  secondSupported := second_phase_move_supported
  firstNudgedEnergyDescent := stageOne_nudgedEnergy_strictly_descends
  secondNudgedEnergyDescent := stageTwo_nudgedEnergy_strictly_descends
  firstRatePositive := first_physical_rate_positive
  secondRatePositive := second_physical_rate_positive
  firstDetailedBalance := first_physical_rates_detailedBalance
  secondDetailedBalance := second_physical_rates_detailedBalance
  firstRateExact := first_physical_rate_exact
  secondRateExact := second_physical_rate_exact
  stagedProductPositive := stagedPhysicalRateProduct_positive
  preFieldsDistinct := staged_preFields_distinct
  physicalEnergyLawsDistinct := staged_nudgedEnergy_functions_distinct
  secondSelectedRateInvariant :=
    second_selectedEdge_rate_invariant_under_firstWrite
  secondBareMoveUphill := second_withoutNudge_energy_increases
  reverseRatePositive := second_reverse_physical_rate_positive

/-! ## Composite causal-and-physical receipt -/

/-- Pairing of the already constructed target-causal CLR conclusions with
the separately constructed staged physical conclusions.  This pairing adds
no adaptive path-law or cylinder field. -/
structure TargetCausalTwoStepCompositeGuarantees : Prop where
  causalCore : TargetCausalTwoStepGuarantees
  stagedPhysics : TargetCausalTwoStepPhysicalGuarantees

theorem targetCausalTwoStepCompositeGuarantees :
    TargetCausalTwoStepCompositeGuarantees where
  causalCore := targetCausalTwoStepGuarantees
  stagedPhysics := targetCausalTwoStepPhysicalGuarantees

def node_targetCausalTwoStepPhysicalGuarantees : NodeMeta :=
  { decl := ``targetCausalTwoStepPhysicalGuarantees, rung := 0, kind := .proven, root := .unrooted,
    title := "TARGET-CAUSAL TWO-STAGE PHYSICS: target alignment mismatch assigns strict energy descent and exact positive sparse thermal rates to two validated hard-clamp proposals under their own frozen coupling fields; the pre-fields differ but the selected second-edge rate is invariant, the second move is bare-energy uphill, and reverse support remains positive",
    paper := "OSCILLATORY_SYSTEM_REALIZATION_2026-08-28 Phase 38 physical receipt; explicitly not one adaptive CTMC cylinder" }

def node_targetCausalTwoStepCompositeGuarantees : NodeMeta :=
  { decl := ``targetCausalTwoStepCompositeGuarantees, rung := 0, kind := .proven, root := .unrooted,
    title := "TARGET-CAUSAL TWO-STEP CLR WITH STAGED PHYSICS: the prospective target-conditioned residual selector chooses each address before the subsequent target phase nudge feeds its theorem-derived CLR write; constructed target-nudged sparse rates certify each supported energy-descending proposal under its own frozen field, and their positive product is staged physics rather than an adaptive-cylinder law",
    paper := "OSCILLATORY_SYSTEM_REALIZATION_2026-08-28 Phase 38 composite receipt; causal core plus separately frozen physical stages" }

def targetCausalTwoStepPhysicalScope : String :=
  "dyadic level one; fixed mixed target; squared alignment-mismatch nudge with strength 8; first constructed target-nudged sparse rate uses initialCoupling and second uses the CLR-derived firstState.coupling; both nearest-neighbor moves have exact positive rates and strict target-nudged-energy descent; their product is only a staged positivity receipt because the frozen pre-fields and energy functions differ, not a probability or cylinder in one adaptive CTMC; on the selected second edge the left coupling write contributes an equal endpoint offset, so that edge's numerical rate is invariant and the first write is load-bearing for selector switching rather than rate causation; the first move already descends bare Kuramoto energy, while the nudge is load-bearing to reverse the second move's bare uphill orientation; reverse thermal support remains positive; no relaxation-to-minimizer, adaptive generator path law, runtime receipt, or joint all-time phase/coupling process"

end

end TargetCausalTwoStepCLRPhysics
end Foundation.Rung0
