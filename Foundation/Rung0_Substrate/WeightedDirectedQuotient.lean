/-
Rung 0 — finite mass-weighted quotients for the actual directed phase field.

`NonreciprocalFlow.directPhaseComponent` uses an effective row coefficient

  F_a(theta) = sum_b K_ab sin(theta_b - theta_a).

Consequently the mass-weighted flux from a child block I to a block J is
`sum_(a in I,b in J) m_a K_ab`.  Dividing this extensive flux by the mass of I
gives the effective parent row coefficient.  This is deliberately distinct from
`KuramotoTopologyTransport.pushforwardCoupling`, whose unweighted block sum is
the correct quotient for the Kuramoto energy and its aggregate gradient.

The locked-slice theorem below is an aggregate statement.  Equality of every
child velocity with its parent velocity needs the separately named directed
row-lumpability premise.  No symmetry is assumed.  Inverse-at-zero makes the
definitions total; physical mean-velocity uses require positive cluster mass.
-/
import Mathlib
import Foundation.Rung0_Substrate.KuramotoTopologyTransport
import Foundation.Rung0_Substrate.MassWeightedModeMap
import Foundation.Rung0_Substrate.NonreciprocalFlow

namespace Foundation.Rung0
open Foundation.Meta
open scoped BigOperators

variable {child parent middle : ℕ}

/-- A finite directed oscillator snapshot.  Positivity is kept as an explicit
hypothesis of theorems that interpret division by mass. -/
structure WeightedDirectedOscillator (n : ℕ) where
  mass : Fin n → ℝ
  phase : EuclideanSpace ℝ (Fin n)
  coupling : Fin n → Fin n → ℝ

/-- Mass of a quotient node: the sum of all child masses in its fiber. -/
noncomputable def clusterMass (parentOf : Fin child → Fin parent)
    (mass : Fin child → ℝ) : Fin parent → ℝ :=
  fiberAggregate parentOf mass

/-- Unweighted block sum.  This is the existing Kuramoto energy/force quotient,
not the mass-normalized directed-phase coefficient. -/
noncomputable abbrev unweightedBlockCoupling
    (parentOf : Fin child → Fin parent)
    (K : Fin child → Fin child → ℝ) : Fin parent → Fin parent → ℝ :=
  pushforwardCoupling parentOf K

/-- Extensive directed flux coefficient.  The source mass is load-bearing. -/
noncomputable def extensiveDirectedCoupling
    (parentOf : Fin child → Fin parent) (mass : Fin child → ℝ)
    (K : Fin child → Fin child → ℝ) : Fin parent → Fin parent → ℝ :=
  fun i j ↦ ∑ a with parentOf a = i, ∑ b with parentOf b = j, mass a * K a b

/-- Effective directed parent coefficient, normalized by source-cluster mass.
At zero mass Lean's inverse convention returns zero; physical uses assume the
cluster mass is positive. -/
noncomputable def normalizedDirectedCoupling
    (parentOf : Fin child → Fin parent) (mass : Fin child → ℝ)
    (K : Fin child → Fin child → ℝ) : Fin parent → Fin parent → ℝ :=
  fun i j ↦ (clusterMass parentOf mass i)⁻¹ *
    extensiveDirectedCoupling parentOf mass K i j

theorem clusterMass_eq_sum (parentOf : Fin child → Fin parent)
    (mass : Fin child → ℝ) (i : Fin parent) :
    clusterMass parentOf mass i = ∑ a with parentOf a = i, mass a := rfl

/-- Every child lies in one fiber, hence quotienting preserves total mass even
without positivity assumptions. -/
theorem clusterMass_total (parentOf : Fin child → Fin parent)
    (mass : Fin child → ℝ) :
    ∑ i, clusterMass parentOf mass i = ∑ a, mass a :=
  fiberAggregate_total parentOf mass

