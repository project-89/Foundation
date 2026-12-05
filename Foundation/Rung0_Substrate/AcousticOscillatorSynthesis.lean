/-
Rung 0 (substrate) — Mathematical Foundations of Zero-NN Coupled-Oscillator Speech Synthesis:
1. Kelly–Lochbaum Acoustic Scattering Passivity & Log-Area-Ratio (LAR) Bijectivity
2. Driven Coupled-Oscillator Action (Euler–Lagrange / MLPG): Global Existence, Strict Uniqueness,
   Exact Variance-Collapse Obstruction, and Coherence-Capital Variance Restoration
3. Exact Base ⊕ Fiber Affine Procrustes Speaker Adaptation (Rooted in `PlatonicProcrustes.lean`)
4. Exact `C¹` Continuous-Phase Multi-Harmonic Glottal Oscillation vs. Frame-Reset Phase Discontinuity

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta + PlatonicProcrustes only, zero `sorry`):
1. **Kelly–Lochbaum Acoustic Scattering Passivity & LAR Bijectivity:**
   - `tanh_half_eq_exp_sub_div_add`, `abs_tanh_half_lt_one`, `tanh_half_log_area_ratio`,
     `tanh_half_larOfRefl`, `larOfRefl_tanh_half`:
     Unconstrained Log-Area-Ratio parameters `ℓ ∈ ℝ` map bijectively via `k = tanh(ℓ / 2)` onto
     strictly passive reflection coefficients `k ∈ (-1, 1)`, matching the exact physical area-ratio
     reflection law `(A₁ - A₀) / (A₁ + A₀)` when `ℓ = log(A₁ / A₀)`.
   - `kelly_lochbaum_junction_flux_conservation`:
     Every physical Kelly–Lochbaum acoustic junction `f_{m+1} = (1 + k) f_m - k b_{m+1}`,
     `b_m = k f_m + (1 - k) b_{m+1}` satisfies the exact impedance-weighted wave-flux law
     `(1 - k) (f_{m+1}² - b_{m+1}²) = (1 + k) (f_m² - b_m²)`.
   - `kelly_lochbaum_chain_power_conservation` (pressure-wave form, `k_m = (A_m - A_{m+1})/(A_m + A_{m+1})`)
     and `kelly_lochbaum_chain_velocity_power_conservation` (volume-velocity form,
     `r_m = (A_{m+1} - A_m)/(A_{m+1} + A_m)`):
     Across an arbitrary `M`-segment vocal tract with positive cross-sectional areas `A_m > 0`,
     net acoustic power telescopes identically from glottis to lips:
     `A_M (f_M² - b_M²) = A_0 (f_0² - b_0²)` (pressure waves) and
     `A_M⁻¹ (f_M² - b_M²) = A_0⁻¹ (f_0² - b_0²)` (volume-velocity waves).
   - `passive_lip_boundary_dissipates_energy` & `kelly_lochbaum_passive_chain_input_power_pos`:
     A strictly passive lip boundary `b_M = r_L f_M` (`|r_L| < 1`, `f_M ≠ 0`) strictly radiates
     positive acoustic power `A_M (f_M² - b_M²) > 0`, forcing positive glottal input power
     `A_0 (f_0² - b_0²) > 0` (`|b_0| < |f_0|`) across the delay-free scattering chain.
2. **Forward-Difference First-Order Driven Coupled-Oscillator Surrogate (`oscillatorAction`),
   Variance Collapse & Restoration:**
   - `oscillatorAction_add_eq`, `isOscillatorEquilibrium_iff_isGlobalMin`,
     `oscillatorAction_gap_of_equilibrium`, `oscillatorAction_strict_min_of_equilibrium`,
     `oscillatorEquilibrium_unique`, and `existsUnique_oscillator_minimizer`:
     For the first-order forward-difference scalar-`lam1` coupled-oscillator surrogate with
     strictly positive static anchor stiffnesses `lam0 t > 0`, nonnegative velocity coupling
     `lam1 ≥ 0`, target trajectory `μ`, and target velocity `v`, the action admits a UNIQUE global
     minimizer `x⋆`, characterized equivalently by Euler–Lagrange stationarity, with exact strictly
     positive quadratic gap `E(x) - E(x⋆) = Q(x - x⋆) > 0`.
   - `oscillator_equilibrium_preserves_mean`, `oscillator_variance_collapse_identity`, &
     `oscillator_variance_collapse`:
     For uniform stiffness `lam0 > 0`, velocity coupling `lam1 > 0`, and zero velocity prior (`v = 0`),
     any non-constant target trajectory `μ` satisfies exact mean preservation `x̄⋆ = μ̄`, the exact
     variance-dissipation identity
     `lam0 (V_μ - V_{x⋆}) = lam0 ∑ (μ_t - x⋆_t)² + 2 lam1 ∑ (x⋆_{i+1} - x⋆_i)²`,
     and strict empirical variance contraction `∑ (x⋆_t - x̄⋆)² < ∑ (μ_t - μ̄)²`.
   - `varianceRestored_mean`, `varianceRestored_centeredEnergy`,
     `varianceRestored_unit_sphere_invariant`, & `varianceRestored_cosine_invariant`:
     Coherence-capital rescaling `y_t = x̄ + √(V_target / V_x) (x_t - x̄)` preserves the exact mean,
     restores exact centered energy `V_target`, and leaves the centered unit-sphere direction and
     all centered cosine similarities strictly invariant.
3. **Exact Base ⊕ Fiber Affine Procrustes Speaker Adaptation (Rooted in `PlatonicProcrustes`):**
   - `affineMap_dist_sq_invariant` & `affineMap_centered_inner_invariant`:
     For every orthogonal matrix `Q ∈ O(d)` and speaker shift `b ∈ ℝ^d`, the affine adaptation map
     `x ↦ Q *ᵥ x + b` is an exact Euclidean isometry preserving all pairwise phonetic contrasts.
   - `affine_procrustes_centering_decoupling`:
     For any `n ≥ 1` aligned phoneme frames `A, B ∈ ℝ^(n×d)`, total squared adaptation loss splits
     orthogonally into centered fiber Procrustes loss plus `n` times the base centroid-shift penalty.
   - `affine_procrustes_optimal`, `exists_affine_procrustes_minimizer`, &
     `affine_procrustes_translation_strictly_optimal`:
     Combining centering decoupling with `PlatonicProcrustes.orthogonal_procrustes_optimal` and
     `PlatonicProcrustes.exists_orthogonal_procrustes_minimizer`, there exists a closed-form global
     minimizer `(Q⋆, b⋆)` with `Q⋆ ∈ O(d)` and `b⋆ = b̄ - Q⋆ *ᵥ ā` over ALL `(Q, b) ∈ O(d) × ℝ^d`.
4. **Exact `C¹` Continuous-Phase Multi-Harmonic Glottal Oscillator vs. Frame-Reset Discontinuity:**
   - `glottalPhase_hasDerivAt`, `glottalPhase_strictMono`, `glottalPhase_contDiff_one`:
     For any continuous strictly positive pitch curve `F0 : ℝ → ℝ`, cumulative phase
     `φ(t) = φ₀ + 2π ∫₀ᵗ F₀(τ) dτ` is strictly increasing and `C¹` with exact derivative `2π F₀(t)`.
   - `harmonicPhase_hasDerivAt`, `harmonicPartial_hasDerivAt`, `harmonicPartial_contDiff_one`,
     `multiHarmonicGlottal_contDiff_one`:
     Every harmonic partial `cos(k φ(t) + ψ)` and every finite `C¹`-amplitude multi-harmonic glottal
     source is `C¹` everywhere with exact instantaneous angular frequency `k · 2π F₀(t)`.
   - `frame_reset_boundary_jump_eq_two`, `frame_reset_not_continuousAt`, &
     `frame_reset_phase_discontinuity_witness`:
     Resetting phase to `0` at a frame boundary `t₁` where `φ(t₁) = π` produces an exact boundary
     amplitude jump `|cos(0) - cos(π)| = 2 ≠ 0` and breaks continuity (`¬ ContinuousAt · t₁`),
     contrasting with `C¹` continuity of the continuous-phase oscillator at the same boundary.

HARD BOUNDARY (do not round up):
- Proves exact deterministic algebraic, variational, geometric, and analytic laws of the simplified
  physical synthesizer substrate models defined below.
- In Family 1, `abs_tanh_half_lt_one` proves only `|tanh(ℓ / 2)| < 1` (open-interval reflection
  coefficients), NOT discrete-time IIR BIBO stability of a delayed digital lattice filter. The
  conservation laws model the delay-free 4-multiplier Kelly–Lochbaum scattering junction (distinct
  from 2-multiplier delayed runtime lattices, `tanh` soft-clipping, or reflecting-lip terminations).
  Sign conventions matter physically: for `f_{m+1} = (1 + k_m) f_m - k_m b_{m+1}` and
  `b_m = k_m f_m + (1 - k_m) b_{m+1}`, admittance/area-weighted power `A_m (f_m² - b_m²)` is
  conserved under pressure reflection `k_m = (A_m - A_{m+1}) / (A_m + A_{m+1})`, whereas
  impedance/inverse-area-weighted power `A_m⁻¹ (f_m² - b_m²)` is conserved under volume-velocity
  reflection `r_m = (A_{m+1} - A_m) / (A_{m+1} + A_m)`. Both laws are proved explicitly.
- In Family 2, `oscillatorAction` is the simplified forward-difference first-order scalar-`lam1`
  surrogate (uniform-stiffness variance collapse further assumes constant `lam0` and `v = 0`).
  Production MLPG uses per-frame stiffnesses, central first differences, second differences,
  boundary rows, and nonzero delta targets; its central-difference + second-difference transfer
  operator is formalized in `Foundation.Rung0_Substrate.AcousticFailureModesAndGeneralization`.
  Similarly, `varianceRestored` is exact scalar variance matching (distinct from clipped or
  span-tapered runtime GV post-filters).
- In Family 3, `IsOrthogonal Q` ranges over the full unweighted orthogonal group `O(d)` (including
  reflections `det Q = -1`), inheriting the scope of `Foundation.Rung0.PlatonicProcrustes`; it does
  not model weighted centering, polar regularization, clipped scaling, or VTLN frequency warps.
- In Family 4, `multiHarmonicGlottal` uses static per-harmonic phase offsets `ψ_h`; time-varying
  Catmull–Rom harmonic phase splines are outside theorem scope.
- Does NOT claim perceptual MOS scores or empirical intelligibility metrics.
- `NodeMeta.imports` flags external modelling correspondences honestly on nodes whose titles invoke
  physical or acoustic interpretations beyond pure algebra.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.PlatonicProcrustes

namespace Foundation.Rung0.AcousticOscillatorSynthesis

open Foundation.Meta Finset Matrix Foundation.Rung0.PlatonicProcrustes

/-! ## 1. Kelly–Lochbaum Acoustic Scattering Passivity & LAR Bijectivity -/

section KellyLochbaum

/-- Inverse of the Log-Area-Ratio map `ℓ ↦ tanh(ℓ / 2)` on `(-1, 1)`:
`larOfRefl k = log((1 + k) / (1 - k))`. -/
noncomputable def larOfRefl (k : ℝ) : ℝ :=
  Real.log ((1 + k) / (1 - k))

/-- Exact exponential-ratio representation of `Real.tanh (ℓ / 2)`:
`tanh(ℓ / 2) = (exp ℓ - 1) / (exp ℓ + 1)`. -/
theorem tanh_half_eq_exp_sub_div_add (ℓ : ℝ) :
    Real.tanh (ℓ / 2) = (Real.exp ℓ - 1) / (Real.exp ℓ + 1) := by
  rw [Real.tanh_eq_sinh_div_cosh, Real.sinh_eq, Real.cosh_eq]
  have hden1 : Real.exp (ℓ / 2) + Real.exp (-(ℓ / 2)) ≠ 0 :=
    ne_of_gt (add_pos (Real.exp_pos _) (Real.exp_pos _))
  have hden2 : Real.exp ℓ + 1 ≠ 0 := ne_of_gt (add_pos (Real.exp_pos ℓ) one_pos)
  rw [div_div_div_cancel_right₀ (by norm_num : (2 : ℝ) ≠ 0)]
  rw [div_eq_div_iff hden1 hden2]
  have h1 : (Real.exp (ℓ / 2) - Real.exp (-(ℓ / 2))) * (Real.exp ℓ + 1) =
      (Real.exp (ℓ / 2) * Real.exp ℓ + Real.exp (ℓ / 2)) -
      (Real.exp (-(ℓ / 2)) * Real.exp ℓ + Real.exp (-(ℓ / 2))) := by ring
  have h2 : (Real.exp ℓ - 1) * (Real.exp (ℓ / 2) + Real.exp (-(ℓ / 2))) =
      (Real.exp ℓ * Real.exp (ℓ / 2) + Real.exp ℓ * Real.exp (-(ℓ / 2))) -
      (Real.exp (ℓ / 2) + Real.exp (-(ℓ / 2))) := by ring
  have h3 : Real.exp (-(ℓ / 2)) * Real.exp ℓ = Real.exp (ℓ / 2) := by
    rw [← Real.exp_add]
    congr 1
    ring
  have h4 : Real.exp ℓ * Real.exp (-(ℓ / 2)) = Real.exp (ℓ / 2) := by
    rw [mul_comm, h3]
  linarith

