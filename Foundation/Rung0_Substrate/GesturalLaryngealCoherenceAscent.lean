/-
Rung 0 (substrate) — PHASE 3A COUPLED GESTURAL-LARYNGEAL COHERENCE ASCENT &
PASSIVE STANDING-WAVE VOCAL-CONE READOUT LAWS.

Companion Lean 4 formalization for Phase 3A (Coupled Articulatory-Gesture Planning Oscillators,
Critically Damped Standing-Wave LSF Tube Dynamics, Aerodynamic Transglottal Voicing & Pitch,
Circular-Mean Speaker Glottal Phase Invariance, and Living `Spine.clr` Vocal-Cone Waveguide Closure —
ZERO neural networks, ZERO backpropagation, ZERO frame-index replay).

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta + Rung-0 modules only, zero `sorry`,
standard Lean axioms `[propext, Classical.choice, Quot.sound]` only):

1. **HEADLINE (`root := .rooted` via `JointCoherenceAscent` & `Spine.clr`) — Coupled Gestural
   Planning-Phase Coherence Ascent (`gestural_phase_coherence_ascent_law`):**
   - For any finite gestural planning graph `g : BondGraph n m` with target relative phase offsets
     `δ : Fin n → ℝ` (encoding in-phase onset–vowel and anti-phase vowel–coda coordination) and
     plastic couplings `K` obeying the spine's `CLR` (`dK_e/dt = clrDrift η r (cos Δ_e) K_e`),
     Free Gestural Coherence Capital
       `F_gest(θ, K) = ∑_e K_e cos((θ_{src e} − θ_{dst e}) − (δ_{src e} − δ_{dst e})) − ∑_e U_r(K_e)`
     obeys exact non-negative joint ascent `dF_gest/dt = ∑_i (∂H/∂θ_i)² + ∑_e η R₀(K_e)(U' − cos Δ_e)² ≥ 0`
     with no timescale separation and no frozen alignment!
   - Smooth gestural activation `gestAct κ θ δ = exp(κ (cos(θ − δ) − 1))` lies strictly in `(0, 1]`
     and attains `1` identically at phase alignment `θ = δ`.

2. **Strict LSF Convex Interlacing & Critically Damped 2nd-Order Articulatory Lyapunov Law
   (`lsf_convex_interlacing_and_articulatory_lyapunov_law`, `root := .mathematics`):**
   - Every convex blend of strictly ordered Line Spectral Frequency (standing-wave resonance) phase
     vectors `0 < ω^(k)_0 < … < ω^(k)_{P-1} < π` strictly preserves ordering in `(0, π)` (guarantees
     unconditional passive Kelly-Lochbaum realizability and single-peak formant gliding rather than
     log-spectral double-peak cross-fading).
   - Every critically damped second-order articulator `q'' + 2 ω q' + ω² (q − q*) = 0` (`ω > 0`)
     strictly dissipates mechanical Lyapunov energy `E(t) = (1/2) v² + (1/2) ω² (q − q*)²` at exact
     rate `dE/dt = −2 ω v² ≤ 0`.

3. **Aerodynamic Transglottal Voicing & Coupled Laryngeal Pitch Law
   (`aerodynamic_transglottal_voicing_and_pitch_law`, `root := .mathematics`):**
   - For subglottal lung pressure `P > 0`, oral constriction `c ∈ [0, 1]`, supraglottal back-pressure
     `P_oral = P c²`, transglottal drop `ΔP = P (1 − c²)`, glottal aperture `a ≥ 0`, and laryngeal
     tension `f`:
     * `0 ≤ ΔP ≤ P`; full oral stop closure (`c = 1`) forces `ΔP = 0` and halts aerodynamic voicing
       automatically (`aeroVoicing = 0`) without a disconnected phone clock;
     * open vowels (`c = 0`) deliver full pressure drop `ΔP = P` and strictly positive voicing in `(0, 1)`;
     * voicing is monotonically non-increasing in glottal abduction `a`;
     * coupled pitch `F₀ = F_base exp(f + α_P ΔP)` is strictly positive and strictly increasing in both
       laryngeal tension `f` and transglottal pressure `ΔP`.

