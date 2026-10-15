/-
Rung 0 scratch candidate — RECIPROCAL TWO-SLOT SUCCESSOR REPRESENTATION.

This file isolates a narrow reconciliation.  An arbitrary supplied linear map `T : V → W` may be
oriented, but the two-slot carrier

    R_T(previous, live) = (T† live, T previous)

is reciprocal: its two off-diagonal blocks are adjoints.  Direction enters only through typed ports:
clamp the previous slot, leave the live slot at zero, and read the live slot.  That read is exactly
`T previous`.  Swapping both the stored slot coordinates and the clamp/read ports is a conjugate
description and preserves the readout.  Swapping only the stored coordinates or only the ports
returns `T† previous`; an explicit witness `T† previous ≠ T previous` is therefore the exact
nondegeneracy condition under which either one-sided control destroys the oriented readout.

The concrete scalar corollary reuses `AddressedTransitionBank`: orthonormal supplied cues define a
linear functional whose typed live-slot readout is exactly `label (next address)`.  Noninjective
`next` maps have an exact reverse ambiguity, and the number of exact mutually orthogonal addresses
is still bounded by ambient finrank.

The final two seams are deliberately fenced.  `FiniteTempEP` applies to a differentiable scalar
parameter of the reciprocal cross-slot coherence on a finite Gibbs ensemble; it does not learn the
previous/live delay or a directed current.  `Cancellation` is cited to prove that a genuinely
antisymmetric Kuramoto weight stores zero even-pair energy and exerts zero force.  Thus this file
does not smuggle orientation into an asymmetric energy term.

SCOPE: supplied finite maps, supplied exact codes, exact typed clamps/read ports, finite-dimensional
real inner-product spaces for the adjoint, and an exact finite ensemble for the EP corollary.  No
temporal discovery, device dynamics, settle theorem, noisy addressing, causal delay construction,
capacity beyond orthogonal linear addresses, planning, or physical learning claim.
-/
import Mathlib.Analysis.InnerProductSpace.Adjoint
import Foundation.Meta
import Foundation.Rung0_Substrate.AddressedTransitionBank
import Foundation.Rung0_Substrate.Cancellation
import Foundation.Rung0_Substrate.FiniteTempEP

namespace Foundation.Rung0

open Foundation.Meta
open scoped BigOperators

section TwoSlotCarrier

variable {V W : Type*}
  [NormedAddCommGroup V] [InnerProductSpace ℝ V] [FiniteDimensional ℝ V]
  [NormedAddCommGroup W] [InnerProductSpace ℝ W] [FiniteDimensional ℝ W]

/-- The reciprocal two-slot block with off-diagonal blocks `T` and its real adjoint `T†`.
The first coordinate is the typed previous slot and the second is the typed live slot. -/
noncomputable def reciprocalTwoSlotBlock (T : V →ₗ[ℝ] W) :
    (V × W) →ₗ[ℝ] (V × W) where
  toFun x := (T.adjoint x.2, T x.1)
  map_add' x y := by ext <;> simp
  map_smul' c x := by ext <;> simp

@[simp]
theorem reciprocalTwoSlotBlock_apply (T : V →ₗ[ℝ] W) (x : V × W) :
    reciprocalTwoSlotBlock T x = (T.adjoint x.2, T x.1) :=
  rfl

/-- The direct-sum pairing, written explicitly because the ordinary product norm is not the
Hilbert direct-sum norm. -/
noncomputable def twoSlotPairing (x y : V × W) : ℝ :=
  inner ℝ x.1 y.1 + inner ℝ x.2 y.2

/-- Reciprocity of a two-slot carrier with respect to the direct-sum pairing. -/
def TwoSlotReciprocal (A : (V × W) →ₗ[ℝ] (V × W)) : Prop :=
  ∀ x y, twoSlotPairing (A x) y = twoSlotPairing x (A y)

/-- The off-diagonal `T/T†` block is reciprocal for every supplied `T`. -/
theorem reciprocalTwoSlotBlock_reciprocal (T : V →ₗ[ℝ] W) :
    TwoSlotReciprocal (reciprocalTwoSlotBlock T) := by
  intro x y
  simp only [twoSlotPairing, reciprocalTwoSlotBlock_apply]
  rw [LinearMap.adjoint_inner_left, LinearMap.adjoint_inner_right]
  ring

/-- Clamp a value into the previous slot and leave the live slot empty. -/
def previousClamp (v : V) : V × W := (v, 0)

/-- Read only the typed live slot. -/
def liveRead (x : V × W) : W := x.2

