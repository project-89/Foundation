/-
Rung 0 (substrate) — FAMILIARITY IS MINIMAL COUPLING ENERGY: the organism's match statistic rooted in spine A_H.

The nursery organism decides "is this presentation one of my stimuli?" with a MATCH STATISTIC: the modulus of the
weighted overlap ‖Σ_b w_b e^{iα_b}‖ between the presented phases and a register's key (α_b = cue phase − key phase on
site b, w_b the observation weight). Its familiarity, identity and coherence tests all threshold this number. Here it
is shown to be physics, not bookkeeping: it is (minus) the MINIMUM coupling energy of one free register oscillator
coupled through its key to the clamped presentation, under spine A_H.

WHAT IS PROVEN (kernel-checked; Mathlib + Spine + CoherenceGatedPlasticity):
* `registerEnergy_ge`: for every register phase (unit phasor v), the register's coupling energy
  E(v) = −Σ w_b Re(z_b · conj v) is at least −‖Σ w_b z_b‖.
* `registerEnergy_locked`: at the locked phase v = Z/‖Z‖ (Z = Σ w_b z_b ≠ 0) the energy equals −‖Z‖.
* `familiarity_is_min_energy`: −‖Z‖ is the LEAST register energy over all phases. The match statistic is minus the
  register's ground-state coupling energy.
* `re_phasor_eq_cos`: Re(e^{iα} · conj e^{iθ}) = cos(α − θ). The register energy is the A_H cosine energy of the
  register–site bonds.
* `localSpawnEnergy_eq_star`: the growth module's spawn energy (a new oscillator at phase x bonded to sites θ_j with
  weights K_j ≥ 0) IS spine A_H on the same star. Spawning is the register problem.
* `star_energy_eq_register`: in spine A_H on a STAR (one register oscillator at site 0, the presented sites as
  leaves, symmetric couplings w_b/2 each way, unit amplitudes) the spine energy IS −Σ w_b cos(α_b − θ).

SCOPE (do not round up):
- One register, unit amplitudes, the deterministic energy (no noise, no settle dynamics).
- That the oscillator's settle REACHES the locked phase is the gradient flow of A_φ (Kuramoto/LaSalle); this file
  gives the energy landscape, not the convergence.
- The organism computes the statistic digitally from the learned key; the key couplings' physical realization is a
  separate question.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.CoherenceGatedPlasticity
import Foundation.Rung0_Substrate.Growth

namespace Foundation.Rung0.SpineFamiliarity

open Complex Foundation.Rung0 Foundation.Rung0.Spine

/-- The coupling energy of one unit register at phase `v` (a unit phasor) bonded with weights `w_b` to clamped
presentation phasors `z_b`: `E(v) = −Σ w_b Re(z_b · conj v)`. -/
noncomputable def registerEnergy {ι : Type*} (s : Finset ι) (w : ι → ℝ) (z : ι → ℂ) (v : ℂ) : ℝ :=
  - ∑ b ∈ s, w b * (z b * (starRingEnd ℂ) v).re

theorem sum_proj_eq {ι : Type*} (s : Finset ι) (w : ι → ℝ) (z : ι → ℂ) (v : ℂ) :
    ∑ b ∈ s, w b * (z b * (starRingEnd ℂ) v).re = ((∑ b ∈ s, (w b : ℂ) * z b) * (starRingEnd ℂ) v).re := by
  rw [Finset.sum_mul, Complex.re_sum]
  refine Finset.sum_congr rfl (fun b _ => ?_)
  rw [mul_assoc, Complex.re_ofReal_mul]

/-- For every register phase the energy is at least `−‖Σ w_b z_b‖`. -/
theorem registerEnergy_ge {ι : Type*} (s : Finset ι) (w : ι → ℝ) (z : ι → ℂ) (v : ℂ) (hv : ‖v‖ = 1) :
    -‖∑ b ∈ s, (w b : ℂ) * z b‖ ≤ registerEnergy s w z v := by
  unfold registerEnergy
  have := Foundation.Rung0.CoherenceGatedPlasticity.projection_le_resultant s w z v hv
  linarith

/-- At the locked phase `v = Z/‖Z‖` the register energy equals `−‖Z‖`. -/
theorem registerEnergy_locked {ι : Type*} (s : Finset ι) (w : ι → ℝ) (z : ι → ℂ)
    (hZ : (∑ b ∈ s, (w b : ℂ) * z b) ≠ 0) :
    registerEnergy s w z ((∑ b ∈ s, (w b : ℂ) * z b) / (‖∑ b ∈ s, (w b : ℂ) * z b‖ : ℂ))
      = -‖∑ b ∈ s, (w b : ℂ) * z b‖ := by
  unfold registerEnergy
  rw [sum_proj_eq, Foundation.Rung0.CoherenceGatedPlasticity.locked_projection _ hZ]