/-- **Strict Open-Interval Range of the Log-Area-Ratio Map (`|tanh(ℓ / 2)| < 1`).**
Every finite real LAR parameter `ℓ ∈ ℝ` maps to a strictly passive reflection coefficient
`k = tanh(ℓ / 2) ∈ (-1, 1)` (note: discrete-time IIR BIBO stability of a delayed lattice filter is
a separate dynamical property not proved here). -/
theorem abs_tanh_half_lt_one (ℓ : ℝ) : |Real.tanh (ℓ / 2)| < 1 := by
  rw [tanh_half_eq_exp_sub_div_add, abs_lt]
  have hexp : 0 < Real.exp ℓ := Real.exp_pos ℓ
  have hden : 0 < Real.exp ℓ + 1 := by linarith
  constructor
  · rw [lt_div_iff₀ hden]
    linarith
  · rw [div_lt_iff₀ hden]
    linarith

/-- **Exact LAR-to-Area-Ratio Reflection Law.**
For any positive cross-sectional areas `A₀, A₁ > 0`, `tanh(log(A₁ / A₀) / 2) = (A₁ - A₀) / (A₁ + A₀)`. -/
theorem tanh_half_log_area_ratio {A₀ A₁ : ℝ} (hA₀ : 0 < A₀) (hA₁ : 0 < A₁) :
    Real.tanh (Real.log (A₁ / A₀) / 2) = (A₁ - A₀) / (A₁ + A₀) := by
  rw [tanh_half_eq_exp_sub_div_add, Real.exp_log (div_pos hA₁ hA₀)]
  have hA₀_ne : A₀ ≠ 0 := ne_of_gt hA₀
  have hsum_ne : A₁ + A₀ ≠ 0 := ne_of_gt (add_pos hA₁ hA₀)
  field_simp [hA₀_ne, hsum_ne]

/-- **Right Inverse of the LAR Map on `(-1, 1)`.**
Every strictly passive reflection coefficient `|k| < 1` is realized by `ℓ = log((1 + k) / (1 - k))`. -/
theorem tanh_half_larOfRefl {k : ℝ} (hk : |k| < 1) :
    Real.tanh (larOfRefl k / 2) = k := by
  have hk' : -1 < k ∧ k < 1 := abs_lt.mp hk
  have h1p : 0 < 1 + k := by linarith
  have h1m : 0 < 1 - k := by linarith
  rw [larOfRefl, tanh_half_eq_exp_sub_div_add, Real.exp_log (div_pos h1p h1m)]
  have h1m_ne : 1 - k ≠ 0 := ne_of_gt h1m
  field_simp [h1m_ne]
  ring

/-- **Left Inverse of the LAR Map on `ℝ`.**
Recovering the Log-Area-Ratio from `k = tanh(ℓ / 2)` yields `ℓ` identically, establishing an
exact bijection `ℝ ≃ (-1, 1)`. -/
theorem larOfRefl_tanh_half (ℓ : ℝ) :
    larOfRefl (Real.tanh (ℓ / 2)) = ℓ := by
  rw [larOfRefl, tanh_half_eq_exp_sub_div_add]
  have hexp : 0 < Real.exp ℓ := Real.exp_pos ℓ
  have hden : Real.exp ℓ + 1 ≠ 0 := ne_of_gt (by linarith)
  have hratio : (1 + (Real.exp ℓ - 1) / (Real.exp ℓ + 1)) /
      (1 - (Real.exp ℓ - 1) / (Real.exp ℓ + 1)) = Real.exp ℓ := by
    field_simp [hden]
    ring
  rw [hratio, Real.log_exp]

/-- **Exact Single-Junction Kelly–Lochbaum Wave-Flux Conservation.**
For any reflection coefficient `k ∈ ℝ` and incoming waves `f_m, b_next ∈ ℝ`, the physical
Kelly–Lochbaum scattering junction
  `f_next = (1 + k) f_m - k b_next`,
  `b_m    = k f_m + (1 - k) b_next`
conserves impedance-weighted acoustic wave flux identically:
  `(1 - k) (f_next² - b_next²) = (1 + k) (f_m² - b_m²)`. -/
theorem kelly_lochbaum_junction_flux_conservation (k f_m b_next : ℝ) :
    let f_next := (1 + k) * f_m - k * b_next
    let b_m := k * f_m + (1 - k) * b_next
    (1 - k) * (f_next ^ 2 - b_next ^ 2) = (1 + k) * (f_m ^ 2 - b_m ^ 2) := by
  change (1 - k) * (((1 + k) * f_m - k * b_next) ^ 2 - b_next ^ 2) =
    (1 + k) * (f_m ^ 2 - (k * f_m + (1 - k) * b_next) ^ 2)
  ring

/-- Single-step area-weighted power conservation for pressure-wave scattering at junction `m`
with pressure reflection coefficient `k = (A_m - A_{m+1}) / (A_m + A_{m+1})`. -/
theorem kelly_lochbaum_step_area_power_conservation
    {A_m A_next f_m f_next b_m b_next : ℝ}
    (hA_m : 0 < A_m) (hA_next : 0 < A_next)
    (hf : f_next = (1 + (A_m - A_next) / (A_m + A_next)) * f_m -
                   ((A_m - A_next) / (A_m + A_next)) * b_next)
    (hb : b_m = ((A_m - A_next) / (A_m + A_next)) * f_m +
                (1 - (A_m - A_next) / (A_m + A_next)) * b_next) :
    A_next * (f_next ^ 2 - b_next ^ 2) = A_m * (f_m ^ 2 - b_m ^ 2) := by
  set k := (A_m - A_next) / (A_m + A_next)
  have hsum_pos : 0 < A_m + A_next := add_pos hA_m hA_next
  have hsum_ne : A_m + A_next ≠ 0 := ne_of_gt hsum_pos
  have hflux : (1 - k) * (f_next ^ 2 - b_next ^ 2) = (1 + k) * (f_m ^ 2 - b_m ^ 2) := by
    rw [hf, hb]
    exact kelly_lochbaum_junction_flux_conservation k f_m b_next
  have h1m : 1 - k = 2 * A_next / (A_m + A_next) := by
    dsimp only [k]
    field_simp [hsum_ne]
    ring
  have h1p : 1 + k = 2 * A_m / (A_m + A_next) := by
    dsimp only [k]
    field_simp [hsum_ne]
    ring
  rw [h1m, h1p] at hflux
  have hmul := congrArg (fun z => z * ((A_m + A_next) / 2)) hflux
  have hlhs : 2 * A_next / (A_m + A_next) * (f_next ^ 2 - b_next ^ 2) * ((A_m + A_next) / 2) =
      A_next * (f_next ^ 2 - b_next ^ 2) := by
    field_simp [hsum_ne]
  have hrhs : 2 * A_m / (A_m + A_next) * (f_m ^ 2 - b_m ^ 2) * ((A_m + A_next) / 2) =
      A_m * (f_m ^ 2 - b_m ^ 2) := by
    field_simp [hsum_ne]
  linarith

/-- **Exact `M`-Segment Kelly–Lochbaum Vocal-Tract Power Conservation (Pressure-Wave Form).**
Across an `M`-segment vocal tract with positive cross-sectional areas `A : Fin (M + 1) → ℝ`
and pressure reflection coefficients `k_m = (A_m - A_{m+1}) / (A_m + A_{m+1})`,
the admittance/area-weighted acoustic power telescopes identically from glottis (`0`) to lips (`M`):
  `A_M (f_M² - b_M²) = A_0 (f_0² - b_0²)`.
In particular, the vocal-tract lattice itself is strictly lossless under arbitrary positive areas. -/
theorem kelly_lochbaum_chain_power_conservation {M : ℕ}
    (A f b : Fin (M + 1) → ℝ)
    (hA : ∀ m : Fin (M + 1), 0 < A m)
    (hf : ∀ m : Fin M,
      let k := (A m.castSucc - A m.succ) / (A m.castSucc + A m.succ)
      f m.succ = (1 + k) * f m.castSucc - k * b m.succ)
    (hb : ∀ m : Fin M,
      let k := (A m.castSucc - A m.succ) / (A m.castSucc + A m.succ)
      b m.castSucc = k * f m.castSucc + (1 - k) * b m.succ) :
    A (Fin.last M) * (f (Fin.last M) ^ 2 - b (Fin.last M) ^ 2) =
      A 0 * (f 0 ^ 2 - b 0 ^ 2) := by
  have hall : ∀ i : Fin (M + 1),
      A i * (f i ^ 2 - b i ^ 2) = A 0 * (f 0 ^ 2 - b 0 ^ 2) := by
    intro i
    induction i using Fin.induction with
    | zero => rfl
    | succ m ih =>
      have hstep := kelly_lochbaum_step_area_power_conservation
        (hA m.castSucc) (hA m.succ) (hf m) (hb m)
      rw [hstep, ih]
  exact hall (Fin.last M)

/-- **Exact `M`-Segment Kelly–Lochbaum Vocal-Tract Power Conservation (Volume-Velocity Form).**
With the volume-velocity reflection coefficient `r_m = (A_{m+1} - A_m) / (A_{m+1} + A_m)`
(dual sign to pressure waves) under the same scattering matrix, acoustic impedance is proportional
to `A_m⁻¹`, and impedance-weighted acoustic power telescopes identically from glottis to lips:
  `A_M⁻¹ (f_M² - b_M²) = A_0⁻¹ (f_0² - b_0²)`. -/
theorem kelly_lochbaum_chain_velocity_power_conservation {M : ℕ}
    (A f b : Fin (M + 1) → ℝ)
    (hA : ∀ m : Fin (M + 1), 0 < A m)
    (hf : ∀ m : Fin M,
      let r := (A m.succ - A m.castSucc) / (A m.succ + A m.castSucc)
      f m.succ = (1 + r) * f m.castSucc - r * b m.succ)
    (hb : ∀ m : Fin M,
      let r := (A m.succ - A m.castSucc) / (A m.succ + A m.castSucc)
      b m.castSucc = r * f m.castSucc + (1 - r) * b m.succ) :
    (A (Fin.last M))⁻¹ * (f (Fin.last M) ^ 2 - b (Fin.last M) ^ 2) =
      (A 0)⁻¹ * (f 0 ^ 2 - b 0 ^ 2) := by
  have hinv_pos : ∀ m : Fin (M + 1), 0 < (A m)⁻¹ := fun m => inv_pos.mpr (hA m)
  have hratio : ∀ m : Fin M,
      ((A m.castSucc)⁻¹ - (A m.succ)⁻¹) / ((A m.castSucc)⁻¹ + (A m.succ)⁻¹) =
      (A m.succ - A m.castSucc) / (A m.succ + A m.castSucc) := by
    intro m
    have h1 : A m.castSucc ≠ 0 := ne_of_gt (hA m.castSucc)
    have h2 : A m.succ ≠ 0 := ne_of_gt (hA m.succ)
    have hsum1 : (A m.castSucc)⁻¹ + (A m.succ)⁻¹ ≠ 0 :=
      ne_of_gt (add_pos (hinv_pos m.castSucc) (hinv_pos m.succ))
    have hsum2 : A m.succ + A m.castSucc ≠ 0 :=
      ne_of_gt (add_pos (hA m.succ) (hA m.castSucc))
    field_simp [h1, h2, hsum1, hsum2]
  exact kelly_lochbaum_chain_power_conservation (fun m => (A m)⁻¹) f b hinv_pos
    (fun m => by simpa only [hratio m] using hf m)
    (fun m => by simpa only [hratio m] using hb m)

/-- **Strict Radiative Energy Dissipation at a Passive Lip Boundary.**
If the lip boundary reflection satisfies `b_M = r_L * f_M` with `|r_L| < 1` and nonzero
outgoing acoustic wave `f_M ≠ 0`, then net radiated power `A_M (f_M² - b_M²)` is strictly positive. -/
theorem passive_lip_boundary_dissipates_energy
    {A_M f_M b_M r_L : ℝ} (hA : 0 < A_M) (hb : b_M = r_L * f_M)
    (hr : |r_L| < 1) (hf : f_M ≠ 0) :
    0 < A_M * (f_M ^ 2 - b_M ^ 2) := by
  have hr_sq : r_L ^ 2 < 1 := by
    have habs := abs_lt.mp hr
    nlinarith
  have hfac : A_M * (f_M ^ 2 - b_M ^ 2) = A_M * f_M ^ 2 * (1 - r_L ^ 2) := by
    rw [hb]
    ring
  rw [hfac]
  have hf_sq : 0 < f_M ^ 2 := sq_pos_of_ne_zero hf
  have h1mr : 0 < 1 - r_L ^ 2 := by linarith
  exact mul_pos (mul_pos hA hf_sq) h1mr

