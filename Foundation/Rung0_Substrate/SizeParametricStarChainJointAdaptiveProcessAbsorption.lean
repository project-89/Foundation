/-
Rung 0 -- arbitrary-horizon absorption of the size-parametric star-chain joint
adaptive process.

Raw-record capacity and sampled clock time are different resources.  A write
consumes one of the fixed `m` record slots; phase-only proposals and physical
self-loops consume sampled clock ticks without consuming a slot.  This module
constructs bounded genuine phase routes and an intrinsic positive atom floor
before using them to certify almost-sure full-capacity hitting and a finite,
explicit expected sampled-clock bound.
-/
import Foundation.Rung0_Substrate.FiniteBlockAbsorption
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcess
import Mathlib.Combinatorics.SimpleGraph.Paths

namespace Foundation.Rung0

open scoped ENNReal
open MeasureTheory
open Foundation.Meta

namespace SizeParametricStarChainJointAdaptiveProcess

open FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding
open DegreeThreeStarChain
open FiniteRecordBudgetAdaptiveProcess
open FiniteOscillatorFluctuationTheorem
open FiniteBlockAbsorption
open SizeParametricStarChainCLRWitness

noncomputable section

/-! ## A linear-diameter route through the four-point product grid -/

/-- The undirected four-point cyclic alphabet graph. -/
def phaseAlphabetGraph : SimpleGraph Phase where
  Adj a b :=
    b = cyclicSucc (dyadicResolution_positive 0) a ∨
      a = cyclicSucc (dyadicResolution_positive 0) b
  symm := fun _ _ h ↦ h.symm
  loopless := ⟨fun a h ↦ by
    rcases h with h | h
    · exact cyclicSucc_ne_self (by norm_num [dyadicResolution]) a h.symm
    · exact cyclicSucc_ne_self (by norm_num [dyadicResolution]) a h.symm⟩

/-- The genuine nearest-neighbor graph on all phase configurations. -/
def phaseConfigurationGraph (m : ℕ) : SimpleGraph (PhaseState m) where
  Adj := CyclicNearestNeighborMove (dyadicResolution_positive 0)
  symm := fun x y h ↦
    (cyclicNearestNeighborMove_symmetric
      (dyadicResolution_positive 0) x y).mp h
  loopless := ⟨cyclicNearestNeighborMove_irrefl
    (dyadicResolution_positive 0)⟩

/-- Every pair of four-point letters is joined in at most two genuine ticks. -/
theorem phaseAlphabet_diameter_two (a b : Phase) :
    a = b ∨ phaseAlphabetGraph.Adj a b ∨
      (phaseAlphabetGraph.Adj a
          (cyclicSucc (dyadicResolution_positive 0) a) ∧
        phaseAlphabetGraph.Adj
          (cyclicSucc (dyadicResolution_positive 0) a) b) := by
  fin_cases a <;> fin_cases b <;>
    norm_num [phaseAlphabetGraph, cyclicSucc, dyadicResolution]

theorem phaseAlphabet_walk_le_two (a b : Phase) :
    ∃ p : phaseAlphabetGraph.Walk a b, p.length ≤ 2 := by
  rcases phaseAlphabet_diameter_two a b with h | h | ⟨hac, hcb⟩
  · subst b
    exact ⟨.nil, by simp⟩
  · exact ⟨h.toWalk, by simp⟩
  · exact ⟨(hac.toWalk).concat hcb, by simp⟩

/-- Updating one coordinate lifts an alphabet edge to a genuine physical
configuration edge. -/
def phaseUpdateHom {m : ℕ} (x : PhaseState m) (i : Site m) :
    phaseAlphabetGraph →g phaseConfigurationGraph m where
  toFun a := Function.update x i a
  map_rel' := by
    intro a b hab
    refine ⟨i, ?_, ?_, ?_⟩
    · intro heq
      exact hab.ne (by simpa using congrFun heq i)
    · simpa [phaseAlphabetGraph] using hab
    · intro other hother
      simp [hother]

theorem phaseCoordinate_walk_le_two {m : ℕ}
    (x : PhaseState m) (i : Site m) (b : Phase) :
    ∃ p : (phaseConfigurationGraph m).Walk x (Function.update x i b),
      p.length ≤ 2 := by
  obtain ⟨p, hp⟩ := phaseAlphabet_walk_le_two (x i) b
  let q := p.map (phaseUpdateHom x i)
  have hstart : Function.update x i (x i) = x := Function.update_eq_self i x
  exact ⟨q.copy hstart rfl, by simpa [q] using hp⟩

/-- Patch exactly the coordinates in `sites` from `x` to `y`. -/
def phasePatch {m : ℕ} (x y : PhaseState m) (sites : Finset (Site m)) :
    PhaseState m := fun i ↦ if i ∈ sites then y i else x i

theorem phasePatch_insert {m : ℕ} (x y : PhaseState m)
    (sites : Finset (Site m)) (i : Site m) (hi : i ∉ sites) :
    phasePatch x y (insert i sites) =
      Function.update (phasePatch x y sites) i (y i) := by
  funext j
  by_cases hji : j = i
  · subst j
    simp [phasePatch, hi]
  · simp [phasePatch, hji]