/-- **FAMILIARITY IS MINIMAL ENERGY.** Over all register phases, the least coupling energy is `−‖Z‖`: the organism's
match statistic `‖Z‖` is minus the register's ground-state energy. -/
theorem familiarity_is_min_energy {ι : Type*} (s : Finset ι) (w : ι → ℝ) (z : ι → ℂ)
    (hZ : (∑ b ∈ s, (w b : ℂ) * z b) ≠ 0) :
    IsLeast {E : ℝ | ∃ v : ℂ, ‖v‖ = 1 ∧ E = registerEnergy s w z v} (-‖∑ b ∈ s, (w b : ℂ) * z b‖) := by
  refine ⟨⟨_, ?_, (registerEnergy_locked s w z hZ).symm⟩, ?_⟩
  · rw [norm_div, Complex.norm_real, norm_norm, div_self (norm_ne_zero_iff.mpr hZ)]
  · rintro E ⟨v, hv, rfl⟩
    exact registerEnergy_ge s w z v hv

/-- The phasor projection is the A_H cosine: `Re(e^{iα} · conj e^{iθ}) = cos(α − θ)`. -/
theorem re_phasor_eq_cos (α θ : ℝ) :
    (Complex.exp (α * I) * (starRingEnd ℂ) (Complex.exp (θ * I))).re = Real.cos (α - θ) := by
  rw [← Complex.exp_conj, map_mul, Complex.conj_ofReal, Complex.conj_I, ← Complex.exp_add]
  rw [show (α : ℂ) * I + (θ : ℂ) * -I = ((α - θ : ℝ) : ℂ) * I by push_cast; ring]
  rw [Complex.exp_ofReal_mul_I_re]

/-- The STAR coupling on sites `Fin (m+1)`: the register (site 0) is bonded to leaf `b+1` with weight `w_b/2` in each
direction; no other bonds. -/
noncomputable def starCoupling {m : ℕ} (w : Fin m → NNReal) : Coupling (Fin (m + 1)) := fun i j =>
  Fin.cases (Fin.cases 0 (fun b => w b / 2) j) (fun a => Fin.cases (w a / 2) (fun _ => 0) j) i

/-- The star state: the register at phase θ, the leaves at the presented phases, unit amplitudes. -/
noncomputable def starState {m : ℕ} (θ : ℝ) (α : Fin m → ℝ) : State (m + 1) :=
  fun i => Fin.cases ⟨(θ : Real.Angle), 1⟩ (fun b => ⟨(α b : Real.Angle), 1⟩) i

/-- **ROOTING.** Spine A_H on the star IS the register energy `−Σ w_b cos(α_b − θ)`. -/
theorem star_energy_eq_register {m : ℕ} (w : Fin m → NNReal) (θ : ℝ) (α : Fin m → ℝ) :
    energy (starCoupling w) (starState θ α) = - ∑ b, (w b : ℝ) * Real.cos (α b - θ) := by
  unfold energy Kr starCoupling starState
  simp only [Fin.sum_univ_succ, Fin.cases_zero, Fin.cases_succ, NNReal.coe_zero, zero_mul, Finset.sum_const_zero,
    zero_add, add_zero, NNReal.coe_one, mul_one, NNReal.coe_div]
  simp only [← Real.Angle.coe_sub, Real.Angle.cos_coe]
  rw [neg_inj, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun b _ => ?_)
  rw [show θ - α b = -(α b - θ) by ring, Real.cos_neg]
  push_cast; ring

/-- **ROOTING THE SPAWN ENERGY.** `Growth.localSpawnEnergy` (a new oscillator at x bonded to sites θ_j with weights
K_j ≥ 0) IS spine A_H on the star. -/
theorem localSpawnEnergy_eq_star {m : ℕ} (w : Fin m → NNReal) (θ : Fin m → ℝ) (x : ℝ) :
    localSpawnEnergy (fun j => (w j : ℝ)) θ x = energy (starCoupling w) (starState x θ) := by
  rw [star_energy_eq_register]
  unfold localSpawnEnergy
  congr 1
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [← Real.cos_neg, neg_sub]

/-! ## Registered nodes -/

open Foundation.Meta in
def node_familiarity_is_min_energy : NodeMeta :=
  { decl := ``familiarity_is_min_energy, rung := 0, kind := .proven, root := .spine,
    imports := ["SCOPE: one register, unit amplitudes, energy landscape only (settle convergence is A_φ/LaSalle)"],
    title := "FAMILIARITY IS MINIMAL COUPLING ENERGY: the organism's match statistic ‖Σ w e^{iα}‖ is minus the least coupling energy of a register bonded through its key to the clamped presentation",
    paper := "SpineFamiliarity.lean; nursery familiarity/identity/coherence tests" }

open Foundation.Meta in
def node_star_energy_eq_register : NodeMeta :=
  { decl := ``star_energy_eq_register, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING: spine A_H on a star (register + clamped presented sites, symmetric couplings w_b/2) IS the register energy −Σ w_b cos(α_b − θ)",
    paper := "SpineFamiliarity.lean" }

open Foundation.Meta in
def node_localSpawnEnergy_eq_star : NodeMeta :=
  { decl := ``localSpawnEnergy_eq_star, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING THE SPAWN ENERGY: Growth.localSpawnEnergy (new oscillator bonded to sites with K ≥ 0) IS spine A_H on the star",
    paper := "SpineFamiliarity.lean; Growth.lean" }

end Foundation.Rung0.SpineFamiliarity
