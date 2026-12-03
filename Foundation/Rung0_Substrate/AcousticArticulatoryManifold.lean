/-
Rung 0 (substrate) — First-Principles Articulatory Manifold Physics for Pure-Physics Speech Synthesis:
1. Critically Damped 2nd-Order Articulatory Oscillator ODE, `C¹` Target-Switch Continuity,
   Lyapunov Energy Decay, Positive ZOH Impulse Weights & Open-Simplex LSF Invariance
2. Bilinear Möbius Vocal-Tract-Length (VTL) Group Law `Φ_a ∘ Φ_b = Φ_{(a+b)/(1+ab)}`,
   Exact Inverse `Φ_{-a} ∘ Φ_a = id`, Boundary Fixation & Open-Simplex Automorphism
3. Zero-Drift Center-Preserving LSF Pole-Pair Q-Conservation & Open-Simplex Preservation
4. Voiced-Manifold Unvoiced Logit-Bleed Bias Theorem (Strict Periodic Power Loss Under Logit Mixing)
5. Multi-Speaker Orthogonal Base (+) Speaker Fiber Pythagorean Variance Decomposition

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta + Rung-0 modules only, zero `sorry`):
1. **Critically Damped 2nd-Order Articulatory Oscillator, Lyapunov Stability & Simplex Invariance:**
   - `critDampedStep_zero`, `critDampedStep_hasDerivAt`, `critDampedStep_deriv_zero`,
     `critDampedStep_deriv_at_zero`, `critDampedStep_vel_hasDerivAt`, `critDampedStep_ode`:
     The critically damped unit-step response `s(t) = 1 - e^{-ω₀ t}(1 + ω₀ t)` vanishes with
     vanishing first derivative at `t = 0` (exact `C¹` continuity at phoneme target switches) and
     satisfies the exact 2nd-order ODE `s''(t) + 2 ω₀ s'(t) + ω₀² (s(t) - 1) = 0` for all `t ∈ ℝ`.
   - `zoh_g0_nonneg`, `critDampedStep_mem_Ico`, `critDampedStep_strictMonoOn`:
     For `ω₀ > 0` and `t ≥ 0`, `0 ≤ s(t) < 1` (zero overshoot) and `s` is strictly increasing on
     `[0, ∞)`, proving both nonnegativity of the leading zero-order-hold (ZOH) diagonal weight
     `g₀(a) = 1 - e^{-a}(1 + a) ≥ 0` and strict positivity of every causal ZOH step increment
     `s(t₂) - s(t₁) > 0` for `0 ≤ t₁ < t₂`.
   - `critDamped_lyapunov_hasDerivAt` & `critDamped_lyapunov_deriv_nonpos`:
     For ANY differentiable trajectory `(q, v)` satisfying `q'(t) = v(t)` and
     `v'(t) = -2 ω₀ v(t) - ω₀² (q(t) - q*)`, the quadratic Lyapunov energy
     `V(t) = (1/2) v(t)² + (1/2) ω₀² (q(t) - q*)²` has exact derivative `-2 ω₀ v(t)² ≤ 0`
     whenever `ω₀ ≥ 0`.
   - `convexMatrix_preserves_IsValidLSF` & `convexMatrix_traj_preserves_IsValidLSF`:
     Any row-stochastic causal/ZOH trajectory matrix acting on a sequence of valid vocal-tract LSF
     vectors (`∀ j, IsValidLSF (u j)`) preserves strict open-simplex validity `IsValidLSF` at
     every frame (reusing `lsf_convex_comb_valid`).
2. **Bilinear Möbius Vocal-Tract-Length (VTL) Group Law & Open-Simplex Automorphism:**
   - `bilinearWarp_zero`, `bilinearWarp_pi`, `bilinearWarp_zero_param`, `bilinearWarp_mem_Ioo`,
     `bilinearWarp_preserves_IsValidLSF`:
     For every warp parameter `|a| < 1`, `bilinearWarp a` fixes both DC (`0`) and Nyquist (`π`),
     maps `(0, π)` into `(0, π)`, and preserves `IsValidLSF` identically (reusing
     `bilinearWarp_strictMono` from `AcousticLowSpectrumPhysics`).
   - `mobius_param_denom_pos`, `mobius_param_mem_Ioo`,
     `blaschkeAllPass_denom_ne_zero_of_norm_le_one`, `blaschkeAllPass_comp`:
     On the closed unit disk `‖z‖ ≤ 1`, first-order real Blaschke all-pass factors
     `B_a(z) = (z - a) / (1 - a z)` form a 1-parameter abelian Möbius group with composition
     `B_a(B_b(z)) = B_{(a+b)/(1+ab)}(z)` and `|(a + b) / (1 + a b)| < 1`.
   - `bilinearWarp_comp_exp`, `bilinearWarp_comp`, `bilinearWarp_inv`:
     Connecting `B_a(e^{-iω}) = e^{-i bilinearWarp a ω}` via `blaschkeAllPass_eq_exp_neg_bilinearWarp`
     proves the exact real VTL group law `bilinearWarp a (bilinearWarp b ω) =
     bilinearWarp ((a + b) / (1 + a b)) ω` and exact inverse
     `bilinearWarp (-a) (bilinearWarp a ω) = ω` for all `|a|, |b| < 1` and `ω ∈ (0, π)`.
3. **Zero-Drift Center-Preserving LSF Pole-Pair Q-Conservation:**
   - `lsfPairContract_midpoint`, `lsfPairContract_narrows_gap`,
     `lsfPairContract_preserves_IsValidLSF`:
     Symmetrically contracting an adjacent LSF pole pair `(k₀, k₁)` (`k₀ + 1 = k₁`) inward by
     `0 < δ < (w k₁ - w k₀) / 2` leaves the pair midpoint `(w k₀ + w k₁) / 2` strictly invariant
     (zero formant center-frequency drift), strictly narrows the bandwidth-governing gap
     `w' k₁ - w' k₀ < w k₁ - w k₀`, and preserves global `IsValidLSF` ordering across all `P` poles.
4. **Voiced-Manifold Unvoiced Logit-Bleed Bias Theorem:**
   - `bapSigmoid_mem_Ioo`, `bapSigmoid_strictMono`, `periodicPowerFrac_strictAnti`,
     `unvoiced_logit_bleed_reduces_periodicPower`:
     The logistic aperiodicity map `σ(z) = 1 / (1 + e^{-z})` lies in `(0, 1)` and is strictly
     increasing, so periodic power fraction `1 - σ(z)²` is strictly decreasing; consequently, any
     positive unvoiced-frame logit bleed `ε > 0` toward `M_uv > μ_v` strictly reduces voiced
     periodic power `1 - σ((1 - ε) μ_v + ε M_uv)² < 1 - σ(μ_v)²`.
5. **Multi-Speaker Orthogonal Base (+) Speaker Fiber Pythagorean Decomposition:**
   - `centered_pythagorean_sum`, `multispeaker_base_fiber_orthogonality`,
     `multispeaker_globalMean_eq_weighted_spkMean`, `multispeaker_base_fiber_pythagorean`:
     In any real `InnerProductSpace ℝ E`, total squared deviation around the global mean decomposes
     orthogonally and without cross-terms into exact between-speaker Fiber variance
     `∑_s |U_s| ‖μ_s - μ_all‖²` plus within-speaker phonetic Base variance
     `∑_s ∑_{i ∈ U_s} ‖x_{s,i} - μ_s‖²`.

HARD BOUNDARY (do not round up):
- Proves exact deterministic calculus, Lyapunov, complex-analytic Möbius, order-simplex, logistic,
  and Hilbert-space variance identities of the idealized operators defined below.
- Family 1 proves continuous-time ODE / Lyapunov decay and row-stochastic preservation of the open
  LSF simplex `0 < w₀ < ⋯ < w_{P-1} < π`; connecting LSF simplex validity to Schur–Cohn /
  Soong–Juang minimum-phase all-pole filter stability is a classical external theorem not formalized
  here, and exact discretization parity of any Python ZOH matrix implementation is verified
  separately by numerical tests (`verify_articulatory_manifold_math.py`).