/-- Positive child masses and nonempty fibers give positive quotient masses. -/
theorem clusterMass_pos (parentOf : Fin child → Fin parent)
    (mass : Fin child → ℝ) (hmass : ∀ a, 0 < mass a)
    (hsurj : Function.Surjective parentOf) (i : Fin parent) :
    0 < clusterMass parentOf mass i := by
  unfold clusterMass fiberAggregate
  apply Finset.sum_pos
  · intro a _
    exact hmass a
  · obtain ⟨a, ha⟩ := hsurj i
    exact ⟨a, Finset.mem_filter.mpr ⟨Finset.mem_univ a, ha⟩⟩

/-- Unnormalized mass-weighted resultant phasor of one cluster.  This remains
well-defined at exact cancellation, where a real-valued argument would not. -/
noncomputable def clusterPhasor (parentOf : Fin child → Fin parent)
    (mass phase : Fin child → ℝ) (i : Fin parent) : ℂ :=
  ∑ a with parentOf a = i,
    (mass a : ℂ) * Complex.exp (Complex.I * phase a)

/-- On a perfectly locked fiber, the cluster phasor is exactly parent mass
times the unit phasor. -/
theorem clusterPhasor_locked (parentOf : Fin child → Fin parent)
    (mass : Fin child → ℝ) (phi : Fin parent → ℝ) (i : Fin parent) :
    clusterPhasor parentOf mass (fun a ↦ phi (parentOf a)) i =
      (clusterMass parentOf mass i : ℂ) *
        Complex.exp (Complex.I * phi i) := by
  classical
  unfold clusterPhasor clusterMass fiberAggregate
  have hphase :
      (∑ a with parentOf a = i,
          (mass a : ℂ) * Complex.exp (Complex.I * phi (parentOf a))) =
        ∑ a with parentOf a = i,
          (mass a : ℂ) * Complex.exp (Complex.I * phi i) := by
    refine Finset.sum_congr rfl (fun a ha ↦ ?_)
    rw [(Finset.mem_filter.mp ha).2]
  rw [hphase]
  calc
    (∑ a with parentOf a = i,
        (mass a : ℂ) * Complex.exp (Complex.I * phi i)) =
      (∑ a with parentOf a = i, (mass a : ℂ)) *
        Complex.exp (Complex.I * phi i) := by rw [Finset.sum_mul]
    _ = ((∑ a with parentOf a = i, mass a : ℝ) : ℂ) *
        Complex.exp (Complex.I * phi i) := by push_cast; rfl

/-- Positive masses and a nonempty locked fiber make the resultant norm exactly
the positive cluster mass.  Hence perfect locking cannot suffer phasor
cancellation. -/
theorem norm_clusterPhasor_locked_of_positive
    (parentOf : Fin child → Fin parent) (mass : Fin child → ℝ)
    (phi : Fin parent → ℝ) (hmass : ∀ a, 0 < mass a)
    (hsurj : Function.Surjective parentOf) (i : Fin parent) :
    ‖clusterPhasor parentOf mass (fun a ↦ phi (parentOf a)) i‖ =
      clusterMass parentOf mass i := by
  rw [clusterPhasor_locked, norm_mul, Complex.norm_real,
    Complex.norm_exp_I_mul_ofReal, mul_one, Real.norm_eq_abs,
    abs_of_pos (clusterMass_pos parentOf mass hmass hsurj i)]

/-- The locked positive-mass cluster phasor is nonzero.  The phasor itself is
the public carrier; a global real-valued argument is intentionally not chosen
because any such choice has a branch cut. -/
theorem clusterPhasor_locked_ne_zero_of_positive
    (parentOf : Fin child → Fin parent) (mass : Fin child → ℝ)
    (phi : Fin parent → ℝ) (hmass : ∀ a, 0 < mass a)
    (hsurj : Function.Surjective parentOf) (i : Fin parent) :
    clusterPhasor parentOf mass (fun a ↦ phi (parentOf a)) i ≠ 0 := by
  intro hzero
  have hnorm := norm_clusterPhasor_locked_of_positive
    parentOf mass phi hmass hsurj i
  rw [hzero, norm_zero] at hnorm
  have hpos := clusterMass_pos parentOf mass hmass hsurj i
  linarith

