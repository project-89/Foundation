/-
Rung 0 — conservative topology transport for the finite Kuramoto substrate.

Growth can change the representation of one physical phase site by replacing it with a finite
family of children.  This file isolates the exact algebra available when those siblings have the
same phase and the refinement is conservative on every parent fiber:

  * child masses sum to the parent mass;
  * child-to-child couplings sum blockwise to the parent coupling;
  * prolongation copies each parent phase to all of its children;
  * restriction sums child forces over each parent fiber.

On that equal-sibling manifold, total mass and total coupling are preserved, the child Kuramoto
energy is exactly the parent energy, and the restricted child gradient is exactly the parent
gradient.  The result permits directed couplings: the gradient already contains both `K i j` and
`K j i`, and blockwise conservation transports both terms.  A two-step energy theorem records the
finite-composition law without pretending that topology change is itself a dynamical trajectory.

SCOPE CEILING.  These are static finite-sum identities.  They prove no slow-growth or adiabatic
continuation, no invariance of the equal-sibling manifold under a chosen child dynamics, no basin
survival, no learned-memory preservation, and no storage or capacity increase.  In particular,
parent criticality does not force every child gradient to vanish: only the fiber-summed child force
is conjugate to the parent force.  Any stronger claim needs additional within-fiber balance data.
This is also not `Growth.lean`'s birth of a new free site, and it does not preserve `ModeMap.lean`'s
unweighted off-diagonal fingerprint under label splitting; a mass-weighted readout needs its own
separate theorem surface.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Kuramoto

namespace Foundation.Rung0
open Foundation.Meta
open scoped BigOperators

variable {parent child middle : ℕ}

/-! ### Fiber restriction and phase prolongation -/

/-- Sum a child scalar over each parent fiber.  This is the restriction used for mass and force. -/
noncomputable def fiberAggregate (parentOf : Fin child → Fin parent)
    (x : Fin child → ℝ) : Fin parent → ℝ :=
  fun i ↦ ∑ a with parentOf a = i, x a

/-- Every child belongs to exactly one parent, so fiber aggregation preserves the total sum. -/
theorem fiberAggregate_total (parentOf : Fin child → Fin parent) (x : Fin child → ℝ) :
    (∑ i, fiberAggregate parentOf x i) = ∑ a, x a := by
  classical
  unfold fiberAggregate
  simpa using
    (Finset.sum_fiberwise (s := (Finset.univ : Finset (Fin child))) parentOf x)

/-- Copy a parent phase to every child in its fiber: the exact equal-sibling manifold. -/
noncomputable def prolongPhase (parentOf : Fin child → Fin parent)
    (φ : EuclideanSpace ℝ (Fin parent)) : EuclideanSpace ℝ (Fin child) :=
  (WithLp.equiv 2 (Fin child → ℝ)).symm (fun a ↦ φ (parentOf a))

@[simp] theorem prolongPhase_apply (parentOf : Fin child → Fin parent)
    (φ : EuclideanSpace ℝ (Fin parent)) (a : Fin child) :
    prolongPhase parentOf φ a = φ (parentOf a) := rfl

/-- Sum a child force over each parent fiber.  Unlike phase prolongation, force restriction is a
sum: sibling forces jointly make the force on the represented parent site. -/
noncomputable def restrictForce (parentOf : Fin child → Fin parent)
    (f : EuclideanSpace ℝ (Fin child)) : EuclideanSpace ℝ (Fin parent) :=
  (WithLp.equiv 2 (Fin parent → ℝ)).symm (fiberAggregate parentOf f)

@[simp] theorem restrictForce_apply (parentOf : Fin child → Fin parent)
    (f : EuclideanSpace ℝ (Fin child)) (i : Fin parent) :
    restrictForce parentOf f i = ∑ a with parentOf a = i, f a := rfl

/-! ### Conservative mass and coupling pushforward -/