- Family 2 proves the exact 1-parameter abelian Möbius group law for the idealized bilinear
  all-pass frequency warp `bilinearWarp`; real human vocal-tract length differences involve
  non-uniform cavity scaling beyond a single scalar Möbius parameter `a ∈ (-1, 1)`.
- Family 3 proves algebraic midpoint conservation, gap narrowing, and global open-simplex ordering
  preservation for an adjacent LSF pair contraction; mapping LSF spacing directly to formant
  `Q`-factor / acoustic resonance sharpness is a standard LPC/LSF modelling correspondence.
- Family 4 proves strict monotonicity of `1 - σ(z)²` under convex logit mixing; empirical voice
  quality, buzziness, or breathiness perception are NOT claimed.
- Family 5 proves the exact finite-sample Hilbert-space orthogonal sum-of-squares decomposition for
  arbitrary grouped vectors; whether empirical multi-speaker LSF manifolds have small cross-speaker
  phonetic interaction residuals is an empirical property outside theorem scope.
- Every registered `NodeMeta` node whose title invokes an acoustic/articulatory physical model
  carries an explicit `modelling-correspondence: ...` tag in `NodeMeta.imports`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.AcousticLowSpectrumPhysics
import Foundation.Rung0_Substrate.AcousticFailureModesAndGeneralization

set_option autoImplicit false

namespace Foundation.Rung0.AcousticArticulatory

open Foundation.Meta Finset
open Foundation.Rung0.AcousticLowSpectrumPhysics
open Foundation.Rung0.AcousticFailureModesAndGeneralization

/-! ## 1. Critically Damped 2nd-Order Articulatory Oscillator ODE, Lyapunov Stability & Simplex Invariance -/

section CriticallyDampedOscillator

/-- Critically damped 2nd-order articulatory unit-step response at natural frequency `w0`:
`critDampedStep w0 t = 1 - exp(-w0 * t) * (1 + w0 * t)`. -/
noncomputable def critDampedStep (w0 t : ℝ) : ℝ :=
  1 - Real.exp (-w0 * t) * (1 + w0 * t)

/-- Quadratic mechanical Lyapunov energy for a 2nd-order articulatory oscillator `(q, v)` with
natural frequency `w0` and equilibrium target `q_star`:
`V(t) = (1/2) * v(t)² + (1/2) * w0² * (q(t) - q_star)²`. -/
noncomputable def critDampedLyapunov (w0 q_star : ℝ) (q v : ℝ → ℝ) (t : ℝ) : ℝ :=
  (1 / 2 : ℝ) * (v t) ^ 2 + (1 / 2 : ℝ) * w0 ^ 2 * (q t - q_star) ^ 2

/-- Initial displacement vanishes identically: `critDampedStep w0 0 = 0`. -/
theorem critDampedStep_zero (w0 : ℝ) : critDampedStep w0 0 = 0 := by
  unfold critDampedStep
  simp

/-- Exact first derivative (velocity) of the critically damped unit-step response:
`s'(t) = w0² * t * exp(-w0 * t)`. -/
theorem critDampedStep_hasDerivAt (w0 t : ℝ) :
    HasDerivAt (critDampedStep w0) (w0 ^ 2 * t * Real.exp (-w0 * t)) t := by
  unfold critDampedStep
  have hlin1 : HasDerivAt (fun s : ℝ => -w0 * s) (-w0) t := by
    simpa using (hasDerivAt_id t).const_mul (-w0)
  have hexp : HasDerivAt (fun s : ℝ => Real.exp (-w0 * s)) (Real.exp (-w0 * t) * (-w0)) t := by
    simpa only [Function.comp_def] using (Real.hasDerivAt_exp (-w0 * t)).comp t hlin1
  have hlin2 : HasDerivAt (fun s : ℝ => 1 + w0 * s) w0 t := by
    have hmul : HasDerivAt (fun s : ℝ => w0 * s) w0 t := by
      simpa using (hasDerivAt_id t).const_mul w0
    exact hmul.const_add (1 : ℝ)
  have hprod := hexp.mul hlin2
  have hsub := (hasDerivAt_const t (1 : ℝ)).sub hprod
  have hval :
      (0 : ℝ) - (Real.exp (-w0 * t) * (-w0) * (1 + w0 * t) + Real.exp (-w0 * t) * w0) =
        w0 ^ 2 * t * Real.exp (-w0 * t) := by
    ring
  rwa [hval] at hsub

/-- Vanishing initial velocity formula at `t = 0` (strict `C¹` continuity at target switches). -/
theorem critDampedStep_deriv_zero (w0 : ℝ) :
    w0 ^ 2 * 0 * Real.exp (-w0 * 0) = 0 := by
  simp

/-- Exact `deriv` at `t = 0` vanishes: `deriv (critDampedStep w0) 0 = 0`. -/
theorem critDampedStep_deriv_at_zero (w0 : ℝ) :
    deriv (critDampedStep w0) 0 = 0 := by
  rw [(critDampedStep_hasDerivAt w0 0).deriv, critDampedStep_deriv_zero]

/-- Exact second derivative (acceleration) of the critically damped unit-step response:
`s''(t) = w0² * (1 - w0 * t) * exp(-w0 * t)`. -/
theorem critDampedStep_vel_hasDerivAt (w0 t : ℝ) :
    HasDerivAt (fun s => w0 ^ 2 * s * Real.exp (-w0 * s))
      (w0 ^ 2 * (1 - w0 * t) * Real.exp (-w0 * t)) t := by
  have h1 : HasDerivAt (fun s : ℝ => w0 ^ 2 * s) (w0 ^ 2) t := by
    simpa using (hasDerivAt_id t).const_mul (w0 ^ 2)
  have hlin : HasDerivAt (fun s : ℝ => -w0 * s) (-w0) t := by
    simpa using (hasDerivAt_id t).const_mul (-w0)
  have hexp : HasDerivAt (fun s : ℝ => Real.exp (-w0 * s)) (Real.exp (-w0 * t) * (-w0)) t := by
    simpa only [Function.comp_def] using (Real.hasDerivAt_exp (-w0 * t)).comp t hlin
  have hprod := h1.mul hexp
  have hval :
      w0 ^ 2 * Real.exp (-w0 * t) + w0 ^ 2 * t * (Real.exp (-w0 * t) * (-w0)) =
        w0 ^ 2 * (1 - w0 * t) * Real.exp (-w0 * t) := by
    ring
  rwa [hval] at hprod

/-- **Exact Critically Damped 2nd-Order Articulatory Oscillator ODE.**
`s''(t) + 2 w0 s'(t) + w0² (s(t) - 1) = 0` identically for all `w0, t ∈ ℝ`. -/
theorem critDampedStep_ode (w0 t : ℝ) :
    w0 ^ 2 * (1 - w0 * t) * Real.exp (-w0 * t) +
      2 * w0 * (w0 ^ 2 * t * Real.exp (-w0 * t)) +
      w0 ^ 2 * (critDampedStep w0 t - 1) = 0 := by
  unfold critDampedStep
  ring

/-- **Nonnegativity of the Zero-Order-Hold (ZOH) Step Weight `g₀(a) = 1 - e^{-a}(1 + a)`.**
Follows directly from the elementary convexity inequality `1 + a ≤ e^a`. -/
theorem zoh_g0_nonneg {a : ℝ} (_ha : 0 ≤ a) :
    0 ≤ 1 - Real.exp (-a) * (1 + a) := by
  have h1 : 1 + a ≤ Real.exp a := by
    linarith [Real.add_one_le_exp a]
  have hmul : Real.exp (-a) * (1 + a) ≤ Real.exp (-a) * Real.exp a :=
    mul_le_mul_of_nonneg_left h1 (le_of_lt (Real.exp_pos (-a)))
  have hprod : Real.exp (-a) * Real.exp a = 1 := by
    rw [← Real.exp_add, neg_add_cancel, Real.exp_zero]
  linarith