/-- Common phase rotation acts equivariantly on the unnormalized cluster
phasor.  No discontinuous real-valued argument is chosen. -/
theorem clusterPhasor_phase_shift (parentOf : Fin child → Fin parent)
    (mass phase : Fin child → ℝ) (c : ℝ) (i : Fin parent) :
    clusterPhasor parentOf mass (fun a ↦ phase a + c) i =
      clusterPhasor parentOf mass phase i *
        Complex.exp (Complex.I * c) := by
  classical
  unfold clusterPhasor
  rw [Finset.sum_mul]
  refine Finset.sum_congr rfl (fun a _ ↦ ?_)
  simp only
  rw [show Complex.I * ((phase a + c : ℝ) : ℂ) =
      Complex.I * (phase a : ℂ) + Complex.I * (c : ℂ) by push_cast; ring,
    Complex.exp_add]
  ring

theorem normalizedDirectedCoupling_eq_inv_mul
    (parentOf : Fin child → Fin parent) (mass : Fin child → ℝ)
    (K : Fin child → Fin child → ℝ) (i j : Fin parent) :
    normalizedDirectedCoupling parentOf mass K i j =
      (clusterMass parentOf mass i)⁻¹ *
        extensiveDirectedCoupling parentOf mass K i j := rfl

/-- With nonzero source mass, normalization and extensification are inverse. -/
theorem clusterMass_mul_normalizedDirectedCoupling
    (parentOf : Fin child → Fin parent) (mass : Fin child → ℝ)
    (K : Fin child → Fin child → ℝ) (i j : Fin parent)
    (hi : clusterMass parentOf mass i ≠ 0) :
    clusterMass parentOf mass i * normalizedDirectedCoupling parentOf mass K i j =
      extensiveDirectedCoupling parentOf mass K i j := by
  unfold normalizedDirectedCoupling
  rw [← mul_assoc, mul_inv_cancel₀ hi, one_mul]

/-- The extensive directed coefficient is exactly the sum of all microscopic
mass-weighted ordered bonds. -/
theorem extensiveDirectedCoupling_total
    (parentOf : Fin child → Fin parent) (mass : Fin child → ℝ)
    (K : Fin child → Fin child → ℝ) :
    (∑ i, ∑ j, extensiveDirectedCoupling parentOf mass K i j) =
      ∑ a, ∑ b, mass a * K a b := by
  change (∑ i, ∑ j,
      pushforwardCoupling parentOf (fun a b ↦ mass a * K a b) i j) = _
  exact (totalCoupling_eq_of_fiber_conservative parentOf
      (pushforwardCoupling parentOf (fun a b ↦ mass a * K a b))
      (fun a b ↦ mass a * K a b) (fun _ _ ↦ rfl)).symm

theorem extensiveDirectedCoupling_eq_pushforward
    (parentOf : Fin child → Fin parent) (mass : Fin child → ℝ)
    (K : Fin child → Fin child → ℝ) :
    extensiveDirectedCoupling parentOf mass K =
      pushforwardCoupling parentOf (fun a b ↦ mass a * K a b) := rfl

/-- Relabeling children does not change cluster mass. -/
theorem clusterMass_perm (parentOf : Fin child → Fin parent)
    (mass : Fin child → ℝ) (σ : Equiv.Perm (Fin child)) :
    clusterMass (parentOf ∘ σ) (mass ∘ σ) = clusterMass parentOf mass := by
  classical
  funext i
  unfold clusterMass fiberAggregate
  refine Finset.sum_equiv σ (fun a ↦ ?_) (fun a _ ↦ ?_)
  · simp
  · simp [Function.comp]

