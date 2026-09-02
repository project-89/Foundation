/-
Rung 0 -- one local raw-rate stabilization witness and a normalized-volume
obstruction for the finite star-chain learner.

The physical volume and the raw-record budget are separated at the carrier
level before any comparison is made.  A raw addressed rate then reads only an
explicit coupling field, phase word, site, and direction.  At the left
boundary of the initial star chain, the forward rate from the zero phase is
exactly independent of volume.

This local raw-clock fact does not make the normalized direct jump rows
projective.  A jump at a newly added site has positive mass in the larger
volume and restricts to a phase self-loop, whereas an active direct row in the
smaller volume has zero phase-self marginal.  The obstruction concerns only
the diagonal family whose volume and record budget are both `m`.
-/
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalSelectedStarTrace

namespace Foundation.Rung0

open MeasureTheory
open scoped BigOperators ENNReal

namespace SizeParametricStarChainJointAdaptiveProcess

open CLRCouplingFieldDynamics
open DegreeThreeStarChain
open SizeParametricStarChainCLRWitness
open FiniteNoisyOscillatorThermodynamics
open FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding
open FiniteRecordBudgetAdaptiveProcess
open FinitePushedRateJumpProcess
open SizeParametricStarChainJointAdaptiveProcessAsymptotics

noncomputable section

/-! ## Separate physical volume from raw-record budget -/

/-- The existing local law is meaningful at every record budget.  Only the
older `LocalJointState m` abbreviation identifies this second parameter with
the physical volume. -/
abbrev LocalVolumeBudgetState (volume budget : ℕ) :=
  JointState (PhaseState volume) (Action volume) budget

/-! ## Prefix restriction and one genuinely fresh site -/

/-- The order-preserving inclusion of an old physical site into a larger
star-chain volume. -/
def localVolumeSiteEmbed {m n : ℕ} (h : m ≤ n) (site : Site m) : Site n :=
  ⟨site.val, by omega⟩

@[simp]
theorem localVolumeSiteEmbed_val {m n : ℕ} (h : m ≤ n) (site : Site m) :
    (localVolumeSiteEmbed h site).val = site.val := rfl

/-- Restrict a larger phase word to the first `2*m+2` physical sites. -/
def localVolumePhaseRestrict {m n : ℕ} (h : m ≤ n)
    (phase : PhaseState n) : PhaseState m :=
  fun site ↦ phase (localVolumeSiteEmbed h site)

@[simp]
theorem localVolumePhaseRestrict_initialPhase {m n : ℕ} (h : m ≤ n) :
    localVolumePhaseRestrict h (initialPhase n) = initialPhase m := by
  funext site
  by_cases hleft : site = leftBoundary m
  · subst site
    simp [localVolumePhaseRestrict, localVolumeSiteEmbed, initialPhase,
      pulsePhase, leftBoundary]
  · have hembed : localVolumeSiteEmbed h site ≠ leftBoundary n := by
      intro heq
      apply hleft
      apply Fin.ext
      have hval := congrArg Fin.val heq
      simpa [localVolumeSiteEmbed, leftBoundary] using hval
    simp [localVolumePhaseRestrict, initialPhase, pulsePhase, hleft, hembed]

/-- The first wholly new site in volume `m+1`; it is the new task's spoke. -/
def localVolumeFreshSite (m : ℕ) : Site (m + 1) :=
  ⟨2 * m + 2, by omega⟩

@[simp]
theorem localVolumeFreshSite_val (m : ℕ) :
    (localVolumeFreshSite m).val = 2 * m + 2 := rfl

theorem localVolumeFreshSite_ne_embed (m : ℕ) (site : Site m) :
    localVolumeFreshSite m ≠
      localVolumeSiteEmbed (Nat.le_succ m) site := by
  intro heq
  have hval := congrArg Fin.val heq
  simp only [localVolumeFreshSite_val, localVolumeSiteEmbed_val] at hval
  omega