/-- **Zero-Overshoot Bounds of the Critically Damped Step Response (`0 ≤ s(t) < 1`).**
For any positive natural frequency `w0 > 0` and nonnegative time `t ≥ 0`, `critDampedStep w0 t`
lies strictly below `1` and never undershoots `0`. -/
theorem critDampedStep_mem_Ico {w0 t : ℝ} (hw : 0 < w0) (ht : 0 ≤ t) :
    0 ≤ critDampedStep w0 t ∧ critDampedStep w0 t < 1 := by
  have ha : 0 ≤ w0 * t := mul_nonneg (le_of_lt hw) ht
  have hneg : -w0 * t = -(w0 * t) := by ring
  unfold critDampedStep
  rw [hneg]
  refine ⟨zoh_g0_nonneg ha, ?_⟩
  have hpos : 0 < Real.exp (-(w0 * t)) * (1 + w0 * t) :=
    mul_pos (Real.exp_pos _) (by linarith)
  linarith

/-- **Strict Monotonicity of the Critically Damped Step Response on `[0, ∞)`.**
For `w0 > 0`, `critDampedStep w0` is strictly increasing on `[0, ∞)`, guaranteeing strict positivity
of every causal ZOH impulse weight `s((k + 1) Δt) - s(k Δt) > 0`. -/
theorem critDampedStep_strictMonoOn {w0 : ℝ} (hw : 0 < w0) :
    StrictMonoOn (critDampedStep w0) (Set.Ici 0) := by
  refine strictMonoOn_of_deriv_pos (convex_Ici 0) ?_ ?_
  · exact (continuous_iff_continuousAt.mpr fun t =>
      (critDampedStep_hasDerivAt w0 t).continuousAt).continuousOn
  · intro t ht
    rw [interior_Ici] at ht
    have ht_pos : 0 < t := ht
    rw [(critDampedStep_hasDerivAt w0 t).deriv]
    exact mul_pos (mul_pos (sq_pos_of_pos hw) ht_pos) (Real.exp_pos _)

/-- **Exact Time Derivative of the Critically Damped Articulatory Lyapunov Energy.**
For ANY differentiable state `(q, v)` satisfying `q'(t) = v(t)` and
`v'(t) = -2 w0 v(t) - w0² (q(t) - q_star)`, the Lyapunov energy `critDampedLyapunov w0 q_star q v`
has exact derivative `-2 * w0 * (v t)²` at `t`. -/
theorem critDamped_lyapunov_hasDerivAt {w0 q_star t : ℝ} {q v : ℝ → ℝ}
    (hq : HasDerivAt q (v t) t)
    (hv : HasDerivAt v (-2 * w0 * v t - w0 ^ 2 * (q t - q_star)) t) :
    HasDerivAt (critDampedLyapunov w0 q_star q v) (-2 * w0 * (v t) ^ 2) t := by
  unfold critDampedLyapunov
  have hkin : HasDerivAt (fun s : ℝ => (1 / 2 : ℝ) * (v s) ^ 2)
      ((1 / 2 : ℝ) * (2 * (v t) ^ (2 - 1) * (-2 * w0 * v t - w0 ^ 2 * (q t - q_star)))) t := by
    have hsq := hv.fun_pow 2
    simpa [Nat.cast_ofNat] using hsq.const_mul (1 / 2 : ℝ)
  have hpot : HasDerivAt (fun s : ℝ => (1 / 2 : ℝ) * w0 ^ 2 * (q s - q_star) ^ 2)
      ((1 / 2 : ℝ) * w0 ^ 2 * (2 * (q t - q_star) ^ (2 - 1) * v t)) t := by
    have hshift : HasDerivAt (fun s : ℝ => q s - q_star) (v t) t := hq.sub_const q_star
    have hsq := hshift.fun_pow 2
    simpa [Nat.cast_ofNat] using hsq.const_mul ((1 / 2 : ℝ) * w0 ^ 2)
  have htot := hkin.add hpot
  have hval :
      (1 / 2 : ℝ) * (2 * (v t) ^ (2 - 1) * (-2 * w0 * v t - w0 ^ 2 * (q t - q_star))) +
        (1 / 2 : ℝ) * w0 ^ 2 * (2 * (q t - q_star) ^ (2 - 1) * v t) =
        -2 * w0 * (v t) ^ 2 := by
    norm_num
    ring
  rwa [hval] at htot

/-- **Lyapunov Energy Non-Increase (`dV/dt ≤ 0`) for Any Critically Damped Articulatory Trajectory.** -/
theorem critDamped_lyapunov_deriv_nonpos {w0 q_star t : ℝ} (hw : 0 ≤ w0) {q v : ℝ → ℝ}
    (hq : HasDerivAt q (v t) t)
    (hv : HasDerivAt v (-2 * w0 * v t - w0 ^ 2 * (q t - q_star)) t) :
    deriv (critDampedLyapunov w0 q_star q v) t ≤ 0 := by
  rw [(critDamped_lyapunov_hasDerivAt hq hv).deriv]
  nlinarith [sq_nonneg (v t)]

/-- **Row-Stochastic / Convex-Matrix Preservation of Open-Simplex LSF Validity.**
For any nonnegative unit-sum weight row `w_row : Fin T → ℝ` (such as a row of the exact critically
damped ZOH trajectory matrix) and any sequence of valid vocal-tract LSF vectors
`u : Fin T → Fin P → ℝ`, the convexly combined vocal tract `fun k => ∑ j, w_row j * u j k`
remains strictly inside the open LSF ordering simplex `IsValidLSF`. -/
theorem convexMatrix_preserves_IsValidLSF {T P : ℕ}
    (w_row : Fin T → ℝ) (hw_nn : ∀ j : Fin T, 0 ≤ w_row j) (hw_sum : ∑ j : Fin T, w_row j = 1)
    (u : Fin T → Fin P → ℝ) (hu : ∀ j : Fin T, IsValidLSF (u j)) :
    IsValidLSF (fun k => ∑ j : Fin T, w_row j * u j k) :=
  lsf_convex_comb_valid w_row hw_nn hw_sum u hu

/-- **Full Matrix-Trajectory Open-Simplex Invariance (`Δ^P → Δ^P` at Every Frame).**
Applying any `T × T` row-stochastic matrix `G` to a valid LSF trajectory `u` yields a trajectory
that satisfies `IsValidLSF` at every frame `t : Fin T`. -/
theorem convexMatrix_traj_preserves_IsValidLSF {T P : ℕ}
    (G : Fin T → Fin T → ℝ)
    (hG_nn : ∀ t j : Fin T, 0 ≤ G t j)
    (hG_sum : ∀ t : Fin T, ∑ j : Fin T, G t j = 1)
    (u : Fin T → Fin P → ℝ) (hu : ∀ j : Fin T, IsValidLSF (u j)) :
    ∀ t : Fin T, IsValidLSF (fun k => ∑ j : Fin T, G t j * u j k) :=
  fun t => convexMatrix_preserves_IsValidLSF (G t) (hG_nn t) (hG_sum t) u hu

end CriticallyDampedOscillator

/-! ## 2. Bilinear Möbius Vocal-Tract-Length (VTL) Group Law & Open-Simplex Automorphism -/

section BilinearMobiusVTL

/-- First-order real Blaschke all-pass Möbius transformation `B_a(z) = (z - a) / (1 - a z)`.
Matches the unit-circle representation in
`AcousticLowSpectrumPhysics.blaschkeAllPass_eq_exp_neg_bilinearWarp`. -/
noncomputable def blaschkeAllPass (a : ℝ) (z : ℂ) : ℂ :=
  (z - (a : ℂ)) / (1 - (a : ℂ) * z)