4. **HEADLINE (`root := .rooted` via `Spine.clr`) — Circular-Mean Glottal Phase Wrapping Invariance
   & Living Vocal-Cone Waveguide Closure (`circular_glottal_phase_and_cone_waveguide_law`):**
   - Shifting any subset of observed harmonic glottal phases by arbitrary integer multiples `2π n_u`
     leaves the circular resultant `(∑ cos φ_u, ∑ sin φ_u)` and its complex argument identically
     invariant, with resultant norm bounded by `N` (`circCosSum² + circSinSum² ≤ N²`).
   - Composes directly with `living_language_to_vocal_clifford_clr_law` (`Spine.clr` reduction,
     poised Kelvin-Voigt glide/corner separation, exact Parseval loudness balance, and unconditional
     Schur-Cohn waveguide passivity `|tanh(lar m / 2)| < 1`).

HARD BOUNDARY (do not round up):
- Proves exact deterministic coherence-ascent, interlacing, Lyapunov, aerodynamic-bound, circular-phase,
  and passive waveguide theorems under their stated dynamical premises.
- Empirical speech intelligibility, prosodic naturalness, and blind human ratings remain empirical tests.
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.JointCoherenceAscent
import Foundation.Rung0_Substrate.LanguageVocalManifoldAlignment

open scoped BigOperators Matrix
open Finset Real Foundation.Meta

namespace Foundation.Rung0.GesturalLaryngealCoherenceAscent

open Foundation.Rung0.JointCoherenceAscent
open Foundation.Rung0.LanguageVocalManifoldAlignment
open Foundation.Rung0.InertialLivingTrajectoryReadout
open Foundation.Rung0.SmoothManifoldTrajectoryReadout
open Foundation.Rung0.ContinuousWaveguideMouthLaws
open Foundation.Rung0.CoupledVocalManifoldBridge

noncomputable section

/-! ## Section 1: Coupled Gestural Planning-Phase Coherence Ascent (`Spine.clr` / `JointCoherenceAscent`) -/

/-- Relative phase difference with target gestural offset `δ` (`θ_src − θ_dst − (δ_src − δ_dst)`). -/
def gestBondDiff {n m : ℕ} (g : BondGraph n m) (δ θ : Fin n → ℝ) (e : Fin m) : ℝ :=
  bondDiff g (fun i => θ i - δ i) e

/-- Free Gestural Coherence Capital `F_gest(θ, K) = ∑_e K_e cos(Δθ_e − Δδ_e) − ∑_e U_r(K_e)`. -/
def gestFreeCapital {n m : ℕ} (g : BondGraph n m) (δ : Fin n → ℝ) (r : ℝ)
    (θ : Fin n → ℝ) (k : Fin m → ℝ) : ℝ :=
  freeCapital g r (fun i => θ i - δ i) k

/-- Phase gradient of gestural coupling energy with target phase offsets `δ`. -/
def gestPhaseGrad {n m : ℕ} (g : BondGraph n m) (δ : Fin n → ℝ)
    (θ : Fin n → ℝ) (k : Fin m → ℝ) (i : Fin n) : ℝ :=
  phaseGrad g (fun j => θ j - δ j) k i

/-- Smooth von Mises gestural activation envelope `exp(κ (cos(θ − δ) − 1)) ∈ (0, 1]`. -/
def gestActivation (κ θ δ : ℝ) : ℝ :=
  Real.exp (κ * (Real.cos (θ - δ) - 1))

