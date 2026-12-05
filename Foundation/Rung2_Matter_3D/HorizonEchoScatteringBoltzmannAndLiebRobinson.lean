/-
Rung 2 (matter / 3D) — HORIZON ECHO SCATTERING UNITARITY, BOLTZMANN/KMS HAWKING REFLECTIVITY &
KERR SMARR THERMODYNAMICS, AND CONTINUOUS-TIME COUPLED-OSCILLATOR LIEB–ROBINSON LIGHT-CONE BOUNDS
(Module 39 — Gap 1).

Directly extends:
- `Foundation.Rung2_Matter_3D.RepulsiveGravitySequesteringAndHorizons` (Module 34:
  `horizonLightSpeed`), bridging its exponential light-speed quench `c_loc(Φ) = c₀ exp(2 Φ)` to
  redshifted 3D density-of-states trapping `(c₀ / c_loc)³ = exp(-6 Φ)` and the exact tortoise-cavity
  Fabry–Pérot echo scattering transfer function & unitarity law (`EXP-LP-022`, `EXP-LP-026`,
  `EXP-LP-026b`, `EXP-LP-027A`);
- Addresses (in the **linear** finite-range ODE / coupled harmonic-lattice regime, without
  Lean-importing Modules 28/29A/29B) the continuous-time Lieb–Robinson `HARD BOUNDARY` noted in
  Modules 28 (`InertialWaveMinkowskiAndCausalContinuity`), 29A (`MicroscopicInertialContinuity`),
  and 29B (`DiamondEmergentMetricAndSpin2`) by proving a universal, system-size-independent
  continuous-time Lieb–Robinson light-cone bound for finite-range linear generators `x'(t) = A x(t)`
  AND exact second-order coupled harmonic oscillator lattices `q''(t) = -M q(t)` with true wave-speed
  scaling `v_LR = e * ω_max` (`ω_max ∝ √K` at unit inertia `I = 1`, or `√(K / I)` once inertia is
  absorbed into `M`).

WHAT IS PROVEN (3 registered Rung-2 headline theorems with `NodeMeta`; `0 sorry`, standard Lean
axioms `[propext, Classical.choice, Quot.sound]` only; all `root := .mathematics`):

1. **Tortoise-Cavity Regge–Wheeler Echo Transfer Function, Exact Energy-Flux Unitarity & Redshifted
   3D Density-of-States Trapping (`horizon_echo_transfer_unitarity_and_redshift_dos_trapping`,
   `rung := 2, root := .mathematics`):**
   - **(1a) Exact Multi-Bounce Cavity Transfer Function & Geometric Series (`echoTransferFunc`):**
     For ANY unitary 2-port photon-sphere barrier `S = !![r, t; t, r']` (`‖r‖² + ‖t‖² = 1`,
     `‖r'‖² + ‖t‖² = 1`, `r * star t + t * star r' = 0`), ANY passive horizon-core reflectivity
     `R_hor : ℂ` (`‖R_hor‖ ≤ 1`), and ANY round-trip phase `z : ℂ` (`‖z‖ = 1`):
     1. Whenever `‖r'‖ * ‖R_hor‖ < 1`, the Fabry–Pérot denominator `1 - r' * R_hor * z ≠ 0`, and the
        infinite multi-bounce echo series `∑' n, t² * R_hor * z * (r' * R_hor * z)^n` converges
        (`HasSum`) to `echoTransferFunc t r' R_hor z := t² * R_hor * z / (1 - r' * R_hor * z)`;
     2. **Exact Energy-Flux Unitarity Identity (assuming `1 - r' * R_hor * z ≠ 0`):** Setting
        `R_tot := r + echoTransferFunc t r' R_hor z`, proves
        `‖R_tot‖² + (1 - ‖R_hor‖²) * ‖t‖² / ‖1 - r' * R_hor * z‖² = 1` (hence `‖R_tot‖ ≤ 1`);
     3. **Exact Physical Limiting Regimes (assuming `1 - r' * R_hor * z ≠ 0`):**
        - Classical GR black hole (`R_hor = 0`): `echoTransferFunc = 0` and `R_tot = r` (zero echoes);
        - Lossless elastic mirror (`‖R_hor‖ = 1`): `‖R_tot‖ = 1` (100% energy reflected, zero absorption);
     4. **Exact Per-Bounce Amplitude-to-Energy Absorption Bounds (`EXP-LP-026` / `EXP-LP-027A`) &
        Unitary Witness:**
        - `|R| ≤ 136 / 1000 → 1 - R² ≥ 981504 / 1000000` (`> 98.15%` energy absorbed per bounce);
        - `|R| = 118 / 1000 → 1 - R² = 986076 / 1000000` (`> 98.60%` — `EXP-LP-027A` live 3D core);
        - Concrete unitary barrier witness `(r = 3/5, t = 4/5 * I, r' = 3/5)` at `R_hor = 1/2, z = 1`
          explicitly certifying `echoTransferFunc = -16/35`, `cavityTotalReflectivity = 1/7`, and
          exact energy-flux unitarity `‖R_tot‖² + (1 - ‖R_hor‖²) * ‖t‖² / ‖1 - r' * R_hor * z‖² = 1`.
   - **(1b) Redshifted 3D Acoustic/GW Density-of-States Trapping (`dosEnhancement3D`, Module 34 Bridge):**
     Built directly atop Module 34's `horizonLightSpeed c₀ Φ = c₀ * exp(2 Φ)`:
     1. Exact universal identity `dosEnhancement3D c₀ Φ = (c₀ / horizonLightSpeed c₀ Φ)³ = exp(-6 Φ)`
        for all `c₀ > 0, Φ : ℝ`;
     2. Strict antitone monotonicity in `Φ` and exponential divergence `Tendsto (dosEnhancement3D c₀) atBot atTop`;
     3. Directly instantiated `horizonLightSpeed`/`dosEnhancement3D` witnesses (both existence of `Φ`
        and universal implication): `EXP-LP-027A` (`horizonLightSpeed c₀ Φ / c₀ = 1809/10000 ⇒
        dosEnhancement3D c₀ Φ > 168`) and `EXP-LP-022` (`horizonLightSpeed c₀ Φ / c₀ = 24/10000 ⇒
        dosEnhancement3D c₀ Φ > 72000000`).

2. **Boltzmann / KMS Hawking Horizon Reflectivity (`m = 2` Quadrupolar Mode) & Exact Kerr Smarr
   Thermodynamics (`boltzmann_hawking_reflectivity_kms_and_kerr_bounds`,
   `rung := 2, root := .mathematics`):**
   - **(2a) Exact Oshita–Wang–Afshordi Boltzmann Reflectivity `boltzmannReflectivity` (`EXP-LP-026b`,
     specialized to the dominant `m = 2` quadrupolar GW mode `ω - 2 Ω_H` in natural units `G = c = ħ = k_B = 1`):**
     For `R_B(ω, Ω_H, T_H, γ_B) := exp(-|ω - 2 Ω_H| / (2 γ_B T_H))` (`T_H > 0, γ_B > 0`):
     1. Exact passive range `0 < R_B ≤ 1` and unique corotation / superradiant-threshold peak
        `R_B = 1 ↔ ω = 2 Ω_H` (`m = 2`; strictly passive everywhere, no `|R| > 1` amplification);
     2. Exact corotation symmetry `R_B(2 Ω_H - δ) = R_B(2 Ω_H + δ)`, strict antitonicity in detuning
        `|ω - 2 Ω_H|`, and strict monotonicity in temperature multiplier `γ_B` (for `ω ≠ 2 Ω_H`);
     3. Exact limits: UV exponential decay (`ω → +∞ ⇒ R_B → 0`), flat-mirror limit (`γ_B → +∞ ⇒ R_B → 1`),
        and classical GR black-hole limit (`γ_B → 0⁺ ⇒ R_B → 0` for `ω ≠ 2 Ω_H`);
     4. Exact KMS detailed-balance energy-flux identity: for `ω ≥ 2 Ω_H` and `γ_B = 1`,
        `R_B² = exp(-(ω - 2 Ω_H) / T_H)`.
   - **(2b) Exact Kerr Horizon Thermodynamics & Smarr Formula (`kerrRadiusPlus`, `kerrOmegaH`, `kerrTempH`):**
     For remnant mass `M > 0` and dimensionless spin `a_* ∈ [0, 1)` (natural units `G = c = ħ = k_B = 1`):
     1. Horizon bounds `M < r_+ ≤ 2 M`, `0 ≤ Ω_H`, strict `0 < T_H`, Schwarzschild values (`r_+ = 2 M`,
        `Ω_H = 0`, `T_H = 1 / (8 π M)`), and third-law extremal limit `Tendsto (kerrTempH M) (𝓝[<] 1) (𝓝 0)`;
     2. Exact horizon Pythagorean law `(4 π r_+ T_H)² + (2 r_+ Ω_H)² = 1` AND **exact Kerr Smarr
        formula** `κ_surf * A_H / (4 π) + 2 Ω_H J = M` (with `κ_surf = 2 π T_H`, `A_H = 8 π M r_+`,
        `J = M² a_*`);
     3. Concrete rational-spin witness (`a_* = 3/5`, `r_+ = (9/5) M`, `Ω_H = 1 / (6 M)`,
        `T_H = 1 / (9 π M)`).

3. **Continuous-Time Coupled-Oscillator Lieb–Robinson Causal Light-Cone Bounds
   (`coupled_oscillator_lieb_robinson_light_cone_bound`,
   `rung := 2, root := .mathematics`):**
   - **(3a) Universal System-Size-Independent Continuous-Time Matrix-Exponential Lieb–Robinson Bound:**
     For ANY finite lattice `ι`, ANY graph quasipseudometric `dist : ι → ι → ℕ` (`dist i i = 0`,
     triangle inequality), and ANY local real generator `A : Matrix ι ι ℝ` (`1 < dist i j → A i j = 0`)
     with uniform `ℓ_∞` row-sum bound `∀ i, ∑ j, |A i j| ≤ v` (`0 ≤ v`):
     1. Exact finite-hop locality `(A ^ k) i j = 0` for all `k < dist i j`, and uniform power bound
        `∑ j, |(A ^ k) i j| ≤ v ^ k`;
     2. Exact continuous-time matrix ODE solution: for `x(t) := NormedSpace.exp (t • A) *ᵥ x₀`,
        `x(0) = x₀` and `HasDerivAt (fun u => (NormedSpace.exp (u • A) *ᵥ x₀) i) ((A *ᵥ x(t)) i) t`;
     3. **System-Size-Independent Exponential Light-Cone Bound (for ALL `t ≥ 0, μ > 0, d : ℕ`):**
        `∑ j ∈ univ.filter (fun j => d ≤ dist i j), |(NormedSpace.exp (t • A)) i j| ≤ Real.exp (v * t * Real.exp μ - μ * d)`
        and canonical `μ = 1` Lieb–Robinson velocity `v_LR = e * v`:
        `∑ j ∈ univ.filter (fun j => d ≤ dist i j), |(NormedSpace.exp (t • A)) i j| ≤ Real.exp (Real.exp 1 * v * t - d)`;
     4. **Two-Trajectory Causal Isolation Theorem:** If initial states `x₀, y₀` agree on the `d`-ball
        around site `i` (`∀ j, dist i j < d → x₀ j = y₀ j`) and differ by at most `M ≥ 0` outside,
        then for all `t ≥ 0`, `|x_i(t) - y_i(t)| ≤ M * Real.exp (Real.exp 1 * v * t - d)`.
   - **(3b) Exact Second-Order Coupled Harmonic Lattice (`q''(t) = -M q(t)`) with True `√K` Wave Speed:**
     For ANY finite-range spatial coupling matrix `M : Matrix ι ι ℝ` (`1 < dist i j → M i j = 0`,
     `∀ i, ∑ j, |M i j| ≤ ω_max²`, `0 < ω_max`), constructs the rescaled phase-space generator
     `oscPhaseGen ω_max M` (`q' = ω_max p̃`, `p̃' = -(1 / ω_max) M q`), proving:
     1. Initial condition `exp(0 • A) *ᵥ z₀ = z₀` and exact second-order ODE
        `HasDerivAt (q · i) (ω_max * p̃ t i) t` and
        `HasDerivAt (fun u => ω_max * p̃ u i) (-(M *ᵥ q t) i) t` (i.e. `q''(t) = -M q(t)`);
     2. Exact continuous-time Lieb–Robinson position-isolation bound with wave-speed `v_LR = e * ω_max`
        (`ω_max ∝ √K` at unit inertia `I = 1`, or `√(K / I)` after absorbing inertia into `M`),
        independent of lattice size `|ι|`;
     3. Concrete 4-site 1D nearest-neighbor chain witness (`K > 0`, `ω_max = 2 √K`, sites `0` and `3`
        at distance `d = 3`): certifies `chain4Dist 0 3 = 3`, nontrivial coupling
        `chain4Lap K 0 1 = -K ≠ 0`, the exact second-order ODE for `chain4Lap K`, the general
        two-trajectory isolation bound, and an explicit unit impulse perturbation at site `3`
        (`z₀ = single (inl 3) 1`, `w₀ = 0`) satisfying `|(exp(t A) *ᵥ z₀) (inl 0)| ≤ exp(e (2 √K) t - 3)`.

HARD BOUNDARY (do not round up):
- **Echo Scattering Scope (Part 1):** Certifies exact complex 2-port Fabry–Pérot cavity algebra,
  energy-flux unitarity, limiting regimes, per-bounce amplitude-to-energy bounds, and 3D acoustic
  phase-space enhancement `(c₀/c_loc)³ = exp(-6 Φ)`. Does NOT formalize radial ODE solving of the
  continuum Regge–Wheeler/Teukolsky differential equation or GWOSC strain matched filtering.
- **Boltzmann / Kerr Scope (Part 2):** Certifies exact real-analytic properties of the Oshita–Wang–Afshordi
  Boltzmann reflectivity specialized to the `m = 2` quadrupolar GW mode (`ω - 2 Ω_H`, passive `≤ 1`
  everywhere without modeling superradiant amplification `|R| > 1`), KMS detailed-balance factor, and
  Kerr algebraic horizon thermodynamics (including exact Smarr formula) in natural units
  `G = c = ħ = k_B = 1`. Does NOT derive Hawking radiation from curved-spacetime QFT Bogoliubov
  transformations or the Kerr spacetime metric from Einstein's field equations.
- **Lieb–Robinson Scope (Part 3):** Certifies exact continuous-time exponential light-cone bounds
  for **linear** finite-range ODEs (`x' = A x`) and **linear** second-order coupled harmonic lattices
  (`q'' = -M q`) on arbitrary finite graphs (`Fintype ι`). Does NOT formalize nonlinear Kuramoto/Skyrme
  Lieb–Robinson bounds or infinite-volume quantum spin-system operator-norm commutator bounds.
- **Rooting classification:** All three master theorems are honestly marked `root := .mathematics`.