/-- **Global Glottis-to-Lip Passivity Corollary (Delay-Free Scattering Chain).**
In a lossless delay-free Kelly–Lochbaum scattering chain terminated by a strictly passive radiating
lip (`|r_L| < 1`, `f_M ≠ 0`), the glottal boundary must supply strictly positive net acoustic power
`A_0 (f_0² - b_0²) > 0`, so `|b_0| < |f_0|`. -/
theorem kelly_lochbaum_passive_chain_input_power_pos {M : ℕ}
    (A f b : Fin (M + 1) → ℝ) (r_L : ℝ)
    (hA : ∀ m : Fin (M + 1), 0 < A m)
    (hf : ∀ m : Fin M,
      let k := (A m.castSucc - A m.succ) / (A m.castSucc + A m.succ)
      f m.succ = (1 + k) * f m.castSucc - k * b m.succ)
    (hb : ∀ m : Fin M,
      let k := (A m.castSucc - A m.succ) / (A m.castSucc + A m.succ)
      b m.castSucc = k * f m.castSucc + (1 - k) * b m.succ)
    (hlip : b (Fin.last M) = r_L * f (Fin.last M))
    (hr : |r_L| < 1) (hnonzero : f (Fin.last M) ≠ 0) :
    0 < A 0 * (f 0 ^ 2 - b 0 ^ 2) ∧ |b 0| < |f 0| := by
  have hcons := kelly_lochbaum_chain_power_conservation A f b hA hf hb
  have hlip_pos := passive_lip_boundary_dissipates_energy (hA (Fin.last M)) hlip hr hnonzero
  have hglott_pos : 0 < A 0 * (f 0 ^ 2 - b 0 ^ 2) := by linarith
  have hdiff_pos : 0 < f 0 ^ 2 - b 0 ^ 2 := by
    by_contra hle
    push Not at hle
    have : A 0 * (f 0 ^ 2 - b 0 ^ 2) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (le_of_lt (hA 0)) hle
    linarith
  have hsq : |b 0| ^ 2 < |f 0| ^ 2 := by
    rw [sq_abs, sq_abs]
    linarith
  have habs : |b 0| < |f 0| := by
    nlinarith [abs_nonneg (b 0), abs_nonneg (f 0)]
  exact ⟨hglott_pos, habs⟩

end KellyLochbaum

/-! ## 2. Driven Coupled-Oscillator Action (`Euler–Lagrange / MLPG`), Variance Collapse & Restoration -/

section CoupledOscillatorMLPG

/-- Simplified forward-difference first-order coupled-oscillator quadratic surrogate on `n + 1`
frames with per-frame static anchor stiffnesses `lam0`, scalar nearest-neighbor forward-difference
coupling `lam1`, static targets `μ`, and target velocities `v`.
(Note: production MLPG additionally uses central first differences, second differences, per-frame
dynamic weights, and boundary rows; see `AcousticFailureModesAndGeneralization.mlpgModGainCentral`.) -/
def oscillatorAction {n : ℕ}
    (lam0 : Fin (n + 1) → ℝ) (lam1 : ℝ)
    (μ : Fin (n + 1) → ℝ) (v : Fin n → ℝ)
    (x : Fin (n + 1) → ℝ) : ℝ :=
  (∑ t : Fin (n + 1), lam0 t * (x t - μ t) ^ 2) +
  lam1 * (∑ i : Fin n, (x i.succ - x i.castSucc - v i) ^ 2)

/-- Homogeneous quadratic stiffness energy `Q(δ)` of the coupled oscillator chain. -/
def oscillatorQuad {n : ℕ}
    (lam0 : Fin (n + 1) → ℝ) (lam1 : ℝ) (δ : Fin (n + 1) → ℝ) : ℝ :=
  (∑ t : Fin (n + 1), lam0 t * (δ t) ^ 2) +
  lam1 * (∑ i : Fin n, (δ i.succ - δ i.castSucc) ^ 2)

/-- Half-directional-derivative (Euler–Lagrange first-variation pairing) `⟨∇E(x), δ⟩ / 2`. -/
def oscillatorFirstVar {n : ℕ}
    (lam0 : Fin (n + 1) → ℝ) (lam1 : ℝ)
    (μ : Fin (n + 1) → ℝ) (v : Fin n → ℝ)
    (x δ : Fin (n + 1) → ℝ) : ℝ :=
  (∑ t : Fin (n + 1), lam0 t * (x t - μ t) * δ t) +
  lam1 * (∑ i : Fin n, (x i.succ - x i.castSucc - v i) * (δ i.succ - δ i.castSucc))

/-- Euler–Lagrange stationarity predicate: the first variation vanishes for every perturbation `δ`. -/
def IsOscillatorEquilibrium {n : ℕ}
    (lam0 : Fin (n + 1) → ℝ) (lam1 : ℝ)
    (μ : Fin (n + 1) → ℝ) (v : Fin n → ℝ)
    (x : Fin (n + 1) → ℝ) : Prop :=
  ∀ δ : Fin (n + 1) → ℝ, oscillatorFirstVar lam0 lam1 μ v x δ = 0

/-- **Exact Quadratic Perturbation Identity for the Coupled-Oscillator Action.**
For all trajectories `x, δ : Fin (n + 1) → ℝ`:
  `E(x + δ) = E(x) + 2 ⟨∇E(x)/2, δ⟩ + Q(δ)`. -/
theorem oscillatorAction_add_eq {n : ℕ}
    (lam0 : Fin (n + 1) → ℝ) (lam1 : ℝ) (μ : Fin (n + 1) → ℝ) (v : Fin n → ℝ)
    (x δ : Fin (n + 1) → ℝ) :
    oscillatorAction lam0 lam1 μ v (x + δ) =
      oscillatorAction lam0 lam1 μ v x +
      2 * oscillatorFirstVar lam0 lam1 μ v x δ +
      oscillatorQuad lam0 lam1 δ := by
  unfold oscillatorAction oscillatorFirstVar oscillatorQuad
  have h1 : ∀ t : Fin (n + 1),
      lam0 t * ((x + δ) t - μ t) ^ 2 =
        lam0 t * (x t - μ t) ^ 2 + 2 * (lam0 t * (x t - μ t) * δ t) + lam0 t * (δ t) ^ 2 := by
    intro t
    simp only [Pi.add_apply]
    ring
  have h2 : ∀ i : Fin n,
      ((x + δ) i.succ - (x + δ) i.castSucc - v i) ^ 2 =
        (x i.succ - x i.castSucc - v i) ^ 2 +
        2 * ((x i.succ - x i.castSucc - v i) * (δ i.succ - δ i.castSucc)) +
        (δ i.succ - δ i.castSucc) ^ 2 := by
    intro i
    simp only [Pi.add_apply]
    ring
  simp_rw [h1, h2, Finset.sum_add_distrib, ← Finset.mul_sum]
  ring

/-- The homogeneous quadratic energy `Q(δ)` is nonnegative whenever `lam0 t ≥ 0` and `lam1 ≥ 0`. -/
theorem oscillatorQuad_nonneg {n : ℕ}
    {lam0 : Fin (n + 1) → ℝ} {lam1 : ℝ}
    (hlam0 : ∀ t, 0 ≤ lam0 t) (hlam1 : 0 ≤ lam1) (δ : Fin (n + 1) → ℝ) :
    0 ≤ oscillatorQuad lam0 lam1 δ := by
  unfold oscillatorQuad
  have h1 : 0 ≤ ∑ t : Fin (n + 1), lam0 t * (δ t) ^ 2 :=
    Finset.sum_nonneg fun t _ => mul_nonneg (hlam0 t) (sq_nonneg _)
  have h2 : 0 ≤ lam1 * ∑ i : Fin n, (δ i.succ - δ i.castSucc) ^ 2 :=
    mul_nonneg hlam1 (Finset.sum_nonneg fun i _ => sq_nonneg _)
  linarith

/-- **Strict Positive Definiteness of `Q(δ)`.**
Whenever every static anchor stiffness is strictly positive (`lam0 t > 0`) and `lam1 ≥ 0`,
`Q(δ) > 0` for every nonzero perturbation `δ ≠ 0`. -/
theorem oscillatorQuad_pos_of_ne_zero {n : ℕ}
    {lam0 : Fin (n + 1) → ℝ} {lam1 : ℝ}
    (hlam0 : ∀ t, 0 < lam0 t) (hlam1 : 0 ≤ lam1)
    {δ : Fin (n + 1) → ℝ} (hδ : δ ≠ 0) :
    0 < oscillatorQuad lam0 lam1 δ := by
  have hex : ∃ t : Fin (n + 1), δ t ≠ 0 := by
    by_contra hall
    push Not at hall
    exact hδ (funext hall)
  obtain ⟨t₀, ht₀⟩ := hex
  unfold oscillatorQuad
  have hterm : 0 < lam0 t₀ * (δ t₀) ^ 2 := mul_pos (hlam0 t₀) (sq_pos_of_ne_zero ht₀)
  have h1 : lam0 t₀ * (δ t₀) ^ 2 ≤ ∑ t : Fin (n + 1), lam0 t * (δ t) ^ 2 :=
    Finset.single_le_sum (f := fun t => lam0 t * (δ t) ^ 2)
      (fun t _ => mul_nonneg (le_of_lt (hlam0 t)) (sq_nonneg _))
      (Finset.mem_univ t₀)
  have h2 : 0 ≤ lam1 * ∑ i : Fin n, (δ i.succ - δ i.castSucc) ^ 2 :=
    mul_nonneg hlam1 (Finset.sum_nonneg fun i _ => sq_nonneg _)
  linarith

/-- **Exact Positive-Definite Quadratic Gap Around Any Euler–Lagrange Equilibrium.** -/
theorem oscillatorAction_gap_of_equilibrium {n : ℕ}
    {lam0 : Fin (n + 1) → ℝ} {lam1 : ℝ} {μ : Fin (n + 1) → ℝ} {v : Fin n → ℝ}
    {xstar : Fin (n + 1) → ℝ}
    (heq : IsOscillatorEquilibrium lam0 lam1 μ v xstar)
    (x : Fin (n + 1) → ℝ) :
    oscillatorAction lam0 lam1 μ v x - oscillatorAction lam0 lam1 μ v xstar =
      oscillatorQuad lam0 lam1 (x - xstar) := by
  have hx : x = xstar + (x - xstar) := by
    ext t
    simp
  conv_lhs => rw [hx]
  rw [oscillatorAction_add_eq, heq (x - xstar)]
  ring

/-- **Strict Global Optimality of Any Euler–Lagrange Equilibrium.**
Whenever `lam0 t > 0` and `lam1 ≥ 0`, an Euler–Lagrange equilibrium `x⋆` strictly minimizes the
coupled-oscillator action over all `x ≠ x⋆`. -/
theorem oscillatorAction_strict_min_of_equilibrium {n : ℕ}
    {lam0 : Fin (n + 1) → ℝ} {lam1 : ℝ} {μ : Fin (n + 1) → ℝ} {v : Fin n → ℝ}
    (hlam0 : ∀ t, 0 < lam0 t) (hlam1 : 0 ≤ lam1)
    {xstar : Fin (n + 1) → ℝ}
    (heq : IsOscillatorEquilibrium lam0 lam1 μ v xstar)
    {x : Fin (n + 1) → ℝ} (hne : x ≠ xstar) :
    oscillatorAction lam0 lam1 μ v xstar < oscillatorAction lam0 lam1 μ v x := by
  have hgap := oscillatorAction_gap_of_equilibrium heq x
  have hpos := oscillatorQuad_pos_of_ne_zero hlam0 hlam1 (sub_ne_zero.mpr hne)
  linarith