/-- **Theorem 1 (`root := .rooted`) — Coupled Gestural Planning-Phase Coherence Ascent & Activation Bounds:**
Under coupled planning-phase Kuramoto flow with target offsets `δ` and living bulk `CLR` plasticity
(`dK_e/dt = clrDrift η r (cos(Δθ_e − Δδ_e)) K_e`), Free Gestural Coherence Capital `F_gest` has exact
non-negative time derivative (both state flow and living bond adaptation contribute non-negatively),
and smooth gestural activation envelopes stay strictly bounded in `(0, 1]` with unit peak at `θ = δ`. -/
theorem gestural_phase_coherence_ascent_law {n m : ℕ}
    (g : BondGraph n m) (δ : Fin n → ℝ) (η r : ℝ) (hη : 0 ≤ η) (hr : r ≠ 0)
    (θ : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ) (t : ℝ)
    (hpos : ∀ e, 0 < k t e)
    (hθ : ∀ i, HasDerivAt (fun s => θ s i) (-gestPhaseGrad g δ (θ t) (k t) i) t)
    (hk : ∀ e, HasDerivAt (fun s => k s e)
      (clrDrift η r (Real.cos (gestBondDiff g δ (θ t) e)) (k t e)) t)
    (κ x δ₀ : ℝ) (hκ : 0 ≤ κ) :
    (HasDerivAt (fun s => gestFreeCapital g δ r (θ s) (k s))
        (∑ i, gestPhaseGrad g δ (θ t) (k t) i ^ 2 +
          ∑ e, clrMobility η (k t e) *
            (clrCostSlope r (k t e) - Real.cos (gestBondDiff g δ (θ t) e)) ^ 2) t ∧
      0 ≤ deriv (fun s => gestFreeCapital g δ r (θ s) (k s)) t) ∧
      (0 < gestActivation κ x δ₀ ∧ gestActivation κ x δ₀ ≤ 1 ∧ gestActivation κ δ₀ δ₀ = 1) := by
  have hψ : ∀ i, HasDerivAt (fun s => θ s i - δ i)
      (-phaseGrad g (fun j => θ t j - δ j) (k t) i) t := by
    intro i
    have hsub := (hθ i).sub_const (δ i)
    simpa [gestPhaseGrad] using hsub
  have hjca := joint_coherence_ascent g η r hη hr (fun s i => θ s i - δ i) k t hpos hψ hk
  refine ⟨?_, ?_⟩
  · simpa [gestFreeCapital, gestPhaseGrad, gestBondDiff] using hjca
  · unfold gestActivation
    refine ⟨Real.exp_pos _, ?_, ?_⟩
    · rw [Real.exp_le_one_iff]
      have hcos : Real.cos (x - δ₀) - 1 ≤ 0 := by linarith [Real.cos_le_one (x - δ₀)]
      exact mul_nonpos_of_nonneg_of_nonpos hκ hcos
    · simp

/-! ## Section 2: Strict LSF Convex Interlacing & Critically Damped 2nd-Order Articulatory Lyapunov Law -/

/-- Weighted convex combination of `M` Line Spectral Frequency standing-wave phase vectors. -/
def lsfBlend {M P : ℕ} (w : Fin M → ℝ) (ω : Fin M → Fin P → ℝ) (i : Fin P) : ℝ :=
  ∑ k : Fin M, w k * ω k i

/-- Mechanical Lyapunov energy `E = (1/2) v² + (1/2) ω² (q − q*)²` of a 2nd-order articulator. -/
def articulatorEnergy (ω q_star q v : ℝ) : ℝ :=
  (1 / 2 : ℝ) * v ^ 2 + (1 / 2 : ℝ) * ω ^ 2 * (q - q_star) ^ 2

/-- **Theorem 2 — Strict LSF Convex Interlacing Conservation & 2nd-Order Articulatory Energy Dissipation:**
1. Any convex blend of strictly ordered standing-wave LSF vectors in `(0, π)` strictly preserves
   ordering in `(0, π)` (guaranteeing passive waveguide realizability and smooth single-peak gliding).
2. Every critically damped 2nd-order articulator `q'' + 2 ω q' + ω² (q − q*) = 0` (`ω > 0`) dissipates
   mechanical Lyapunov energy at exact rate `−2 ω v² ≤ 0`. -/