/-- Relabeling microscopic nodes in both indices leaves the extensive quotient
unchanged.  Thus the construction is independent of enumeration order. -/
theorem extensiveDirectedCoupling_perm
    (parentOf : Fin child → Fin parent) (mass : Fin child → ℝ)
    (K : Fin child → Fin child → ℝ) (σ : Equiv.Perm (Fin child)) :
    extensiveDirectedCoupling (parentOf ∘ σ) (mass ∘ σ)
        (fun a b ↦ K (σ a) (σ b)) =
      extensiveDirectedCoupling parentOf mass K := by
  classical
  funext i j
  unfold extensiveDirectedCoupling
  refine Finset.sum_equiv σ (fun a ↦ ?_) (fun a _ ↦ ?_)
  · simp
  · refine Finset.sum_equiv σ (fun b ↦ ?_) (fun b _ ↦ ?_)
    · simp
    · simp [Function.comp]

/-! ### Exact locked aggregation -/

/-- Mass-weighted aggregate of the actual directed child field in one fiber. -/
noncomputable def massWeightedAggregateComponent
    (parentOf : Fin child → Fin parent) (mass : Fin child → ℝ)
    (K : Fin child → Fin child → ℝ)
    (theta : EuclideanSpace ℝ (Fin child)) (i : Fin parent) : ℝ :=
  (clusterMass parentOf mass i)⁻¹ *
    ∑ a with parentOf a = i, mass a * directPhaseComponent K a theta

/-- On the perfectly locked slice, each directed block flux is exactly the
extensive quotient coefficient times the parent phase interaction. -/
theorem locked_directed_block_flux
    (parentOf : Fin child → Fin parent) (mass : Fin child → ℝ)
    (K : Fin child → Fin child → ℝ)
    (phi : EuclideanSpace ℝ (Fin parent)) (i j : Fin parent) :
    (∑ a with parentOf a = i, ∑ b with parentOf b = j,
        mass a * K a b *
          Real.sin ((prolongPhase parentOf phi) b - (prolongPhase parentOf phi) a)) =
      extensiveDirectedCoupling parentOf mass K i j *
        Real.sin (phi j - phi i) := by
  classical
  simp_rw [prolongPhase_apply]
  have hphase :
      (∑ a with parentOf a = i, ∑ b with parentOf b = j,
          mass a * K a b * Real.sin (phi (parentOf b) - phi (parentOf a))) =
        ∑ a with parentOf a = i, ∑ b with parentOf b = j,
          mass a * K a b * Real.sin (phi j - phi i) := by
    refine Finset.sum_congr rfl (fun a ha ↦ ?_)
    refine Finset.sum_congr rfl (fun b hb ↦ ?_)
    rw [(Finset.mem_filter.mp ha).2, (Finset.mem_filter.mp hb).2]
  rw [hphase]
  unfold extensiveDirectedCoupling
  rw [Finset.sum_mul]
  refine Finset.sum_congr rfl (fun a _ ↦ ?_)
  rw [Finset.sum_mul]

