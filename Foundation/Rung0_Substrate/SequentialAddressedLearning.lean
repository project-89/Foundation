/-
Rung 0 scratch — sequential addressed learning without orthogonal-memory erasure.

This file composes the landed one-step delta rule with the frozen protected-innovation API.  It
proves three finite deterministic facts:

* delta updates on orthogonal cues commute exactly;
* unit-step learning of B after A preserves A while correcting B;
* a finite schedule over an orthonormal cue family recovers every scheduled target.

It also turns a nonzero protected innovation into an exact new-cue correction by choosing the gain
that divides the current readout error by the innovation energy.  Every protected readout remains
unchanged.  The zero-innovation hostile control stays explicit: an already-protected proposal cannot
be learned through this innovation channel and leaves the state unchanged.

SCOPE (do not round up).  Cues, targets, schedules, and orthogonality are supplied.  The results are
finite exact linear algebra, not a proof of cue discovery, causal outcome credit, noisy or changing
data convergence, bounded gains, nonlinear representation learning, replay, consolidation, or a
Nursery capability.  In particular the protected correction gain may be arbitrarily large when the
innovation norm is small; no robustness claim is made here.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.OnlineAddressedLearning
import Foundation.Rung0_Substrate.ProtectedInnovationUpdate

namespace Foundation.Rung0
open Foundation.Meta

section PairwiseUpdates

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- Delta updates on orthogonal cues commute, even with different gains and targets. -/
theorem addressedDeltaUpdate_commute_of_orthogonal
    (ηc yc ηd yd : ℝ) (state c d : V) (hcd : inner ℝ c d = 0) :
    addressedDeltaUpdate ηd yd (addressedDeltaUpdate ηc yc state c) d =
      addressedDeltaUpdate ηc yc (addressedDeltaUpdate ηd yd state d) c := by
  have hdc : inner ℝ d c = 0 := by
    rw [real_inner_comm]
    exact hcd
  have herrd :
      addressedTargetError yd (addressedDeltaUpdate ηc yc state c) d =
        addressedTargetError yd state d := by
    unfold addressedTargetError
    rw [addressedDelta_preserves_orthogonal_readout ηc yc state c d hcd]
  have herrc :
      addressedTargetError yc (addressedDeltaUpdate ηd yd state d) c =
        addressedTargetError yc state c := by
    unfold addressedTargetError
    rw [addressedDelta_preserves_orthogonal_readout ηd yd state d c hdc]
  change
    addressedDeltaUpdate ηc yc state c +
        (ηd * addressedTargetError yd (addressedDeltaUpdate ηc yc state c) d) • d =
      addressedDeltaUpdate ηd yd state d +
        (ηc * addressedTargetError yc (addressedDeltaUpdate ηd yd state d) c) • c
  rw [herrd, herrc]
  simp only [addressedDeltaUpdate]
  abel

/-- Hostile control: two updates on the same cue with different targets need not commute. -/
theorem addressedDeltaUpdate_nonorthogonal_not_commute :
    addressedDeltaUpdate 1 1 (addressedDeltaUpdate 1 0 (0 : ℝ) 1) 1 ≠
      addressedDeltaUpdate 1 0 (addressedDeltaUpdate 1 1 (0 : ℝ) 1) 1 := by
  norm_num [addressedDeltaUpdate, addressedTargetError, priorReadout, RCLike.inner_apply]

/-- **Two-phase A then B.** Unit-step learning first corrects A, then an orthogonal B update preserves
A exactly while correcting B. -/
theorem addressedDelta_two_phase_exact
    (state cueA cueB : V) (targetA targetB : ℝ)
    (hunitA : inner ℝ cueA cueA = 1)
    (hunitB : inner ℝ cueB cueB = 1)
    (hAB : inner ℝ cueA cueB = 0) :
    let afterA := addressedDeltaUpdate 1 targetA state cueA
    let afterAB := addressedDeltaUpdate 1 targetB afterA cueB
    priorReadout afterAB cueA = targetA ∧
      priorReadout afterAB cueB = targetB := by
  dsimp only
  have hBA : inner ℝ cueB cueA = 0 := by
    rw [real_inner_comm]
    exact hAB
  constructor
  · rw [addressedDelta_preserves_orthogonal_readout
      1 targetB (addressedDeltaUpdate 1 targetA state cueA) cueB cueA hBA]
    exact addressedDelta_unit_exact_correction targetA state cueA hunitA
  · exact addressedDelta_unit_exact_correction targetB
      (addressedDeltaUpdate 1 targetA state cueA) cueB hunitB

end PairwiseUpdates

section FiniteSchedule