theorem lsf_convex_interlacing_and_articulatory_lyapunov_law {M P : ℕ}
    (w : Fin M → ℝ) (hw_nn : ∀ k, 0 ≤ w k) (hw_sum : ∑ k : Fin M, w k = 1)
    (ω_lsf : Fin M → Fin P → ℝ)
    (hlo : ∀ k i, 0 < ω_lsf k i)
    (hhi : ∀ k i, ω_lsf k i < Real.pi)
    (hord : ∀ k (i j : Fin P), i < j → ω_lsf k i < ω_lsf k j)
    (ω_nat q_star : ℝ) (hω : 0 < ω_nat)
    (q v : ℝ → ℝ) (t : ℝ)
    (hq : HasDerivAt q (v t) t)
    (hv : HasDerivAt v (-2 * ω_nat * v t - ω_nat ^ 2 * (q t - q_star)) t) :
    ((∀ i : Fin P, 0 < lsfBlend w ω_lsf i ∧ lsfBlend w ω_lsf i < Real.pi) ∧
      (∀ i j : Fin P, i < j → lsfBlend w ω_lsf i < lsfBlend w ω_lsf j)) ∧
      (HasDerivAt (fun s => articulatorEnergy ω_nat q_star (q s) (v s))
          (-2 * ω_nat * (v t) ^ 2) t ∧
        deriv (fun s => articulatorEnergy ω_nat q_star (q s) (v s)) t ≤ 0) := by
  have hex_pos : ∃ k₀ : Fin M, 0 < w k₀ := by
    by_contra hall
    push Not at hall
    have hz : ∀ k : Fin M, w k = 0 := fun k => le_antisymm (hall k) (hw_nn k)
    have hs : ∑ k : Fin M, w k = 0 := Finset.sum_eq_zero fun k _ => hz k
    linarith
  rcases hex_pos with ⟨k₀, hk₀⟩
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · intro i
    refine ⟨?_, ?_⟩
    · unfold lsfBlend
      exact Finset.sum_pos' (fun k _ => mul_nonneg (hw_nn k) (le_of_lt (hlo k i)))
        ⟨k₀, Finset.mem_univ k₀, mul_pos hk₀ (hlo k₀ i)⟩
    · unfold lsfBlend
      have hlt : ∑ k : Fin M, w k * ω_lsf k i < ∑ k : Fin M, w k * Real.pi := by
        refine Finset.sum_lt_sum (fun k _ => mul_le_mul_of_nonneg_left (le_of_lt (hhi k i)) (hw_nn k))
          ⟨k₀, Finset.mem_univ k₀, mul_lt_mul_of_pos_left (hhi k₀ i) hk₀⟩
      rw [← Finset.sum_mul, hw_sum, one_mul] at hlt
      exact hlt
  · intro i j hij
    unfold lsfBlend
    exact Finset.sum_lt_sum (fun k _ => mul_le_mul_of_nonneg_left (le_of_lt (hord k i j hij)) (hw_nn k))
      ⟨k₀, Finset.mem_univ k₀, mul_lt_mul_of_pos_left (hord k₀ i j hij) hk₀⟩
  · have hv2 : HasDerivAt (fun s => (1 / 2 : ℝ) * (v s) ^ 2)
        ((1 / 2 : ℝ) * (2 * (v t) ^ 1 * (-2 * ω_nat * v t - ω_nat ^ 2 * (q t - q_star)))) t :=
      (hv.pow 2).const_mul (1 / 2 : ℝ)
    have hq_sub : HasDerivAt (fun s => q s - q_star) (v t) t := hq.sub_const q_star
    have hq2 : HasDerivAt (fun s => (1 / 2 : ℝ) * ω_nat ^ 2 * (q s - q_star) ^ 2)
        ((1 / 2 : ℝ) * ω_nat ^ 2 * (2 * (q t - q_star) ^ 1 * v t)) t :=
      (hq_sub.pow 2).const_mul ((1 / 2 : ℝ) * ω_nat ^ 2)
    have hsum := hv2.add hq2
    have hd : HasDerivAt (fun s => articulatorEnergy ω_nat q_star (q s) (v s))
        (-2 * ω_nat * (v t) ^ 2) t := by
      unfold articulatorEnergy
      convert hsum using 1
      ring
    refine ⟨hd, ?_⟩
    rw [hd.deriv]
    nlinarith [sq_nonneg (v t)]