/-- A forward phase jump at the fresh site disappears under old-volume
restriction. -/
@[simp]
theorem localVolumePhaseRestrict_freshForward (m : ℕ)
    (phase : PhaseState (m + 1)) :
    localVolumePhaseRestrict (Nat.le_succ m)
        (indexedCyclicNeighbor (dyadicResolution_positive 0) phase
          (localVolumeFreshSite m, true)) =
      localVolumePhaseRestrict (Nat.le_succ m) phase := by
  funext site
  simp [localVolumePhaseRestrict, indexedCyclicNeighbor,
    cyclicForwardConfiguration,
    (localVolumeFreshSite_ne_embed m site).symm]

/-! ## A budget-free addressed raw phase clock -/

/-- Energy increment of one explicitly addressed cyclic phase proposal. -/
noncomputable def localVolumeAddressedEnergyIncrement (m : ℕ)
    (field : CouplingField (2 * m + 2)) (phase : PhaseState m)
    (index : Site m × Bool) : ℝ :=
  finiteKuramotoEnergy field (cyclicPhaseValue (dyadicResolution 0))
      (indexedCyclicNeighbor (dyadicResolution_positive 0) phase index) -
    finiteKuramotoEnergy field (cyclicPhaseValue (dyadicResolution 0)) phase

/-- Raw physical rate at an explicit finite-volume address.  There is no
history, budget, controller, or full-row normalization in this definition. -/
noncomputable def localVolumeAddressedRawRate (m : ℕ)
    (field : CouplingField (2 * m + 2)) (phase : PhaseState m)
    (index : Site m × Bool) : ℝ :=
  (physicalRates field).rate phase
    (indexedCyclicNeighbor (dyadicResolution_positive 0) phase index)

theorem localVolumeAddressedRawRate_positive (m : ℕ)
    (field : CouplingField (2 * m + 2)) (phase : PhaseState m)
    (index : Site m × Bool) :
    0 < localVolumeAddressedRawRate m field phase index := by
  exact physicalRate_positive_of_move field
    (indexedCyclicNeighbor_allowed
      (by norm_num [dyadicResolution]) phase index)

theorem localVolumeAddressedRawRate_eq (m : ℕ)
    (field : CouplingField (2 * m + 2)) (phase : PhaseState m)
    (index : Site m × Bool) :
    localVolumeAddressedRawRate m field phase index =
      phaseRatePrefactor * Real.exp (-(1 / 2 : ℝ) *
        localVolumeAddressedEnergyIncrement m field phase index) := by
  have hmove : CyclicNearestNeighborMove
      (NeZero.pos (dyadicResolution 0)) phase
      (indexedCyclicNeighbor (dyadicResolution_positive 0) phase index) := by
    simpa using
      (indexedCyclicNeighbor_allowed
        (by norm_num [dyadicResolution]) phase index)
  rw [localVolumeAddressedRawRate, physicalRates,
    cyclicGridSparseKuramotoRate_eq_thermalEdgeRate 1 1 field
      (by norm_num) (by norm_num) hmove]
  simp [finiteGridKuramotoEdgeRate, thermalEdgeRate,
    localVolumeAddressedEnergyIncrement, phaseRatePrefactor]

/-- The same addressed raw rate evaluated on a decoded state with an arbitrary
record budget. -/
noncomputable def localVolumeBudgetAddressedRawRate {m budget : ℕ}
    (state : LocalVolumeBudgetState m budget) (index : Site m × Bool) : ℝ :=
  localVolumeAddressedRawRate m
    (preCoupling (localJointLaw m) state) state.phase index

/-- On an active diagonal state, the existing proposal wrapper recovers the
budget-free addressed physical rate exactly. -/
theorem localDirectPhaseProposalRate_indexed_eq_addressed {m : ℕ}
    {state : LocalJointState m} (hactive : ¬ state.history.Terminal)
    (index : Site m × Bool) :
    localDirectPhaseProposalRate m state
        (indexedCyclicNeighbor (dyadicResolution_positive 0)
          state.phase index) =
      localVolumeBudgetAddressedRawRate state index := by
  simp [localDirectPhaseProposalRate, hactive,
    localVolumeBudgetAddressedRawRate, localVolumeAddressedRawRate]

