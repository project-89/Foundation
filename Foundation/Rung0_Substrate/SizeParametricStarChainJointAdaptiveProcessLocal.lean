/-
Rung 0 -- a phase-local write sibling of the size-parametric star-chain CLR
process.

The Phase 43 law accepted a write only at one globally prescribed phase
configuration.  The actuator, however, reads just three center-to-arm cosine
alignments.  This sibling makes that smaller physical cylinder the write gate.
The coupling selector remains global: locality here is a statement about the
sampled phase evidence, not about the controller's field readout.

The primitive gate below contains neither a stage table nor a replay oracle.
Replay against the certified CLR field is established afterward, for arbitrary
raw histories satisfying the adapted invariant.  Genuine local routes are
built only from nearest-neighbor changes at the selected center or its three
arms; no active self edge is introduced.
-/
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessAbsorption

namespace Foundation.Rung0

open scoped ENNReal
open MeasureTheory
open Foundation.Meta

namespace SizeParametricStarChainJointAdaptiveProcess

open CLRCouplingFieldDynamics
open ThreeBondStarCLRCouplingFieldDynamics
open DegreeThreeStarChain
open SizeParametricStarChainCLRWitness
open FiniteRecordBudgetAdaptiveProcess
open FinitePhaseGridGeneratorConsistency
open FiniteNoisyOscillatorThermodynamics

noncomputable section

/-! ## The phase-local evidence read by the actuator -/

/-- The complete phase evidence consumed by one selected three-bond actuator:
each of its three arm alignments has the parity-prescribed CLR value. -/
def LocalAligned {m : ℕ} (task : Task m) (phase : PhaseState m) : Prop :=
  Real.cos
      (finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) phase
          (center task) -
        finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) phase
          (leftArm task)) =
      taskAlignmentNat task.val ∧
    Real.cos
      (finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) phase
          (center task) -
        finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) phase
          (spoke task)) =
      taskAlignmentNat task.val ∧
    Real.cos
      (finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) phase
          (center task) -
        finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) phase
          (rightArm task)) =
      taskAlignmentNat task.val

@[simp]
theorem finitePhaseVector_cyclic_apply {m : ℕ} (phase : PhaseState m)
    (site : Site m) :
    finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) phase site =
      cyclicPhaseValue (dyadicResolution 0) (phase site) := rfl

theorem destinationPhase_localAligned {m : ℕ} (task : Task m) :
    LocalAligned task (destinationPhase task) := by
  constructor
  · rw [destinationPhase_vector_exact]
    exact phaseClamp_alignment task (leftArm task) (Or.inl rfl)
  · constructor
    · rw [destinationPhase_vector_exact]
      exact phaseClamp_alignment task (spoke task) (Or.inr (Or.inl rfl))
    · rw [destinationPhase_vector_exact]
      exact phaseClamp_alignment task (rightArm task) (Or.inr (Or.inr rfl))