/-- Push a child coupling matrix to parent blocks by summing every ordered child pair in the
corresponding pair of fibers.  Equality with a supplied parent coupling is the exact conservative
topology-refinement premise. -/
noncomputable def pushforwardCoupling (parentOf : Fin child → Fin parent)
    (childK : Fin child → Fin child → ℝ) : Fin parent → Fin parent → ℝ :=
  fun i j ↦ ∑ a with parentOf a = i, ∑ b with parentOf b = j, childK a b

/-- A useful finite pushforward identity: a blockwise-constant observable can be evaluated before
or after coupling aggregation. -/
theorem doubleSum_mul_eq_pushforward
    (parentOf : Fin child → Fin parent) (childK : Fin child → Fin child → ℝ)
    (g : Fin parent → Fin parent → ℝ) :
    (∑ a, ∑ b, childK a b * g (parentOf a) (parentOf b)) =
      ∑ i, ∑ j, pushforwardCoupling parentOf childK i j * g i j := by
  classical
  have hblock : ∀ i j,
      pushforwardCoupling parentOf childK i j * g i j =
        ∑ a with parentOf a = i, ∑ b with parentOf b = j,
          childK a b * g (parentOf a) (parentOf b) := by
    intro i j
    unfold pushforwardCoupling
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl (fun a ha ↦ ?_)
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl (fun b hb ↦ ?_)
    rw [(Finset.mem_filter.mp ha).2, (Finset.mem_filter.mp hb).2]
  simp_rw [hblock]
  symm
  calc
    (∑ i, ∑ j, ∑ a with parentOf a = i, ∑ b with parentOf b = j,
        childK a b * g (parentOf a) (parentOf b)) =
        ∑ i, ∑ a with parentOf a = i, ∑ j, ∑ b with parentOf b = j,
          childK a b * g (parentOf a) (parentOf b) := by
            refine Finset.sum_congr rfl (fun i _ ↦ ?_)
            rw [Finset.sum_comm]
    _ = ∑ i, ∑ a with parentOf a = i, ∑ b,
          childK a b * g (parentOf a) (parentOf b) := by
            refine Finset.sum_congr rfl (fun i _ ↦ ?_)
            refine Finset.sum_congr rfl (fun a _ ↦ ?_)
            exact fiberAggregate_total parentOf
              (fun b ↦ childK a b * g (parentOf a) (parentOf b))
    _ = ∑ a, ∑ b, childK a b * g (parentOf a) (parentOf b) := by
            exact fiberAggregate_total parentOf
              (fun a ↦ ∑ b, childK a b * g (parentOf a) (parentOf b))

/-- Fiberwise conservative mass splitting preserves total mass. -/
theorem totalMass_eq_of_fiber_conservative
    (parentOf : Fin child → Fin parent) (parentMass : Fin parent → ℝ)
    (childMass : Fin child → ℝ)
    (hmass : ∀ i, fiberAggregate parentOf childMass i = parentMass i) :
    (∑ a, childMass a) = ∑ i, parentMass i := by
  rw [← fiberAggregate_total parentOf childMass]
  exact Finset.sum_congr rfl (fun i _ ↦ hmass i)

/-- Blockwise conservative coupling splitting preserves the total ordered coupling weight. -/
theorem totalCoupling_eq_of_fiber_conservative
    (parentOf : Fin child → Fin parent)
    (parentK : Fin parent → Fin parent → ℝ)
    (childK : Fin child → Fin child → ℝ)
    (hK : ∀ i j, pushforwardCoupling parentOf childK i j = parentK i j) :
    (∑ a, ∑ b, childK a b) = ∑ i, ∑ j, parentK i j := by
  calc
    (∑ a, ∑ b, childK a b) =
        ∑ i, ∑ j, pushforwardCoupling parentOf childK i j := by
      simpa using doubleSum_mul_eq_pushforward parentOf childK (fun _ _ ↦ (1 : ℝ))
    _ = ∑ i, ∑ j, parentK i j := by
      refine Finset.sum_congr rfl (fun i _ ↦ ?_)
      exact Finset.sum_congr rfl (fun j _ ↦ hK i j)

