/-
Rung 0 — mass-weighted mode-map representation invariance.

The unweighted `plmFingerprint` in `ModeMap.lean` averages over distinct cluster labels.
That is appropriate when the cluster partition itself is fixed, but it changes if one
physical cluster is represented by two identical child labels.  The representation below
instead treats the cluster data as a finite weighted phase measure.  Its `k`-th harmonic
moment is the mass-weighted sum over every ordered pair, including the diagonal:

  sum_(i,j) m_i m_j exp(I * k * (phi_i - phi_j)).

The diagonal is load-bearing.  When a parent is split into equal-phase children whose
masses sum to the parent mass, the new child-child terms exactly reconstruct the old
parent-parent term.  Normalizing by total mass squared therefore gives a fingerprint that
is exactly invariant under:

  * a common phase shift (gauge invariance),
  * simultaneous relabeling of masses and phases, and
  * any finite conservative refinement/coarsening map (split/merge invariance), provided
    every child's phase is exactly its parent's phase and each fiber's masses sum exactly.

This is representation algebra only.  It proves no dynamical convergence, basin,
storage, addressability, recall, or capacity statement.  It also does not say that merging
children with unequal phases preserves anything.
-/
import Mathlib

namespace Foundation.Rung0
open scoped BigOperators

variable {cluster parent child : Type*}

/-- Total mass of a finite cluster representation. -/
noncomputable def modeTotalMass [Fintype cluster] (mass : cluster → ℝ) : ℝ :=
  ∑ i, mass i

/-- The forward mass-weighted phase harmonic.  This auxiliary linear form makes the exact
split/merge proof a finite pushforward identity. -/
noncomputable def massWeightedPhasor [Fintype cluster]
    (k : ℕ) (mass phase : cluster → ℝ) : ℂ :=
  ∑ i, (mass i : ℂ) * Complex.exp (Complex.I * (k * phase i))

/-- The reverse mass-weighted phase harmonic. -/
noncomputable def massWeightedReversePhasor [Fintype cluster]
    (k : ℕ) (mass phase : cluster → ℝ) : ℂ :=
  ∑ i, (mass i : ℂ) * Complex.exp (Complex.I * (k * (-phase i)))

/-- The mass-weighted all-pairs harmonic moment.  All ordered pairs are present, including
the diagonal; deleting the diagonal would destroy conservative split/merge invariance. -/
noncomputable def massWeightedHarmonicMoment [Fintype cluster]
    (k : ℕ) (mass phase : cluster → ℝ) : ℂ :=
  ∑ i, ∑ j,
    ((mass i * mass j : ℝ) : ℂ) *
      Complex.exp (Complex.I * (k * (phase i - phase j)))

/-- Total-mass-normalized all-pairs fingerprint.  The inverse convention makes this total
even when total mass is zero; physical uses normally assume nonnegative masses and positive
total mass, but none of the representation identities below needs that assumption. -/
noncomputable def massWeightedFingerprint [Fintype cluster]
    (k : ℕ) (mass phase : cluster → ℝ) : ℂ :=
  ((((modeTotalMass mass) ^ 2 : ℝ) : ℂ)⁻¹) *
    massWeightedHarmonicMoment k mass phase