/-- **Euler–Lagrange Stationarity ↔ Global Action Minimization.** -/
theorem isOscillatorEquilibrium_iff_isGlobalMin {n : ℕ}
    {lam0 : Fin (n + 1) → ℝ} {lam1 : ℝ} {μ : Fin (n + 1) → ℝ} {v : Fin n → ℝ}
    (hlam0 : ∀ t, 0 ≤ lam0 t) (hlam1 : 0 ≤ lam1)
    (xstar : Fin (n + 1) → ℝ) :
    IsOscillatorEquilibrium lam0 lam1 μ v xstar ↔
      ∀ x : Fin (n + 1) → ℝ, oscillatorAction lam0 lam1 μ v xstar ≤ oscillatorAction lam0 lam1 μ v x := by
  constructor
  · intro heq x
    have hgap := oscillatorAction_gap_of_equilibrium heq x
    have hnn := oscillatorQuad_nonneg hlam0 hlam1 (x - xstar)
    linarith
  · intro hmin δ
    by_contra hL
    set L := oscillatorFirstVar lam0 lam1 μ v xstar δ
    set Q := oscillatorQuad lam0 lam1 δ
    have hQ : 0 ≤ Q := oscillatorQuad_nonneg hlam0 hlam1 δ
    set ε : ℝ := -L / (Q + 1)
    have hpert : oscillatorAction lam0 lam1 μ v xstar ≤
        oscillatorAction lam0 lam1 μ v (xstar + ε • δ) := hmin (xstar + ε • δ)
    rw [oscillatorAction_add_eq] at hpert
    have hfirst_smul : oscillatorFirstVar lam0 lam1 μ v xstar (ε • δ) = ε * L := by
      dsimp only [L]
      unfold oscillatorFirstVar
      simp only [Pi.smul_apply, smul_eq_mul]
      have h1 : ∀ t : Fin (n + 1),
          lam0 t * (xstar t - μ t) * (ε * δ t) = ε * (lam0 t * (xstar t - μ t) * δ t) := by
        intro t; ring
      have h2 : ∀ i : Fin n,
          (xstar i.succ - xstar i.castSucc - v i) * (ε * δ i.succ - ε * δ i.castSucc) =
          ε * ((xstar i.succ - xstar i.castSucc - v i) * (δ i.succ - δ i.castSucc)) := by
        intro i; ring
      simp_rw [h1, h2, ← Finset.mul_sum]
      ring
    have hquad_smul : oscillatorQuad lam0 lam1 (ε • δ) = ε ^ 2 * Q := by
      dsimp only [Q]
      unfold oscillatorQuad
      simp only [Pi.smul_apply, smul_eq_mul]
      have h1 : ∀ t : Fin (n + 1),
          lam0 t * (ε * δ t) ^ 2 = ε ^ 2 * (lam0 t * (δ t) ^ 2) := by
        intro t; ring
      have h2 : ∀ i : Fin n,
          (ε * δ i.succ - ε * δ i.castSucc) ^ 2 = ε ^ 2 * (δ i.succ - δ i.castSucc) ^ 2 := by
        intro i; ring
      simp_rw [h1, h2, ← Finset.mul_sum]
      ring
    rw [hfirst_smul, hquad_smul] at hpert
    have hden_pos : 0 < Q + 1 := by linarith
    have hden_ne : Q + 1 ≠ 0 := ne_of_gt hden_pos
    have hval : 2 * (ε * L) + ε ^ 2 * Q = -(L ^ 2 * (Q + 2)) / (Q + 1) ^ 2 := by
      dsimp only [ε]
      field_simp [hden_ne]
      ring
    have hLsq : 0 < L ^ 2 := sq_pos_of_ne_zero hL
    have hnum_pos : 0 < L ^ 2 * (Q + 2) := mul_pos hLsq (by linarith)
    have hneg : -(L ^ 2 * (Q + 2)) / (Q + 1) ^ 2 < 0 := by
      rw [div_lt_iff₀ (sq_pos_of_pos hden_pos)]
      linarith
    linarith

/-- **Uniqueness of the Coupled-Oscillator Equilibrium / Global Minimizer.** -/
theorem oscillatorEquilibrium_unique {n : ℕ}
    {lam0 : Fin (n + 1) → ℝ} {lam1 : ℝ} {μ : Fin (n + 1) → ℝ} {v : Fin n → ℝ}
    (hlam0 : ∀ t, 0 < lam0 t) (hlam1 : 0 ≤ lam1)
    {x₁ x₂ : Fin (n + 1) → ℝ}
    (h1 : IsOscillatorEquilibrium lam0 lam1 μ v x₁)
    (h2 : IsOscillatorEquilibrium lam0 lam1 μ v x₂) :
    x₁ = x₂ := by
  by_contra hne
  have hlt1 := oscillatorAction_strict_min_of_equilibrium hlam0 hlam1 h1 (Ne.symm hne)
  have hlt2 := oscillatorAction_strict_min_of_equilibrium hlam0 hlam1 h2 hne
  linarith

/-- Continuity of the coupled-oscillator action on `Fin (n + 1) → ℝ`. -/
theorem continuous_oscillatorAction {n : ℕ}
    (lam0 : Fin (n + 1) → ℝ) (lam1 : ℝ) (μ : Fin (n + 1) → ℝ) (v : Fin n → ℝ) :
    Continuous (oscillatorAction lam0 lam1 μ v) := by
  unfold oscillatorAction
  refine Continuous.add ?_ (continuous_const.mul ?_)
  · refine continuous_finsetSum Finset.univ fun t _ => ?_
    exact continuous_const.mul (((continuous_apply t).sub continuous_const).pow 2)
  · refine continuous_finsetSum Finset.univ fun i _ => ?_
    exact ((((continuous_apply i.succ).sub (continuous_apply i.castSucc)).sub continuous_const).pow 2)