/-! ### Exact Kuramoto transport on the equal-sibling manifold -/

/-- The child energy at equal sibling phases is the energy of the block-pushed coupling. -/
theorem kuramotoEnergy_prolong_pushforward
    (parentOf : Fin child → Fin parent) (childK : Fin child → Fin child → ℝ)
    (φ : EuclideanSpace ℝ (Fin parent)) :
    kuramotoEnergy childK (prolongPhase parentOf φ) =
      kuramotoEnergy (pushforwardCoupling parentOf childK) φ := by
  unfold kuramotoEnergy
  congr 1
  simpa using doubleSum_mul_eq_pushforward parentOf childK
    (fun i j ↦ Real.cos (φ i - φ j))

/-- With the conservative block equation supplied, equal-phase splitting preserves the actual
Kuramoto energy exactly. -/
theorem kuramotoEnergy_conservative_transport
    (parentOf : Fin child → Fin parent)
    (parentK : Fin parent → Fin parent → ℝ)
    (childK : Fin child → Fin child → ℝ)
    (hK : ∀ i j, pushforwardCoupling parentOf childK i j = parentK i j)
    (φ : EuclideanSpace ℝ (Fin parent)) :
    kuramotoEnergy childK (prolongPhase parentOf φ) = kuramotoEnergy parentK φ := by
  rw [kuramotoEnergy_prolong_pushforward]
  congr 1
  funext i j
  exact hK i j

/-- Coordinate form of the actual energy gradient, restated locally so the transport proof imports
only the Kuramoto substrate rather than the unrelated nonreciprocal-flow module. -/
theorem kuramotoGrad_apply_transport (K : Fin parent → Fin parent → ℝ)
    (φ : EuclideanSpace ℝ (Fin parent)) (i : Fin parent) :
    kuramotoGrad K φ i = ∑ j, (K i j + K j i) * Real.sin (φ i - φ j) := by
  classical
  simp [kuramotoGrad]
  simp_rw [mul_sub, Finset.sum_sub_distrib]
  simp only [Pi.single_apply]
  simp
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl (fun j _ ↦ ?_)
  rw [show φ j - φ i = -(φ i - φ j) by ring, Real.sin_neg]
  ring