/-- The bilinear warp fixes DC (`ω = 0`) for every `|a| < 1`. -/
theorem bilinearWarp_zero {a : ℝ} (_ha : |a| < 1) :
    bilinearWarp a 0 = 0 := by
  unfold bilinearWarp
  simp

/-- The bilinear warp fixes Nyquist (`ω = π`) for every `|a| < 1`. -/
theorem bilinearWarp_pi {a : ℝ} (_ha : |a| < 1) :
    bilinearWarp a Real.pi = Real.pi := by
  unfold bilinearWarp
  simp

/-- Zero warp parameter (`a = 0`) acts as the identity on all radian frequencies. -/
theorem bilinearWarp_zero_param (ω : ℝ) :
    bilinearWarp 0 ω = ω := by
  unfold bilinearWarp
  simp

/-- **Open Interval Invariance `(0, π) → (0, π)` of the Bilinear Frequency Warp.** -/
theorem bilinearWarp_mem_Ioo {a ω : ℝ} (ha : |a| < 1) (h0 : 0 < ω) (hpi : ω < Real.pi) :
    0 < bilinearWarp a ω ∧ bilinearWarp a ω < Real.pi := by
  have hmono := bilinearWarp_strictMono ha
  constructor
  · simpa only [bilinearWarp_zero ha] using hmono h0
  · simpa only [bilinearWarp_pi ha] using hmono hpi

/-- **Open-Simplex Automorphism Property (`IsValidLSF → IsValidLSF`).**
For any vocal-tract-length warp parameter `|a| < 1`, warping every LSF coordinate by
`bilinearWarp a` preserves strict open-simplex ordering `0 < w̃₀ < ⋯ < w̃_{P-1} < π`. -/
theorem bilinearWarp_preserves_IsValidLSF {P : ℕ} {a : ℝ} (ha : |a| < 1)
    {w : Fin P → ℝ} (hw : IsValidLSF w) :
    IsValidLSF (fun k => bilinearWarp a (w k)) :=
  ⟨fun k => bilinearWarp_mem_Ioo ha (hw.1 k).1 (hw.1 k).2,
   (bilinearWarp_strictMono ha).comp hw.2⟩

/-- Strictly positive Möbius composition denominator `1 + a b > 0` for `|a| < 1, |b| < 1`. -/
theorem mobius_param_denom_pos {a b : ℝ} (ha : |a| < 1) (hb : |b| < 1) :
    0 < 1 + a * b := by
  have ha' := abs_lt.mp ha
  have hb' := abs_lt.mp hb
  nlinarith [mul_pos (sub_pos.mpr ha'.2) (sub_pos.mpr hb'.2),
             mul_pos (by linarith [ha'.1] : 0 < 1 + a) (by linarith [hb'.1] : 0 < 1 + b)]

/-- **Closure of the Open Unit Interval `(-1, 1)` Under Relativistic / Möbius Parameter Addition.**
For `|a| < 1` and `|b| < 1`, `|(a + b) / (1 + a * b)| < 1`. -/
theorem mobius_param_mem_Ioo {a b : ℝ} (ha : |a| < 1) (hb : |b| < 1) :
    |(a + b) / (1 + a * b)| < 1 := by
  have hden_pos : 0 < 1 + a * b := mobius_param_denom_pos ha hb
  have ha' := abs_lt.mp ha
  have hb' := abs_lt.mp hb
  have h1 : 0 < (1 - a) * (1 - b) := mul_pos (sub_pos.mpr ha'.2) (sub_pos.mpr hb'.2)
  have h2 : 0 < (1 + a) * (1 + b) := mul_pos (by linarith [ha'.1]) (by linarith [hb'.1])
  have habs_num : |a + b| < 1 + a * b := by
    rw [abs_lt]
    constructor <;> nlinarith
  rw [abs_div, abs_of_pos hden_pos, div_lt_one hden_pos]
  exact habs_num

/-- Nonvanishing Blaschke denominator `1 - a z ≠ 0` for `|a| < 1` and any `z` in the closed unit
disk `‖z‖ ≤ 1`. -/
theorem blaschkeAllPass_denom_ne_zero_of_norm_le_one {a : ℝ} (ha : |a| < 1)
    {z : ℂ} (hz : ‖z‖ ≤ 1) :
    1 - (a : ℂ) * z ≠ 0 := by
  intro h0
  have heq : (a : ℂ) * z = 1 := (sub_eq_zero.mp h0).symm
  have hnorm : ‖(a : ℂ) * z‖ = 1 := by rw [heq, norm_one]
  rw [norm_mul, Complex.norm_real, Real.norm_eq_abs] at hnorm
  have hle : |a| * ‖z‖ ≤ |a| := by
    calc |a| * ‖z‖ ≤ |a| * 1 := mul_le_mul_of_nonneg_left hz (abs_nonneg a)
      _ = |a| := mul_one _
  linarith

/-- **Exact Complex Blaschke All-Pass Möbius Group Composition Law.**
For `|a| < 1`, `|b| < 1`, and any `z` in the closed unit disk `‖z‖ ≤ 1`:
  `blaschkeAllPass a (blaschkeAllPass b z) = blaschkeAllPass ((a + b) / (1 + a * b)) z`. -/
theorem blaschkeAllPass_comp {a b : ℝ} (ha : |a| < 1) (hb : |b| < 1)
    {z : ℂ} (hz : ‖z‖ ≤ 1) :
    blaschkeAllPass a (blaschkeAllPass b z) =
      blaschkeAllPass ((a + b) / (1 + a * b)) z := by
  have h1ab_pos : 0 < 1 + a * b := mobius_param_denom_pos ha hb
  have h1ab_c : (1 : ℂ) + (a : ℂ) * (b : ℂ) ≠ 0 := by
    have hne : (1 + a * b : ℝ) ≠ 0 := ne_of_gt h1ab_pos
    exact_mod_cast hne
  have hden_b : 1 - (b : ℂ) * z ≠ 0 :=
    blaschkeAllPass_denom_ne_zero_of_norm_le_one hb hz
  have hnum_comp :
      blaschkeAllPass b z - (a : ℂ) =
        ((1 + (a : ℂ) * (b : ℂ)) * z - ((a : ℂ) + (b : ℂ))) / (1 - (b : ℂ) * z) := by
    unfold blaschkeAllPass
    rw [eq_div_iff hden_b, sub_mul, div_mul_cancel₀ _ hden_b]
    ring
  have hden_comp_eq :
      1 - (a : ℂ) * blaschkeAllPass b z =
        ((1 + (a : ℂ) * (b : ℂ)) - ((a : ℂ) + (b : ℂ)) * z) / (1 - (b : ℂ) * z) := by
    unfold blaschkeAllPass
    rw [eq_div_iff hden_b, sub_mul, one_mul, mul_assoc, div_mul_cancel₀ _ hden_b]
    ring
  have hnum_rhs :
      z - (((a + b) / (1 + a * b) : ℝ) : ℂ) =
        ((1 + (a : ℂ) * (b : ℂ)) * z - ((a : ℂ) + (b : ℂ))) / (1 + (a : ℂ) * (b : ℂ)) := by
    push_cast
    rw [eq_div_iff h1ab_c, sub_mul, div_mul_cancel₀ _ h1ab_c]
    ring
  have hden_rhs :
      1 - (((a + b) / (1 + a * b) : ℝ) : ℂ) * z =
        ((1 + (a : ℂ) * (b : ℂ)) - ((a : ℂ) + (b : ℂ)) * z) / (1 + (a : ℂ) * (b : ℂ)) := by
    push_cast
    rw [eq_div_iff h1ab_c, sub_mul, one_mul, mul_right_comm, div_mul_cancel₀ _ h1ab_c]
  change (blaschkeAllPass b z - (a : ℂ)) / (1 - (a : ℂ) * blaschkeAllPass b z) =
    (z - (((a + b) / (1 + a * b) : ℝ) : ℂ)) / (1 - (((a + b) / (1 + a * b) : ℝ) : ℂ) * z)
  rw [hnum_comp, hden_comp_eq, hnum_rhs, hden_rhs,
      div_div_div_cancel_right₀ hden_b, div_div_div_cancel_right₀ h1ab_c]