/-! ## Section 3: Aerodynamic Transglottal Voicing & Coupled Laryngeal Pitch Law -/

/-- Transglottal pressure drop `ΔP = P − P c² = P (1 − c²)` across vocal folds under oral constriction `c`. -/
def transglottalPressure (P c : ℝ) : ℝ :=
  P * (1 - c ^ 2)

/-- Smooth aerodynamic voicing activation `ΔP / (ΔP + P_th + γ_a a²) ∈ [0, 1)`. -/
def aeroVoicing (ΔP P_th γ_a a : ℝ) : ℝ :=
  ΔP / (ΔP + P_th + γ_a * a ^ 2)

/-- Coupled physiological pitch `F₀ = F_base exp(f + α_P ΔP)` locked to tension `f` and pressure `ΔP`. -/
def coupledPitch (F_base f α_P ΔP : ℝ) : ℝ :=
  F_base * Real.exp (f + α_P * ΔP)

/-- **Theorem 3 — Aerodynamic Transglottal Voicing & Coupled Laryngeal Pitch Bounds:**
1. Transglottal pressure stays in `[0, P]`, vanishes identically at full stop closure `c = 1`
   (automatically halting voicing with zero hard phone clock), and equals `P` on open vowels `c = 0`.
2. Aerodynamic voicing stays strictly in `[0, 1)`, is strictly positive on open vowels, and decreases
   monotonically with glottal abduction `a`.
3. Coupled physiological pitch is strictly positive and strictly increasing in both laryngeal tension
   `f` and transglottal pressure drop `ΔP`. -/