/-- **FORCE/GRADIENT CONJUGACY.**  At an equal-sibling phase, summing the actual child Kuramoto
gradient over each parent fiber gives the actual parent gradient for the pushed coupling.  This is
an aggregate-force identity, not a claim that each child force separately vanishes or agrees. -/
theorem kuramotoGrad_restrict_prolong_pushforward
    (parentOf : Fin child → Fin parent) (childK : Fin child → Fin child → ℝ)
    (φ : EuclideanSpace ℝ (Fin parent)) :
    restrictForce parentOf (kuramotoGrad childK (prolongPhase parentOf φ)) =
      kuramotoGrad (pushforwardCoupling parentOf childK) φ := by
  classical
  ext i
  rw [restrictForce_apply, kuramotoGrad_apply_transport]
  simp_rw [kuramotoGrad_apply_transport, prolongPhase_apply]
  have hgroup : ∀ a,
      (∑ b, (childK a b + childK b a) *
          Real.sin (φ (parentOf a) - φ (parentOf b))) =
        ∑ j, ∑ b with parentOf b = j,
          (childK a b + childK b a) *
            Real.sin (φ (parentOf a) - φ (parentOf b)) := by
    intro a
    symm
    exact fiberAggregate_total parentOf (fun b ↦
      (childK a b + childK b a) * Real.sin (φ (parentOf a) - φ (parentOf b)))
  simp_rw [hgroup]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun j _ ↦ ?_)
  have hblock :
      (∑ a with parentOf a = i, ∑ b with parentOf b = j,
          (childK a b + childK b a) *
            Real.sin (φ (parentOf a) - φ (parentOf b))) =
        (pushforwardCoupling parentOf childK i j +
          pushforwardCoupling parentOf childK j i) * Real.sin (φ i - φ j) := by
    have hphase :
        (∑ a with parentOf a = i, ∑ b with parentOf b = j,
            (childK a b + childK b a) *
              Real.sin (φ (parentOf a) - φ (parentOf b))) =
          ∑ a with parentOf a = i, ∑ b with parentOf b = j,
            (childK a b + childK b a) * Real.sin (φ i - φ j) := by
      refine Finset.sum_congr rfl (fun a ha ↦ ?_)
      refine Finset.sum_congr rfl (fun b hb ↦ ?_)
      rw [(Finset.mem_filter.mp ha).2, (Finset.mem_filter.mp hb).2]
    rw [hphase]
    calc
      (∑ a with parentOf a = i, ∑ b with parentOf b = j,
          (childK a b + childK b a) * Real.sin (φ i - φ j)) =
          ∑ a with parentOf a = i,
            (∑ b with parentOf b = j, (childK a b + childK b a)) *
              Real.sin (φ i - φ j) := by
            refine Finset.sum_congr rfl (fun a _ ↦ ?_)
            rw [Finset.sum_mul]
      _ = (∑ a with parentOf a = i, ∑ b with parentOf b = j,
            (childK a b + childK b a)) * Real.sin (φ i - φ j) := by
            rw [Finset.sum_mul]
      _ = (pushforwardCoupling parentOf childK i j +
            pushforwardCoupling parentOf childK j i) * Real.sin (φ i - φ j) := by
        congr 1
        have hcoeff :
            (∑ a with parentOf a = i, ∑ b with parentOf b = j,
                (childK a b + childK b a)) =
              (∑ a with parentOf a = i, ∑ b with parentOf b = j, childK a b) +
                ∑ a with parentOf a = i, ∑ b with parentOf b = j, childK b a := by
          calc
            (∑ a with parentOf a = i, ∑ b with parentOf b = j,
                (childK a b + childK b a)) =
                ∑ a with parentOf a = i,
                  ((∑ b with parentOf b = j, childK a b) +
                    ∑ b with parentOf b = j, childK b a) := by
                      refine Finset.sum_congr rfl (fun a _ ↦ ?_)
                      rw [Finset.sum_add_distrib]
            _ = (∑ a with parentOf a = i, ∑ b with parentOf b = j, childK a b) +
                  ∑ a with parentOf a = i, ∑ b with parentOf b = j, childK b a := by
                    rw [Finset.sum_add_distrib]
        rw [hcoeff]
        unfold pushforwardCoupling
        congr 1
        rw [Finset.sum_comm]
  rw [hblock]

/-- Conservative block equations turn the pushforward conjugacy into the supplied parent system. -/
theorem kuramotoGrad_conservative_transport
    (parentOf : Fin child → Fin parent)
    (parentK : Fin parent → Fin parent → ℝ)
    (childK : Fin child → Fin child → ℝ)
    (hK : ∀ i j, pushforwardCoupling parentOf childK i j = parentK i j)
    (φ : EuclideanSpace ℝ (Fin parent)) :
    restrictForce parentOf (kuramotoGrad childK (prolongPhase parentOf φ)) =
      kuramotoGrad parentK φ := by
  rw [kuramotoGrad_restrict_prolong_pushforward]
  congr 1
  funext i j
  exact hK i j

/-- One honest criticality direction: child criticality implies parent criticality after conservative
restriction.  The converse is intentionally absent because fiber-summed zero need not mean that
every sibling force is zero. -/
theorem parent_critical_of_child_critical
    (parentOf : Fin child → Fin parent)
    (parentK : Fin parent → Fin parent → ℝ)
    (childK : Fin child → Fin child → ℝ)
    (hK : ∀ i j, pushforwardCoupling parentOf childK i j = parentK i j)
    (φ : EuclideanSpace ℝ (Fin parent))
    (hcritical : kuramotoGrad childK (prolongPhase parentOf φ) = 0) :
    kuramotoGrad parentK φ = 0 := by
  rw [← kuramotoGrad_conservative_transport parentOf parentK childK hK φ,
    hcritical]
  ext i
  unfold restrictForce fiberAggregate
  simp