/-- **Complex Exponential Form of the Bilinear Warp Composition Law.**
For `|a| < 1`, `|b| < 1`, and every `ω ∈ ℝ`:
  `exp(-i bilinearWarp a (bilinearWarp b ω)) = exp(-i bilinearWarp ((a + b) / (1 + a b)) ω)`. -/
theorem bilinearWarp_comp_exp {a b : ℝ} (ha : |a| < 1) (hb : |b| < 1) (ω : ℝ) :
    Complex.exp (-Complex.I * (bilinearWarp a (bilinearWarp b ω) : ℂ)) =
      Complex.exp (-Complex.I * (bilinearWarp ((a + b) / (1 + a * b)) ω : ℂ)) := by
  have hab : |(a + b) / (1 + a * b)| < 1 := mobius_param_mem_Ioo ha hb
  rw [blaschkeAllPass_eq_exp_neg_bilinearWarp ha (bilinearWarp b ω),
      blaschkeAllPass_eq_exp_neg_bilinearWarp hb ω,
      blaschkeAllPass_eq_exp_neg_bilinearWarp hab ω]
  have hz_norm : ‖Complex.exp (-Complex.I * (ω : ℂ))‖ ≤ 1 := by
    have harg : -Complex.I * (ω : ℂ) = ((-ω : ℝ) : ℂ) * Complex.I := by push_cast; ring
    rw [harg, Complex.norm_exp_ofReal_mul_I]
  exact blaschkeAllPass_comp ha hb hz_norm

/-- **Exact Real Vocal-Tract-Length (VTL) Möbius Group Law on `(0, π)`.**
For `|a| < 1`, `|b| < 1`, and `ω ∈ (0, π)`:
  `bilinearWarp a (bilinearWarp b ω) = bilinearWarp ((a + b) / (1 + a * b)) ω`. -/
theorem bilinearWarp_comp {a b ω : ℝ} (ha : |a| < 1) (hb : |b| < 1)
    (h0 : 0 < ω) (hpi : ω < Real.pi) :
    bilinearWarp a (bilinearWarp b ω) = bilinearWarp ((a + b) / (1 + a * b)) ω := by
  have hab : |(a + b) / (1 + a * b)| < 1 := mobius_param_mem_Ioo ha hb
  have hb_mem := bilinearWarp_mem_Ioo hb h0 hpi
  have h1_mem := bilinearWarp_mem_Ioo ha hb_mem.1 hb_mem.2
  have h2_mem := bilinearWarp_mem_Ioo hab h0 hpi
  have hexp := bilinearWarp_comp_exp ha hb ω
  rw [Complex.exp_eq_exp_iff_exists_int] at hexp
  obtain ⟨k, hk⟩ := hexp
  have him := congrArg Complex.im hk
  simp only [Complex.add_im, Complex.mul_im, Complex.mul_re, Complex.neg_im, Complex.neg_re,
    Complex.I_re, Complex.I_im, Complex.ofReal_re, Complex.ofReal_im,
    Complex.intCast_re, Complex.intCast_im, Complex.re_ofNat, Complex.im_ofNat] at him
  have hdiff :
      bilinearWarp ((a + b) / (1 + a * b)) ω - bilinearWarp a (bilinearWarp b ω) =
        (k : ℝ) * (2 * Real.pi) := by
    linarith
  have hlo : -Real.pi < (k : ℝ) * (2 * Real.pi) := by linarith [h1_mem.1, h1_mem.2, h2_mem.1, h2_mem.2]
  have hhi : (k : ℝ) * (2 * Real.pi) < Real.pi := by linarith [h1_mem.1, h1_mem.2, h2_mem.1, h2_mem.2]
  have hk_lo : (-1 : ℝ) < (k : ℝ) := by nlinarith [Real.pi_pos]
  have hk_hi : (k : ℝ) < (1 : ℝ) := by nlinarith [Real.pi_pos]
  have hk_int_lo : (-1 : ℤ) < k := by exact_mod_cast hk_lo
  have hk_int_hi : k < (1 : ℤ) := by exact_mod_cast hk_hi
  have hk0 : k = 0 := by omega
  subst hk0
  simp only [Int.cast_zero, zero_mul] at hdiff
  linarith

/-- **Exact Bilinear VTL Inverse Law on `(0, π)`.**
Warping by `a` and then by `-a` recovers the exact original formant/LSF frequency `ω`. -/
theorem bilinearWarp_inv {a ω : ℝ} (ha : |a| < 1) (h0 : 0 < ω) (hpi : ω < Real.pi) :
    bilinearWarp (-a) (bilinearWarp a ω) = ω := by
  have hneg : |-a| < 1 := by rwa [abs_neg]
  rw [bilinearWarp_comp hneg ha h0 hpi]
  have hzero : (-a + a) / (1 + -a * a) = 0 := by simp
  rw [hzero, bilinearWarp_zero_param]

end BilinearMobiusVTL

/-! ## 3. Zero-Drift Center-Preserving LSF Pole-Pair Q-Conservation -/

section LSFPolePairQConservation

/-- Symmetric inward contraction of an adjacent LSF pole pair `(k0, k1)` by `δ`:
shifts `w k0 ↦ w k0 + δ`, `w k1 ↦ w k1 - δ`, and leaves all other coordinates fixed. -/
def lsfPairContract {P : ℕ} (w : Fin P → ℝ) (k0 k1 : Fin P) (δ : ℝ) : Fin P → ℝ :=
  fun i => if i = k0 then w k0 + δ else if i = k1 then w k1 - δ else w i

/-- **Zero Formant Center-Frequency Drift Under Symmetric Pair Contraction.**
For adjacent indices `k0.val + 1 = k1.val`, the arithmetic midpoint `(w k0 + w k1) / 2` is
strictly preserved by `lsfPairContract w k0 k1 δ`. -/
theorem lsfPairContract_midpoint {P : ℕ} (w : Fin P → ℝ) {k0 k1 : Fin P}
    (hadj : k0.val + 1 = k1.val) (δ : ℝ) :
    (lsfPairContract w k0 k1 δ k0 + lsfPairContract w k0 k1 δ k1) / 2 =
      (w k0 + w k1) / 2 := by
  have hne : k1 ≠ k0 := fun h => by
    have hv := congrArg Fin.val h
    omega
  unfold lsfPairContract
  simp only [↓reduceIte, hne]
  ring

/-- **Strict Pole-Pair Bandwidth Gap Narrowing.**
For adjacent indices `k0.val + 1 = k1.val` and `δ > 0`, `lsfPairContract` strictly narrows the
inter-pole LSF gap `w' k1 - w' k0 < w k1 - w k0` (sharpening formant resonance Q). -/
theorem lsfPairContract_narrows_gap {P : ℕ} (w : Fin P → ℝ) {k0 k1 : Fin P}
    (hadj : k0.val + 1 = k1.val) {δ : ℝ} (hδ : 0 < δ) :
    lsfPairContract w k0 k1 δ k1 - lsfPairContract w k0 k1 δ k0 < w k1 - w k0 := by
  have hne : k1 ≠ k0 := fun h => by
    have hv := congrArg Fin.val h
    omega
  unfold lsfPairContract
  simp only [↓reduceIte, hne]
  linarith