/-! ## Exact stabilization at the fixed left boundary -/

/-- Exact algebraic localization of a one-coordinate Kuramoto-energy
increment. -/
theorem finiteKuramotoEnergy_sub_eq_incident
    {sites phaseCount : ℕ} (K : Fin sites → Fin sites → ℝ)
    (phaseValue : Fin phaseCount → ℝ)
    (before after : FinitePhaseConfiguration sites phaseCount)
    (site : Fin sites)
    (hother : ∀ other, other ≠ site → before other = after other) :
    finiteKuramotoEnergy K phaseValue after -
        finiteKuramotoEnergy K phaseValue before =
      ∑ i : Fin sites, ∑ j : Fin sites,
        if i = site ∨ j = site then
          K i j *
            (Real.cos
                (finitePhaseVector phaseValue before i -
                  finitePhaseVector phaseValue before j) -
              Real.cos
                (finitePhaseVector phaseValue after i -
                  finitePhaseVector phaseValue after j))
        else 0 := by
  classical
  unfold finiteKuramotoEnergy kuramotoEnergy
  rw [neg_sub_neg, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _hi
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro j _hj
  by_cases hincident : i = site ∨ j = site
  · rw [if_pos hincident]
    ring
  · rw [if_neg hincident]
    rcases not_or.mp hincident with ⟨hi, hj⟩
    have hi' := hother i hi
    have hj' := hother j hj
    simp [finitePhaseVector, hi', hj']

/-- Raw forward rate at the left boundary of the initial field and zero
phase. -/
noncomputable def localVolumeLeftBoundaryForwardRawRate (m : ℕ) : ℝ :=
  localVolumeAddressedRawRate m (initialCoupling m) (zeroPhase m)
    (leftBoundary m, true)

/-- The only changed ordered bond terms are the two orientations of connector
zero. -/
theorem localVolumeLeftBoundaryForwardEnergyIncrement_eq (m : ℕ) :
    localVolumeAddressedEnergyIncrement m (initialCoupling m) (zeroPhase m)
        (leftBoundary m, true) =
      2 * a := by
  classical
  let after : PhaseState m :=
    indexedCyclicNeighbor (dyadicResolution_positive 0) (zeroPhase m)
      (leftBoundary m, true)
  have hother : ∀ other, other ≠ leftBoundary m →
      zeroPhase m other = after other := by
    intro other hne
    simp [after, indexedCyclicNeighbor, cyclicForwardConfiguration,
      Function.update_of_ne hne]
  rw [localVolumeAddressedEnergyIncrement]
  change finiteKuramotoEnergy (initialCoupling m)
      (cyclicPhaseValue (dyadicResolution 0)) after -
      finiteKuramotoEnergy (initialCoupling m)
        (cyclicPhaseValue (dyadicResolution 0)) (zeroPhase m) = _
  rw [finiteKuramotoEnergy_sub_eq_incident
    (initialCoupling m) (cyclicPhaseValue (dyadicResolution 0))
    (zeroPhase m) after (leftBoundary m) hother]
  let right : Site m := connectorRight (0 : Connector m)
  have hright : right ≠ leftBoundary m := by
    exact (connector_endpoints_ne (0 : Connector m)).symm
  have hleftRight : leftBoundary m ≠ right := Ne.symm hright
  have hcoupling : initialCoupling m (leftBoundary m) right = a := by
    dsimp [right]
    calc
      edgeField (initialEdgeValue (m := m)) (leftBoundary m)
          (connectorRight (0 : Connector m)) =
          initialEdgeValue (.inl (0 : Connector m)) := by
        simpa only [connectorLeft_zero] using
          (edgeField_connector (initialEdgeValue (m := m))
            (0 : Connector m))
      _ = a := initialEdgeValue_connector_zero
  have hcouplingReverse : initialCoupling m right (leftBoundary m) = a := by
    rw [initialCoupling_symmetric]
    exact hcoupling
  have hterm (i j : Site m) :
      (if i = leftBoundary m ∨ j = leftBoundary m then
          initialCoupling m i j *
            (Real.cos
                (finitePhaseVector (cyclicPhaseValue (dyadicResolution 0))
                    (zeroPhase m) i -
                  finitePhaseVector (cyclicPhaseValue (dyadicResolution 0))
                    (zeroPhase m) j) -
              Real.cos
                (finitePhaseVector (cyclicPhaseValue (dyadicResolution 0))
                    after i -
                  finitePhaseVector (cyclicPhaseValue (dyadicResolution 0))
                    after j))
        else 0) =
      if (i = leftBoundary m ∧ j = right) ∨
          (i = right ∧ j = leftBoundary m) then a else 0 := by
    by_cases hi : i = leftBoundary m
    · subst i
      by_cases hj : j = right
      · subst j
        simp [after, hcoupling, indexedCyclicNeighbor,
          cyclicForwardConfiguration, zeroPhase, finitePhaseVector,
          cyclicSucc_phaseZero, hright, hleftRight, Real.cos_pi_div_two]
      · have hnotadj : ¬ (supportGraph m).Adj (leftBoundary m) j := by
          intro hadj
          apply hj
          simpa [right] using (supportGraph_leftBoundary_adj_iff j).mp hadj
        have hzero : initialCoupling m (leftBoundary m) j = 0 := by
          exact edgeField_eq_zero_of_not_adj initialEdgeValue
            (leftBoundary m) j hnotadj
        simp [hzero, hj, hleftRight]
    · by_cases hj : j = leftBoundary m
      · subst j
        by_cases hiright : i = right
        · subst i
          simp [after, hcouplingReverse, indexedCyclicNeighbor,
            cyclicForwardConfiguration, zeroPhase, finitePhaseVector,
            cyclicSucc_phaseZero, hright, hleftRight, Real.cos_pi_div_two]
        · have hnotadj : ¬ (supportGraph m).Adj (leftBoundary m) i := by
            intro hadj
            apply hiright
            simpa [right] using (supportGraph_leftBoundary_adj_iff i).mp hadj
          have hzero : initialCoupling m i (leftBoundary m) = 0 := by
            rw [initialCoupling_symmetric]
            exact edgeField_eq_zero_of_not_adj initialEdgeValue
              (leftBoundary m) i hnotadj
          simp [hi, hiright, hzero]
      · simp [hi, hj]
  simp_rw [hterm]
  have hsplit (i : Site m) :
      (if i = leftBoundary m then a else if i = right then a else 0) =
        (if i = leftBoundary m then a else 0) +
          (if i = right then a else 0) := by
    by_cases hileft : i = leftBoundary m
    · subst i
      simp [hleftRight]
    · simp [hileft]
  calc
    (∑ i : Site m, ∑ j : Site m,
        if (i = leftBoundary m ∧ j = right) ∨
            (i = right ∧ j = leftBoundary m) then a else 0) =
        ∑ i : Site m,
          if i = leftBoundary m then a else if i = right then a else 0 := by
      apply Finset.sum_congr rfl
      intro i _hi
      by_cases hileft : i = leftBoundary m
      · subst i
        simp [hleftRight]
      · by_cases hiright : i = right
        · subst i
          simp [hright]
        · simp [hileft, hiright]
    _ = 2 * a := by
      simp_rw [hsplit]
      rw [Finset.sum_add_distrib]
      simp
      ring

theorem localVolumeLeftBoundaryForwardRawRate_eq (m : ℕ) :
    localVolumeLeftBoundaryForwardRawRate m =
      phaseRatePrefactor * Real.exp (-a) := by
  rw [localVolumeLeftBoundaryForwardRawRate,
    localVolumeAddressedRawRate_eq,
    localVolumeLeftBoundaryForwardEnergyIncrement_eq]
  congr 2
  ring

/-- A literal all-volume equality for one fixed local physical clock. -/
theorem localVolumeLeftBoundaryForwardRawRate_stable (m n : ℕ) :
    localVolumeLeftBoundaryForwardRawRate m =
      localVolumeLeftBoundaryForwardRawRate n := by
  rw [localVolumeLeftBoundaryForwardRawRate_eq,
    localVolumeLeftBoundaryForwardRawRate_eq]

/-! ## Normalized phase marginals are not projective -/

/-- Forget history and retain only the phase coordinate of one direct row. -/
noncomputable def localDirectPhaseMarginal (m : ℕ)
    (source : LocalJointState m) : PMF (PhaseState m) :=
  (localDirectJumpRow m source).map JointState.phase

/-- Restrict the phase coordinate of a larger direct row to an old physical
prefix. -/
noncomputable def localDirectRestrictedPhaseMarginal {m n : ℕ} (h : m ≤ n)
    (source : LocalJointState n) : PMF (PhaseState m) :=
  (localDirectJumpRow n source).map
    (fun next ↦ localVolumePhaseRestrict h next.phase)

/-- An active direct row has no phase-self mass, even after forgetting its
history coordinate. -/
theorem localDirectPhaseMarginal_self_eq_zero {m : ℕ}
    {source : LocalJointState m} (hactive : ¬ source.history.Terminal) :
    localDirectPhaseMarginal m source source.phase = 0 := by
  classical
  rw [localDirectPhaseMarginal, PMF.map_apply]
  apply ENNReal.tsum_eq_zero.mpr
  intro next
  by_cases hphase : source.phase = next.phase
  · rw [if_pos hphase]
    apply bot_unique
    apply le_of_not_gt
    intro hpositive
    obtain ⟨nextPhase, hmove, hadvance⟩ :=
      exists_phaseMove_advance_eq_of_localDirectJumpRow_pos
        hactive hpositive
    have hnextPhase := congrArg JointState.phase hadvance
    rw [advance_phase_of_not_terminal (localJointLaw m)
      (policyAt (localJointLaw m) source) source nextPhase hactive] at hnextPhase
    have heq : nextPhase = source.phase := hnextPhase.trans hphase.symm
    subst nextPhase
    apply cyclicNearestNeighborMove_irrefl
      (dyadicResolution_positive 0) source.phase
    simpa [heq] using hmove
  · rw [if_neg hphase]

/-- In the next volume, a positive fresh-site jump collapses to the old
canonical initial phase under prefix restriction. -/
theorem canonicalInitial_freshRestrictedAtom_positive (m : ℕ) :
    0 < localDirectRestrictedPhaseMarginal (Nat.le_succ m)
      (canonicalState (m + 1) 0) (canonicalState m 0).phase := by
  classical
  let source : LocalJointState (m + 1) := canonicalState (m + 1) 0
  let nextPhase : PhaseState (m + 1) :=
    indexedCyclicNeighbor (dyadicResolution_positive 0) source.phase
      (localVolumeFreshSite m, true)
  let next : LocalJointState (m + 1) :=
    advance (localJointLaw (m + 1))
      (policyAt (localJointLaw (m + 1)) source) source nextPhase
  have hadapted : LocalActualFieldAdapted (m + 1) source := by
    simpa [source] using local_canonical_initial_actualFieldAdapted (m + 1)
  have hactive : ¬ source.history.Terminal := by
    simpa [source, canonicalState] using
      (canonicalHistory_not_terminal
        (⟨0, by omega⟩ : DegreeThreeStarChain.Task (m + 1)))
  have hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      source.phase nextPhase := by
    exact indexedCyclicNeighbor_allowed
      (by norm_num [dyadicResolution]) source.phase
        (localVolumeFreshSite m, true)
  have hrow : 0 < localDirectJumpRow (m + 1) source next :=
    lt_of_lt_of_le (localDirectAtomMinorant_positive (m + 1))
      (localDirectAtomMinorant_le_jumpRow_advance
        hadapted hactive hmove)
  have hnextPhase : next.phase = nextPhase := by
    exact advance_phase_of_not_terminal (localJointLaw (m + 1))
      (policyAt (localJointLaw (m + 1)) source) source nextPhase hactive
  have hrestrictSource :
      localVolumePhaseRestrict (Nat.le_succ m) source.phase =
        (canonicalState m 0).phase := by
    simpa [source, canonicalState, canonicalPhase] using
      (localVolumePhaseRestrict_initialPhase (Nat.le_succ m))
  have hrestrictNext :
      localVolumePhaseRestrict (Nat.le_succ m) next.phase =
        (canonicalState m 0).phase := by
    rw [hnextPhase]
    dsimp [nextPhase]
    rw [localVolumePhaseRestrict_freshForward, hrestrictSource]
  rw [localDirectRestrictedPhaseMarginal, PMF.map_apply]
  let summand (candidate : LocalJointState (m + 1)) : ℝ≥0∞ :=
    @ite ℝ≥0∞
      ((canonicalState m 0).phase =
        localVolumePhaseRestrict (Nat.le_succ m) candidate.phase)
      (Classical.propDecidable _)
      (localDirectJumpRow (m + 1) source candidate) 0
  change 0 < ∑' candidate, summand candidate
  refine lt_of_lt_of_le hrow ?_
  calc
    localDirectJumpRow (m + 1) source next =
        summand next := by
      simp [summand, hrestrictNext]
    _ ≤ _ := ENNReal.le_tsum next

/-- For every positive smaller volume, the canonical normalized direct phase
marginal is not the restriction of the next-volume marginal.  This compares
the existing diagonal family: both physical volume and record budget change. -/
theorem canonicalInitial_directPhaseMarginal_succ_not_projective
    (m : ℕ) (hm : 0 < m) :
    localDirectRestrictedPhaseMarginal (Nat.le_succ m)
        (canonicalState (m + 1) 0) ≠
      localDirectPhaseMarginal m (canonicalState m 0) := by
  intro heq
  have hactive : ¬ (canonicalState m 0).history.Terminal := by
    simpa [canonicalState] using
      (canonicalHistory_not_terminal (⟨0, hm⟩ : Task m))
  have hpositive := canonicalInitial_freshRestrictedAtom_positive m
  have hzero := localDirectPhaseMarginal_self_eq_zero hactive
  rw [heq, hzero] at hpositive
  exact lt_irrefl 0 hpositive

/-- Small exact regression: the four-site/budget-one marginal already differs
from the restriction of the six-site/budget-two marginal. -/
theorem canonicalInitial_directPhaseMarginal_one_two_not_projective :
    localDirectRestrictedPhaseMarginal (by omega : 1 ≤ 2)
        (canonicalState 2 0) ≠
      localDirectPhaseMarginal 1 (canonicalState 1 0) :=
  canonicalInitial_directPhaseMarginal_succ_not_projective 1 (by omega)

/-- Scope fence: a local raw-rate witness and a phase-marginal obstruction,
not an infinite-volume construction. -/
def localVolumeRateStabilizationScope : String :=
  "Physical volume and raw-record budget are separated only at the carrier " ++
  "definition.  An explicit field/phase/address raw rate is positive, has its " ++
  "exact thermal spelling, and at the initial-field zero-phase left-boundary " ++
  "forward edge equals phaseRatePrefactor*exp(-a) in every finite volume.  " ++
  "For every m>0, the canonical diagonal volume=budget normalized direct " ++
  "phase marginal in volume m is not the prefix restriction of volume m+1: " ++
  "a positive fresh-site jump collapses to prefix self mass while the active " ++
  "smaller phase marginal has none.  No full joint restriction, fixed-budget " ++
  "projectivity, selector or current-task compatibility, arbitrary-site, " ++
  "arbitrary-field, learned-field, or statewise rate stabilization, compatible " ++
  "generator, Harris construction, Kolmogorov extension, tightness, Feller or " ++
  "cadlag theorem, nonexplosion, convergence, infinite-volume process, " ++
  "thermodynamic limit, learning limit, runtime claim, or architecture credit " ++
  "is asserted."

end

end SizeParametricStarChainJointAdaptiveProcess

end Foundation.Rung0