/-- The typed previous-clamp/live-read orientation exposes exactly the forward block `T`. -/
@[simp]
theorem liveRead_reciprocalTwoSlotBlock_previousClamp
    (T : V →ₗ[ℝ] W) (v : V) :
    liveRead (reciprocalTwoSlotBlock T (previousClamp v)) = T v := by
  simp [liveRead, previousClamp, reciprocalTwoSlotBlock]

/-- A supplied directed successor representation can therefore ride inside a reciprocal carrier.
The representation is supplied by `hT`; this theorem proves realization, not learning of `T`. -/
theorem reciprocalTwoSlotSuccessorRepresentation
    {ι : Type*} (T : V →ₗ[ℝ] W) (cue : ι → V) (next : ι → ι)
    (code : ι → W) (hT : ∀ i, T (cue i) = code (next i)) :
    TwoSlotReciprocal (reciprocalTwoSlotBlock T) ∧
      ∀ address,
        liveRead (reciprocalTwoSlotBlock T (previousClamp (cue address))) =
          code (next address) := by
  refine ⟨reciprocalTwoSlotBlock_reciprocal T, ?_⟩
  intro address
  change T (cue address) = code (next address)
  exact hT address

/-- Exchange the two slot coordinates.  Its source and target types are reversed. -/
def slotSwap : (V × W) →ₗ[ℝ] (W × V) where
  toFun x := (x.2, x.1)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

omit [FiniteDimensional ℝ V] [FiniteDimensional ℝ W] in
@[simp]
theorem slotSwap_apply (x : V × W) : slotSwap x = (x.2, x.1) :=
  rfl

/-- Exact conjugacy/intertwining: exchanging slots turns `R_T` into `R_(T†)`. -/
theorem slotSwap_reciprocalTwoSlotBlock (T : V →ₗ[ℝ] W) (x : V × W) :
    slotSwap (reciprocalTwoSlotBlock T x) =
      reciprocalTwoSlotBlock T.adjoint (slotSwap x) := by
  ext <;> simp [slotSwap, reciprocalTwoSlotBlock]

/-- The swapped coordinate system clamps the same previous value into its second coordinate. -/
def swappedPreviousClamp (v : V) : W × V := (0, v)

/-- The swapped coordinate system reads the live value from its first coordinate. -/
def swappedLiveRead (x : W × V) : W := x.1

/-- Simultaneously exchanging the stored slot coordinates and the external clamp/read ports is
pure covariance: the forward semantic read remains exactly `T v`. -/
@[simp]
theorem simultaneousSlotAndPortSwap_preserves_readout
    (T : V →ₗ[ℝ] W) (v : V) :
    swappedLiveRead
        (reciprocalTwoSlotBlock T.adjoint (swappedPreviousClamp v)) =
      T v := by
  simp [swappedLiveRead, swappedPreviousClamp, reciprocalTwoSlotBlock]

/-- The conjugacy statement and the typed-port statement agree pointwise. -/
theorem simultaneousSlotAndPortSwap_is_covariant
    (T : V →ₗ[ℝ] W) (v : V) :
    slotSwap (reciprocalTwoSlotBlock T (previousClamp v)) =
      reciprocalTwoSlotBlock T.adjoint (swappedPreviousClamp v) ∧
    swappedLiveRead
        (reciprocalTwoSlotBlock T.adjoint (swappedPreviousClamp v)) =
      liveRead (reciprocalTwoSlotBlock T (previousClamp v)) := by
  constructor
  · rw [slotSwap_reciprocalTwoSlotBlock]
    rfl
  · rw [simultaneousSlotAndPortSwap_preserves_readout,
      liveRead_reciprocalTwoSlotBlock_previousClamp]

end TwoSlotCarrier

section OneSidedControls

variable {V : Type*}
  [NormedAddCommGroup V] [InnerProductSpace ℝ V] [FiniteDimensional ℝ V]

/-- Swapping only the external clamp/read ports, while keeping the trained carrier fixed, exposes
the reverse/adjoint action. -/
theorem readOnlySlotSwap_returns_adjoint (T : V →ₗ[ℝ] V) (v : V) :
    swappedLiveRead
        (reciprocalTwoSlotBlock T (swappedPreviousClamp v)) =
      T.adjoint v := by
  change T.adjoint v = T.adjoint v
  rfl

/-- Exact destructive condition for the read-only swap: it fails precisely at any witness where
the reverse/adjoint action differs from the intended forward action. -/
theorem readOnlySlotSwap_destroys_oriented_readout
    (T : V →ₗ[ℝ] V) (v : V) (horiented : T.adjoint v ≠ T v) :
    swappedLiveRead
        (reciprocalTwoSlotBlock T (swappedPreviousClamp v)) ≠
      T v := by
  change T.adjoint v ≠ T v
  exact horiented