/-- **Global Open-Simplex Preservation Under Adjacent LSF Pair Contraction.**
If `w` is a valid LSF vector (`IsValidLSF w`), `k0.val + 1 = k1.val`, `0 < δ`, and
`2 * δ < w k1 - w k0`, then `lsfPairContract w k0 k1 δ` remains strictly inside `IsValidLSF`. -/
theorem lsfPairContract_preserves_IsValidLSF {P : ℕ} {w : Fin P → ℝ} {k0 k1 : Fin P} {δ : ℝ}
    (hadj : k0.val + 1 = k1.val) (hδ : 0 < δ) (hgap : 2 * δ < w k1 - w k0)
    (hw : IsValidLSF w) :
    IsValidLSF (lsfPairContract w k0 k1 δ) := by
  have hne_10 : k1 ≠ k0 := fun h => by
    have hv := congrArg Fin.val h
    omega
  constructor
  · intro i
    unfold lsfPairContract
    by_cases hi0 : i = k0
    · simp only [hi0, ↓reduceIte]
      exact ⟨by linarith [(hw.1 k0).1], by linarith [(hw.1 k1).2]⟩
    · by_cases hi1 : i = k1
      · subst hi1
        simp only [hne_10, ↓reduceIte]
        exact ⟨by linarith [(hw.1 k0).1], by linarith [(hw.1 i).2]⟩
      · simp only [hi0, hi1, ↓reduceIte]
        exact hw.1 i
  · intro i j hij
    have hij_val : i.val < j.val := Fin.lt_def.mp hij
    unfold lsfPairContract
    by_cases hi0 : i = k0
    · subst hi0
      simp only [↓reduceIte]
      by_cases hj0 : j = i
      · exact absurd hj0 (ne_of_gt hij)
      · by_cases hj1 : j = k1
        · subst hj1
          simp only [hne_10, ↓reduceIte]
          linarith
        · simp only [hj0, hj1, ↓reduceIte]
          have hval_ne : j.val ≠ k1.val := fun hv => hj1 (Fin.ext hv)
          have hk1_lt_j : k1 < j := Fin.lt_def.mpr (by omega)
          have hwk1_lt := hw.2 hk1_lt_j
          linarith
    · by_cases hi1 : i = k1
      · subst hi1
        have hj0 : j ≠ k0 := fun h => by
          have hv := congrArg Fin.val h
          omega
        have hj1 : j ≠ i := ne_of_gt hij
        simp only [hi0, ↓reduceIte, hj0, hj1]
        have hwi_lt := hw.2 hij
        linarith
      · simp only [hi0, hi1, ↓reduceIte]
        by_cases hj0 : j = k0
        · subst hj0
          simp only [↓reduceIte]
          have hwi_lt := hw.2 hij
          linarith
        · by_cases hj1 : j = k1
          · subst hj1
            simp only [hj0, ↓reduceIte]
            have hval_ne : i.val ≠ k0.val := fun hv => hi0 (Fin.ext hv)
            have hi_lt_k0 : i < k0 := Fin.lt_def.mpr (by omega)
            have hwi_lt := hw.2 hi_lt_k0
            linarith
          · simp only [hj0, hj1, ↓reduceIte]
            exact hw.2 hij

end LSFPolePairQConservation

/-! ## 4. Voiced-Manifold Unvoiced Logit-Bleed Bias Theorem -/

section VoicedManifoldLogitBleed

/-- Logistic sigmoid mapping real aperiodicity logit `z` to band aperiodicity `σ(z) ∈ (0, 1)`. -/
noncomputable def bapSigmoid (z : ℝ) : ℝ :=
  1 / (1 + Real.exp (-z))

/-- Voiced periodic power fraction associated with aperiodicity logit `z`: `P²(z) = 1 - σ(z)²`. -/
noncomputable def periodicPowerFrac (z : ℝ) : ℝ :=
  1 - (bapSigmoid z) ^ 2

/-- For every real logit `z`, `bapSigmoid z` lies strictly in `(0, 1)`. -/
theorem bapSigmoid_mem_Ioo (z : ℝ) :
    0 < bapSigmoid z ∧ bapSigmoid z < 1 := by
  unfold bapSigmoid
  have hexp : 0 < Real.exp (-z) := Real.exp_pos (-z)
  have hden : 0 < 1 + Real.exp (-z) := by linarith
  exact ⟨div_pos one_pos hden, (div_lt_one hden).mpr (by linarith)⟩

/-- Strict monotonicity of the logistic aperiodicity map `bapSigmoid`. -/
theorem bapSigmoid_strictMono : StrictMono bapSigmoid := by
  intro z₁ z₂ hlt
  unfold bapSigmoid
  have hexp : Real.exp (-z₂) < Real.exp (-z₁) := Real.exp_lt_exp.mpr (by linarith)
  have hden2_pos : 0 < 1 + Real.exp (-z₂) := by linarith [Real.exp_pos (-z₂)]
  rw [one_div, one_div]
  exact inv_strictAnti₀ hden2_pos (by linarith)

/-- Strict anti-monotonicity of periodic power fraction `1 - σ(z)²` in aperiodicity logit `z`. -/
theorem periodicPowerFrac_strictAnti : StrictAnti periodicPowerFrac := by
  intro z₁ z₂ hlt
  unfold periodicPowerFrac
  have hpos1 : 0 < bapSigmoid z₁ := (bapSigmoid_mem_Ioo z₁).1
  have hlt_sig : bapSigmoid z₁ < bapSigmoid z₂ := bapSigmoid_strictMono hlt
  have hsq_lt : (bapSigmoid z₁) ^ 2 < (bapSigmoid z₂) ^ 2 := by nlinarith
  linarith

/-- **Voiced-Manifold Unvoiced Logit-Bleed Bias Theorem.**
Any positive mixing fraction `ε > 0` of an unvoiced-floor logit `M_uv > μ_v` into a voiced logit
`μ_v` strictly reduces periodic power `periodicPowerFrac ((1 - ε) * μ_v + ε * M_uv) <
periodicPowerFrac μ_v`. -/
theorem unvoiced_logit_bleed_reduces_periodicPower {μ_v M_uv ε : ℝ}
    (hμ : μ_v < M_uv) (hε : 0 < ε) :
    periodicPowerFrac ((1 - ε) * μ_v + ε * M_uv) < periodicPowerFrac μ_v := by
  have hshift : μ_v < (1 - ε) * μ_v + ε * M_uv := by
    have hprod : 0 < ε * (M_uv - μ_v) := mul_pos hε (sub_pos.mpr hμ)
    linarith
  exact periodicPowerFrac_strictAnti hshift

end VoicedManifoldLogitBleed

/-! ## 5. Multi-Speaker Orthogonal Base (+) Speaker Fiber Pythagorean Decomposition -/

section MultiSpeakerPythagorean

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **Centered Finite-Sample Pythagorean Sum-of-Squares Identity in Any Real Inner-Product Space.**
For any nonempty finite sample `S : Finset α`, vectors `f : α → E`, arbitrary reference point
`c : E`, and sample mean `μ = (1 / |S|) • ∑_{i ∈ S} f i`:
  `∑_{i ∈ S} ‖f i - c‖² = |S| * ‖μ - c‖² + ∑_{i ∈ S} ‖f i - μ‖²`. -/
theorem centered_pythagorean_sum {α : Type*} (S : Finset α) (hS : S.Nonempty)
    (f : α → E) (c : E) :
    let μ : E := (1 / (S.card : ℝ)) • ∑ i ∈ S, f i
    ∑ i ∈ S, ‖f i - c‖ ^ 2 =
      (S.card : ℝ) * ‖μ - c‖ ^ 2 + ∑ i ∈ S, ‖f i - μ‖ ^ 2 := by
  intro μ
  have hcard_pos : (0 : ℝ) < (S.card : ℝ) := Nat.cast_pos.mpr hS.card_pos
  have hcard_ne : (S.card : ℝ) ≠ 0 := ne_of_gt hcard_pos
  have hsum_zero : ∑ i ∈ S, (f i - μ) = 0 := by
    rw [Finset.sum_sub_distrib, Finset.sum_const, ← Nat.cast_smul_eq_nsmul ℝ]
    dsimp only [μ]
    rw [smul_smul, mul_one_div_cancel hcard_ne, one_smul, sub_self]
  have hpt : ∀ i ∈ S,
      ‖f i - c‖ ^ 2 =
        ‖μ - c‖ ^ 2 + ‖f i - μ‖ ^ 2 + 2 * inner ℝ (f i - μ) (μ - c) := by
    intro i _
    have hdecomp : f i - c = (f i - μ) + (μ - c) := by abel
    rw [hdecomp, norm_add_sq_real]
    ring
  rw [Finset.sum_congr rfl hpt, Finset.sum_add_distrib, Finset.sum_add_distrib,
      Finset.sum_const, nsmul_eq_mul, ← Finset.mul_sum, ← sum_inner, hsum_zero,
      inner_zero_left, mul_zero, add_zero]

