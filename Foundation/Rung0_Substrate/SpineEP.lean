/-
Rung 0 (substrate) — EQUILIBRIUM PROPAGATION ON THE SPINE: the finite-temperature EP identity for the Gibbs measure
of spine A_H on a finite phase grid.

`FiniteTempEP.finiteTempEP` proves the EP identity for ANY finite ensemble whose utility depends differentiably on a
parameter: the parameter-gradient of a thermal average equals minus the nudge-response of the free ensemble. Here
the ensemble is the spine's own. The states are configurations of n oscillators on a grid of m phases (unit
amplitudes), the utility is the spine coherence −κ·H(K₀) for a coupling pattern K₀ scaled by strength κ, and the
identity holds for it with no further assumption. This roots the program's EP learning law (claim
LM-EP-LOCAL-LEARNING) in the primitives, on a finite grid.

WHAT IS PROVEN (kernel-checked; Mathlib + Spine + FiniteTempEP):
* `energy_smul`: scaling the coupling by c ≥ 0 scales the spine energy by c (A_H is linear in K).
* `gridUtility_eq_neg_energy`: the grid utility at strength κ ≥ 0 IS minus the spine energy of the scaled coupling.
* `ep_on_spine_grid`: the finite-temperature EP identity for the spine Gibbs ensemble on the grid.

SCOPE (do not round up):
- A finite phase GRID (m angles per oscillator), not the continuous torus. The organism's settles are continuous
  Langevin, not exact Gibbs averages (the six estimator error budgets of `LangevinEstimatorRefinement` remain
  receipts).
- One scalar coupling-strength parameter along a fixed pattern K₀; unit amplitudes.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.FiniteTempEP

namespace Foundation.Rung0.SpineEP

open Foundation.Rung0 Foundation.Rung0.Spine

variable {n m : ℕ}

/-- A configuration on the phase grid: oscillator i at angle 2π·g(i)/m, unit amplitude. -/
noncomputable def gridState (g : Fin n → Fin m) : State n :=
  fun i => ⟨((2 * Real.pi * ((g i : ℕ) : ℝ) / m : ℝ) : Real.Angle), 1⟩

/-- Spine coherence on the grid at coupling strength κ along the pattern K₀: `u κ g = −κ·H(K₀)(g)`. -/
noncomputable def gridUtility (K0 : Coupling (Fin n)) (κ : ℝ) (g : Fin n → Fin m) : ℝ :=
  -(κ * energy K0 (gridState g))

/-- A_H is linear in the coupling. -/
theorem energy_smul (c : NNReal) (K : Coupling (Fin n)) (s : State n) :
    energy (fun i j => c * K i j) s = (c : ℝ) * energy K s := by
  unfold energy Kr
  rw [mul_neg, Finset.mul_sum]
  congr 1
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  push_cast; ring

/-- At strength κ ≥ 0 the grid utility IS minus the spine energy of the scaled coupling. -/
theorem gridUtility_eq_neg_energy (K0 : Coupling (Fin n)) (κ : NNReal) (g : Fin n → Fin m) :
    gridUtility K0 κ g = -(energy (fun i j => κ * K0 i j) (gridState g)) := by
  rw [energy_smul]; rfl

/-- **EP ON THE SPINE.** For the Gibbs ensemble of spine coherence on the phase grid, the κ-gradient of any thermal
average equals minus the free ensemble's nudge-response (finite-temperature EP), with no further assumption. -/
theorem ep_on_spine_grid [NeZero m] (β : ℝ) (K0 : Coupling (Fin n)) (L : (Fin n → Fin m) → ℝ) (κ0 : ℝ) :
    HasDerivAt (fun κ => gibbsMeanOf β (gridUtility K0 κ) L)
      (-(deriv (fun lam => gibbsMeanOf β (fun g => gridUtility K0 κ0 g - lam * L g)
        (fun g => -(energy K0 (gridState g)))) 0)) κ0 := by
  refine finiteTempEP β (gridUtility K0) (fun g => -(energy K0 (gridState g))) L κ0 (fun g => ?_)
  unfold gridUtility
  have h := ((hasDerivAt_id κ0).mul_const (energy K0 (gridState g))).neg
  convert h using 1; simp

/-! ## Registered nodes -/

open Foundation.Meta in
def node_ep_on_spine_grid : NodeMeta :=
  { decl := ``ep_on_spine_grid, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: finite phase grid (not the continuous torus); exact Gibbs averages (the organism's continuous Langevin settles carry the LangevinEstimatorRefinement receipts)"],
    title := "EP ON THE SPINE: the finite-temperature EP identity holds for the Gibbs ensemble of spine A_H coherence on any finite phase grid (roots LM-EP-LOCAL-LEARNING in the primitives)",
    paper := "SpineEP.lean; FiniteTempEP.finiteTempEP" }

end Foundation.Rung0.SpineEP
