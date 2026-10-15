/-
Rung 0 (substrate) — ROOTING THE COHERENCE-ASCENT LAW ON THE SPINE.

`JointCoherenceAscent` proves the program's law (free-capital ascent under A_φ + bulk A_K; LMHYP-0044) on a BOND
GRAPH: bond e joins src e and dst e with coupling k_e, and the energy is the edge form H(φ, k) = −Σ_e k_e cos Δφ_e.
This file proves that edge-form energy IS spine A_H for the coupling the bond graph induces,
K_ij = Σ_{e : src e = i, dst e = j} k_e, at unit amplitude. The law's theorems are therefore theorems about the spine.

WHAT IS PROVEN (kernel-checked; Mathlib + Spine + JointCoherenceAscent):
* `bondCoupling`: the coupling a bond graph with nonnegative bond strengths induces on the Primitives.
* `energy_unit_eq_bondEnergy`: spine A_H of that coupling, at unit amplitude, equals the bond-graph energy.
* `freeCapital_eq_spine`: the law's free capital is `−A_H − Σ_e U(k_e)` for that coupling.
* `phaseDrift_unit_eq_neg_phaseGrad`: spine A_φ of that coupling, at unit amplitude, equals `−phaseGrad`, so the
  law's phase hypothesis `φ̇ = −∂H/∂φ` IS the spine phase flow.
* `coherence_ascent_on_spine`: the coherence-ascent law stated in spine laws only. Phases follow spine A_φ,
  couplings follow spine A_K (`clr η r⁻¹`), and the free capital `−A_H − Σ_e U(k_e)` has nonnegative derivative.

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

/-- **ROOTING THE FREE CAPITAL.** The law's free coherence capital is minus spine A_H of the bond-induced coupling
(unit amplitude) minus the structure cost. -/
theorem freeCapital_eq_spine (g : BondGraph n m) (r : ℝ) (k : Fin m → NNReal) (φ : Fin n → ℝ) :
    freeCapital g r φ (fun e => (k e : ℝ)) = -(energy (bondCoupling g k) (unitState φ)) - ∑ e, clrCost r (k e) := by
  rw [energy_unit_eq_bondEnergy]
  unfold freeCapital JointCoherenceAscent.energy
  ring

/-- **ROOTING THE LAW'S DYNAMICS.** Spine A_φ of the bond-induced coupling, at unit amplitude, IS `−phaseGrad`: the
phase hypothesis of `joint_coherence_ascent` is the spine phase flow. -/
theorem phaseDrift_unit_eq_neg_phaseGrad (g : BondGraph n m) (k : Fin m → NNReal) (φ : Fin n → ℝ) (i : Fin n) :
    phaseDrift (bondCoupling g k) (unitState φ) i = -(phaseGrad g φ (fun e => (k e : ℝ)) i) := by
  unfold phaseDrift Kr bondCoupling unitState phaseGrad bondDiff
  simp only [NNReal.coe_one, mul_one, ← Real.Angle.coe_sub, Real.Angle.sin_coe, NNReal.coe_sum]
  congr 1
  simp_rw [add_mul, Finset.sum_mul, Finset.sum_add_distrib]
  rw [Finset.sum_comm (s := (Finset.univ : Finset (Fin n))) (t := (Finset.univ : Finset (Fin m))),
    Finset.sum_comm (s := (Finset.univ : Finset (Fin n))) (t := (Finset.univ : Finset (Fin m))), ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun e _ => ?_)
  have h1 : ∀ j : Fin n, ((if g.src e = i ∧ g.dst e = j then k e else 0 : NNReal) : ℝ) * Real.sin (φ i - φ j)
      = if g.dst e = j then (if g.src e = i then (k e : ℝ) * Real.sin (φ i - φ j) else 0) else 0 := by
    intro j; by_cases a : g.src e = i <;> by_cases b : g.dst e = j <;> simp [a, b]
  have h2 : ∀ j : Fin n, ((if g.src e = j ∧ g.dst e = i then k e else 0 : NNReal) : ℝ) * Real.sin (φ i - φ j)
      = if g.src e = j then (if g.dst e = i then (k e : ℝ) * Real.sin (φ i - φ j) else 0) else 0 := by
    intro j; by_cases a : g.src e = j <;> by_cases b : g.dst e = i <;> simp [a, b]
  simp_rw [h1, h2, Finset.sum_ite_eq, Finset.mem_univ, if_true]
  by_cases a : g.src e = i <;> by_cases b : g.dst e = i
  · subst a; simp [← b]
  · subst a; simp [Ne.symm b, b]
  · subst b; simp [a, Ne.symm a]
    rw [show φ (g.dst e) - φ (g.src e) = -(φ (g.src e) - φ (g.dst e)) by ring, Real.sin_neg]; ring
  · simp [a, b, Ne.symm a, Ne.symm b]

