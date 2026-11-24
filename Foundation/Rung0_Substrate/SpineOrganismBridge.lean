/-
Rung 0 (substrate) — SPINE BRIDGES FOR DRIVEN LIGHTING, LINEAR BELL STEP, SETTLED CLR, AND THE MUTE-HOME
MONOPOLE-BLINDNESS LAW (DESIGN 11.358).

Reviewed by an independent Opus 5.5 adversary (PASS-WITH-REPAIRS; M1, M2, S3–S7 all folded in).

WHAT IS PROVEN HERE (zero changes to existing files, zero new axioms; Mathlib + existing spine):
1. SPINE BRIDGE EDGES FOR ORGANISM & VACUUM MECHANISMS:
   * `drivenLighting_phi_eq_neg_landauGain`: `DrivenLighting.phi I r` (the radial, phase-aligned steady-state
     slice `g = s = 1, μ = −1/5 − I`, where `I` is extra decay/inhibition) equals minus
     `SpineStuartLandau.landauGain (−1/5 − I) 1 1 (r²) * r`. Adds a spine bridge edge for `DrivenLighting.phi`
     (downstream Stage-2 files remain `mathematics` unless individually re-rooted).
   * `softCeiling_step_eq_linear_sl`: for `g_ch + lam > 0`, one Euler step of `SoftCeilingBank.step` equals an
     Euler step of the degenerate linear Landau gain (`g_cubic = s_quintic = 0`, `μ = −(g_ch + lam)`) driven by
     `g_ch • v` (a leaky integrator, not a nonlinear Hopf/bistable oscillator).
   * `settledLattice_clr_eq_spine`, `spine_clr_death_line`, `spine_clr_resting_existsUnique_iff`:
     transports `SettledLattice`'s death line (`cos Δφ ≤ 4/r`) and unique positive resting coupling
     (`cos Δφ > 4/r`) directly onto `Spine.clr` (extending `Spine.clr_eq_clrDrift`).
2. MUTE HOMES — MONOPOLE BLINDNESS AS INTERNAL BOND ENERGY ON THE MOTHER SPINE (DESIGN 11.358):
   In the organism (`organism/body.py`, `dynamics.py`), a memory home is a 2-unit module `{i, j}` (`modPower_pair`:
   `modPower w {i, j} = ‖w i‖² + ‖w j‖²`). Its lit test compares `registerPower w` against a threshold `θ > 0`,
   while its slow bell channel reads the direction `target / max(|target|, 1e-300)` of the monopole sum `w 0 + w 1`.
   Introducing the Hermitian internal bond `pairBond u = [[0, u], [ū, 0]]` (`u ∈ ℂ`):
   * `cartesianEnergy_pairBond`: `SpineGauge.cartesianEnergy (pairBond u) w = −Re(conj(w 0) · (u * w 1))`
     (which equals `d = 1` `MotherPrimitive.motherEnergy` by `MotherSpine.motherEnergy_u1_eq_cartesianEnergy`).
   * `monopole_normSq_eq_spine`: **GENERAL MONOPOLE-ENERGY IDENTITY (arbitrary amplitudes)** —
     `‖w 0 + w 1‖² = registerPower w − 2 * cartesianEnergy (pairBond 1) w`, and the orthogonal decomposition
     `‖w 0 + w 1‖² + ‖w 0 − w 1‖² = 2 * registerPower w`.
   * `mute_home_iff_bond_max`: **A HOME IS MUTE (`w 0 + w 1 = 0`) IFF ITS INTERNAL FERROMAGNETIC BOND ENERGY
     SITS AT ITS ANTIFERROMAGNETIC MAXIMUM `cartesianEnergy (pairBond 1) w = registerPower w / 2`.**
   * `mute_home_above_threshold`: at exact opposition (`w 1 = −w 0`) with power above ANY lit threshold `θ`,
     the home is strictly lit (`θ < registerPower w`), its internal ferromagnetic bond energy equals
     `registerPower w / 2`, its monopole sum vanishes identically (`w 0 + w 1 = 0`), and the dipole mode carries
     `2 * registerPower w`.
   * `monopole_ratio_of_state_alignment`: for equal-amplitude units `‖w 0‖ = ‖w 1‖ = r > 0` with STATE alignment
     `α_state = Re(conj(w 0) · w 1) / r² = −cartesianEnergy (pairBond 1) w / r²`,
     `‖w 0 + w 1‖² / registerPower w = 1 + α_state`, equivalently `‖w 0 + w 1‖² / (2 r)² = (1 + α_state) / 2`
     (relative to the coherent amplitude `‖w 0‖ + ‖w 1‖ = 2r`, the monopole fraction is `√((1 + α_state)/2)`;
     relative to `√registerPower`, it is `√(1 + α_state)`).
   * `phase_aligned_sum_recovers_power`, `exists_phase_aligned_unit`: for EVERY 2-unit state `w`, there EXISTS a
     unit readout weight `u` (`‖u‖ = 1`) such that `‖w 0 + u * w 1‖² = registerPower w − 2 * cartesianEnergy (pairBond u) w
     = (‖w 0‖ + ‖w 1‖)² ≥ registerPower w`, strictly above `θ` whenever the home is lit (`θ < registerPower w`).