theorem aerodynamic_transglottal_voicing_and_pitch_law
    (P c P_th γ_a a₁ a₂ F_base f₁ f₂ α_P : ℝ)
    (hP : 0 < P) (hc0 : 0 ≤ c) (hc1 : c ≤ 1)
    (hPth : 0 < P_th) (hγ : 0 ≤ γ_a) (ha1 : 0 ≤ a₁) (ha12 : a₁ ≤ a₂)
    (hFb : 0 < F_base) (hf12 : f₁ < f₂) (hα : 0 < α_P) :
    (0 ≤ transglottalPressure P c ∧ transglottalPressure P c ≤ P) ∧
      (transglottalPressure P 1 = 0 ∧ aeroVoicing (transglottalPressure P 1) P_th γ_a a₁ = 0) ∧
      (transglottalPressure P 0 = P ∧ 0 < aeroVoicing (transglottalPressure P 0) P_th γ_a a₁) ∧
      (0 ≤ aeroVoicing (transglottalPressure P c) P_th γ_a a₁ ∧
        aeroVoicing (transglottalPressure P c) P_th γ_a a₁ < 1) ∧
      (aeroVoicing (transglottalPressure P c) P_th γ_a a₂ ≤
        aeroVoicing (transglottalPressure P c) P_th γ_a a₁) ∧
      (0 < coupledPitch F_base f₁ α_P (transglottalPressure P c) ∧
        coupledPitch F_base f₁ α_P (transglottalPressure P c) <
          coupledPitch F_base f₂ α_P (transglottalPressure P c) ∧
        (∀ ΔP₁ ΔP₂ : ℝ, ΔP₁ < ΔP₂ →
          coupledPitch F_base f₁ α_P ΔP₁ < coupledPitch F_base f₁ α_P ΔP₂)) := by
  have hc2_nn : 0 ≤ c ^ 2 := sq_nonneg c
  have hc2_le : c ^ 2 ≤ 1 := by nlinarith
  have hdP_nn : 0 ≤ transglottalPressure P c := by
    unfold transglottalPressure; nlinarith
  have hdP_le : transglottalPressure P c ≤ P := by
    unfold transglottalPressure; nlinarith
  have hden1 : 0 < transglottalPressure P c + P_th + γ_a * a₁ ^ 2 := by
    have : 0 ≤ γ_a * a₁ ^ 2 := mul_nonneg hγ (sq_nonneg a₁)
    linarith
  have hden12 : transglottalPressure P c + P_th + γ_a * a₁ ^ 2 ≤
      transglottalPressure P c + P_th + γ_a * a₂ ^ 2 := by
    have ha_sq : a₁ ^ 2 ≤ a₂ ^ 2 := by nlinarith
    have : γ_a * a₁ ^ 2 ≤ γ_a * a₂ ^ 2 := mul_le_mul_of_nonneg_left ha_sq hγ
    linarith
  refine ⟨⟨hdP_nn, hdP_le⟩, ?_, ?_, ?_, ?_, ?_⟩
  · unfold transglottalPressure aeroVoicing; simp
  · refine ⟨by unfold transglottalPressure; ring, ?_⟩
    unfold transglottalPressure aeroVoicing
    have hden0 : 0 < P * (1 - 0 ^ 2) + P_th + γ_a * a₁ ^ 2 := by
      have : 0 ≤ γ_a * a₁ ^ 2 := mul_nonneg hγ (sq_nonneg a₁)
      nlinarith
    exact div_pos (by nlinarith) hden0
  · refine ⟨div_nonneg hdP_nn (le_of_lt hden1), ?_⟩
    unfold aeroVoicing
    rw [div_lt_one hden1]
    have : 0 ≤ γ_a * a₁ ^ 2 := mul_nonneg hγ (sq_nonneg a₁)
    linarith
  · unfold aeroVoicing
    exact div_le_div_of_nonneg_left hdP_nn hden1 hden12
  · unfold coupledPitch
    refine ⟨mul_pos hFb (Real.exp_pos _), ?_, ?_⟩
    · exact mul_lt_mul_of_pos_left (Real.exp_lt_exp.mpr (by linarith)) hFb
    · intro ΔP₁ ΔP₂ hΔ
      exact mul_lt_mul_of_pos_left (Real.exp_lt_exp.mpr (by nlinarith)) hFb

/-! ## Section 4: Circular-Mean Glottal Phase Invariance & Unified Living Cone Waveguide Closure -/

/-- Real (cosine) sum of observed harmonic glottal phases on `S¹`. -/
def circCosSum {N : ℕ} (φ : Fin N → ℝ) : ℝ := ∑ u : Fin N, Real.cos (φ u)

/-- Imaginary (sine) sum of observed harmonic glottal phases on `S¹`. -/
def circSinSum {N : ℕ} (φ : Fin N → ℝ) : ℝ := ∑ u : Fin N, Real.sin (φ u)

/-- Complex circular resultant vector `∑_u exp(i φ_u) ∈ ℂ` (used for `Complex.arg` circular mean). -/
def circResultant {N : ℕ} (φ : Fin N → ℝ) : ℂ := ⟨circCosSum φ, circSinSum φ⟩

/-- **Theorem 4 (`root := .rooted` via `Spine.clr`) — Circular-Mean Glottal Phase Wrapping Invariance &
Unified Living Vocal-Cone Waveguide Closure:**
1. Shifting any utterance's observed glottal phase by any integer multiple `2π n_u` leaves the circular
   resultant and circular-mean phase `Complex.arg (circResultant φ)` identically invariant, with
   squared resultant magnitude bounded by `N²`.
2. Composes with `living_language_to_vocal_clifford_clr_law` so every gestural-laryngeal trajectory
   rendered through the `2048`-D Vocal Cone obeys exact `Spine.clr` glide/corner separation, exact
   Parseval loudness conservation, and unconditional Schur-Cohn waveguide passivity (`|tanh(lar/2)| < 1`). -/