/-- **Unconditional Existence & Uniqueness of the Driven Coupled-Oscillator Minimizer (MLPG).**
For any strictly positive static stiffnesses `lam0 t > 0`, nonnegative velocity coupling `lam1 ≥ 0`,
static target `μ`, and target velocity `v`, there exists a UNIQUE trajectory `x⋆ : Fin (n + 1) → ℝ`
that simultaneously satisfies the Euler–Lagrange stationarity equations and globally minimizes
`oscillatorAction lam0 lam1 μ v`. -/
theorem existsUnique_oscillator_minimizer {n : ℕ}
    (lam0 : Fin (n + 1) → ℝ) (lam1 : ℝ) (μ : Fin (n + 1) → ℝ) (v : Fin n → ℝ)
    (hlam0 : ∀ t, 0 < lam0 t) (hlam1 : 0 ≤ lam1) :
    ∃! xstar : Fin (n + 1) → ℝ,
      IsOscillatorEquilibrium lam0 lam1 μ v xstar ∧
      ∀ x : Fin (n + 1) → ℝ, oscillatorAction lam0 lam1 μ v xstar ≤ oscillatorAction lam0 lam1 μ v x := by
  let c : ℝ := Finset.univ.inf' Finset.univ_nonempty lam0
  have hc_pos : 0 < c := by
    rw [Finset.lt_inf'_iff]
    intro t _
    exact hlam0 t
  have hc_le : ∀ t : Fin (n + 1), c ≤ lam0 t := fun t => Finset.inf'_le lam0 (Finset.mem_univ t)
  let E0 : ℝ := oscillatorAction lam0 lam1 μ v 0
  have hE0_nonneg : 0 ≤ E0 := by
    unfold E0 oscillatorAction
    exact add_nonneg
      (Finset.sum_nonneg fun t _ => mul_nonneg (le_of_lt (hlam0 t)) (sq_nonneg _))
      (mul_nonneg hlam1 (Finset.sum_nonneg fun i _ => sq_nonneg _))
  let R : ℝ := ‖μ‖ + Real.sqrt (E0 / c) + 1
  have hR_pos : 0 < R := by
    dsimp only [R]
    linarith [norm_nonneg μ, Real.sqrt_nonneg (E0 / c)]
  have hcompact : IsCompact (Metric.closedBall (0 : Fin (n + 1) → ℝ) R) :=
    isCompact_closedBall 0 R
  have hnonempty : (Metric.closedBall (0 : Fin (n + 1) → ℝ) R).Nonempty :=
    Metric.nonempty_closedBall.mpr (le_of_lt hR_pos)
  obtain ⟨xstar, _, hxstar_min⟩ :=
    hcompact.exists_isMinOn hnonempty (continuous_oscillatorAction lam0 lam1 μ v).continuousOn
  have h0_mem : (0 : Fin (n + 1) → ℝ) ∈ Metric.closedBall (0 : Fin (n + 1) → ℝ) R :=
    Metric.mem_closedBall_self (le_of_lt hR_pos)
  have hglobal : ∀ x : Fin (n + 1) → ℝ,
      oscillatorAction lam0 lam1 μ v xstar ≤ oscillatorAction lam0 lam1 μ v x := by
    intro x
    by_cases hx : x ∈ Metric.closedBall (0 : Fin (n + 1) → ℝ) R
    · exact hxstar_min hx
    · have hnorm_gt : R < ‖x‖ := by
        rw [Metric.mem_closedBall, dist_zero_right] at hx
        exact lt_of_not_ge hx
      have hex : ∃ t : Fin (n + 1), R < |x t| := by
        by_contra hall
        push Not at hall
        have hle : ‖x‖ ≤ R := (pi_norm_le_iff_of_nonneg (le_of_lt hR_pos)).mpr
          fun t => by simpa [Real.norm_eq_abs] using hall t
        linarith
      obtain ⟨t, ht⟩ := hex
      have hμt : |μ t| ≤ ‖μ‖ := by
        simpa [Real.norm_eq_abs] using norm_le_pi_norm μ t
      have hdiff_gt : Real.sqrt (E0 / c) < |x t - μ t| := by
        have htri : |x t| - |μ t| ≤ |x t - μ t| := abs_sub_abs_le_abs_sub (x t) (μ t)
        dsimp only [R] at ht
        linarith
      have hsq_gt : E0 / c < (x t - μ t) ^ 2 := by
        have hnn : 0 ≤ Real.sqrt (E0 / c) := Real.sqrt_nonneg (E0 / c)
        have hsq := sq_lt_sq' (by linarith) hdiff_gt
        rw [sq_abs, Real.sq_sqrt (div_nonneg hE0_nonneg (le_of_lt hc_pos))] at hsq
        exact hsq
      have hterm_gt : E0 < c * (x t - μ t) ^ 2 := by
        rwa [div_lt_iff₀ hc_pos, mul_comm] at hsq_gt
      have hEx_ge : c * (x t - μ t) ^ 2 ≤ oscillatorAction lam0 lam1 μ v x := by
        unfold oscillatorAction
        have h1 : c * (x t - μ t) ^ 2 ≤ lam0 t * (x t - μ t) ^ 2 :=
          mul_le_mul_of_nonneg_right (hc_le t) (sq_nonneg _)
        have h2 : lam0 t * (x t - μ t) ^ 2 ≤ ∑ s : Fin (n + 1), lam0 s * (x s - μ s) ^ 2 :=
          Finset.single_le_sum (f := fun s => lam0 s * (x s - μ s) ^ 2)
            (fun s _ => mul_nonneg (le_of_lt (hlam0 s)) (sq_nonneg _))
            (Finset.mem_univ t)
        have h3 : 0 ≤ lam1 * ∑ i : Fin n, (x i.succ - x i.castSucc - v i) ^ 2 :=
          mul_nonneg hlam1 (Finset.sum_nonneg fun i _ => sq_nonneg _)
        linarith
      have hxstar_le_E0 : oscillatorAction lam0 lam1 μ v xstar ≤ E0 := hxstar_min h0_mem
      linarith
  have heq : IsOscillatorEquilibrium lam0 lam1 μ v xstar :=
    (isOscillatorEquilibrium_iff_isGlobalMin (fun t => le_of_lt (hlam0 t)) hlam1 xstar).mpr hglobal
  refine ⟨xstar, ⟨heq, hglobal⟩, fun y hy => ?_⟩
  exact oscillatorEquilibrium_unique hlam0 hlam1 hy.1 heq

/-- Empirical temporal mean of an `(n + 1)`-frame trajectory. -/
noncomputable def frameMean {n : ℕ} (x : Fin (n + 1) → ℝ) : ℝ :=
  (∑ t : Fin (n + 1), x t) / ((n + 1 : ℕ) : ℝ)

/-- Empirical centered energy (sum of squared deviations from the mean) `∑ (x_t - x̄)²`. -/
noncomputable def frameCenteredEnergy {n : ℕ} (x : Fin (n + 1) → ℝ) : ℝ :=
  ∑ t : Fin (n + 1), (x t - frameMean x) ^ 2

/-- Empirical variance `frameCenteredEnergy x / (n + 1)`. -/
noncomputable def frameVar {n : ℕ} (x : Fin (n + 1) → ℝ) : ℝ :=
  frameCenteredEnergy x / ((n + 1 : ℕ) : ℝ)

/-- Centered deviations sum to zero identically. -/
theorem sum_sub_frameMean {n : ℕ} (x : Fin (n + 1) → ℝ) :
    ∑ t : Fin (n + 1), (x t - frameMean x) = 0 := by
  have hpos : (0 : ℝ) < ((n + 1 : ℕ) : ℝ) := by positivity
  have hne : ((n + 1 : ℕ) : ℝ) ≠ 0 := ne_of_gt hpos
  rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  unfold frameMean
  rw [mul_div_cancel₀ _ hne, sub_self]

/-- **Exact Mean Preservation Under Uniform-Stiffness Smoothing.**
For uniform static stiffness `lam0 > 0`, any velocity coupling `lam1`, and zero velocity prior
`v = 0`, the Euler–Lagrange equilibrium `x⋆` preserves the exact temporal mean:
`frameMean x⋆ = frameMean μ`. -/
theorem oscillator_equilibrium_preserves_mean {n : ℕ}
    {lam0 lam1 : ℝ} (hlam0 : 0 < lam0) (μ xstar : Fin (n + 1) → ℝ)
    (heq : IsOscillatorEquilibrium (fun _ => lam0) lam1 μ (fun _ => 0) xstar) :
    frameMean xstar = frameMean μ := by
  have hconst := heq (fun _ => 1)
  unfold oscillatorFirstVar at hconst
  simp only [sub_zero, mul_one, sub_self, mul_zero, Finset.sum_const_zero, add_zero] at hconst
  rw [← Finset.mul_sum] at hconst
  have hsum_zero : ∑ t : Fin (n + 1), (xstar t - μ t) = 0 :=
    (mul_eq_zero.mp hconst).resolve_left (ne_of_gt hlam0)
  rw [Finset.sum_sub_distrib, sub_eq_zero] at hsum_zero
  unfold frameMean
  rw [hsum_zero]

/-- **Exact Variance-Dissipation Identity of Coupled-Oscillator Smoothing.**
Under uniform static stiffness `lam0 > 0`, velocity coupling `lam1`, and zero velocity prior `v = 0`,
the Euler–Lagrange equilibrium `x⋆` satisfies the exact energy balance:
  `lam0 * (frameCenteredEnergy μ - frameCenteredEnergy x⋆)`
    `= lam0 * ∑ t, (μ t - x⋆ t)² + 2 * lam1 * ∑ i, (x⋆_{i+1} - x⋆_i)²`. -/
theorem oscillator_variance_collapse_identity {n : ℕ}
    {lam0 lam1 : ℝ} (hlam0 : 0 < lam0) (μ xstar : Fin (n + 1) → ℝ)
    (heq : IsOscillatorEquilibrium (fun _ => lam0) lam1 μ (fun _ => 0) xstar) :
    lam0 * (frameCenteredEnergy μ - frameCenteredEnergy xstar) =
      lam0 * (∑ t : Fin (n + 1), (μ t - xstar t) ^ 2) +
      2 * lam1 * (∑ i : Fin n, (xstar i.succ - xstar i.castSucc) ^ 2) := by
  have hmean : frameMean xstar = frameMean μ :=
    oscillator_equilibrium_preserves_mean hlam0 μ xstar heq
  set m := frameMean μ
  have hvar := heq (fun t => xstar t - m)
  unfold oscillatorFirstVar at hvar
  have hdiff : ∀ i : Fin n,
      (xstar i.succ - xstar i.castSucc - 0) * ((xstar i.succ - m) - (xstar i.castSucc - m)) =
      (xstar i.succ - xstar i.castSucc) ^ 2 := by
    intro i; ring
  simp_rw [hdiff] at hvar
  have hpt : ∀ t : Fin (n + 1),
      2 * (lam0 * (xstar t - μ t) * (xstar t - m)) =
        lam0 * (xstar t - m) ^ 2 - lam0 * (μ t - m) ^ 2 + lam0 * (μ t - xstar t) ^ 2 := by
    intro t; ring
  have h2 := congrArg (fun z => 2 * z) hvar
  rw [mul_add, Finset.mul_sum] at h2
  simp_rw [hpt, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum] at h2
  unfold frameCenteredEnergy
  rw [hmean]
  linarith

/-- Helper: if all adjacent frame differences vanish, a trajectory on `Fin (n + 1)` is constant. -/
private lemma const_of_adj_sub_eq_zero {n : ℕ} {x : Fin (n + 1) → ℝ}
    (h : ∀ i : Fin n, x i.succ - x i.castSucc = 0) (t : Fin (n + 1)) :
    x t = x 0 := by
  induction t using Fin.induction with
  | zero => rfl
  | succ i ih =>
    have hi : x i.succ = x i.castSucc := sub_eq_zero.mp (h i)
    rw [hi, ih]

/-- **Variance-Collapse Obstruction Theorem (Why Naive Smoothed Parametric TTS Sounds Muffled).**
For uniform static stiffness `lam0 > 0`, positive smoothness coupling `lam1 > 0`, and zero velocity
prior (`v = 0`), if the target trajectory `μ : Fin (n + 1) → ℝ` is non-constant (`∃ a b, μ a ≠ μ b`,
which in particular requires `n + 1 ≥ 2` frames), then the Euler–Lagrange equilibrium `x⋆` suffers
STRICT empirical centered-energy (and variance) collapse:
  `∑ t, (x⋆ t - x̄⋆)² < ∑ t, (μ t - μ̄)²`  and  `frameVar x⋆ < frameVar μ`. -/
theorem oscillator_variance_collapse {n : ℕ}
    {lam0 lam1 : ℝ} (hlam0 : 0 < lam0) (hlam1 : 0 < lam1)
    (μ xstar : Fin (n + 1) → ℝ)
    (hnonconst : ∃ a b : Fin (n + 1), μ a ≠ μ b)
    (heq : IsOscillatorEquilibrium (fun _ => lam0) lam1 μ (fun _ => 0) xstar) :
    frameCenteredEnergy xstar < frameCenteredEnergy μ ∧ frameVar xstar < frameVar μ := by
  have hid := oscillator_variance_collapse_identity hlam0 μ xstar heq
  set D := ∑ t : Fin (n + 1), (μ t - xstar t) ^ 2
  set S := ∑ i : Fin n, (xstar i.succ - xstar i.castSucc) ^ 2
  have hD_nn : 0 ≤ D := Finset.sum_nonneg fun t _ => sq_nonneg _
  have hS_nn : 0 ≤ S := Finset.sum_nonneg fun i _ => sq_nonneg _
  have hrhs_pos : 0 < lam0 * D + 2 * lam1 * S := by
    by_contra hle
    push Not at hle
    have hD_zero : D = 0 := by
      have : lam0 * D ≤ 0 := by nlinarith
      have : D ≤ 0 := nonpos_of_mul_nonpos_right this hlam0
      linarith
    have hS_zero : S = 0 := by
      have : 2 * lam1 * S ≤ 0 := by nlinarith
      have : S ≤ 0 := nonpos_of_mul_nonpos_right this (by linarith)
      linarith
    have hμ_eq_x : ∀ t : Fin (n + 1), μ t = xstar t := by
      intro t
      have ht0 : (μ t - xstar t) ^ 2 = 0 :=
        (Finset.sum_eq_zero_iff_of_nonneg (fun s _ => sq_nonneg (μ s - xstar s))).mp
          hD_zero t (Finset.mem_univ t)
      exact sub_eq_zero.mp (sq_eq_zero_iff.mp ht0)
    have hx_adj : ∀ i : Fin n, xstar i.succ - xstar i.castSucc = 0 := by
      intro i
      have hi0 : (xstar i.succ - xstar i.castSucc) ^ 2 = 0 :=
        (Finset.sum_eq_zero_iff_of_nonneg
          (fun j _ => sq_nonneg (xstar j.succ - xstar j.castSucc))).mp
          hS_zero i (Finset.mem_univ i)
      exact sq_eq_zero_iff.mp hi0
    obtain ⟨a, b, hab⟩ := hnonconst
    have ha : μ a = xstar 0 := by rw [hμ_eq_x a, const_of_adj_sub_eq_zero hx_adj a]
    have hb : μ b = xstar 0 := by rw [hμ_eq_x b, const_of_adj_sub_eq_zero hx_adj b]
    exact hab (ha.trans hb.symm)
  have hlt_energy : frameCenteredEnergy xstar < frameCenteredEnergy μ := by
    have hdiff : 0 < lam0 * (frameCenteredEnergy μ - frameCenteredEnergy xstar) := by linarith
    have hsub : 0 < frameCenteredEnergy μ - frameCenteredEnergy xstar :=
      pos_of_mul_pos_right hdiff (le_of_lt hlam0)
    linarith
  have hlt_var : frameVar xstar < frameVar μ := by
    unfold frameVar
    exact div_lt_div_of_pos_right hlt_energy (by positivity)
  exact ⟨hlt_energy, hlt_var⟩

/-- Coherence-capital variance-restoring rescaling of a trajectory `x` to target centered energy
`V_target`: `y_t = x̄ + √(V_target / V_x) * (x_t - x̄)`. -/
noncomputable def varianceRestored {n : ℕ} (x : Fin (n + 1) → ℝ) (V_target : ℝ) :
    Fin (n + 1) → ℝ :=
  fun t => frameMean x + Real.sqrt (V_target / frameCenteredEnergy x) * (x t - frameMean x)

/-- **Coherence-Capital Restoration Preserves the Exact Temporal Mean.** -/
theorem varianceRestored_mean {n : ℕ} (x : Fin (n + 1) → ℝ) (V_target : ℝ) :
    frameMean (varianceRestored x V_target) = frameMean x := by
  have hpos : (0 : ℝ) < ((n + 1 : ℕ) : ℝ) := by positivity
  have hne : ((n + 1 : ℕ) : ℝ) ≠ 0 := ne_of_gt hpos
  conv_lhs => unfold frameMean varianceRestored
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, sum_sub_frameMean, mul_zero, add_zero,
      Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_div_cancel_left₀ _ hne]

/-- **Coherence-Capital Restoration Recovers Exact Target Centered Energy (and Variance).** -/
theorem varianceRestored_centeredEnergy {n : ℕ} (x : Fin (n + 1) → ℝ) {V_target : ℝ}
    (hx : 0 < frameCenteredEnergy x) (hV : 0 ≤ V_target) :
    frameCenteredEnergy (varianceRestored x V_target) = V_target := by
  unfold frameCenteredEnergy
  rw [varianceRestored_mean]
  have hpt : ∀ t : Fin (n + 1),
      (varianceRestored x V_target t - frameMean x) ^ 2 =
        (Real.sqrt (V_target / frameCenteredEnergy x)) ^ 2 * (x t - frameMean x) ^ 2 := by
    intro t
    unfold varianceRestored
    ring
  simp_rw [hpt, ← Finset.mul_sum]
  change (Real.sqrt (V_target / frameCenteredEnergy x)) ^ 2 * frameCenteredEnergy x = V_target
  rw [Real.sq_sqrt (div_nonneg hV (le_of_lt hx)), div_mul_cancel₀ _ (ne_of_gt hx)]

/-- **Exact Unit-Sphere Invariance of Coherence-Capital Variance Restoration.**
Normalizing centered deviations to the unit sphere yields the EXACT same direction vector before
and after variance restoration (`y_hat = x_hat`). -/
theorem varianceRestored_unit_sphere_invariant {n : ℕ} (x : Fin (n + 1) → ℝ) {V_target : ℝ}
    (hx : 0 < frameCenteredEnergy x) (hV : 0 < V_target) (t : Fin (n + 1)) :
    (varianceRestored x V_target t - frameMean (varianceRestored x V_target)) /
      Real.sqrt (frameCenteredEnergy (varianceRestored x V_target)) =
    (x t - frameMean x) / Real.sqrt (frameCenteredEnergy x) := by
  rw [varianceRestored_mean, varianceRestored_centeredEnergy x hx (le_of_lt hV)]
  unfold varianceRestored
  rw [add_sub_cancel_left, Real.sqrt_div (le_of_lt hV)]
  have hsqV : Real.sqrt V_target ≠ 0 := ne_of_gt (Real.sqrt_pos.mpr hV)
  have hsqx : Real.sqrt (frameCenteredEnergy x) ≠ 0 := ne_of_gt (Real.sqrt_pos.mpr hx)
  field_simp [hsqV, hsqx]

/-- **Exact Centered Cosine-Similarity Invariance of Coherence-Capital Variance Restoration.**
Rescaling centered deviations preserves pairwise centered inner-product / cosine alignment with
every reference trajectory `z : Fin (n + 1) → ℝ`. -/
theorem varianceRestored_cosine_invariant {n : ℕ} (x z : Fin (n + 1) → ℝ) {V_target : ℝ}
    (hx : 0 < frameCenteredEnergy x) (hV : 0 < V_target) :
    let y := varianceRestored x V_target
    (∑ t : Fin (n + 1),
      ((y t - frameMean y) / Real.sqrt (frameCenteredEnergy y)) * (z t - frameMean z)) =
    ∑ t : Fin (n + 1),
      ((x t - frameMean x) / Real.sqrt (frameCenteredEnergy x)) * (z t - frameMean z) := by
  intro y
  refine Finset.sum_congr rfl fun t _ => ?_
  rw [varianceRestored_unit_sphere_invariant x hx hV t]