/-- Swapping only the stored/trained slot coordinates, while retaining the original ports, also
exposes the adjoint action. -/
theorem trainOnlySlotSwap_returns_adjoint (T : V →ₗ[ℝ] V) (v : V) :
    liveRead
        (reciprocalTwoSlotBlock T.adjoint (previousClamp v)) =
      T.adjoint v := by
  change T.adjoint v = T.adjoint v
  rfl

/-- Exact destructive condition for the train-only swap. -/
theorem trainOnlySlotSwap_destroys_oriented_readout
    (T : V →ₗ[ℝ] V) (v : V) (horiented : T.adjoint v ≠ T v) :
    liveRead
        (reciprocalTwoSlotBlock T.adjoint (previousClamp v)) ≠
      T v := by
  change T.adjoint v ≠ T v
  exact horiented

/-- The two one-sided failures are the same adjoint mismatch, while the simultaneous swap restores
the intended forward action. -/
theorem oneSidedSwap_obstruction_and_simultaneous_recovery
    (T : V →ₗ[ℝ] V) (v : V) (horiented : T.adjoint v ≠ T v) :
    swappedLiveRead
        (reciprocalTwoSlotBlock T (swappedPreviousClamp v)) ≠ T v ∧
    liveRead
        (reciprocalTwoSlotBlock T.adjoint (previousClamp v)) ≠ T v ∧
    swappedLiveRead
        (reciprocalTwoSlotBlock T.adjoint (swappedPreviousClamp v)) = T v := by
  exact ⟨readOnlySlotSwap_destroys_oriented_readout T v horiented,
    trainOnlySlotSwap_destroys_oriented_readout T v horiented,
    simultaneousSlotAndPortSwap_preserves_readout T v⟩

end OneSidedControls

section AddressedSuccessor

variable {ι V : Type*} [Fintype ι]
  [NormedAddCommGroup V] [InnerProductSpace ℝ V] [FiniteDimensional ℝ V]

/-- Turn the existing scalar successor bank into a linear previous-slot-to-live-slot map. -/
noncomputable def addressedSuccessorFunctional
    (cue : ι → V) (next : ι → ι) (label : ι → ℝ) : V →ₗ[ℝ] ℝ where
  toFun x := priorReadout (addressedSuccessorBank cue next label) x
  map_add' x y := by simp [priorReadout, inner_add_right]
  map_smul' c x := by simp [priorReadout, real_inner_smul_right]

omit [FiniteDimensional ℝ V] in
@[simp]
theorem addressedSuccessorFunctional_apply
    (cue : ι → V) (next : ι → ι) (label : ι → ℝ) (x : V) :
    addressedSuccessorFunctional cue next label x =
      priorReadout (addressedSuccessorBank cue next label) x :=
  rfl

/-- Concrete exact realization: an orthonormal addressed successor bank, placed in the reciprocal
two-slot block and queried through typed ports, returns the supplied successor label. -/
theorem reciprocalTwoSlotAddressedSuccessorRepresentation
    (cue : ι → V) (next : ι → ι) (label : ι → ℝ)
    (hcue : Orthonormal ℝ cue) :
    TwoSlotReciprocal
        (reciprocalTwoSlotBlock (addressedSuccessorFunctional cue next label)) ∧
      ∀ address,
        liveRead
            (reciprocalTwoSlotBlock (addressedSuccessorFunctional cue next label)
              (previousClamp (cue address))) =
          label (next address) := by
  refine ⟨reciprocalTwoSlotBlock_reciprocal _, ?_⟩
  intro address
  rw [liveRead_reciprocalTwoSlotBlock_previousClamp]
  exact cue_conditioned_successor_readout cue next label hcue address

/-- A noninjective successor table is exactly reverse-ambiguous at two distinct predecessor cues:
every scalar labeling gives them the same forward live-slot readout. -/
theorem noninjectiveSuccessor_has_reverseAmbiguity
    (cue : ι → V) (next : ι → ι) (hcue : Orthonormal ℝ cue)
    (hnext : ¬ Function.Injective next) :
    ∃ a b, a ≠ b ∧
      ∀ label : ι → ℝ,
        liveRead
            (reciprocalTwoSlotBlock (addressedSuccessorFunctional cue next label)
              (previousClamp (cue a))) =
          liveRead
            (reciprocalTwoSlotBlock (addressedSuccessorFunctional cue next label)
              (previousClamp (cue b))) := by
  rcases Function.not_injective_iff.mp hnext with ⟨a, b, hab, hne⟩
  refine ⟨a, b, hne, ?_⟩
  intro label
  rw [(reciprocalTwoSlotAddressedSuccessorRepresentation cue next label hcue).2 a,
    (reciprocalTwoSlotAddressedSuccessorRepresentation cue next label hcue).2 b,
    hab]

