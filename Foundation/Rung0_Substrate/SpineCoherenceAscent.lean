/-
Rung 0 (substrate) — ROOTING THE COHERENCE-ASCENT LAW ON THE SPINE.

`JointCoherenceAscent` proves the program's law (free-capital ascent under A_φ + bulk A_K; LMHYP-0044) on a BOND
GRAPH: bond e joins src e and dst e with coupling k_e, and the energy is the edge form H(φ, k) = −Σ_e k_e cos Δφ_e.
This file proves that edge-form energy IS spine A_H for the coupling the bond graph induces,
K_ij = Σ_{e : src e = i, dst e = j} k_e, at unit amplitude. The law's theorems are therefore theorems about the spine.

WHAT IS PROVEN (kernel-checked; Mathlib + Spine + JointCoherenceAscent):
* `bondCoupling`: the coupling a bond graph with nonnegative bond strengths induces on the Primitives.
* `energy_unit_eq_bondEnergy`: spine A_H of that coupling, at unit amplitude, equals the bond-graph energy.

SCOPE: unit amplitudes (the formalized substrate's a ≡ 1 scope, spine §3 A_a note); nonnegative bond strengths
(Coupling is K ≥ 0 by the Primitives).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.JointCoherenceAscent

namespace Foundation.Rung0.SpineCoherenceAscent

open Foundation.Rung0 Foundation.Rung0.Spine Foundation.Rung0.JointCoherenceAscent

variable {n m : ℕ}

/-- The coupling a bond graph induces: `K_ij = Σ_{e : src e = i, dst e = j} k_e`. -/
def bondCoupling (g : BondGraph n m) (k : Fin m → NNReal) : Coupling (Fin n) :=
  fun i j => ∑ e, if g.src e = i ∧ g.dst e = j then k e else 0

/-- **ROOTING THE LAW.** Spine A_H of the bond-induced coupling, at unit amplitude, IS the bond-graph energy on which
`JointCoherenceAscent` proves the coherence-ascent law. -/
theorem energy_unit_eq_bondEnergy (g : BondGraph n m) (k : Fin m → NNReal) (φ : Fin n → ℝ) :
    energy (bondCoupling g k) (unitState φ) = JointCoherenceAscent.energy g φ (fun e => (k e : ℝ)) := by
  unfold Spine.energy Kr bondCoupling unitState JointCoherenceAscent.energy bondDiff
  simp only [NNReal.coe_one, mul_one, ← Real.Angle.coe_sub, Real.Angle.cos_coe, NNReal.coe_sum]
  congr 1
  simp_rw [Finset.sum_mul]
  have hterm : ∀ (e : Fin m) (i j : Fin n),
      ((if g.src e = i ∧ g.dst e = j then k e else 0 : NNReal) : ℝ) * Real.cos (φ i - φ j)
        = if g.dst e = j then (if g.src e = i then (k e : ℝ) * Real.cos (φ i - φ j) else 0) else 0 := by
    intro e i j
    by_cases h1 : g.src e = i <;> by_cases h2 : g.dst e = j <;> simp [h1, h2]
  simp_rw [hterm]
  have hswap : (∑ i : Fin n, ∑ j : Fin n, ∑ e : Fin m,
        (if g.dst e = j then (if g.src e = i then (k e : ℝ) * Real.cos (φ i - φ j) else 0) else 0))
      = ∑ e : Fin m, ∑ i : Fin n, ∑ j : Fin n,
        (if g.dst e = j then (if g.src e = i then (k e : ℝ) * Real.cos (φ i - φ j) else 0) else 0) := by
    calc _ = ∑ i : Fin n, ∑ e : Fin m, ∑ j : Fin n,
          (if g.dst e = j then (if g.src e = i then (k e : ℝ) * Real.cos (φ i - φ j) else 0) else 0) :=
          Finset.sum_congr rfl (fun i _ => Finset.sum_comm)
      _ = _ := Finset.sum_comm
  rw [hswap]
  refine Finset.sum_congr rfl (fun e _ => ?_)
  simp [Finset.sum_ite_eq]

/-! ## Registered nodes -/

open Foundation.Meta in
def node_energy_unit_eq_bondEnergy : NodeMeta :=
  { decl := ``energy_unit_eq_bondEnergy, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING THE COHERENCE-ASCENT LAW: spine A_H of the bond-induced coupling K_ij = Σ_{e:i→j} k_e, at unit amplitude, IS JointCoherenceAscent's bond-graph energy",
    paper := "SpineCoherenceAscent.lean; JointCoherenceAscent.lean (LMHYP-0044)" }

end Foundation.Rung0.SpineCoherenceAscent
