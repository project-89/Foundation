/-
Rung 0 (rooted in the spine; DESIGN 11.221) — THE OSCILLATOR MEDIUM CAN KEEP ITS THERMAL SHAPE WHILE A CURRENT FLOWS
THROUGH IT. THE ENERGY DOES NOT SEE A COMMON TURN. UNEQUAL FREQUENCIES BEND THE SHAPE BY THE WORK THE PULLS DO ALONG
THEM. A ROTATION APPLIED TO THE PULLS KEEPS THE SHAPE AT ANY STRENGTH. THE SETTLING MEDIUM HAS NO CIRCULATION OF ITS
OWN, AND ONE LAID ON IT LEAVES THE THERMAL LAW AS IT WAS AND SHOWS IN THE ORDER OF TWO READINGS.

WHY. `StationaryCirculation.lean` says, for any finite set of states, what a state at rest is when a current flows in
it. This file says it for the spine's own objects: the energy `energy`, its pull `phaseDrift`, the thermal density
`gibbsDensity`, the canon's phase flow `canonPhaseFlow` and the grid jump medium `jumpRates`. `SpineNoise.lean` proves
that the settling medium rests in its thermal density with no current. Its header leaves out frequencies and drives,
where in general there is no thermal law. This file takes the cases that have an exact answer, and says when the
thermal density is still kept.

THE RULE EVERYTHING HERE USES. Add any extra drift `v` to the noisy phase medium. At the thermal density the energy's
pull and the noise still cancel, so the current is `v` times the density. Its divergence is the density times a
bracket: the divergence of `v`, plus the power of `v` against the pull, over the temperature
(`extraDrift_gibbs_divergence`). The thermal shape is kept at a phase state exactly when the bracket is zero there
(`extraDrift_gibbs_divergence_eq_zero_iff`).

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `phaseDrift_sum_eq_zero`, `energy_commonShift`, `gibbsDensity_commonShift`, `gibbsDensity_turned` (THE ENERGY DOES
  NOT SEE A COMMON TURN): the pulls on all the units sum to zero, for any coupling. Shifting every phase by one angle
  leaves the energy and the thermal density as they were.
* `drivenCurrent_gibbs`, `extraDrift_gibbs_divergence`, `extraDrift_gibbs_divergence_eq_zero_iff` (THE CURRENT AND THE
  RULE): with each unit also turning at its own frequency, the current at the thermal density is the frequency times
  the density. The rule above holds for any extra drift whose components have slopes along their own phases.
* `drivenCurrent_gibbs_divergence`, `drivenCurrent_gibbs_divergence_eq_zero_iff`, `power_sub_common`, `twoUnit_power`
  (UNEQUAL FREQUENCIES BEND THE SHAPE): with constant frequencies the bracket is the power of the pulls along the
  frequencies, over the temperature. The shape is kept at a phase state exactly when that power is zero there. Only
  frequency differences do work. With two units the power is the frequency difference times the pull on the first.
* `commonTurn_gibbs_stationary`, `commonTurn_current`, `commonTurn_current_ne_zero` (A COMMON TURN KEEPS THE WHOLE
  SHAPE): one frequency for every unit keeps the thermal density at every phase state. The current is that frequency
  times the density, and it is not zero.