/-- Exact aggregate closure for the actual directed NPD/Kuramoto phase field.
This is mass-weighted parent motion, not equality of individual child motions. -/
theorem massWeightedAggregateComponent_locked
    (parentOf : Fin child → Fin parent) (mass : Fin child → ℝ)
    (K : Fin child → Fin child → ℝ)
    (phi : EuclideanSpace ℝ (Fin parent)) (i : Fin parent) :
    massWeightedAggregateComponent parentOf mass K (prolongPhase parentOf phi) i =
      directPhaseComponent (normalizedDirectedCoupling parentOf mass K) i phi := by
  classical
  have hgroup :
      (∑ a with parentOf a = i,
          mass a * ∑ b, K a b *
            Real.sin ((prolongPhase parentOf phi) b - (prolongPhase parentOf phi) a)) =
        ∑ j, ∑ a with parentOf a = i, ∑ b with parentOf b = j,
          mass a * K a b *
            Real.sin ((prolongPhase parentOf phi) b - (prolongPhase parentOf phi) a) := by
    calc
      (∑ a with parentOf a = i,
          mass a * ∑ b, K a b *
            Real.sin ((prolongPhase parentOf phi) b -
              (prolongPhase parentOf phi) a)) =
        ∑ a with parentOf a = i, ∑ b,
          mass a * K a b *
            Real.sin ((prolongPhase parentOf phi) b -
              (prolongPhase parentOf phi) a) := by
          refine Finset.sum_congr rfl (fun a _ ↦ ?_)
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl (fun b _ ↦ ?_)
          ring
      _ = ∑ a with parentOf a = i, ∑ j, ∑ b with parentOf b = j,
          mass a * K a b *
            Real.sin ((prolongPhase parentOf phi) b -
              (prolongPhase parentOf phi) a) := by
          refine Finset.sum_congr rfl (fun a _ ↦ ?_)
          exact (fiberAggregate_total parentOf (fun b ↦
            mass a * K a b * Real.sin ((prolongPhase parentOf phi) b -
              (prolongPhase parentOf phi) a))).symm
      _ = ∑ j, ∑ a with parentOf a = i, ∑ b with parentOf b = j,
          mass a * K a b *
            Real.sin ((prolongPhase parentOf phi) b -
              (prolongPhase parentOf phi) a) := by
          rw [Finset.sum_comm]
  unfold massWeightedAggregateComponent
  simp_rw [directPhaseComponent]
  rw [hgroup]
  simp_rw [locked_directed_block_flux parentOf mass K phi i]
  unfold normalizedDirectedCoupling
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun j _ ↦ ?_)
  ring

/-- Exact conservation of every mass-weighted harmonic on the locked slice,
reusing the conservative split/merge theorem from `MassWeightedModeMap`. -/
theorem massWeightedPhasor_cluster_merge
    (k : ℕ) (parentOf : Fin child → Fin parent)
    (mass : Fin child → ℝ) (phi : Fin parent → ℝ) :
    massWeightedPhasor k mass (fun a ↦ phi (parentOf a)) =
      massWeightedPhasor k (clusterMass parentOf mass) phi := by
  apply massWeightedPhasor_conservative_refinement
  · intro i
    rfl
  · intro a
    rfl

/-- Exact conservation of the normalized all-pairs fingerprint on the locked
slice.  Total-mass-zero behavior is inherited from `MassWeightedModeMap`. -/
theorem massWeightedFingerprint_cluster_merge
    (k : ℕ) (parentOf : Fin child → Fin parent)
    (mass : Fin child → ℝ) (phi : Fin parent → ℝ) :
    massWeightedFingerprint k mass (fun a ↦ phi (parentOf a)) =
      massWeightedFingerprint k (clusterMass parentOf mass) phi := by
  apply massWeightedFingerprint_conservative_refinement
  · intro i
    rfl
  · intro a
    rfl

/-! ### Autonomous reduction needs directed row lumpability -/

/-- Every child in a cluster receives the same total coefficient from each
source cluster as the normalized quotient row.  This is the directed equitable
partition condition; locking alone does not imply it. -/
def DirectedRowLumpable (parentOf : Fin child → Fin parent)
    (mass : Fin child → ℝ) (K : Fin child → Fin child → ℝ) : Prop :=
  ∀ (a : Fin child) (j : Fin parent),
    (∑ b with parentOf b = j, K a b) =
      normalizedDirectedCoupling parentOf mass K (parentOf a) j