end CoupledOscillatorMLPG

/-! ## 3. Exact Base ⊕ Fiber Affine Procrustes Speaker Adaptation (Rooted in `PlatonicProcrustes`) -/

section AffineProcrustesSpeakerAdaptation

/-- Affine speaker adaptation map on acoustic feature vectors in `ℝ^d`:
`affineMap Q b x = Q *ᵥ x + b` (fiber rotation/reflection `Q ∈ O(d)` plus base shift `b ∈ ℝ^d`). -/
def affineMap {d : ℕ} (Q : Matrix (Fin d) (Fin d) ℝ) (b x : Fin d → ℝ) : Fin d → ℝ :=
  Q.mulVec x + b

/-- Column mean (speaker acoustic centroid) of an `n × d` phoneme-frame matrix. -/
noncomputable def colMean {n d : ℕ} (X : Matrix (Fin n) (Fin d) ℝ) : Fin d → ℝ :=
  fun j => (∑ i : Fin n, X i j) / (n : ℝ)

/-- Column-centered `n × d` phoneme-frame matrix `X_c i j = X i j - colMean X j`. -/
noncomputable def centerCols {n d : ℕ} (X : Matrix (Fin n) (Fin d) ℝ) : Matrix (Fin n) (Fin d) ℝ :=
  Matrix.of fun i j => X i j - colMean X j