/-! ### Small finite-composition witness -/

/-- Equal-phase prolongation composes definitionally through two finite refinement maps. -/
theorem prolongPhase_comp (middleOf : Fin middle → Fin parent)
    (childOf : Fin child → Fin middle) (φ : EuclideanSpace ℝ (Fin parent)) :
    prolongPhase (fun a ↦ middleOf (childOf a)) φ =
      prolongPhase childOf (prolongPhase middleOf φ) := by
  ext a
  rfl

/-- Two conservative equal-phase refinement steps preserve energy by ordinary transitivity.  This
is the promised small finite-composition law; it is still static algebra, not adiabatic growth. -/
theorem kuramotoEnergy_two_step_transport
    (middleOf : Fin middle → Fin parent) (childOf : Fin child → Fin middle)
    (parentK : Fin parent → Fin parent → ℝ)
    (middleK : Fin middle → Fin middle → ℝ)
    (childK : Fin child → Fin child → ℝ)
    (hMiddle : ∀ i j, pushforwardCoupling middleOf middleK i j = parentK i j)
    (hChild : ∀ i j, pushforwardCoupling childOf childK i j = middleK i j)
    (φ : EuclideanSpace ℝ (Fin parent)) :
    kuramotoEnergy childK (prolongPhase childOf (prolongPhase middleOf φ)) =
      kuramotoEnergy parentK φ := by
  rw [kuramotoEnergy_conservative_transport childOf middleK childK hChild,
    kuramotoEnergy_conservative_transport middleOf parentK middleK hMiddle]

/-! ### Rung-0 node records -/

def node_totalMass_eq_of_fiber_conservative : NodeMeta :=
  { decl := ``totalMass_eq_of_fiber_conservative, rung := 0, kind := .proven, root := .unrooted,
    title := "Conservative sibling split preserves total mass: exact parent-fiber child sums imply exact global mass equality",
    paper := "Nursery topology-transport kernel; static finite-sum identity only" }

def node_totalCoupling_eq_of_fiber_conservative : NodeMeta :=
  { decl := ``totalCoupling_eq_of_fiber_conservative, rung := 0, kind := .proven, root := .unrooted,
    title := "Conservative sibling split preserves total ordered coupling: exact child block sums reproduce the parent coupling",
    paper := "Nursery topology-transport kernel; directed finite couplings allowed" }

def node_kuramotoEnergy_conservative_transport : NodeMeta :=
  { decl := ``kuramotoEnergy_conservative_transport, rung := 0, kind := .proven, root := .rooted,
    title := "Equal-phase conservative sibling refinement preserves the actual finite Kuramoto energy exactly",
    paper := "Kuramoto.lean energy + finite block-pushforward algebra; no topology dynamics" }

def node_kuramotoGrad_conservative_transport : NodeMeta :=
  { decl := ``kuramotoGrad_conservative_transport, rung := 0, kind := .proven, root := .rooted,
    title := "Equal-sibling force conjugacy: fiber-summed child Kuramoto gradient equals the parent gradient under exact block conservation",
    paper := "Kuramoto.lean gradient; aggregate force only, not childwise stationarity or manifold invariance" }

def node_parent_critical_of_child_critical : NodeMeta :=
  { decl := ``parent_critical_of_child_critical, rung := 0, kind := .proven, root := .rooted,
    title := "One-way criticality transport: a critical equal-sibling child state induces a critical conservative parent state",
    paper := "Converse intentionally absent: zero summed sibling force does not imply every child force vanishes" }

def node_kuramotoEnergy_two_step_transport : NodeMeta :=
  { decl := ``kuramotoEnergy_two_step_transport, rung := 0, kind := .proven, root := .rooted,
    title := "Two conservative equal-phase topology refinements compose for exact Kuramoto-energy preservation",
    paper := "Static two-step composition only; no slow-growth, basin, memory, or capacity claim" }

end Foundation.Rung0