/-- Under row lumpability, every locked child has exactly its parent's directed
velocity.  This is the additional invariant-subspace theorem absent from mere
aggregate closure. -/
theorem directPhaseComponent_locked_of_lumpable
    (parentOf : Fin child → Fin parent) (mass : Fin child → ℝ)
    (K : Fin child → Fin child → ℝ)
    (phi : EuclideanSpace ℝ (Fin parent))
    (hlump : DirectedRowLumpable parentOf mass K) (a : Fin child) :
    directPhaseComponent K a (prolongPhase parentOf phi) =
      directPhaseComponent (normalizedDirectedCoupling parentOf mass K)
        (parentOf a) phi := by
  classical
  unfold directPhaseComponent
  simp_rw [prolongPhase_apply]
  have hgroup :
      (∑ b, K a b * Real.sin (phi (parentOf b) - phi (parentOf a))) =
        ∑ j, ∑ b with parentOf b = j,
          K a b * Real.sin (phi (parentOf b) - phi (parentOf a)) := by
    exact (fiberAggregate_total parentOf (fun b ↦
      K a b * Real.sin (phi (parentOf b) - phi (parentOf a)))).symm
  rw [hgroup]
  refine Finset.sum_congr rfl (fun j _ ↦ ?_)
  have hphase :
      (∑ b with parentOf b = j,
          K a b * Real.sin (phi (parentOf b) - phi (parentOf a))) =
        (∑ b with parentOf b = j, K a b) *
          Real.sin (phi j - phi (parentOf a)) := by
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl (fun b hb ↦ ?_)
    rw [(Finset.mem_filter.mp hb).2]
  rw [hphase, hlump]

/-! ### Recursive composition of finite quotients -/

/-- Fiber aggregation itself is functorial.  This explicit reindexing lemma is
the finite engine behind both mass and coupling composition. -/
theorem fiberAggregate_comp
    (middleOf : Fin middle → Fin parent) (childOf : Fin child → Fin middle)
    (x : Fin child → ℝ) :
    fiberAggregate middleOf (fiberAggregate childOf x) =
      fiberAggregate (fun a ↦ middleOf (childOf a)) x := by
  classical
  funext i
  unfold fiberAggregate
  calc
    (∑ m with middleOf m = i, ∑ a with childOf a = m, x a) =
        ∑ m, if middleOf m = i then
          (∑ a with childOf a = m, x a) else 0 := by
      simp [Finset.sum_filter]
    _ =
        ∑ m, ∑ a with childOf a = m,
          if middleOf (childOf a) = i then x a else 0 := by
      refine Finset.sum_congr rfl (fun m _ ↦ ?_)
      by_cases hm : middleOf m = i
      · rw [if_pos hm]
        refine Finset.sum_congr rfl (fun a ha ↦ ?_)
        rw [(Finset.mem_filter.mp ha).2, hm, if_pos rfl]
      · rw [if_neg hm]
        symm
        apply Finset.sum_eq_zero
        intro a ha
        rw [(Finset.mem_filter.mp ha).2, if_neg hm]
    _ = ∑ a, if middleOf (childOf a) = i then x a else 0 :=
      fiberAggregate_total childOf
        (fun a ↦ if middleOf (childOf a) = i then x a else 0)
    _ = ∑ a with middleOf (childOf a) = i, x a := by
      simp [Finset.sum_filter]

/-- Fiber masses compose under nested cluster maps. -/
theorem clusterMass_comp
    (middleOf : Fin middle → Fin parent) (childOf : Fin child → Fin middle)
    (mass : Fin child → ℝ) :
    clusterMass middleOf (clusterMass childOf mass) =
      clusterMass (fun a ↦ middleOf (childOf a)) mass := by
  exact fiberAggregate_comp middleOf childOf mass