theorem circular_glottal_phase_and_cone_waveguide_law {N D M : ℕ}
    (φ : Fin N → ℝ) (n_wrap : Fin N → ℤ)
    (η α β₂ K_visc : ℝ) (hη : 0 < η) (hα : 0 < α) (hβ₂ : 0 < β₂) (hKv : 0 < K_visc)
    (Q_LV Q_s : Matrix (Fin D) (Fin D) ℝ)
    (hQLV : Q_LVᵀ * Q_LV = 1) (hQs : Q_sᵀ * Q_s = 1)
    (r_p r_c r_n : ℝ) (hrp : 0 < r_p) (hrc : 0 < r_c) (hrn : 0 < r_n)
    (u_p u_c u_n : Fin D → ℝ)
    (hup : 0 < u_p ⬝ᵥ u_p) (huc : 0 < u_c ⬝ᵥ u_c) (hun : 0 < u_n ⬝ᵥ u_n)
    (c_corner c_glide : ℝ) (hcc : 0 < c_corner) (hgap : c_corner < c_glide)
    (ℓ_rms g_H : ℝ) (hgH : 0 < g_H) (lar : Fin M → ℝ) :
    (circResultant (fun u => φ u + (n_wrap u : ℝ) * (2 * Real.pi)) = circResultant φ ∧
      Complex.arg (circResultant (fun u => φ u + (n_wrap u : ℝ) * (2 * Real.pi))) =
        Complex.arg (circResultant φ) ∧
      circCosSum φ ^ 2 + circSinSum φ ^ 2 ≤ (N : ℝ) ^ 2) ∧
      (∀ r : ℝ, 4 / c_glide < r → r ≤ 4 / c_corner →
        (∀ K, vocalCLR_U1 η r 1 K = Spine.clr η (1 / r) 0 K) ∧
        ((∃! K, 0 < K ∧ vocalCLR_U1 η r c_glide K = 0) ∧
          (∃! K, 0 < K ∧ vocalCLR_SU2 η r c_glide K = 0)) ∧
        (∀ K, 0 < K → vocalCLR_U1 η r c_corner K < 0 ∧ vocalCLR_SU2 η r c_corner K < 0)) ∧
      (Real.exp (2 * balancedExcitationLogGain ℓ_rms g_H) * g_H = Real.exp (2 * ℓ_rms)) ∧
      (∀ m : Fin M, |larToRefl (lar m)| < 1 ∧ 0 < 1 - larToRefl (lar m) ^ 2) := by
  have hwrap : circResultant (fun u => φ u + (n_wrap u : ℝ) * (2 * Real.pi)) = circResultant φ := by
    unfold circResultant circCosSum circSinSum
    congr 1
    · refine Finset.sum_congr rfl fun u _ => Real.cos_add_int_mul_two_pi (φ u) (n_wrap u)
    · refine Finset.sum_congr rfl fun u _ => Real.sin_add_int_mul_two_pi (φ u) (n_wrap u)
  have hbound : circCosSum φ ^ 2 + circSinSum φ ^ 2 ≤ (N : ℝ) ^ 2 := by
    -- By Cauchy-Schwarz: (∑ cos)² + (∑ sin)² ≤ N ∑ (cos² + sin²) = N²
    have hc_cs : (∑ u : Fin N, (1 : ℝ) * Real.cos (φ u)) ^ 2 ≤
        (∑ _u : Fin N, (1 : ℝ) ^ 2) * (∑ u : Fin N, Real.cos (φ u) ^ 2) :=
      Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun _ => (1 : ℝ)) (fun u => Real.cos (φ u))
    have hs_cs : (∑ u : Fin N, (1 : ℝ) * Real.sin (φ u)) ^ 2 ≤
        (∑ _u : Fin N, (1 : ℝ) ^ 2) * (∑ u : Fin N, Real.sin (φ u) ^ 2) :=
      Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun _ => (1 : ℝ)) (fun u => Real.sin (φ u))
    have h1N : (∑ _u : Fin N, (1 : ℝ) ^ 2) = (N : ℝ) := by simp
    have htrig : ∑ u : Fin N, Real.cos (φ u) ^ 2 + ∑ u : Fin N, Real.sin (φ u) ^ 2 = (N : ℝ) := by
      rw [← Finset.sum_add_distrib]
      have hpt : ∀ u : Fin N, Real.cos (φ u) ^ 2 + Real.sin (φ u) ^ 2 = 1 :=
        fun u => Real.cos_sq_add_sin_sq (φ u)
      simp_rw [hpt]
      simp
    simp only [one_mul] at hc_cs hs_cs
    rw [h1N] at hc_cs hs_cs
    unfold circCosSum circSinSum
    nlinarith
  have hlv := living_language_to_vocal_clifford_clr_law η α β₂ K_visc hη hα hβ₂ hKv
    Q_LV Q_s hQLV hQs r_p r_c r_n hrp hrc hrn u_p u_c u_n hup huc hun c_corner c_glide hcc hgap
    ℓ_rms g_H hgH lar
  refine ⟨⟨hwrap, congrArg Complex.arg hwrap, hbound⟩, ?_, hlv.2.2.1, hlv.2.2.2⟩
  intro r hlo hhi
  have hr := hlv.2.1 r hlo hhi
  exact ⟨hr.1, hr.2.1, hr.2.2.2⟩

