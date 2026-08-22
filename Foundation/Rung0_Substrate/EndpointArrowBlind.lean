/-
Rung 0 (substrate) — ENDPOINT-PAIR ARROW-BLINDNESS.

An endpoint write compares a phase assignment `phase` with its image under an
involutive mirror `swap`.  For an arbitrary scalar kernel `f`, define

  M p q = f (phase (swap q) - phase p).

If every mirror pair has the same phase sum, then the two arguments supplied to
`f` at `(p,q)` and `(q,p)` are equal.  Consequently `M` is symmetric for every
kernel, including odd kernels such as `sin`.  No parity assumption on `f` is
used.

The explicit two-transition witness at the end keeps the same mirrored start
and finish endpoints.  Its endpoint write is symmetric, while accumulating the
same identity kernel over the two consecutive transitions is not.  This shows
only that endpoint-pair statistics can erase an arrow which a path statistic
can retain.

SCOPE: finite algebraic representations only.  Nothing here proves dynamics,
learning, routing performance, biological correctness, or capability.
-/
import Mathlib

namespace Foundation.Rung0

/-- Every point is paired by `swap`, and all paired phase sums agree.  The
involution makes `swap` a genuine pairing; `fixedSum` is the exact algebraic
condition which makes arbitrary-kernel endpoint writes arrow-blind. -/
def IsEndpointMirror {ι : Type*} (swap : ι → ι) (phase : ι → ℝ) : Prop :=
  Function.Involutive swap ∧
    ∀ p q, phase (swap p) + phase p = phase (swap q) + phase q

/-- The endpoint obtained by mirroring a phase assignment. -/
def mirroredEndpoint {ι : Type*} (swap : ι → ι) (phase : ι → ℝ) : ι → ℝ :=
  phase ∘ swap

/-- Apply one scalar kernel to the ordered pair consisting of a source phase
and a later endpoint phase. -/
def endpointWrite {ι : Type*} (f : ℝ → ℝ)
    (before after : ι → ℝ) (p q : ι) : ℝ :=
  f (after q - before p)

/-- **ENDPOINT ARROW-BLINDNESS.**  An involutive mirrored endpoint with a
swap-fixed phase sum produces a symmetric endpoint write for every kernel
`f : ℝ → ℝ`.  In particular, this conclusion does not come from assuming that
`f` is even. -/
theorem endpoint_write_symm_of_involution {ι : Type*} (f : ℝ → ℝ)
    (swap : ι → ι) (phase : ι → ℝ)
    (hmirror : IsEndpointMirror swap phase) (p q : ι) :
    endpointWrite f phase (mirroredEndpoint swap phase) p q =
      endpointWrite f phase (mirroredEndpoint swap phase) q p := by
  unfold endpointWrite mirroredEndpoint
  apply congrArg f
  dsimp only [Function.comp_apply]
  have hsum := hmirror.2 p q
  linarith

/-- The odd kernel `sin` is covered by the arbitrary-kernel theorem without a
parity argument. -/
theorem endpoint_sin_write_symm_of_involution {ι : Type*}
    (swap : ι → ι) (phase : ι → ℝ)
    (hmirror : IsEndpointMirror swap phase) (p q : ι) :
    endpointWrite Real.sin phase (mirroredEndpoint swap phase) p q =
      endpointWrite Real.sin phase (mirroredEndpoint swap phase) q p :=
  endpoint_write_symm_of_involution Real.sin swap phase hmirror p q

/-- Accumulate the same pair kernel over two consecutive transitions of a
three-sample path. -/
def twoStepPathWrite {ι : Type*} (f : ℝ → ℝ)
    (state0 state1 state2 : ι → ℝ) (p q : ι) : ℝ :=
  endpointWrite f state0 state1 p q + endpointWrite f state1 state2 p q

/-! ### A two-address path witness -/

/-- Swap the two addresses. -/
def endpointWitnessSwap : Bool → Bool
  | false => true
  | true => false

/-- Start phases `(0,2)`. -/
def endpointWitnessStart : Bool → ℝ
  | false => 0
  | true => 2

/-- Intermediate phases `(0,1)`. -/
def endpointWitnessMiddle : Bool → ℝ
  | false => 0
  | true => 1

/-- Finish phases `(2,0)`, the mirror of the start. -/
def endpointWitnessFinish : Bool → ℝ
  | false => 2
  | true => 0

theorem endpointWitness_isMirror :
    IsEndpointMirror endpointWitnessSwap endpointWitnessStart := by
  constructor
  · intro p
    cases p <;> rfl
  · intro p q
    cases p <;> cases q <;>
      norm_num [endpointWitnessSwap, endpointWitnessStart]

theorem endpointWitness_finish_eq_mirror :
    endpointWitnessFinish =
      mirroredEndpoint endpointWitnessSwap endpointWitnessStart := by
  funext p
  cases p <;>
    rfl

/-- **PATH COMPLEMENT.**  The start and finish are exact mirror endpoints and
their identity-kernel endpoint write is symmetric.  Nevertheless, applying the
same identity kernel to each of the two consecutive transitions and adding the
writes gives `1` in the `false → true` entry and `-1` in the reverse entry.
Thus the two-step path write is nonsymmetric even though its endpoints alone
are arrow-blind. -/
theorem path_write_asym_witness :
    IsEndpointMirror endpointWitnessSwap endpointWitnessStart ∧
      endpointWitnessFinish =
        mirroredEndpoint endpointWitnessSwap endpointWitnessStart ∧
      endpointWrite (fun x : ℝ => x)
          endpointWitnessStart endpointWitnessFinish false true =
        endpointWrite (fun x : ℝ => x)
          endpointWitnessStart endpointWitnessFinish true false ∧
      twoStepPathWrite (fun x : ℝ => x)
          endpointWitnessStart endpointWitnessMiddle endpointWitnessFinish false true ≠
        twoStepPathWrite (fun x : ℝ => x)
          endpointWitnessStart endpointWitnessMiddle endpointWitnessFinish true false := by
  refine ⟨endpointWitness_isMirror, endpointWitness_finish_eq_mirror, ?_, ?_⟩
  · norm_num [endpointWrite, endpointWitnessStart, endpointWitnessFinish]
  · norm_num [twoStepPathWrite, endpointWrite, endpointWitnessStart,
      endpointWitnessMiddle, endpointWitnessFinish]

end Foundation.Rung0