* `canonPhaseFlow_symm_eq`, `canonCurrent_symm_eq`, `gibbsDensity_halfCoupling`, `canonCurrent_gibbs_divergence`,
  `canon_commonTurn_stationary`, `canon_commonTurn_current` (THE CANON'S OWN FLOW): with a symmetric coupling the
  canon's phase flow is the pull of the half coupling plus the frequency plus the drive. So the same statements hold
  for the canon's flow at its own thermal density `exp (-A_H / (2 T))`, with frequency plus drive in the place of the
  frequency.
* `pullSlope_eq`, `pullSlope_of_ne`, `pullSlope_symm` (THE SLOPES OF THE PULLS ARE SYMMETRIC): the pull on `j` changes
  with the phase of `i` exactly as the pull on `i` changes with the phase of `j`. Both are slopes of one energy.
* `skew_power`, `skew_add_power`, `skew_add_eq_zero_iff` (ANY PULLS REST WHERE THEY RESTED): a table that changes sign
  when its indices are swapped does no work on any vector it is applied to. So for any vector of pulls, the pulls with
  the table's action added are all zero exactly when the pulls are all zero, however large the table. The pulls may be
  an energy's, a nudged energy's or a clamped medium's, as long as the table is applied to the whole pull.
* `rotatedPull_power`, `rotated_fall`, `rotated_rest_iff`, `rotatedPull_eq_zero_of_rest`, `twoUnit_rotatedPull` (THE
  ROTATED PULL WITHOUT NOISE): apply to the pulls a constant table that changes sign when its indices are swapped
  (`rotatedPull`). It does no work against the pull. The flow with it added rests exactly where the plain flow rests.
  The pull does the same work along that flow as along the plain one, the sum of the squared pulls. With two units it
  moves both units alike.
* `cyclicTable`, `cyclic_rotatedPull`, `cyclic_rotatedPull_sum`, `cyclic_rotatedPull_sub`, `cyclic_rotatedPull_sq`,
  `cyclic_commonTurn_iff_rest` (THREE UNITS, THE SEED): with three units and the cyclic table the rotated pulls sum to
  zero, so no part of the rotation is a common turn. The rotated pulls on two units differ by three times the pull on
  the third. The sum of their squares is three times the sum of the squared pulls. So in the plane of phase
  differences, where the pull lies, the rotated pull is the pull turned a quarter turn and stretched by the square
  root of three. It moves the three units alike only where the medium rests.
* `rotatedPull_divergence`, `rotatedPull_gibbs_stationary`, `rotatedCurrent_gibbs`, `rotatedCurrent_gibbs_stationary`,
  `rotatedCurrent_gibbs_eq_zero_iff`, `rotatedCurrent_gibbs_rest`, `rotatedCurrent_along_contours` (THE ROTATED PULL
  KEEPS THE WHOLE THERMAL SHAPE): its divergence is zero, so both terms of the bracket are zero at every phase state,
  at any strength. The medium with the rotated pull rests in the settling medium's thermal density, with the current
  `rotatedPull` times the density. That current is zero where the medium rests, and it runs along the contours of the
  density.
* `jumpRates_circulation_eq_zero`, `jumpRates_sharedActivity`, `jumpRates_lagRate_symm`,
  `jumpRates_housekeepingRate_eq_zero` (THE SETTLING MEDIUM HAS NO CIRCULATION): at the spine's thermal law every bond
  of the grid jump medium has zero circulation, and its shared traffic is its thermal traffic. Every time-ordered
  reading is the same in both orders. It pays no housekeeping heat in any state.
* `drivenJumpRates_stationary_iff`, `drivenJumpRates_relativeEntropyVelocity_nonpositive`, `drivenJumpRates_lagRate`,
  `drivenJumpRates_lagRate_sub_swap`, `drivenJumpRates_entropyProduction_ge`,
  `drivenJumpRates_entropyProduction_eq_zero_iff` (A CIRCULATION LAID ON THE SETTLING MEDIUM): lay on the grid jump
  medium a table that changes sign with the direction of the bond and is smaller on every bond than the thermal
  traffic (`drivenJumpRates`). The thermal law is at rest exactly when every row of the table sums to zero, and then
  the relative entropy to it still does not rise. A reading is the settling medium's reading plus the table's form.
  The order of two readings sees twice the table's form and nothing else. The entropy produced at the thermal law is
  at least twice the sum of the table squared over the thermal traffic, and it is zero only for the zero table.

SCOPE.
* A common turn is the trivial circulation. Its current flows along a direction the energy does not see, and a frame
  turning with the units removes it (`gibbsDensity_turned`). Only a clock outside the medium sees it.
* The rotated pull is the case that is not trivial. With two units it is a common turn (`twoUnit_rotatedPull`). With
  three units and the cyclic table it moves phase differences wherever a pull is not zero, so no turning frame removes
  it (`cyclic_commonTurn_iff_rest`). For other tables and for more units that is NUMBERS, NOT A THEOREM (DESIGN
  11.221, part I of its study folder). It is not a pairwise coupling: unit `i` is moved by the pulls on the units its
  row of the table names, and each of those pulls comes from that unit's own bonds.
* This is standard mathematics, written in the spine's objects. A drift that has no divergence and does no work
  against the gradient keeps the Gibbs density. It is the usual way to build a sampler that does not obey detailed
  balance (Hwang, Hwang-Ma and Sheu 1993, 2005; Rey-Bellet and Spiliopoulos 2015). Nothing here is a discovery. It is
  here so that the program can use it, and so that Lean checks the use.
* WITHOUT NOISE the statements are about the pull at a state: where the flow rests, and the power of the pull along
  it. By `SpineNoise.hasDerivAt_energy_update` the energy changes at minus that power along a path. The path itself
  (that the flow exists, and where it ends) is not treated.
* The thermal statements say that the current at the thermal density has no divergence at any phase state. They do not
  prove that a medium started elsewhere falls to that density. On the grid the fall is proven for any laid table whose
  rows sum to zero (`drivenJumpRates_relativeEntropyVelocity_nonpositive`, by `StationaryCirculation.lean`). In the
  continuum it is not treated; DESIGN 11.221, part J of its study folder, simulates it for the three-unit seed.
* `drivenJumpRates` lays a chosen table on the grid's traffic. It does not say which table a given drive on the
  oscillators lays. The grid form of the common turn and of the rotated pull is not written.
* NOT COVERED: a coupling that is not symmetric in the canon's flow (there the flow is not the pull of an energy), the
  motion of the amplitudes, a table that changes with the state.
* RELATIVES, NOT DUPLICATES: `SpineStuartLandau.energy_rotate_hasDerivAt` (turning one site's phase changes the energy
  at minus the pull on it); `ChiralRing.rigid_rotation` (a ring driven one way round turns rigidly);
  `SpineGauge.twistedEnergy_gauge` and `gauge_invariance` (a twist of the bonds changes the shape and is still an
  equilibrium); `EPRhythmLeak` (a directed field added to the pull moves the settled state; the rotated pull here
  turns the pull itself and does not); `NonreciprocalFlow` (a directed coupling has no potential);
  `CurrentMemorySeparation` (the reciprocal memory and the antisymmetric current as different types).
* No statement here is about the organism. Its couplings are directed and it is driven. Which of its transitions carry
  a circulation has not been measured.
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.SpineNoise
import Foundation.Rung0_Substrate.StationaryCirculation

namespace Foundation.Rung0.SpineCirculation

open Foundation.Meta
open Foundation.Rung0 Foundation.Rung0.Spine Foundation.Rung0.SpineNoise
open FiniteMarkovThermodynamics FiniteNonequilibriumFreeEnergy FiniteNoisyOscillatorThermodynamics
open scoped BigOperators

variable {n m : ℕ}

/-! ## The energy does not see a common turn -/

/-- A table that changes sign when its two indices are swapped sums to zero. -/
theorem sum_sum_eq_zero_of_antisymm (f : Fin n → Fin n → ℝ) (h : ∀ i j, f i j = -f j i) :
    ∑ i, ∑ j, f i j = 0 := by
  have hswap : ∑ i, ∑ j, f i j = -∑ i, ∑ j, f i j := by
    calc ∑ i, ∑ j, f i j = ∑ j, ∑ i, f i j := Finset.sum_comm
      _ = ∑ j, ∑ i, -f j i :=
          Finset.sum_congr rfl (fun j _ => Finset.sum_congr rfl (fun i _ => h i j))
      _ = -∑ i, ∑ j, f i j := by
          simp only [Finset.sum_neg_distrib]
  linarith

/-- THE PULLS SUM TO ZERO. The pull of one unit on another is the opposite of the pull back, so the
energy cannot turn all the phases together. Any coupling, any amplitudes, any phases. -/
theorem phaseDrift_sum_eq_zero (K : Coupling (Fin n)) (s : State n) :
    ∑ k, phaseDrift K s k = 0 := by
  unfold phaseDrift
  rw [Finset.sum_neg_distrib, neg_eq_zero]
  refine sum_sum_eq_zero_of_antisymm _ (fun k j => ?_)
  rw [show (s k).phase - (s j).phase = -((s j).phase - (s k).phase) by abel, Real.Angle.sin_neg]
  ring

/-- The energy of a phase state is the same after every phase is shifted by one angle. -/
theorem energy_commonShift (K : Coupling (Fin n)) (amp : Fin n → NNReal) (φ : Fin n → ℝ) (c : ℝ) :
    energy K (phaseState amp (fun i => φ i + c)) = energy K (phaseState amp φ) := by
  rw [energy_phaseState, energy_phaseState]
  simp only [add_sub_add_right_eq_sub]

/-- THE THERMAL DENSITY DOES NOT SEE A COMMON TURN: shifting every phase by one angle leaves it as
it was. -/
theorem gibbsDensity_commonShift (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (φ : Fin n → ℝ) (c : ℝ) :
    gibbsDensity T K amp (fun i => φ i + c) = gibbsDensity T K amp φ := by
  unfold gibbsDensity boltzmannWeight
  rw [energy_commonShift]

/-- So the thermal density carried round at a common frequency `ω₀` for a time `t` is the same
density: seen from the turning frame nothing has happened. -/
theorem gibbsDensity_turned (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (φ : Fin n → ℝ) (ω₀ t : ℝ) :
    gibbsDensity T K amp (fun i => φ i - ω₀ * t) = gibbsDensity T K amp φ := by
  have h := gibbsDensity_commonShift T K amp φ (-(ω₀ * t))
  simpa only [sub_eq_add_neg] using h


/-! ## A table that changes sign with its indices -/

/-- Such a table does no work on any vector it is applied to. -/
theorem skew_power (J : Fin n → Fin n → ℝ) (hJ : ∀ i j, J i j = -J j i) (g : Fin n → ℝ) :
    ∑ i, (∑ j, J i j * g j) * g i = 0 := by
  simp only [Finset.sum_mul]
  refine sum_sum_eq_zero_of_antisymm _ (fun i j => ?_)
  rw [hJ i j]
  ring

/-- So a vector with the table's action added does the same work against the vector as the vector
alone: the sum of its squares. -/
theorem skew_add_power (J : Fin n → Fin n → ℝ) (hJ : ∀ i j, J i j = -J j i) (g : Fin n → ℝ) :
    ∑ i, (g i + ∑ j, J i j * g j) * g i = ∑ i, g i ^ 2 := by
  simp only [add_mul, Finset.sum_add_distrib, skew_power J hJ g, add_zero]
  exact Finset.sum_congr rfl (fun i _ => by ring)

/-- ANY PULLS REST WHERE THEY RESTED. For any vector of pulls `g` (an energy's, a nudged energy's, a
clamped medium's): the pulls with the table's action added are all zero exactly when the pulls are
all zero, however large the table. -/
theorem skew_add_eq_zero_iff (J : Fin n → Fin n → ℝ) (hJ : ∀ i j, J i j = -J j i) (g : Fin n → ℝ) :
    (∀ i, g i + ∑ j, J i j * g j = 0) ↔ ∀ i, g i = 0 := by
  constructor
  · intro h
    have hsq : ∑ i, g i ^ 2 = 0 := by
      rw [← skew_add_power J hJ g]
      exact Finset.sum_eq_zero (fun i _ => by rw [h i, zero_mul])
    intro i
    have hi := (Finset.sum_eq_zero_iff_of_nonneg
      (fun i _ => sq_nonneg (g i))).mp hsq i (Finset.mem_univ i)
    exact pow_eq_zero_iff (two_ne_zero) |>.mp hi
  · intro h i
    rw [h i, zero_add]
    exact Finset.sum_eq_zero (fun j _ => by rw [h j, mul_zero])


/-! ## The current of the medium when each unit also turns at its own frequency -/

/-- The probability current of the noisy phase medium whose unit `i` also turns at its own
frequency `ω i`: the drift is the energy's pull plus the frequency, the noise has temperature `T`. -/
noncomputable def drivenCurrent (T : ℝ) (K : Coupling (Fin n)) (ω : Fin n → ℝ) (amp : Fin n → NNReal)
    (ρ : (Fin n → ℝ) → ℝ) (φ : Fin n → ℝ) (i : Fin n) : ℝ :=
  (phaseDrift K (phaseState amp φ) i + ω i) * ρ φ - T * phasePartial ρ φ i

/-- It is the settling medium's current plus the density carried at the unit's frequency. -/
theorem drivenCurrent_eq (T : ℝ) (K : Coupling (Fin n)) (ω : Fin n → ℝ) (amp : Fin n → NNReal)
    (ρ : (Fin n → ℝ) → ℝ) (φ : Fin n → ℝ) (i : Fin n) :
    drivenCurrent T K ω amp ρ φ i = probabilityCurrent T K amp ρ φ i + ω i * ρ φ := by
  unfold drivenCurrent probabilityCurrent
  ring

/-- With no frequencies it is the settling medium's current. -/
theorem drivenCurrent_zero (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (ρ : (Fin n → ℝ) → ℝ) (φ : Fin n → ℝ) (i : Fin n) :
    drivenCurrent T K 0 amp ρ φ i = probabilityCurrent T K amp ρ φ i := by
  rw [drivenCurrent_eq, Pi.zero_apply, zero_mul, add_zero]

/-- AT THE THERMAL DENSITY THE CURRENT IS THE FREQUENCY TIMES THE DENSITY. The energy's pull and the
noise cancel there, as they do in the settling medium. What is left is each unit carrying the
density round at its own frequency. -/
theorem drivenCurrent_gibbs (T : ℝ) (hT : T ≠ 0) (K : Coupling (Fin n)) (ω : Fin n → ℝ)
    (amp : Fin n → NNReal) (φ : Fin n → ℝ) (i : Fin n) :
    drivenCurrent T K ω amp (gibbsDensity T K amp) φ i = ω i * gibbsDensity T K amp φ := by
  rw [drivenCurrent_eq, probabilityCurrent_gibbs_eq_zero T hT K amp φ i, zero_add]

/-! ## When an extra drift keeps the thermal shape -/

/-- THE GENERAL RULE. Carry the thermal density along any extra drift `v`. The divergence of what is
carried is the density times: the divergence of `v`, plus the power of `v` against the energy's
pull, over the temperature. The shape is kept at a phase state exactly when that bracket is zero. -/
theorem extraDrift_gibbs_divergence (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (v : (Fin n → ℝ) → Fin n → ℝ) (dv : Fin n → ℝ) (φ : Fin n → ℝ)
    (hv : ∀ i, HasDerivAt (fun θ => v (Function.update φ i θ) i) (dv i) (φ i)) :
    ∑ i, phasePartial (fun ψ => v ψ i * gibbsDensity T K amp ψ) φ i
      = (∑ i, dv i + (∑ i, v φ i * phaseDrift K (phaseState amp φ) i) / T)
          * gibbsDensity T K amp φ := by
  rw [add_mul, Finset.sum_mul, Finset.sum_div, Finset.sum_mul, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  have h := (hv i).mul (hasDerivAt_gibbsDensity T K amp φ i)
  simp only [Function.update_eq_self] at h
  have hd : phasePartial (fun ψ => v ψ i * gibbsDensity T K amp ψ) φ i
      = dv i * gibbsDensity T K amp φ
        + v φ i * (phaseDrift K (phaseState amp φ) i / T * gibbsDensity T K amp φ) := h.deriv
  rw [hd]
  ring

/-- The thermal shape is kept at a phase state exactly when the bracket is zero there. -/
theorem extraDrift_gibbs_divergence_eq_zero_iff (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (v : (Fin n → ℝ) → Fin n → ℝ) (dv : Fin n → ℝ) (φ : Fin n → ℝ)
    (hv : ∀ i, HasDerivAt (fun θ => v (Function.update φ i θ) i) (dv i) (φ i)) :
    ∑ i, phasePartial (fun ψ => v ψ i * gibbsDensity T K amp ψ) φ i = 0
      ↔ ∑ i, dv i + (∑ i, v φ i * phaseDrift K (phaseState amp φ) i) / T = 0 := by
  rw [extraDrift_gibbs_divergence T K amp v dv φ hv]
  have hpos : 0 < gibbsDensity T K amp φ := boltzmannWeight_pos T K _
  exact ⟨fun h => (mul_eq_zero.mp h).resolve_right hpos.ne', fun h => by rw [h, zero_mul]⟩


/-! ## Each unit turning at its own frequency -/

/-- UNEQUAL FREQUENCIES BEND THE SHAPE, AND BY HOW MUCH. With each unit turning at its own constant
frequency, the divergence of the current at the thermal density is the density times the power of
the energy's pull along the frequencies, over the temperature. -/
theorem drivenCurrent_gibbs_divergence (T : ℝ) (hT : T ≠ 0) (K : Coupling (Fin n)) (ω : Fin n → ℝ)
    (amp : Fin n → NNReal) (φ : Fin n → ℝ) :
    ∑ i, phasePartial (fun ψ => drivenCurrent T K ω amp (gibbsDensity T K amp) ψ i) φ i
      = (∑ i, ω i * phaseDrift K (phaseState amp φ) i) / T * gibbsDensity T K amp φ := by
  have h := extraDrift_gibbs_divergence T K amp (fun _ => ω) (fun _ => 0) φ
    (fun i => hasDerivAt_const (φ i) (ω i))
  simp only [Finset.sum_const_zero, zero_add] at h
  rw [← h]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  congr 1
  funext ψ
  exact drivenCurrent_gibbs T hT K ω amp ψ i

/-- The shape is kept at a phase state exactly when the pull does no work along the frequencies
there. -/
theorem drivenCurrent_gibbs_divergence_eq_zero_iff (T : ℝ) (hT : T ≠ 0) (K : Coupling (Fin n))
    (ω : Fin n → ℝ) (amp : Fin n → NNReal) (φ : Fin n → ℝ) :
    ∑ i, phasePartial (fun ψ => drivenCurrent T K ω amp (gibbsDensity T K amp) ψ i) φ i = 0
      ↔ ∑ i, ω i * phaseDrift K (phaseState amp φ) i = 0 := by
  rw [drivenCurrent_gibbs_divergence T hT K ω amp φ]
  have hpos : 0 < gibbsDensity T K amp φ := boltzmannWeight_pos T K _
  constructor
  · intro h
    rcases mul_eq_zero.mp h with h1 | h1
    · exact (div_eq_zero_iff.mp h1).resolve_right hT
    · exact absurd h1 hpos.ne'
  · intro h
    rw [h, zero_div, zero_mul]

/-- ONLY FREQUENCY DIFFERENCES DO WORK. Taking one frequency off every unit leaves the power of the
pull along the frequencies as it was. -/
theorem power_sub_common (K : Coupling (Fin n)) (ω : Fin n → ℝ) (c : ℝ) (s : State n) :
    ∑ i, (ω i - c) * phaseDrift K s i = ∑ i, ω i * phaseDrift K s i := by
  simp only [sub_mul, Finset.sum_sub_distrib, ← Finset.mul_sum, phaseDrift_sum_eq_zero, mul_zero,
    sub_zero]

/-- THE SMALLEST CASE. With two units the power is the frequency difference times the pull on the
first. So unequal frequencies bend the shape wherever the two units pull on each other. -/
theorem twoUnit_power (K : Coupling (Fin 2)) (ω : Fin 2 → ℝ) (s : State 2) :
    ∑ i, ω i * phaseDrift K s i = (ω 0 - ω 1) * phaseDrift K s 0 := by
  have h := phaseDrift_sum_eq_zero K s
  rw [Fin.sum_univ_two] at h ⊢
  have h1 : phaseDrift K s 1 = -phaseDrift K s 0 := by linarith
  rw [h1]
  ring

/-! ## The common turn -/

/-- A COMMON TURN KEEPS THE WHOLE SHAPE. With every unit turning at one frequency the current at
the thermal density has no divergence: at every phase state, for every coupling, all amplitudes
and every temperature. The thermal density stays as it is with a current flowing through it. -/
theorem commonTurn_gibbs_stationary (T : ℝ) (hT : T ≠ 0) (K : Coupling (Fin n)) (ω₀ : ℝ)
    (amp : Fin n → NNReal) (φ : Fin n → ℝ) :
    ∑ i, phasePartial
      (fun ψ => drivenCurrent T K (fun _ => ω₀) amp (gibbsDensity T K amp) ψ i) φ i = 0 := by
  rw [drivenCurrent_gibbs_divergence T hT K (fun _ => ω₀) amp φ, ← Finset.mul_sum,
    phaseDrift_sum_eq_zero, mul_zero, zero_div, zero_mul]

/-- The current that flows is the density carried at the common frequency. -/
theorem commonTurn_current (T : ℝ) (hT : T ≠ 0) (K : Coupling (Fin n)) (ω₀ : ℝ)
    (amp : Fin n → NNReal) (φ : Fin n → ℝ) (i : Fin n) :
    drivenCurrent T K (fun _ => ω₀) amp (gibbsDensity T K amp) φ i = ω₀ * gibbsDensity T K amp φ :=
  drivenCurrent_gibbs T hT K (fun _ => ω₀) amp φ i

/-- It is not zero when the frequency is not: this is rest with a current, not balance. -/
theorem commonTurn_current_ne_zero (T : ℝ) (hT : T ≠ 0) (K : Coupling (Fin n)) (ω₀ : ℝ)
    (hω : ω₀ ≠ 0) (amp : Fin n → NNReal) (φ : Fin n → ℝ) (i : Fin n) :
    drivenCurrent T K (fun _ => ω₀) amp (gibbsDensity T K amp) φ i ≠ 0 := by
  rw [commonTurn_current T hT K ω₀ amp φ i]
  exact mul_ne_zero hω (boltzmannWeight_pos T K _).ne'


/-! ## The canon's own phase flow -/

/-- The canon phase flow is its coupling part plus the unit's frequency and its drive. -/
theorem canonPhaseFlow_eq_add (K : Coupling (Fin n)) (ω d : Fin n → ℝ) (s : State n) (i : Fin n) :
    canonPhaseFlow K ω d s i = canonPhaseFlow K 0 0 s i + ω i + d i := by
  unfold canonPhaseFlow
  simp only [Pi.zero_apply, zero_add, add_zero]
  ring

/-- With a symmetric coupling it is the pull of the half coupling plus the frequency and the drive.
The half is the canon's own convention (`SpineNoise.halfCoupling`). -/
theorem canonPhaseFlow_symm_eq (K : Coupling (Fin n)) (hK : ∀ i j, K i j = K j i)
    (ω d : Fin n → ℝ) (s : State n) (i : Fin n) :
    canonPhaseFlow K ω d s i = phaseDrift (halfCoupling K) s i + ω i + d i := by
  rw [canonPhaseFlow_eq_add, canonPhaseFlow_symm_eq_half_phaseDrift K hK s i,
    phaseDrift_halfCoupling]

/-- The probability current of the canon's own phase flow with noise of temperature `T`. -/
noncomputable def canonCurrent (T : ℝ) (K : Coupling (Fin n)) (ω d : Fin n → ℝ)
    (amp : Fin n → NNReal) (ρ : (Fin n → ℝ) → ℝ) (φ : Fin n → ℝ) (i : Fin n) : ℝ :=
  canonPhaseFlow K ω d (phaseState amp φ) i * ρ φ - T * phasePartial ρ φ i

/-- With a symmetric coupling it is the current of the half coupling's medium, each unit turning at
its frequency plus its drive. -/
theorem canonCurrent_symm_eq (T : ℝ) (K : Coupling (Fin n)) (hK : ∀ i j, K i j = K j i)
    (ω d : Fin n → ℝ) (amp : Fin n → NNReal) (ρ : (Fin n → ℝ) → ℝ) (φ : Fin n → ℝ) (i : Fin n) :
    canonCurrent T K ω d amp ρ φ i
      = drivenCurrent T (halfCoupling K) (fun j => ω j + d j) amp ρ φ i := by
  unfold canonCurrent drivenCurrent
  rw [canonPhaseFlow_symm_eq K hK]
  ring

/-- The canon's thermal density: the half coupling's density is `exp (-A_H / (2 T))`. -/
theorem gibbsDensity_halfCoupling (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (φ : Fin n → ℝ) :
    gibbsDensity T (halfCoupling K) amp φ
      = Real.exp (-(energy K (phaseState amp φ)) / (2 * T)) := by
  unfold gibbsDensity boltzmannWeight
  rw [energy_halfCoupling]
  congr 1
  ring

/-- The canon's own flow, symmetric coupling, any frequencies and drives: the divergence of its
current at the canon's thermal density is the density times the power of the pull along frequency
plus drive, over the temperature. -/
theorem canonCurrent_gibbs_divergence (T : ℝ) (hT : T ≠ 0) (K : Coupling (Fin n))
    (hK : ∀ i j, K i j = K j i) (ω d : Fin n → ℝ) (amp : Fin n → NNReal) (φ : Fin n → ℝ) :
    ∑ i, phasePartial
        (fun ψ => canonCurrent T K ω d amp (gibbsDensity T (halfCoupling K) amp) ψ i) φ i
      = (∑ i, (ω i + d i) * phaseDrift (halfCoupling K) (phaseState amp φ) i) / T
          * gibbsDensity T (halfCoupling K) amp φ := by
  have h := drivenCurrent_gibbs_divergence T hT (halfCoupling K) (fun j => ω j + d j) amp φ
  rw [← h]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  congr 1
  funext ψ
  exact canonCurrent_symm_eq T K hK ω d amp _ ψ i

/-- THE CANON'S FLOW WITH ONE COMMON TURN KEEPS THE CANON'S THERMAL DENSITY. Symmetric coupling,
frequency plus drive the same for every unit: the current of the canon's own flow at
`exp (-A_H / (2 T))` has no divergence, at every phase state. -/
theorem canon_commonTurn_stationary (T : ℝ) (hT : T ≠ 0) (K : Coupling (Fin n))
    (hK : ∀ i j, K i j = K j i) (ω d : Fin n → ℝ) (c : ℝ) (hc : ∀ i, ω i + d i = c)
    (amp : Fin n → NNReal) (φ : Fin n → ℝ) :
    ∑ i, phasePartial
      (fun ψ => canonCurrent T K ω d amp (gibbsDensity T (halfCoupling K) amp) ψ i) φ i = 0 := by
  rw [canonCurrent_gibbs_divergence T hT K hK ω d amp φ]
  simp only [hc, ← Finset.mul_sum, phaseDrift_sum_eq_zero, mul_zero, zero_div, zero_mul]

/-- And the current that flows is that density carried at the common frequency. -/
theorem canon_commonTurn_current (T : ℝ) (hT : T ≠ 0) (K : Coupling (Fin n))
    (hK : ∀ i j, K i j = K j i) (ω d : Fin n → ℝ) (c : ℝ) (hc : ∀ i, ω i + d i = c)
    (amp : Fin n → NNReal) (φ : Fin n → ℝ) (i : Fin n) :
    canonCurrent T K ω d amp (gibbsDensity T (halfCoupling K) amp) φ i
      = c * gibbsDensity T (halfCoupling K) amp φ := by
  rw [canonCurrent_symm_eq T K hK, drivenCurrent_gibbs T hT, hc i]


/-! ## The grid medium: no circulation of its own -/

section Grid

variable [NeZero m] (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal) (phaseValue : Fin m → ℝ)
  (attempts : SymmetricAttemptRates (Fin n → Fin m))

/-- THE SETTLING MEDIUM CARRIES NO CIRCULATION. At the spine's thermal law every bond of the jump
medium has zero circulation. -/
theorem jumpRates_circulation_eq_zero (x y : Fin n → Fin m) :
    (jumpRates T K amp phaseValue attempts).circulation (gibbsLaw T K amp phaseValue) x y = 0 :=
  ((jumpRates T K amp phaseValue attempts).detailedBalance_iff_circulation_zero
    (gibbsLaw T K amp phaseValue)).mp (jumpRates_detailedBalance T K amp phaseValue attempts) x y

/-- So the traffic the two directions of a bond share is the bond's thermal traffic. -/
theorem jumpRates_sharedActivity (x y : Fin n → Fin m) :
    (jumpRates T K amp phaseValue attempts).sharedActivity (gibbsLaw T K amp phaseValue) x y
      = (jumpRates T K amp phaseValue attempts).edgeActivity (gibbsLaw T K amp phaseValue) x y := by
  rw [(jumpRates T K amp phaseValue attempts).edgeActivity_eq_shared_add_circulation,
    jumpRates_circulation_eq_zero, add_zero]

/-- EVERY TIME-ORDERED READING OF THE SETTLING MEDIUM IS SYMMETRIC: reading `f` and then `g` gives
what reading `g` and then `f` gives. The settling medium cannot tell the order of two readings. -/
theorem jumpRates_lagRate_symm (f g : (Fin n → Fin m) → ℝ) :
    (jumpRates T K amp phaseValue attempts).lagRate (gibbsLaw T K amp phaseValue) f g
      = (jumpRates T K amp phaseValue attempts).lagRate (gibbsLaw T K amp phaseValue) g f :=
  ((jumpRates T K amp phaseValue attempts).lagRate_symm_iff_detailedBalance
    (gibbsLaw T K amp phaseValue)).mpr (jumpRates_detailedBalance T K amp phaseValue attempts) f g

/-- It pays no housekeeping heat, whatever state it is in. -/
theorem jumpRates_housekeepingRate_eq_zero (p : StrictProbabilityDistribution (Fin n → Fin m)) :
    (jumpRates T K amp phaseValue attempts).housekeepingRate p (gibbsLaw T K amp phaseValue) = 0 :=
  (jumpRates T K amp phaseValue attempts).housekeepingRate_eq_zero_of_detailedBalance p
    (gibbsLaw T K amp phaseValue) (jumpRates_detailedBalance T K amp phaseValue attempts)

end Grid


/-! ## A circulation laid on the spine's jump medium -/

section Driven

variable [NeZero m] (T : ℝ) (K : Coupling (Fin n)) (amp : Fin n → NNReal) (phaseValue : Fin m → ℝ)
  (attempts : SymmetricAttemptRates (Fin n → Fin m))
  (C : (Fin n → Fin m) → (Fin n → Fin m) → ℝ) (hanti : ∀ x y, C x y = -C y x)
  (hsmall : ∀ x y, x ≠ y → |C x y|
    < (jumpRates T K amp phaseValue attempts).edgeActivity (gibbsLaw T K amp phaseValue) x y)

/-- The spine's jump medium with a circulation `C` laid on its thermal traffic. The traffic from
`x` to `y` becomes the thermal traffic of the bond plus `C x y`. The circulation changes sign with
the direction of the bond, and on every bond it is smaller than the bond's thermal traffic. -/
noncomputable def drivenJumpRates : StrictFiniteMarkovRates (Fin n → Fin m) :=
  (jumpRates T K amp phaseValue attempts).withCirculation (gibbsLaw T K amp phaseValue) C hanti
    (fun x y hxy => by rw [jumpRates_sharedActivity]; exact hsmall x y hxy)

/-- Its traffic on a bond is the thermal traffic plus the laid circulation. -/
theorem drivenJumpRates_edgeActivity (x y : Fin n → Fin m) :
    (drivenJumpRates T K amp phaseValue attempts C hanti hsmall).edgeActivity
        (gibbsLaw T K amp phaseValue) x y
      = (jumpRates T K amp phaseValue attempts).edgeActivity (gibbsLaw T K amp phaseValue) x y
          + C x y := by
  unfold drivenJumpRates
  rw [StrictFiniteMarkovRates.withCirculation_edgeActivity, jumpRates_sharedActivity]

/-- Its circulation is the laid one. -/
theorem drivenJumpRates_circulation (x y : Fin n → Fin m) :
    (drivenJumpRates T K amp phaseValue attempts C hanti hsmall).circulation
        (gibbsLaw T K amp phaseValue) x y = C x y := by
  unfold drivenJumpRates
  exact StrictFiniteMarkovRates.withCirculation_circulation _ _ C hanti _ x y

/-- THE THERMAL LAW IS KEPT EXACTLY WHEN EVERY ROW OF THE CIRCULATION SUMS TO ZERO. The spine's
thermal law, the one the settling medium rests in, is at rest under the driven medium exactly when
what the circulation carries out of every grid state sums to zero. -/
theorem drivenJumpRates_stationary_iff :
    (drivenJumpRates T K amp phaseValue attempts C hanti hsmall).Stationary
        (gibbsLaw T K amp phaseValue) ↔ ∀ x, ∑ y, C x y = 0 := by
  unfold drivenJumpRates
  exact StrictFiniteMarkovRates.withCirculation_stationary_iff _ _ C hanti _

/-- AND THE DRIVEN MEDIUM STILL FALLS TO IT. With the rows summing to zero, the relative entropy of
any state to the thermal law does not rise, with the current flowing. -/
theorem drivenJumpRates_relativeEntropyVelocity_nonpositive (hrow : ∀ x, ∑ y, C x y = 0)
    (p : StrictProbabilityDistribution (Fin n → Fin m)) :
    (drivenJumpRates T K amp phaseValue attempts C hanti hsmall).relativeEntropyVelocity p
        (gibbsLaw T K amp phaseValue) ≤ 0 :=
  (drivenJumpRates T K amp phaseValue attempts C hanti
    hsmall).relativeEntropyVelocity_nonpositive_of_stationary p (gibbsLaw T K amp phaseValue)
    ((drivenJumpRates_stationary_iff T K amp phaseValue attempts C hanti hsmall).mpr hrow)

/-- THE READING. With the rows summing to zero, a time-ordered reading of the driven medium is the
settling medium's own reading plus the circulation's form. -/
theorem drivenJumpRates_lagRate (hrow : ∀ x, ∑ y, C x y = 0) (f g : (Fin n → Fin m) → ℝ) :
    (drivenJumpRates T K amp phaseValue attempts C hanti hsmall).lagRate
        (gibbsLaw T K amp phaseValue) f g
      = (jumpRates T K amp phaseValue attempts).lagRate (gibbsLaw T K amp phaseValue) f g
          + ∑ x, ∑ y, C x y * (f x * g y) := by
  unfold drivenJumpRates
  rw [StrictFiniteMarkovRates.withCirculation_lagRate _ _ C hanti _ hrow f g,
    ← (jumpRates T K amp phaseValue attempts).lagRate_eq_reversiblePart_of_detailedBalance
      (gibbsLaw T K amp phaseValue) (jumpRates_detailedBalance T K amp phaseValue attempts) f g]

/-- THE ORDER OF TWO READINGS SEES THE CIRCULATION AND NOTHING ELSE. Reading `f` then `g`, less
reading `g` then `f`, is twice the circulation's form. The settling medium has dropped out. -/
theorem drivenJumpRates_lagRate_sub_swap (f g : (Fin n → Fin m) → ℝ) :
    (drivenJumpRates T K amp phaseValue attempts C hanti hsmall).lagRate
        (gibbsLaw T K amp phaseValue) f g
      - (drivenJumpRates T K amp phaseValue attempts C hanti hsmall).lagRate
        (gibbsLaw T K amp phaseValue) g f
      = 2 * ∑ x, ∑ y, C x y * (f x * g y) := by
  rw [StrictFiniteMarkovRates.lagRate_sub_lagRate_swap, Finset.mul_sum]
  refine Finset.sum_congr rfl (fun x _ => ?_)
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun y _ => ?_)
  rw [StrictFiniteMarkovRates.probabilityCurrent_eq_two_mul_circulation,
    drivenJumpRates_circulation]
  ring

/-- THE PRICE. The entropy the driven medium produces at the thermal law is at least twice the sum
over bonds of the circulation squared over the bond's thermal traffic. -/
theorem drivenJumpRates_entropyProduction_ge :
    2 * ∑ x, ∑ y, C x y ^ 2
        / (jumpRates T K amp phaseValue attempts).edgeActivity (gibbsLaw T K amp phaseValue) x y
      ≤ (drivenJumpRates T K amp phaseValue attempts C hanti hsmall).entropyProduction
          (gibbsLaw T K amp phaseValue) := by
  have h := (jumpRates T K amp phaseValue attempts).withCirculation_entropyProduction_ge
    (gibbsLaw T K amp phaseValue) C hanti
    (fun x y hxy => by rw [jumpRates_sharedActivity]; exact hsmall x y hxy)
  simp_rw [jumpRates_sharedActivity] at h
  exact h

/-- It is free exactly when nothing was laid. -/
theorem drivenJumpRates_entropyProduction_eq_zero_iff :
    (drivenJumpRates T K amp phaseValue attempts C hanti hsmall).entropyProduction
        (gibbsLaw T K amp phaseValue) = 0 ↔ ∀ x y, C x y = 0 := by
  unfold drivenJumpRates
  exact StrictFiniteMarkovRates.withCirculation_entropyProduction_eq_zero_iff _ _ C hanti _

end Driven


/-! ## How the pulls change with the phases -/

/-- The pull of the energy at real phases, written out. -/
theorem phaseDrift_phaseState (K : Coupling (Fin n)) (amp : Fin n → NNReal) (ψ : Fin n → ℝ)
    (j : Fin n) :
    phaseDrift K (phaseState amp ψ) j
      = -∑ l, (Kr K j l + Kr K l j) * (amp j : ℝ) * (amp l : ℝ) * Real.sin (ψ j - ψ l) := by
  unfold phaseDrift phaseState
  simp only [← Real.Angle.coe_sub, Real.Angle.sin_coe]

/-- The slope of the pull on unit `j` along the phase of unit `i`. -/
noncomputable def pullSlope (K : Coupling (Fin n)) (amp : Fin n → NNReal) (φ : Fin n → ℝ)
    (i j : Fin n) : ℝ :=
  phasePartial (fun ψ => phaseDrift K (phaseState amp ψ) j) φ i

/-- The pull on `j` has a slope along the phase of `i`, and this is it written out. -/
theorem hasDerivAt_phaseDrift_update_explicit (K : Coupling (Fin n)) (amp : Fin n → NNReal)
    (φ : Fin n → ℝ) (i j : Fin n) :
    HasDerivAt (fun θ => phaseDrift K (phaseState amp (Function.update φ i θ)) j)
      (-∑ l, (Kr K j l + Kr K l j) * (amp j : ℝ) * (amp l : ℝ)
        * (Real.cos (φ j - φ l)
          * ((Pi.single i (1 : ℝ) : Fin n → ℝ) j - (Pi.single i (1 : ℝ) : Fin n → ℝ) l)))
      (φ i) := by
  simp_rw [phaseDrift_phaseState]
  have hu : ∀ a, HasDerivAt (fun θ => Function.update φ i θ a)
      ((Pi.single i (1 : ℝ) : Fin n → ℝ) a) (φ i) :=
    fun a => hasDerivAt_pi.1 (hasDerivAt_update φ i (φ i)) a
  have hterm : ∀ l, HasDerivAt
      (fun θ => (Kr K j l + Kr K l j) * (amp j : ℝ) * (amp l : ℝ)
        * Real.sin (Function.update φ i θ j - Function.update φ i θ l))
      ((Kr K j l + Kr K l j) * (amp j : ℝ) * (amp l : ℝ)
        * (Real.cos (φ j - φ l)
          * ((Pi.single i (1 : ℝ) : Fin n → ℝ) j - (Pi.single i (1 : ℝ) : Fin n → ℝ) l)))
      (φ i) := by
    intro l
    have h := ((hu j).fun_sub (hu l)).sin
    simp only [Function.update_eq_self] at h
    exact h.const_mul _
  exact (HasDerivAt.fun_sum (u := Finset.univ) fun l _ => hterm l).fun_neg

/-- The slope written out. -/
theorem pullSlope_eq (K : Coupling (Fin n)) (amp : Fin n → NNReal) (φ : Fin n → ℝ) (i j : Fin n) :
    pullSlope K amp φ i j
      = -∑ l, (Kr K j l + Kr K l j) * (amp j : ℝ) * (amp l : ℝ)
        * (Real.cos (φ j - φ l)
          * ((Pi.single i (1 : ℝ) : Fin n → ℝ) j - (Pi.single i (1 : ℝ) : Fin n → ℝ) l)) :=
  (hasDerivAt_phaseDrift_update_explicit K amp φ i j).deriv

/-- The pull on `j` changes at the rate of its slope when the phase of `i` is moved. -/
theorem hasDerivAt_phaseDrift_update (K : Coupling (Fin n)) (amp : Fin n → NNReal) (φ : Fin n → ℝ)
    (i j : Fin n) :
    HasDerivAt (fun θ => phaseDrift K (phaseState amp (Function.update φ i θ)) j)
      (pullSlope K amp φ i j) (φ i) := by
  rw [pullSlope_eq]
  exact hasDerivAt_phaseDrift_update_explicit K amp φ i j

/-- Between two different units the slope is the bond's strength times the cosine of the phase
difference. -/
theorem pullSlope_of_ne (K : Coupling (Fin n)) (amp : Fin n → NNReal) (φ : Fin n → ℝ)
    {i j : Fin n} (hij : i ≠ j) :
    pullSlope K amp φ i j
      = (Kr K j i + Kr K i j) * (amp j : ℝ) * (amp i : ℝ) * Real.cos (φ j - φ i) := by
  rw [pullSlope_eq]
  simp only [Pi.single_eq_of_ne hij.symm, zero_sub, mul_neg, Finset.sum_neg_distrib, neg_neg]
  rw [Fintype.sum_eq_single i (fun l hl => by simp [Pi.single_eq_of_ne hl])]
  rw [Pi.single_eq_same, mul_one]

/-- THE SLOPES ARE SYMMETRIC. The pull on `j` changes with the phase of `i` exactly as the pull on
`i` changes with the phase of `j`: both are slopes of one energy. -/
theorem pullSlope_symm (K : Coupling (Fin n)) (amp : Fin n → NNReal) (φ : Fin n → ℝ)
    (i j : Fin n) : pullSlope K amp φ i j = pullSlope K amp φ j i := by
  rcases eq_or_ne i j with rfl | hij
  · rfl
  · rw [pullSlope_of_ne K amp φ hij, pullSlope_of_ne K amp φ hij.symm,
      show φ j - φ i = -(φ i - φ j) by ring, Real.cos_neg]
    ring


/-! ## The rotated pull -/

/-- The rotated pull: a constant table `J` applied to the pulls. Unit `i` is moved by the pulls on
the other units, weighted by row `i` of `J`. -/
noncomputable def rotatedPull (J : Fin n → Fin n → ℝ) (K : Coupling (Fin n)) (s : State n)
    (i : Fin n) : ℝ :=
  ∑ j, J i j * phaseDrift K s j

/-- THE ROTATED PULL DOES NO WORK. When `J` changes sign with the order of its indices, the rotated
pull is at right angles to the pull, at every state. -/
theorem rotatedPull_power (J : Fin n → Fin n → ℝ) (hJ : ∀ i j, J i j = -J j i)
    (K : Coupling (Fin n)) (s : State n) :
    ∑ i, rotatedPull J K s i * phaseDrift K s i = 0 :=
  skew_power J hJ (phaseDrift K s)

/-- THE ENERGY FALLS AS FAST AS BEFORE. The power of the pull along the flow with the rotated pull
added is the power along the plain flow: the sum of the squared pulls. -/
theorem rotated_fall (J : Fin n → Fin n → ℝ) (hJ : ∀ i j, J i j = -J j i) (K : Coupling (Fin n))
    (s : State n) :
    ∑ i, (phaseDrift K s i + rotatedPull J K s i) * phaseDrift K s i
      = ∑ i, phaseDrift K s i ^ 2 :=
  skew_add_power J hJ (phaseDrift K s)

/-- Where the medium rests the rotated pull is zero: it turns the wandering, not the settled
state. -/
theorem rotatedPull_eq_zero_of_rest (J : Fin n → Fin n → ℝ) (K : Coupling (Fin n)) (s : State n)
    (h : ∀ j, phaseDrift K s j = 0) (i : Fin n) : rotatedPull J K s i = 0 := by
  unfold rotatedPull
  exact Finset.sum_eq_zero (fun j _ => by rw [h j, mul_zero])

/-- THE RESTING POINTS ARE THE SAME. The flow with the rotated pull added rests exactly where the
plain flow rests, however strong the rotation. -/
theorem rotated_rest_iff (J : Fin n → Fin n → ℝ) (hJ : ∀ i j, J i j = -J j i)
    (K : Coupling (Fin n)) (s : State n) :
    (∀ i, phaseDrift K s i + rotatedPull J K s i = 0) ↔ ∀ i, phaseDrift K s i = 0 :=
  skew_add_eq_zero_iff J hJ (phaseDrift K s)

/-- With two units the rotated pull moves both alike: a common turn whose speed follows the pull
between them. -/
theorem twoUnit_rotatedPull (J : Fin 2 → Fin 2 → ℝ) (hJ : ∀ i j, J i j = -J j i)
    (K : Coupling (Fin 2)) (s : State 2) : rotatedPull J K s 0 = rotatedPull J K s 1 := by
  have h := phaseDrift_sum_eq_zero K s
  have h00 : J 0 0 = 0 := by linarith [hJ 0 0]
  have h11 : J 1 1 = 0 := by linarith [hJ 1 1]
  have h10 : J 1 0 = -J 0 1 := hJ 1 0
  rw [Fin.sum_univ_two] at h
  have h1 : phaseDrift K s 1 = -phaseDrift K s 0 := by linarith
  unfold rotatedPull
  rw [Fin.sum_univ_two, Fin.sum_univ_two, h00, h11, h10, h1]
  ring


/-! ## Three units: the seed of a rotation that no turning frame removes -/

/-- The cyclic table on three units: each unit is moved by the pull on the next unit less the pull
on the one before. -/
def cyclicTable : Fin 3 → Fin 3 → ℝ :=
  ![![0, 1, -1], ![-1, 0, 1], ![1, -1, 0]]

/-- The cyclic table changes sign with the order of its indices. -/
theorem cyclicTable_antisymm (i j : Fin 3) : cyclicTable i j = -cyclicTable j i := by
  fin_cases i <;> fin_cases j <;> simp [cyclicTable]

/-- The rotated pull of the cyclic table, unit by unit. -/
theorem cyclic_rotatedPull (K : Coupling (Fin 3)) (s : State 3) :
    rotatedPull cyclicTable K s 0 = phaseDrift K s 1 - phaseDrift K s 2
      ∧ rotatedPull cyclicTable K s 1 = phaseDrift K s 2 - phaseDrift K s 0
      ∧ rotatedPull cyclicTable K s 2 = phaseDrift K s 0 - phaseDrift K s 1 := by
  unfold rotatedPull
  simp only [Fin.sum_univ_three]
  refine ⟨?_, ?_, ?_⟩ <;> simp [cyclicTable] <;> ring

/-- NO PART OF IT IS A COMMON TURN. The three rotated pulls sum to zero: the cyclic rotation moves
phase differences only. -/
theorem cyclic_rotatedPull_sum (K : Coupling (Fin 3)) (s : State 3) :
    ∑ i, rotatedPull cyclicTable K s i = 0 := by
  obtain ⟨h0, h1, h2⟩ := cyclic_rotatedPull K s
  rw [Fin.sum_univ_three, h0, h1, h2]
  ring

/-- THE ROTATED PULLS ON TWO UNITS DIFFER BY THREE TIMES THE PULL ON THE THIRD. -/
theorem cyclic_rotatedPull_sub (K : Coupling (Fin 3)) (s : State 3) :
    rotatedPull cyclicTable K s 0 - rotatedPull cyclicTable K s 1 = -3 * phaseDrift K s 2
      ∧ rotatedPull cyclicTable K s 1 - rotatedPull cyclicTable K s 2 = -3 * phaseDrift K s 0
      ∧ rotatedPull cyclicTable K s 2 - rotatedPull cyclicTable K s 0 = -3 * phaseDrift K s 1 := by
  obtain ⟨h0, h1, h2⟩ := cyclic_rotatedPull K s
  have h := phaseDrift_sum_eq_zero K s
  rw [Fin.sum_univ_three] at h
  rw [h0, h1, h2]
  refine ⟨?_, ?_, ?_⟩ <;> linarith

/-- ITS LENGTH IS THE SQUARE ROOT OF THREE TIMES THE PULL'S. The sum of the squared rotated pulls is
three times the sum of the squared pulls. With `rotatedPull_power` and `cyclic_rotatedPull_sum`: in
the plane of phase differences, where the pull lies, the rotated pull is the pull turned a quarter
turn and stretched by the square root of three. -/
theorem cyclic_rotatedPull_sq (K : Coupling (Fin 3)) (s : State 3) :
    ∑ i, rotatedPull cyclicTable K s i ^ 2 = 3 * ∑ i, phaseDrift K s i ^ 2 := by
  obtain ⟨h0, h1, h2⟩ := cyclic_rotatedPull K s
  have h := phaseDrift_sum_eq_zero K s
  rw [Fin.sum_univ_three] at h
  have h2' : phaseDrift K s 2 = -phaseDrift K s 0 - phaseDrift K s 1 := by linarith
  rw [Fin.sum_univ_three, Fin.sum_univ_three, h0, h1, h2, h2']
  ring

/-- SO NO TURNING FRAME REMOVES IT. The cyclic rotated pull moves all three units alike only where
the medium rests, and there it is zero. -/
theorem cyclic_commonTurn_iff_rest (K : Coupling (Fin 3)) (s : State 3) :
    (∀ i j, rotatedPull cyclicTable K s i = rotatedPull cyclicTable K s j)
      ↔ ∀ k, phaseDrift K s k = 0 := by
  obtain ⟨h01, h12, h20⟩ := cyclic_rotatedPull_sub K s
  constructor
  · intro h k
    have e01 := h 0 1
    have e12 := h 1 2
    have e20 := h 2 0
    fin_cases k
    · show phaseDrift K s 0 = 0
      linarith
    · show phaseDrift K s 1 = 0
      linarith
    · show phaseDrift K s 2 = 0
      linarith
  · intro h i j
    rw [rotatedPull_eq_zero_of_rest cyclicTable K s h i, rotatedPull_eq_zero_of_rest cyclicTable K s h j]


/-- The slope of the rotated pull on unit `i` along that unit's own phase. -/
theorem hasDerivAt_rotatedPull_update (J : Fin n → Fin n → ℝ) (K : Coupling (Fin n))
    (amp : Fin n → NNReal) (φ : Fin n → ℝ) (i : Fin n) :
    HasDerivAt (fun θ => rotatedPull J K (phaseState amp (Function.update φ i θ)) i)
      (∑ j, J i j * pullSlope K amp φ i j) (φ i) := by
  unfold rotatedPull
  exact HasDerivAt.fun_sum (u := Finset.univ) fun j _ =>
    (hasDerivAt_phaseDrift_update K amp φ i j).const_mul (J i j)

/-- THE ROTATED PULL NEITHER GATHERS NOR SPREADS. Its divergence is zero at every phase state: a
table that changes sign with its indices, summed against the symmetric slopes of one energy. -/
theorem rotatedPull_divergence (J : Fin n → Fin n → ℝ) (hJ : ∀ i j, J i j = -J j i)
    (K : Coupling (Fin n)) (amp : Fin n → NNReal) (φ : Fin n → ℝ) :
    ∑ i, ∑ j, J i j * pullSlope K amp φ i j = 0 := by
  refine sum_sum_eq_zero_of_antisymm _ (fun i j => ?_)
  rw [hJ i j, pullSlope_symm K amp φ i j]
  ring

/-- THE ROTATED PULL KEEPS THE WHOLE THERMAL SHAPE, AT ANY STRENGTH. Carry the thermal density along
the rotated pull: what is carried has no divergence, at every phase state, for every coupling, all
amplitudes, every temperature and every table `J` that changes sign with its indices. It does no
work against the pull and it neither gathers nor spreads, so both terms of the general rule are
zero. -/
theorem rotatedPull_gibbs_stationary (T : ℝ) (J : Fin n → Fin n → ℝ) (hJ : ∀ i j, J i j = -J j i)
    (K : Coupling (Fin n)) (amp : Fin n → NNReal) (φ : Fin n → ℝ) :
    ∑ i, phasePartial
      (fun ψ => rotatedPull J K (phaseState amp ψ) i * gibbsDensity T K amp ψ) φ i = 0 := by
  have h := extraDrift_gibbs_divergence T K amp (fun ψ i => rotatedPull J K (phaseState amp ψ) i)
    (fun i => ∑ j, J i j * pullSlope K amp φ i j) φ
    (fun i => hasDerivAt_rotatedPull_update J K amp φ i)
  rw [rotatedPull_divergence J hJ K amp φ, rotatedPull_power J hJ K (phaseState amp φ), zero_div,
    add_zero, zero_mul] at h
  exact h


/-! ## The current of the medium with the rotated pull -/

/-- The probability current of the noisy phase medium with the rotated pull added to the energy's
pull, noise of temperature `T`. -/
noncomputable def rotatedCurrent (T : ℝ) (J : Fin n → Fin n → ℝ) (K : Coupling (Fin n))
    (amp : Fin n → NNReal) (ρ : (Fin n → ℝ) → ℝ) (φ : Fin n → ℝ) (i : Fin n) : ℝ :=
  (phaseDrift K (phaseState amp φ) i + rotatedPull J K (phaseState amp φ) i) * ρ φ
    - T * phasePartial ρ φ i

/-- It is the settling medium's current plus the density carried along the rotated pull. -/
theorem rotatedCurrent_eq (T : ℝ) (J : Fin n → Fin n → ℝ) (K : Coupling (Fin n))
    (amp : Fin n → NNReal) (ρ : (Fin n → ℝ) → ℝ) (φ : Fin n → ℝ) (i : Fin n) :
    rotatedCurrent T J K amp ρ φ i
      = probabilityCurrent T K amp ρ φ i + rotatedPull J K (phaseState amp φ) i * ρ φ := by
  unfold rotatedCurrent probabilityCurrent
  ring

/-- At the thermal density the current is the density carried along the rotated pull: the energy's
pull and the noise cancel there, as they do in the settling medium. -/
theorem rotatedCurrent_gibbs (T : ℝ) (hT : T ≠ 0) (J : Fin n → Fin n → ℝ) (K : Coupling (Fin n))
    (amp : Fin n → NNReal) (φ : Fin n → ℝ) (i : Fin n) :
    rotatedCurrent T J K amp (gibbsDensity T K amp) φ i
      = rotatedPull J K (phaseState amp φ) i * gibbsDensity T K amp φ := by
  rw [rotatedCurrent_eq, probabilityCurrent_gibbs_eq_zero T hT K amp φ i, zero_add]

/-- THE MEDIUM WITH THE ROTATED PULL RESTS IN THE SETTLING MEDIUM'S THERMAL DENSITY. Its current at
that density has no divergence, at every phase state and at any strength of the rotation. -/
theorem rotatedCurrent_gibbs_stationary (T : ℝ) (hT : T ≠ 0) (J : Fin n → Fin n → ℝ)
    (hJ : ∀ i j, J i j = -J j i) (K : Coupling (Fin n)) (amp : Fin n → NNReal) (φ : Fin n → ℝ) :
    ∑ i, phasePartial (fun ψ => rotatedCurrent T J K amp (gibbsDensity T K amp) ψ i) φ i = 0 := by
  refine (Finset.sum_congr rfl (fun i _ => ?_)).trans (rotatedPull_gibbs_stationary T J hJ K amp φ)
  congr 1
  funext ψ
  exact rotatedCurrent_gibbs T hT J K amp ψ i

/-- The current is zero on a unit exactly where the rotated pull on it is zero. -/
theorem rotatedCurrent_gibbs_eq_zero_iff (T : ℝ) (hT : T ≠ 0) (J : Fin n → Fin n → ℝ)
    (K : Coupling (Fin n)) (amp : Fin n → NNReal) (φ : Fin n → ℝ) (i : Fin n) :
    rotatedCurrent T J K amp (gibbsDensity T K amp) φ i = 0
      ↔ rotatedPull J K (phaseState amp φ) i = 0 := by
  rw [rotatedCurrent_gibbs T hT J K amp φ i]
  have hpos : 0 < gibbsDensity T K amp φ := boltzmannWeight_pos T K _
  constructor
  · intro h
    rcases mul_eq_zero.mp h with h1 | h1
    · exact h1
    · exact absurd h1 hpos.ne'
  · intro h
    rw [h, zero_mul]

/-- So no current flows at a phase state where the medium rests. -/
theorem rotatedCurrent_gibbs_rest (T : ℝ) (hT : T ≠ 0) (J : Fin n → Fin n → ℝ)
    (K : Coupling (Fin n)) (amp : Fin n → NNReal) (φ : Fin n → ℝ)
    (h : ∀ j, phaseDrift K (phaseState amp φ) j = 0) (i : Fin n) :
    rotatedCurrent T J K amp (gibbsDensity T K amp) φ i = 0 :=
  (rotatedCurrent_gibbs_eq_zero_iff T hT J K amp φ i).mpr
    (rotatedPull_eq_zero_of_rest J K (phaseState amp φ) h i)

/-- THE CURRENT RUNS ALONG THE CONTOURS OF THE THERMAL DENSITY. Along the current the density does
not change: it never carries the medium toward a likelier phase state or away from one. -/
theorem rotatedCurrent_along_contours (T : ℝ) (hT : T ≠ 0) (J : Fin n → Fin n → ℝ)
    (hJ : ∀ i j, J i j = -J j i) (K : Coupling (Fin n)) (amp : Fin n → NNReal) (φ : Fin n → ℝ) :
    ∑ i, rotatedCurrent T J K amp (gibbsDensity T K amp) φ i
      * phasePartial (gibbsDensity T K amp) φ i = 0 := by
  have hp : ∀ i, phasePartial (gibbsDensity T K amp) φ i
      = phaseDrift K (phaseState amp φ) i / T * gibbsDensity T K amp φ :=
    fun i => (hasDerivAt_gibbsDensity T K amp φ i).deriv
  simp only [rotatedCurrent_gibbs T hT, hp]
  have h := rotatedPull_power J hJ K (phaseState amp φ)
  calc ∑ i, rotatedPull J K (phaseState amp φ) i * gibbsDensity T K amp φ
          * (phaseDrift K (phaseState amp φ) i / T * gibbsDensity T K amp φ)
      = (∑ i, rotatedPull J K (phaseState amp φ) i * phaseDrift K (phaseState amp φ) i)
          * (gibbsDensity T K amp φ ^ 2 / T) := by
        rw [Finset.sum_mul]
        exact Finset.sum_congr rfl (fun i _ => by ring)
    _ = 0 := by rw [h, zero_mul]


/-! ## Registered proof nodes -/

def node_phaseDrift_sum_eq_zero : NodeMeta :=
  { decl := ``phaseDrift_sum_eq_zero
    rung := 0
    kind := .proven
    root := .rooted
    title := "The pulls of the energy on all the units sum to zero, for any coupling"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_gibbsDensity_commonShift : NodeMeta :=
  { decl := ``gibbsDensity_commonShift
    rung := 0
    kind := .proven
    root := .rooted
    title := "The thermal density is unchanged when every phase is shifted by one angle"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_drivenCurrent_gibbs : NodeMeta :=
  { decl := ``drivenCurrent_gibbs
    rung := 0
    kind := .proven
    root := .rooted
    title := "With each unit turning at its own frequency the current at the thermal density is the frequency times the density"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_extraDrift_gibbs_divergence : NodeMeta :=
  { decl := ``extraDrift_gibbs_divergence
    rung := 0
    kind := .proven
    root := .rooted
    title := "Carried along any extra drift, the thermal density has divergence equal to the density times the drift's divergence plus its power against the pull over the temperature"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_extraDrift_gibbs_divergence_eq_zero_iff : NodeMeta :=
  { decl := ``extraDrift_gibbs_divergence_eq_zero_iff
    rung := 0
    kind := .proven
    root := .rooted
    title := "An extra drift keeps the thermal shape at a phase state exactly when its divergence plus its power against the pull over the temperature is zero there"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_drivenCurrent_gibbs_divergence : NodeMeta :=
  { decl := ``drivenCurrent_gibbs_divergence
    rung := 0
    kind := .proven
    root := .rooted
    title := "Unequal frequencies bend the thermal shape by the power of the pulls along the frequencies over the temperature"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_drivenCurrent_gibbs_divergence_eq_zero_iff : NodeMeta :=
  { decl := ``drivenCurrent_gibbs_divergence_eq_zero_iff
    rung := 0
    kind := .proven
    root := .rooted
    title := "Constant frequencies keep the thermal shape at a phase state exactly when the pulls do no work along them there"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_power_sub_common : NodeMeta :=
  { decl := ``power_sub_common
    rung := 0
    kind := .proven
    root := .rooted
    title := "Only frequency differences do work against the pulls"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_twoUnit_power : NodeMeta :=
  { decl := ``twoUnit_power
    rung := 0
    kind := .proven
    root := .rooted
    title := "With two units the power of the pulls along the frequencies is the frequency difference times the pull on the first"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_commonTurn_gibbs_stationary : NodeMeta :=
  { decl := ``commonTurn_gibbs_stationary
    rung := 0
    kind := .proven
    root := .rooted
    title := "One frequency for every unit keeps the thermal density at every phase state"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_commonTurn_current_ne_zero : NodeMeta :=
  { decl := ``commonTurn_current_ne_zero
    rung := 0
    kind := .proven
    root := .rooted
    title := "Under a common turn the current at the thermal density is not zero: rest with a current, not balance"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_canonPhaseFlow_symm_eq : NodeMeta :=
  { decl := ``canonPhaseFlow_symm_eq
    rung := 0
    kind := .proven
    root := .rooted
    title := "With a symmetric coupling the canon phase flow is the pull of the half coupling plus the frequency plus the drive"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_canonCurrent_gibbs_divergence : NodeMeta :=
  { decl := ``canonCurrent_gibbs_divergence
    rung := 0
    kind := .proven
    root := .rooted
    title := "The canon flow's current at its thermal density has divergence equal to the density times the power of the pull along frequency plus drive over the temperature"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_canon_commonTurn_stationary : NodeMeta :=
  { decl := ``canon_commonTurn_stationary
    rung := 0
    kind := .proven
    root := .rooted
    title := "The canon flow with frequency plus drive the same for every unit keeps the canon's thermal density"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_canon_commonTurn_current : NodeMeta :=
  { decl := ``canon_commonTurn_current
    rung := 0
    kind := .proven
    root := .rooted
    title := "Under a common turn the canon flow carries its thermal density at the common frequency"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_pullSlope_symm : NodeMeta :=
  { decl := ``pullSlope_symm
    rung := 0
    kind := .proven
    root := .rooted
    title := "The slope of the pull on one unit along the phase of another is the same with the two units swapped"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_skew_add_eq_zero_iff : NodeMeta :=
  { decl := ``skew_add_eq_zero_iff
    rung := 0
    kind := .proven
    root := .mathematics
    title := "Any pulls, with the action of a table that changes sign with its indices added to them, are all zero exactly when the pulls are all zero"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_rotatedPull_power : NodeMeta :=
  { decl := ``rotatedPull_power
    rung := 0
    kind := .proven
    root := .rooted
    title := "A table that changes sign with its indices, applied to the pulls, does no work against the pull"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_rotated_fall : NodeMeta :=
  { decl := ``rotated_fall
    rung := 0
    kind := .proven
    root := .rooted
    title := "The pull does the same work along the flow with the rotated pull as along the plain flow"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_rotated_rest_iff : NodeMeta :=
  { decl := ``rotated_rest_iff
    rung := 0
    kind := .proven
    root := .rooted
    title := "The flow with the rotated pull rests exactly where the plain flow rests"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_twoUnit_rotatedPull : NodeMeta :=
  { decl := ``twoUnit_rotatedPull
    rung := 0
    kind := .proven
    root := .rooted
    title := "With two units the rotated pull moves both units alike"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_cyclic_rotatedPull_sum : NodeMeta :=
  { decl := ``cyclic_rotatedPull_sum
    rung := 0
    kind := .proven
    root := .rooted
    title := "With three units and the cyclic table the rotated pulls sum to zero: no part of the rotation is a common turn"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_cyclic_rotatedPull_sub : NodeMeta :=
  { decl := ``cyclic_rotatedPull_sub
    rung := 0
    kind := .proven
    root := .rooted
    title := "With three units and the cyclic table the rotated pulls on two units differ by three times the pull on the third"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_cyclic_rotatedPull_sq : NodeMeta :=
  { decl := ``cyclic_rotatedPull_sq
    rung := 0
    kind := .proven
    root := .rooted
    title := "With three units and the cyclic table the squared rotated pulls sum to three times the squared pulls"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_cyclic_commonTurn_iff_rest : NodeMeta :=
  { decl := ``cyclic_commonTurn_iff_rest
    rung := 0
    kind := .proven
    root := .rooted
    title := "With three units the cyclic rotated pull moves all the units alike only where the medium rests"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_rotatedPull_divergence : NodeMeta :=
  { decl := ``rotatedPull_divergence
    rung := 0
    kind := .proven
    root := .rooted
    title := "The rotated pull has zero divergence at every phase state"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_rotatedPull_gibbs_stationary : NodeMeta :=
  { decl := ``rotatedPull_gibbs_stationary
    rung := 0
    kind := .proven
    root := .rooted
    title := "The thermal density carried along the rotated pull has no divergence, at any strength"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_rotatedCurrent_gibbs : NodeMeta :=
  { decl := ``rotatedCurrent_gibbs
    rung := 0
    kind := .proven
    root := .rooted
    title := "The current of the medium with the rotated pull, at the thermal density, is the density carried along the rotated pull"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_rotatedCurrent_gibbs_stationary : NodeMeta :=
  { decl := ``rotatedCurrent_gibbs_stationary
    rung := 0
    kind := .proven
    root := .rooted
    title := "The noisy medium with the rotated pull rests in the settling medium's thermal density"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_rotatedCurrent_gibbs_rest : NodeMeta :=
  { decl := ``rotatedCurrent_gibbs_rest
    rung := 0
    kind := .proven
    root := .rooted
    title := "No current of the rotated pull flows at a phase state where the medium rests"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_rotatedCurrent_along_contours : NodeMeta :=
  { decl := ``rotatedCurrent_along_contours
    rung := 0
    kind := .proven
    root := .rooted
    title := "The current of the rotated pull runs along the contours of the thermal density"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_jumpRates_circulation_eq_zero : NodeMeta :=
  { decl := ``jumpRates_circulation_eq_zero
    rung := 0
    kind := .proven
    root := .rooted
    title := "The spine's grid jump medium has zero circulation on every bond at its thermal law"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_jumpRates_lagRate_symm : NodeMeta :=
  { decl := ``jumpRates_lagRate_symm
    rung := 0
    kind := .proven
    root := .rooted
    title := "Every time-ordered reading of the settling grid medium is the same in both orders"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_jumpRates_housekeepingRate_eq_zero : NodeMeta :=
  { decl := ``jumpRates_housekeepingRate_eq_zero
    rung := 0
    kind := .proven
    root := .rooted
    title := "The settling grid medium pays no housekeeping heat in any state"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_drivenJumpRates_stationary_iff : NodeMeta :=
  { decl := ``drivenJumpRates_stationary_iff
    rung := 0
    kind := .proven
    root := .rooted
    title := "A circulation laid on the settling grid medium keeps the thermal law exactly when each of its rows sums to zero"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_drivenJumpRates_relativeEntropyVelocity_nonpositive : NodeMeta :=
  { decl := ``drivenJumpRates_relativeEntropyVelocity_nonpositive
    rung := 0
    kind := .proven
    root := .rooted
    title := "With a kept circulation laid on it, the grid medium's relative entropy to the thermal law does not rise"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_drivenJumpRates_lagRate : NodeMeta :=
  { decl := ``drivenJumpRates_lagRate
    rung := 0
    kind := .proven
    root := .rooted
    title := "A reading of the driven grid medium is the settling medium's reading plus the circulation's form"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_drivenJumpRates_lagRate_sub_swap : NodeMeta :=
  { decl := ``drivenJumpRates_lagRate_sub_swap
    rung := 0
    kind := .proven
    root := .rooted
    title := "The order of two readings of the driven grid medium sees twice the circulation's form and nothing else"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_drivenJumpRates_entropyProduction_ge : NodeMeta :=
  { decl := ``drivenJumpRates_entropyProduction_ge
    rung := 0
    kind := .proven
    root := .rooted
    title := "The driven grid medium produces entropy at the thermal law at least twice the sum of the circulation squared over the thermal traffic"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }

def node_drivenJumpRates_entropyProduction_eq_zero_iff : NodeMeta :=
  { decl := ``drivenJumpRates_entropyProduction_eq_zero_iff
    rung := 0
    kind := .proven
    root := .rooted
    title := "The driven grid medium produces no entropy at the thermal law exactly when no circulation was laid"
    paper := "SpineCirculation.lean; v15/DESIGN.md 11.221" }


end Foundation.Rung0.SpineCirculation

#print axioms Foundation.Rung0.SpineCirculation.phaseDrift_sum_eq_zero
#print axioms Foundation.Rung0.SpineCirculation.gibbsDensity_commonShift
#print axioms Foundation.Rung0.SpineCirculation.drivenCurrent_gibbs
#print axioms Foundation.Rung0.SpineCirculation.extraDrift_gibbs_divergence
#print axioms Foundation.Rung0.SpineCirculation.extraDrift_gibbs_divergence_eq_zero_iff
#print axioms Foundation.Rung0.SpineCirculation.drivenCurrent_gibbs_divergence
#print axioms Foundation.Rung0.SpineCirculation.drivenCurrent_gibbs_divergence_eq_zero_iff
#print axioms Foundation.Rung0.SpineCirculation.power_sub_common
#print axioms Foundation.Rung0.SpineCirculation.twoUnit_power
#print axioms Foundation.Rung0.SpineCirculation.commonTurn_gibbs_stationary
#print axioms Foundation.Rung0.SpineCirculation.commonTurn_current_ne_zero
#print axioms Foundation.Rung0.SpineCirculation.canonPhaseFlow_symm_eq
#print axioms Foundation.Rung0.SpineCirculation.canonCurrent_gibbs_divergence
#print axioms Foundation.Rung0.SpineCirculation.canon_commonTurn_stationary
#print axioms Foundation.Rung0.SpineCirculation.canon_commonTurn_current
#print axioms Foundation.Rung0.SpineCirculation.pullSlope_symm
#print axioms Foundation.Rung0.SpineCirculation.skew_add_eq_zero_iff
#print axioms Foundation.Rung0.SpineCirculation.rotatedPull_power
#print axioms Foundation.Rung0.SpineCirculation.rotated_fall
#print axioms Foundation.Rung0.SpineCirculation.rotated_rest_iff
#print axioms Foundation.Rung0.SpineCirculation.twoUnit_rotatedPull
#print axioms Foundation.Rung0.SpineCirculation.cyclic_rotatedPull_sum
#print axioms Foundation.Rung0.SpineCirculation.cyclic_rotatedPull_sub
#print axioms Foundation.Rung0.SpineCirculation.cyclic_rotatedPull_sq
#print axioms Foundation.Rung0.SpineCirculation.cyclic_commonTurn_iff_rest
#print axioms Foundation.Rung0.SpineCirculation.rotatedPull_divergence
#print axioms Foundation.Rung0.SpineCirculation.rotatedPull_gibbs_stationary
#print axioms Foundation.Rung0.SpineCirculation.rotatedCurrent_gibbs
#print axioms Foundation.Rung0.SpineCirculation.rotatedCurrent_gibbs_stationary
#print axioms Foundation.Rung0.SpineCirculation.rotatedCurrent_gibbs_rest
#print axioms Foundation.Rung0.SpineCirculation.rotatedCurrent_along_contours
#print axioms Foundation.Rung0.SpineCirculation.jumpRates_circulation_eq_zero
#print axioms Foundation.Rung0.SpineCirculation.jumpRates_lagRate_symm
#print axioms Foundation.Rung0.SpineCirculation.jumpRates_housekeepingRate_eq_zero
#print axioms Foundation.Rung0.SpineCirculation.drivenJumpRates_stationary_iff
#print axioms Foundation.Rung0.SpineCirculation.drivenJumpRates_relativeEntropyVelocity_nonpositive
#print axioms Foundation.Rung0.SpineCirculation.drivenJumpRates_lagRate
#print axioms Foundation.Rung0.SpineCirculation.drivenJumpRates_lagRate_sub_swap
#print axioms Foundation.Rung0.SpineCirculation.drivenJumpRates_entropyProduction_ge
#print axioms Foundation.Rung0.SpineCirculation.drivenJumpRates_entropyProduction_eq_zero_iff