HONEST STATUS: `proven` (kernel-certified, no axioms beyond `[propext, Classical.choice, Quot.sound]`,
zero `sorry`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.RepulsiveGravitySequesteringAndHorizons

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung2.HorizonEchoScatteringBoltzmannAndLiebRobinson

open scoped Matrix Topology
open Filter Foundation.Meta
open Foundation.Rung2.RepulsiveGravitySequesteringAndHorizons

noncomputable section

/-! ## Part 1: Tortoise-Cavity Echo Transfer Function, Unitarity & Redshifted 3D DOS Trapping -/

section EchoScatteringAndRedshiftDOS

/-- Exact tortoise-cavity multi-bounce Fabry–Pérot echo transfer function
`K(ω) = t² R_hor z / (1 - r' R_hor z)` (`EXP-LP-022`, `EXP-LP-026`, `EXP-LP-026b`). -/
def echoTransferFunc (t r' R_hor z : ℂ) : ℂ :=
  (t ^ 2 * R_hor * z) / (1 - r' * R_hor * z)

/-- Total cavity reflection amplitude from infinity `R_tot = r + K(ω)`. -/
def cavityTotalReflectivity (r t r' R_hor z : ℂ) : ℂ :=
  r + echoTransferFunc t r' R_hor z

/-- **Exact Geometric-Series Convergence of Multi-Bounce Echoes:**
Whenever `‖r'‖ * ‖R_hor‖ < 1` and `‖z‖ = 1`, `1 - r' * R_hor * z ≠ 0` and the infinite sum of
individual bounce amplitudes `t² R_hor z (r' R_hor z)^n` converges (`HasSum`) to
`echoTransferFunc t r' R_hor z`. -/
theorem echoTransferFunc_hasSum (t r' R_hor z : ℂ)
    (hz : ‖z‖ = 1) (hstrict : ‖r'‖ * ‖R_hor‖ < 1) :
    1 - r' * R_hor * z ≠ 0 ∧
    HasSum (fun n : ℕ => (t ^ 2 * R_hor * z) * (r' * R_hor * z) ^ n)
      (echoTransferFunc t r' R_hor z) := by
  have hq : ‖r' * R_hor * z‖ < 1 := by
    rw [norm_mul, norm_mul, hz, mul_one]; exact hstrict
  have hne : 1 - r' * R_hor * z ≠ 0 := by
    intro h0
    have h1 : r' * R_hor * z = 1 := (sub_eq_zero.mp h0).symm
    have hnorm : ‖r' * R_hor * z‖ = 1 := by rw [h1, norm_one]
    linarith
  refine ⟨hne, ?_⟩
  have hg := hasSum_geometric_of_norm_lt_one hq
  have hmul := hg.mul_left (t ^ 2 * R_hor * z)
  simpa [echoTransferFunc, div_eq_mul_inv] using hmul

/-- **Exact 2-Port Cavity Energy-Flux Unitarity Identity:**
For ANY unitary photon-sphere scattering barrier `S = !![r, t; t, r']` (`‖r‖² + ‖t‖² = 1`,
`‖r'‖² + ‖t‖² = 1`, `r * star t + t * star r' = 0`), ANY passive horizon-core reflectivity
`R_hor : ℂ` (`‖R_hor‖ ≤ 1`), and ANY round-trip phase `z : ℂ` (`‖z‖ = 1`) with `1 - r' R_hor z ≠ 0`:
1. `‖R_tot‖² + (1 - ‖R_hor‖²) * ‖t‖² / ‖1 - r' R_hor z‖² = 1`;
2. `‖R_tot‖ ≤ 1` (strict passivity / no unphysical amplification);
3. Classical GR black-hole limit (`R_hor = 0`): `echoTransferFunc = 0` and `R_tot = r`;
4. Lossless elastic-mirror limit (`‖R_hor‖ = 1`): `‖R_tot‖ = 1` (zero absorption!). -/
theorem cavity_scattering_unitarity_and_limits (r t r' R_hor z : ℂ)
    (hunit1 : ‖r‖ ^ 2 + ‖t‖ ^ 2 = 1)
    (hunit2 : ‖r'‖ ^ 2 + ‖t‖ ^ 2 = 1)
    (horth : r * star t + t * star r' = 0)
    (hpass : ‖R_hor‖ ≤ 1) (hz : ‖z‖ = 1)
    (hden : 1 - r' * R_hor * z ≠ 0) :
    ‖cavityTotalReflectivity r t r' R_hor z‖ ^ 2 +
      (1 - ‖R_hor‖ ^ 2) * ‖t‖ ^ 2 / ‖1 - r' * R_hor * z‖ ^ 2 = 1 ∧
    ‖cavityTotalReflectivity r t r' R_hor z‖ ≤ 1 ∧
    (R_hor = 0 → echoTransferFunc t r' R_hor z = 0 ∧ cavityTotalReflectivity r t r' R_hor z = r) ∧
    (‖R_hor‖ = 1 → ‖cavityTotalReflectivity r t r' R_hor z‖ = 1) := by
  set w : ℂ := R_hor * z
  set D : ℂ := 1 - r' * w
  have hw_norm : ‖w‖ = ‖R_hor‖ := by rw [norm_mul, hz, mul_one]
  have hD_ne : D ≠ 0 := by simpa [D, w, mul_assoc] using hden
  have hD_norm_pos : 0 < ‖D‖ := norm_pos_iff.mpr hD_ne
  have hD_norm_ne : ‖D‖ ≠ 0 := ne_of_gt hD_norm_pos
  have hRtot_eq : cavityTotalReflectivity r t r' R_hor z = (r - (r * r' - t ^ 2) * w) / D := by
    unfold cavityTotalReflectivity echoTransferFunc
    have hD_eq : 1 - r' * R_hor * z = D := by simp [D, w, mul_assoc]
    rw [hD_eq]
    field_simp [hD_ne]
    ring
  -- Key complex-norm identity: `‖D‖² - ‖r - (r r' - t²) w‖² = (1 - ‖w‖²) ‖t‖²`!
  have hkey : ‖D‖ ^ 2 - ‖r - (r * r' - t ^ 2) * w‖ ^ 2 = (1 - ‖w‖ ^ 2) * ‖t‖ ^ 2 := by
    have hnormSq : ∀ c : ℂ, ‖c‖ ^ 2 = Complex.normSq c := fun c => Complex.sq_norm c
    have hns1 : Complex.normSq r + Complex.normSq t = 1 := by
      simpa [hnormSq] using hunit1
    have hns2 : Complex.normSq r' + Complex.normSq t = 1 := by
      simpa [hnormSq] using hunit2
    have hrr_eq : r * star r + t * star t = 1 := by
      apply Complex.ext
      · simp [Complex.normSq_apply] at hns1 ⊢; linarith
      · simp; ring
    have hr'r'_eq : r' * star r' + t * star t = 1 := by
      apply Complex.ext
      · simp [Complex.normSq_apply] at hns2 ⊢; linarith
      · simp; ring
    have hcross : r * star (r * r' - t ^ 2) = star r' := by
      have h1 : r * star (r * r' - t ^ 2) = (r * star r) * star r' - (r * star t) * star t := by
        simp [sq]; ring
      have hrst : r * star t = -(t * star r') := eq_neg_of_add_eq_zero_left horth
      rw [h1, hrst]
      calc (r * star r) * star r' - -(t * star r') * star t
          = (r * star r + t * star t) * star r' := by ring
        _ = star r' := by rw [hrr_eq, one_mul]
    have hdet_sq : Complex.normSq (r * r' - t ^ 2) = 1 := by
      have h2 : (r * r' - t ^ 2) * star (r * r' - t ^ 2) = 1 := by
        have ht_cross : t * star (r * r' - t ^ 2) = -star t := by
          have ha : t * star (r * r' - t ^ 2) = (t * star r') * star r - (t * star t) * star t := by
            simp [sq]; ring
          have htr' : t * star r' = -(r * star t) := eq_neg_of_add_eq_zero_right horth
          rw [ha, htr']
          calc -(r * star t) * star r - (t * star t) * star t
              = -((r * star r + t * star t) * star t) := by ring
            _ = -star t := by rw [hrr_eq, one_mul]
        calc (r * r' - t ^ 2) * star (r * r' - t ^ 2)
            = r' * (r * star (r * r' - t ^ 2)) - t * (t * star (r * r' - t ^ 2)) := by ring
          _ = r' * star r' - t * (-star t) := by rw [hcross, ht_cross]
          _ = r' * star r' + t * star t := by ring
          _ = 1 := hr'r'_eq
      have h2' : (r * r' - t ^ 2) * starRingEnd ℂ (r * r' - t ^ 2) = 1 := h2
      rw [Complex.mul_conj] at h2'
      exact_mod_cast h2'
    have hcross_re : (r * star (r * r' - t ^ 2)).re = r'.re := by
      rw [hcross]; simp
    have hcross_im : (r * star (r * r' - t ^ 2)).im = -r'.im := by
      rw [hcross]; simp
    set δ := r * r' - t ^ 2
    rw [hnormSq, hnormSq, hnormSq, hnormSq]
    have hD_exp : Complex.normSq (1 - r' * w) =
        1 - 2 * (r'.re * w.re - r'.im * w.im) + Complex.normSq r' * Complex.normSq w := by
      simp [Complex.normSq_apply]; ring
    have hN_exp : Complex.normSq (r - δ * w) =
        Complex.normSq r - 2 * ((r * star δ).re * w.re + (r * star δ).im * w.im) +
        Complex.normSq δ * Complex.normSq w := by
      simp [Complex.normSq_apply]; ring
    change Complex.normSq (1 - r' * w) - Complex.normSq (r - δ * w) =
      (1 - Complex.normSq w) * Complex.normSq t
    have hr1 : Complex.normSq r = 1 - Complex.normSq t := by linarith
    have hr2 : Complex.normSq r' = 1 - Complex.normSq t := by linarith
    rw [hD_exp, hN_exp, hcross_re, hcross_im, hdet_sq, hr1, hr2]
    ring
  have hunit_id : ‖cavityTotalReflectivity r t r' R_hor z‖ ^ 2 +
      (1 - ‖R_hor‖ ^ 2) * ‖t‖ ^ 2 / ‖1 - r' * R_hor * z‖ ^ 2 = 1 := by
    have hD_eq : 1 - r' * R_hor * z = D := by simp [D, w, mul_assoc]
    rw [hRtot_eq, norm_div, div_pow, hD_eq, ← hw_norm]
    field_simp [hD_norm_ne]
    linarith [hkey]
  have hle1 : ‖cavityTotalReflectivity r t r' R_hor z‖ ≤ 1 := by
    have hnonneg : 0 ≤ (1 - ‖R_hor‖ ^ 2) * ‖t‖ ^ 2 / ‖1 - r' * R_hor * z‖ ^ 2 := by
      have h1 : 0 ≤ 1 - ‖R_hor‖ ^ 2 := by nlinarith [norm_nonneg R_hor, hpass]
      positivity
    have hsq : ‖cavityTotalReflectivity r t r' R_hor z‖ ^ 2 ≤ 1 := by linarith [hunit_id, hnonneg]
    nlinarith [hsq, norm_nonneg (cavityTotalReflectivity r t r' R_hor z)]
  have hbh : R_hor = 0 → echoTransferFunc t r' R_hor z = 0 ∧
      cavityTotalReflectivity r t r' R_hor z = r := by
    intro h0; simp [echoTransferFunc, cavityTotalReflectivity, h0]
  have hmir : ‖R_hor‖ = 1 → ‖cavityTotalReflectivity r t r' R_hor z‖ = 1 := by
    intro h1
    rw [h1] at hunit_id
    have hsq : ‖cavityTotalReflectivity r t r' R_hor z‖ ^ 2 = 1 := by
      simpa using hunit_id
    nlinarith [hsq, norm_nonneg (cavityTotalReflectivity r t r' R_hor z)]
  exact ⟨hunit_id, hle1, hbh, hmir⟩

/-- Concrete non-vacuous unitary 2-port scattering witness (`r = 3/5, t = 4/5 * I, r' = 3/5`)
with passive horizon `R_hor = 1/2, z = 1`, verifying explicit echo transfer `-16/35`, total
reflectivity `1/7`, and exact unitarity
`‖R_tot‖² + (1 - ‖R_hor‖²) * ‖t‖² / ‖1 - r' * R_hor * z‖² = 1`. -/
lemma cavity_unitary_witness :
    let r : ℂ := (3 / 5 : ℝ)
    let t : ℂ := ((4 / 5 : ℝ) : ℂ) * Complex.I
    let r' : ℂ := (3 / 5 : ℝ)
    let R_hor : ℂ := (1 / 2 : ℝ)
    let z : ℂ := 1
    ‖r‖ ^ 2 + ‖t‖ ^ 2 = 1 ∧
    ‖r'‖ ^ 2 + ‖t‖ ^ 2 = 1 ∧
    r * star t + t * star r' = 0 ∧
    ‖R_hor‖ ≤ 1 ∧ ‖z‖ = 1 ∧ ‖r'‖ * ‖R_hor‖ < 1 ∧
    echoTransferFunc t r' R_hor z = ((-16 / 35 : ℝ) : ℂ) ∧
    cavityTotalReflectivity r t r' R_hor z = ((1 / 7 : ℝ) : ℂ) ∧
    ‖cavityTotalReflectivity r t r' R_hor z‖ ^ 2 +
      (1 - ‖R_hor‖ ^ 2) * ‖t‖ ^ 2 / ‖1 - r' * R_hor * z‖ ^ 2 = 1 := by
  dsimp only
  have hr_norm : ‖((3 / 5 : ℝ) : ℂ)‖ = 3 / 5 := by simp
  have ht_norm : ‖((4 / 5 : ℝ) : ℂ) * Complex.I‖ = 4 / 5 := by simp
  have hR_norm : ‖((1 / 2 : ℝ) : ℂ)‖ = 1 / 2 := by simp
  have hu1 : ‖((3 / 5 : ℝ) : ℂ)‖ ^ 2 + ‖((4 / 5 : ℝ) : ℂ) * Complex.I‖ ^ 2 = 1 := by
    rw [hr_norm, ht_norm]; norm_num
  have horth : ((3 / 5 : ℝ) : ℂ) * star (((4 / 5 : ℝ) : ℂ) * Complex.I) +
      (((4 / 5 : ℝ) : ℂ) * Complex.I) * star ((3 / 5 : ℝ) : ℂ) = 0 := by
    apply Complex.ext <;> (simp; try norm_num)
  have hstrict : ‖((3 / 5 : ℝ) : ℂ)‖ * ‖((1 / 2 : ℝ) : ℂ)‖ < 1 := by
    rw [hr_norm, hR_norm]; norm_num
  have hden : 1 - ((3 / 5 : ℝ) : ℂ) * ((1 / 2 : ℝ) : ℂ) * 1 ≠ 0 := by
    intro h0
    have hre := congrArg Complex.re h0
    simp at hre; norm_num at hre
  have hden' : (1 : ℂ) - (3 / 5 : ℂ) * (1 / 2 : ℂ) * 1 = (7 / 10 : ℂ) := by
    apply Complex.ext <;> (simp; try norm_num)
  have hnum' : (((4 / 5 : ℝ) : ℂ) * Complex.I) ^ 2 * ((1 / 2 : ℝ) : ℂ) * 1 = (-8 / 25 : ℂ) := by
    apply Complex.ext <;> (simp [sq]; try norm_num)
  have hecho : echoTransferFunc (((4 / 5 : ℝ) : ℂ) * Complex.I)
      ((3 / 5 : ℝ) : ℂ) ((1 / 2 : ℝ) : ℂ) 1 = ((-16 / 35 : ℝ) : ℂ) := by
    unfold echoTransferFunc
    rw [hnum', show ((3 / 5 : ℝ) : ℂ) = (3 / 5 : ℂ) by norm_num,
        show ((1 / 2 : ℝ) : ℂ) = (1 / 2 : ℂ) by norm_num,
        show ((-16 / 35 : ℝ) : ℂ) = (-16 / 35 : ℂ) by norm_num, hden']
    norm_num
  have hval : cavityTotalReflectivity ((3 / 5 : ℝ) : ℂ) (((4 / 5 : ℝ) : ℂ) * Complex.I)
      ((3 / 5 : ℝ) : ℂ) ((1 / 2 : ℝ) : ℂ) 1 = ((1 / 7 : ℝ) : ℂ) := by
    unfold cavityTotalReflectivity
    rw [hecho]
    norm_num
  have hunit := (cavity_scattering_unitarity_and_limits _ _ _ _ _ hu1 hu1 horth
    (by rw [hR_norm]; norm_num) (by simp) hden).1
  exact ⟨hu1, hu1, horth, by rw [hR_norm]; norm_num, by simp, hstrict, hecho, hval, hunit⟩

/-- Exact per-bounce amplitude-to-energy absorption precision bounds (`EXP-LP-026` `< 13.6%` amplitude
`⇒ > 98.15%` energy absorbed; `EXP-LP-027A` `11.8%` amplitude `⇒ > 98.60%` absorbed/scrambled). -/
lemma ligo_amplitude_to_energy_absorption_bounds :
    (∀ R : ℝ, |R| ≤ 136 / 1000 → (981504 / 1000000 : ℝ) ≤ 1 - R ^ 2) ∧
    (1 - (118 / 1000 : ℝ) ^ 2 = 986076 / 1000000 ∧
     (981504 / 1000000 : ℝ) < 1 - (118 / 1000 : ℝ) ^ 2) := by
  refine ⟨fun R hR => ?_, by norm_num, by norm_num⟩
  have hsq : R ^ 2 ≤ (136 / 1000 : ℝ) ^ 2 := by
    have h1 := (abs_le.mp hR).1
    have h2 := (abs_le.mp hR).2
    nlinarith
  linarith

/-- Redshifted 3D acoustic/GW phase-space density-of-states enhancement ratio
`(c₀ / c_loc(Φ))³` built directly atop Module 34's `horizonLightSpeed c₀ Φ = c₀ exp(2 Φ)`. -/
def dosEnhancement3D (c₀ Φ : ℝ) : ℝ :=
  (c₀ / horizonLightSpeed c₀ Φ) ^ 3

theorem redshifted_3d_dos_trapping_law {c₀ : ℝ} (hc : 0 < c₀) :
    (∀ Φ : ℝ, dosEnhancement3D c₀ Φ = Real.exp (-(6 * Φ))) ∧
    StrictAnti (dosEnhancement3D c₀) ∧
    Tendsto (dosEnhancement3D c₀) atBot atTop ∧
    ((∃ Φ : ℝ, horizonLightSpeed c₀ Φ / c₀ = 1809 / 10000 ∧ dosEnhancement3D c₀ Φ > 168) ∧
     (∀ Φ : ℝ, horizonLightSpeed c₀ Φ / c₀ = 1809 / 10000 → dosEnhancement3D c₀ Φ > 168) ∧
     (∃ Φ : ℝ, horizonLightSpeed c₀ Φ / c₀ = 24 / 10000 ∧ dosEnhancement3D c₀ Φ > 72000000) ∧
     (∀ Φ : ℝ, horizonLightSpeed c₀ Φ / c₀ = 24 / 10000 → dosEnhancement3D c₀ Φ > 72000000)) := by
  have hcne : c₀ ≠ 0 := ne_of_gt hc
  have heq : ∀ Φ : ℝ, dosEnhancement3D c₀ Φ = Real.exp (-(6 * Φ)) := by
    intro Φ
    unfold dosEnhancement3D horizonLightSpeed
    rw [div_pow, mul_pow, ← Real.exp_nat_mul]
    have h3 : ((3 : ℕ) : ℝ) * (2 * Φ) = 6 * Φ := by push_cast; ring
    rw [h3]
    have hmul : c₀ ^ 3 / (c₀ ^ 3 * Real.exp (6 * Φ)) = (Real.exp (6 * Φ))⁻¹ := by
      field_simp [hcne, Real.exp_ne_zero (6 * Φ)]
    rw [hmul, ← Real.exp_neg]
  have hratio_inv : ∀ (Φ r : ℝ), horizonLightSpeed c₀ Φ / c₀ = r → dosEnhancement3D c₀ Φ = r⁻¹ ^ 3 := by
    intro Φ r hr
    unfold dosEnhancement3D
    have hloc : horizonLightSpeed c₀ Φ = c₀ * r := by
      calc horizonLightSpeed c₀ Φ = (horizonLightSpeed c₀ Φ / c₀) * c₀ := by field_simp [hcne]
        _ = c₀ * r := by rw [hr]; ring
    rw [hloc]
    have hdiv : c₀ / (c₀ * r) = r⁻¹ := by field_simp [hcne]
    rw [hdiv]
  have h1809_imp : ∀ Φ : ℝ, horizonLightSpeed c₀ Φ / c₀ = 1809 / 10000 → dosEnhancement3D c₀ Φ > 168 := by
    intro Φ hΦ
    rw [hratio_inv Φ (1809 / 10000) hΦ]; norm_num
  have h24_imp : ∀ Φ : ℝ, horizonLightSpeed c₀ Φ / c₀ = 24 / 10000 → dosEnhancement3D c₀ Φ > 72000000 := by
    intro Φ hΦ
    rw [hratio_inv Φ (24 / 10000) hΦ]; norm_num
  have h1809_ex : ∃ Φ : ℝ, horizonLightSpeed c₀ Φ / c₀ = 1809 / 10000 ∧ dosEnhancement3D c₀ Φ > 168 := by
    refine ⟨Real.log (1809 / 10000) / 2, ?_, ?_⟩
    · unfold horizonLightSpeed
      have h2 : 2 * (Real.log (1809 / 10000) / 2) = Real.log (1809 / 10000) := by ring
      rw [h2, Real.exp_log (by norm_num)]; field_simp [hcne]
    · apply h1809_imp
      unfold horizonLightSpeed
      have h2 : 2 * (Real.log (1809 / 10000) / 2) = Real.log (1809 / 10000) := by ring
      rw [h2, Real.exp_log (by norm_num)]; field_simp [hcne]
  have h24_ex : ∃ Φ : ℝ, horizonLightSpeed c₀ Φ / c₀ = 24 / 10000 ∧ dosEnhancement3D c₀ Φ > 72000000 := by
    refine ⟨Real.log (24 / 10000) / 2, ?_, ?_⟩
    · unfold horizonLightSpeed
      have h2 : 2 * (Real.log (24 / 10000) / 2) = Real.log (24 / 10000) := by ring
      rw [h2, Real.exp_log (by norm_num)]; field_simp [hcne]
    · apply h24_imp
      unfold horizonLightSpeed
      have h2 : 2 * (Real.log (24 / 10000) / 2) = Real.log (24 / 10000) := by ring
      rw [h2, Real.exp_log (by norm_num)]; field_simp [hcne]
  refine ⟨heq, ?_, ?_, h1809_ex, h1809_imp, h24_ex, h24_imp⟩
  · intro a b hab
    rw [heq a, heq b]
    exact Real.exp_lt_exp.mpr (by linarith)
  · have hfn : dosEnhancement3D c₀ = fun Φ => Real.exp (-(6 * Φ)) := funext heq
    rw [hfn]
    have hlin : Tendsto (fun Φ : ℝ => -(6 * Φ)) atBot atTop := by
      have h6 : Tendsto (fun Φ : ℝ => (6 : ℝ) * Φ) atBot atBot :=
        Tendsto.const_mul_atBot (by norm_num : (0 : ℝ) < 6) tendsto_id
      exact tendsto_neg_atBot_atTop.comp h6
    exact Real.tendsto_exp_atTop.comp hlin

/-- **Master Packaged Theorem 1 (Module 39 — Horizon Echo Transfer Function, Exact Unitarity,
LIGO Absorption Precision & Redshifted 3D Density-of-States Trapping):** -/
theorem horizon_echo_transfer_unitarity_and_redshift_dos_trapping :
    -- (1a) Multi-bounce Fabry–Pérot geometric convergence, exact energy-flux unitarity & limits
    ((∀ (t r' R_hor z : ℂ), ‖z‖ = 1 → ‖r'‖ * ‖R_hor‖ < 1 →
        1 - r' * R_hor * z ≠ 0 ∧
        HasSum (fun n : ℕ => (t ^ 2 * R_hor * z) * (r' * R_hor * z) ^ n)
          (echoTransferFunc t r' R_hor z)) ∧
     (∀ (r t r' R_hor z : ℂ),
        ‖r‖ ^ 2 + ‖t‖ ^ 2 = 1 → ‖r'‖ ^ 2 + ‖t‖ ^ 2 = 1 → r * star t + t * star r' = 0 →
        ‖R_hor‖ ≤ 1 → ‖z‖ = 1 → 1 - r' * R_hor * z ≠ 0 →
        ‖cavityTotalReflectivity r t r' R_hor z‖ ^ 2 +
          (1 - ‖R_hor‖ ^ 2) * ‖t‖ ^ 2 / ‖1 - r' * R_hor * z‖ ^ 2 = 1 ∧
        ‖cavityTotalReflectivity r t r' R_hor z‖ ≤ 1 ∧
        (R_hor = 0 → echoTransferFunc t r' R_hor z = 0 ∧ cavityTotalReflectivity r t r' R_hor z = r) ∧
        (‖R_hor‖ = 1 → ‖cavityTotalReflectivity r t r' R_hor z‖ = 1)) ∧
     (∀ R : ℝ, |R| ≤ 136 / 1000 → (981504 / 1000000 : ℝ) ≤ 1 - R ^ 2) ∧
     (1 - (118 / 1000 : ℝ) ^ 2 = 986076 / 1000000 ∧
      (981504 / 1000000 : ℝ) < 1 - (118 / 1000 : ℝ) ^ 2) ∧
     (let r : ℂ := (3 / 5 : ℝ)
      let t : ℂ := ((4 / 5 : ℝ) : ℂ) * Complex.I
      let r' : ℂ := (3 / 5 : ℝ)
      let R_hor : ℂ := (1 / 2 : ℝ)
      let z : ℂ := 1
      ‖r‖ ^ 2 + ‖t‖ ^ 2 = 1 ∧ ‖r'‖ ^ 2 + ‖t‖ ^ 2 = 1 ∧
      r * star t + t * star r' = 0 ∧ ‖R_hor‖ ≤ 1 ∧ ‖z‖ = 1 ∧ ‖r'‖ * ‖R_hor‖ < 1 ∧
      echoTransferFunc t r' R_hor z = ((-16 / 35 : ℝ) : ℂ) ∧
      cavityTotalReflectivity r t r' R_hor z = ((1 / 7 : ℝ) : ℂ) ∧
      ‖cavityTotalReflectivity r t r' R_hor z‖ ^ 2 +
        (1 - ‖R_hor‖ ^ 2) * ‖t‖ ^ 2 / ‖1 - r' * R_hor * z‖ ^ 2 = 1)) ∧
    -- (1b) Redshifted 3D DOS enhancement directly atop Module 34's `horizonLightSpeed`
    (∀ c₀ : ℝ, 0 < c₀ →
      (∀ Φ : ℝ, dosEnhancement3D c₀ Φ = Real.exp (-(6 * Φ))) ∧
      StrictAnti (dosEnhancement3D c₀) ∧
      Tendsto (dosEnhancement3D c₀) atBot atTop ∧
      ((∃ Φ : ℝ, horizonLightSpeed c₀ Φ / c₀ = 1809 / 10000 ∧ dosEnhancement3D c₀ Φ > 168) ∧
       (∀ Φ : ℝ, horizonLightSpeed c₀ Φ / c₀ = 1809 / 10000 → dosEnhancement3D c₀ Φ > 168) ∧
       (∃ Φ : ℝ, horizonLightSpeed c₀ Φ / c₀ = 24 / 10000 ∧ dosEnhancement3D c₀ Φ > 72000000) ∧
       (∀ Φ : ℝ, horizonLightSpeed c₀ Φ / c₀ = 24 / 10000 → dosEnhancement3D c₀ Φ > 72000000))) :=
  ⟨⟨echoTransferFunc_hasSum, cavity_scattering_unitarity_and_limits,
    ligo_amplitude_to_energy_absorption_bounds.1, ligo_amplitude_to_energy_absorption_bounds.2,
    cavity_unitary_witness⟩,
   fun _ hc => redshifted_3d_dos_trapping_law hc⟩

end EchoScatteringAndRedshiftDOS

/-! ## Part 2: Boltzmann / KMS Hawking Horizon Reflectivity (`m = 2`) & Kerr Smarr Thermodynamics -/

section BoltzmannHawkingAndKerr

/-- Oshita–Wang–Afshordi Boltzmann / Hawking thermal horizon reflectivity (`EXP-LP-026b`),
specialized to the dominant **`m = 2` quadrupolar gravitational-wave mode** (`ω - m Ω_H` with
`m = 2`) in natural units `G = c = ħ = k_B = 1`:
`R_B(ω, Ω_H, T_H, γ_B) = exp(-|ω - 2 Ω_H| / (2 γ_B T_H))` (passive `≤ 1` everywhere). -/
def boltzmannReflectivity (ω Ω_H T_H γ_B : ℝ) : ℝ :=
  Real.exp (-(|ω - 2 * Ω_H| / (2 * γ_B * T_H)))

/-- **Exact Analytic & KMS Properties of Boltzmann Horizon Reflectivity:**
For all `T_H > 0`, `γ_B > 0`:
1. Strict range `0 < R_B ≤ 1` and unique corotation peak `R_B = 1 ↔ ω = 2 Ω_H`;
2. Exact symmetry around `2 Ω_H` and strict antitonicity in detuning `|ω - 2 Ω_H|`;
3. Strict monotonicity in `γ_B` whenever `ω ≠ 2 Ω_H`;
4. Exact UV decay (`ω → +∞ ⇒ R_B → 0`), flat-mirror limit (`γ_B → +∞ ⇒ R_B → 1`), and
   classical black-hole limit (`γ_B → 0⁺ ⇒ R_B → 0` for `ω ≠ 2 Ω_H`);
5. Exact KMS detailed-balance energy-flux factor `R_B(ω, Ω_H, T_H, 1)² = exp(-(ω - 2 Ω_H) / T_H)`
   for all `ω ≥ 2 Ω_H`. -/
theorem boltzmann_reflectivity_analytic_and_kms
    {Ω_H T_H : ℝ} (hT : 0 < T_H) :
    (∀ γ_B : ℝ, 0 < γ_B →
      (∀ ω : ℝ, 0 < boltzmannReflectivity ω Ω_H T_H γ_B ∧ boltzmannReflectivity ω Ω_H T_H γ_B ≤ 1) ∧
      (∀ ω : ℝ, boltzmannReflectivity ω Ω_H T_H γ_B = 1 ↔ ω = 2 * Ω_H) ∧
      (∀ δ : ℝ, boltzmannReflectivity (2 * Ω_H - δ) Ω_H T_H γ_B =
          boltzmannReflectivity (2 * Ω_H + δ) Ω_H T_H γ_B) ∧
      (∀ ω₁ ω₂ : ℝ, |ω₁ - 2 * Ω_H| < |ω₂ - 2 * Ω_H| →
          boltzmannReflectivity ω₂ Ω_H T_H γ_B < boltzmannReflectivity ω₁ Ω_H T_H γ_B) ∧
      Tendsto (fun ω : ℝ => boltzmannReflectivity ω Ω_H T_H γ_B) atTop (𝓝 0)) ∧
    (∀ ω : ℝ, ω ≠ 2 * Ω_H →
      (∀ γ₁ γ₂ : ℝ, 0 < γ₁ → γ₁ < γ₂ →
          boltzmannReflectivity ω Ω_H T_H γ₁ < boltzmannReflectivity ω Ω_H T_H γ₂) ∧
      Tendsto (fun γ_B : ℝ => boltzmannReflectivity ω Ω_H T_H γ_B) atTop (𝓝 1) ∧
      Tendsto (fun γ_B : ℝ => boltzmannReflectivity ω Ω_H T_H γ_B) (𝓝[>] 0) (𝓝 0)) ∧
    (∀ ω : ℝ, 2 * Ω_H ≤ ω →
      (boltzmannReflectivity ω Ω_H T_H 1) ^ 2 = Real.exp (-((ω - 2 * Ω_H) / T_H))) := by
  refine ⟨?_, ?_, ?_⟩
  · intro γ_B hγ
    have hden : 0 < 2 * γ_B * T_H := by positivity
    refine ⟨?_, ?_, ?_, ?_, ?_⟩
    · intro ω
      refine ⟨Real.exp_pos _, ?_⟩
      unfold boltzmannReflectivity
      have hnonpos : -(|ω - 2 * Ω_H| / (2 * γ_B * T_H)) ≤ 0 := by
        have : 0 ≤ |ω - 2 * Ω_H| / (2 * γ_B * T_H) := div_nonneg (abs_nonneg _) hden.le
        linarith
      simpa using Real.exp_le_exp.mpr hnonpos
    · intro ω
      unfold boltzmannReflectivity
      rw [Real.exp_eq_one_iff, neg_eq_zero, div_eq_zero_iff]
      simp [ne_of_gt hden, sub_eq_zero]
    · intro δ
      unfold boltzmannReflectivity
      congr 2
      have h1 : 2 * Ω_H - δ - 2 * Ω_H = -δ := by ring
      have h2 : 2 * Ω_H + δ - 2 * Ω_H = δ := by ring
      rw [h1, h2, abs_neg]
    · intro ω₁ ω₂ hlt
      unfold boltzmannReflectivity
      apply Real.exp_lt_exp.mpr
      have hdiv : |ω₁ - 2 * Ω_H| / (2 * γ_B * T_H) < |ω₂ - 2 * Ω_H| / (2 * γ_B * T_H) :=
        div_lt_div_of_pos_right hlt hden
      linarith
    · unfold boltzmannReflectivity
      have h1 : Tendsto (fun ω : ℝ => ω - 2 * Ω_H) atTop atTop :=
        tendsto_id.atTop_add tendsto_const_nhds
      have h2 : Tendsto (fun ω : ℝ => |ω - 2 * Ω_H|) atTop atTop :=
        tendsto_abs_atTop_atTop.comp h1
      have h3 : Tendsto (fun ω : ℝ => |ω - 2 * Ω_H| / (2 * γ_B * T_H)) atTop atTop :=
        Tendsto.atTop_div_const hden h2
      have h4 : Tendsto (fun ω : ℝ => -(|ω - 2 * Ω_H| / (2 * γ_B * T_H))) atTop atBot :=
        tendsto_neg_atTop_atBot.comp h3
      exact Real.tendsto_exp_atBot.comp h4
  · intro ω hne
    have hdet_pos : 0 < |ω - 2 * Ω_H| := abs_pos.mpr (sub_ne_zero.mpr hne)
    refine ⟨?_, ?_, ?_⟩
    · intro γ₁ γ₂ hγ₁ hlt
      unfold boltzmannReflectivity
      apply Real.exp_lt_exp.mpr
      have hden1 : 0 < 2 * γ₁ * T_H := by positivity
      have hden_lt : 2 * γ₁ * T_H < 2 * γ₂ * T_H := by nlinarith
      have hdiv : |ω - 2 * Ω_H| / (2 * γ₂ * T_H) < |ω - 2 * Ω_H| / (2 * γ₁ * T_H) :=
        div_lt_div_of_pos_left hdet_pos hden1 hden_lt
      linarith
    · unfold boltzmannReflectivity
      have h1 : Tendsto (fun γ_B : ℝ => 2 * γ_B * T_H) atTop atTop := by
        have hm : Tendsto (fun γ_B : ℝ => (2 * T_H) * γ_B) atTop atTop :=
          Tendsto.const_mul_atTop (by positivity) tendsto_id
        exact hm.congr fun γ => by ring
      have h2 : Tendsto (fun γ_B : ℝ => |ω - 2 * Ω_H| / (2 * γ_B * T_H)) atTop (𝓝 0) :=
        tendsto_const_nhds.div_atTop h1
      have h3 : Tendsto (fun γ_B : ℝ => -(|ω - 2 * Ω_H| / (2 * γ_B * T_H))) atTop (𝓝 0) := by
        simpa using h2.neg
      have h4 := (Real.continuous_exp.tendsto 0).comp h3
      rw [Real.exp_zero] at h4
      exact h4
    · unfold boltzmannReflectivity
      have hinv : Tendsto (fun γ_B : ℝ => γ_B⁻¹) (𝓝[>] (0 : ℝ)) atTop := tendsto_inv_nhdsGT_zero
      have hpos_c : 0 < |ω - 2 * Ω_H| / (2 * T_H) := by positivity
      have hmul : Tendsto (fun γ_B : ℝ => (|ω - 2 * Ω_H| / (2 * T_H)) * γ_B⁻¹) (𝓝[>] (0 : ℝ)) atTop :=
        Tendsto.const_mul_atTop hpos_c hinv
      exact (Real.tendsto_exp_atBot.comp (tendsto_neg_atTop_atBot.comp hmul)).congr fun γ_B => by
        dsimp only [Function.comp_def]
        congr 1
        simp only [div_eq_mul_inv, mul_inv]
        ring
  · intro ω hge
    unfold boltzmannReflectivity
    rw [abs_of_nonneg (sub_nonneg.mpr hge), ← Real.exp_nat_mul]
    congr 1
    push_cast
    field_simp [ne_of_gt hT]

/-- Outer Kerr horizon radius `r_+(M, a_*) = M (1 + √(1 - a_*²))` (natural units `G = c = ħ = k_B = 1`). -/
def kerrRadiusPlus (M a_star : ℝ) : ℝ :=
  M * (1 + Real.sqrt (1 - a_star ^ 2))

/-- Kerr horizon angular velocity `Ω_H(M, a_*) = a_* / (2 r_+)`. -/
def kerrOmegaH (M a_star : ℝ) : ℝ :=
  a_star / (2 * kerrRadiusPlus M a_star)

/-- Kerr Hawking temperature `T_H(M, a_*) = √(1 - a_*²) / (4 π r_+)` (`EXP-LP-026b`). -/
def kerrTempH (M a_star : ℝ) : ℝ :=
  Real.sqrt (1 - a_star ^ 2) / (4 * Real.pi * kerrRadiusPlus M a_star)

/-- **Exact Kerr Horizon Thermodynamics, Third-Law Extremal Limit & Exact Smarr Formula:**
For remnant mass `M > 0` and dimensionless spin `0 ≤ a_* < 1`:
1. `M < r_+ ≤ 2 M`, `0 ≤ Ω_H`, `0 < T_H`;
2. Exact Schwarzschild limit (`a_* = 0`): `r_+ = 2 M`, `Ω_H = 0`, `T_H = 1 / (8 π M)`;
3. Exact extremal third-law limit: `Tendsto (kerrTempH M) (𝓝[<] 1) (𝓝 0)`;
4. Exact horizon Pythagorean identity `(4 π r_+ T_H)² + (2 r_+ Ω_H)² = 1`;
5. **Exact Kerr Smarr Formula:** With `κ_surf = 2 π T_H`, `A_H = 8 π M r_+`, `J = M² a_*`,
   `κ_surf * A_H / (4 π) + 2 Ω_H * J = M`;
6. Concrete rational-spin witness (`a_* = 3/5`, `r_+ = (9/5) M`, `T_H = 1 / (9 π M)`). -/
theorem kerr_horizon_thermodynamics_and_smarr {M : ℝ} (hM : 0 < M) :
    (∀ a_star : ℝ, 0 ≤ a_star → a_star < 1 →
      let r_p := kerrRadiusPlus M a_star
      let Ω_H := kerrOmegaH M a_star
      let T_H := kerrTempH M a_star
      M < r_p ∧ r_p ≤ 2 * M ∧ 0 ≤ Ω_H ∧ 0 < T_H ∧
      (4 * Real.pi * r_p * T_H) ^ 2 + (2 * r_p * Ω_H) ^ 2 = 1 ∧
      (2 * Real.pi * T_H) * (8 * Real.pi * M * r_p) / (4 * Real.pi) +
        2 * Ω_H * (M ^ 2 * a_star) = M) ∧
    (kerrRadiusPlus M 0 = 2 * M ∧ kerrOmegaH M 0 = 0 ∧ kerrTempH M 0 = 1 / (8 * Real.pi * M)) ∧
    Tendsto (kerrTempH M) (𝓝[<] 1) (𝓝 0) ∧
    (kerrRadiusPlus M (3 / 5) = (9 / 5) * M ∧
     kerrOmegaH M (3 / 5) = 1 / (6 * M) ∧
     kerrTempH M (3 / 5) = 1 / (9 * Real.pi * M)) := by
  have hpi : 0 < Real.pi := Real.pi_pos
  have hMne : M ≠ 0 := ne_of_gt hM
  have hpine : Real.pi ≠ 0 := ne_of_gt hpi
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro a_star ha0 ha1
    dsimp only
    have h1ma_pos : 0 < 1 - a_star ^ 2 := by nlinarith
    have hsq_pos : 0 < Real.sqrt (1 - a_star ^ 2) := Real.sqrt_pos.mpr h1ma_pos
    have hsq_le1 : Real.sqrt (1 - a_star ^ 2) ≤ 1 := by
      calc Real.sqrt (1 - a_star ^ 2) ≤ Real.sqrt 1 := Real.sqrt_le_sqrt (by nlinarith)
        _ = 1 := by simp
    have hr_gt : M < kerrRadiusPlus M a_star := by
      unfold kerrRadiusPlus; nlinarith
    have hr_le : kerrRadiusPlus M a_star ≤ 2 * M := by
      unfold kerrRadiusPlus; nlinarith
    have hr_pos : 0 < kerrRadiusPlus M a_star := lt_trans hM hr_gt
    have hr_ne : kerrRadiusPlus M a_star ≠ 0 := ne_of_gt hr_pos
    have hOm_nonneg : 0 ≤ kerrOmegaH M a_star := by
      unfold kerrOmegaH; positivity
    have hT_pos : 0 < kerrTempH M a_star := by
      unfold kerrTempH; positivity
    have hpyth : (4 * Real.pi * kerrRadiusPlus M a_star * kerrTempH M a_star) ^ 2 +
        (2 * kerrRadiusPlus M a_star * kerrOmegaH M a_star) ^ 2 = 1 := by
      unfold kerrTempH kerrOmegaH
      have h1 : 4 * Real.pi * kerrRadiusPlus M a_star *
          (Real.sqrt (1 - a_star ^ 2) / (4 * Real.pi * kerrRadiusPlus M a_star)) =
          Real.sqrt (1 - a_star ^ 2) := by field_simp [hpine, hr_ne]
      have h2 : 2 * kerrRadiusPlus M a_star * (a_star / (2 * kerrRadiusPlus M a_star)) = a_star := by
        field_simp [hr_ne]
      rw [h1, h2, Real.sq_sqrt (le_of_lt h1ma_pos)]
      ring
    have hsmarr : (2 * Real.pi * kerrTempH M a_star) * (8 * Real.pi * M * kerrRadiusPlus M a_star) /
          (4 * Real.pi) + 2 * kerrOmegaH M a_star * (M ^ 2 * a_star) = M := by
      unfold kerrTempH kerrOmegaH
      have hsq : Real.sqrt (1 - a_star ^ 2) ^ 2 = 1 - a_star ^ 2 := Real.sq_sqrt (le_of_lt h1ma_pos)
      field_simp [hpine, hr_ne]
      unfold kerrRadiusPlus
      nlinarith [hsq]
    exact ⟨hr_gt, hr_le, hOm_nonneg, hT_pos, hpyth, hsmarr⟩
  · refine ⟨?_, ?_, ?_⟩
    · simp [kerrRadiusPlus]; ring
    · simp [kerrOmegaH]
    · unfold kerrTempH kerrRadiusPlus; simp; field_simp [hpine, hMne]; ring
  · -- Third-law extremal limit `a_* → 1⁻ ⇒ T_H → 0`
    unfold kerrTempH kerrRadiusPlus
    have hcont_num : Tendsto (fun a : ℝ => Real.sqrt (1 - a ^ 2)) (𝓝[<] 1) (𝓝 0) := by
      have h : Continuous (fun a : ℝ => Real.sqrt (1 - a ^ 2)) := by fun_prop
      have h0 : Real.sqrt (1 - (1 : ℝ) ^ 2) = 0 := by norm_num
      rw [← h0]
      exact (h.tendsto 1).mono_left nhdsWithin_le_nhds
    have hcont_den : Tendsto (fun a : ℝ => 4 * Real.pi * (M * (1 + Real.sqrt (1 - a ^ 2))))
        (𝓝[<] 1) (𝓝 (4 * Real.pi * M)) := by
      have h : Continuous (fun a : ℝ => 4 * Real.pi * (M * (1 + Real.sqrt (1 - a ^ 2)))) := by
        fun_prop
      have h1 : 4 * Real.pi * (M * (1 + Real.sqrt (1 - (1 : ℝ) ^ 2))) = 4 * Real.pi * M := by
        norm_num
      rw [← h1]
      exact (h.tendsto 1).mono_left nhdsWithin_le_nhds
    have hdiv := hcont_num.div hcont_den (by positivity)
    rw [zero_div] at hdiv
    exact hdiv
  · have hsq35 : Real.sqrt (1 - (3 / 5 : ℝ) ^ 2) = 4 / 5 := by
      rw [show (1 : ℝ) - (3 / 5 : ℝ) ^ 2 = (4 / 5 : ℝ) ^ 2 by norm_num,
        Real.sqrt_sq (by norm_num)]
    refine ⟨?_, ?_, ?_⟩
    · unfold kerrRadiusPlus; rw [hsq35]; ring
    · unfold kerrOmegaH kerrRadiusPlus; rw [hsq35]; field_simp [hMne]; ring
    · unfold kerrTempH kerrRadiusPlus; rw [hsq35]; field_simp [hpine, hMne]; ring

/-- **Master Packaged Theorem 2 (Module 39 — Boltzmann/KMS Horizon Reflectivity & Kerr Smarr
Thermodynamics):** -/
theorem boltzmann_hawking_reflectivity_kms_and_kerr_bounds :
    (∀ (Ω_H T_H : ℝ), 0 < T_H →
      (∀ γ_B : ℝ, 0 < γ_B →
        (∀ ω : ℝ, 0 < boltzmannReflectivity ω Ω_H T_H γ_B ∧ boltzmannReflectivity ω Ω_H T_H γ_B ≤ 1) ∧
        (∀ ω : ℝ, boltzmannReflectivity ω Ω_H T_H γ_B = 1 ↔ ω = 2 * Ω_H) ∧
        (∀ δ : ℝ, boltzmannReflectivity (2 * Ω_H - δ) Ω_H T_H γ_B =
            boltzmannReflectivity (2 * Ω_H + δ) Ω_H T_H γ_B) ∧
        (∀ ω₁ ω₂ : ℝ, |ω₁ - 2 * Ω_H| < |ω₂ - 2 * Ω_H| →
            boltzmannReflectivity ω₂ Ω_H T_H γ_B < boltzmannReflectivity ω₁ Ω_H T_H γ_B) ∧
        Tendsto (fun ω : ℝ => boltzmannReflectivity ω Ω_H T_H γ_B) atTop (𝓝 0)) ∧
      (∀ ω : ℝ, ω ≠ 2 * Ω_H →
        (∀ γ₁ γ₂ : ℝ, 0 < γ₁ → γ₁ < γ₂ →
            boltzmannReflectivity ω Ω_H T_H γ₁ < boltzmannReflectivity ω Ω_H T_H γ₂) ∧
        Tendsto (fun γ_B : ℝ => boltzmannReflectivity ω Ω_H T_H γ_B) atTop (𝓝 1) ∧
        Tendsto (fun γ_B : ℝ => boltzmannReflectivity ω Ω_H T_H γ_B) (𝓝[>] 0) (𝓝 0)) ∧
      (∀ ω : ℝ, 2 * Ω_H ≤ ω →
        (boltzmannReflectivity ω Ω_H T_H 1) ^ 2 = Real.exp (-((ω - 2 * Ω_H) / T_H)))) ∧
    (∀ M : ℝ, 0 < M →
      (∀ a_star : ℝ, 0 ≤ a_star → a_star < 1 →
        let r_p := kerrRadiusPlus M a_star
        let Ω_H := kerrOmegaH M a_star
        let T_H := kerrTempH M a_star
        M < r_p ∧ r_p ≤ 2 * M ∧ 0 ≤ Ω_H ∧ 0 < T_H ∧
        (4 * Real.pi * r_p * T_H) ^ 2 + (2 * r_p * Ω_H) ^ 2 = 1 ∧
        (2 * Real.pi * T_H) * (8 * Real.pi * M * r_p) / (4 * Real.pi) +
          2 * Ω_H * (M ^ 2 * a_star) = M) ∧
      (kerrRadiusPlus M 0 = 2 * M ∧ kerrOmegaH M 0 = 0 ∧ kerrTempH M 0 = 1 / (8 * Real.pi * M)) ∧
      Tendsto (kerrTempH M) (𝓝[<] 1) (𝓝 0) ∧
      (kerrRadiusPlus M (3 / 5) = (9 / 5) * M ∧
       kerrOmegaH M (3 / 5) = 1 / (6 * M) ∧
       kerrTempH M (3 / 5) = 1 / (9 * Real.pi * M))) :=
  ⟨fun _ _ hT => boltzmann_reflectivity_analytic_and_kms hT,
   fun _ hM => kerr_horizon_thermodynamics_and_smarr hM⟩

end BoltzmannHawkingAndKerr

/-! ## Part 3: Continuous-Time Coupled-Oscillator Lieb–Robinson Causal Light-Cone Bounds -/

section ContinuousTimeLiebRobinson

open scoped Matrix.Norms.Operator

/-- Finite-hop graph locality for matrix powers: if `A` only couples sites at graph distance `≤ 1`,
then `(A ^ k) i j = 0` for every `k < dist i j`. -/
lemma matrix_pow_zero_of_lt_dist {ι : Type*} [Fintype ι] [DecidableEq ι]
    (dist : ι → ι → ℕ) (hdist_self : ∀ i, dist i i = 0)
    (hdist_tri : ∀ i m j, dist i j ≤ dist i m + dist m j)
    (A : Matrix ι ι ℝ) (hlocal : ∀ i m, 1 < dist i m → A i m = 0) :
    ∀ (k : ℕ) (i j : ι), k < dist i j → (A ^ k) i j = 0 := by
  intro k
  induction k with
  | zero =>
    intro i j hlt
    have hne : i ≠ j := by intro heq; subst heq; rw [hdist_self] at hlt; omega
    simp [hne]
  | succ k ih =>
    intro i j hlt
    rw [pow_succ', Matrix.mul_apply]
    refine Finset.sum_eq_zero fun m _ => ?_
    by_cases him : 1 < dist i m
    · rw [hlocal i m him, zero_mul]
    · have hmj : k < dist m j := by
        have htri := hdist_tri i m j
        omega
      rw [ih m j hmj, mul_zero]

/-- Uniform `ℓ_∞` row-sum power bound: if `∀ i, ∑ j, |A i j| ≤ v` (`0 ≤ v`), then
`∀ k i, ∑ j, |(A ^ k) i j| ≤ v ^ k`. -/
lemma matrix_pow_row_sum_le {ι : Type*} [Fintype ι] [DecidableEq ι]
    (A : Matrix ι ι ℝ) (v : ℝ) (hv0 : 0 ≤ v) (hv : ∀ i : ι, ∑ j : ι, |A i j| ≤ v) :
    ∀ (k : ℕ) (i : ι), ∑ j : ι, |(A ^ k) i j| ≤ v ^ k := by
  intro k
  induction k with
  | zero =>
    intro i
    simp [Matrix.one_apply, apply_ite abs]
  | succ k ih =>
    intro i
    have hstep : ∀ j : ι, |(A ^ (k + 1)) i j| ≤ ∑ m : ι, |A i m| * |(A ^ k) m j| := by
      intro j
      rw [pow_succ', Matrix.mul_apply]
      calc |∑ m : ι, A i m * (A ^ k) m j|
          ≤ ∑ m : ι, |A i m * (A ^ k) m j| := Finset.abs_sum_le_sum_abs _ _
        _ = ∑ m : ι, |A i m| * |(A ^ k) m j| := by simp_rw [abs_mul]
    calc ∑ j : ι, |(A ^ (k + 1)) i j|
        ≤ ∑ j : ι, ∑ m : ι, |A i m| * |(A ^ k) m j| := Finset.sum_le_sum fun j _ => hstep j
      _ = ∑ m : ι, ∑ j : ι, |A i m| * |(A ^ k) m j| := Finset.sum_comm
      _ = ∑ m : ι, |A i m| * ∑ j : ι, |(A ^ k) m j| := by
            refine Finset.sum_congr rfl fun m _ => (Finset.mul_sum _ _ _).symm
      _ ≤ ∑ m : ι, |A i m| * v ^ k :=
            Finset.sum_le_sum fun m _ => mul_le_mul_of_nonneg_left (ih m) (abs_nonneg _)
      _ = (∑ m : ι, |A i m|) * v ^ k := (Finset.sum_mul _ _ _).symm
      _ ≤ v * v ^ k := mul_le_mul_of_nonneg_right (hv i) (pow_nonneg hv0 k)
      _ = v ^ (k + 1) := by rw [pow_succ']

/-- Continuous linear entry-evaluation functional `M ↦ M i j` with norm `≤ 1` in the
`Matrix.Norms.Operator` (`ℓ_∞` operator-norm) topology. -/
private def matEntryCLM {ι : Type*} [Fintype ι] [DecidableEq ι] (i j : ι) :
    Matrix ι ι ℝ →L[ℝ] ℝ :=
  LinearMap.mkContinuous
    { toFun := fun M => M i j
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl }
    1
    (fun M => by
      simp only [LinearMap.coe_mk, AddHom.coe_mk, one_mul]
      have h1 : ‖M i j‖ ≤ ∑ m : ι, ‖M i m‖ :=
        Finset.single_le_sum (f := fun m => ‖M i m‖) (fun m _ => norm_nonneg _) (Finset.mem_univ j)
      have h2 : ∑ m : ι, ‖M i m‖ ≤ ‖M‖ := by
        rw [Matrix.linfty_opNorm_def]
        have hsup : (∑ m : ι, ‖M i m‖₊) ≤ Finset.univ.sup fun r : ι => ∑ m : ι, ‖M r m‖₊ :=
          Finset.le_sup (f := fun r : ι => ∑ m : ι, ‖M r m‖₊) (Finset.mem_univ i)
        simpa [NNReal.coe_sum] using NNReal.coe_le_coe.mpr hsup
      exact h1.trans h2)

set_option backward.isDefEq.respectTransparency false in
/-- Exact entrywise power-series expansion of `NormedSpace.exp (t • A)` on `Matrix ι ι ℝ`. -/
lemma matExp_entry_eq_tsum {ι : Type*} [Fintype ι] [DecidableEq ι]
    (A : Matrix ι ι ℝ) (t : ℝ) (i j : ι) :
    (NormedSpace.exp (t • A)) i j = ∑' k : ℕ, (t ^ k / (k.factorial : ℝ)) * (A ^ k) i j := by
  have hsum : HasSum (fun k : ℕ => (NormedSpace.expSeries ℝ (Matrix ι ι ℝ) k) fun _ => t • A)
      (NormedSpace.exp (t • A)) := by
    have hs := (NormedSpace.expSeries_summable (𝕂 := ℝ) (t • A)).hasSum
    have hexp : (∑' k : ℕ, (NormedSpace.expSeries ℝ (Matrix ι ι ℝ) k) fun _ => t • A) =
        NormedSpace.exp (t • A) := by
      rw [congrFun (NormedSpace.exp_eq_tsum ℝ (𝔸 := Matrix ι ι ℝ)) (t • A)]
      congr 1
      funext k
      exact NormedSpace.expSeries_apply_eq (𝕂 := ℝ) (t • A) k
    rwa [hexp] at hs
  have hev := hsum.map (matEntryCLM i j).toLinearMap.toAddMonoidHom (matEntryCLM i j).continuous
  have hterm : (fun k : ℕ => (matEntryCLM i j) ((NormedSpace.expSeries ℝ (Matrix ι ι ℝ) k) fun _ => t • A)) =
      fun k : ℕ => (t ^ k / (k.factorial : ℝ)) * (A ^ k) i j := by
    funext k
    rw [NormedSpace.expSeries_apply_eq (𝕂 := ℝ) (t • A) k]
    change (((k.factorial : ℝ)⁻¹ • (t • A) ^ k) i j) = (t ^ k / (k.factorial : ℝ)) * (A ^ k) i j
    simp only [smul_pow, Matrix.smul_apply, smul_eq_mul]
    ring
  change HasSum (fun k : ℕ => (matEntryCLM i j) ((NormedSpace.expSeries ℝ (Matrix ι ι ℝ) k) fun _ => t • A))
    ((NormedSpace.exp (t • A)) i j) at hev
  rw [hterm] at hev
  exact hev.tsum_eq.symm

set_option backward.isDefEq.respectTransparency false in
/-- Exact continuous-time matrix-exponential ODE solution: `x(t) = exp(t A) *ᵥ x₀` satisfies
`x(0) = x₀` and `HasDerivAt (fun u => (exp(u A) *ᵥ x₀) i) ((A *ᵥ x(t)) i) t` for all `t : ℝ`. -/
theorem matExp_mulVec_hasDerivAt {ι : Type*} [Fintype ι] [DecidableEq ι]
    (A : Matrix ι ι ℝ) (x₀ : ι → ℝ) :
    (NormedSpace.exp ((0 : ℝ) • A) *ᵥ x₀ = x₀) ∧
    (∀ (t : ℝ) (i : ι),
      HasDerivAt (fun u : ℝ => (NormedSpace.exp (u • A) *ᵥ x₀) i)
        ((A *ᵥ (NormedSpace.exp (t • A) *ᵥ x₀)) i) t) := by
  refine ⟨by simp [NormedSpace.exp_zero], fun t i => ?_⟩
  have hcomm : A * NormedSpace.exp (t • A) = NormedSpace.exp (t • A) * A :=
    ((Commute.refl A).smul_right t).exp_right
  have hent : ∀ j : ι, HasDerivAt (fun u : ℝ => (NormedSpace.exp (u • A)) i j)
      ((A * NormedSpace.exp (t • A)) i j) t := by
    intro j
    have hd := (matEntryCLM i j).hasFDerivAt.comp_hasDerivAt t (hasDerivAt_exp_smul_const A t)
    exact hd.congr_deriv (by
      change (NormedSpace.exp (t • A) * A) i j = (A * NormedSpace.exp (t • A)) i j
      rw [← hcomm])
  have hsum := HasDerivAt.sum (u := (Finset.univ : Finset ι)) fun j _ =>
    (hent j).mul_const (x₀ j)
  convert hsum using 1
  · ext u; simp [Matrix.mulVec, dotProduct]
  · simpa [Matrix.mulVec, dotProduct] using
      congrFun (Matrix.mulVec_mulVec x₀ A (NormedSpace.exp (t • A))) i

/-- **Universal System-Size-Independent Continuous-Time Lieb–Robinson Light-Cone Bound:**
For ANY finite lattice `ι`, ANY graph quasipseudometric `dist : ι → ι → ℕ` (`dist i i = 0`, triangle
inequality), ANY local real generator `A : Matrix ι ι ℝ` (`1 < dist i j → A i j = 0`) with uniform
`ℓ_∞` row-sum bound `∀ i, ∑ j, |A i j| ≤ v` (`0 ≤ v`), ANY `t ≥ 0`, ANY `μ > 0`, and ANY
distance threshold `d : ℕ`:
1. **Total tail propagator bound (independent of `Fintype.card ι`!):**
   `∑ j ∈ univ.filter (fun j => d ≤ dist i j), |(exp(t • A)) i j| ≤ exp(v t e^μ - μ d)`;
2. **Canonical `μ = 1` Lieb–Robinson velocity `v_LR = e * v`:**
   `∑ j ∈ univ.filter (fun j => d ≤ dist i j), |(exp(t • A)) i j| ≤ exp(e * v * t - d)`;
3. **Two-Trajectory Causal Isolation:** If `x₀, y₀` agree everywhere within distance `< d` of site
   `i` and `|x₀ j - y₀ j| ≤ M` everywhere (`0 ≤ M`), then for all `t ≥ 0`:
   `|(exp(t • A) *ᵥ x₀) i - (exp(t • A) *ᵥ y₀) i| ≤ M * exp(e * v * t - d)`! -/
theorem continuous_time_lieb_robinson_bound {ι : Type*} [Fintype ι] [DecidableEq ι]
    (dist : ι → ι → ℕ) (hdist_self : ∀ i, dist i i = 0)
    (hdist_tri : ∀ i m j, dist i j ≤ dist i m + dist m j)
    (A : Matrix ι ι ℝ) (v : ℝ) (hv0 : 0 ≤ v)
    (hlocal : ∀ i m, 1 < dist i m → A i m = 0)
    (hv : ∀ i : ι, ∑ j : ι, |A i j| ≤ v) :
    (∀ (i : ι) (d : ℕ) (t μ : ℝ), 0 ≤ t → 0 < μ →
      (∑ j ∈ Finset.univ.filter (fun j => d ≤ dist i j), |(NormedSpace.exp (t • A)) i j|) ≤
        Real.exp (v * t * Real.exp μ - μ * (d : ℝ))) ∧
    (∀ (i : ι) (d : ℕ) (t : ℝ), 0 ≤ t →
      (∑ j ∈ Finset.univ.filter (fun j => d ≤ dist i j), |(NormedSpace.exp (t • A)) i j|) ≤
        Real.exp (Real.exp 1 * v * t - (d : ℝ))) ∧
    (∀ (i : ι) (d : ℕ) (t M : ℝ) (x₀ y₀ : ι → ℝ), 0 ≤ t → 0 ≤ M →
      (∀ j : ι, dist i j < d → x₀ j = y₀ j) →
      (∀ j : ι, |x₀ j - y₀ j| ≤ M) →
      |(NormedSpace.exp (t • A) *ᵥ x₀) i - (NormedSpace.exp (t • A) *ᵥ y₀) i| ≤
        M * Real.exp (Real.exp 1 * v * t - (d : ℝ))) := by
  have hzero := matrix_pow_zero_of_lt_dist dist hdist_self hdist_tri A hlocal
  have hrow := matrix_pow_row_sum_le A v hv0 hv
  have hmain : ∀ (i : ι) (d : ℕ) (t μ : ℝ), 0 ≤ t → 0 < μ →
      (∑ j ∈ Finset.univ.filter (fun j => d ≤ dist i j), |(NormedSpace.exp (t • A)) i j|) ≤
        Real.exp (v * t * Real.exp μ - μ * (d : ℝ)) := by
    intro i d t μ ht hμ
    let S : Finset ι := Finset.univ.filter (fun j => d ≤ dist i j)
    have hpow_le : ∀ (k : ℕ) (j : ι), |(A ^ k) i j| ≤ v ^ k := fun k j =>
      le_trans (Finset.single_le_sum (f := fun m => |(A ^ k) i m|) (fun m _ => abs_nonneg _)
        (Finset.mem_univ j)) (hrow k i)
    have hsumm_term : ∀ j : ι, Summable (fun k : ℕ =>
        if d ≤ k then (t ^ k / (k.factorial : ℝ)) * |(A ^ k) i j| else 0) := by
      intro j
      refine Summable.of_nonneg_of_le (fun k => by split_ifs <;> positivity) (fun k => ?_)
        (Real.summable_pow_div_factorial (v * t))
      split_ifs
      · calc (t ^ k / (k.factorial : ℝ)) * |(A ^ k) i j|
            ≤ (t ^ k / (k.factorial : ℝ)) * v ^ k :=
              mul_le_mul_of_nonneg_left (hpow_le k j) (by positivity)
          _ = (v * t) ^ k / (k.factorial : ℝ) := by rw [mul_pow]; ring
      · positivity
    have hent_le : ∀ j ∈ S, |(NormedSpace.exp (t • A)) i j| ≤
        ∑' k : ℕ, if d ≤ k then (t ^ k / (k.factorial : ℝ)) * |(A ^ k) i j| else 0 := by
      intro j hj
      have hdist_ge : d ≤ dist i j := (Finset.mem_filter.mp hj).2
      rw [matExp_entry_eq_tsum]
      have hfn_eq : (fun k : ℕ => (t ^ k / (k.factorial : ℝ)) * (A ^ k) i j) =
          fun k : ℕ => if d ≤ k then (t ^ k / (k.factorial : ℝ)) * (A ^ k) i j else 0 := by
        ext k
        by_cases hk : d ≤ k
        · simp [hk]
        · have hlt : k < dist i j := lt_of_lt_of_le (Nat.lt_of_not_le hk) hdist_ge
          simp [hk, hzero k i j hlt]
      rw [hfn_eq]
      have hnorm_eq : ∀ k : ℕ, ‖if d ≤ k then (t ^ k / (k.factorial : ℝ)) * (A ^ k) i j else 0‖ =
          if d ≤ k then (t ^ k / (k.factorial : ℝ)) * |(A ^ k) i j| else 0 := by
        intro k
        split_ifs
        · rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg (by positivity)]
        · simp
      have hsumm_norm : Summable (fun k : ℕ =>
          ‖if d ≤ k then (t ^ k / (k.factorial : ℝ)) * (A ^ k) i j else 0‖) := by
        simpa [hnorm_eq] using hsumm_term j
      have htri := norm_tsum_le_tsum_norm hsumm_norm
      simpa [Real.norm_eq_abs, hnorm_eq] using htri
    have hsum_le : (∑ j ∈ S, |(NormedSpace.exp (t • A)) i j|) ≤
        ∑' k : ℕ, ∑ j ∈ S, if d ≤ k then (t ^ k / (k.factorial : ℝ)) * |(A ^ k) i j| else 0 := by
      calc ∑ j ∈ S, |(NormedSpace.exp (t • A)) i j|
          ≤ ∑ j ∈ S, ∑' k : ℕ, if d ≤ k then (t ^ k / (k.factorial : ℝ)) * |(A ^ k) i j| else 0 :=
              Finset.sum_le_sum hent_le
        _ = ∑' k : ℕ, ∑ j ∈ S, if d ≤ k then (t ^ k / (k.factorial : ℝ)) * |(A ^ k) i j| else 0 :=
              (Summable.tsum_finsetSum (fun j _ => hsumm_term j)).symm
    have hsumm_inner : Summable (fun k : ℕ =>
        ∑ j ∈ S, if d ≤ k then (t ^ k / (k.factorial : ℝ)) * |(A ^ k) i j| else 0) :=
      summable_sum fun j _ => hsumm_term j
    have hsumm_exp : Summable (fun k : ℕ =>
        Real.exp (-(μ * (d : ℝ))) * ((v * t * Real.exp μ) ^ k / (k.factorial : ℝ))) :=
      (Real.summable_pow_div_factorial (v * t * Real.exp μ)).mul_left _
    have hterm_le : ∀ k : ℕ,
        (∑ j ∈ S, if d ≤ k then (t ^ k / (k.factorial : ℝ)) * |(A ^ k) i j| else 0) ≤
          Real.exp (-(μ * (d : ℝ))) * ((v * t * Real.exp μ) ^ k / (k.factorial : ℝ)) := by
      intro k
      by_cases hk : d ≤ k
      · simp only [hk, ↓reduceIte, ← Finset.mul_sum]
        have hS_le : (∑ j ∈ S, |(A ^ k) i j|) ≤ v ^ k :=
          le_trans (Finset.sum_le_univ_sum_of_nonneg fun j => abs_nonneg _) (hrow k i)
        have h1 : (t ^ k / (k.factorial : ℝ)) * ∑ j ∈ S, |(A ^ k) i j| ≤
            (v * t) ^ k / (k.factorial : ℝ) := by
          calc (t ^ k / (k.factorial : ℝ)) * ∑ j ∈ S, |(A ^ k) i j|
              ≤ (t ^ k / (k.factorial : ℝ)) * v ^ k :=
                mul_le_mul_of_nonneg_left hS_le (by positivity)
            _ = (v * t) ^ k / (k.factorial : ℝ) := by rw [mul_pow]; ring
        have hkd : (0 : ℝ) ≤ μ * ((k : ℝ) - (d : ℝ)) := by
          have hk' : (d : ℝ) ≤ (k : ℝ) := Nat.cast_le.mpr hk
          nlinarith
        have hexp_ge1 : (1 : ℝ) ≤ Real.exp (-(μ * (d : ℝ))) * (Real.exp μ) ^ k := by
          rw [← Real.exp_nat_mul, ← Real.exp_add]
          have harg : 0 ≤ -(μ * (d : ℝ)) + (k : ℝ) * μ := by linarith
          simpa using Real.exp_le_exp.mpr harg
        calc (t ^ k / (k.factorial : ℝ)) * ∑ j ∈ S, |(A ^ k) i j|
            ≤ (v * t) ^ k / (k.factorial : ℝ) := h1
          _ = 1 * ((v * t) ^ k / (k.factorial : ℝ)) := (one_mul _).symm
          _ ≤ (Real.exp (-(μ * (d : ℝ))) * (Real.exp μ) ^ k) * ((v * t) ^ k / (k.factorial : ℝ)) :=
              mul_le_mul_of_nonneg_right hexp_ge1 (by positivity)
          _ = Real.exp (-(μ * (d : ℝ))) * ((v * t * Real.exp μ) ^ k / (k.factorial : ℝ)) := by
              rw [mul_pow]; ring
      · simp only [hk, ↓reduceIte, Finset.sum_const_zero]
        positivity
    have htsum_le := Summable.tsum_le_tsum hterm_le hsumm_inner hsumm_exp
    have hexp_sum : (∑' k : ℕ, (v * t * Real.exp μ) ^ k / (k.factorial : ℝ)) =
        Real.exp (v * t * Real.exp μ) := by
      rw [Real.exp_eq_exp_ℝ, NormedSpace.exp_eq_tsum_div]
    calc (∑ j ∈ S, |(NormedSpace.exp (t • A)) i j|)
        ≤ ∑' k : ℕ, Real.exp (-(μ * (d : ℝ))) * ((v * t * Real.exp μ) ^ k / (k.factorial : ℝ)) :=
            le_trans hsum_le htsum_le
      _ = Real.exp (-(μ * (d : ℝ))) * ∑' k : ℕ, (v * t * Real.exp μ) ^ k / (k.factorial : ℝ) :=
            tsum_mul_left
      _ = Real.exp (-(μ * (d : ℝ))) * Real.exp (v * t * Real.exp μ) := by rw [hexp_sum]
      _ = Real.exp (v * t * Real.exp μ - μ * (d : ℝ)) := by
            rw [← Real.exp_add]; congr 1; ring
  have hcanon : ∀ (i : ι) (d : ℕ) (t : ℝ), 0 ≤ t →
      (∑ j ∈ Finset.univ.filter (fun j => d ≤ dist i j), |(NormedSpace.exp (t • A)) i j|) ≤
        Real.exp (Real.exp 1 * v * t - (d : ℝ)) := by
    intro i d t ht
    simpa [mul_comm, mul_left_comm, mul_assoc] using hmain i d t 1 ht (by norm_num)
  have hiso : ∀ (i : ι) (d : ℕ) (t M : ℝ) (x₀ y₀ : ι → ℝ), 0 ≤ t → 0 ≤ M →
      (∀ j : ι, dist i j < d → x₀ j = y₀ j) →
      (∀ j : ι, |x₀ j - y₀ j| ≤ M) →
      |(NormedSpace.exp (t • A) *ᵥ x₀) i - (NormedSpace.exp (t • A) *ᵥ y₀) i| ≤
        M * Real.exp (Real.exp 1 * v * t - (d : ℝ)) := by
    intro i d t M x₀ y₀ ht hM hagree hbd
    let S : Finset ι := Finset.univ.filter (fun j => d ≤ dist i j)
    have hdiff : (NormedSpace.exp (t • A) *ᵥ x₀) i - (NormedSpace.exp (t • A) *ᵥ y₀) i =
        ∑ j ∈ S, (NormedSpace.exp (t • A)) i j * (x₀ j - y₀ j) := by
      simp only [Matrix.mulVec, dotProduct, ← Finset.sum_sub_distrib, ← mul_sub]
      rw [← Finset.sum_subset (Finset.subset_univ S)]
      intro j _ hj
      have hlt : dist i j < d := by
        have hnot : ¬ d ≤ dist i j := fun hge => hj (Finset.mem_filter.mpr ⟨Finset.mem_univ j, hge⟩)
        omega
      rw [hagree j hlt, sub_self, mul_zero]
    rw [hdiff]
    calc |∑ j ∈ S, (NormedSpace.exp (t • A)) i j * (x₀ j - y₀ j)|
        ≤ ∑ j ∈ S, |(NormedSpace.exp (t • A)) i j * (x₀ j - y₀ j)| := Finset.abs_sum_le_sum_abs _ _
      _ = ∑ j ∈ S, |(NormedSpace.exp (t • A)) i j| * |x₀ j - y₀ j| := by simp_rw [abs_mul]
      _ ≤ ∑ j ∈ S, |(NormedSpace.exp (t • A)) i j| * M :=
            Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hbd j) (abs_nonneg _)
      _ = M * ∑ j ∈ S, |(NormedSpace.exp (t • A)) i j| := by rw [← Finset.sum_mul, mul_comm]
      _ ≤ M * Real.exp (Real.exp 1 * v * t - (d : ℝ)) :=
            mul_le_mul_of_nonneg_left (hcanon i d t ht) hM
  exact ⟨hmain, hcanon, hiso⟩

/-- Lifted graph distance on phase space `ι ⊕ ι` (`(q, p̃)` copies of the spatial lattice `ι`). -/
def phaseDist {ι : Type*} (dist : ι → ι → ℕ) : ι ⊕ ι → ι ⊕ ι → ℕ
  | Sum.inl i, Sum.inl j => dist i j
  | Sum.inl i, Sum.inr j => dist i j
  | Sum.inr i, Sum.inl j => dist i j
  | Sum.inr i, Sum.inr j => dist i j

/-- Rescaled phase-space generator `oscPhaseGen ω_max M` for the exact second-order coupled
harmonic oscillator lattice `q''(t) = -M q(t)`:
`q' = ω_max p̃`, `p̃' = -(1 / ω_max) M q`, giving balanced `ℓ_∞` row-sum `≤ ω_max ∝ √(K / I)`! -/
def oscPhaseGen {ι : Type*} [DecidableEq ι] (ω_max : ℝ) (M : Matrix ι ι ℝ) :
    Matrix (ι ⊕ ι) (ι ⊕ ι) ℝ :=
  Matrix.of fun a b =>
    match a, b with
    | Sum.inl i, Sum.inr j => if i = j then ω_max else 0
    | Sum.inr i, Sum.inl j => -(1 / ω_max) * M i j
    | _, _ => 0

/-- **Exact Second-Order Coupled Harmonic Lattice (`q''(t) = -M q(t)`) Lieb–Robinson Theorem:**
With `q(t) i := (exp(t • oscPhaseGen ω_max M) *ᵥ z₀) (inl i)` and
`p̃(t) i := (exp(t • oscPhaseGen ω_max M) *ᵥ z₀) (inr i)` (`0 < ω_max`, `∀ i, ∑ j, |M i j| ≤ ω_max²`):
1. Exact initial condition `exp(0 • A) *ᵥ z₀ = z₀` and exact second-order coupled-oscillator ODE:
   `q'(t) = ω_max * p̃(t)` AND `(ω_max * p̃)'(t) = -(M *ᵥ q(t))` (i.e. `q''(t) = -M q(t)`)!
2. System-size-independent Lieb–Robinson position-isolation light-cone bound with wave speed
   `v_LR = e * ω_max` (`ω_max ∝ √K` at unit inertia `I = 1`, or `√(K / I)` once inertia is absorbed
   into `M`): if two initial phase-space states `z₀, w₀` agree on the `d`-ball around site `i` and
   differ by at most `M₀ ≥ 0` outside, then for all `t ≥ 0`:
   `|q_i(t) - q̃_i(t)| ≤ M₀ * exp(e * ω_max * t - d)`! -/
theorem harmonic_lattice_second_order_lieb_robinson {ι : Type*} [Fintype ι] [DecidableEq ι]
    (dist : ι → ι → ℕ) (hdist_self : ∀ i, dist i i = 0)
    (hdist_tri : ∀ i m j, dist i j ≤ dist i m + dist m j)
    (M : Matrix ι ι ℝ) (ω_max : ℝ) (hω : 0 < ω_max)
    (hlocal : ∀ i m, 1 < dist i m → M i m = 0)
    (hM : ∀ i : ι, ∑ j : ι, |M i j| ≤ ω_max ^ 2) :
    let A := oscPhaseGen ω_max M
    (∀ (z₀ : ι ⊕ ι → ℝ),
      NormedSpace.exp ((0 : ℝ) • A) *ᵥ z₀ = z₀ ∧
      ∀ (t : ℝ) (i : ι),
        HasDerivAt (fun u : ℝ => (NormedSpace.exp (u • A) *ᵥ z₀) (Sum.inl i))
          (ω_max * (NormedSpace.exp (t • A) *ᵥ z₀) (Sum.inr i)) t ∧
        HasDerivAt (fun u : ℝ => ω_max * (NormedSpace.exp (u • A) *ᵥ z₀) (Sum.inr i))
          (-((M *ᵥ (fun j => (NormedSpace.exp (t • A) *ᵥ z₀) (Sum.inl j))) i)) t) ∧
    (∀ (i : ι) (d : ℕ) (t M₀ : ℝ) (z₀ w₀ : ι ⊕ ι → ℝ), 0 ≤ t → 0 ≤ M₀ →
      (∀ j : ι, dist i j < d → z₀ (Sum.inl j) = w₀ (Sum.inl j) ∧ z₀ (Sum.inr j) = w₀ (Sum.inr j)) →
      (∀ a : ι ⊕ ι, |z₀ a - w₀ a| ≤ M₀) →
      |(NormedSpace.exp (t • A) *ᵥ z₀) (Sum.inl i) - (NormedSpace.exp (t • A) *ᵥ w₀) (Sum.inl i)| ≤
        M₀ * Real.exp (Real.exp 1 * ω_max * t - (d : ℝ))) := by
  dsimp only
  let A := oscPhaseGen ω_max M
  have hωne : ω_max ≠ 0 := ne_of_gt hω
  have hode : ∀ (z₀ : ι ⊕ ι → ℝ),
      NormedSpace.exp ((0 : ℝ) • A) *ᵥ z₀ = z₀ ∧
      ∀ (t : ℝ) (i : ι),
        HasDerivAt (fun u : ℝ => (NormedSpace.exp (u • A) *ᵥ z₀) (Sum.inl i))
          (ω_max * (NormedSpace.exp (t • A) *ᵥ z₀) (Sum.inr i)) t ∧
        HasDerivAt (fun u : ℝ => ω_max * (NormedSpace.exp (u • A) *ᵥ z₀) (Sum.inr i))
          (-((M *ᵥ (fun j => (NormedSpace.exp (t • A) *ᵥ z₀) (Sum.inl j))) i)) t := by
    intro z₀
    refine ⟨(matExp_mulVec_hasDerivAt A z₀).1, fun t i => ?_⟩
    have hd_all := (matExp_mulVec_hasDerivAt A z₀).2 t
    refine ⟨?_, ?_⟩
    · have h1 := hd_all (Sum.inl i)
      convert h1 using 1
      simp [A, oscPhaseGen, Matrix.mulVec, dotProduct, Fintype.sum_sum_type]
    · have h2 := (hd_all (Sum.inr i)).const_mul ω_max
      convert h2 using 1
      simp only [A, oscPhaseGen, Matrix.mulVec, dotProduct, Fintype.sum_sum_type, Matrix.of_apply,
        zero_mul, Finset.sum_const_zero, add_zero, Finset.mul_sum]
      rw [← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl fun j _ => ?_
      field_simp [hωne]
  have hpd_self : ∀ a : ι ⊕ ι, phaseDist dist a a = 0 := by
    intro a; cases a <;> exact hdist_self _
  have hpd_tri : ∀ a b c : ι ⊕ ι, phaseDist dist a c ≤ phaseDist dist a b + phaseDist dist b c := by
    intro a b c; cases a <;> cases b <;> cases c <;> exact hdist_tri _ _ _
  have hA_loc : ∀ a b : ι ⊕ ι, 1 < phaseDist dist a b → A a b = 0 := by
    intro a b hlt
    cases a with
    | inl i =>
      cases b with
      | inl j => rfl
      | inr j =>
        have hne : i ≠ j := by
          intro heq; subst heq
          have : dist i i = 0 := hdist_self i
          simp [phaseDist] at hlt; omega
        simp [A, oscPhaseGen, hne]
    | inr i =>
      cases b with
      | inl j =>
        simp only [phaseDist] at hlt
        simp [A, oscPhaseGen, hlocal i j hlt]
      | inr j => rfl
  have hA_row : ∀ a : ι ⊕ ι, ∑ b : ι ⊕ ι, |A a b| ≤ ω_max := by
    intro a
    cases a with
    | inl i =>
      simp [A, oscPhaseGen, Fintype.sum_sum_type, apply_ite abs, abs_of_pos hω]
    | inr i =>
      simp only [A, oscPhaseGen, Fintype.sum_sum_type, Matrix.of_apply, abs_zero,
        Finset.sum_const_zero, add_zero, abs_mul, abs_neg, abs_div, abs_one, abs_of_pos hω]
      rw [← Finset.mul_sum]
      calc 1 / ω_max * ∑ j : ι, |M i j|
          ≤ 1 / ω_max * ω_max ^ 2 := mul_le_mul_of_nonneg_left (hM i) (by positivity)
        _ = ω_max := by field_simp [hωne]
  have hlr := (continuous_time_lieb_robinson_bound (phaseDist dist) hpd_self hpd_tri
    A ω_max hω.le hA_loc hA_row).2.2
  refine ⟨hode, fun i d t M₀ z₀ w₀ ht hM₀ hagree hbd => ?_⟩
  refine hlr (Sum.inl i) d t M₀ z₀ w₀ ht hM₀ ?_ hbd
  intro b hlt
  cases b with
  | inl j => exact (hagree j hlt).1
  | inr j => exact (hagree j hlt).2

/-- Concrete 4-site 1D nearest-neighbor coupled-oscillator chain witness (`Fin 4`, unit inertia
`I = 1`, spring `K > 0`, `ω_max = 2 √K`, distance `3` between ends `0` and `3`). -/
def chain4Dist (i j : Fin 4) : ℕ := Int.natAbs ((i : ℤ) - (j : ℤ))

def chain4Lap (K : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![K,  -K,  0,   0;
    -K, 2*K, -K,   0;
     0,  -K, 2*K, -K;
     0,   0, -K,   K]

/-- Concrete unit impulse at site `3` (`Sum.inl 3 ↦ 1`, all other phase-space entries `0`). -/
def chain4Impulse3 : Fin 4 ⊕ Fin 4 → ℝ :=
  fun a => if a = Sum.inl 3 then 1 else 0

lemma chain4_oscillator_lieb_robinson_witness (K : ℝ) (hK : 0 < K) :
    let ω_max := 2 * Real.sqrt K
    let A := oscPhaseGen ω_max (chain4Lap K)
    chain4Dist 0 3 = 3 ∧
    chain4Lap K 0 1 = -K ∧ chain4Lap K 0 1 ≠ 0 ∧
    (∀ (z₀ : Fin 4 ⊕ Fin 4 → ℝ),
      NormedSpace.exp ((0 : ℝ) • A) *ᵥ z₀ = z₀ ∧
      ∀ (t : ℝ) (i : Fin 4),
        HasDerivAt (fun u : ℝ => (NormedSpace.exp (u • A) *ᵥ z₀) (Sum.inl i))
          (ω_max * (NormedSpace.exp (t • A) *ᵥ z₀) (Sum.inr i)) t ∧
        HasDerivAt (fun u : ℝ => ω_max * (NormedSpace.exp (u • A) *ᵥ z₀) (Sum.inr i))
          (-((chain4Lap K *ᵥ (fun j => (NormedSpace.exp (t • A) *ᵥ z₀) (Sum.inl j))) i)) t) ∧
    (∀ (t M₀ : ℝ) (z₀ w₀ : Fin 4 ⊕ Fin 4 → ℝ), 0 ≤ t → 0 ≤ M₀ →
      (∀ j : Fin 4, chain4Dist 0 j < 3 →
        z₀ (Sum.inl j) = w₀ (Sum.inl j) ∧ z₀ (Sum.inr j) = w₀ (Sum.inr j)) →
      (∀ a : Fin 4 ⊕ Fin 4, |z₀ a - w₀ a| ≤ M₀) →
      |(NormedSpace.exp (t • A) *ᵥ z₀) (Sum.inl 0) - (NormedSpace.exp (t • A) *ᵥ w₀) (Sum.inl 0)| ≤
        M₀ * Real.exp (Real.exp 1 * ω_max * t - 3)) ∧
    (chain4Impulse3 (Sum.inl 3) = 1 ∧ chain4Impulse3 (Sum.inl 3) ≠ (0 : Fin 4 ⊕ Fin 4 → ℝ) (Sum.inl 3) ∧
      ∀ t : ℝ, 0 ≤ t →
        |(NormedSpace.exp (t • A) *ᵥ chain4Impulse3) (Sum.inl 0)| ≤
          Real.exp (Real.exp 1 * ω_max * t - 3)) := by
  dsimp only
  have hω : 0 < 2 * Real.sqrt K := by positivity
  have hsq : (2 * Real.sqrt K) ^ 2 = 4 * K := by
    rw [mul_pow, Real.sq_sqrt hK.le]; ring
  have hself : ∀ i : Fin 4, chain4Dist i i = 0 := fun i => by fin_cases i <;> decide
  have htri : ∀ i m j : Fin 4, chain4Dist i j ≤ chain4Dist i m + chain4Dist m j := by
    intro i m j; fin_cases i <;> fin_cases m <;> fin_cases j <;> decide
  have hloc : ∀ i m : Fin 4, 1 < chain4Dist i m → chain4Lap K i m = 0 := by
    intro i m hlt
    fin_cases i <;> fin_cases m <;>
      first | (exfalso; revert hlt; decide) | simp [chain4Lap]
  have hrow : ∀ i : Fin 4, ∑ j : Fin 4, |chain4Lap K i j| ≤ (2 * Real.sqrt K) ^ 2 := by
    rw [hsq]
    intro i
    fin_cases i <;>
      simp [chain4Lap, Fin.sum_univ_four, abs_of_pos hK, abs_mul] <;> linarith
  have hfull := harmonic_lattice_second_order_lieb_robinson chain4Dist hself htri
    (chain4Lap K) (2 * Real.sqrt K) hω hloc hrow
  have hlap01 : chain4Lap K 0 1 = -K := by simp [chain4Lap]
  have hlap01_ne : chain4Lap K 0 1 ≠ 0 := by rw [hlap01]; linarith
  have hiso : ∀ (t M₀ : ℝ) (z₀ w₀ : Fin 4 ⊕ Fin 4 → ℝ), 0 ≤ t → 0 ≤ M₀ →
      (∀ j : Fin 4, chain4Dist 0 j < 3 →
        z₀ (Sum.inl j) = w₀ (Sum.inl j) ∧ z₀ (Sum.inr j) = w₀ (Sum.inr j)) →
      (∀ a : Fin 4 ⊕ Fin 4, |z₀ a - w₀ a| ≤ M₀) →
      |(NormedSpace.exp (t • oscPhaseGen (2 * Real.sqrt K) (chain4Lap K)) *ᵥ z₀) (Sum.inl 0) -
       (NormedSpace.exp (t • oscPhaseGen (2 * Real.sqrt K) (chain4Lap K)) *ᵥ w₀) (Sum.inl 0)| ≤
        M₀ * Real.exp (Real.exp 1 * (2 * Real.sqrt K) * t - 3) := fun t M₀ z₀ w₀ ht hM₀ hagree hbd => by
    simpa using hfull.2 0 3 t M₀ z₀ w₀ ht hM₀ hagree hbd
  have himp_bd : ∀ t : ℝ, 0 ≤ t →
      |(NormedSpace.exp (t • oscPhaseGen (2 * Real.sqrt K) (chain4Lap K)) *ᵥ chain4Impulse3) (Sum.inl 0)| ≤
        Real.exp (Real.exp 1 * (2 * Real.sqrt K) * t - 3) := by
    intro t ht
    have h := hiso t 1 chain4Impulse3 0 ht zero_le_one
      (fun j hj => by
        fin_cases j
        · simp [chain4Impulse3]
        · simp [chain4Impulse3]
        · simp [chain4Impulse3]
        · exfalso; revert hj; decide)
      (fun a => by
        unfold chain4Impulse3
        by_cases ha : a = Sum.inl 3 <;> simp [ha])
    simpa [Matrix.mulVec_zero] using h
  refine ⟨by decide, hlap01, hlap01_ne, hfull.1, hiso,
    by simp [chain4Impulse3], by simp [chain4Impulse3], himp_bd⟩

/-- **Master Packaged Theorem 3 (Module 39 — Continuous-Time Coupled-Oscillator Lieb–Robinson
Causal Light-Cone Bounds):** -/
theorem coupled_oscillator_lieb_robinson_light_cone_bound :
    -- (3a) Universal first-order linear finite-range ODE + matrix-power locality & Lieb–Robinson bounds
    ((∀ (ι : Type) [Fintype ι] [DecidableEq ι] (A : Matrix ι ι ℝ) (x₀ : ι → ℝ),
        (NormedSpace.exp ((0 : ℝ) • A) *ᵥ x₀ = x₀) ∧
        (∀ (t : ℝ) (i : ι),
          HasDerivAt (fun u : ℝ => (NormedSpace.exp (u • A) *ᵥ x₀) i)
            ((A *ᵥ (NormedSpace.exp (t • A) *ᵥ x₀)) i) t)) ∧
     (∀ (ι : Type) [Fintype ι] [DecidableEq ι]
        (dist : ι → ι → ℕ), (∀ i, dist i i = 0) → (∀ i m j, dist i j ≤ dist i m + dist m j) →
        ∀ (A : Matrix ι ι ℝ) (v : ℝ), 0 ≤ v →
          (∀ i m, 1 < dist i m → A i m = 0) → (∀ i : ι, ∑ j : ι, |A i j| ≤ v) →
          (∀ (k : ℕ) (i j : ι), k < dist i j → (A ^ k) i j = 0) ∧
          (∀ (k : ℕ) (i : ι), ∑ j : ι, |(A ^ k) i j| ≤ v ^ k) ∧
          (∀ (i : ι) (d : ℕ) (t μ : ℝ), 0 ≤ t → 0 < μ →
            (∑ j ∈ Finset.univ.filter (fun j => d ≤ dist i j), |(NormedSpace.exp (t • A)) i j|) ≤
              Real.exp (v * t * Real.exp μ - μ * (d : ℝ))) ∧
          (∀ (i : ι) (d : ℕ) (t : ℝ), 0 ≤ t →
            (∑ j ∈ Finset.univ.filter (fun j => d ≤ dist i j), |(NormedSpace.exp (t • A)) i j|) ≤
              Real.exp (Real.exp 1 * v * t - (d : ℝ))) ∧
          (∀ (i : ι) (d : ℕ) (t M : ℝ) (x₀ y₀ : ι → ℝ), 0 ≤ t → 0 ≤ M →
            (∀ j : ι, dist i j < d → x₀ j = y₀ j) →
            (∀ j : ι, |x₀ j - y₀ j| ≤ M) →
            |(NormedSpace.exp (t • A) *ᵥ x₀) i - (NormedSpace.exp (t • A) *ᵥ y₀) i| ≤
              M * Real.exp (Real.exp 1 * v * t - (d : ℝ))))) ∧
    -- (3b) Exact second-order coupled harmonic lattice `q'' = -M q` + 4-site chain witness
    ((∀ (ι : Type) [Fintype ι] [DecidableEq ι]
        (dist : ι → ι → ℕ), (∀ i, dist i i = 0) → (∀ i m j, dist i j ≤ dist i m + dist m j) →
        ∀ (M : Matrix ι ι ℝ) (ω_max : ℝ), 0 < ω_max →
          (∀ i m, 1 < dist i m → M i m = 0) → (∀ i : ι, ∑ j : ι, |M i j| ≤ ω_max ^ 2) →
          let A := oscPhaseGen ω_max M
          (∀ (z₀ : ι ⊕ ι → ℝ),
            NormedSpace.exp ((0 : ℝ) • A) *ᵥ z₀ = z₀ ∧
            ∀ (t : ℝ) (i : ι),
              HasDerivAt (fun u : ℝ => (NormedSpace.exp (u • A) *ᵥ z₀) (Sum.inl i))
                (ω_max * (NormedSpace.exp (t • A) *ᵥ z₀) (Sum.inr i)) t ∧
              HasDerivAt (fun u : ℝ => ω_max * (NormedSpace.exp (u • A) *ᵥ z₀) (Sum.inr i))
                (-((M *ᵥ (fun j => (NormedSpace.exp (t • A) *ᵥ z₀) (Sum.inl j))) i)) t) ∧
          (∀ (i : ι) (d : ℕ) (t M₀ : ℝ) (z₀ w₀ : ι ⊕ ι → ℝ), 0 ≤ t → 0 ≤ M₀ →
            (∀ j : ι, dist i j < d →
              z₀ (Sum.inl j) = w₀ (Sum.inl j) ∧ z₀ (Sum.inr j) = w₀ (Sum.inr j)) →
            (∀ a : ι ⊕ ι, |z₀ a - w₀ a| ≤ M₀) →
            |(NormedSpace.exp (t • A) *ᵥ z₀) (Sum.inl i) - (NormedSpace.exp (t • A) *ᵥ w₀) (Sum.inl i)| ≤
              M₀ * Real.exp (Real.exp 1 * ω_max * t - (d : ℝ)))) ∧
     (∀ K : ℝ, 0 < K →
       let ω_max := 2 * Real.sqrt K
       let A := oscPhaseGen ω_max (chain4Lap K)
       chain4Dist 0 3 = 3 ∧
       chain4Lap K 0 1 = -K ∧ chain4Lap K 0 1 ≠ 0 ∧
       (∀ (z₀ : Fin 4 ⊕ Fin 4 → ℝ),
         NormedSpace.exp ((0 : ℝ) • A) *ᵥ z₀ = z₀ ∧
         ∀ (t : ℝ) (i : Fin 4),
           HasDerivAt (fun u : ℝ => (NormedSpace.exp (u • A) *ᵥ z₀) (Sum.inl i))
             (ω_max * (NormedSpace.exp (t • A) *ᵥ z₀) (Sum.inr i)) t ∧
           HasDerivAt (fun u : ℝ => ω_max * (NormedSpace.exp (u • A) *ᵥ z₀) (Sum.inr i))
             (-((chain4Lap K *ᵥ (fun j => (NormedSpace.exp (t • A) *ᵥ z₀) (Sum.inl j))) i)) t) ∧
       (∀ (t M₀ : ℝ) (z₀ w₀ : Fin 4 ⊕ Fin 4 → ℝ), 0 ≤ t → 0 ≤ M₀ →
         (∀ j : Fin 4, chain4Dist 0 j < 3 →
           z₀ (Sum.inl j) = w₀ (Sum.inl j) ∧ z₀ (Sum.inr j) = w₀ (Sum.inr j)) →
         (∀ a : Fin 4 ⊕ Fin 4, |z₀ a - w₀ a| ≤ M₀) →
         |(NormedSpace.exp (t • A) *ᵥ z₀) (Sum.inl 0) - (NormedSpace.exp (t • A) *ᵥ w₀) (Sum.inl 0)| ≤
           M₀ * Real.exp (Real.exp 1 * ω_max * t - 3)) ∧
       (chain4Impulse3 (Sum.inl 3) = 1 ∧ chain4Impulse3 (Sum.inl 3) ≠ (0 : Fin 4 ⊕ Fin 4 → ℝ) (Sum.inl 3) ∧
         ∀ t : ℝ, 0 ≤ t →
           |(NormedSpace.exp (t • A) *ᵥ chain4Impulse3) (Sum.inl 0)| ≤
             Real.exp (Real.exp 1 * ω_max * t - 3)))) :=
  ⟨⟨fun _ _ _ A x₀ => matExp_mulVec_hasDerivAt A x₀,
    fun _ _ _ d h0 htri A v hv0 hloc hv =>
      ⟨matrix_pow_zero_of_lt_dist d h0 htri A hloc,
       matrix_pow_row_sum_le A v hv0 hv,
       (continuous_time_lieb_robinson_bound d h0 htri A v hv0 hloc hv).1,
       (continuous_time_lieb_robinson_bound d h0 htri A v hv0 hloc hv).2.1,
       (continuous_time_lieb_robinson_bound d h0 htri A v hv0 hloc hv).2.2⟩⟩,
   ⟨fun _ _ _ d h0 htri M ω hω hloc hM =>
      harmonic_lattice_second_order_lieb_robinson d h0 htri M ω hω hloc hM,
    chain4_oscillator_lieb_robinson_witness⟩⟩

end ContinuousTimeLiebRobinson

/-! ## Registered Rung-2 NodeMeta Entries -/

section RegisteredNodes

def node_horizon_echo_transfer_unitarity_and_redshift_dos_trapping : NodeMeta :=
  { decl := ``horizon_echo_transfer_unitarity_and_redshift_dos_trapping,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: unitary 2-port photon-sphere barrier (r, t, r') with passive horizon reflectivity R_hor (‖R_hor‖ ≤ 1), cavity phase z (‖z‖ = 1), non-degenerate denominator 1 - r' R_hor z ≠ 0, exact Fabry–Pérot echo transfer function echoTransferFunc, and Module 34 horizonLightSpeed c₀ Φ = c₀ exp(2 Φ)",
      "SCOPE: exact geometric-series HasSum convergence of multi-bounce echoes, exact energy-flux unitarity ‖R_tot‖² + (1-‖R_hor‖²)‖t‖²/‖1-r'R_hor z‖² = 1, classical GR black-hole (R_hor=0) and elastic-mirror (‖R_hor‖=1) limits, per-bounce LIGO amplitude-to-energy absorption bounds (|R|≤0.136 ⇒ 1-R²≥0.981504; 0.118 ⇒ 0.986076), unitary 2-port witness (echoTransferFunc=-16/35, R_tot=1/7), and exact 3D DOS trapping (c₀/c_loc)³ = exp(-6Φ) with directly instantiated horizonLightSpeed/dosEnhancement3D witnesses (>168, >72000000); does NOT solve the radial Regge–Wheeler ODE or GWOSC matched-filter likelihood"
    ],
    title := "TORTOISE-CAVITY ECHO TRANSFER FUNCTION, EXACT ENERGY-FLUX UNITARITY & REDSHIFTED 3D DENSITY-OF-STATES TRAPPING: proves multi-bounce HasSum convergence, exact 2-port energy-flux unitarity ‖R_tot‖² + (1-‖R_hor‖²)‖t‖²/‖1-r'R_hor z‖² = 1, black-hole vs elastic-mirror limits, per-bounce LIGO amplitude-to-energy absorption bounds, and Module 34's 3D DOS trapping law (c₀/c_loc)³ = exp(-6Φ)",
    paper := "Foundation/Rung2_Matter_3D/HorizonEchoScatteringBoltzmannAndLiebRobinson.lean (Module 39, Part 1)" }

def node_boltzmann_hawking_reflectivity_kms_and_kerr_bounds : NodeMeta :=
  { decl := ``boltzmann_hawking_reflectivity_kms_and_kerr_bounds,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: Oshita–Wang–Afshordi Boltzmann reflectivity boltzmannReflectivity ω Ω_H T_H γ_B = exp(-|ω - 2 Ω_H|/(2 γ_B T_H)) specialized to the m = 2 quadrupolar GW mode (passive ≤ 1 everywhere) and Kerr horizon thermodynamics (kerrRadiusPlus, kerrOmegaH, kerrTempH) for M > 0, 0 ≤ a_* < 1 in natural units G = c = ħ = k_B = 1",
      "SCOPE: exact passive range (0, 1], unique corotation/superradiant-threshold peak at ω = 2 Ω_H (m = 2), corotation symmetry, detuning antitonicity, γ_B monotonicity, UV/flat/GR limits, KMS detailed-balance identity R_B² = exp(-(ω - 2 Ω_H)/T_H), exact Kerr horizon bounds M < r_+ ≤ 2M, Schwarzschild & third-law extremal (T_H → 0) limits, horizon Pythagorean law, exact Kerr Smarr formula κ_surf A_H/(4π) + 2 Ω_H J = M, and rational spin a_*=3/5 witness (r_+=9M/5, Ω_H=1/(6M), T_H=1/(9πM)); does NOT derive Hawking radiation from QFT Bogoliubov modes or model superradiant amplification |R| > 1"
    ],
    title := "BOLTZMANN / KMS HAWKING HORIZON REFLECTIVITY (m = 2) & EXACT KERR SMARR THERMODYNAMICS: proves exact passive bounds, symmetry, UV/flat/GR limits, and KMS detailed-balance factor for m = 2 Boltzmann horizon reflectivity, plus Kerr horizon thermodynamics, extremal third-law limit T_H → 0, and exact Kerr Smarr formula κ_surf A_H/(4π) + 2 Ω_H J = M",
    paper := "Foundation/Rung2_Matter_3D/HorizonEchoScatteringBoltzmannAndLiebRobinson.lean (Module 39, Part 2)" }

def node_coupled_oscillator_lieb_robinson_light_cone_bound : NodeMeta :=
  { decl := ``coupled_oscillator_lieb_robinson_light_cone_bound,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: arbitrary finite lattices (ι, dist) with graph quasipseudometric dist (dist i i = 0, triangle inequality), finite-range linear ODE generators A : Matrix ι ι ℝ (‖A‖_∞ ≤ v), canonical-topology Matrix NormedSpace.exp (Matrix.Norms.Operator used proof-internally only), rescaled second-order harmonic oscillator generator oscPhaseGen ω_max M (q'' = -M q), and concrete 4-site 1D chain chain4Lap + impulse chain4Impulse3",
      "SCOPE: exact finite-hop locality (A^k)_ij = 0 for k < dist i j and row-sum bound ∑_j |(A^k)_ij| ≤ v^k, exact ODE HasDerivAt for exp(t A) *ᵥ x₀, universal system-size-independent continuous-time Lieb–Robinson tail bounds (general μ > 0 and canonical μ = 1) and two-trajectory causal isolation |x_i(t) - y_i(t)| ≤ M exp(e v t - d), exact second-order coupled harmonic lattice q'' = -M q with true wave-speed scaling v_LR = e ω_max (ω_max ∝ √K at unit inertia I = 1), and 4-site chain ODE + nonzero-coupling + impulse witness; does NOT formalize nonlinear Kuramoto/Skyrme Lieb–Robinson bounds or infinite-volume quantum spin-system operator bounds"
    ],
    title := "CONTINUOUS-TIME COUPLED-OSCILLATOR LIEB–ROBINSON CAUSAL LIGHT-CONE BOUNDS: addresses the linear harmonic continuous-time Lieb–Robinson boundary of Modules 28/29A/29B by proving finite-hop locality, system-size-independent exponential light-cone bounds ∑_{d ≤ dist i j} |(exp(t A))_ij| ≤ exp(v t e^μ - μ d), and causal isolation for first-order finite-range ODEs and exact second-order coupled harmonic lattices q'' = -M q with true wave speed v_LR = e ω_max",
    paper := "Foundation/Rung2_Matter_3D/HorizonEchoScatteringBoltzmannAndLiebRobinson.lean (Module 39, Part 3)" }

end RegisteredNodes

end

end Foundation.Rung2.HorizonEchoScatteringBoltzmannAndLiebRobinson