theorem phasePatched_walk {m : ℕ} (x y : PhaseState m)
    (sites : Finset (Site m)) :
    ∃ p : (phaseConfigurationGraph m).Walk x (phasePatch x y sites),
      p.length ≤ 2 * sites.card := by
  induction sites using Finset.induction with
  | empty =>
      have hempty : phasePatch x y ∅ = x := by
        funext i
        simp [phasePatch]
      exact ⟨(SimpleGraph.Walk.nil : (phaseConfigurationGraph m).Walk x x).copy
        rfl hempty.symm, by simp⟩
  | @insert i sites hi ih =>
      obtain ⟨p, hp⟩ := ih
      obtain ⟨q, hq⟩ := phaseCoordinate_walk_le_two
        (phasePatch x y sites) i (y i)
      have hpatch := phasePatch_insert x y sites i hi
      let q' := q.copy rfl hpatch.symm
      refine ⟨p.append q', ?_⟩
      rw [SimpleGraph.Walk.length_append]
      have hq' : q'.length ≤ 2 := by simpa [q'] using hq
      rw [Finset.card_insert_of_notMem hi]
      omega

/-- Explicit physical route diameter: two four-point ticks per oscillator. -/
theorem phase_walk_linear {m : ℕ} (x y : PhaseState m) :
    ∃ p : (phaseConfigurationGraph m).Walk x y,
      p.length ≤ 4 * m + 4 := by
  obtain ⟨p, hp⟩ := phasePatched_walk x y Finset.univ
  have hend : phasePatch x y Finset.univ = y := by
    funext i
    simp [phasePatch]
  refine ⟨p.copy rfl hend, ?_⟩
  simp only [SimpleGraph.Walk.length_copy]
  have hp' : p.length ≤ 2 * (2 * m + 2) := by
    simpa only [Finset.card_univ, Fintype.card_fin] using hp
  omega

/-- Loop-erasure produces a route that cannot touch its target early. -/
theorem phase_path_linear {m : ℕ} (x y : PhaseState m) :
    ∃ p : (phaseConfigurationGraph m).Walk x y,
      p.IsPath ∧ p.length ≤ 4 * m + 4 := by
  obtain ⟨walk, hwalk⟩ := phase_walk_linear x y
  exact ⟨walk.toPath, walk.toPath.property,
    (SimpleGraph.Walk.length_bypass_le walk).trans hwalk⟩

theorem phasePath_avoids_end_before_last {m : ℕ}
    {x y : PhaseState m}
    {path : (phaseConfigurationGraph m).Walk x y} (hpath : path.IsPath) :
    ∀ i, i < path.length → path.getVert i ≠ y := by
  intro i hi heq
  have := (hpath.getVert_eq_end_iff (Nat.le_of_lt hi)).mp heq
  omega

/-- Pad a short walk at its initial vertex to an exact sampled-clock horizon. -/
def paddedPhasePath {m blockLength : ℕ} {x y : PhaseState m}
    (path : (phaseConfigurationGraph m).Walk x y)
    (_hbounded : path.length ≤ blockLength) :
    FinitePath (PhaseState m) blockLength :=
  fun i ↦ path.getVert (i.val - (blockLength - path.length))

@[simp]
theorem paddedPhasePath_zero {m blockLength : ℕ} {x y : PhaseState m}
    (path : (phaseConfigurationGraph m).Walk x y)
    (hbounded : path.length ≤ blockLength) :
    paddedPhasePath path hbounded 0 = x := by
  simp [paddedPhasePath]

@[simp]
theorem paddedPhasePath_last {m blockLength : ℕ} {x y : PhaseState m}
    (path : (phaseConfigurationGraph m).Walk x y)
    (hbounded : path.length ≤ blockLength) :
    paddedPhasePath path hbounded (Fin.last blockLength) = y := by
  unfold paddedPhasePath
  have hindex : blockLength - (blockLength - path.length) = path.length := by
    omega
  simp [hindex]

theorem paddedPhasePath_step {m blockLength : ℕ} {x y : PhaseState m}
    (path : (phaseConfigurationGraph m).Walk x y)
    (hbounded : path.length ≤ blockLength) (i : Fin blockLength) :
    paddedPhasePath path hbounded i.castSucc =
        paddedPhasePath path hbounded i.succ ∨
      (phaseConfigurationGraph m).Adj
        (paddedPhasePath path hbounded i.castSucc)
        (paddedPhasePath path hbounded i.succ) := by
  unfold paddedPhasePath
  simp only [Fin.val_castSucc, Fin.val_succ]
  by_cases hpad : i.val < blockLength - path.length
  · left
    congr 1
    omega
  · right
    have hindex : i.val - (blockLength - path.length) < path.length := by omega
    have hle : blockLength - path.length ≤ i.val := le_of_not_gt hpad
    rw [show i.val + 1 = i.val.succ by omega, Nat.succ_sub hle]
    exact path.adj_getVert_succ hindex

theorem paddedPhasePath_avoids_end {m blockLength : ℕ}
    {x y : PhaseState m} (hxy : x ≠ y)
    (path : (phaseConfigurationGraph m).Walk x y) (hpath : path.IsPath)
    (hbounded : path.length ≤ blockLength) (i : Fin blockLength) :
    paddedPhasePath path hbounded i.castSucc ≠ y := by
  have hlength : 0 < path.length := by
    by_contra h
    apply hxy
    exact path.eq_of_length_eq_zero (by omega)
  apply phasePath_avoids_end_before_last hpath
  change i.val - (blockLength - path.length) < path.length
  omega

/-- A genuine two-tick leave-and-return route for the already-at-target case. -/
def forwardPhaseNeighbor {m : ℕ} (x : PhaseState m) (i : Site m) :
    PhaseState m :=
  Function.update x i (cyclicSucc (dyadicResolution_positive 0) (x i))

theorem forwardPhaseNeighbor_adj {m : ℕ} (x : PhaseState m) (i : Site m) :
    (phaseConfigurationGraph m).Adj x (forwardPhaseNeighbor x i) := by
  have hletter : phaseAlphabetGraph.Adj (x i)
      (cyclicSucc (dyadicResolution_positive 0) (x i)) := Or.inl rfl
  have hmapped := (phaseUpdateHom x i).map_adj hletter
  change (phaseConfigurationGraph m).Adj
    (Function.update x i (x i))
    (Function.update x i (cyclicSucc (dyadicResolution_positive 0) (x i))) at hmapped
  rw [Function.update_eq_self] at hmapped
  exact hmapped

def leaveReturnPhaseWalk {m : ℕ} (x : PhaseState m) (i : Site m) :
    (phaseConfigurationGraph m).Walk x x :=
  let h := forwardPhaseNeighbor_adj x i
  h.toWalk.concat h.symm

@[simp]
theorem leaveReturnPhaseWalk_length {m : ℕ} (x : PhaseState m) (i : Site m) :
    (leaveReturnPhaseWalk x i).length = 2 := by
  simp [leaveReturnPhaseWalk]

theorem leaveReturnPhaseWalk_penultimate {m : ℕ} (x : PhaseState m)
    (i : Site m) :
    (leaveReturnPhaseWalk x i).getVert 1 = forwardPhaseNeighbor x i := by
  simp [leaveReturnPhaseWalk]

/-- Number of sampled clock ticks reserved for one target-safe phase route. -/
def phaseRouteLength (m : ℕ) : ℕ := 4 * m + 4

theorem phaseRouteLength_pos (m : ℕ) : 0 < phaseRouteLength m := by
  unfold phaseRouteLength
  omega

/-- Index of the last transition inside a `phaseRouteLength m` path. -/
def finalPhaseTransition (m : ℕ) : Fin (phaseRouteLength m) :=
  ⟨4 * m + 3, by simp [phaseRouteLength]⟩

/-- When a route starts at its target, wait at the target, leave for one
genuine tick, and return only on the final tick. -/
def leaveReturnPaddedPath (m : ℕ) (target : PhaseState m) :
    FinitePath (PhaseState m) (phaseRouteLength m) :=
  fun index ↦
    if index.val = 4 * m + 3 then
      forwardPhaseNeighbor target (leftBoundary m)
    else target

@[simp]
theorem leaveReturnPaddedPath_zero (m : ℕ) (target : PhaseState m) :
    leaveReturnPaddedPath m target 0 = target := by
  simp [leaveReturnPaddedPath]

theorem forwardPhaseNeighbor_ne {m : ℕ} (target : PhaseState m)
    (site : Site m) : forwardPhaseNeighbor target site ≠ target :=
  (forwardPhaseNeighbor_adj target site).ne.symm

theorem leaveReturnPaddedPath_step (m : ℕ) (target : PhaseState m)
    (index : Fin (phaseRouteLength m)) :
    leaveReturnPaddedPath m target index.castSucc =
        leaveReturnPaddedPath m target index.succ ∨
      (phaseConfigurationGraph m).Adj
        (leaveReturnPaddedPath m target index.castSucc)
        (leaveReturnPaddedPath m target index.succ) := by
  by_cases hleave : index.val = 4 * m + 2
  · right
    have hbefore : index.val ≠ 4 * m + 3 := by omega
    have hafter : index.val + 1 = 4 * m + 3 := by omega
    simpa [leaveReturnPaddedPath, hbefore, hafter] using
      forwardPhaseNeighbor_adj target (leftBoundary m)
  · by_cases hreturn : index.val = 4 * m + 3
    · right
      have hafter : index.val + 1 ≠ 4 * m + 3 := by omega
      simpa [leaveReturnPaddedPath, hreturn, hafter] using
        (forwardPhaseNeighbor_adj target (leftBoundary m)).symm
    · left
      have hafter : index.val + 1 ≠ 4 * m + 3 := by
        intro heq
        apply hleave
        omega
      change (if index.val = 4 * m + 3 then
          forwardPhaseNeighbor target (leftBoundary m) else target) =
        (if index.val + 1 = 4 * m + 3 then
          forwardPhaseNeighbor target (leftBoundary m) else target)
      rw [if_neg hreturn, if_neg hafter]

/-- An exact one-stage route.  Self padding is allowed, but every nonself
prefinal destination avoids the write target; the final edge is a genuine
nearest-neighbor move into the target. -/
structure CompletionRoute (m : ℕ) (start target : PhaseState m) where
  path : FinitePath (PhaseState m) (phaseRouteLength m)
  initial : path 0 = start
  step : ∀ index : Fin (phaseRouteLength m),
    path index.castSucc = path index.succ ∨
      (phaseConfigurationGraph m).Adj
        (path index.castSucc) (path index.succ)
  prefinal_safe : ∀ index : Fin (phaseRouteLength m),
    index.val + 1 < phaseRouteLength m →
      path index.castSucc = path index.succ ∨ path index.succ ≠ target
  final_before_ne : path (finalPhaseTransition m).castSucc ≠ target
  final_after : path (finalPhaseTransition m).succ = target
  final_move : (phaseConfigurationGraph m).Adj
    (path (finalPhaseTransition m).castSucc)
    (path (finalPhaseTransition m).succ)

/-- Every phase has an exact linear-length target-safe route to every target. -/
noncomputable def completionRoute (m : ℕ) (start target : PhaseState m) :
    CompletionRoute m start target := by
  classical
  by_cases heq : start = target
  · subst start
    refine
      { path := leaveReturnPaddedPath m target
        initial := leaveReturnPaddedPath_zero m target
        step := leaveReturnPaddedPath_step m target
        prefinal_safe := ?_
        final_before_ne := ?_
        final_after := ?_
        final_move := ?_ }
    · intro index hpre
      by_cases hleave : index.val = 4 * m + 2
      · right
        have hafter : index.val + 1 = 4 * m + 3 := by omega
        simpa [leaveReturnPaddedPath, hafter] using
          forwardPhaseNeighbor_ne target (leftBoundary m)
      · left
        have hreturn : index.val ≠ 4 * m + 3 := by
          intro hbad
          simp [phaseRouteLength] at hpre
          omega
        have hafter : index.val + 1 ≠ 4 * m + 3 := by
          intro hbad
          apply hleave
          omega
        change (if index.val = 4 * m + 3 then
            forwardPhaseNeighbor target (leftBoundary m) else target) =
          (if index.val + 1 = 4 * m + 3 then
            forwardPhaseNeighbor target (leftBoundary m) else target)
        rw [if_neg hreturn, if_neg hafter]
    · simpa [leaveReturnPaddedPath, finalPhaseTransition] using
        forwardPhaseNeighbor_ne target (leftBoundary m)
    · simp [leaveReturnPaddedPath, finalPhaseTransition]
    · simpa [leaveReturnPaddedPath, finalPhaseTransition] using
        (forwardPhaseNeighbor_adj target (leftBoundary m)).symm
  · let walk : (phaseConfigurationGraph m).Walk start target :=
      Classical.choose (phase_path_linear start target)
    have hwalk := Classical.choose_spec (phase_path_linear start target)
    have hpath : walk.IsPath := hwalk.1
    have hlinear : walk.length ≤ 4 * m + 4 := hwalk.2
    have hbounded : walk.length ≤ phaseRouteLength m := by
      simpa [phaseRouteLength] using hlinear
    let path := paddedPhasePath walk hbounded
    have hfinalAfter : path (finalPhaseTransition m).succ = target := by
      have hlast : (finalPhaseTransition m).succ = Fin.last (phaseRouteLength m) := by
        apply Fin.ext
        simp [finalPhaseTransition, phaseRouteLength]
      rw [hlast]
      exact paddedPhasePath_last walk hbounded
    have hfinalBefore : path (finalPhaseTransition m).castSucc ≠ target :=
      paddedPhasePath_avoids_end heq walk hpath hbounded
        (finalPhaseTransition m)
    refine
      { path := path
        initial := by simp [path]
        step := paddedPhasePath_step walk hbounded
        prefinal_safe := ?_
        final_before_ne := hfinalBefore
        final_after := hfinalAfter
        final_move := ?_ }
    · intro index hpre
      rcases paddedPhasePath_step walk hbounded index with hself | hmove
      · exact Or.inl hself
      · right
        let nextIndex : Fin (phaseRouteLength m) :=
          ⟨index.val + 1, hpre⟩
        have hindex : nextIndex.castSucc = index.succ := by
          apply Fin.ext
          rfl
        rw [← hindex]
        exact paddedPhasePath_avoids_end heq walk hpath hbounded nextIndex
    · rcases paddedPhasePath_step walk hbounded (finalPhaseTransition m) with
        hself | hmove
      · exfalso
        apply hfinalBefore
        rw [show path (finalPhaseTransition m).castSucc =
            path (finalPhaseTransition m).succ by
          simpa [path] using hself,
          hfinalAfter]
      · exact hmove

/-! ## Intrinsic finite atom floor -/

/-- Genuine phase atoms are evaluated over every raw state, not only canonical
histories.  Unsupported pairs are assigned one and therefore cannot lower the
finite infimum. -/
noncomputable def genuinePhaseAtom (m : ℕ)
    (index : CanonicalJointState m × PhaseState m) : ℝ≥0∞ := by
  classical
  exact if index.2 = index.1.phase ∨
      (phaseConfigurationGraph m).Adj index.1.phase index.2 then
    phaseRow (jointLaw m) index.1 index.2
  else 1

/-- Uniform positive lower floor for every self or genuine neighbor atom. -/
noncomputable def phaseAtomFloor (m : ℕ) : ℝ≥0∞ :=
  Finset.univ.inf'
    (show (Finset.univ : Finset (CanonicalJointState m × PhaseState m)).Nonempty from
      ⟨(canonicalState m 0, (canonicalState m 0).phase), Finset.mem_univ _⟩)
    (genuinePhaseAtom m)

theorem genuinePhaseAtom_positive (m : ℕ)
    (index : CanonicalJointState m × PhaseState m) :
    0 < genuinePhaseAtom m index := by
  classical
  rcases index with ⟨state, next⟩
  unfold genuinePhaseAtom
  split_ifs with h
  · rcases h with hself | hmove
    · change next = state.phase at hself
      subst next
      exact phaseRow_self_positive (jointLaw m) state
    · rw [phaseRow_apply_of_ne]
      · apply ENNReal.ofReal_pos.mpr
        apply div_pos
        · exact physicalRate_positive_of_move
            (preCoupling (jointLaw m) state) hmove
        · exact TwoActualJumpAdaptiveProcess.finiteExitSumClock_frequency_positive _
      · exact hmove.ne
  · simp

theorem phaseAtomFloor_positive (m : ℕ) :
    0 < phaseAtomFloor m := by
  unfold phaseAtomFloor
  apply (Finset.lt_inf'_iff _).2
  intro index _
  exact genuinePhaseAtom_positive m index

theorem phaseAtomFloor_le {m : ℕ}
    (state : CanonicalJointState m) (next : PhaseState m)
    (hgenuine : next = state.phase ∨
      (phaseConfigurationGraph m).Adj state.phase next) :
    phaseAtomFloor m ≤ phaseRow (jointLaw m) state next := by
  classical
  unfold phaseAtomFloor
  calc
    _ ≤ genuinePhaseAtom m (state, next) :=
      Finset.inf'_le _ (Finset.mem_univ (state, next))
    _ = phaseRow (jointLaw m) state next := by
      simp [genuinePhaseAtom, hgenuine]

theorem phaseAtomFloor_le_one (m : ℕ) :
    phaseAtomFloor m ≤ 1 := by
  calc
    phaseAtomFloor m ≤
        phaseRow (jointLaw m) (canonicalState m 0)
          (canonicalState m 0).phase :=
      phaseAtomFloor_le _ _ (Or.inl rfl)
    _ ≤ 1 := PMF.coe_le_one _ _

/-! ## The actual-field invariant is closed under every policy successor -/

/-- A raw state is adapted when replay of its accepted records equals the
Phase-42 actual field at its own record count.  No canonical-history identity
is required. -/
def ActualFieldAdapted (m : ℕ) (state : CanonicalJointState m) : Prop :=
  preCoupling (jointLaw m) state = actualField m state.history.count

theorem canonical_initial_actualFieldAdapted (m : ℕ) :
    ActualFieldAdapted m (canonicalState m 0) := by
  unfold ActualFieldAdapted
  rw [canonicalState_decodes_actualField (m := m) (step := 0) (by omega),
    canonicalState, canonicalHistory_count (m := m) (step := 0) (by omega)]

theorem actualFieldAdapted_terminal_decode {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hterminal : state.history.Terminal) :
    preCoupling (jointLaw m) state = actualField m m := by
  rw [hadapted]
  exact congrArg (actualField m) hterminal

/-- The deterministic lift preserves the actual-field invariant for every
sampled phase.  Admissible selected moves perform exactly the next actual CLR
write; self and inadmissible moves preserve both replay and count. -/
theorem actualFieldAdapted_advance {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (nextPhase : PhaseState m) :
    ActualFieldAdapted m
      (advance (jointLaw m) (policyAt (jointLaw m) state) state nextPhase) := by
  classical
  by_cases hterminal : state.history.Terminal
  · rw [advance_of_terminal (jointLaw m)
      (policyAt (jointLaw m) state) state nextPhase hterminal]
    exact hadapted
  · have hcount : state.history.count < m :=
      ExactHistory.count_lt_budget_of_not_terminal state.history hterminal
    let task : Task m := ⟨state.history.count, hcount⟩
    have hpolicy : policyAt (jointLaw m) state = some task := by
      change selectUniqueHot (preCoupling (jointLaw m) state) = some task
      rw [hadapted]
      exact actual_selection task
    rw [hpolicy]
    by_cases hself : nextPhase = state.phase
    · subst nextPhase
      rw [advance_self]
      exact hadapted
    · by_cases hadmissible : (jointLaw m).admissible
          (preCoupling (jointLaw m) state) (some task) state.phase nextPhase
      · have hdestination : nextPhase = destinationPhase task :=
          hadmissible.2.1
        unfold ActualFieldAdapted
        calc
          preCoupling (jointLaw m)
              (advance (jointLaw m) (some task) state nextPhase) =
              actualActuator (preCoupling (jointLaw m) state)
                (some task) state.phase nextPhase :=
            preCoupling_advance_of_actual (jointLaw m) (some task) state
              nextPhase hterminal hself hpolicy.symm hadmissible
          _ = actualActuator (actualField m state.history.count)
                (some task) state.phase nextPhase := by rw [hadapted]
          _ = actualField m (state.history.count + 1) := by
            rw [hdestination, actualActuator_destination_exact]
            exact (actual_step_is_selected_CLR task).symm
          _ = actualField m
              (advance (jointLaw m) (some task) state nextPhase).history.count := by
            rw [count_advance_of_actual (jointLaw m) (some task) state
              nextPhase hterminal hself hpolicy.symm hadmissible]
      · unfold ActualFieldAdapted
        rw [preCoupling_advance_of_inadmissible (jointLaw m) (some task)
          state nextPhase hterminal hself hadmissible,
          count_advance_of_inadmissible (jointLaw m) (some task)
            state nextPhase hterminal hself hadmissible]
        exact hadapted

/-- Positive-mass closure is proved from the actual mapped row: every such
successor is an `advance` image, and every `advance` image preserves the
invariant. -/
theorem actualFieldAdapted_policyRow_closed {m : ℕ}
    {state next : CanonicalJointState m}
    (hadapted : ActualFieldAdapted m state)
    (hpositive : 0 < policyRow (jointLaw m) state next) :
    ActualFieldAdapted m next := by
  classical
  by_cases hterminal : state.history.Terminal
  · have heq := eq_of_policyRow_pos_of_terminal
      (jointLaw m) state next hterminal hpositive
    subst next
    exact hadapted
  · rw [policyRow_eq_phaseRow_map_of_not_terminal
      (jointLaw m) state hterminal] at hpositive
    have hsupport : next ∈
        ((phaseRow (jointLaw m) state).map
          (advance (jointLaw m) (policyAt (jointLaw m) state) state)).support :=
      (PMF.apply_pos_iff _ _).mp hpositive
    rw [PMF.support_map] at hsupport
    rcases hsupport with ⟨nextPhase, _, rfl⟩
    exact actualFieldAdapted_advance hadapted nextPhase

/-! ## One honest accepted write in a fixed sampled-clock block -/

/-- Replace only the visible phase.  The accepted-record history, decoded
coupling, and raw-record count remain untouched. -/
def phaseOnlyState {m : ℕ} (state : CanonicalJointState m)
    (phase : PhaseState m) : CanonicalJointState m where
  history := state.history
  phase := phase

@[simp]
theorem phaseOnlyState_history {m : ℕ} (state : CanonicalJointState m)
    (phase : PhaseState m) :
    (phaseOnlyState state phase).history = state.history := rfl

@[simp]
theorem phaseOnlyState_phase {m : ℕ} (state : CanonicalJointState m)
    (phase : PhaseState m) :
    (phaseOnlyState state phase).phase = phase := rfl

@[simp]
theorem phaseOnlyState_self {m : ℕ} (state : CanonicalJointState m) :
    phaseOnlyState state state.phase = state := by
  cases state
  rfl

@[simp]
theorem phaseOnlyState_preCoupling {m : ℕ}
    (state : CanonicalJointState m) (phase : PhaseState m) :
    preCoupling (jointLaw m) (phaseOnlyState state phase) =
      preCoupling (jointLaw m) state := rfl

theorem phaseOnlyState_actualFieldAdapted {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (phase : PhaseState m) :
    ActualFieldAdapted m (phaseOnlyState state phase) := by
  simpa [ActualFieldAdapted] using hadapted

/-- The next raw-record address at an adapted nonterminal state. -/
def currentTask {m : ℕ} (state : CanonicalJointState m)
    (hnonterminal : ¬ state.history.Terminal) : Task m :=
  ⟨state.history.count,
    ExactHistory.count_lt_budget_of_not_terminal state.history hnonterminal⟩

@[simp]
theorem currentTask_val {m : ℕ} (state : CanonicalJointState m)
    (hnonterminal : ¬ state.history.Terminal) :
    (currentTask state hnonterminal).val = state.history.count := rfl

/-- Every phase-only representative of one adapted stage selects the same
current task.  The controller remains destination-blind. -/
theorem phaseOnlyState_policy {m : ℕ} {state : CanonicalJointState m}
    (hadapted : ActualFieldAdapted m state)
    (hnonterminal : ¬ state.history.Terminal) (phase : PhaseState m) :
    policyAt (jointLaw m) (phaseOnlyState state phase) =
      some (currentTask state hnonterminal) := by
  change selectUniqueHot
      (preCoupling (jointLaw m) (phaseOnlyState state phase)) =
    some (currentTask state hnonterminal)
  rw [phaseOnlyState_preCoupling, hadapted]
  exact actual_selection (currentTask state hnonterminal)

/-- Target-safe route for the next accepted write of an adapted nonterminal
state. -/
noncomputable def adaptedCompletionRoute {m : ℕ}
    (state : CanonicalJointState m)
    (hnonterminal : ¬ state.history.Terminal) :
    CompletionRoute m state.phase
      (destinationPhase (currentTask state hnonterminal)) :=
  completionRoute m state.phase
    (destinationPhase (currentTask state hnonterminal))

/-- State reached after the final, genuinely accepted edge of one route. -/
noncomputable def oneStageSuccessor {m : ℕ}
    (state : CanonicalJointState m)
    (hnonterminal : ¬ state.history.Terminal) : CanonicalJointState m :=
  let task := currentTask state hnonterminal
  let route := adaptedCompletionRoute state hnonterminal
  let source := phaseOnlyState state
    (route.path (finalPhaseTransition m).castSucc)
  advance (jointLaw m) (some task) source (destinationPhase task)

/-- Lift the exact phase route to joint states.  Every coordinate before the
last keeps the old history; only the final coordinate contains the accepted
write. -/
noncomputable def oneStagePath {m : ℕ} (state : CanonicalJointState m)
    (hnonterminal : ¬ state.history.Terminal) :
    FinitePath (CanonicalJointState m) (phaseRouteLength m) :=
  let route := adaptedCompletionRoute state hnonterminal
  fun index ↦
    if index = Fin.last (phaseRouteLength m) then
      oneStageSuccessor state hnonterminal
    else phaseOnlyState state (route.path index)

theorem oneStagePath_before {m : ℕ} (state : CanonicalJointState m)
    (hnonterminal : ¬ state.history.Terminal)
    (index : Fin (phaseRouteLength m)) :
    oneStagePath state hnonterminal index.castSucc =
      phaseOnlyState state
        ((adaptedCompletionRoute state hnonterminal).path index.castSucc) := by
  unfold oneStagePath
  rw [if_neg]
  intro heq
  have hval := congrArg Fin.val heq
  simp only [Fin.val_castSucc, Fin.val_last] at hval
  omega

theorem oneStagePath_after_of_not_final {m : ℕ}
    (state : CanonicalJointState m)
    (hnonterminal : ¬ state.history.Terminal)
    (index : Fin (phaseRouteLength m))
    (hindex : index ≠ finalPhaseTransition m) :
    oneStagePath state hnonterminal index.succ =
      phaseOnlyState state
        ((adaptedCompletionRoute state hnonterminal).path index.succ) := by
  unfold oneStagePath
  rw [if_neg]
  intro heq
  apply hindex
  have hlast : (finalPhaseTransition m).succ =
      Fin.last (phaseRouteLength m) := by
    apply Fin.ext
    simp [finalPhaseTransition, phaseRouteLength]
  exact Fin.succ_injective _ (heq.trans hlast.symm)

theorem oneStagePath_after_final {m : ℕ}
    (state : CanonicalJointState m)
    (hnonterminal : ¬ state.history.Terminal) :
    oneStagePath state hnonterminal (finalPhaseTransition m).succ =
      oneStageSuccessor state hnonterminal := by
  unfold oneStagePath
  rw [if_pos]
  apply Fin.ext
  simp [finalPhaseTransition, phaseRouteLength]

@[simp]
theorem oneStagePath_initial {m : ℕ} (state : CanonicalJointState m)
    (hnonterminal : ¬ state.history.Terminal) :
    oneStagePath state hnonterminal 0 = state := by
  let first : Fin (phaseRouteLength m) :=
    ⟨0, phaseRouteLength_pos m⟩
  have hzero : (0 : Fin (phaseRouteLength m + 1)) = first.castSucc := by
    apply Fin.ext
    rfl
  rw [hzero, oneStagePath_before]
  have hfirst :
      (adaptedCompletionRoute state hnonterminal).path first.castSucc =
        state.phase := by
    rw [← hzero]
    exact (adaptedCompletionRoute state hnonterminal).initial
  rw [hfirst]
  exact phaseOnlyState_self state

@[simp]
theorem oneStagePath_terminalState {m : ℕ}
    (state : CanonicalJointState m)
    (hnonterminal : ¬ state.history.Terminal) :
    terminalState (oneStagePath state hnonterminal) =
      oneStageSuccessor state hnonterminal := by
  unfold terminalState oneStagePath
  rw [if_pos rfl]

theorem oneStageSuccessor_actualFieldAdapted {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hnonterminal : ¬ state.history.Terminal) :
    ActualFieldAdapted m (oneStageSuccessor state hnonterminal) := by
  let task := currentTask state hnonterminal
  let route := adaptedCompletionRoute state hnonterminal
  let source := phaseOnlyState state
    (route.path (finalPhaseTransition m).castSucc)
  have hsource : ActualFieldAdapted m source :=
    phaseOnlyState_actualFieldAdapted hadapted _
  have hpolicy : policyAt (jointLaw m) source = some task :=
    phaseOnlyState_policy hadapted hnonterminal _
  unfold oneStageSuccessor
  change ActualFieldAdapted m
    (advance (jointLaw m) (some task) source (destinationPhase task))
  rw [← hpolicy]
  exact actualFieldAdapted_advance hsource (destinationPhase task)

theorem oneStageSuccessor_count {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hnonterminal : ¬ state.history.Terminal) :
    (oneStageSuccessor state hnonterminal).history.count =
      state.history.count + 1 := by
  let task := currentTask state hnonterminal
  let route := adaptedCompletionRoute state hnonterminal
  let source := phaseOnlyState state
    (route.path (finalPhaseTransition m).castSucc)
  have hsourceNonterminal : ¬ source.history.Terminal := by
    simpa [source] using hnonterminal
  have hpolicy : some task = policyAt (jointLaw m) source :=
    (phaseOnlyState_policy hadapted hnonterminal _).symm
  have hself : destinationPhase task ≠ source.phase := by
    change destinationPhase task ≠
      route.path (finalPhaseTransition m).castSucc
    exact route.final_before_ne.symm
  have hadmissible : (jointLaw m).admissible
      (preCoupling (jointLaw m) source) (some task) source.phase
        (destinationPhase task) := by
    change writeAdmissible (preCoupling (jointLaw m) source) (some task)
      source.phase (destinationPhase task)
    refine ⟨?_, rfl, ?_⟩
    · change selectUniqueHot
        (preCoupling (jointLaw m) (phaseOnlyState state _)) = some task
      exact phaseOnlyState_policy hadapted hnonterminal _
    · have hmove := route.final_move
      rw [route.final_after] at hmove
      exact hmove
  unfold oneStageSuccessor
  change (advance (jointLaw m) (some task) source
      (destinationPhase task)).history.count = state.history.count + 1
  simpa [source] using
    count_advance_of_actual (jointLaw m) (some task) source
      (destinationPhase task) hsourceNonterminal hself hpolicy hadmissible

theorem oneStagePath_before_history {m : ℕ}
    (state : CanonicalJointState m)
    (hnonterminal : ¬ state.history.Terminal)
    (index : Fin (phaseRouteLength m)) :
    (oneStagePath state hnonterminal index.castSucc).history =
      state.history := by
  rw [oneStagePath_before]
  rfl

theorem oneStagePath_before_actualFieldAdapted {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hnonterminal : ¬ state.history.Terminal)
    (index : Fin (phaseRouteLength m)) :
    ActualFieldAdapted m
      (oneStagePath state hnonterminal index.castSucc) := by
  rw [oneStagePath_before]
  exact phaseOnlyState_actualFieldAdapted hadapted _

/-- Each lifted edge is literally the policy-controlled `advance` image of
the corresponding route phase.  Before the final edge, target avoidance
forces every genuine move to be phase-only. -/
theorem oneStagePath_transition {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hnonterminal : ¬ state.history.Terminal)
    (index : Fin (phaseRouteLength m)) :
    oneStagePath state hnonterminal index.succ =
      advance (jointLaw m)
        (policyAt (jointLaw m)
          (oneStagePath state hnonterminal index.castSucc))
        (oneStagePath state hnonterminal index.castSucc)
        ((adaptedCompletionRoute state hnonterminal).path index.succ) := by
  by_cases hfinal : index = finalPhaseTransition m
  · subst index
    rw [oneStagePath_after_final, oneStagePath_before]
    unfold oneStageSuccessor
    dsimp only
    rw [phaseOnlyState_policy hadapted hnonterminal]
    rw [(adaptedCompletionRoute state hnonterminal).final_after]
  · rw [oneStagePath_after_of_not_final state hnonterminal index hfinal,
      oneStagePath_before]
    have hpolicy : policyAt (jointLaw m)
        (phaseOnlyState state
          ((adaptedCompletionRoute state hnonterminal).path index.castSucc)) =
        some (currentTask state hnonterminal) :=
      phaseOnlyState_policy hadapted hnonterminal _
    rw [hpolicy]
    have hpre : index.val + 1 < phaseRouteLength m := by
      by_contra hnot
      apply hfinal
      apply Fin.ext
      have hi := index.isLt
      simp only [phaseRouteLength] at hnot hi ⊢
      simp only [finalPhaseTransition]
      omega
    rcases (adaptedCompletionRoute state hnonterminal).step index with
        hself | hmove
    · rw [← hself]
      exact (advance_self (jointLaw m) (some (currentTask state hnonterminal))
        (phaseOnlyState state
          ((adaptedCompletionRoute state hnonterminal).path
            index.castSucc))).symm
    · have htarget :
          (adaptedCompletionRoute state hnonterminal).path index.succ ≠
            destinationPhase (currentTask state hnonterminal) := by
        rcases (adaptedCompletionRoute state hnonterminal).prefinal_safe
            index hpre with heq | hne
        · exact False.elim (hmove.ne heq)
        · exact hne
      have hsourceNonterminal : ¬
          (phaseOnlyState state
            ((adaptedCompletionRoute state hnonterminal).path
              index.castSucc)).history.Terminal := by
        simpa using hnonterminal
      have hinadmissible : ¬ (jointLaw m).admissible
          (preCoupling (jointLaw m)
            (phaseOnlyState state
              ((adaptedCompletionRoute state hnonterminal).path
                index.castSucc)))
          (some (currentTask state hnonterminal))
          (phaseOnlyState state
            ((adaptedCompletionRoute state hnonterminal).path
              index.castSucc)).phase
          ((adaptedCompletionRoute state hnonterminal).path index.succ) := by
        change ¬ writeAdmissible _ (some (currentTask state hnonterminal)) _ _
        intro hadmissible
        exact htarget hadmissible.2.1
      exact (advance_of_inadmissible (jointLaw m)
        (some (currentTask state hnonterminal))
        (phaseOnlyState state
          ((adaptedCompletionRoute state hnonterminal).path index.castSucc))
        ((adaptedCompletionRoute state hnonterminal).path index.succ)
        hsourceNonterminal hmove.ne.symm hinadmissible).symm

/-- Every clock edge of the honest one-stage path has probability at least
the intrinsic raw-state atom floor. -/
theorem oneStagePath_edge_floor {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hnonterminal : ¬ state.history.Terminal)
    (index : Fin (phaseRouteLength m)) :
    phaseAtomFloor m ≤
      policyRow (jointLaw m)
        (oneStagePath state hnonterminal index.castSucc)
        (oneStagePath state hnonterminal index.succ) := by
  rw [oneStagePath_transition hadapted hnonterminal index]
  change phaseAtomFloor m ≤ controlledRow (jointLaw m)
    (policyAt (jointLaw m)
      (oneStagePath state hnonterminal index.castSucc))
    (oneStagePath state hnonterminal index.castSucc)
    (advance (jointLaw m)
      (policyAt (jointLaw m)
        (oneStagePath state hnonterminal index.castSucc))
      (oneStagePath state hnonterminal index.castSucc)
      ((adaptedCompletionRoute state hnonterminal).path index.succ))
  rw [controlledRow_apply_advance_of_not_terminal]
  · apply phaseAtomFloor_le
    rw [oneStagePath_before]
    rcases (adaptedCompletionRoute state hnonterminal).step index with
        hself | hmove
    · exact Or.inl hself.symm
    · exact Or.inr hmove
  · rw [oneStagePath_before_history]
    exact hnonterminal

/-! ## From edge atoms to an endpoint atom -/

/-- A finite path whose initial coordinate is fixed and whose every edge has
mass at least `delta` has path probability at least `delta ^ steps`. -/
theorem finitePathPMF_pow_le {State : Type*} [DecidableEq State]
    (row : State → PMF State) (initial : State) (delta : ℝ≥0∞) :
    ∀ {steps : ℕ} (path : FinitePath State steps),
      path 0 = initial →
      (∀ index : Fin steps,
        delta ≤ row (path index.castSucc) (path index.succ)) →
      delta ^ steps ≤ finitePathPMF row initial steps path := by
  intro steps
  induction steps with
  | zero =>
      intro path hinitial _
      have hpath : path = fun _ ↦ initial := by
        funext index
        have hzero : index = 0 := Fin.eq_zero index
        rw [hzero]
        exact hinitial
      subst path
      simp [finitePathPMF]
  | succ steps ih =>
      intro path hinitial hedge
      let prior : FinitePath State steps := dropLastPath path
      let next : State := terminalState path
      have hrecompose : snocPath prior next = path :=
        snocPath_dropLastPath_terminalState path
      rw [← hrecompose, finitePathPMF_snoc_apply, pow_succ]
      apply mul_le_mul
      · apply ih prior
        · simpa [prior, dropLastPath] using hinitial
        · intro index
          change delta ≤ row (path index.castSucc.castSucc)
            (path index.succ.castSucc)
          convert hedge index.castSucc using 1
      · change delta ≤ row (path (Fin.last steps).castSucc)
          (path (Fin.last steps).succ)
        exact hedge (Fin.last steps)
      · exact bot_le
      · exact bot_le

/-- Exact-B probability of the lifted one-write cylinder. -/
theorem oneStagePath_mass_lower {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hnonterminal : ¬ state.history.Terminal) :
    phaseAtomFloor m ^ phaseRouteLength m ≤
      adaptiveFinitePathPMF (jointLaw m) state (phaseRouteLength m)
        (oneStagePath state hnonterminal) := by
  apply finitePathPMF_pow_le
  · exact oneStagePath_initial state hnonterminal
  · exact oneStagePath_edge_floor hadapted hnonterminal

/-- The one-stage cylinder contributes to the atom of its terminal state
under the independently iterated state marginal. -/
theorem oneStagePath_mass_le_successor {m : ℕ}
    (state : CanonicalJointState m)
    (hnonterminal : ¬ state.history.Terminal) :
    adaptiveFinitePathPMF (jointLaw m) state (phaseRouteLength m)
        (oneStagePath state hnonterminal) ≤
      iteratePMF (policyRow (jointLaw m)) state (phaseRouteLength m)
        (oneStageSuccessor state hnonterminal) := by
  let pathDistribution :=
    adaptiveFinitePathPMF (jointLaw m) state (phaseRouteLength m)
  calc
    pathDistribution (oneStagePath state hnonterminal) =
        (if oneStageSuccessor state hnonterminal =
            terminalState (oneStagePath state hnonterminal) then
          pathDistribution (oneStagePath state hnonterminal) else 0) := by
      rw [oneStagePath_terminalState]
      simp
    _ ≤ ∑' candidate,
        if oneStageSuccessor state hnonterminal = terminalState candidate then
          pathDistribution candidate else 0 :=
      ENNReal.le_tsum (oneStagePath state hnonterminal)
    _ = (pathDistribution.map terminalState)
        (oneStageSuccessor state hnonterminal) := by
      rw [PMF.map_apply]
      apply tsum_congr
      intro candidate
      by_cases h : oneStageSuccessor state hnonterminal =
          terminalState candidate <;> simp [h]
    _ = adaptiveStatePMF (jointLaw m) state (phaseRouteLength m)
        (oneStageSuccessor state hnonterminal) := by
      rw [adaptiveFinitePathPMF_map_terminalState]
    _ = iteratePMF (policyRow (jointLaw m)) state (phaseRouteLength m)
        (oneStageSuccessor state hnonterminal) := rfl

/-- One nonterminal adapted stage has an explicit endpoint atom of mass at
least `phaseAtomFloor ^ (4m+4)`. -/
theorem oneStageSuccessor_atom_lower {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hnonterminal : ¬ state.history.Terminal) :
    phaseAtomFloor m ^ phaseRouteLength m ≤
      iteratePMF (policyRow (jointLaw m)) state (phaseRouteLength m)
        (oneStageSuccessor state hnonterminal) :=
  (oneStagePath_mass_lower hadapted hnonterminal).trans
    (oneStagePath_mass_le_successor state hnonterminal)

/-- A terminal state remains a point mass for every independently sampled
clock horizon. -/
theorem iteratePolicyRow_terminal {m : ℕ} (state : CanonicalJointState m)
    (hterminal : state.history.Terminal) :
    ∀ steps, iteratePMF (policyRow (jointLaw m)) state steps = PMF.pure state := by
  intro steps
  induction steps with
  | zero => rfl
  | succ steps ih =>
      rw [iteratePMF_succ, ih, PMF.pure_bind,
        policyRow_terminal (jointLaw m) state hterminal]

/-- One exact phase block either pads an already-terminal state or performs
one accepted write. -/
theorem onePhaseBlock_witness {m : ℕ} (state : CanonicalJointState m)
    (hadapted : ActualFieldAdapted m state) :
    ∃ next : CanonicalJointState m,
      ActualFieldAdapted m next ∧
      (state.history.Terminal → next.history.Terminal) ∧
      (¬ state.history.Terminal →
        next.history.count = state.history.count + 1) ∧
      phaseAtomFloor m ^ phaseRouteLength m ≤
        iteratePMF (policyRow (jointLaw m)) state (phaseRouteLength m) next := by
  by_cases hterminal : state.history.Terminal
  · refine ⟨state, hadapted, fun _ ↦ hterminal, ?_, ?_⟩
    · intro hnot
      exact False.elim (hnot hterminal)
    · rw [iteratePolicyRow_terminal state hterminal]
      have hpow : phaseAtomFloor m ^ phaseRouteLength m ≤ 1 :=
        pow_le_one₀ bot_le (phaseAtomFloor_le_one m)
      simpa using hpow
  · refine ⟨oneStageSuccessor state hterminal,
      oneStageSuccessor_actualFieldAdapted hadapted hterminal, ?_, ?_, ?_⟩
    · intro hbad
      exact False.elim (hterminal hbad)
    · intro _
      exact oneStageSuccessor_count hadapted hterminal
    · exact oneStageSuccessor_atom_lower hadapted hterminal

/-- Compose two selected endpoint atoms.  This is the elementary Markov
concatenation used below; no strong-Markov theorem is being smuggled in. -/
theorem iteratePMF_atom_mul_le {m : ℕ}
    {initial middle final : CanonicalJointState m}
    {first second : ℕ} {firstMass secondMass : ℝ≥0∞}
    (hfirst : firstMass ≤
      iteratePMF (policyRow (jointLaw m)) initial first middle)
    (hsecond : secondMass ≤
      iteratePMF (policyRow (jointLaw m)) middle second final) :
    firstMass * secondMass ≤
      iteratePMF (policyRow (jointLaw m)) initial (first + second) final := by
  rw [iteratePMF_add, PMF.bind_apply]
  exact (mul_le_mul hfirst hsecond bot_le bot_le).trans
    (ENNReal.le_tsum middle)

/-- After `blocks` exact phase blocks there is a selected endpoint atom.
Unless that endpoint is already terminal, its record count has advanced by at
least `blocks`. -/
theorem phaseBlocks_witness {m : ℕ} (state : CanonicalJointState m)
    (hadapted : ActualFieldAdapted m state) :
    ∀ blocks : ℕ, ∃ final : CanonicalJointState m,
      ActualFieldAdapted m final ∧
      (final.history.Terminal ∨
        state.history.count + blocks ≤ final.history.count) ∧
      phaseAtomFloor m ^ (blocks * phaseRouteLength m) ≤
        iteratePMF (policyRow (jointLaw m)) state
          (blocks * phaseRouteLength m) final := by
  intro blocks
  induction blocks with
  | zero =>
      refine ⟨state, hadapted, Or.inr (by simp), ?_⟩
      simp
  | succ blocks ih =>
      obtain ⟨middle, hmiddleAdapted, hmiddleProgress, hmiddleMass⟩ := ih
      obtain ⟨final, hfinalAdapted, hterminalPreserved, hcountStep,
          hfinalMass⟩ := onePhaseBlock_witness middle hmiddleAdapted
      refine ⟨final, hfinalAdapted, ?_, ?_⟩
      · by_cases hmiddleTerminal : middle.history.Terminal
        · exact Or.inl (hterminalPreserved hmiddleTerminal)
        · right
          rcases hmiddleProgress with hbad | hcount
          · exact False.elim (hmiddleTerminal hbad)
          · have hstep := hcountStep hmiddleTerminal
            omega
      · rw [Nat.succ_mul, pow_add]
        exact iteratePMF_atom_mul_le hmiddleMass hfinalMass

/-- Coarse but uniform full-completion block length.  The extra block keeps
the horizon positive even when the raw-record budget is zero. -/
def completionBlockLength (m : ℕ) : ℕ :=
  (m + 1) * phaseRouteLength m

theorem completionBlockLength_pos (m : ℕ) : 0 < completionBlockLength m := by
  unfold completionBlockLength
  exact Nat.mul_pos (Nat.succ_pos m) (phaseRouteLength_pos m)

/-- Every adapted state has a terminal endpoint atom inside one full block.
The selected atom is explicit; no global irreducibility premise is assumed. -/
theorem fullCompletionBlock_witness {m : ℕ}
    (state : CanonicalJointState m) (hadapted : ActualFieldAdapted m state) :
    ∃ final : CanonicalJointState m,
      ActualFieldAdapted m final ∧ final.history.Terminal ∧
      phaseAtomFloor m ^ completionBlockLength m ≤
        iteratePMF (policyRow (jointLaw m)) state
          (completionBlockLength m) final := by
  obtain ⟨final, hfinalAdapted, hprogress, hmass⟩ :=
    phaseBlocks_witness state hadapted (m + 1)
  have hterminal : final.history.Terminal := by
    rcases hprogress with hterminal | hcount
    · exact hterminal
    · exfalso
      have hbudget := ExactHistory.count_le_budget final.history
      omega
  exact ⟨final, hfinalAdapted, hterminal, by
    simpa [completionBlockLength] using hmass⟩

/-! ## Concrete finite-block absorption certificate -/

/-- Uniform probability minorant for one full-completion block. -/
def completionEpsilon (m : ℕ) : ℝ≥0∞ :=
  phaseAtomFloor m ^ completionBlockLength m

theorem completionEpsilon_positive (m : ℕ) :
    0 < completionEpsilon m := by
  unfold completionEpsilon
  exact ENNReal.pow_pos (phaseAtomFloor_positive m) _

theorem completionEpsilon_le_one (m : ℕ) :
    completionEpsilon m ≤ 1 := by
  unfold completionEpsilon
  exact pow_le_one₀ bot_le (phaseAtomFloor_le_one m)

/-- One terminal endpoint atom is bounded by total terminal mass. -/
theorem terminalAtom_le_predicateMass {m : ℕ}
    (distribution : PMF (CanonicalJointState m))
    (state : CanonicalJointState m) (hterminal : state.history.Terminal) :
    distribution state ≤
      predicateMass
        (fun candidate : CanonicalJointState m ↦ candidate.history.Terminal)
        distribution := by
  calc
    distribution state = distribution.toMeasure ({state} : Set _) := by
      rw [distribution.toMeasure_apply_singleton state
        MeasurableSet.of_discrete]
    _ ≤ distribution.toMeasure
        {candidate : CanonicalJointState m | candidate.history.Terminal} := by
      apply MeasureTheory.measure_mono
      intro candidate hcandidate
      have heq : candidate = state := by simpa using hcandidate
      subst candidate
      exact hterminal
    _ = predicateMass
        (fun candidate : CanonicalJointState m ↦ candidate.history.Terminal)
        distribution := rfl

/-- The concrete honest-progress data consumed by the generic absorption
theory.  Reachability is discharged above from genuine phase atoms. -/
noncomputable def actualFieldAbsorptionCertificate (m : ℕ) :
    Certificate (policyRow (jointLaw m)) (ActualFieldAdapted m)
      (fun state : CanonicalJointState m ↦ state.history.Terminal) where
  blockLength := completionBlockLength m
  blockLength_pos := completionBlockLength_pos m
  epsilon := completionEpsilon m
  epsilon_pos := completionEpsilon_positive m
  epsilon_le_one := completionEpsilon_le_one m
  terminal_absorbing := fun state hterminal ↦
    policyRow_terminal (jointLaw m) state hterminal
  good_closed := fun {_ _} hadapted hpositive ↦
    actualFieldAdapted_policyRow_closed hadapted hpositive
  block_success := by
    intro state hadapted _hnonterminal
    obtain ⟨final, _hfinalAdapted, hterminal, hmass⟩ :=
      fullCompletionBlock_witness state hadapted
    exact hmass.trans
      (terminalAtom_le_predicateMass
        (iteratePMF (policyRow (jointLaw m)) state
          (completionBlockLength m)) final hterminal)

/-- Geometric full-capacity failure tail at the conservative concrete block
bound. -/
theorem terminalFailure_blocks_le (m blocks : ℕ) :
    predicateMass
        (fun state : CanonicalJointState m ↦ ¬ state.history.Terminal)
        (iteratePMF (policyRow (jointLaw m)) (canonicalState m 0)
          (blocks * completionBlockLength m)) ≤
      (1 - completionEpsilon m) ^ blocks := by
  simpa [actualFieldAbsorptionCertificate, Certificate.failureRatio] using
    Certificate.survival_blocks_le_pow
      (actualFieldAbsorptionCertificate m)
      (canonical_initial_actualFieldAdapted m) blocks

/-- The true first full-capacity hitting clock is integrable, with the
explicit (coarse) bound `L / epsilon`.  `L` counts sampled row applications;
it is not the raw-record budget `m`. -/
theorem completionClock_expectation_le (m : ℕ) :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂trajectoryMeasure (jointLaw m) (canonicalState m 0) ≤
      (completionBlockLength m : ℝ≥0∞) * (completionEpsilon m)⁻¹ := by
  have hbound := completionClock_lintegral_le_of_certificate
    (jointLaw m) (ActualFieldAdapted m)
    (actualFieldAbsorptionCertificate m) (canonicalState m 0)
    (canonical_initial_actualFieldAdapted m)
  calc
    _ ≤ (completionBlockLength m : ℝ≥0∞) *
        (1 - (actualFieldAbsorptionCertificate m).failureRatio)⁻¹ := hbound
    _ = (completionBlockLength m : ℝ≥0∞) *
        (completionEpsilon m)⁻¹ := by
      congr 1
      unfold Certificate.failureRatio
      change (1 - (1 - completionEpsilon m))⁻¹ =
        (completionEpsilon m)⁻¹
      rw [ENNReal.sub_sub_cancel ENNReal.one_ne_top
        (completionEpsilon_le_one m)]

/-- In particular the expected sampled-clock completion time is finite. -/
theorem completionClock_expectation_lt_top (m : ℕ) :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂trajectoryMeasure (jointLaw m) (canonicalState m 0) < ∞ :=
  completionClock_lintegral_lt_top_of_certificate
    (jointLaw m) (ActualFieldAdapted m)
    (actualFieldAbsorptionCertificate m) (canonicalState m 0)
    (canonical_initial_actualFieldAdapted m)

/-- Full raw-record capacity is hit almost surely on the all-time discrete
skeleton. -/
theorem trajectory_eventually_terminal (m : ℕ) :
    trajectoryMeasure (jointLaw m) (canonicalState m 0)
      {skeleton | completionClock skeleton = ⊤} = 0 :=
  trajectory_eventually_terminal_of_certificate
    (jointLaw m) (ActualFieldAdapted m)
    (actualFieldAbsorptionCertificate m) (canonicalState m 0)
    (canonical_initial_actualFieldAdapted m)

/-! ## Terminal coupling, selector, retention, and loss recovery -/

/-- Aggregate represented error read directly from the decoded coupling of a
raw joint state. -/
def aggregateStateSquaredError (m : ℕ) (state : CanonicalJointState m) : ℝ :=
  ∑ task : Task m,
    addressedTargetError (targetReadout task)
      (couplingVec (preCoupling (jointLaw m) state)) (maskCue task) ^ 2

theorem actualFieldAdapted_terminal_selector_none {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hterminal : state.history.Terminal) :
    selectUniqueHot (preCoupling (jointLaw m) state) = none := by
  rw [actualFieldAdapted_terminal_decode hadapted hterminal]
  exact actual_terminal_selector_none

theorem actualFieldAdapted_terminal_retains_every_task {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hterminal : state.history.Terminal) (task : Task m) :
    |addressedTargetError (targetReadout task)
        (couplingVec (preCoupling (jointLaw m) state)) (maskCue task)| <
      |addressedTargetError (targetReadout task)
        (couplingVec (actualField m 0)) (maskCue task)| := by
  rw [actualFieldAdapted_terminal_decode hadapted hterminal]
  exact every_actual_task_strictly_retained task

theorem aggregateStateSquaredError_terminal {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hterminal : state.history.Terminal) (hm : 0 < m) :
    aggregateStateSquaredError m state =
      ((16 : ℝ) * (m : ℝ) - 12) * d ^ 2 := by
  unfold aggregateStateSquaredError
  rw [actualFieldAdapted_terminal_decode hadapted hterminal]
  exact aggregateActualSquaredError_terminal hm

theorem aggregateStateSquaredError_terminal_lt_initial {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hterminal : state.history.Terminal) (hm : 0 < m) :
    aggregateStateSquaredError m state < aggregateActualSquaredError m 0 := by
  have hdecode := actualFieldAdapted_terminal_decode hadapted hterminal
  unfold aggregateStateSquaredError
  rw [hdecode]
  exact aggregateActualSquaredError_terminal_lt_initial hm

theorem aggregateStateSquaredError_total_drop {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hterminal : state.history.Terminal) (hm : 0 < m) :
    aggregateActualSquaredError m 0 - aggregateStateSquaredError m state =
      ((20 : ℝ) * (m : ℝ) + 40) * d ^ 2 := by
  have hdecode := actualFieldAdapted_terminal_decode hadapted hterminal
  unfold aggregateStateSquaredError
  rw [hdecode]
  exact aggregateActualSquaredError_total_drop hm

/-- Every adapted terminal raw state—not merely the canonical representative—
recovers the Phase-42 terminal field and all its downstream science. -/
theorem actualFieldAdapted_terminal_science {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hterminal : state.history.Terminal) :
    preCoupling (jointLaw m) state = actualField m m ∧
    selectUniqueHot (preCoupling (jointLaw m) state) = none ∧
    (∀ task : Task m,
      |addressedTargetError (targetReadout task)
          (couplingVec (preCoupling (jointLaw m) state)) (maskCue task)| <
        |addressedTargetError (targetReadout task)
          (couplingVec (actualField m 0)) (maskCue task)|) ∧
    (∀ _hm : 0 < m,
      aggregateStateSquaredError m state =
          ((16 : ℝ) * (m : ℝ) - 12) * d ^ 2 ∧
        aggregateStateSquaredError m state <
          aggregateActualSquaredError m 0 ∧
        aggregateActualSquaredError m 0 - aggregateStateSquaredError m state =
          ((20 : ℝ) * (m : ℝ) + 40) * d ^ 2) := by
  refine ⟨actualFieldAdapted_terminal_decode hadapted hterminal,
    actualFieldAdapted_terminal_selector_none hadapted hterminal, ?_, ?_⟩
  · intro task
    exact actualFieldAdapted_terminal_retains_every_task
      hadapted hterminal task
  · intro hm
    exact ⟨aggregateStateSquaredError_terminal hadapted hterminal hm,
      aggregateStateSquaredError_terminal_lt_initial hadapted hterminal hm,
      aggregateStateSquaredError_total_drop hadapted hterminal hm⟩

/-- At each fixed sampled clock coordinate, failure of the actual-field
invariant has probability zero. -/
theorem trajectory_coordinate_not_actualFieldAdapted_zero (m steps : ℕ) :
    trajectoryMeasure (jointLaw m) (canonicalState m 0)
      {skeleton | ¬ ActualFieldAdapted m (skeleton steps)} = 0 := by
  have hmap := trajectoryMeasure_map_coordinate
    (jointLaw m) (canonicalState m 0) steps
  have hmeas : MeasurableSet
      {state : CanonicalJointState m | ¬ ActualFieldAdapted m state} :=
    MeasurableSet.of_discrete
  have hcoordinate := congrArg
    (fun measure : Measure (CanonicalJointState m) ↦
      measure {state | ¬ ActualFieldAdapted m state}) hmap
  rw [Measure.map_apply (measurable_pi_apply steps) hmeas] at hcoordinate
  have hexact :
      trajectoryMeasure (jointLaw m) (canonicalState m 0)
          {skeleton | ¬ ActualFieldAdapted m (skeleton steps)} =
        (adaptiveStatePMF (jointLaw m) (canonicalState m 0) steps).toMeasure
          {state | ¬ ActualFieldAdapted m state} := by
    simpa only [Set.preimage_setOf_eq] using hcoordinate
  rw [hexact, PMF.toMeasure_apply_fintype]
  apply Finset.sum_eq_zero
  intro state _
  by_cases hadapted : ActualFieldAdapted m state
  · simp [hadapted]
  · have hzero :
        adaptiveStatePMF (jointLaw m) (canonicalState m 0) steps state = 0 :=
      Certificate.iteratePMF_good_support
        (actualFieldAbsorptionCertificate m)
        (canonical_initial_actualFieldAdapted m) steps state hadapted
    simp [hadapted, hzero]

/-- Almost no trajectory ever reaches a terminal raw state with the wrong
decoded coupling. -/
theorem trajectory_terminal_wrong_coupling_zero (m : ℕ) :
    trajectoryMeasure (jointLaw m) (canonicalState m 0)
      {skeleton | ∃ steps,
        (skeleton steps).history.Terminal ∧
        preCoupling (jointLaw m) (skeleton steps) ≠ actualField m m} = 0 := by
  apply MeasureTheory.measure_mono_null ?_
    (MeasureTheory.measure_iUnion_null
      (fun steps ↦ trajectory_coordinate_not_actualFieldAdapted_zero m steps))
  intro skeleton hwrong
  rcases hwrong with ⟨steps, hterminal, hdecode⟩
  refine Set.mem_iUnion.mpr ⟨steps, ?_⟩
  intro hadapted
  exact hdecode (actualFieldAdapted_terminal_decode hadapted hterminal)

/-- The recovered terminal field itself is reached almost surely. -/
theorem trajectory_eventually_terminal_actualField (m : ℕ) :
    trajectoryMeasure (jointLaw m) (canonicalState m 0)
      {skeleton | ¬ ∃ steps,
        (skeleton steps).history.Terminal ∧
        preCoupling (jointLaw m) (skeleton steps) = actualField m m} = 0 := by
  apply MeasureTheory.measure_mono_null ?_
    (MeasureTheory.measure_union_null (trajectory_eventually_terminal m)
      (trajectory_terminal_wrong_coupling_zero m))
  intro skeleton hmissing
  by_cases hterminal : ∃ steps, (skeleton steps).history.Terminal
  · right
    rcases hterminal with ⟨steps, hterminal⟩
    exact ⟨steps, hterminal, fun hdecode ↦
      hmissing ⟨steps, hterminal, hdecode⟩⟩
  · left
    change completionClock skeleton = ⊤
    change hittingAfter (fun steps path ↦ path steps)
      {state : CanonicalJointState m | state.history.Terminal} 0 skeleton = ⊤
    apply hittingAfter_eq_top_iff.mpr
    intro steps _ hhit
    exact hterminal ⟨steps, hhit⟩

/-- Headline theorem: a.s. recovered terminal hitting, explicit finite true
clock expectation, and all deterministic terminal science for arbitrary
positive-support terminal representatives. -/
theorem sizeParametricStarChain_absorption_capstone (m : ℕ) :
    trajectoryMeasure (jointLaw m) (canonicalState m 0)
        {skeleton | ¬ ∃ steps,
          (skeleton steps).history.Terminal ∧
          preCoupling (jointLaw m) (skeleton steps) = actualField m m} = 0 ∧
    (∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂trajectoryMeasure (jointLaw m) (canonicalState m 0) ≤
      (completionBlockLength m : ℝ≥0∞) * (completionEpsilon m)⁻¹) ∧
    (∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂trajectoryMeasure (jointLaw m) (canonicalState m 0) < ∞) ∧
    (∀ state : CanonicalJointState m,
      ActualFieldAdapted m state → state.history.Terminal →
        preCoupling (jointLaw m) state = actualField m m ∧
        selectUniqueHot (preCoupling (jointLaw m) state) = none ∧
        (∀ task : Task m,
          |addressedTargetError (targetReadout task)
              (couplingVec (preCoupling (jointLaw m) state)) (maskCue task)| <
            |addressedTargetError (targetReadout task)
              (couplingVec (actualField m 0)) (maskCue task)|) ∧
        (∀ _hm : 0 < m,
          aggregateStateSquaredError m state =
              ((16 : ℝ) * (m : ℝ) - 12) * d ^ 2 ∧
            aggregateStateSquaredError m state <
              aggregateActualSquaredError m 0 ∧
            aggregateActualSquaredError m 0 -
                aggregateStateSquaredError m state =
              ((20 : ℝ) * (m : ℝ) + 40) * d ^ 2)) := by
  refine ⟨trajectory_eventually_terminal_actualField m,
    completionClock_expectation_le m, completionClock_expectation_lt_top m, ?_⟩
  intro state hadapted hterminal
  exact actualFieldAdapted_terminal_science hadapted hterminal

def node_sizeParametricStarChain_absorption_capstone : NodeMeta :=
  { decl := ``sizeParametricStarChain_absorption_capstone
    rung := 0
    kind := .proven
    root := .unrooted
    title := "ARBITRARY FIXED RECORD BUDGET ABSORBS ALMOST SURELY: genuine four-point phase routes give a conservative geometric block minorant, finite expected sampled-clock completion, and terminal CLR recovery"
    paper := "OSCILLATORY_SYSTEM_REALIZATION post-Phase43 absorption" }

def sizeParametricStarChainAbsorptionScope : String :=
  "for every fixed raw-record budget m, adapted positive-mass successors preserve the Phase42 actual-field replay invariant; an intrinsic finite floor over every genuine raw-state self/nearest-neighbor phase atom and target-safe four-point product routes give the conservative full-completion sampled-clock block L=(m+1)(4m+4) and probability minorant Q=phaseAtomFloor^L; full capacity and the actual terminal coupling are reached almost surely; the true discrete completion clock has expectation at most L/Q and finite ENNReal lintegral; every adapted terminal representative recovers selector-none, strict per-task retention, and the exact aggregate terminal/drop/strict-loss conclusions; raw-record capacity is not sampled clock time; the bound is non-sharp and makes no continuous-time CTMC, nonexplosion, optimal-polynomial scaling, cross-m projectivity, arbitrary-topology, arbitrary-target, runtime-conformance, or receipt claim"

end

end SizeParametricStarChainJointAdaptiveProcess

end Foundation.Rung0