/-- **Speaker-Fiber vs. Phonetic-Base Orthogonality.**
For every speaker `s ∈ Spk` with nonempty utterance set `U s`, the centered within-speaker
phonetic residuals `x s i - μ_s` are strictly orthogonal to the speaker-fiber shift `μ_s - c`
for any reference point `c : E`. -/
theorem multispeaker_base_fiber_orthogonality {σ ι : Type*}
    (Spk : Finset σ) (U : σ → Finset ι) (hU : ∀ s ∈ Spk, (U s).Nonempty)
    (x : σ → ι → E) (c : E) :
    let μ_s : σ → E := fun s => (1 / ((U s).card : ℝ)) • ∑ i ∈ U s, x s i
    ∀ s ∈ Spk, ∑ i ∈ U s, inner ℝ (x s i - μ_s s) (μ_s s - c) = 0 := by
  intro μ_s s hs
  have hcard_ne : ((U s).card : ℝ) ≠ 0 := ne_of_gt (Nat.cast_pos.mpr (hU s hs).card_pos)
  have hsum_zero : ∑ i ∈ U s, (x s i - μ_s s) = 0 := by
    rw [Finset.sum_sub_distrib, Finset.sum_const, ← Nat.cast_smul_eq_nsmul ℝ]
    dsimp only [μ_s]
    rw [smul_smul, mul_one_div_cancel hcard_ne, one_smul, sub_self]
  rw [← sum_inner, hsum_zero, inner_zero_left]

/-- **Utterance-Weighted Global Mean Barycenter & Zero Weighted Speaker-Fiber Residual.**
When `Spk` and every `U s` (`s ∈ Spk`) are nonempty, the pooled global mean `μ_all` equals the
utterance-count weighted barycenter of speaker means `μ_s`, and the weighted speaker-fiber
offsets `∑_s |U_s| • (μ_s - μ_all)` vanish identically. -/
theorem multispeaker_globalMean_eq_weighted_spkMean {σ ι : Type*}
    (Spk : Finset σ) (hSpk : Spk.Nonempty)
    (U : σ → Finset ι) (hU : ∀ s ∈ Spk, (U s).Nonempty)
    (x : σ → ι → E) :
    let μ_s : σ → E := fun s => (1 / ((U s).card : ℝ)) • ∑ i ∈ U s, x s i
    let N_tot : ℝ := ∑ s ∈ Spk, ((U s).card : ℝ)
    let μ_all : E := (1 / N_tot) • ∑ s ∈ Spk, ∑ i ∈ U s, x s i
    μ_all = (1 / N_tot) • ∑ s ∈ Spk, ((U s).card : ℝ) • μ_s s ∧
    ∑ s ∈ Spk, ((U s).card : ℝ) • (μ_s s - μ_all) = 0 := by
  intro μ_s N_tot μ_all
  have hspk_sum : ∀ s ∈ Spk, ((U s).card : ℝ) • μ_s s = ∑ i ∈ U s, x s i := by
    intro s hs
    have hcard_ne : ((U s).card : ℝ) ≠ 0 := ne_of_gt (Nat.cast_pos.mpr (hU s hs).card_pos)
    dsimp only [μ_s]
    rw [smul_smul, mul_one_div_cancel hcard_ne, one_smul]
  have hN_pos : 0 < N_tot := by
    dsimp only [N_tot]
    exact Finset.sum_pos (fun s hs => Nat.cast_pos.mpr (hU s hs).card_pos) hSpk
  have hN_ne : N_tot ≠ 0 := ne_of_gt hN_pos
  have hsum_eq : ∑ s ∈ Spk, ((U s).card : ℝ) • μ_s s = ∑ s ∈ Spk, ∑ i ∈ U s, x s i :=
    Finset.sum_congr rfl hspk_sum
  constructor
  · dsimp only [μ_all]
    rw [hsum_eq]
  · simp_rw [smul_sub]
    rw [Finset.sum_sub_distrib, ← Finset.sum_smul]
    dsimp only [μ_all]
    rw [hsum_eq, smul_smul, mul_one_div_cancel hN_ne, one_smul, sub_self]

/-- **Multi-Speaker Orthogonal Base (+) Speaker Fiber Pythagorean Decomposition.**
Summing over speakers `s ∈ Spk` with nonempty utterance sets `U s`, total squared deviation around
the pooled global mean `μ_all` equals exact between-speaker Fiber variance
`∑_{s ∈ Spk} |U s| * ‖μ_s - μ_all‖²` PLUS within-speaker phonetic Base variance
`∑_{s ∈ Spk} ∑_{i ∈ U s} ‖x s i - μ_s‖²`. -/
theorem multispeaker_base_fiber_pythagorean {σ ι : Type*}
    (Spk : Finset σ) (U : σ → Finset ι) (hU : ∀ s ∈ Spk, (U s).Nonempty)
    (x : σ → ι → E) :
    let μ_s : σ → E := fun s => (1 / ((U s).card : ℝ)) • ∑ i ∈ U s, x s i
    let N_tot : ℝ := ∑ s ∈ Spk, ((U s).card : ℝ)
    let μ_all : E := (1 / N_tot) • ∑ s ∈ Spk, ∑ i ∈ U s, x s i
    ∑ s ∈ Spk, ∑ i ∈ U s, ‖x s i - μ_all‖ ^ 2 =
      (∑ s ∈ Spk, ((U s).card : ℝ) * ‖μ_s s - μ_all‖ ^ 2) +
      ∑ s ∈ Spk, ∑ i ∈ U s, ‖x s i - μ_s s‖ ^ 2 := by
  intro μ_s N_tot μ_all
  have hterm : ∀ s ∈ Spk,
      ∑ i ∈ U s, ‖x s i - μ_all‖ ^ 2 =
        ((U s).card : ℝ) * ‖μ_s s - μ_all‖ ^ 2 +
        ∑ i ∈ U s, ‖x s i - μ_s s‖ ^ 2 :=
    fun s hs => centered_pythagorean_sum (U s) (hU s hs) (x s) μ_all
  rw [Finset.sum_congr rfl hterm, Finset.sum_add_distrib]

end MultiSpeakerPythagorean

/-! ## Registered Foundation Nodes -/

section RegisteredNodes