/-- Plain ordered block sums compose exactly. -/
theorem pushforwardCoupling_comp
    (middleOf : Fin middle → Fin parent) (childOf : Fin child → Fin middle)
    (K : Fin child → Fin child → ℝ) :
    pushforwardCoupling middleOf (pushforwardCoupling childOf K) =
      pushforwardCoupling (fun a ↦ middleOf (childOf a)) K := by
  classical
  funext i j
  unfold pushforwardCoupling
  calc
    (∑ m with middleOf m = i, ∑ n with middleOf n = j,
        ∑ a with childOf a = m, ∑ b with childOf b = n, K a b) =
      ∑ m with middleOf m = i, ∑ a with childOf a = m,
        ∑ n with middleOf n = j, ∑ b with childOf b = n, K a b := by
          refine Finset.sum_congr rfl (fun m _ ↦ ?_)
          rw [Finset.sum_comm]
    _ = ∑ m with middleOf m = i, ∑ a with childOf a = m,
        ∑ b with middleOf (childOf b) = j, K a b := by
          refine Finset.sum_congr rfl (fun m _ ↦ ?_)
          refine Finset.sum_congr rfl (fun a _ ↦ ?_)
          change fiberAggregate middleOf (fiberAggregate childOf (K a)) j = _
          rw [fiberAggregate_comp]
          rfl
    _ = ∑ a with middleOf (childOf a) = i,
        ∑ b with middleOf (childOf b) = j, K a b := by
          change fiberAggregate middleOf
              (fiberAggregate childOf
                (fun a ↦ ∑ b with middleOf (childOf b) = j, K a b)) i = _
          rw [fiberAggregate_comp]
          rfl

/-- Extensive mass-weighted directed fluxes compose exactly when they are kept
in extensive form between levels.  Renormalization is a separate operation. -/
theorem extensiveDirectedCoupling_comp
    (middleOf : Fin middle → Fin parent) (childOf : Fin child → Fin middle)
    (mass : Fin child → ℝ) (K : Fin child → Fin child → ℝ) :
    pushforwardCoupling middleOf
        (extensiveDirectedCoupling childOf mass K) =
      extensiveDirectedCoupling (fun a ↦ middleOf (childOf a)) mass K := by
  rw [extensiveDirectedCoupling_eq_pushforward,
    extensiveDirectedCoupling_eq_pushforward, pushforwardCoupling_comp]

/-- If every intermediate source cluster has nonzero mass, converting the
first quotient back from normalized coefficients reconstructs its extensive
flux exactly.  The premise is necessary: signed cancellation can produce a
zero-mass block with nonzero extensive flux, which inverse-at-zero discards. -/
theorem extensiveDirectedCoupling_of_normalized
    (middleOf : Fin middle → Fin parent) (childOf : Fin child → Fin middle)
    (mass : Fin child → ℝ) (K : Fin child → Fin child → ℝ)
    (hmiddle : ∀ m, clusterMass childOf mass m ≠ 0) :
    extensiveDirectedCoupling middleOf (clusterMass childOf mass)
        (normalizedDirectedCoupling childOf mass K) =
      pushforwardCoupling middleOf
        (extensiveDirectedCoupling childOf mass K) := by
  classical
  funext i j
  unfold extensiveDirectedCoupling
  refine Finset.sum_congr rfl (fun m _ ↦ ?_)
  refine Finset.sum_congr rfl (fun n _ ↦ ?_)
  exact clusterMass_mul_normalizedDirectedCoupling
    childOf mass K m n (hmiddle m)

/-- The effective directed coupling used by the phase field composes through
two quotient levels when intermediate source masses are nonzero. -/
theorem normalizedDirectedCoupling_comp
    (middleOf : Fin middle → Fin parent) (childOf : Fin child → Fin middle)
    (mass : Fin child → ℝ) (K : Fin child → Fin child → ℝ)
    (hmiddle : ∀ m, clusterMass childOf mass m ≠ 0) :
    normalizedDirectedCoupling middleOf (clusterMass childOf mass)
        (normalizedDirectedCoupling childOf mass K) =
      normalizedDirectedCoupling (fun a ↦ middleOf (childOf a)) mass K := by
  funext i j
  change (clusterMass middleOf (clusterMass childOf mass) i)⁻¹ *
      extensiveDirectedCoupling middleOf (clusterMass childOf mass)
        (normalizedDirectedCoupling childOf mass K) i j =
    (clusterMass (fun a ↦ middleOf (childOf a)) mass i)⁻¹ *
      extensiveDirectedCoupling (fun a ↦ middleOf (childOf a)) mass K i j
  rw [clusterMass_comp,
    extensiveDirectedCoupling_of_normalized middleOf childOf mass K hmiddle,
    extensiveDirectedCoupling_comp]