/-- The all-pairs moment factors into forward and reverse mass-weighted harmonics. -/
theorem massWeightedHarmonicMoment_eq_phasor_mul_reverse [Fintype cluster]
    (k : ℕ) (mass phase : cluster → ℝ) :
    massWeightedHarmonicMoment k mass phase =
      massWeightedPhasor k mass phase * massWeightedReversePhasor k mass phase := by
  classical
  unfold massWeightedHarmonicMoment massWeightedPhasor massWeightedReversePhasor
  symm
  rw [Finset.sum_mul]
  refine Finset.sum_congr rfl fun i _ ↦ ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ ↦ ?_
  have hexp :
      Complex.exp (Complex.I * (k * phase i)) *
          Complex.exp (Complex.I * (k * (-phase j))) =
        Complex.exp (Complex.I * (k * (phase i - phase j))) := by
    rw [← Complex.exp_add]
    congr 1
    push_cast
    ring
  calc
    (mass i : ℂ) * Complex.exp (Complex.I * (k * phase i)) *
          ((mass j : ℂ) * Complex.exp (Complex.I * (k * (-phase j)))) =
        (mass i : ℂ) * (mass j : ℂ) *
          (Complex.exp (Complex.I * (k * phase i)) *
            Complex.exp (Complex.I * (k * (-phase j)))) := by ring
    _ = ((mass i * mass j : ℝ) : ℂ) *
          Complex.exp (Complex.I * (k * (phase i - phase j))) := by
      rw [hexp]
      push_cast
      rfl

/-- A common phase shift cancels in every ordered pair. -/
theorem massWeightedHarmonicMoment_phase_shift [Fintype cluster]
    (k : ℕ) (mass phase : cluster → ℝ) (c : ℝ) :
    massWeightedHarmonicMoment k mass (fun i ↦ phase i + c) =
      massWeightedHarmonicMoment k mass phase := by
  classical
  unfold massWeightedHarmonicMoment
  refine Finset.sum_congr rfl fun i _ ↦ ?_
  refine Finset.sum_congr rfl fun j _ ↦ ?_
  congr 1
  push_cast
  ring

/-- The normalized fingerprint is gauge invariant. -/
theorem massWeightedFingerprint_phase_shift [Fintype cluster]
    (k : ℕ) (mass phase : cluster → ℝ) (c : ℝ) :
    massWeightedFingerprint k mass (fun i ↦ phase i + c) =
      massWeightedFingerprint k mass phase := by
  unfold massWeightedFingerprint
  rw [massWeightedHarmonicMoment_phase_shift]

/-- Simultaneously relabeling mass and phase leaves the all-pairs moment unchanged. -/
theorem massWeightedHarmonicMoment_perm [Fintype cluster]
    (k : ℕ) (mass phase : cluster → ℝ) (σ : Equiv.Perm cluster) :
    massWeightedHarmonicMoment k (mass ∘ σ) (phase ∘ σ) =
      massWeightedHarmonicMoment k mass phase := by
  classical
  unfold massWeightedHarmonicMoment
  refine Finset.sum_equiv σ (fun i ↦ ?_) (fun i _ ↦ ?_)
  · simp
  · refine Finset.sum_equiv σ (fun j ↦ ?_) (fun j _ ↦ ?_)
    · simp
    · simp [Function.comp]

/-- Simultaneous relabeling leaves total mass unchanged. -/
theorem modeTotalMass_perm [Fintype cluster]
    (mass : cluster → ℝ) (σ : Equiv.Perm cluster) :
    modeTotalMass (mass ∘ σ) = modeTotalMass mass := by
  classical
  unfold modeTotalMass
  refine Finset.sum_equiv σ (fun i ↦ ?_) (fun i _ ↦ ?_)
  · simp
  · simp [Function.comp]

/-- The normalized fingerprint is invariant under simultaneous relabeling. -/
theorem massWeightedFingerprint_perm [Fintype cluster]
    (k : ℕ) (mass phase : cluster → ℝ) (σ : Equiv.Perm cluster) :
    massWeightedFingerprint k (mass ∘ σ) (phase ∘ σ) =
      massWeightedFingerprint k mass phase := by
  unfold massWeightedFingerprint
  rw [modeTotalMass_perm, massWeightedHarmonicMoment_perm]