/-- Every column of `centerCols X` sums to zero whenever `0 < n`. -/
theorem sum_centerCols_eq_zero {n d : ℕ} (hn : 0 < n)
    (X : Matrix (Fin n) (Fin d) ℝ) (j : Fin d) :
    ∑ i : Fin n, centerCols X i j = 0 := by
  have hn_ne : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.pos_iff_ne_zero.mp hn)
  simp only [centerCols, Matrix.of_apply, colMean, Finset.sum_sub_distrib,
    Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  rw [mul_div_cancel₀ _ hn_ne, sub_self]

/-- Helper: orthogonal `Q ∈ O(d)` preserves standard Euclidean inner products on `Fin d → ℝ`. -/
theorem orthogonal_mulVec_inner_invariant {d : ℕ}
    {Q : Matrix (Fin d) (Fin d) ℝ} (hQ : IsOrthogonal Q) (u w : Fin d → ℝ) :
    ∑ j : Fin d, Q.mulVec u j * Q.mulVec w j = ∑ k : Fin d, u k * w k := by
  have h1 : ∀ j : Fin d,
      Q.mulVec u j * Q.mulVec w j =
        ∑ k : Fin d, ∑ l : Fin d, (Qᵀ k j * Q j l) * (u k * w l) := by
    intro j
    simp only [Matrix.mulVec, dotProduct, Matrix.transpose_apply]
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun l _ => ?_
    ring
  simp_rw [h1]
  rw [Finset.sum_comm]
  have hswap :
      (∑ k : Fin d, ∑ j : Fin d, ∑ l : Fin d, (Qᵀ k j * Q j l) * (u k * w l)) =
      ∑ k : Fin d, ∑ l : Fin d, (∑ j : Fin d, Qᵀ k j * Q j l) * (u k * w l) := by
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun l _ => ?_
    rw [← Finset.sum_mul]
  rw [hswap]
  have hQtQ : ∀ k l : Fin d, ∑ j : Fin d, Qᵀ k j * Q j l = if k = l then (1 : ℝ) else 0 := by
    intro k l
    have hkl := congrArg (fun M : Matrix (Fin d) (Fin d) ℝ => M k l) hQ.1
    simpa only [Matrix.mul_apply, Matrix.one_apply] using hkl
  simp_rw [hQtQ]
  refine Finset.sum_congr rfl fun k _ => ?_
  simp

/-- **Exact Phonetic-Contrast Isometry Under Affine Orthogonal Speaker Adaptation.**
For every orthogonal fiber map `Q ∈ O(d)` and speaker centroid shift `b ∈ ℝ^d`,
adapting acoustic vectors `x, y ∈ ℝ^d` preserves all pairwise squared phonetic distances identically:
  `∑ j, (affineMap Q b x j - affineMap Q b y j)² = ∑ j, (x j - y j)²`. -/
theorem affineMap_dist_sq_invariant {d : ℕ}
    {Q : Matrix (Fin d) (Fin d) ℝ} (hQ : IsOrthogonal Q)
    (b x y : Fin d → ℝ) :
    ∑ j : Fin d, (affineMap Q b x j - affineMap Q b y j) ^ 2 =
      ∑ j : Fin d, (x j - y j) ^ 2 := by
  have hsub : ∀ j : Fin d,
      affineMap Q b x j - affineMap Q b y j = Q.mulVec (x - y) j := by
    intro j
    simp only [affineMap, Pi.add_apply, Matrix.mulVec_sub, Pi.sub_apply]
    ring
  simp_rw [hsub, sq]
  exact orthogonal_mulVec_inner_invariant hQ (x - y) (x - y)

/-- **Exact Centered Phonetic-Contrast Inner-Product Invariance.**
Affine orthogonal speaker adaptation preserves every centered phonetic angle / Gram inner product
between contrasts `(x - z)` and `(y - z)`. -/
theorem affineMap_centered_inner_invariant {d : ℕ}
    {Q : Matrix (Fin d) (Fin d) ℝ} (hQ : IsOrthogonal Q)
    (b x y z : Fin d → ℝ) :
    ∑ j : Fin d, (affineMap Q b x j - affineMap Q b z j) *
                 (affineMap Q b y j - affineMap Q b z j) =
      ∑ j : Fin d, (x j - z j) * (y j - z j) := by
  have hsub1 : ∀ j : Fin d,
      affineMap Q b x j - affineMap Q b z j = Q.mulVec (x - z) j := by
    intro j
    simp only [affineMap, Pi.add_apply, Matrix.mulVec_sub, Pi.sub_apply]
    ring
  have hsub2 : ∀ j : Fin d,
      affineMap Q b y j - affineMap Q b z j = Q.mulVec (y - z) j := by
    intro j
    simp only [affineMap, Pi.add_apply, Matrix.mulVec_sub, Pi.sub_apply]
    ring
  simp_rw [hsub1, hsub2]
  exact orthogonal_mulVec_inner_invariant hQ (x - z) (y - z)

/-- **Exact Base ⊕ Fiber Centering Decoupling Identity.**
For any `n ≥ 1` aligned phoneme-frame matrices `A, B ∈ ℝ^(n×d)`, any linear map `Q ∈ ℝ^(d×d)`,
and any shift `b ∈ ℝ^d`, the total squared speaker-adaptation loss splits orthogonally into:
  (1) the centered fiber Procrustes loss `‖A_c Qᵀ - B_c‖_F²`, plus
  (2) `n` times the base centroid-shift residual `‖b - (b̄ - Q *ᵥ ā)‖²`. -/
theorem affine_procrustes_centering_decoupling {n d : ℕ} (hn : 0 < n)
    (A B : Matrix (Fin n) (Fin d) ℝ)
    (Q : Matrix (Fin d) (Fin d) ℝ) (b : Fin d → ℝ) :
    ∑ i : Fin n, ∑ j : Fin d, (affineMap Q b (A i) j - B i j) ^ 2 =
      frobSq (centerCols A * Qᵀ - centerCols B) +
      (n : ℝ) * ∑ j : Fin d, (b j - (colMean B j - (Q.mulVec (colMean A)) j)) ^ 2 := by
  let r : Fin d → ℝ := fun j => b j - (colMean B j - (Q.mulVec (colMean A)) j)
  have hdecomp : ∀ (i : Fin n) (j : Fin d),
      affineMap Q b (A i) j - B i j =
        (centerCols A * Qᵀ - centerCols B) i j + r j := by
    intro i j
    have hmul : (centerCols A * Qᵀ) i j = Q.mulVec (A i) j - Q.mulVec (colMean A) j := by
      simp only [Matrix.mul_apply, centerCols, Matrix.of_apply, Matrix.transpose_apply,
        Matrix.mulVec, dotProduct]
      have hpt : ∀ k : Fin d, (A i k - colMean A k) * Q j k =
          Q j k * A i k - Q j k * colMean A k := fun k => by ring
      simp_rw [hpt, Finset.sum_sub_distrib]
    rw [Matrix.sub_apply, hmul]
    simp only [affineMap, Pi.add_apply, centerCols, Matrix.of_apply, r]
    ring
  have hsq : ∀ (i : Fin n) (j : Fin d),
      (affineMap Q b (A i) j - B i j) ^ 2 =
        ((centerCols A * Qᵀ - centerCols B) i j) ^ 2 +
        2 * (r j * (centerCols A * Qᵀ - centerCols B) i j) +
        (r j) ^ 2 := by
    intro i j
    rw [hdecomp i j]
    ring
  simp_rw [hsq, Finset.sum_add_distrib]
  have hcross_zero :
      ∑ i : Fin n, ∑ j : Fin d, 2 * (r j * (centerCols A * Qᵀ - centerCols B) i j) = 0 := by
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun j _ => ?_
    rw [← Finset.mul_sum, ← Finset.mul_sum]
    have hcol_zero : ∑ i : Fin n, (centerCols A * Qᵀ - centerCols B) i j = 0 := by
      simp only [Matrix.sub_apply, Finset.sum_sub_distrib, sum_centerCols_eq_zero hn B j, sub_zero]
      simp only [Matrix.mul_apply, Matrix.transpose_apply]
      rw [Finset.sum_comm]
      refine Finset.sum_eq_zero fun k _ => ?_
      rw [← Finset.sum_mul, sum_centerCols_eq_zero hn A k, zero_mul]
    rw [hcol_zero, mul_zero, mul_zero]
  have hr_sum :
      ∑ i : Fin n, ∑ j : Fin d, (r j) ^ 2 = (n : ℝ) * ∑ j : Fin d, (r j) ^ 2 := by
    rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  rw [hcross_zero, add_zero, hr_sum]
  rfl

/-- **Global Closed-Form Optimality of Base ⊕ Fiber Affine Procrustes Speaker Adaptation (SVD Form).**
Whenever the centered cross-covariance `(centerCols B)ᵀ * (centerCols A)` admits an SVD
`U * diag(σ) * Vᵀ` (`U, V ∈ O(d)`, `σ ≥ 0`), the closed-form pair
  `Q⋆ = U * Vᵀ ∈ O(d)`, `b⋆ = colMean B - Q⋆ *ᵥ colMean A`
globally minimizes total squared adaptation error over ALL `(Q, b) ∈ O(d) × ℝ^d`. -/
theorem affine_procrustes_optimal {n d : ℕ} (hn : 0 < n)
    (A B : Matrix (Fin n) (Fin d) ℝ)
    {U V Q : Matrix (Fin d) (Fin d) ℝ} (σ : Fin d → ℝ) (b : Fin d → ℝ)
    (hU : IsOrthogonal U) (hV : IsOrthogonal V) (hQ : IsOrthogonal Q)
    (hσ : ∀ k, 0 ≤ σ k)
    (hSVD : (centerCols B)ᵀ * centerCols A = U * Matrix.diagonal σ * Vᵀ) :
    let Qstar := U * Vᵀ
    let bstar := colMean B - Qstar.mulVec (colMean A)
    ∑ i : Fin n, ∑ j : Fin d, (affineMap Qstar bstar (A i) j - B i j) ^ 2 ≤
      ∑ i : Fin n, ∑ j : Fin d, (affineMap Q b (A i) j - B i j) ^ 2 := by
  intro Qstar bstar
  rw [affine_procrustes_centering_decoupling hn A B Qstar bstar,
      affine_procrustes_centering_decoupling hn A B Q b]
  have hbstar_zero :
      ∑ j : Fin d, (bstar j - (colMean B j - (Qstar.mulVec (colMean A)) j)) ^ 2 = 0 := by
    refine Finset.sum_eq_zero fun j _ => ?_
    simp [bstar]
  have hb_nonneg :
      0 ≤ (n : ℝ) * ∑ j : Fin d, (b j - (colMean B j - (Q.mulVec (colMean A)) j)) ^ 2 :=
    mul_nonneg (Nat.cast_nonneg n) (Finset.sum_nonneg fun j _ => sq_nonneg _)
  have hproc : frobSq (centerCols A * Qstarᵀ - centerCols B) ≤
      frobSq (centerCols A * Qᵀ - centerCols B) :=
    orthogonal_procrustes_optimal (centerCols A) (centerCols B) σ hU hV hQ hσ hSVD
  rw [hbstar_zero, mul_zero, add_zero]
  linarith

/-- **Unconditional Existence of a Global Affine Procrustes Speaker Adaptation Minimizer.**
For ANY `n ≥ 1` aligned phoneme-frame matrices `A, B ∈ ℝ^(n×d)`, there exists a globally optimal
speaker adaptation `(Q⋆, b⋆) ∈ O(d) × ℝ^d` with `b⋆ = colMean B - Q⋆ *ᵥ colMean A`. -/
theorem exists_affine_procrustes_minimizer {n d : ℕ} (hn : 0 < n)
    (A B : Matrix (Fin n) (Fin d) ℝ) :
    ∃ (Qstar : Matrix (Fin d) (Fin d) ℝ) (bstar : Fin d → ℝ),
      IsOrthogonal Qstar ∧
      bstar = colMean B - Qstar.mulVec (colMean A) ∧
      ∀ (Q : Matrix (Fin d) (Fin d) ℝ) (b : Fin d → ℝ), IsOrthogonal Q →
        ∑ i : Fin n, ∑ j : Fin d, (affineMap Qstar bstar (A i) j - B i j) ^ 2 ≤
          ∑ i : Fin n, ∑ j : Fin d, (affineMap Q b (A i) j - B i j) ^ 2 := by
  obtain ⟨Qstar, hQstar, hopt⟩ :=
    exists_orthogonal_procrustes_minimizer (centerCols A) (centerCols B)
  let bstar : Fin d → ℝ := colMean B - Qstar.mulVec (colMean A)
  refine ⟨Qstar, bstar, hQstar, rfl, fun Q b hQ => ?_⟩
  rw [affine_procrustes_centering_decoupling hn A B Qstar bstar,
      affine_procrustes_centering_decoupling hn A B Q b]
  have hbstar_zero :
      ∑ j : Fin d, (bstar j - (colMean B j - (Qstar.mulVec (colMean A)) j)) ^ 2 = 0 := by
    refine Finset.sum_eq_zero fun j _ => ?_
    simp [bstar]
  have hb_nonneg :
      0 ≤ (n : ℝ) * ∑ j : Fin d, (b j - (colMean B j - (Q.mulVec (colMean A)) j)) ^ 2 :=
    mul_nonneg (Nat.cast_nonneg n) (Finset.sum_nonneg fun j _ => sq_nonneg _)
  have hproc := hopt Q hQ
  rw [hbstar_zero, mul_zero, add_zero]
  linarith

/-- **Strict Uniqueness of the Optimal Base Translation for Any Fixed Fiber Map `Q`.**
For `n ≥ 1` and any `Q`, any base shift `b ≠ colMean B - Q *ᵥ colMean A` incurs strictly higher
total adaptation error than `b⋆ = colMean B - Q *ᵥ colMean A`. -/
theorem affine_procrustes_translation_strictly_optimal {n d : ℕ} (hn : 0 < n)
    (A B : Matrix (Fin n) (Fin d) ℝ)
    (Q : Matrix (Fin d) (Fin d) ℝ) {b : Fin d → ℝ}
    (hne : b ≠ colMean B - Q.mulVec (colMean A)) :
    let bstar := colMean B - Q.mulVec (colMean A)
    ∑ i : Fin n, ∑ j : Fin d, (affineMap Q bstar (A i) j - B i j) ^ 2 <
      ∑ i : Fin n, ∑ j : Fin d, (affineMap Q b (A i) j - B i j) ^ 2 := by
  intro bstar
  rw [affine_procrustes_centering_decoupling hn A B Q bstar,
      affine_procrustes_centering_decoupling hn A B Q b]
  have hbstar_zero :
      ∑ j : Fin d, (bstar j - (colMean B j - (Q.mulVec (colMean A)) j)) ^ 2 = 0 := by
    refine Finset.sum_eq_zero fun j _ => ?_
    simp [bstar]
  have hex : ∃ j : Fin d, b j ≠ colMean B j - (Q.mulVec (colMean A)) j := by
    by_contra hall
    push Not at hall
    exact hne (funext fun j => by simpa [Pi.sub_apply] using hall j)
  obtain ⟨j₀, hj₀⟩ := hex
  have hterm : 0 < (b j₀ - (colMean B j₀ - (Q.mulVec (colMean A)) j₀)) ^ 2 :=
    sq_pos_of_ne_zero (sub_ne_zero.mpr hj₀)
  have hsum_pos : 0 < ∑ j : Fin d, (b j - (colMean B j - (Q.mulVec (colMean A)) j)) ^ 2 :=
    lt_of_lt_of_le hterm
      (Finset.single_le_sum (f := fun j => (b j - (colMean B j - (Q.mulVec (colMean A)) j)) ^ 2)
        (fun j _ => sq_nonneg _) (Finset.mem_univ j₀))
  have hn_pos : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr hn
  have hpen_pos : 0 < (n : ℝ) * ∑ j : Fin d, (b j - (colMean B j - (Q.mulVec (colMean A)) j)) ^ 2 :=
    mul_pos hn_pos hsum_pos
  rw [hbstar_zero, mul_zero, add_zero]
  linarith

end AffineProcrustesSpeakerAdaptation

/-! ## 4. Exact `C¹` Continuous-Phase Multi-Harmonic Glottal Oscillator vs. Frame-Reset Discontinuity -/

section ContinuousPhaseGlottalOscillator

/-- Continuous cumulative glottal phase `φ(t) = φ₀ + 2π ∫₀ᵗ F₀(τ) dτ`. -/
noncomputable def glottalPhase (φ0 : ℝ) (F0 : ℝ → ℝ) (t : ℝ) : ℝ :=
  φ0 + 2 * Real.pi * ∫ τ in (0 : ℝ)..t, F0 τ

/-- Single harmonic partial `cos(k · φ(t) + ψ)` driven by cumulative glottal phase `φ`. -/
noncomputable def harmonicPartial (φ0 : ℝ) (F0 : ℝ → ℝ) (k ψ t : ℝ) : ℝ :=
  Real.cos (k * glottalPhase φ0 F0 t + ψ)

/-- Multi-harmonic glottal oscillator source with time-varying harmonic amplitudes `a_h(t)`,
harmonic multipliers `k_h`, and static phase offsets `ψ_h`. -/
noncomputable def multiHarmonicGlottal {H : ℕ}
    (φ0 : ℝ) (F0 : ℝ → ℝ)
    (a : Fin H → ℝ → ℝ) (k ψ : Fin H → ℝ) (t : ℝ) : ℝ :=
  ∑ h : Fin H, a h t * harmonicPartial φ0 F0 (k h) (ψ h) t

/-- Piecewise frame-reset waveform that resets instantaneous phase to `0` at boundary `t1`. -/
noncomputable def frameResetWaveform (φ : ℝ → ℝ) (t1 ω_next t : ℝ) : ℝ :=
  if t < t1 then Real.cos (φ t) else Real.cos (ω_next * (t - t1))

/-- **Exact Instantaneous Glottal Angular Frequency (`dφ/dt = 2π F₀(t)`).**
For any continuous pitch trajectory `F0 : ℝ → ℝ`, `glottalPhase φ0 F0` has exact derivative
`2π F₀(t)` at every instant `t : ℝ`. -/
theorem glottalPhase_hasDerivAt (φ0 : ℝ) {F0 : ℝ → ℝ} (hF : Continuous F0) (t : ℝ) :
    HasDerivAt (glottalPhase φ0 F0) (2 * Real.pi * F0 t) t := by
  have hint : HasDerivAt (fun u => ∫ τ in (0 : ℝ)..u, F0 τ) (F0 t) t :=
    intervalIntegral.integral_hasDerivAt_right
      (hF.intervalIntegrable 0 t)
      (hF.measurable.stronglyMeasurable.stronglyMeasurableAtFilter)
      hF.continuousAt
  have hscaled := hint.const_mul (2 * Real.pi)
  have hshifted := hscaled.const_add φ0
  exact hshifted

/-- **Strict Monotonicity of Continuous Positive-Pitch Glottal Phase.**
Whenever `F0` is continuous and strictly positive everywhere, cumulative glottal phase `φ` is
strictly increasing (`StrictMono φ`). -/
theorem glottalPhase_strictMono (φ0 : ℝ) {F0 : ℝ → ℝ}
    (hF : Continuous F0) (hpos : ∀ t, 0 < F0 t) :
    StrictMono (glottalPhase φ0 F0) := by
  refine strictMono_of_deriv_pos fun t => ?_
  rw [(glottalPhase_hasDerivAt φ0 hF t).deriv]
  exact mul_pos (mul_pos two_pos Real.pi_pos) (hpos t)

/-- **Exact `C¹` Smoothness of Cumulative Glottal Phase.** -/
theorem glottalPhase_contDiff_one (φ0 : ℝ) {F0 : ℝ → ℝ} (hF : Continuous F0) :
    ContDiff ℝ 1 (glottalPhase φ0 F0) := by
  rw [contDiff_one_iff_deriv]
  refine ⟨fun t => (glottalPhase_hasDerivAt φ0 hF t).differentiableAt, ?_⟩
  have hderiv : deriv (glottalPhase φ0 F0) = fun t => 2 * Real.pi * F0 t :=
    funext fun t => (glottalPhase_hasDerivAt φ0 hF t).deriv
  rw [hderiv]
  exact continuous_const.mul hF

/-- **Exact Instantaneous Angular Frequency of the `k`-th Harmonic Phase (`k · 2π F₀(t)`).** -/
theorem harmonicPhase_hasDerivAt (φ0 : ℝ) {F0 : ℝ → ℝ} (hF : Continuous F0) (k ψ t : ℝ) :
    HasDerivAt (fun u => k * glottalPhase φ0 F0 u + ψ) (k * (2 * Real.pi * F0 t)) t :=
  ((glottalPhase_hasDerivAt φ0 hF t).const_mul k).add_const ψ

/-- **Exact Derivative of Every Continuous-Phase Harmonic Partial.** -/
theorem harmonicPartial_hasDerivAt (φ0 : ℝ) {F0 : ℝ → ℝ} (hF : Continuous F0) (k ψ t : ℝ) :
    HasDerivAt (harmonicPartial φ0 F0 k ψ)
      (-Real.sin (k * glottalPhase φ0 F0 t + ψ) * (k * (2 * Real.pi * F0 t))) t := by
  have hcomp := (Real.hasDerivAt_cos (k * glottalPhase φ0 F0 t + ψ)).comp t
    (harmonicPhase_hasDerivAt φ0 hF k ψ t)
  exact hcomp

/-- **Exact `C¹` Continuity of Every Continuous-Phase Harmonic Partial.** -/
theorem harmonicPartial_contDiff_one (φ0 : ℝ) {F0 : ℝ → ℝ} (hF : Continuous F0) (k ψ : ℝ) :
    ContDiff ℝ 1 (harmonicPartial φ0 F0 k ψ) := by
  have hphase : ContDiff ℝ 1 (fun t => k * glottalPhase φ0 F0 t + ψ) :=
    (contDiff_const.mul (glottalPhase_contDiff_one φ0 hF)).add contDiff_const
  exact Real.contDiff_cos.comp hphase

/-- **Exact `C¹` Continuity of a Full Multi-Harmonic Glottal Oscillator Source.**
Any finite superposition of continuous-phase harmonics modulated by `C¹` amplitude envelopes is `C¹`
(and hence continuous everywhere with zero phase clicks across arbitrary frame boundaries). -/
theorem multiHarmonicGlottal_contDiff_one {H : ℕ}
    (φ0 : ℝ) {F0 : ℝ → ℝ} (hF : Continuous F0)
    (a : Fin H → ℝ → ℝ) (ha : ∀ h : Fin H, ContDiff ℝ 1 (a h))
    (k ψ : Fin H → ℝ) :
    ContDiff ℝ 1 (multiHarmonicGlottal φ0 F0 a k ψ) := by
  unfold multiHarmonicGlottal
  exact ContDiff.sum fun h _ => (ha h).mul (harmonicPartial_contDiff_one φ0 hF (k h) (ψ h))

/-- **Exact Algebraic Jump of Frame-Reset Phase Discontinuity (`|cos(0) - cos(π)| = 2`).** -/
theorem frame_reset_boundary_jump_eq_two {φ : ℝ → ℝ} {t1 : ℝ} (hφ : φ t1 = Real.pi) :
    |Real.cos 0 - Real.cos (φ t1)| = 2 ∧ |Real.cos 0 - Real.cos (φ t1)| ≠ 0 := by
  rw [hφ, Real.cos_zero, Real.cos_pi]
  norm_num

/-- **Topological Discontinuity of Frame-Reset Synthesis at `φ(t1) = π`.**
If incoming phase `φ` is continuous and reaches `φ(t1) = π` at frame boundary `t1`, resetting the
phase to `0` at `t1` breaks continuity (`¬ ContinuousAt (frameResetWaveform φ t1 ω_next) t1`). -/
theorem frame_reset_not_continuousAt {φ : ℝ → ℝ} {t1 ω_next : ℝ}
    (hcont : Continuous φ) (hφ : φ t1 = Real.pi) :
    ¬ ContinuousAt (frameResetWaveform φ t1 ω_next) t1 := by
  intro hc
  have hval : frameResetWaveform φ t1 ω_next t1 = 1 := by
    simp [frameResetWaveform]
  have hleft : ContinuousAt (fun t => Real.cos (φ t)) t1 :=
    (Real.continuous_cos.comp hcont).continuousAt
  rw [Metric.continuousAt_iff] at hc hleft
  obtain ⟨δ₁, hδ₁, h1⟩ := hc 1 one_pos
  obtain ⟨δ₂, hδ₂, h2⟩ := hleft 1 one_pos
  let δ : ℝ := min δ₁ δ₂ / 2
  have hδ_pos : 0 < δ := half_pos (lt_min hδ₁ hδ₂)
  let t : ℝ := t1 - δ
  have ht_lt : t < t1 := by dsimp only [t]; linarith
  have hdist1 : dist t t1 < δ₁ := by
    rw [Real.dist_eq]
    have hsub : t - t1 = -δ := by dsimp only [t]; ring
    rw [hsub, abs_neg, abs_of_pos hδ_pos]
    have hmin : min δ₁ δ₂ ≤ δ₁ := min_le_left δ₁ δ₂
    dsimp only [δ]
    linarith
  have hdist2 : dist t t1 < δ₂ := by
    rw [Real.dist_eq]
    have hsub : t - t1 = -δ := by dsimp only [t]; ring
    rw [hsub, abs_neg, abs_of_pos hδ_pos]
    have hmin : min δ₁ δ₂ ≤ δ₂ := min_le_right δ₁ δ₂
    dsimp only [δ]
    linarith
  have hg1 := h1 hdist1
  have hg2 := h2 hdist2
  have hgt : frameResetWaveform φ t1 ω_next t = Real.cos (φ t) := by
    simp [frameResetWaveform, ht_lt]
  rw [hgt, hval, Real.dist_eq] at hg1
  rw [hφ, Real.cos_pi, Real.dist_eq] at hg2
  have hgt_pos : 0 < Real.cos (φ t) := by linarith [(abs_lt.mp hg1).1]
  have hgt_neg : Real.cos (φ t) < 0 := by linarith [(abs_lt.mp hg2).2]
  linarith

/-- **Explicit Non-Vacuity Witness Contrasting Continuous-Phase vs. Frame-Reset Synthesis.**
For any positive frame duration `t1 > 0` and constant strictly positive pitch `F0(t) = 1 / (2 t1)`:
1. `F0` is continuous and strictly positive everywhere;
2. cumulative phase reaches `glottalPhase 0 F0 t1 = π`;
3. resetting phase to `0` at `t1` yields exact boundary jump `|cos(0) - cos(φ(t1))| = 2 ≠ 0` and
   is discontinuous at `t1` (`¬ ContinuousAt (frameResetWaveform ...) t1`);
4. the continuous-phase harmonic partial `harmonicPartial 0 F0 1 0` is `C¹` (hence continuous at `t1`). -/
theorem frame_reset_phase_discontinuity_witness {t1 : ℝ} (ht1 : 0 < t1) (ω_next : ℝ) :
    let F0 : ℝ → ℝ := fun _ => 1 / (2 * t1)
    let φ : ℝ → ℝ := glottalPhase 0 F0
    Continuous F0 ∧
    (∀ t, 0 < F0 t) ∧
    φ t1 = Real.pi ∧
    |Real.cos 0 - Real.cos (φ t1)| = 2 ∧
    ¬ ContinuousAt (frameResetWaveform φ t1 ω_next) t1 ∧
    ContDiff ℝ 1 (harmonicPartial 0 F0 1 0) := by
  intro F0 φ
  have hcontF : Continuous F0 := continuous_const
  have hposF : ∀ t, 0 < F0 t := fun _ => div_pos one_pos (mul_pos two_pos ht1)
  have hφt1 : φ t1 = Real.pi := by
    dsimp only [φ, F0, glottalPhase]
    rw [intervalIntegral.integral_const, smul_eq_mul]
    have ht1_ne : t1 ≠ 0 := ne_of_gt ht1
    field_simp [ht1_ne]
    ring
  have hcontφ : Continuous φ := (glottalPhase_contDiff_one 0 hcontF).continuous
  exact ⟨hcontF, hposF, hφt1,
    (frame_reset_boundary_jump_eq_two hφt1).1,
    frame_reset_not_continuousAt hcontφ hφt1,
    harmonicPartial_contDiff_one 0 hcontF 1 0⟩

end ContinuousPhaseGlottalOscillator

/-! ## Registered Foundation Nodes -/

section RegisteredNodes

def node_abs_tanh_half_lt_one : Foundation.Meta.NodeMeta :=
  { decl := ``abs_tanh_half_lt_one,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "LAR OPEN-INTERVAL BOUND: for every ℓ ∈ ℝ, |tanh(ℓ / 2)| < 1",
    paper := "Zero-NN Acoustic Oscillator Synthesis Lean Formalization 2026-12-03" }

def node_kelly_lochbaum_junction_flux_conservation : Foundation.Meta.NodeMeta :=
  { decl := ``kelly_lochbaum_junction_flux_conservation,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: delay-free 4-multiplier Kelly-Lochbaum scattering junction"],
    title := "KELLY–LOCHBAUM JUNCTION FLUX CONSERVATION: (1 - k)(f_next² - b_next²) = (1 + k)(f_m² - b_m²)",
    paper := "Zero-NN Acoustic Oscillator Synthesis Lean Formalization 2026-12-03" }

def node_kelly_lochbaum_chain_power_conservation : Foundation.Meta.NodeMeta :=
  { decl := ``kelly_lochbaum_chain_power_conservation,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: delay-free 4-multiplier Kelly-Lochbaum vocal-tract scattering chain (pressure-wave reflection convention)"],
    title := "KELLY–LOCHBAUM M-SEGMENT VOCAL-TRACT POWER CONSERVATION (PRESSURE WAVES): A_M(f_M² - b_M²) = A_0(f_0² - b_0²)",
    paper := "Zero-NN Acoustic Oscillator Synthesis Lean Formalization 2026-12-03" }

def node_kelly_lochbaum_chain_velocity_power_conservation : Foundation.Meta.NodeMeta :=
  { decl := ``kelly_lochbaum_chain_velocity_power_conservation,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: delay-free 4-multiplier Kelly-Lochbaum vocal-tract scattering chain (volume-velocity reflection convention)"],
    title := "KELLY–LOCHBAUM M-SEGMENT VOCAL-TRACT POWER CONSERVATION (VELOCITY WAVES): A_M⁻¹(f_M² - b_M²) = A_0⁻¹(f_0² - b_0²)",
    paper := "Zero-NN Acoustic Oscillator Synthesis Lean Formalization 2026-12-03" }

def node_passive_lip_boundary_dissipates_energy : Foundation.Meta.NodeMeta :=
  { decl := ``passive_lip_boundary_dissipates_energy,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: strictly passive lip reflection boundary b_M = r_L f_M with |r_L| < 1"],
    title := "PASSIVE LIP RADIATIVE DISSIPATION: b_M = r_L f_M with |r_L| < 1 and f_M ≠ 0 implies A_M(f_M² - b_M²) > 0",
    paper := "Zero-NN Acoustic Oscillator Synthesis Lean Formalization 2026-12-03" }

def node_existsUnique_oscillator_minimizer : Foundation.Meta.NodeMeta :=
  { decl := ``existsUnique_oscillator_minimizer,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: forward-difference first-order scalar-lam1 MLPG surrogate (distinct from central-difference + second-difference runtime MLPG)"],
    title := "COUPLED-OSCILLATOR SURROGATE EXISTENCE & UNIQUENESS: unique global minimizer characterized by Euler–Lagrange stationarity",
    paper := "Zero-NN Acoustic Oscillator Synthesis Lean Formalization 2026-12-03" }

def node_oscillator_variance_collapse : Foundation.Meta.NodeMeta :=
  { decl := ``oscillator_variance_collapse,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: uniform-lam0 forward-difference first-order smoothing surrogate with zero delta targets (v = 0)"],
    title := "VARIANCE-COLLAPSE OBSTRUCTION (FORWARD-DIFFERENCE SURROGATE): uniform-stiffness coupled smoothing strictly contracts empirical variance on every non-constant target",
    paper := "Zero-NN Acoustic Oscillator Synthesis Lean Formalization 2026-12-03" }

def node_varianceRestored_centeredEnergy : Foundation.Meta.NodeMeta :=
  { decl := ``varianceRestored_centeredEnergy,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: exact scalar global-variance rescaling (runtime GV post-filters may clip or taper near span edges)"],
    title := "COHERENCE-CAPITAL VARIANCE RESTORATION: centered rescaling recovers exact target centered energy V_target",
    paper := "Zero-NN Acoustic Oscillator Synthesis Lean Formalization 2026-12-03" }

def node_varianceRestored_unit_sphere_invariant : Foundation.Meta.NodeMeta :=
  { decl := ``varianceRestored_unit_sphere_invariant,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "COHERENCE-CAPITAL UNIT-SPHERE INVARIANCE: centered rescaling preserves exact normalized deviation direction",
    paper := "Zero-NN Acoustic Oscillator Synthesis Lean Formalization 2026-12-03" }

def node_affineMap_dist_sq_invariant : Foundation.Meta.NodeMeta :=
  { decl := ``affineMap_dist_sq_invariant,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "PHONETIC-CONTRAST ISOMETRY: affine orthogonal map x ↦ Q *ᵥ x + b preserves all pairwise squared distances",
    paper := "Zero-NN Acoustic Oscillator Synthesis Lean Formalization 2026-12-03" }

def node_affine_procrustes_centering_decoupling : Foundation.Meta.NodeMeta :=
  { decl := ``affine_procrustes_centering_decoupling,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "BASE ⊕ FIBER CENTERING DECOUPLING: affine Frobenius loss splits orthogonally into centered Procrustes loss plus centroid penalty",
    paper := "Zero-NN Acoustic Oscillator Synthesis Lean Formalization 2026-12-03" }

def node_exists_affine_procrustes_minimizer : Foundation.Meta.NodeMeta :=
  { decl := ``exists_affine_procrustes_minimizer,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: unweighted orthogonal Procrustes over O(d) (excludes polar regularization, clipped scaling, and VTLN warps)"],
    title := "AFFINE PROCRUSTES GLOBAL OPTIMALITY & EXISTENCE: closed-form (Q⋆, b⋆) ∈ O(d) × ℝ^d globally minimizes unweighted squared alignment error",
    paper := "Zero-NN Acoustic Oscillator Synthesis Lean Formalization 2026-12-03" }

def node_glottalPhase_hasDerivAt : Foundation.Meta.NodeMeta :=
  { decl := ``glottalPhase_hasDerivAt,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CONTINUOUS-PHASE GLOTTAL DERIVATIVE: cumulative phase φ(t) = φ₀ + 2π ∫₀ᵗ F₀(τ) dτ has exact derivative 2π F₀(t)",
    paper := "Zero-NN Acoustic Oscillator Synthesis Lean Formalization 2026-12-03" }

def node_glottalPhase_strictMono : Foundation.Meta.NodeMeta :=
  { decl := ``glottalPhase_strictMono,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CONTINUOUS-PHASE GLOTTAL MONOTONICITY: continuous strictly positive F₀ yields strictly increasing cumulative phase",
    paper := "Zero-NN Acoustic Oscillator Synthesis Lean Formalization 2026-12-03" }

def node_multiHarmonicGlottal_contDiff_one : Foundation.Meta.NodeMeta :=
  { decl := ``multiHarmonicGlottal_contDiff_one,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: static per-harmonic phase offsets ψ_h (time-varying harmonic phase splines are outside theorem scope)"],
    title := "MULTI-HARMONIC C¹ REGULARITY: finite C¹-envelope superposition of continuous-phase harmonics is C¹ everywhere",
    paper := "Zero-NN Acoustic Oscillator Synthesis Lean Formalization 2026-12-03" }

def node_frame_reset_phase_discontinuity_witness : Foundation.Meta.NodeMeta :=
  { decl := ``frame_reset_phase_discontinuity_witness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FRAME-RESET PHASE DISCONTINUITY WITNESS: resetting phase to 0 at φ(t1) = π creates jump |cos(0) - cos(π)| = 2 and breaks continuity",
    paper := "Zero-NN Acoustic Oscillator Synthesis Lean Formalization 2026-12-03" }

end RegisteredNodes

end Foundation.Rung0.AcousticOscillatorSynthesis