/-- Positive child masses and nonempty intermediate fibers discharge the
nonzero-mass premise of normalized quotient composition. -/
theorem normalizedDirectedCoupling_comp_of_positive
    (middleOf : Fin middle → Fin parent) (childOf : Fin child → Fin middle)
    (mass : Fin child → ℝ) (K : Fin child → Fin child → ℝ)
    (hmass : ∀ a, 0 < mass a) (hsurj : Function.Surjective childOf) :
    normalizedDirectedCoupling middleOf (clusterMass childOf mass)
        (normalizedDirectedCoupling childOf mass K) =
      normalizedDirectedCoupling (fun a ↦ middleOf (childOf a)) mass K :=
  normalizedDirectedCoupling_comp middleOf childOf mass K
    (fun m ↦ ne_of_gt (clusterMass_pos childOf mass hmass hsurj m))

/-- Equal-phase embeddings commute through two hierarchy levels. -/
theorem lockedEmbedding_comp
    (middleOf : Fin middle → Fin parent) (childOf : Fin child → Fin middle)
    (phi : EuclideanSpace ℝ (Fin parent)) :
    prolongPhase (fun a ↦ middleOf (childOf a)) phi =
      prolongPhase childOf (prolongPhase middleOf phi) :=
  prolongPhase_comp middleOf childOf phi

/-! ### Formal registry nodes -/

def node_massWeightedAggregateComponent_locked : NodeMeta :=
  { decl := ``massWeightedAggregateComponent_locked, rung := 0, kind := .proven, root := .unrooted,
    title := "NPD-Fold exact locked aggregation: the mass-weighted aggregate of the actual directed phase field equals the mass-normalized quotient field; directed, zero-mass-totalized, and not a childwise invariance claim",
    paper := "RSCH-2f74eb67bf4fd7bd9b42; NPD-Fold geometric coarsening layer B" }

def node_directPhaseComponent_locked_of_lumpable : NodeMeta :=
  { decl := ``directPhaseComponent_locked_of_lumpable, rung := 0, kind := .proven, root := .unrooted,
    title := "NPD-Fold autonomous locked reduction: every child velocity equals its quotient velocity under explicit directed row lumpability; locking alone is insufficient",
    paper := "RSCH-2f74eb67bf4fd7bd9b42; NPD-Fold geometric coarsening layer B" }

def node_pushforwardCoupling_comp : NodeMeta :=
  { decl := ``pushforwardCoupling_comp, rung := 0, kind := .proven, root := .unrooted,
    title := "Nested finite directed quotients compose exactly: two ordered block-sum pushforwards equal one pushforward by the composed cluster map",
    paper := "RSCH-2f74eb67bf4fd7bd9b42; NPD-Fold geometric coarsening layer D" }

def node_normalizedDirectedCoupling_comp : NodeMeta :=
  { decl := ``normalizedDirectedCoupling_comp, rung := 0, kind := .proven, root := .unrooted,
    title := "Nested mass-normalized directed quotients compose exactly when every intermediate source cluster has nonzero mass; the hypothesis excludes signed zero-mass cancellation that would erase extensive flux",
    paper := "RSCH-2f74eb67bf4fd7bd9b42; NPD-Fold geometric coarsening layer D" }

end Foundation.Rung0