/-- A conservative finite refinement preserves total mass.  The fiber equation is the exact
split/merge premise: all child masses assigned to one parent sum to that parent's mass. -/
theorem modeTotalMass_conservative_refinement
    [Fintype parent] [Fintype child] [DecidableEq parent]
    (parentOf : child → parent) (parentMass : parent → ℝ) (childMass : child → ℝ)
    (hmass : ∀ i, ∑ j with parentOf j = i, childMass j = parentMass i) :
    modeTotalMass childMass = modeTotalMass parentMass := by
  classical
  unfold modeTotalMass
  calc
    (∑ j, childMass j) = ∑ i, ∑ j with parentOf j = i, childMass j := by
      symm
      simpa using
        (Finset.sum_fiberwise (s := (Finset.univ : Finset child)) parentOf childMass)
    _ = ∑ i, parentMass i := by
      exact Finset.sum_congr rfl fun i _ ↦ hmass i

/-- A forward weighted harmonic is unchanged by a conservative equal-phase refinement. -/
theorem massWeightedPhasor_conservative_refinement
    [Fintype parent] [Fintype child] [DecidableEq parent]
    (k : ℕ) (parentOf : child → parent)
    (parentMass : parent → ℝ) (childMass : child → ℝ)
    (parentPhase : parent → ℝ) (childPhase : child → ℝ)
    (hmass : ∀ i, ∑ j with parentOf j = i, childMass j = parentMass i)
    (hphase : ∀ j, childPhase j = parentPhase (parentOf j)) :
    massWeightedPhasor k childMass childPhase =
      massWeightedPhasor k parentMass parentPhase := by
  classical
  unfold massWeightedPhasor
  simp_rw [hphase]
  calc
    (∑ j, (childMass j : ℂ) *
        Complex.exp (Complex.I * (k * parentPhase (parentOf j)))) =
        ∑ i, ∑ j with parentOf j = i,
          (childMass j : ℂ) *
            Complex.exp (Complex.I * (k * parentPhase (parentOf j))) := by
      symm
      simpa using (Finset.sum_fiberwise
        (s := (Finset.univ : Finset child)) parentOf
        (fun j ↦ (childMass j : ℂ) *
          Complex.exp (Complex.I * (k * parentPhase (parentOf j)))))
    _ = ∑ i, (parentMass i : ℂ) *
        Complex.exp (Complex.I * (k * parentPhase i)) := by
      refine Finset.sum_congr rfl fun i _ ↦ ?_
      have hmassC :
          (∑ j with parentOf j = i, (childMass j : ℂ)) = (parentMass i : ℂ) := by
        exact_mod_cast hmass i
      calc
        (∑ j with parentOf j = i,
            (childMass j : ℂ) *
              Complex.exp (Complex.I * (k * parentPhase (parentOf j)))) =
            ∑ j with parentOf j = i,
              (childMass j : ℂ) *
                Complex.exp (Complex.I * (k * parentPhase i)) := by
              refine Finset.sum_congr rfl fun j hj ↦ ?_
              rw [(Finset.mem_filter.mp hj).2]
        _ = (∑ j with parentOf j = i, (childMass j : ℂ)) *
              Complex.exp (Complex.I * (k * parentPhase i)) := by
              rw [Finset.sum_mul]
        _ = (parentMass i : ℂ) *
              Complex.exp (Complex.I * (k * parentPhase i)) := by
              rw [hmassC]

