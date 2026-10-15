/-
Rung 0 (substrate) — THE INPUT CLAMP ON THE SPINE: the phase-clamp (Zeeman) input channel is coupling to HELD
oscillators.

`Zeeman.lean` defines the phase-clamp input energy `E_in(θ) = −Σ_i h_i cos(θ_i − φ_i)` ("couple site i to a CLAMPED
reference oscillator at φ_i") and proves the driven energy `kuramotoEnergy + E_in` is bounded below, with gradient
`kuramotoGrad + zeemanGrad`. The nursery organism's sensory clamps are this channel. Here the description is made a
theorem: on `n` free sites plus `n` held reference sites, spine A_H and A_φ of one coupling reproduce the driven
energy and the driven flow exactly. The input needs no law beyond the spine: a clamp is a coupling to an oscillator
the controller holds.

WHAT IS PROVEN (kernel-checked; Mathlib + Spine + Zeeman):
* `energy_clamp_eq_driven`: spine A_H of the clamp coupling IS `kuramotoEnergy K θ + zeemanEnergy h φ θ`.
* `zeemanGrad_apply`: the Zeeman force on site i is `h_i sin(θ_i − φ_i)`.
* `phaseDrift_clamp_free`: spine A_φ of each free site IS `−(kuramotoGrad K θ + zeemanGrad h φ θ)_i`.

SCOPE (do not round up):
- Unit amplitudes; field strengths h ≥ 0 (a Coupling is K ≥ 0; h < 0 is a reference shifted by π, not covered).
- The reference sites are HELD: their own A_φ is not followed (the controller holds them; this is the "drive" of
  the substrate vision, a broadcast clamp, not substrate dynamics).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.Zeeman

namespace Foundation.Rung0.SpineDrive

open Foundation.Rung0 Foundation.Rung0.Spine

variable {n : ℕ}

/-- The CLAMP coupling on `n` free sites (`castAdd`) plus `n` held reference sites (`natAdd`): the free block is
`K`; free site i and its reference are bonded with `h_i/2` in each direction; references are not coupled to each
other. -/
noncomputable def clampCoupling (K : Coupling (Fin n)) (h : Fin n → NNReal) : Coupling (Fin (n + n)) := fun i j =>
  Fin.addCases (fun a => Fin.addCases (fun b => K a b) (fun b => if a = b then h a / 2 else 0) j)
    (fun a => Fin.addCases (fun b => if a = b then h a / 2 else 0) (fun _ => 0) j) i

/-- Free phases `θ` on the first block, held reference phases `φ` on the second, unit amplitudes. -/
noncomputable def clampState (θ φ : Fin n → ℝ) : State (n + n) := unitState (Fin.append θ φ)

/-- **ROOTING THE DRIVEN ENERGY.** Spine A_H of the clamp coupling IS the driven energy
`kuramotoEnergy K θ + zeemanEnergy h φ θ`: the phase-clamp input field is coupling to held oscillators. -/
theorem energy_clamp_eq_driven (K : Coupling (Fin n)) (h : Fin n → NNReal) (θ : EuclideanSpace ℝ (Fin n))
    (φ : Fin n → ℝ) :
    energy (clampCoupling K h) (clampState (fun i => θ i) φ)
      = kuramotoEnergy (Kr K) θ + zeemanEnergy (fun i => (h i : ℝ)) φ θ := by
  unfold energy clampCoupling clampState unitState kuramotoEnergy zeemanEnergy Kr
  simp only [Fin.sum_univ_add, Fin.addCases_left, Fin.addCases_right, Fin.append_left, Fin.append_right,
    NNReal.coe_one, mul_one, ← Real.Angle.coe_sub, Real.Angle.cos_coe]
  have h1 : ∀ x : Fin n, ∑ y, ((if x = y then h x / 2 else 0 : NNReal) : ℝ) * Real.cos (θ x - φ y)
      = (h x : ℝ) / 2 * Real.cos (θ x - φ x) := by
    intro x
    rw [Finset.sum_eq_single x (fun y _ hy => by simp [Ne.symm hy]) (by simp)]
    simp
  have h2 : ∀ x : Fin n, ∑ y, ((if x = y then h x / 2 else 0 : NNReal) : ℝ) * Real.cos (φ x - θ y)
      = (h x : ℝ) / 2 * Real.cos (θ x - φ x) := by
    intro x
    rw [Finset.sum_eq_single x (fun y _ hy => by simp [Ne.symm hy]) (by simp)]
    simp only [if_true, NNReal.coe_div]
    rw [← Real.cos_neg, neg_sub]
    norm_num
  simp only [h1, h2, NNReal.coe_zero, zero_mul, Finset.sum_const_zero, add_zero, Finset.sum_add_distrib]
  have hsplit : ∑ x, (h x : ℝ) * Real.cos (θ x - φ x)
      = ∑ x, (h x : ℝ) / 2 * Real.cos (θ x - φ x) + ∑ x, (h x : ℝ) / 2 * Real.cos (θ x - φ x) := by
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl (fun x _ => by ring)
  rw [hsplit]
  ring

/-- The Zeeman force on site i is `h_i sin(θ_i − φ_i)`. -/
theorem zeemanGrad_apply (h φ : Fin n → ℝ) (θ : EuclideanSpace ℝ (Fin n)) (i : Fin n) :
    zeemanGrad h φ θ i = h i * Real.sin (θ i - φ i) := by
  classical
  simp [zeemanGrad]
  rw [Finset.sum_eq_single i (fun y _ hy => by simp [Ne.symm hy]) (by simp)]
  simp

/-- **ROOTING THE DRIVEN FLOW.** Spine A_φ of a free site under the clamp coupling IS minus the driven gradient
`kuramotoGrad K θ + zeemanGrad h φ θ`: a clamped input moves the free phases by the spine phase flow alone. -/
theorem phaseDrift_clamp_free (K : Coupling (Fin n)) (h : Fin n → NNReal) (θ : EuclideanSpace ℝ (Fin n))
    (φ : Fin n → ℝ) (i : Fin n) :
    phaseDrift (clampCoupling K h) (clampState (fun i => θ i) φ) (Fin.castAdd n i)
      = -(kuramotoGrad (Kr K) θ i + zeemanGrad (fun i => (h i : ℝ)) φ θ i) := by
  rw [kuramotoGrad_apply_eq_direct_pair_sum, zeemanGrad_apply]
  unfold phaseDrift clampCoupling clampState unitState Kr
  simp only [Fin.sum_univ_add, Fin.addCases_left, Fin.addCases_right, Fin.append_left, Fin.append_right,
    NNReal.coe_one, mul_one, ← Real.Angle.coe_sub, Real.Angle.sin_coe]
  congr 2
  rw [Finset.sum_eq_single i (fun y _ hy => by simp [Ne.symm hy, hy]) (by simp)]
  simp only [if_true, NNReal.coe_div]
  push_cast
  ring

/-! ## Registered nodes -/

open Foundation.Meta in
def node_energy_clamp_eq_driven : NodeMeta :=
  { decl := ``energy_clamp_eq_driven, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitudes; h ≥ 0; reference sites held by the controller"],
    title := "THE INPUT CLAMP ON THE SPINE: spine A_H on free + held reference sites IS the driven energy kuramotoEnergy + zeemanEnergy (a clamp is coupling to a held oscillator)",
    paper := "SpineDrive.lean; Zeeman.lean" }

open Foundation.Meta in
def node_phaseDrift_clamp_free : NodeMeta :=
  { decl := ``phaseDrift_clamp_free, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: unit amplitudes; h ≥ 0; reference sites held by the controller"],
    title := "THE DRIVEN FLOW ON THE SPINE: spine A_φ of each free site under the clamp coupling IS −(kuramotoGrad + zeemanGrad)",
    paper := "SpineDrive.lean; Zeeman.zeeman_hasGradientAt" }

end Foundation.Rung0.SpineDrive