SCOPE (honest; do not round up):
- Algebraic identities on single states and single steps.
- `monopole_ratio_of_state_alignment` is about **state** alignment `α_state` at equal amplitudes. DESIGN 11.358
  measures **key** alignment (cosine similarity of the two units' sensory coupling rows); linking key alignment
  to state alignment requires additional dynamical/input assumptions not proved here.
- `dynamics.py` reads the *direction* `target / max(|target|, 1e-300)`. Near opposition that direction is a unit
  vector dominated by noise/asymmetry (not zero); at exact opposition (`target = 0`) the direction is degenerate.
- `exists_phase_aligned_unit` rotates one unit's readout weight (not a gauge transformation of the body) and
  says nothing about whether a local physical rule can learn `u`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineGauge
import Foundation.Rung0_Substrate.SpineStuartLandau
import Foundation.Rung0_Substrate.SpineInhibition
import Foundation.Rung0_Substrate.DrivenLighting
import Foundation.Rung0_Substrate.SoftCeilingBank
import Foundation.Rung0_Substrate.SettledLattice

namespace Foundation.Rung0.SpineOrganismBridge

open Foundation.Meta Foundation.Rung0 Foundation.Rung0.Spine
open Foundation.Rung0.SpineGauge (cartesianEnergy)
open Foundation.Rung0.SpineStuartLandau (landauGain)
open Foundation.Rung0.SpineInhibition (modPower)

/-! ## Part 1: Spine bridge edges for DrivenLighting, SoftCeilingBank, and SettledLattice -/

/-- **BRIDGE EDGE (`DrivenLighting` ↔ `SpineStuartLandau`).** The radial steady-state curve `DrivenLighting.phi I r`
(`g = s = 1`, `μ = −1/5 − I` with extra decay/inhibition `I`) equals minus `landauGain (−1/5 − I) 1 1 (r²) * r`. -/
theorem drivenLighting_phi_eq_neg_landauGain (I r : ℝ) :
    DrivenLighting.phi I r = -(landauGain (-(1 / 5 : ℝ) - I) 1 1 (r ^ 2) * r) := by
  unfold DrivenLighting.phi landauGain
  ring

/-- **STEADY-STATE BALANCE ON THE SPINE.** `h = DrivenLighting.phi I r` holds iff the radial Landau drift
at excitability `−1/5 − I` plus drive `h` vanishes. -/
theorem drivenLighting_steady_iff_spine (I r h : ℝ) :
    h = DrivenLighting.phi I r ↔ landauGain (-(1 / 5 : ℝ) - I) 1 1 (r ^ 2) * r + h = 0 := by
  rw [drivenLighting_phi_eq_neg_landauGain]
  constructor <;> intro H <;> linarith

/-- **DEGENERATE LINEAR LANDAU STEP FOR `SoftCeilingBank`.** For positive damping `g_ch + lam > 0`, one Euler
step of a lit-gated bell equals an Euler step of the degenerate linear Landau gain (`g_cubic = s_quintic = 0`,
`μ = −(g_ch + lam)`) driven by `g_ch • v`. -/
theorem softCeiling_step_eq_linear_sl (h g_ch lam : ℝ) (hdamp : 0 < g_ch + lam) (v z : ℂ) :
    SoftCeilingBank.step h g_ch lam v z
      = z + h • (landauGain (-(g_ch + lam)) 0 0 (‖z‖ ^ 2) • z + g_ch • v) := by
  have _ := hdamp
  unfold SoftCeilingBank.step landauGain
  simp only [Complex.real_smul]
  push_cast
  ring

/-- **SETTLED-LATTICE CLR AS SPINE `A_K`.** Algebraic identification `Spine.clr η (1/r) Δφ k = clrDrift η r (cos Δφ) k`
(via `Spine.clr_eq_clrDrift` and `one_div_one_div`). -/
theorem settledLattice_clr_eq_spine (η r Δφ k : ℝ) :
    Spine.clr η (1 / r) Δφ k = clrDrift η r (Real.cos Δφ) k := by
  have hinv : 1 / (1 / r) = r := one_div_one_div r
  rw [Spine.clr_eq_clrDrift, hinv]

/-- **SPINE CLR DEATH LINE (transported from `SettledLattice`).** Whenever `cos Δφ ≤ 4 / r` (`η > 0, r > 0`),
spine `A_K` is strictly negative at every positive coupling `k > 0`. -/
theorem spine_clr_death_line {η r k Δφ : ℝ}
    (hη : 0 < η) (hr : 0 < r) (hk : 0 < k) (hc : Real.cos Δφ ≤ 4 / r) :
    Spine.clr η (1 / r) Δφ k < 0 := by
  rw [settledLattice_clr_eq_spine]
  exact SettledLattice.clrDrift_neg_of_le_four_div hη hr hc hk

/-- **SPINE CLR RESTING COUPLING (transported from `SettledLattice`).** For `η > 0, r > 0`, spine `A_K`
has a unique positive resting coupling iff `cos Δφ > 4 / r`. -/
theorem spine_clr_resting_existsUnique_iff {η r Δφ : ℝ}
    (hη : 0 < η) (hr : 0 < r) :
    (∃! k : ℝ, 0 < k ∧ Spine.clr η (1 / r) Δφ k = 0) ↔ 4 / r < Real.cos Δφ := by
  simp_rw [settledLattice_clr_eq_spine]
  exact SettledLattice.clr_resting_existsUnique_iff hη hr

/-! ## Part 2: Mute Homes — Monopole Blindness as Internal Bond Energy on the Mother Spine (DESIGN 11.358) -/

/-- A 2-unit module `{i, j}` (`i ≠ j`) in an `n`-unit body has module power `‖w i‖² + ‖w j‖²`. -/
theorem modPower_pair {n : ℕ} (w : Fin n → ℂ) {i j : Fin n} (hij : i ≠ j) :
    modPower w ({i, j} : Finset (Fin n)) = ‖w i‖ ^ 2 + ‖w j‖ ^ 2 := by
  unfold modPower
  rw [Finset.sum_pair hij, Complex.sq_norm, Complex.sq_norm]

/-- Module power of a 2-unit register `w : Fin 2 → ℂ`. -/
noncomputable def registerPower (w : Fin 2 → ℂ) : ℝ :=
  modPower w Finset.univ

theorem registerPower_eq (w : Fin 2 → ℂ) :
    registerPower w = ‖w 0‖ ^ 2 + ‖w 1‖ ^ 2 := by
  unfold registerPower modPower
  simp [Fin.sum_univ_two, Complex.sq_norm]

/-- Hermitian internal bond coupling `[[0, u], [ū, 0]]` on a 2-unit home (`u = 1` is the unit ferromagnetic bond). -/
def pairBond (u : ℂ) : Fin 2 → Fin 2 → ℂ :=
  fun i j => if i = 0 ∧ j = 1 then u else if i = 1 ∧ j = 0 then (starRingEnd ℂ) u else 0

theorem pairBond_herm (u : ℂ) (i j : Fin 2) :
    pairBond u j i = (starRingEnd ℂ) (pairBond u i j) := by
  fin_cases i <;> fin_cases j <;> simp [pairBond]

/-- **INTERNAL BOND ENERGY OF A 2-UNIT HOME.** `SpineGauge.cartesianEnergy (pairBond u) w = −Re(conj(w 0) · (u * w 1))`
(equals `d = 1` `MotherPrimitive.motherEnergy` via `MotherSpine.motherEnergy_u1_eq_cartesianEnergy`). -/
theorem cartesianEnergy_pairBond (u : ℂ) (w : Fin 2 → ℂ) :
    cartesianEnergy (pairBond u) w = -((starRingEnd ℂ) (w 0) * (u * w 1)).re := by
  unfold cartesianEnergy
  simp [Fin.sum_univ_two, pairBond, Complex.mul_re, Complex.mul_im, Complex.conj_re, Complex.conj_im]
  ring

/-- **GENERAL MONOPOLE-ENERGY IDENTITY (ARBITRARY AMPLITUDES).** For any 2-unit home `w`, the monopole readout's
squared amplitude equals register power minus twice its internal ferromagnetic bond energy, and monopole + dipole
powers sum to `2 * registerPower w`. -/
theorem monopole_normSq_eq_spine (w : Fin 2 → ℂ) :
    ‖w 0 + w 1‖ ^ 2 = registerPower w - 2 * cartesianEnergy (pairBond 1) w ∧
      ‖w 0 + w 1‖ ^ 2 + ‖w 0 - w 1‖ ^ 2 = 2 * registerPower w := by
  rw [cartesianEnergy_pairBond, one_mul, registerPower_eq, Complex.sq_norm, Complex.sq_norm, Complex.sq_norm,
    Complex.sq_norm]
  simp only [Complex.normSq_apply, Complex.add_re, Complex.add_im, Complex.sub_re, Complex.sub_im,
    Complex.mul_re, Complex.conj_re, Complex.conj_im]
  constructor <;> ring

/-- **MUTE-HOME CRITERION ON THE MOTHER SPINE.** A 2-unit home's monopole channel vanishes (`w 0 + w 1 = 0`)
if and only if its internal ferromagnetic bond energy sits at its antiferromagnetic maximum `registerPower w / 2`. -/
theorem mute_home_iff_bond_max (w : Fin 2 → ℂ) :
    w 0 + w 1 = 0 ↔ cartesianEnergy (pairBond 1) w = registerPower w / 2 := by
  have h := (monopole_normSq_eq_spine w).1
  constructor
  · intro hz
    rw [hz, norm_zero, zero_pow two_ne_zero] at h
    linarith
  · intro he
    have h0 : ‖w 0 + w 1‖ ^ 2 = 0 := by linarith
    exact norm_eq_zero.mp (sq_eq_zero_iff.mp h0)

/-- **LIT AND MUTE AT EXACT OPPOSITION.** When a home's units sit in opposite phase (`w 1 = −w 0`) with power
above a lit threshold `θ`, the home is lit (`θ < registerPower w`), its internal ferromagnetic bond energy hits
`+½ registerPower w`, its monopole sum vanishes identically (`w 0 + w 1 = 0`), and the dipole mode carries
`2 * registerPower w`. -/
theorem mute_home_above_threshold (w : Fin 2 → ℂ) (θ : ℝ) (hlit : θ < registerPower w) (hopp : w 1 = -w 0) :
    θ < registerPower w ∧ cartesianEnergy (pairBond 1) w = registerPower w / 2 ∧
      w 0 + w 1 = 0 ∧ ‖w 0 - w 1‖ ^ 2 = 2 * registerPower w := by
  have hsum : w 0 + w 1 = 0 := by rw [hopp, add_neg_cancel]
  have hbond : cartesianEnergy (pairBond 1) w = registerPower w / 2 := (mute_home_iff_bond_max w).mp hsum
  have hdip : ‖w 0 - w 1‖ ^ 2 = 2 * registerPower w := by
    have hd := (monopole_normSq_eq_spine w).2
    rw [hsum, norm_zero, zero_pow two_ne_zero, zero_add] at hd
    exact hd
  exact ⟨hlit, hbond, hsum, hdip⟩

/-- **QUANTITATIVE MONOPOLE RATIO BY STATE ALIGNMENT (EQUAL AMPLITUDES).** For `‖w 0‖ = ‖w 1‖ = r > 0`,
`‖w 0 + w 1‖² / registerPower w = 1 − 2 * cartesianEnergy (pairBond 1) w / registerPower w = 1 + α_state`
with `α_state = Re(conj(w 0) · w 1) / r²` (so relative to `√registerPower` the monopole amplitude fraction is
`√(1 + α_state)`, and relative to the coherent sum `2r` it is `√((1 + α_state)/2)`). -/
theorem monopole_ratio_of_state_alignment (w : Fin 2 → ℂ) {r : ℝ} (hr : 0 < r)
    (h0 : ‖w 0‖ = r) (h1 : ‖w 1‖ = r) :
    ‖w 0 + w 1‖ ^ 2 / registerPower w = 1 - 2 * cartesianEnergy (pairBond 1) w / registerPower w ∧
      ‖w 0 + w 1‖ ^ 2 / registerPower w = 1 + ((starRingEnd ℂ) (w 0) * w 1).re / r ^ 2 := by
  have hpow : registerPower w = 2 * r ^ 2 := by rw [registerPower_eq, h0, h1]; ring
  have hpow_ne : registerPower w ≠ 0 := by rw [hpow]; positivity
  have hr2 : r ^ 2 ≠ 0 := by positivity
  have h1' := (monopole_normSq_eq_spine w).1
  have hb := cartesianEnergy_pairBond 1 w
  rw [one_mul] at hb
  constructor
  · rw [h1']; field_simp
  · rw [h1', hb, hpow]; field_simp; ring

/-- **PHASE-ALIGNED READOUT RECOVERS POWER (TWISTED BOND FORM).** For any unit phase `u` (`‖u‖ = 1`),
`‖w 0 + u * w 1‖² = registerPower w − 2 * cartesianEnergy (pairBond u) w`. Whenever `u` aligns `u * w 1`
with `w 0` (`Re(conj(w 0) (u * w 1)) = ‖w 0‖ ‖w 1‖`), this equals `(‖w 0‖ + ‖w 1‖)² ≥ registerPower w`. -/
theorem phase_aligned_sum_recovers_power (w : Fin 2 → ℂ) (u : ℂ) (hu : ‖u‖ = 1)
    (halign : ((starRingEnd ℂ) (w 0) * (u * w 1)).re = ‖w 0‖ * ‖w 1‖) :
    ‖w 0 + u * w 1‖ ^ 2 = registerPower w - 2 * cartesianEnergy (pairBond u) w ∧
      ‖w 0 + u * w 1‖ ^ 2 = (‖w 0‖ + ‖w 1‖) ^ 2 ∧
      registerPower w ≤ ‖w 0 + u * w 1‖ ^ 2 := by
  have hw' : ‖u * w 1‖ = ‖w 1‖ := by rw [norm_mul, hu, one_mul]
  have hexp : ‖w 0 + u * w 1‖ ^ 2 = registerPower w + 2 * ((starRingEnd ℂ) (w 0) * (u * w 1)).re := by
    rw [registerPower_eq, ← hw', Complex.sq_norm, Complex.sq_norm, Complex.sq_norm]
    simp only [Complex.normSq_apply, Complex.add_re, Complex.add_im, Complex.mul_re, Complex.conj_re, Complex.conj_im]
    ring
  have hsp : ‖w 0 + u * w 1‖ ^ 2 = registerPower w - 2 * cartesianEnergy (pairBond u) w := by
    rw [hexp, cartesianEnergy_pairBond]; ring
  have heq : ‖w 0 + u * w 1‖ ^ 2 = (‖w 0‖ + ‖w 1‖) ^ 2 := by
    rw [hexp, registerPower_eq, halign]; ring
  have hge : registerPower w ≤ ‖w 0 + u * w 1‖ ^ 2 := by
    rw [heq, registerPower_eq]
    have hnn : 0 ≤ ‖w 0‖ * ‖w 1‖ := mul_nonneg (norm_nonneg _) (norm_nonneg _)
    nlinarith
  exact ⟨hsp, heq, hge⟩

/-- **EXISTENCE OF AN ALIGNING UNIT PHASE.** For every 2-unit state `w`, there exists `u : ℂ` with `‖u‖ = 1`
such that `‖w 0 + u * w 1‖² = registerPower w − 2 * cartesianEnergy (pairBond u) w ≥ registerPower w`.
(Does not claim a local physical rule learns `u`.) -/
theorem exists_phase_aligned_unit (w : Fin 2 → ℂ) :
    ∃ u : ℂ, ‖u‖ = 1 ∧
      ‖w 0 + u * w 1‖ ^ 2 = registerPower w - 2 * cartesianEnergy (pairBond u) w ∧
      registerPower w ≤ ‖w 0 + u * w 1‖ ^ 2 := by
  by_cases h0 : w 0 = 0
  · refine ⟨1, norm_one, ?_⟩
    have h := phase_aligned_sum_recovers_power w 1 norm_one (by simp [h0])
    exact ⟨h.1, h.2.2⟩
  · by_cases h1 : w 1 = 0
    · refine ⟨1, norm_one, ?_⟩
      have h := phase_aligned_sum_recovers_power w 1 norm_one (by simp [h1])
      exact ⟨h.1, h.2.2⟩
    · set u : ℂ := (w 0 / (‖w 0‖ : ℂ)) * ((starRingEnd ℂ) (w 1) / (‖w 1‖ : ℂ))
      have hn0 : ‖w 0‖ ≠ 0 := norm_ne_zero_iff.mpr h0
      have hn1 : ‖w 1‖ ≠ 0 := norm_ne_zero_iff.mpr h1
      have hu : ‖u‖ = 1 := by
        simp only [u, norm_mul, norm_div, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (norm_nonneg _),
          Complex.norm_conj]
        rw [div_self hn0, div_self hn1, one_mul]
      have halign : ((starRingEnd ℂ) (w 0) * (u * w 1)).re = ‖w 0‖ * ‖w 1‖ := by
        have hcalc : (starRingEnd ℂ) (w 0) * (u * w 1) = ((‖w 0‖ * ‖w 1‖ : ℝ) : ℂ) := by
          have hc0 : (starRingEnd ℂ) (w 0) * w 0 = ((‖w 0‖ ^ 2 : ℝ) : ℂ) := by
            rw [Complex.conj_mul', Complex.ofReal_pow]
          have hc1 : (starRingEnd ℂ) (w 1) * w 1 = ((‖w 1‖ ^ 2 : ℝ) : ℂ) := by
            rw [Complex.conj_mul', Complex.ofReal_pow]
          have hcn0 : (‖w 0‖ : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hn0
          have hcn1 : (‖w 1‖ : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hn1
          have hrearr : (starRingEnd ℂ) (w 0) * (u * w 1)
              = (((starRingEnd ℂ) (w 0) * w 0) / (‖w 0‖ : ℂ)) * (((starRingEnd ℂ) (w 1) * w 1) / (‖w 1‖ : ℂ)) := by
            simp only [u]; ring
          rw [hrearr, hc0, hc1]
          push_cast
          field_simp [hcn0, hcn1]
        rw [hcalc, Complex.ofReal_re]
      have h := phase_aligned_sum_recovers_power w u hu halign
      exact ⟨u, hu, h.1, h.2.2⟩

/-! ## Registered nodes -/

def node_drivenLighting_phi_eq_neg_landauGain : NodeMeta :=
  { decl := ``drivenLighting_phi_eq_neg_landauGain, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: radial phase-aligned slice (g = s = 1, μ = −1/5 − I) of SpineStuartLandau.landauGain; adds a spine edge for DrivenLighting.phi without re-rooting downstream mathematics nodes"],
    title := "BRIDGE EDGE (DrivenLighting ↔ Spine): DrivenLighting.phi I r equals minus SpineStuartLandau.landauGain (−1/5 − I) 1 1 (r²) · r",
    paper := "SpineOrganismBridge.lean; DrivenLighting.lean; SpineStuartLandau.lean" }

def node_softCeiling_step_eq_linear_sl : NodeMeta :=
  { decl := ``softCeiling_step_eq_linear_sl, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: degenerate linear Landau gain (g_cubic = s_quintic = 0, g_ch + lam > 0); leaky integrator, not a nonlinear Hopf/bistable oscillator"],
    title := "BRIDGE EDGE (SoftCeilingBank ↔ linear Landau): for g_ch + lam > 0, SoftCeilingBank.step equals an Euler step of the degenerate linear Landau gain μ = −(g_ch + lam) driven by g_ch · v",
    paper := "SpineOrganismBridge.lean; SoftCeilingBank.lean; SpineStuartLandau.lean" }

def node_settledLattice_clr_eq_spine : NodeMeta :=
  { decl := ``settledLattice_clr_eq_spine, rung := 0, kind := .proven, root := .rooted,
    title := "SPINE CLR IDENTIFICATION: Spine.clr η (1/r) Δφ k = clrDrift η r (cos Δφ) k (algebraic bridge from Spine.clr_eq_clrDrift)",
    paper := "SpineOrganismBridge.lean; SettledLattice.lean; Spine.lean" }

def node_spine_clr_death_line : NodeMeta :=
  { decl := ``spine_clr_death_line, rung := 0, kind := .proven, root := .rooted,
    title := "SPINE CLR DEATH LINE: for cos Δφ ≤ 4/r, Spine.clr η (1/r) Δφ k < 0 at every k > 0 (transports SettledLattice death line onto Spine A_K)",
    paper := "SpineOrganismBridge.lean; SettledLattice.lean" }

def node_spine_clr_resting_existsUnique_iff : NodeMeta :=
  { decl := ``spine_clr_resting_existsUnique_iff, rung := 0, kind := .proven, root := .rooted,
    title := "SPINE CLR RESTING COUPLING: Spine.clr η (1/r) Δφ has a unique positive rest coupling iff cos Δφ > 4/r",
    paper := "SpineOrganismBridge.lean; SettledLattice.lean" }

def node_cartesianEnergy_pairBond : NodeMeta :=
  { decl := ``cartesianEnergy_pairBond, rung := 0, kind := .proven, root := .rooted,
    title := "HOME INTERNAL BOND ENERGY: SpineGauge.cartesianEnergy (pairBond u) w = −Re(conj(w 0) · (u * w 1)) (equals d = 1 MotherPrimitive.motherEnergy)",
    paper := "SpineOrganismBridge.lean; SpineGauge.lean; MotherSpine.lean" }

def node_monopole_normSq_eq_spine : NodeMeta :=
  { decl := ``monopole_normSq_eq_spine, rung := 0, kind := .proven, root := .rooted,
    title := "MUTE HOME (general identity): for arbitrary amplitudes, ‖w 0 + w 1‖² = registerPower w − 2 · SpineGauge.cartesianEnergy (pairBond 1) w and monopole + dipole powers sum to 2 · registerPower w",
    paper := "SpineOrganismBridge.lean; DESIGN 11.358" }

def node_mute_home_iff_bond_max : NodeMeta :=
  { decl := ``mute_home_iff_bond_max, rung := 0, kind := .proven, root := .rooted,
    title := "MUTE HOME (exact criterion): a 2-unit home's monopole channel vanishes (w 0 + w 1 = 0) iff its internal ferromagnetic bond energy cartesianEnergy (pairBond 1) w sits at its antiferromagnetic maximum registerPower w / 2",
    paper := "SpineOrganismBridge.lean; DESIGN 11.358" }

def node_mute_home_above_threshold : NodeMeta :=
  { decl := ``mute_home_above_threshold, rung := 0, kind := .proven, root := .rooted,
    title := "MUTE HOME (lit above threshold): at w 1 = −w 0 with registerPower w > θ, the home is lit above θ, its ferromagnetic bond energy hits registerPower w / 2, its monopole sum vanishes identically, and the dipole carries 2 · registerPower w",
    paper := "SpineOrganismBridge.lean; DESIGN 11.358" }

def node_monopole_ratio_of_state_alignment : NodeMeta :=
  { decl := ``monopole_ratio_of_state_alignment, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: state alignment α_state at equal amplitudes r; linking DESIGN 11.358 key alignment to state alignment requires additional dynamical assumptions not proved here"],
    title := "MUTE HOME (state-alignment fall-off): at equal amplitudes r > 0, ‖w 0 + w 1‖² / registerPower w = 1 − 2 · cartesianEnergy (pairBond 1) w / registerPower w = 1 + α_state",
    paper := "SpineOrganismBridge.lean; DESIGN 11.358" }

def node_exists_phase_aligned_unit : NodeMeta :=
  { decl := ``exists_phase_aligned_unit, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: rotates one unit's readout weight (not a body gauge transformation); does not claim a local physical rule learns u"],
    title := "MUTE HOME (phase-aligned readout existence): for every 2-unit state w, there exists a unit phase u with ‖w 0 + u * w 1‖² = registerPower w − 2 · cartesianEnergy (pairBond u) w ≥ registerPower w",
    paper := "SpineOrganismBridge.lean; DESIGN 11.358" }

end Foundation.Rung0.SpineOrganismBridge