/-- The reverse weighted harmonic obeys the same conservative pushforward law. -/
theorem massWeightedReversePhasor_conservative_refinement
    [Fintype parent] [Fintype child] [DecidableEq parent]
    (k : ℕ) (parentOf : child → parent)
    (parentMass : parent → ℝ) (childMass : child → ℝ)
    (parentPhase : parent → ℝ) (childPhase : child → ℝ)
    (hmass : ∀ i, ∑ j with parentOf j = i, childMass j = parentMass i)
    (hphase : ∀ j, childPhase j = parentPhase (parentOf j)) :
    massWeightedReversePhasor k childMass childPhase =
      massWeightedReversePhasor k parentMass parentPhase := by
  classical
  unfold massWeightedReversePhasor
  simp_rw [hphase]
  calc
    (∑ j, (childMass j : ℂ) *
        Complex.exp (Complex.I * (k * (-parentPhase (parentOf j))))) =
        ∑ i, ∑ j with parentOf j = i,
          (childMass j : ℂ) *
            Complex.exp (Complex.I * (k * (-parentPhase (parentOf j)))) := by
      symm
      simpa using (Finset.sum_fiberwise
        (s := (Finset.univ : Finset child)) parentOf
        (fun j ↦ (childMass j : ℂ) *
          Complex.exp (Complex.I * (k * (-parentPhase (parentOf j))))))
    _ = ∑ i, (parentMass i : ℂ) *
        Complex.exp (Complex.I * (k * (-parentPhase i))) := by
      refine Finset.sum_congr rfl fun i _ ↦ ?_
      have hmassC :
          (∑ j with parentOf j = i, (childMass j : ℂ)) = (parentMass i : ℂ) := by
        exact_mod_cast hmass i
      calc
        (∑ j with parentOf j = i,
            (childMass j : ℂ) *
              Complex.exp (Complex.I * (k * (-parentPhase (parentOf j))))) =
            ∑ j with parentOf j = i,
              (childMass j : ℂ) *
                Complex.exp (Complex.I * (k * (-parentPhase i))) := by
              refine Finset.sum_congr rfl fun j hj ↦ ?_
              rw [(Finset.mem_filter.mp hj).2]
        _ = (∑ j with parentOf j = i, (childMass j : ℂ)) *
              Complex.exp (Complex.I * (k * (-parentPhase i))) := by
              rw [Finset.sum_mul]
        _ = (parentMass i : ℂ) *
              Complex.exp (Complex.I * (k * (-parentPhase i))) := by
              rw [hmassC]

/-- Exact all-pairs moment invariance under any conservative equal-phase split/merge map. -/
theorem massWeightedHarmonicMoment_conservative_refinement
    [Fintype parent] [Fintype child] [DecidableEq parent]
    (k : ℕ) (parentOf : child → parent)
    (parentMass : parent → ℝ) (childMass : child → ℝ)
    (parentPhase : parent → ℝ) (childPhase : child → ℝ)
    (hmass : ∀ i, ∑ j with parentOf j = i, childMass j = parentMass i)
    (hphase : ∀ j, childPhase j = parentPhase (parentOf j)) :
    massWeightedHarmonicMoment k childMass childPhase =
      massWeightedHarmonicMoment k parentMass parentPhase := by
  rw [massWeightedHarmonicMoment_eq_phasor_mul_reverse,
    massWeightedHarmonicMoment_eq_phasor_mul_reverse,
    massWeightedPhasor_conservative_refinement
      k parentOf parentMass childMass parentPhase childPhase hmass hphase,
    massWeightedReversePhasor_conservative_refinement
      k parentOf parentMass childMass parentPhase childPhase hmass hphase]

/-- Exact normalized-fingerprint invariance under conservative equal-phase split/merge. -/
theorem massWeightedFingerprint_conservative_refinement
    [Fintype parent] [Fintype child] [DecidableEq parent]
    (k : ℕ) (parentOf : child → parent)
    (parentMass : parent → ℝ) (childMass : child → ℝ)
    (parentPhase : parent → ℝ) (childPhase : child → ℝ)
    (hmass : ∀ i, ∑ j with parentOf j = i, childMass j = parentMass i)
    (hphase : ∀ j, childPhase j = parentPhase (parentOf j)) :
    massWeightedFingerprint k childMass childPhase =
      massWeightedFingerprint k parentMass parentPhase := by
  unfold massWeightedFingerprint
  rw [modeTotalMass_conservative_refinement parentOf parentMass childMass hmass,
    massWeightedHarmonicMoment_conservative_refinement
      k parentOf parentMass childMass parentPhase childPhase hmass hphase]

end Foundation.Rung0