/-- The typed reciprocal carrier does not evade the exact orthogonal-address dimension ceiling. -/
theorem reciprocalTwoSlot_exactAddress_capacity_le_finrank
    (cue : ι → V) (hcue : Orthonormal ℝ cue) :
    Fintype.card ι ≤ Module.finrank ℝ V :=
  orthonormal_address_capacity_le_finrank cue hcue

end AddressedSuccessor

section EquilibriumPropagationBoundary

variable {V W : Type*}
  [NormedAddCommGroup V] [InnerProductSpace ℝ V] [FiniteDimensional ℝ V]
  [NormedAddCommGroup W] [InnerProductSpace ℝ W] [FiniteDimensional ℝ W]

/-- One-copy cross-slot coherence.  The reciprocal block's quadratic pairing contains exactly two
copies of this scalar. -/
noncomputable def twoSlotCrossCoherence (T : V →ₗ[ℝ] W) (x : V × W) : ℝ :=
  inner ℝ (T x.1) x.2

/-- The reciprocal quadratic pairing is twice the forward cross-slot coherence. -/
theorem reciprocalTwoSlotBlock_quadratic_eq_two_cross
    (T : V →ₗ[ℝ] W) (x : V × W) :
    twoSlotPairing (reciprocalTwoSlotBlock T x) x =
      2 * twoSlotCrossCoherence T x := by
  simp only [twoSlotPairing, reciprocalTwoSlotBlock_apply, twoSlotCrossCoherence]
  rw [LinearMap.adjoint_inner_left, real_inner_comm x.2]
  ring

variable {κ : Type*} [Fintype κ] [Nonempty κ]

/-- Exact finite-ensemble EP is available for a differentiable scalar parameter of this reciprocal
cross-slot coherence.  The delay/port typing and any directed current remain outside the claim. -/
theorem reciprocalTwoSlot_finiteTempEP
    (β : ℝ) (T : ℝ → V →ₗ[ℝ] W) (state : κ → V × W)
    (u' L : κ → ℝ) (K₀ : ℝ)
    (hu : ∀ i,
      HasDerivAt (fun K => twoSlotCrossCoherence (T K) (state i)) (u' i) K₀) :
    (∀ K, TwoSlotReciprocal (reciprocalTwoSlotBlock (T K))) ∧
    HasDerivAt
      (fun K => gibbsMeanOf β
        (fun i => twoSlotCrossCoherence (T K) (state i)) L)
      (-(deriv (fun lam => gibbsMeanOf β
        (fun i => twoSlotCrossCoherence (T K₀) (state i) - lam * L i) u') 0)) K₀ := by
  refine ⟨fun K => reciprocalTwoSlotBlock_reciprocal (T K), ?_⟩
  exact finiteTempEP β
    (fun K i => twoSlotCrossCoherence (T K) (state i)) u' L K₀ hu

end EquilibriumPropagationBoundary

section AntisymmetricObstruction

/-- A genuinely antisymmetric Kuramoto weight cannot supply the missing directed semantics inside
the same even-pair scalar energy: it stores zero energy and exerts zero force. -/
theorem antisymmetricSuccessorWeight_inert_in_KuramotoEnergy
    {n : ℕ} (A : Fin n → Fin n → ℝ)
    (hA : ∀ i j, A i j = -A j i) (φ : EuclideanSpace ℝ (Fin n)) :
    kuramotoEnergy A φ = 0 ∧ kuramotoGrad A φ = 0 :=
  ⟨kuramotoEnergy_antisym_eq_zero A hA φ,
    kuramotoGrad_antisym_eq_zero A hA φ⟩

end AntisymmetricObstruction

/-! ## Theorem-graph registration -/

def node_reciprocalTwoSlotSuccessorRepresentation : NodeMeta :=
  { decl := ``reciprocalTwoSlotSuccessorRepresentation
    rung := 0
    kind := .proven
    root := .scaffold
    title := "RECIPROCAL TWO-SLOT SUCCESSOR REPRESENTATION: a supplied linear successor map is read directionally through typed clamp/read ports while the carrier remains reciprocal; realization only, not learning or autonomous directionality"
    paper := "ReciprocalTwoSlotSuccessorRepresentation.lean; AddressedTransitionBank.lean" }

end Foundation.Rung0