variable {ι V : Type*} [DecidableEq ι]
  [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- Apply unit-step addressed corrections from left to right along a finite schedule. -/
noncomputable def applyAddressedCorrections
    (cue : ι → V) (target : ι → ℝ) : List ι → V → V
  | [], state => state
  | address :: rest, state =>
      applyAddressedCorrections cue target rest
        (addressedDeltaUpdate 1 (target address) state (cue address))

/-- A schedule that never names `protectedAddress` preserves its readout exactly. -/
theorem applyAddressedCorrections_preserves_of_not_mem
    (cue : ι → V) (target : ι → ℝ) (hcue : Orthonormal ℝ cue)
    (schedule : List ι) (state : V) (protectedAddress : ι)
    (hnot : protectedAddress ∉ schedule) :
    priorReadout (applyAddressedCorrections cue target schedule state)
        (cue protectedAddress) =
      priorReadout state (cue protectedAddress) := by
  induction schedule generalizing state with
  | nil => rfl
  | cons address rest ih =>
      have hne : address ≠ protectedAddress := by
        intro heq
        apply hnot
        simp [heq]
      have hrest : protectedAddress ∉ rest := by
        intro hmem
        exact hnot (List.mem_cons_of_mem address hmem)
      have horth : inner ℝ (cue address) (cue protectedAddress) = 0 := by
        simpa [hne] using (orthonormal_iff_ite.mp hcue address protectedAddress)
      rw [applyAddressedCorrections,
        ih (addressedDeltaUpdate 1 (target address) state (cue address)) hrest]
      exact addressedDelta_preserves_orthogonal_readout
        1 (target address) state (cue address) (cue protectedAddress) horth

/-- Every address appearing in a finite schedule has its target readout after the whole schedule.
Later orthogonal corrections cannot erase it; repeated occurrences simply reassert the same target. -/
theorem applyAddressedCorrections_recovers_mem
    (cue : ι → V) (target : ι → ℝ) (hcue : Orthonormal ℝ cue)
    (schedule : List ι) (state : V) (address : ι) (hmem : address ∈ schedule) :
    priorReadout (applyAddressedCorrections cue target schedule state) (cue address) =
      target address := by
  induction schedule generalizing state with
  | nil => simp at hmem
  | cons first rest ih =>
      rcases List.mem_cons.mp hmem with hfirst | htail
      · subst first
        by_cases htail : address ∈ rest
        · rw [applyAddressedCorrections]
          exact ih
            (addressedDeltaUpdate 1 (target address) state (cue address)) htail
        · calc
            priorReadout
                (applyAddressedCorrections cue target (address :: rest)
                  state) (cue address) =
                priorReadout
                  (addressedDeltaUpdate 1 (target address) state (cue address))
                  (cue address) := by
                    rw [applyAddressedCorrections]
                    exact applyAddressedCorrections_preserves_of_not_mem
                      cue target hcue rest
                      (addressedDeltaUpdate 1 (target address) state (cue address))
                      address htail
            _ = target address := by
              apply addressedDelta_unit_exact_correction
              rw [real_inner_self_eq_norm_sq, hcue.norm_eq_one]
              norm_num
      · rw [applyAddressedCorrections]
        exact ih (addressedDeltaUpdate 1 (target first) state (cue first)) htail

/-- A finite schedule covering every address realizes the whole target table. -/
theorem applyAddressedCorrections_recovers_all
    (cue : ι → V) (target : ι → ℝ) (hcue : Orthonormal ℝ cue)
    (schedule : List ι) (hcovers : ∀ address, address ∈ schedule) (state : V) :
    ∀ address,
      priorReadout (applyAddressedCorrections cue target schedule state) (cue address) =
        target address := by
  intro address
  exact applyAddressedCorrections_recovers_mem
    cue target hcue schedule state address (hcovers address)

end FiniteSchedule

section ProtectedCorrection

variable {ι V : Type*} [Fintype ι]
  [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- Gain that exactly cancels the current new-cue error through a nonzero protected innovation. -/
noncomputable def protectedInnovationCorrectionGain
    (cue : ι → V) (state newCue : V) (target : ℝ) : ℝ :=
  (target - priorReadout state newCue) / ‖protectedInnovation cue newCue‖ ^ 2

/-- Correct the proposed new-cue readout using only its component outside protected memory. -/
noncomputable def protectedInnovationCorrection
    (cue : ι → V) (state newCue : V) (target : ℝ) : V :=
  protectedInnovationUpdate cue state newCue
    (protectedInnovationCorrectionGain cue state newCue target)

/-- Exact displacement of the proposed new-cue readout under a protected-innovation write. -/
theorem protectedInnovationUpdate_newCue_readout
    (cue : ι → V) (state newCue : V) (gain : ℝ)
    (hcue : Orthonormal ℝ cue) :
    priorReadout (protectedInnovationUpdate cue state newCue gain) newCue =
      priorReadout state newCue + gain * ‖protectedInnovation cue newCue‖ ^ 2 := by
  simp only [protectedInnovationUpdate, priorReadout, inner_add_left,
    real_inner_smul_left]
  rw [show inner ℝ (protectedInnovation cue newCue) newCue =
      ‖protectedInnovation cue newCue‖ ^ 2 by
    exact protectedInnovation_newCue_readout_eq_norm_sq cue newCue hcue]

/-- A nonzero innovation makes the protected correction exact at the new cue. -/
theorem protectedInnovationCorrection_exact_newCue
    (cue : ι → V) (state newCue : V) (target : ℝ)
    (hcue : Orthonormal ℝ cue)
    (hinnovation : protectedInnovation cue newCue ≠ 0) :
    priorReadout (protectedInnovationCorrection cue state newCue target) newCue = target := by
  have hnorm : ‖protectedInnovation cue newCue‖ ≠ 0 := norm_ne_zero_iff.mpr hinnovation
  have hsq : ‖protectedInnovation cue newCue‖ ^ 2 ≠ 0 := pow_ne_zero 2 hnorm
  rw [protectedInnovationCorrection, protectedInnovationUpdate_newCue_readout cue state newCue
    (protectedInnovationCorrectionGain cue state newCue target) hcue]
  rw [protectedInnovationCorrectionGain, div_mul_cancel₀ _ hsq]
  ring

/-- **Constructive protected A→B update.** Every protected A readout is retained while the nonzero
innovation of B is corrected exactly. -/
theorem protectedInnovationCorrection_two_phase
    (cue : ι → V) (state newCue : V) (target : ℝ)
    (hcue : Orthonormal ℝ cue)
    (hinnovation : protectedInnovation cue newCue ≠ 0) :
    (∀ address,
      priorReadout (protectedInnovationCorrection cue state newCue target) (cue address) =
        priorReadout state (cue address)) ∧
      priorReadout (protectedInnovationCorrection cue state newCue target) newCue = target := by
  constructor
  · intro address
    exact protectedInnovationUpdate_preserves_readout cue state newCue
      (protectedInnovationCorrectionGain cue state newCue target) hcue address
  · exact protectedInnovationCorrection_exact_newCue
      cue state newCue target hcue hinnovation

/-- Hostile saturation control: proposing an already-protected cue gives zero innovation, so this
channel leaves the state unchanged rather than claiming plasticity. -/
theorem protectedInnovationCorrection_protectedCue_eq
    [DecidableEq ι] (cue : ι → V) (state : V) (target : ℝ)
    (hcue : Orthonormal ℝ cue) (address : ι) :
    protectedInnovationCorrection cue state (cue address) target = state := by
  exact protectedInnovationUpdate_protectedCue_eq cue state
    (protectedInnovationCorrectionGain cue state (cue address) target) hcue address

end ProtectedCorrection

/-! ### Candidate node records — scratch only, no registration credit. -/

def node_addressedDeltaUpdate_commute_of_orthogonal : NodeMeta :=
  { decl := ``addressedDeltaUpdate_commute_of_orthogonal, rung := 0, kind := .proven, root := .scaffold,
    title := "ORTHOGONAL ONLINE UPDATES COMMUTE: addressed delta writes on orthogonal cues commute exactly for arbitrary gains and targets; SCOPE: supplied linear cues and deterministic one-step rules only",
    paper := "sequential consequence of OnlineAddressedLearning.lean" }

def node_applyAddressedCorrections_recovers_mem : NodeMeta :=
  { decl := ``applyAddressedCorrections_recovers_mem, rung := 0, kind := .proven, root := .scaffold,
    title := "FINITE SEQUENTIAL ADDRESS RECOVERY: a finite unit-step schedule over orthonormal cues recovers every named target and later writes do not erase it; repeated names reassert the same target; SCOPE: supplied schedule/targets, not causal or empirical continual learning",
    paper := "formal A→B cumulative-learning substrate boundary" }

def node_protectedInnovationCorrection_two_phase : NodeMeta :=
  { decl := ``protectedInnovationCorrection_two_phase, rung := 0, kind := .proven, root := .scaffold,
    title := "CONSTRUCTIVE PROTECTED A→B UPDATE: a nonzero innovation outside a finite orthonormal protected family can be gain-corrected to its target while every protected readout is exactly retained; SCOPE: gain may be unbounded for small innovation and no cue-learning or Nursery capability is claimed",
    paper := "composition of OnlineAddressedLearning and frozen ProtectedInnovationUpdate source API" }

end Foundation.Rung0