/-- **THE COHERENCE-ASCENT LAW ON THE SPINE.** If the phases follow spine A_φ and the (positive) couplings follow
spine A_K on a bond graph, at unit amplitude, the free coherence capital `−A_H − Σ_e U(k_e)` never decreases.
Everything in the statement is a spine law or the convex structure cost `U = clrCost`. -/
theorem coherence_ascent_on_spine (g : BondGraph n m) (η r : ℝ) (hη : 0 ≤ η) (hr : r ≠ 0)
    (φ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → NNReal) (t : ℝ)
    (hpos : ∀ e, 0 < k t e)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (phaseDrift (bondCoupling g (k t)) (unitState (φ t)) i) t)
    (hk : ∀ e, HasDerivAt (fun s => (k s e : ℝ)) (clr η r⁻¹ (bondDiff g (φ t) e) (k t e)) t) :
    0 ≤ deriv (fun s => -(energy (bondCoupling g (k s)) (unitState (φ s))) - ∑ e, clrCost r (k s e)) t := by
  have hφ' : ∀ i, HasDerivAt (fun s => φ s i) (-phaseGrad g (φ t) (fun e => (k t e : ℝ)) i) t := fun i => by
    rw [← phaseDrift_unit_eq_neg_phaseGrad]; exact hφ i
  have hk' : ∀ e, HasDerivAt (fun s => (fun s e => (k s e : ℝ)) s e)
      (clrDrift η r (Real.cos (bondDiff g (φ t) e)) (k t e)) t := fun e => by
    have := hk e
    rw [clr_eq_clrDrift, one_div, inv_inv] at this
    exact this
  have hfun : (fun s => -(energy (bondCoupling g (k s)) (unitState (φ s))) - ∑ e, clrCost r (k s e))
      = fun s => freeCapital g r (φ s) (fun e => (k s e : ℝ)) := by
    funext s
    rw [freeCapital_eq_spine]
  rw [hfun]
  exact (joint_coherence_ascent g η r hη hr φ (fun s e => (k s e : ℝ)) t
    (fun e => NNReal.coe_pos.mpr (hpos e)) hφ' hk').2

/-! ## Registered nodes -/

open Foundation.Meta in
def node_energy_unit_eq_bondEnergy : NodeMeta :=
  { decl := ``energy_unit_eq_bondEnergy, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING THE COHERENCE-ASCENT LAW: spine A_H of the bond-induced coupling K_ij = Σ_{e:i→j} k_e, at unit amplitude, IS JointCoherenceAscent's bond-graph energy",
    paper := "SpineCoherenceAscent.lean; JointCoherenceAscent.lean (LMHYP-0044)" }

open Foundation.Meta in
def node_freeCapital_eq_spine : NodeMeta :=
  { decl := ``freeCapital_eq_spine, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING THE FREE CAPITAL: JointCoherenceAscent's free coherence capital IS −A_H(bond-induced coupling, unit amplitude) − Σ_e U(k_e)",
    paper := "SpineCoherenceAscent.lean" }

open Foundation.Meta in
def node_phaseDrift_unit_eq_neg_phaseGrad : NodeMeta :=
  { decl := ``phaseDrift_unit_eq_neg_phaseGrad, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING THE LAW'S DYNAMICS: spine A_φ of the bond-induced coupling, at unit amplitude, IS −phaseGrad (the coherence-ascent law's phase hypothesis)",
    paper := "SpineCoherenceAscent.lean; JointCoherenceAscent.lean" }

open Foundation.Meta in
def node_coherence_ascent_on_spine : NodeMeta :=
  { decl := ``coherence_ascent_on_spine, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitudes; positive couplings; deterministic flow (no noise or drive)"],
    title := "THE COHERENCE-ASCENT LAW ON THE SPINE: phases on spine A_φ + couplings on spine A_K ⇒ the free capital −A_H − ΣU(k) never decreases",
    paper := "SpineCoherenceAscent.lean; JointCoherenceAscent.joint_coherence_ascent (LMHYP-0044)" }

end Foundation.Rung0.SpineCoherenceAscent