/-! ## Registered Foundation Nodes -/

def node_gestural_phase_coherence_ascent_law : NodeMeta :=
  { decl := ``gestural_phase_coherence_ascent_law, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: exact JointCoherenceAscent + Spine.clr monotonicity for coupled gestural planning phases with target offsets and bounded von Mises activations; speech perceptual naturalness remains empirical"],
    title := "Coupled gestural planning-phase Coherence Ascent: target-offset Free Gestural Capital F_gest ascends non-negatively under joint Kuramoto + CLR dynamics",
    paper := "GesturalLaryngealCoherenceAscent.lean; JointCoherenceAscent.lean" }

def node_lsf_convex_interlacing_and_articulatory_lyapunov_law : NodeMeta :=
  { decl := ``lsf_convex_interlacing_and_articulatory_lyapunov_law, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: Phase 3A strict LSF standing-wave interlacing under convex gestural blending and 2nd-order critically damped articulatory Lyapunov dissipation"],
    title := "Strict LSF standing-wave convex interlacing conservation in (0, pi) and critically damped 2nd-order articulatory oscillator Lyapunov dissipation",
    paper := "GesturalLaryngealCoherenceAscent.lean" }

def node_aerodynamic_transglottal_voicing_and_pitch_law : NodeMeta :=
  { decl := ``aerodynamic_transglottal_voicing_and_pitch_law, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: Phase 3A coupled aerodynamic transglottal pressure drop, automatic stop-closure voicing halt, abduction monotonicity, and tension-pressure pitch positivity"],
    title := "Aerodynamic transglottal voicing bounds (automatic stop-closure halt, abduction monotonicity) and coupled laryngeal pitch positivity",
    paper := "GesturalLaryngealCoherenceAscent.lean" }

def node_circular_glottal_phase_and_cone_waveguide_law : NodeMeta :=
  { decl := ``circular_glottal_phase_and_cone_waveguide_law, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: exact 2*pi wrapping invariance and resultant bound of circular-mean glottal phase composed with Spine.clr-rooted living Kelvin-Voigt cone readout and passive waveguide closure; perceptual quality remains empirical"],
    title := "Circular-mean speaker glottal phase 2*pi-wrapping invariance composed with Spine.clr-rooted living vocal-cone waveguide closure",
    paper := "GesturalLaryngealCoherenceAscent.lean; LanguageVocalManifoldAlignment.lean" }

end

end Foundation.Rung0.GesturalLaryngealCoherenceAscent