def node_critDampedStep_hasDerivAt : Foundation.Meta.NodeMeta :=
  { decl := ``critDampedStep_hasDerivAt,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CRITICALLY DAMPED STEP DERIVATIVE: s(t) = 1 - exp(-w0 t)(1 + w0 t) has exact velocity s'(t) = w0² t exp(-w0 t)",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_critDampedStep_deriv_at_zero : Foundation.Meta.NodeMeta :=
  { decl := ``critDampedStep_deriv_at_zero,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: C¹ velocity continuity at piecewise-constant phoneme target switches"],
    title := "CRITICALLY DAMPED STEP C¹ ORIGIN CONTINUITY: deriv (critDampedStep w0) 0 = 0",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_critDampedStep_ode : Foundation.Meta.NodeMeta :=
  { decl := ``critDampedStep_ode,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: idealized critically damped 2nd-order articulatory mass-spring-damper ODE"],
    title := "CRITICALLY DAMPED 2ND-ORDER ARTICULATORY ODE: s''(t) + 2 w0 s'(t) + w0² (s(t) - 1) = 0",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_critDampedStep_mem_Ico : Foundation.Meta.NodeMeta :=
  { decl := ``critDampedStep_mem_Ico,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: zero-overshoot step response of critically damped articulatory oscillator"],
    title := "CRITICALLY DAMPED ZERO OVERSHOOT: for w0 > 0 and t ≥ 0, 0 ≤ critDampedStep w0 t < 1",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_critDampedStep_strictMonoOn : Foundation.Meta.NodeMeta :=
  { decl := ``critDampedStep_strictMonoOn,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: positive causal zero-order-hold (ZOH) impulse increments s((k+1)dt) - s(k dt) > 0"],
    title := "CRITICALLY DAMPED STEP STRICT MONOTONICITY: for w0 > 0, critDampedStep w0 is strictly increasing on [0, ∞)",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_zoh_g0_nonneg : Foundation.Meta.NodeMeta :=
  { decl := ``zoh_g0_nonneg,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: diagonal zero-order-hold (ZOH) weight g₀(a) = 1 - exp(-a)(1 + a) of critically damped oscillator"],
    title := "ZOH DIAGONAL WEIGHT NONNEGATIVITY: for a ≥ 0, 0 ≤ 1 - exp(-a)(1 + a)",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_critDamped_lyapunov_hasDerivAt : Foundation.Meta.NodeMeta :=
  { decl := ``critDamped_lyapunov_hasDerivAt,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: mechanical Lyapunov energy V(q,v) = (1/2)v² + (1/2)w0²(q - q*)² of a critically damped articulatory oscillator"],
    title := "CRITICALLY DAMPED LYAPUNOV EXACT DISSIPATION: dV/dt = -2 w0 v(t)² along any ODE trajectory",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_critDamped_lyapunov_deriv_nonpos : Foundation.Meta.NodeMeta :=
  { decl := ``critDamped_lyapunov_deriv_nonpos,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: monotonic Lyapunov dissipation of a critically damped articulatory oscillator"],
    title := "CRITICALLY DAMPED LYAPUNOV STABILITY: for w0 ≥ 0, deriv (critDampedLyapunov w0 q* q v) t ≤ 0",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_convexMatrix_preserves_IsValidLSF : Foundation.Meta.NodeMeta :=
  { decl := ``convexMatrix_preserves_IsValidLSF,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: row-stochastic ZOH oscillator trajectory matrix preserving open LSF ordering simplex (Schur–Cohn all-pole stability external)"],
    title := "STOCHASTIC-ROW OPEN-SIMPLEX LSF INVARIANCE: convex combination of valid LSF frames preserves IsValidLSF",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_bilinearWarp_preserves_IsValidLSF : Foundation.Meta.NodeMeta :=
  { decl := ``bilinearWarp_preserves_IsValidLSF,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: bilinear all-pass vocal-tract-length (VTL) warping acting on the open LSF ordering simplex"],
    title := "BILINEAR VTL OPEN-SIMPLEX AUTOMORPHISM: for |a| < 1, bilinearWarp a preserves IsValidLSF",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_mobius_param_mem_Ioo : Foundation.Meta.NodeMeta :=
  { decl := ``mobius_param_mem_Ioo,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "MÖBIUS PARAMETER INTERVAL CLOSURE: for |a| < 1 and |b| < 1, |(a + b) / (1 + a b)| < 1",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_blaschkeAllPass_comp : Foundation.Meta.NodeMeta :=
  { decl := ``blaschkeAllPass_comp,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "BLASCHKE ALL-PASS MÖBIUS GROUP LAW: for |a|, |b| < 1 and ‖z‖ ≤ 1, B_a(B_b(z)) = B_{(a+b)/(1+ab)}(z)",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_bilinearWarp_comp : Foundation.Meta.NodeMeta :=
  { decl := ``bilinearWarp_comp,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: scalar first-order bilinear all-pass vocal-tract-length (VTL) warping group on (0, π)"],
    title := "BILINEAR VTL MÖBIUS GROUP LAW: for |a|, |b| < 1 and ω ∈ (0, π), bilinearWarp a (bilinearWarp b ω) = bilinearWarp ((a+b)/(1+ab)) ω",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_bilinearWarp_inv : Foundation.Meta.NodeMeta :=
  { decl := ``bilinearWarp_inv,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: exact invertibility of scalar first-order bilinear VTL warping on (0, π)"],
    title := "BILINEAR VTL EXACT INVERSE: for |a| < 1 and ω ∈ (0, π), bilinearWarp (-a) (bilinearWarp a ω) = ω",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_lsfPairContract_midpoint : Foundation.Meta.NodeMeta :=
  { decl := ``lsfPairContract_midpoint,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: adjacent LSF pole-pair midpoint representing idealized formant center frequency"],
    title := "LSF POLE-PAIR ZERO-DRIFT MIDPOINT CONSERVATION: symmetric adjacent contraction preserves (w k0 + w k1) / 2",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_lsfPairContract_narrows_gap : Foundation.Meta.NodeMeta :=
  { decl := ``lsfPairContract_narrows_gap,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: adjacent LSF pole-pair spacing governing idealized formant bandwidth / Q-factor"],
    title := "LSF POLE-PAIR BANDWIDTH GAP NARROWING: for δ > 0, symmetric contraction strictly narrows w k1 - w k0",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_lsfPairContract_preserves_IsValidLSF : Foundation.Meta.NodeMeta :=
  { decl := ``lsfPairContract_preserves_IsValidLSF,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: adjacent LSF pole-pair Q-sharpening inside the open LSF ordering simplex"],
    title := "LSF POLE-PAIR CONTRACTION SIMPLEX PRESERVATION: for 0 < δ < (w k1 - w k0)/2, lsfPairContract preserves IsValidLSF",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_periodicPowerFrac_strictAnti : Foundation.Meta.NodeMeta :=
  { decl := ``periodicPowerFrac_strictAnti,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: voiced periodic power fraction 1 - σ(z)² as a function of band-aperiodicity logit z"],
    title := "PERIODIC POWER FRACTION STRICT ANTI-MONOTONICITY: z ↦ 1 - bapSigmoid(z)² is strictly decreasing on ℝ",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_unvoiced_logit_bleed_reduces_periodicPower : Foundation.Meta.NodeMeta :=
  { decl := ``unvoiced_logit_bleed_reduces_periodicPower,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: voiced-frame band-aperiodicity logit contaminated by convex bleed ε > 0 from unvoiced floor M_uv > μ_v"],
    title := "UNVOICED LOGIT-BLEED PERIODIC POWER LOSS: for μ_v < M_uv and ε > 0, periodicPowerFrac ((1-ε)μ_v + ε M_uv) < periodicPowerFrac μ_v",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_centered_pythagorean_sum : Foundation.Meta.NodeMeta :=
  { decl := ``centered_pythagorean_sum,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "HILBERT-SPACE CENTERED PYTHAGOREAN SUM: ∑ ‖f i - c‖² = |S| ‖μ - c‖² + ∑ ‖f i - μ‖²",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

def node_multispeaker_base_fiber_pythagorean : Foundation.Meta.NodeMeta :=
  { decl := ``multispeaker_base_fiber_pythagorean,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: multi-speaker acoustic corpus grouped into speaker-fiber means μ_s and within-speaker phonetic base residuals x_{s,i} - μ_s"],
    title := "MULTI-SPEAKER BASE (+) FIBER PYTHAGOREAN DECOMPOSITION: total variance equals between-speaker Fiber variance plus within-speaker phonetic Base variance",
    paper := "Articulatory Manifold Physics Lean Formalization 2026-12-03" }

end RegisteredNodes

end Foundation.Rung0.AcousticArticulatory