/-- Equality of the three observed alignments is enough to identify the whole
three-bond actuator, even when every unobserved phase coordinate differs. -/
theorem actualActuator_localAligned_exact {m : ℕ}
    (field : CouplingField (2 * m + 2)) (task : Task m)
    (before after : PhaseState m) (haligned : LocalAligned task after) :
    actualActuator field (some task) before after =
      selectedTaskCLREuler task field := by
  rcases haligned with ⟨hleft, hspoke, hright⟩
  have hleft' := phaseClamp_alignment task (leftArm task) (Or.inl rfl)
  have hspoke' := phaseClamp_alignment task (spoke task)
    (Or.inr (Or.inl rfl))
  have hright' := phaseClamp_alignment task (rightArm task)
    (Or.inr (Or.inr rfl))
  change selectedThreeBondStarCLREuler 1 cycleRadius 1
      (finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) after)
      field (center task) (leftArm task) (spoke task) (rightArm task) =
    selectedThreeBondStarCLREuler 1 cycleRadius 1 (phaseClamp task)
      field (center task) (leftArm task) (spoke task) (rightArm task)
  unfold selectedThreeBondStarCLREuler selectedReciprocalCLREuler
  rw [hleft, hspoke, hright, hleft', hspoke', hright']

/-! ## A sibling law with the smaller gate -/

/-- A write still requires the globally decoded selector, but the phase check
is exactly the three local alignments read by the actuator plus a genuine
nearest-neighbor phase move. -/
def localWriteAdmissible {m : ℕ} (field : CouplingField (2 * m + 2))
    (action : Action m) (before after : PhaseState m) : Prop :=
  match action with
  | none => False
  | some task =>
      selectUniqueHot field = some task ∧
      LocalAligned task after ∧
      CyclicNearestNeighborMove (dyadicResolution_positive 0) before after

@[simp]
theorem localWriteAdmissible_none {m : ℕ}
    (field : CouplingField (2 * m + 2)) (before after : PhaseState m) :
    ¬ localWriteAdmissible field none before after := by
  simp [localWriteAdmissible]

def localJointLaw (m : ℕ) :
    Law (Phase := PhaseState m) (Action := Action m)
      (Coupling := CouplingField (2 * m + 2)) where
  initialCoupling := initialCoupling m
  actuator := actualActuator
  phaseRates := physicalRates
  policy := prospectivePolicy
  admissible := localWriteAdmissible

theorem writeAdmissible_implies_localWriteAdmissible {m : ℕ}
    {field : CouplingField (2 * m + 2)} {action : Action m}
    {before after : PhaseState m}
    (hwrite : writeAdmissible field action before after) :
    localWriteAdmissible field action before after := by
  cases action with
  | none => simp [writeAdmissible] at hwrite
  | some task =>
      rcases hwrite with ⟨hselect, rfl, hmove⟩
      exact ⟨hselect, destinationPhase_localAligned task, hmove⟩

def uniformQuarterPhase (m : ℕ) : PhaseState m := fun _ ↦ phaseQuarter

theorem uniformQuarterPhase_localAligned_taskZero {m : ℕ} (hm : 0 < m) :
    LocalAligned (⟨0, hm⟩ : Task m) (uniformQuarterPhase m) := by
  simp [LocalAligned, uniformQuarterPhase, taskAlignmentNat,
    finitePhaseVector]

theorem uniformQuarterPhase_ne_taskZero_destination {m : ℕ} (hm : 0 < m) :
    uniformQuarterPhase m ≠ destinationPhase (⟨0, hm⟩ : Task m) := by
  intro heq
  have hpoint := congrFun heq (center (⟨0, hm⟩ : Task m))
  have : phaseQuarter = phaseZero := by
    simpa [uniformQuarterPhase, destinationPhase, zeroPhase, taskEven] using hpoint
  exact phaseZero_ne_phaseQuarter this.symm

/-- For every nonempty budget, the local gate accepts a genuine move rejected
by the old global table.  The witness includes `m = 1`. -/
theorem localWriteAdmissible_strictly_weaker {m : ℕ} (hm : 0 < m) :
    ∃ (field : CouplingField (2 * m + 2)) (task : Task m)
        (before after : PhaseState m),
      localWriteAdmissible field (some task) before after ∧
        ¬ writeAdmissible field (some task) before after := by
  let task : Task m := ⟨0, hm⟩
  let after := uniformQuarterPhase m
  let before := forwardPhaseNeighbor after (center task)
  refine ⟨actualField m 0, task, before, after, ?_, ?_⟩
  · refine ⟨?_, uniformQuarterPhase_localAligned_taskZero hm, ?_⟩
    · simpa [task] using (actual_selection task)
    · exact (forwardPhaseNeighbor_adj after (center task)).symm
  · intro hold
    apply uniformQuarterPhase_ne_taskZero_destination hm
    simpa [task, after] using hold.2.1

/-! ## A four-letter local repair program -/

/-- Roles zero through three are center, left arm, spoke, and right arm. -/
abbrev StarPhaseProfile := Fin 4 → Phase

def starSite {m : ℕ} (task : Task m) (role : Fin 4) : Site m :=
  if role.val = 0 then center task
  else if role.val = 1 then leftArm task
  else if role.val = 2 then spoke task
  else rightArm task

theorem starSite_injective {m : ℕ} (task : Task m) :
    Function.Injective (starSite task) := by
  intro i j hij
  have hval := congrArg Fin.val hij
  fin_cases i <;> fin_cases j <;>
    simp [starSite, center, leftArm, spoke, rightArm, connectorLeft,
      connectorRight] at hval ⊢ <;> omega

def starProfile {m : ℕ} (task : Task m) (phase : PhaseState m) :
    StarPhaseProfile :=
  fun role ↦ phase (starSite task role)

/-- Install four local letters while leaving every site outside the selected
star byte-for-byte unchanged. -/
def installStarProfile {m : ℕ} (task : Task m) (base : PhaseState m)
    (profile : StarPhaseProfile) : PhaseState m :=
  Function.extend (starSite task) profile base

@[simp]
theorem installStarProfile_at_starSite {m : ℕ} (task : Task m)
    (base : PhaseState m) (profile : StarPhaseProfile) (role : Fin 4) :
    installStarProfile task base profile (starSite task role) = profile role := by
  exact (starSite_injective task).extend_apply profile base role

theorem installStarProfile_outside {m : ℕ} (task : Task m)
    (base : PhaseState m) (profile : StarPhaseProfile) (site : Site m)
    (houtside : ¬ ∃ role, starSite task role = site) :
    installStarProfile task base profile site = base site := by
  exact Function.extend_apply' profile base site houtside

@[simp]
theorem starProfile_installStarProfile {m : ℕ} (task : Task m)
    (base : PhaseState m) (profile : StarPhaseProfile) :
    starProfile task (installStarProfile task base profile) = profile := by
  funext role
  exact installStarProfile_at_starSite task base profile role

@[simp]
theorem installStarProfile_starProfile {m : ℕ} (task : Task m)
    (phase : PhaseState m) :
    installStarProfile task phase (starProfile task phase) = phase := by
  funext site
  by_cases hsite : ∃ role, starSite task role = site
  · obtain ⟨role, rfl⟩ := hsite
    simp [starProfile]
  · exact installStarProfile_outside task phase (starProfile task phase)
      site hsite

/-- Genuine one-letter moves on the four-role profile. -/
def starProfileGraph : SimpleGraph StarPhaseProfile where
  Adj before after :=
    CyclicNearestNeighborMove (dyadicResolution_positive 0) before after
  symm := fun before after h ↦
    (cyclicNearestNeighborMove_symmetric
      (dyadicResolution_positive 0) before after).mp h
  loopless := ⟨cyclicNearestNeighborMove_irrefl
    (dyadicResolution_positive 0)⟩

instance instDecidablePhaseAlphabetAdj (a b : Phase) :
    Decidable (phaseAlphabetGraph.Adj a b) := by
  change Decidable
    (b = cyclicSucc (dyadicResolution_positive 0) a ∨
      a = cyclicSucc (dyadicResolution_positive 0) b)
  infer_instance

instance instDecidableStarProfileAdj (before after : StarPhaseProfile) :
    Decidable (starProfileGraph.Adj before after) := by
  change Decidable
    (∃ site, before ≠ after ∧
      (after site = cyclicSucc (dyadicResolution_positive 0) (before site) ∨
        before site = cyclicSucc (dyadicResolution_positive 0) (after site)) ∧
      ∀ other, other ≠ site → before other = after other)
  infer_instance

/-- A combinatorial version of the actuator evidence.  It avoids real-number
decision procedures: even tasks require equality; odd tasks require adjacency
on the four-cycle. -/
def ProfileAligned (even : Bool) (profile : StarPhaseProfile) : Prop :=
  if even then
    profile 1 = profile 0 ∧ profile 2 = profile 0 ∧
      profile 3 = profile 0
  else
    phaseAlphabetGraph.Adj (profile 0) (profile 1) ∧
      phaseAlphabetGraph.Adj (profile 0) (profile 2) ∧
      phaseAlphabetGraph.Adj (profile 0) (profile 3)

instance instDecidableProfileAligned (even : Bool)
    (profile : StarPhaseProfile) : Decidable (ProfileAligned even profile) := by
  unfold ProfileAligned
  infer_instance

def taskEvenBit {m : ℕ} (task : Task m) : Bool := decide (taskEven task.val)

@[simp]
theorem real_cos_three_pi_div_two : Real.cos (3 * Real.pi / 2) = 0 := by
  rw [show 3 * Real.pi / 2 = Real.pi / 2 + Real.pi by ring,
    Real.cos_add_pi, Real.cos_pi_div_two]
  simp

theorem real_cos_eq_zero_of_quarter_turn {x : ℝ}
    (hx : x = Real.pi / 2 ∨ x = -(Real.pi / 2) ∨
      x = 3 * Real.pi / 2 ∨ x = -(3 * Real.pi / 2)) :
    Real.cos x = 0 := by
  rcases hx with rfl | rfl | rfl | rfl <;>
    simp [Real.cos_neg, real_cos_three_pi_div_two]

theorem real_cos_ne_one_of_nonzero_grid_turn {x : ℝ}
    (hx : x = Real.pi / 2 ∨ x = -(Real.pi / 2) ∨
      x = Real.pi ∨ x = -Real.pi ∨
      x = 3 * Real.pi / 2 ∨ x = -(3 * Real.pi / 2)) :
    Real.cos x ≠ 1 := by
  rcases hx with rfl | rfl | rfl | rfl | rfl | rfl <;>
    norm_num [Real.cos_neg, real_cos_three_pi_div_two]

theorem real_cos_ne_zero_of_even_grid_turn {x : ℝ}
    (hx : x = 0 ∨ x = Real.pi ∨ x = -Real.pi) :
    Real.cos x ≠ 0 := by
  rcases hx with rfl | rfl | rfl <;> norm_num [Real.cos_neg]

theorem phaseAlphabet_adj_cos_zero {a b : Phase}
    (hadj : phaseAlphabetGraph.Adj a b) :
    Real.cos
      (cyclicPhaseValue (dyadicResolution 0) a -
        cyclicPhaseValue (dyadicResolution 0) b) = 0 := by
  fin_cases a <;> fin_cases b
  all_goals
    simp [phaseAlphabetGraph, cyclicSucc, dyadicResolution] at hadj
  all_goals
    apply real_cos_eq_zero_of_quarter_turn
    simp only [cyclicPhaseValue, dyadicResolution]
    ring_nf
    simp [Real.pi_ne_zero]

theorem phase_eq_of_cos_eq_one {a b : Phase}
    (hcos : Real.cos
      (cyclicPhaseValue (dyadicResolution 0) a -
        cyclicPhaseValue (dyadicResolution 0) b) = 1) :
    a = b := by
  fin_cases a <;> fin_cases b
  all_goals
    first
    | rfl
    | exfalso
      apply (real_cos_ne_one_of_nonzero_grid_turn ?_) hcos
      simp only [cyclicPhaseValue, dyadicResolution]
      ring_nf
      simp [Real.pi_ne_zero]

theorem phaseAlphabet_adj_of_cos_eq_zero {a b : Phase}
    (hcos : Real.cos
      (cyclicPhaseValue (dyadicResolution 0) a -
        cyclicPhaseValue (dyadicResolution 0) b) = 0) :
    phaseAlphabetGraph.Adj a b := by
  fin_cases a <;> fin_cases b
  all_goals
    first
    | exact (by decide)
    | exfalso
      apply (real_cos_ne_zero_of_even_grid_turn ?_) hcos
      simp only [cyclicPhaseValue, dyadicResolution]
      ring_nf
      simp [Real.pi_ne_zero]

theorem profileAligned_iff_localAligned {m : ℕ} (task : Task m)
    (phase : PhaseState m) :
    ProfileAligned (taskEvenBit task) (starProfile task phase) ↔
      LocalAligned task phase := by
  by_cases heven : taskEven task.val
  · simp [taskEvenBit, heven, ProfileAligned, starProfile, starSite]
    constructor
    · rintro ⟨hleft, hspoke, hright⟩
      simp only [LocalAligned, finitePhaseVector_cyclic_apply,
        taskAlignmentNat, heven, if_true]
      rw [hleft, hspoke, hright]
      simp
    · intro haligned
      rcases haligned with ⟨hleft, hspoke, hright⟩
      simp only [finitePhaseVector_cyclic_apply,
        taskAlignmentNat, heven, if_true] at hleft hspoke hright
      exact ⟨(phase_eq_of_cos_eq_one hleft).symm,
        (phase_eq_of_cos_eq_one hspoke).symm,
        (phase_eq_of_cos_eq_one hright).symm⟩
  · simp [taskEvenBit, heven, ProfileAligned, starProfile, starSite]
    constructor
    · rintro ⟨hleft, hspoke, hright⟩
      simp only [LocalAligned, finitePhaseVector_cyclic_apply,
        taskAlignmentNat, heven, if_false]
      exact ⟨phaseAlphabet_adj_cos_zero hleft,
        phaseAlphabet_adj_cos_zero hspoke,
        phaseAlphabet_adj_cos_zero hright⟩
    · intro haligned
      rcases haligned with ⟨hleft, hspoke, hright⟩
      simp only [finitePhaseVector_cyclic_apply,
        taskAlignmentNat, heven, if_false] at hleft hspoke hright
      exact ⟨phaseAlphabet_adj_of_cos_eq_zero hleft,
        phaseAlphabet_adj_of_cos_eq_zero hspoke,
        phaseAlphabet_adj_of_cos_eq_zero hright⟩

def phaseLetterDistance (a b : Phase) : ℕ :=
  if a = b then 0 else if phaseAlphabetGraph.Adj a b then 1 else 2

def profileConsensusCost (profile : StarPhaseProfile) (target : Phase) : ℕ :=
  phaseLetterDistance (profile 0) target +
    phaseLetterDistance (profile 1) target +
    phaseLetterDistance (profile 2) target +
    phaseLetterDistance (profile 3) target

def betterConsensus (profile : StarPhaseProfile) (a b : Phase) : Phase :=
  if profileConsensusCost profile a ≤ profileConsensusCost profile b then a else b

/-- A deterministic circular median selected from the four observed letters. -/
def evenConsensus (profile : StarPhaseProfile) : Phase :=
  betterConsensus profile
    (betterConsensus profile
      (betterConsensus profile (profile 0) (profile 1)) (profile 2))
    (profile 3)

/-- The successive letters, excluding the source, on a shortest route of the
four-cycle from `a` to `b`. -/
def phaseLetterSteps (a b : Phase) : List Phase :=
  if a = b then []
  else if phaseAlphabetGraph.Adj a b then [b]
  else [cyclicSucc (dyadicResolution_positive 0) a, b]

abbrev ProfileCommand := Fin 4 × Phase

def consensusCommands (profile : StarPhaseProfile) : List ProfileCommand :=
  [0, 1, 2, 3].flatMap fun role ↦
    (phaseLetterSteps (profile role) (evenConsensus profile)).map
      fun letter ↦ (role, letter)

def oddRepairCommands (profile : StarPhaseProfile) : List ProfileCommand :=
  ([1, 2, 3].filter fun role ↦
      decide (¬ phaseAlphabetGraph.Adj (profile 0) (profile role))).map
    fun role ↦
      (role, cyclicSucc (dyadicResolution_positive 0) (profile 0))

def rawLocalCommands (even : Bool) (profile : StarPhaseProfile) :
    List ProfileCommand :=
  if even then consensusCommands profile else oddRepairCommands profile

/-- If the source is already writable, make one genuine local excursion and
return.  Otherwise use exactly the repair commands. -/
def localCommands (even : Bool) (profile : StarPhaseProfile) :
    List ProfileCommand :=
  let commands := rawLocalCommands even profile
  if commands.isEmpty then
    [(1, cyclicSucc (dyadicResolution_positive 0) (profile 1)),
      (1, profile 1)]
  else commands

def applyProfileCommand (profile : StarPhaseProfile)
    (command : ProfileCommand) : StarPhaseProfile :=
  Function.update profile command.1 command.2

def profileRouteTrace (even : Bool) (profile : StarPhaseProfile) :
    List StarPhaseProfile :=
  (localCommands even profile).scanl applyProfileCommand profile

def profileRouteSteps (even : Bool) (profile : StarPhaseProfile) : ℕ :=
  (localCommands even profile).length

def profileRoutePath (even : Bool) (profile : StarPhaseProfile) :
    Fin (profileRouteSteps even profile + 1) → StarPhaseProfile :=
  fun index ↦
    (profileRouteTrace even profile).get
      ⟨index.val, by
        simpa [profileRouteTrace, profileRouteSteps] using index.isLt⟩

set_option maxRecDepth 100000
set_option maxHeartbeats 0

/-- The entire four-letter repair program is finite computation over 512
parity/profile cases.  `decide` produces a kernel-reduced proof term: no native
oracle or semantic receipt is used. -/
theorem profileRoute_spec :
    ∀ (even : Bool) (profile : StarPhaseProfile),
      0 < profileRouteSteps even profile ∧
      profileRouteSteps even profile ≤ 4 ∧
      profileRoutePath even profile 0 = profile ∧
      ProfileAligned even
        (profileRoutePath even profile
          (Fin.last (profileRouteSteps even profile))) ∧
      (∀ index : Fin (profileRouteSteps even profile),
        starProfileGraph.Adj
          (profileRoutePath even profile index.castSucc)
          (profileRoutePath even profile index.succ)) ∧
      (∀ index : Fin (profileRouteSteps even profile),
        index.val + 1 < profileRouteSteps even profile →
          ¬ ProfileAligned even
            (profileRoutePath even profile index.succ)) := by
  decide

theorem profileRoute_steps_two_of_aligned (even : Bool)
    (profile : StarPhaseProfile) (haligned : ProfileAligned even profile) :
    profileRouteSteps even profile = 2 := by
  revert even profile
  decide

theorem profileRoute_final_eq_start_of_aligned (even : Bool)
    (profile : StarPhaseProfile) (haligned : ProfileAligned even profile) :
    profileRoutePath even profile (Fin.last (profileRouteSteps even profile)) =
      profile := by
  revert even profile
  decide

set_option maxRecDepth 1000
set_option maxHeartbeats 200000

/-- A genuine phase edge whose unique moving coordinate belongs to the
selected four-site star. -/
def LocalPhaseMove {m : ℕ} (task : Task m)
    (before after : PhaseState m) : Prop :=
  ∃ role : Fin 4, before ≠ after ∧
    (after (starSite task role) =
        cyclicSucc (dyadicResolution_positive 0)
          (before (starSite task role)) ∨
      before (starSite task role) =
        cyclicSucc (dyadicResolution_positive 0)
          (after (starSite task role))) ∧
    ∀ site, site ≠ starSite task role → before site = after site

theorem localPhaseMove_is_nearestNeighbor {m : ℕ} {task : Task m}
    {before after : PhaseState m} (hmove : LocalPhaseMove task before after) :
    CyclicNearestNeighborMove (dyadicResolution_positive 0) before after := by
  rcases hmove with ⟨role, hne, hletter, hother⟩
  exact ⟨starSite task role, hne, hletter, hother⟩

theorem installStarProfile_move {m : ℕ} (task : Task m)
    (base : PhaseState m) {before after : StarPhaseProfile}
    (hmove : starProfileGraph.Adj before after) :
    LocalPhaseMove task
      (installStarProfile task base before)
      (installStarProfile task base after) := by
  rcases hmove with ⟨role, hne, hletter, hother⟩
  refine ⟨role, ?_, ?_, ?_⟩
  · intro heq
    apply hne
    funext otherRole
    have hpoint := congrFun heq (starSite task otherRole)
    simpa using hpoint
  · simpa using hletter
  · intro site hsite
    by_cases hin : ∃ otherRole, starSite task otherRole = site
    · obtain ⟨otherRole, rfl⟩ := hin
      have hrole : otherRole ≠ role := by
        intro heq
        apply hsite
        rw [heq]
      simpa using hother otherRole hrole
    · rw [installStarProfile_outside task base before site hin,
        installStarProfile_outside task base after site hin]

/-- Variable-length, target-safe local route.  The length is between one and
four; every edge is genuine and moves only one selected-star coordinate; no
after-state before the last edge is locally writable. -/
structure LocalAlignmentRoute {m : ℕ} (task : Task m)
    (start : PhaseState m) where
  steps : ℕ
  steps_pos : 0 < steps
  steps_le_four : steps ≤ 4
  path : Fin (steps + 1) → PhaseState m
  initial : path 0 = start
  final_aligned : LocalAligned task (path (Fin.last steps))
  step : ∀ index : Fin steps,
    LocalPhaseMove task (path index.castSucc) (path index.succ)
  prefinal_safe : ∀ index : Fin steps,
    index.val + 1 < steps → ¬ LocalAligned task (path index.succ)

def localAlignmentRoute {m : ℕ} (task : Task m) (start : PhaseState m) :
    LocalAlignmentRoute task start where
  steps := profileRouteSteps (taskEvenBit task) (starProfile task start)
  steps_pos := (profileRoute_spec (taskEvenBit task)
    (starProfile task start)).1
  steps_le_four := (profileRoute_spec (taskEvenBit task)
    (starProfile task start)).2.1
  path := fun index ↦
    installStarProfile task start
      (profileRoutePath (taskEvenBit task) (starProfile task start) index)
  initial := by
    rw [(profileRoute_spec (taskEvenBit task)
      (starProfile task start)).2.2.1]
    exact installStarProfile_starProfile task start
  final_aligned := by
    rw [← profileAligned_iff_localAligned]
    simpa using (profileRoute_spec (taskEvenBit task)
      (starProfile task start)).2.2.2.1
  step := by
    intro index
    apply installStarProfile_move
    exact (profileRoute_spec (taskEvenBit task)
      (starProfile task start)).2.2.2.2.1 index
  prefinal_safe := by
    intro index hindex haligned
    have hprofile : ProfileAligned (taskEvenBit task)
        (starProfile task
          (installStarProfile task start
            (profileRoutePath (taskEvenBit task) (starProfile task start)
              index.succ))) :=
      (profileAligned_iff_localAligned task _).mpr haligned
    rw [starProfile_installStarProfile] at hprofile
    exact (profileRoute_spec (taskEvenBit task)
      (starProfile task start)).2.2.2.2.2 index hindex hprofile

theorem localAlignmentRoute_step_supported {m : ℕ} (task : Task m)
    (start : PhaseState m)
    (index : Fin (localAlignmentRoute task start).steps) :
    CyclicNearestNeighborMove (dyadicResolution_positive 0)
      ((localAlignmentRoute task start).path index.castSucc)
      ((localAlignmentRoute task start).path index.succ) :=
  localPhaseMove_is_nearestNeighbor
    ((localAlignmentRoute task start).step index)

/-- The already-aligned branch is a genuine two-edge leave-and-return route,
not an active self-padding convention. -/
theorem localAlignmentRoute_alreadyAligned {m : ℕ} (task : Task m)
    (start : PhaseState m) (haligned : LocalAligned task start) :
    (localAlignmentRoute task start).steps = 2 ∧
      (localAlignmentRoute task start).path
        (Fin.last (localAlignmentRoute task start).steps) = start := by
  have hprofile : ProfileAligned (taskEvenBit task) (starProfile task start) :=
    (profileAligned_iff_localAligned task start).mpr haligned
  constructor
  · exact profileRoute_steps_two_of_aligned _ _ hprofile
  · change installStarProfile task start
        (profileRoutePath (taskEvenBit task) (starProfile task start)
          (Fin.last
            (profileRouteSteps (taskEvenBit task) (starProfile task start)))) =
        start
    rw [profileRoute_final_eq_start_of_aligned _ _ hprofile]
    exact installStarProfile_starProfile task start

/-! ## Replay and closure for arbitrary raw histories -/

abbrev LocalJointState (m : ℕ) := CanonicalJointState m

theorem local_preCoupling_eq_joint {m : ℕ} (state : LocalJointState m) :
    preCoupling (localJointLaw m) state = preCoupling (jointLaw m) state := rfl

/-- No canonical-history identity is assumed: only replay at the state's own
raw-record count. -/
def LocalActualFieldAdapted (m : ℕ) (state : LocalJointState m) : Prop :=
  preCoupling (localJointLaw m) state = actualField m state.history.count

theorem local_canonicalState_decodes_actualField {m step : ℕ}
    (hstep : step ≤ m) :
    preCoupling (localJointLaw m) (canonicalState m step) =
      actualField m step := by
  rw [local_preCoupling_eq_joint]
  exact canonicalState_decodes_actualField hstep

theorem local_canonical_initial_actualFieldAdapted (m : ℕ) :
    LocalActualFieldAdapted m (canonicalState m 0) := by
  unfold LocalActualFieldAdapted
  rw [local_canonicalState_decodes_actualField (m := m) (step := 0) (by omega),
    canonicalState, canonicalHistory_count (m := m) (step := 0) (by omega)]

theorem localActualFieldAdapted_terminal_decode {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (hterminal : state.history.Terminal) :
    preCoupling (localJointLaw m) state = actualField m m := by
  rw [hadapted]
  exact congrArg (actualField m) hterminal

theorem localActualFieldAdapted_advance {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (nextPhase : PhaseState m) :
    LocalActualFieldAdapted m
      (advance (localJointLaw m) (policyAt (localJointLaw m) state)
        state nextPhase) := by
  classical
  by_cases hterminal : state.history.Terminal
  · rw [advance_of_terminal (localJointLaw m)
      (policyAt (localJointLaw m) state) state nextPhase hterminal]
    exact hadapted
  · have hcount : state.history.count < m :=
      ExactHistory.count_lt_budget_of_not_terminal state.history hterminal
    let task : Task m := ⟨state.history.count, hcount⟩
    have hpolicy : policyAt (localJointLaw m) state = some task := by
      change selectUniqueHot (preCoupling (localJointLaw m) state) = some task
      rw [hadapted]
      exact actual_selection task
    rw [hpolicy]
    by_cases hself : nextPhase = state.phase
    · subst nextPhase
      rw [advance_self]
      exact hadapted
    · by_cases hadmissible : (localJointLaw m).admissible
          (preCoupling (localJointLaw m) state) (some task)
          state.phase nextPhase
      · have haligned : LocalAligned task nextPhase := hadmissible.2.1
        unfold LocalActualFieldAdapted
        calc
          preCoupling (localJointLaw m)
              (advance (localJointLaw m) (some task) state nextPhase) =
              actualActuator (preCoupling (localJointLaw m) state)
                (some task) state.phase nextPhase :=
            preCoupling_advance_of_actual (localJointLaw m) (some task) state
              nextPhase hterminal hself hpolicy.symm hadmissible
          _ = actualActuator (actualField m state.history.count)
                (some task) state.phase nextPhase := by rw [hadapted]
          _ = actualField m (state.history.count + 1) := by
            rw [actualActuator_localAligned_exact _ task _ _ haligned]
            exact (actual_step_is_selected_CLR task).symm
          _ = actualField m
              (advance (localJointLaw m) (some task) state nextPhase).history.count := by
            rw [count_advance_of_actual (localJointLaw m) (some task) state
              nextPhase hterminal hself hpolicy.symm hadmissible]
      · unfold LocalActualFieldAdapted
        rw [preCoupling_advance_of_inadmissible (localJointLaw m) (some task)
          state nextPhase hterminal hself hadmissible,
          count_advance_of_inadmissible (localJointLaw m) (some task)
            state nextPhase hterminal hself hadmissible]
        exact hadapted

theorem localActualFieldAdapted_policyRow_closed {m : ℕ}
    {state next : LocalJointState m}
    (hadapted : LocalActualFieldAdapted m state)
    (hpositive : 0 < policyRow (localJointLaw m) state next) :
    LocalActualFieldAdapted m next := by
  classical
  by_cases hterminal : state.history.Terminal
  · have heq := eq_of_policyRow_pos_of_terminal
      (localJointLaw m) state next hterminal hpositive
    subst next
    exact hadapted
  · rw [policyRow_eq_phaseRow_map_of_not_terminal
      (localJointLaw m) state hterminal] at hpositive
    have hsupport : next ∈
        ((phaseRow (localJointLaw m) state).map
          (advance (localJointLaw m)
            (policyAt (localJointLaw m) state) state)).support :=
      (PMF.apply_pos_iff _ _).mp hpositive
    rw [PMF.support_map] at hsupport
    rcases hsupport with ⟨nextPhase, _, rfl⟩
    exact localActualFieldAdapted_advance hadapted nextPhase

theorem localActualFieldAdapted_terminal_selector_none {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (hterminal : state.history.Terminal) :
    selectUniqueHot (preCoupling (localJointLaw m) state) = none := by
  rw [localActualFieldAdapted_terminal_decode hadapted hterminal]
  exact actual_terminal_selector_none

theorem localActualFieldAdapted_terminal_recovery {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (hterminal : state.history.Terminal) :
    preCoupling (localJointLaw m) state = actualField m m ∧
      selectUniqueHot (preCoupling (localJointLaw m) state) = none ∧
      policyRow (localJointLaw m) state = PMF.pure state := by
  exact ⟨localActualFieldAdapted_terminal_decode hadapted hterminal,
    localActualFieldAdapted_terminal_selector_none hadapted hterminal,
    policyRow_terminal (localJointLaw m) state hterminal⟩

end

end SizeParametricStarChainJointAdaptiveProcess

end Foundation.Rung0
